# Quartz Ores · Single-Drone (`lb_ores_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

Current script: [lb_ores_single.py](../../scripts/lb_ores_single.py). Public account best is **5:37.567 (#1)** (2026-12-16, request `650`, 22 official full runs, wall-clock 7.7s), **4.690 seconds** faster than the prior Steam #1 (`5:42.257`) and **5.185 seconds** faster than the account's previous 5:42.752. Full local random sampling under vanilla leaderboard conditions averages **5:40.530**.

Public leaderboard data is sourced from the [Steam leaderboard page](https://steamcommunity.com/stats/2060160/leaderboards/21444637/); latest fetch timestamps, #1/#3/#10 times, and gaps are listed in the [Progress Overview](../../leaderboard_progress.md) and [Public Snapshot](../../status_snapshot.md).

**Core Strategy**:
- **Single shallow anchor shaft + collapse-free neighbor anchors**: Each cycle digs only a single pure-Dirt (`h=1`) shallow anchor shaft at `(0,0)` to `z=-8` (falling back to `-11` when needed), leveraging Dirt `autodestroyWhenDugBeside` to collapse `(1,0)` and `(0,1)` automatically for free. This completely eliminates roughly 45 Rock (`h=2`) digs from the old three `-31` anchor shafts while locating the first needle via a 2-step corner L-probe (searching only full needle tops in `-32..-39`).
- **In-place chained prospecting from needle bottom + dual-mode `O(1)` parity-pruned solver**: After mining each needle, the drone does not return to the anchor; it chains directly from the needle bottom and two orthogonal same-depth neighbors (already collapsed for free to `z0+1`) to lock onto the next nearest needle, saving return travel and maximizing reuse of existing deep collapse cones. The solver supports both cross-layer vertical needle `dz=0` `O(1)` solving and single-block `O(1)` parity-prechecked linear equations, while using 1t `get_ground_type(dir)` to opportunistically harvest exposed adjacent quartz for free.
- **70% needle `(±1,±1)` offset tracking + diagonal orthogonal-bridge collapse**: If `r0≤2` after mining the upper segment of a needle, 1–2 steps pinpoint an orthogonal or diagonal offset lower segment. For diagonal offsets, digging 1 block at an already-deep orthogonal bridge triggers collapse to uncover the lower segment, saving 3 high-hardness Chunk 2 blocks (`h=6..10`).
- **Voronoi gradient escape replacing blind guesses and full-trench fallbacks**: When a four-point L-probe has no exact solution (sitting on an equidistant Voronoi ridge between two needles), the drone does not blindly dig a guess shaft or fall back to the 64-column `ore_trench`; instead, it steps once toward the minimum-distance corner to escape the ridge and re-solves exactly, sharply reducing misdigs and tail variance (SD dropped from `~43.6s` in the legacy version to `12.3s`).
- **Safe Rock wavefront approach + low-cost iron funding**: Between needles, unless a toroidal shortcut is better, the drone advances a single-step wavefront along deeper neighbors at `z=-31→-32` (`h=2` Rock) to clear overburden without ever damaging the `-32..-47` quartz layer. Iron funding digs spaced shafts at `(0,0)/(4,4)` to avoid collapsing away coal; combined with 1t opportunistic harvesting of adjacent exposed iron clusters and a dynamic iron cap, a full run normally needs only one initial funding pass (~2s) to stay self-sufficient.

**Simulation and Live-Game Records**:
- Full random game sampling under official conditions (C# build `26732695`, `game_leaderboard_random`, `leaderboard_has_overrides=false`, `jobs=2`): **22/22 runs completed (0 failures, 0 warnings, 0 truncations), totaling `7,491.654` game seconds, mean `340.530s` (`5:40.530`), SD `12.304s`, SE `2.623s`, standard 95% CI `±5.455s`, adaptive-stopping 95% CI `±9.827s`, range `314.792s ~ 358.863s`**.
- Paired seeds 1..6 comparison (same build `26732695`): previous official version `542.903s` → new version **`335.750s`** (SD `9.07s`, `-207.153s` / `-38.2%`).
- On 2026-12-16, live-game request `650` completed 22 official full runs with a mean of **5:37.567** (`337.567s`, range `5:14.951–5:57.876`, wall-clock 7.7s), retaking Steam **#1** by `-4.690s` (previous live run request `565` averaged `5:42.752`). See the historical versions table for earlier official live references.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Requiring three nearest-distance spheres to intersect the same ore block | Seed 1: 723.429 s | Each nearest ore block can differ, causing frequent mislocalization and fallbacks | [20261107_rejected_prospect_funded.py](history/20261107_rejected_prospect_funded.py) |
| Full-coverage trench grid | 3 seeds: 694.006 / 745.302 / 683.232 s | Digging and movement cost of single-drone full coverage outweighed paid-prospecting value | [20261107_rejected_trench_sweep.py](history/20261107_rejected_trench_sweep.py) |
| Full-field layer-by-layer stripping | Only 3,432 / 4,000 Quartz in 7,200 s | Heavy barren digging and collapse losses; failed to reach target | [Legacy Archive](history/) (see version table for multiple branches) |
| Four shafts | Official 1,069.625 s, initial 1,279.818 s | Preparation could be amortized, but barren-shaft searching was not eliminated | [Legacy Archive](history/) (see version table for multiple branches) |
| Chunk 2 high-hardness (`z≤-32`) wavefront stepping (`single_v4`) | 6-seed mean `359.839s` (vs. `single_v3` `352.622s`) | `h=6..10` stepping tended to over-dig and damage shallow `-32` needle tops, adding `+17s` net digging time | Reproducible from current logic; conclusion retained |
| Lowering initial/passive iron cap to 64 (`single_v5`) | 6-seed mean `353.360s` (vs. `single_v6` `350.841s`) | Occasional mid-run iron shortages triggered a second standalone funding pass, adding extra `clear()` and coal-digging overhead | Reproducible via current parameters; conclusion retained |

## Historical Official Versions

The table below is ordered by first commit date, with archived source code from each release. Full-run notes preserve the original reporting basis; early records with only filename timestamps and no category specified are labeled "version note" and are not treated as official local benchmarks.

| Date | Result (Live / Simulated / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 1279.818 s (build 26462009, 6 official full runs; request 347). | Established official live-game baselines for the remaining ten underground leaderboards | [20261106_v01_21m19.818s_effd70d1.py](history/20261106_v01_21m19.818s_effd70d1.py) |
| 2026-11-06 | 1069.625 s (build 26462009, 7 official full runs; request 376). | Reused shared map preparation across quad-shaft sampling for single- and multi-drone ores | [20261106_v02_17m49.625s_7acb6913.py](history/20261106_v02_17m49.625s_7acb6913.py) |
| 2026-11-25 | 548.381 s (build 26462009, 14 official full runs; request 436; public account 534.068 s; build 26732695 6-seed sim 542.903 s). | Three corner `-31` anchor ranging shafts + sphere exclusion + full-map trench-grid fallback; superseded by single shallow-anchor chained prospecting + offset tracking + Voronoi escape | [20261125_v03_9m08.381s_d30b5f59.py](history/20261125_v03_9m08.381s_d30b5f59.py) |

## Next Optimization Directions

- If further trimming the final ~5–10 seconds after live regression (currently pure mining of 500 quartz blocks has a lower bound of `195.1s`, remaining overburden is ~`127s`, movement `20s`, and interpreter only `~6s`): explore selecting lighter-overburden bridges via 1t `get_hardness(dir)` without losing ore, and exact deficit-based iron control on the final cycle.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
