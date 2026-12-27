# Wood (Single-Drone) (`lb_wood_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_wood_single` · `Core:c40433ef7f29` · **wood ≥ 500,000,000** · Single drone · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=120.527 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥120.527 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** A tree or bush yields at most 409,600 or 81,920. At least 1221 tree equivalents. Replacing one tree with five bushes adds four plants and four harvests, 0.263376 seconds at fastest speed. At equal support and zero water a bush gives 7/20 of an isolated tree per nominal second, ahead of a two-neighbor tree at 1/4. Compare rotation and mixed harvests by integrated adjacency.

Evidence · World 1287,1384–1413,3827–3856. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Diagonal reservation.** Index x+8y. Cycle 0,1,57,58,50,51,43,44,36,37,29,30,22,23,15,8,9,10,11,19,18,17,25,24,32,39,47,46,54,53,61,60,4,5,6,7. Grow the main crop where (x+y) mod 4=0. Other visited cells can change. Allow grass or bush. Keep matching static requests. Reserve a mutable cell only if free or compatible, otherwise cut and retry. Fulfill and clear at the support visit. Every requester must finish before the next visit, so wait rather than skip.

Charge two actions per trial and 0/1/2 for no change, a grass transition or replacing one non-grass species with another. Fixed grass costs 8.795 actions per harvest. 2000 offline cycles gives 7.391 versus 8.078 with checkerboard reservations. Core work ≈297.08 seconds before setup, water, VM and maturity tails. Extra overhead must stay below about 281 ticks per harvest versus fixed grass. No free carrot supports.

