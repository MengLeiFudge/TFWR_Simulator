# Maze · Single-Drone (`lb_maze_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_maze_single` · `Core:c40433ef7f29` · **gold ≥ 616,448** · Single drone · Full unlocks · Starting stock weird_substance=1000000000, power=1000000000

**Only L0.3 is open.** L=9.942 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥9.942 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** At width 8 each credit is at most 2048, requiring 301. Width 7 needs 394. Credit precedes relocation. One full maze has 300 relocations. Uniform other cells have mean toroidal distance 256/63 even without walls, yielding 50.010 seconds in expected movement and relocation charges. Rebuilding escapes that model. No duplicate payment on cancellation.

Evidence · World 174–209,3000–3075,3161–3169 · Execution 1667–1693. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**When to rebuild.** World 174–209 and 3028–3171 exclude the last candidate for a first chest with multiple choices and the current tile on relocation. Under independent opening trials, an interior wall opens with probability 1−0.998³⁰⁰≈45.15% after 300 trials. Cache open edges and retest closed ones en route. Size 8 needs 301 credits versus 394 across at least two size-7 mazes. Budget two actions per build and omit first searches and VM. At nine moves per relocation, size 8 costs 3003 actions (98.86 s). Size 7 needs 398+392d<3003 or d<6.646 before its extra search and cache rebuild. Credit each chest once.

