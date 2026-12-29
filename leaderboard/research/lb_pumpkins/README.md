# Pumpkins — Multi-Drone (`lb_pumpkins`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_pumpkins` · `Core:c40433ef7f29` · **pumpkin ≥ 200,000,000** · No single-drone restriction · Full unlocks · Starting stock carrot=1000000000, power=1000000000

**v18 passed streamlined local verification.** T=345.500 s, L=67.160 s, ε=0.001 s.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥67.160 s |
| L0.3 | Proved | T=345.500 [Routes](#independent-route-comparison) [v18](#v18-exact-decay-integral-and-east-seam-patrol) |
| L1 | Proved | [v18](#v18-exact-decay-integral-and-east-seam-patrol) Seam patrol and water/fert retune |
| L2 | Proved | [v18](#v18-exact-decay-integral-and-east-seam-patrol) 8/8 |
| L3 | Proved | [v18](#v18-exact-decay-integral-and-east-seam-patrol) Rust 8/8 + C# s1 |
| L4 | Open | Live run pending authorization |

**Premise review · open.** Allow mixed sizes. In units of 512 use D(0)=0 and D(r)=minₛ[s²+1+D(max(0,r−s²min(s,6)))] for s=1…32, ignoring deaths and travel. For r=390625 the minimum is 65169 actions (61 of size 32, two 30 and one 29), versus 65174 capped at 31. With independent retries to success, replace the plant charge by 1.25s² for 81445.25 expected actions. Compare overwrite routes, partial harvests and batch transitions. Restart and scheduling remain open.

Evidence · World 1921–1958,2067–2088 · Farm 593. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Reject 25 isolated width-6 plots.** Five plots plus gaps need 34 cells per axis. Without gaps World 2110–2158 permits unintended merges. Width 32 needs 64 rounds, versus 68 for 31 with a signaling row. The latter must average below 94.12% of full-field cycle time. Independent death tails give 5.165 versus 5.125 rounds to last success, insufficient alone. Grass signals need stable yield. After 63 full fields, widths 23 and 8 separated by one cell supply the last 593 cells.

**Internal comparison (350.916 s simulated reference).** The two wave counts allow 166.55 and 156.75 critical actions per wave. Separate signaling benefits from a shorter row.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L1921,1954,2172](../../../local_simulator/headless/Native/World.cs#L1921) · [Farm.cs L591](../../../local_simulator/headless/Native/Farm.cs#L591) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

A planting spends 512 carrots. Death is drawn at maturation and dead plants can be overwritten. Retain merged rectangles and infection bits, not just live count. Remove only the harvested square.

At the healthy cap, 65,105 cells are required, equivalent to 64 rounded-up fields. Enumerate both orders of repairs around a 2×2 seam and resulting larger merges. Check immediate versus delayed harvest output. This count does not impose 64 barriers.

Source lines · World 1921–1964,2172 · Farm 591–613

**Conditional check.** A 3×3 square yields half as much per cell as a 6×6 square. Splitting one healthy 6×6 into four early 3×3 harvests reduces gross output from 110,592 to 55,296. Include replacement demand.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Each seed costs 512 carrots. Death is drawn at maturity and pays nothing. Only the actual removed square pays (World 1921–1964, 2067–2088, 2110–2158). Infection only reduces yield. Digging is disabled so petrified pumpkins are excluded. Use D(r) above without deaths or expected retry charges. Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 65169 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. Half-open 200-operation windows permit one submission per slot. Replacement costs a spawn delay. Clearing destroys siblings and costs another window. Even granting free forks the first five windows hold at most 1+2+4+8+16 submissions, then 32 each. Waive the last window. At 164610 ns per operation, 408000 ticks give L=67.160 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

#### v18 Exact decay integral and East-seam patrol

On 2026-12-30, upgraded to **v18 (exact 0.1 s water-decay integral `BOUND_DT` + full 6/7/8 lane-switching & full `bounds` + race-free owner East-seam patrol + `active==2` fast path + 335 s target poll & matched water/fertilizer)**: six stacked upgrades — (1) piecewise 0.1 s water-decay integral `0.99**(i+2)` for `BOUND_DT` replacing the conservative end-of-interval floor (`~1.1 s` alone); (2) `lane_sizes=(6, 7, 8)` with all-tile Pass-1 `bounds`, removing `target in bounds` checks in `finish()`; (3) race-free owner patrol along the East seam during idle `wait_for(child)` (stepping East on `measure(East) == None`, replanting/settling, and returning West, up to 8 steps); (4) direct 2-element comparison in `finish()` when `active == 2` instead of a `todo` dict; (5) hoisted `wet_tail()` before `settle_last()` spin loop, tightened `late` (`3.6/2.9/2.2 s`) and per-size fertilizer reserves (`1/4/8` & `2/6/10`, `FORCE_LIMIT=3`); (6) retuned water thresholds (`0.73`, `wet_tail < 0.76 / < 0.50`, `WATER_RESERVE=24`) and deferred target polling to `335 s`.

Streamlined verification: Rust fixed seeds `1..8` improved `348.273 → 345.167 s` (**`−3.106 s`, 8/8 full sweep**, 95% CI `[−4.441, −1.772] s`, min net output `200,033,280`, 0 failures/warnings); native C# seed 1 improved `347.510 → 344.909 s` (**`−2.601 s`**, `goal_reached: true`, 0 errors/dropped output); AST `76,054 / 100,000`; C# `--syntax-only` and `generate.py --check` passed. Receipts in `.codex/tests/attack/lb_pk_surf_s7/`. Archived v17 to `history/20261228_v17_sim_5m48.096s.py`. [Current script](../../scripts/lb_pumpkins.py) · [Recipe](lb_pumpkins.codegen.json) · [Progress summary](../../leaderboard_progress.md)

#### v17 Stop on target

**Choice.** Keep 16 separate squares and two drones per square. A full-field two-pass fertilizer variant took 422.068 s and active cross-half repairs added 2.7–3.1 s. Finishing every square after reaching the goal has no value. An earlier trace showed 3.17 s between the first and last exits. Against 350.916 s the target T=348.500 s needs 2.416 s of savings. Allowing 0.076 s for harvest, the final check and cleanup requires 2.492 s of removable delay. The 62.17 s joint intervention on movement and planting is only a sensitivity estimate. Concurrent waits cannot be added.

**Schedule.** Only dispatch changes in the generator. Keep the local join and stock check. After work returns, check the actual inventory again and clear only at 200 million. Farm 520–527 and World 1939–1957 credit pumpkins before cleanup. Execution 1800–1816 preserves the caller while removing the other programs. Drop the dispatch tree joins so the caller unwinds without stale handles. An early leaf exit below target does not end other drones (Execution 1992–2026). This retains local failure checks and the 32-drone limit with no extra planting or communication. Moving the check directly after harvest changed next-wave timing and saved 2.904 s on eight pairs with seven wins, behind the selected variant.

**Validation.** Candidate 73f29f8bf074 passed native syntax. Only the generated timing comment changes on promotion. It saved 3.001 s on two pairs and 3.194 s on eight with all wins, 3.57 s wall. Seeds 1–20 went from 351.512 to 348.451 s, difference −3.061 s, 95% interval [−3.226,−2.896], wall 2.83/2.64 s. Seeds 101–120 went from 350.590 to 347.606 s, difference −2.984 s [−3.132,−2.835], wall 2.62/2.72 s. All 40 pairs won. Default random sampling converged after seven runs at 348.698 s, above target, 1.11 s wall. The separate 30-run random check averaged 348.096 s, SD 1.073, 95% interval [347.696,348.497], 5.48 s wall. Both had zero failures, warnings or dropped output.

**Critical path.** C# seed 1 fell from 350.623 to 347.510 s with the same 1286 harvests, 200185344 pumpkins and 640 fewer moves, 112.021 s wall. The micro audit had no findings. Top interpreter lines were 4667, 4671, 4694, 4673, 4664, 4693, 4676, 4680, 4685, 4346, 4570, 4339, 4549, 4556 and 4340. All 93 lines at or above 0.1% belong to existing ripeness, repair and dose logic on lines 4216–4694. Polling overlaps growth. Local evidence is under .codex/tests/wave3/pumpCheck/l3/.

#### v16

On 2026-12-24, upgraded to **v16 (`7×7`/`8×8` zero-return lane-switching Pass 2 + `finish()` `BOUND_DT` zero-move retirement + free owner seam pre-positioning during `wait_for`)**: Rust unbiased `game_leaderboard_random` **30/30 runs** mean **5:50.916 (`350.916 s`)** (SD `0.984 s`, SE `0.180 s`, 95% CI `[5:50.549, 5:51.284]`, 0 warnings, `69,678` CPython AST nodes, `generate.py --check`, C# `--syntax-only`, and `micro_audit` 0 findings; baseline v15 re-sampled 30/30 random `351.720 s`, `−0.804 s`); Rust paired fixed seeds 1–30 beat v15 (`351.411 s → 351.289 s`, `−0.121 s`, 15/30 wins) and independent holdout seeds 101–130 beat v15 (`352.011 s → 350.872 s`, **`−1.138 s`**, 95% CI `[−1.844, −0.432] s`, 21/30 wins; combined 60 paired seeds `−0.630 s`, 36/60 wins, 0 errors/warnings); native C# paired seeds 1–4 cross-check **3/4 wins, mean −2.268 s** (`352.136 s → 349.869 s`, 0 warnings). Archived v15 to `history/20261222_v15_5m51.822s_e3109359.py`. Receipts in `.codex/tmp/lb_pumpkins_dec25/`. [Current script](../../scripts/lb_pumpkins.py) · [Recipe](lb_pumpkins.codegen.json) · [Public snapshot](../../status_snapshot.md) · [Progress summary](../../leaderboard_progress.md)

Prior version (v15): on 2026-12-22, upgraded to **v15 (balanced 7×7 `ribid` + `fwdC` shortcut + 6×6 merge-only skip + hybrid FIFO/NN finish)**: Rust unbiased game-random **40/40 runs** mean **5:51.822 (`351.822 s`)** (SD `1.211 s`, SE `0.191 s`, 95% CI `[5:51.435, 5:52.209]`, 0 warnings, `generate.py --check` and `micro_audit` 0 findings); Rust paired fixed seeds 1–60 beat v14 (`355.088 s`) **58/60 wins, mean −3.544 s** (95% paired CI `[−3.991, −3.097] s`); native C# paired seeds 1–4 cross-check **4/4 wins, mean −2.410 s** (`354.546 s → 352.136 s`, 95% paired CI `[−4.196, −0.625] s`, 0 warnings). Archived v14 to `history/20261217_v14_5m55.253s_20a95f5d.py`.

Prior version (v14): on 2026-12-17, upgraded to **v14 (`pk_ribid_8x8`)**: native C# game-random **16/16 runs** mean **5:55.253 (`355.253 s`)** (SD `0.865 s`, SE `0.216 s`, 95% CI `[5:54.792, 5:55.714]`, 0 warnings, `generate.py --check` and `micro_audit` 0 findings); paired fixed seeds 1–12 beat v13 (`5:59.312`) **12/12 wins, mean −4.802 s** (95% paired CI `[−5.895, −3.709]` s). Core upgrade: retains the 852-tile layout and v13 water/fertilizer/2-drone architecture while converting only the 8×8 (`4×8` half) second-pass scan to **continuous 2×2 U-turn skipping (`ribid`) + 65-entry `BOUND_DT[get_water() * 64]` worst-case decay maturity proof + race-free `get_time()`-before-`measure(dir)` check** (disabling `cross_help` on rib halves), keeping 6×6 and 7×7 unchanged (`pk_ribid_86` scored `-3.52 s` on 6 seeds vs `-4.71 s` for 8×8-only). Archived v13 to `history/20261210_v13_5m59.116s_0de34039.py`.

Prior version (v13): averages **5:59.116** (`359.116327s`) under default game random, breaking the 6-minute barrier consistently for the first time and beating `2906fc4` (`v12`) at **6:01.985** by **2.869 s**. It completed 21/21 runs totaling 7,541.442869 game seconds, with SD 1.212672 s, SE 0.264627 s, and adaptive 95% CI 358.128231–360.104423 s (range 356.770–360.836 s, completely disjoint from the previous version's interval). There were 0 failures, 0 warnings, and 0 output truncations; 20-way parallel wall time was 176.29 s (first crossing 7,200 game seconds at 176.226 s). CPython AST has 47,261 nodes, and both native `--syntax-only` and `generate.py --check` passed. [Current script](../../scripts/lb_pumpkins.py) · [Recipe](lb_pumpkins.codegen.json)

On 2026-12-10, request `613` completed 21 full live-game runs averaging **5:59.539** (range `5:56.778–6:01.589`, wall time 752.3 s, 0 warnings, 0 errors)—**12.194 s** faster than the previous live-game record of **6:11.733** (#26) from 2026-11-16 request `549`, breaking 6 minutes live for the first time. At the 2026-12-10 UTC refresh, the account rose to **#12** (out of 1615 players), with #1 at 5:40.992 (#3 5:51.224, #10 5:57.942—only 1.597 s behind #10). [Public snapshot](../../status_snapshot.md)

The 852 tiles remain split into 16 two-drone zones (4×6×6 + 4×7×7 + 8×8×8), with 7×7 halves split 24/25 tiles. Four stacked core changes drive the gain: ① **Pre-spawning next-wave helper before harvest**: after `wait_for(child)` returns, call `spawn_drone` for the next helper before `harvest()`, overlapping the helper's eastward entry with the host's 200t harvest (the helper runs `while get_entity_type() == PUMPKIN: pass` upon arrival to eliminate the 1-tile race); ② **Convex water ramp + steady-state main threshold + instant tail watering**: `0.25` for the first 30 s, `0.50` for 30–68 s, and `0.72` after 68 s to match the `25.6/s` steady-state water supply, while repairing the last two tiles and `settle_last` call `wet_tail()` (when water `< 0.48`, double-watering in one visit to above `0.92`); ③ **Critical-path fertilizer control**: the host fertilizes at a low threshold (`reserve=8`) only when `has_finished(child)` is true, while the helper fertilizes only after timeout (`2.6/3.5/4.4s` for `6/7/8`) at `reserve=12/20`, with re-fertilize interval tightened to `0.06s` and target checks deferred past 320 s; ④ **Spin-free nearest-neighbor revisiting + streamlined even-half loop**: `finish()` uses a precompiled distance matrix `D` for per-round spin-free nearest-neighbor selection with fast paths for `active==1` and `len(todo)==1`, while even blocks drop `extra` unpacking and inline the second-pass watering check.

| Fixed Seeds | `2906fc4` (`v12`) Mean (s) | Current (`v13`) Mean (s) | Paired Savings & 95% CI (s) | Faster Runs | Wall Time (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1–12 | 361.758925 | 359.311888 | 2.447037 [1.4099, 3.4841] | 11/12 | 46.25 / 63.62 |

The official generated file SHA256 is `0de3403984cccda968a98b2c910567bf55c2367078c2ca42f3c1b5b743c200be` (only line 2's live-time comment updated; executable body is byte-identical to L3-accepted artifact `41bb2d5767b446bfe308efe802bd49fb78b44af0192bbddfa57837e89ff63732`). Native random acceptance receipt: `.codex/tmp/pumpkins-v8/accept_v13_random.json`; 12-seed paired receipt: `.codex/tmp/pumpkins-v8/pair12_report.json`.

### Historical Version `v12` Hot-Spot Baseline (`2906fc4`)

| Fixed Seeds | `b6c96eb` Mean (s) | `2906fc4` Mean (s) | Paired Savings & 95% CI (s) | Faster Runs |
| --- | ---: | ---: | ---: | ---: |
| 1–3 | 361.091953 | 360.945121 | 0.146832 [−3.790144, 4.083808] | 1/3 |
| 1–6 | 361.898350 | 361.254176 | 0.644174 [−1.180840, 2.469187] | 3/6 |
| 1–12 | 361.697045 | 361.758925 | −0.061880 [−1.276700, 1.152941] | 6/12 |

Fixed seeds showed the two builds were close. Official replacement relied on the default game random full-run mean, though the two versions' 95% intervals overlapped. Wall times for the four fixed-seed batches were 73.97, 59.18, 57.72, and 60.69 s, with the first batch including seed 1 hot-spot collection.

| Seed 1 Metric | `b6c96eb` | Current |
| --- | ---: | ---: |
| Game seconds | 360.069725 | 361.212612 |
| Moves / steps per (tile·wave) | 197,307 / 3.026 | 199,135 / 3.052 |
| Fleet interpreter ticks | 4,176,650 | 3,972,049 |
| `settle_last` interpreter ticks | 3,166,854 | 2,992,413 |
| `settle_last` API calls / API ticks | 867,661 / 925,379 | 820,616 / 906,532 |
| `settle_last` s/slot | 21.051 | 20.056 |
| `spawn_drone` / `wait_for` calls | 1,315 / 1,315 | 1,310 / 1,310 |
| `wait_for` s/slot | 15.953 | 15.576 |
| Remaining fertilizer at finish | 34 | 19 |

`settle_last` interpreter cost dropped 5.51%, saving ~0.99 s/slot combined with its API cost. Because billed ticks and waiting overlap across parallel slots, seed 1 itself ran 1.143 s slower. Both the generated file and long-run input share SHA256 `07d1e1cb052181b1e12e71c8a2dc8583cb7e68cf928f0fd7778e1fd87567101a`. Receipt: `.codex/tmp/pumpkins-multi-v3/accept-m4-wave6.json`; frozen baseline receipt: `accept-m3-rebuild.json` in the same directory.

The earlier 826-tile layout was reconstructed from latiao_jun's Bilibili video frames, saving 0.501 / 1.424 / 1.887 s over the older 824-tile layout on native seeds 0 / 1 / 123. Frames, overlays, and historical receipts are in [Frame Review and Reflection](../../bilibili_strategy_research.md#画面复核与反思).

## Eliminated and Unused Approaches

### 2026-12-24 v16 L1 Counterfactuals & Ablations

Rust 4-seed counterfactuals on v15 (`351.251 s`): `move=0.05` (`−76.320 s`, split: sow `−35.240 s`, `JUMPS` `−12.587 s`, Pass 2 `−10.602 s`, `finish` final step `−5.564 s`, `assist` entry `−1.149 s`); `plant=0.05` (`−41.461 s`); `--poll-ripe` on `settle_last` (`−18.837 s`); `use_item=0.05` (`−2.578 s`); `spawn_drone=0.05` (`−1.170 s`). X-ray telemetry on seed 1 showed `315–355` wasted `move(look)` steps onto already-ripe unmerged tiles per drone in `finish()`, `23–33 s` owner `wait_for`, and `46–52%` U-turn fail rates on `7×7`/`8×8`. Combining zero-return lane-switching Pass 2 (`7×7`/`8×8`), `finish()` `BOUND_DT` zero-move retirement, and free owner seam pre-positioning during `wait_for` produced a super-additive win (`−1.326 s` on seeds 1–6, `−0.991 s` on 1–20, `−0.955 s` on holdout 101–120 for `cand1`), while each isolated piece alone suffered from trade-offs:

| Attempted Approach (Rust seeds 1–6 vs v15 `351.278 s`) | Result | Elimination Reason |
| --- | ---: | --- |
| Full-tile Pass 1 `bounds` (`r1_a_finbounds`) / `6×6` lane-switch (`r2_lane_876`, `r3_lane876_finb_seam`) | `+0.822 s` / `+1.097 s` / `+0.373 s` | Extra Pass 1 `BOUND_DT` writes on non-paired and `6×6` tiles outweigh Pass 2 skips when `6×6` sow duration (`1.19 s`) is near `BOUND_DT` |
| Lane-switching alone without seam walk (`r2_lane_87`) | `+1.145 s` (1/6) | Ending on outer column lengthens next-wave helper entry (`entry - cx`); pairing with free seam walk during `wait_for` flips to `−0.388 s`, and adding `finish()` `BOUND_DT` reaches `−1.326 s` |
| `v15 ribid` + `finish()` `BOUND_DT` + seam walk (`r3_ribid_finb_seam`) | `−0.139 s` (4/6) | Seam walk to `col 3` breaks `8×8` mod-4 U-turn alignment; outperformed by lane-switching (`−1.326 s`) |
| Tiered fertilizer reserves (`r2_fert_tiered`) / `active==2` far-tile fertilizer (`cand2` 1–20 / holdout 101–120) | `+0.802 s` / `−0.522 s` & `−0.804 s` | Lower reserves or `active==2` fertilizing starves critical-path `settle_last`; strictly worse than v16 (`−0.991 s` / `−0.955 s`) |
| Water ramp/bulk tweaks (`r2_water_tail23`, `w75`, `wet2`), `bounds`-ready ordering, seam tie-break, `min_rem=0.20`, `lean_water` | `+0.627 s` to `+0.968 s`; `−0.024 s` to `−0.967 s` | All slower than clean v16 (`−1.326 s` on seeds 1–6) |

### 2026-12-10 Multi-Block Mixed Allocation, Inner-Ridge Skip-Scan, and Proactive Cross-Zone Help Ablations

| Attempted Approach | 2-Seed / L1 Performance | Elimination Reason |
| --- | ---: | --- |
| `19 × 6×6` mixed (`6` single-drone spiral + `13` two-drone, 684 tiles) | `395.9s` → `381.0s` (`+20.1s`) after fixing `0.75` water & compiled neighbor scan | `6×6` single-drone half-cycle too short (only 9/36 tiles mature enough to retire on pass 1), and losing 8 `8×8` blocks costs `-12.8 cw/s` |
| Outer-ring sow + inner-ridge patrol (all sizes / + cross-zone help) | `408.9s` / `411.7s` (`+48.1s` / `+50.9s`) | Inner-ridge tiles are sown last, flooding the tail queue as immature on rescan, and open paths add inter-wave return steps |
| `8×8` four-corner age-aligned dual-column inner ridge (`v6b`) | `366.0s` (`+5.1s`) | Early outer-column watering on pass 1 worsens water contention; moving to nearest corner between waves and zero-death immature tail on `col 3` offset step savings |
| Exact `DUE_TABLE` zero-move retirement + 4-neighbor scan (`expA1/A2`) | `362.1s` / `373.4s` (`+1.2s` / `+12.5s`) | Half-zone pass 2 takes only `0.71–1.26s`, most tiles haven't passed the deterministic upper bound, and `measure()` already covers merged tiles |
| Host idle-time proactive cross-half help + side swap without return (`v7b/v7c`) | `361.3s` / `361.7s` (`2.7–3.1s` slower than `v5c`) | Crossing disrupts harvest landing spot, lengthening helper entry steps and contesting water/fertilizer on tail tiles |
| `32×32` `1×32` single-column wrap + adjacent-column help + 4.2 fert/wave | L1 `519s` (NO-GO) | Long vertical jumps in single columns, 32-way sync tail variance, and low equilibrium water (0.625) are insurmountable |
| `16` blocks exceeding `852` tiles (e.g., `10×8+6×6`, `2×9+6×8+4×7+4×6`) & `17` blocks with `8×8` | SA found no solution | Infeasible under the `32×32` zero cross-block `2×2` geometric hard constraint |

### Persistent Harvesting for Full-Map and Multi-Drone Large Blocks

A full 32×32 field requires 64 waves (full output 201,326,592 pumpkins, tolerating up to 863 live infected tiles). Finishing in 5:55 allows only 5.547 s per wave on average—or 5.365 s at the #1 pace of 5:43.332. Balanced 900-tile 15×15 and 10×10 layouts each require ~4.90 s block cycles to hit 5:55. A fixed-0.70-water growth model stacking retries by sow order gives a mean last-plant time of 4.61 s for full-map, 3.82 s for 15×15, and 3.35 s for 4-drone 10×10, assuming instant replanting on death. Sustaining 0.70 mean water across the full map takes ~28.7 water/s against a passive supply of 25.6 water/s.

`measure(direction)` wraps across map edges, while merge groups are computed as physical squares. The full-map prototype had the leader verify merge IDs and harvestability at the four corners (IDs are 32-bit hashes, so collisions remain possible). All three seeds achieved 64 full-map harvests. Workers began sowing upon seeing an empty tile in their own zone with no extra marker tiles, invoking `spawn_drone` and `wait_for` only 31 times each (at startup and exit). The helper variant left position only when a dead pumpkin was immediately adjacent, rechecked and replaced it, then returned to check whether harvest had occurred. [Merge and harvest source](../../../local_simulator/headless/Native/World.cs)

| Candidate | Seeds 1–3 Result | Batch Wall Time (s) | Seed 1 Steps/(Tile·Wave) |
| --- | --- | ---: | ---: |
| 32×32 two-pass + tail fertilizer | 422.068 s, 3/3 met target | 44.73 | 2.992 |
| 32×32 two-pass, no fertilizer | 432.517 s, 3/3 met target | 46.69 | 3.000 |
| 32×32 single-pass neighbor-maturity proof | 446.656 s, 3/3 met target | 44.00 | 3.095 |
| 32×32 single-pass + seam help | 447.994 s, 3/3 met target | 43.80 | 3.078 |
| 4 × 15×15, 8 drones/block | Hit call cap at 452.724–457.446 s, 0/3 met target | 58.60 | 3.838 (up to cap) |
| 9 × 10×10, 3–4 drones/block | Seed 2/3: 507.956 / 506.414 s; seed 1 hit wall cap | 77.00 | — |

The 192 waves of full-map two-pass with fertilizer averaged 6.588 s (P95 9.21 s), with wave 1 taking 10.82–11.40 s; waves harvesting after 120 s averaged 6.198 s. From the leader completing its own zone and reaching the witness corner until full-map harvest returned averaged 1.395 s (P95 2.56 s, max 4.18 s). Removing fertilizer slowed the full-run mean by 10.45 s. Single-pass help reduced leader wait to 1.176 s on average, but sowing and replant revisits lengthened the full run. Both 15×15 and 10×10 verified merges along block diagonals, adding round-trip and polling time to each cycle; retries hit wall caps at 379.768 and 426.743 game seconds, already past the production script's full-run time.

### 852-Tile Replanting and Skip-Scan Ablations

At full water, minimum natural maturity is ~0.04 s, so freshly replanted tiles cannot prove 0.35 s of slack for crossing the seam. Proactive help only leaves position when a dead pumpkin is actually right beside the drone. Skip-scanning computes a maturity upper bound from true sow timestamp and conservative water decay, skipping only when past the bound and the neighbor is still alive. Because this proof relies on exclusive sowing rights, cross-seam replanting invalidates the original timestamp.

| Ablation | Completed Seeds & Mean (s) | Batch Wall Time (s) | Observations |
| --- | --- | ---: | --- |
| Cross seam when replanting last plant | Seeds 1–3, 363.606 | 48.28 | Seed 1 triggered 3 replants; move density 3.055 |
| Include last plant freshly replanted on prior pass | Seeds 1–3, 362.787 | 86.35 | Seed 1 triggered 1 replant; few seam hits |
| Prove outer-tile maturity by sow timestamp | Seeds 1–3, 366.101 | 50.67 | Exclusive sowing on 8×8; move density 3.024 |
| Skip-scan + neighbor same-ID revisit elimination | Seeds 1–3, 365.208 | 51.37 | Move density 2.989; tail revisits lengthened full run |
| Aligned sowing & backbone scan | Both variants timed out on seed 1; seeds 2/3: 362.712/359.848 & 362.608/361.614 | 71.98/72.23, rerun 45.46/45.57 | Incomplete runs excluded from means |
| Streamlined in-place polling | Seeds 1–3, 363.225 | 43.48 | Seed 1 API ticks fell while interpreter ticks rose |
| Fertilizer restricted to 8×8 only | Seeds 1–12, 362.509 | 41.47/48.51/43.32/48.28 | Restricted fertilizing still slower than same-seed production |
| Streamlined polling + 8×8-only fertilizer | Seeds 1–3, 364.177 | 44.84 | Combined pair still slower |
| Fertilize immediately on last-plant replant, keep 2-plant fertilize | Seeds 1–6, 361.703 | 66.93/63.16/58.21 | Seed 1 hit wall cap on first try, finished on rerun |
| Reserve-fertilizer-for-last-plant prototype | Seeds 1–12, 361.093 | 56.67/56.00/56.22/56.81 | Mean 0.604 s faster, 95% paired CI −0.162 to 1.370 s |
| Wait 0.22 s in place when two plants are ≥4 steps apart | Seeds 2/3: 362.163/362.495; seed 1 hit wall cap | 67.01 | Partial sample, no batch mean |

Second-pass skip-scan gains were offset by revisits to immature tiles. Because `get_time()` has 0 API tick cost, estimating polling overhead from call counts alone overstates it. The production build removed the mid-pass fertilize branch and passed default random full-run acceptance. Mathematical budgets, generators, and native comparisons are in `.codex/tests/pumpkins-multi-v3/wave6_budget.md` and `.codex/tmp/pumpkins-multi-v3/`.

The initial last-plant-fertilizer prototype also passed default random acceptance: 20/20 runs totaling 7,243.504201 game seconds, mean 362.175210 s, 95% CI 361.312514–363.037906 s, wall time 247.76 s, 0 failures, 0 warnings, 0 truncations. The official build lowered the default random mean by a further 0.190 s while removing the unreachable mid-pass fertilize branch; the two intervals overlapped. Prototype receipt: `.codex/tmp/pumpkins-multi-v3/accept-m4-wave6-raw.json`.

### Persistent Workers, Closed-Loop Compilation, and Water/Fertilizer Ablations

Frozen `0e14c296` scored 363.899212 s on seed 1. Back-calculating from pumpkin and weird substance inventory, it delivered 65,210 tile·waves at a move density of 2.9921 steps/(tile·wave). Old interpreter plus 1-tick queries totaled 7,006,737 ticks, or ~36.04 s amortized across 32 slots. Cumulative `wait_for` delay amortized to 15.27 s across the fleet, with waits overlapping across drones. Full ledger and offline protocol: `.codex/tests/pumpkins-multi-v3/design_budget.md`.

Soil-phase and sentinel logic for persistent workers passed 50-seed offline stress tests. In native calibration, outer marker round trips, fixed sow origins, and polling increased cost. All four candidates passed native syntax and static node checks and finished fixed seeds 1–3. Wall times below are batch real times including seed 1 hot-spot collection.

| Approach | Pure-Python Forecast (game s) | C# Mean (game s) | Wall Time (s) | Native Static Nodes |
| --- | ---: | ---: | ---: | ---: |
| Frozen 852-tile official | 365.25 | 364.601 | 32.04 | 5,389 |
| 852-tile persistent single-pass | 381.82 | 458.420 | 61.59 | 33,366 |
| 852-tile persistent unrolled | 379.32 | 438.230 | 57.83 | 40,905 |
| 852-tile 1- & 3-drone mixed persistent | 392.50 | 454.662 | 56.08 | 55,306 |
| 900-tile 3- to 4-drone persistent | 428.60 | 484.854 | 63.59 | 88,099 |

In-place compilation was budgeted for 15–22 s/slot in interpreter savings. Cutting single-pass movement from 2.992 to 2.4 steps/(tile·wave) removes ~38,600 moves, or 39.7 s of action cost across 32 slots, part of which is masked by in-block growth and handoff—hence comparing both full runs and hot spots. Cross-seam help triggers at most once when a dead tile is immediately adjacent on completion, costing at most 2 steps. With 10% decay probability every 0.1 s, water has an expected half-life of ~69.3 s; sustaining 0.70 mean water on 900 tiles takes ~25.2 water/s, nearly exhausting the 25.6 water/s supply. Bulk watering and layout changes must be evaluated together with supply contention.

| Ablation | Seeds | Mean (game s) | Wall Time (s) | Observations |
| --- | --- | ---: | ---: | --- |
| In-place two-pass compilation | 1–6, 7–12 | 362.484 / 362.014 | 36.95 / 37.40 | Short jumps & 4-tile unrolling cut interpreter cost; moves rose slightly |
| Two-unit bulk watering | 1–3 | 367.938 | 39.39 | Seed 1 `use_item` calls fell to 7,155, but timing to reach adequate water lengthened full run |
| 8×8 single-pass + neighbor observation | 1–3 | 378.515 | 48.11 | Short half-zone sowing caused more immature-tile revisits |
| Single-plant stay-in-place wait | 1–3 | 362.774 | 34.39 | Reduced tail inventory queries |
| Stay on last tile of pass 2 | 1–6 | 362.841 | 36.90 | Saved 1 return step after check; slightly slower than two-pass compiled on 6 seeds |
| Single-plant stay + late 0.75 water | 1–6, 7–12 | 362.340 / 362.592 | 36.40 / 36.44 | Combined water tier matched two-pass compiled across seeds |
| 8×8 single-pass + forward merge | 1–3 | 380.838 | 43.70 | Observation & replant order still left too many tail tiles |
| 8×8 dual-column patrol, water on sow | 1–3 | 375.815 | 39.00 | Early watering increased early contention |
| 8×8 dual-column patrol, water on revisit | 1–3 | 363.491 | 39.61 | Seed 1 dropped to 194,449 steps; tail queue offset step time saved |
| Dual-column patrol + distance-sorted tail | 1–3 | 368.037 | 43.56 | Seed 1 had 194,689 steps; selection & rechecks added overhead |
| Adjacent cross-seam help | 1–6 | 363.124 | 38.74 | Never walks to look for opposite dead tiles; gain varied by seed |
| Host sows 1–2 fewer tiles | 1–3 | 363.710 | 39.54 | New seam, helper load, and loop closure offset ceded sowing |
| 8×8 edge-marker persistent | 1–3 | 367.486 | 35.53 | Removed per-wave helper respawn on those blocks, still had to walk to handoff tile and poll |
| 852 tiles: 6×6 1-drone, 7×7 3-drone | 1–3 | 379.593 | 49.65 | 7×7 split 16/17/16; 6×6 single-drone cycle loss outweighed gains |
| 801-tile shelf layout | 1–3 | 366.337 | 36.88 | Less working area offset shorter two-pass cycles |
| 8×8-only fertilizer, reserve threshold 16 | 1–3 | 362.832 | 35.97 | Looser fertilizer reserve did not shorten full run on these seeds |
| Cross-seam help + late 0.75 water | 1–12 | 361.697 | 60.06 | Fastest finalist; generator kept this patrol and repair timing |
| Disable old maturity-time check at seam only | 1–6 | 362.710 | 47.90 | Restoring intra-zone neighbor time check did not improve paired results |
| Cross-seam variant without time dict | 1–12 | 362.149 | 55.56 | Table lookup cut overhead, slightly slower on full-run pairing |
| First generated-branch cleanup | 1–12 | 362.681 | 57.93 | 36,085 static nodes; cleanup shifted runtime timing, kept original finalist |

The edge-marker persistent build initially passed native syntax but failed at runtime because game dicts lack `.get()`, stopping all 3 runs at 1.081 s (2.08 s wall time); replacing with membership checks produced the tabled result. All other completed runs in the table reached 200M net output with 0 warnings, 0 failures, and 0 truncations. Stage reports: `.codex/tmp/pumpkins-multi-v3/` (`phase1-*-summary.json`, `p2-*-summary.json`, `accept-m3-paired-summary.json`); candidate generators: `.codex/tests/pumpkins-multi-v3/`.

### Closed-Loop and Partition Ablations

The frozen 826-tile entry scored 371.746170, 371.570202, and 374.911456 s on seeds 1–3 in hot-spot comparison. Native setup provides 32 drones, 1B carrots, and 1B power, starting with 0 water and 0 fertilizer; fleet passive supply is 25.6 water/s and 0.8 fertilizer/s. On seed 1, `spawn_drone` calls totaled 274,600 ticks, returning to start totaled 1,060,886 ticks, and the even-half `traverse_rectangle` call tree totaled 39,103,108 ticks (including inner actions), summed across drones.

Dividing full-run duration by per-zone harvest count gave mean effective harvest intervals across the 3 seeds of 3.369–3.404 s for 6×6, 4.588–4.747 s for 7×7, and 5.550–5.577 s for 8×8. Converted via full-wave yield on seed 1, per-zone throughputs were ~32.82k, 32.39k, and 35.43k pumpkins/s respectively—larger zones have longer intervals yet higher throughput.

| Candidate | Scenario & Result | Conclusion |
| --- | --- | --- |
| Closed-loop two-pass, uniform water, legacy delayed fertilizer | Seeds 1–2 mean 381.838739 s, wall time 31.89 s | Replacing traversal alone still left revisits and half-zone maturity tail gap |
| Same closed loop + staged water | Seeds 1–2 mean 377.727275 s, wall time 35.11 s | Time- and size-tiered water thresholds improved performance |
| Same closed loop + tail fertilizer | Seeds 1–2 mean 378.056577 s, wall time 30.15 s | Concentrated fertilizing by pending count; combined with queue next |
| Legacy geometry closed loop, FIFO, neighbor-merge check, water/fert combo | Seed 1: 369.803608 s, 196,296 steps | Retained viable two-pass structure |
| 826 tiles, balanced 7×7 halves & mirrored path | Seed 1: 366.267291 s, 193,506 steps | Split 7×7 into 24/25 tiles, narrowing side workload imbalance |
| Single-pass, en-route replant, watered maturity upper bound | Same 826 tiles, seed 1: 382.155284 s, 188,836 steps | Fewer moves, but shorter half-zone gave less grow time; tail catch-up outweighed walking saved |
| 844 tiles, 12 × 7×7 + 4 × 8×8 | Seed 1: 381.392646 s | Passed physical seam check, still slower than 826 tiles with this pathing |
| 912 tiles, 12 × 8×8 + 4 × 6×6 | Seed 1 banked only 100,939,008 in 650 s | Enumerated 125 cross-block full 2×2s; partial merges broke planned waves |
| Public-reference 824-tile reconstruction | Seed 1: 367.712732 s | Used coordinate facts and independent closed-loop code; kept as layout reference |

The 852-tile layout came from bounded offline search: 16 blocks consisting of 4 × 6×6, 4 × 7×7, and 8 × 8×8. Because `LargestSquare` in source only merges physically contiguous squares, any cross-block merge requires a cross-block full 2×2 first. The generator verifies all physical 2×2s; 852 tiles passed, while the same constraint eliminated the 912-tile representative. Raw reports, path ablations, and reproduction parameters: `.codex/tmp/pumpkins/` and `.codex/tests/pumpkins/`.

| Attempted Approach | Live / Sim Performance | Reason & Scope | Reference Code |
| --- | --- | --- | --- |
| 4 × 15×15 large zones, 8 drones/zone | 468.942614 s reached only 95.53% of 200M target, hit budget | Extra round trips and full-zone tail waiting offset larger-square bonus | [20261029_rejected_eight_worker.py](history/20261029_rejected_eight_worker.py) |
| Single harvest after full 1024-tile field ready | 4 waves in 47.304634 s, conditional extrapolation 809.728936 s | Per-wave respawns, replanting, and slowest-maturity tail too heavy; component correctness ≠ full-run speed | [20261025_rejected_full_cover_component.py](history/20261025_rejected_full_cover_component.py) |
| Immediate harvest of mature sub-blocks | 62.833612 s component net 12507136 | Many 1-plant or 4-plant harvests lost large-square multiplier | [20261030_rejected_partial.py](history/20261030_rejected_partial.py) |
| Cache merged mature rectangles | Model 374.843637 s; official 374.957900 s vs. parent 374.308350 s | Saved 2056 steps, unconfirmed in official full stats | [20261028_rejected_merged_bounds.py](history/20261028_rejected_merged_bounds.py) |
| Extra watering after initial sowing | seed1 full 383.164014 s vs. parent 375.234256 s | Water cost and downstream replant/maturity feedback did not pay back | [20261028_rejected_seed_water.py](history/20261028_rejected_seed_water.py) |
| Fixed alternating forward/reverse repair | Frozen-trace budget saved ~5.995% move-equivalent in that segment, no candidate built | Corner-measure column change lacks equivalence guarantee; immediate reversal shifts death/maturity timing; never ship on geometric step savings alone | Budget only, no candidate written |
| 16 × 6×6 from "亲一口芙宝" intro v1, keeping 824-tile water/fert/queue | 3-seed 120 s net rate −3.80% / −3.17% / −4.74% | This 576-tile combo was slower; matched the author's intro v1, did not test latiao_jun's mixed partition | Baseline SHA256 `50c7c18b`; `JOBS` changed to 16 entries `(8i+2,8j)`, size 6, i/j in 0..3 |
| 12 × 7×7 + 4 × 8×8, 844-tile layout | Same window −2.21% / −0.05% / −1.24% | Verified zero overlap on 844 tiles; swapping layout alone under current traversal/water/fert did not pay back; does not rule out author's paired path/water/fert | `create_shared` coords from [pinned source](https://github.com/nql1314/The-Farmer-Was-Replaced-AI-Code/blob/688325db004607563e59535a15ce94fad092ff9f/rank/pumpkin_v6.py); 7-tile entry origin+(3,3), 8-tile origin+(3,0) |
| Raise water threshold to 0.9 when repair queue < 3 | Same window −1.23% / +0.82% / +0.38% | Mixed signs on fixed tail condition, no consistent gain; full tiered watering still open for separate test | Baseline; tail condition enabled only in `cycle_pumpkin`, initial patrol kept W=0.80 |
| Trigger fertilizer at half of previous wave duration | Same window −1.87% / +0.04% / +0.40% | Fixed-ratio variant did not consistently win; does not rule out all adaptive fertilizing | Baseline; wave 1 at 5.5 s, then `fertilize_after=0.5*(get_time()-start_time)` |
| Round-by-round todo-list traversal replacing dual-stack dequeue | Same window −0.09% / +0.58% / +2.18% | Preserved FIFO and reduced container ops but shifted maturity timing; negative on short window, no consistent full-run evidence yet | Baseline; kept prior list, cleared output list, iterated with `for`, appended immature coords to new list |
| 826 tiles + corner start on even blocks, alternating 2-col, bottom-row return | Full target 375.802 / 370.322 / 373.412 s vs. 824-tile baseline: −3.113 / +2.848 / −0.048 s | Mixed results with current water/fert/queue; kept geometry-only change. seed1 370.32196473 s valid (counted as best sim); author's full params not reproduced, video route not closed | 826-tile coords, 18/32-step loops & exact rules in source JSON `frame_review`; generator `.codex/tests/video-research/bilibili-BV1TekFBEEWy/`, raw reports `.codex/tmp/video-research/bilibili-BV1TekFBEEWy/` |
| Per-size water thresholds 0.65 / 0.80 / 0.85 for 6×6 / 7×7 / 8×8 | Native seeds 1–3 all hit 200M target, 0 warnings. Current mean 372.743 s vs. candidate 375.400 s | 3-run diffs +4.186, +4.205, −0.418 s; kept uniform 0.80 | Patrol water selected by zone size in `work_drone_task(size)`, same layout and fertilizer |

The first five representatives came from [Bilibili original authors and follow-ups](../../bilibili_strategy_research.md#南瓜路线与本地筛选). Numbers are ordered seed 0 / 1 / 123 against the contemporaneous 824-tile baseline under native `pumpkins` inventory/tech, 120 game seconds, 20 s wall cap per case, 5M API and 100M node limits; baseline net banked was 53673984 / 53101056 / 52930560, with all 18 cases intact and efficiency-valid (below the 200M full target). Pinned baseline commit, exact replacement rules, and candidate fingerprints are in `latest_research.local_screen_rebuild` of [source facts](../../../references/bilibili/strategy_sources_20261112.json). First-round raw reports lived in `.codex/bilibili-research-20261113/` (cleaned 2026-11-17); 500 s window runs that hit the wall cap with incomplete state were excluded without relaxing budgets. Full-target data from subsequent frame review are tabulated separately above and never mixed with short-window screens.

## Historical Official Versions

Ordered by initial commit date, with archived source code for each version. Full-run annotations retain their original reporting basis; early records with only filename timestamps and no category are marked as "version note" and not treated as official local scores.

| Date | Score (Live / Sim / Version Note) | Core Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Imported TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial updates to several leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-24 | Unrecorded | Chore: organized leaderboard strategy scripts and iteration rules | [20260424_v03_8deede45.py](history/20260424_v03_8deede45.py) |
| 2026-04-24 | Unrecorded | Shortened multi-drone pumpkin harvesting path | [20260424_v04_6f979a94.py](history/20260424_v04_6f979a94.py) |
| 2026-04-24 | Unrecorded | Implemented multi-drone pumpkin helper collaboration | [20260424_v05_62b17ecf.py](history/20260424_v05_62b17ecf.py) |
| 2026-04-25 | Unrecorded | Improved multi-drone pumpkin watering efficiency | [20260425_v06_88a6ac4f.py](history/20260425_v06_88a6ac4f.py) |
| 2026-04-25 | Unrecorded | Ported external candidate for pumpkins leaderboard | [20260425_v07_6a12900b.py](history/20260425_v07_6a12900b.py) |
| 2026-05-31 | Version note 6m40.273s | Adjustment: converged leaderboard script sources of truth | [20260531_v08_6m40.273s_0224fb21.py](history/20260531_v08_6m40.273s_0224fb21.py) |
| 2026-11-15 | Default random sim 6:11.860 | 826-tile mixed layout, retained original two-pass patrol | [Legacy archive](history/20261115_v09_6m11.860s_fa567eb1.py) |
| 2026-12-02 | Default random sim 6:05.710 | 852-tile two-drone closed loop, zone-tiered water & FIFO revisit | [v10 archive](history/20261202_v10_6m05.710s_0e14c296.py) |
| 2026-12-04 | Default random sim 6:02.667 | 852-tile closed-loop compilation, adjacent cross-seam replant & late watering | [v11 archive](history/20261204_v11_6m02.667s_b6c96eb0.py) |
| 2026-12-04 | Default random sim 6:01.985 | Reserve fertilizer for last plant, immediate fertilize on replant & 8×8 low reserve threshold | [v12 archive](history/20261204_v12_6m01.985s_2906fc4.py) |
| 2026-12-10 | Live 5:59.539 (21 runs, request 613), default random sim 5:59.116 | Pre-spawn next helper, convex water ramp, critical-path fertilizer & spin-free NN finish | [v13 archive](history/20261210_v13_5m59.116s_0de34039.py) |
| 2026-12-17 | Native C# random sim 5:55.253 (16 runs) | 8×8 half-zone 2×2 continuous U-turn `ribid` & strict water-decay maturity proof | [v14 archive](history/20261217_v14_5m55.253s_20a95f5d.py) |
| 2026-12-22 | Rust random sim 5:51.822 (40 runs), C# 4-seed pair 5:52.136 (-2.410s, 4/4 wins) | Balanced 7×7 `ribid`, `fwdC` shortcut, 6×6 merge-only skip & hybrid FIFO/NN finish | [v15 archive](history/20261222_v15_5m51.822s_e3109359.py) |
| 2026-12-24 | Rust random sim 5:50.916 (30 runs), C# 4-seed pair 5:49.869 (-2.268s, 3/4 wins) | 7×7/8×8 zero-return lane-switching Pass 2, `finish()` `BOUND_DT` zero-move retirement & free owner seam pre-positioning | [v16](history/20261224_v16_sim_5m50.916s.py) |
| 2026-12-28 | Rust 30/30 · 348.096 s | Stop on target | [v17](../../scripts/lb_pumpkins.py) |

## Next Optimization Directions

Live testing awaits authorization. Compare the following layouts independently.

Vary zone count, separators, team sizes and harvest phases. Compare separation, staggered shared borders and reassignment. Reject schedules that partially overlap existing merge rectangles. Time the first net target crossing. The 16 zones, 852 cells and fixed pairs need proof. Summed host waits do not measure recoverable time.
