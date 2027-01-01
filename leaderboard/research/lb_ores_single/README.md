# Quartz Ores · Single-Drone (`lb_ores_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

#### v07 Checked movement on the 8-wide map

Move horizontally first, breaking ties east or north. Return false on the first blocked step to preserve shaft recovery.

Rust 1–8 improved from 296.917 to 296.875 s (8/8). Independent seeds 2101–2120 improved from 297.129 to 297.087 s (20/20), saving 0.042 s on average, paired difference 95% CI [-0.0462, -0.0383] s. C# seed 1 finished in 299.343 s with 4000 quartz. Native nodes: 7206. Separate axes saved 0.037 s on seeds 1–8 versus 0.043 s for the full table.

### Proof progress

`lb_ores_single` · `Core:c40433ef7f29` · **quartz ≥ 4,000** · Single drone · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=212.182 seconds, global stopping ε=0.001 seconds. The fallback does not establish the fastest route. T remains open.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#quartz-proof) |
| L0.2 | Proved | [Necessary time](#quartz-proof) ≥212.182 seconds |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** At most four veins of nine blocks on width 8 require 14 ore segments. Width 4 needs 56, hence at least (56×32+499×10)/1.5⁸ seconds even with free locations. Compare prospecting, tracking and restarting. A full sweep is only a fallback.

Evidence · Core 6237–6299,8060,8455,9062,15454–15468,15891–15906. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Iron-free fallback versus probing.** Core 6237–6299, 16202–16233 and Farm 743–759, 2595–2638. On size 8 drill centrally to depths 39 and 45, scan rows 1, 4 and 7 with neighbor checks, enter veins and dig without arguments. Side digs pay only the top block. Charge collapse losses. At 45 hardness-2 digs, 79 actions and 2400 control ticks, overhead is 39575 ticks per map plus 2371 per quartz block. Twenty blocks per map give 358.01 s for 500. A third sweep costing two digs, 30 steps and 800 control ticks needs four extra blocks at 7750 ticks or five with one more step. Distinguish iron exhaustion from empty probes. Fall back to two sweeps and compare skipped searches against lost blocks.

**Internal comparison (306.725 s simulated reference).** Of 3726.69 ticks per block, 1355.69 remain after drilling. The sweep needs over 29.19 blocks per map. Reject the 20-block budget.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [Execution.cs L166,961](../../../local_simulator/headless/Native/Execution.cs#L166) · [Farm.cs L743,1854](../../../local_simulator/headless/Native/Farm.cs#L743) · [Simulation.cs L168,270](../../../local_simulator/headless/Native/Simulation.cs#L168) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 evidence plan

Up to 8×8, one drone · dig enabled, plant disabled · generation inputs CoalFeature (1, 0) → IronVein (2, 32) → QuartzFeature (3, 128) · [Shared rules](../README.md#resource-board-premises)

Prospecting pays iron first and returns Euclidean distance. It scans only the current chunk and two on either side, with radius 32 and live quartz required. Empty results cannot exclude distant ore. dig() takes no arguments. Round hardness cost up in ops.

Convert a reading to a candidate shell and an empty interior. The next nearest deposit may differ, so avoid assuming a common target. Update after extraction, collapse or relocation. Check probing versus blind digging on equal readings with different bearings.

Source lines · Farm 743–758,2595–2630 · Execution 961–965 · Simulation 270–273

### Quartz proof

Core c40433ef7f29, one drone, at most 8×8. Astra reviewed the listed inventory and [session scoring](../README.md#session-scoring-proof). Fix ε=0.001 seconds at the submission unit before comparison. Expectations admit finer tolerances.

**L0.1 Credits.** Filtering GroundSO and EntitySO in assets.json by dropItem=quartz leaves quartz ground only. Base one at level four gives eight. Initial quartz is zero. Core 1707–1717, 8053–8073, 10651–10719 and 16196–16249 read the current column, credit drops, remove ground and propagate collapse. Ordinary collapse has no collection callback. Quartz cannot be pushed, tilled or placed. Planting and jump are disabled (13290, 16332). Official starts filter explosive_drill (12340). Neither strata nor starting stock provide dynamite. Blast collection is unreachable. Water, fertilizer, hats, observations and regeneration add no quartz. Spending can only increase demand. At least 500 quartz credits are necessary.

**L0.1 Transitions.** Track column depths, remaining blocks, veins, stock, clocks, streams and worker progress. Policies use only returned observations and local history. Charge digging at the current position and hardness. Collapse may destroy unmined deposits. Distinguish no iron from a paid probe with no nearby ore. Distances need not refer to the same deposit. Update power and states in clock order. Equal readings at one location with different bearings must induce the same decision until distinguished. Resizing and clearing regenerate terrain with stock retained. Clearing keeps the caller’s program state and the original main drone body, including any pending dig clock. Order simultaneous commits without sharing private information. Reject deficient exits, cancellation, code overflow, errors and nontermination.

**L0.2 Necessary time.** Core 11137–11239 and 6237–6299 cycle through coal, iron and quartz in 16-level chunks. Vein count is area divided by 16 with a stochastic fractional roll. Each vein spans eight or nine cells. Overlap only lowers yield. Each dig advances one column by one. Collapse cannot exceed the deepest neighbor (10651–10719). Reachable hardness is at least one, quartz ten. Core 13392–13395 rounds ops upward, requiring at least h/1.5⁸ seconds for hardness h.

At most four veins per 8×8 chunk give 36 blocks. At least ⌈500/36⌉=14 productive chunks require disjoint crossings of 32 non-quartz levels each, including after resets to depth zero. These 448 compulsory digs are serial with quartz digs. Waiving the last cooldown gives (448+499×10)/1.5⁸=212.182289… seconds. A single drone cannot change speed or clear mid-dig. The previous 194.702 seconds covered quartz alone.

Multiply the per-run bound by N before converting to 100 ns ticks and averaging. The slack exceeds 0.28 ms. This preserves 212.182 seconds as a submitted lower bound. [Calculation](../../../local_simulator/bounds/benchmark_bounds.py#L138).

**L0.3 Fallback only, outside tolerance.** Use one drone on 4×4. Dig each cell once in row snake order, reverse on the next level and exit after 63 cycles of 48 levels. Depths differ by at most one. Stability is at least one and automatic clearing reaches at most the prior dig depth. No unvisited block is lost. Each third chunk generates exactly one vein with probability one. Hard patches at priority 200 do not block quartz at 160. Subsequent layering fills holes and stability noise preserves type (Core 4930, 5911, 6271–6298, 32021–32155). Vein depths are distinct. This guarantees 63×8×8=4032 quartz without prediction or probes.

For 48384 digs at full power, budget 2,371 digging ops, 200 moving ops and 150 loop and call ops per cell plus 10,000 setup and exit ops. The budget is below 22,000 seconds. Two fixed direction sequences and one bounded loop suffice without tables or spawning. See Language 866–923 and 1370–1443. Use this to cap bad branches, not as a target. Reserve power, regenerate and charge the transition when switching.

**Second refinement.** Keep the 4×4 sweep and price hardness by chunk. Core 32060–32102 and HardPatchesFeature bound patch hardness by floor(2+0.15z) for cycle depth z. Pretended chunk one excludes LayeredGroundGenFeature, leaving coal and fallback dirt at hardness one. The second chunk maps to rock at 32–47 (asset 1665) with iron at three. The three 16-level caps are 4, 6 and 10 or 949, 1,423 and 2,371 digging ops. Retain 350 ops per cell for motion and control. (63×256×(949+1423+2371+1050)+10000)×0.000164610 rounds up to 15,381.077 seconds.

This analytical budget still needs branch-by-branch VM costing before certification.

**Remaining proof.** The 15400 s fallback budget is 15187.818 s above the lower bound. Global precision applies only to stopping. Derive the engineering target from session costs across competing routes. Tighten both endpoints. If a session takes at most H runs, the conditional fallback probability per run is at most p and sessions using fallback score at most B, the omitted contribution to expectation is at most min(1,Hp)×B. Here H can be ⌈7200/L⌉ because L bounds each run. B must include work before switching, transition cost and the final run.

### Existing implementation and observations

On 2026-12-29, upgraded to **v06 (`z=-1` 1-dig shallow map reroll + `(0,0,-1)/(1,0,-1)` exact lookup tables + matched iron economy + hot-path VM slimming — breaking 5 minutes and passing Steam `#1` `4:59.349`!)**:
- **Rust 8-seed paired (`1..8 --repeatable` vs v05)**: `304.745 → 296.917 s` (**`4:56.917`, `−7.827 s`**, 6/8 wins, 0 errors); 16-seed dev `304.684 → 296.358 s` (**`4:56.358`, `−8.326 s`**, `~3.0 s` under Steam `#1` `299.349 s`).
- **Native C# seed 1**: **`299.390 s`** (`goal_reached: true`, `quartz=4000`, 0 errors, interpreter nodes `128,863 → 106,443` `-17.4%`); `--syntax-only` passed.
- **Core breakthroughs**: (1) digs 1 Dirt to `z=-1` (`0.039 s`) and calls `prospect_quartz()` whose radius-32 sphere sees only `z=-32` shallow veins (`36.5%` hit rate), rerolling deeper maps at `~0.20 s` avg to eliminate `~100%` of `step==0` `h=6..10` Chunk-2 overburden (`~5.1 s`) and `-5` anchor digging; (2) matches Chunk-1 passive iron scanning (every 2 layers, fast-bypass at cap) and keeps `ore_fund` shaft; (3) uses real `get_hardness(d)` for Chunk-2 estimates and gates diagonal bridge digs; (4) inlines quartz mining (`cur_q += 8`) and adjacent scans. Receipts: `.codex/tests/attack/lb_ores1_surf/`. Archived v05 to `history/20261224_v05_sim_5m06.725s.py`.

*(2026-12-24 v05)* Chunk-2 `place(Dirt)+dig()` target-matched relay chain + blueprint fixes: Rust random sampling (`24/24` runs, `7,361.4` game-s, `0` failures) averaged **`5:06.725` (`306.725 s`)** (SD `5.424 s`, SE `1.107 s`, **95% CI `[304.434, 309.016] s` — `~6.86 s` faster than Steam `#1` `313.58 s`!**); Rust Dev 20 paired (`seeds 1..20`) beat v04 (`336.579 s → 305.197 s`, **`−31.382 s`**, **`20/20` wins**); Rust Holdout 20 paired (`seeds 101..120`) beat v04 (`341.500 s → 308.788 s`, **`−32.712 s`**, **`20/20` wins**); Native C# 4-seed paired cross-check (`seeds 1..4`) beat v04 (`340.182 s → 308.163 s`, **`−32.020 s`**, **`4/4` wins**, `0` failures, `0` warnings). Native `--syntax-only` passed, exact native AST count is `5,033` (`<= 100,000`), and `micro_audit` reported `0` high/medium findings. Core changes: ① target-matched `place(Grounds.Dirt) + dig()` relay chain in `ore_approach_target()` (`z_want = max(z_here + 1, tz - (rem - 1))`, cost-gated against `ore_est_dig_h`, plus 2-step deeper-pit entry, cutting needles `#2+` overburden from `~63s` to `~18.3s` for `~8.8s` relay cost, `~−29s` net); ② min-hardness local dig on final step & `r0 == 1` zero-move pass-through; ③ fixed `get_pos_z() <= tz` (`−1.14s`), `ore_track_shift()` stale-coord re-read/re-prospect (`−0.30s`), 4-point consistency in `ore_triangulate()` (`−0.44s`), discriminant `O(1)` `ore_solve_l_shape()` (`−0.47s`), and shallow anchor `-5` (`−0.54s`). Archived v04 to `history/20261206_v04_5m37.567s_b4a0f91.py`. [Current Script](../../scripts/lb_ores_single.py) · [Steam Leaderboard](https://steamcommunity.com/stats/2060160/leaderboards/21444637/) · [Public Snapshot](../../status_snapshot.md)

Prior version (v04, 2026-12-16 live request `650` 22 official runs `5:37.567`, local random `5:40.530`) established the underlying single-drone architecture:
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

**2026-12-28** · Deep localization versus first3. An inward L saved 0.231 s on two pairs but lost 3.300 on the third, stopping at +0.946 s. Two-sphere lookup and conditional turns cost 0.533 and 0.973 s. Queued checks took 2.830, 2.731 and 2.578 wall seconds. Only 72 of 49,152 unweighted geometry keys below squared radius 48 have a unique single-sphere answer. Mining 500 blocks takes 195.145 s, leaving 0.210 s each at T=300. Include replacement shafts and iron in any restart decision. See .codex/tests/wave5/oreAngle.

**2026-12-28** · Compared with oreFirst/first3, Farm 1854–1926 distinguishes direct clearing from stability propagation. A distance of one can come from another column. Three variants probed above the last relay at target depth, extended probing to all last relays, then also raised the penultimate relay to at least −37. Against 304.426 s on Rust seeds 1–2, they added 0.388, 1.419 and 8.738 s. All six runs reached the goal but stopped at the first screen. Recovery of the assumed 44 blocks remains unproven. Screening took 1.10, 1.01 and 0.99 wall seconds. See `.codex/tests/wave4/oreCap/r1–r3`.

**2026-12-28** · At depth five on the 8-wide map, exclude points inside either measured sphere and use a unique remaining target. The closest ore can change. Keep the funding shaft and check adjacent iron every three layers in the third variant. The three screens saved 3.197, 3.053 and 4.079 s on eight pairs. Variant three went from 305.196 to 302.037 s on 1–20 (15 wins, −3.159 s, 95% interval [−5.060,−1.259]) and from 308.786 to 305.349 s on 101–120 (17 wins, −3.438 s [−4.745,−2.130]). Each side took 0.18 s wall. Default and separate 30-run random means were 302.547 and 305.189 s (0.82/0.23 s wall). Both missed 300 s. Retain 20c979e3 locally without promotion. Variant three finished C# seed 1 in 301.727 s with 4000 quartz (0.556 s wall). After 17 shafts the last 40 quartz still took 5.31 s. Evidence is under .codex/tests/wave3/oreFirst/ and ore3Check/l3/.

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Requiring three nearest-distance spheres to intersect the same ore block | Seed 1: 723.429 s | Each nearest ore block can differ, causing frequent mislocalization and fallbacks | [20261107_rejected_prospect_funded.py](history/20261107_rejected_prospect_funded.py) |
| Full-coverage trench grid | 3 seeds: 694.006 / 745.302 / 683.232 s | Digging and movement cost of single-drone full coverage outweighed paid-prospecting value | [20261107_rejected_trench_sweep.py](history/20261107_rejected_trench_sweep.py) |
| Full-field layer-by-layer stripping | Only 3,432 / 4,000 Quartz in 7,200 s | Heavy barren digging and collapse losses; failed to reach target | [Legacy Archive](history/) (see version table for multiple branches) |
| Four shafts | Official 1,069.625 s, initial 1,279.818 s | Preparation could be amortized, but barren-shaft searching was not eliminated | [Legacy Archive](history/) (see version table for multiple branches) |
| Chunk 2 high-hardness (`z≤-32`) wavefront stepping (`single_v4`) | 6-seed mean `359.839s` (vs. `single_v3` `352.622s`) | `h=6..10` stepping tended to over-dig and damage shallow `-32` needle tops, adding `+17s` net digging time | Reproducible from current logic; conclusion retained |
| Lowering initial/passive iron cap to 64 (`single_v5`) | 6-seed mean `353.360s` (vs. `single_v6` `350.841s`) | Occasional mid-run iron shortages triggered a second standalone funding pass, adding extra `clear()` and coal-digging overhead | Reproducible via current parameters; conclusion retained |

| Arrival re-prospecting on single-drone deep overburden (2026-12-24) | Regressed `+7.5 s` on Rust dev seeds | Extra iron consumption triggered additional standalone `ore_fund` passes; omitted in v05 | `.codex/tests/lb_ores_single_dec24/report.md` |

## Historical Official Versions

The table below is ordered by first commit date, with archived source code from each release. Full-run notes preserve the original reporting basis; early records with only filename timestamps and no category specified are labeled "version note" and are not treated as official local benchmarks.

| Date | Result (Live / Simulated / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 1279.818 s (build 26462009, 6 official full runs; request 347). | Established official live-game baselines for the remaining ten underground leaderboards | [20261106_v01_21m19.818s_effd70d1.py](history/20261106_v01_21m19.818s_effd70d1.py) |
| 2026-11-06 | 1069.625 s (build 26462009, 7 official full runs; request 376). | Reused shared map preparation across quad-shaft sampling for single- and multi-drone ores | [20261106_v02_17m49.625s_7acb6913.py](history/20261106_v02_17m49.625s_7acb6913.py) |
| 2026-11-25 | 548.381 s (build 26462009, 14 official full runs; request 436; public account 534.068 s; build 26732695 6-seed sim 542.903 s). | Three corner `-31` anchor ranging shafts + sphere exclusion + full-map trench-grid fallback; superseded by single shallow-anchor chained prospecting + offset tracking + Voronoi escape | [20261125_v03_9m08.381s_d30b5f59.py](history/20261125_v03_9m08.381s_d30b5f59.py) |
| 2026-12-06 | Live **5:37.567** (22 official runs, request 650); local random 5:40.530 (22 runs) | Single shallow anchor shaft, in-place chained prospecting, `(±1,±1)` offset tracking, Voronoi gradient escape, safe Rock wavefront | [20261206_v04_5m37.567s_b4a0f91.py](history/20261206_v04_5m37.567s_b4a0f91.py) |
| 2026-12-24 | Rust random **5:06.725** (`306.725 s`, 24/24 runs); 40-seed paired `−32.05 s` (`40/40`); C# 4-seed `−32.020 s` (`4/4`) | Target-matched `place(Dirt)+dig()` relay chain, min-hardness local dig, 4-pt triangulation, `-5` shallow anchor (`v05`) | [v05](history/20261224_v05_sim_5m06.725s.py) |
| 2026-12-29 | Rust 8 fixed seeds **4:56.917 (296.917 s**, **−7.827 s**); 16 seeds **296.358 s** (**−8.326 s**); C# seed 1 **299.390 s** (0 errors) | `z=-1` 1-dig shallow reroll + `(0,0,-1)/(1,0,-1)` lookup + matched iron economy + hot-path VM slimming (`v06`) | [v06](history/20270101_v06_sim_4m56.917s.py) |
| 2027-01-01 | Rust 1–8 · 296.875 s | Checked movement on the 8-wide map | [v07](../../scripts/lb_ores_single.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- If further trimming the final ~5–10 seconds after live regression (currently pure mining of 500 quartz blocks has a lower bound of `195.1s`, remaining overburden is ~`127s`, movement `20s`, and interpreter only `~6s`): explore selecting lighter-overburden bridges via 1t `get_hardness(dir)` without losing ore, and exact deficit-based iron control on the final cycle.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.

</details>

## Next Optimization Directions

Only L0.3 is open. Bound the main policy by residual demand and switch unfinished cases to the fallback. Group by observation history, bound switch probabilities and include transition cost and worst-case tails. Do not condition on successful probes.

At least 500 blocks. Compare deeper digging, relocation and restarts given known deposits, iron, depth and remaining demand. Condition on observations and charge the full tail after iron runs out.
