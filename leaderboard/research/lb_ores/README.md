# Quartz Ores · Multi-Drone (`lb_ores`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_ores` · `Core:c40433ef7f29` · **quartz ≥ 20,000** · No single-drone restriction · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=15.010 seconds, global stopping ε=0.001 seconds. The fallback does not establish the fastest route. T remains open.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#quartz-proof) |
| L0.2 | Proved | [Necessary time](#quartz-proof) ≥15.010 seconds |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** At least 2500 blocks. Width 4 needs 278 ore segments versus a relaxed five at width 32 with 64 veins. Equal-depth sweeps are a fallback constraint. Compare separate probing shafts with shared vein pursuit, separating iron depletion from out-of-range probes.

Evidence · Core 6237–6299,8060,8455,9062,15454–15468,15891–15906. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Continuous paired shafts versus reset teams.** Sixteen 4×4 zones on size 16 each share a shaft. Scan the middle rows at offsets 39, 43 and 47 every 48 levels. Alternate no-argument digs on long veins. Per drone budget 24 hardness-2 digs, three quartz, 30 moves, 1500 control ticks and 0.4 s waiting. With 1.5 s deployment, 27 cycles take 127.91 s. Nominal supply is 16×8.5 blocks per cycle, requiring 2500/(27×136)≈68.08% recovery. A pair facing nine blocks puts five on one drone, adding 0.781 s beyond the waiting allowance. Four teams of eight at 30% recovery and 4.1 s per reset including deployment need 62 maps or 254.2 s. Reprice overlap, collapse and worker removal. Full cooldown assumptions cannot raise the global bound (Core 6237–6299, 15891, 16216).

**Internal comparison (61.996 s simulated reference).** At perfect balance only 2449.78 overhead ticks remain per block. The shared shaft uses 3800 on cover alone. Shorten empty shafts.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [Execution.cs L166,961](../../../local_simulator/headless/Native/Execution.cs#L166) · [Farm.cs L743,1854](../../../local_simulator/headless/Native/Farm.cs#L743) · [Simulation.cs L168,270](../../../local_simulator/headless/Native/Simulation.cs#L168) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 evidence plan

Up to 32×32, one to 32 drones · dig enabled, plant disabled · generation inputs CoalFeature (1, 0) → IronVein (2, 32) → QuartzFeature (3, 128) · [Shared rules](../README.md#resource-board-premises)

Prospecting pays iron first and returns Euclidean distance. It scans only the current chunk and two on either side, with radius 32 and live quartz required. Empty results cannot exclude distant ore. dig() takes no arguments. Round hardness cost up in ops.

Track iron balance and timestamps of local readings. When two drones request the last probe, enumerate debit orders and deposit removal. Partition depletion, no nearby ore and rival extraction by observable outcome. Compare mining, obtaining iron and retiring.

Source lines · Farm 743–758,2595–2630 · Execution 961–965 · Simulation 270–273

### Quartz proof

Core c40433ef7f29, up to 32 drones on at most 32×32. Astra reviewed the listed inventory and [session scoring](../README.md#session-scoring-proof). Fix ε=0.001 seconds at the submission unit before comparison. Expectations admit finer tolerances.

**L0.1 Credits.** Filtering GroundSO and EntitySO in assets.json by dropItem=quartz leaves quartz ground only. Base one at level four gives eight. Initial quartz is zero. Core 1707–1717, 8053–8073, 10651–10719 and 16196–16249 read the current column, credit drops, remove ground and propagate collapse. Ordinary collapse has no collection callback. Quartz cannot be pushed, tilled or placed. Planting and jump are disabled (13290, 16332). Official starts filter explosive_drill (12340). Neither strata nor starting stock provide dynamite. Blast collection is unreachable. Water, fertilizer, hats, observations and regeneration add no quartz. Spending can only increase demand. At least 2500 quartz credits are necessary.

**L0.1 Transitions.** Track column depths, remaining blocks, veins, stock, clocks, streams and worker progress. Policies use only returned observations and local history. Charge digging at the current position and hardness. Collapse may destroy unmined deposits. Distinguish no iron from a paid probe with no nearby ore. Distances need not refer to the same deposit. Update power and states in clock order. Equal readings at one location with different bearings must induce the same decision until distinguished. Resizing and clearing regenerate terrain with stock retained. Clearing keeps the caller’s program state and the original main drone body, including any pending dig clock. Order simultaneous commits without sharing private information. Reject deficient exits, cancellation, code overflow, errors and nontermination.

**L0.2 Necessary time.** Core 11137–11239 and 6237–6299 cycle through coal, iron and quartz in 16-level chunks. Vein count is area divided by 16 with a stochastic fractional roll. Each vein spans eight or nine cells. Overlap only lowers yield. Each dig advances one column by one. Collapse cannot exceed the deepest neighbor (10651–10719). Reachable hardness is at least one, quartz ten. Core 13392–13395 rounds ops upward, requiring at least h/1.5⁸ seconds for hardness h.

The old 30.434 seconds waived just one final wave. Core 15891–15906 lets clear drop other states. Retain that argument only when outstanding digs are never cut short. Split at each clear. Other regeneration retains execution states. Each segment starts with one drone and the first quartz needs at least 33 digs. A 32 ms slot is shorter than spawning (32.922 ms) or digging hardness one (39.018 ms). Relax to one dig or a split into two workers per slot, ready next slot. With one slot left at most one dig fits. Recursing max(1+q,2q) gives 32 digs in six slots, so no quartz before 192 ms. The initial segment has no stale clock. Later segments start at clear submission. Clearing alone consumes slot one. The retained main body may carry a stale dig deadline (Core 8060, 8455, 9062, 15891, 15984, 20257). Allow one extra free split by starting the remaining five slots with two roots, at most 2×16=32 digs. Rescheduling can advance the current charge only to that deadline, where it expires. A new dig overwrites it. Children start fresh. Do not generalize the ordinary action window across boards. Normal retirement requires payment and speed changes reschedule remaining dig time (Core 15454–15468). Thus each half-open 190 ms window in the segment credits at most 32 blocks. For k credits the last requires at least 190×⌈k/32⌉ ms. Summing gives 190×⌈2500/32⌉=15,010 ms. This deliberately ignores most hardness and travel.

Multiply the per-run bound by N before converting to 100 ns ticks and averaging. 15,010 ms is exactly 150,100,000 ticks with N≤480 and exact products. This preserves 15.010 seconds as a submitted lower bound. [Calculation](../../../local_simulator/bounds/benchmark_bounds.py#L138).

**L0.3 Fallback only, outside tolerance.** Use one drone on 4×4. Dig each cell once in row snake order, reverse on the next level and exit after 313 cycles of 48 levels. Depths differ by at most one. Stability is at least one and automatic clearing reaches at most the prior dig depth. No unvisited block is lost. Each third chunk generates exactly one vein with probability one. Hard patches at priority 200 do not block quartz at 160. Subsequent layering fills holes and stability noise preserves type (Core 4930, 5911, 6271–6298, 32021–32155). Vein depths are distinct. This guarantees 313×8×8=20032 quartz without prediction or probes.

For 240384 digs at full power, budget 2,371 digging ops, 200 moving ops and 150 loop and call ops per cell plus 10,000 setup and exit ops. The budget is below 108,000 seconds. Two fixed direction sequences and one bounded loop suffice without tables or spawning. See Language 866–923 and 1370–1443. Use this to cap bad branches, not as a target. Reserve power, regenerate and charge the transition when switching.

**Second refinement.** Assign one of 16 drones to each column on 4×4. After resizing, dispatch 15 children with fixed coordinates and a common epoch. Align on absolute get_time with a charged comparison, not local ticks (Execution 404–417, 1913–1916). Budget 1,200, 1,700 and 2,700 powered ops per level for successive 16-level chunks. The first excludes layering, the second maps to rock at 32–47 and patch hardness is bounded by floor(2+0.15z) at relative depth z (Core 32060–32102). Digging caps 949, 1,423 and 2,371 leave at least 251 ops per slot for wake-up, counting and realignment. One dig per worker per slot restores equal depths inductively. Power for at most 16×28,094,800 ops fits initial stock. Reserve 50,000 ops for startup and exit. (50000+313×16×5600)×0.000164610 < 4,625 seconds. Missing a deadline invalidates the depth and yield guarantee.

This analytical budget still needs branch-by-branch VM costing before certification.

**Remaining proof.** The 4630 s fallback budget is 4614.990 s above the lower bound. Global precision applies only to stopping. Derive the engineering target from session costs across competing routes. Tighten both endpoints. If a session takes at most H runs, the conditional fallback probability per run is at most p and sessions using fallback score at most B, the omitted contribution to expectation is at most min(1,Hp)×B. Here H can be ⌈7200/L⌉ because L bounds each run. B must include work before switching, transition cost and the final run.

### Existing implementation and observations

On 2026-12-25, upgraded to **v12 (`u4_1025_c4`, unified basalt-physics `hp >= 4` cave-in bridge + exact `get_hardness(d)` multi-place + hot-path VM diet + slip-proof 6-cycle cutoff)**: Rust 116-run unbiased random sampling (`116/116` runs, `7,191.5 s` total, `0` failures, `0` warnings, `0` dropped) averaged **`1:01.996` (`61.996 s`)** (SD `1.164 s`, SE `0.108 s`, **entire 95% CI `[61.781, 62.210] s` strictly below new Steam `#1` `62.452 s`**, `−0.455 s` vs v11 random `62.451 s`); Rust default adaptive random (`30/30` runs, `0` warnings) averaged **`1:02.240` (`62.240 s`)**; Rust 120-seed paired across 3 independent blocks beat v11 (`62.295 s → 62.083 s`, **`−0.212 s`**, 95% t-CI `[−0.359, −0.064] s`, `t = −2.84`, `75/120` wins; Dev 40 `1–40`: **`−0.270 s`**, 95% CI `[−0.511, −0.030] s`, `27/40` wins; Holdout 40 `101–140`: **`−0.286 s`**, 95% CI `[−0.511, −0.062] s`, `28/40` wins; Extra 40 `201–240`: `−0.078 s`); Native C# 4-seed paired cross-check (`1–4`) beat v11 (`63.251 s → 62.518 s`, **`−0.733 s`**, 95% CI `[−1.110, −0.357] s`, **`4/4` wins**, `0` failures, `0` warnings). Native C# `--syntax-only` passed, `1,074` lines (`8,225` Python AST nodes, `< 100,000`), and `micro_audit` reported `0` high/medium findings. Core changes: ① unified final-step Chunk-2 `z_here >= tz` substitution across both `z_here == -32` and `z_here <= -33` (`z_next >= z_here + 2`, `get_hardness() >= 4`, grounded in ordinary Basalt `maxHardness = 2` so `place(Dirt)+dig() + Basalt = 3.8 < 4`) and extended Chunk-1 bulldoze threshold from `z_here <= -20` to `<= -16`; ② exact `get_hardness(d)` valuation (`100 * val > 85 * gap + 100`) in `z_here < tz` multi-place bridging; ③ hot-path VM diet (parity pre-check before squaring in `ore_solve_l_shape()`, Iron-free Chunk-0 Dirt shaft loop `z > -16`, split overburden/Quartz loops in `ore_worker()`, `ores` set lookup & `rem` counter & `dist_nw > 14` short-circuit in `ore_approach_target()`, and `cfg` tuple packing in `ore_launch()`); ④ fine-tuned 6-cycle cutoff (`t_clear 10.3 → 10.25 s`, `t_min_adapt 7.8 → 7.75 s`, C4 stretch window widened `[6900, 7700] → [6800, 7900]`). Archived v11 to `history/20261224_v11_1m02.451s_e70cf0b.py`. [Current Script](../../scripts/lb_ores.py) · [Steam Leaderboard](https://steamcommunity.com/stats/2060160/leaderboards/21444636/) · [Public Snapshot](../../status_snapshot.md)

Prior version (v11 / `d3_t103`, 2026-12-24 live `1:02.492` #2, Rust random 116 runs `1:02.451`): introduced guarded `place(Grounds.Dirt) + dig()` cave-in bridges in `ore_approach_target()` and rebalanced 6-cycle cutoff (`t_clear=10.3 s`). Archived to `history/20261224_v11_1m02.451s_e70cf0b.py`.

Prior version (v10 / `r3_esc1_l2first_vm`, 2026-12-23 Rust adaptive random 114/114 runs `1:03.678`, 40-seed paired `−0.366 s` vs v09): shrank `ore_voronoi_escape` step `2→1`, reordered 4th-corner fallback to `L2→L4→L3` with direct Quartz check, and nested hot-loop `if` statements.

Earlier v09 (`b10_sa35_t107`, 2026-12-22 live 113-run mean `1:04.047` #2, Rust random 60 runs `1:03.969`) compressed runs from 7 cycles into **6 balanced cycles** via four structural upgrades on top of v08 `Pair16`:
- **Zero-Communication Co-Dig Leader Election & Tiered Dispersal (`−1.5 s+`)**: Exploits immediate depth commit in `dig()` by tracking `last_dz = zp - get_pos_z()` on every Quartz dig. Only the unique final digger (`last_dz == 1`) stays to track `r0 <= 2` vein shifts; all `K−1` co-diggers (`last_dz > 1`) immediately disperse via `(wid + veins) % 4` (`3` steps for 2-drone overlap, `5` steps for `>=3`-drone clumps), raising per-cycle yield from `~2,960` to `~3,333` Quartz and eliminating the 7th cycle.
- **1-Tick Arrival Verification with Probe Reuse + 4th-Corner Consistency Filter (`−0.45 s`)**: Immediately skips when arriving at `g != Quartz` with `z_arr <= tz` (and tightens the dig loop guard from `< tz` to `<= tz`); before heavy Chunk-2 overburden (`z_arr - tz >= 2` and `tz <= -34`), runs a 1-tick `prospect_quartz()` check, aborts phantoms/stolen veins with zero wasted digging, and reuses `da` as `d0` for the next triangulation. On 4th-corner triangulation, prioritizes `L4` (excluding deep-hole `p0`) and enforces exact nearest-neighbor inequality `dist² >= r_other` across `L4/L2/L3`.
- **Gap-Driven 6/7-Cycle Cutoff & Precision Endgame Iron Budget**: Extends normal cycles to `t_clear = 10.7 s` (`t_min_adapt = 8.0 s`), stretches C4 to `11.2 s` when `rem_q ∈ [7050, 7650]` to lock in 6 cycles, splits C5/C6 50/50 via `q_stop = cur_q + rem_q // 2` if `rem_q > 3950`, and grants up to `+2.5 s` finish extension when `rem_q <= 450`. Endgame iron budget targets the empirical `0.20 Iron/Quartz` rate (`need_iron = rem_q // 5 + 130`; `iron_cap = 0` if already met, else `rem_q // 5 + 50` accounting for `+150` parallel overshoot), gating shallow `anc_d = -12` strictly on `not iron_cap and rem_q <= 1000`.
- **Hot-Path VM Reduction (C# Seed 1 VM `2.940 s → 2.258 s`)**: Peels the final C2-bulldoze step out of `ore_approach_target`, hoists step directions, short-circuits the C1 guard, removes redundant wrap checks on adjacent Quartz, drops duplicate `get_pos_z()` and `my_coal` bookkeeping from the shaft loop, skips Partner 1's duplicate iron check at `(sx, sy)`, and replaces skip jumps with lightweight `ore_disperse`.

| Validation | Completed Runs | Mean and 95% CI | Game s / Wall-Clock s |
| --- | --- | --- | --- |
| Rust dev fixed seeds `1–30` (vs v08) | 30/30 each | `67.412 → 63.838` s, paired diff `−3.573` s, 95% CI `[−4.140, −3.006]` s (**30/30 faster**) | Wall `< 3` s |
| Rust independent holdout `31–60` (vs v08) | 30/30 each | `67.381 → 64.165` s, paired diff `−3.216` s, 95% CI `[−3.666, −2.767]` s (**30/30 faster**) | Wall `< 3` s |
| Rust default random sampling | 60/60 | **`63.969` s (`1:03.969`)**, SD `1.039` s, SE `0.134` s, 95% CI `[63.700, 64.237]` s, range `62.147–67.035` s (59/60 faster than `#1`) | `3,838.115 / 2.39` |
| Native C# fixed seeds `1–12` cross-check (vs v08) | 12/12 each | `67.635 → 64.264` s, paired diff `−3.371` s, 95% CI `[−4.071, −2.671]` s (**12/12 faster**) | 0 failures, 0 warnings |

All four suites reached `20,000 Quartz` with 0 failures, 0 warnings, and 0 dropped output; native C# `--syntax-only` passed (963 lines), `micro_audit.py` reported **0 findings**, and C# seed 1 hotspots dropped `68.614 s → 64.379 s` (`−4.235 s`, VM `2.258 s/drone`, API `61.817 s/drone`, idle `0.304 s/drone`). Receipts: `.codex/tests/lb_ores_batch1/{l3_pair_rust_dev30,l3_pair_rust_hold30,l3_cand_rust_rand60,l3_pair_cs_12,l3_s1_hot}.json`.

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
| Porting v3 upgrades to `Quad8` (`t_clear=9.0/8.0s`) | Rust 2-seed slower by `+2.867 s` / `+1.690 s` (rejected Stage 1) | 8 craters leave sparse coverage; extra travel & overburden outweigh shaft savings over `Pair16` | `.codex/tests/lb_ores_batch1/screen_b2/fast_screen_summary.json` |
| Shifting `Pair16` shafts to `{3,11,19,27}`, diagonal split `(+3,+3)`, or short split `(+3,0)` | Rust 12-seed slower by `+0.74 s` / `+1.34 s` / `+0.97 s` vs `{4,12,20,28}` + `+4` | Disrupts equidistant 8-grid midpoint spacing, increasing initial collisions or split travel | `.codex/tests/lb_ores_batch1/screen_b4/fast_screen_summary.json` |
| Intermediate-step Chunk-2 depth-carry bulldoze + live hardness gating | Rust 2-seed slower by `+1.119 s` (rejected Stage 1) | Blindly digging heavy Chunk-2 intermediate tiles loses time when targets are shallow or already collapsed | `.codex/tests/lb_ores_batch1/screen_b5/fast_screen_summary.json` |
| Unconditional arrival prospecting on all `z_arr > tz` (incl. `gap=1`), or tight early iron caps `1250/950` | Unconditional prospecting spiked iron burn and triggered an 8th cycle on C# s2 (`+5.1 s`); `1250/950` cap was `+0.70 s` slower | 6-cycle schedules consume more iron per cycle; gate arrival checks to `gap>=2 & tz<=-34` and preserve early iron buffer | `.codex/tests/lb_ores_batch1/screen_b5/fast_screen_summary.json` |
| Uniform per-cycle hard quota `q_stop = rem_q / k_left` | `bias=0/150` rejected Stage 1 (`+0.87 s`); `bias=300` 30-seed `65.011 s` (SD `2.43 s`) | Poor boards stall in low-yield tails chasing fixed quota; `t_clear=10.7 s` with C4/C5 gap adaptation is faster and tighter | `.codex/tests/lb_ores_batch1/screen_b6/fast_screen_summary.json` |

| Early shaft split (`-28`/`-27`), geometry-aware `ore_disperse()`, or triangulation depth-carry (2026-12-24) | Rust dev 20 slower by `+0.12–0.20 s` / `+0.04–0.10 s` / `+0.11 s` | Rejected in L2 screening; approach-only `place(Dirt)+dig()` bridge with standard `-31` Pair16 split dominates | `.codex/tests/lb_ores_dec24/report.md` |
| Porting `lb_ores_single` v05 2-step deeper-pit entry, `z_next >= z_here + 2` intermediate relay, or pre-verification min-hardness local dig (2026-12-25) | Rust dev 10 slower by `+1.68 s` / `+0.22 s` / `+0.19 s` | Under 32-drone concurrency, detour steps and pre-arrival local digs delay vein arrival and waste work on stolen/phantom veins | `.codex/tmp/lb_ores_dec25/` |
| Iron-gated Hybrid `Pair16 + Quad8` (4 drones/shaft on cycles `>= 1/2`), `Tri12`, or `anc_d = -32` / shallower final-cycle anchors (2026-12-25) | Hybrid `Quad8` looked `−0.26 s` on dev/holdout 40 but regressed `+0.12–0.34 s` on fresh val 40 (80-seed `−0.03 s` noise with 5–8 7-cycle slips); `anc_d = -32` `+0.28 s`; `Tri12` `+0.86 s` | Sparser 8-crater coverage & lower passive iron raise tail variance and 7-cycle slip rate; `Pair16` stays strictly tighter | `.codex/tmp/lb_ores_dec25/` |
| `z_end = -48` when `z0 > -32`, 1-step `ore_voronoi_escape`, 1-hop iron DFS, or `t_clear = 10.1–10.2 s` without C4 widen (2026-12-25) | `z_end = -48` `+0.10 s`; 1-step Voronoi `+0.54 s`; 1-hop iron `+0.62 s`; `t_clear = 10.2 s` caused 7-cycle slip (`+3.86 s` worst seed on dev 40) | `z_end = -40` filters spurious deep phantoms; `t_clear = 10.25 s` + widened C4 `[6800, 7900]` preserves 0-slip stability | `.codex/tmp/lb_ores_dec25/` |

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
| 2026-12-16 | Random sim **1:07.964** (30/30 runs, 0 warnings); 24-seed holdout **1:07.449** (`−1.291 s`, 22/24); live 1:07.728 | Tightened `t_clear=9.8s`, expanded C1/C2 bulldoze thresholds, lean dynamic iron cap, and full hot-path VM diet | [20261216_v08_1m07.964s_9697aa1.py](history/20261216_v08_1m07.964s_9697aa1.py) |
| 2026-12-22 | Rust random **1:03.969** (60/60 runs, SD `1.039 s`, 0 warnings); live 1:04.047 | Zero-comm co-dig leader election + 3/5-step tiered dispersal, stable 6-cycle gap-aware cutoff, 1-tick arrival gate with probe reuse + 4th-corner filter, lean endgame iron budget, and hot-path VM cleanup | [20261222_v09_1m03.969s_5e729bd.py](history/20261222_v09_1m03.969s_5e729bd.py) |
| 2026-12-23 | Rust adaptive random **1:03.678** (114/114 runs, SD `1.614 s`); 40-seed paired `−0.366 s` vs v09 | Shrunk `ore_voronoi_escape` step `2→1`, `L2→L4→L3` 4th-corner order with direct Quartz check, nested hot-loop `if` | [20261223_v10_1m03.678s_ec46da6.py](history/20261223_v10_1m03.678s_ec46da6.py) |
| 2026-12-24 | Live **1:02.492** (#2); Rust adaptive random **1:02.451** (116/116 runs, 95% CI `[62.200, 62.703] s`); 40-seed paired `−1.346 s` (`40/40`); C# 4-seed `−1.101 s` (`4/4`) | Guarded Chunk-2 `place(Dirt)+dig()` cave-in bridge in `ore_approach_target()` (depth-carry, `z_here < tz` multi-place, high-hardness substitution) + rebalanced 6-cycle cutoff (`t_clear=10.3 s`) | [20261224_v11_1m02.451s_e70cf0b.py](history/20261224_v11_1m02.451s_e70cf0b.py) |
| 2026-12-25 | Rust 116-run random **1:01.996** (`61.996 s`, 95% CI `[61.781, 62.210] s` `< #1 62.452 s`); 120-seed paired `−0.212 s` (`75/120`, Dev40 `−0.270 s`, Hold40 `−0.286 s`); C# 4-seed `−0.733 s` (`4/4`) | Unified basalt-physics `hp >= 4` final-step bridge (`z_here <= -32`, `z_next >= z_here + 2`), exact `get_hardness(d)` multi-place gate, hot-path VM diet (parity pre-check, Chunk-0 Dirt loop, split ob/Quartz loops, `ores` set, `cfg` tuple), and `t_clear=10.25 s` + C4 `[6800, 7900]` | [Current Script](../../scripts/lb_ores.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Remaining gap above the `30.49 s` pure-Quartz floor sits mainly in 6-cycle shaft digging (`~4.8 s`), startup travel (`~3.1 s`), true vein overburden (`~6.8 s`), and triangulation/dispersal moves (`~4.5 s`); further large gains would require lower-step 3D localization or lightweight cross-drone spatial deconfliction.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.

</details>

## Next Optimization Directions

Only L0.3 is open. Bound the main policy by residual demand and switch unfinished cases to the fallback. Group by observation history, bound switch probabilities and include transition cost and worst-case tails. Do not condition on successful probes.

At least 2,500 blocks. Compare independent shafts, shared borders and shrinking regions. Track iron in commit order. Value blind digging versus retiring after depletion and time the team crossing, not summed idle times.
