# Sunflowers (Multi-Drone) (`lb_sunflowers`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

On 2026-12-17, upgraded to **v16 (`sun_multi_v12a`)**: native C# game-random **30/30 runs** mean **2:17.589 (`137.589 s`)** (SD `0.264 s`, SE `0.048 s`, 95% CI `[2:17.491, 2:17.688]`, 0 warnings, `micro_audit` 0 findings); paired fixed seeds 1–16 beat v15 (`2:19.269`) **16/16 wins, mean −1.744 s** (95% paired CI `[−2.493, −0.995]` s, slashing SD from `1.378 s` to `0.199 s`). Upgrades: (1) boot carry-over retaining initial 7–13 petal plants into C0; (2) C0 sow trimmed to `4.60 s` and C4–C12 sow trimmed `-0.12 s`; (3) physical 2-condition safe cutoff abandon preventing untracked flower leaks. Archived v15 to `history/20261216_v15_2m19.264s_c634177b.py`.

Prior version: [lb_sunflowers.py](../../scripts/lb_sunflowers.py). On 2026-12-16, on native build `26732695` under `game_leaderboard_random`, **30/30 runs completed** with an unbiased mean of **2:19.264 (`139.264 s`)**—**6.013 s faster** than v14 (`2:25.277`), crossing cleanly into the 14-wave tier; SD `1.332 s`, SE `0.243 s`, 95% t-CI **[2:18.767, 2:19.761]**, range `2:17.934–2:22.859`, wall clock `16.70 s`, 0 failures, 0 warnings, and 0 dropped output. Prior live-game best from v14 is **2:25.185 (#5, request 610, 50 runs)**.

Public data comes from the [Steam Leaderboard Page](https://steamcommunity.com/stats/2060160/leaderboards/17869894/); #1, #3, #10, and gaps are listed in the [Progress Summary](../../leaderboard_progress.md).

This version (v15 / `sun_multi_v11`) introduces six structural upgrades atop the 32-drone `4×8` unified-clock skeleton, compressing total cycles from 15 waves down to 14:
1. **All 9 Ranks (`min_p = 7`, Zero Low-Petal Rerolling) + Online Cheapest-Insertion Open-TSP**: Inserts tiles during sowing (`buckets[rank].insert(best_pos, index)`) minimizing internal path only (first-tile pre-move is free), shortening intra-rank paths by ~20% with exact `work_cap = 2800` so all 9 ranks fit inside `0.54s` windows with zero `<9` rerolls.
2. **Mathematically Race-Free Staggered Fertilizer Rescue**: On unripe tiles before `stage_end - 0.06`, gates `use_item(Items.Fertilizer)` by `num_items(Items.Fertilizer) > (owner + cycle * 7) % 32`, giving all 32 drones distinct thresholds (guaranteed 0 warnings) while converting `0 Power + 8× boost penalty` into `+4 Power` (`+11 Power` net per rescue).
3. **22 Flat Zero-Loop Move Functions (`SUN_MX`/`SUN_MY`) + Hoisted Sowing Loop**: Eliminates loop VM inside `sunflower_local` and hoists `phases` and maturity checks ahead of `insert_tsp`, trimming sowing and movement VM by 16%–19%.
4. **Early `C0..C5` Growth Schedule + Free Growth-Borrowing Cutoff**: Raises `C1..C5` growth waits to eliminate dry-soil unripe slaughter while borrowing `+0.45s` of unused `growth` window into `cutoff`, slashing cutoff destroys at zero wave-duration cost.
5. **Tightened Safe Cold-Start & Adaptive Final-Wave `K_last`**: Compresses boot completion to `4.70s` and scales the final wave down to `24/20/16/12` tiles with zero `C14` spillovers.

2026-12-16 acceptance (native 32×32, 32 drones, 100,000 net Power):
- **Dev fixed seeds `1..12` pairing**: 12/12 faster, saving **`−5.607 s`** (`145.07 → 139.465 s`, 0 warnings).
- **Independent holdout seeds `13..36` pairing**: 24/24 faster, saving **`−6.064 s`** (95% t-CI **`[−6.590, −5.539] s`**, mean `139.126 s`, 0 warnings).
- **30-run `game_leaderboard_random`**: 30/30 passed, mean **`139.264 s` (`2:19.264`)**, 95% CI `[138.767, 139.761] s`, wall clock `16.70 s`, 0 failures, 0 warnings, 0 dropped output. Receipts: `.codex/tmp/subagent_wave4/sun_multi/{v11_l3_random30,base_h13_36,v11_h13_36}.json`.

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
| 2026-12-10 | Live **2:25.185 (#4, request 610, 50 runs)**; sim 2:25.277 (50 random runs, 0 warnings) | Wave-1 2× full-speed cold start, bidirectional snake static tables, inter-tier pre-move, 0.65s tight tier width, shared water guard, race-free short final wave | [20261210_v14_2m25.185s_85b6e96.py](history/20261210_v14_2m25.185s_85b6e96.py) |
| 2026-12-16 | Random sim **2:19.264** (30/30 runs, SD `1.332 s`, 0 warnings); 24-seed holdout `−6.064 s` (24/24) | All-9-rank online Cheapest-Insertion Open-TSP, race-free staggered fertilizer rescue, 22 flat move functions, growth-borrowing cutoff & safe `K_last` | [Current Script](../../scripts/lb_sunflowers.py) |

## Next Optimization Directions

- Random simulation mean is now **`2:19.264` (`139.264 s`, `−5.92 s` faster than live `2:25.185`)**. Conservation accounting shows `G=1` unified-clock `4×8` caps at `~99.1k Power` in 13 waves (dry-soil `C1–C3` losses leave 13 waves `~1k` short); reaching `#1 (2:08.603)` requires eliminating early dry-soil losses or discovering a penalty-free non-unified-clock global schedule. This round empirically ruled out `G=2/4/8/32` regional `wait_for` dispatch (`v5`: `71.3k@200s`), `K < 32` area shrinking, and `wait_unripe` spinning.

New directions follow the [Shared Strategy Selection Workflow](../../README.md#strategy-selection-and-elimination) to record mechanisms, budgets, confidence levels, and stop conditions; new results are written back to this page and the research status JSON.
