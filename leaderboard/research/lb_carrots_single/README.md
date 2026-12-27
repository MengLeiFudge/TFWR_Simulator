# Carrots (Single-Drone) (`lb_carrots_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_carrots_single` · `Core:c40433ef7f29` · **carrot ≥ 100,000,000** · Single drone · Full unlocks · Starting stock power=1000000000, hay=1000000000, wood=1000000000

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

**Premise review · open.** Do not assume a rewrite per request. At least 1221 full-yield plants, or 3617 fixed plants for mean output under uniform unfiltered fixed supports. One miss loses 81,408. One extra plant and harvest costs 400 ticks, equal to a round trip one cell away before rewriting. Compare opportunistic support with dropping the request.

Evidence · World 1287,1384–1413,1456–1502 · Farm 591–613. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Diagonal reservation.** Index x+8y. Cycle 0,1,57,58,50,51,43,44,36,37,29,30,22,23,15,8,9,10,11,19,18,17,25,24,32,39,47,46,54,53,61,60,4,5,6,7. Grow the main crop where (x+y) mod 4=0. Other visited cells can change. Allow grass, bush or tree. Keep matching static requests. Reserve a mutable cell only if free or compatible, otherwise cut and retry. Fulfill and clear at the support visit. Every requester must finish before the next visit, so wait rather than skip.

Charge two actions per trial and 0/1/2 for no change, a grass transition or replacing one non-grass species with another. Fixed grass costs 8.795 actions per harvest. 2000 offline cycles gives 6.702 versus 7.036 with checkerboard reservations. Core work ≈269.41 seconds before setup, water, VM and maturity tails. Extra overhead must stay below about 419 ticks per harvest versus fixed grass. Till main cells first and pay for retries.

**Internal comparison (227.491 s simulated reference).** Available actions per credit average 5.659 versus 6.702 for reservations alone. Cluster identical requests to share one rewrite across harvests and price the overlap window.

