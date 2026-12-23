# TFWR Mechanics & Optimization Techniques Guide

English | [简体中文](tfwr-techniques.zh-CN.md)

This guide collects the core game mechanics and optimization techniques for *The Farmer Was Replaced* across surface farming, underground layers, and reset leaderboards—all verified against decompiled game source (`Core.dll` / `Utils.dll`), both local simulators, and live Steam leaderboard runs. Identify your script's bottleneck class first, then jump to the techniques that target it.

---

## 1. Diagnose the Bottleneck First: Action-Bound vs. Wait-Bound

Cutting interpreter instructions does not always make a script faster, because many scripts spend most of their clock waiting for crops to mature or animations to settle. Before rewriting code, run `--hot-spots` in the local simulator and check the ratio of total ticks to game-seconds:

| Bottleneck Class | Observed Ratio (total ticks / game-sec) | Typical Leaderboards | Effective Lever |
| --- | ---: | --- | --- |
| Action & interpreter-bound | ~`1.5e5`–`1.95e5` | Maze, Hay, Sunflowers, Rice, Bamboo, Carrots, Cactus (multi), Pumpkins (multi), Mushrooms (multi), Ores | Cut `move` / `dig` / `use_item` counts and hot-loop interpreter nodes |
| Wait-bound | ~`6.1e3` | Dinosaur, Mushrooms (single), Cactus (single), Treasure Map, Dynamite (single), Wood (single) | Shorten growth waits, eliminate idle revisits, raise per-harvest multipliers or net yield |
| Mixed | ~`3e4`–`1.5e5` | Pyramids (multi), Dynamite (multi) | Split active-action time vs. wait time first, then attack the larger share |

Use this empirical tick-to-time conversion when estimating whether an idea is worth implementing:

- **1 tick**: ~`0.00016` game-seconds (`1,000` iterations of `x = x + 1` take ~`0.16s`).
- **One `move` / `use_item` / `harvest` / `plant`**: `200t` (~`0.0329` game-seconds).
- **One `swap`**: `300t` (~`0.0497` game-seconds, equal to `1.5` moves).
- **One tuple-keyed membership check**: ~`4`–`5t` (`1,000` checks take ~`0.86s`).

Run counterfactual tests (free water, zero polling, or zero compute) early. If a counterfactual ceiling sits right next to your current time, switch paradigms instead of tuning micro-parameters.

---

## 2. Interpreter Billing & Tick-Saving Idioms

The game runs a custom Python-like interpreter (`Language.cs` in `Core.dll`), where idioms that look identical in CPython can differ by 2× in tick cost.

### 1. Hot-Loop Syntax & Control Flow

| Comparison | Verified Cost | Preferred Idiom & Reason |
| --- | --- | --- |
| `continue` vs. `pass` | `continue` = `0t`, `pass` = `1t` | Write `while not can_harvest(): continue` for `1t` polling granularity instead of `pass` (`2t`/iter). `_ = None` and single/empty `return` are also `0t`; multi-value `return a, b` pays `1t` to build a tuple. |
| Tuple vs. list | Tuple unpack `0t`, list unpack `1t`; list literal `max(1, len)`t | Store read-only lookup tables as tuples. Tuple literals cost `1t`, avoiding linear construction cost and extra unpack ticks. |
| `if a: if b:` vs. `if a and b:` | `and`/`or` short-circuit, yet the operator itself bills `1t` | Split hot checks into nested `if a: if b:`: when `a` is false it costs `1t` instead of `2t`, saving `1t` on every short-circuit. |
| `if not count:` vs. `if count == 0:` | `1t` vs. `2t` | Unary `not` and unary `+/-` cost `0t`. Use `if not count:` when testing zero on numeric counters to drop the `1t` comparison. |
| `range(n, 1, -1)` vs. `range(n - 1)` | Saves `1t` subtraction | When the loop index value is unused, 3-arg `range(n, 1, -1)` runs the exact same count without computing `n - 1`. |
| Default argument evaluation | Re-evaluated on every omitted call | Defaults run at call time, so `def step(cx=get_pos_x()):` saves an `if cx == None:` branch—never place table construction or heavy work in default slots. |

### 2. Static Dispatch, Parameter Binding & `global` Hot-Swapping

Functions defined directly at the top level of a module or function body carry `isStatic = true`, giving **`0t` call dispatch**. Breaking that flag adds `1t` of dynamic dispatch on every call:

1. **Nested `def` inside `if`/`for`/`while` loses `isStatic`**: every call pays an extra `1t`.
2. **Aliasing or reassigning a custom function loses `isStatic`**: even `f = f` turns `f()` into `1t` dispatch.
3. **Immediate invocation on a factory return stays static**: `spawn_drone_task()()` keeps `0t` dispatch when the factory returns a static function directly; assigning the returned function to a local variable first drops it to `1t`.
4. **Hot-swap phases at `0t` via `global f; def f():`**: call a small helper to redefine a global function in place (`1t` once on redefinition, `0t` dispatch on every later call), or redefine it as `def f(): return` for a zero-cost no-op disable.

