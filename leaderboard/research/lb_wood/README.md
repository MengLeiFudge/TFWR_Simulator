# Wood (Multi-Drone) (`lb_wood`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_wood` · `Core:c40433ef7f29` · **wood ≥ 10,000,000,000** · No single-drone restriction · Full unlocks · Starting stock power=1000000000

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

**Premise review · open.** A tree or bush yields at most 409,600 or 81,920. At least 24415 tree equivalents. A horizontal pair contributes at most one unit of dry tree growth per second, hence at most 512 across 32×32. At equal support and zero water a bush gives 7/20 of an isolated tree per nominal second, ahead of a two-neighbor tree at 1/4. Compare rotation and mixed harvests by integrated adjacency.

Evidence · World 1287,1384–1413,3827–3856. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Diagonal reservation.** Index x+8y. Cycle 3,2,10,9,17,16,24,25,26,27,28,29,21,22,14,15,7,6,5,4. Grow the main crop where (x+y) mod 4=3. Within 8×4 only {26,27,5,4} can change. Reject mutable cells owned by others. Allow grass or bush. Keep matching static requests. Reserve a mutable cell only if free or compatible, otherwise cut and retry. Fulfill and clear at the support visit. Every requester must finish before the next visit, so wait rather than skip.

Charge two actions per trial and 0/1/2 for no change, a grass transition or replacing one non-grass species with another. Fixed grass costs 9.045 actions per harvest. Screening 4096 masks ignoring conflicts and sampling the candidate for 10000 cycles gives 8.819 versus 9.507 with every visited support mutable. Core work ≈221.52 seconds before setup, water, VM and maturity tails. Extra overhead must stay below about 45 ticks per harvest versus fixed grass. No free carrot supports.

