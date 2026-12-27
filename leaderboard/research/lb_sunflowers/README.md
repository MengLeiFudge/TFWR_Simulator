# Sunflowers (Multi-Drone) (`lb_sunflowers`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_sunflowers` · `Core:c40433ef7f29` · **power ≥ 100,000** · No single-drone restriction · Full unlocks · Starting stock carrot=1000000000

**v18 passed local L3.** T=136.000 s, L=44.514 s, ε=0.001 s. The fallback bound does not certify the v18 mean.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and power](#sunflower-proof) |
| L0.2 | Proved | [Necessary time](#sunflower-proof) ≥44.514 seconds |
| L0.3 | Proved | T=136.000 [Routes](#independent-route-comparison) [v18](#v18-wait-within-ranks-and-overlap-transitions) |
| L1 | Proved | [v18](#v18-wait-within-ranks-and-overlap-transitions) Rank deadlines |
| L2 | Proved | [v18](#v18-wait-within-ranks-and-overlap-transitions) 2/2 + 8/8 |
| L3 | Proved | [v18](#v18-wait-within-ranks-and-overlap-transitions) 38/40 + 8/8 + 30/30 |
| L4 | Open | Live run pending authorization |

**Premise review · open.** An emptying batch pays at most 1015×8+9=8129. Twelve yield 97,548. Even perfect bonuses on 12×1024 plants give 98,304, requiring 212 more full credits before debits. Compare anchors, immediate replacement and global bins without imposing a common wave boundary.

Evidence · World 2424–2512 · Farm 982–984,1311–1325. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Partitions and synchronization.** Assign 32 cells per worker. On 1000 independent uniform petal grids use descending bins and nearest cells with row-major ties, starting at each zone origin and returning after the last bin. Sum per-bin maxima across workers. Mean moves plus harvests are 324.239, 291.579, 234.773 and 234.930 for 1×32, 2×16, 4×8 and 8×4. On 4×8 the p95 total is 249 and a bin reached 46, defeating a fixed 24-action window. Adding 64 planting and travel actions gives a powered 14-batch subtotal of 137.71 seconds. Charge growth, watering, setup, scheduling and the terminal batch separately. Farm 982 and 1328 plus Core 13423–13435 allow water accounting. A barrier requires successful debits, separated irrigation, reading time before inventory and conservative arrival rounding. Compare against absolute deadlines.

**Internal comparison (136.964 s simulated reference).** Fourteen batches allow 297.16 actions each versus 298.77 core. Thirteen grossing 105593 can spend only 5593 power. Charge active drone time.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L2424,2446,2512,1391](../../../local_simulator/headless/Native/World.cs#L2424) · [Farm.cs L982](../../../local_simulator/headless/Native/Farm.cs#L982) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 evidence plan

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

Petals are drawn from 7 through 15 on restart. Let q mean eligible and b mean penalized before harvest. Boost requires q and not b. The next b equals not q. Include immature plants in the maximum. Separate the first power credit from subsequent debits.

At ten plants, let two drones harvest tied maxima. The first leaves nine, so the second loses eligibility and sets the penalty. Insert replanting between commits and branch on the new petal count. Evaluate the net target on the global power clock.

Source lines · World 2446–2467,2510–2520 · Farm 1026–1034,1311–1325

### Sunflower proof

Astra reviewed Core c40433ef7f29 with ε=0.001 seconds from [session scoring](../README.md#session-scoring-proof). Start with zero power and one billion carrots. Apply the field, drone and clock limits above and optimize expected submitted seconds.

**L0.1 Credits and observations.** Only sunflower directly drops power among asset entities and grounds. No underground generation, digging, pyramids or loam are available here. Normal multiplier one, no companions, one carrot per plant. Core 1921–1949, 2950–3016 and 3050–3058 credit only ripe harvests. Evaluate eligibility and penalty before removal over all flowers including immature ones. Infection never raises yield. At most eight per flower requires 12500 plants. Clearing and replacement give no power. Fertilizer changes maturity and infection. Weird substance can toggle neighboring infections.

Retain species, petals, growth, water, infection, penalty, stock, unbilled work and timers. Decisions depend only on observations and history. Petals are drawn on planting and water changes remaining growth. Apply commits in Core 8722, 9007–9021 and 15580–15599 order. The first positive credit at the previous speed cap clears pending work and increases speed. Debit every 0.2 seconds, clamping insufficient power to zero. A debit before exit can undo a crossing. Include resizing, clearing, replanting, submaximal harvests and early cuts. Reject deficient exits, cancellation, overflow, errors and unbounded waiting.

**L0.2 Multi-drone.** No initial power. Natural maturity needs at least 5.599/5 seconds and fertilizer arrives at 1.25 seconds (Farm 982–983). Set a=0.032921 seconds. The first 16 slots each last 2a, totaling 1.053472 seconds, then use a. No digging can reschedule work. Planting and spawning delay reuse and child activation by at least one slot (Execution 1546–1556, 1917–1940). With n slots left, one root can plant at most q(n)=max(1+q(n−1),2q(n−1)), q(0)=0, including planting before branching. Bound occupancy by 1,2,4,8,16 for slots 1–5 and Bₙ=min(1024,32(n−5)) thereafter. Clearing removes all flowers. The first 36 slots lose at least Σ(1024−Bₙ)×width=1158.885042 cell-seconds. Even granting free instantaneous watering, zero evaporation and a full plant per fertilizer, 5.599(12500−0.8T)≤1024T−1158.885042+12.8T² at the root after slot 36 and before 160 seconds. Hence T≥44.514696… seconds.

After conversion, slack above the lower millisecond exceeds 100 microseconds, covering truncation below 100 nanoseconds followed by tick rounding. Submitted lower bound 44.514 seconds. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py#L33).

**L0.3 Tail policy, outside tolerance.** Use one drone on 8×8. Clear each batch, till and plant all cells, then wait with ten one-second flips (Execution 2045–2050), exceeding the 8.401-second growth ceiling. Traverse once per petal count from 15 down to seven and collect matches only. The first 55 qualify, at worst the first carries a penalty. Nine fail the population test. Healthy gross yield is at least 54×8+10=442. Each batch uses at most 64 tills, 64 plantings, 64 harvests, 640 moves, 576 measurements, one clear and ten flips. Allow 6,076 ops per flip and 150 extra per cell per pass. Fewer than 360,000 ops cost at most 60 power equivalents per batch in aggregate. Allow 5,000 more ops for setup and exit. After 262 batches at least 100084−1 power remains. Even at unpowered speed the budget stays below 31,060 seconds. A switch requires a clean field and a separate transition budget.

**Second refinement.** Use 32 row owners. Reserve ten seconds for 31 sequential spawns and concurrent northward travel to assigned rows. Share absolute get_time deadlines. Each 84-second batch plants within 12 seconds (till only initially), waits nine and assigns seven seconds to each count from 15 down to seven. Harvest matches only. Move east 32 steps to return. Allow 150 control ops per cell. At unpowered speed 32×750 planting ops take under eight seconds and 32×551 harvest ops under six. Global order survives speed differences. The first 1,015 qualify, giving at least 1,014×8+10=8,122 gross with an initial penalty. Nineteen batches plus setup and two seconds to exit take 1,608 seconds. Charging even waits at 6,080 ops per drone-second plus 1,000 terminal ops per drone gives 19×8122−32×(1610×6080+1000)/6000 > 102,000 net. A missed window invalidates this budget.

This analytical budget still needs branch-by-branch VM costing before certification.

**Remaining proof.** The 1610 s fallback budget is 1565.486 s above the lower bound. Global precision applies only to stopping. Derive the engineering target from session costs across competing routes. Tighten both endpoints. If a session takes at most H runs, the conditional fallback probability per run is at most p and sessions using fallback score at most B, the omitted contribution to expectation is at most min(1,Hp)×B. Here H can be ⌈7200/L⌉ because L bounds each run. B must include work before switching, transition cost and the final run.

### Existing implementation and observations

#### v18 Wait within ranks and overlap transitions

**Decision.** Keep 32 regions of 4×8 cells, nine descending ranks and the two-endpoint route planner. The previous 13-wave attempt reached 99,356 power by wave 13 and finished in 148.07 s. Replanting during harvest can raise the global maximum and spoil consecutive bonuses (World 2446–2458). For an unripe flower with another nonempty rank to follow, count backwards from the slot end. Reserve 0.048 s plus 0.034 s per move and 0.040 s per remaining flower, including travel to the next rank’s actual starting cell. Reserve another 0.034 s if fertilizer is available. Poll until ripe or out of slack and fertilize only if still needed and affordable. Keep the previous fallback on the last active rank. Cycles 4–12 bring the next wave forward by 0.09 s with a 0.03 s guard before planting. Synchronize power reads from cycle 10 and clear at 100,010. These estimates assume 0.032922 s per powered action. Late arrivals can still cost bonuses or force another wave.

**Budget.** Astra, 2026-12-28. C# seed 1 had 636 empty harvests in the main pass. The estimated 91 drone-seconds of slack across 549 affected slots overlap. The target of 136.000 s from 137.402 s allows 0.810 s from nine transitions. At 100,000/137.402 power per second the rest requires about 431 net power or 54 full harvests. Bonuses and tail length interact. Halving movement and planting separately saved 5.08 and 4.61 s in four baseline seeds but only 6.53 s together. None enters this budget. Waiting only on the last flower, waiting on each flower and then overlapping transitions saved 2.155, 2.121 and 4.710 s on two Rust pairs and 0.580, 0.795 and 1.690 s on eight. The eight-pair screens took 1.79, 1.24 and 1.32 wall seconds. The first two versions averaged 136.714 and 136.196 s in separate 30-run samples.

**Validation.** Candidate b9dc600f7b0b passed native syntax and node limits. Rust 1–20 fell from 137.542 to 135.775 s with 20 wins and paired 95% interval [−2.586,−0.948]. Seeds 101–120 fell from 137.317 to 135.980 s with 18 wins and [−2.307,−0.366]. Runs taking at least 139 s fell from 11/40 to 1/40. The eight default random runs averaged 135.669 s. Another 30 averaged 135.932 s with SD 0.872 and interval [135.606,136.257]. Wall times were 0.35 and 0.97 s. Point estimates met the target but the interval crosses it. No failures, warnings or dropped output.

**Critical path.** C# seed 1 fell from 136.509 to 135.848 s in 34.392 wall seconds with 100,056.405 net power and 999,981,139 carrots left. At main harvest lines 307 and 326 the counts for 0, 1, 4 and 8 power changed from 636, 247, 99 and 12,903 to 635, 173, 80 and 12,923. Earlier transitions and fewer lost bonuses explain the sample better than 54 rescued flowers. VM ticks fell from 5,312,606 to 5,194,467. Audit line 319 polls against an absolute deadline. Saving a tick per poll can increase the number of polls without shortening growth. Other hotspots cover scheduled waits, insertion costs, water and coordinates. See `.codex/tests/wave4/{sunSlack,sunOverlapCheck/l3}/`.

Candidate line and interpreter ticks · `504=3343847, 184=129648, 318=127681, 189=95334, 319=62636, 149=58594, 162=56493, 481=56235, 484=56235, 224=44384, 183=43216, 185=43216, 486=33219, 176=30318, 146=29696`

#### v17

On 2026-12-25, upgraded to **v17 (`G10_DP_late53_e20`)**: Rust game-random **30/30 runs** mean **2:17.402 (`137.402 s`)** (SD `1.043 s`, 95% CI `±0.390 s`, 0 errors, 0 warnings) vs v16 **2:17.600 (`137.600 s`)** (`−0.199 s`); paired fixed dev seeds `1..16` beat v16 **15/16 wins, mean −0.328 s** (`137.302` vs `137.630 s`, best `−1.107 s`, 0 warnings); independent holdout seeds `17..32` beat v16 **14/16 wins, mean −0.224 s** (combined `1..32`: **29/32 wins, mean −0.276 s**); C# 2-seed parity (`1..2`) beat v16 **137.207 vs 137.486 s (`−0.279 s`, 0 warnings)**; C# `--syntax-only` valid; AST `4,355` nodes. Upgrades: (1) post-plant 9-rank 2-endpoint DP hidden inside the pre-harvest wait window choosing forward/reverse bucket traversal to minimize cross-rank moves and end-of-wave corner return; (2) DP-enabled wet-wave rank slot tightening on `C4–C12` (`rd` `0.54 → 0.53 s`, keeping dry `C0–C3` at `0.54 s`) and `C0` `extra` `0.40 → 0.20 s`; (3) raised early growth-borrowing cutoff cap (`0.45 → 1.20 s`) utilizing free early-wave growth slack. Archived v16 to `history/20261217_v16_2m17.589s_2ed798d7.py`.

Prior version (v16, 2026-12-17): native C# game-random **30/30 runs** mean **2:17.589 (`137.589 s`)** (SD `0.264 s`, SE `0.048 s`, 95% CI `[2:17.491, 2:17.688]`, 0 warnings, `micro_audit` 0 findings); paired fixed seeds 1–16 beat v15 (`2:19.269`) **16/16 wins, mean −1.744 s** (95% paired CI `[−2.493, −0.995]` s, slashing SD from `1.378 s` to `0.199 s`). Upgrades: (1) boot carry-over retaining initial 7–13 petal plants into C0; (2) C0 sow trimmed to `4.60 s` and C4–C12 sow trimmed `-0.12 s`; (3) physical 2-condition safe cutoff abandon preventing untracked flower leaks. Archived v15 to `history/20261216_v15_2m19.264s_c634177b.py`.

Prior version: [lb_sunflowers.py](../../scripts/lb_sunflowers.py). On 2026-12-16, on native build `26732695` under `game_leaderboard_random`, **30/30 runs completed** with an unbiased mean of **2:19.264 (`139.264 s`)**—**6.013 s faster** than v14 (`2:25.277`), crossing cleanly into the 14-wave tier; SD `1.332 s`, SE `0.243 s`, 95% t-CI **[2:18.767, 2:19.761]**, range `2:17.934–2:22.859`, wall clock `16.70 s`, 0 failures, 0 warnings, and 0 dropped output. Prior live-game best from v14 is **2:25.185 (#5, request 610, 50 runs)**.

Public data comes from the [Steam Leaderboard Page](https://steamcommunity.com/stats/2060160/leaderboards/17869894/); #1, #3, #10, and gaps are listed in the [Progress Summary](../../leaderboard_progress.md).

This version (v15 / `sun_multi_v11`) introduces six structural upgrades atop the 32-drone `4×8` unified-clock skeleton, compressing total cycles from 15 waves down to 14:
1. **All 9 Ranks (`min_p = 7`, Zero Low-Petal Rerolling) + Online Cheapest-Insertion Open-TSP**: Inserts tiles during sowing (`buckets[rank].insert(best_pos, index)`) minimizing internal path only (first-tile pre-move is free), shortening intra-rank paths by ~20% with exact `work_cap = 2800` so all 9 ranks fit inside `0.54s` windows with zero `<9` rerolls.
2. **Mathematically Race-Free Staggered Fertilizer Rescue**: On unripe tiles before `stage_end - 0.06`, gates `use_item(Items.Fertilizer)` by `num_items(Items.Fertilizer) > (owner + cycle * 7) % 32`, giving all 32 drones distinct thresholds (guaranteed 0 warnings) while converting `0 Power + 8× boost penalty` into `+4 Power` (`+11 Power` net per rescue).
3. **22 Flat Zero-Loop Move Functions (`SUN_MX`/`SUN_MY`) + Hoisted Sowing Loop**: Eliminates loop VM inside `sunflower_local` and hoists `phases` and maturity checks ahead of `insert_tsp`, trimming sowing and movement VM by 16%–19%.
4. **Early `C0..C5` Growth Schedule + Free Growth-Borrowing Cutoff**: Raises `C1..C5` growth waits to eliminate dry-soil unripe slaughter while borrowing `+0.45s` of unused `growth` window into `cutoff`, slashing cutoff destroys at zero wave-duration cost.
5. **Tightened Safe Cold-Start & Adaptive Final-Wave `K_last`**: Compresses boot completion to `4.70s` and scales the final wave down to `24/20/16/12` tiles with zero `C14` spillovers.

2026-12-16 acceptance (native 32×32, 32 drones, 100,000 net Power):
- **Dev fixed seeds `1..12` pairing**: 12/12 faster, saving **`−5.607 s`** (`145.07 → 139.465 s`, 0 warnings).
- **Independent holdout seeds `13..36` pairing**: 24/24 faster, saving **`−6.064 s`** (95% t-CI **`[−6.590, −5.539] s`**, mean `139.126 s`, 0 warnings).
- **30-run `game_leaderboard_random`**: 30/30 passed, mean **`139.264 s` (`2:19.264`)**, 95% CI `[138.767, 139.761] s`, wall clock `16.70 s`, 0 failures, 0 warnings, 0 dropped output. Receipts: `.codex/tmp/subagent_wave4/sun_multi/{v11_l3_random30,base_h13_36,v11_h13_36}.json`.

## Eliminated and Unused Approaches

**Closed regions and final-rank handoff (Rust).** Resume sowing at the previous endpoint on a 32-cell cycle and choose bucket orientation by predicted arrival. R1 stopped at +0.338 s after three pairs. R2 (`02823d60`) widened regular slots and sowing, allowing 0.43 s for the last rank. Six seeds gave five wins and −1.897 s. Seeds 1–20 improved from 137.542 to 136.576 s with 12 wins and paired 95% interval [−2.195,+0.263] s. Holdout 101–120 improved from 137.317 to 136.794 s with 13 wins and interval [−1.240,+0.196] s. Wall times were 6.410/8.307 s. All reached the goal without warnings or dropped output. Both intervals include zero, missing the 3.51 s saving. Sampling stopped. At most nine remaining flowers at handoff is still unproved.

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Absolute Hay inventory-threshold barrier | Existing stock in normal runs can release early and leave slow drones waiting forever | `clear` preserves inventory; max-tech yields and seed costs cannot be hardcoded as scenario-independent constants; current source accounts by increment from start | [Legacy Archive](history/) (multiple directions; see version table) |
| Full-field per-flower greedy / 4-drone DP cut planning | Full-field planning ~28.00 s; slowest 4-drone group planning 2.476 s | Free geometry helps, but online computation does not break even; only 2-drone single-cut was practical | [20261026_rejected_cut_planner_planner.py](history/20261026_rejected_cut_planner_planner.py) |
| 16×16 small field with fixed consumption barrier | 6 batches 43.671837 s, net 9207.484 Power, 210.83/s | Signaling, maturity, and lower density limited throughput; component result is not a 100k-target time | [20261029_rejected_small_field.py](history/20261029_rejected_small_field.py) |
| 32-step closed sowing loop, fixed direction template | Full runs 209.199998 / 209.296789 s vs parent ~208.669 s | Fewer moves still paid more in bucket-order reconstruction, management, and subsequent waiting | [20261029_rejected_seed_cycle.py](history/20261029_rejected_seed_cycle.py) |
| Three-band pipeline with continuous replanting | Component: 2423 of 2731 flowers got only 1×, net 4060.410 Power | High-petal flowers from newer waves raised the global max, stripping the 8× bonus from lower tiers | [20261030_rejected_pipeline.py](history/20261030_rejected_pipeline.py) |
| Cold-start switch, 16 s unified cutoff | 6 batches net 426.09 / 422.39 Power/s vs parent 429.73/s | Flower dropping and wait strategy did not improve true net output | [20261030_rejected_cutoff_rescue.py](history/20261030_rejected_cutoff_rescue.py) |
| Rescue water only for top two petal tiers | On frozen paths, two batches saved at most 0.924 / 0.613 s | Dry lower-tier flowers inherited the wait tail rather than eliminating batch wait | [Archived Entries](history/) (original log did not cite a standalone source) |
| In-wave cascading in-place replant / cross-zone replant / 2-drone sharing | 2026-12-10 fast screen regressed +24~35s or hit the 209s cap | Replanting low petals during harvest is bounded by growth time and long tails; calling `harvest()` directly on an immature flower sets `hadIncorrectSunflowerHarvest` and forfeits 8×; 2-drone coordination without shared memory is too expensive | `.codex/tmp/sunflowers-opt/` |
| 0-move Pumpkin (−512 Carrot) barrier + 9/8-tier full harvest | 2026-12-10 fast screen 173.7~199.9s (0 warnings, +22~48s slower than unified clock) | 32-drone order-statistic max-of-32 tail stretches each tier, compounded by 8/9 tiers and insufficient early map-wide water accumulation (25.6 tanks/s) causing ripeness waits; `Water // 32` also blocks watering map-wide when stock <32 | `.codex/tmp/sunflowers-agy/` |
| Intra-bucket greedy nearest neighbor / 1024-entry top-level `PATHS` literal | 2026-12-10 matched-parameter test slower by +9.3s / +5~8s | Greedy order can locally exceed the `work[rank]` snake bound and adds loop overhead, overrunning `stage_end` and losing 8× for the whole tier; top-level `PATHS[32][32]` burns ~3s of parse/construction during wave 1's half-speed phase | `.codex/tmp/sunflowers-agy/` |
| Expand fixed clock to `min_p=8/7` or blindly compress `maturity` | 2026-12-10 fast screen slower by +0.28~23.8s | 1–2 extra tiers add total tier width or lower per-tier work caps; blindly compressing `maturity` triggers immature harvests and multiplier loss | `.codex/tmp/sunflowers-agy/` |
| 32-tile L1 diamond partition / half-zone high-low petal split (L1 Monte Carlo) | Pure-Python L1 sim: diamond 128.0s vs 4×8 125.4s; half-zone split 153~162s | Diamond corners degraded and did not beat 4×8; half-zone reroll cost outweighed saved steps—NO-GO at L1 | `scratch/l1_sunflowers_*.py` |
| Watering target tuning (`7.0 → 7.8/8.4` with urgency reserves, or `7.0 → 6.4/6.0`) + tile-water maturity reroll + aggressive `rd ≤ 0.52` / `wc < 2800` / `growth_tbl` trim | 2026-12-25 Rust paired seeds 1–2 regressed `+1.4s ~ +8.3s` (spilling wave 14 into wave 15) | L1 accounting showed v16 finishes C12 at `93,850 Power` (`6,160` short of `100,010`, while 13-wave physical ceiling after ~5.2k Power drain is only `~100.6k`) and wave 14 has only `~990 Power` margin; raising water target starved global water (`W` pinned at 24 in C0–C14, `−3,029 Power`), lowering target starved growth, and lowering `wc`/`rd ≤ 0.52` lost >100 flowers and spilled into C14 | `.codex/tmp/lb_sunflowers_dec25/` |
| Smaller-patch water concentration (`K = 12..28` tiles/drone) / fewer ranks (`min_p = 8..15`) / zero-`work_cap` Oracle dynamic barrier (L1 physics sim) | L1: `K=28..12` degraded monotonically `162–209 s` (vs `K=32` `148 s`); `min_p=8..15` degraded monotonically; un-capped Oracle barrier harvest `7.525 s`/wave (`11.27 s`/wave total) | `K<32` lifts avg water to `0.65–0.90` but 20–48 waves multiply 9-rank barriers and growth waits; `min_p>7` reroll cost exceeds saved rank time; 32-drone `max-of-32` tail makes un-capped dynamic barriers slower than `wc=2800` unified clock (whose Oracle harvest is `4.708 s`, `0.523 s`/rank — v17 is already at `98.7%`) | `.codex/tmp/lb_sunflowers_p2/` |
| Brute 13-wave push (`wc=2950–3200, rd=0.55–0.59 s, sow=3.4–3.8 s`) / exact-slack in-rank wait-for-ripe (`rem_t`) / Rank-15 in-wave replanting (`till(); till()` zero-penalty cleanse) / Rank-15 `growth` overlap / fast boot (`t_boot=3.35–3.75 s`) | 2026-12-25 P2 Rust: `r3c_01` peaked at `C12 = 99,356 Power` (`t=144.52 s`, finish `148.07 s`); wait-for-ripe `f05_m12/15/18` Dev `1..16` `137.63–137.93 s` vs v17 `137.30 s`; Rank-15 replant `v18_B/D` `1..8` `137.55–137.67 s` vs v17 `137.48 s`; Rank-15 `growth` overlap `171.2 s`; fast boot `137.95–139.51 s` | L0 source confirms max active drain is `32.40 Power/s` (`ops/6000` at `6,075 ops/s/drone`); v17 `C0..C12` drains `~3,889 Power` (busy-wait only `584`, useful actions+moves `~3,305`), with no `<1.0 s` zero-Power sleep and `wait_for` not advancing `LastConsumedOpCount`; true C12 shortfall is `662` unrescued unripe harvests (`−5,296`, water capped at `0.39–0.60` by `25.6 tanks/s` vs `1%/s` decay) + `315` cutoff abandons (`−2,520`). Wait-for-ripe VM/index overhead inside `rd=0.53 s` amplified tail overrun variance; Rank-15 replant lifted C12 to `95.8k–98.9k` but `extra=0.15–0.36 s`/wave slot tax offset Wave-14 savings | `.codex/tmp/lb_sunflowers_p2/` |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Import TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial updates to selected leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-24 | Unrecorded | Chore: organize leaderboard strategy scripts and iteration rules | [20260424_v03_8deede45.py](history/20260424_v03_8deede45.py) |
| 2026-04-24 | Unrecorded | Increase Sunflowers leaderboard throughput | [20260424_v04_5bd6de97.py](history/20260424_v04_5bd6de97.py) |
| 2026-05-31 | Version note 3m57.101s | Refactor: consolidate leaderboard script sources of truth | [20260531_v05_3m57.101s_0224fb21.py](history/20260531_v05_3m57.101s_0224fb21.py) |
| 2026-10-29 | 3:46.886 (2026-10-28, official full 32 runs, request 191). | Two-drone cut segmentation full production improves live score | [20261029_v06_3m46.886s_5614d749.py](history/20261029_v06_3m46.886s_5614d749.py) |
| 2026-10-29 | 3:43.460 (2026-10-28, official full 33 runs, request 194). | Use local distance table to reduce planning cost | [20261029_v07_3m43.460s_cae04bc7.py](history/20261029_v07_3m43.460s_cae04bc7.py) |
| 2026-10-29 | 3:35.906 (2026-10-28, official full 34 runs, request 197). | Compare two-drone orders to reduce harvest travel | [20261029_v08_3m35.906s_abd698ae.py](history/20261029_v08_3m35.906s_abd698ae.py) |
| 2026-10-29 | 3:32.883 (2026-10-28, official full 34 runs, request 200). | Compare four forward/reverse flower-order cuts | [20261029_v09_3m32.883s_2a694954.py](history/20261029_v09_3m32.883s_2a694954.py) |
| 2026-10-29 | 3:29.487 (2026-10-28, official full 35 runs, request 203). | Synchronously terminate final wave upon reaching target | [20261029_v10_3m29.487s_67f96e26.py](history/20261029_v10_3m29.487s_67f96e26.py) |
| 2026-10-30 | 3:27.825 (2026-10-30, official full 35 runs, request219). | Max-gap harvesting achieves 207.825 s live score | [20261030_v11_3m27.825s_d879be17.py](history/20261030_v11_3m27.825s_d879be17.py) |
| 2026-11-03 | 3:26.089 (2026-11-03, build26385848, official full 35 runs, request267). | Adopt faster live-verified Sunflowers fertilizer implementation | [20261103_v12_3m26.089s_55f9f221.py](history/20261103_v12_3m26.089s_55f9f221.py) |
| 2026-12-06 | Sim 2:32.960 (60 random runs); live 2:33.030 (request 533, 48 runs, #3) | 32-drone 4×8 unified clock, same-petal cap, and remaining-time watering | [20261206_v13_sim_152.960s_b4a0f91.py](history/20261206_v13_sim_152.960s_b4a0f91.py) |
| 2026-12-10 | Live **2:25.185 (#4, request 610, 50 runs)**; sim 2:25.277 (50 random runs, 0 warnings) | Wave-1 2× full-speed cold start, bidirectional snake static tables, inter-tier pre-move, 0.65s tight tier width, shared water guard, race-free short final wave | [20261210_v14_2m25.185s_85b6e96.py](history/20261210_v14_2m25.185s_85b6e96.py) |
| 2026-12-16 | Random sim **2:19.264** (30/30 runs, SD `1.332 s`, 0 warnings); 24-seed holdout `−6.064 s` (24/24) | All-9-rank online Cheapest-Insertion Open-TSP, race-free staggered fertilizer rescue, 22 flat move functions, growth-borrowing cutoff & safe `K_last` | [20261216_v15_2m19.264s_c634177b.py](history/20261216_v15_2m19.264s_c634177b.py) |
| 2026-12-17 | Native C# random **2:17.589** (30/30 runs, SD `0.264 s`, 0 warnings); Rust 30-run random `2:17.600` | Boot carry-over (retain 7–13 petals into C0), trimmed C0/C4–C12 sow windows, safe 2-condition cutoff abandon | [20261217_v16_2m17.589s_2ed798d7.py](history/20261217_v16_2m17.589s_2ed798d7.py) |
| 2026-12-25 | Rust random **2:17.402** (30/30 runs, `−0.199 s`); 32-seed paired `−0.276 s` (29/32); C# 2-seed `−0.279 s` | Post-plant 9-rank 2-endpoint DP, DP-enabled C4–C12 `rd = 0.53 s`, C0 `extra = 0.20 s`, early `borrow = 1.20 s` | [v17](history/20261225_v17_sim_2m17.402s_12ebd62.py) |
| 2026-12-28 | Rust 30/30 · 135.932 s | Overlap rank transitions | [v18](../../scripts/lb_sunflowers.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- **2026-12-25 P2 L0/L1 conservation audit**: Decompiled source (`Core.decompiled.cs` `UsePower` L9007–9021, `Execution` L15545–15584, `ApplySideEffect` L16135–16155 & L16375–16382, `ChangeGround` L8267) and full-run instrumentation confirm max 32-drone active drain is **`32.40 Power/s`** (`6,075 ops/s/drone ÷ 6000`), with no `<1.0 s` zero-Power sleep and `wait_for()` still charging elapsed ops via unchanged `LastConsumedOpCount`. Over `C0..C12` (`128.89 s`), v17 drains `~3,889 Power` (sub-second busy-wait is only `584 Power`; useful actions and moves are `~3,305 Power`), while the real C12 deficit (`93,125` vs `100,010`) comes from `662` unrescued unripe harvests (`−5,296 Power`, 82% on petals 15–11, bounded by `25.6 tanks/s` water supply vs `1%/s` decay across 1,024 tiles leaving avg water at `0.39–0.60` through C12) plus `315` sow-cutoff abandons (`−2,520 Power`).

New directions follow the [Shared Strategy Selection Workflow](../../README.md#strategy-selection-and-elimination) to record mechanisms, budgets, confidence levels, and stop conditions; new results are written back to this page and the research status JSON.

</details>

## Next Optimization Directions

Live testing awaits authorization. Condition on observed petals, maturity intervals and debit phase. Include extra-wave probabilities and tail cost.

At least 12,500 full-yield equivalents are needed. Compare a global clock, groups and overlapping waves in commit order. Account for maximum changes caused by other planters, penalties and extra-wave probability.