Built-in functions follow a different rule: binding a first argument with `value.function` incurs no extra custom-function dispatch fee:

```python
north = North.move
north()                 # Moves North normally, paying only 200t action cost
north = get_tick_count  # Swap to a 0t built-in to disable without branching
north()                 # 0t no-op
```

**Never use `from helper import *`.** Wildcard imports pull every built-in registered in the target module's scope into the current scope, downgrading static built-ins (`get_tick_count`, `get_time`, `quick_print`) to dynamic names and adding `+1t` to every subsequent built-in call in that file. Use `import helper` (static module access `helper.r` is `0t`; do not alias the module to a variable) or explicit `from helper import f`.

### 3. Try-and-Check Return Values Instead of Pre-Checks

Execute the target action directly and branch on its boolean return value rather than querying state first:

```python
# Slower: pays get_ground_type (1t) + != (1t) + final check per tile
while get_ground_type() != Grounds.Clay:
    dig()
plant(Entities.Rice)

# Faster: failed plant() is 1t, not is 0t -> saves k + 2 ticks per tile
while not plant(Entities.Rice):
    dig()
```

The same pattern applies to `if move(d):` instead of `can_move(d)` and `if push(d):` instead of `can_push(d)`. Warnings such as `warning_cant_plant_on_ground` simply record that an action did not execute; they add no time penalty and do not invalidate leaderboard runs.

### 4. String Keys & Dictionary Lookups

Dictionary and set lookups bill by key size:

- **Game enums & constants** (`Items.Weird_Substance`, `North`, etc.): size is always `1`, regardless of name length.
- **String keys**: size is `max(1, L // 8)` using integer floor division over UTF-16 code units `L` (lengths `1–15` bill `1t`; lengths `16–23` bill `2t`).
- **Tuple keys**: recursively sum element sizes, so a 2-tuple `(x, y)` bills `2t`.

When a coordinate table is queried repeatedly, pre-converting `(12, 31)` once to the 7-char string `"(12,31)"` cuts every subsequent lookup from `2t` to `1t`. Avoid hot `part in text` substring checks—the interpreter always bills `len(text)`, even on an immediate match at index 0.

---

## 3. Live-Game Hard Constraints & Pitfalls

1. **No truthiness or `==`/`!=` on function objects**: the live game's default safety check throws a runtime error on `if fn:`, `if not fn:`, `if fn == None:`, or `if fn != 0:`. Always use integer sentinels (`0`, `-1`, state IDs) to mark empty slots in state machines.
2. **One name per `global` statement & strict game syntax**: `global a, b` is invalid; write separate `global` lines. Ternary expressions, comprehensions, `lambda`, and `<<` / `>>` bit-shifts are unsupported—always pass the native `--syntax-only` gate.
3. **100,000 AST node cap per script**: verify generated scripts against the native C# parser's exact node count (CPython's `ast` count differs). Near the cap, reclaim dead code by static + dynamic coverage, keeping low-hit safety branches unless proven structurally unreachable.
4. **Module-level giant tables stall startup by >1 second**: module initialization executes serially on the main drone (a `32 × 95` top-level table costs `1.18` game-seconds). Splitting it into 32 per-drone row-builder functions lets drones initialize in parallel in ~`0.03s`.
5. **7,200 game-second leaderboard settlement**: official submissions accumulate ~`7,200` game-seconds and require `finished=true` on the final run, uploading the mean across all runs in the session. Any single failed run invalidates the entire session.

---

## 4. Multi-Drone Parallelism & Synchronization

### 1. Binary-Tree Spawning (`log₂(N)` Rounds)

Spawning 32 drones serially from the main drone takes 31 sequential `spawn_drone` actions (`6,200t`). Having each spawned drone double by bit-level launches all 32 drones in 5 rounds while drones simultaneously move toward their stations:

```python
# Conceptual binary-tree spawn: 5 rounds for 32 drones
def boot(idx):
    level = idx.bit_length()
    for bit in range(level, 5):
        spawn_drone(make_boot(idx + (1 << bit)))
    # Move to station idx and start work
```

### 2. Coordination Without Shared Memory

Drone dictionaries and globals are isolated, and there is no `get_drone_id`, `send`, or `receive`. Compliant multi-drone coordination uses:

- **Closure arguments at spawn**: pass station index, slice tables, and phase offsets when spawning.
- **Ground entity state**: synchronize indirectly via tiles, proving a unique writer per tile at all times.
- **Barrier-free phase clocks**: precompute exact tick phases so generation, probing, harvesting, and clearing never collide or wait on barriers.