**Internal comparison (203.629 s simulated reference).** Available actions per credit average 8.107 versus 8.819 for reservations alone. Cluster identical requests to share one rewrite across harvests and price the overlap window.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L842,1287,1384,1456,1478](../../../local_simulator/headless/Native/World.cs#L842) · [World.cs L3827](../../../local_simulator/headless/Native/World.cs#L3827) · [Farm.cs L2084](../../../local_simulator/headless/Native/Farm.cs#L2084) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

At entity restart, reject offsets wrapping to self or exceeding Manhattan radius three before wrapping. Count accepted offsets per destination and choose among three other species. Check support species at harvest and charge seed, occupancy and rewrites.

Track two consecutive rows of ages, active intervals and supports. Recompute both neighbor counts at each seam. One fully matched tree equals five matched bushes in output. Compare staggered density and sparse planting under one water budget and last readiness time. See World 3827.

Source lines · World 1456–1522 · Farm 591–613,2011

**Conditional check.** At equal water and age two permanently adjacent trees equal one isolated tree in combined growth. Half-time adjacency yields 1.5 isolated-tree equivalents. Staggering depends on the duration of adjacency, not density alone.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Tree and bush require planting and yield at most 5×512×160 and 512×160. Grant only trees and no adjacency slowdown (World 3827–3856). Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 48830 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. Half-open 200-operation windows permit one submission per slot. Replacement costs a spawn delay. Clearing destroys siblings and costs another window. Even granting free forks the first five windows hold at most 1+2+4+8+16 submissions, then 32 each. Waive the last window. At 164610 ns per operation, 305800 ticks give L=50.337 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-24, upgraded to **v19 (`G4_SL0_FL62`, 3 recipe params only — zero generator edits)**:
- **Rust unbiased random (`40/40` runs, `8,145.1` game-s)**: **`3:23.629` (`203.629 s`)** (SD `0.434 s`, SE `0.069 s`, 95% CI `[203.490, 203.767] s`, **`−0.523 s`** vs v18 `204.152 s`, `0` failures, `0` warnings).
- **Rust 40-seed paired (`dev 1..20 + holdout 31..50`) vs v18**: Dev `204.005 s → 203.587 s` (`−0.418 s`, `16/20`), Holdout `204.329 s → 203.634 s` (**`−0.695 s`**, 95% CI `[−0.947, −0.442] s`, **`18/20` wins**), combined **`−0.556 s` (`34/40` wins)**.
- **Native C# 4-seed paired (`1..4`) vs v18**: `204.534 s → 204.018 s` (**`−0.516 s`**, 95% CI `[−0.867, −0.165] s`, **`4/4` wins**, `0` failures, `0` warnings).
- Passed `generate.py --check`, native `--syntax-only`, exact native AST `49,993` (`<= 100,000`), and `micro_audit.py` (`0` high/med). Core changes in `lb_wood.codegen.json`: ① `grass` `6 → 4` permanent odd grass (converting zero-detour `(-2,-1)` & `(-2,1)` into dynamic supports for `+14` net companion outcomes at 0 travel); ② `core_route` `[0,1,5,9,6,3,8,4,7,10,2]` (exhaustive 138-cycle search for 4-grass set: multi-slot visits `20 → 24`, collision pairs `307 → 281`); ③ `fast_laps` `64 → 62`. Archived v18 to `history/20261222_v18_3m24.152s_c51c2f6.py`. [Current Script](../../scripts/lb_wood.py) · [Public Snapshot](../../status_snapshot.md) · [Progress Summary](../../leaderboard_progress.md)

Prior version (v18 / `j2_c14_dryf82`, 2026-12-22 Rust random 40 runs `3:24.152`, live `3:24.220` `#3`) established the 11-core `CYC14` + multi-slot non-HOL-blocking support + binary `fast_spawn` + four-phase pipeline:

Prior version (v17): on 2026-12-07, the official full live-game run (request `590`, 34/34 runs, wall time `437.1s`, zero errors) scored **3:33.200**, taking **#1 (out of 1,015 players)** on the public leaderboard refreshed on 2026-12-07 12:46 UTC and beating #2 **3:33.825** by **0.625 s**; the local native game-random mean is **3:33.100** (**7.930 s** faster than `cccd20b` at **3:41.030**, 95% CI upper bound **3:33.442**, differing from live by only `0.05%`).

Retains the `(6,2)` and `(2,6)` lattice and `(0.24, 0.16)` nearest-representative mapping. Each zone has 11 non-adjacent-tree cores, 16 writable supports, and 5 permanent Grass tiles. Each drone follows a 22-step closed core tour, inserting support visits by minimum incremental distance while skipping support tiles that already match or have no pending request. Cross-zone requests are accepted only for Grass on neighboring zones' permanent Grass tiles. Variants that skipped cores across the whole tour or only at turnarounds were both slower than the fixed tour, so the official version keeps the fixed core tour.

Watering is deferred when shared water stock is below `12` tanks; at `12` and `32` tanks, 1 tank is applied when tree-tile water drops below `0.25` and `0.50`, respectively. Once stock reaches `72` tanks, tree tiles below `0.75` before planting are topped off to full, and immature trees retain rescue watering. Planting Carrots still reserves `16,384` Hay, while the threshold for proactively harvesting idle mature core Grass for Hay is set separately to `49,152`.

| Verification Item | Result |
| --- | --- |
| Fixed seeds 1–12 | `cccd20b` mean `220.791s`, current `212.976s`, 12/12 faster. Average saving `7.814s`, 95% paired t-interval `[7.322, 8.306]s`, per-run saving `6.466–9.078s`. Wall time `31.84s / 31.25s`. |
| Fixed seed 1 native hotspots | `220.522s → 213.490s`. All-drone movement `13,168,800t → 12,890,400t`, rerolls `24,504 → 22,045`, total interpreter `2,955,379t → 2,876,921t`, excluding ripeness-wait polling `700,646t → 741,241t`. |
| Fixed seeds 1–6 per-event audit | All `1,090` in-zone low-multiplier harvests in the old version were Carrot companion requests landing on Bush tiles; native tracing pinpointed Bush fallback when seed materials ran short. Current in-zone low-multiplier count is `222` (`28–46` per run), cross-zone low-multiplier `0`. Rerolls amortized over 32 drones equal `45.50s`; average water consumed `5,348 / 5,452` tanks. |
| Full game-random sampling | `game_leaderboard_random`, 34/34 runs, cumulative `7,245.386s`, 0 failures, 0 warnings, 0 dropped output. All 5 available simulation slots used; wall time to reach threshold with event audit was `110.625s`. |
| Random time distribution | Mean `213.100s`, adaptive 95% interval `[212.758, 213.442]s`, SD `0.516s`. |
| Per-run random audit | Final Wood stock `10,000,024,064–10,001,226,240`, only main drone remaining per run. Cross-zone full-multiplier harvests `50,275`, cross-zone low-multiplier and immature production harvests both `0`. In-zone low-multiplier `1,193` (`24–48` per run); all 160 permanent Grass tiles untouched in every run. |
| Codegen & native parser | All 9 `generate.py --check` checks and native `--syntax-only` passed; leaderboard AST count is 10,419 nodes. |

Proactive Hay-harvest thresholds of `32,768 / 49,152 / 65,536` gave 6-seed fixed means of `213.295 / 212.968 / 213.256s`. After comparing high-water thresholds `0.72 / 0.75 / 0.78`, water-stock floor `16`, and enabling tail checks on lap `75`, the 12-seed results kept `0.75` with lap `60`. Fixed-seed, native-hotspot, companion-diagnostic, and random-audit receipts are in `.codex/tmp/wood-multi-v2/`.

## Eliminated and Unused Approaches

**2026-12-28** · On the earlier C# seed 1 run, warmup line 10938 issued 2773 harvest calls, worth up to 1.136 billion wood at full yield. Production overlaps setup. For trees still unripe after watering, initially below 0.65 water and without a reservation, consider retaining the growing flag and renewing the support request. If 130 cases save 0.19 s each at two extra moves, the 32-drone average is only 0.50 s before conflicts and water shortages. Untested. See .codex/tmp/all25_deep/lb_wood/base/hs.json.

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Skip already-satisfied non-growing cores | Full-tour skipping `213.367s` vs same-parameter fixed tour `213.023s`. Skipping only in windows that shorten turnarounds reached `213.149s` vs current fixed tour `212.976s` | Both skipping schemes increased native full-run mean | Fixed seeds 1–12, `.codex/tmp/wood-multi-v2/` |
| 16-core warm-up, lattice swap, blind dynamic-tile acceptance | Eliminated at Astra L1 | Wave 24 layout and acceptance screening | Astra L1 direction screening |
| On-arrival reordering, mixed `k=1` tree pairs, dedicated 2/4-drone collaboration | Eliminated at Astra L1 | Wave 24 tour and collaboration screening | Astra L1 direction screening |
| 16-core tree-pair dominoes | Astra L1 `297.8s`, ripeness wait `709t`/harvest | Single-drone planar loop leaves interior holes; the 32-drone shared water pool cannot sustain 512 adjacent trees | Astra L1 direction screening |
| Diamond 16-core compact zone | Eliminated at Astra L1 | Phase 1 adopted the 12-core plus permanent-Grass-boundary combination | Astra L1 direction screening |
| Strictly restrict dynamic requests to own zone | Seed 1 full run 308.66696001 s | More full-multiplier realizations, but total cost of rerolls, immature removals, and management was higher | [20261028_rejected_github_multi_dynamic.py](history/20261028_rejected_github_multi_dynamic.py) |
| Fixed-checkerboard permanent supports & quarter-tree layout | 2048-tree component 41.090936 s; extrapolated with startup 362.986578 s | Acceptance rate, unripe empty visits, and support prep could not meet budget | [20261024_rejected_quarter_component.py](history/20261024_rejected_quarter_component.py) |
| 32-drone frozen support batches | Official 283.894731 s | Full-companion correctness held, but freeze/queuing overhead was reduced by the current patrolling-request structure | [Legacy Archive](history/) (multiple directions; see version table) |
| Legacy dynamic supports preserving Soil | 3-seed 388.641082 s, improved over older 403.344651 s | Saved tilling but still incurred heavy support round-trips and low multipliers; superseded by later structures | [20261024_rejected_soil_preserve.py](history/20261024_rejected_soil_preserve.py) |
| Protect Bush, water supports, Tree-slot relay & helper | Historical support-lock ~433.784 s; multiple helper budgets failed to break even | Reducing overwrites loses coverage; tree-slot rewrite/restore and waiting carry real cost, and supports do not need to mature | [Legacy Archive](history/) (multiple directions; see version table) |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Import TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial updates to selected leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-24 | Unrecorded | Improve Wood leaderboard polyculture route | [20260424_v03_ebfb10f3.py](history/20260424_v03_ebfb10f3.py) |
| 2026-04-25 | Unrecorded | Migrate external candidate for Wood leaderboard | [20260425_v04_7ae1014e.py](history/20260425_v04_7ae1014e.py) |
| 2026-05-31 | Version note 10m22.851s | Refactor: consolidate leaderboard script sources of truth | [20260531_v05_10m22.851s_0224fb21.py](history/20260531_v05_10m22.851s_0224fb21.py) |
| 2026-06-08 | Version note 7m36.580s | Refresh Wood leaderboard Grass support relay strategy | [20260608_v06_7m36.580s_9f8142fa.py](history/20260608_v06_7m36.580s_9f8142fa.py) |
| 2026-06-08 | Version note 7m06.871s | Refresh Wood leaderboard Grass/Carrot support strategy | [20260608_v07_7m06.871s_3b31b4e7.py](history/20260608_v07_7m06.871s_3b31b4e7.py) |
| 2026-06-08 | Version note 6m40.073s | Refresh Wood leaderboard immature Bush overwrite strategy | [20260608_v08_6m40.073s_4d4057a1.py](history/20260608_v08_6m40.073s_4d4057a1.py) |
| 2026-06-09 | Version note 6m40.073s | Reduce Wood target-check frequency | [20260609_v09_6m40.073s_fcd6b90d.py](history/20260609_v09_6m40.073s_fcd6b90d.py) |
| 2026-06-09 | Version note 6m40.073s | Remove multi-drone Wood statistics counters | [20260609_v10_6m40.073s_ec6beb18.py](history/20260609_v10_6m40.073s_ec6beb18.py) |
| 2026-06-09 | Version note 6m40.073s | Cache Carrot planting cost for Wood leaderboard | [20260609_v11_6m40.073s_76713914.py](history/20260609_v11_6m40.073s_76713914.py) |
| 2026-06-09 | Version note 6m40.073s | Reduce tile re-verification reads for Wood leaderboard | [20260609_v12_6m40.073s_e87552f6.py](history/20260609_v12_6m40.073s_e87552f6.py) |
| 2026-10-27 | 4:43.895 (2026-10-26, official full 26 runs, request 113). | Exclusive support batches cut multi-drone Wood to 4m43s | [20261027_v13_4m43.895s_2cd0d665.py](history/20261027_v13_4m43.895s_2cd0d665.py) |
| 2026-11-03 | Live 4:37.434 (26 runs, request 261), random sim 4:37.531 (30 runs) | Dynamic requests on odd tiles; cross-zone requests follow upstream policy | [20261103_v14_4m37.434s_d8541c9f.py](history/20261103_v14_4m37.434s_d8541c9f.py) |
| 2026-12-05 | Random sim 4:07.717 (30 runs) | Tree tiles double as Grass/Bush supports; accept cross-zone odd Grass; pre-stored tour coordinates | [20261205_v15_sim_4m07.717s_9a7a6a1.py](history/20261205_v15_sim_4m07.717s_9a7a6a1.py) |
| 2026-12-07 | Random sim 3:41.030 (33 runs) | 12-core compact zone, permanent-Grass cross-zone contract, on-demand detours | [20261207_v16_sim_3m41.030s_cccd20b.py](history/20261207_v16_sim_3m41.030s_cccd20b.py) |
| 2026-12-07 | Live 3:33.200 (34 runs, request 590), random sim 3:33.100 (34 runs) | 11 cores + 5 permanent Grass tiles, 22-step tour, dynamic water tiers, proactive Hay harvesting | [20261207_v17_3m33.200s_2f9e914.py](history/20261207_v17_3m33.200s_2f9e914.py) |
| 2026-12-22 | Rust random sim 3:24.152 (40 runs), live 3:24.220 (#3) | `CYC14` tour, 6 odd-parity permanent Grass tiles, multi-slot support, binary fast spawn & dry-only safe fertilizing (`j2_c14_dryf82`) | [20261222_v18_3m24.152s_c51c2f6.py](history/20261222_v18_3m24.152s_c51c2f6.py) |
| 2026-12-24 | Rust random **3:23.629** (40/40 runs, `−0.523 s`); Holdout 20 `−0.695 s` (`18/20`); C# 4-seed `−0.516 s` (`4/4`) | 4 permanent grass (`(-2,±1)` unlocked as zero-detour supports), 4-grass-optimal 22-step `core_route`, `fast_laps=62` (`G4_SL0_FL62`) | [Current Script](../../scripts/lb_wood.py) |

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Optimize density, duration of adjacency and support ownership jointly. Compare isolated trees, staggered dense planting and shared supports by net wood per drone-second. Bound the slowest zone and travel before excluding higher density. The current 352 cores are a design choice.
