# Treasure Map (`lb_treasure_map`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

The current script targets vanilla 115,000 Gold and is built by a code generator. On 2026-12-10, vanilla game-random sampling completed **316/316 runs**, totaling 7207.053 game seconds, with a mean of **22.807 seconds**, SD 2.376s, stopping-adjusted 95% CI [22.189, 23.425]s, range 17.310–31.421s, and wall clock 7.90s (20-way parallel). Zero failures, zero warnings, zero dropped output. [Current Script](../../scripts/lb_treasure_map.py) · [Generator](treasure_map_gen.py) · [Recipe](lb_treasure_map.codegen.json)

Paired on fixed seeds 1–60 of the same leaderboard against the previous version `b4a0f91`, mean dropped from 24.491s to 22.955s, with **58/60** faster, paired mean difference **−1.536 seconds**, 95% CI **[−1.861, −1.212] seconds**. Raw receipts are in `.codex/tmp/tm_accept/`.

The map remains 8×8. At startup, a static 9-layer × 64-tile dictionary node graph is built (`m9` stores only visit marks, while `m1..m8` pre-link `E/W/N/S/D` and the 16 `[2..5]×[2..5]` treasure map start nodes), cutting path parsing from 3t/char (`shifts[letter]` addition + dict write) down to **2t/char** (`node = node[letter]; node[0] = mark`). Per-layer BFS uses single-mark overwriting (clearing `q[0] = 0` upon visit) to eliminate `came_from` dict allocations and double lookups. Horizontal tunnels call `dig()` on intermediate columns only when current layer depth satisfies `(-z) % 16 > left`, eliminating wasted digs at shallow depths (`z <= left`) where cave-ins yield no benefit. Ultra-short treasure maps with length under 480 that cannot immediately finish the run (low reward while still paying 9 fixed downward digs) are skipped and restarted immediately after `measure()`.

