# Pyramids · Single-Drone (`lb_pyramids_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_pyramids_single` · `Core:c40433ef7f29` · **power ≥ 30,000** · Single drone · Full unlocks · Starting stock empty

**Only L0.3 is open.** L=20.247 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥20.247 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** Maximum width 7, at most 196 power, at least 154 towers before consumption. Three to six distinct missing columns give expected fill volume 4.5Σⱼ(s−2j)²/s² over positive widths, 7.714 at maximum size before selection. Start at first discovery. Top digging can trigger completion, harvesting is separate. Compare streaming repair with screening first, including the final route to center.

Evidence · World 2325–2392,2424–2440,5624–5676 · Farm 390 · Execution 2158. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Fixed width 5 versus selective width 7.** Core 13290 and 15639 forbid planting. Farm 2396–2429 forces the selected feature. World 5617–5678 gives only size 5 on width 5. Among 13 depth offsets, accepting the top two with an intact center has uniform probability (2/13)(1−4.5/25), or 7.93 draws per acceptance. Four exterior holes occur with conditional probability C(16,4)/C(25,4)=14.39%. The two widths give 100 and 196 power. Compare total cycle time per net power, including selection and retirement. At equal power drain rates width 7 must finish in less than 1.96 times the width-5 cycle. Account for collateral collapse by depth before choosing.

**Internal comparison (671.668 s simulated reference).** Even without power drain, 300 size-5 towers allow 2.24 s each including screening 7.93 maps on average.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L2304,2328,2341,2384,2424](../../../local_simulator/headless/Native/World.cs#L2304) · [Farm.cs L390](../../../local_simulator/headless/Native/Farm.cs#L390) · [Execution.cs L2158](../../../local_simulator/headless/Native/Execution.cs#L2158) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig enabled, plant disabled · generation inputs PyramidFeature (3, 32) · [Shared rules](../README.md#resource-board-premises)

Draw an odd width under the current cap and reduce the cap on placement failure. Accepted widths need not be uniform. Track column deficits, material class, support and top clearance. Do not mix sand and color. Separate completion, flower creation, harvest and power debit.

On side eight, widths five and seven pay 100 and 196. Even with only sevens and no drain, 154 towers are needed. Condition acceptance on discovery time, exposed column holes and net remaining power. Charge empty searches and late discovery of deep holes separately.

Source lines · World 2325–2330,2341–2392,5624–5666 · Farm 390–411 · Execution 2158

**Conditional check.** 154 width-seven towers yield 30,184 with 184 spare. Each width-five substitution costs 96. Two lose 192. Spending above 88 rules out even one substitution at that count.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). Simulation 168 forbids planting. Power comes only from harvesting restored towers. World 2304–2393, 2424–2467, 5625–5678 remove three to six distinct columns. A placement or exposure can complete the tower. It disappears and a ripe flower pays 4w² without the ordinary bonus. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** Only mushrooms are pushable and none occur here. Collapse removes blocks. Tilling cannot create sand or color. Each missing column requires a placement consuming one block, plus a harvest per tower (Farm 390–411, Execution 1721–1749, 2158). Grant width 7/29 and zero drain. At least 154/45 towers require four standard actions each. With 1 slots, 616 actions need ≥123000 ticks even granting all workers up front and waiving the last window. Each slot submits once per 200 ticks. Replacing it incurs spawn delay. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=20.247 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

On 2026-12-29, upgraded to **v11 (`SetNode` deduplicating reroll + `dir_choose` CW/CCW routing + flat-tuple solver — cumulative `−4.517 s` vs v09, breaking 670 s!)**:
- **Rust 8-seed paired (`1..8 --repeatable` vs v10)**: `671.936 → 669.406 s` (**`11:09.406`, `−2.530 s`, 8/8 full sweep**, `2.11–3.06 s` faster on every seed, 0 errors).
- **Native C# seed 1**: `679.098 → 675.820 s` (**`−3.278 s`**, cumulative **`−4.435 s`** vs v09, total VM `8.51 → 6.24 s`, reroll loop `3.35 → 1.48 s`, 0 errors); `--syntax-only` passed.
- **Core changes**: (1) exploits `Language.cs:2250` `SetNode` deduplicated size pricing + 1t `PySet.PyEquals` (`{g0, gE, gN, get_ground_type(W), get_ground_type(S)} == RSET`, cutting reroll VM from `5t → 2t/iter`, `−1.87 s`); (2) caches `g0/gE/gN` + `for _ in range(300)` (`−543` `get_ground_type`, `−300` `num_items`); (3) routes CW on intact `(0,0)` Dirt when `gN==Rock, gE!=Rock` to unlock tail `go_01`; (4) flat-tuple `M1..M128 / HA0..HA7 / B3_0` solver tables. Receipts: `.codex/tests/attack/lb_pyr_v11/`. Archived v10 to `history/20261229_v10_sim_11m11.936s.py`.

