# Bamboo · Single-Drone (`lb_bamboo_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

Current script: [lb_bamboo_single.py](../../scripts/lb_bamboo_single.py). Account public best **2:50.908 (#6)**, faster than the previous account record of 3:16.698 by 25.790 s.

Public data sourced from [the Steam leaderboard page](https://steamcommunity.com/stats/2060160/leaderboards/21444624/); leaderboard fetch timestamp `2026-11-15T10:01:05.039022+00:00`, account query timestamp `2026-11-15T10:01:05.039050+00:00`. See [Progress Summary](../../leaderboard_progress.md) for #1, #3, #10, and gaps.

Built on the `WorldFeatures.cs` `bambooNoise` mechanic (~50% of tiles have `noise_term == 1`, reaching `f1=6, f2=11, f3=14~16` for `169~225` units per plant per cycle—a +55%–75% boost over the old `f1=5, f2=9`):
1. Snake-scans the full 8×8 board, identifying all high-noise tiles via `measure() == 5` while fully watering them en route, using a 2-attempt Bayesian early stop in strongly low-noise neighborhoods to cut probing overhead; simultaneously records `measure() == 4` low-noise byproduct tiles along the way.
2. Constructs a tour via 3-start adaptive Warnsdorff loop building + fast toroidal-distance-table 2-opt + high-cost single-node reinsertion or-opt + 1/2-node spur pruning, compressing loop length close to the high-noise tile count while leaving a single elevation shaft; on the first harvest pass, opportunistically screens non-shaft low-noise tiles on the loop for `f1=5` byproduct.
3. The main loop runs `hover(5) -> hover(10) -> hover(1)` stump-preserving batch cutting, deferring replanting of non-matching second-flower plants until the harvest pass; skips the `hover(10)` pass on cycle 1 to rescreen and lock second flowers early; adapts the water ceiling (`w_need <= 0.85`) to loop duration to cap watering action count, and uses mean-weighted water timing on the cliff-free harvest pass; switches to `hover(0)` full-root finish once exact locked yield hits `cur_b + locked_h0 >= 25M`, backed by a deadlock-prevention fallback.

2026-11-25 full acceptance (C# headless simulator `game_leaderboard_random`, `leaderboard_has_overrides=false`, `jobs=2`, report `.codex/tmp/bamboo/accept_bamboo_single.json`): 43/43 rounds passed, totaling 7334.202 game seconds, mean **2:50.563 (170.563 s)**, faster than current public live `3:16.698` by 26.135 s (narrowing gap to `#1 2:33.304` from +28.3% to +11.3%); passed `--syntax-only` with 4,947 Python AST nodes.

2026-11-25 live request `570`: 43-round official full statistics averaged **2:50.908**, confirmed #6 on Steam.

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

## Historical Official Versions

Ordered by first commit date; archives contain the corresponding source code. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without category are labeled "Version Note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 1095.017 s (build 26462009, 7-round official full stats; request 341). | Recorded initial official full results for new single/multi-drone bamboo | [20261106_v01_18m15.017s_6110f76b.py](history/20261106_v01_18m15.017s_6110f76b.py) |
| 2026-11-06 | 956.579 s (build 26462009, 8-round official full stats; request 364). | Empty-center 4-neighbor bamboo layout passed full single/multi-drone verification | [20261106_v02_15m56.579s_6c5c5e64.py](history/20261106_v02_15m56.579s_6c5c5e64.py) |
| 2026-11-09 | Not obtained (unified flower-node stump-preserving batching; local target passed, see doc). | Unified bamboo flower nodes and stump-preserving batch cutting to reach within 2× of #1 | [20261109_v03_1455c1aa.py](history/20261109_v03_1455c1aa.py) |
| 2026-11-09 | Not obtained (unified flower-node stump-preserving batching; not run live). | Matched vanilla parser syntax and fixed bamboo conditional expressions | [20261109_v04_be0e2c24.py](history/20261109_v04_be0e2c24.py) |
| 2026-11-15 | Live 3:16.698 (#10, request536 37-round mean); local sim 3-seed mean 3:19.174 (seeds 1..6 mean 196.517 s). | 8×6 loop of 47 `f1=5, f2=9` plants, single elevation shaft, deferred f2 rescreening, and lowest-water wait | [20261115_v05_3m16.698s_f589e139.py](history/20261115_v05_3m16.698s_f589e139.py) |

## Next Optimization Directions

- This version breaks well past the `+50%` mark and strongly satisfies live-run eligibility (sim `2:50.563` is far faster than public live `3:16.698` and only `+11.3%` behind `#1 2:33.304`); prioritize official live verification and submission to push into the top 5.
- To push toward `#1 (2:33.304)` next, focus on lower-overhead 2D tour / 3-opt local search for low-density terrain (`<25` high-noise tiles), and compressing the initial 64-tile probing phase (currently ~15–17 s) while keeping false negatives low.

Record mechanisms, budgets, confidence levels, and stopping criteria for new directions per the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination); write new results back to this page and the research state JSON.
