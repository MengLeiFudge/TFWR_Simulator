# Maze · Multi-Drone (`lb_maze`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_maze` · `Core:c40433ef7f29` · **gold ≥ 9,863,168** · No single-drone restriction · Full unlocks · Starting stock weird_substance=1000000000, power=1000000000

**Only L0.3 is open.** L=0.427 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥0.427 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** At width 32 each credit is at most 32768, requiring 301. Width 31 needs 321. Credit precedes relocation. Four concurrent width-16 mazes each require 301 credits with eight workers. Compare slowest-zone arrivals against all 32 racing in one maze. No duplicate payment on cancellation.

Evidence · World 174–209,3000–3075,3161–3169 · Execution 1667–1693. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Global pursuit versus local service.** Sixteen disjoint size-8 mazes with 301 credits each equal 301 size-32 credits. Use two drones per zone, one credit per chest, and approach only observable targets. Assume 35 deployment, 126 survey, 63 first-search and 301 payment actions plus 60000 control ticks on the slowest lane. Its time is (825+300d)×0.032922 s, or 96.30/116.05 s for 7/9 moves per relocation. On a 64-node chain two stationary centers cost at least 512 total distance. Excluding the old chest where one drone stands leaves a mean of at least 512/63 under uniform demand. Seven is unsafe as a guarantee. Resolve isolation, ownership, wall updates and the maximum across 16 zones together (World 3028–3171).

