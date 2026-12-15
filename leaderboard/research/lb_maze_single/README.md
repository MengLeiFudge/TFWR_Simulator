# Maze · Single-Drone (`lb_maze_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

The current script averages **1:56.060** in full random simulation. On 2026-12-13, request `629` completed 62 rounds in 19.822 s wall-clock with a live mean of **1:56.450 (Steam #20)**, faster than the previous account record of **1:58.532** by 2.082 s. [Current Script](../../scripts/lb_maze_single.py) · [Public Snapshot](../../status_snapshot.md)

The 8×8 maze is still built from `(0,0)` and explored online. `in_d` tracks tiles already entered into the distance table, while `sensed` tracks tiles whose four neighbors have been probed. Newly discovered reachable leaf tiles are incorporated into `D`, and shortest distances are maintained via incremental updates whenever walls open.

Each grid cell uses a static function to pick the next neighbor and emit a fixed-direction `move()`. Upon starting a path segment, the target's distance row is unpacked into local variables; if newly opened walls alter distances, it is re-unpacked and rerouted as needed.

The wall table stores direction indices in probe order, removing the corresponding direction from both adjacent cells once a wall opens. `scan_cell_walls` accesses the solver's wall and distance tables directly via closure. The same cell may be rescanned every 6 chests, en-route checks run every 2 chests, and scanning stops starting at chest 255. Newly opened walls enter incremental updates only when `rem_boxes * (D[p][q] - 1) >= 150`. Each round completes 300 relocations plus one final harvest, settling 616,448 Gold.

In C# fixed-seed 1–30 pairing, runtime dropped from **114.834 s to 114.747 s**, faster on 30/30 seeds with an average saving of 0.087 s and 95% CI [0.084, 0.091] s. Per-round move counts were identical, averaging 2687.33 steps. Pure VM time fell from 15.177 to 15.084 s while lightweight API cost edged up from 1.209 to 1.215 s. Baseline and candidate wall-clock times were 1.41 s and 1.44 s respectively.

On 2026-12-09, vanilla `game_leaderboard_random` completed **63/63 rounds**, totaling 7311.780 game seconds, mean **116.060 s**, SD 10.960 s, stopping-adjusted 95% CI [110.456, 121.664] s, range 96.706–152.750 s, wall-clock 2.97 s. Every round settled 616,448 Gold with zero failures, zero warnings, zero dropped outputs, and 19,433 native AST nodes. Per-round receipts and screening logs are stored in `.codex/tmp/maze-single-w46/`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason & Applicability | Reference Code |
| --- | --- | --- | --- |
| DFS parent pointers replacing graph shortest paths | Historical short screen 277.846 s vs. bidirectional BFS 184.233 s at the time | Saves compute but walks longer tree paths, ignoring later wall-removal shortcuts | [Legacy Archive](history/) (see version table) |
| Legacy full per-target next-hop table construction | Historical short screen 262.971 s (~14.14 s spent building tables) | Legacy construction too heavy; distinct from current incremental pure-`D` table | [Legacy Archive](history/) (see version table) |
| Lazy per-target cached path trees (incl. new `single_v1`) | Historical short screen 226.522 s; new `single_v1` 181.4 s (65.5 s interpreter) | Each opened wall invalidates many cached trees; rebuild cost far exceeds incremental APSP | [Legacy Archive](history/) |
| A* or straight-line greedy (incl. 2-bucket grid A* & hybrid optimistic A*) | Historical A* 303.261 s; new 2-bucket A* `151.0s` (2,784 steps / 45 s interpreter); unseen-target optimistic A*+APSP `124.6~125.0s` | Per-chest independent search costs >4× the interpreter overhead of incremental `D`; hybrid saves only ~23 steps while adding +3.9 s interpreter cost | Same-framework variants reproducible from `lb_maze_single.py` |
| `D+H` synced first-hop table (`single_v15`) & unrolled `Q0..Q3` adjacency | `single_v15` seeds 1..12 mean `117.787s` (+1.015 s slower than `v14`); `Q0..Q3` unroll `123.2s` slower than `adj` tuple unpacking `121.4s` | `H`-table init and incremental update cost (+4.3 s) exceeds neighbor-lookup savings (-3.3 s); multi-array indexing is slower than 2-tuple unpacking | Same-framework variants reproducible from `lb_maze_single.py` |
| Denser/sparser en-route probing & start-tile-only probing | seeds 1..12: `v16` (every-chest probe + pruning) `119.488s` (saves only 18.5 steps while adding +3.33 s interpreter); start-tile-only `119.98~120.70s`; sparser `m3/m4` `117.07~118.19s` | `scan_gap=6, prof_thresh=150, path_scan_mod=2, stop_scan=255` is the empirically optimal balance point | [20261028_rejected_path_scan_path_scan.py](history/20261028_rejected_path_scan_path_scan.py) |
| Shrinking maze size & rerolling center degree at start | 8×8 is uniquely action-optimal (301×2048=616,448); rerolling center `deg=3` lowers initial mean distance only `16.25→15.81` (7.3% probability) | Smaller mazes strictly increase total steps + relocations; reroll gains cannot offset overhead | Theory & offline sampling, no candidate code |
| Vehn single-base flow field + LCA path-suffix cancellation (`BASE=(4,4)`) | 8×8, 301 chests (30-round exact offline sim): pure path `3,086.8` steps (+`453.9` steps / `+14.94s` over omniscient APSP `2,632.9`) + initial full-scan DFS `126` steps (`+4.15s`) = `115.71s` pure actions (excluding interpreter, already near current `116.07s` total) | Three hard flaws: (1) once relocations open walls at `p=0.002` creating cycles, a single-base shortest-path tree misses cross-branch shortcuts bypassing `BASE` (+`453.9` steps); (2) 126-step upfront full-graph DFS stall; (3) original demo used legacy `Items.Fertilizer` and `move()`+`move(OPP)` (400t instead of 1t `can_move`). However, its **pure-tree $O(V)$ single-base flow field + LCA cancellation** may be useful during early low-cycle phases or with multiple anchors to cut interpreter cost | [20261204_ref_vehn_single_base_lca.py](history/20261204_ref_vehn_single_base_lca.py) |
| Retaining up to 6 explicit shortcuts starting at chest 35 | Fixed 30-seed offline mean 119.732 s, **3.564 s** slower than current baseline 116.168 s | Update cost dropped to 2.276 s, but action cost rose to 105.083 s, wiping out update savings | `.codex/tests/a-maze-single/defer-35.json` |
| Degree-2 corridor contraction maintaining only junction distances (incl. 4 pre-stored directed corridor sprint variants) | First version 12.524 s slower on 2 seeds; fastest pre-stored directed corridor sprint still 0.978 s slower on 2 seeds (126.819 vs 125.841 s); all stopped at Stage 1 | Even after skipping per-cell lookups inside corridors, cross-segment planning and corridor-split maintenance still cost more than static per-cell neighbor selection | `.codex/tmp/maze-single-w46/corridor/`, `direct-locked/` |
| Bitmask wall table, frontier target bias, relocation-dependent scan or edge-admission thresholds | All eliminated at 2-seed or 6-seed stage | Insertion-ordered direction lists passed screening; changing probe order or tuning admission thresholds gave no consistent gain | `.codex/tmp/maze-single-w46/lean/`, `trim/`, `last/` |
| Unrolling inner loop in distance updates; directly probing walls adjacent to treasure en route | Paired 2-seed runs slower by 1.134 s and 1.617 s respectively | Grouping and extra probing increased interpreter overhead | `.codex/tmp/maze-single-w46/last/`, `goal/` |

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
| 2026-12-09 | Live account 1:58.532 (request 603, 61 rounds, #22); local game random 1:56.060 (63/63, 7311.780 game seconds) | Insertion-ordered direction wall table and closure-based scanning | [Current Script](../../scripts/lb_maze_single.py) |
| 2026-12-13 | Live 1:56.450 (#20, 62 rounds, request 629) | Live re-verification of insertion-ordered direction wall table build | [Current Script](../../scripts/lb_maze_single.py) |

## Next Optimization Directions

- `add_edge_dist` remains the primary interpreter overhead. If continuing corridor contraction, cache each exit's opposite endpoint, corridor length, and first step first, then measure neighbor-selection cost versus update cost.
- During the early phase when few walls have opened, compare single-base or small-anchor-set flow fields, recording when to switch to the incremental distance table and the extra steps incurred before switching.

Record mechanisms, budgets, confidence levels, and stopping criteria for new directions per the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination); write new results back to this page and the research state JSON.
