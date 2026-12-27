# Carrots (Multi-Drone) (`lb_carrots`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_carrots` · `Core:c40433ef7f29` · **carrot ≥ 2,000,000,000** · No single-drone restriction · Full unlocks · Starting stock power=1000000000, hay=1000000000, wood=1000000000

**Only L0.3 is open.** L=50.337 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥50.337 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** Do not assume a rewrite per request. At least 24415 full-yield plants, or 72338 fixed plants for mean output under uniform unfiltered fixed supports. One miss loses 81,408. A rewrite shared across h plants costs 200/h ticks each only with overlapping validity. Build a conflict graph before partitioning.

Evidence · World 1287,1384–1413,1456–1502 · Farm 591–613. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Diagonal reservation.** Index x+8y. Cycle 3,2,10,9,17,16,24,25,26,27,28,29,21,22,14,15,7,6,5,4. Grow the main crop where (x+y) mod 4=3. Within 8×4 only {9,25,26,27,22,6,5,4} can change. Reject mutable cells owned by others. Allow grass, bush or tree. Keep matching static requests. Reserve a mutable cell only if free or compatible, otherwise cut and retry. Fulfill and clear at the support visit. Every requester must finish before the next visit, so wait rather than skip.

Charge two actions per trial and 0/1/2 for no change, a grass transition or replacing one non-grass species with another. Fixed grass costs 9.045 actions per harvest. Screening 4096 masks ignoring conflicts and sampling the candidate for 10000 cycles gives 8.388 versus 8.511 with every visited support mutable. Core work ≈210.7 seconds before setup, water, VM and maturity tails. Extra overhead must stay below about 131 ticks per harvest versus fixed grass. Till main cells first and pay for retries.

