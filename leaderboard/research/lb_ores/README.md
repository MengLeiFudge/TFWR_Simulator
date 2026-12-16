# Quartz Ores · Multi-Drone (`lb_ores`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

On 2026-12-16, on native build `26732695` under `game_leaderboard_random`, **30/30 runs completed** with an unbiased mean of **1:07.964 (`67.964 s`)**—**8.624 seconds faster** than v06 (`1:16.588`) and **crushing Steam public `#1` (`1:13.784 / 73.784 s`) by `−5.820` seconds** (30-run range `1:05.323–1:13.524`, **30/30 runs faster than `#1`**, 0 failures, 0 warnings, 0 dropped output)! Independent 24-seed holdout averaged **1:07.449 (`67.449 s`)**. The prior live record from v06 is **1:16.711 (Steam #3, request 632, 94 runs)**; this build is ready to claim World `#1` upon user authorization. [Current Script](../../scripts/lb_ores.py) · [Steam Leaderboard](https://steamcommunity.com/stats/2060160/leaderboards/21444636/) · [Public Snapshot](../../status_snapshot.md)

This version (v08 / `ores_v3`) refines the v07 `Pair16` cooperative paradigm across the entire hot path:
- **`Pair16` Stay-at-Shaft Cooperative Domino Jackhammer (`−7.7 s`)**: 16 pairs share `z=-31` anchor shafts; Partner 0 launches Vein #1 from `z=-31` with 0 split moves and immediate C1 chasm-stepping while Partner 1 expands oppositely.
- **Crater-Exposed Surface Iron Sweep + Lean Dynamic Iron Cap**: 16 craters expose `28.4` naked Iron columns per board (0 Coal, 0 overburden), dynamically capped by remaining Quartz deficit to trim leftover Iron.
- **Non-Blocking Zero-Barrier Adaptive `clear(t_clear=9.8s)`**: Tightens round horizon from `10.4 s` to `9.8 s` (`t_min_adapt=6.5 s`, `min_active=24`), cutting sparse late-round chases and keeping idle wait at `~0.4 s`.
- **Expanded C1/C2 Single-Dig Bulldoze + Full Hot-Path VM Diet**: Lowers C1 floor to `z_here <= -20` and C2 threshold to `z_next - 3*z_here >= 66`, inlines frequent probes/removes hot checks/hoists enums/uses `dx*dx` over `** 2`, saving another `−1.29 s` over v07.

| Validation | Completed Runs | Mean and 95% CI | Game s / Wall-Clock s |
| --- | --- | --- | --- |
| Dev fixed seeds `1–12` (vs v07) | 12/12 each | `68.784 → 67.636` s, paired diff `−1.148` s (10/12 faster) | Wall `4.71` s |
| Holdout seeds `13–36` (vs v07) | 24/24 each | `68.740 → 67.449` s, paired diff `−1.291` s, 95% CI `[−1.676, −0.906]` s (22/24 faster; `−9.235 s` vs v06) | `1,618.776 / 10.38` |
| Vanilla random sampling | 30/30 | **`67.964` s (`1:07.964`)**, SD `2.037` s, SE `0.372` s, 95% CI `[67.204, 68.725]` s, range `65.323–73.524` s | `2,038.920 / 11.77` |

All three validation suites used vanilla build `26732695`, all reached `20,000 Quartz` with 0 failures, 0 warnings, and 0 dropped output; native `--syntax-only` passed with 0 errors (887 lines), `micro_audit.py` reported **0 findings**. Receipts: `.codex/tmp/subagent_wave4/ores_multi/{screen_v3/fast_screen_summary,v3_h13_36,v3_l3_random30}.json`.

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
| 2026-12-13 | Live 1:16.711 (#3, 94 runs, request 632), simulated 1:16.588 (30 runs) | Endgame digging cutoff by remaining target deficit with pre-dig completion rechecks | [20261213_v06_1m16.711s_c64f64d.py](history/20261213_v06_1m16.711s_c64f64d.py) |
| 2026-12-16 | Random sim **1:08.855** (30/30 runs, SD `1.091 s`, 0 warnings); 24-seed holdout `−7.944 s` (24/24) | `Pair16` cooperative 2-drone domino jackhammer, crater-exposed iron sweep, zero-barrier adaptive `clear()`, and exact single-dig C1/C2 chasm-stepping bulldoze | [20261216_v07_1m08.855s_8a4daef.py](history/20261216_v07_1m08.855s_8a4daef.py) |
| 2026-12-16 | Random sim **1:07.964** (30/30 runs, 0 warnings, **`−5.820 s` faster than public `#1 1:13.784`**); 24-seed holdout **1:07.449** (`−1.291 s`, 22/24) | Tightened `t_clear=9.8s`, expanded C1/C2 bulldoze thresholds, lean dynamic iron cap, and full hot-path VM diet | [Current Script](../../scripts/lb_ores.py) |

## Next Optimization Directions

- Random simulation mean has reached **`1:08.855` (`68.855 s`, 30/30 runs at least 3.1 s faster than public `#1 1:13.784`)**, ready to claim World `#1` live upon user authorization. Further extreme-time headroom includes tuning `t_clear` / `min_active` / `iron_cap`, `Pair16` anchor layout, and late-cycle reset thresholds toward `~65–67 s`.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
