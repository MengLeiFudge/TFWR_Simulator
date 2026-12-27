# Fastest Reset (`lb_fastest_reset`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_fastest_reset` · `Core:c40433ef7f29` · **Unlock leaderboard** · No single-drone restriction · Reset start · Starting stock empty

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

**Premise review · open.** The terminal test checks an actual unlock. Script calls can skip parents but still pay costs and check additional requirements. Pay one million gold and two million bones. Even at maximum upgrades this requires 31 full-board credits and 250 growth moves. Width 16 needs 123 credits but still permits a 255-tail snake. Compare expansion cost, maze payout and snake distance. Price actual unlock times. Compare interleaving, speed first and expansion first without assuming full speed or adding concurrent chains.

Evidence · Core 12399–12404,14193–14199,14716–14718,15917 · Farm 1151–1166 · UnlockSO. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Separate feeding from upgrading.** World 3898–3902 bills apples on spawn, 3954–3963 prices bones on unequip. At width 16 a 250-tail snake yields 500000 at level four. Four snakes suffice versus two at level five. Levels 1–4 cost 518000 cacti, the fifth adds 2590000 per Farm 1065–1090. Test upgrading before the first payout, charging the preview apple too. At 221.3 seconds per snake, saving two requires over 5851 cacti per second for the upgrade alone. Level-four width-16 mazes pay 2048, requiring 489 credits before drone purchases. The 245-credit estimate assumes level five.

**Internal comparison (1104.398 s simulated reference).** Four assumed runs consume 885.2 s leaving 219.20 s of other critical work. Verify overlap and payment order before the first payout.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). Farm 924, 1065–1091, 1151–1166, Execution 1826 and Core 14193. One cell and worker, grass level one, no power or speed. Script unlocks skip parents but enforce extra requirements and payment. Surface leaderboard costs one million gold and two million bones. Without mining one must plant bushes and expand. A single cell cannot spawn another apple (World 4107). Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks the actual unlock after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** UnlockSO requires 80 hay for planting and first expansion. Until both, one cell precludes cross-species support or planting is locked. Each harvest pays one. Grass upgrades cost 300, water and higher speed need wood. Base harvest costs 0.5 s. Buying speed first requires 100 harvests. Same-cell regrowth takes 0.5 s and changing cells costs harvest plus move at 2/3 s (World 1287, 1456, Farm 1296, 2011, deterministic grass). Early speed two would require 20 wood from one-cell bushes taking ≥20×3.199 s. Charge only 40 s and waive both unlocks and all later work. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=40.000 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