**Internal comparison (28.565 s simulated reference).** Subtracting 825 actions leaves only 0.142 moves per relocation. Drop this deployment budget. World 1641–1655 and 3131–3171 expose only the current chest, so use callback time for coverage. With one full maze, conditionally uniform relocations and ordinary movement, 32 centers cover at most 32, 160, 416 and 800 cells within radii 0–3 even without walls. Subtracting each capacity from 1023 candidates and summing gives mean distance at least 2684/1023. Including the 200-operation callback, 300 relocations take at least 35.78 s in this model. Investigate first-chest resets and separate mazes. This excludes only that family.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L173,209,2988,3028,3098,3167](../../../local_simulator/headless/Native/World.cs#L173) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

The initial chest uses Next(Count−1) over a randomized DFS backtrack list. Relocation samples inside the maze excluding the old cell. Gold precedes the 200-op relocation. Even cells attempt openings at threshold 0.002 per direction. Unobserved openings remain hidden.

Track each drone’s last observed target and edges. For two arrivals on one chest, check the second call’s result, latency and stock debit in commit order. Creation plus 300 full-size relocations at 1,024 cost 308,224 substance. Include parallel smaller mazes.

Source lines · World 174–209,3000–3075,3090–3106,3161–3169 · Execution 1667–1693

**Conditional check.** Size 31 alone requires 321 payouts. Four size-16 mazes with 301 each meet the goal exactly. Each has a local chain of 300 relocations like the full maze. Compare crew splits and the slowest arrival.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Plant a bush and use substance to start. World 84–223, 3000–3075 and Execution 1667–1718 pay 32s² per chest or relocation, s bounded by side length. Credit precedes the 200-operation relocation callback and survives cancellation. No duplicate credit or underground chest. Require 301 credits plus planting and building. Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 303 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. Half-open 200-operation windows permit one submission per slot. Replacement costs a spawn delay. Clearing destroys siblings and costs another window. Even granting free forks the first five windows hold at most 1+2+4+8+16 submissions, then 32 each. Waive the last window. At 164610 ns per operation, 2600 ticks give L=0.427 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-23, upgraded to **V3.3 (`B=205` `5×41` `[5×8,4,3,2,1]` disjoint boundary stations + deadlock-free `wait-change` protocol)**: 100-seed Rust stress passed **100/100 with zero deadlocks** averaging **0:28.565** (`28.565s`, range `25.735–32.066s`); paired Rust 40-seed improved `29.306s → 28.347s` (**−0.959s**, 40/40 zero deadlocks), and paired native C# 4-seed improved `30.276s → 29.402s` (**−0.874s**, 4/4 faster, zero deadlocks), totaling **144/144 zero-deadlock runs**; exact native AST is **`38,172 / 100,000`**, zero function-object checks. Latest live record is **0:29.447 (Steam #3)**, queued for live refresh. [Current Script](../../scripts/lb_maze.py) · [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

*(Prior baseline: 41t `P10/G10/H10/F2`, `0:29.432` sim / `0:29.447` live #3.)*

**41t Common-Periodic-Calendar Protocol (`P10/G10/H10/F2`)**

- Eliminates single-slot Weird-Substance rotation rings that stalled whenever a planter stepped off post. All 32 drones lock onto a shared **41-tick periodic schedule** via exact static `delay`/`pass` padding (±0t drift).
- **Roles & Geometry**: 10 planter/spawner pairs (`P10/G10`), 10 clearers (`H10`), and 2 dedicated treasure chasers (`F2`, covering high closed-wall-cost sectors); perimeter stations sit 5 and 8 tiles from the corners with parallel `keep`-set setup and cached enum constants.
- **Stall-Free Handoff & Open-Window Return**: When any planter leaves to collect an adjacent treasure, the next planter on the 41t calendar plants normally with zero stall; spawners fire 3t after same-tile planting; returning chasers step back only during exact empty-ground windows between scheduled spawns (`if not measure(): move(back)`) and realign modulo 41t.

**L3 Formal Local Acceptance, 2026-12-16**

- **Fixed 8-seed (`1..8`) matched pairing (`pair_report.py`)**: prior `37.595 s` → new **`30.039 s`** (**8/8 faster**, mean diff **`-7.5565 s`**, `95% t-CI: [-8.9695 s, -6.1435 s]`, best `-10.6664 s`, worst `-5.1775 s`, 0 failures, 0 warnings).
- **Default `game_leaderboard_random` 30-run sampling (`session.py`)**: 30/30 completed, `882.958 s` total, mean **`29.432 s` (`0:29.432`)**, `SD = 1.236 s`, `SE = 0.226 s`, 95% CI **`29.432 ± 0.462 s`** (range `27.326–32.300 s`), wall clock `94.53 s` (20 workers), 0 failures, 0 warnings, 0 dropped outputs.
- Passed C# `--syntax-only` with `28,186` Python AST nodes. Receipts: `.codex/tmp/astra_maze_paradigm/{v3_final_s1_8,l3_rand30}.json`.

## Eliminated and Unused Approaches

**2026-12-28** · Dispersed corners. At the same 205-tick schedule the 22 stations eliminated 12 shared neighbors. Across 260,000 static samples reachable coverage rose from 4.95846% to 5.02038%, but blocked cases rose from 0.81885% to 5.83269%. Deployment cost another 0.155 s. With 4300 ticks for startup and exit, T=27.425 requires at most 23.256 nonwalking ticks per maze. Both Rust pairs lost, 28.867→31.925 s, stopping after 1.55 wall seconds. Static coverage alone cannot explain dynamic costs. See .codex/tests/wave5/mazeCross.

| Attempted Approach | Live / Simulated Performance | Reason & Applicability | Reference Code |
| --- | --- | --- | --- |
| 32×32 shared maze with unique ownership & dynamic stations | Unique-coverage official 127.169105 s; parallel-branch representative 115.858938 s | Real chain of exploring, stationing, responding, and returning remained slower than independent small mazes | [20261029_rejected_branch_team_team.py](history/20261029_rejected_branch_team_team.py) |
| 16 mazes with dual-drone continuous patrol / explore-collect split | Full 180.071982 / 198.939086 s | Duplicate exploration, navigation, and coordination costs exceed single-writer small mazes | [20261030_rejected_explorer_collector.py](history/20261030_rejected_explorer_collector.py) |
| Gen-2 on-demand BFS and reverse target cache | Full 90.232782 / 102.031204 s | Repeated rebuild and maintenance costs did not outweigh full-table gains | [20261028_rejected_lazy_final_generation.py](history/20261028_rejected_lazy_final_generation.py) |
| Deferred wall probing, en-route wall probing | Full 86.832763 / 89.726442 s vs. baseline 85.117033 s | Fewer probes caused longer detours, or slight move savings triggered much heavier planning | [20261028_rejected_demand_scan.py](history/20261028_rejected_demand_scan.py) |
| Fixed stations / global recentering geometry & cooperative big-maze oracle lower bounds | Under zero-cost mapping/planning, 32×32 Voronoi oracle `53.5s`, `4×(16×16, 8 drones)` oracle `57.8s`; implemented `multi_race` 1024-tile BFS took ~35k ticks (~6s each) | Even with zero mapping/interpreter cost, a 301-relocation cooperative big-maze lower bound is far slower than pipelined rebuilding (`38.8s`); splitting into `K` small mazes decays hit×throughput by `1/K` | [20261026_rejected_parallel_stations.py](history/20261026_rejected_parallel_stations.py) |
| Pure polling, missed-tile map patching, capacity-fallback serial wait | Historical requests 124/126/127/132 aborted or failed | Wait dependencies across missed nodes and unspawned regions did not close; later fixed via boundary-tree patching | [20261026_rejected_single_owner_root_overflow.py](history/20261026_rejected_single_owner_root_overflow.py) |
| Re-harvesting the same treasure during settlement window | Not adopted | Violates intended game mechanics; each maze treasure is harvested normally at most once | Mechanism check, no candidate code |
| brigante91 single 32×32, 32 stations, dynamic wall/root tree (incl. 16-pass throttle) | Both original and 16-pass variant hit 15 s wall-clock limit without finishing | Idle loops spammed `measure()` (2.68M calls); no valid full result | Reproducible from commit `0c48d1ba28758138b138ca407888589d68703288` |
| Pipelined rebuild ratio sweep (`P=7..10`, `H_DO_D1=True`, `d=2`, harvest-grass-first, work-stealing) | seeds 1..4 mean: `P7_H7_F11` `39.97s`, `P8_H8_F8` `38.53s`, `P8_H9_F7` `38.54s`, `P9_H10_F4` `38.59s`, `P10_H10_F2` `40.49s`; `H_DO_D1=True` `41.93s`; work-stealing `v10` desynced and hit `api_call_limit` | `P=9, H=9, F=5` balances 9-way pipeline throughput with zero-cooldown corner sniping; miss-clearers doing `d=1` trigger 400t cooldown (+3.9s slower); `d=2` probing costs ~726t/chest (slower than rebuild); lockless stealing causes double-plant desync | Same-structure parameter variants reproducible by editing `P/H/F` in `lb_maze.py` |

### Corner and Second-Outer-Ring Station Ablation

Sampled two batches of 307,200 mazes each using the 32×32 random-DFS generator from `Native/World.cs`. The model preserves uniform starting tiles, DFS leaf eligibility, and excluding the final leaf during selection, with RNG independent of the game. Batch 1 selected stations; batch 2 evaluated the hit rates below. A uniform distribution would yield 300 hits per tile. `Open d=1` counts only adjacent tiles connected to the station by an open passage.

| Station | `d=0` Hits | Open `d=1` Added Hits | `d=0` Weight | `d≤1` Total Weight |
| --- | ---: | ---: | ---: | ---: |
| `(0,0)` | 842 | 356 | 2.8067× | 3.9933× |
| `(31,0)` | 913 | 354 | 3.0433× | 4.2233× |
| `(0,31)` | 922 | 340 | 3.0733× | 4.2067× |
| `(31,31)` | 855 | 374 | 2.8500× | 4.0967× |
| `sym(1,1)` 4-tile mean | 376.25 | 136.75 | 1.2542× | 1.7100× |
| Old 5th sniper `(4,4)` | 302 | 277 | 1.0067× | 1.9300× |
| New 5th sniper `(5,1)` | 344 | 262 | 1.1467× | 2.0200× |

Excluding corner-adjacent tiles and the four `sym(1,1)` tiles leaves 112 second-outer-ring tiles averaging `330.732` `d=0` hits (`1.1024×`), which is `10.82%` higher than the old 14 interior stations' `298.429` hits. The 8 orthogonal neighbors of the corners each hit `156–199` times, mean `178.750` (`0.5958×`); corner snipers can collect these via open edges. On identical second-outer-ring stations, disabling corner `d=1` slowed each round by `3.783s` on average, paired 95% CI `[3.246, 4.319]s`.

Vanilla leaderboard initial conditions, fixed seeds `1..8`, `8/8` completed with 0 warnings per group. Deltas in the table are candidate minus current configuration; CIs are two-sided Student-t intervals. Layouts and per-round receipts are in `.codex/tmp/maze/track-c-layouts.json` and `track-c-screen-*.json`.

| Stations / Roles | Mean (s) | SD (s) | 95% CI (s) | Paired Delta & 95% CI (s) | Wall-Clock (s) |
| --- | ---: | ---: | --- | --- | ---: |
| Original config `P9 H9 F5` | 39.073 | 1.692 | [37.658, 40.487] | — | 46.690 |
| Original stations, corners `d=0` only | 43.219 | 2.344 | [41.260, 45.179] | +4.147 [3.287, 5.007] | 72.390 |
| Second-outer ring, corners `d≤1` | 37.856 | 1.525 | [36.581, 39.131] | −1.217 [−2.707, 0.274] | 62.540 |
| Second-outer ring, corners `d=0` only | 41.639 | 1.996 | [39.970, 43.308] | +2.566 [0.860, 4.273] | 72.880 |
| Corners to pipeline, `sym(1,1)` sniping | 41.046 | 1.897 | [39.460, 42.632] | +1.973 [0.192, 3.754] | 52.640 |
| Second-outer ring `P8 H9 F7` | 38.289 | 1.421 | [37.100, 39.477] | −0.784 [−2.083, 0.515] | 41.490 |
| Second-outer ring `P9 H8 F6` | 40.162 | 1.445 | [38.954, 41.370] | +1.090 [−0.295, 2.475] | 43.930 |
| Second-outer ring `P10 H8 F4` | 42.748 | 1.451 | [41.534, 43.961] | +3.675 [2.313, 5.037] | 58.220 |

The fastest layout kept `P9 H9 F5` and moved the 14 interior stations and the 5th sniper onto the second-outer ring. Maximum wrap-around deployment distance dropped from 16 to 8 steps, and mobile sniper footprints remained mutually disjoint and clear of other stations. In the holdout sample, the 14 new stations averaged `337.286` in-place hits. Total in-place hits rose from `9,517` to `10,103`, and total hits including open adjacent cells rose from `11,218` to `11,789`.

### Staggered Handoff and Expanded Adjacent-Cell Sniping

Vanilla leaderboard initial conditions, fixed seeds `1..8`. Deltas are candidate minus `a9965b0` on identical seeds; CIs are two-sided Student-t intervals. Completed groups had 0 warnings and 0 dropped outputs; incomplete groups hit the 70 game-second cap and show completion rate only. Sources and receipts are stored in `.codex/tests/maze/` and `.codex/tmp/maze/` as `handoff_*.py` and `track-c-screen-handoff-*.json`.

| Approach | Completed | Mean (s) | SD (s) | 95% CI (s) | Paired Delta & 95% CI (s) | Wall-Clock (s) |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| `a9965b0` baseline | 8/8 | 37.856 | 1.525 | [36.581, 39.131] | — | 33.680 |
| A: Absolute-clock fixed slots | 0/8 | — | — | — | — | 13.070 |
| A: Relative primary/backup clearing windows | 0/8 | — | — | — | — | 21.590 |
| A: Miss backup 20t, adj 235t, spawner +2 `pass` | 8/8 | 37.615 | 1.367 | [36.472, 38.759] | −0.241 [−0.458, −0.023] | 37.170 |
| A: Miss backup 8t, adj 222t, spawner +1 `pass` | 8/8 | 37.629 | 1.346 | [36.504, 38.754] | −0.227 [−0.505, 0.050] | 40.670 |
| A: Miss backup 20t, adj 225t, original spawner path | 8/8 | 37.574 | 1.418 | [36.389, 38.760] | −0.282 [−0.511, −0.053] | 47.200 |
| A: Miss backup 50t, adj 225t, spawner +1 `pass` | 8/8 | 37.840 | 1.357 | [36.706, 38.975] | −0.016 [−0.230, 0.199] | 46.190 |
| A: Fixed fallback replacing one clearer's rotation loop | 8/8 | 38.030 | 1.514 | [36.764, 39.296] | +0.174 [−0.039, 0.387] | 41.940 |
| A: Fixed fallback preserving original clearer main path | 8/8 | 37.595 | 1.336 | [36.478, 38.712] | −0.261 [−0.564, 0.042] | 39.650 |
| A: Return-blocked converted to lingering clearer | 8/8 | 37.616 | 1.420 | [36.429, 38.803] | −0.240 [−0.469, −0.011] | 41.780 |
| B: Primary/backup window `P9 H9 F5` | 0/8 | — | — | — | — | 21.470 |
| B: Primary/backup window `P10 H10 F2` | 0/8 | — | — | — | — | 22.150 |
| B: Primary/backup window `P8 H8 F8` | 0/8 | — | — | — | — | 23.280 |
| B: Clearer backup `P9 H9 F5` | 8/8 | 47.242 | 1.632 | [45.878, 48.606] | +9.386 [8.359, 10.413] | 39.830 |
| B: Clearer backup `P10 H10 F2` | 8/8 | 49.915 | 1.632 | [48.551, 51.279] | +12.059 [10.661, 13.457] | 47.480 |
| B: Clearer backup `P8 H8 F8` | 8/8 | 44.934 | 1.658 | [43.547, 46.320] | +7.078 [6.042, 8.113] | 42.160 |
| B: Miss-priority `P9 H9 F5` | 8/8 | 43.423 | 1.296 | [42.339, 44.506] | +5.567 [4.614, 6.519] | 43.290 |
| B: Miss-priority `P10 H10 F2` | 8/8 | 45.141 | 1.601 | [43.803, 46.480] | +7.285 [6.143, 8.428] | 46.560 |
| B: Miss-priority `P8 H8 F8` | 8/8 | 42.230 | 1.706 | [40.804, 43.657] | +4.374 [3.160, 5.588] | 40.830 |

- **Planting handoff.** While `get_time()` itself costs 0 ticks, slot arithmetic, branching, and observation all incur cost. Absolute-clock fixed slots and relative clearing windows built only 62 and 168 mazes respectively during the first 4 game seconds on seed 1 vs. 748 for baseline. Probes replacing only planting scheduling built 125 mazes; replacing only clearing scheduling built 320 mazes. Synthetic windows compressed no stage and exceeded the round budget.
- **Clearing handoff.** Completing variants of A retained single planting/spawning rotation. Backup drones identify the current generation from Weird Substance inventory and stagger priority by turn—short waits on misses, longer waits inside coverage. Before clearing, they re-verify that a maze exists and inventory still matches the current generation. After adjacent-cell collection, snipers only attempt to walk back to post, waiting on subsequent gaps if walled off, with no clearing action along the return path.
- **Expanded adjacent cells.** All three station sets had zero geometric coverage overlap. After selecting stations on training data, holdout in-place plus open-adjacent coverage rose from `3.838%` to `4.831%` (14 mobile stations), `4.523%` (12), and `5.121%` (16). Actual adjacent hits pay a 200t walk upfront and pull clearers off post. Taking `P9 H9 F5` as an example, the clearer-backup variant dropped mazes built in the first 4 game seconds of seed 1 from 748 to 472, and treasure collections from 29 to 26. Letting primary clearers prioritize misses recovered part of the loss, but the fastest still lagged by 4.374 s. Phase B missed the gain threshold, and Phase C's all-mobile layout only underwent independent distribution modeling without game simulation.

The fixed fallback keeps one clearer stationed in place. It re-reads Weird Substance inventory at intervals of at least 500t and clears only when the same generation persists. A re-read may land in the first interval after a generation flip, requiring two intervals in the worst case. Under fault injection with all five snipers disabled, the first 2 game seconds of seed 1 spawned 235 mazes and the fixed fallback cleared 3 mazes lasting over 500t. A normal trace spawned 329 mazes, cleared 328, left one active maze at finish, and performed 2 harvests on empty grass. Across both traces, every maze spawn was preceded by exactly one successful bush plant with zero rebuilds over active mazes. Traces and summaries are in `.codex/tmp/maze/*watch2*invariants*`.

An intermediate version using only the five snipers as clearing backups completed 197/197 rounds under default random totaling 7,235.430739 game seconds, 0 failures, 0 warnings, 0 dropped outputs: mean 36.728075 s, SD 1.633288 s, standard 95% CI `[36.499, 36.958]s`, stopping-adjusted `[36.209967, 37.246182]s`, wall-clock 864.591 s to reach 7,200 game seconds. Because it lacked a fixed fallback when all five snipers were off post, it was not shortlisted for release. Receipt: `.codex/tmp/maze/track-c-accept-handoff-a-rescue0.json`.

## Historical Official Versions

Ordered by first commit date; archives contain the corresponding source code. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without category are labeled "Version Note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Version Note 21m12.142s | Imported TFWR_Simulator | [20260418_v01_21m12.142s_5bf0cea6.py](history/20260418_v01_21m12.142s_5bf0cea6.py) |
| 2026-04-24 | Version Note 21m12.142s | Chore: organized leaderboard strategy scripts and iteration rules | [20260424_v02_21m12.142s_8deede45.py](history/20260424_v02_21m12.142s_8deede45.py) |
| 2026-04-26 | Unrecorded | Cleaned up legacy maze routes and refreshed leaderboard record | [20260426_v03_8f27104f.py](history/20260426_v03_8f27104f.py) |
| 2026-04-26 | Unrecorded | Chore: recorded multi-drone maze stage-timing probes | [20260426_v04_0fb4b97b.py](history/20260426_v04_0fb4b97b.py) |
| 2026-04-26 | Unrecorded | Reduced dynamic wall refreshes in multi-drone maze | [20260426_v05_90daee2a.py](history/20260426_v05_90daee2a.py) |
| 2026-05-31 | Version Note 1m49.837s | Refactor: consolidated leaderboard script sources of truth | [20260531_v06_1m49.837s_0224fb21.py](history/20260531_v06_1m49.837s_0224fb21.py) |
| 2026-06-08 | Version Note 1m43.336s | Updated dynamic responsibility-zone maze strategy | [20260608_v07_1m43.336s_64210144.py](history/20260608_v07_1m43.336s_64210144.py) |
| 2026-06-09 | Version Note 1m43.336s | Removed diagnostic counters from multi-drone maze | [20260609_v08_1m43.336s_c50bc4a4.py](history/20260609_v08_1m43.336s_c50bc4a4.py) |
| 2026-10-27 | 2:07.169 (official full stats 57 rounds); local seed 1 122.617166 s, short 2-round 124.6955 s. | Full maze coverage with unique treasure collection; completed official stats | [20261027_v09_2m07.169s_efc2b6b5.py](history/20261027_v09_2m07.169s_efc2b6b5.py) |
| 2026-10-29 | 1:27.674 (official full stats 83 rounds); local seed 1 87.650051 s, short 2-round 89.290 s. | Adopted independent small mazes with dynamic target progression | [20261029_v10_1m27.674s_ba9f99c1.py](history/20261029_v10_1m27.674s_ba9f99c1.py) |
| 2026-10-29 | 1:26.969 (official full stats 83 rounds, request155); local seed 1 85.117033 s, short 8-round 86.494625 s. | Symmetric maze table construction and ported single-drone incremental routing | [20261029_v11_1m26.969s_997625ae.py](history/20261029_v11_1m26.969s_997625ae.py) |
| 2026-11-09 | 1:26.965 (previous live 83 rounds); this build seed 1 sim 1:24.744 (3-seed mean 1:26.387, seeds 1..6 mean 1:26.661). | 32 independent small mazes with symmetric table build + global Gold threshold finish | [20261109_v12_1m24.744s_45bb434.py](history/20261109_v12_1m24.744s_45bb434.py) |
| 2026-11-25 | Live 0:38.713 (186 rounds, request 580), Sim 0:38.823 | 32×32 pipelined rebuilding and stationary treasure collection | [Archived Script](history/20261125_v13_sim_38.823s_f718ae0.py) |
| 2026-12-01 | Sim 0:37.017 (195 rounds) | Migrated stations to second-outer ring, retained corner adjacent sniping | [Archived Script](history/20261201_v14_sim_37.017s_a9965b0.py) |
| 2026-12-01 | Sim 0:36.538 (198 rounds), Live 0:36.658 (#6, 197 rounds, request 634) | Added staggered clearing and fixed fallback; return-to-post moves only | [Archived Script](history/20261204_v15_sim_36.538s_e343922c.py) |
| 2026-12-16 | Sim 0:29.432 (30 random rounds, 8-seed paired -7.56 s) | 41t common-periodic-calendar protocol (`P10/G10/H10/F2`), eliminating ring stalls | [Current Script](../../scripts/lb_maze.py) |

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

On 32×32 each chest pays 32,768 and 301 meet the target. Compare rebuilds, relocations and adaptive switching using separate initial and later placement laws. Charge failed returns and rebuild intervals. Never double-collect or multiply the chest delay by every drone.
