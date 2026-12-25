# TFWR Mechanics & Optimization Techniques Guide

English | [简体中文](tfwr-techniques.zh-CN.md)

This guide collects verified game mechanics and high-leverage optimization techniques for *The Farmer Was Replaced* across surface, underground, and reset modes—grounded directly in decompiled game source (`Core.dll`, `Utils.dll`, `local_simulator/headless/Native/`) and live Steam leaderboard runs. Always verify your critical path and theoretical ceiling before rewriting code.

---

## 1. Accounting First: Verified Cost Sheet & Bottleneck Diagnosis

Cutting code ticks does not always speed up a script, because many runs are gated by crop maturation waits or straggler drones on the critical path. Do **not** classify bottlenecks solely by total ticks divided by game-seconds: `ExecutionProfile.cs` sums ticks across all drones, so 1 drone running at full powered speed lands near `6,075 t/s`, whereas 32 drones polling maturity can still hit `194,400 t/s`. Instead, inspect per-drone action breakdown, polling share, critical-path stragglers, and counterfactual ceilings (free water, zero polling, zero compute).

### 1. Decision Cheat Sheet (Verified Against Current Game Source)

| Cost or Mechanic | Verified Rule | Primary Lever |
| --- | --- | --- |
| Variable read/write & existing tuple unpack | `0t` | Scalar slots, pre-unpacked tuples |
| Static custom function dispatch | `0t` | Keep static `def`; avoid blind inlining |
| Dynamic custom function dispatch | `1t` | Avoid conditional `def` / aliases; use `global` redef |
| Static free built-in vs. dynamic alias | `0t` / `1t` | Keep clocks, `quick_print`, and no-ops static |
| `move` / `swap` success (failure) | `200t` / `200t` (`1t` on fail) | Joint route + sort optimization |
| Failed `plant` | `1t` | Bounded try-and-check loops |
| `spawn_drone` success / cap reached | `200t` / `1t` | Binary-tree spawn, early overlap, fallback |
| `dig` | Scales with stratum hardness & dig speed (at powered Mining=8: Dirt=`238t`/39.2ms, Rock=`475t`/78.2ms, Limestone=`712t`/117.2ms; world mutation happens immediately before actor cooldown) | Shared shafts, cave-ins, asymmetric `5R/3D` rays, domino relays |
| Power drain & zero-Power actions | `1 Power` per `6,000t` consumed (`1.0125/s` per powered drone, **`32.40 Power/s`** max across 32 drones); `do_a_flip()`/`pet_the_piggy()`/`print()` take `1.000s` at **0 Power**; `wait_for()` does **not** save Power | Do not assume `wait_for()` is free of Power drain; budget full-swarm drain against wave thresholds |
| Full moisture (`w = 1.0`) | **5× speed** (`1 / (1 + 4w)` duration) | Match revisit windows & worst-case decay |
| Dinosaur movement | Starts at `400t`, `ops -= floor(ops * 0.03)` per apple, floor `33t` | Stage-weighted routing (early steps worth ~12× late steps) |
| `quick_print()` / `get_time()` / `get_tick_count()` | `0t` static / `1t` dynamic | Never leave `print()` (`~1` game-sec each) in leaderboard code |

Real tick duration scales dynamically as `ceil(2,500,000 / SpeedFactor)` ns (`~0.00016s/t` at full powered speed, making a `200t` `move` or `swap` ~`0.0329s`).

### 2. Six-Question Pre-Code Checklist

> - **Pure physical action floor vs. strategy-family floor**: always compute the zero-commute, zero-barrier physical action floor separately; whenever current time exceeds `1.8×` the physical floor or a single stage exceeds `25%` (even at `#1`), prioritize breaking phase barriers or changing topology instead of tuning inside the old skeleton.
> - Is the action you are cutting actually on the final settlement critical path?
> - Will skipping a watering push a crop past its revisit maturation window?
> - Does extra per-wave yield eliminate an entire wave?
> - Can drone spawning, material prep, or table building be hidden inside existing wait time?
> - Does the new layout alter cave-ins, chains, polyculture, infection, or shared-inventory contention?
> - After changing strategy, does the old lower bound still hold?

---

## 2. Interpreter Billing & Tick-Saving Idioms