**Internal comparison (181.066 s simulated reference).** Available actions per credit average 7.208 versus 8.388 for reservations alone. Cluster identical requests to share one rewrite across harvests and price the overlap window.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L842,1287,1384,1456,1478](../../../local_simulator/headless/Native/World.cs#L842) · [Farm.cs L558,591](../../../local_simulator/headless/Native/Farm.cs#L558) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

At entity restart, reject offsets wrapping to self or exceeding Manhattan radius three before wrapping. Count accepted offsets per destination and choose among three other species. Check support species at harvest and charge seed, occupancy and rewrites.

A support can serve successive species. Assign harvest order and writer to every border request. Reject only conflicts lacking a legal rewrite window. Merge net credits in commit order and compare shared and dedicated supports. Reject incompatible permanent uses of one cell.

Source lines · World 1456–1522 · Farm 591–613,2011

**Conditional check.** 24,415 perfect harvests leave 76,800 spare. One half yield fits, two lose 81,920. One mismatch loses 81,408 and leaves 4,608 outstanding. A single border conflict can force another harvest.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Each carrot costs 512 hay and wood each and pays at most 512×160. Waive materials and tilling. Dinosaur tails may also alter soil (World 518–525). Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 48830 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. Half-open 200-operation windows permit one submission per slot. Replacement costs a spawn delay. Clearing destroys siblings and costs another window. Even granting free forks the first five windows hold at most 1+2+4+8+16 submissions, then 32 each. Waive the last window. At 164610 ns per operation, 305800 ticks give L=50.337 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-24, upgraded to **v17 (`multi_p0_handoff` + `hol_slack=1.5` + `defer_outer_untill=True` + earlier water release `(4,8,14,20)` / `bulk_stock=20` + 2-tank bulk `steady_ceil=0.72` / `non_wasting_bulk=False` + compressed warmup `t_open=32` / `ramp_laps=9`)**:
- **Rust unbiased random (`40/40` runs, `7,242.6` game-s)**: **`3:01.066` (`181.066 s`)** (SD `0.318 s`, SE `0.050 s`, 95% CI `[180.964, 181.168] s`, `0` failures, `0` warnings, `0` multiplier drops).
- **Rust 40-seed paired (`dev 1..20 + holdout 31..50`) vs v16**: Dev `181.475 s → 181.113 s` (**`−0.363 s`**, 95% CI `[−0.610, −0.115] s`, `15/20` wins), Holdout `181.484 s → 181.027 s` (**`−0.457 s`**, 95% CI `[−0.689, −0.226] s`, `17/20` wins), combined **`−0.410 s`** (95% CI `[−0.572, −0.248] s`, **`32/40` wins**).
- **Native C# 4-seed paired (`1..4`) vs v16**: `181.778 s → 181.323 s` (**`−0.455 s`**, 95% CI `[−0.883, −0.027] s`, **`4/4` wins**, `0` failures, `0` warnings).
- Passed `generate.py --check`, native `--syntax-only`, Python AST `35,215` (native AST `~26,269 <= 100,000`), and `micro_audit.py` (`0` high/med). Archived v16 to `history/20261224_v16_3m01.559s_c0bbf88.py`. [Current Script](../../scripts/lb_carrots.py) · [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

Prior v16 (2026-12-24, Rust random `3:01.559`, C# 4-seed `181.778 s`) introduced binary-tree `fast_spawn`, folded `start_approach`, `no_hol_block`/`prio_q`/`dyn_handoff` warmup, and `(6,10,18,32)` water tiers (`−0.673 s` over v15 on 40 seeds). Prior v15 (2026-12-17 live `3:02.169` `#4`, C# random `3:02.258`) introduced 28-tile `ready_at` warmup and two-phase bulk watering over v14 (`3:08.128`). Earlier v14 established the `(16,0)/(6,2)` 14-core layout:

Uses `(16,0)` and `(6,2)` to generate 32 translated partitions. In each zone, the 14 production cores are tilled on first visit while the perimeter remains Grass. Cross-zone requests are accepted only for Grass on the four permanent Grass tiles of neighboring zones, and writable in-zone supports are replanted according to reservations. Already-matched peripheral supports are skipped directly on the fixed loop, and new crops on Grass are planted directly over it. Every drone runs the same per-tile code along a generated spawn route, and the main drone exits only after all worker drones finish.

During the first `48` s, drones prioritize harvesting nearby mature plants, installing supports, or planting idle cores. Expected maturity time is estimated as `6.5 / (1 + 4 × water_level)`, while still confirming via the native API before harvesting. During warm-up, same-type reservations merge via reference counts, while conflicting-type requests and cycle-forming dependencies are rerolled. When warm-up ends, new sowing stops to drain standing crops before switching back to the 28-tile fixed tour. Shared water-stock tiers are `12 / 32 / 72`, requiring at least 9 tanks in the low tier to water and using at most 2 tanks per call when stock exceeds 100 tanks.

| Verification | Result |
| --- | --- |
| Fixed seeds 1–12 vs legacy | `222.522s → 188.003s`, 12/12 faster, average saving `34.519s`, 95% paired t-interval `[34.089, 34.949]s`. Sim wall time `10.17s / 38.03s`. |
| Fixed seeds 1–12 vs fixed loop | Fastest fixed loop averaged `190.027s`; warm-up version was 12/12 faster, average saving `2.024s`, 95% paired t-interval `[1.665, 2.384]s`. Official generated output passed 12-run per-event audit with 0 warnings and 0 multiplier drops. |
| Fixed-loop native breakdown | Initial water-pool sweep tested 6 seeds with an 8-tank reserve, mean `190.141s`. Per production harvest: movement `404.04t`, rerolls `201.98t`, supports `216.91t`; 0 normal harvests and 0 warnings across 6 runs. |
| Seed 1 warm-up breakdown | Fixed loop `190.507s`, warm-up `188.568s`. First-48s full-multiplier harvests rose `3,617 → 4,028` with identical water usage (`1,217` tanks). Per plant: explicit ripeness wait `195.43t → 28.63t`, movement `404.17t → 452.15t`, rerolls `202.14t → 216.90t`, supports `217.33t → 216.83t`, interpreter excluding ripeness wait `39.05t → 126.89t`. |
| Full game-random sampling | `game_leaderboard_random`, 39/39 runs, cumulative `7,342.565s`, mean `188.271s`, adaptive 95% interval `[188.040, 188.502]s`, SD `0.369s`. All 5 available simulation slots used; wall time to reach threshold with per-run audit was `144.637s`. |
| Per-run random audit | 0 failures, 0 warnings, 0 dropped output. Stock `2,000,076,800–2,000,240,640`, only main drone remaining per run, all 128 permanent Grass tiles untouched. All `952,199` production harvests yielded `81,920`, including `30,626` cross-zone full-multiplier harvests. |
| Codegen & native parser | Native `--syntax-only` passed; AST has 19,047 nodes. |

Paired runs, native hotspots, and per-run receipts are in `.codex/tmp/carrots-multi-v1/`.

## Eliminated and Unused Approaches

**2026-12-28** · Lines 4064–4091 already reuse matching reservations. Earlier variant B4 assigned permanent grass to cell 8. On 20 development pairs the difference was −0.151 s, 95% interval [−0.442,0.140]. On 20 holdout pairs it was +0.064 s [−0.186,0.315]. Both intervals include zero. Charge lost dynamic choices against new availability across zone boundaries. See .codex/tests/attack/lb_carrots/l3_b4/.

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| All drones racing for water at low stock | 1-tank reserve warned in 6/6 runs, 4-tank reserve warned in 4/6 runs; warm-up with 8-tank reserve warned in 1/12 runs | Water stock read concurrently can be consumed by another drone before use. Final version checks the low-stock tier first and sets the minimum release floor to 9 tanks | `.codex/tmp/carrots-multi-v1/` |
| Top off 2–4 tanks at once under high stock | On 6 fixed-loop runs with a 4-tank reserve, per-run times matched the max-2-tanks-per-call version identically | No full-run gain in this sample; kept max 2 tanks per call | `.codex/tmp/carrots-multi-v1/` |
| No reservations, free cross-zone direct companion planting | 503.663472 s with only 739794432/2000000000 Carrots, hitting budget | Supports overwrote one another; high-multiplier maturity rate only ~24.3%; movement and immature removals far higher than current source | [20261029_rejected_direct_companion_worker.py](history/20261029_rejected_direct_companion_worker.py) |
| 4×8 fixed checkerboard, frozen support batches | Full run 269.950359 s; contemporary two-phase parent 277.755507 s | Cross-zone rejections, queued empty visits, and 20743 support overwrites limited throughput; superseded by dynamic requests | [20261026_rejected_multi_cohort.py](history/20261026_rejected_multi_cohort.py) |
| Full-field pure planting without polyculture | Historical short window had no completed runs | Seed consumption and low-multiplier throughput cannot meet the target | [Legacy Archive](history/) (multiple directions; see version table) |
| Two-phase full-field Bush preparation | Official 276.794 s | Fixed unready startup supports, but setup and static acceptance costs were higher; kept as correctness history | [Legacy Archive](history/) (multiple directions; see version table) |
| Full-field watering on legacy tour | Seed 1 with W 0.35 / 0.50 / 0.75 / 0.90 took 238.570 / 245.168 / 248.664 / 248.412s | Extra watering exceeded realizable throughput of the legacy tour; at 0.75 and above, supply could not sustain the full-field target water level. | `s-carrots-v2/build.py --mode base` |
| Rim odd static Grass and mixed-color anchors | Same seed: static Grass with cross-zone allowed / forbidden 237.575 / 267.264s, mixed 236.498s, corner Grass 230.336s | Confirmed cross-zone acceptance helps, but anchor footprint and detours offset most of the gain. | `rim`, `rim_no_foreign`, `mixed`, `corners` |
| 2×16 / 8×4 and center-tile-only planting | Same seed: static-Grass 2×16 / 8×4 took 260.776 / 236.786s. 4×8 center zone with staggered route averaged ~226.6s across 3 seeds | Shrinking the production zone cut rerolls, but edge support trips and extra laps increased movement. | `thin`, `wide`, `ready_core` |
| Retain immature crops without renewing support reservations | ~232.6s across 3 seeds | Merely deferring harvest allows fulfilled supports to be overwritten on the next lap. | `ready_nor` |
| Expanding permanent Grass (`G=8/12`) or core count (`K=12/16`) on `(16,0)/(6,2)` | Rust s1..6: `G=8` `+0.814s`, `G=12` `+1.728s`, `K=16/G=12` `+10.268s` | Although `G=8/12` reduces steady-state detours slightly, removing outer tiles shrinks warmup's 28-tile pool while water is scarce; `K=12` hits growth-time waits (`lap 1.55s < max grow`) and `K=16` increases boundary rerolls. | `.codex/tmp/lb_carrots_dec25/r1/` |
| Raising `steady_ceil` (`0.84/0.90/0.94`) or unchecked inline bulk-2 watering | Rust s1..6: `sc=0.84/0.90/0.94` `+0.47/+0.81/+1.00s`; unchecked inline bulk-2 `+2.26/+3.11s` | Higher ceiling increases `use_item` call frequency and drains shared water earlier; unchecked 2-tank pours at `w=0.72` waste 0.22 water/call and starve the pool. | `.codex/tmp/lb_carrots_dec25/` |
| `defer_unripe='ramp'`, `uncured` fertilizer, `multi_slot=True`, `min_r` scan sleep, or core-priority warmup dispatch | Rust s1..6: `defer_ramp` `+1.155s`, `uncured_ramp` `+0.011s`, `multi_slot` `+0.311s`, `core_prio` `+0.47s` vs anchor | Skipping unripe cores wastes a full lap + loop walk; uncured fertilizer's 50% yield loss offsets wait savings; core-priority warmup increases travel detours over pure nearest-ready dispatch. | `.codex/tmp/lb_carrots_dec25/` |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Import TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial updates to selected leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-26 | Unrecorded | Optimize Carrots leaderboard polyculture route | [20260426_v03_5451789b.py](history/20260426_v03_5451789b.py) |
| 2026-05-31 | Version note 9m33.732s | Refactor: consolidate leaderboard script sources of truth | [20260531_v04_9m33.732s_0224fb21.py](history/20260531_v04_9m33.732s_0224fb21.py) |
| 2026-06-08 | Version note 4m45.820s | Refresh Carrots 6-anchor layout | [20260608_v05_4m45.820s_79f09ff3.py](history/20260608_v05_4m45.820s_79f09ff3.py) |
| 2026-06-08 | Version note 4m41.545s | Refresh Carrots 8-anchor layout | [20260608_v06_4m41.545s_2037d095.py](history/20260608_v06_4m41.545s_2037d095.py) |
| 2026-06-08 | Version note 4m34.363s | Refresh Carrots polyline-anchor layout | [20260608_v07_4m34.363s_88e63930.py](history/20260608_v07_4m34.363s_88e63930.py) |
| 2026-06-08 | Version note 4m32.943s | Refresh Carrots watering thresholds | [20260608_v08_4m32.943s_964926a0.py](history/20260608_v08_4m32.943s_964926a0.py) |
| 2026-06-09 | Version note 4m32.943s | Remove multi-drone Carrots statistics counters | [20260609_v09_4m32.943s_1a010ab5.py](history/20260609_v09_4m32.943s_1a010ab5.py) |
| 2026-06-09 | Version note 4m32.943s | Cache water-stock reads for resource leaderboards | [20260609_v10_4m32.943s_55e362fc.py](history/20260609_v10_4m32.943s_55e362fc.py) |
| 2026-10-27 | 4:36.794 (2026-10-26, official full 27 runs, request 86). | Migrate seven live-ranked strategies and record full statistics | [20261027_v11_4m36.794s_9d2d3c31.py](history/20261027_v11_4m36.794s_9d2d3c31.py) |
| 2026-11-03 | Live 3:51.429 (request 251, 32 runs); local random 3:51.477 (60 runs). | In-zone dynamic reservations, cross-zone rerolls, and 0.15 watering | [20261103_v12_3m51.429s_d8541c9f.py](history/20261103_v12_3m51.429s_d8541c9f.py) |
| 2026-12-05 | Local random 3:42.419 (33 runs) | Defer immature harvests with support renewal, skip matched supports, water at 0.25 | [20261205_v13_sim_3m42.419s_628936a.py](history/20261205_v13_sim_3m42.419s_628936a.py) |
| 2026-12-07 | Live 3:08.128 (#4, 39 runs, request 594); local random 3:08.271 (39 runs) | 14-core compact zone, permanent-Grass cross-zone contract, 48 s warm-up, and dynamic water tiers | [20261217_v14_3m08.271s.py](history/20261217_v14_3m08.271s.py) |
| 2026-12-17 | Live 3:02.169 (#4); C# random 3:02.258 (30/30 runs) | 28-tile `ready_at` warm-up and two-phase inline bulk watering | [20261217_v15_3m02.169s_e4f09fe.py](history/20261217_v15_3m02.169s_e4f09fe.py) |
| 2026-12-24 | Rust random 3:01.559 (40/40 runs); C# 4-seed 181.778s | Binary-tree `fast_spawn`, folded approach, `no_hol_block`/`prio_q`/`dyn_handoff`, `(6,10,18,32)` tiers | [20261224_v16_3m01.559s_c0bbf88.py](history/20261224_v16_3m01.559s_c0bbf88.py) |
| 2026-12-24 | Rust random **3:01.066** (40/40 runs); Rust 40-seed `−0.410s` (`32/40`); C# 4-seed `181.323s` (`−0.455s`, `4/4`) | `multi_p0_handoff`, `hol_slack=1.5`, `defer_outer_untill`, `(4,8,14,20)` / `bulk_stock=20` tiers, `steady_ceil=0.72` / `b2=0.75`, `t_open=32` / `ramp_laps=9` | [Current Script](../../scripts/lb_carrots.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Warm-up traded explicit ripeness waits for extra movement and task scanning. Next, compare filtering and dispatch costs for nearest-task selection, choosing by first-48s effective harvests and full-run net gain.

New directions follow the [Shared Strategy Selection Workflow](../../README.md#strategy-selection-and-elimination) to record mechanisms, budgets, confidence levels, and stop conditions; new results are written back to this page and the research status JSON.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Build a timed graph of crop cells and mutable supports. Compare isolated zones, staggered shared borders and unequal partitions with contention and stragglers. Optimizing the order on one core set does not establish the optimality of 32 zones with paired supports.
