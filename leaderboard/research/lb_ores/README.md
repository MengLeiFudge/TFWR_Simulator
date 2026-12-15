# Quartz Ores · Multi-Drone (`lb_ores`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

The vanilla-scenario random simulation mean is **1:16.588**, which is **8.733 seconds** faster than the previous version's random mean. On 2026-12-13, request `632` completed 94 runs in 273.127 wall-clock seconds, achieving a live-game mean of **1:16.711 (Steam #3)**, 8.163 seconds faster than the previous account record of **1:24.874**. [Current Script](../../scripts/lb_ores.py) · [Steam Leaderboard](https://steamcommunity.com/stats/2060160/leaderboards/21444636/) · [Public Snapshot](../../status_snapshot.md)

- **32-drone tree-based spawning.** Shares a 45°-rotated lattice sorted by toroidal distance. Each step splits the worker range in half, with the newly spawned child drone and the current drone continuing to dispatch their respective halves. The deepest branch requires only five serial spawns; drones are awaited level by level on collection, and the map resets only after all drones finish.
- **`z=-31` pre-collapse with opportunistic iron mining.** Normal cycles dig down from lattice anchor points, using collapse to reduce overburden on the first needle while setting iron-cluster refill targets to 1,200 on the first cycle and 1,000 on subsequent cycles. When iron stock is below 500 and the drone holds coal, it calls `prospect_iron()` to replenish iron. At least 32 iron is reserved before every quartz prospect to cover concurrent prospecting. If the remaining quartz deficit is at most 3,200 and iron stock is at least 250, the closing cycle switches to a shallow `z=-8` anchor.
- **Capping the final dig before map reset.** Normal cycles are timed from spawn start: new overburden digging stops at 11.10 seconds, and new quartz digging stops at 11.55 seconds. Targets projected to be unreachable in time are abandoned directly. Both adjacent exposed ore and probe-located quartz check the cutoff time and total yield before digging. When starting a cycle with a deficit of at most 4,000 quartz, overburden clearing and iron-refill digs also check before digging whether the target has already been met.
- **Locating ore needles via integer roots.** Adjacent exposed quartz is mined directly. Standard L-shaped probe points advance two steps along the way. When column depths differ, the two coordinates are expressed as linear functions of depth, substituted into the 3D squared-distance equation, and solved directly for integer roots. If offset tracking fails, resampling starts from the drone's current position to avoid computing with stale coordinates. When multiple ore blocks interfere with ranging, a fourth corner is probed and Voronoi gradient escape is retained.

| Validation | Completed Runs | Mean and 95% CI | Game s / Wall-Clock s |
| --- | --- | --- | --- |
| Native fixed seeds 1–24 | 24/24 each (old/new) | `85.468 → 76.524` s, paired diff `−8.944` s, 95% CI `[−9.979, −7.909]` s | `2,051.234 / 15.24` → `1,836.585 / 15.34` |
| Holdout seeds 17–24 | 8/8 each (old/new) | `84.389 → 75.942` s, paired diff `−8.447` s, 95% CI `[−10.604, −6.290]` s | Included in the 24-run pairing |
| Vanilla-scenario random sampling | 30/30 | `76.588` s, SD `1.166` s, SE `0.213` s, 95% CI `[76.152, 77.023]` s | `2,297.633 / 19.13` |

All three validation suites used vanilla build `26732695`, all reached `20,000 Quartz` with 0 failures, 0 warnings, and 0 dropped outputs. Vanilla syntax check passed with 3,927 AST nodes. Random sampling used `game_leaderboard_random` with 5 parallel background workers. [Fixed-Seed Pairing](../../../.codex/tmp/ores-v2/pairs24-guard.json) · [Holdout Pairing](../../../.codex/tmp/ores-v2/pairs-holdout-guard.json) · [Random Sampling](../../../.codex/tmp/ores-v2/random30-guard.json)

