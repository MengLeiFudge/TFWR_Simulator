# Pumpkins — Single-Drone (`lb_pumpkins_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_pumpkins_single` · `Core:c40433ef7f29` · **pumpkin ≥ 10,000,000** · Single drone · Full unlocks · Starting stock carrot=1000000000, power=1000000000

**Only L0.3 is open.** L=108.905 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥108.905 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** Allow mixed sizes. In units of 512 use D(0)=0 and D(r)=minₛ[s²+1+D(max(0,r−s²min(s,6)))] for s=1…8, ignoring deaths and travel. For r=19532 the minimum is 3309 actions (49 of size 8, one 7 and two 6), versus 3324 capped at 7. With independent retries to success, replace the plant charge by 1.25s² for 4123.25 expected actions. Compare overwrite routes, partial harvests and batch transitions. Restart and scheduling remain open.

Evidence · World 1921–1958,2067–2088 · Farm 593. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Interleaved inspection.** Use rows 0,2,4,6,1,3,5,7,2,6, planting on the first eight passes and inspecting adjacent rows. World 1921–1989 assigns numbers before maturity. A 22-action lag is 0.724 seconds, below 0.76 even at full water. Track planting time and hydration. Under independent 80% success the last success round has mean Σₖ≥₀[1−(1−0.2ᵏ)⁶⁴]=3.4514. Route only through failed cells. With 51 fields the 27008 spare covers only 17 infected cells losing 1536 each.

