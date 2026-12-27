# Bamboo · Single-Drone (`lb_bamboo_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_bamboo_single` · `Core:c40433ef7f29` · **bamboo ≥ 25,000,000** · Single drone · Full unlocks · Starting stock power=1000000000, rice=1000000000

**Only L0.3 is open.** L=38.474 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥38.474 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** For 1024 points (97+x/2,97+y/2) take absolute local coordinates u,v per Noise 674–708 for offsets (1,0),(0,1),(0,0),(1,1),(1,−1),(−1,1),(2,0),(0,2). The maximum sum of max(0,2−u²−v²)⁴(5max(u,v)+2min(u,v))/47 is below 0.865, so rounding gives zero or one. Flower indices 0,1,2 cap heights at 6,11,16. A cut of k pays 128k². Advancing, staying, dropping one or dropping two indices bounds k by 1,5,10,15, hence 3k²+224Δi≤227 for a retained root. With index reset and a planting, a full cut permits 454. Telescoping implies at least 2582 planting and cutting events under these transitions. Entry can perform a cut. Compare regeneration and full removal.

Evidence · Noise 144–148,189–228,674–708 · WorldFeatures 525–645,668–678 · Farm 309,773. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Screening and travel.** WorldFeatures 525–683. Select readings 4 and 8 and cut at 4→8→1. For either noise bias the joint pass probability is 1/9 under independent uniform draws. The second check requires growth and a first cut. Third flowers stay fixed. With equal biases the mean sum of squares is 138.667. A size-8 torus has no odd cycle. Use 35 plants plus one height pivot on a 36-cell ring. At 37 actions per lap and 111 per cycle, core time is about 147 s. With 35 growth actions for five stages, water must stay above (5/(35×0.032922)−1)/4≈0.835. A 64-cell ring trades 28 extra screenings against waiting.

**Internal comparison (163.076 s simulated reference).** About 16 s remain. Nine plantings per slot cost 10.37 s for 315 plantings alone. Price retaining nonstandard flowers.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [WorldFeatures.cs L525,573,595,625,668](../../../local_simulator/headless/Native/WorldFeatures.cs#L525) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig disabled · [Shared rules](../README.md#resource-board-premises)

Each plant spends 128 rice. Position noise and draws determine flowers. Measurement gives the next flower level minus one. Entry cuts by flight height and exit can advance growth immediately. Explicit harvesting separately checks Harvestable.

Retain multiple heights for one reading. Two cuts of three earn 1,152 each while one of six earns 4,608. Check waiting, flowering stalls and return time before comparing removal and stumps. Earlier arrival need not pay more.

Source lines · WorldFeatures 525–645,668–683 · Farm 307,595

**Conditional check.** Cuts capped at six pay at most 4,608 and require at least 5,426 cuts. Halving length to three halves yield at equal total length. Keep the second moment of cut length.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). WorldFeatures 511–645, 668–683. Planting draws three flower positions. Cutting k pays 128k² once. Start at height one, i indexes the next flower. No digging means no perlite. A surviving cut can force at most one growth. Unblocking cannot duplicate maturation. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** Give the initial unit to the last cut and each earlier cut one forced regrowth. Thus Σ(k−1)≤G, the natural and fertilized growth count. For 1≤k≤16 above, k²≤1+17(k−1). Farm 251–323, 520–540, 760–778 and Execution 1898–1911 disallow hovering through bamboo. Resizing can cut at the origin once, spawning does not cut. Grant one immediate cut per slot then the fastest dinosaur step. C≤slots×(1+⌊T/0.00543213⌋). World 1282, 1328–1381, 1522 and Farm 982–983, 1328–1343 give zero growth variance. Allow 0.999 dry seconds per stage, one stage per bag and no evaporation. For area A and s=min(T,A/6.4), G≤⌊(AT+12.8s²+4A(T−s))/0.999⌋+⌊0.8T⌋. Find the last whole millisecond with insufficient 128(C+17G). At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=38.474 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

Current script: [lb_bamboo_single.py](../../scripts/lb_bamboo_single.py). 2026-12-24 L3 acceptance: Rust 120-seed paired (`s1..120`) **2:43.076 (163.076 s)** vs. prior **2:43.486 (163.486 s)** (**−0.4105 s**, SD `1.5850 s`, SE `0.1447 s`, 95% t-CI **`[−0.6970, −0.1240] s`**, **96/120 faster**; dev `s1..30` `−0.2528 s`, holdout `s31..60` `−0.5210 s`, unseen holdout `s61..120` `−0.4340 s`); Rust random 30-run **2:42.442** / 60-run **2:43.528** (SD `9.993 s`); vanilla C# 2-seed parity (`s1..2`) **−0.5731 s** (2/2 faster, 0 failures, 0 warnings); AST `11,741`, `micro_audit.py` 0 high/medium. Account public best **2:43.745 (#3)** (2026-12-16 live request `651`, 44 official runs).