In diagnostics on the same seed 1, the cycle-logged build reduced average unbilled time per drone from 12.57 s to 4.79 s. The first six cycles took about 11.9 s each, mining 18,704 quartz in total, and the shallow-anchor closing cycle took 6.24 s to finish the remaining 1,296 quartz. [Native Per-Cycle Output](../../../.codex/tmp/ores-v2/tail_trace.json) · [Source Hot Spots](../../../.codex/tmp/ores-v2/tail_hot.json)

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Three synchronized stability-layered digging rounds at 37/42/47 | Seed 1: 330.412 s vs. 153.742 s | Only ~10% more ore, while movement and barren deep digging doubled | [20261107_rejected_trench_layers.py](history/20261107_rejected_trench_layers.py) |
| Legacy partitioned paid Quartz prospecting (8 drones on `-31` anchor shafts + trench-grid fallback) | Slower than adjacent trench grid | Left 24 drones idle, dug three `-31` shafts every 4 rows, and fell back to full trench grid after just 1 prospect | [20261107_rejected_efficiency_targeted.py](history/20261107_rejected_efficiency_targeted.py) |
| Dual-shaft / quad-shaft local sampling | Quad-shaft official 637.147 s, initial 867.389 s | Frequent respawns and incomplete spatial coverage; later replaced by adjacent trench grid | [Legacy Archive](history/) (see version table for multiple branches) |
| Standalone coal-to-iron pre-funding cycle (`multi_v3`/`v4`) | 6-seed mean `150.9~185.0s` | Duplicate enqueuing in `CoalFeature` BFS left ~60% of 32×32 columns without coal, so repeated funding took 40~70s; replaced by `z=-31` passive iron mining + iron clusters | Reproducible from current logic; conclusion retained |
| Strict `8×8` two-drone paired partitions + far-distance abandon (`multi_v6`) | 6-seed mean `112.121s` | 5 drones exited early at `t=1.4s` due to `far_steal`, dropping fleet utilization to ~62%; replaced by wall-free 45° lattice + Voronoi escape | Reproducible via current parameters; conclusion retained |
| Digging `-31` only when low on iron and shallow anchor `-8` otherwise (`multi_v11`) | 6-seed mean `90.444s` (SD `2.61s`) | Slightly slower than full-cycle `-31` pre-collapse (`88.577s`, SD `1.65s`), because shallow-anchor cycles lack map-wide pre-collapse for the first needle and need mid-run iron top-ups | Reproducible via current parameters; conclusion retained |
| `z=-32` pre-collapse (without changing shallow check) and `t_start=14.5s` | 6-seed mean `89.768s` / `92.738s` | `z=-32` lost the `z0>-32` 2-step corner fast path, and extending `t_start` under 6 cycles failed to compress into 5 cycles while lengthening the first 5 cycles | Reproducible via current parameters; conclusion retained |
| Varying L-shaped probe direction by drone ID | Offline 8-seed mean `90.270 → 90.879` s | Confirmed wasted needle-collision moves dropped from 361 to 185 steps, but overall run became slower | [Direction-Bias Screen](../../../.codex/tests/a-ores/screen-finish.json) |
| Extending normal-cycle soft cutoff to `15.5s` to push for 5 cycles | Offline 8-seed mean `91.186` s; only 1 seed finished in 5 cycles | First 5 cycles averaged ~3,865–3,933 Quartz each, so a 6th cycle remained very common | [Late-Cutoff Screen](../../../.codex/tests/a-ores/screen-late.json) |
| Skipping one `clear()` to keep digging the next quartz chunk | Offline 3-seed mean `95.722` s vs. baseline `91.719` s | Two seeds took 6 cycles and one took 7; cross-layer continuation cost exceeded resetting | [Continuous-Dive Screen](../../../.codex/tests/a-ores/screen.json) |
| Stretching cycle duration to push for 5 cycles or adding budget to late cycles | 6-seed mean `78.865–82.475` s | Extra time did not reliably eliminate a map reset; normal cycles capped at 11.10 / 11.55 s averaged `77.129` s on the same seeds | [Long-Cycle Screen](../../../.codex/tmp/ores-v2/timings/fast_screen_summary.json) · [Late-Extension Screen](../../../.codex/tmp/ores-v2/closing/fast_screen_summary.json) |
| Deeper pre-collapse and deeper shallow anchor | `z=-32` pre-collapse `77.570` s; `z=-12` closing `77.611` s | On the same seeds, `z=-31` pre-collapse with `z=-8` closing averaged `77.130` s | [Depth Screen](../../../.codex/tmp/ores-v2/tail/fast_screen_summary.json) |
| Skipping overburden deeper than 5 layers before reset, or closing from the surface when deficit ≤1,600 | 2-seed means slower by `0.737` s and `0.611` s respectively | Both approaches were eliminated in 2-seed screening | [Endgame Screen](../../../.codex/tmp/ores-v2/endgame/fast_screen_summary.json) |

## Historical Official Versions

The table below is ordered by first commit date, with archived source code from each release. Full-run notes preserve the original reporting basis; early records with only filename timestamps and no category specified are labeled "version note" and are not treated as official local benchmarks.

| Date | Result (Live / Simulated / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 867.389 s (build 26462009, 9 official full runs; request 346). | Established official live-game baselines for the remaining ten underground leaderboards | [20261106_v01_14m27.389s_effd70d1.py](history/20261106_v01_14m27.389s_effd70d1.py) |
| 2026-11-06 | 637.147 s (build 26462009, 12 official full runs; request 373). | Reused shared map preparation across quad-shaft sampling for single- and multi-drone ores | [20261106_v02_10m37.147s_7acb6913.py](history/20261106_v02_10m37.147s_7acb6913.py) |
| 2026-11-25 | 152.024 s (build 26462009, 48 official full runs; request 434; public account 151.307 s; build 26732695 6-seed sim 154.527 s). | 32 drones digging exclusive adjacent x-trenches blindly to -39 and chasing contiguous Quartz; superseded by 45°-lattice 1t prospecting | [20261125_v03_2m32.024s_d30b5f59.py](history/20261125_v03_2m32.024s_d30b5f59.py) |
| 2026-11-25 | 90.326 s (build 26732695, 80 random runs totaling 7,226.053 game seconds). Live request 568 full official mean 1:30.487 (#4). | Rotated lattice, serial spawning, shallow-anchor prospecting, and needle offset tracking | [20261125_v04_90.326s_5d1768a.py](history/20261125_v04_90.326s_5d1768a.py) |
| 2026-12-06 | Simulated `85.321` s (build 26732695, 85 random runs). Live request `621` full official mean `1:24.874` (#3). | Tree-based spawning, `z=-31` pre-collapse, and integer-root localization across differing column depths | [20261206_v05_85.321s_31df59f6.py](history/20261206_v05_85.321s_31df59f6.py) |
| 2026-12-13 | Live 1:16.711 (#3, 94 runs, request 632), simulated 1:16.588 (30 runs) | Endgame digging cutoff by remaining target deficit with pre-dig completion rechecks | [Current Script](../../scripts/lb_ores.py) |

## Next Optimization Directions

- Combine the remaining deficit at the start of cycle 6 with overburden cost to quantify the threshold between taking one extra cycle versus extending the current cycle.
- Audit actual movement costs of late-cycle detours and prioritize reducing long empty runs after another drone clears a target.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