**Internal comparison (361.635 s simulated reference).** For v16, 361.635 / 52 / 0.032922 gives 211.24 standard actions per field. Allowing 128 for planting and travel leaves 83.24 for repairs, harvest, control and waits. The 51-field alternative allows 215.38.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L1921,1954,2172](../../../local_simulator/headless/Native/World.cs#L1921) · [Farm.cs L591](../../../local_simulator/headless/Native/Farm.cs#L591) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig disabled · [Shared rules](../README.md#resource-board-premises)

A planting spends 512 carrots. Death is drawn at maturation and dead plants can be overwritten. Retain merged rectangles and infection bits, not just live count. Remove only the harvested square.

Under independent trials a clean first pass has probability 0.8⁶⁴≈6.28×10⁻⁷. Compare clustered and scattered holes with equal counts, tracking observed deaths, unchecked cells and position. Indistinguishable hidden layouts must share a decision until observed.

Source lines · World 1921–1964,2172 · Farm 591–613

**Conditional check.** Under independent death probability 0.2 the chance of an unfilled cell after k attempts each is 1−(1−0.2ᵏ)⁶⁴. At k=4 this is about 9.74%. The full-square retry tail differs from mean attempts per cell.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Each seed costs 512 carrots. Death is drawn at maturity and pays nothing. Only the actual removed square pays (World 1921–1964, 2067–2088, 2110–2158). Infection only reduces yield. Digging is disabled so petrified pumpkins are excluded. Use D(r) above without deaths or expected retry charges. Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 3309 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. One worker, waive the final cooldown. At 164610 ns per operation, 661600 ticks give L=108.905 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-23, **v16 (targeted watering-schedule redesign: `detour_warm_start=45`, `warm_cells 21→10`, `early_period 3→4`, `warm_water 0.55→0.60`, `ETA 0.82→0.80`)** cut seed-1 `get_water()` calls by **−31%** (`2,488 → 1,720`), lowering Rust `game_leaderboard_random` **120/120 runs** to **`6:01.635` (`361.635s`, `−1.582s` vs v15, 0 warnings)** and winning **−1.896s** across **180 paired Rust seeds** (3 independent 60-seed blocks: dev60 `−1.791s`, holdout60 `−1.930s`, test60 `−1.967s`, `t = −5.32`, 116/180 faster, max infected 145, 0 warnings); native C# 24-seed cross-check saved **−0.566s** (24/24 ok, 0 warnings). Exact native AST is **`59,035 / 100,000`**, `generate.py --check` and `micro_audit` clean. Latest live record is v15's **6:02.695 (Steam #3)**. [lb_pumpkins_single.py](../../scripts/lb_pumpkins_single.py) · [recipe](lb_pumpkins_single.codegen.json) · [Progress summary](../../leaderboard_progress.md)

*(Historical v14/v15 notes below.)*

On 2026-12-10, request `612` completed 20 full live-game runs averaging **6:06.168** (range `5:56.463–6:22.419`, wall time 14.4 s, 0 warnings, 0 errors)—**39.059 s** faster than the previous live-game record of **6:45.227** (#17) from 2026-11-25 request `577`. At the 2026-12-10 UTC refresh, this score climbed to Steam **#3** (out of 569 players), just 1.012 s behind #2 (6:05.156) and 2.157 s behind #1 (6:04.011).

See [Progress summary](../../leaderboard_progress.md) for #1, #3, #10, and gaps, and [Public snapshot](../../status_snapshot.md) for sources and fetch timestamps.

Each wave treats the previous harvest spot as its relative origin and spirals outward on the 8×8 torus. When a dead pumpkin lies on a mergeable side branch, after replanting the drone advances along the old inner ring, confirms the old plant underfoot, inspects already-sown neighbors, and rejoins the next main-path tile. Cold waves reuse a replanting template and deadline array, guarding water inventory during both initial sowing and replanting. Warm waves are split by wave index into three branchless sowing routines: warm waves 1–5 leverage full-water carryover from wave 1 to skip all `get_water()` calls (`sow_warm_dry`, where water stays ≥ 0.70 in practice); subsequent non-multiple-of-3 warm waves skip water checks on the first 43 early-sown tiles and check only the last 21 (`sow_warm_late`, threshold 0.55); every 3rd warm wave runs a full-check routine (`sow_warm`) at 0.40 on the first 43 tiles and 0.55 on the last 21, paired with a lowered 0.82 s revisit scheduling ETA to match the faster sowing cadence. Warm waves water in batches of 4 units, incurring 0 low-water warnings across both the 400 fixed paired runs and 200 default random acceptance runs. Settlement occurs only when the seam reads the same non-null merge ID and `can_harvest()` is true. Once the queue empties, neighbors are checked in place; if the initial seam is not yet merged, patrolling continues along the closed loop.

Warm waves publish pending tiles at the last witness point capable of updating their deadlines. Local sowing variables encode `0` for retired and `-1` for statically due, while the tail still uses `1e9` for untracked. Each step prefers the direction covering the most due tiles. The sparse-mask-weighted decision tree selects maximum coverage on all 16,320 non-empty masks across the 64 stations and falls back on all 64 empty masks; tree leaves execute the move directly and return the next tile. Fallback sorts by `64 × wrap_distance + sow_order` with 0.10 s lookahead, adding +1000 to non-due tiles in small queues and reading ETAs in chunks at the last 12 positions. When the target is underfoot, the drone steps once along the closed loop. Seam directions are queried directly by relative position, while near-boundary directions are queried only during empty-queue recovery.

Neighbor-first forced ripening activates once cumulative tail replants across the first 12 waves reach 93. Fertilizing splits into 1 or 2 units at the 0.50 water threshold. The cumulative live-infected quota ramps from 6 tiles in wave 1 to 145 tiles, releasing part of the budget early along the 0.55 power of normalized wave count while staying within the 52-wave yield margin.

The official generated script is 7,306 lines with 65,791 CPython AST nodes, passing both `generate.py --check` and native `--syntax-only`. SHA256 is `e2c22c4d2a3e0f5bf9efa67cb71a73af60bf4230fc23b4d982d1beefc6bfbe41` (only line 2's live-time comment updated; executable body is byte-identical to L3-accepted artifact `e15dd472c9d09f57816a8630ccb87ff05e2de7e424d7e473b4221cff0d654ce7`).

## Eliminated and Unused Approaches

**2026-12-28** · Defer revisits after early replants until a seam check fails, either on the first 45 cells or only on nine cells at least three steps from the tail. Keep infection limits, cold sowing, ripening and fallback logic. Rust seeds 1–2 rose from 355.789 to 365.807 and 357.274 s in 1.06 and 1.13 wall seconds. The second version beat the 358 s forecast but lost both pairs, so neither advanced. See `.codex/tests/wave4/pumpDefer/verify.log`.

**2026-12-28 · Higher infection caps failed screening.** Adding a 6×6 finish after 52 fields allows 110,592 more pumpkins and raises the cap from 145 to 217. The first variant spent the original quota first and filled any shortfall with a fixed 6×6. The second spent extra quota on late dead plants first and chose the smallest square covering the deficit. Both passed native syntax. On Rust seeds 1 and 2 the baseline averaged 355.789 s. The variants took 361.201 s (+5.412 s, 1.15 s wall) and 359.797 s (+4.009 s before rounding, 1.19 s wall). Even with a 3×3 finish or none, the second variant lost with final inventories of 10,004,736 and 10,000,896. Both stopped at two seeds. Other partitions remain open. See `.codex/tests/limitPumpkin/`.

### Per-Wave Water-Check Throttling and v14 Ablations (2026-12-10)

Hot-spot accounting (`r5-z-s-hot.json`) showed `place_early` (6,579t, ~1.08 s) and `place_warm` (5,583t, ~0.92 s) as the top two non-movement hot spots after moves. Because single-drone pumpkins have a single-run SD of ~4.5–5.0 s (making small samples noisy), this round standardized on 200-run fixed pairing (seeds 1–200) for initial screening and an independent 200-run out-of-sample check (seeds 201–400), with 0 warnings.

| Direction | Fixed Paired Performance (vs. `cacbd2a`) | Conclusion |
| --- | ---: | --- |
| Per-wave water-check throttling + `early_water=0.40` + `eta=0.82` (`d3_eta82`, official v14) | seeds 1–200: 365.787→364.863 (**−0.924s**, 108/200); seeds 201–400: 366.369→365.727 (**−0.642s**, 113/200); combined 400 runs **−0.783s** (p < 0.01) | **Adopted**; zero water checks in warm waves 1–5, skip first 43 tiles on remaining non-multiple-of-3 warm waves |
| Periodic water-check skipping on last 21 late-sown tiles too (`d4b_*`) | seeds 1–200 only 0.09–0.22 s faster | Eliminated; water drop on late-sown tiles stretched tail maturity, far weaker than `d3_eta82` |
| Skip `get_entity_type(d) != PUMPKIN` on retired neighbors (`s2_skip_ret`) | +2.17 s slower | Eliminated; `ETA` is a speculative early retirement, so ~2% missed late deaths triggered full-field `empty_next()` |
| Double consecutive tail fertilize (`p1_fert2_all` / `p2_fert2_smart`) | +1.40 / +1.66 s slower | Eliminated; at high water 1 fertilizer already cuts 2.0 s (> max grow time), wasting quota on the 2nd unit |
| Drop `key != None` seam guard (`q3_seam_fast`) / drop `min()` in `ring_family` (`q4_nomin`) | 24-run fixed pairing +3.28 / +1.69 s slower | Eliminated; null-ID misreads and degraded scheduling order |

Raw reports and verification receipts are stored in `.codex/tmp/pumpkins-single-v5/` (`verify_gen_1_200.json`, `accept_v14_random200.json`, `d3_eta82200.json`, `d3_eta82_hold200.json`).

| Attempted Approach | Live / Sim Performance | Reason & Scope | Reference Code |
| --- | --- | --- | --- |
| Change 6×6 to 8×8 only | 3-seed 473.751531 s vs. 463.789004 s (+2.15% slower) | Fewer waves, but `move` and `use_item` increased; per-area multiplier caps at 6 | [20261024_rejected_variant.py](history/20261024_rejected_variant.py) |
| Earliest-mature skip-visit on original pending order | 54 eligible superset entries on same trace, gifted gain envelope 23.921290 s | Below the contemporaneous 25.601365 s gap, and most visits still needed fertilizing; frozen-path screen | [Archive index](history/) (original log did not list standalone source) |
| Tail nearest-neighbor / reordering | Historically regressed to 93 waves across multiple runs | Shortening travel altered wait cadence and replant timing without net gain | [Legacy collection](history/) (see version table for directions) |
| Overly early fertilizing, narrow pending thresholds, consecutive fertilizing | Historical early fertilizing 595.157 s; multiple thresholds failed to beat old 483.280 s baseline | Fertilizer spent on non-tail tiles, increasing infection and replants; specific old policies closed | [Legacy collection](history/) (see version table for directions) |
| Subsequent-wave water threshold 0.75 / 1.0 | Same scenario seeds 1–6: current 0.60 at 402.821 s, 0.75 at 403.095 s, 1.0 at 494.019 s (all 6/6 complete, 0 warnings) | 0.75 paired diff +0.274 s slower (SE 2.287 s); 1.0 slower on all 6 runs (+91.198 s mean). Kept 0.60 | Replaced only the eight subsequent-wave `< 0.6` checks in current build, preserving wave-1 inventory guard and water level |

### Tail-Phase Costing, Joint Revisiting, and Early Fertilization

On seed 1, `cacbd2a` used 91,175 interpreter ticks and 5,614 steps. At 6,075t/s and 200t/step, saving 1–1.8 s requires saving 6,075–10,935t. Reading and invoking the scan function inside `finish()` costs only 2,824t over the entire run, so eliminating it completely would save at most 0.465 s. Any tail planner costing 100t extra per wave must save at least 26 steps across 52 waves just to break even. One fertilizer costs the same action ticks as one step, so early fertilizing entered screening only when projected to avoid at least 3–4 revisit steps, accounting for infection quota consumption.

| Direction | Fixed Seeds 1–12 Mean (game s) | Reconciliation Conclusion |
| --- | ---: | --- |
| Official script | 363.490 | Baseline |
| Merge harvest loop / inline small-queue selector | 366.457 / 366.457 | Both 95,729 interpreter ticks on seed 1 |
| Direct pending-dict deadline read / + inline | 368.172 / 368.321 | Seed 1 at 95,278 / 91,966t; missed <80,000t target |
| Local scan table / split lookup / unroll 2-step tree at 8, 16, 32 stations | 363.490 | Identical per seed to baseline; unrolling 32 stations added 9,952 native static nodes while seed 1 stayed 91,175t |
| Seam condition & API orderings | 364.053–367.959 | Explicit `None` compare, swapping ID checks, and checking harvestable first were all slower |
| Combine seam direction & scan function into one table lookup | 362.935 | Initial screen 0.555 s faster; seed 1 saved 7 steps, paid +2,917t interpreter, static nodes rose to 59,025 |
| Combined lookup + revisit, seam, or inlining | 362.935–366.795 | Unrolling 24 spots matched combined lookup per seed; all other combos slower |
| 2-, 3-, 4-tile joint visits including physical seam | 368.182 / 368.667 / 370.418 | 2-tile added 111 steps and 8,844t on seed 1; 4-tile without seam term was 367.670 |
| Closed-form 2-tile ordering scoring seam distance only when both due | 365.052–365.660 | Shared middle leg cancels out of both orders; slower on all 3 expanded & holdout sets |
| Service underfoot tile first, then pick direction with refreshed time | 364.263 | Refreshing time altered due status; slower on both 24-run windows |
| Arrival-time wait penalty | 363.927–364.978 | Weighted by `max(0, ETA − now − est_walk_time)`; top 2 holdout results below |
| Single fertilizer on distant replant | Mid-sow 398.416 / 398.952; tail 370.900 / 372.493 | Sow distance threshold 4 added 720 steps & 53,556 interpreter ticks on seed 1; tail threshold 5 holdout mean 368.760 |

Bounded search over 8×8 sowing geometries used orthogonal-adjacency-preserving path reversals. The current last 14 tiles average 37/14 = 2.643 steps from the finish, the first 50 tiles have a total 13-step witness-gap deficit of 32, and 37 positions support forward merging. Across 14,400 path-modification proposals starting from the current production route, none simultaneously reduced tail distance while preserving witness gap and merge count. Earlier geometry `g5` shrank tail distance to 2.214 steps but raised witness-gap deficit to 170. Tail distance serves only as an offline search constraint; actual full-run step savings must be computed from realized visit paths. Another test attempted swapping only primary witnesses on the current spiral that satisfy 11-, 13-, or 15-step gaps and forward merging; none of the four rule sets produced a distinct station.

| Candidate | Seeds 1–12 Mean / Wall s | Seeds 1–24 Mean / Wall s | Seeds 37–60 Mean / Wall s |
| --- | ---: | ---: | ---: |
| Frozen `cacbd2a` | 363.490 / 1.56 | 364.809 / 3.44 | 365.571 / 3.54 |
| Combined seam lookup | 362.935 / 1.71 | 365.755 / 3.79 | 366.691 / 3.81 |
| Refresh time after service | 364.263 / 1.75 | 365.240 / 3.49 | 365.642 / 3.50 |
| Arrival-time pricing, light penalty | 363.927 / 1.74 | 365.307 / 4.45 | 364.562 / 4.04 |
| Arrival-time pricing, full-step-equivalent penalty | 364.615 / 1.98 | 365.621 / 3.57 | 364.473 / 3.56 |

The light-penalty candidate was 0.498 s slower than the official script on seeds 1–24 and 1.008 s faster on seeds 37–60, with 95% CIs on paired savings of [−3.046, 2.050] and [−1.086, 3.102] s respectively. Combined seam lookup was slower on both paired windows by 0.946 s and 1.120 s. Official selection requires beating baseline on both fixed windows.

| Default Game Random Retest | Mean (s) | SD / SE (s) | Adaptive 95% CI (s) | Complete Runs / Total Game s | Wall / First >7200 (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Retest `cacbd2a` | 368.885454 | 5.484240 / 1.226313 | [364.321849, 373.449060] | 20/20 / 7,377.709088 | 3.09 / 3.096 |
| Arrival-time pricing, light penalty | 365.515032 | 5.028124 / 1.124323 | [361.330975, 369.699089] | 20/20 / 7,310.300635 | 5.24 / 5.256 |
| Arrival-time pricing, full-step-equivalent penalty | 367.660550 | 6.213964 / 1.389484 | [362.489720, 372.831381] | 20/20 / 7,353.211005 | 3.19 / 3.195 |

All three random sessions used the native `pumpkins_single` scenario and `game_leaderboard_random`, with 0 failures, 0 warnings, and 0 truncations. Although the light-penalty random mean was 0.520 s lower than the official 366.035 s record, it failed same-seed expansion, so `cacbd2a` was retained. Across 70 valid sessions, 1,176 runs finished in 185.520 s reported wall time. Summary and per-seed data are in `.codex/tmp/pumpkins/r6-comparison.json` and `r6-*-r6-*.json`; hot spots and native node counts are in `r6-hot-summary.json` and `r6-native-ast.tsv`. Two initial probe wiring bugs (scalar table definition placement, unqueued key on early retirement) were fixed and rerun; only fixed results appear in the tables. Rebuild probes: `.codex/tests/pumpkins/r6*.py`.

### Interpreter Tick Reduction and Quota Ablations

On fixed seed 1, interpreter cost fell from `477a704`'s 104,167t to **91,175t**—saving 12,992t and undercutting the public reference's 91,781t. API ticks on that run rose from 2,085,213t to 2,095,925t due to different revisit trajectories, yielding net 360.394 → 360.019 s. At 6,075t/s, the interpreter savings alone are ~2.14 s, though single-seed totals also reflect API changes.

| Phase 1 Change | Fixed Seeds 1–12 Mean (s) | Seed 1 Interpreter Ticks | Adoption Conclusion |
| --- | ---: | ---: | --- |
| Frozen `477a704` | 365.959 | 104,167 | Same-scenario baseline |
| Initial combo: compile-time due elimination, seam & fallback | 369.583 | 104,811 | Further trim witness publishing |
| Finalize pending tiles at last witness + compact seam | 366.521 | 98,768 | Retained last-witness publishing |
| Sparse-weighted grouped decision tree | 366.597 | 92,975 | Retained grouped compares & direct leaf moves |
| Warm-sow local sentinels changed to `0` / `-1` | **364.134** | **91,175** | 12/12 complete, 0 warnings; met both phase thresholds |

Phase 2 first collected 28,451 two-step decisions and 1,248 harvests across seeds 13–36: 6,906 empty masks, with single-due-tile masks most common among non-empty ones; 434 harvests at queue size 0 and 576 at queue sizes 1–6. Because sampling probes perturb timing, hit counts were used only to generate and screen decision trees. All 48 initial screens ran fixed seeds 1–12 (576/576 runs met target, 0 warnings, 0 truncations, batch wall time 134.145 s).

| Ablation Item | Parameters & Means (game s, in matching order) | Outcome |
| --- | --- | --- |
| Mask frequency weighting | Two single/grouped compare weights: 370.926 / 370.133 | Kept sparse prior; both frequency-weighted trees showed no net gain |
| Inline warm sowing | 364.134 | Identical per seed over 24 runs; seed 1 still 91,175t |
| Seam queue gate | Queue ≤ 0 / 1 / 2 / 3 / 4 / 6: 375.713 / 377.177 / 374.245 / 367.920 / 369.841 / 367.667 | Probe saw 238 harvests with queue > 6; every gate slowed full-run mean, kept opportunistic check |
| Two-step lookahead | 0.025 / 0.033 / 0.038 / 0.05 s: 370.304 / 368.431 / 367.111 / 366.001 | 1 step ≈ 0.03292 s; early due classification did not shorten full runs |
| Early-sow water | 0.15 / 0.20 / 0.25 / 0.30: 366.263 / 366.263 / 366.909 / 364.517 | 0.30 expanded 365.164, holdout 367.662; kept 0.35 |
| Late-sow water | 0.45 / 0.50 / 0.60: 370.033 / 366.957 / 367.546 | Kept 0.55 |
| High-water tile count | 16 / 18 / 24 tiles: 367.407 / 367.871 / 366.581 | Kept 21 tiles |
| Separate replant water | 0.45 / 0.50 / 0.60: 367.770 / 367.092 / 365.072 | Saving 1 watering saves ~0.033 s/run, all 3 slowed full-run mean; kept 0.55 |
| 52-wave cumulative quota | Front-loaded 0.55 / back-loaded 1.55 / low start / wave-1 7 tiles: 363.490 / 373.731 / 371.104 / 363.878 | Adopted front-loaded 0.55 with wave-1 6 tiles |
| 51 waves | Wave-1 1 tile, cumulative 17 tiles: 389.762; normal start expanded 389.246 | Saving 1 wave (~7 s) slowed initial screen by 25.628 s (12/12 slower); kept 52 waves |
| Fertilize queue threshold | 8 / 10 / 12 / 18 / 24: 372.491 / 370.962 / 367.139 / 374.623 / 383.394 | Kept 14 tiles |
| Chaining threshold | 0 / 70 / 110: 366.642 / 364.134 / 364.134 | 70 and 110 matched 93 per seed on this trajectory batch |
| Revisit ETA | 0.82 / 0.83 / 0.85 s: 367.565 / 368.910 / 370.112 | Kept 0.84 s |
| Fallback lookahead | 0.05 / 0.15 / 0.20 s: 366.223 / 368.968 / 365.482 | Kept 0.10 s |
| Small-queue size | 4 / 8 / 10: 363.139 / 365.835 / 370.853 | 4 expanded 365.704, holdout 368.582; kept 6 tiles |

The 21 expanded screens totaled 504 complete runs in 90.280 s wall time. Follow-up tests checking an extra neighbor on detour and breaking ties by earliest sow at the last 8 stations did not speed up (368.637 and 368.506 s on seeds 1–24). Nine holdout screens totaled 216 complete runs in 37.708 s wall time. Fixed-sample intervals below are two-sided Student t 95% CIs; positive paired savings mean the new build is faster.

| Same-Condition Fixed Seeds | Frozen `477a704` Mean | Winning Combo Mean | Winner SD / SE | Paired Savings & 95% CI (s) | Faster Runs | Wall Time (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1–12 | 365.958908 | 363.490142 | 4.428323 / 1.278347 | 2.468766 [−0.145, 5.083] | 8/12 | 1.53 |
| 1–24 | 368.197083 | 364.808833 | 4.816260 / 0.983115 | 3.388250 [0.688, 6.089] | 17/24 | 3.25 |
| 37–60 | 368.242659 | 365.570531 | 2.917276 / 0.595486 | 2.672128 [0.697, 4.648] | 18/24 | 3.23 |

Front-loaded quota alone saved 0.155 s on average vs. Phase 1 on holdout (paired 95% CI [−1.218, 1.529] s); adoption rested on the full candidate beating the prior official build across both fixed windows and default random. The 21 expanded combos also tested 0.35 exponent, wave-1 7 tiles, and small-queue size 4, scoring holdout means of 365.945, 365.779, and 366.097 s; the fastest holdout exponent (0.55) was adopted.

Reproduction receipts live in `.codex/tmp/pumpkins/`. Phase 1 hot spots: `r5-z-s-hot.json`; screening entry: `r5-sentinel-summary.json`. Phase 2 per-item stats: `r5-comparison.json`; raw reports and wall times indexed in `r5-b-summary.json`, `r5-expand-summary.json`, and `r5-holdout-summary.json`. Final official file acceptance: `accept-r5-stageB.json`, with syntax and native static node checks under the same prefix.

### Independent Refactor and Reference Comparison

The fixed-sample gap from the old build to the reference was 7.065 s, roughly 215 moves at 200t each. The two spirals differed by a quarter turn, with the main opportunities in how detours rejoin the main path and how many due tiles one tail move covers—budgeted at 1.5 and 2.5 fewer steps per wave respectively as experimental targets. On seed 1, steps fell from 5,979 to 5,575 (matching the reference), while interpreter ticks were 104,167 vs. the reference's 91,781—a remaining 12,386t (~2.04 s) gap. Mechanism inspiration came from [kenny245/Pumpkins pinned version](https://github.com/kenny245/Pumpkins/tree/e57d196bc05ff706c52cd534d58336ce5dc669f1).

| Same-Condition Fixed Seeds 1–12 | Mean (game s) | SD / SE (s) | Complete Runs & Warnings | Wall Time (s) |
| --- | ---: | ---: | --- | ---: |
| Frozen `6989d65` | 372.345104 | 4.860548 / 1.403119 | 12/12, 0 warnings | 1.38 |
| Public reference | 365.280125 | 4.533622 / 1.308744 | 12/12, low-water warnings in 12 runs | 1.34 |
| Refactored official | **365.958908** | **3.236906 / 0.934414** | 12/12, 0 warnings | 1.68 |

Against the old build, pairing won 11/12 (mean savings 6.386196 s, paired SE 1.679110 s). Against the reference, pairing won 4/12 (mean 0.678783 s slower, paired SE 1.822127 s). With the reference's default random baseline at 367.353 s, the new build remained ~1.311 s slower under default random—meeting the replacement bar for the old official build while not yet matching the reference on fixed seeds.

| Refactor Ablation | Paired Mean (s) | Conclusion |
| --- | ---: | --- |
| Max-coverage tree only / warm forward detour only | 370.919 / 372.740 | Neither alone nor their naive combination matched reference |
| Full combo, unrolled cold wave / reused cold-wave template | 366.885 / 368.101 | Cold-wave template saved 5,705 static nodes; trajectories varied with implementation |
| Cold template, south-facing spiral, full combo, wave-1 7 tiles | 366.184 | Kept this geometry and branching |
| Same architecture, wave-1 5 / 6 / 9 tiles | 368.674 / 365.959 / 366.635 | Adopted 6-tile start, cumulative cap 145 |
| Disable neighbor-first ripening / disable compile-time due constants | 368.791 / 369.979 | Retained both |
| Large-queue specialization at 8 / 16 / 24 spots | 370.353 / 370.784 / 370.429 | Retained 12 spots |
| Merge inspecting only 1 old neighbor / drop en-route old-neighbor confirmation | 368.981 / 370.273 | Retained multi-neighbor inspection |
| Restore water inventory guard on warm waves in south-facing combo | 370.443 | Kept inventory guard on cold waves and cold-wave tail |

Raw reports are in `.codex/tmp/pumpkins/`: fixed comparisons `r4-screen-*` and `r4-release-lb_pumpkins_single.json`, refactor batches `r4-*-summary.json`, random acceptance `accept-r4-rebuild.json`. At the time, 51 waves was estimated to tolerate only 17 infected tiles, saving ~7 s for one fewer wave—offset by ~0.14 s/wave of extra tail time. Skipping one watering per wave saves ~1.71 s over a full run and must be verified together with tail maturity. Water decays by ×0.99 with probability 0.1 every 0.1 s, leaving an expected ~0.932 fraction after 7 s.

### Per-Wave Movement Reconciliation and Round 3 Ablations

An uninstrumented trace on seed 1 recorded 52 waves. Reconstructing the moment each wave first filled all 64 tiles in torus coordinates, the official build took 4,224 steps before fill and 1,755 steps after fill, vs. 4,140 and 1,435 for the public reference. Of the 404 extra steps, 320 (79.2%) occurred after fill, with the largest single-wave delta being +72 steps on wave 2 (0-indexed). Reference `pos=37` maps to relative `(5,4)` while the official transposed spiral landed on `(4,5)`; restoring the untransposed spiral inside the same generator skeleton gave a paired mean of 378.582 s.

Additional probes marking end-of-sow, queue publish, and recovery separated internal phases. Because markers alter runtime timing, the deltas below isolate only the sources of extra movement.

| 52-Wave Total | Official Probe | Reference Probe | Delta |
| --- | ---: | ---: | ---: |
| Moves before sow return | 4,314 | 4,186 | +128 |
| Tail-queue revisit moves | 1,638 | 1,444 | +194 |
| Empty-queue recovery moves | 110 | 16 | +94 |
| Pending tile-entries at sow return | 1,463 | 1,478 | −15 |
| Short seam-wait triggers | 3 | 0 | +3 |
| Tail fertilizer units | 186 | 177 | +9 |

In the same uninstrumented comparison, the official build was 19.863 s slower than the reference: movement accounted for 13.300 s, alongside 18 extra successful waterings, 12 extra fertilizings, and 22 extra replants (item-use delta 5,996 ticks, including 4 failed waterings in the reference). Ending weird substance corresponded to 140 live infected tiles (official) vs. 144 (reference), showing fertilizer actions and live-infected counts must be tracked separately. `measure` calls were 3,054 vs. 1,206 and must be costed alongside seam matches and call ticks. The reference triggered wave-1 low-water warnings and served only as a mechanism baseline.

Across 59 groups (including baseline) on fixed seeds 1–12, all 12/12 runs per group met target with 0 warnings and 0 truncations, totaling 169.28 s reported wall time. Representative results:

| Variant | Paired Mean (game s) |
| --- | ---: |
| Frozen `6989d65`, ETA 0.80, short seam wait 0.23 s | **372.345104** |
| Change low-water fertilize to 1 unit only | 372.345104 (identical per seed) |
| Shorten seam wait to 0.10 s only | 372.925656 |
| Earlier release of cumulative infection quota | 373.123654 |
| Prioritize witnesses after 24 steps | 373.229389 |
| 5 searched routes, including 24-step witness-gap water splits | 373.392901–385.515742 |
| Remove short seam wait, ETA 0.80 / 0.82 / 0.83 / 0.84 / 0.85 | 373.723246 / 375.216904 / 374.992307 / 379.176323 / 376.022244 |
| Keep short seam wait, ETA 0.82 / 0.83 / 0.84 / 0.85 | 374.395692 / 374.383950 / 377.020604 / 375.338825 |
| Check maturity first at seam without short wait | 376.294249 |
| Return near sow endpoint after empty-queue mismatch before rescanning (3 groups) | 375.021443–375.449443 |

Among the first 50 tiles of `6989d65`'s path, 13 had a latest-adjacent witness gap under 14 steps and 12 reached 24 steps. Candidates optimizing that metric cut sub-14-step tiles to 8 or raised 24-step tiles to 25, without yielding full-run net gains.

Rerunning the same production artifact on native `game_leaderboard_random` completed 20/20 runs totaling 7,472.523790 game seconds, mean 373.626189 s, SD 5.608784, SE 1.254162, adaptive 95% CI [368.958947, 378.293432] s, wall time 17.92 s (first >7,200 game s at 17.975 s), 0 warnings, 0 failures, 0 truncations; the progress table kept citing the original acceptance. Exact and marked 52-wave CSVs: `.codex/tmp/pumpkins/r3-exact-waves.csv` and `r3-waves.csv`; fixed paired reports: `pair-r3-*.json`; retest report: `accept-r3-production.json`; probes, metrics, and route-search scripts: `.codex/tests/pumpkins/`.

### Cold/Warm Wave and Route Ablations

All rows below used the same scenario on seeds 1–12, 12/12 met target, 0 warnings; all values are full-run means.

| Change | Mean (game s) | SD (s) | Wall Time (s) |
| --- | ---: | ---: | ---: |
| Frozen `fba4bee` | 377.283500 | 6.195731 | 2.47 |
| Seam position index only | 374.894542 | 3.518467 | 2.16 |
| Unroll cold-wave checks only | 378.940053 | 7.323273 | 2.19 |
| Warm-wave 21 high-water tiles, neighbor-chained replant | 374.680193 | 4.660273 | 2.33 |
| Two-step ring prioritizing confirmable tile count | 378.983043 | 5.437781 | 2.31 |
| 0.1 s lookahead & +1000 non-due penalty | 379.103414 | 5.660660 | 2.52 |
| Initial 6-item combo without short seam wait | 381.806503 | 4.670204 | 2.63 |
| Official combo | **372.345104** | **4.860548** | **2.54** |
| Official combo without short seam wait | 373.723246 | 5.629330 | 2.97 |
| Official combo with 0.05 s short wait | 374.096788 | 6.268158 | 3.01 |

`6989d65` adopted the transposed spiral, unrolled cold/warm waves, and seam indexing while keeping the contemporaneous two-step ordering and warm-wave inventory guard; that round's coverage-first decision tree and grouped checks were not selected. Initial three-batch hot-spot checks showed indexing reduced position queries while the new path also shifted replanting and merge order.

On seed 1 hot-spot accounting, X-position queries dropped from 1,605 to 52, moves rose from 5,742 to 5,979, interpreter nodes rose from 394,700 to 431,147, and the single run was 13.342 s slower; seeds 2 and 3 were 2.895 s and 15.600 s faster (all 3 runs took 52 waves). Full pairing won and random verification beat the old score, still 10.696529 s behind public #1.

Raw receipts in `.codex/tmp/pumpkins/`: `pair-r2-stage.json`, `accept-r2-stage.json`, `r2-base-final-details.json`, and `r2-stage-final-details.json`.

### Tail-Phase Rewrite Ablations

All rows below ran fixed seeds 1–12, 12/12 met target, 0 warnings; differences from the official build are noted per row.

| 8×8 Route | Mean (game s) | SD / SE (s) | Wall Time (s) |
| --- | ---: | ---: | ---: |
| 0.84 s revisit & 14-tile tail, no short seam wait | 379.178435 | 6.549245 / 1.890604 | 3.56 |
| 0.80 s revisit, no short seam wait | 377.766603 | 6.585773 / 1.901149 | 3.60 |
| 0.84 s revisit, enable Wave 12 neighbor chaining | 380.272680 | 4.180264 / 1.206738 | 3.72 |
| 0.80 s revisit, 0.23 s short seam wait, always scan distance table | 376.587255 | 4.522900 / 1.305649 | 3.49 |
| 0.80 s revisit, 0.23 s short seam wait, small-queue dispatch (official) | **377.283500** | 6.195731 / 1.788553 | 1.93 |
| Official + 16-tile grouped `first_ready` | 379.237421 | 4.822317 / 1.392083 | 7.35 |
| Grouped + Wave 12 neighbor chaining | 380.483697 | 7.271745 / 2.099172 | 2.60 |

The always-scan distance-table control was 0.696 s faster on the 12 fixed seeds. The official build kept ≤6-tile small-queue dispatch to narrow fallback scanning; neither 16-tile grouping nor the two Wave 12 chaining controls showed gains. Paired and hot-spot receipts: `.codex/tmp/pumpkins/pair-r1-production.json` and `r1-production-hot.json`.

### First 8×8 Spiral and Tail-Phase Scheduling

An independent generator precomputed the spiral relative to the harvest spot, tile adjacencies, and physical boundaries. Wave 1 tills soil and warm waves reuse it; watering thresholds were 0.35 early-sow, 0.60 late-sow, and 0.55 replant. During sowing, already-sown neighbors are checked en route, and the tail advances to the nearest actionable target. Exact maturity upper bounds follow `World.cs` water decay and maximum growth time. The fastest short-screen recipe removed live plants from the preferred revisit set 0.5 s early, recovering by sweep if still unmerged; actual harvest required matching non-null IDs across the physical wrap seam plus `can_harvest() == True`.

Full 52-wave yield is 10,223,616 (margin 223,616). Each live infected tile loses 1,536 pumpkins, capping at 145 tiles total. The recipe released quota cumulatively per wave, checked and replanted dead plants immediately after fertilizing (confirmed dead plants do not count as final infections), and fell back to natural maturity when quota ran out. The spiral, en-route inspection, and cross-seam harvest were inspired by [kenny245/Pumpkins pinned version](https://github.com/kenny245/Pumpkins/tree/e57d196bc05ff706c52cd534d58336ce5dc669f1); provenance and independent-implementation boundaries are in [Strategy Sources](../../github_strategy_research.md#单机南瓜的相对螺旋).

| Exploratory Candidate | Fixed Seeds 1–3 Mean (s) | Wall s | Comparison Purpose |
| --- | ---: | ---: | --- |
| First spiral | 499.918814 | 1.64 | Initial single-pass check & tail skipping |
| No fertilizer / disable en-route sow checks | 508.657740 / 570.429727 | 1.53 / 1.49 | Measure cost of tail acceleration & en-route inspection |
| 8×8 maturity revisit, wider tail fertilizing | 453.615 | 1.94 | Select target by distance & maturity; stay at replant tile on death |
| 6×6 same scheduling | 481.897 | 1.87 | Retest field size & per-wave quota under identical mechanics |
| Relaxed speculative revisit, quota-capped fertilize retry | 432.409 | 3.45 | Retry confirmed dead immediately; natural growth after quota spent |
| Enable first-12-wave repair-count threshold | 447.911 | 2.31 | Widen late fertilizing eligibility based on early repair pressure |
| Precomputed short-tail jumps / short neighbor wait | 441.547559 / 431.474360 | 2.37 / 1.76 | Avoid per-tile search; advance to 12-run rescreen |

Fixed paired seeds 1–12 all completed 12/12 with 0 warnings and 0 truncations. Uncertainty reflects fixed-sample SD and standard two-sided Student t 95% CI.

| Version | Mean (s) | SD (s) | SE (s) | 95% CI (s) | Wall s |
| --- | ---: | ---: | ---: | ---: | ---: |
| Frozen 6×6 baseline | 404.134765 | 2.858436 | 0.825159 | [402.318602, 405.950929] | 2.85 |
| 8×8 generated build with provenance header | 435.584233 | 7.458903 | 2.153200 | [430.845072, 440.323394] | 4.19 |
| 8×8 early revisit, no fertilize retry | 449.001772 | 7.061399 | 2.038450 | [444.515174, 453.488371] | 4.27 |
| 8×8 short neighbor wait + jumps | 437.831256 | 8.249179 | 2.381333 | [432.589978, 443.072533] | 2.79 |
| 8×8 short-tail jumps only | 439.712611 | 9.355166 | 2.700604 | [433.768622, 445.656599] | 4.26 |

The generated build was slower on all 12 seeds (paired diff +31.449468 s, paired SE 2.684125). Extra API counts across those 12 runs showed 6×6 averaging 93.083 harvests, 6,702.833 moves, and 148.458 infection-equivalent tiles vs. 8×8 averaging 52 harvests, 6,212.583 moves, and 125.417 infected tiles (6×6 finishes with a small plot, so its infected count is weird substance divided by 1,536 per tile).

| Default Game Random | Complete Runs | Total Game s | Mean (s) | SD / SE (s) | 95% Adaptive CI (s) | Total Wall / First 7200 s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 6×6 baseline retest | 18/18 | 7283.536695 | 404.640927 | 4.099504 / 0.966262 | [401.070624, 408.211231] | 3.63 / 3.659 |
| 8×8 generated build | 17/17 | 7436.330495 | 437.431206 | 10.483711 / 2.542673 | [428.071724, 446.790688] | 9.84 / 9.874 |

Both random samples had 0 failures, 0 warnings, and 0 output truncations. The 8×8 generated build had 71,643 AST nodes and passed the native Parser. Seed 1 hot spots showed the baseline executing 453,377 interpreter nodes vs. 1,265,356 in the generated build (calling `max` 15,714 times); harvest batches and action counts are reported separately because interpreter node deltas cannot be equated directly to billed ticks. The public reference averaged 361.187591 s over 3 runs in the same scenario (with low-water warnings every run), using only 414,060 interpreter nodes and 5,575 moves on seed 1—confirming room remained in the 8×8 route. The 6×6 official entry was kept at the time and replaced in the next round once revisit paths were shortened.

Raw reports are in `.codex/tmp/pumpkins/`; the first version can be rebuilt from `ed99f4f`'s generator and old recipe parameters. Non-default parameters for that best initial recipe were `scheduled=true`, `force_at=12`, `sow_scan_gap=8`, `merge_scan=true`, `water_first=true`, `speculative=0.5`, `retry_force=true`, and `quota_head=4`.

## Historical Official Versions

Ordered by initial commit date, with archived source code for each version. Full-run annotations retain their original reporting basis; early records with only filename timestamps and no category are marked as "version note" and not treated as official local scores.

| Date | Score (Live / Sim / Version Note) | Core Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Imported TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-24 | Unrecorded | Chore: organized leaderboard strategy scripts and iteration rules | [20260424_v02_8deede45.py](history/20260424_v02_8deede45.py) |
| 2026-04-24 | Unrecorded | Shortened single-drone pumpkin harvesting path | [20260424_v03_4ada7948.py](history/20260424_v03_4ada7948.py) |
| 2026-04-24 | Unrecorded | Relaxed single-drone pumpkin tail fertilizing | [20260424_v04_10a5fe5c.py](history/20260424_v04_10a5fe5c.py) |
| 2026-05-31 | Version note 7m52.654s | Adjustment: converged leaderboard script sources of truth | [20260531_v05_7m52.654s_0224fb21.py](history/20260531_v05_7m52.654s_0224fb21.py) |
| 2026-06-09 | Version note 7m40.295s | Compressed single-pumpkin wave path | [20260609_v06_7m40.295s_f15193f1.py](history/20260609_v06_7m40.295s_f15193f1.py) |
| 2026-06-09 | Version note 7m38.450s | Refreshed single-pumpkin tail dead-tile handling | [20260609_v07_7m38.450s_1cff7a6b.py](history/20260609_v07_7m38.450s_1cff7a6b.py) |
| 2026-11-07 | 7:35.284 (2026-11-16, 16-run full stats, request 547); same-condition 6-run sim mean 7:32.898. | Full-field patrol, queued dead-tile replanting; early patrol termination via merge ID | [20261107_v08_7m35.284s_d30b5f5.py](history/20261107_v08_7m35.284s_d30b5f5.py) |
| 2026-11-25 | 6:45.227 (request 577, 18 full live runs); 6:44.261 (18 full sim runs) | 6×6 fixed patrol with small-plot finisher | [Archive](history/20261125_v09_6m45.227s_fc73f0a1.py) |
| 2026-12-02 | 6:17.534 (20 full sim runs) | First official 8×8 generated build, two-step scalar revisit | [Archive](history/20261202_v10_6m17.534s_fba4bee.py) |
| 2026-12-02 | 6:14.708 (20 full sim runs), retest 6:13.626 | 8×8 transposed spiral, en-route replanting, seam indexing | [Archive](history/20261202_v11_6m14.708s_6989d65.py) |
| 2026-12-02 | 6:08.664 (20 full sim runs) | Forward detour replanting, second-order revisit dispatched by max coverage | [Archive](history/20261202_v12_6m08.664s_477a704.py) |
| 2026-12-02 | 6:06.035 (20 full sim runs); 400-run fixed paired baseline 6:06.078 | Warm-sow witness early retirement, sparse-weighted decision tree, front-loaded infection quota | [Archive](history/20261202_v13_6m06.035s_cacbd2a.py) |

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

51 healthy 8×8 squares pay 10,027,008. At 1,536 lost per infected cell, only 17 fit the margin. Compare mixed sizes, full merges and early splits by remaining target and observed deaths. Price the extra harvest when infection exceeds the margin.