Public data sourced from [the Steam leaderboard page](https://steamcommunity.com/stats/2060160/leaderboards/21444624/); see [Progress Summary](../../leaderboard_progress.md) and [Public Snapshot](../../status_snapshot.md) for the latest refresh timestamps, #1, #3, #10, and gaps.

Built on the `WorldFeatures.cs` `bambooNoise` mechanic (~50% of tiles have `noise_term == 1`, reaching `f1=6, f2=11, f3=14~16` for `169~225` units per plant per cycle):
1. **Leak-free fast 64-tile probing**: Removed the 2-attempt Bayesian early stop that leaked ~0.85 real high-noise tiles per map (`P(b=1)≈24%`), replacing it with local coordinate tracking, unconditional `till()`, and nested `break` loop for zero missed high-noise tiles and lower probe VM.
2. **Tuple-table planning, unlocked sparse-map pruning, L-shape pickup & smart well**: Converted `_dr_0.._dr_63`, 4-neighbor `NB`, and coordinate tables to read-only tuples (1t init, 0t unpack); incremental `deg[]`/`cur_L` Warnsdorff and split-range 2-opt/or-opt with incremental `ed` updates; unlocked low-density spur pruning down to `m > 22` (keeping the optimal `L >= 32` floor); bidirectional L-shape path expansion picking up pruned high-noise tiles en route; smart well placement prioritizing revisited non-kept tiles nearest `(0,7)`.
3. **3-tier continuous-height `hover(0)` endgame, exact reroll `tw1`, and low-miss water cadence**: Fixed `nf == 10` false-lock in `P2`; tightened `P1→P2` wait (`0.955 / +0.036`) with loop-length-tiered water caps (`L<=32: 0.88`, `L<=34: 0.86`, `L>=36: 0.85`); simplified steady-state `P3` with `use_item(Items.Water, 4)` and removed `w_sum` accumulation; packed 4-tuple unlock `P3` tracking exact per-plant `rr_target_p1` without global `growth1=5` stalls; added safety-buffered 3-tier continuous-height `hover(0)` finish (skipping `P1+P2` when `rem <= g_h6`, skipping `P2` on 53% of runs when `rem <= g_h11`, and early-cutting `P3` when `rem <= g_h14`) plus earlier endgame water cutoff (`40,000 * num_good`).

2026-12-22 L3 acceptance (0 failures, 0 warnings, 0 dropped output):
- **Rust paired (`rust-tfwr-sim`)**: Dev `s1..30` `169.622 → 162.269 s` (**−7.353 s**, 25/30); unseen holdout `s31..90` (60 seeds) `168.750 → 164.028 s` (**−4.722 s**, SD `6.016 s`, SE `0.777 s`, 95% t-CI **`[−6.276, −3.168] s`**, **52/60 faster**); combined `s1..90` **−5.599 s** (77/90).
- **Rust random 60 runs** (wall 0.43 s): **60/60**, mean **2:43.171 (163.171 s)**, SD `9.705 s`, SE `1.253 s`, 95% CI `[160.664, 165.678] s`.
- **Vanilla C# 48-seed paired (`s1..48`)**: `167.120 → 163.767 s` (**−3.353 s**, SD `6.763 s`, SE `0.976 s`, 95% t-CI **`[−5.317, −1.389] s`**, **38/48 faster**).
- **Vanilla C# random 60 runs** (wall 3.46 s): **60/60**, mean **2:43.291 (163.291 s)**, SD `11.185 s`, SE `1.444 s`, 95% CI `[160.402, 166.180] s`; gap vs `#1 2:33.304` reduced from `+9.3%` to **`+6.5%`**. Native `--syntax-only` passed; `micro_audit.py` **0 HIGH, 0 MEDIUM**; C# s1 `--hot-spots` `160.567 s` (interp `6.814 → 5.261 s`). Receipts in `.codex/tests/lb_bamboo_single_batch2/`.

## Eliminated and Unused Approaches

**2026-12-28** · Only 15 of 2048 offline layouts met the three-cell low-noise condition. Mixing 4/8 and 5/10 flower heights and moving water to the first pass lost 0.813 and 0.950 s in screening. Adding a distance table and cycle pruning saved 0.154 s on eight pairs (six wins, 1.26 s wall). Seeds 1–20 went from 157.702 to 157.821 s, +0.119 s, 95% interval [−0.643,0.880], wall 0.12/0.13 s. Seeds 101–120 went from 162.803 to 162.777 s, −0.026 s [−0.349,0.297], wall 0.12/0.12 s. Neither block established a speedup. See .codex/tests/wave3/bambooMix/ and bambooCheck/l3/.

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
| Running `P2 (hover 10)` on cycle 0, skipping/relaxing `aux` rerolls, tightening `w3`/`f16` waits, loosening `w2` wait, changing pruning floor to `L>=34` or `L<=30`, heavier 5-start + 2-or-opt + `k=3` pruning, dynamic post-C0-P1 unverified spur pruning, `clear()` early restart (60-map holdout) | 2026-12-22 Rust 30–60-seed paired: C0 `P2` `+1.91 s` (0/6); skipping/relaxing `aux` `+0.52–+0.91 s`; tighter `w3`/`f16` `+1.04–+1.30 s`; looser `w2` `+2.67 s`; `L>=34` `+1.18 s`, `L<=30` `+0.20–+0.25 s`; heavy `cand_full` `+0.92 s` slower than `cand_lean` on C# `s1..16`; dynamic C0 spur prune `+0.44–+0.81 s`; early restarts `+0.39–+1.43 s` on holdout | C0 `P2` delays all ~20 f2 rerolls; `L=32` is the physical move/wait inflection point; heavier local search VM offsets sparse-map gains; lower SD eliminates early-restart expected gain | `.codex/tests/lb_bamboo_single_batch2/` |
| GO-A exact-cost cycle pruning (`p_floor=1.15/1.18` or full `_cyc_cost`), multi-k (`k=1..6`) segment pruning, re-opt after prune, component fallback, gated 5/7-start + 2-or-opt; GO-B 2-pass selective / checkerboard / spatial-skip probing; `w_cap` shifts (`0.80–0.92`) | 2026-12-24 Rust `s1..30` / holdout `s31..60`: full `_cyc_cost` `+3.17 s`, `p_floor=1.15/1.18` `+2.79–+3.09 s`, multi-k `+0.65 s`, gated 5-start + 2-or-opt `−0.28 s` on holdout (high SD `3.59 s`, non-significant); L1 100-map exact `OpenSimplexNoise` analysis proved 90% of bad tiles (`28.57/31.79`) are at toroidal dist 1 from good tiles (`3.22` dist≥2 oracle ceiling `0.64 s` < Pass-2 walk `+1.0–1.9 s`); `w_cap` shifts `+0.03–+0.70 s` | Raising growth floor under-prunes `L=34..40`, lowering `w_need` and lengthening all 3 passes; extra TSP/re-opt VM (`0.15–0.65 s`) offsets sparse tour gains; break-even skip prior `P(good) < 5.7%` makes 2-pass probing strictly negative net value | `.codex/tmp/lb_bamboo_single_dec25/` |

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
| 2026-12-16 | Live 2:43.745 (#3, request651 44-round full stats); C# random sim 2:47.553 (100 runs); 48-seed paired −1.730 s. | Lazy static toroidal distance rows, edge-length-cached 2-opt/or-opt/pruning, steady-state tuple iteration, and endgame water skip | [20261216_v07_2m43.745s_prev.py](history/20261216_v07_2m43.745s_prev.py) |
| 2026-12-22 | C# random sim 2:43.291 (60 runs); Rust random 2:43.171 (60 runs); Rust 60-seed unseen holdout −4.722 s (52/60); C# 48-seed paired −3.353 s (38/48); not yet run live. | Leak-free fast probe, tuple tables + split-range 2-opt/or-opt + unlocked sparse-map pruning + L-shape pickup & smart well, 3-tier continuous-height `hover(0)` endgame, tiered water caps + tightened `P2` wait + exact reroll `tw1`, 0 `micro_audit` high/medium items | [20261222_v08_2m43.291s_prev.py](history/20261222_v08_2m43.291s_prev.py) |
| 2026-12-24 | Rust 120-seed paired (`s1..120`) 2:43.076 (−0.4105 s, 96/120 faster; holdout `s31..60` −0.5210 s, `s61..120` −0.4340 s); Rust random 2:42.442 (30 runs) / 2:43.528 (60 runs); C# 2-seed parity −0.5731 s (2/2). | Deferred probe watering to rows `y >= 4` (rows `0..3` grow `1→6` in 5 s unwatered well before `t_probe ≈ 16 s`, avoiding pre-C0 decay and wasted water on pruned tiles) and advanced endgame water cutoff from `40,000` to `50,000 * num_good` (AST `11,782 → 11,741`) | [Current Script](../../scripts/lb_bamboo_single.py) |

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Compare stumps, variable tours and removal. Use observed flowering levels, growth and return times to prove Σk²≥195,313 and check whether last-lap waiting merely shifts earlier.
