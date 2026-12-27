# Bamboo · Multi-Drone (`lb_bamboo`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_bamboo` · `Core:c40433ef7f29` · **bamboo ≥ 500,000,000** · No single-drone restriction · Full unlocks · Starting stock power=1000000000, rice=1000000000

**Only L0.3 is open.** L=90.673 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥90.673 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** For 1024 points (97+x/2,97+y/2) take absolute local coordinates u,v per Noise 674–708 for offsets (1,0),(0,1),(0,0),(1,1),(1,−1),(−1,1),(2,0),(0,2). The maximum sum of max(0,2−u²−v²)⁴(5max(u,v)+2min(u,v))/47 is below 0.865, so rounding gives zero or one. Flower indices 0,1,2 cap heights at 6,11,16. A cut of k pays 128k². Advancing, staying, dropping one or dropping two indices bounds k by 1,5,10,15, hence 3k²+224Δi≤227 for a retained root. With index reset and a planting, a full cut permits 454. Telescoping implies at least 51625 planting and cutting events under these transitions. Entry can perform a cut. Compare regeneration and full removal.

Evidence · Noise 144–148,189–228,674–708 · WorldFeatures 525–645,668–678 · Farm 309,773. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Cut early while growth binds.** WorldFeatures 572–683. Reserve one pivot and 31 plants per row, screening for 4 and 8. Leaving after cutting to 8 raises height to 9. Three more stages suffice to cut from 12 to 1 and reset. Over 3+4+3 intervals, the cuts pay 1+1+121=123, or 12.30 per interval versus 138.667/12 for equal biases with a fixed full-growth allowance. Full flowers win when movement covers the two extra stages. Continuous equal water across 992 plants at 1% decay per second gives 3552t−256000(1−exp(−0.01t))=39062500/123 or about 144.5 s. Screening, occupancy and slow rows remain outside the model.

**Internal comparison (176.904 s simulated reference).** About 32.4 s remain. Charge screening, watering and occupancy on the same slow row without assuming synchronized ages.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [WorldFeatures.cs L525,573,595,625,668](../../../local_simulator/headless/Native/WorldFeatures.cs#L525) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

Each plant spends 128 rice. Position noise and draws determine flowers. Measurement gives the next flower level minus one. Entry cuts by flight height and exit can advance growth immediately. Explicit harvesting separately checks Harvestable.

Consider a departing drone while another hovers low. Record all entries and exits per stalk. Restart the growth window at the last blocker’s departure. Compare private short loops and relays, including blocked planting at zero height.

Source lines · WorldFeatures 525–645,668–683 · Farm 307,595

**Conditional check.** Lengths (2,6) and (4,4) have the same mean but pay 5,120 and 4,096, a 25% difference. Preserve the length distribution and growth blockers.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). WorldFeatures 511–645, 668–683. Planting draws three flower positions. Cutting k pays 128k² once. Start at height one, i indexes the next flower. No digging means no perlite. A surviving cut can force at most one growth. Unblocking cannot duplicate maturation. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** Give the initial unit to the last cut and each earlier cut one forced regrowth. Thus Σ(k−1)≤G, the natural and fertilized growth count. For 1≤k≤16 above, k²≤1+17(k−1). Farm 251–323, 520–540, 760–778 and Execution 1898–1911 disallow hovering through bamboo. Resizing can cut at the origin once, spawning does not cut. Grant one immediate cut per slot then the fastest dinosaur step. C≤slots×(1+⌊T/0.00543213⌋). World 1282, 1328–1381, 1522 and Farm 982–983, 1328–1343 give zero growth variance. Allow 0.999 dry seconds per stage, one stage per bag and no evaporation. For area A and s=min(T,A/6.4), G≤⌊(AT+12.8s²+4A(T−s))/0.999⌋+⌊0.8T⌋. Find the last whole millisecond with insufficient 128(C+17G). At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=90.673 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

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

**2026-12-28** · Leave a gap before the longest low-flower segment of a high row. Cross it at 4 and 7 on the first two passes and climb to 5 and 10. The estimate of 24.37 million extra bamboo assumes 82 cells, 86 extra units per cycle, 27 cycles and a multiplier of 128. Both cuts require growth above flight height, as shown in WorldFeatures 553–607 and 668–683. Against 177.185 s on Rust seeds 1–2, fixed reserves added 1.017 s. Watering based on the high segment minimum saved 0.097 s but stopped after three pairs at +0.444 s. Compensating for climb time added 0.441 s at the first screen. All missed 173 s. Water and timing effects remain confounded. See `.codex/tests/wave3/bambooSteps/`. Screening took 1.49, 1.04, 2.84 and 0.95 wall seconds.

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

Complete L0.3 first. Prove the following in order before implementation.

Require Σk²≥3,906,250. Compare unequal regions and asynchronous handoffs using the time between departure and reentry, shared-cell blocking and final crossing. Threshold tests cover only the chosen partition.
