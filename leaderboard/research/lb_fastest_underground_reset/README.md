# Fastest Underground Reset (`lb_fastest_underground_reset`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_fastest_underground_reset` · `Core:c40433ef7f29` · **Unlock underground_leaderboard** · No single-drone restriction · Reset start · Starting stock empty

**Only L0.3 is open.** L=40.000 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥40.000 s |
| L0.3 | Open | Compare interleavings using available technology at each stage and establish feasibility for T. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** The terminal test checks an actual unlock. Script calls can skip parents but still pay costs and check additional requirements. Simulation is initially available. Exclude a second 5000-gold payment. Pay 20,000 dynamite and 200,000 bamboo. On ordinary ground with 16-segment cuts, levels 1 and 8 need at least 782 and 7 cuts. Compare saved cuts with upgrade inputs. Price actual unlock times. Compare interleaving, speed first and expansion first without assuming full speed or adding concurrent chains.

Evidence · Core 12399–12404,14193–14199,14716–14718,15917 · Farm 1151–1166 · UnlockSO. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Skipping a parent does not unlock a feature.** Farm 2456–2476 still gates strata. Check expansion 4, 80 mushrooms and 4000 gold. Width 16 has at least 26 mines. Level four pays 7248 per full clear, requiring three. Level five needs two, or one with at least 33 mines yielding 20992. Paying 800 extra quartz to save one layer breaks even at 4.67 quartz/s for 120 seconds per attempt, 70% success and no failure reward. Recompute by depth. Compare planting bamboo at low level before upgrading to cut, accounting for 200 bamboo spent on mining.

**Internal comparison (1088.262 s simulated reference).** At 120 s per layer and 0.7 success probability, three successes average 514.29 s leaving 573.97 s for other serial work.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). Farm 924, 1065–1091, 1151–1166, Execution 1826 and Core 14193. One cell and worker, grass level one, no power or speed. Script unlocks skip parents but enforce extra requirements and payment. Underground leaderboard needs simulation, 20000 dynamite and 200000 bamboo. Dynamite requires expansion four. Mining requires 20 carrots and carrots require 50 wood. Digging cannot bypass planting. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks the actual unlock after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** UnlockSO requires 80 hay for planting and first expansion. Until both, one cell precludes cross-species support or planting is locked. Each harvest pays one. Grass upgrades cost 300, water and higher speed need wood. Base harvest costs 0.5 s. Buying speed first requires 100 harvests. Same-cell regrowth takes 0.5 s and changing cells costs harvest plus move at 2/3 s (World 1287, 1456, Farm 1296, 2011, deterministic grass). Early speed two would require 20 wood from one-cell bushes taking ≥20×3.199 s. Charge only 40 s and waive both unlocks and all later work. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=40.000 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