TFWR runs a custom Python interpreter (`Language.cs`). Full source references live in [Interpreter Cost Notes](../leaderboard/interpreter_cost_notes.md).

### 1. Hot-Loop Syntax & Control Flow

| Comparison | Verified Cost | Preferred Idiom & Boundary |
| --- | --- | --- |
| `continue` vs. `pass` | `continue` = `0t`, `pass` = `1t` | `while not can_harvest(): continue` tightens steady-state polling from `2t` to `1t` (loop header still pays branch cost, and maturation itself is unchanged). `_ = None` and single/empty `return` are `0t`; multi-value `return a, b` bills `1t`. |
| Tuple vs. list | Tuple unpack `0t`, list unpack `1t`; list literal `max(1, len)`t | Store read-only tables as tuples (`1t` literal) to drop linear construction and unpack costs. |
| `if a: if b:` vs. `if a and b:` | `and`/`or` short-circuit yet bill `1t` | Nested `if a: if b:` costs `1t` on false `a` vs. `2t` for `if a and b:`, saving `1t` per short-circuit. |
| `if not count:` vs. `if count == 0:` | `1t` vs. `2t` | Unary `not` / `+/-` are `0t`; use `if not count:` on numeric counters to drop `1t`; likewise replace `len(x) == 0` / `len(x) > 0` (`2t`) with `if not x:` / `if x:`. |
| `range(n, 1, -1)` vs. `range(n - 1)` | Saves `1t` subtraction | Use 3-arg `range(n, 1, -1)` whenever the loop index value is unused. |
| Hot-loop `abs`/`min`/`max`/`%` & `in [list]` | `abs`/`min`/`max` are `1t` built-ins (cheaper than `if` branches); `x in [list]` bills full `len(list)` | Eliminate `abs()` only when sign/bounds are statically known (Multi Pyramids v15 saved `2.77s` dropping redundant Host `abs()`), never rewrite into `if` branches; use `set` or direct checks instead of constant-list `in`. |
| Default arguments | Re-evaluated on every omitted call | Use `def step(cx=get_pos_x()):` to drop branches; never put heavy work or containers in defaults. |
| Deferred `def` in slow early stages | `1t` per `def` regardless of body size | In Reset runs, defer late-stage `def`s until Speed 5+ (Normal Reset deferred 157 definitions). |

Run the static auditor `python local_simulator/headless/micro_audit.py <script>` (or `--all`) after edits to catch tick-waste idioms and native syntax/runtime pitfalls automatically.

### 2. Static Dispatch, Binding & `global` Hot-Swapping

Top-level `def f():` carries `isStatic = true` (`0t` dispatch). Four rules protect that `0t` path:

1. **`def` inside `if`/`for`/`while` drops `isStatic`** (`+1t`/call).
2. **Aliasing or reassigning a custom function drops `isStatic`**: even `f = f` turns `f()` into `1t`.
3. **Immediate invocation on a factory return keeps `0t`** only when the returned expression itself remains static (factory body, closure def, and args still bill); assigning it to a variable first turns it into `1t`.
4. **True `0t` phase hot-swap & disable uses `global f; def f():`**: redefine via a helper (`1t` once, `0t` on every later call) or redefine as `def f(): return` for a true `0t` no-op. Note: aliasing a free built-in (`north = get_tick_count; north()`) drops `isStatic`, so `CallNode` (`Language.cs:916–919`) still bills `1t` (`func.isFree && !isStatic`).

Bound built-ins (`north = North.move; north()`) add no custom dispatch fee. **Never use `from helper import *`**: wildcard imports downgrade every static built-in in scope to dynamic (`+1t` on every `get_tick_count()`, `get_time()`, `quick_print()`). Use `import helper` (`helper.r` is `0t` on static module name) or explicit `from helper import f`.

### 3. Bounded Try-and-Check Loops

When the only possible failure cause is known and bounded, execute directly and check the return value:

```python
# Precondition: ample seeds, empty tile, guaranteed clay layer below
while not plant(Entities.Rice):
    dig()
```

Failed `plant()` bills `1t` + `0t` `not`, saving `k + 2` ticks per tile vs. `while get_ground_type() != Grounds.Clay: dig()`. Always prove seeds/occupancy cannot cause runaway digging.