**Internal comparison (240.363 s simulated reference).** Available actions per credit average 5.98 versus 7.391 for reservations alone. Cluster identical requests to share one rewrite across harvests and price the overlap window.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L842,1287,1384,1456,1478](../../../local_simulator/headless/Native/World.cs#L842) · [World.cs L3827](../../../local_simulator/headless/Native/World.cs#L3827) · [Farm.cs L2084](../../../local_simulator/headless/Native/Farm.cs#L2084) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig disabled · [Shared rules](../README.md#resource-board-premises)

At entity restart, reject offsets wrapping to self or exceeding Manhattan radius three before wrapping. Count accepted offsets per destination and choose among three other species. Check support species at harvest and charge seed, occupancy and rewrites.

Integrate Δt(1+4w)/2ᵏ between changes in neighbor count k. Half-time adjacency differs from permanent adjacency. Maintain separate nonwrapping tree and wrapping request graphs for rotating supports, fixed cores and mixed tree/bush harvests. See World 3827.

Source lines · World 1456–1522 · Farm 591–613,2011

**Conditional check.** At zero water with seven seconds of required age, three seconds with one neighbor then none gives 1.5+5.5 units in 8.5 seconds. Continuous adjacency takes 14. Initial neighbor count cannot decide pruning.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Tree and bush require planting and yield at most 5×512×160 and 512×160. Grant only trees and no adjacency slowdown (World 3827–3856). Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 2442 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. One worker, waive the final cooldown. Between credited plantings, departure while preserving the crop needs a standard move or swap. Discounted dinosaur moves overwrite the departing cell (World 3978–4024). Staying requires fertilizer or natural maturation beyond two action times. Charge one extra action per disjoint gap. At 164610 ns per operation, 732200 ticks give L=120.527 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-17, added a dedicated `fast-lap` loop (`visit_fast_*` while `num_items(Wood) < 481649920`, skipping per-tree target/finish checks and fixing `pass`/modulo-zero micro-overhead): native C# game-random **40/40** runs mean **4:03.578** (SE 0.350 s, 95% CI `[242.870, 244.285]` s, 0 warnings; paired fixed seeds 1–24 improved **−1.080 s** over `4:03.385`, 23/24 wins, 95% paired CI `[−1.312, −0.847]` s; grass-only 2nd-slot `slot2` was rejected in C# Stage 2 at `+0.155 s`). Previous version archived to `history/20261207_v12_4m04.632s_a1ab98d2.py`.

Retains 32 core tiles on an 8×8 torus, arranged into 16 pairs of adjacent trees by `(x // 2 + y) % 2 == 0`. Each station moves east from the left tree to the right tree, then crosses a corridor between two support tiles to enter the next station. The corridors of the 16 stations cover all 32 support tiles exactly. Replanting only one side takes 2 steps and replanting both sides takes 4 steps, giving a full-tour cost of **48 steps + 2 steps × number of both-side replant stations**. Already-matched entities release reservations as usual, and the four column-wrapping stations prefer the east side. [Official Script](../../scripts/lb_wood_single.py) · [Template](lb_wood_single.py) · [Generator](wood_single_gen.py) · [Codegen Recipe](lb_wood_single.codegen.json)

Full companion keys dispatch directly to fixed-tile handler functions. Core tiles reject Carrots. When one side of a corridor already has a replant request, a Carrot request requiring a fresh planting on the other side prefers rerolling, while existing reservations and matched entities continue to be reused. Each tile receives 4 water tanks on its first tree planting, and watering re-opens for one lap every 9 laps; if a maturity check detects an anomaly, the drone waters before waiting. The endgame retains in-field tree estimation and actual-inventory termination while continuing to fulfill remaining support reservations.

On 2026-12-07, native game-random adaptive sampling completed **30/30** full runs, totaling **7,338.973 game seconds**, mean **4:04.632**, SD **2.200 s**, 95% CI **[4:03.094, 4:06.171]**. Using all 5 parallel queue slots, wall time was **2.530 s**. Per-run final Wood was **500,001,280–500,408,320**, zero failures, zero warnings, zero dropped output. Audited **36,299** production tree harvests with **0** immature harvests. Native AST **19,540** nodes. Receipts are in `.codex/tmp/wood-single-v2/final-formal*`.

Paired on fixed seeds 1–30 against `a0f2f24`, the mean improved **251.791 → 243.309 s**, **30/30** faster, average saving **8.482 s**, 95% paired CI **[7.442, 9.521] s**, per-run saving **3.557–15.498 s**. Wall times for the frozen baseline and audited official new version were **1.380 / 2.580 s**, with all **36,304** production tree harvests mature in the new version. Astra R3's independent L1 8-seed comparison was **253.76 → 244.41 s**, 8/8 faster.

On 2026-12-07, the official full live-game run (request `589`, 30/30 runs, wall time `10.7s`, zero errors) scored **4:04.049**, ranking **#5 (out of 419 players)** on the public leaderboard refreshed on 2026-12-07 12:46 UTC—only **0.327 s** behind #4 **4:03.722** and **6.890 s** behind #1 **3:57.159** (local simulated mean `4:04.632`). [Public Snapshot](../../status_snapshot.md) · [Progress Summary](../../leaderboard_progress.md)

### Native Cost Breakdown

Total cost across 30 fixed seeds divided by actual production tree harvests. Watering & waiting includes watering actions, opening water waits, and ripeness waits; loop overhead from the latter two is deducted from VM & lightweight APIs. Seed 1 improved from **254.840 s** (old) to **242.708 s** (new), hotspot wall times **0.688 / 0.729 s**.

| Item | Target (t/tree) | Seed 1 Old | Seed 1 New | New 30-Seed Aggregate | New Per-Seed Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| Movement | 445 | 506.777 | 429.917 | 435.170 | 442.349 |
| Watering & waiting | 46 | 10.745 | 41.589 | 38.981 | 43.506 |
| VM & lightweight APIs | 30 | 32.186 | 29.518 | 29.466 | 29.771 |

Seed 1 movement dropped **613,200 → 520,200t**, saving **465 steps**. Watering actions rose **13,000 → 40,400t**, with water and ripeness waits totaling **9,923t** in the new version. The 30-seed native budget check took **3.485 s** wall time; breakdowns are in `.codex/tmp/wood-single-v2/{native-breakdown.txt,final-native-budget.json}`.

## Eliminated and Unused Approaches

**2026-12-28** · After matching the C# seed 1 script hash, sum shortest distances from the origin through 4531 successful 200-tick non-movement actions on a 8×8 torus. Holding locations and order fixed requires at least 2654 steps against 2656 observed, leaving at most 2 steps (0.065844 s) at unchanged other costs. The only detour took five steps from (3,0) to (0,0) against a minimum of three. Reordering support changes also affects adjacent tree growth (World 3830–3856). This applies only to that trace. See ./.codex/tmp/all25_deep/lb_wood_single/base/bar.jsonl.

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Astra R2 L1 alternative directions | 40-tree `k=2`, 32-domino fixed patrol, medium-water 5×5 / 6×6 / 7×7, unconditional core Carrots all failed screening | R3 switched to a 1-of-2 support corridor on the domino layout while keeping core tiles Carrot-free | Astra R2 L1 handoff |
| Astra R3 L1 alternative directions | A high-water small field, B free checkerboard with local rerouting, C global nearest task, D stop thresholds and fixed Soil all failed screening | Kept 8×8 and original inventory endgame, cutting travel on fixed geometry | Astra R3 L1 handoff |
| Water on every replant by single/double-tree water level | `k=1` thresholds 0.60 / 0.65 / 0.70 / 0.75 gave 30-seed means of 245.444 / 243.947 / 244.000 / 244.881 s | Water-level queries and threshold branches pushed seed 1 VM & lightweight APIs above 30t/tree | `.codex/tests/wood-single-v2/variants.py` |
| Every 9 laps, choose 2 or 4 tanks based on water level | Under the same corridor order, 30-seed mean was 243.432 s vs 243.371 s for unconditional 4 tanks | 2-tank and 4-tank action costs are identical; unconditional 4 tanks per lap saves a query and tops up when dry | `.codex/tests/wood-single-v2/second.py` |
| Skip satisfied core endpoints with no live tree | Under the same water policy, 30-seed mean rose from 243.923 to 244.712 s | Both endpoints still lie on the corridor link path; extra state checks raised seed 1 VM & lightweight APIs from 29.565 to 33.422t/tree | `.codex/tests/wood-single-v2/second.py` |
| Route C zero-detour conflicting-support switch | Scheduled 5 switches on seed 1 vs matched baseline; fixed seeds 1–30 mean rose 255.466 → 257.210 s | Default turnaround handoff windows were scarce; deadline tracking and replant cost exceeded saved rerolls | `.codex/tests/wood-single-v1/deadlines.py` |
| Water only on first tree planting or disable watering | Fixed 30 seeds finished 19/30 and 0/30 respectively | Water decay later in production caused immature trees; adopted periodic watering and maturity protection | `.codex/tmp/wood-single-v1/{wfirst,dry}-30.json` |
| Accept only odd-tile requests, or exclude even-tile Bushes | Fixed 30 seeds finished 6/30 and 30/30 respectively; the latter averaged 265.591 s | Preserving more production slots did not pay for increased rerolls | `.codex/tests/wood-single-v1/actions.py` |
| Reject Carrot requests before first Wood harvest | Fixed 30-seed mean 257.266 s vs matched control 256.357 s | Added early rerolls, slowing the full run | `.codex/tests/wood-single-v1/actions.py` |
| Legacy claim recorded intent only without confirming planting | Legacy 3 seeds had 4 / 2 / 3 normal mature Trees | Opening Carrot supports could lack materials; a registered support is not guaranteed installed | [Legacy Archive](history/) (multiple directions; see version table) |
| Prepare first tree and verify true support readiness | Seed 1 full run 378.299953 s; later frozen batches official 337.969682 s | Correctness fix worked, but startup, reference, and tour maintenance costs were high; superseded by current source | [20261024_rejected_readiness.py](history/20261024_rejected_readiness.py) |
| Per-tree round-trip fulfillment after 24 trees mature | Optimistic action budget 398.868962 s; still 332.499782 s even gifting support yield | Average round-trip distance and support overwrite costs were too high; not implemented | Budget only, no candidate written |
| Round-trip-free cache without type-based scheduling | Conditional long-run budget 318.107229 s under i.i.d. uniform requests; lowest sensitivity 297.722126 s | Hit rate ~1/3 with no Bush-removal byproduct on hits; cannot combine hit savings with maximum byproduct simultaneously | [Archived Entries](history/) (original log did not cite a standalone source) |
| Support watering/maturity wait, extra harvest of orphan or claimed Bush | Did not improve prior live-game runs | Companions only check entity type; waiting and extra harvest/plant gave no corresponding return | [Legacy Archive](history/) (multiple directions; see version table) |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Version note 5m40.868s | Chore: complete leaderboard docs and organize per-board notes | [20260418_v01_5m40.868s_5bf0cea6.py](history/20260418_v01_5m40.868s_5bf0cea6.py) |
| 2026-04-24 | Version note 5m40.868s | Chore: organize leaderboard strategy scripts and iteration rules | [20260424_v02_5m40.868s_8deede45.py](history/20260424_v02_5m40.868s_8deede45.py) |
| 2026-05-31 | Version note 5m36.679s | Refactor: consolidate leaderboard script sources of truth | [20260531_v03_5m36.679s_0224fb21.py](history/20260531_v03_5m36.679s_0224fb21.py) |
| 2026-06-09 | Version note 5m36.679s | Remove single-drone Wood probe counters | [20260609_v04_5m36.679s_380649aa.py](history/20260609_v04_5m36.679s_380649aa.py) |
| 2026-10-27 | 5:37.970 (2026-10-26, official full 22 runs, request 109). | Self-funded startup capital and frozen support batches for single-drone Wood | [20261027_v05_5m37.970s_13b3f691.py](history/20261027_v05_5m37.970s_13b3f691.py) |
| 2026-11-07 | 5:23.269 (2026-11-16, 3-run mean of request 518); matched 6-run sim mean 5:21.937. | Checkerboard tree patrol handling companion supports and seed costs concurrently | [20261107_v06_5m23.269s_d30b5f5.py](history/20261107_v06_5m23.269s_d30b5f5.py) |
| 2026-12-06 | Random sim 4:18.670 (28/28), live 4:18.103 (request 576) | Dual-column switchback and bottom-row combined sweep, migrated from `fc73f0a` | [Post-reorg Official Build b4a0f91](history/20261206_v07_sim_4m18.670s_b4a0f91.py) |
| 2026-12-07 | Random sim 4:12.347 (29/29), fixed-seed paired avg −6.522 s | Fixed-tile companion dispatch, 2×2 switchback, and inventory endgame | [Executable a0f2f24](history/20261207_v08_sim_4m12.347s_a0f2f24.py) |
| 2026-12-07 | Random sim 4:04.632 (30/30), fixed-seed paired avg −8.482 s | 48-step domino loop and 1-of-2 support corridors | [Current Execution Script](../../scripts/lb_wood_single.py) |

The initial seeds 1–6 comparison of the dual-column switchback lowered the mean from 321.937 to 256.473 s, while a fully unrolled prototype reached 255.723 s. The column-unrolled variant was adopted at that time.

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Compare short tours, dominoes and variable visits. Integrate tree age between neighbor changes. Bound support detours and delayed harvests together, then exhibit a feasible tour. A search over 48 steps and at most one adjacent core excludes other tour lengths.