### 3. Cut Head-of-Line Stragglers ($E[\max_d T_d]$)

In wave-synchronized boards (Cactus, Pumpkins, Sunflowers, Pyramids), each wave finishes only when the slowest drone finishes—$E[\max_d T_d]$, not the team average. Decompose straggler time into:

1. **Static imbalance**: certain lanes carry more tiles or longer paths than the average.
2. **Random tail inflation**: even equal-load lanes get stretched by the maximum dead-pumpkin count or petal roll across 32 drones.
3. **Barrier & polling lag**: idle drones waiting on redundant runtime locks.

Rebalance zones by empirical max load, strip proven-redundant runtime locks via offline unique-writer proofs, and let early finishers steal remaining tiles from slow zones.

---

## 5. Offline Codegen, Fixed Slots & Zero-Tick State Machines

### 1. Fixed-Capacity Scalar Slot Queues

List indexing and `pop(0)` accumulate ticks in tight loops, whereas plain variable assignments cost `0t`. For bounded queues or snake bodies, unroll fixed global slots:

```python
q0 = 3
q1 = 2
q2 = 1

def pop_oldest():
    global q0
    global q1
    global q2
    result = q2
    q2 = q1
    q1 = q0
    q0 = None
    return result
```

Combined with continuation-passing `shift_in` transitions, Treasure Map and Single Carrots push runtime scheduling overhead close to zero.

### 2. Offline Geometry & Per-Cell Static Dispatch

Precompute grid transitions, opening rings, wrap-around neighbor tables, and per-cell dispatch functions offline in Python and emit a static script under `100,000` AST nodes:

- **Single Carrots**: 8×8 zero-bridge 16-station domino FSM compiling companion and replant rhythm into direct jumps.
- **Single Dynamite**: static 8-step opening ring for the first 9 cells, flattening cold-start branching.
- **Treasure Map**: 64-cell planar FSM with unified `0t` queue cutting per-layer BFS overhead.
- **Single Sunflowers**: 1D slot table + precomputed 64-cell wrap-around neighbor table eliminating 2D coordinate math and modulo.

### 3. Zero-Move Observation from Source Invariants

Combine game-source invariants with `0t` clocks to avoid wasted movement. Pumpkins only turn into dead pumpkins upon reaching maturity: record each tile's plant timestamp plus its moisture-adjusted growth upper bound, check `get_time()` (`0t`) and `get_entity_type(dir)` (`1t`) while passing adjacent tiles, drop confirmed live mature pumpkins immediately, and walk onto tiles only when a dead pumpkin needs replanting.

---

## 6. Water, Fertilizer & Polyculture Economics

### 1. Targeted Watering vs. Decay

Moisture caps at `1.0` for up to 4× growth speed, decays exponentially over time, and costs `200t` per `use_item(Items.Water)`. Keeping every tile topped off every lap often wastes more action time than it saves in growth:

- Water upfront to bootstrap the first high-yield wave;
- Top up selectively on slow-maturing or replanted tiles about to miss a revisit window;
- Stop watering on the final wave once remaining yield is guaranteed.

### 2. Turn Side Effects into a Whole-Run Budget

Instead of guessing whether fertilizer infection, early harvest, or end-wave truncation is safe, compute the exact margin:

$$\text{Slack} = \text{Planned Waves} \times \text{Full Wave Yield} - \text{Target Yield}$$

Divide slack by the average yield loss per speed-up action to obtain a hard quota. Staying inside that quota guarantees zero extra waves while banking pure time savings.

### 3. Realized Polyculture Accounting

Companion bonuses settle at **harvest time** based on whether the companion tile still matches, not when requested. Always charge seed cost, rerolls, travel, maturation wait, and cross-zone harvest mismatches against real net yield.

---

## 7. Mode-Specific Structural Tricks

### 1. Maze

- **Torus empty field, solid-wall maze**: empty-field navigation wraps across the `32 × 32` torus (`(0, 0)` West reaches `(31, 0)`), yet once a maze spawns, `World.cs` restricts DFS strictly to `0 <= x < 32` and `0 <= y < 32`—all four outer borders are solid walls.
- **3× corner spawn bias & super-checkerboard**: because outer borders are solid walls, the four corners have degree 2 and receive DFS treasure spawns at `0.2905%` (~3× the `0.0965%` interior rate), whereas adjacent `(1, 0)` / `(0, 1)` drop to `0.0562%`. Wrapping stations across `(0, 0)` shatters the cluster into four disconnected corner triangles with high wall-bang rates. The optimal 22-station layout parks 1 drone on each of the other 3 corners and packs the remaining 19 into one large checkerboard triangle tucked against the bottom-left solid walls (skipping the low-probability corner-adjacent seam) to maximize 0%-wall fully surrounded cells.
- **301-cap & wall removal**: one chest caps at `treasureFactor = 301` (matching the `32 × 32` goal `9,863,168`), and each `use_item(Weird_Substance, N)` relocation removes inner walls with probability `0.002`. Staggered barrier-free clocks (e.g. `B = 205` weighted 5-frame clearing) plus bounded `m not in {z}` wait-change loops eliminate circular deadlocks.

