# Sunflowers (Multi-Drone) (`lb_sunflowers`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

Current script: [lb_sunflowers.py](../../scripts/lb_sunflowers.py). Native C# game-random full sampling mean is **2:25.277 (145.277 s)**; public account best is **2:25.185 (#4)** from the 2026-12-10 request 610 **50-run full live-game benchmark** (best 2:24.201 / worst 2:27.099, wall time 6m50s, zero errors and zero warnings, 7.845 s faster than the prior record 2:33.030 #8).

Public data comes from the [Steam Leaderboard Page](https://steamcommunity.com/stats/2060160/leaderboards/17869894/); #1, #3, #10, and gaps are listed in the [Progress Summary](../../leaderboard_progress.md).

32 drones each manage a 4×8 zone, adding five improvements on top of the synchronized-clock and same-petal workload-cap (`work[rank] <= 3650`) skeleton:
1. **Wave-1 2× full-speed cold start**: Sow the first 4 tiles and prioritize watering 14–15-petal flowers, till tiles 4..15 during the maturation window, then harvest 15→14 petals early at `t=4.3s` to supply power ahead of time—eliminating half-speed tilling/sowing losses during the first 15 seconds of wave 1.
2. **Bidirectional snake sowing + static lookup tables**: Use static `SUN_XS/SUN_YS/SUN_FWD/SUN_BWD/SUN_DISTS` to remove hot-path `abs()` and coordinate divisions, switch between `0→31` and `31→0` based on nearest endpoint, and pre-move to the next wave's start tile before waiting on the final tier's `stage_end`.
3. **Inter-tier pre-moving + tighter tier windows**: Pre-move to the first flower of each tier before waiting until `stage_end - duration`, tightening tier width from `0.72s` to `0.65s` (`work <= 3650` tightly aligned to the snake-path upper bound to avoid timeout multiplier loss).
4. **Shared water-reserve guard**: Cap watering by `max(0, num_items(Items.Water) - 24)`, completely eliminating the ~8 concurrent water-contention warnings per run in the previous version.
5. **Race-free final short wave**: Starting from wave 11, read `Power` in sync away from the `0.2s` `UsePower` deduction boundary, shortening the sowing window from `3.8s` to `2.5s` when the remaining deficit is `<3800`.

2026-12-10 verification on the native 32×32, 32-drone, 100,000 net Power scenario (table times in game seconds; wall time listed separately):

| Comparison | Legacy (v13) | Current |
| --- | ---: | ---: |
| Fixed seeds 1–20 | 152.960, 20/20 passed (with water-contention warnings) | **145.115**, 20/20 passed, 0 warnings |
| Game-random adaptive sampling | 152.960 (60 runs, 9177.6s) | **145.277** (50/50 runs, 7263.862s) |
| Random SD / 95% adaptive CI | SD 0.271 / ±0.092 | SD 0.828 / `[144.811, 145.744]` (range `144.168–150.461`) |
| Random sampling wall time (20 workers) | 136.089 s (to 7200s) | **27.75 s** (first reaching 7200s in 27.706 s) |

Paired on fixed seeds 1–20, 20/20 were faster with mean difference (candidate minus legacy) **−7.8467 s** (SD `0.5709`, 95% paired t-interval `[−8.1139, −7.5796]` s, best −8.9528 s, worst −6.8195 s), zero failures, zero warnings, zero dropped output. Reports are in `.codex/tmp/sunflowers-agy/{l3_random,base_20,cand_20,pair_20}.json`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Absolute Hay inventory-threshold barrier | Existing stock in normal runs can release early and leave slow drones waiting forever | `clear` preserves inventory; max-tech yields and seed costs cannot be hardcoded as scenario-independent constants; current source accounts by increment from start | [Legacy Archive](history/) (multiple directions; see version table) |
| Full-field per-flower greedy / 4-drone DP cut planning | Full-field planning ~28.00 s; slowest 4-drone group planning 2.476 s | Free geometry helps, but online computation does not break even; only 2-drone single-cut was practical | [20261026_rejected_cut_planner_planner.py](history/20261026_rejected_cut_planner_planner.py) |
| 16×16 small field with fixed consumption barrier | 6 batches 43.671837 s, net 9207.484 Power, 210.83/s | Signaling, maturity, and lower density limited throughput; component result is not a 100k-target time | [20261029_rejected_small_field.py](history/20261029_rejected_small_field.py) |
| 32-step closed sowing loop, fixed direction template | Full runs 209.199998 / 209.296789 s vs parent ~208.669 s | Fewer moves still paid more in bucket-order reconstruction, management, and subsequent waiting | [20261029_rejected_seed_cycle.py](history/20261029_rejected_seed_cycle.py) |
| Three-band pipeline with continuous replanting | Component: 2423 of 2731 flowers got only 1×, net 4060.410 Power | High-petal flowers from newer waves raised the global max, stripping the 8× bonus from lower tiers | [20261030_rejected_pipeline.py](history/20261030_rejected_pipeline.py) |
| Cold-start switch, 16 s unified cutoff | 6 batches net 426.09 / 422.39 Power/s vs parent 429.73/s | Flower dropping and wait strategy did not improve true net output | [20261030_rejected_cutoff_rescue.py](history/20261030_rejected_cutoff_rescue.py) |
| Rescue water only for top two petal tiers | On frozen paths, two batches saved at most 0.924 / 0.613 s | Dry lower-tier flowers inherited the wait tail rather than eliminating batch wait | [Archived Entries](history/) (original log did not cite a standalone source) |
| In-wave cascading in-place replant / cross-zone replant / 2-drone sharing | 2026-12-10 fast screen regressed +24~35s or hit the 209s cap | Replanting low petals during harvest is bounded by growth time and long tails; calling `harvest()` directly on an immature flower sets `hadIncorrectSunflowerHarvest` and forfeits 8×; 2-drone coordination without shared memory is too expensive | `.codex/tmp/sunflowers-opt/` |
| 0-move Pumpkin (−512 Carrot) barrier + 9/8-tier full harvest | 2026-12-10 fast screen 173.7~199.9s (0 warnings, +22~48s slower than unified clock) | 32-drone order-statistic max-of-32 tail stretches each tier, compounded by 8/9 tiers and insufficient early map-wide water accumulation (25.6 tanks/s) causing ripeness waits; `Water // 32` also blocks watering map-wide when stock <32 | `.codex/tmp/sunflowers-agy/` |
| Intra-bucket greedy nearest neighbor / 1024-entry top-level `PATHS` literal | 2026-12-10 matched-parameter test slower by +9.3s / +5~8s | Greedy order can locally exceed the `work[rank]` snake bound and adds loop overhead, overrunning `stage_end` and losing 8× for the whole tier; top-level `PATHS[32][32]` burns ~3s of parse/construction during wave 1's half-speed phase | `.codex/tmp/sunflowers-agy/` |
| Expand fixed clock to `min_p=8/7` or blindly compress `maturity` | 2026-12-10 fast screen slower by +0.28~23.8s | 1–2 extra tiers add total tier width or lower per-tier work caps; blindly compressing `maturity` triggers immature harvests and multiplier loss | `.codex/tmp/sunflowers-agy/` |
| 32-tile L1 diamond partition / half-zone high-low petal split (L1 Monte Carlo) | Pure-Python L1 sim: diamond 128.0s vs 4×8 125.4s; half-zone split 153~162s | Diamond corners degraded and did not beat 4×8; half-zone reroll cost outweighed saved steps—NO-GO at L1 | `scratch/l1_sunflowers_*.py` |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Import TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial updates to selected leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-24 | Unrecorded | Chore: organize leaderboard strategy scripts and iteration rules | [20260424_v03_8deede45.py](history/20260424_v03_8deede45.py) |
| 2026-04-24 | Unrecorded | Increase Sunflowers leaderboard throughput | [20260424_v04_5bd6de97.py](history/20260424_v04_5bd6de97.py) |
| 2026-05-31 | Version note 3m57.101s | Refactor: consolidate leaderboard script sources of truth | [20260531_v05_3m57.101s_0224fb21.py](history/20260531_v05_3m57.101s_0224fb21.py) |
| 2026-10-29 | 3:46.886 (2026-10-28, official full 32 runs, request 191). | Two-drone cut segmentation full production improves live score | [20261029_v06_3m46.886s_5614d749.py](history/20261029_v06_3m46.886s_5614d749.py) |
| 2026-10-29 | 3:43.460 (2026-10-28, official full 33 runs, request 194). | Use local distance table to reduce planning cost | [20261029_v07_3m43.460s_cae04bc7.py](history/20261029_v07_3m43.460s_cae04bc7.py) |
| 2026-10-29 | 3:35.906 (2026-10-28, official full 34 runs, request 197). | Compare two-drone orders to reduce harvest travel | [20261029_v08_3m35.906s_abd698ae.py](history/20261029_v08_3m35.906s_abd698ae.py) |
| 2026-10-29 | 3:32.883 (2026-10-28, official full 34 runs, request 200). | Compare four forward/reverse flower-order cuts | [20261029_v09_3m32.883s_2a694954.py](history/20261029_v09_3m32.883s_2a694954.py) |
| 2026-10-29 | 3:29.487 (2026-10-28, official full 35 runs, request 203). | Synchronously terminate final wave upon reaching target | [20261029_v10_3m29.487s_67f96e26.py](history/20261029_v10_3m29.487s_67f96e26.py) |
| 2026-10-30 | 3:27.825 (2026-10-30, official full 35 runs, request219). | Max-gap harvesting achieves 207.825 s live score | [20261030_v11_3m27.825s_d879be17.py](history/20261030_v11_3m27.825s_d879be17.py) |
| 2026-11-03 | 3:26.089 (2026-11-03, build26385848, official full 35 runs, request267). | Adopt faster live-verified Sunflowers fertilizer implementation | [20261103_v12_3m26.089s_55f9f221.py](history/20261103_v12_3m26.089s_55f9f221.py) |
| 2026-12-06 | Sim 2:32.960 (60 random runs); live 2:33.030 (request 533, 48 runs, #3) | 32-drone 4×8 unified clock, same-petal cap, and remaining-time watering | [20261206_v13_sim_152.960s_b4a0f91.py](history/20261206_v13_sim_152.960s_b4a0f91.py) |
| 2026-12-10 | Live **2:25.185 (#4, request 610, 50 runs)**; sim 2:25.277 (50 random runs, 0 warnings) | Wave-1 2× full-speed cold start, bidirectional snake static tables, inter-tier pre-move, 0.65s tight tier width, shared water guard, race-free short final wave | [Current Script](../../scripts/lb_sunflowers.py) |

## Next Optimization Directions

- Current `2:25.277` (`145.277s`) still trails `#1 (2:08.656 / 128.656s)` by `16.62s`, with hotspots showing ~`24s` of unified-clock idle waiting and `15s` of rerolls. Breaking through toward `#1` requires defeating the 32-drone max-of-32 order-statistic tail (e.g., compact intra-tier paths with zero extra parse tax to shrink per-tier `work`, or early dynamic water planning + low-tail-variance dynamic barriers to compress `sow + 7 tiers` cycle time), rather than sub-second tuning on the current fixed-parameter skeleton.
- This version completed a full 50-run live-game benchmark on 2026-12-10 (`2:25.185`, Steam `#4`), closely matching the simulated mean (0.092 s delta).

New directions follow the [Shared Strategy Selection Workflow](../../README.md#strategy-selection-and-elimination) to record mechanisms, budgets, confidence levels, and stop conditions; new results are written back to this page and the research status JSON.