### 4. String Keys & Dictionary Lookups

Enums/constants always have key size `1`; strings bill `max(1, L // 8)` over UTF-16 code units (`1–15` chars = `1t`, `16–23` = `2t`); tuples sum element sizes (`(x, y)` = `2t`). Computing `str(pos)` on the fly costs `1t` (`1t + 1t = 2t`, no savings); only **pre-converted, reused** short string keys like `"(12,31)"` cut repeated lookups to `1t`. Avoid hot `part in text`, which always bills full `len(text)`.

---

## 3. Live-Game Hard Constraints & Pitfalls

1. **No truthiness or `==`/`!=` on function objects**: the live game's default safety check throws a runtime error on `if fn:`, `if not fn:`, `if fn == None:`, or `if fn != 0:`. Always use integer sentinels (`0`, `-1`, state IDs).
2. **One name per `global` statement & native syntax**: `global a, b` is invalid; ternaries, comprehensions, `lambda`, `<<` / `>>`, and `bit_length()` are unsupported—always pass `--syntax-only`.
3. **Cumulative `100,000` AST node cap across all registered imports**: TFWR sums AST nodes across the entry script plus all actually registered imported modules (deduped by module name, inclusive `<= 100,000`, `Execution.cs:1332–1356`, `Language.cs:1718`). Splitting files does not bypass the cap.
4. **Module-level giant tables execute serially on the main drone**: a `32 × 95` top-level table costs `1.18s`; per-drone row-builder functions or helper-built tables cut startup to ~`0.03s`.
5. **Underground `drone.depth` lag (`error_place_too_high`)**: `PlaceBlock` validates `drone.depth > mining_place_min_depth()`, and `drone.depth` only syncs from `cell.depth` on `move()`/`dig()`/`place()`; if a host drone never moved on a new chunk, execute a sync move (e.g., `move(East); move(West)`) before `place()`.
6. **7,200 game-second leaderboard settlement**: sessions must accumulate ~`7,200` game-seconds and end with `finished=true`; any failed run invalidates the session.

---

## 4. Multi-Drone Parallelism & Synchronization

### 1. Binary-Tree Spawning (Native-Valid Code)

Each drone keeps the left half and spawns a helper for the right half—5 rounds for 32 drones (generators can unroll all 5 levels to drop division and loop checks):

```python
# Precondition: enough drone slots, n is a power of 2
def boot(lo, n):
    while n > 1:
        n = n // 2
        spawn_drone(boot, lo + n, n)
    work(lo)

boot(0, 32)
```

### 2. Four Compliant Coordination Mechanisms

Drones do not share dicts/globals and have no `get_drone_id`, `send`, or `receive`. Use:

- **Multi-argument spawn closures**: `spawn_drone` accepts multiple arguments directly.
- **Helper return values & `wait_for(handle)`**: helpers can `return` built tables/data (`1t` when already finished, blocks otherwise). **Parallel helper table building** lets 31 helpers unpack lookup tables while the main drone runs early work, collecting tables at zero wait when needed (used in Dinosaur v20).
- **Early cross-phase spawning & tile-state sync**: spawn next-wave helpers before calling `harvest()` so helper travel overlaps host harvest (while keeping helpers off old crops); prove unique writers for any tile-based sync.
- **Staggered phase clocks & shared-inventory pacing**: distinguish local `get_tick_count()` from global `get_time()`. Prevent multi-drone fertilizer contention with staggered rotating thresholds (e.g. Sunflowers `num_items(Items.Fertilizer) > (owner + cycle * 7) % 32`).

### 3. Head-of-Line Stragglers vs. Independent Zones

For globally synchronized waves, wave time is $E[\max_d T_d]$—decompose static imbalance, random tail inflation, and barrier lag; rebalance by empirical max, steal work from slow lanes, and **prove read timing offline to statically delete polling** (Multi Cactus eliminated `while measure(d) == None` at 126/133 sites). For independent continuous zones, sum zone net throughputs and focus on end-of-run tail alignment.

---

## 5. Offline Codegen, Fixed Slots & Zero-Tick State Machines

### 1. Fixed-Capacity Scalar Slots

Fixed global slots turn a single dequeue move into `0t` assignments (empty/length/overflow/reset checks still bill separately):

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