The public account score **0:22.882 (#4)** comes from the **315-run full live-game statistics** of request 609 on 2026-12-10 (best 17.369s, worst 29.199s, wall clock 92.7s, zero errors and zero warnings—improving on the previous 26.892s #15 record by 4.010 seconds and climbing 11 ranks). See the snapshot for public ranks and cache timestamps. [Public Snapshot](../../status_snapshot.md)

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Executing the original route in full with only direction table lookup | 3-seed 289.540321s; official 274.988s | Reducing branching gave only small gains without eliminating large legal loops | [Legacy Archive](history/) (see version table for directions) |
| Legacy last-exit paired with same-chunk map search, 4/6-tile worlds | Legacy same-chunk 3-seed 42.629s; 4/6-tile first seed 57.566 / 40.381s | Under that path combination, map search and respawn amortization lost to 8-tile per-map reset; does not rule out new combinations of same-chunk tunneling with nearest descent points | [20261107_rejected_last_exit_size4.py](history/20261107_rejected_last_exit_size4.py) |
| Filtering maps by raw string length | 3-seed 41.912s with higher variance | Raw string length does not reflect necessary actions or net reward after loop removal | [20261107_rejected_last_exit_select1000.py](history/20261107_rejected_last_exit_select1000.py) |
| Legacy layer-by-layer BFS with per-map reset | First seed 35.123s vs. 34.584s on the same seed at the time | Planning overhead under that initialization and route did not pay back; does not mean all BFS designs fail | [20261107_rejected_layer_bfs_reset8.py](history/20261107_rejected_layer_bfs_reset8.py) |
| Single-pass stack-based loop elimination | No improvement in subsequent full comparisons | Parsing maintenance also costs ticks; lower asymptotic complexity alone is not enough to adopt | [20261110_rejected_stack.py](history/20261110_rejected_stack.py) |
| Same-chunk cave-in tunnel paired with legacy last-exit | Seeds 0/1/123: 47.10331611 / 35.99247033 / 38.50063290s, all slower than same-batch baseline | Changing only map finding is insufficient and must be compared together with nearest-descent routing; legacy same-chunk negative results do not rule out new combinations | Removed inter-run `clear` from `fa567eb` legacy entry and used current `treasure_tunnel`; original report kept in `.codex/` for that round |
| Looping over four neighbors before BFS to check direct descent | `f589e13` baseline 5-seed mean 28.538995374s; candidate 29.652516180 / 25.451998200 / 28.622880630 / 32.102077590 / 27.182213910s, mean 28.602337302s (0.22% slower) | Slower on all of seeds 0/1/123/2/42; necessary actions did not decrease and extra first-ring queries did not pay back; closes only this loop representative without extrapolating to other BFS designs | Checked East/West/North/South same-layer and next-layer membership at start of `f589e13`'s `treasure_exit`, moving and returning on hit else falling back to BFS; `treasure-first-ring` and fingerprints in `.codex/brigante-review-20261115/` (raw artifacts cleaned up on 2026-11-17) |
| Sideways `dig(direction)` | Frozen candidate passed static parsing, but seed 1 runtime threw `error_expected_no_args` | Vanilla `dig()` runtime entry accepts zero arguments only. Official candidates stay with zero-arg `dig()` and cave-in tunnels | `.codex/tmp/treasure-wave14c/sideways-runtime.json` |
| Full-map 3D reverse BFS | 100-seed offline 30.237s vs. 26.944s for current script in the same batch | Saved ~25 steps, but 3D search raised per-run planning time from 1.71s to 5.73s | `.codex/tests/a-treasure-map/calibrated100.json` |
| 4×4 / 6×6 | 100-seed side-dig offline model 39.678 / 29.183s vs. 23.879s for same structure on 8×8 | Smaller maps reduce per-map reward, requiring more full descents to gather 115,000 Gold | `.codex/tests/a-treasure-map/final100.json` |
| Building the 9-layer node graph via runtime loops | Fixed 30 seeds 24.367s (static generated version 22.610s) | Runtime nested loops and modulo graph-building overhead offset the 2t/char parsing gain | `.codex/tmp/tm_opt4/loop_k0.py` |
| 3D 0-1 bucketed BFS on the static graph | Stage 1 2-seed `+3.125s` slower, eliminated early | Offline 10-seed confirmed 3D-optimal saves only ~2.08 steps/map (0.58s), while extra bucketed node expansions increased interpreter cost | `.codex/tmp/tm_opt3/r5_3d_noskip.py` |
| Removing all intermediate tunnel `dig()` calls | Stage 1 2-seed `+0.083s` slower | Intermediate `dig()` at deep layers (`bz > left`) triggers cave-ins that still net-save digs; omitting only at shallow layers (`bz <= left`) is optimal | `.codex/tmp/tm_opt/c3_light_direct.py` |

## Historical Official Versions

The table below is ordered by first commit date, and archives include the source code from that time. Full-run comments preserve their original reporting basis; early records with only a filename timestamp and no category specified are labeled "version note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 277.200s (build 26462009, 26-run official full statistics; request 354). | Established formal live-game baselines for the remaining ten underground leaderboards | [20261106_v01_4m37.200s_8b327985.py](history/20261106_v01_4m37.200s_8b327985.py) |
| 2026-11-06 | 274.988s (build 26462009, 27-run official full statistics; request 384). | Per-character direction lookup for treasure maps with same-seed live comparison | [20261106_v02_4m34.988s_a76923e8.py](history/20261106_v02_4m34.988s_a76923e8.py) |
| 2026-11-15 | Vanilla 115,000 Gold 5-seed mean 28.539s. 2026-11-21 game-random 1920-run mean 26.944s | Continuous descent in the same shaft with layer-by-layer BFS for nearest descent point | [Continuous-shaft version](history/20261115_v03_sim_26.944s_f589e13.py) |
| 2026-12-05 | Game-random 295-run mean 24.423s | Shallow-shaft reset and near-chunk-end shaft continuation, with wrapping allowed in layer-by-layer search | [v04 archive](history/20261205_v04_sim_24.423s_b4a0f91.py) |
| 2026-12-10 | Game-random 316-run mean 22.807s; fixed 60-seed mean savings 1.536s | Static 9-layer graph 2t/char parsing, single-mark zero-allocation BFS, shallow smart tunneling, and short-map skipping | [Current Script](../../scripts/lb_treasure_map.py) |

The 2026-11-15 five-run comparison used `fa567eb` as baseline: seeds 0 / 1 / 123 / 2 / 42 improved from 39.774 / 34.584 / 28.411 / 42.404 / 39.276s to 29.612 / 25.355 / 28.525 / 32.026 / 27.177s respectively. Raw reports were saved in `.codex/gemini-directions-20261115/` and cleaned up on 2026-11-17. [Source Record](../../github_strategy_research.md#gemini交接的公开机制)

## Next Optimization Directions

- This version has reduced the local random mean to **22.807 seconds** via 2t/char static-graph parsing, single-mark BFS, smart shallow-pit avoidance tunneling, and short-map skipping (already 1.82s faster than `#10 24.630s`, with 3.37s remaining to `#1 19.434s`). Next steps should check whether startup construction of the 592-node table (~0.6s) can be compressed further, or whether per-layer BFS expansions and movement steps can be reduced on top of 2t/char parsing.

New directions follow the [shared strategy selection process](../../README.md#strategy-selection-and-elimination) to record mechanics, budgets, confidence levels, and stopping conditions; new results are written back to this page and the research state JSON.
