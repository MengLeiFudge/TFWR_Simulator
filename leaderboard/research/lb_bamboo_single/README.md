# Bamboo · Single-Drone (`lb_bamboo_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

Current script: [lb_bamboo_single.py](../../scripts/lb_bamboo_single.py). 2026-12-16 vanilla random simulation mean **2:47.553 (167.553 s)**, faster than the previous version (`b4a0f91`) by **1.730 s** on 48 fixed seeds including holdout `25..48` (47/48 wins); account public best **2:43.745 (#3)** (2026-12-16 live request `651`, 44 official full runs, wall-clock 9.5 s), faster than the earlier account record of 2:50.908 (#7) by 7.163 s.

Public data sourced from [the Steam leaderboard page](https://steamcommunity.com/stats/2060160/leaderboards/21444624/); see [Progress Summary](../../leaderboard_progress.md) and [Public Snapshot](../../status_snapshot.md) for the latest refresh timestamps, #1, #3, #10, and gaps.

Built on the `WorldFeatures.cs` `bambooNoise` mechanic (~50% of tiles have `noise_term == 1`, reaching `f1=6, f2=11, f3=14~16` for `169~225` units per plant per cycle—a +55%–75% boost over the old `f1=5, f2=9`):
1. Snake-scans the full 8×8 board, identifying all high-noise tiles via `measure() == 5` while fully watering them en route, using a 2-attempt Bayesian early stop in strongly low-noise neighborhoods to cut probing overhead; simultaneously records `measure() == 4` low-noise byproduct tiles and initializes state arrays with static literals.
2. Uses static precomputed neighbor/coordinate tables and lazy 64-tile toroidal distance-row functions (instantiated only for `good_ids`, cutting distance lookup from 10t to 1t) together with 3-start adaptive Warnsdorff loop building and edge-length-cached (`ed`) 2-opt / or-opt / 1–2-node spur pruning, slashing post-probe tour-build VM overhead and skipping zero-gain `ed[i-1]+ed[i]<=2` branches.
3. The main loop runs `hover(5) -> hover(10) -> hover(1)` stump-preserving batch cutting, deferring replanting of non-matching second-flower plants until the harvest pass; skips the `hover(10)` pass on cycle 1 to rescreen and lock second flowers early; iterates steady-state harvest passes over pre-packed `(dir, is_plant)` tuples with 0t unpacking; adapts the water ceiling (`w_need <= 0.85`) to loop duration and skips watering in the final 1–2 cycles (`cur_b + locked_h0 >= goal - num_good * 28000`); switches to `hover(0)` full-root finish once exact locked yield hits `cur_b + locked_h0 >= 25M`, backed by a deadlock-prevention fallback.

2026-12-16 L3 acceptance (C# headless simulator, game build `26732695`, `leaderboard_has_overrides=false`, `jobs=20`):
- **Fixed seeds 1–48 paired** (`1..24` + holdout `25..48`): baseline `168.850 s` (wall 1.59 s) → new **`167.120 s`** (wall 1.67 s), mean paired diff **−1.730 s** (SD `1.071 s`, SE `0.155 s`, 95% t-CI **[−2.041, −1.419] s**), **47/48 faster** (`24/24` on `1..24`, `23/24` on holdout `25..48`), best −6.217 s, worst +0.654 s, zero failures, zero warnings, zero dropped output.
- **100 random runs** (`game_leaderboard_random`, wall 1.83 s): **100/100 passed**, totaling 16,755.309 game seconds, mean **2:47.553 (167.553 s)**, SD `10.413 s`, SE `1.041 s`, 95% CI **[165.487, 169.619] s**, range `146.371–194.215 s`, zero failures, zero warnings, zero dropped output; gap vs `#1 2:33.304` narrowed from `+11.3%` to **`+9.3%`**. Passed native `--syntax-only`. Receipts saved in `.codex/tmp/bam_r6/l3_{pair_ultra48,ultra_rand100}.json`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason & Applicability | Reference Code |
| --- | --- | --- | --- |
| Per-plant flower cutting and full replanting | Historical official 956.579 s; initial build 1095.017 s | Repeated altitude changes and rescreening overhead; structural gains came only from unified flower nodes and stump reuse | [Legacy Archive](history/) (see version table) |
| Directly adding watering to legacy single-drone entry | First seed 986.668 s vs. 960.789 s | Watering and altitude-recovery costs did not pay back; multi-drone watering gains did not transfer directly | [20261107_rejected_efficiency_bamboo_water.py](history/20261107_rejected_efficiency_bamboo_water.py) |
| Unified flower-node version using ternary expressions or list multiplication | Old 265.463529 s syntax pass withdrawn | Game only supports the vanilla subset; rewritten with legal branches/`append` to pass original target | [20261108_rejected_bamboo_batch_v2.py](history/20261108_rejected_bamboo_batch_v2.py) |
| Single-drone third-flower rescreening (`f3 < 16` or `f3 == 14`) | `f3 < 16` 199.4 s; `f3 == 14` 12-seed 171.67 s (vs. 165.89 s) | Serial `harvest/plant` replanting adds +15 s plus extra `growth1=5` cycles; net 5–33 s slower | Temporary variants `single_v1` / `single_v16` (reproducible via main script's f2/f3 thresholds) |
| Flood-fill DFS skipping low-noise zones | Sim net +0.38 s slower | Extra backtracking steps (~100 steps vs. 63 steps) outweighed saved probes | Temporary probe `test_flood.py` |
| Aggressive water cap (`w_need <= 0.94`) or 1-attempt probe cutoff | 12-seed 171.12 s (vs. 164.57 s) | Watering action time rose from 7–10 s to 16–17 s; 1-attempt cutoff missed valid high-noise tiles on sparse maps | Temporary variant `single_v18` |
| `clear()` map-filtering restarts (first 1–2 rows / 4-row-spaced samples / half + full-map fallback) | 12-seed 168.28 s; 42-round random 173.38 s; 43-round random 169.97 s (max 205.18 s) | Insufficient correlation between local sample and full map prevented consistent payback on restart cost, while full-map restarts inflated worst-case tail | Temporary variants `single_v15` / `single_v23` / `single_v24` |
| Removing initial `clear()`, reducing Warnsdorff starts (1/2) or dropping 2-opt/or-opt, periodic watering every 4–5 cycles, tightening wait safety margin | 2026-12-16 fast screen: dropping `clear()` shifts `bambooNoise` seed mapping; 1/2 starts & dropping 2-opt slower by `+0.17–+4.76 s`; periodic watering slower by `+24–+38 s`; tighter wait margin slower by `+2.03 s` | `clear()` consumes one `randomBamboo.Next()` draw; tour quality and anti-drought safety margins cannot be sacrificed | `.codex/tmp/bam_r1/`, `.codex/tmp/bam_r4/` |

## Historical Official Versions

Ordered by first commit date; archives contain the corresponding source code. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without category are labeled "Version Note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 1095.017 s (build 26462009, 7-round official full stats; request 341). | Recorded initial official full results for new single/multi-drone bamboo | [20261106_v01_18m15.017s_6110f76b.py](history/20261106_v01_18m15.017s_6110f76b.py) |
| 2026-11-06 | 956.579 s (build 26462009, 8-round official full stats; request 364). | Empty-center 4-neighbor bamboo layout passed full single/multi-drone verification | [20261106_v02_15m56.579s_6c5c5e64.py](history/20261106_v02_15m56.579s_6c5c5e64.py) |
| 2026-11-09 | Not obtained (unified flower-node stump-preserving batching; local target passed, see doc). | Unified bamboo flower nodes and stump-preserving batch cutting to reach within 2× of #1 | [20261109_v03_1455c1aa.py](history/20261109_v03_1455c1aa.py) |
| 2026-11-09 | Not obtained (unified flower-node stump-preserving batching; not run live). | Matched vanilla parser syntax and fixed bamboo conditional expressions | [20261109_v04_be0e2c24.py](history/20261109_v04_be0e2c24.py) |
| 2026-11-15 | Live 3:16.698 (#10, request536 37-round mean); local sim 3-seed mean 3:19.174 (seeds 1..6 mean 196.517 s). | 8×6 loop of 47 `f1=5, f2=9` plants, single elevation shaft, deferred f2 rescreening, and lowest-water wait | [20261115_v05_3m16.698s_f589e139.py](history/20261115_v05_3m16.698s_f589e139.py) |
| 2026-11-25 | Live 2:50.908 (#7, request570 43-round mean); sim 2:50.563 (43-round random). | `bambooNoise` high-noise screening, 3-start Warnsdorff + 2-opt/or-opt + spur pruning, and `hover(5/10/1)` stump-preserving batch cutting | [20261125_v06_2m50.908s_b4a0f91.py](history/20261125_v06_2m50.908s_b4a0f91.py) |
| 2026-12-16 | Sim 2:47.553 (100-round random); 48-seed paired −1.730 s (47/48 faster); not yet run live. | Lazy static toroidal distance rows, edge-length-cached 2-opt/or-opt/pruning, steady-state tuple iteration, and endgame water skip | [Current Script](../../scripts/lb_bamboo_single.py) |

## Next Optimization Directions

- This version lowers local simulated mean to **2:47.553** (3.355 s faster than the public live record `2:50.908`, and only `+1.7%` behind `#3 2:44.660`), ready for live verification once explicitly authorized by the user.
- To close the remaining `14.25 s` gap to `#1 (2:33.304)`, local micro-tuning is near its ceiling; structural breakthroughs are needed in compressing the ~16 s initial 64-tile probe, shortening tour length on sparse maps (`num_good <= 27`), or redesigning multi-cycle watering/cadence scheduling.

Record mechanisms, budgets, confidence levels, and stopping criteria for new directions per the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination); write new results back to this page and the research state JSON.