### 2. Symmetry Normalization, Static Per-Cell Dispatch & Remainder+Lap Loops

- **Symmetry normalization & state merging**: collapse mirror/rotation/same-successor states offline (Single Hay compressed `29,080` read states to `857`).
- **Per-cell static dispatch**: Single Carrots (16-station domino FSM), Single Dynamite (static 8-step opening ring), Treasure Map (64-cell planar FSM + `shift_in` queue), and Single Sunflowers (1D slot table + wrap-around neighbor table).
- **Remainder + full-lap loops**: run from entry index to table end, then repeat whole laps to eliminate per-step `i = (i + 1) % n`.

### 3. Clock-First Zero-Move Observation

Pumpkins only die on reaching maturity. **Always check `get_time()` past the worst-case maturity bound BEFORE calling `get_entity_type(dir)`**: reversing the order risks a pumpkin dying between the entity read and the clock check, dropping a dead pumpkin from the watchlist. Multi Pumpkins v14 paired this strict order with 65 moisture-tiered bounds for a 12/12 paired win (`-4.802s`).

---

## 6. Exact Water, Fertilizer & Polyculture Formulas

### 1. 5× Moisture Speed & Decay

Growth duration scales by $1 / (1 + 4w)$ (`World.cs:1277–1284`, `Farm.cs:674–687`); each Water adds `0.25`, so full moisture `w = 1.0` yields **5× speed**. A single `use_item(Items.Water, 4)` fills to `1.0` for one `200t` action. Every `0.1` game-seconds, each tile applies `w *= 0.99` with `10%` probability (`Farm.cs:1674–1685`), giving mean $w_0 \times 0.999^{10t}$; worst-case proofs must assume every check decays and account for timer phase.

### 2. Exact Pumpkin & Cactus Infection Loss

Let $F$ be the base yield factor and $k$ the number of infected plants (`World.cs:313–323, 1954–1964`); deducted yield converts to Weird Substance:

| Crop | Realized Net Yield |
| --- | --- |
| Pumpkin (side $s$) | $F \cdot s^2 \cdot \min(s, 6) - \lfloor k \cdot F \cdot \min(s, 6) / 2 \rfloor$ |
| Cactus (chain size $n$) | $F \cdot n^2 - \lfloor k \cdot F \cdot n / 2 \rfloor$ |

Use deterministic worst-case loss or live cumulative loss against whole-run slack (`Planned Waves × Full Yield − Target`) to budget fertilizer without adding a wave (Single Cactus 47+45 with 5 fertilizers yields `131,792`, just `720` over target).

### 3. Polyculture & Tree Adjacency

- **Companions do not need to be mature and can be shared**: `HasCompanion()` checks entity type only (`World.cs:1287, 1456–1467`) for a $5 \times 2^{\text{level}}$ multiplier. Plant support and harvest immediately, or share one static support tile across multiple matching crops.
- **Tree adjacency penalty is exponential**: each orthogonal neighboring tree doubles growth time, giving relative duration $2^k / (1 + 4w)$ (`World.cs:3827–3844`). Two adjacent trees already impose a 4× penalty—compare checkerboards, bush support, and staggered planting.

---

## 7. Mode-Specific Structural Tricks

### 1. Maze

- **Torus empty field, solid-wall maze, Grass reset on clear**: `World.cs` bounds DFS strictly within `0 <= x < 32`, `0 <= y < 32`, and `GenerateHedgeMaze()`/`RemoveMaze()` resets tilled Soil back to Grass, ruling out `1t` tilled-soil simultaneous clear pools or `pg=0`.
- **Initial DFS 3× corner bias**: corners receive `0.2905%` (~3× interior `0.0965%`) on **initial DFS generation**, while adjacent `(1, 0)` / `(0, 1)` drop to `0.0562%`; subsequent relocations pick uniformly excluding the current cell. Under the current barrier-free 22-station clock, parking 1 drone on each of the other 3 corners and clustering 19 in a bottom-left checkerboard (skipping the low-prob seam) maximizes 0%-wall fully surrounded cells ([lb_maze](../leaderboard/research/lb_maze/README.md)).
- **Relocation & wall removal**: `treasureFactor` starts at `1`, allows up to `300` relocations plus final harvest (`301 × 32,768 = 9,863,168`), and tests each valid inner wall edge with `0.002` removal probability (`World.cs:3028–3170`).

