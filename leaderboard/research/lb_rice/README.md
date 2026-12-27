# Rice · Multi-Drone (`lb_rice`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_rice` · `Core:c40433ef7f29` · **rice ≥ 2,000,000** · No single-drone restriction · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=46.516 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#rice-proof) |
| L0.2 | Proved | [Necessary time](#rice-proof) ≥46.516 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** At least 15625 plants. Two clay levels allow at most 2048 plants per full generation segment, requiring 8 segments or 16 using only the first level. Collapse can expose neighbors. Clear preserves water but removes workers, resizing keeps states. The 46.280-second water bound beats raw planting and harvest capacity. Compare wet-cell reuse, second layers and shallow resets.

Evidence · WorldFeatures 686–701 · World 4932–4968 · Farm 1688–1725,1854–1922. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Price the slowest row.** In seconds let R be redeployment, A first planting, B harvest with replanting, C final harvest and T growth. With uniform same-direction passes and B>A>C, one layer takes R+A+max(C,T), two take R+max(A,T)+B+max(C,T). For T>A reuse wins against two resets when B<R+2A. At R=1, A=3.9, B=5.66, C=2.11, dry T=7.2 gives 12.10 versus 21.06 s per map, wet T=2 gives 7.01 versus 12.67 s. Water and collapse skew remain open. Seven double maps leave 1289 plants. On the last map replant nine cells on nine rows and eight on 23 rows before harvesting the rest of the first 1024. Correct infection losses from net stock.

**Internal comparison (104.107 s simulated reference).** Eight maps allow 13.01 s each, only 0.34 s beyond the wet model. Recover startup costs through truncation or overlapping deployment.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [WorldFeatures.cs L686](../../../local_simulator/headless/Native/WorldFeatures.cs#L686) · [World.cs L1282,1322](../../../local_simulator/headless/Native/World.cs#L1282) · [Farm.cs L591,1854](../../../local_simulator/headless/Native/Farm.cs#L591) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig enabled, plant enabled · generation inputs ClayFeature (1, 16) · [Shared rules](../README.md#resource-board-premises)

Rice requires clay. Planting makes a terrace and maturity makes it dry. Till requests soil and cannot be assumed to restore clay. Track ground, depth, water and maturity separately.

15,625 full harvests meet the goal exactly. Any half yield adds demand. Reverse adjacent digging and maturation events and check collapse, water and clay availability. Use this pair to decide whether staggered and column schedules can share a state.

Source lines · WorldFeatures 686–701 · Farm 558–585,591–613 · Execution 1570–1574

**Conditional check.** 15,625 plants on at most 1,024 coordinates force at least 16 plantings on one coordinate. A cap of 15 leaves 265 plants or 33,920 rice missing. Account for them across depth changes or resets.

#### Rice proof

**L0.1 · Astra, 2026-12-27.** Use the header build and [session rules](../README.md#resource-board-premises). Register ε=0.001 s for global stopping at submission resolution. Starting rice is zero. Only the rice entity drops rice. It has no seed cost, swap or companion. Clay and terraces give no boost. Level 8 yields 1×2⁷=128 or 64 infected. Occupied or unsuitable cells reject planting. Early harvest destroys without credit. Empty harvest, till, collapse, digging and reset pay no rice. Spending increases demand. Successful planting and harvesting cost 200 operations each, with credit before cooldown. See EntitySO.rice, UnlockSO.rice, GroundSO.dry_rice_terrace, World 842, 912, 1287, 1384–1413, Farm 520–540, 558–614, 1020–1040 and Execution 1525–1556.

World 4932–4968 samples column depth via chunk noise. Failed placement and collapse can remove capacity. World 1516–1525 samples growth on restart. Farm 1674–1725 applies random decay every 0.1 s and retains cell water across clearing while removing plants. Use observed ground, depth, inventory, water, maturity and action returns without hidden layers, future draws or shared locals. Canceled workers retain only posted credits. Timers win ties. Check final stock after all workers exit. Shortfall, cancellation or code overflow invalidates the session. Infinite retries cannot score. Include the last round at 7200 s and retain seed dependence.

**L0.2.** Each round needs at least 15625 plants. At most one plant occupies each cell. Ignore evaporation and redistribute water freely. At t seconds water is at most 6.4t and growth rate at most 1024+25.6t. Grant one plant per fertilizer and 4.799 s per remaining plant (6×0.8 less timing slack). Then 4.799(15625−0.8t)≤1024t+12.8t² with positive root 46.280201 s before saturation at 160 s. Clearing, loss, shrinking and spawning cannot increase cumulative water. See Farm 676, 982–983 and World 1282, 1359. Grant 32 drones at time zero. In a half-open 0.032921 s window each can plant at most once. A replacement starts after 200 operations (Execution 1546–1556, 1917–1942). Clearing discards plants and resizing adds no workers. Initial power cannot run out during this opening second. A standard cooldown takes at least 0.032922 s. Window j from 1 has at most 32j plants. Deduct 0.032921×Σ(1024−32j)=522.522112 tile-seconds from base supply over 32 windows, leaving water untouched. The original root exceeds this interval. The corrected root is 46.5160357 s. [Calculation](../../../local_simulator/bounds/benchmark_bounds.py#L33). The bound holds per round. Conversion of the mean to 100 ns ticks loses at most 150 ns before millisecond truncation at this threshold. Thus L=46.516 s. U, Δ and T remain open. Only L0.3 may proceed.

### Existing implementation and observations

The [current script](../../scripts/lb_rice.py) achieves a local vanilla random 100-run mean of **1:44.107**, with 29 runs below 1:44.000. Paired against the [previous version](history/20261214_v06_1m44.390s_6e1f964.py) on fixed seeds 1–200, it is faster on 195 runs, saving **0.309 seconds** on average.

The official live-game record is **1:44.107 (Steam #1)**, from the 70-run full-statistics run of request `645` on 2026-12-14 (range `1:43.653–1:44.904`, wall clock `356s`, zero log errors; the preceding first session request `644` also surpassed the previous #1 `1:44.397` with `1:44.111`, for a cumulative speedup of **0.372 seconds** over the previous live-game record `1:44.479`).

Each group of four drones first digs a shared shaft in the second column of its four-column group, then fans out back to its respective columns. In the first band, each drone digs at most four times, stopping shared digging once depth reaches 13 layers. During band transitions, the four drones exit shared digging sequentially 0–3 layers before the next band's starting depth, then each individually locates Clay before planting. When rice matures, the ground has already turned into dry terrace, so in B0–B6 drones dig down directly after successfully harvesting the first crop. Every band confirms exposed Clay before replanting. The final band additionally checks dry terrace and remaining yield.

On the first 3 band transitions, drones loop back to the shaft after harvesting the first 16, 18, and 20 rows of the second crop respectively, pre-planting up to 10, 10, and 8 rows of the next band. On the first two transitions, the closer a drone gets to the old rice, the stricter the pre-digging depth limit becomes. When deep Clay is encountered, the drone records the stop-dig row and fills in the remaining rows after finishing the old band. Starting from B3, drones finish both crops before transitioning to the next band.

In the final band, each column first harvests and replants the first three rows, then reads the global rice count. Estimating the deficit from 29 remaining first-crop rows at 4,096 rice per row, it adds a 60-plant margin and floors the result to determine the total number of rows to replant in that column, clamped to a minimum of 7 rows and a maximum of 32 rows. Faster columns read a lower inventory earlier and typically plant a few extra rows. Slower columns read an inventory that already includes harvests from faster columns; the 7-row floor reduces the risk of underestimating the deficit and having to open another band. The script exits once global rice reaches 2,000,000.

Each column moves northward from row 0. Because harvesting the first crop also involves digging and replanting, the second crop in later rows has the shortest growth window. The table below lists the water-level thresholds for proactive post-planting watering; inventory is checked only when water is below the threshold.

| Band | First Crop | Replant |
| --- | --- | --- |
| B0 | Water only while waiting for maturity | Water only while waiting for maturity |
| B1–B2 | 0.15; B1 starts at 20 seconds | Same as first crop |
| B3 | 0.15 | 0.30 from row 23 onward; 0.15 before that |
| B4–B6 | 0.30 for the first 6 rows; 0.15 for the rest | 0.15 for rows 0–21; 0.30 for rows 22–25; 0.31, 0.33, and 0.36 for rows 26, 27, and 28 respectively; 0.46 for rows 29–31 |
| B7+ | 0.30 for the first 10 rows only | 0.29 for rows 0–3; 0.35 for rows 4–6; 0.42 from row 7 onward |

Water-drawing priority is divided into eight tiers via `(col + row) % 32 // 4`, with an extra three-tank buffer reserved per tier. While waiting for maturity, the first 18 rows water only below 0.40, while the last 14 rows relax the threshold to 0.65. During final-band replanting, drones use two tanks at once if inventory reaches 64 tanks; otherwise they re-read inventory before drawing one tank and raise the buffer to four tanks.

Vanilla build `26732695` syntax validation passed. All groups in the table below completed the target with zero failures, zero warnings, and zero dropped output. The stress test includes seeds 1–24 used for fixed pairing.

| Sample | Mean (s) | Paired Diff or Distribution (s) | Wall Clock (s) |
| --- | ---: | --- | ---: |
| [Fixed seeds 1–24](../../../.codex/tmp/l1-rice-multi/r3/pairs24.json) | `104.396 → 104.061` | `24/24` faster, mean diff `−0.335`, 95% t-CI `[−0.392, −0.278]` | `17.96 → 18.76` |
| [Fixed seeds 1–100](../../../.codex/tmp/l1-rice-multi/r3/pairs100.json) | `104.430 → 104.116` | `98/100` faster, mean diff `−0.314`, 95% t-CI `[−0.348, −0.279]` | `70.36 → 72.12` |
| [Holdout seeds 101–150](../../../.codex/tmp/l1-rice-multi/r3/pairs50.json) | `104.412 → 104.106` | `49/50` faster, mean diff `−0.306`, 95% t-CI `[−0.358, −0.254]` | `36.71 → 38.61` |
| [Fresh seeds 151–200 (first use after fix)](../../../.codex/tmp/l1-rice-multi/r3/pairsfresh.json) | `104.410 → 104.109` | `48/50` faster, mean diff `−0.301`, 95% t-CI `[−0.348, −0.254]` | `35.43 → 42.27` |
| [Game random 30 runs](../../../.codex/tmp/l1-rice-multi/r3/random30.json) | `104.179` | SD `0.154`, SE `0.028`, 95% t-CI `[104.121, 104.236]`, range `103.827–104.535` | `22.33` |
| [Independent game random 100 runs](../../../.codex/tmp/l1-rice-multi/r3/random100.json) | `104.107` | SD `0.220`, SE `0.022`, 95% t-CI `[104.063, 104.150]`, range `103.575–104.649` | `77.84` |

Both random samples used `game_leaderboard_random`. Because the 30-run mean was higher than the fixed-seed paired results, an additional 100-run sample was run, and its mean was used to update the summary table. The [deduplicated 200-fixed-seed summary](../../../.codex/tmp/l1-rice-multi/r3/summary.json) has a mean of `104.112` seconds, with a 95% t-CI on the paired difference of `[−0.333, −0.284]` seconds. Seeds 44, 69, 132, 184, and 189 were slower than the previous version, with a maximum regression of `0.241` seconds.

[Step-by-step pairing](../../../.codex/tmp/l1-rice-multi/r3/steps24.json) uses the same seeds 1–24. Lowering the final-band replant watering threshold and deferring the deficit estimate saved `0.183` seconds on average. Shortening the high-threshold watering zone on B4–B6 first crops saved another `0.056` seconds, and tiered replant watering on rows 26–28 plus simplifying the deficit calculation saved another `0.104` seconds. Adding the 7-row floor added `0.009` seconds on average. Each delta was measured in the order above.

[Generator](lb_rice.py) · [Recipe](lb_rice.codegen.json) · [Vanilla Syntax](../../../.codex/tmp/l1-rice-multi/r3/syntax.json) · [Two-Stage Screening](../../../.codex/tmp/l1-rice-multi/r3/floor/fast_screen_summary.json) · [100-Seed Details](../../../.codex/tmp/l1-rice-multi/r3/stress100.json) · [Progress Summary](../../leaderboard_progress.md)

Run `python leaderboard/research/generate.py leaderboard/research/lb_rice/lb_rice.codegen.json` from the repository root to generate the script. Passing `--check` to the same command verifies the source, generator, and recipe fingerprints.

## Eliminated and Unused Approaches

**2026-12-28** · First-return waits in rows 0 and 1 averaged 1.185 and 0.631 s. Each took 32 buckets and carried moisture of 0.218 and 0.221 into the next band, which had no first-crop waits there. Against 104.030 s on Rust seeds 1 and 2, watering late columns in row 0, watering both rows and revisiting three rows while waiting lost 0.291, 0.270 and 0.217 s. Generation and C# syntax passed. Screening stopped after 1.11, 1.12 and 1.14 wall seconds. No new trace isolates evaporation. The 103.3 s target remains open.

**2026-12-28** · **Delayed harvest alone does not explain two seconds.** In the 103.821 s run in `.codex/tests/attack/lb_rice/ledger_table.txt`, mean second-crop waits summed over rows 12–15 were 0.584, 0.074 and 0.007 s for the first three bands. Filling just those waits with digging saves 0.665 s in the mean ledger if other costs stay fixed. An extra 32 moves cost 1.054 s. This does not bound the slowest worker. Cave-ins can also propagate to adjacent columns under Farm 1854–1922. First-crop waits total 1.816 s in the first two rows of band zero and 1.775 s across band one. Check the later water cost before shifting supply forward.

**2026-12-28** · Seven full bands yield 14336 plants, leaving 1289. The last first layer holds at most 1024, so at least 265 plants still need a second layer. Rows 12–15 of the first band’s second crop account for 0.584 s of mean waiting per drone in .codex/tests/attack/lb_rice/ledger_table.txt. Deferring unripe plants to the second northbound pass requires neighboring columns to respect the row-12 digging limit against cave-ins (Farm 1854–1922). Allowing 0.02 s for checks, 0.19 for revisits and 0.14 for late ripening leaves a projected 0.234 s. Untested.

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Final-band floor of only 3 rows, or reserving 2 rows directly before first-crop harvest | The 3-row variant harvested `1,999,360` rice on seed 69, falling 5 plants short and opening an extra band at `108.717`s. The 7-row variant finished the same seed in `104.386`s. The 2-row-margin variant took `108.439`s on seed 3 | When column arrival spread is large, slow columns underestimate replant needs. The 7-row floor bounds this bias | [3-row stress test](../../../.codex/tmp/l1-rice-multi/r3/first/stress100.json) · [7-row retest](../../../.codex/tmp/l1-rice-multi/r3/fixed69.json) · [2-row margin](../../../.codex/tmp/l1-rice-multi/r3/quota/fast_screen_summary.json) |
| Watering the first two rows during B0 first planting, or watering rows 5–14 first during replanting | Slower than `6e1f964` by `0.219`s and `0.588`s on 2 seeds respectively; restricting repeat watering on the first two rows was still `0.193`s slower | On full-run timing, water available at first planting is insufficient to cover all 32 columns | [First band & polling](../../../.codex/tmp/l1-rice-multi/r3/early/fast_screen_summary.json) |
| Raising B2 first-planting threshold to 0.30 from row 24 onward, or raising B3 replant to 0.30 from row 19 onward and the last three rows to 0.46 | Slower than `6e1f964` by `0.501`s and `5.623`s on 2 seeds respectively | On seed 1 of the previous version, the last four rows of B2 first planting had only ~11 tanks left on average; the 207 tanks at the end of B2 include water generated later | [Watering screen](../../../.codex/tmp/l1-rice-multi/r3/water/fast_screen_summary.json) · [Per-row ledger](../../../.codex/tmp/l1-rice-multi/r2/formal_ledger.json) |
| Shortening polling, staggered shaft exit in the first band, or order-preserving foldback on the third transition | On 2 seeds, `range(4)` and `range(6)` polling were `0.401`s and `0.207`s slower, staggered shaft exit was `0.365`s slower, and the fastest order-preserving foldback combo was `0.145`s slower | Kept plant-presence checks, original shaft depths, and three full-loop interleaves. After an adjacent column's deep dig causes a cave-in, polling maturity alone in place waits forever | [Polling & shaft exit](../../../.codex/tmp/l1-rice-multi/r3/early/fast_screen_summary.json) · [Foldback & guardrails](../../../.codex/tmp/l1-rice-multi/r3/fold/fast_screen_summary.json) |
| Dual-column 16+16 staggered layering | 2-seed single-column mean `104.219`s. Cutting in at B4, B5, and B6 took `122.390`s, `118.055`s, and `114.058`s respectively, all stopped at 2 seeds | Paired drones offset by 16 rows following A1, A2, B1, A3, B2, B3, prioritizing column A watering before B5/B6 cut-in. The last replanted plant in the trailing column is revisited in ~`1.054`s, whereas a slow fully watered plant needs `1.440`s. The final band reverts to per-column replanting | [Dual-column pairing](../../../.codex/tmp/l1-rice-multi/r2/dual_pairs.json) · [Window estimate](../../../.codex/tmp/l1-rice-multi/r2/pair_l1.json) |
| Proactive watering on rows 14–15 or 13–15 during B0 replanting; prioritizing the first half of the column in B1 | B0 variants were `0.209`s and `0.436`s slower on 2 seeds. Stacking the B1 adjustment was `0.148`s slower on 6 seeds | Water remaining at the end of B0 includes water generated after replanting. Concentrated early water use crowds out subsequent dry tiles | [First-band fast screen](../../../.codex/tmp/l1-rice-multi/r2/water/fast_screen_summary.json) · [Combined recheck](../../../.codex/tmp/l1-rice-multi/r2/turn/fast_screen_summary.json) |
| Removing B2 interleaving and watering the last four rows, or switching to reverse short foldback | On 6 seeds, `0.322`s and `0.147`s slower respectively than standard interleaving with the same watering | Walking backward hits the most recently replanted rice first. Short foldbacks on B0 and B1 also failed to beat full-loop versions with the same watering | [Cut interleaving](../../../.codex/tmp/l1-rice-multi/r2/cut/fast_screen_summary.json) · [Foldback](../../../.codex/tmp/l1-rice-multi/r2/route/fast_screen_summary.json) |
| Far-shaft-first spawning, reducing plant checks in polling, or stopping replanting plant-by-plant by global rice count | Far-shaft-first was `0.019`s slower on 6 seeds; reducing checks was `0.298`s slower on 2 seeds. Dynamic replanting with a 48-plant margin was `0.013`s slower on 6 seeds | Each compared against its respective pre-change candidate. Adjacent deep digs clear unharvested rice, so plant-presence checks while waiting for maturity must be kept. Starting partial B1 watering 1 second earlier triggered final-band water-shortage warnings on seed 3 | [Spawn tree](../../../.codex/tmp/l1-rice-multi/r2/turn/fast_screen_summary.json) · [Polling](../../../.codex/tmp/l1-rice-multi/r2/tail/fast_screen_summary.json) · [Water shortage](../../../.codex/tmp/l1-rice-multi/r2/trim/fast_screen_summary.json) |
| Replanting only 10 rows in B0, or splitting skipped rows across B0 and B1 | `7.065`s and `6.653`s slower on 2 seeds respectively | Opening shafts in place after finishing the first band did not save enough turnaround time to offset subsequent waiting and final-band replanting | [First-band shift](../../../.codex/tmp/l1-rice-multi/astra_s1/fast_screen_summary.json) |
| 8-drone shared shaft, adjacent 1-layer slope tilling, or late-game 24+8 staggered layering | `0.590`s, `0.409`s, and `7.328`s slower on 2 seeds respectively | 8-drone fan-out has longer travel distance. Adjacent-slope coordination adds queries and waiting. Staggered layering actually walks 97 steps per band and involves cross-group handoffs | [Shared shaft & tilling](../../../.codex/tmp/l1-rice-multi/astra_tech/fast_screen_summary.json) · [Staggered layering](../../../.codex/tmp/l1-rice-multi/astra_tiles/fast_screen_summary.json) |
| Early concentrated watering in B0, watering B2 tail rows, or fixed final-band replant quota | None sped up on 2 seeds. Watering B2 tail rows was `0.977`s slower | B2 interleaving saved `0.135`s on 6 seeds, whereas extending it to B3 was `0.286`s slower on 2 seeds | [Per-band fast screen](../../../.codex/tmp/l1-rice-multi/astra_bands/fast_screen_summary.json) · [B3 recheck](../../../.codex/tmp/l1-rice-multi/astra_last/fast_screen_summary.json) |
| Unified water-drawing threshold, forced waiting for slow columns, or fertilizing tail rows | Unified threshold hit two inventory shortages on seed 2. Waiting for slow columns was `0.485–1.723`s slower; fertilizing was `0.142–0.182`s slower | Kept 8-tier water drawing and verifying both maturity and plant presence before harvesting | [Watering](../../../.codex/tmp/l1-rice-multi/astra_rank/fast_screen_summary.json) · [Wait for slow columns](../../../.codex/tmp/l1-rice-multi/astra_sync/fast_screen_summary.json) · [Fertilizing](../../../.codex/tmp/l1-rice-multi/astra_coverage/fast_screen_summary.json) |
| Legacy per-column ring-revisit representative | First seed 177.702092s vs. 172.585519s at the time | This representative only used the first band, and frequent revisits broke same-band two-layer growth overlap; does not rule out deeper Clay bands | [20261107_rejected_efficiency_ring.py](history/20261107_rejected_efficiency_ring.py) |
| Single crop per band for all drones, plus testing digging one extra layer every other tile | Both variants hit the 150 game-second cap on seed 1 and aborted early in Stage 1 | Each band requires crossing ~16 layers to open a new field; after losing an entire crop's yield, digging fewer dry terraces cannot make up the time | [Single-crop screen](../../../.codex/tmp/rice-v2/screen-ladder/fast_screen_summary.json) |
| Raising water cap by band, or allocating per-column watering quotas | Tiered-cap variant was `7.062–14.594`s slower in Stage 1. Closest independent-quota result was still `1.110`s slower than baseline | One tank per tile across 32×32 already takes 1,024 tanks; early water supply cannot cover the whole field. Reserving water promptly for immature dry tiles is more effective | [Tiered watering](../../../.codex/tmp/rice-v2/screen-ladder/fast_screen_summary.json) · [Per-column quota](../../../.codex/tmp/rice-v2/screen-quota-block/fast_screen_summary.json) |
| Tilling dry terrace down-slope and waiting for adjacent dig to trigger cave-in | Tilling fast screen was `0.724–1.495`s slower | Tilling turns terrace into cave-in-prone soil, but requires waiting for the scheduled adjacent dig to occur. Slope checks, waiting, and backtracking in candidates outweighed the dig savings | [Adjacent-slope initial screen](../../../.codex/tmp/rice-v2/screen-water-cave/fast_screen_summary.json) · [Adjacent-slope retest](../../../.codex/tmp/rice-v2/screen-stage-water/fast_screen_summary.json) |
| Removing or shortening interleaving on the first two bands | Removing interleaving was `1.812`s slower; keeping only the first band was `1.251`s slower; changing column start positions or foldbacks also failed fast screening | Clearing the current band before planting the next lengthens early maturity waits; streaming deep digs immediately after each tile harvest lets cave-ins catch nearby plants | [Interleaving screen](../../../.codex/tmp/rice-v2/screen-guard/fast_screen_summary.json) · [Offset screen](../../../.codex/tmp/rice-v2/screen-motion/fast_screen_summary.json) · [Streaming screen](../../../.codex/tmp/rice-v2/screen-rolling/fast_screen_summary.json) |
| 1t busy-polling for maturity | Old representative hit statement budget | Excessive wasted query density; bounded waits still retain actual maturity confirmation | [20261106_rejected_first_wait.py](history/20261106_rejected_first_wait.py) |

## Historical Official Versions

The table below is ordered by first commit date, and archives include the source code from that time. Full-run comments preserve their original reporting basis; early records with only a filename timestamp and no category specified are labeled "version note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | Not obtained (first underground rice version, no official full statistics yet). | Added single- and multi-drone per-column rice harvesting strategies and validation records | [20261106_v01_c3db5616.py](history/20261106_v01_c3db5616.py) |
| 2026-11-06 | 172.606s (build 26462009, 42-run official full statistics; request 344). | Upper/lower-layer rice pipelining with recorded full live-game improvement | [20261106_v02_2m52.606s_325dced2.py](history/20261106_v02_2m52.606s_325dced2.py) |
| 2026-11-16 | Live `1:49.951` (66 runs, request `534`), historical 120-run sim mean `1:49.998`. | `5f34716` probed deeper along the same field, interleaved the first two bands, and replanted by deficit. Historical 3-seed comparison dropped from `111.758` to `109.905` seconds. `b4a0f91` only updated the generation source path. | [20261116_v03_1m49.951s_5f34716.py](history/20261116_v03_1m49.951s_5f34716.py) |
| 2026-12-13 | Local random 30 runs `1:49.930`, fixed 24 runs `1:49.920`. | `c7783cb` used full-row inventory as the watering threshold, harvesting 18 rows then pre-planting 6 rows on the first two bands. | [20261213_v04_1m49.930s_c7783cb.py](history/20261213_v04_1m49.930s_c7783cb.py) |
| 2026-12-14 | Local random 30 runs `1:46.013`, fixed 24 runs `1:46.041`. | `f466c30` introduced 4-drone shared shafts, 8-tier water drawing, first three interleaved band transitions, and pre-digging depth caps. | [20261214_v05_1m46.013s_f466c30.py](history/20261214_v05_1m46.013s_f466c30.py) |
| 2026-12-14 | Live `1:44.479` (69 runs, request `642`, Steam #2), local random 30 runs `1:44.390`, fixed 24 runs `1:44.396`. | `6e1f964` segmented watering by revisit time, watered only the first 10 rows on final-band first planting, and estimated replant count before first harvest with a 3-row reserve. | [20261214_v06_1m44.390s_6e1f964.py](history/20261214_v06_1m44.390s_6e1f964.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

[Official release seed 1](../../../.codex/tmp/l1-rice-multi/r3/formal_ledger.json) took `103.821` seconds, with a simulation wall clock of `6.05` seconds including hot-spots and action tracing. End times in the table below reflect the last harvest of each band across the entire field, and the finish time for the final band. Because bands overlap during interleaving, per-band work time is amortized across 32 drones. Maturity wait is measured from the first immature check until harvest, excluding watering actions in between.

| Band | End Time (s) | Amortized Work Time (s) | First-Crop Maturity Wait (s) | Second-Crop Maturity Wait (s) | Dig Count | Harvested Plants | Ending Water (tanks) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B0 | 19.738 | 17.981 | 2.727 | 2.213 | 2,208 | 2,048 | 87 |
| B1 | 36.892 | 16.497 | 1.775 | 1.590 | 2,096 | 2,043 | 26 |
| B2 | 49.477 | 12.952 | 0.273 | 0.046 | 2,016 | 2,047 | 207 |
| B3 | 60.491 | 12.286 | 0.058 | 0.199 | 1,999 | 2,048 | 6 |
| B4 | 73.274 | 12.434 | 0.305 | 0.380 | 2,015 | 2,048 | 7 |
| B5 | 84.814 | 12.071 | 0.087 | 0.220 | 2,096 | 2,048 | 5 |
| B6 | 96.797 | 11.834 | 0.008 | 0.083 | 2,117 | 2,048 | 77 |
| B7 | 103.821 | 7.767 | 0.010 | 0.035 | 1,343 | 1,295 | 62 |

Compared with the [previous version on the same seed](../../../.codex/tmp/l1-rice-multi/r2/formal_ledger.json), total second-crop wait on rows 26–28 of B6 dropped from `0.121` to `0.027` seconds. Excess plants planted in the final band dropped from 42 to 28, yielding exactly 2,000,000 rice. B0 and B1 combined account for `8.305` seconds of maturity wait—83% of the `10.009` seconds total wait. Next steps can group columns by their B2 entry time, inspect lost plants and dry-tile distribution during first-band interleaving, and prioritize narrowing the arrival time spread of slow columns reaching the final band.

Reconstructed from each tile's last water-level reading, added water, and expected evaporation in the single-column version, the [mean water levels of even columns at the end of B4 and B5](../../../.codex/tmp/l1-rice-multi/r2/levels.json) are approximately `0.333` and `0.365`. Based on per-row revisit windows for 16-row staggered layering, merely covering slow plants in the first crop of even columns would require an extra `806` and `734` tanks of water. Any new routing must lengthen the second-crop revisit window of trailing columns while reducing concentrated water usage in leading columns.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

At least 15,625 plants. Compare columns, staggered fronts and grouped resets. Bound water availability over time, safe neighboring depths and last-column completion. Count overlapping waits and digging only on the critical path.
