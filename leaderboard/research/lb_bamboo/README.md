# Bamboo · Multi-Drone (`lb_bamboo`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

Current script: [lb_bamboo.py](../../scripts/lb_bamboo.py). Account public best **3:01.444 (#3)**, faster than the previous account record of 3:50.962 by 49.518 s; latest headless simulation reaches **2:56.904 (176.904 s, Rust unbiased random 8/8 mean)**, improving on `PairHybridV4` (`2:57.454`) by ~0.50–0.56 s (not yet run live).

Public data sourced from the [Steam leaderboard](https://steamcommunity.com/stats/2060160/leaderboards/21488263/); fetch timestamp in [Public Snapshot](../../status_snapshot.md).

32 drones split into 16 parallel `2×32` row pairs (`PairHybridV5`), combining adaptive `1×32` vs. complementary `2×W` H/L closed-loop rectangles, deferred `m==2->4` low-noise conversion, and cycle-aware water allocation:
1. **16-way `2×32` adaptive routing + deferred `m==2->4` conversion**: `scan_row_here()` stops immediately on `m == 5` or `m == 2`, shrinking the pair sync barrier by ~3–4 s; H-loops convert `m == 2` byproduct tiles to `m == 4` at `hover(17)` during the Cycle-0 growth wait, while L-loops unify all `m == 4` conversions in a single post-scan pass.
2. **Cycle-aware water allocation (`water_plan_v5`)**: Separates loops by growth-limited vs. move-limited regimes — short H-rects (`n_steps <= 28`) unlock `cur_max` up to `0.87` once `tank >= 48` with lower gating (`1 + 38*low` / `30*low`), `1×32` H-rows stay anchored at `0.75..0.78`, and L-loops distinguish 3-pass growth-limited (`new_lowest < w_p1`, gate `8 + 38*low`) from 1-pass Pass-2-only (`w_p1 <= new_lowest < w_p2`, gate `28 + 68*low`) with a hard stop at `w_p2 = clamp((4/sweep - 1)*0.25 + 0.03, 0.26, 0.72)`.
3. **Early pass-2 skip + endgame**: Retains the early `f2` lock window (`cycle <= 3`, `unverified * 4 > num_crop`, `new_lowest < 0.65`), 470M water cutoff, and 484M `hover(0)` root harvest with anti-deadlock replant fallback.

2026-12-24 L3 dual-backend verification (`--syntax-only` valid, 4,583 AST nodes, 0 failures, 0 warnings):
- **Rust (`rust-tfwr-sim`)**: Dev seeds 1–20 paired **14/20 wins**, mean **-0.503 s** (`177.163` vs. `177.665 s`, 95% t-CI `[-1.017, +0.012] s`); independent holdout seeds 101–120 paired **13/20 wins**, mean **-0.520 s** (`177.234` vs. `177.754 s`, 95% t-CI `[-0.937, -0.103] s`; combined 40-seed 27/40 wins, `-0.511 s`); unbiased random 8/8 mean **2:56.904 (176.904 s)**, SD 0.528 s, SE 0.187 s, 95% CI `[176.462, 177.345] s`.
- **C# (`csharp-native`)**: Fixed seeds 1–2 parity check **2/2 wins**, mean **-0.564 s** (`177.523` vs. `178.086 s`, 0 warnings).

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason & Applicability | Reference Code |
| --- | --- | --- | --- |
| Per-plant two-flower cut then full replant; star-shaped empty-center traversal | Legacy official 978.167 s; star-shaped 705.024 s, watered variant 618.822 s | Repeated ascent/descent, replanting, and rescreening per plant; replaced by unified flower-node stump-preserving batching | [Legacy Archive](history/) (see version table) |
| Even/odd row split into 4/8 vs. 5/9 flower nodes | 3 seeds 341.866218 s vs. 320.617920 s (+6.63% slower) | Yield loss from lower flower-node group outweighs seed-selection wait savings | [20261110_rejected_grouped_rows.py](history/20261110_rejected_grouped_rows.py) |
| Field-wide unified first flower 6 | Mechanism premise invalid | Across differing terrain noise values, first flower can jointly reach 5 but not 6 | Mechanism check, no candidate code |
| Watering directly at flower-cutting height and continuing | Some seeds `flower_not_cut`, `done=False` | `use_water` resets flight altitude; must restore altitude before cutting | [20261107_rejected_efficiency_water.py](history/20261107_rejected_efficiency_water.py) |
| Ternary expressions or list multiplication initialization | Legacy efficiency report withdrawn | Unsupported by vanilla syntax/operators; rewritten with standard `if/else` and `append` and re-verified | [20261108_rejected_batch_v2.py](history/20261108_rejected_batch_v2.py) |
| Dense `get_time` busy-wait | Initial build hit 5M API cap at 108.776 game s with incomplete state; 16-`pass` build reached 208.241 game s in 15 s wall-clock with net 427847424 | First build invalid for efficiency; second was only a budget window. Replaced with whole-second rollover plus small-step tail wait, finishing 500M within the same compute budget | Original reports `bamboo-growth`, `bamboo-wait16`, and final source |
| 992-tile full-field `(5,9)` + row-tiered/priority watering + `growth3=4` | seeds 1..6 mean 197.55 s–216.7 s (old version 230.51 s) | Discrete +0.25 buckets across 992 tiles cause severe intra-/inter-row water skew and prolonged low-water periods; still 15+ s slower than 512-tile high-noise design | Temporary variants `multi_v3` / `multi_v24` / `multi_v25` |
| 8×4 compact blocks (discarding 480 byproduct tiles) | seeds 1..6 mean 220.5 s | Loses ~40M free unwatered byproduct, and non-simple loops risk double-stepping stumps and desyncing | Temporary variant `multi_v10` |
| 5-pass dual-noise hybrid `4->5->8->10->1` | Theoretical ODE 204–230 s | 5 passes × 32-step movement floor reaches 5.65 s, lower throughput than 3-pass high-noise primary | Theoretical ODE check `ode_compare.py` |
| Multi-drone third-flower rescreening `f3 == 14` | seeds 1..6 mean 191.55 s (vs. same baseline 191.12 s) | Rescreening adds extra `growth1=5` cycles and pass-3 time; net negative | Temporary variant `multi_v21` |
| Endgame switching `growth3` back to 5 or `amt=2` batch watering | `growth3=4->5` 185.71 s; `amt=2` 183.54 s (vs. 182.23 s) | In high-water phase, `growth3=5` wait increase outweighs +4.5% yield gain; `amt=2` creates uneven inter-row water during low-water phase | Temporary variants `multi_v27` / `multi_v32` |
| `4×32` local seam & `4×W`/`3×W` Hamiltonian block templates (`r2_goa_4x32`) | Rust seeds 1–2 `+2.257 s` slower (Stage 1 rejected); L1 steady-state only `+0.67%` | 4-row scan sync barrier, non-literal direction-list moves, and extra travel/planning overhead outweigh the modest steady-state template gain | `.codex/tmp/lb_bamboo_dec25/r2_goa_4x32.py` |
| Standalone cycle-aware water table without deferred scan (`r1_gob_v1..v4`, `r3_gob_v6_only`) | Rust seeds 1–6 `+0.069 s` to `+0.841 s` slower | Unlocking `cur_max > 0.75` early or throttling `1×32` H-rows at `w=0.72` without fast-scan phase alignment increases clamping waste and delays ramp-up on dense-H seeds | `.codex/tmp/lb_bamboo_dec25/r1_gob_*`, `r3_gob_*` |

## Historical Official Versions

Ordered by first commit date; archives contain the corresponding source code. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without category are labeled "Version Note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 1003.920 s (build 26462009, 8-round official full stats; request 340). | Recorded initial official full results for new single/multi-drone bamboo | [20261106_v01_16m43.920s_6110f76b.py](history/20261106_v01_16m43.920s_6110f76b.py) |
| 2026-11-06 | 978.167 s (build 26462009, 8-round official full stats; request 356). | Bamboo half-row horizontal patrol passed 8-round official stats | [20261106_v02_16m18.167s_12b7a11f.py](history/20261106_v02_16m18.167s_12b7a11f.py) |
| 2026-11-06 | 705.024 s (build 26462009, 11-round official full stats; request 363). | Empty-center 4-neighbor bamboo layout passed full single/multi-drone verification | [20261106_v03_11m45.024s_6c5c5e64.py](history/20261106_v03_11m45.024s_6c5c5e64.py) |
| 2026-11-08 | 618.822 s (local original-target 3-seed mean; watered build not run live). | Added real water-inventory refilling for underground bamboo and rice boards | [20261108_v04_10m18.822s_3ead00ef.py](history/20261108_v04_10m18.822s_3ead00ef.py) |
| 2026-11-09 | Not obtained (unified flower-node stump-preserving batching; local target passed, see doc). | Unified bamboo flower nodes and stump-preserving batch cutting to reach within 2× of #1 | [20261109_v05_1455c1aa.py](history/20261109_v05_1455c1aa.py) |
| 2026-11-09 | Not obtained (unified flower-node stump-preserving batching; not run live). | Matched vanilla parser syntax and fixed bamboo conditional expressions | [20261109_v06_be0e2c24.py](history/20261109_v06_be0e2c24.py) |
| 2026-11-15 | Live 3:50.962 (#7, request535 32-round mean); local sim 3-seed mean 3:49.753 (seeds 1..6 mean 230.507 s). | 32-drone full-field `f1=5, f2=9` unified flower-node stumps, altitude-4 rescreening patrol, and per-cycle +0.1 watering | [20261115_v07_3m50.962s_f589e139.py](history/20261115_v07_3m50.962s_f589e139.py) |
| 2026-11-25 | Live 3:01.444 (#3, request573 40-round mean); C# sim 40-round mean 3:01.292 (181.292 s). | 32-drone full-row high-noise primary `5->10->1` + unwatered `f1=5` byproduct + deferred rescreening + stage-13 cutoff | [20261217_v06_3m01.292s.py](history/20261217_v06_3m01.292s.py) |
| 2026-12-17 | C# sim random 30/30 mean 2:59.862 (179.862 s, SD 0.622 s, 0 warnings); fixed seeds 1–12 paired 12/12 wins (-1.904 s). | Binary-tree spawn, atomic row water-tier gating, `num_good <= 11` low-noise `4->8->1` dual mode | [20261217_v08_2m59.862s.py](history/20261217_v08_2m59.862s.py) |
| 2026-12-22 | C# sim random 30/30 mean 2:57.454 (177.454 s, SD 0.845 s, 0 warnings); Rust holdout seeds 101–120 20/20 wins (-2.191 s). | `PairHybridV4`: 16-way `2×32` adaptive routing (`1×32` vs. `2×W` complementary rects), monotonic water-tier gate, early pass-2 skip | [20261222_v09_2m57.454s.py](history/20261222_v09_2m57.454s.py) |

## Next Optimization Directions

- This version decisively beats `#3 (3:04.628)` and strongly satisfies live-run eligibility (sim `3:01.292` is far faster than public live `3:50.962` and only `+7.4%` behind `#1 2:48.856`); prioritize an official live submission to break into the top 3.
- To push toward `#1 (2:48.856)` next, ODE analysis indicates that decoupling the 32 drones across large high-/low-noise connected clusters into independent 3-pass loop pools (~16 drones on 503 high-noise `5->10->1` + ~16 drones on 489 low-noise `4->8->1` with zero collisions) has a theoretical ceiling around ~145 s, making collision-free cross-block routing worth pursuing.

Record mechanisms, budgets, confidence levels, and stopping criteria for new directions per the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination); write new results back to this page and the research state JSON.