### 2. Pumpkins

- Per-tile multiplier caps at `6×` (`6 × 6`), yet `7 × 7` and `8 × 8` blocks further amortize harvest, dispatch, and seam costs (Multi Pumpkins uses mixed `6×6` / `7×7` / `8×8` zones). Enumerate cross-zone `2 × 2` seams offline, enforce clock-before-entity zero-move checks, use zero-return lane-switching Pass 2 + `BOUND_DT` zero-move retirement in `finish()`, and pre-position the owner toward the next seam during `wait_for` ([lb_pumpkins](../leaderboard/research/lb_pumpkins/README.md)).

### 3. Sunflowers

- High-petal 8× bonus requires ≥10 sunflowers and harvesting the global maximum petal count (`7–15`), **counting immature sunflowers too**. Any invalid harvest sets a global penalty flag that strips the 8× bonus from the **next** valid harvest (`World.cs:2446–2467`); to discard an unwanted sunflower without setting that flag, use `till(); till()` (`Drone.ChangeGround` calls `RemoveEntity` directly without invoking `Sunflower.Harvest()`).
- Pre-move to the next bucket's entry tile while waiting, optimize open intra-bucket paths with a post-plant 9-rank 2-endpoint DP (Multi v17), and split `plen >= 4` hot loops from maturity-aware 3/2-tile exact tail TSP in single-drone (Single v16; [lb_sunflowers](../leaderboard/research/lb_sunflowers/README.md), [lb_sunflowers_single](../leaderboard/research/lb_sunflowers_single/README.md)).

### 4. Cactus

- Chain harvesting checks maturity, identical altitude, and each neighbor's own local ordering (`West/South <= tile <= East/North`, `World.cs:326–433`); an immature or unsorted neighbor stops propagation, while empty tiles impose no constraint.
- Fuse `plant → swap → plant` on 3-wide strips, constrain cascades with one-way swaps (shrinking max mixed component from 71 to 4), and delete proven-redundant polling ([lb_cactus](../leaderboard/research/lb_cactus/README.md)).

### 5. Dinosaur

- Move cost starts at `400t`, drops by `floor(ops * 0.03)` per apple down to `33t`; apple consumption triggers on **leaving** the apple tile, and growth steps do not release the old tail (`World.cs:3894–4062`).
- Invalid moves fail cleanly, and swapping hats scores `entities²` (not zero on crash—697 entities scored `15,545,888` Bones). Use **distinct stage topologies**: compressed dual-tree early chase, threshold reshaping into a safe loop mid-game, and tail-release endgame (v20 switches at 470 apples, winning 16/16 holdout seeds by `-40.555s`, [lb_dinosaur](../leaderboard/research/lb_dinosaur/README.md)).

### 6. Underground