**Internal comparison (108.129 s simulated reference).** The nine-step model leaves 9.26 s shared by first search, wall retests and VM.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L173,209,2988,3028,3098,3167](../../../local_simulator/headless/Native/World.cs#L173) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig disabled · [Shared rules](../README.md#resource-board-premises)

The initial chest uses Next(Count−1) over a randomized DFS backtrack list. Relocation samples inside the maze excluding the old cell. Gold precedes the 200-op relocation. Even cells attempt openings at threshold 0.002 per direction. Unobserved openings remain hidden.

Track known edges, last inspection, position and relocation count. Pair histories differing only in a hidden wall opening. Compare probing, following known paths and rebuilding. At 256 substance per request, creation plus 300 relocations spend 77,056.

Source lines · World 174–209,3000–3075,3090–3106,3161–3169 · Execution 1667–1693

**Conditional check.** Only size seven needs ⌈301×64/49⌉=394 payouts and at least two mazes. Replacing even one size-eight payout with size seven loses 480 gold and breaks a 301-payout plan.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Plant a bush and use substance to start. World 84–223, 3000–3075 and Execution 1667–1718 pay 32s² per chest or relocation, s bounded by side length. Credit precedes the 200-operation relocation callback and survives cancellation. No duplicate credit or underground chest. Require 301 credits plus planting and building. Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 303 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. One worker, waive the final cooldown. At 164610 ns per operation, 60400 ticks give L=9.942 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-23, **v16 (`q1`-deferred static `0t` `Δf=0` recursion + `0t` `kill_v()` + dead-end skip `v{u}=d{u}` + `0t` hot-swapped `scan_step`)** reduced the native C# adaptive random mean across **67/67 rounds** to **1:48.129** (`108.129s ± 2.861s`), with Rust adaptive random **67/67** at **1:48.967** (vs v15 `1:54.682`). Native C# paired fixed seeds won **20/20** on dev20 (**−2.924s**, `110.16→107.24s`), **20/20** on holdout20 (**−3.167s**, `111.32→108.16s`; combined **40/40 wins, mean −3.046s**), and **4/4** on C# 4-seed check (**−3.420s**); native AST `< 100,000` passed and `micro_audit` reported 0 HIGH/MEDIUM/LOW. The latest live record is v15's **1:49.631** (Steam **#16**, request `665`, 65 runs, 2026-12-16), queued for automatic live refresh. [Current Script](../../scripts/lb_maze_single.py) · [Generator](maze_single_gen.py) · [Public Snapshot](../../status_snapshot.md)

**v16 Core Upgrades**

- **`q1`-Deferred Static `0t` `Δf=0` Recursion (`global x{u}_{fd}; def x{u}_{fd}()`)**: Replaces `q0` bucket enqueue/iteration with direct static `Δf=0` recursion and defers `q1` closure until layer advance, fixing the 2-bucket Dial A* closed-on-enqueue suboptimality at net negative tick cost.
- **`0t` `kill_v()` & Dead-End Skip `v{u} = d{u}`**: Eliminates reset overhead and skips leaf dead-ends with zero extra branching.
- **`0t` Hot-Swapped `scan_step` & Tuned Wall-Scan Schedule**: Uses `scan_gap=4, scan_mod=2, mod2_until=270, ep_until=275` with `0t` function rebinding to cut wall-discovery lag.

*(Historical v15 acceptance: 2026-12-16 vanilla C# random 160/160 rounds averaged **1:53.721** / `113.721s`; live request `665` 65 runs **1:49.631**.)*

**Core Mechanics & L0 Physics Floor**

- **L0 audit & omniscient floor**: `singleDrone=1` caps `expand=5` (`8×8` max), goal is `616,448 = 301 × 8×8 × 32 Gold`, `MAX_TREASURE_FACTOR = 301`, each relocation breaks every internal wall independently with `p = 0.002` (~22.1 walls broken over 300 relocations), and `OpDuration = 0.000164610s` (`move / use_item / harvest = 200t = 0.032922s`). The exact omniscient zero-VM pure-action floor is **`96.41s` (`1:36.41`, 2,625.4 moves + 303 actions)**, and online exploration (`+60.6` moves / `+2.00s`) plus unavoidable `gap=1` wall-discovery lag (`+35.9` moves / `+1.18s`) gives a zero-VM online floor near **`99.6s`**. Public ranks `#1=1:35.630`, `#2=1:36.202`, `#3=1:36.436` sit at or below the current-engine omniscient zero-VM floor, followed by a `4.9s` cliff to `#4=1:41.322`.
- **ZeroTick 2-Bucket Dial `A*`**: Grid edges have only two `f`-deltas (`0` toward source, `+2` away), removing all heap, `abs()`, and `g+h` overhead. Sixty-four combined static binders `BIND_XY[src](q0.append, q1.append)` (`0t` scalar writes) bind direction pushers `ny0..ny6 / sy1..sy7 / ex0..ex6 / wx1..wx7` directly to builtin `q0.append` / `q1.append`. Mask-specialized functions `e_u_m()` execute `if v_nb: v_nb = False; p_nb = s_nb_u; ny_y(x_nb)` only on open edges, paired with `0t` `reset_v()`, `0t`/pop `for fn in q0:`, and immediate `if found: return` (eliminating all `q0.pop()` cleanup), expanding only ~17.5 nodes per chest.
- **Unified frontier exploration & O(1) edge admission**: While `goal` is unknown, unsensed frontier cells are temporarily armed with `HF_TBL[f]` and the exact same `ZeroTickA*` runs forward from `pos` toward `(gx, gy)`, guaranteeing the first hit minimizes `dist(pos, f) + manhattan(f, goal)`. Opened walls admit in `O(1)` via `masks[u]` and `SET_X[u](DISPATCH[u][mu])` with zero `prof_thresh` delay.
- **Direct chain walking & zero-alloc wall scan**: 224 static functions `s_u_nb()` execute a fixed `move()` and chain directly into `p{nb}()`. Once all 64 cells are sensed, `scanner` switches to flat-direction `walls_dir[u]` zero-alloc `scan_post(u)` (removing `if not sensed[u]:`, `item[0]` tuple indexing, and `opened == None`), using per-chest precomputed `next_reloc = reloc + SCAN_GAP` (`SCAN_GAP=5, MOD1=0, MOD2=255, EP=260`) and a modulo-free `even_flag` toggle.

**L3 Formal Local Acceptance (2026-12-16)**

- **Fixed seeds `1..30` paired (vs v14 `lb_maze_single.py`)**: `114.747s` → **`110.568s`** (**`30/30` wins**, mean **`-4.180s`**, 95% t-CI `[-4.841, -3.519]s`, best `-8.276s`, worst `-0.753s`, 0 warnings).
- **Holdout seeds `31..60` paired**: **`29/30` wins**, mean **`-4.238s`**, 95% t-CI `[-4.975, -3.501]s` (combined 60 fixed seeds: **`59/60` wins, mean `-4.209s`**).
- **Vanilla `game_leaderboard_random` 160/160 rounds** (60-run `113.245s` `v3_l3_rand60.json` + 100-run `114.006s` `v3_l3_rand100.json` merged): `18,195.286` game seconds total, unbiased mean **`113.721s` (`1:53.721`)**, SD `~10.6s`, SE `~0.84s`, 95% CI `[1:52.07, 1:55.37]`, range `1:34.033–2:25.114`, total wall-clock `10.09s`, `616,448 Gold` every round, 0 failures, 0 warnings, 0 dropped outputs.
- Native `--syntax-only` valid (`62,719` AST nodes `< 100,000`), `micro_audit.py`: 0 HIGH / 0 MEDIUM.

## Eliminated and Unused Approaches

**2026-12-28** · Flood unsensed cells from the goal and arm only frontier cells in that component. Candidate `ad601b035d3e` saved 4.164 and 8.816 s on two and eight Rust pairs. It saved 5.699 s on 1–20 but 0.875 s on 101–120 with interval [−5.170,+3.421]. The holdout mean of 110.836 s missed 107.140 s. Across eight pairs, exploration fell by just 0.5 steps and known paths by 257.125. Reducing only exploration move cost by 5% in baseline seed 6 left exploration at 181 steps but changed known travel from 3,767 to 3,992. Timing alone can confound the 39.525 s gain. Bound wall scans and scalar flood added 0.026 and 6.988 s at stage one. See `.codex/tests/wave3/{mazeFront/flood_opt,mazeCheck/l3}/`.

| Attempted Approach | Live / Simulated Performance | Reason & Applicability | Reference Code |
| --- | --- | --- | --- |
| DFS parent pointers replacing graph shortest paths | Historical short screen 277.846 s vs. bidirectional BFS 184.233 s at the time | Saves compute but walks longer tree paths, ignoring later wall-removal shortcuts | [Legacy Archive](history/) (see version table) |
| Legacy full per-target next-hop table construction | Historical short screen 262.971 s (~14.14 s spent building tables) | Legacy construction too heavy; distinct from incremental pure-`D` table | [Legacy Archive](history/) (see version table) |
| Lazy per-target cached path trees (incl. `single_v1` & L1 `LazyGoalSSSP`) | Historical 226.522 s; `single_v1` 181.4 s; L1 `LazyGoalSSSP` 40-seed model `128.4–130.1s` (VM `25.1–27.6s`) | Wall openings trigger multi-target subtree relaxations (~17t/node in BFS vs 4t/pair in APSP or `ZeroTickA*`) | [Legacy Archive](history/) · `.codex/tmp/subagent_wave4/maze_single/` |
| Generic list-based `Bidir UltraBFS`, `ChordHub` (1-endpoint-per-chord hubs), `FastAPSP+DirectN` | L1 40-seed exact tick model: `Bidir UltraBFS` `121.6s` (VM `19.3s`), `ChordHub` `117.9s` (VM `15.8s`), `FastAPSP+DirectN` `117.8s` (VM `15.6s`), all slower than `ZeroTickA*` `110.6s` | Generic list/dict indexing and hub update overhead exceed mask-specialized `ZeroTickA*` | `.codex/tmp/subagent_wave4/maze_single/` |
| Mask-specialized `ZeroTickUniBFS`, `ZeroTickBidirBFS`, and LIFO `ZeroTickA*` | L1 40-seed model: `ZeroTickBidirBFS` `115.5s` (VM `14.0s`), `ZeroTickUniBFS` `112.0s` (VM `10.5s`), LIFO `ZeroTickA*` `112.4s` (VM `10.1s`), all slower than FIFO `ZeroTickA*` `110.6s` | Bidirectional layer-swap + reversal overhead offsets fewer nodes; LIFO `while q0: q0.pop()` adds +2t/node; blind BFS expands 27–31 nodes vs 17.5 in `A*` | `.codex/tmp/subagent_wave4/maze_single/` |
| Generic A* or straight-line greedy (incl. generic 2-bucket A* & hybrid optimistic A*) | Historical A* 303.261 s; generic 2-bucket A* `151.0s` (45 s interpreter); hybrid `124.6~125.0s` | Generic A* without static mask specialization and `0t` direction binding incurs excessive interpreter overhead (superseded by v15 `ZeroTickA*`) | Reproducible from legacy builds |
| `D+H` synced first-hop table (`single_v15`) & unrolled `Q0..Q3` adjacency | `single_v15` seeds 1..12 `117.787s` (+1.015 s slower than v14); `Q0..Q3` `123.2s` slower than `adj` 2-tuple unpacking `121.4s` | `H`-table init and update cost (+4.3 s) exceeds neighbor-lookup savings (-3.3 s) | Reproducible from v14 |
| Shrinking maze size, start-tile rerolling, & mid-run early bailout (`k=10..50`) | `N=2..7` pure-action floors `119.4–411.8s` far slower than `8×8` (`96.41s`); 600-maze omniscient sim shows optimal `k=50` bailout saves at most `-0.29s` (`96.80→96.51s`), `k=10..30` neutral/worse | `8×8` is uniquely action-optimal; cumulative broken walls make mid-run resets nearly zero net gain | Theory & offline sim, `.codex/tmp/subagent_wave4/maze_single/` |
| Vehn single-base flow field + LCA path-suffix cancellation (`BASE=(4,4)`) | 8×8, 301 chests (30-round exact sim): `3,086.8` moves (+`453.9` over omniscient) + 126-step upfront DFS = `115.71s` pure actions | Single-base shortest-path tree misses cross-branch shortcuts after wall breaks and stalls upfront | [20261204_ref_vehn_single_base_lca.py](history/20261204_ref_vehn_single_base_lca.py) |
| Retaining up to 6 shortcuts from chest 35 / degree-2 corridor contraction / bitmask wall table & unrolled distance loop | 6 shortcuts slower by `3.564s`; fastest corridor sprint slower by `0.978s`; others eliminated at 2–6 seeds | Shortcut caps and corridor-split maintenance lose net time vs direct static specialization | `.codex/tests/a-maze-single/`, `.codex/tmp/maze-single-w46/` |

## Historical Official Versions

Ordered by first commit date; archives contain the corresponding source code. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without category are labeled "Version Note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Imported TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial update of selected leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-25 | Unrecorded | Imported external single-drone maze candidate | [20260425_v03_61737dfd.py](history/20260425_v03_61737dfd.py) |
| 2026-04-26 | Unrecorded | Optimized single-maze DFS/BFS pathfinding | [20260426_v04_f39a443c.py](history/20260426_v04_f39a443c.py) |
| 2026-04-26 | Unrecorded | Reused single-drone maze pathfinding buffers | [20260426_v05_c9a03253.py](history/20260426_v05_c9a03253.py) |
| 2026-04-26 | Unrecorded | Improved single-drone maze bidirectional pathfinding | [20260426_v06_e4daa3e8.py](history/20260426_v06_e4daa3e8.py) |
| 2026-05-31 | Version Note 2m43.788s | Refactor: consolidated leaderboard script sources of truth | [20260531_v07_2m43.788s_0224fb21.py](history/20260531_v07_2m43.788s_0224fb21.py) |
| 2026-06-09 | Version Note 2m43.788s | Reduced path checks in single-drone maze | [20260609_v08_2m43.788s_087d0ad9.py](history/20260609_v08_2m43.788s_087d0ad9.py) |
| 2026-06-09 | Version Note 2m43.788s | Removed diagnostic counters from single-drone maze | [20260609_v09_2m43.788s_df88665c.py](history/20260609_v09_2m43.788s_df88665c.py) |
| 2026-10-27 | 2:25.112 (2026-10-26, official full 50 rounds, request 84). | Imported seven live-ranked strategies and recorded full statistics | [20261027_v10_2m25.112s_9d2d3c31.py](history/20261027_v10_2m25.112s_9d2d3c31.py) |
| 2026-11-07 | 2:06.355 (2026-11-03, official full 57 rounds, request 258); local seed 1 128.237 s, seeds 1..12 mean 124.554 s. | 8×8 full-graph DFS table build, start-tile wall probing, and symmetric incremental routing | [20261107_v11_2m06.355s_d30b5f5.py](history/20261107_v11_2m06.355s_d30b5f5.py) |
| 2026-11-25 | Live account 1:59.281 (request 572, 61 rounds); local game random 1:59.513 (61/61, 7290.275 game seconds) | Online explore-while-collecting, incremental distance table, and low-frequency rescan | [Old Online-Explore Build](history/20261125_v12_sim_1m59.513s_f718ae01.py) |
| 2026-12-05 | Local game random 1:57.044 (62/62, 7256.744 game seconds) | Static per-cell neighbor selection functions and upfront unpacking of target distance row | [Old Static-Neighbor Build](history/20261205_v13_sim_1m57.044s_0fe9371.py) |
| 2026-12-09 | Live account 1:56.450 (request 629, 62 rounds, #20); local game random 1:56.060 (63/63, 7311.780 game seconds) | Insertion-ordered direction wall table and closure-based scanning (incremental `D` table) | [Old Ordered-Wall Build](history/20261209_v14_1m56.060s_c64f64d.py) |
| 2026-12-16 | Local game random 1:53.721 (160/160, 18195.286 game seconds); fixed seeds 1–60 paired 59/60 wins (mean -4.209 s) | ZeroTick 2-Bucket Dial `A*` + 64-entry `BIND_XY` + direct chain walking & flat zero-alloc `scan_post` | [Current Script](../../scripts/lb_maze_single.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Further compress the remaining ~6–7 s interpreter cost in the `ZeroTickA*` kernel: investigate parent-omitting directed mask expansion (skipping the already-visited incoming edge on every expanded node) or higher-value wall-probe prioritization to push closer toward `#4 (1:41.322)`.
- Run full live verification upon user authorization to refresh the Steam record (currently v14 at `1:56.450`).

Record mechanisms, budgets, confidence levels, and stopping criteria for new directions per the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination); write new results back to this page and the research state JSON.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

On 8×8 each chest pays 2,048 and 301 meet the target exactly. Compare reuse and rebuilds using known edges and observable updates. Check decisions under identical observations. Hidden openings cannot enter the known graph.