**Dynamic full-field reservations.** Follow a serpentine cycle without fixed supports. Honor reservations, otherwise plant a carrot. Reroll conflicts immediately, merge identical requests and overwrite grass directly. Visit the support before returning to the source. Under independent occupancy let a be attempts per stop, p productive fraction and q=1−p. Conflicts outnumber merges two to one in expectation, giving a=5p−2 and p≈(1−a/24)²⁴. With independent successive support states, (1+2a+5q/3−5q²/9)/p≈5.565 actions per harvest versus about 5.741 retaining conflicts. Only about 9 ticks per stop remain at 5.65. Tilling 64 cells alone adds about 2.11 s. Correlated reservations and adaptive bypasses may change the result.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L842,1287,1384,1456,1478](../../../local_simulator/headless/Native/World.cs#L842) · [Farm.cs L558,591](../../../local_simulator/headless/Native/Farm.cs#L558) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig disabled · [Shared rules](../README.md#resource-board-premises)

At entity restart, reject offsets wrapping to self or exceeding Manhattan radius three before wrapping. Count accepted offsets per destination and choose among three other species. Check support species at harvest and charge seed, occupancy and rewrites.

Each planting spends 512 hay and 512 wood. Timestamp request revelation, last support rewrite and harvest. Compare en-route and return writes with foregoing the boost. Include the case where saving one final detour requires another plant.

Source lines · World 1456–1522 · Farm 591–613,2011

**Conditional check.** 1,221 full harvests leave 24,320 spare. A mismatch loses 81,408 and half yield loses 40,960. Either forces another harvest. Preserve the loss type and remaining demand.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Each carrot costs 512 hay and wood each and pays at most 512×160. Waive materials and tilling. Dinosaur tails may also alter soil (World 518–525). Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 2442 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. One worker, waive the final cooldown. Between credited plantings, departure while preserving the crop needs a standard move or swap. Discounted dinosaur moves overwrite the departing cell (World 3978–4024). Staying requires fertilizer or natural maturation beyond two action times. Charge one extra action per disjoint gap. At 164610 ns per operation, 732200 ticks give L=120.527 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-23, rewritten to a **native 8×8 zero-bridge 16-station dynamic-corridor domino FSM (`8x8_D16_w0_fh30`)**: Rust adaptive random **32/32 runs** dropped to **3:47.491** (`227.491s ± 0.651s`, SD `1.805s`, 0 warnings), 100-seed stress passed **100/100** (`227.319s`, range `222.113–231.527s`, 0 warnings); paired validation won **19/20** on Rust dev20 (**−3.769s**), **19/20** on holdout20 (**−4.348s**), and **4/4** on native C# 4-seed (**−4.145s**, mean `226.996s`); exact native AST is **`83,525 / 100,000`**, with `generate.py --check` and `micro_audit` clean. Latest live record is **3:51.257 (Steam #7)** on the old 5×5 script. [Current Script](../../scripts/lb_carrots_single.py) · [Generator](carrots_single_gen.py) · [Recipe](lb_carrots_single.codegen.json) · [Public Snapshot](../../status_snapshot.md) · [Progress Summary](../../leaderboard_progress.md)

- **Native 8×8 Zero-Bridge Dynamic-Skip Corridors**: Covers all 64 tiles with 16 O-steps + 16 2-cell D-corridors and zero `set_world_size`; idle or already-matched corridor support tiles are skipped at 0 moves (preserving support and slashing rerolls), paired with a 17-state per-cell FSM, zero mid-run wet laps, a 30-lap fast-harvest window, and dynamic corridor skipping in `sweep_tail()`.

*(Historical 5×5 baseline: `3:51.061` sim / `3:51.257` live.)*

The current script's official full live-game run scored **3:51.257 (#5 / 354, 2026-12-08, 32/32 runs, request 593, wall time 15.21s, 0 errors)**, with a local native random mean of **3:51.036** (**1.855 s** faster than `04f5d37` at **3:52.892**). The live run updated the account's best record (previously **4:10.642 #24**, a net speedup of **19.385 s**). [Current Script](../../scripts/lb_carrots_single.py) · [Public Snapshot](../../status_snapshot.md) · [Progress Summary](../../leaderboard_progress.md)

Shrinks the native 8×8 Grass field to 5×5 and patrols a 25-step torus route repeating `North, North, East, North, East` five times. Companion requests dispatch to fixed-tile functions, merging same-type requests and rerolling conflicting types. Between any two visits to a production tile, its companion tile is visited exactly once.

Ground type and entity are tracked per tile. Grass tiles are tilled only when first planting a Carrot, and Grass can be planted directly over. When a Bush or Tree on Soil must be replaced by Grass, a single `till()` clears the woody crop and restores Grassland. Woody crops on Grass automatically regrow Grass upon harvest, whereas empty Soil plants Grass directly while preserving Soil.

Before planting Carrots, if water level is below `0.52`, the drone batch-waters by the deficit, scaling down usage during the opening according to stock. Near the target, remaining sowing quota is calculated from inventory and standing plants, fulfilling existing support reservations and harvesting all remaining production crops.

| Verification Item | Result |
| --- | --- |
| Fixed seeds 1–30 | `232.464s → 231.725s`, 15/30 faster, average saving `0.739s`, 95% paired t-interval `[-0.109, 1.586]s`. Cost breakdown taken from native hotspots on this batch. |
| Independent seeds 31–150 | `232.745s → 231.119s`, 91/120 faster, average saving `1.626s`, 95% paired t-interval `[1.177, 2.075]s`. Combined 150 pairs averaged `1.449s` saved, 95% paired t-interval `[1.051, 1.846]s`. |
| Fixed-seed native breakdown | Average per run: supports `304,020 → 253,367t`, tilling `5,000 → 46,000t`, VM `23,393 → 25,988t`, saving `7,058t` across the three items. Seed 1 rose from `230.209s` to `234.026s` with `16,000t` more rerolls on that run. |
| Full game-random sampling | `game_leaderboard_random`, 32/32 runs, cumulative `7,393.163s`, 0 failures, 0 warnings, 0 dropped output. All 5 available simulation slots used; wall time to reach threshold with per-run event audit was `2.091s`. |
| Random time & harvests | Mean `231.036s`, adaptive 95% interval `[229.866, 232.206]s`, SD `1.720s`. All `39,072` production harvests yielded `81,920`, with `0` low-multiplier and `0` immature harvests. Final stock `100,024,320` on every run with zero Carrots left in the field. |
| Codegen & parser | Repo-wide codegen recipe check and native `--syntax-only` passed; AST has 13,456 nodes. |

Fixed pairings, native hotspots, per-event audits, and official random reports are stored in `.codex/tmp/carrots-single-v2/`.

## Eliminated and Unused Approaches

**2026-12-28** · After matching the C# seed 1 script hash, sum shortest distances from the origin through 4338 successful 200-tick non-movement actions on a 8×8 torus. Holding locations and order fixed requires at least 2402 steps against 2418 observed, leaving at most 16 steps (0.526752 s) at unchanged other costs. All eight two-step detours occurred by 8.190 s. Merging adjacent corridors requires checking whether an unharvested carrot still needs the grass about to be replaced. At 1221 full yields the margin is 24320, less than the 81408 lost on a single missing companion. This applies only to that trace. See ./.codex/tmp/all25_deep/lb_carrots_single/base/bar.jsonl.

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Till empty Soil back to Grassland | Fixed seeds 1–30 mean `235.141s`, tilling `112,513t`/run | Empty Soil after harvesting a Carrot can plant Grass directly; tilling back to Grassland forces an extra till on the next Carrot planting. | `.codex/tmp/carrots-single-v2/pairs-summary.json` |
| Periodic lap-based watering | Fixed 24-lap watering `232.586s` vs same version at `0.52` threshold `232.464s` (30 paired seeds each) | Fixed watering saved water queries, but ripeness waits pushed combined watering + waiting to `21.92t`/plant | `.codex/tmp/carrots-single-v1/` |
| 6×6 full-grid tour | Fastest 30-seed mean `233.203s` | Empirically slower than 5×5; retained 5×5 | `.codex/tmp/carrots-single-v1/` |
| Detour around matched supports | Tried skipping 2 tiles on column routes; 30 seeds slowed by `0.088–0.265s` | Checking two reservations cost more than the occasional saved step | `.codex/tmp/carrots-single-v1/` |
| 4×4, 7×7, 8×8, core bands, and nearest-neighbor organization | Not adopted at Astra L1 | Full-grid 5×5 full-run budget was `232.69s` | Astra L1 direction screening |
| Short strings replacing coordinate-tuple keys | 3-seed sim 248.720717 s; official 29 runs 251.338345 s vs parent 250.641483 s | Lower interpreter cost did not translate into an official full-run gain | [20261029_rejected_string_keys.py](history/20261029_rejected_string_keys.py) |
| 4-anchor watering guard | 468.593641 s; 8-anchor same seed 415.468726 s | Less watering introduced extra laps and unripe visits, far weaker than later layouts | [20261024_rejected_water_gate.py](history/20261024_rejected_water_gate.py) |
| Fixed-Bush 8-anchor layout | 3-seed 410.701895 s; official 403.330 s | Fixed entity type caps acceptance at 1/3; plant/harvest rerolls already dominated the budget | [Legacy Archive](history/) (multiple directions; see version table) |
| 32-production-tile frozen support batches | 3-seed 316.270131 s; official 317.897696 s | Preserved supports correctly, but FIFO, freezing, and full tours remained slower than current dynamic requests | [Legacy Archive](history/) (multiple directions; see version table) |
| Legacy 4-anchor without support protection | 3-seed 521.692602 s, maturity mismatch ~8.68%–10.23% | Matching at acceptance does not guarantee matching at mature harvest; protected version (480.091046 s) fixed it and was later superseded by faster structures | [20261024_rejected_variant.py](history/20261024_rejected_variant.py) |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Import TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-24 | Unrecorded | Chore: organize leaderboard strategy scripts and iteration rules | [20260424_v02_8deede45.py](history/20260424_v02_8deede45.py) |
| 2026-04-26 | Unrecorded | Improve live leaderboard candidate validation workflow | [20260426_v03_419d1416.py](history/20260426_v03_419d1416.py) |
| 2026-04-26 | Unrecorded | Optimize Carrots leaderboard polyculture route | [20260426_v04_5451789b.py](history/20260426_v04_5451789b.py) |
| 2026-05-01 | Unrecorded | Test leaderboard candidate directions | [20260501_v05_0235ef56.py](history/20260501_v05_0235ef56.py) |
| 2026-05-31 | Version note 9m46.899s | Refactor: consolidate leaderboard script sources of truth | [20260531_v06_9m46.899s_0224fb21.py](history/20260531_v06_9m46.899s_0224fb21.py) |
| 2026-05-31 | Version note 8m32.070s | Refresh single-drone Carrots adjacent-anchor strategy | [20260531_v07_8m32.070s_7eadf136.py](history/20260531_v07_8m32.070s_7eadf136.py) |
| 2026-06-09 | Version note 8m31.992s | Refresh single-drone Carrots companion memory | [20260609_v08_8m31.992s_bc199704.py](history/20260609_v08_8m31.992s_bc199704.py) |
| 2026-06-09 | Version note 8m31.992s | Remove single-drone Carrots statistics counters | [20260609_v09_8m31.992s_584172a5.py](history/20260609_v09_8m31.992s_584172a5.py) |
| 2026-06-09 | Version note 8m31.992s | Cache single-drone Carrots planting cost | [20260609_v10_8m31.992s_e8747744.py](history/20260609_v10_8m31.992s_e8747744.py) |
| 2026-06-09 | Version note 8m31.992s | Cache water-stock reads for resource leaderboards | [20260609_v11_8m31.992s_55e362fc.py](history/20260609_v11_8m31.992s_55e362fc.py) |
| 2026-10-27 | 6:43.330 (2026-10-26, official full 18 runs, request 82). | Migrate seven live-ranked strategies and record full statistics | [20261027_v12_6m43.330s_9d2d3c31.py](history/20261027_v12_6m43.330s_9d2d3c31.py) |
| 2026-10-27 | 5:17.898 (2026-10-26, official full 23 runs, request 106). | Frozen support batches cut single-drone Carrots to 5m17s | [20261027_v13_5m17.898s_43f74d91.py](history/20261027_v13_5m17.898s_43f74d91.py) |
| 2026-11-03 | Live 4:11.449 (request 252, 29 runs), random sim 4:10.753 (30 runs) | 8×8 tour with coordinate-dict dynamic requests | [20261103_v14_4m11.449s_d8541c9f.py](history/20261103_v14_4m11.449s_d8541c9f.py) |
| 2026-12-07 | Random sim 3:52.892 (31 runs) | 5×5 torus, direct-over-Grass planting, per-tile dispatch, and inventory endgame | [20261207_v15_sim_3m52.892s_04f5d37.py](history/20261207_v15_sim_3m52.892s_04f5d37.py) |
| 2026-12-07 | Live 3:51.257 (#5, 32 runs, request 593); random sim 3:51.036 (32 runs) | On-demand tilling, direct Grass planting on empty Soil, ground-aware Grass restoration for woody supports | [Current Script](../../scripts/lb_carrots_single.py) |

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Track the interval from observing each request to harvest. Compare corridors, dynamic visits and early release. Overlapping species conflicts need a timed rewrite or a reroll. Verify final net stock without fixing the station count at 16.