*(2026-12-29 v10)* Dirt-start at `E/N` when `(0,0)` is Rock + `x↔y` mirror shared Stage 2/3 (Rust 8-seed 8/8 `−1.987 s`, C# s1 `−1.157 s`).

*(2026-12-27 v09)* Interleaved L2 endgame unrolling in `s2_intact`/`s2_repaired` + exact 3-tile TSP: under the physical support invariant `(ADJ_MASK[q] & mid_m) == 0`, directly unrolls interleaved `n_rem=1,2` + unlocked `n2_m` endgames (skipping tail `s3` calls) and exact `n2==3` TSP while preserving `get_pos_z() == -3` completion detection and `s2_cen0` invariants.
- **Rust default random (`30/30` runs)**: **`11:11.668` (`671.668 s`)** (SD `8.568 s`, range `657.782–691.777 s`, 0 warnings, 0 failures).
- **Rust 40-seed paired vs v08**: fixed `1..20` `675.437 → 675.278 s` (**`−0.159 s`**, `19/20` wins, 95% CI `[−0.219, −0.100] s`); holdout `101..120` `670.223 → 670.007 s` (**`−0.216 s`**, `19/20` wins, 95% CI `[−0.287, −0.145] s`).
- **Native C# seed 1**: `680.420 → 680.255 s` (`−0.165 s`, 0 warnings); passed `--syntax-only` and `micro_audit.py` (0 HIGH / 0 MEDIUM). Exact 30,000-pyramid DP confirms interleaved endgame headroom is capped at 9.80 steps/305 pyramids (`0.32 s`), mostly captured by v09. Archived v08 to `history/20261224_v08_11m15.459s.py`.

On 2026-12-24, upgraded to **v08 (0-tick static-function outer-ring FSM + swapped branch order + 3-way `cen_state` Stage 2/3 specialization + `MFN`/`TO_CEN`/`D8` unrolled tails — cumulative `−12.8 s` vs v06, projecting `~11:11.5` live, `~3.63 s` faster than Steam `#1 11:15.15`)**:
- **Rust OS-entropy random (`30/30` runs, `20,263.8` game-s)**: **`11:15.459` (`675.459 s`) ± `3.546 s`** (95% CI `[671.913, 679.005] s`, `−4.649 s` vs v07 `680.108 s`; unseen `seeds 101..125` mean **`670.827 s`**, `−4.639 s`, **`25/25` wins**).
- **Rust 40-seed paired (`dev 1..20 + holdout 31..50`) vs v07**: Dev `680.064 s → 675.437 s` (**`−4.627 s`**, **`20/20` wins**, 95% CI `[−4.692, −4.563] s`), Holdout `678.944 s → 674.286 s` (**`−4.659 s`**, **`20/20` wins**, 95% CI `[−4.707, −4.610] s`).
- **Native C# 4-seed paired (`1..4`) vs v07**: `674.783 s → 670.205 s` (**`−4.578 s`**, **`4/4` wins**, `−12.426 s` vs v06 `682.631 s`, `0` failures, `0` warnings, `0` dropped).
- Passed native `--syntax-only`, exact native AST **`11,685`** (`<= 100,000`), `micro_audit.py` **OK (0 HIGH / 0 MEDIUM / 0 INFO)**, and 0 function-object truthiness/comparison issues. C# Seed 1 VM dropped `75,138 → 49,620` ticks (`−4.21 s`, cutting non-reroll VM by `46.5%`) and 1t API calls dropped `−3,010` (`−0.50 s`). Archived v07 to `history/20261224_v07_11m20.108s_c1fca83.py`. [Current Script](../../scripts/lb_pyramids_single.py) · [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

Prior version (v07, 2026-12-24 Rust OS-random `11:20.108`, `−8.18 s` vs v06) introduced chained Rock reroll, bitmask tables, zero-move `(1,2)/(3,2)` center peek, corner-cut center deduction, and exact 1/2/3-hole joint routing; earlier v06 (`pyr_single_v3`, 2026-12-16 live `11:24.232` `#2`, C# random `11:25.549`) established the 5-cell torus reroll + outer-ring domino + corner/double-cut framework:
- **5-Cell Torus Zero-Move Reroll (`−12.2s`)**: Exploits 5×5 toroidal wrap on `get_ground_type(West)` and `get_ground_type(South)` to inspect 5 cells at 0 moves, raising `floor == -3` detection from `7/8` (87.5%) to **`31/32` (96.875%)**.
- **2-State `skip` + Rock-Chaining (`−9.5s`)**: When the previous cell went to `-3`, the current cell is already `-2` (0 digs); peeking `get_pos_z(next_dir) == 0` identifies an un-caved `Rock` ahead and chains `dig() + place(Sand)` to collapse it straight to `-2`, saving `Rock+Dirt` double-digs and removing `z == 0` arrival checks around the ring.
- **Inline Corner-Cut & Double-Cut (`−10.2s`)**: At `(3,0)`, `(4,3)`, and `(1,4)`, when the inner corner is eroded and the outer corner is `Sand`, digging to `-3` and stepping straight through the inner corner (0 extra moves) skips the outer corner and repairs the inner corner on the spot; if the next inner edge is also eroded, a **double-cut** repairs both inline with a free `(2,2)` center peek.
- **Smart End-of-Ring (`−1.1s`) + Immediate Layer-2 & Exact 2-Cell Repair Tour + Early `(2,2)` L1 (`−9.0s`)**: Digging `(0,2)` to `-3` when `(1,2)` is eroded clears `(0,1)` and drops `(1,2)` to `-2` simultaneously; isolated inner cells complete L1+L2 in a single visit, adjacent pairs start from the edge-center (1 step from `(2,2)`), and repairing an eroded `(2,2)` L1 immediately unlocks `ImmL2` for all remaining inner tiles.

On fixed dev seeds `1..12`, paired wins were **12/12** averaging **`−39.413s`** (`pyr_single_v3b` single-cut control: `−39.150s`); on independent holdout seeds `13..36`, paired wins were **24/24**, dropping mean from `730.394s` to **`691.211s`** (`−39.183s`, 95% t-CI **`[−41.208, −37.158]s`**, 0 warnings). Native `--syntax-only` passed with 0 errors (837 lines); `micro_audit.py` reported 0 `[HIGH]` hits. Receipts: `.codex/tmp/subagent_wave4/pyramids_single/{v3_l3_random30,base_h13_36,v3_h13_36}.json`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Generic-footprint colored-block rebuild / layer-by-layer Sand preservation | Legacy colored-block seed 1 3924.364s; Sand-preserving 4373.871s; sparse list 3974.134s | Generic single-drone layer patrols and repeated height reads ate up the savings from fewer digs/placements; fixing 5×5 was required to cut overhead dramatically | [20261106_rejected_sand_repair.py](history/20261106_rejected_sand_repair.py) |
| Corner block last with main drone not at center | 3-seed 1064.878260s (~7.75s faster than center version) | Violated the requirement of having the main drone at center when capping the apex last; unused | [20261107_rejected_fixed_five_fill_base.py](history/20261107_rejected_fixed_five_fill_base.py) |
| Center entry / larger 7-tile footprint, etc. | Completed representatives all failed to beat the 1064.878s candidate at the time | Reducing entry geometry does not guarantee digging less overburden; full-run pyramid count and net Power must be accounted for | [20261107_rejected_seven_surface_first.py](history/20261107_rejected_seven_surface_first.py) |
| 5×5 no-reroll domino clearing (build at all depths) | Seeds 1..6 mean `756.594s (12:36.594)`, `32.5s` slower than shallow rerolling | When `floor != -3`, digging multiple layers of `Rock` (hardness 2) down from `z=0` takes much more time; zero-move check + `clear()` costs only ~200t/attempt, making shallow rerolling better overall | Reproducible from current `lb_pyramids_single.py` by removing the initial `Dirt` shallow filter and digging straight down to the `Sand` top |
| Early abort on eroded 5×5 shallow pyramids (`c1_oc_n` / `c1_entry` 2–3 missing columns) | S1 slower by `+0.086 s` / `+0.289 s` / `+3.392 s` | Exact accounting across all 304 steady-state pyramids proves even after step 1 the slowest remaining time is `2.157 s < 2.231 s` expected reroll cost; oracle early-abort gain is strictly `0.000 s` | `.codex/tests/attack/lb_pyramids_single/` |
| 7×7 fixed-field domino clearing (196 Power/pyramid) | Seeds 1..6 mean `893.044s (14:53.044)`, `169.0s` slower than 5×5 | Under `set_world_size(7)`, 50% of pyramids are still 5×5, and probing center `(3,3)` requires 6 movement steps plus rock digging—far costlier than the zero-move `(0,0)` Dirt check on 5×5 | `.codex/tests/pyramids/single_7x7.py` (unarchived temp experiment; reproducible with `set_world_size(7)` + dual-ring domino) |

## Historical Official Versions

The table below is ordered by first commit date, and archives include the source code from that time. Full-run comments preserve their original reporting basis; early records with only a filename timestamp and no category specified are labeled "version note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 4079.887s (build 26462009, 2-run official full statistics; request 353). | Established formal live-game baselines for the remaining ten underground leaderboards | [20261106_v01_67m59.887s_6f2a77df.py](history/20261106_v01_67m59.887s_6f2a77df.py) |
| 2026-11-06 | 3647.784s (build 26462009, 2-run official full statistics; request 386). | Inter-column foldbacks in single-drone pyramids to cut redundant travel | [20261106_v02_60m47.784s_e845cd6b.py](history/20261106_v02_60m47.784s_e845cd6b.py) |
| 2026-11-07 | 1162.559s (build 26462009, 7-run official full statistics; request 438). | Migrated structural improvements across five underground leaderboards and completed live re-verification | [20261107_v03_19m22.559s_6bb1cb16.py](history/20261107_v03_19m22.559s_6bb1cb16.py) |
| 2026-11-09 | 1071.530s (2026-11-16 request546, 7-run official full statistics mean 17:51.530 #6; local 3-seed 1072.629s). | Fixed 5×5 corner-pillar base reading, serpentine Sand-preserving clearing, and capping apex last at center | [20261109_v04_17m51.530s_bb379e4.py](history/20261109_v04_17m51.530s_bb379e4.py) |
| 2026-11-25 | Live **12:02.773** (#4, 10 runs, request 569); random sim 12:03.880 (12 runs) | Fixed 5×5 3-cell zero-move shallow reroll and outer-ring domino clearing | [20261125_v05_12m02.773s_b4a0f91.py](history/20261125_v05_12m02.773s_b4a0f91.py) |
| 2026-12-16 | Live **11:24.232** (#2); C# random sim 11:25.549 (30/30 runs) | 5-cell torus zero-move reroll, 2-state `skip` + rock-chaining, inline corner/double-cut, `ImmL2` & exact 2-cell repair tour | [20261217_v06_11m24.232s_0a03cd1.py](history/20261217_v06_11m24.232s_0a03cd1.py) |
| 2026-12-24 | Rust OS-random **11:20.108** (`680.108 s`, 30/30 runs); 40-seed paired `−8.18 s` (`40/40`); C# 4-seed `674.783 s` (`−7.849 s`, `4/4`) | Chained Rock reroll, bitmask state + precomputed tables (`−6.47 s` VM), zero-move `(1,2)/(3,2)` center peek, corner-cut center deduction, exact 2/3-hole joint routing | [20261224_v07_11m20.108s_c1fca83.py](history/20261224_v07_11m20.108s_c1fca83.py) |
| 2026-12-24 | Rust OS-random **11:15.459** (`675.459 s`, 30/30 runs); unseen 25 `670.827 s`; C# 4-seed **`670.205 s`** (`−4.578 s` vs v07, **`−12.43 s` vs v06**) | 0-tick static-function outer-ring FSM, swapped branch ordering, 3-way `cen_state` Stage 2/3 specialization, `MFN`/`TO_CEN`/`D8` unrolled tails (`−4.21 s` VM, `0` micro_audit) | [20261224_v08_11m15.459s.py](history/20261224_v08_11m15.459s.py) |
| 2026-12-27 | Rust default random **11:11.668** (`671.668 s`, 30/30 runs); 40 paired `−0.159 / −0.216 s` (`38/40` wins); C# seed 1 `680.255 s` (`−0.165 s`) | Interleaved L2 endgame unrolling in `s2_intact`/`s2_repaired` + exact `n2==3` TSP | [v09](history/20261227_v09_sim_11m11.668s.py) |
| 2026-12-29 | Rust 8 fixed seeds `673.923→671.936 s` (8/8 sweep `−1.987 s`); C# seed 1 `680.255→679.098 s` (`−1.157 s`) | Dirt-start at `E/N` when `(0,0)` is Rock + `x↔y` mirror shared Stage 2/3 (`v10`) | [v10](history/20261229_v10_sim_11m11.936s.py) |
| 2026-12-29 | Rust 8 fixed seeds **11:09.406 (669.406 s**, 8/8 sweep **−2.530 s**, cumulative **−4.517 s** vs v09); C# seed 1 **675.820 s** (**−3.278 s**) | `SetNode` deduplicating reroll (`-1.87 s` VM) + `dir_choose` CW/CCW + flat-tuple solver (`v11`) | [lb_pyramids_single.py](../../scripts/lb_pyramids_single.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- **Current strategy family (5×5 shallow reroll) is near family limit**: exact 30,000-pyramid DP caps non-interleaved endgames at `0.05 s` and interleaved endgames at `0.32 s` (mostly captured by v09), while oracle early-abort gain across steady-state pyramids is strictly `0.000 s`. Restart major work only with a new clearing/cross-layer topology or low-probe wider pyramid scheme.

New directions follow the [shared strategy selection process](../../README.md#strategy-selection-and-elimination) to record mechanics, budgets, confidence levels, and stopping conditions; new results are written back to this page and the research state JSON.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Without spending power, Σs²≥7,500. Compare fixed sizes, adaptive acceptance and rerolls given observation cost and residual power. Condition on generation failures and charge mining, transport and harvest.