[LeaderboardSO + UnlockSO](../../../local_simulator/headless/data/assets.json) · [Execution.cs L1826](../../../local_simulator/headless/Native/Execution.cs#L1826) · [Farm.cs L1151,1187](../../../local_simulator/headless/Native/Farm.cs#L1151) · [Proof and admission](../README.md#proof-and-admission)

### Existing implementation and observations

On 2026-12-23, **v27** lowered the Rust adaptive random mean (**7/7 runs**) to **`18:08.262` (1,088.262 s**, SD `20.98 s`, range `17:44.74–18:38.84`, 0 warnings), winning **22/24** paired Rust fixed seeds (**−13.272 s** vs v26; holdout12 `18:17.783`), with native C# seed 1 cross-check finishing cleanly at **`18:22.205` (1,102.205 s, 0 errors, 0 warnings)**, exact native AST **`91,360 / 100,000`**, and zero function-object comparisons. The live account record is v26's **`18:23.142` (Steam #1)**; v27 extends our `#1` lead by ~15 s. *(Note: retains local-research-only pruned `u9g@58bbb77` surface prefix — no redistribution license, never push publicly.)* [Execution script](../../scripts/lb_fastest_underground_reset.py) · [Progress summary](../../leaderboard_progress.md) · [Public snapshot](../../status_snapshot.md)

*(Historical v25/v26 notes below.)*

1. **Lean 16-Drone Surface Prefix + Free In-Maze `7,600 Gold` Banking**: Strips late `lb_fastest_reset`-only upgrades from `UNLOCK_PLAN`—`Fertilizer 3` (9k Wood), `Carrots 6` (156k Wood), and `Pumpkins 5` (64k Carrots)—while keeping `Watering 6` and raising `12×12` `Pumpkins 4` prep to `carrots_for(7200)` (`1.15×` overshoot cap) so all 4 rounds chain cleanly into `b3_job12` with zero seed starvation. Inside the `Megafarm 3+4` `12×12 Mazes 3` run, exact spare Weird Substance (`cur_g + ((ws_avail // 48) - 1) * 576`) banks up to the full `7,600 Gold` needed for `Mushrooms 2–3 + Dynamite 1` with zero extra `weird_round`, eliminating the separate underground gold maze.
2. **Parallel Crater-Sweep Iron + Pre-Fueled Right-Sized Algebraic Quartz**: `ur_iron_parallel_v6` runs 16-drone 8-shaft crater sweeps with multi-team prospecting, pre-stocking quartz fuel in single sweeps (`Iron 360` at `Quartz 2`, `Iron 620` at `Quartz 3`). `ur_quartz_parallel_v7` adapts `lb_ores`'s $O(1)$ algebraic L-shape solver to Chunks 3–4 (cooperative 2-drone `z = -48` shafts, max distance `<= 31.51`) and right-sizes concurrency (`rem <= 32 -> 4`, `<= 80 -> 8`, `> 80 -> 12` drones), eliminating mid-triangulation `Iron 52` starvation (`Quartz 250` down to `~6.2 s`). Coal retains `ur_c_hour_coal` on `8×8` exploiting `stability = 1` dirt cave-ins (`per_cycle_gain = sheets * 28`).
3. **6-Well Shared Pre-Cave Rice, Single-Launch 16-Drone Mushrooms & `-224/-460` Capped Minesweeper**: `ur_rice_stock_fast` shares 6 pre-cave wells on `12×12` without an extra barrier; `ur_mushroom_stock_jh` fuses uncovering and matching into a single 16-drone tree launch; `ur_dynamite_stock_fast` caps `ur_blast_express` at 4 drones to `-224`, enforces a `-460` depth cap with single-drone chunk-exit skips and shallow blast guard (`z <= -200`), preventing deep multi-drone overshoot and nearly halving total wall time (`423.08 s` across 12 runs).

On 2026-12-16, on native build `26732695` under `game_leaderboard_random`, **12/12 runs completed** (two serial batches of 6 runs merged), totaling **14,081.321 game seconds**, with an unbiased mean of **19:33.443 (1,173.443 s)**—**31.153 s** faster than v24 (`20:04.596`) and **645.714 s (−10m45.7s / −35.5%)** faster than v23 (`30:19.157`)! SD was **27.845 s**, SE **8.038 s**, 95% t-CI **[19:15.751, 19:51.136]**, range **18:59.233–20:33.280**, combined wall time **423.08 s**, 0 failures, 0 dropped outputs, and **0 underground warnings**. On fixed seeds `1–4`, paired mean dropped from **19:50.413** (v24) to **19:10.265** (**4/4 sweep**, mean diff **−40.148 s**, SD `4.73 s`, 95% t-CI **[−47.68, −32.62] s**, per-seed `−40.092 / −35.471 / −38.376 / −46.653 s`). Receipts: `.codex/tmp/subagent_wave4/ureset_v9/{v9a_s1_4,v9a_l3_random12_merged}.json`.

(Prior baselines: v24 random 12/12 sim mean **20:04.596**, SD 29.009 s; v23 2026-12-13 request `631` 4 live runs **30:09.286 (Steam #3)**, random 12/12 sim mean **30:19.157**.)

### Historical 4-Drone vs. 8-Drone Fixed-Seed Comparison

All full comparisons on seeds 1–4 completed 4/4 runs with 0 failures, 0 warnings, and 0 dropped outputs. Phase entries in the table are cumulative times, and power-outage durations are ranges estimated from underground power-refill and harvesting instrumentation. Phase timings for the 4-drone baseline come from an instrumented build, while finish times use the uninstrumented production source.

| Route & Underground Drones | 4-Drone Handoff → Post-Purchase | Iron 4 | Quartz 3 | Mushrooms 1 | Dynamite 4 | 20,000 Dynamite | Mean Finish | Outage (s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `e2dba82` 4-drone | 10:47.325 | 17:36.195 | 21:09.763 | 22:32.498 | 25:52.768 | 29:42.115 | 30:44.002 | 0–26.50 |
| 8×8 / Mazes 1 buy 8 drones, 4 underground | 10:47.073→12:40.835 | 19:55.263 | 23:16.128 | 24:40.075 | 28:39.578 | 32:54.493 | 34:16.328 | 0–104.58 |
| 8×8 / Mazes 1 buy 8 drones, 8 underground | 10:45.708→12:39.865 | 17:28.413 | 20:10.100 | 21:28.410 | 25:09.713 | 29:27.860 | 30:30.958 | 0.02–43.35 |
| 12×12 / Mazes 3 buy 8 drones, 4 underground | 10:47.073→14:53.428 | 24:01.613 | 27:36.708 | 29:08.440 | 32:11.288 | 35:53.295 | 36:55.784 | 0.04–52.01 |
| 12×12 / Mazes 3 buy 8 drones, 8 underground | 10:45.708→14:54.170 | 21:20.688 | 24:16.773 | 25:36.020 | 27:59.043 | 30:43.518 | 31:41.739 | 0–31.42 |

Buying 8 drones on 8×8 took 113.763 s, and running 8 drones underground saved 225.370 s over running 4 drones underground on the same route. Buying 8 drones via 12×12 took 246.355 s in total: 50.133 s for upfront expansion, 168.973 s from expansion to Mazes 3, and 27.215 s from Mazes 3 to 8 drones. Upgrading from 8 to 16 drones required an additional 63.470 s, paid in full across all 4 seeds. Net savings of 8 drones over the prior version were modest, and 16 drones was only verified up to payment.

With instrumentation disabled, the 8×8 8-drone production build averaged **30:26.103** on fixed seeds—saving **17.899 s** over 4 drones (2/4 faster, 95% CI for paired savings [−69.615, 105.412] s, wall time 144.383 s). Phase and paired receipts: `.codex/tmp/underground-wave16a/{screen-summary,pairs}.json`.

### Phase Reconciliation: 4-Drone vs. Surface-Ported Version

On the same C# build and seeds 1–4, `72793f4` averaged 31:12.975 while `e2dba82` averaged 30:44.002: 4/4 faster, saving 16.735, 39.859, 51.105, and 8.194 s respectively (mean savings 28.973 s, paired 95% CI [−2.717, 60.663] s). All 4 runs of `e2dba82` completed with 0 warnings in 112.197 s batch wall time. The table below uses an independently instrumented build.

| Milestone | Target | Old Seeds 1–4 | Instrumented Seeds 1–4 |
| --- | ---: | ---: | ---: |
| Open shallow shaft | 3:30 | — | — |
| Expand 4, first power, Speed 4 | 6:45 | — | — |
| 4 drones | 9:45 (incl. Mining 4) | 10:04.122 | 10:07.658 |
| Mining 4 | 9:45 | 12:34.045 | 12:38.908 |
| Mining 5, Quartz 1, Mushrooms 1 | 13:15 | 22:41.165 | 22:33.063 |
| Dynamite 1 payment | 15:15 (2 consecutive boards cleared) | 25:27.060 | 25:19.453 |
| 12×12, Dynamite ≥3, Bamboo 4 | 17:45 | 26:39.548 | 26:25.880 |
| 20,000 net Dynamite | 20:40 | 30:15.755 | 29:42.805 |
| 200,000 Bamboo & payment | 21:45 | 31:12.975 | 30:45.188 |

In the lean-surface experiment on seed 1, the shallow shaft opened at 6:50.760, Expand 4 + first power + Speed 4 + shallow rice completed at 10:30.930, and 4 drones opened at 15:10.010, after which it stalled on pumpkin supply during the underground-to-surface transition. The adopted version keeps the mature surface route, without separate instrumentation on those two early nodes. Receipts: `.codex/tmp/underground-wave13b/{base,locked-pair,v14,v4}.json`.

### Dynamite 1 Same-Plot Continuation

In an isolated 8×8 experiment on seed 1, payment occurred at 25:02.080. Field clears before board 1 (for power refills, field setup, and layer restarts) are excluded; the cumulative clear count below starts upon entering the minesweeper board. Strata were preserved between the two boards, and board 2 paid its descent-blasting dynamite cost from board 1's net inventory gain.

| Seed 1 | Completion Time | Depth | Manual Digs / Hardness Sum / Game s | Blast Shots / Game s | Board Net Gain / Post-Board Stock | Cumulative In-Field Clears |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Board 1 | 27:52.310 | 54 | 54 / 86 / 7.56 | 0 / 0 | +106 / 106 | 2 |
| Board 2 | 28:25.690 | 164 | 97 / 221 / 19.42 | 4 / 0.13 | +116 / 222 | 2 |

Board 2 spent 4 dynamite shots to descend 12 layers, yielding a gross gain of 120. Seeds 2–4 also ran two consecutive boards with net gains of 136+148, 106+106, and 106+162 respectively. This Mining 6 / Dynamite 3 route only finished 3/4 full runs, with completed samples taking 47:07.587–51:05.367. The adopted build retains high-tier funding. Receipts: `.codex/tmp/underground-wave13b/{pivot-trace,v8}.json`.

### 2026-12-04 Surface-Prefix Port Comparison

Rerunning seeds 1–6 on the current C# build gave **34:58.305** for the old build vs. **32:06.178** for the ported build: 6/6 faster, saving **172.128 s** on average with a paired 95% CI of **[21.921, 322.334] s**. Wall times were 24.168 s and 143.042 s respectively. Each row below shows the incremental duration from the previous milestone to the current one; the last column gives the ported build's native random sample.

| Phase Endpoint | Old Paired (s) | Ported Paired (s) | Paired Savings (s) | Ported Random (s) |
| --- | ---: | ---: | ---: | ---: |
| 8×8 / 4 drones / Poly1 / F2 handoff | 864.788 | 645.355 | 219.433 | 642.852 |
| Mining 6 | 270.320 | 267.452 | 2.868 | 281.369 |
| Mining 8 | 528.772 | 537.685 | −8.913 | 526.365 |
| Dynamite 4 | 140.630 | 122.295 | 18.335 | 117.582 |
| Expand 6 | 32.820 | 32.242 | 0.578 | 32.493 |
| Final funding & payment | 260.975 | 321.149 | −60.174 | 331.697 |

In paired runs, 3:39.433 was saved before surface handoff, while net post-handoff time increased by 47.306 s on average. The extra ~1 minute in final funding fell mostly on the 20,000 Dynamite stretch: the window from first dynamite funding to first bamboo funding widened from 199.915 s to 261.707 s, while the bamboo window shifted from 61.052 s to 59.433 s. Both versions used the exact same underground funding functions, so phase durations still depended on handoff inventory, power state, and downstream RNG branches. Raw paired reports: `.codex/tmp/u9g-wave8/underground-{base,pair}.json`.

The ported build's native game random sample completed 12/12 runs totaling 23,188.299 game seconds, mean 32:12.358—4:19.636 faster than `5b9ac6d`. SD was 67.875 s, SE 19.594 s, 95% CI [31:29.233, 32:55.484], range 30:44.450–34:56.711, total wall time 284.034 s across two batches. Native AST was 95,237 nodes, with 0 failures, 0 dropped outputs, 56 item-shortage notices, and 12 seed-shortage notices. Receipts: `.codex/tmp/u9g-wave8/underground-acceptance.json` and `underground-random-{1,2}.json`.

### Underground Engine Evolution

The 2026-11-25 `5b9ac6d` continuous deep-probe version passed random acceptance with 12/12 runs totaling 26,303.925 game seconds, mean 36:31.994, SD 79.501 s, 95% CI ±50.513 s, range 35:07.073–39:27.300. It removed the fatal exit after 8 empty layer searches, placed the concurrent-settlement terminal state ahead of race errors in `ur_d_open_ground`, and switched boards on in-board exceptions; previously failing seed `1438323200` passed. Its old surface prefix had already been compressed to ~865 s, and the following underground mechanisms are retained in the current build:

   - **Continuous deep-probe minesweeper + subset-difference deduction + zero-downside guessing**: `ur_dynamite_stock` no longer calls `clear()` back to shallow layers after clearing a board. Exploiting `GetMineRatio(z)` climbing from `0.10→0.17` with depth and the 112-layer hardness reset, it uses an adaptive depth cap (`covers < 224` shallow, relaxed to `covers < 420` deep at `z <= -250`), combined with two-clue subset-difference deduction and low-risk stalemate guessing. Single-board 12×12 dynamite yield rose from `2,832` to `4,512–5,568`, cutting endgame 20k Dynamite from `~470s` to **`~180–210s`** (-260s+).
   - **Stump-retaining watered bamboo**: Ported `hover(1)` root-level stump retention for three-pass harvesting with accumulated water tanks, dropping the rice reserve needed for 200k Bamboo from `6,112` to `~1,120`, cutting endgame rice+bamboo from `~133s` to **`~60s`** (-70s+), and eliminating expensive `Rice 5` (2000 Block).
   - **4-drone parallel ore mining & shallow mushroom search**: `ur_i_stock` switched to host `prospect_iron()` followed by 4-drone parallel digging of the hit column and adjacent columns; `ur_q_stock` triangulates then mines adjacent columns with 4 drones while continuing across multiple veins on the same plot; `ur_mushroom_stock` restricts search to shallow layers (`covers < 112` to avoid 300+-layer full-field uncovering); funding runs in reverse dependency order `Quartz → Iron → Coal` to avoid repeat coal trips; `Mushrooms 2` raises 7,600 Gold in one batch to cover `Mushrooms 3 + Dynamite 1`; `Ore_Boost 1` moved ahead of `Quartz 3`; rice harvesting replaced `do_a_flip()` with watering-based polling.

Historical 2026-11-17 comparison record for old version `4ee5f51`:

On 2026-11-17, comparing against the native zero-inventory underground reset target with fixed model and resources (60 s wall limit per batch, max 4 processes, 7,000 game s per run, 5M API / 100M interpreter nodes), `session.py` first completed common seeds 1..7 exceeding 18,000 game seconds each, then expanded on a pre-fixed schedule to seeds 1..21 retaining all failures:

| Version / Sample | Completed Runs / Total Game s | Mean / SD / SE (s) | Conclusion |
| --- | --- | --- | --- |
| Pre-change video opener + shared large maze, seed1..7 | 7/7 / 19178.968474 | 2739.852639 / 123.073052 / 46.517241 | Same-condition efficiency baseline |
| Current 4-drone independent small mazes, seed1..7 | 7/7 / 18319.854894 | 2617.122128 / 72.299581 / 27.326673 | 7/7 faster, mean savings 122.730511 s (4.48%); paired SE 26.134003 s |
| Pre-change build, expanded to seed1..21 | 20/21, entire batch invalid | No success mean reported | seed8 hit 8 consecutive empty minesweeper layer searches, failed to unlock finish |
| Current build, expanded to seed1..21 | 21/21 / 55056.439806 | 2621.735229 / 94.524108 / 20.626851 | Recorded as current simulation time |

Efficiency savings cite only the common 7-run valid comparison rather than recomputing a mean over the 20 successful runs of the old 21-run batch. Passing 21 runs in the current build did not eliminate the original empty-search limit risk; the Rice 4 combination also hit 8 empty minesweeper searches on added seed8, so its batch time was withdrawn. Raw sessions, expanded batches, budgets, source/model fingerprints, and before/after save receipts are indexed in `.codex/reset-under-combinations-20261117/results.json`. The final production path reproduced 2681.264675502 s on seed1, paying the target with only the host drone remaining, and `ty` reported 0 errors and 0 warnings (38 hints). Because the model uses local seeds, it cannot be treated as an uploaded score.

On seed1, first sunflower unlock occurred at 602.53 s, 2 drones at 984.62 s, 4 drones entering the underground chain at 1073.27 s, Mining 6 at 1320.70 s, Mining 8 at 1900.20 s, Dynamite 4 at 2071.28 s, Expand 6 at 2122.94 s, finishing at 2681.264676 s. The 90 Quartz for Mining 7, 250 Mushrooms for Mining 8, and individual yield tiers remain comparable investments. Minesweeper layer search 208 corresponds to the 7-block cycle whitelist `[3,5]` after Quartz unlock, keeping the 8-empty-search exit; power refill targets were 500 before final payment and 1000 for other chains. Ending surpluses (Power 0, Block 10568, Rice 4180, Quartz 360, Dynamite 2588) were not yet minimized; per-board power-maintenance representatives were compared and are listed in the elimination table.

`Special_Soils` only boosts crops planted on the matching soil tile (Loam gives 2× to Carrot/Sunflower; Perlite gives 2× to Bamboo/Tree/Bush/Cactus) and must account for soil digging, tilling, and round trips. `Jump` is disabled on this leaderboard, and the Blast Drill costs 12M Dynamite—far above the 20k finish target—so that investment remains excluded. Historical request 542 failed layer search on run 1, invalidating the session; only request 550's full mean of 3118.780 s counted as an uploaded record.

## Eliminated and Unused Approaches

**2026-12-28** · Power threshold. Repeat the controlled case below using the official functions with 9 and 10 initial power. Both made 99 spawns and no planting calls before hitting the wall limit at 13.194 and 13.281 s. Even 10 initial power can fall below the threshold before workers read stock (Farm 1311–1325). Removing only the redundant preparation in ur_power_stock restored 653.433 and 649.923 power after 9.657 and 9.945 game seconds. Both restored the threshold to 10 and joined all helpers in 5.797 and 5.769 wall seconds. This checks that call only. The earlier random failure remains unattributed. See .codex/tests/wave7/lowPower.

Keep the late bamboo upgrade and four iron shafts. Combine the refill fix with shared quartz shafts. Against 1065.546 s on two urFour/v3 seeds, splitting at depth 44 lost 8.094 s, paired branches at depth 32 lost 8.284, and three-cell spacing lost 7.278. All six unlocked the goal. Screens took 1.86, 1.96 and 1.94 wall seconds. None advanced. Later prospecting also affects energy use, so the deltas cannot be attributed solely to drilling. The refill change remains isolated. See .codex/tests/wave7/urPower.

**2026-12-28** · The three opening variants bought Rice 2 at 100 blocks and delayed bamboo seed production until Mining 4, bought upgrades during a single 300-rice field, or shared four shafts to depth 16 before splitting. Against the urFour/v3 mean of 1065.546 s on two seeds they lost 5.737, 36.820 and 25.379 s. Screens took 2.07, 1.94 and 1.92 wall seconds. None advanced. All three included low-power guards. Those costs cannot be isolated from the whole-run differences. No official script changed. See .codex/tests/wave6/urGuard.

Low-power control. The official version and four-shaft candidate share ur_power_stock, carrots_for, mixed_blk and power_round. The redundant call requires 144 carrots while workers skip production below 10 power. Call ur_power_stock(560) in C# with the all preset, size 12, 16 drones, Carrots 5, Sunflowers and Polyculture 1, zero power and carrots, 3291 hay, 13399 wood and 200 water. The original made 77 spawns and no planting calls before the 10.341 s wall limit. Removing the redundant carrots_for lets power_round temporarily clear the threshold. After 10.365 game seconds and 5.729 wall seconds, the farm held 581.553 power and 1840 carrots with the threshold back at 10 and only the host active. This reproduces the stall condition. The earlier random run used OS entropy, so its numeric identifier cannot establish the same cause. See tfwr-sim/src/run.rs 207–216 and .codex/tests/wave6/lowPower.

**2026-12-28** · Four shafts on a 12-wide field with 16 drones. Relative to urBamboo/v2, splitting at depth 44 cost 20.789 s. A rotated split at 32 saved 5.198 s over two pairs but lost 0.654 over four. Start at the four combinations of 2 and 9, split at 32 into eight shafts on columns 1, 4, 7 and 10, drill in pairs to 44 and sweep two or three cells north and south within 4.9 s. This saved 17.077 s over two pairs and 10.417 over six. Screens took 1.88, 2.82 and 3.02 wall seconds. Against the official version, 1–20 improved 1098.330→1081.668 s and 101–120 improved 1104.046→1086.641 s with 37 wins. Default sampling averaged 1087.127 s over 30 runs, above T=1080. Extra run 24 timed out at 7579.266 game seconds, invalidating that batch. Below 10 power and 144 carrots, the early carrots_for call in ur_power_stock can stall mixed_blk before power_round lowers the threshold. Let power_round handle refilling and check progress. The existing path predates this change and the failed run has no trace tying it to that path. See .codex/tests/wave5/{urFour,urCheck/l3}.

**2026-12-28** · The incremental control was urBamboo/v2, sowing at level one and cutting at four. World 1176 doubles coal yield with Ore Boost. Deferring the 450 coal payment for Iron 4 saves 225 coal blocks, but buying the boost at Quartz 1 or 2 required stocking 210 or 410 iron at the lower yield. Against 1,082.623 s on Rust seeds 1–2 these variants added 11.926 and 20.113 s. One level-four pumpkin crop followed by eight level-one cactus crops bought Mazes 2 after crop two. Projected output was 7×10,434+10,989=84,027, only 27 above both upgrades. It saved 8.047 s on two pairs but lost 29.478 s on the third and stopped at +4.461 s. Surface handoff and underground variance remain confounded. Screening took 1.86, 1.89 and 2.90 wall seconds. See `.codex/tests/wave4/{urEarly,urCactus}/`.

**2026-12-28** · Keep width 12 and 16 drones. Farm 607–609 charges rice at planting while World 842 and WorldFeatures 525–535 apply the cut-time multiplier. Keep Bamboo 1 for Mining 5. Stock 1416 rice for 108 plants with one reroll each. Join the planting workers, spend 1200 rice and 100 mushrooms to reach Bamboo 4, then dispatch cutters. This saves 840 rice against 1200+1056. Front-loading 830 mushrooms and combining rice purchases lost 3.496 and 1.304 s in screening. Paying 250 mushrooms for Mining 8 before stocking 580 saved 11.710 s on six pairs. Seeds 1–20 went from 1098.330 to 1086.307 s, 20 wins, −12.023 s, 95% interval [−15.496,−8.549], wall 2.45/2.53 s. Seeds 101–120 went from 1104.046 to 1089.749 s, 17 wins, −14.297 s [−21.472,−7.121], wall 2.36/2.59 s. Two random blocks of 30 averaged 1090.443 and 1082.081 s (5.03/4.35 s wall). C# seed 1 unlocked the goal in 1087.621 s (267.238 s wall), with two water shortages, a carrot planting shortage and one weird substance shortage on the surface. Both blocks missed 1080 s. Keep 92a142f2 as a candidate only. See .codex/tests/wave3/urBamboo/v2/ and urCheck/l3/.

| Attempted Approach | Live / Sim Performance | Reason & Scope | Reference Code |
| --- | --- | --- | --- |
| Wave 4 `8d + 12×12 + Mazes 2 + Cactus 1` (`ureset_v6_8d_m2`) | Seed 1 finished **20:17.029 (1,217.029 s)**, 0 warnings (~`69 s` slower than contemporaneous 16-drone build) | Saved only `43 s` net on surface (785.4 s vs 828.6 s incl. power) while losing `~112 s` underground; `16d + 12×12 + Mazes 3` strictly dominates; 8-drone route closed | `.codex/tmp/subagent_wave4/ureset_v6/ureset_v6_8d_m2.py` |
| Wave 4 lean surface also dropping `Watering 6` (`ureset_v9b`) | Saved 51,200 Wood upfront but did not beat `ureset_v9a` (with `Watering 6`) in fixed-seed screening | Lower water regeneration slowed downstream Pumpkin/Rice/Bamboo windows; retained `Watering 6` in `v9a` | `.codex/tmp/subagent_wave4/ureset_v9/ureset_v9b.py` |
| Wave 4 layer-synchronized zero-cave-in Coal (`ur_coal_sync_v7`) | Seed 1 total Coal ballooned to `258 s` (`Coal 660` took `157.3 s`), **`+200 s`** slower than `v6` | Overlying Dirt has `stability = 1`, so single-shaft drilling caves in overburden for free; layer-sync hand-dug ~1,500 useless Dirt blocks/map; reverted to `ur_c_hour_coal` | `.codex/tmp/subagent_wave4/ureset_v7/ureset_v7a.py` |
| Wave 4 underground `Treasure_Map` gold instead of surface mazes | Eliminated directly at L0 source audit (NO-GO) | `Treasure_Map 1` costs `40,000 Bamboo` and yields only `~20–320 Gold`/chest; cannot replace `Mazes 3` for drone unlocks | `local_simulator/headless/data/assets.json`, `World.cs` |
| Wave 15A cut tech before first mushroom, no backfill after (A) | 54:55.836, 4/4 finished, two thresholds 628.130 / 1432.707 s | Low mineral multipliers prolonged post-mushroom procurement | `.codex/tmp/underground-wave15a/a_lean.json` |
| Wave 15A backfill Ore Boost after first mushroom (B) | 50:07.934, 4/4 finished, two thresholds 628.885 / 1332.750 s | Backfilling Ore Boost alone remained slow | `.codex/tmp/underground-wave15a/b_oreboost.json` |
| Wave 15A backfill Quartz 2 after first mushroom (C) | 51:32.559, 4/4 finished, two thresholds 628.885 / 1184.017 s | Quartz yield boost did not recover downgrade losses | `.codex/tmp/underground-wave15a/c_q2.json` |
| Wave 15A Mining 6, Quartz 2 after first mushroom (D) | 42:56.495, 4/4 finished, two thresholds 628.077 / 909.500 s | Fastest of the 4 packages, still 732.493 s slower than full 4-drone mining chain | `.codex/tmp/underground-wave15a/d_q2_m6.json` |
| Wave 15A early Ore Boost, and with Iron 3 cap | 31:40.529 / 31:55.517, 4/4 finished each | 56.527 / 71.515 s slower than same-seed 4-drone baseline 30:44.002 | `.codex/tmp/underground-wave15a/{boost_early,boost_early_i3}.json` |
| Early 12×12 and Mazes 3 before buying 8 drones | 31:41.739, 4/4 finished | Cut D4→20,000 Dynamite to 164.475 s, but full-run procurement remained costlier than 8×8 8-drone route | `.codex/tmp/underground-wave16a/m2_parallel.json` |
| Direct Dynamite 1 after Mining 5, consecutive 8×8 boards first | Cleared 2 boards on seeds 1–4, then stalled on pumpkin refill | Low-tech route lacked effective surface-handoff supply; D1 bootstrap only verified through board 2 | `.codex/tmp/underground-wave13b/hybrid.json` |
| Mining 6 / Dynamite 3, consecutive 8×8 boards before expand | 3/4 finished full run; seed 3 hit game-time cap | Low mining tier and low dynamite yield dragged out the second half | `.codex/tmp/underground-wave13b/v8.json` |
| Mining 7 / Dynamite 3 with mid-tier Iron and Quartz | 4/4, mean 38:21.965 (+428.990 s vs. same-seed baseline) | Procurement savings were offset by endgame output loss | `.codex/tmp/underground-wave13b/v9.json` |
| Mining 7 / Dynamite 4 plus normal blasting | 4/4, mean 31:54.799 (+41.824 s slower) | Regressed full-run time; retained Mining 8 | `.codex/tmp/underground-wave13b/v10.json` |
| Pre-fund 200 Quartz and full 830 Mushrooms, minus 1 prospect | 4/4, mean 32:03.428 (+50.453 s slower) | Upfront procurement combination did not pay back | `.codex/tmp/underground-wave13b/v11.json` |
| Early 12×12, Mining 8 / Iron 3 / Quartz 2 / Dynamite 4 | 4/4, mean 38:06.251 (+413.276 s slower) | Expansion cost and lower ore yield slowed the entire chain | `.codex/tmp/underground-wave13b/v12.json` |
| Calling `dig` with a direction argument | Game API returned `error_expected_no_args` | Used argument-free manual digging or normal blasting instead | `.codex/tmp/underground-wave13b/v7.json` |
| Early 12×12 + 8 drones, rest unchanged | 3-run mean 2863.553615 s vs. 2724.105314 s (+139.448 s); faster on seed1 alone | 32000 Gold investment did not pay back; single-seed gain cannot justify adoption | Rebuilt from `8e6be61`: move Pumpkins3/Expand6 before ore chain, insert Megafarm3; funding functions unchanged |
| 8 drones + early 16×16 + Carrots4/Pumpkins4 | seed1 full 3226.182146 s; low M6/D3/B3 variant 3367.906231 s | New supply/expansion cost exceeded savings from fewer endgame minesweeper boards; closed tested combos without parameter rescue | Rebuilt from `8e6be61`: P3/E6/Megafarm3/C4/P4/E7 before chain; low variant capped Mining/Mushrooms/Dynamite/Bamboo at 6/2/3/3 |
| 2 drones + early 12×12 + M6/D3/B3 | seed1 full 4746.822837 s | Saving 8000 Gold could not offset drastically lower supply and minesweeper throughput | Above low package without Megafarm3, omitting prefix `ur_s_next_megafarm`; power kept |
| Early Ore Boost + Quartz 4 | 3-run mean 2756.718259 s (+32.612945 s); 8-drone combo seed1 2799.536869 s | Extra 800 Iron investment did not pay back consistently; excludes only this ordering | From `8e6be61`: change Quartz3 to Q1→Ore_Boost1→Q4; 8-drone variant stacks early 12/8-drone |
| Early 12×12 / 8 drones / Mazes2 / Poly2 | seed1 actual 2947.285501 s (+134.812 s) | D1 actually raised 10000 Bone and paid Poly2, but funding, power refills, and subsequent mining made full run slower; does not rule out other Poly timings | [Actually-paid Poly2 combo](history/20261117_rejected_early12_eight_poly2_maze2.py) |
| 8-drone 12×12 + Quartz4 / Dynamite5 | 3-run mean 2922.254685 s (+198.149371 s) | Extra 800 Iron and 800 Quartz did not pay back; halving endgame boards alone is insufficient | Early 12/8-drone build buying Q4 after M8 with Dynamite target tier 5 |
| Pre-fund 7600 Gold Weird jointly, buy Trees3/Carrots4/Watering4 | 7-run mean 2700.565122 s vs. baseline 2739.852639 s; slower than 8-drone small-maze 2693.732687 s | No added gain over 8-drone small-maze and only 4/7 faster than baseline; did not replace adopted 4-drone build | On first 32000 Gold raise in 8-drone small-maze, also prep Weird for later gold & drone spawn; T3 then C4/W4 paid in full |
| Defer 8-drone purchase until after M6 | 7-run mean 2693.129490 s, only 5/7 faster than baseline; saved 46.723 s, paired SE 48.283 s | Insufficient to replace 8-drone small-maze; another early-8-drone/late-expand variant failed to unlock on seed6, invalidating batch | Current `ur_route_gold` + early P3/E6/Megafarm3; moving P3/E6 or all after M6, maze count capped by map capacity |
| 4-drone small-maze + Rice4 | First 7 runs mean 2587.129552 s; expanded 21 runs failed on seed8 (8 empty minesweeper searches), invalidating batch | Must keep failure; cannot treat 43:07 as valid score or blame rice shortage | [Rice 4 failure combo](history/20261117_rejected_small_maze_rice4_seed8_failure.py) |
| 4-drone small-maze, refill power to 500 per board when low | 7-run mean 2613.115326 s vs. 2617.122128 s (saved 4.007 s, paired SE 13.263 s) | Refills and random board variance yielded no distinguishable gain; retained adopted build | Current `ur_dynamite_stock` calling `ur_power_stock(500)` if Power<100 at board start; R4/M7 stacked variant seed1 2770.828130 s |
| Ore_Boost2, Jump, 12M-Dynamite Blast Drill | Excluded directly by mechanics/cost without simulating impossible representatives | Ore_Boost caps at tier 1; Jump disabled on leaderboard; drill cost vastly exceeds 20k Dynamite finish | Native UnlockSO, API, and leaderboard rules |
| Add 1-field Carrot prep + early power only | 7200 s session 3-run mean 3057.933735 s vs. 2991.607495 s | seed1 4-drone prefix earlier (1424.16 s vs. 1483.03 s), but full run 66.326 s slower; rejected without ruling out video fixed layout & path | [Prefix candidate](history/20261116_rejected_carrot_forecast_prefix.py) |
| Light Mining6/D3/B3 or M7/D3/B4 | Full 3941.048–4334.263 s and 4002.216 s | Lower tech cost did not offset slow mining, mushrooms, and extra minesweeper boards | [20261111_rejected_sim_72m14.263s_package_m6_d3_b3_funded.py](history/20261111_rejected_sim_72m14.263s_package_m6_d3_b3_funded.py) |
| Mining7/D4/B4 and mid-tier mineral levels | Merged-supply 3-seed 3309.435 s; Iron4/Quartz2 seed1 3249.595 s | Total cost of skipping 90 Quartz or 1 yield tier exceeded contemporaneous 3182.025 s | [20261111_rejected_sim_54m09.595s_balanced_ore_i4_q2.py](history/20261111_rejected_sim_54m09.595s_balanced_ore_i4_q2.py) |
| Single-drone early underground, Treasure Map Gold for drones | First 2 drones at 2068.51 s, full 4783.336 s; older early-underground failed to finish in 7000 s | Shorter surface prefix was clawed back by serial mining and gold farming; closes tested combo only | [20261111_rejected_sim_79m43.336s_minimal_treasure_light_ore_complete.py](history/20261111_rejected_sim_79m43.336s_minimal_treasure_light_ore_complete.py) |
| Unpowered infected early 4 drones / skip Polyculture | Full 3644.515 / 3750.546 s | Lack of power and delayed speed/yield still left 4 drones late at 1619.88 s; does not rule out powered early parallelism | [20261111_rejected_infected_lean.py](history/20261111_rejected_infected_lean.py) |
| Exclusive-column parallel iron mining, extra coal reserve | Iron variant 3503.526 s; coal reserve common 8-seed mean 3136.516 s | Phase coal prep saved ~27.5 s locally but terrain/supply and downstream costs clawed it back | [20261111_rejected_parallel_iron.py](history/20261111_rejected_parallel_iron.py) |
| Small mazes for all gold raises, mushroom layer checks 48/80 | Mid-game small maze 3-seed 3024.479 s vs. 3006.673 s; layer checks 8-seed 3142.196 / 3075.309 s | Neither improved individually; some combos had failing seeds (cannot drop bad samples to report mean) | [20261112_rejected_followup_under-seg80.py](history/20261112_rejected_followup_under-seg80.py) |
| Rice6 / Bamboo5 and halving rice reserve | 8-seed 3072.353 / 3147.393 s; halved-rice seed8 failed layer search | Upgrades did not pay back; reduced seed reserve failed full combo; retained co-production timing ledger | [20261112_rejected_followup_rice6-late.py](history/20261112_rejected_followup_rice6-late.py) |
| Reduced power throughout / endgame-only 300 | Former ran out of power mid-run; latter triggered another full refill batch | Must distinguish early workload from endgame balance; only endgame 500 gave full-run same-condition gain | [20261112_rejected_followup_power-late300.py](history/20261112_rejected_followup_power-late300.py) |
| Porting standard mushroom patch-route reuse | 8-seed 3052.779018 s vs. 3034.092696 s, only 3/8 faster | Full-tech local gain does not equal low-tech full-run gain; caching-only or other dispatches remain open | [20261112_rejected_followup_mushroom-route.py](history/20261112_rejected_followup_mushroom-route.py) |
| Porting full-featured bamboo script | Endgame 200k component 3-seed 87.543 s vs. current 63.877 s | 500M re-dispatch gain does not trigger at this target; screening and elevation changes add cost | [20261112_rejected_followup_bamboo-retained-stumps.py](history/20261112_rejected_followup_bamboo-retained-stumps.py) |
| Early Special_Soils, Treasure_Map3, Petrified_Pumpkins4 | Historical late-soil combo 6-seed 10172.228 s; other variants slower | Local 2× yield did not repay full-chain investment/visits; historical results cannot be extrapolated to current route | [Archive index](history/) (original log did not list standalone source) |
| Rice continuous same-field Clay search, 3-pass plant/harvest | 2026-11-15 common seeds 1/2/3 full mean 3028.405526312 s vs. parent 2991.607494878 s (+36.798 s) | Deep digging, growth, collapse, and supply in normal strata fully accounted for; dedicated rice-board gains did not transfer; closes this implementation | [Deep-rice module](history/20261115_rejected_reset_deep_rice.py), raw reports `under-rice-seed*.json` |
| Bamboo per-drone single-shaft loop, full 1st & 2nd flower screening | Early 200 target exhausted Rice with Bamboo 0 on seed1; endgame-only still exhausted Rice at 126605/200000 | Old 6112 rice reserve could not pay for full flower-node screening of 140 stalks; never inject virtual seeds or count early exit as complete | [Full-screen module](history/20261115_rejected_reset_closed_bamboo_full.py), raw reports `under-bamboo[-late]-seed1.json` |
| Bamboo closed loop screening 1st flower only, retaining stumps | Common 3-seed full mean 3045.906270510 s vs. 2991.607494878 s (+54.299 s) | Completed target; removing 2nd screening still did not improve full run; did not replace current source | [First-flower module](history/20261115_rejected_reset_closed_bamboo_first.py), raw reports `under-bamboo-first-seed*.json` |
| Late power reusing 4-drone petal production, skipping remaining tiers once target met | Common 3-seed full mean 3028.261093838 s vs. 2991.607494878 s (+36.654 s) | Power refill shortened locally without improving full run; real Carrot, water, growth, and downstream work all counted; unified clock not implemented | Rebuilt from `5f34716`: `ur_s_parallel_solar_reserve(size,target=0)` checks target per petal; `ur_power_stock` keeps real seed prep & clear then calls it instead of serial loop; original `under-power/lb_fastest_underground_reset.py` |

Original sources, full reports, and fingerprint indices for this batch were stored in `.codex/gemini-reset-maze-20261115/results.json` (raw materials cleaned on 2026-11-17). To rebuild the rice and bamboo modules, copy them as `deep_rice.py` and `closed_bamboo.py`, take the `5f34716` entry point, statically import `reset_rice_stock` or `reset_bamboo_stock` before `main`, and return their results from `ur_rice_stock` or `ur_bamboo_stock`. For the endgame-only bamboo variant, rename the original `ur_bamboo_stock` to `ur_bamboo_stock_original`, keep the original for `goal < 10000`, and call the module otherwise; the actual rice budget in `ur_need` stays unchanged. Archive and original path/SHA256 mappings are in [manifest](../history_manifest.json).

All 2026-11-15 full comparisons used the native zero-inventory reset scenario, identical seeds, and original targets (15 s wall limit per case, max 2 processes); all three new full-run variants completed normally with target met, intact state, valid efficiency, and all workers reclaimed. Because initial screening means regressed, no selective seed expansion or mixing with the old 8-seed mean was performed, nor was the valid 8-seed 3026.821846 s old candidate withdrawn. This closes only the tested low-tech combinations and does not rule out all same-field, closed-loop, or parallel-power constructions.

## Historical Official Versions

Ordered by initial commit date, with archived source code for each version. Full-run annotations retain their original reporting basis; early records with only filename timestamps and no category are marked as "version note" and not treated as official local scores.

| Date | Score (Live / Sim / Version Note) | Core Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 31535.109 s (build 26462009, 1-run official full stats; request 355). | Completed official live-game baselines for the remaining 10 underground boards | [20261106_v01_525m35.109s_87447cee.py](history/20261106_v01_525m35.109s_87447cee.py) |
| 2026-11-06 | 29133.641 s (build 26462009, 1-run official full stats; request 366). | Prepared supply tech and max speed earlier in underground reset | [20261106_v02_485m33.641s_5200e71b.py](history/20261106_v02_485m33.641s_5200e71b.py) |
| 2026-11-06 | 25147.408 s (build 26462009, 1-run official full stats; request 371). | Paid resources to upgrade Mining 8 to shorten endgame digging | [20261106_v03_419m07.408s_05774719.py](history/20261106_v03_419m07.408s_05774719.py) |
| 2026-11-06 | 22699.482 s (build 26462009, 1-run official full stats; request 391). | Invested earlier in coal/iron yield and reused minesweeper state | [20261106_v04_378m19.482s_34edeb18.py](history/20261106_v04_378m19.482s_34edeb18.py) |
| 2026-11-06 | 22108.401 s (build 26462009, 1-run official full stats; request 394). | Used public quartz distance localization with full prospecting cost accounted | [20261106_v05_368m28.401s_95e81154.py](history/20261106_v05_368m28.401s_95e81154.py) |
| 2026-11-07 | 18140.125 s (build 26462009, 1-run official full stats; request 401). | Reduced iron excavation via paid prospecting | [20261107_v06_302m20.125s_f9c155a2.py](history/20261107_v06_302m20.125s_f9c155a2.py) |
| 2026-11-07 | 16670.354 s (build 26462009, 1-run official full stats; request 404). | Cleared minesweeper cover layers on demand | [20261107_v07_277m50.354s_5167e0ae.py](history/20261107_v07_277m50.354s_5167e0ae.py) |
| 2026-11-07 | 15440.645 s (build 26462009, 1-run official full stats; request 411). | Upgraded Coal 3 after large field and Mining 5 | [20261107_v08_257m20.645s_20d5421c.py](history/20261107_v08_257m20.645s_20d5421c.py) |
| 2026-11-07 | 15255.250 s (build 26462009, 1-run official full stats; request 415). | Upgraded Rice 5 using pre-mined inventory | [20261107_v09_254m15.250s_9d317937.py](history/20261107_v09_254m15.250s_9d317937.py) |
| 2026-11-07 | 13559.391 s (build 26462009, 1-run official full stats; request 418). | Respawned after finishing initial coal batch | [20261107_v10_225m59.391s_b4d62610.py](history/20261107_v10_225m59.391s_b4d62610.py) |
| 2026-11-08 | 11912.122 s (local native-target 3-seed mean; power & incremental minesweeper version not live-verified). | Ported efficient underground feature/board structures and recorded sim evidence | [20261108_v11_198m32.122s_feca66ac.py](history/20261108_v11_198m32.122s_feca66ac.py) |
| 2026-11-10 | 11067.625 s (local native-target 3-seed mean; Expand5-after-Dynamite3 version not live-verified). | Pulled Expand 5 earlier into underground reset endgame | [20261110_v12_184m27.625s_59c3edc1.py](history/20261110_v12_184m27.625s_59c3edc1.py) |
| 2026-11-11 | 54:39.570 (2026-11-11 official 3 full runs, request 497); C# native-target 3-seed mean 3390.747 s. | Compressed underground reset under one hour | [20261111_v13_54m39.570s_05212f0a.py](history/20261111_v13_54m39.570s_05212f0a.py) |
| 2026-11-11 | Not obtained; C# native-target 3-seed mean 3182.025 s (2026-11-11, not live-verified). | Adjusted maze funding and mineral investment paths across both resets | [20261111_v14_53m02.025s_8ec59b43.py](history/20261111_v14_53m02.025s_8ec59b43.py) |
| 2026-11-12 | Not obtained; C# native-target 3-seed mean 3067.141 s (2026-11-12, not live-verified). | Retained polyculture zones by raw-material orders | [20261112_v15_51m07.141s_425a5024.py](history/20261112_v15_51m07.141s_425a5024.py) |
| 2026-11-12 | Not obtained; C# native-target 3-seed mean 3006.673 s (2026-11-12, not live-verified). | Ported persistent harvesting and partition reuse for reset boards | [20261112_v16_50m06.673s_5f25fe9a.py](history/20261112_v16_50m06.673s_5f25fe9a.py) |
| 2026-11-16 | Pre-change 7200 s session 3-run mean 2991.607495 s (not new live-game) | Froze old fixed prefix as common baseline for video mixed-planting & pathing | [Old fixed prefix](history/20261116_v17_sim_49m51.607s_3973de2.py) |
| 2026-11-17 | Video mixed-planting original 3-run mean 2724.105314 s; 7-run 2739.852639 s, failed on added seed8, 21-run mean invalid | Frozen baseline for small-maze gold-funding change, preserving failure scope | [`8e6be61` production source](history/20261117_v18_sim_45m24.105s_8e6be61.py) |
| 2026-11-17 | Live 43:21.273 (#4); local seed1..21 mean 43:41.735; 2026-11-21 random retest 19/20 failed (seed=1438323200) | 4-drone independent small-maze gold funding; still had `empty>=8` & `ur_d_open_ground` race | [`4ee5f51` production source](history/20261117_v19_sim_43m41.735s_4ee5f51.py) |
| 2026-11-25 | Live 36:43.926 (#4, 4 runs, request 575), random sim 36:31.994 (12 runs) | Continuous deep-probe minesweeper, stump-retaining watered bamboo, and 4-drone mining | [Release `5b9ac6d`](history/20261125_v20_sim_36m31.994s_5b9ac6d.py) |
| 2026-12-04 | Random sim 32:12.358 (12/12), seeds 1–6 paired savings 172.128 s | Ported `u9g@fa01a2a` surface production & 4-drone gold funding into underground tech chain | [Release `72793f4`](history/20261204_v21_sim_32m12.358s_72793f4.py) |
| 2026-12-05 | Random sim 31:27.252 (12/12), seeds 1–4 paired savings 28.973 s | Same-shaft quartz re-mining; hardness- and layer-aware blast descent | [Release `e2dba82`](history/20261205_v22_sim_31m27.252s_e2dba82.py) |
| 2026-12-06 | Random sim 30:19.157 (12/12), seeds 1–4 paired savings 17.899 s; 2026-12-13 live 30:09.286 (#3, 4 runs, request 631) | 8×8 8-drone purchase, dual-team mining, dynamic endgame partitioning by active drone count | [Archived v23 c64f64d](history/20261206_v23_30m09.286s_c64f64d.py) |
| 2026-12-16 | Random sim **20:04.596** (12/12, SD 29.009 s), fixed seeds 1–4 mean **19:50.413** (4/4 faster vs v23, **−635.690 s**) | 16-drone + 12×12 + Mazes 3 prefix + 16-drone Ordered-Ring Domino Jackhammer + 1-tick dynamic `set_world_size(8/12)` + horizontal `z = -48` `2×2` quartz station | [Archived v24 5c5da06](history/20261216_v24_20m04.596s_5c5da06.py) |
| 2026-12-16 | Random sim **19:33.443** (12/12, SD 27.845 s), fixed seeds 1–4 mean **19:10.265** (4/4 faster vs v24, **−40.148 s**, **−645.714 s** vs v23) | Lean 16d surface prefix (drops F3/C6/P5) + free in-maze `7,600 Gold` banking + parallel crater-sweep Iron / pre-fueled right-sized algebraic Quartz / 6-well Rice / single-launch Mushrooms / `-224/-460` capped Dynamite | [Current execution script](../../scripts/lb_fastest_underground_reset.py) |

### 2026-11-25 Additional Eliminations and Comparisons

| Attempted Approach | Live / Sim Performance | Reason & Scope | Rebuild Basis |
| --- | --- | --- | --- |
| Skip `Ore_Boost 1` (`ur_v3b`) | seed1..6 mean `36:28.018` (**+60.7s** slower than keeping `Ore_Boost 1` at `35:27.359`, 6/6 slower) | `Ore_Boost 1` speedup on subsequent 400+ Quartz and Iron vastly outweighs its cost; retained and moved before `Quartz 3` | `.codex/tests/reset/build_ur_v3.py` |
| 4 drones each calling `prospect_iron()` in 2-column strips (`ur_v1`) | 400 Iron took ~147s with repeated 96-coal re-mining; 4-drone full trench grids (`trench48/64`) took 142s/192s | Narrow-strip prospecting went out of bounds and wasted coal; host prospecting + 4-drone adjacent-column digging took only **51.7s** | `.codex/tests/reset/probe_iron.py` |
| Unbounded per-step layer span (`covers < 700`, `ur_v2`) vs. global short cap (`covers < 256`, `ur_v3a`) | `covers < 700` spent ~100s on a 678-layer void; `covers < 256` frequently cleared `-430` deep strata | Switched to adaptive cap: shallow `224` / deep (`z <= -250`) `420` (`ur_v4` seed1..6 `35:10.521`) | `.codex/tests/reset/build_ur_v4.py` |

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Enumerate upgrade subsets meeting additional requirements. Compare inventory, crews, depth, bamboo and minefield states for dominance. Vary expansion, drone count, descent and overlapping production. Include regeneration and restart tails.