[LeaderboardSO + UnlockSO](../../../local_simulator/headless/data/assets.json) · [Execution.cs L1826](../../../local_simulator/headless/Native/Execution.cs#L1826) · [Farm.cs L1151,1187](../../../local_simulator/headless/Native/Farm.cs#L1151) · [Proof and admission](../README.md#proof-and-admission)

### Existing implementation and observations

On 2026-12-17, under the author's existing permission (upstream has no standalone open-source license; local benchmark/live use only, no external redistribution), upgraded to adapt [u9g's `run_reset.py`](https://github.com/u9g/the-farmer-was-replaced/blob/58bbb77/run_reset.py) (commit `58bbb77`, incorporating 38+ structural upgrades over `fa01a2a` with a minimal +14-node wrapper verified under native `RegisterLeaderboardCode <= 100,000`):
- **Local Native C# L3 Acceptance (2026-12-17)**: 12 unbiased `game_leaderboard_random` runs **12/12 completed**, mean **18:24.398 (`1104.398 s`)**, SD `14.428 s`, SE `4.165 s`, 95% CI `[18:15.231, 18:33.565]`, fastest single run **`17:57.961`**, wall time `91.23 s`; paired fixed seeds 1–12 dropped from `18:48.714` to **`18:21.384`** (**11/12 faster, mean −27.331 s**, 95% paired CI `[−36.671, −17.990]` s, best `−52.31 s`). Live run pending (previous live `18:40.072 #5`, current Steam `#3 = 18:23.389`). Prior version archived to `history/20261204_u9g_fa01a2a_18m52.179s_8024a219.py`.
- **Key Delta Mechanisms**: (1) zero-waste 3×3/4×4 column-snake entry, Trees 1 dead-transit skip, and `mh_init_12` 2×2 6×6 square blocks replacing 3×12 strips; (2) `sun_cut2(0)` 32-stage idle precaching and 157 post-Speed-5 deferred `def`s; (3) 16×16 195-tile cactus (41 batches vs 42) + binary-tree dispatch and 16×16 sunflower column-scheduled petal-cap rerolling; (4) 16×16 maze `(4,-1)/(1,4)` L1 diamond starts + zero-broadcast race-loss eviction + pre-walking `ls_main` quadrant anchors during Snake #2; (5) V2 lean prefix-tree `m6_rstr`/`m6_cstr` + 0-tick unpack + rare-seed deadlock/crash fixes (`6136 / 7266 / 20223 / 80561 / 80666 / 81934 / 800401 / 241893709`).

Prior version (`fa01a2a`): adapts [u9g's `run_reset.py`](https://github.com/u9g/the-farmer-was-replaced/blob/a31c314/run_reset.py) (commit `fa01a2a`). It retains the `43efcca` procurement and production route while incorporating: switching 3×3 carrots to bushes once quota is met, Expand 4 shortage fallback, watering to 0.25 on 6×6 pumpkin replanting, truncating 12×12 cactus by remaining waves, and restarting the dinosaur loop upon mid-loop self-enclosure. Self-enclosure recovery is confirmed from source code; local sampling covers only the observed completed runs.

- **Early geometry and harvest order**: On the `1×3` strip, harvesting the first ripe bush first while leaving grass doubles the second plant's companion hit rate (`1/6 → 1/3`); on `3×3`, double-utilizing wet tile `(2,2)` + unlocking `Trees 1` before `Speed 3` + waiting in place on wet trees in a five-tree cycle; on `4×4`, a four-main-diagonal stepped lattice hits the theoretical Manhattan-distance-3 maximum `P_hit = 30.56%`; on `6×6`, trees sit on infection parity tiles and `4×4 power_mini rep 2` eliminates the single-drone `6×6` power refill round; placing `opening()` at the top for early execution avoids slow top-level definition overhead.
- **Zero-respawn cross-phase chained relays & shared bitmap**: `mixed_pk` / `pk_chain12` / `pk_chain_setup` seamlessly hand off live drones across carrots → pumpkins → `Expand 7` → `power_round2` → `16×16` cactus/mazes without respawning; during multi-drone maze mapping, drones opportunistically `till()` even checkerboard tiles so persistent soil under hedges acts as a zero-communication shared visited bitmap; hot-buying `Megafarm 4` mid-`12×12` maze merges 4 new drones in within `0.4s`.
- **Endgame convergence**: The `16×16` 193-tile 3-wide anti-diagonal cactus band (54 pure-low + 54 pure-high + 85 mixed) harvests `148,996` every `1.58s` while co-producing Weird Substance, buying `Dinosaurs 1..5` and `Mazes 4` inline between batches; endgame `Mazes 5` continuous treasure farming on a single 16×16 maze needs only `62,720` Weird Substance (90.4% less than the legacy `650,000` reserve); endgame dual snakes use a five-phase `30/43/44`-block path library + `U_TAB` DAG + helper-drone parallel table building (AST ~`98,214 / 100,000`).

**Local Native C# Full Acceptance (2026-12-04, vanilla zero-inventory reset scenario, `game_leaderboard_random`)**

- 12/12 runs completed, cumulative 13,586.151 game-seconds, mean **18:52.179**, SD 9.966s, SE 2.877s, adaptive 95% CI **[18:41.821, 19:02.537]**, range **18:38.885–19:09.117**, wall-clock 213.89s. 0 failures, 0 dropped outputs, 87 short-path advisories logged. Native syntax passed, AST 97,555. Mean is 3.653s faster than `a514ae4`'s 18:55.832 and 44.956s faster than public snapshot `#1`'s 19:37.135.
- Fixed seeds 1–12 dropped from **18:49.217** to **18:48.714**, 5/12 faster, mean speedup 0.503s, paired 95% CI −6.995s to +8.001s (expressed as savings), candidate wall-clock 119.38s. Both local runs give current sample means, with the paired CI crossing zero. Receipts in `.codex/tmp/u9g-wave8/reset-{pair,random}.json`, older version in `.codex/tmp/u9g-reset/`.
- 2026-12-13 request `630` completed 7 runs in 284.746s wall-clock for an in-game mean of **18:40.072 (Steam #5)**, beating the previous account record of **27:05.106** by 8:25.034. [Executable Script](../../scripts/lb_fastest_reset.py) · [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

*(Legacy `26:51.031` (`f278b2b`) strategy summary:)* Starts from 1×1 with zero inventory. Delays `Carrots 4` until after `Poly 1`, and shares one pumpkin supply pass between `Expand 7` and `Cactus 2`. Endgame 16 drones co-produce Weird Substance via cactus chains, launch a 16×16 pipelined maze from a 650,000 target reserve, and fall back to small mazes if short on gold. Dinosaurs chase apples via a small-board direction table and detour only within empty bands after rejoining the fixed cycle; the second D5 snake collects 245 tiles based on the cactus floor. Companion supports are restricted to their owning zones, and fertilizer is applied only when stock covers active drone count. 2026-12-02 vanilla scenario game-random 12/12 runs passed, cumulative 19,332.371 game-seconds, mean 26:51.031, SD 31.920s, adaptive 95% CI [1,577.855, 1,644.207]s, zero warnings, zero dropped outputs. Report `.codex/tmp/fastest-reset-v2/accept-fastest-reset.json`.

2026-11-25 optimization pass (matched seeds 1..6 dropped from `27:13.206` SD `44.082s` to **`27:03.377`** SD **`24.569s`**, −9.829s, eliminating all ~1,126 water-contention warnings across 30/30 runs, leaving only 2 harmless cross-zone tilling notices across 12 game-random runs):
- **Pre-poly hidden 5× random companion optimization**: (1) `3×3 nursery` stage 6 (after `Carrots 1`) switched to orthogonal 4 carrots + 4 bushes (avoiding same-type diagonals that carry 15% wrap-around weight on 3×3), and stages 7–13 (after `Trees 1`) switched to `1 grass + 3 trees + 3 carrots + 2 static bush anchors` (raising expected carrot companion multiplier from `1.64×` to `2.02×` and saving seed costs); (2) `4×4 orchard_lane` plants 7 static bush anchors once on idle rows `y=2,3`, lifting expected `(0,0)` grass multiplier from `1.56×` to `2.333×`; (3) single-drone `solar_reserve()` calls `clear()` after harvesting flowers, restoring 36 natural grass tiles in 1 step and eliminating empty-soil zero-companion ramp-up; (4) `mixed_worker` retains mature trees as static companion backdrop on pure-carrot orders when Wood/Weird Substance are sufficient, cutting wasteful cross-order wood hoarding.
- **Endgame dinosaur speedup & zero-bone fallback**: 16×16 dinosaur `turn_point` lowered from `128` to `100` (aligning right when the 100th apple hits the 33t movement floor, saving ~6.0s on both snakes); `bones_stock` added a pure Hamiltonian safe-cycle fallback (`safe_cycle=True`) after any 0-bone exit.
- **Multi-drone race warning cleanup**: Unified active-drone-count guards on `use_item(Items.Water)` and `tend` carrot-seed stock thresholds.

Below is the item-by-item benchmark on seeds 1–6 for the prior `5346631` revision (cumulative 9,799.238s, mean 27:13.206):

### Item-by-Item Comparison Against the 24:49 Route

Local timestamps are six-run averages after each purchase. The last column shows actual post-payment stock in run 1 in the order: `Hay, Wood, Carrot / Pumpkin, Cactus, Weird / Gold, Bone, Power`. The reference shared only unlock timestamps. Per-segment deltas can be computed directly, while leftovers, field crops, and worker activity must be explained from each side's own records.

| Tech | Ref Time | Local Mean | Tech Cost | Local Run-1 Post-Payment Stock |
| --- | ---: | ---: | --- | --- |
| Expand 1 | 0:16 | 0:17.32 | 30 Hay | 0,0,0 / 0,0,0 / 0,0,0 |
| Plant 1 | 0:42 | 0:44.31 | 50 Hay | 0,0,0 / 0,0,0 / 0,0,0 |
| Speed 1 | 1:06 | 1:00.64 | 20 Hay | 0,12,0 / 0,0,0 / 0,0,0 |
| Speed 2 | 1:20 | 1:22.88 | 20 Wood | 45,0,0 / 0,0,0 / 0,0,0 |
| Expand 2 | 1:46 | 1:50.32 | 20 Wood | 119,1,0 / 0,0,0 / 0,0,0 |
| Carrots 1 | 2:21 | 2:31.22 | 50 Wood | 150,0,0 / 0,0,0 / 0,0,0 |
| Trees 1 | 3:42 | 4:07.24 | 50 Wood + 70 Carrot | 139,16,0 / 0,0,0 / 0,0,0 |
| Watering 1 | 4:00 | 4:27.82 | 50 Wood | 188,10,30 / 0,0,0 / 0,0,0 |
| Speed 3 | 4:55 | 5:13.40 | 50 Wood + 50 Carrot | 271,32,2 / 0,0,0 / 0,0,0 |
| Grass 2 | 5:04 | 5:16.32 | 300 Hay | 2,32,2 / 0,0,0 / 0,0,0 |
| Trees 2 | 5:15 | 5:31.46 | 300 Hay | 1,82,7 / 0,0,0 / 0,0,0 |
| Grass 3 | 5:45 | 6:18.62 | 500 Wood | 405,26,53 / 0,0,0 / 0,0,0 |
| Trees 3 | 5:59 | 6:37.00 | 1200 Hay | 8,51,62 / 0,0,0 / 0,0,0 |
| Expand 3 | 6:03 | 6:37.90 | 30 Wood + 20 Carrot | 8,21,42 / 0,0,0 / 0,0,0 |
| Carrots 2 | 6:16 | 6:53.95 | 250 Wood | 73,80,50 / 0,0,0 / 0,0,0 |
| Carrots 3 | 6:57 | 7:37.98 | 1250 Wood | 91,4,136 / 0,0,0 / 0,0,0 |
| Watering 2 | 7:04 | 7:46.13 | 200 Wood | 79,36,212 / 0,0,0 / 0,0,0 |
| Speed 4 | 7:51 | 8:38.28 | 500 Carrot | 47,2276,0 / 0,0,0 / 0,0,0 |
| Watering 3 | 7:51 | 8:38.40 | 800 Wood | 47,1476,0 / 0,0,0 / 0,0,0 |
| Fertilizer 1 | 7:51 | 8:41.46 | 500 Wood | 47,976,0 / 0,0,0 / 0,0,0 |
| Expand 4 | 7:57 | 8:46.22 | 100 Wood + 50 Carrot | 71,1020,10 / 0,0,0 / 0,0,0 |
| Sunflowers 1 | 8:59 | 9:37.67 | 500 Carrot | 49,1852,16 / 0,0,953 / 0,0,0 |
| Watering 4 | 9:29 | 10:36.11 | 3200 Wood | 219,12,226 / 0,0,1427 / 0,0,249.26 |
| Grass 4 | 9:59 | 11:02.18 | 2500 Wood | 283,12,626 / 0,0,1427 / 0,0,234.94 |
| Speed 5 | 10:08 | 11:18.06 | 1000 Carrot | 123,1832,2 / 0,0,1427 / 0,0,219.56 |
| Mazes 1 | 10:18 | 11:18.10 | 1000 Weird | 123,1832,2 / 0,0,427 / 0,0,219.41 |
| Megafarm 1 | 10:48 | 11:43.74 | 2000 Gold | 123,1832,2 / 0,0,83 / 16,0,189.87 |
| Pumpkins 1 | 11:05 | 11:51.30 | 500 Wood + 200 Carrot | 499,2220,18 / 0,0,83 / 16,0,173.7 |
| Expand 5 | 11:32 | 12:19.23 | 1000 Pumpkin | 347,3288,132 / 68,0,95 / 16,0,120.58 |
| Carrots 4 | 11:53 | 12:44.24 | 6250 Wood | 1747,54,814 / 68,0,2213 / 16,0,72.62 |
| Pumpkins 2 | 11:53 | 12:47.24 | 1000 Carrot | 1723,262,26 / 68,0,2217 / 16,0,67.51 |
| Megafarm 2 | 12:48 | 13:48.77 | 8000 Gold | 1787,1382,186 / 68,0,209 / 0,0,392.19 |
| Polyculture 1 | 13:19 | 14:16.95 | 3000 Pumpkin | 1955,2622,440 / 92,0,257 / 0,0,276.57 |
| Pumpkins 3 | 13:34 | 14:27.45 | 4000 Carrot | 1531,2094,48 / 92,0,257 / 0,0,231.14 |
| Fertilizer 2 | 13:34 | 14:27.49 | 1500 Wood | 1531,594,48 / 92,0,257 / 0,0,231.14 |
| Trees 4 | 13:38 | 14:34.13 | 4800 Hay | 35,782,1248 / 92,0,257 / 0,0,204.16 |
| Watering 5 | 13:43 | 14:44.70 | 12800 Wood | 1251,78,1440 / 92,0,257 / 0,0,153.45 |
| Cactus 1 | 14:01 | 15:42.71 | 5000 Pumpkin | 891,1310,1020 / 8772,0,401 / 0,0,339.1 |
| Expand 6 | 14:35 | 15:42.75 | 8000 Pumpkin | 891,1310,1020 / 772,0,401 / 0,0,339.1 |
| Mazes 2 | 14:47 | 16:01.78 | 12000 Cactus | 891,1310,1020 / 484,3336,5786 / 0,0,263.34 |
| Dinosaurs 1 | 14:47 | 16:01.82 | 2000 Cactus | 891,1310,1020 / 484,1336,5786 / 0,0,263.34 |
| Polyculture 2 | 15:22 | 16:39.87 | 10000 Bone | 891,1310,1020 / 484,1108,5786 / 0,26,223.87 |
| Megafarm 3 | 16:03 | 17:39.24 | 32000 Gold | 1731,1022,880 / 484,1108,390 / 40,26,1030.48 |
| Carrots 5 | 16:26 | 17:56.02 | 31250 Wood | 7955,114470,1128 / 484,1108,390 / 40,26,898.92 |
| Watering 6 | 16:36 | 17:56.05 | 51200 Wood | 7955,63270,1128 / 484,1108,390 / 40,26,898.92 |
| Pumpkins 4 | 16:36 | 18:02.12 | 16000 Carrot | 8091,89158,760 / 484,1108,390 / 40,26,851.1 |
| Pumpkins 5 | 16:52 | 18:16.56 | 64000 Carrot | 6347,90086,488 / 484,1108,390 / 40,26,734.81 |
| Expand 7 | 17:23 | 18:52.55 | 64000 Pumpkin | 6443,93774,6904 / 4404,1108,1590 / 40,26,454.51 |
| Fertilizer 3 | 17:23 | 18:52.58 | 9000 Wood | 6443,84774,6904 / 4404,1108,1590 / 40,26,454.51 |
| Cactus 2 | 17:32 | 19:02.53 | 20000 Pumpkin | 6443,84774,1800 / 8740,1108,1830 / 40,26,389.53 |
| Mazes 3 | 17:42 | 19:17.72 | 72000 Cactus | 6443,84774,1800 / 6904,44317,27020 / 40,26,298.91 |
| Megafarm 4 | 18:23 | 20:03.42 | 128000 Gold | 6499,84774,1594 / 6904,44317,1264 / 40,26,1004.33 |
| Cactus 3 | 19:07 | 20:44.34 | 120000 Pumpkin | 12859,86790,16570 / 8104,44317,2944 / 40,26,362.79 |
| Mazes 4 | 19:23 | 20:59.35 | 432000 Cactus | 12859,86790,16570 / 1984,7057,76304 / 40,26,202.34 |
| Dinosaurs 2 | 19:23 | 21:01.86 | 12000 Cactus | 12859,86790,16570 / 760,74005,90976 / 40,26,163.32 |
| Dinosaurs 3 | 19:27 | 21:01.89 | 72000 Cactus | 12859,86790,16570 / 760,2005,90976 / 40,26,163.32 |
| Dinosaurs 4 | 19:44 | 21:30.23 | 432000 Cactus | 10555,84486,11930 / 17608,43693,179392 / 40,26,1528.58 |
| Dinosaurs 5 | 20:47 | 22:35.61 | 2592000 Cactus | 10555,84486,7738 / 6496,92943,254933 / 40,26,514.72 |
| Fertilizer 4 | 20:47 | 22:35.65 | 54000 Wood | 10555,30486,7738 / 6496,92943,254933 / 40,26,512.61 |
| Leaderboard 1 | 24:49 | 27:13.20 | 1000000 Gold + 2000000 Bone | 8635,28438,7594 / 6496,76911,4373 / 104,826,45.85 |

### Local Retests of Historical Routes

2026-11-16 comparison between the adopted source and the pre-edit frozen source under vanilla zero-inventory reset goals, both using seeds 1..4, 60s wall-clock per batch, up to 4 workers, both exceeding 7,200 cumulative game-seconds:

| Version | Completed Runs / Cumulative Game-s | Mean / SD / SE (s) | Per-Run Game-s |
| --- | --- | --- | --- |
| Pre-edit 8-drone / P1 / C2 / D4 | 4 / 9938.395685 | 2484.598921 / 29.514382 / 14.757191 | 2445.382402, 2471.831149, 2495.889700, 2525.292433 |
| Video opening + P3 / 16-drone / P6 / C3 / D5 | 4 / 8336.497189 | 2084.124297 / 28.117375 / 14.058687 | 2117.298809, 2106.540809, 2058.985647, 2053.671923 |

All four runs met the original goal, saving 400.474624s on average (16.1%). Re-running the final official path on seed 1 reproduced 2117.298809458s to the nanosecond, ending with only the main drone wearing the Straw Hat. Original 7,200s session reports were `.codex/reset-global-20261116/session-{ground-baseline,ground-final-80}.json` (raw materials cleaned up on 2026-11-17); single-run, source/assembly/asset fingerprints, and other screening receipts were in `results.json` in the same directory. Local seeded RNG differs from the official leaderboard's cryptographic RNG and cannot be treated as an uploaded score. `ty` still reports 14 pre-existing `Measure`-related type errors; added opening and investment code has zero diagnostics, without claiming zero pre-existing diagnostics.

2026-11-18 retest: after the simulator added vanilla digging speed and related mechanics, `Expand 7` was moved from "after Pumpkins 4" to "after 16 drones + Pumpkins 6" (harvesting at 32× per-tile yield before expanding). Each version ran 6 runs (seeds 1..6), all exceeding 7,200 cumulative game-seconds, with every run completing cleanly and reaching the goal:

| Version | Completed Runs / Cumulative Game-s | Mean / SD / SE (s) | Per-Run Game-s |
| --- | --- | --- | --- |
| Before: expand to 16×16 before scaling to 16 drones | 6 / 12501.329221 | 2083.554870 / 25.257545 / 10.311350 | 2119.717424, 2096.451698, 2076.741963, 2036.530261, 2092.442328, 2079.445547 |
| After: scale to 16 drones + P6 before expanding | 6 / 12200.017530 | 2033.336255 / 22.710400 / 9.271482 | 2060.433133, 2047.503433, 2010.876070, 1995.382041, 2046.865770, 2038.957084 |
| After: persistent checkerboard trees | 6 / 12086.022442 | 2014.337074 / 26.233456 / 10.709764 | 2050.439948, 2041.598089, 1987.280446, 1979.187188, 2021.319454, 2006.197317 |
| Switch to grass to replenish Hay when low on seed stock | 6 / 12108.578629 | 2018.183899 / 31.158944 / 12.720819 | 2065.077243, 2056.199263, 1988.644030, 1986.041437, 2004.878402, 2008.266846 |
| Stop tile reroll on low stock + fixed Trees upgrade to level 3 | 6 / 12114.398064 | 2019.066344 / 32.155767 / 13.128025 | 2073.524053, 2046.350057, 1993.049302, 1980.677081, 2000.569247, 2020.228086 |
| Pay Fertilizer 1 immediately after Sunflowers 1 | 6 / 12072.137755 | 2012.022959 / 28.698110 / 11.715980 | 2062.584747, 2035.921123, 1985.330193, 1984.843245, 1993.052821, 2010.406044 |
| Pre-poly two-drone zoned mixed farming + front-loaded flip for 6×6 first maze | 6 / 11926.313691 | 1987.718948 / 31.943757 / 13.040984 | 2038.997439, 2017.356789, 1953.434178, 1961.070740, 1961.459255, 1993.995289 |
| Single-batch cactus supply for Poly 2/3 and Maze 2 | 6 / 11906.161805 | 1984.360301 / 30.735433 / 12.547688 | 2033.895023, 2015.719907, 1954.840606, 1958.037636, 1958.552901, 1985.115732 |
| Post-first-power mixed orchard + merged cactus order | 6 / 11800.763784 | 1966.793964 / 23.001753 / 9.390426 | 1999.447862, 1995.118075, 1938.555017, 1956.950149, 1946.700057, 1963.992625 |

Paired comparison was 6/6 faster, saving 59.284291 / 48.948265 / 65.865893 / 41.148220 / 45.576558 / 40.488463s per seed, mean saving 50.218615s (paired sample SE 4.192). The persistent mixed-tree version saved another 18.999s over the prior row (paired sample SE 4.138), report `.codex/tmp/fr-session-m1.json`. Before reordering, `Expand 7` idled 77.5s after `Pumpkins 4`; after reordering, once 16 drones + P6 were online it took only 14.8s. Reports: `.codex/tmp/fr-session-{base,new}.json` (same seed list, per-run status, totals, mean/SD/SE). Not live-tested or deployed; not an uploaded score.

2026-11-19 single-batch cactus supply: `early_companion_upgrade()` merged the 14,000 cactus for D1/D2 with the 12,000 cactus for Maze 2 into one `cactus_stock(14000+size²·8+12000)` call and bought `Maze 2` before the two snakes, saving one cactus cycle and one field clear/rebuild. Paired on seeds 1..6: 5/6 faster, saving 5.102416 / 1.636882 / −1.406428 / 3.033104 / 2.906354 / 8.879557s per seed, mean saving 3.358648s (paired SE 1.408, ~2.4×SE). Report `.codex/tmp/reset-fast/fr-session-cactus-once.json`. Not live-tested or deployed.

2026-11-18 split reconciliation (then-current version on seed 83 finished in 2040.772028s vs. video same-seed 1683.13s, gap 357.64s):

| Stage | Video | Local Version | Segment Delta |
| --- | --- | --- | --- |
| Start → Sunflowers 1 | 477.89 | 578.93 | +101.04 |
| Sunflowers 1 → Polyculture 1 | 217.98 | 315.22 | +97.24 |
| Polyculture 1 → Mazes 2 | 355.09 | 424.21 | +69.12 |
| Mazes 2 → Dinosaurs 5 | 417.44 | 456.50 | +39.06 |
| Dinosaurs 5 → Finish | 214.73 (snakes 161.46 + gold 53.27) | 265.91 (gold 87.70 + snakes 178.21) | +51.18 |

Compliance adjustment: the video's 53.27s endgame gold used a now-patched maze exploit, whereas local compliant gold farming took 87.70s; substituting compliant gold time puts the estimated gap at 323.20s (+19.2%) rather than 357.64s. This is an estimate, not proven recoverable time. Local endgame two D5 snakes totaled 178.21s for 2,000,800 Bone (at D5's 16×length², lengths 255 and 245; `dinosaur_finish 129/130` in logs is the length when switching to `fill_main_cycle`, not the final settlement length), 16.75s slower than the video's 161.46s—same order of magnitude and not the main gap.

Seed-1 milestones for that run: Sunflowers unlocked at 603.65s; Poly 1 at 901.93s; 2 drones 984.83s, 4 drones 1088.30s; Poly 2/3 at 1269.30 / 1323.36s; 8 drones 1389.96s, 16 drones 1636.11s; investments finished at 1850.16s; final unlock at 2117.298809s. Terminal stock: 906 Bone, 104 Gold, 163.513 Power, with 161,880 Wood / 201,560 Cactus still left over from co-production and full-field batches (not yet proven minimal). Earlier `request 528` invalidated its session via `bone_incomplete_cycle` on run 2, so the public record remained `request 506` full statistics at 2507.696s; passing 4 runs did not exhaust all random boards.

### Josh 28:03 Video: Stage Goals and Route Differences

Source: [Josh: WORLD RECORD FULL RESET (28:03)](https://www.youtube.com/watch?v=hdBSvuOim74), published 2025-11-09. On 2026-11-16 we read the description, comments, and author replies, and inspected 41 actual 1080p video frames across stages. The finish log reads `Unlocks.Leaderboard 1 || Time: 28:3.13`; the screen shows `simulate("Main2.0", {}, {}, {}, 83, 1)`, serving as a single-seed route showcase by the author rather than a current public leaderboard entry or local full-statistics score. All times below come from the in-game log on screen (YouTube playback time typically lags by ~1.6–1.9s). Raw frames, public replies, 67-upgrade transcription, and checks live in `.codex/sources/videos/youtube-hdBSvuOim74/`, indexed by `frame-manifest.json` and `observations.json`.

| Game-Time Window | Stage Goal | Visible Field & Upgrade Log |
| --- | --- | --- |
| 0:00 → 2:10.38 | Open planting, speed, and carrots | Expand 1 0:41.02, Plant 1 0:41.65, Speed 1 1:03.47, Expand 2 1:15.62, Speed 2 1:33.08, Carrots 1 2:10.38; expands from 1×1 to 1×3 and 3×3 |
| 2:10.38 → 5:54.13 | Enter 6×6 via low-tier mixed farming | Keeps grass, bush, and carrot together; Grass 2 3:47.91 first, then Trees 1/2, Expand 3, Carrots 2, Speed 3 5:36.29, Watering 1, Expand 4 5:54.13 |
| 5:54.13 → 7:57.89 | Fund carrots and first-power prerequisites | Watering 2 6:15.61, Carrots 3 7:01.77, Grass 3 7:35.37, Sunflowers 1 7:57.89; Trees 3 / Grass 4 not bought yet |
| 7:57.89 → 10:20.63 | Speed up under power and fund pumpkin seeds | Power 0 at 8:03.377, Power 5 at 8:18.378, Power 125 at 8:58.385; buys Fertilizer 1 8:49.59, Speed 4 8:55.49, Watering 3 9:15.35, then Pumpkins 1/2 |
| 10:20.63 → 11:35.87 | Pay for first Polyculture with pumpkins | Local pumpkin merges and dead pumpkins visible; Polyculture 1 11:35.87 |
| 11:35.87 → 12:34.61 | Backfill tech and unlock first child drone | Trees 3, Fertilizer 2, Watering 4, Speed 5 12:08.32, Mazes 1 12:13.51, Megafarm 1 12:34.61 |
| 12:34.61 → 15:20.13 | Dual-drone yield catch-up and expand to 12×12 | Expand 5, Grass 4, Trees 4, Watering 5, Fertilizer 3, Carrots 4, Pumpkins 3, Expand 6 15:16.84, Cactus 1 15:20.13 |
| 15:20.13 → 16:16.89 | First cactus batch opens D2 dinosaurs | Dinosaurs 1/2 bought at 16:16.84 / 16:16.89 |
| 16:16.89 → 17:30.91 | Run two early snakes to fund higher Polyculture | Runs dinosaurs directly on 12×12; Polyculture 2 16:46.15, Polyculture 3 17:30.91, leaving only 500 Bone |
| 17:30.91 → 20:48.60 | Alternate high-tier Poly and gold to reach 16 drones | Mazes 2, Megafarm 2 18:05.11, Megafarm 3 18:54.92, Grass 5, Trees 5/6, Fertilizer 4, Watering 6/7, Mazes 3 19:58.96, Megafarm 4 20:48.60; frames at 17:38 and 17:58 show normal traversal inside 12×12 mazes |
| 20:48.60 → 21:56.21 | Build production package for higher dinosaur yield | Carrots 5/6, Pumpkins 4/5/6, Expand 7 21:26.21, Cactus 2/3 21:56.17/.21; 16×16 map, 16 drones |
| 21:56.21 → 24:28.40 | Concentrated cactus farming to buy D5 | Dinosaurs 3/4 24:09.62/.67, Dinosaurs 5 24:28.40; video genuinely pays extra cactus investment for higher endgame bone yield |
| 24:28.40 → 27:09.86 | Two D5 snakes complete final bones | ~1.04M Bone after first snake, ~2.08M after second; buys Mazes 4 at 27:09.86 (2:41.46 elapsed between milestones) |
| 27:09.86 → 28:03.13 | Final 1M gold and leaderboard unlock | Dense drones parked in bottom-left 4×4 while rest grows natural grass; Gold 577k at 27:43.125, 963k at 28:02.073, Leaderboard 1 at 28:03.13. This 53.27s uses now-patched maze spam and cannot be ported directly |

**Maze boundary.** The user's observation of "4×4 dense drone gold spamming" matches the endgame frames. The [video description](https://www.youtube.com/watch?v=hdBSvuOim74) notes that maze spam would be patched; an [author reply](https://www.youtube.com/watch?v=hdBSvuOim74&lc=UgzetcKh1HkkEqg0ZJJ4AaABAg) states "The only thing broken is the maze strat - it got patched out", and [another reply](https://www.youtube.com/watch?v=hdBSvuOim74&lc=UgzJke5WrkVZIpDpBw14AaABAg) confirms mazes must now be solved legitimately. The video only buys up to `Megafarm 4` (16 drones), does not confirm a "two drones per tile" layout, and offers no source proving exact exploit call order—none of those inferences are recorded as facts. The current simulator's `Treasure.repositioning` re-entrancy guard, unharvestable state during relocation, and 301-harvest cap can be verified statically, but cannot alone reconstruct the exact legacy patch. Early legitimate maze solving and endgame spam are evaluated separately.

**Comparison against the pre-edit route.** The baseline uses the existing complete seed-1 report `.codex/gemini-reset-maze-20261115/final-reset-seed1.json` (raw materials cleaned up on 2026-11-17; 40:45.382, goal reached), whose frozen source matches the pre-edit Python AST aside from later comments. Video seed 83 and local seed 1 are not matched causal trials; the table below pinpoints route divergence without promising raw deltas as recoverable time.

| Milestone | Video Game-Time | Pre-Edit Seed-1 Game-Time | Pre-Edit Lag |
| --- | --- | --- | --- |
| Grass 2 | 3:47.91 | 7:34.91 | 3:47.00 |
| Speed 3 | 5:36.29 | 5:45.49 | 0:09.20 |
| Expand 4 (6×6) | 5:54.13 | 9:22.82 | 3:28.69 |
| Carrots 3 | 7:01.77 | 12:48.29 | 5:46.52 |
| Sunflowers 1 | 7:57.89 | 14:28.25 | 6:30.36 |
| Polyculture 1 | 11:35.87 | 19:18.85 | 7:42.98 |
| First 2 Drones | 12:34.61 | 20:17.14 | 7:42.53 |
| 8 Drones | 18:54.92 | 25:17.61 | 6:22.69 |
| Polyculture 2/3 | 16:46.15 / 17:30.91 | Never bought | Pre-edit stayed at Poly 1 |
| Endgame Package | 16 drones / Cactus 3 / D5 | 8 drones / Cactus 2 / D4 | Requires full ROI recomputation |

The video already led by 7:42.98 before `Polyculture 1`, before buying `Mazes` at all—endgame maze spam cannot explain that gap. Meanwhile `Speed 3` differed by only 9.20s, ruling out a vague "late speed upgrade" explanation. The real divergence is structural: the video buys `Grass 2` first, then `Trees 2` / `Carrots 2` / 6×6, water + `Carrots 3`, and first power; our pre-edit route pushed `Trees 1`, `Expand 3`, `Speed 3` before `Grass 2`, and paid for `Trees 3` and `Grass 4` before power. The video delays both `Trees 3` and `Grass 4` until after power. Prefix resource ledgers and power timing must be compared holistically rather than judging one swap by instantaneous lead.

A second major midgame divergence is running early D2 dinosaurs to spend 60,000 Bone on `Polyculture 2/3` before scaling up production, whereas pre-edit stayed at Poly 1 all run. Historically we tested D1 bones for Poly 2: on 2026-11-12, 3-seed full mean was 2749.113418634s vs. adopted 2751.645866159s (2.532447525s faster on average, but seed 3 was 18.739022583s slower, so it was dropped). The generator script `.codex/reset-persistent-20261112/make_poly2.py` (cleaned up on 2026-11-17) merely spliced one short snake and one Poly buy ahead of existing `staged_supply` while keeping all downstream tiers and endgame packages unchanged; three `ground-funded-poly2-s*.json` files held full outputs. That local splice never evaluated the video's `D2 → Poly 3` plus `16 drones / C3 / D5` package and cannot justify locking Poly 1 all run. Under current `5 << polyculture`, Poly 1 → 3 raises hit multipliers 4× (10× → 40×); full costing must bundle the early 14,000 Cactus for D1/2, actual apple costs, clear/rebuild overhead, and downstream Weird/Wood co-production into one route.

The author also confirmed [natural grass growth to skip `plant`](https://www.youtube.com/watch?v=hdBSvuOim74&lc=UgwbT_kL7TvliM9JDzt4AaABAg), cocktail sort for cactus, and search-then-shortcut Hamiltonian loops for dinosaurs. Pre-edit `tick_cell` already used natural grass, so that is not a new gain; unconfirmed comment guesses never replace frames or source code.

Earlier omissions stemmed from over-prioritizing "directly portable public code" and prematurely deprioritizing the entire video because the endgame maze exploit was patched. Auditing the pre-edit script and old cost logs showed the core flaw was treating our fixed upgrade order and per-purchase farming as hard boundaries without a full-route cost table keyed to final unlock time:

- **Power ordering was never swap-costed.** The entry script rigidly bought `Trees 3`, `Grass 4`, etc. before `Sunflowers` and power; those yield techs do not boost sunflower output directly, yet left subsequent work unpowered. Compare earlier power funding against all downstream speedable work first to see which techs truly belong before power.
- **Only one local splice of higher Polyculture was tested.** The Poly 2 result above did not justify freezing Poly 1, nor did it cover Poly 3, purchase timing, or re-costing downstream techs at the higher rate. A slight mean gain with single-seed regression called for deeper analysis rather than closing higher Polyculture.
- **Mixed planting existed, but lacked multi-upgrade planting and wait scheduling.** `basic(cost)` farmed strictly for the immediate next unlock; `tick_cell` did not actively replant carrots while still short on Hay, then swept the full field. Leaving unripe crops standing is not equivalent to "growing long-cycle crops on most tiles while tight-looping grass on a few tiles"; plan crop ratios, revisits, and purchases around upcoming demand and maturity times.
- **Combined costing was missing.** The old D5 rejection priced extra cactus at 8-drone/C2 rates, while the historical 16-drone negative ran under a different fixed tech order; neither costed the combined `16-drone / C3 / D5 + high-Poly` package. With no complete cost table on record, it was logged as an omission rather than an eliminated approach. At first order, `8 → 16` drones and `C2 → C3` cut parallelizable cactus time to ~1/4, easily warranting inclusion in initial screening before adding extra tech and serial costs.

Shared rules for power swap-costing, per-tier Polyculture, growth-wait overlap, and route cost tables are documented in [Reset Leaderboard Tech-Path Costing](../../README.md#reset-leaderboard-tech-path-costing). Directional notes already existed, yet execution had skipped producing the actual ledger—not because simulation was too slow or complex. Future rough-costing tables must separate calculated, mechanically refuted, and uncalculated entries before picking representatives to code. Video studies must log stage goals, unlock times, map/drone count, key stocks, and visible actions, flagging version differences per mechanic and eliminating only proven-invalid segments.

### Reproducing Opening Planting and Movement

On 2026-11-16 we inspected 68 additional consecutive/stage frames from the same video: 3×3 at 150–160s playback (0.5s intervals), 6×6 at 420–426s playback (0.5s intervals), plus 34 frames from start to first power. Actual playback positions and SHA256 hashes were saved in `.codex/reset-global-20261116/video/frames-{150,420,stages}.json` (raw materials cleaned up on 2026-11-17). Coordinates below place `(0,0)` at bottom-left and are not a source transcription; fixed layouts and moves are visually confirmed, while unshown scheduling rules still require local candidate testing.

The repeated omission happened because reading upgrade timestamps was conflated with understanding the opening algorithm: the earlier 41 sparse frames missed full tours, and existing `basic(cost)` mixed farming was mistakenly treated as equivalent to the video's layout. The true differences lay in fixed per-tile crop ratios, grass visit cadence, and post-expansion ratio switches; swapping tech order alone kept the old supply bottleneck. The fix—recording tile/position changes from consecutive frames, writing a minimal reproduction of confirmed actions, and comparing full runs—was merged into the [Shared Workflow](../../README.md#reset-leaderboard-tech-path-costing).

The 3×3 mixed frames show grass at `(0,0)/(0,1)`, carrots at `(1,0)/(1,1)/(2,2)`, and bushes on the remaining 4 tiles. Visible tour: `(0,1) → (1,1) → (1,2) → (1,0) → (2,0) → (2,1) → (2,2) → (0,2)` back to grass, then shuttling between the two grass tiles; 6×6 sweeps north by column, wrapping across the boundary into the next column. The candidate's 4-second grass revisit is a bounded implementation choice, not a claimed exact threshold from the author's source.

On 2026-11-19 the full video was saved locally at `.codex/sources/videos/youtube-hdBSvuOim74/source-1080p.mp4` (1920×1080, 28:15.61, specially permitted by the user and excluded from `.codex` size limits), eliminating reliance on external players or sparse frames. Frame-extraction commands, crop parameters, and the pitfall that "both the drone and decorative UFOs are orange saucers and must be distinguished by trajectory" are documented in [`path-analysis.md`](../../../.codex/sources/videos/youtube-hdBSvuOim74/path-analysis.md). Full-res review confirmed 3×3 is still 2 grass + 3 carrots + 4 bushes (`frames-path/field-0155.png`), and 1×2 has both tiles as grass (`field-0062.png`); our then-current `nursery` "1 grass tile + 2–6s dwell" vs. the video's 2 grass tiles had not yet been head-to-head tested on identical seeds.

| Map / Stage | Visible Planting Layout | Movement & Revisit Pattern |
| --- | --- | --- |
| 1×3, Plant unlocked | Initially middle bush with grass on both ends; after Speed 1, two bottom bushes and top grass | Vertical loop harvesting/replanting to gather Hay and Wood together; Expand 1 and Plant 1 bought back-to-back at 41.02 / 41.65s (30 + 50 Hay), proving both were funded before expanding—cannot copy legacy expand-then-loop-for-50-Hay |
| 3×3, post-Carrots 1 | Grass `(0,0)/(0,1)`; carrots `(1,0)/(1,1)/(2,2)`; bushes `(0,2)/(1,2)/(2,0)/(2,1)` | Consecutive frames show north-wrapping sweeps across middle and right columns, returning via top-left to the two grass tiles, then tight-looping between them; cannot simply note "mixed farming" while running our own full-field order sweep |
| 4×4, post-Expand 3 | Tree/carrot checkerboard with adjacent grass tiles kept in the right column | Column sweep harvesting grass while waiting on other tiles; separate natural grass immediately after expansion from the finalized layout |
| 6×6, pre-Carrots 3 | Trees on odd checkerboard tiles; among remaining tiles, `x=0/3` planted with carrots and rest left as grass (18 trees + 6 carrots + 12 grass) | Northward column loop; cannot plant carrots on every non-tree tile or seed Hay consumption chokes downstream growth |
| 6×6, post-Carrots 3 | Keeps odd checkerboard trees; among remaining tiles, `x=0/3` left as grass and rest switched to carrots (18 trees + 12 carrots + 6 grass) | Consecutive and surrounding frames confirm the ratio shift; post-upgrade layout switch and maturity revisits must be reproduced together |

### Unlock Routes and Phase B Native Pairing

A1 delayed the 6,250-Wood `Carrots 4` until after `Poly 1` and merged pumpkin supply for `Expand 7` and `Cactus 2`, lowering the 6-run mean from 1,618.148s to 1,614.289s. None of A2's four tweaks (orchard, power, shared maze, pumpkins) improved further. A3's 51-purchase route unlocked cleanly on all 6 runs at mean 1,905.653s; dropping `Fertilizer 2` and `Polyculture 2` too gave a 49-purchase route passing 6/6 runs at mean 2,109.394s. Actual purchase count varies by route; leaderboard success is judged by `goal_reached` and `Leaderboard=1`. 49 purchases is a verified upper bound, not yet a proven minimum.

| Recipe | Purchases | Pass / 0-Warn | Mean (Game-s) | Δ A2 | Wall-s | Native Nodes / Syntax Wall-s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `b12_a3_prune_fert4__dino_small` | 59 | 12/12 / 10 | 1581.584 | — | 40.666 | 17,818 / 0.533 |
| `b12_phase_a2__dino_small` | 60 | 12/12 / 12 | 1593.446 | — | 34.577 | 17,824 / 0.574 |
| `b12_phase_a2__pumpkin_dino` | 60 | 12/12 / 12 | 1600.873 | — | 41.358 | 18,072 / 0.560 |
| `b_a3_prune_fert4` | 59 | 6/6 / 6 | 1612.392 | -1.897 | 22.336 | 15,339 / 0.502 |
| `b_a3_prune_fert4__pumpkin_dino` | 59 | 6/6 / 5 | 1592.000 | -22.289 | 26.135 | 18,066 / 0.516 |
| `b_a3_prune_fert4__pumpkin_slim` | 59 | 6/6 / 5 | 1621.464 | +7.175 | 23.010 | 15,587 / 0.514 |
| `b_phase_a2` | 60 | 6/6 / 6 | 1614.289 | +0.000 | 21.954 | 15,345 / 0.499 |
| `b_phase_a2__dino_small` | 60 | 6/6 / 6 | 1589.208 | -25.081 | 25.209 | 17,824 / 0.493 |
| `b_phase_a2__pumpkin_dino` | 60 | 6/6 / 6 | 1594.407 | -19.882 | 25.787 | 18,072 / 0.494 |
| `b_phase_a2__pumpkin_slim` | 60 | 6/6 / 5 | 1633.580 | +19.290 | 22.407 | 15,593 / 0.500 |
| `bx_b_boundary49` | 49 | 6/6 / 6 | 2109.394 | +495.104 | 37.291 | 15,239 / 0.604 |
| `bx_b_cactus_cache` | 60 | 6/6 / 5 | 1576.144 | -38.146 | 28.042 | 16,252 / 0.908 |
| `bx_b_clean` | 60 | 6/6 / 5 | 1575.017 | -39.272 | 28.500 | 16,246 / 0.608 |
| `bx_b_clean_safe` | 60 | 12/12 / 12 | 1600.545 | — | 40.761 | 16,261 / 0.599 |

`b12_` and the zone-safe build used seeds 1–12; all others used seeds 1–6. Native C# parser nodes are counted by walking `Node.slots`. Removing legacy entry helpers in `b_clean` reproduced the cross-zone tilling warning. `b_cactus_cache` reused the current tile's reading inside C2/C3 continuous chains and averaged 1.126s slower than the same baseline. Weird Substance top-ups for C1 (5,760), C2 (27,000), and endgame (650,000) kept the original algorithm. Per-purchase, per-field, per-snake, and wall-clock data for Phase B live in `.codex/tmp/fastest-reset-v2/phase_b_audit.json`.

| Eight Buckets (Game-s) | official | phase_a2 | a3_prune_fert4 | phase_a2__pumpkin_slim | a3_prune_fert4__pumpkin_slim | phase_a2__dino_small | phase_a2__pumpkin_dino | a3_prune_fert4__pumpkin_dino | b_clean_safe | 19:41.71 Split |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Pre-Poly Farming | 690.037 | 685.320 | 690.832 | 687.035 | 686.167 | 705.437 | 696.168 | 705.255 | 684.890 | 522.940 |
| Post-Poly Farming | 68.513 | 72.227 | 67.317 | 73.258 | 68.264 | 72.915 | 72.491 | 67.712 | 83.170 | 77.510 |
| Sunflowers | 99.138 | 100.755 | 101.175 | 101.873 | 102.500 | 101.852 | 103.538 | 101.495 | 105.918 | 59.210 |
| Pumpkins | 196.922 | 201.722 | 204.098 | 213.588 | 216.232 | 202.112 | 216.093 | 217.263 | 203.883 | 119.780 |
| Weird Substance | 3.132 | 3.678 | 3.013 | 2.397 | 3.065 | 3.872 | 4.618 | 3.878 | 4.477 | 24.640 |
| Mazes | 211.573 | 213.268 | 212.685 | 212.635 | 212.575 | 213.413 | 214.728 | 213.638 | 214.785 | 162.470 |
| Cactus | 124.978 | 125.347 | 124.990 | 125.442 | 124.775 | 125.512 | 125.410 | 125.142 | 124.998 | 81.350 |
| Dinosaurs | 209.540 | 209.537 | 209.538 | 209.543 | 209.543 | 170.187 | 170.193 | 170.188 | 170.195 | 133.650 |
| **First 6 Buckets** | 1269.314 | 1276.970 | 1279.121 | 1290.786 | 1288.802 | 1299.600 | 1307.638 | 1309.242 | 1297.123 | 966.550 |
| **Total** | 1603.833 | 1611.853 | 1613.649 | 1625.771 | 1623.121 | 1595.299 | 1603.241 | 1604.572 | 1592.317 | 1181.550 |

The unprotected dinosaur-only candidate ran a game-random acceptance batch first: 12/12 passed, cumulative 19,002.970 game-seconds, mean 26:23.581, wall-clock 80.17s, but one seed exhausted shared fertilizer during multi-drone mixed farming and triggered `warning_no_item_to_use`. The zone-safe revision restricted cross-zone support writes and checked that fertilizer stock covered active drone count before use. The rejected random batch is archived at `.codex/tmp/fastest-reset-v2/accept-fastest-reset-rejected-dino.json`.

The timed build uses exclusive attribution across nested `get_time()` intervals; extra calls shift resources and timings on some seeds. Parallel sunflower strips count under Mazes, co-produced Weird Substance counts under the primary crop task, and unannotated early time splits into Pre-/Post-Poly farming around Poly 1. The 19:41.71 split comes from an external breakdown (0.16s rounding difference in table total). Across six timed runs of that candidate, the two D1 snakes yielded 9,801 and 225 Bone, and the two D5 snakes yielded 1,040,400 and 960,400 Bone at lengths 255 and 245 with zero zero-delta retries. All 32 multi-drone full-field pumpkin harvests per run matched expected pumpkin and Weird Substance totals. Terminal leftovers across six runs: 826 Bone, 104 Gold, 3,580–4,308 Weird Substance, and 701.971–1,030.689 Power.

The dinosaur bucket saved 39.342s over timed A2, leaving a 330.573s gap to the 19:41.71 reference across the first six buckets.

## Eliminated and Unused Approaches

**2026-12-28** · Longer parallel mazes during both snakes. Keep 13 workers in a 5-wide maze with 400 gold per chest. Even 40 extra seconds at 15 chests per second displace only about 59 final-maze chests. A 7-wide maze cannot reuse the same coverage with 13 workers and remains untested. Against 1091.531 s on two Rust seeds, delaying decoding and extending early assistance cost 18.862 s. Keeping the 25-fruit helper and checking collisions through fruit 80 on the last snake cost 8.806 s. Increasing substance and cactus reserves with a final-maze allowance and a low-power exit still cost 5.148 s. Screens took 2.47, 1.45 and 1.48 wall seconds. The first run used timing markers and additional receipt capture and serves only as a diagnostic. The next two used the standard CLI. No candidate advanced. Account for replenishment, rerouting and waits before crediting early gold. See .codex/tests/wave6/resetClock.

**2026-12-28** · At level five on a 16-wide field, tails of 255 and 245 yield 16×(255²+245²)=2,000,800 bones. Full dual-tree routing, helpers for 25 legs and helpers for 34 legs with three-step codes used 89,614, 94,832 and 95,759 native nodes. Against 1,091.531 s on Rust seeds 1–2 they lost 16.275, 7.188 and 6.517 s and stopped there. Screens took 2.36, 1.30 and 1.27 wall seconds. The third variant covered all 65,536 head and target combinations with 57 symbols but saved 8.166 s on one seed and lost 21.200 s on the other. Geometry alone omits purchases, concurrent setup and execution costs. See `.codex/tests/wave4/resetTree/verification.log`.

**2026-12-28** · Delay Pumpkins 5 to 16 drones and replace two level-five batches with four level-four batches on four drones. Equal gross yield still requires additional growth cycles. All three variants passed native syntax and lost against 1091.531 s on Rust seeds 1 and 2. Removing Carrots 6, replanting immediately, and buying Carrots 6 after a 16-drone wood order lost 23.288, 28.745 and 13.723 s respectively (2.67, 2.64 and 2.55 s wall). The first variant also captured raw receipts. The other two used only the standard CLI. No expanded trials. See .codex/tests/wave3/reset16/.

### Phase A1–A3 Recipe Comparisons

A1 used the 1,618.148s frozen control as baseline, while `maze_fixed` paired against the inner-ring pipeline candidate. A2 and A3 used the 1,614.289s A2 route as baseline. Δ = candidate − control. Timed-out runs are excluded from full-run scores. Raw data live in `.codex/tmp/fastest-reset-v2/`.

| Phase | Recipe | Pass | Paired Δ (Game-s) |
| --- | --- | ---: | ---: |
| A1 | `sun_first` | 6/6 | +36.827 |
| A1 | `stage1_prepoly` / `prepoly_fert` / `prepoly_power` | 6/6 each | +131.966 / +130.815 / +143.965 |
| A1 | `prepoly_8x8` / `prepoly_two` | 6/6 each | +164.249 / +127.829 |
| A1 | `delay_carrots4` | 6/6 | **−5.018** |
| A1 | `maze_sizes` / `maze_tree` / `maze3_late` | 6/6 each | +7.647 / +19.324 / +39.833 |
| A1 | `maze_fixed` | 6/6 | +117.551 |
| A1 | `stage2_mazes` | 6/6 | +56.922 |
| A1 | `maze_inner_stock` | 6/6 | +49.040 |
| A1 | `pumpkin_closed` / `pumpkin_split` | 5/6 / 3/6 | — |
| A1 | `pumpkin_merge` | 6/6 | **−7.001** |
| A1 | `weird_tree` | 6/6 | +0.018 |
| A1 | `poly3` | 6/6 (61 buys) | +75.248 |
| A2 | `a2_orchard` full-field 3-crop snake sweep | 6/6 | +105.161 |
| A2 | `a2_orchard_route` full-field + earlier Expand 3 | 6/6 | +171.140 |
| A2 | `a2_order` earlier Expand 3, 4×4 Trees 3 with current orchard | 6/6 | +162.463 |
| A2 | `a2_sun_stock` full-field only for first 6×6 sunflower order | 6/6 | +16.526 |
| A2 | `a2_power_poll` lower poll frequency during growth waits | 6/6 | +0.642 |
| A2 | `a2_power` unified min reserve & restricted flower-zone rotation | 6/6 | +14.632 |
| A2 | `a2_no_margin` drop flower zone, send all 8 drones to small mazes after power | 6/6 | +13.580 |
| A2 | `a2_power_last` endgame power target 1,740 → 1,280 | 6/6 | +1.722 |
| A2 | `a2_maze_shared` 2/4/8 drones sharing one large maze | 6/6 | +70.939 |
| A2 | `a2_pumpkin` straight-line sweep, pre-stock full batch seeds, higher water line from 12×12 | 6/6 | +5.979 |
| A2 | `a2_pumpkin_expand` hot path + buy Expand 6 first, fund Cactus 1 on 12×12 | 6/6 | +22.356 |
| A2 | `a2_pumpkin16` straight-line hot path only on 16×16 / 16 drones | 6/6 | +6.902 |
| A3 | `phase_a2` | 6/6 | +0.000 |
| A3 | `a3_prune_fert` | 6/6 | +10.857 |
| A3 | `a3_prune_water` | 6/6 | +73.934 |
| A3 | `a3_prune_crops` | 6/6 | +42.604 |
| A3 | `a3_prune_late` | 6/6 | +97.739 |
| A3 | `a3_prune_p5` | 6/6 | +190.293 |
| A3 | `a3_prune_poly2` | 6/6 | +152.132 |
| A3 | `a3_prune_early` | 6/6 | +291.364 |
| A3 | `a3_prune_fert1only` | 6/6 | +102.979 |
| A3 | `a3_prune_p1only` | 0/6 | — |
| A3 | `a3_prepoly_min` | 6/6 | +220.953 |
| A3 | `a3_prepoly_sun` | 6/6 | +118.713 |
| A3 | `a3_cactus3_seedlog` | 6/6 | +1.830 |
| A3 | `a3_cactus3_seedbank` | 6/6 | +2.487 |
| A3 | `a3_prune_fert4` | 6/6 | -1.897 |
| A3 | `a3_prune_w6` | 6/6 | +27.435 |
| A3 | `a3_prune_t4` | 6/6 | +17.832 |
| A3 | `a3_p5_only` | 6/6 | +84.605 |
| A3 | `a3_poly2_only` | 6/6 | +20.258 |
| A3 | `a3_cactus3_matched_log` | 6/6 | +2.482 |
| A3 | `a3_cactus3_matched_bank` | 6/6 | +2.487 |

| Attempted Approach | Live / Simulated Performance | Reason & Scope | Reference Code |
| --- | --- | --- | --- |
| 16×16 diagonal bands + 10 bridge tiles with alternating row/column sorting | Same-tech component ran 3 batches × 3 seeds; all 9 batches yielded 131,044 Cactus at 20.08–25.96 game-s per batch | Seed 1 of the 153-cactus chain delivered 29 batches in 58.01s. Scaled by gross yield, the new layout needed ~2.8s/batch to break even; sorting cost far exceeded budget | `5346631`, layout `(x+y)%3!=1` with inter-band bridges, ref `.codex/tests/reset-2449/diagonal181/component.py` |
| Endgame bones before gold | Seeds 1–3 all finished; power targets 1740 / 1530 were 5.65s / 6.04s slower full-run | Kept gold before bones | Call `bones_stock(cost[Items.Bone])` first in the endgame gold branch of `5346631` |
| Power sync only from drones holding matching petals / pre-watering 14–15 petal flowers | All 3 runs completed: sync-only was 0.11s faster, pre-watering was 4.35s slower, combined was 4.95s slower | Kept original power routine | `5346631`; `solar_wave` per-tier Wood threshold from non-empty buckets, pre-watered version spent 3 Water at planting |
| Revisit adjacent high-water carrot while harvesting grass on 3×3 | Seeds 1–6 averaged 1.79s faster, seeds 7–12 averaged 17.89s slower; all paid 60 purchases | First 6 runs unlocked Speed 3 earlier, but gain failed to replicate on the second 6-seed block | `5346631`; during Speed 3 order in `nursery`, revisit south from grass tile, alternating up to 5s once reaching 80 Wood and 140 Hay |
| Wait only for expected full-chain cactus stock | Seed 2 harvested 95 cacti with 58 left on field; workers waited until call budget expired | Switching to actual-stock settlement let seed 6 replant and complete all 60 purchases | `chain_group` waiting on `expected` full-chain stock |
| Convert some 3×3 carrot tiles to grass / harvest power early on first two sunflower columns | Same 6 seeds: grass conversion reached 4 drones 22.48s later on average; early power was 1.19s later | Compared two early-supply variants up to the 4-drone milestone | Switch to grass on purchases 9–12 once holding 25 Carrots, or immediately replant top petals on first two columns in `solar_reserve` |
| Preemptive final-batch harvest during continuous pumpkin waves | Two seeds halted during subsequent cactus delivery with no finish | A few workers were still replanting, leaving stray plants after harvest; first cactus wave waited for 16 Weird consumption but net consumption was only 8. Letting all zones exit before full-field harvest on the last batch passed 12/12 | Reuse intermediate-batch diagonal check on the last batch in `parallel_pumpkin_stock` |
| Standalone comparison of two supply tiers | Persistent pumpkins alone averaged 28:12.325 and 28:16.920 across two 6-run blocks; adding 8-drone stepped cactus saved another 7.08s and 2.36s | Every purchase timestamp and stock through `Pumpkins 1` matched the 28:24.835 build; first block already saved 12.81s by `Mazes 3` and 20.21s by `D5` | Force 8 drones into the original full-field branch in `cactus_stock` to rebuild the persistent-pumpkin-only build |
| Delay fixed loop until half-board on 10×10 for first 10k bones, then top up on 4×4 | Component seed 2 settled only 1,521 Bone on snake 1 (1,746 total across two); pulling loop entry up to ~32 tiles settled 10,026 Bone on all 6 seeds | First snake settles by real count and returns to normal field to top up shortfalls; official entry always restores natural field size | Set `turn_point = 50` for 10×10 in `run_dinosaur_chase_loop` to rebuild half-board variant |
| Expand/shrink dinosaur loop by free 2×2 blocks | Three runs: 2494.922, 2051.755, 2109.617s | Both 12×12 first snake and 16×16 long snakes settled, but required too many steps to reach targets | Attach free squares ahead of head, release body-free leaf blocks at tail |
| Multi-drone zoned chest guarding per maze, chasing active chest along open passages | Three runs: 1929.1, 1960.1, 2006.3s, completing original list | Saved Weird Substance at identical tech, but mapping and collection lengthened full-run time | 2 drones guarding 8×8, 8 drones across four 8×8, endgame four 8×8 × 4 drones rebuilt independently |
| Three child drones pre-farm Hay/Wood/Carrot across orders while main pays the same 60-item table | 6-run mean 1813.797s vs. zoned-pumpkin build 1810.131s (paired SE 4.709s) | This specific cross-order pre-farming split did not improve full-run time | Retain zoned workers after P1 and 8 drones on the same purchase table, recalling at Watering 5 and Pumpkins 5 |
| Endgame four 8×8 mazes, four drones stationed per maze | Two full runs: 1866.044, 1945.142s; run 1 took 131.57s across two batches for 1M gold | Bigger chests saved Weird Substance, but 4-drone zone return trips made actual gold collection slower than 4×4 mazes | Independent tree per maze, 4 zone owners nearest on tree claim chests exclusively, two batches for 1M gold |
| Plant only 12×12 cactus on final field, power on remaining tiles | Net 82,944 cactus per wave; with power 1835.180 / 1789.715s, unused empty space 1810.760 / 1804.959s | Cut terminal leftover cactus to 13,654, but neither run showed full-run gain | Pick smallest square for D5 deficit + 16,448 reserve, harvest sunflowers by petal on remaining columns |
| Endgame 181-tile anti-diagonal connected band replacing full-field sort | Two full runs: 1831.741, 1795.213s, netting 131,044 cactus per batch | Single-pass inversion fix inside bands, but bridge patching, maturity, and cross-batch replanting pushed each batch to ~5s | Keep 2 of every 3 anti-diagonals, add alternating bridges from both sides, verify whole-group harvest after closing |
| 22×22 + D4 replacing 16×16 + D5 | `ebc2133` same seed 83 full run 2049.873 → 2167.443s (+117.57s slower) | Skipping D5 still required a second snake plus extra expansion pumpkins; single run screened out this config | Change `staged_supply` targets to Expand 8, D4 with original 2M Bone settlement |
| Pre-poly two drones sweeping full field | vs. `636b9e0`, seeds 1/83 reached Poly 1 9.70s / 7.80s later | More planting tiles did not finish orders earlier on those two runs | Have `stock_worker` visit all tiles when `not companions` |
| Interleave Expand 5 or merge Expand 5 + Poly pumpkins | On same orchard, seeds 1/83 reached 4 drones 31.14s / 7.47s later (early expand) and 22.30s / 5.82s later (merged) | Fewer pumpkin fields did not deliver both unlocks earlier; not full-run scores | Buy `Expand` before Poly after `Pumpkins 2`; merged `pumpkin_stock` farms combined cost |
| Two-column watered short revisit; 30-Hay first expand; spend surplus wood on fertilizer + infection before first power | Two-column watering was slower to Poly 1 on 6/7 seeds; other two also failed to lead consistently. Post-power reusing `opening_cell` and dropping optional Trees 3 averaged 32:48.374 (6 runs) vs. 32:47.170 without merged cactus (diff 1.205s, paired SE 2.676) | Short screens are not full-route verdicts; the two orchard builds were statistically indistinguishable | Sweep only `x=0,size−1` post-Watering; lower only first-expand 80-Hay threshold; never crowd current Wood order with fertilizer |
| Finish power before buying Grass 3 separately | Session mean 2021.809174 (6/6 passed, 3/6 faster, mean +7.47s slower, paired SE 5.27) | No net gain; closed this reorder. Against same-base M12 at shared `Sunflowers 1` (both 607.86): M13 got first power 0.67s earlier, but Poly 1 was 2.72s later and full run 2.14s slower; the +28.09s vs. M1 already accumulated before Sunflowers | Remove Grass 3 from `opening_technologies()`, add `opening_buy(Unlocks.Grass)` after `solar_reserve()` in `step1()`; report `.codex/tmp/fr-session-m13.json` |
| Buy Sunflowers, then Grass 3, then power | vs. split reference `fr-session-step1split.json`: 0.11s faster, paired SE 6.97, inconclusive/not adopted | Only swapped last two entries of `opening_technologies()` without moving Grass 3 after power, so did not test "power first". Seed 83 log: Sunflowers 1 607.86 → Grass 3 608.09 → `solar_reserve()` 652.77; already 35.52s behind M1 by Carrots 3 | Swap last two entries of `opening_technologies()` to `Unlocks.Sunflowers, Unlocks.Grass`; report `.codex/tmp/fr-session-m12.json` |
| D2 → P2 → Maze 2 → 8 drones → P3 | Session mean 2015.303306 (6/6 passed, 1/6 faster, mean +4.23s slower, paired SE 1.99) | Slower. vs. split baseline `split2-s83`: 8 drones arrived 49.30s earlier, but having both 8 drones + P3 was 2.56s later; maze solving averaged 42.93s, P2 Weird took +2.57s, 16 drones 6.12s later, full run +1.57s | Reorder tail of `eight_drones()` to `companion_dinosaurs()`+`companion_bones(2)` → `buy(Mazes)` → `next_megafarm()` → `companion_bones(3)`; report `.codex/tmp/fr-session-m11.json` |
| Prefer grass at `(size-1,1)/(size-1,2)` during full sweeps | Session mean 2014.938778 (6/6 passed, 3/6 faster, mean +0.60s slower, paired SE 4.93) | Within 1×SE, inconclusive/not adopted. `size > 3` altered both 4×4 and 6×6, not ruling out single-stage gain; on 6×6, `(5,2)` is a tree and `(5,1)` is grass pre-Carrots 3, carrot after | Force grass for `size > 3 and (x, y) in [(size - 1, 1), (size - 1, 2)]` before layout check in `opening_stock`; report `.codex/tmp/fr-session-m10.json` |
| Keep only P2, skip second snake and P3 | Session mean 2030.204679 (6/6 passed, 0/6 faster, mean +15.87s slower, paired SE 2.58) | Skipping second snake and P3 cost 15.87s full-run. `Native/World.cs:3959` bones depend only on length and Dino level; 51.85s was the baseline P2→P3 span, not paired savings | Change `for level in [2, 3]` to `[2]` in `early_companion_upgrade()`; report `.codex/tmp/fr-session-m8.json` |
| Maze 2 → 8 drones → two snakes & P2/P3 | Seed 83 full run 2004.05 (2.09s faster, no 6-run session) | First cactus field (20,736) paid Maze 2 leaving 8,736, pulling 8 drones from 1328.21 to **1218.12 (−110s)**, but pushed snakes and P2/P3 to 1230.69 / 1277.55 / 1329.41; 16 drones (1476.25 vs. 1476.86) and Mazes 3 (1430.94 vs. 1432.41) barely moved. Early 8-drone timestamp wasn't net gain | Move `buy(Unlocks.Mazes)` and `next_megafarm()` before `early_companion_upgrade()`; report `.codex/tmp/m9-s83.json` |
| Single D1 snake for Poly 2, skip D2 and P3 | **Did not finish; 3164.80 is exit time, not a score** | `goal_reached=false`, Leaderboard=0, total Bone 1,172,896: first D5 yielded 1,040,400 normally, second failed with `bone_incomplete_cycle` after ~1200s at 132,496 (=91²×16). **Does not refute D1/P2**; inspect why final snake missed 245 tiles first | `companion_dinosaurs(1, 2000)` + `companion_bones(2, False)` + Maze 2 + 8 drones, skipping D2/P3; report `.codex/tmp/m16-s83.json` |
| Single D1 snake for Poly 2, add D2 & P3 after 8 drones | Seed 83 full run 2110.40 (+104.26s slower) | Slower: P2 snake yielded 10,000 Bone as intended, leaving too little balance for P3, forcing two snakes (40,898 + 10,368) and +42s; current pre-farmed 19,102 Bone at P2 lets P3 finish in one snake | `companion_dinosaurs(1, 2000)` + `companion_bones(2, False)` + Maze 2 + 8 drones + `companion_dinosaurs()` + `companion_bones(3)`; report `.codex/tmp/m17-s83.json` |
| Buy Maze 2 from first cactus field before D1/D2 & snakes | Session mean 2013.411389 (6/6 passed, 3/6 faster, mean −0.93s faster, paired SE 1.39) | Within 1×SE, inconclusive/not adopted. Maze 2 moved from 1279.49 to 1163.05 (−116s), but D1/D2 slipped to 1180.78 while 8 drones (1329.82 vs. 1328.21) and 16 drones (1474.72 vs. 1476.86) barely moved—8 drones is gold-gated | Move `cactus_stock(12000)` and `buy(Unlocks.Mazes)` before `early_companion_upgrade()`; report `.codex/tmp/fr-session-m7.json` |
| Leave 4 grass tiles on 4×4 | Seed 83 full run 2013.83 (+7.69s slower) | Proves only this build is slower: doubling grass from 2 to 4 shifted Sunflowers-1 net stock from 277→297 Hay and 1003→791 Wood; net stock conflates replanting and spending and cannot pinpoint the bottleneck alone | Add `size == 4` branch in `opening_stock` with 4 grass, 4 carrots, 8 trees; report `.codex/tmp/m5-s83.json` |
| Move Trees 1 & Watering 1 ahead of Grass 2 | Session mean 2077.190715 (6/6 passed, 0/6 faster, mean +62.85s slower, paired SE 7.14) | Proves only this build is slower (0/6); does not claim all other purchase orders starve | Move `Trees`, `Watering` two slots earlier in `step1` list; report `.codex/tmp/fr-session-m6.json` |
| Persistent trees on 3×3 once Trees unlocks | Session mean 2018.227523 (6/6 passed, 3/6 faster, mean +3.89s slower, paired SE 8.02) | Within 1×SE, inconclusive/not adopted; full 3×3 sweep takes ~4s, bush matures in 4s vs. tree 7s, boosting Wood on 4 tiles while crowding out carrots and Hay | Switch `size==3` branch in `opening_stock` to plant trees once Trees unlocked; report `.codex/tmp/fr-session-m3.json` |
| Reserve full grass column (opening + persistent) | Session mean 2032.043702 (6/6 passed, 1/6 faster, mean +17.71s slower, paired SE 8.33) | Full grass column did not help either build; Expand 3→4 is 4×4→6×6 (`Native/Helper.cs:106–107`), and full column squeezed both carrots and wood on 4×4 | Restrict carrots to `x > 0` in `opening_stock` + full grass column `get_pos_x() == 0` in `tick_cell`; report `.codex/tmp/fr-session-m4.json` |
| Full grass column in opening layout only | Session mean 2025.004747 (6/6 passed, 2/6 faster, mean +10.67s slower, paired SE 6.51) | Also slower when editing `opening_stock` alone; does not rule out other grass/carrot ratios | Keep only the `opening_stock` change from above; report `.codex/tmp/fr-session-m4b.json` |
| Persistent carrots on all non-tree tiles | Session mean 33:36.609 (6/6 passed, +2.27s slower than persistent mixed) | 2.27s slower full-run, no confirmed gain; only changed `tick_cell` while Trees 2 / Grass 2 ran through `step1` → `opening_stock` | Make carrot condition always true in `tick_cell`; report `.codex/tmp/fr-session-m2.json` |
| Poly 3 while trimming Trees/Carrots tiers | Seed 1 full run 2505.143632s | Trimming base yield kept downstream Weird/Wood rate near old Poly 1, failing to pay back high-Poly investment; closes only this combo | [Reduced-Yield Representative](history/20261116_rejected_poly3_reduced_yields.py) |
| New prefix + P1 / 16 drones / C3 / D5 | 7,200s session 4-run mean 2336.066660s vs. 2484.598921s baseline | Valid intermediate step later superseded by P3/P6 + video layout; proved old 8-drone/C2 ledger could not rule out D5 | [16-Drone P1 Representative](history/20261116_rejected_poly1_16_c3_d5.py) |
| P3 / 16 drones / P6 with legacy opening sweep | 7,200s session 4-run mean 2290.415902s | P6 cheapened extra cactus investment, but lacked the video's fixed mixed layout and revisits; superseded by 2084.124297s combo | [Pre-Video-Layout Combo](history/20261116_rejected_poly3_16_p6_without_video_layout.py) |
| Rush 2 drones first, backfill original tech | 2 drones ~883–902s; 3-seed mean 2851.091s vs. 2790.992s then-current | Low-yield/speed funding and backfill gave back the prefix lead | [20261111_rejected_sim_47m34.665s_ground_early_two_guarded.py](history/20261111_rejected_sim_47m34.665s_ground_early_two_guarded.py) |
| Early Poly at low tech, delay first power | Low-fert run exited at 2217.230s; powered-first P1 finished in 2948.098s | Rules out only these fixed payment orders, not all early parallelism | [20261111_rejected_sim_49m08.098s_ground_powered_poly_p1_infected.py](history/20261111_rejected_sim_49m08.098s_ground_powered_poly_p1_infected.py) |
| Keep Mazes 3 at endgame, earlier expansion or 16 drones | M3 finished 2877.175s; legacy 16-drone bundle 3081.834s | Under-investing increased navigation/rebuild cost; buying drones too early raised Gold/Weird cost and starved power | [20261111_rejected_sim_47m57.175s_ground_terminal_maze3.py](history/20261111_rejected_sim_47m57.175s_ground_terminal_maze3.py) |
| Clear field per order, full-field bulk prep | Normal full run 3504.220s | Discarded growing crops and natural companions; superseded by field-preserving orders | [20261111_rejected_ground_bulk_basic.py](history/20261111_rejected_ground_bulk_basic.py) |
| Direct port of max-tech sunflower batch-water / goal-exit | Round-trip combos 2752.542 / 2756.377s vs. adopted 2744.219s | Water stock contention, low-tech costs, and full-run timing differ; utility gains do not transfer blindly | [20261112_rejected_followup_lb_fastest_reset-snake-solar-goal-water.py](history/20261112_rejected_followup_lb_fastest_reset-snake-solar-goal-water.py) |
| Uniform four 250-tile snakes | Seed 1 full run 2511.468s vs. same-prefix 2501.429s | Per-step counting overhead offset eating fewer apples; only deficit-counting the final 235-tile snake won | [20261112_rejected_followup_lb_fastest_reset-dino-inline-all250.py](history/20261112_rejected_followup_lb_fastest_reset-dino-inline-all250.py) |
| Mixed Weird farming before water/power | Seed 1 full run 2610.187s (+109.022s slower than same-stage parent) | Co-produced wood helped, but arrival timing and rate were poor | [20261112_rejected_followup_lb_fastest_reset-mixed-early.py](history/20261112_rejected_followup_lb_fastest_reset-mixed-early.py) |
| Spend existing fertilizer on pumpkin revisits / buy F3 to force-ripen | 3-seed 2522.040s vs. 2514.803s; F3 seed 1 2511.712s (+10.546s slower) | Forcing/infection/cost did not pay back; closes only tested policy | [20261112_rejected_followup_lb_fastest_reset-fertilizer-use.py](history/20261112_rejected_followup_lb_fastest_reset-fertilizer-use.py) |
| Cactus window reuse + monotone bounds / cache-only | Seed 1 full run 2472.427480 / 2465.679293s vs. 2464.635501s | Cutting `measure` by ~43% still failed to speed up full run; maturity and downstream timing feedback require full measurement | [20261112_rejected_sim_41m12.427s_reset_cactus_transfer_sources_window.py](history/20261112_rejected_sim_41m12.427s_reset_cactus_transfer_sources_window.py) |
| Single-drone sunflowers: shortest wrap-around only | 3-seed mean 2476.690677629s vs. 2479.105835994s (−2.415s faster) | Individually effective, later superseded by the 2471.034s combo adding bounded low-petal replanting | Replace forward East/North loops in `5f34716`'s `solar_reserve` with `go(x,y)`; original report `.codex/gemini-reset-maze-20261115/reset-solar-shortest-seed*.json` (cleaned up 2026-11-17) |
| Greedy nearest-neighbor selection within same petal tier | 3-seed mean 2480.776315973s (+1.670s slower than shared parent) | Single-seed lead did not translate to full-run mean gain; rejected | In above build, repeatedly pick closest tile by wrap-around Manhattan distance, `pop(best)`, `go`; source `solar-nearest/lb_fastest_reset.py` and report in same `.codex` dir |
| Single-drone pumpkin watering toggle | Session mean 2028.294336 (4/6 faster, paired SE 4.18) | ~1.2×SE, below replacement threshold; video "missing water" was not the main gap | Change `watering = max_drones() > 1` to `True` in `pumpkin_strip`; report `.codex/tmp/fr-session-c1.json` |
| Wait in place for pumpkin maturity on revisits | Session mean 2507.177 (6/6 passed, +822s slower) | `pumpkin_strip` averaged 6.63 visits/tile (941 passes with `pending>1` across 142 batches, 17,500 `go` calls vs. 4,696 plants) when sprouts were fractions of a second from ripening; intuitively waiting seemed cheaper, but tight `pass` loops saturate the interpreter and stall every other drone in the same process—waiting costs far more than walking. Only tick-consuming actions can wait, which are no cheaper than walking | In `pumpkin_strip`, replace `if not can_harvest(): retry.append((x, y))` with `until = get_time() + 2` tight `pass` loop before re-queuing; report `.codex/tmp/reset-fast/screen-pwait-*.json`, pass probe `.codex/tmp/reset-fast/pstrip1.json` |
| Pre-farm 600 Carrots before pumpkins | Session mean 2036.922841 (1/6 faster) | Early field sweep delayed unlocks; net negative | Insert `basic({Items.Carrot: 600})` before Pumpkins 2 in `step1`; report `.codex/tmp/fr-session-c2.json` |
| Mixed farming for 5 post-power prerequisites | Session mean 2031.426880 (4/6 faster) | Within noise; `boost_stock` variant threw `error_missing_x_unlock[Polyculture]` | Replace `buy` with `opening_stock` supply in `step1`; report `.codex/tmp/fr-session-s2a.json` |
| Over-stock full-field sunflower seeds before unlocking Sunflowers | Session mean 2041.820307 (+8.48s slower) | Cost of delaying Sunflowers unlock exceeded two unpowered passes saved | Raise carrot target to `get_cost + size*size + 36`; source not retained |
| Cut first D2 snake early (threshold + 2,000) | Session mean 2074.613913 (+41.28s slower) | Every snake restarts at length 1 and yield is convex in length, so pushing bones onto snake 2 loses time | Change `target = max(target, 60000 - maximum*maximum*factor)` to `target + 2000` in `early_companion_upgrade`; report `.codex/tmp/fr-session-s2b.json` |
| Cut first D2 snake right at threshold | Session mean 2068.663646 (+35.33s slower) | Same reason; length 71 cannot offset forcing snake 2 to reach 142 tiles | Same line changed to `target = target`; report `.codex/tmp/fr-session-s2b2.json` |
| Plant trees on 3×3 when short on Wood | Session mean 2037.03 (3/6 faster, paired SE 7.46) | Longer tree maturity offset Wood gain; within noise | Swap bushes to trees on wood shortage in `opening_stock` `size==3`; report `.codex/tmp/fr-session-o1.json` |
| Keep only 1 bush on 1×3 | Session mean 2038.86 (3/6 faster, +5.53s slower) | Doubled Hay but halved Wood, delaying Expand 2 | Restrict bush condition in `step1` to `get_pos_y() == 1`; report `.codex/tmp/fr-session-o2.json` |
| 1×3 two grass tiles + Wood threshold lowered to 17 | Invalid: only 1/6 passed, rest exited around ~100s | Failed to reach Expand 2's 20 Wood cost so `unlock` failed and exited; not a valid negative against revisit routes | Add `Wood < 17` to same line; report `.codex/tmp/fr-session-o2b.json` (`valid=false`, not a score) |
| Visit only 4 bush tiles on 3×3 when short only on Wood | Session mean 2058.54 (1/6 faster, +25.20s slower) | Skipping 5 tiles yielded Wood, but Hay and Carrots fell behind, delaying downstream upgrades | Route only `[(2,0),(1,2),(2,1),(0,2)]` in `opening_stock` on wood-only deficit; report `.codex/tmp/fr-session-o3.json` |
| Visit only deficit crop tiles on 6×6 (keep grass) | Invalid: all 6 runs hit the 7,000s cap unfinished | Skipping trees starved Wood, making level-scaled carrot seeds unaffordable (`Native/Execution.cs:1781` doubles with Carrots level); `opening_cell` returned silently, deadlocking carrot replanting (trees themselves cost no seed) | Filter `cells` by deficit each pass in `opening_stock`; report `.codex/tmp/fr-session-o4b.json` (`valid=false`) |
| Visit only deficit crop tiles on 6×6 (including seed costs) | Session mean 2048.314 (6/6 passed, 2/6 faster, +14.98s slower) | Completed cleanly but slower: skipping tiles thinned mixed-farming buffers and delayed subsequent unlocks | Set skip threshold `need` = purchase cost + tree/carrot seed cost; report `.codex/tmp/fr-session-o4c.json` |
| Pull Trees 3 earlier + first child drone before pumpkins | Single-run screen only: seed 83 finished 2105.94 (+65.17s slower) | Pulled first child drone from 16:10 to 15:09, but pushed Polyculture 1 from 14:54 to 17:16; no 6-run session, not official verdict | Add `weird_supply` and move Mazes 1 / Megafarm 1 before pumpkin block; report `.codex/tmp/o5-s83.json` |
| Move only Trees 3 right after Fertilizer 1 | Session mean 2054.85 (0/6 faster, +21.51s slower, SE 6.38) | 1,200 Hay competed with pumpkins, pushing Pumpkins 1 from 11:37 to 12:16; clean 1-line edit with zero function shift | Move `Unlocks.Trees` from post-`first_megafarm` list to earlier loop; report `.codex/tmp/fr-session-o6.json` |
| Reorder entire opening queue to match top-ranked route | Seed 83 screen 2559.30 (+518.53s slower), no 6-run session | Dragged Grass 3 out to 966s without unlocking extra tiles | Reorder `step1` tech list to top-rank order; report `.codex/tmp/o7-s83.json` |
| Above + plant trees on 3×3 when short on Wood | Seed 83 screen 2205.78 (+165.01s slower), no 6-run session | Trees cut Grass 3 funding (966 → 586), yet Sunflowers 1 was still 175s late; slower overall | Same as above plus wood-deficit tree selection in `opening_stock` 3×3; report `.codex/tmp/o8-s83.json` |
| Move only Watering 1 right after Trees 1 | Seed 83 screen 2091.94 (+51.17s slower), no 6-run session | Paying 50 Wood early pushed back every subsequent purchase | Swap two entries in `step1` list only; report `.codex/tmp/o9-s83.json` |
| Unlock 4 drones (M2) before Polyculture 1 | Session mean 2056.998 (6/6 passed, 0/6 faster, +69.28s slower) | Pre-Poly1 Weird farming lacked companion multipliers, more than doubling the 8,000-Gold trip; Poly 1's 10× harvest must come first | Insert `four_drones()` ahead of `Pumpkins, Pumpkins, Polyculture` in `lb_fastest_reset`; report `.codex/tmp/reset-fast/screen-m2-poly-*.json` |
| Above + buy Carrots 4 right after 4 drones | Session mean 2098.127 (+110.41s slower) | Paying 6,250 Wood early pushed the whole pumpkin chain back; early Carrots 4 alone was also negative (2024.713, +36.99s slower) | Same plus buying `Unlocks.Carrots` after Expand 5 in `four_drones`; reports `.codex/tmp/reset-fast/screen-m2-poly-c4-*.json`, `screen-c4-early-*.json` |
| Move Speed 5 ahead of Polyculture 1 | Session mean 2008.705 (6/6 passed, 1/6 faster, +20.99s slower) | 500 Carrots competed with the pumpkin chain and delayed Polyculture 1; 1.5× speed did not offset delaying Poly | Move `while num_unlocked(Unlocks.Speed) < 5` right after `next_megafarm(6)`; report `.codex/tmp/reset-fast/screen-speed5-early-*.json` |
| Buy Pumpkins 1/2 and Poly 1 right after opening | Seed 83 screen 2129.313 (+120.76s slower); skipping Pumpkins 2 gave 2158.971 | Seven single-drone 6×6 Speed-3 pumpkin waves for 3,000 Pumpkins cost more than all later funding; early Poly could not recover it | Move `Pumpkins, Pumpkins, Polyculture` loop right after `step1()`; report `.codex/tmp/reset-fast/screen-poly1-early-*.json` |
| Buy only Poly 2, skip second snake & Poly 3 | Seed 83 screen 2028.976 (+20.42s slower) | Matches 2026-11-18 6-run direction (+15.87s slower); Poly 3's 40× harvest pays back that snake | Remove `companion_bones(3)` from `early_companion_upgrade`; report `.codex/tmp/reset-fast/screen-no-p3-83.json` |
| Endgame gold via 6×6 / 8×8 small mazes | Invalid: `maze_capacity` returned immediately, unfinished | On 16×16 with 16 drones, only 4×4 fits 4×4 = 16 mazes; larger mazes lacked capacity | Change `finish_gold` to `small_maze_gold(1000000, 6)` / `8`; report `.codex/tmp/reset-fast/screen-gold-n6-*.json` |
| Endgame gold via 2×2 small mazes | Seed 83 screen 2195.671 (+187.11s slower) | Gold per relocation fell from 128 to 32; 4× more relocations overwhelmed walking savings | Change `finish_gold` to `small_maze_gold(1000000, 2)`; report `.codex/tmp/reset-fast/screen-gold-n2-83.json` |
| 5×5 mazes for Megafarm 4 gold | Invalid: `maze_capacity 8 2` | Field was still 12×12 (`12//5 = 2` fits only 4 mazes, insufficient for 8 drones) | Change `small_maze_gold(..., 4)` to `5` in `staged_supply`; report `.codex/tmp/reset-fast/screen-maze-n5-*.json` |
| Buy Cactus 4 before endgame cactus grind | Seed 83 screen 2078.363 (+69.80s slower) | 720,000 Pumpkins (~15 waves) outweighed saving 6 cactus waves | Raise Cactus cap to 4 in `staged_supply`; report `.codex/tmp/reset-fast/screen-cactus4-83.json` |
| Increase infection flip centers from 4 to 5 / 6 | Seed 83 screen 2017.878 / 2022.318 (+9.32s / +13.76s slower) | Extra centers mostly flipped grass without raising tree coverage while spending extra Weird each pass | Expand `centers` in `weird_flip` to 5 / 6 entries; report `.codex/tmp/reset-fast/screen-flip{5,6}-83.json` |
| Dynamic deficit-proportional opening planting | Seed 83 screen 2411.278 (pure proportional) / 2220.522 (trees ≥ half, grass ≥ 1/6) | Both 400s / 215s slower. Pure proportional deadlocked around ~300 Carrots because planting carrots across the whole field starved seed Hay/Wood; reserving supply tiles avoided deadlock but remained slower. Current 6×6 board (18 trees + 18 carrots + 0 grass at C≥3) uses the 4s two-column grass patch at end of `opening_stock`, beating dynamic tile swaps | Replace fixed checkerboard in `opening_stock` / `tick_cell` with `opening_mix` sized by `missing()`; report `.codex/tmp/reset-fast/screen-mix{,-half,-pure,2,3}-83.json`, artifacts moved to `.codex/trash/20261119-reset-fast-mix/` |
| Batch opening purchases 3 at a time | Seed 83 screen 2237.637 (+231.70s slower) | Batching held back early multipliers (Speed 1, Carrots 1, etc.) that start paying off immediately; buying each upgrade the moment it's affordable beats saving a few field passes | Group `opening_technologies` by 3s, take elementwise max for one `opening_stock`, then buy in loop; report `.codex/tmp/reset-fast/screen-batch3-83.json` |
| Full-field trees on wood deficit / full-field grass on hay deficit on 3×3 | Session mean 2075.511 (6/6 passed, 0/6 faster, +109s slower) | Switching the whole field paid a full maturity wait every shift (7s trees, 3s grass), outweighing yield gains; carrots still capped at 3 tiles since 9 tilled tiles drained water (pure-carrot variant stalled at 30 Carrots) | Pick crop by `missing()` in `opening_stock` `size == 3`; report `.codex/tmp/reset-fast/screen-whole3{,b}-*.json` |
| Replace 3×3 bushes with trees | 12-run paired mean only 4.75s faster (paired SE 6.90, 5/12 faster) | Mechanically promising (1 Wood bush vs. 10 Wood Trees 2), but buried in noise (<1×SE); inconclusive/not adopted | Replace `Entities.Bush` with tree check on `num_unlocked(Trees)` in same branch; reports `.codex/tmp/reset-fast/screen-head-tree3x3-{1..12}.json` and `screen-head-{1..12}.json` |
| Reorder opening queue to match the 24:49 table | Session mean 2018.332 (6/6 passed, +52s slower); single seed 83 had looked 50s faster | Single seed 83 was misleading; squeezing Trees 3 (1,200 Hay) ahead of Sunflowers 1 blew up to 3,236s, showing early Hay ceiling is harder than buy order | Rewrite `opening_technologies` in 24:49 order adding Speed 4 / Watering 3 / Fertilizer 1 / Trees 3 / Expand 4; reports `.codex/tmp/reset-fast/screen-{reforder,order2,order3}-*.json` |
| Move Trees 1 ahead of Grass 2 (per 24:49 table) | Session mean 2018.369 (+52s slower); also pulling Watering 1 earlier gave 2175.934 (+209s slower) | Trees need Grass 2's Hay throughput first; buying Trees early drained Hay budget and pushed every later unlock back | Reorder only first three items of `opening_technologies`; report `.codex/tmp/reset-fast/screen-swap{1,2}-*.json` |
| Visit two-tile grass patch every pass | 4s window 2051.843 (+85s slower); 12 sweeps 2319.185 (+352s slower) | The grass patch itself works well (Grass 2 two tiles yield 44–52 Hay in 4.68s, ~10 Hay/s), but consumes almost the entire action budget; one 36-tile sweep takes ~6.5s ≈ tree growth (~7s), so inserting grass passes directly delays Wood. Gating by Hay deficit averages ~1.6 Hay/s | Move grass-patch loop before full-field sweep in `opening_stock` and drop `missing(Hay) > 0` gate; report `.codex/tmp/reset-fast/screen-grassfarm{,4}-*.json` |
| Farm grass patch until 800 Hay reserve | Session mean 2021.632 (+55s slower) | Cushioning Hay upfront pushed Trees 1/2 back by tens of seconds, cascading across all later purchases | Same as above with `num_items(Hay) < 800`; report `.codex/tmp/reset-fast/screen-hayreserve-*.json` |
| Split half of 6×6 non-tree tiles to grass (video "checkerboard tree/grass") | Session mean 1978.797 (+12s slower) | Close but net negative: carrots are tighter than Hay on 6×6, so converting 9 carrot tiles to grass delayed Carrots 2/3 and Sunflowers 1 | Leave `x % 2 == 0` as grass in `size == 6` branch; report `.codex/tmp/reset-fast/screen-board-grass-*.json` |
| Drop Hay-deficit gate on grass patch while keeping position (4s after sweep) | Session mean 2031.015 (+64s slower) | Same takeaway as moving it before sweep (+85s): extra grass time comes directly out of Wood production regardless of placement | Change `if missing(cost, Items.Hay) > 0:` to `if True:`; report `.codex/tmp/reset-fast/screen-hayalways-*.json` |
| Add two permanent grass tiles on 3×3 (2 trees + 3 carrots + 4 grass) | Session mean 1982.128 (+15s slower) | Opportunistic free Hay almost worked (~15s gap, comparable to 6×6 split's 12s), but leaving only 2 wood tiles slowed Trees 1/2's 50+50 Wood | Switch `(2,0)`, `(2,1)` from bush to grass in 3×3 branch; report `.codex/tmp/reset-fast/screen-board3g-*.json` |

All 2026-11-15 comparisons used vanilla reset starting conditions and targets, 15s wall-clock per case, up to 2 workers; native Parser, clean termination, real goals, dependencies, and assembly/asset fingerprints were verified item by item. The final source ended with only the main drone; index at `.codex/gemini-reset-maze-20261115/results.json` (cleaned up 2026-11-17). `ty` matched the frozen parent with 14 pre-existing type errors and 15 advisories (zero in added code), without reporting LSP as zero-error.
All 2026-11-19 runs used vanilla reset starting conditions and goals, native Parser, no input overrides; except items labeled seed-83 single-run screens, all were paired seed 1..6 sessions completing cleanly and unlocking `Leaderboard`. Script edits touched only `early_companion_upgrade` / `eight_drones` / `four_drones` / `lb_fastest_reset` in `leaderboard/scripts/lb_fastest_reset.py`, passed `--syntax-only`, and were not live-tested.

## Historical Official Versions

Ordered by initial commit date; archives preserve source code at each revision. Full-run comments retain original methodology; early entries carrying only a filename timestamp without a category are labeled "Version Note" and are not treated as official local scores.

| Date | Result (In-Game / Simulated / Version Note) | Core Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Initial import of TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial update of leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-24 | Unrecorded | Completed fastest-reset candidate route | [20260424_v03_24db7f57.py](history/20260424_v03_24db7f57.py) |
| 2026-04-25 | Unrecorded | Verified end-to-end staged reset route | [20260425_v04_d6dc2b6e.py](history/20260425_v04_d6dc2b6e.py) |
| 2026-04-25 | Unrecorded | Caught misjudgments and invalid syntax in fastest reset | [20260425_v05_071c0e74.py](history/20260425_v05_071c0e74.py) |
| 2026-04-25 | Unrecorded | Advanced fastest-reset leaderboard strategy | [20260425_v06_1fbc7898.py](history/20260425_v06_1fbc7898.py) |
| 2026-04-25 | Unrecorded | Improved fastest-reset polyculture pipeline | [20260425_v07_55c10ac1.py](history/20260425_v07_55c10ac1.py) |
| 2026-04-26 | Unrecorded | Ported and verified external fastest-reset candidate | [20260426_v08_1f586600.py](history/20260426_v08_1f586600.py) |
| 2026-04-26 | Unrecorded | Advanced multi-drone pumpkin pacing | [20260426_v09_c5cbe7b3.py](history/20260426_v09_c5cbe7b3.py) |
| 2026-04-26 | Unrecorded | Advanced Megafarm 2 unlock | [20260426_v10_6d9e7f57.py](history/20260426_v10_6d9e7f57.py) |
| 2026-04-26 | Unrecorded | Enlarged gold batches | [20260426_v11_da25aa36.py](history/20260426_v11_da25aa36.py) |
| 2026-04-26 | Unrecorded | Tuned opportunistic power floor | [20260426_v12_b45afab6.py](history/20260426_v12_b45afab6.py) |
| 2026-04-26 | Unrecorded | Raised opportunistic power refill threshold | [20260426_v13_b0c7432f.py](history/20260426_v13_b0c7432f.py) |
| 2026-04-26 | Unrecorded | Raised power refill stability threshold | [20260426_v14_56a1c015.py](history/20260426_v14_56a1c015.py) |
| 2026-04-26 | Unrecorded | Skipped empty-batch gold mazes | [20260426_v15_9a8cecf8.py](history/20260426_v15_9a8cecf8.py) |
| 2026-04-26 | Unrecorded | Fixed gold yield estimation | [20260426_v16_e7b80a9f.py](history/20260426_v16_e7b80a9f.py) |
| 2026-04-26 | Unrecorded | Reduced maze wall refreshes during gold farming | [20260426_v17_61702cc1.py](history/20260426_v17_61702cc1.py) |
| 2026-04-26 | Unrecorded | Added apple chasing in bone phase | [20260426_v18_58c31f70.py](history/20260426_v18_58c31f70.py) |
| 2026-04-26 | Unrecorded | Adopted fertilizer cap | [20260426_v19_7f6fc675.py](history/20260426_v19_7f6fc675.py) |
| 2026-05-31 | Version Note 168m48.299s | Consolidated canonical leaderboard script source | [20260531_v20_168m48.299s_0224fb21.py](history/20260531_v20_168m48.299s_0224fb21.py) |
| 2026-10-27 | 53:43.604 (2026-10-26, official full 3 runs, request 94) | Ported seven live-ranked strategies with full statistics | [20261027_v21_53m43.604s_9d2d3c31.py](history/20261027_v21_53m43.604s_9d2d3c31.py) |
| 2026-10-27 | 52:15.911 (2026-10-26, official full 3 runs, request 98) | Pumpkin repair queue shortened fastest reset to 52:15 | [20261027_v22_52m15.911s_ffe7fc79.py](history/20261027_v22_52m15.911s_ffe7fc79.py) |
| 2026-10-29 | 51:46.851 (2026-10-28, official full 3 runs, request 182) | Ported boundary detouring into bone phase | [20261029_v23_51m46.851s_4ebac87d.py](history/20261029_v23_51m46.851s_4ebac87d.py) |
| 2026-10-29 | 50:24.677 (2026-10-28, official full 3 runs, request 185) | Moved power refill earlier to cover pumpkin & expand supply | [20261029_v24_50m24.677s_9bbe4daf.py](history/20261029_v24_50m24.677s_9bbe4daf.py) |
| 2026-10-29 | 50:00.960 (2026-10-28, official full 3 runs, request 188) | Overlapped cactus sorting with maturity wait | [20261029_v25_50m00.960s_20f73959.py](history/20261029_v25_50m00.960s_20f73959.py) |
| 2026-11-11 | Unavailable; C# vanilla-goal 3-seed mean 2790.992s (2026-11-11, not live-tested) | Adjusted dual-reset maze funding and ore investment path | [20261111_v26_46m30.992s_8ec59b43.py](history/20261111_v26_46m30.992s_8ec59b43.py) |
| 2026-11-12 | Unavailable; C# vanilla-goal 3-seed mean 2751.646s (2026-11-12, not live-tested) | Preserved polyculture zones across raw-material orders | [20261112_v27_45m51.646s_425a5024.py](history/20261112_v27_45m51.646s_425a5024.py) |
| 2026-11-12 | Unavailable; C# vanilla-goal 3-seed mean 2744.219s (2026-11-12, not live-tested) | Ported persistent harvesting and zone reuse | [20261112_v28_45m44.219s_5f25fe9a.py](history/20261112_v28_45m44.219s_5f25fe9a.py) |
| 2026-11-12 | 2703.337666667s (2026-11-12, in-game full 3 runs); C# vanilla-goal 3-seed mean 2682.885s | Ported recursive dinosaur apple chasing and completed live run | [20261112_v29_44m42.885s_56b4d84d.py](history/20261112_v29_44m42.885s_56b4d84d.py) |
| 2026-11-16 | Pre-edit 7,200s session 4-run mean 2484.598921s, no new live run | Frozen 8-drone / P1 / C2 / D4 source for matched comparison | [Pre-Edit Official Source](history/20261116_v30_sim_41m24.599s_3973de2.py) |
| 2026-11-18 | Unavailable; 7,200s session 6-run mean 2014.337074s (2026-11-18, not live-tested) | Persistent checkerboard trees; mixed layout no longer plowed over once Wood met | `cae6ad5` `tick_cell`: always plant tree at `(x+y)%2==0` once Trees unlocked |
| 2026-11-18 | Simulated 33:07.719, not live-tested | Front-loaded infection flip with 6×6 first maze, pre-Poly1 two-drone zoned supply; saved 24.304s vs. prior 33:32.023 | [Dual-Drone Supply Official 636b9e0](history/20261118_v31_sim_33m07.719s_636b9e0.py) |
| 2026-11-19 | Simulated 33:04.360, 6 full runs, not live-tested | Merged D1/D2 and Mazes 2 cactus orders on top of dual-drone zones; isolates orchard gain | [Merged-Cactus Official 43c4409](history/20261119_v32_sim_33m04.360s_43c4409.py) |
| 2026-11-19 | Simulated 32:46.794, 6 runs | Mixed farming for first maze materials, single supply for D1/D2/Mazes 2 | [Legacy Executable 6148bf3](history/20261119_v33_sim_32m46.794s_6148bf3.py) |
| 2026-11-19 | Simulated 30:10.131, 6 runs | Paid all 60 items of the 24:49 list, full-field cactus + Weird co-production | [Full-Field Build](history/20261119_v34_sim_30m10.131s_ee4caa0.py) |
| 2026-11-19 | Simulated 29:11.154, 6 runs | 16 drones planting 153-tile stepped cactus + endgame Weird co-production, per-batch power | [Stepped-Cactus Build](history/20261119_v35_sim_29m11.154s_77a7fbf.py) |
| 2026-11-19 | Simulated 28:48.801, 6 runs | 4/8 drones farm gold via extra cactus, cross-zone shared companions | [Executable 1ce7270](history/20261119_v36_sim_28m48.801s_1ce7270.py) |
| 2026-11-19 | Simulated 28:24.835, 6 runs | Two-row mixed farming, 16 drones sort cactus during maturity, endgame power sized to remaining actions | [Executable 2bb2d3f](history/20261119_v37_sim_28m24.835s_2bb2d3f.py) |
| 2026-11-19 | Simulated 28:05.245, 6 runs | Continuous pumpkin replanting, 8 drones plant stepped cactus then sort while surplus funds next maze | [Executable 68e912f](history/20261119_v38_sim_28m05.245s_68e912f.py) |
| 2026-11-19 | Simulated 27:38.469, 6 runs | Inline companion placement while planting; 16 drones complete cactus orders by actual harvest | [Executable f3ed162](history/20261119_v39_sim_27m38.469s_f3ed162.py) |
| 2026-11-19 | Simulated 27:30.744, 6 runs | On 16×16 field, 7 drones farm gold for Megafarm while 1 refills power concurrently | [Executable 5b261f6](history/20261119_v40_sim_27m30.744s_5b261f6.py) |
| 2026-11-19 | Simulated 27:27.237, 6 runs | First 10k bones settled on 10×10 + 4×4, restoring normal field size after snake 2 | [Executable 5017c62](history/20261119_v41_sim_27m27.237s_5017c62.py) |
| 2026-11-19 | Simulated 27:18.765, 6 runs | Completed all 60 techs in user-specified order; see commit | [Executable a6ca00c](history/20261119_v42_sim_27m18.765s_a6ca00c.py) |
| 2026-11-20 | Simulated 27:37.302 (30 game-random runs; seeds 1..6 mean 27:13.206); In-Game 28:13.498 (#10) | Funded initial sunflower seeds from existing carrot field, full 60-purchase route | [Executable 5346631](history/20261120_v43_sim_27m37.302s_5346631.py) |
| 2026-11-25 | In-Game 27:05.106 (#7, 5 runs, request 578), random sim 27:26.759 (12 runs) | Pre-poly layouts, early dinosaur short-cut, and shared water stock guard | [Executable 5b9ac6d](history/20261125_v44_real_27m05.106s_5b9ac6d.py) |
| 2026-11-30 | Local random 27:02.921 (12/12) | 650k Weird co-production with 16-drone pipelined rebuild for 1M gold | [20261130_v45_sim_27m02.921s_11cf02d.py](history/20261130_v45_sim_27m02.921s_11cf02d.py) |
| 2026-12-02 | Local random 26:51.031 (12/12) | Small-board dinosaur direction table, banded apple chase, and zoned companion supply | [20261204_v46_sim_26m51.031s_f278b2b.py](history/20261204_v46_sim_26m51.031s_f278b2b.py) |
| 2026-12-04 | Local random 18:55.832 (12/12, seeds 1–12 mean 18:49.217) | First adaptation of `u9g/run_reset.py@43efcca`, introducing cross-phase relays, under-hedge soil bitmap, and endgame cactus/dinosaur chains | [Executable a514ae4](history/20261204_v47_sim_18m55.832s_a514ae4.py) |
| 2026-12-04 | Local random **18:52.179** (12/12, seeds 1–12 mean 18:48.714) | `fa01a2a` shortage fallback, watering, and batch updates plus dinosaur self-enclosure recovery | [Current Executable Script](../../scripts/lb_fastest_reset.py) |
| 2026-12-13 | In-Game 18:40.072 (#5, 7 runs, request 630) | Live verification of `fa01a2a` surface-route adaptation | [Current Executable Script](../../scripts/lb_fastest_reset.py) |

### 2026-11-25 Additional Elimination and Verification Records

| Attempted Approach | Live / Simulated Performance | Reason & Scope | Reconstruction Basis |
| --- | --- | --- | --- |
| Endgame `Expand 8 (22×22) + D5` single 354-tile snake + 16×(5×5) mazes | Standalone 22×22 354-tile snake took **185.060s** (21,586 steps) on seed 1—already slower than 16×16 dual snakes (~170s) | Early apple distance scales 1.375× and closing loop perimeter is 484 tiles; combined with `Expand 8`'s 512k Pumpkins (~45s), cannot be offset by ~27s saved on 5×5 mazes | `.codex/tests/reset/probe_dino.py` |
| Pull `Polyculture 1` ahead of `Watering 4 / Grass 4 / Carrots 4 / Megafarm 2` | Seeds 1..6 mean `27:57.564` (+44.4s slower) | Delaying `Grass 4` starved carrot seeds of Hay (`#22 Speed 5` alone took 98s), while checkerboard trees hoarded 15,963 unused Wood | `.codex/tests/reset/make_fr_p1a.py` |
| Remove `starter` 1.5s grass dwell on `#3/#4` wood-only orders | Seeds 1..6 mean `27:23.554` (+10.3s slower) | 1×3 grass dwell overlaps 4s bush growth; removing it lost 69 bridge Hay and slowed `#8/#9 Grass 2` by +9.8s | `.codex/tests/reset/make_fr_exp1.py` (`fr_exp1a`) |
| Shrink 3×3 stages 7..13 to `2 carrots + 3 bushes` + skip harvesting carrots on Wood orders | Seeds 1..6 mean `27:44.951` (+31.7s slower) | 2 carrot tiles slowed `#8 Speed 3` by +22.3s; skipping carrots during tree growth waits starved bridge carrots at `#24 Speed 5` (+29.5s) | `.codex/tests/reset/make_fr_exp1.py` (`fr_exp1b`) |
| 16×16 global Hamiltonian loop with row-pair / per-tile shortcuts for dinosaurs | Per-tile shortcuts 183.8s (1.27M nodes); row-pair shortcuts 158–168s across 3 seeds (14,446–15,621 steps) | Big early shortcuts stretched the tail across 240 loop tiles, locking out mid/late shortcuts; original zoned recursion + `turn_point=100` needed only 7,593 steps (89.38s) | `.codex/tests/reset/probe_dino2.py` |
| Disable / throttle `scan_departure` in `small_maze_gold` or use 5×5 / 4×4 mazes for M3 | Dropping wall scans slowed 1M gold 88.79s → 105.41s; M3 6×6 (40.39s) beat 5×5 (41.34s) and 4×4 (45.96s) | Real-time detection of newly opened walls delivers huge path savings; kept original `small_maze_gold` | `.codex/tests/reset/probe_maze.py` |
| Skip Fertilizer 4 and pre-farm 54,000 fewer Wood | Seeds 1–9 all passed; mean 1630.198 → 1639.576s; candidate 4/9 faster, paired mean +9.38s slower (SE 7.64s) | Candidate skipped item 58 while keeping item 59's 1,740 Power prep; tests combined effect of dropping Fertilizer 4 and its wood prep | `.codex/tests/tfwr20-reset/build.py`, `skip-fertilizer4` |
| Defer Fertilizer 1, Speed 4, Watering 3, Trees 3 until after power; or defer Speed 4, Watering 3 only | Seeds 1–6 passed 5/6 and 1/6 (wall-clock 15.27 / 35.96s); former exited at 1263.536 game-s on seed 3 | First variant pulled Trees 3 out of the 3×3 nursery path; failed run exited with 1,101 Hay vs. 1,200 needed. Second variant failed screening under original funding. Next power-first attempt must co-design post-power layout and stock | Same builder: `power-first`, `power-first-tier2` |
| 16-drone single 16×16 pipelined rebuild for all 1M endgame gold, or 400k then small mazes | Seeds 1–9 all passed; full pipeline paired −8.81s faster (SE 10.33), hybrid −7.42s faster (SE 10.10); full pipeline default-random mean 27:12.728 vs. retested baseline 27:17.418 | Pipeline segment was faster, but extra Weird production, power refill, and transition ate the gain; full-run difference was within SE, held off replacing | Same builder: `pipeline-reset`, `pipeline-hybrid-reset`; reports `.codex/tmp/tfwr20-reset/` |
| After first power, buy Mazes + 2 drones before Watering 4, Grass 4, Speed 5 | 3-run full mean: original supply 1645.331s, tech-aware supply 1630.755s, baseline 1631.870s; adding carrot cap gave 1641.945s | Earlier first child drone still faced deferred supply debt. On seed 1, tech-aware supply reached 2 drones 27.10s earlier, 4 drones 12.22s later, Poly 1 13.49s later. Track both stock and milestones around power | `.codex/tests/reset-procurement/build.py`; `early-indexed`, `early-two`, `early-two-gate` |
| Rush 4 drones, two-row sunflowers preserving orchard, cross-infection dedicated for first order | Rush 4 drones 1687.726s, two-row first power 1665.547s, plus early 2 drones 1680.808s, cross-infection 1637.059s (seeds 1–3 each, all passed) | Same 3-seed baseline was 1631.870s. Rushing drones must still be judged by downstream costs; none of the four shortened the full run | Same builder: `early4-indexed`, `part-solar`, `part-solar-early`, `early-weird-orchard` |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

1. **Continue trimming power refills and endgame tails.** Audit which of the 87 short-path advisories delay a harvest by one full cycle, and screen a minimal set of guards against real seed costs and extra interpreter ticks. Evaluate post-`Polyculture` power refills, the 16×16 maze, and dual snakes using upstream inventory shadow pricing, logging power-shortage recovery, actual payments, and native AST count.

*(Legacy `26:51` split audit preserved below for historical reference:)* Against the 19:41.71 breakdown, the three largest gaps were Pre-Poly Farming (+161.9s), Pumpkins (+84.1s), and Mazes (+52.3s). Expanding the orchard and buying Expand 3 early were rolled back. For Pre-Poly, compare alternative initial crop layouts so Wood/Carrots for `Trees 1` and Wood sources for `Grass 3` / `Carrots 3` can be priced separately. The minimal route's 6×6 P1 throughput was insufficient—extra pumpkin batches without P2 erased early-Poly gains. For Pumpkins, measure actual per-field replant and seed costs before altering field size or payment grouping. Shared large-maze mapping scales with board size, so re-screen small-maze size and staging from per-chest real yields and Weird costs across all four drone-unlock purchases rather than comparing chest face values alone.

Earlier explanations citing "2 drones 62.78s earlier, shrinking to 2.97s by 4 drones" mistook purchase timestamps for production efficiency and mixed different purchase orders—pre-stocking enables rapid consecutive unlocks. Rewriting to the full purchase table preserved per-item payments and balances, judging replication strictly by final unlock time.

| Production Interval | Reference Time | Local 6-Run Mean | Segment Delta |
| --- | ---: | ---: | ---: |
| Start → Sunflowers 1 | 539s | 577.67s | +38.67s |
| Sunflowers 1 → Megafarm 2 | 229s | 251.11s | +22.11s |
| Megafarm 2 → Polyculture 2 | 154s | 171.10s | +17.10s |
| Polyculture 2 → Megafarm 4 | 181s | 203.55s | +22.55s |
| Megafarm 4 → Dinosaurs 5 | 144s | 152.19s | +8.19s |
| Dinosaurs 5 → Leaderboard 1 | 242s | 277.60s | +35.60s |

After buying Dinosaurs 5 in run 1, leftovers were 92,943 Cactus, 254,933 Weird Substance, and 84,486 Wood; the last Fertilizer upgrade paid directly from stock. Terminal leftovers were 45.85 Power, 104 Gold, and 826 Bone.

### Hot-Spot Ledger: Where the Time Goes

Both endgame dinosaurs yielded 2,000,800 Bone in a same-tech, same-seed standalone component. On seed 1, the old apple-chasing path took 175.607s (133,934 interpreter ticks, 932,874 API ticks). After merging main-zone checks, coordinate-to-loop-index mapping, and straight horizontal/vertical runs, the same start took 170.23s across six seeds yielding identical bones. We also compared two 250-tile snakes vs. one 16×16 plus two 14×14 snakes on 16 drones; the latter took 214.81–234.68s across six runs, so the 16×16 255+245 pair was kept.

2026-11-19 `--hot-spots` run on `2bb2d3f` seed 1 (1713.319 game-s, 33,141,395 `api_ticks`, 16 drones), aggregated by call chain:

| Call Chain | Share of All Action Ticks |
| --- | ---: |
| Maze gold `worker → solve_one` (including `pay_materials` path) | 34.6% |
| Cactus chain `chain_group → sp_pass` | 18.2% |
| Pumpkins `pumpkin_strip` | 14.2% |
| Mixed farming `stock_worker` | 8.0% |
| Sunflowers `solar_wave` | 3.3% |
| Cactus sorting `sort_cactus_line` | 1.8% |
| Dinosaur apple chase `run_dinosaur_chase_loop` | 1.3% |

By single line: dinosaur/maze pursuit `move(direction)` (line 1492) took 27.8%, the four directional `move` calls in `go` totaled 26.9%, Weird Substance usage (line 1499) 6.5%, and cactus planting/swapping ~10.6%. **Roughly 63% of all actions were pure walking**, and 200 ticks per `move` is already the floor—no "redundant API calls" remained to delete.

Endgame placed sixteen 4×4 mazes on the 16×16 field. While 8 drones farmed 128,000 Gold, the same field could also grow sunflowers. Switching solely to eight 5×5 mazes bought 16 drones 3.49s earlier on the first three runs, but only 0.12s earlier full-run; using seven 5×5 mazes with one drone growing sunflowers advanced two 6-run blocks by 7.72s and 9.66s respectively.

A single 16×16 maze with stationed drones was also tested: workers moved to their zones before spawning the maze, and the owning zone's worker moved to collect each chest. In three standalone endgame runs, 215 game-seconds yielded only 100,352, 100,352, and 22,528 Gold, whereas independent small mazes farmed 1M Gold in 87.93, 91.52, and 87.05s at identical stock and tech.

Pipelined rebuild and stationed traversal are distinct strategies. Porting the multi-drone maze leaderboard's rebuild division onto 16×16 at Mazes 4 (0 to ≥1,000,000 Gold, fixed map, power, starting Weird, seeds 1–3): each new maze costs 128 Weird and pays 2,048 Gold per chest, requiring at least 489 chest hits. Pre-loading 800,000 Weird in the component measured pure throughput and consumption:

| Drone Count & Gold Method | Game Time | Weird Consumed | Wall-Clock Compute |
| --- | ---: | ---: | ---: |
| 16 drones, 16×16 pipelined rebuild (4 plant + 4 spawn + 4 clear + 4 station) | 49.657–53.568s | 635,792–690,576 | 4.54–5.03s / run |
| 32 drones, 16×16 pipelined rebuild (8 each) | 22.164–23.251s | 390,816–421,536 | 3.72–4.15s / run |
| 16 drones, 16×16 pipelined rebuild (3 plant + 3 spawn + 3 clear + 7 station, seeds 1–2) | 58.071–58.657s | 573,328–578,192 | 3.44s / run |
| 16 drones, 6×6 / 8×8 / 12×12 pipelined rebuild (seed 1 each) | 101.178 / 75.458 / 56.723s | 285,184 / 357,840 / 495,088 | 4.94 / 3.75 / 3.83s |

In full reset runs, the 16-drone pipeline raised the Weird target from 254,128 to 760,000, paid genuinely via cactus co-production and deficit top-ups. On seed 1, the D5 cactus chain grew from 29 to 33 batches (59.10 → 64.98s), while pipelined rebuild took 49.99s and 603,152 Weird. Under default game randomness, both versions completed 12/12 runs (19,649.013 / 19,592.732 cumulative game-s), averaging 1637.418 / 1632.728s (SD 33.337 / 20.948, 95% adaptive half-width 34.649 / 21.772); first 7,200 game-s took 49.780 / 43.056s wall-clock, full commands 49.58 / 44.68s.

Upgrading from 16 to 32 drones costs 512,000 Gold (~26s and 340k Weird at the 16-drone rate above). Running the final 1M Gold with 32 drones saves only ~29s over 16 drones—barely breaking even on gold time alone while adding Weird costs for both orders. The legacy cactus split used at most 16 drones; any future 32-drone route must first specify independent productive work for drones 17–32 during pumpkins, cactus, or power before adding 512,000 Gold back onto the same ledger. The 24:49 purchase table is a replication benchmark, not a lower bound for that order.

Testing Weird targets of 580,000 / 650,000 on the same pipeline averaged 12.725 / 18.063s faster on seeds 1–9. The 650,000 build averaged 41.431s faster on another 9 seeds and 26:58.772 on 12/12 independent random runs (95% adaptive half-width 33.413s, wall-clock 56.64s). The ported repo version bound endgame actions to tech and added arrival wait timeouts, re-verified at the top of this page. Source SHA256 `91a5ef68dd11b38859a6479c4d10bb8b3901388c296b629f85ee5586802425e0` reproduced 1614.158s on seed 1 (pipeline 49.99s, 603,280 Weird, wall-clock 19.46s).

When a single 6×6 drone funds 2 drones, `Mazes 1` costs 1,000 Weird and the small-maze entry needs ~384 more Weird for 2,000 Gold. The old table's 953 Weird was only 47 short of unlock, yet ~431 short of both needs. Shifting first-drone timing must track Hay, Wood, Carrots, and Power after the first post-power purchase—specifically testing whether clearing after the first sunflower wave is required or mature trees can be kept.

Mixed grass harvesting during dinosaur phases must ensure no other drone's harvest target becomes a live snake mid-schedule: vanilla `Execution.Harvest` schedules harvest side effects, entity lookup and harvest are separate calls in script, and `Dinosaur.OnFree` strips the Dinosaur Hat from a live snake. Only evaluate co-production gains after proving harvest zones are isolated from the live snake and final bones still settle.

### Cactus costs on the previous route

2026-11-19 breakdown of `sp_pass` on `28:05` seed 1 (5,764,512 ticks, 17.3% of total):

| Item | Ticks | Calls | Share of Phase |
| --- | ---: | ---: | ---: |
| `plant(Entities.Cactus)` | 1,346,400 | 6,732 | 40.4% |
| Planting-pass movement (line 2077) | 1,210,400 | 6,052 | 21.0% |
| Sorting-pass movement (line 2092) | 1,210,400 | 6,052 | 21.0% |
| `swap(d)` | 653,600 | 3,268 | 11.3% |
| Post-swap follow-up movement (lines 2114/2117) | 521,600 | 2,608 | 9.0% |

Across 44 rounds of a 153-cactus chain, each round averages 153 plants, 275 round-trip steps, and 74 swaps. **275 ≈ 2×137.5—literally one pass out and one pass back, with zero redundant traversal to trim.** Calling it "two traversals" earlier was a misread: the return pass *is* the bubble sort and cannot be eliminated, while the 40% planting cost is unavoidable post-harvest replanting.

The only movable multiplier is chain length: per `GetDrops` (`n = numPopped × (YieldFactor × numPopped)`), yield is **quadratic** in chain count while cost is linear. Growing 153 → 256 (full 16×16) theoretically yields 1.67× efficiency, worth ~100s on a 17% phase.

Yet 153 is already near the reachable ceiling because `Cactus.IsSorted` requires monotonicity along **both +x and +y** for every 4-neighbor pair, whereas chained insertion sort produces only 1D order. Filling full rows reverses horizontal direction between adjacent rows and immediately breaks horizontal monotonicity, forcing gaps. Plotting `chain_directions` back to coordinates reveals a 60%-density diagonal weave:

```
 0 ##.###...###....
 1 #.##.#..##.#....
 2 ###.##.##.##.###
 3 ...##.##.##.##.#
 4 ..##.##.##.##.##
 5 .##.##.##.##.##.
 6 ##.##.##.##.##..
 7 #.##.##.##.##...
 8 ###.##.##.##.###
 9 ...##.##.##.##.#
10 ..##.##.##.##.##
11 .##.##.##.##.##.
12 ##.##.##.##.##.#
13 #.##.##.##.##.##
14 ###..#.##..#.##.
15 .....###...###..
```

Raising density under chain sorting requires satisfying 2D monotonicity simultaneously—not a parameter tweak; even reaching 180 tiles would give `(180/153)²` yield against 1.18× cost (~1.17× net), worth only ~40s on that 17% phase. Verdict: closed for now, not worth pursuing.

### Single-drone opening throughput on the previous route

2026-11-19 `--seconds 600 --hot-spots` profile of the opening alone (seed 1, 612,063 ticks):

| Stage | Share |
| --- | ---: |
| `orchard_lane` (2-row 12-tile rotation on 4×4 / 6×6) | 44.6% |
| `nursery` (3×3 toroidal 9-step closed loop) | 41.0% |
| `starter` | 6.7% |

By action: `harvest` inside `tend` 24.0% + `plant` 20.5% + movement across routines 32%. **Only 1,900 actions occur in 600s**—the entire single-drone phase is locked by the 200-tick per-action floor.

The 49s opening gap is not a single bottleneck, but a uniform ~9% throughput spread across all 22 unlocks (same 22 techs: 588s local vs. 539s reference).

Both seemingly promising levers were tested to exhaustion:

1. `orchard_lane` triggers dwell based on the Hay needed for current-level carrot seeds (base cost 1 Wood + 1 Hay in asset tables, doubled with Carrots level by `Execution.cs`'s `GetCost`), checked against post-payment stock. Switching to full-order Hay deficit averaged 1712.002s over 6 runs (+26.76s slower than its baseline). Under the original trigger, dwell caps of 2, 3, and 5s produced identical runs.
2. `nursery` stages 7–12 grass-tile dwell (`span` 3s, Hay-bearing orders 6s, stage 11 at 1.5s) is a three-way tuned optimum:

| Variant | Mean | Delta |
| --- | ---: | ---: |
| Current 3 / 6 / 1.5 | 1685.245 | — |
| Stage 11 also 6s | 1712.876 | +27.63 |
| Stages 7–12 non-Hay orders lowered to 2s | 1686.259 | +1.01 (within noise) |
| Remove dwell across stages 7–12 | 2118.412 | +433.40 |

Removing dwell loses 433s, proving Hay is the bottleneck across stages 7–12 (`Watering 1` through `Trees 3`) and this dwell knob—the single largest lever in the run—is already maxed out; pushing it further starves Wood and Carrots. Adding a second grass tile on 3×3 also fails: walking between the two tiles costs 200 ticks ≈ 0.4s of grass regrowth, yielding no extra Hay (`board3g` tested, +15s).

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Work backwards from both costs through feasible upgrade sets. Compare bones first, gold first and interleaving. Include expansion resets, speed, drones, power and surplus on one timeline. Prune only by full-state dominance.