### 2. Pumpkins

- Giant-merge multiplier caps at `6×` (`6 × 6`); larger blocks only inflate straggler dead-pumpkin risk.
- Enumerate cross-zone `2 × 2` seams offline when partitioning multi-drone layouts so adjacent zones never accidentally merge across boundaries.
- Pair timestamp + adjacent-tile zero-move inspection with targeted watering.

### 3. Sunflowers

- High-petal bonuses require at least 10 sunflowers on the field and harvesting the current global maximum petal count (`7–15`).
- Single-drone uses 1D slot tables + precomputed wrap-around neighbor tables; further gains come from cross-bucket endpoint/startpoint joint selection.
- Multi-drone focuses on reducing wave count and wave-clock length while preventing leftover high-petal flowers from penalizing the next wave.

### 4. Cactus

- Harvesting takes the entire connected locally-sorted component (`West/South <= tile <= East/North`) for `s²` yield, and **empty tiles impose no ordering constraint**.
- Sparse valley-peak chains separated by empty tiles preserve quadratic scaling while slashing `300t` swaps compared to full 2D grid sorting.

### 5. Dinosaur

- One full closed loop awards `(cells - 1)² × 2^(dinosaurs - 1)` bones; crashing resets progress.
- Take legal shortcuts across a Hamiltonian backbone while preserving tail release and full-board reachability, and flatten loop tables or scalar slots to minimize per-step overhead.

### 6. Underground & Mining

| Mode | Key Structural Tricks |
| --- | --- |
| **Rice** | Each Clay band supports two crops: harvest top, dig dry terrace immediately, and replant for overlapped growth; descend directly to the next Clay band without `clear()`. On the final round, shrink world size (e.g. `4 × 4`) and farm only the top layer to finish the remainder without digging. |
| **Bamboo** | Screen first flower to `5`, screen second flower inline during production sweeps, keep qualified stumps across batches. High-altitude watering resets flight altitude to ground—water low or restore altitude explicitly. |
| **Mushrooms** | Pushing a mushroom onto a tile with a same-color mushroom directly below merges them (max reward `16`); bilateral symmetry is unnecessary. Multi-drone is action-bound—shorten approach and push paths. |
| **Ores / Dynamite** | Drill continuously down existing deep shafts instead of returning to shallow layers. `prospect_iron()` (1 Coal) returns non-wrapping horizontal direction; `prospect_quartz()` (1 Iron) returns 3D Euclidean distance within 32 tiles relative to current altitude. Minefield clear bonus scales with `internal_mines²`; defer cover preparation until tiles actually open. |
| **Pyramids** | Build one pyramid at a time, preserve native sand, repair in 8-neighbor support order, and park the main drone at center to cap the apex last. |
| **Treasure Map** | Exploit collapsed tunnels and per-layer nearest-descent BFS backed by a 64-cell planar FSM and `0t` queue. |

### 7. Fastest Reset / Underground Reset

- Order unlocks by payback ratio (`unlock time ÷ downstream marginal speed-up`) and skip slow-payback intermediate upgrades.
- When evaluating intermediate milestones, value remaining inventory at full-run shadow prices (`STOCK_PRICE`) so candidates cannot "win" a split by draining stockpiles.

---

## 8. Five-Layer Verification Pipeline

1. **L0 Source & Hard Bounds**: verify decompiled source, asset tables, and action lower bounds first.
2. **L1 Closed-Form & Counterfactual Pruning**: compute ceilings and run `--hot-spots` / counterfactuals (free water, zero compute, zero polling); drop weak ideas before coding.
3. **L2 Native Syntax & 2-Seed Fast Screen**: pass native `--syntax-only` and a strict 2-seed paired screen; stop immediately if slower than baseline.
4. **L3 Paired Proof & Stable-Mean Random Check**: verify strict speed-up on same-backend paired seeds plus random sampling (stop as soon as the mean stabilizes or cumulative game time hits `7,200s`), followed by static micro-audit and Top-15 hotspot cleanup.
5. **L4 Declarative Live Queue**: declare winning boards into `run_real_game_queue.py`, which automatically checks idle, backs up saves, runs full `7,200s` live statistics fastest-first, refreshes public caches, and quits cleanly.