- **Rice**: **`clear()` at the same world size preserves tile moisture** while resetting strata and position (`Farm.cs:1688–1755`). Single-drone uses staggered A20/B44 dual rings so the leading ring triggers neighbor cave-ins that eliminate Dirt digging for the trailing ring, resetting per band with `clear()` instead of drilling Rock; final round can either shrink to `4 × 4` or keep 8×8 moisture and reuse A20 for 20 tiles. Multi-drone shares one 4-drone shaft before splitting to columns and starts next-band planting at rows 16/18/20 of the old band ([lb_rice_single](../leaderboard/research/lb_rice_single/README.md), [lb_rice](../leaderboard/research/lb_rice/README.md)).
- **Bamboo**: screen first flower to `5`, screen second flower inline, keep qualified stumps; high-altitude watering resets flight altitude to ground—water low or restore altitude explicitly. Multi-drone can defer `m==2→4` byproduct conversion into Cycle-0 growth wait and pair it with growth-vs-move cycle-aware water allocation (`PairHybridV5`); single-drone skips redundant probe watering on `y < 4`.
- **Mushrooms**: push onto a same-color tile directly below to merge (max reward `16`), no bilateral symmetry needed.
- **Ores**: **zero-communication leader election via depth delta** (`dz = old_z - get_pos_z()`; the final `dz == 1` digger chases the vein while others scatter—Multi v09 cut 7 rounds to 6). Exploiting `basalt.maxHardness = 2` (`place(Dirt)+dig()+Basalt = 3.8 < 4`), whenever `z_next >= z_here + 2` and `get_hardness() >= 4`, use guarded `place(Grounds.Dirt); dig()` to collapse adjacent overburden (`lb_ores_single` `-32s`, `lb_ores` sub-`1:02`). `prospect_quartz()` returns 3D distance to the **nearest** deposit within 32 tiles; filter triangulated candidates with a 4th-point lower bound, verify on arrival, and reuse failed measurements ([lb_ores](../leaderboard/research/lb_ores/README.md), [Deep Mining](block-mining.md)).
- **Dynamite**: distinguish zero-expansion, safe-inferred, and physically opened states; `sweeper_on_dig` 0-flood clears overburden to `z == depth` leaving un-dug `Grounds.Dynamite`, so `measure(dir)` only reads already-dug `Grounds.Soot` (`z == depth - 1`). Multi-drone reads opened neighbor numbers directly across zone borders via `get_pos_z(dir)` + `measure(dir)` (`1t` each, `-9.65s` on 6/6 seeds in v12) and overlaps analytical geometry with descent ([lb_dynamite](../leaderboard/research/lb_dynamite/README.md)).
- **Pyramids**: build one tower at a time, preserve native sand, and honor 8-neighbor Sand/Limestone support (otherwise `place(Sand)` destroys the block while still charging 1 Block + `200t`). Breaking the 5-stage serial barrier drives the largest gains: 31-drone asymmetric `5R/3D` rays matched to Rock (`78ms`) vs. Dirt (`39ms`) dig cooldowns, on-site pillar digging during scan (`pyramid_onsite_dig`, hiding 83.7% of pillars), per-layer active-column serpentine slicing (`-31%` repair moves, `-46%` support wait), and `O(M)` outer-first Phase 3 dispatch cut 66+ seconds across two versions ([lb_pyramids](../leaderboard/research/lb_pyramids/README.md)).
- **Treasure Map**: exploit collapsed tunnels and per-layer nearest-descent BFS backed by a 64-cell planar FSM and continuation queue ([lb_treasure_map](../leaderboard/research/lb_treasure_map/README.md)).

### 7. Fastest Reset & Underground Reset

- **Work backward from final unlock payments**: `unlock()` does not necessarily check UI tree parents, only actual requirements and resources.
- **Prioritize Power**: speed multiplier is $1.5^{\text{Speed}} \times (2 \text{ when powered})$, draining at `ticks / 6000` (`Farm.cs:1296–1325`, `Execution.cs:1491`); powering early halves all downstream action and interpreter time (natural maturation waits unaffected).
- **Marginal payback formula** over remaining demand:

  $$\Delta T = \sum_i Q_i \left(\frac{1}{r_{\text{old},i}} - \frac{1}{r_{\text{new},i}}\right) - T_{\text{fund}} - T_{\text{switch}}$$

- **Co-produce across stages & price ending inventory**: harvest side resources during long crop waits, farm Weird via infection, collect Gold/Power during Maze, and value remaining inventory at full-run shadow prices when comparing partial splits.

---

## 8. Five-Layer Verification Pipeline

1. **L0 Source & Hard Bounds**: verify decompiled source, asset tables, and action lower bounds first.
2. **L1 Closed-Form & Counterfactual Pruning**: compute ceilings and run `--hot-spots` / counterfactuals before coding.
3. **L2 Native Syntax, 2-Seed Screen & Small-Sample Check**: pass `--syntax-only` and a 2-seed paired screen before small-sample confirmation; never attribute single-seed divergence (which can flip from a `1t` timing shift) to one statement's cost.
4. **L3 Same-Backend Paired Proof, Holdout & Stable-Mean Random Check**: prove speed-up on same-backend paired seeds (plus fresh holdout blocks for high-variance boards) and zero-failure random sampling (stop once mean stabilizes or cumulative time hits `7,200s`), followed by static micro-audit and Top-15 hotspot cleanup.
5. **L4 Declarative Fastest-First Live Queue**: enqueue verified winners into `run_real_game_queue.py` for automated idle checks, backups, full `7,200s` live stats, cache refresh, and clean exit.
