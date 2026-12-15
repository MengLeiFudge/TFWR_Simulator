# Pyramids · Single-Drone (`lb_pyramids_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

Current script: [lb_pyramids_single.py](../../scripts/lb_pyramids_single.py). Official public account best is **12:02.773 (#4)**, beating the account's previous record of 17:51.530 by 5:48.757. The current version's full random simulation mean is **12:03.880**, with 12/12 runs completed, 8686.561 cumulative game seconds, SD 6.242s, and adaptive 95% CI half-width 6.488s.

Public data comes from [this leaderboard's Steam page](https://steamcommunity.com/stats/2060160/leaderboards/21488443/), fetched at `2026-11-11T09:12:52.089424+00:00` with account query time `2026-11-11T09:12:52.089424+00:00`. See the [progress summary](../../leaderboard_progress.md) for `#1`, `#3`, `#10`, and gaps, and the [public snapshot](../../status_snapshot.md) for per-leaderboard source timestamps.

Uses a dedicated fixed `set_world_size(5)` field, exploiting vanilla `autodestroyWhenDugBeside` and `floor == -3` geometry for **zero-move shallow rerolling + outer-ring domino clearing**:
- After `clear()` (200t), the drone stands at `(0,0)` and immediately runs a zero-move check `get_ground_type() == Dirt or get_ground_type(East) == Dirt or get_ground_type(North) == Dirt`; it builds only when `floor == -3` (hit rate `7/8 × 1/13`, where the `(2,2)` apex is already exposed at `z=0` needing no digging and overburden is just 1 layer of Dirt), otherwise calling `clear()` immediately to reroll.
- During construction, the drone follows an unrolled path around the 5×5 outer ring: on each tile it digs `Dirt` down to `z=-2` (only 1 hardness-1 dig, because the previous tile's dig already cleared the next tile to `z=-1` via 4-neighbor `autodestroyWhenDugBeside`, while automatically clearing all 8 inner-ring tiles to the intact Sand top at `z=-1`). On each outer edge tile, it uses a 1t directional query `get_ground_type(inward_dir)` to peek at eroded inner-ring columns, skipping all intact inner tiles and never digging away an intact `(2,2)` apex or `(0,0)` corner Sand.
- At the end of the ring at `(0,2)`, if no bottom-side inner-ring erosion was detected, it digs `(0,2)` one extra layer down to `-3` and replaces `Sand`, using the domino cascade to clear `(0,1)` down to `-2` and skip visiting `(0,1)` altogether. Finally, it performs toroidal nearest-neighbor repairs only on recorded eroded inner-ring tiles and caps the apex as needed, targeting `30,000 Power`.

In fixed-seed comparisons, the legacy version took 1070.979s on seed 1. The new version averaged 724.091s across seeds 1–6 and passed vanilla syntax checks. On 2026-11-25 live request `569`, the 10-run official full-statistics mean was **12:02.773**, confirmed #4 on Steam.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Generic-footprint colored-block rebuild / layer-by-layer Sand preservation | Legacy colored-block seed 1 3924.364s; Sand-preserving 4373.871s; sparse list 3974.134s | Generic single-drone layer patrols and repeated height reads ate up the savings from fewer digs/placements; fixing 5×5 was required to cut overhead dramatically | [20261106_rejected_sand_repair.py](history/20261106_rejected_sand_repair.py) |
| Corner block last with main drone not at center | 3-seed 1064.878260s (~7.75s faster than center version) | Violated the requirement of having the main drone at center when capping the apex last; unused | [20261107_rejected_fixed_five_fill_base.py](history/20261107_rejected_fixed_five_fill_base.py) |
| Center entry / larger 7-tile footprint, etc. | Completed representatives all failed to beat the 1064.878s candidate at the time | Reducing entry geometry does not guarantee digging less overburden; full-run pyramid count and net Power must be accounted for | [20261107_rejected_seven_surface_first.py](history/20261107_rejected_seven_surface_first.py) |
| 5×5 no-reroll domino clearing (build at all depths) | Seeds 1..6 mean `756.594s (12:36.594)`, `32.5s` slower than shallow rerolling | When `floor != -3`, digging multiple layers of `Rock` (hardness 2) down from `z=0` takes much more time; zero-move check + `clear()` costs only ~200t/attempt, making shallow rerolling better overall | Reproducible from current `lb_pyramids_single.py` by removing the initial `Dirt` shallow filter and digging straight down to the `Sand` top |
| 7×7 fixed-field domino clearing (196 Power/pyramid) | Seeds 1..6 mean `893.044s (14:53.044)`, `169.0s` slower than 5×5 | Under `set_world_size(7)`, 50% of pyramids are still 5×5, and probing center `(3,3)` requires 6 movement steps plus rock digging—far costlier than the zero-move `(0,0)` Dirt check on 5×5 | `.codex/tests/pyramids/single_7x7.py` (unarchived temp experiment; reproducible with `set_world_size(7)` + dual-ring domino) |

## Historical Official Versions

The table below is ordered by first commit date, and archives include the source code from that time. Full-run comments preserve their original reporting basis; early records with only a filename timestamp and no category specified are labeled "version note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 4079.887s (build 26462009, 2-run official full statistics; request 353). | Established formal live-game baselines for the remaining ten underground leaderboards | [20261106_v01_67m59.887s_6f2a77df.py](history/20261106_v01_67m59.887s_6f2a77df.py) |
| 2026-11-06 | 3647.784s (build 26462009, 2-run official full statistics; request 386). | Inter-column foldbacks in single-drone pyramids to cut redundant travel | [20261106_v02_60m47.784s_e845cd6b.py](history/20261106_v02_60m47.784s_e845cd6b.py) |
| 2026-11-07 | 1162.559s (build 26462009, 7-run official full statistics; request 438). | Migrated structural improvements across five underground leaderboards and completed live re-verification | [20261107_v03_19m22.559s_6bb1cb16.py](history/20261107_v03_19m22.559s_6bb1cb16.py) |
| 2026-11-09 | 1071.530s (2026-11-16 request546, 7-run official full statistics mean 17:51.530 #6; local 3-seed 1072.629s). | Fixed 5×5 corner-pillar base reading, serpentine Sand-preserving clearing, and capping apex last at center | [20261109_v04_17m51.530s_bb379e4.py](history/20261109_v04_17m51.530s_bb379e4.py) |

## Next Optimization Directions

- Already meets auto-admission criteria for live verification (local full simulation `12:03.880` is far below `2×#1` and significantly faster than the account best `17:51.530`); prioritize scheduling a full live leaderboard submission to beat `#6` and verify single-drone simulation accuracy.
- About `28.3s` (`+4.1%`) remains to public `#1 (11:35.626)`; future work can evaluate the net expected gain at 100 Power/pyramid of accepting `floor == -4` (only 1 extra tile of overburden depth) or more aggressive outer-ring shortcuts (calling `clear()` early to abandon pyramids with multiple eroded columns).

New directions follow the [shared strategy selection process](../../README.md#strategy-selection-and-elimination) to record mechanics, budgets, confidence levels, and stopping conditions; new results are written back to this page and the research state JSON.
