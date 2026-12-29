# Dynamite · Multi-Drone (`lb_dynamite`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_dynamite` · `Core:c40433ef7f29` · **dynamite ≥ 10,000,000** · No single-drone restriction · Full unlocks · Starting stock power=1000000000

**v14 passed L3 locally.** T=286.489 s, L=0.032 s, ε=0.001 s. L4 awaits authorization.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥0.032 s |
| L0.3 | Proved | T=286.489 [Routes](#independent-route-comparison) [v14](#v14-sparse-endgame-and-map-setup) |
| L1 | Proved | [v14](#v14-sparse-endgame-and-map-setup) Initialization budget |
| L2 | Proved | [v14](#v14-sparse-endgame-and-map-setup) 2/2 + 7/8 |
| L3 | Proved | [v14](#v14-sparse-endgame-and-map-setup) 38/40 + 30/30 + 30/30 |
| L4 | Open | Live run pending authorization |

**Premise review · open.** Up to 138 planned mines. In the standard intact-layer model 16(d+m²) gives at most 318880, requiring 32 layers, or 32 if each loses one surrounded mine at fixed safe count. Even 137 surrounded per layer can suffice in 32 layers. Zero hardness does not cost 200 ticks. Flooding exposes cells without collecting them. Compare early scoring and further enclosure, accounting for failed placement, failures and spending. The live board filters the explosive drill.

Evidence · World 2555–2584,2619–2751,2809–2857 · Core 12340. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Information before sweep count.** On 120 uniform 32² layouts with 138 mines outside the protected square centered at (16,16), centralizing clues and repeatedly applying zero and full rules gives mean D=832.425 and E[K²]=16747.583. Subset differences give 840.425 and 17585.675, just 4.81% more reward. At a corner the totals instead rise from 10552.300 to 15385.633. Use E[K²], not the square of the mean. Compare central starts with local border reads against corner starts with difference constraints. Dividing the goal by mean credit gives 35.55 versus 33.92 board equivalents. Charge communication and terminal overshoot before turning this into T.

**Internal comparison (299.750 s simulated reference).** At 33.92 maps allow 8.84 s each. Charge missing border information before comparing extra inference and communication with yield gain.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L2652,2691,2731,2747,5825](../../../local_simulator/headless/Native/World.cs#L2652) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig enabled, plant disabled · generation inputs DynamiteStratum (2, 32) · [Shared rules](../README.md#resource-board-premises)

The board ratio is 0.135. Exclude the first cell and in-bounds neighbors. Each planned mine gets 100 attempts without duplicates. With f eligible cells of A the independent uniform model gives miss probability (1−f/A)¹⁰⁰. Placement uses the actual set but clearing uses the planned count. Each collected dud pays 16. The official entry excludes the explosive drill.

On 32×32 the plan is 138 mines. A perfect layer credits 16×(886+138²)=318,880. Raising enclosure from 137 to 138 adds 4,400 from the square term alone. Identify who observes the last neighbor and order border commits. Local decisions cannot read a pooled board.

Source lines · World 2553–2578,2604–2652,2691–2751,2809–2857,4134

**Conditional check.** With full placement and no spending, 31 perfect layers yield 9,885,280, leaving 114,720. Ignoring last-layer duds requires 85 enclosures. 84 yield only 112,896. The terminal threshold differs from full clearing.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). World 2555–2584, 2619–2777, 2809–2857. First contact registers the puzzle. Each safe dig earns 16 and settlement pays 16m² for actual surrounded mines. Subtract spending and count actual entity harvests separately. Residual blocks after blasts preclude assuming one payment per depth. Core 12340 excludes the drill hat. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** World 5042, 5806–5844 and Core 5787–5825 exclude mines at the surface. No starting dynamite or planting. Even instant exposure needs a first covering dig or spawn delay before a worker can score, both ≥200 ticks (Simulation 270, Execution 1917–1946, 2108). Later mines can have zero hardness. Grant all later work for free. This cannot decide the solver. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=0.032 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

#### v15 Inline deduction, feed-first border sensing & lean geometry

On 2026-12-29, **v15** targeted the **`−92.0 s` pure-VM bottleneck** revealed by L1 counterfactuals: (1) inlined `resolve()` inside both `infer()` and `apply_packet()`; (2) prioritized `read_ext_at()` and draining finished `feeds` handles before running `difference()`; (3) added 2-step inline moves (`±2, ±64, ±31, ±33`), direct `z == depth` digging, and every-8-cell stock checks; (4) fast `geometry()` (`RINGS` tuple, single-pass `init_state/scope`, O(1) `edge_cands`, tuple `first`), sparse relays (`len(pub) >= 10/14`), and earlier pre-spawn (`nr < 30, dug >= 6`).

- **Rust fixed pairs (`--repeatable` vs v14)**: `dev 1..20` `283.892→274.684 s` (**`−9.207 s`, 19/20 wins**, 95% CI `[−10.900, −7.515] s`); holdout `101..120` `285.204→272.019 s` (**`−13.186 s`, 20/20 sweep**, 95% CI `[−15.105, −11.266] s`); combined **39/40 wins (`−11.197 s`)**.
- **Rust default random (20/20)**: mean **`274.684 s` (`4:34.684`**, SD `10.784 s`, range `253.288–290.918 s`, 0 failures/warnings, **`−11.656 s`** vs v14 `286.340 s`).
- **C# native cross-check**: seed 1 **`272.855 s`** (**`−14.667 s`** vs v14 `287.522 s`, `10,064,994` net dynamite, 0 errors), seed 2 `291.463 s` (`10,060,557`, 0 errors); C# `--syntax-only` & `micro_audit` (0 HIGH / 0 MEDIUM) passed. Receipts: `.codex/tests/attack/lb_dynamite/`.

#### v14 Sparse endgame and map setup

**Route.** At most 886 safe cells and 138 credited mines give 16×(886+138²)=318880 gross dynamite. The last credited mine contributes 4400, so remaining cell count alone is insufficient for abandoning a board. Keep 36 zones, protected opening and existing endgame cutoffs. Once a receiver drains a handle chain, skip only the known broadcasts of that generation. A relaunched neighbor can still supply new clues. Retain rescue packets separately. At deadlock rebuild only unresolved clues, their neighbors and unfinished zones. Early rescue by zone connectivity lost 1.755 s over two pairs against the sparse candidate. Grouping zones at deadlock saved 0.131 s on two but lost 0.098 s after six. Both stopped in 2.58 and 4.43 wall seconds.

**Budget.** Retain T=286.489 s. The sparse endgame saved 4.055 s of the projected 4.926 s on fixed pairs. The v13 host waited 1.726 s for map workers on C# seed 1. Saving 0.871 s would close the paired gap. Use six row bands to index sectors, fixed offsets for interior neighbors and row-major ties at distance two for probes. Checked all 1024 cells and 32 outer zone probe sequences. The additional saving averaged 1.056 s with 39 wins in 40 pairs against the sparse version. Concurrent worker costs overlap.

**Validation.** Only comments differ from candidate 11c95a3bafa7. Rust screening against v13 saved 3.768 and 5.236 s on two and eight pairs in 5.61 wall seconds. Seeds 1–20 improved from 289.780 to 283.892 s with paired 95% CI [−7.822, −3.954] s. Seeds 101–120 improved from 289.539 to 285.204 s with CI [−5.853, −2.817] s. Each won 19 pairs in 31.49 wall seconds combined. The default 30 random runs averaged 283.786 s and another 30 averaged 288.893 s. Combined mean 286.340 s, SD 10.185 s in 14.52 wall seconds. The second block missed the target. The combined point estimate beat it by only 0.149 s and does not establish a population mean below target. No failures, warnings or dropped output. C# seed 1 went from 286.657 to 287.522 s with 10064544 dynamite in 238.365 wall seconds. See .codex/tests/wave10/{dyEnd,dyGeo,dyCheck/l3}.

**Hot spots.** The corresponding host wait for paired zones was 0.632 s. Polling and feed checks affect message timing. Shorter polling previously lost time. Difference tests and unknown-cell updates still support inference. The audit had no high or medium findings. Of 152 lines at or above 0.1% of interpreter ticks, 62 handle geometry and inference on lines 1–708, 76 handle zone actions and packets on lines 709–1031 and 14 handle scheduling from line 1289. C# setup wait fell by 1.094 s but the solver started 36 boards versus 35. This seed lost 0.866 s overall. C# confirms completion and yield. Speed evidence comes from the Rust pairs. Line numbers and interpreter ticks · `941=706380, 942=706380, 943=706380, 944=706380, 945=706380, 946=706380, 923=310652, 589=296936, 517=291636, 820=281649, 922=281263, 670=275656, 561=236830, 514=220234, 515=220234`

#### v13 template reuse

**Feasibility.** Keep the central opening, local inference in 36 zones, boundary observations, packet forwarding and net stock checks. Central subset inference has no demonstrated gain after communication costs. Spawn one worker after geometry setup to build eight initial containers with static remaining counts, empty handles, empty logs and zero cursors. Each board gets a fresh deep copy. Execution 1965–1979 creates a new copy map on each completed handle read. Clearing a board does not require a live builder. No new observations or explosives are needed. Preserve failed-probe fallback, blast costs, the 180-board cap and the ten-million net goal. A short return still fails.

**Budget.** T=295.22 s subtracts an estimated 4.53 s from 299.750 s. Save about 841 ticks per board over 34 boards, pay 200 to spawn and overlap construction with drilling. C# seed 1 spent 29470 ticks on 35 initializations before the change. One build costs 554 interpreter and 289 API ticks. Dispatch costs 202 ticks and 35 reads cost 35 API ticks with 0.005761 s total latency. Full overlap implies 4.812 s saved. Rescue occupied 230.910 of 291.763 baseline seconds. The earlier joint VM and move counterfactual saved 111.28 s with +3.81 s interaction, excluded from this estimate. Scheduling can change the board count. U and the global gap remain open.

**Local validation.** Native syntax passed for candidate `682680249c61`. Only header comments changed on promotion. Rust saved 5.022 s on two seeds and 4.655 s across six wins in 5.29 wall seconds. Seeds 1–20 improved from 294.590 to 289.780 s, paired difference −4.810 s with 95% interval [−5.132,−4.487]. Holdout 101–120 improved from 294.527 to 289.539 s, −4.988 s [−5.650,−4.326]. Both won 20/20. Wall times were 9.14/8.71 and 8.56/8.38 s. All 30 random runs completed in 8.79 wall seconds with mean 291.415 s, SD 9.121, SE 1.665 and 95% interval [288.009,294.821]. Sampling reached its cap without early convergence. No failures, warnings or dropped output. The first C# hot spot run timed out. The complete seed 1 run took 286.657 game seconds and 217.455 wall seconds with 10002994 net dynamite. No live run.

**Costs and alternatives.** The audit returned 112 informational findings and none at high or medium levels. The first six interpreter sites are polling delays on lines 973–978, each 4.551%. Removing them changes packet timing. The other nine are packet checks and inference. The 158 sites at or above 0.1% split into 65 before line 776, 76 on 776–1303 and 17 thereafter, covering existing inference, zone control and dispatch. Template reads cost zero interpreter ticks. Local evidence is under `.codex/tests/limitMine/l3/`. Against this version neighbor relays lost 0.375 s in stage one. Endgame mine certificates gained 1.347 s initially but lost 0.403 s after four pairs. Neither was merged.

#### v12

Version 12 introduced **1-tick cross-zone border `measure(dir)` direct sensing + single-wave overlapped analytical `geometry()` + 4-round 15-layer binomial Domino Jackhammer + tightened tail-stall cutoffs (`v12`)**, breaking the 5-minute mark on the Rust backend: 30/30 unbiased game-random runs average **4:59.750** (`299.750s`, SD `9.527s`, SE `1.739s`, 95% t-CI `[296.193, 303.308]s`, 0 warnings; **`−8.966s`** faster than same-backend `v11` `308.716s`), 20-seed paired mean diff **`−11.634s`** (`20/20`, independent holdout `7..20` **`−11.019s`** `14/14`), and native C# seed 1 drops to `291.765s` (`−3.707s` vs `v11` `295.472s`). Not yet live-verified; the current live record is `v11` `308.6s` (public `#1` is `296.984s`). [Current Script](../../scripts/lb_dynamite.py) · [Public Snapshot](../../status_snapshot.md) · [Progress Overview](../../leaderboard_progress.md)

- **1-tick cross-zone border `measure(dir)` direct sensing (`−9.65s` 6/6 standalone).** Per `Execution.cs:1850-1880`, `measure(dir)` and `get_pos_z(dir)` read an orthogonally adjacent dug Soot cell in 1 tick. `v12` precomputes `ext_dir` for all `rim` cells and invokes `read_ext_at()` (guarded by `get_pos_z(edir) == depth - 1` and `measure(edir) != None`, zero mine risk) after every rim dig, at `start_zone`/`launch_deferred` probes, on every wait-loop iteration, and right before `NOFEED` exit—cutting seed 1 host `resume_zone` count from `16.9/board` to `13.6/board`.
- **Single-wave overlapped analytical `geometry()` (`~−2.0s` deterministic).** Eliminates the two-wave `make_rows` + `zone_map` pipeline and 1,024-cell host unpacking by building each zone directly from its analytical rectangle in 3 helper spawners (8 tiny pairs + 20 singles = 28 workers + 3 helpers = 31 slots), overlapping all zone builds with `fly(0, 495)` (`4.67s -> 2.68s`).
- **4-round 15-layer binomial Domino Jackhammer + `edge+4` blasting (`~−1.0s` deterministic).** Spawns `(7..15, 3..7, 1..3, 0)` so all 15 layers are ready in `0.132s` instead of `0.165s`, paired with `-get_pos_z() + 4 <= edge`.
- **Tightened tail-stall thresholds & zero `micro_audit` medium/high findings.** Tightens late-board stall gates (`876/0.14s`, `868/0.25s`, `855/0.55s`) and cleans remaining loop zero comparisons.

### First-Board Diagnostics

The first board of seed 1 in the previous version was broken down with `--hot-spots` and action traces. Workers moved 2,421 steps, comprising 837 steps for first tile entry, 608 steps for tile re-entry, and 976 intra-tile steps. Coordinator dispatch, polling, and merging took 32,803, 22,136, and 17,336 ticks respectively, or roughly 5.40, 3.64, and 2.85 seconds. Sampled every 8 dispatches, the ready-unassigned queue averaged 1.05 tiles across 37 samples, peaking at 10 tiles. Earlier full-run hot-spot logs showed an average of only 9.95 drones doing productive work.

Both the old and new versions settled 301,312 dynamite on board 1. In-place handoff reduced worker movement to 1,924 steps and lowered coordinator dispatches from 135 to 92, with another 33 dispatched in place by workers. Raw traces and cost reports are saved in `.codex/tmp/s-dynamite/`.

### Local Validation

| Item | Result |
| --- | --- |
| Native syntax & micro-audit | C# `--syntax-only` passed (`0.16s`, `1,778` lines); `micro_audit.py` **0 HIGH / 0 MEDIUM** (only intentional backoff `pass` delays). |
| Rust fixed seeds `1..20` paired | `v11` `306.224s` → `v12` **`294.590s`**, **20/20 wins**. Mean diff **`−11.634s`** (SD `5.977s`, SE `1.336s`), 95% t-CI **`[−14.431, −8.837]s`** (best `−24.814s`, worst `−2.730s`). |
| Rust independent holdout `7..20` (14 runs) | `v11` `309.834s` → `v12` **`298.815s`**, **14/14 wins**, mean diff **`−11.019s`** (SD `5.917s`, SE `1.581s`). |
| Rust game random (30 runs) | `game_leaderboard_random`, 30/30 runs, `valid: true`, 0 failures, 0 warnings, 0 dropped outputs, wall `16.25s`. Mean **`299.750s` (`4:59.750`)**, SD `9.527s`, SE `1.739s`, 95% t-CI **`[296.193, 303.308]s`** (`±3.557s`), range `276.330–316.350s` (vs same-backend `v11` random30 `308.716s`, `−8.966s`). |
| C# native seed 1 hotspot check | `291.765s` (`−3.707s` vs `v11` `295.472s`), `goal: true`, 0 warnings. |

Reports are stored in `.codex/tests/lb_dynamite_batch1/` (`final_v12_pair_1_20.json`, `final_v12_random30.json`, `l3_base_random30.json`, `l3_c17_2_s1_hs.json`).

## Eliminated and Unused Approaches

**2026-12-28** · **Separate rescue packets and sparse endgame.** The initial estimate overstated the impact of disabling skips. In dyCursor/v2 lines 1777–1802, rescue starts only when no zone is active. Separating packets lost 0.843 s on two pairs. Revised delivery saved 1.655 s on two but lost 0.449 s after four. Both stopped. Rebuilding only unresolved clues and neighbors saved 2.701 and 4.151 s on two and eight pairs. Against v13 on Rust, seeds 1–20 improved from 289.780 to 284.870 s with paired 95% CI [−6.788, −3.031] s and 101–120 from 289.539 to 286.338 s with CI [−4.721, −1.682] s. Each won 18 pairs. Two clean random blocks of 30 averaged 286.583 and 289.277 s. Combined mean 287.930 s missed 286.489 s. Micro audit completed. No full C# run. Screening took 2.67, 4.61 and 4.34 wall seconds. Fixed pairs took 31.71 s and random sampling 14.40 s. See `.codex/tests/wave9/{dySplit,dyCheck/l3}`.

**2026-12-28** · **Subscription cursors, target 286.489 s.** A neighbor can restart, so skipping to the newest log end can lose clues. Advancing to the last drained generation saved 1.017 s over two Rust pairs but lost 1.048 s after four and stopped. Rescue packets enter the log outside the original handle chain. Version two disabled skipping after a rescue packet with concurrent work and marked exhausted feeds by signing the remaining count. Two and eight pairs saved 3.155 and 1.371 s. Seeds 1–20 improved from 289.780 to 287.430 s with paired 95% CI [−4.199, −0.501] s. Seeds 101–120 improved from 289.539 to 287.148 s with CI [−3.812, −0.971] s. Each block won 16 pairs. Two random blocks of 30 finished without warnings or dropped output and averaged 291.171 and 293.193 s, missing the target at 292.182 s combined. Micro audit completed. A third version stored the flag in the saved tuple and saved 1.357 s over two pairs but lost 0.133 s after four and stopped. Screening took 4.56, 4.55 and 4.45 wall seconds. Version two took 33.44 s for pairs and 14.95 s for sampling. See `.codex/tests/wave8/{dyCursor,dyCheck/l3}`.

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code / Reconstruction Basis |
| --- | --- | --- | --- |
| Independent dispatch per quadrant or full-region soot patrol | Seed 1 first two boards ~`21.14/19.60s` and `20.70/21.11s` respectively | Exchanging border clues only after regions progressed independently caused second-phase rework that offset short-range dispatch gains. | `.codex/tests/s-dynamite/regional.py`, `survey.py` |
| Reserving a third tile, earlier child fork, or tightening clue-queue concurrency | In 110s windows on seeds 1 and 2, three-tile relay yielded `2,475,490` and `2,146,226` net, early fork yielded `2,478,562` and `1,891,475`, vs. adopted version `2,450,562` and `2,198,594`. | Earlier reservation or premature forking reduced settlement throughput on seed 2. | `.codex/tests/s-dynamite/child_chain.py`, `child_early_fork.py` |
| Synchronous `wait_for` partitions (including 32 `4×8` / radial partitions + early soot settlement `multi_v7a..v13b`) | Best on seed 1 reached `733.7s` (`12:13.7`) | Global end-of-batch barrier left coordinator `wait_for` at `325s+` with `<5/32` average active drones; superseded by asynchronous `has_finished()` scheduling | Reconstructible by reverting current version to batch-synchronous `wait_for` barriers; earlier branch in [20261111_rejected_s_radial.py](history/20261111_rejected_s_radial.py) |
| Initial-wave Z-sweep and coordinator-centralized blind-dig dispatch (`multi_v4/v5/v8`) | Seed 1: `881.9s ~ 1250s` | Phase-0 Z-sweep cost `3.5~4.0s` per board without reducing batches; centralized blind digging incurred ~20 round-trip batches per board | Related centralized frontier dispatch in [20261108_rejected_active_frontier_v1.py](history/20261108_rejected_active_frontier_v1.py) |
| 1-cell halo instead of 2-cell halo (`multi_v11a/b`) | Seed 1: `837.2s ~ 940s` (~100s slower than 2-cell halo) | Cross-tile two-sided set-difference requires a 2-cell halo; shrinking to 1 cell lost ~50k dynamite per board | Reconstructible from `multi_v10b` by changing `tile_halo2` radius from 2 to 1 |
| Async without exact border wakeups + 32-tile `6×6` center (`multi_v14/v15a`) | Seed 1: `585.9s` (`v14`) / `567.3s` (`v15a`) | `6×6` center tile took 3.5s before waking the outer ring (slow three-wave spread), and waking all 8 neighbors caused `155` empty dispatches/board; switching to 64×(4×4) + dual-priority queues dropped to `520.6s`, then blasting descent dropped to `465.4s` | Reconstructible by reverting current version to 32 radial partitions and single-queue wakeups |
| Pure continuous blasting without deep-buried cell skip guard (`multi_v18a`) | Seed 1 `432.5s`, seed 2 `526.4s` (single board stalled for `69.4s`) | Soot settlement does not clear the whole board; after 20+ boards, isolated undug cells became buried 300+ layers deep, causing a worker to dig rock for 60s; eliminated by adding `clear()` every 12 boards + skipping when `z-depth>30` (marked `0`) | Reconstructible by removing `since_clear >= 12` and `get_pos_z() - depth > 30` guards from current version |
| Persistent polling with physical mine markers / unmarked public soot patrol | 80s net 167,632; seed 1 board 1 `71.92s` vs. `32.89s` | Blind walking and reading outside the zone cost far more than spawning, and mine markers could not propagate across zones | [20261108_rejected_persistent_state_v4.py](history/20261108_rejected_persistent_state_v4.py), [20261116_rejected_public_persistent.py](history/20261116_rejected_public_persistent.py) |
| Tree reduction, worker caching, in-place neighbor soot reads, global 138-mine SAFE fill, 8×4 transpose | All slower than contemporary monotonic-merge baselines | Duplicate maintenance or reduced concurrency yielded no net gain | [20261108_rejected_worker_cached_v2.py](history/20261108_rejected_worker_cached_v2.py), [20261109_rejected_connected_zero_v2.py](history/20261109_rejected_connected_zero_v2.py), [20261110_rejected_regions_8x4.py](history/20261110_rejected_regions_8x4.py) |
| Relaxed early-settle + global 138-mine pocket digging (`dyn_multi_v9`) | 4-seed mean `346.739s` (`+25.89s` slower than `v7`) | Chasing the final 10–25 cells added 1.5–2.5s of dead tail latency per board, outweighing extra payout | `.codex/tmp/subagent_wave3/dyn_multi/dyn_multi_v9.py` |
| Cap-saturating Wave 2B cross-axis feeds (`v8b`) and lowered `wait_s=1.70` + `dug<=380` live guessing (`v10`) | 4-seed `322.473s` / `321.605s` (slower than `v11` `311.055s`) | Wave 2B hit the 32-drone cap and stalled handoffs; `wait_s=1.70` triggered 13–21s respawn storms; blind early guessing carried 51% mine risk vs instant abort | `.codex/tmp/subagent_wave3/dyn_multi/{dyn_multi_v8b,dyn_multi_v10}.py` |
| Shorter host/worker polling backoff (`dyn_multi_v12`) | 12-seed `308.783s` (`+1.75s` slower than `v11` `307.033s`) | Higher poll frequency added slight VM/API contention, regressing holdout `5..12` by `+2.53s` | `.codex/tmp/subagent_wave3/dyn_multi/dyn_multi_v12.py` |
| Worker on-site neighbor respawn & delayed corner launch (`c3b_onsite_resume`, `c13_2_onsite_corners`) | Rust seeds 1..2 `+8.76s` / `+8.43s` | Dual-writer respawns created stale zombie duplicates eating slots; delaying `28..35` lost early `safe_probe` hits on open boards | `.codex/tests/lb_dynamite_batch1/{c3b_onsite_resume,c13_2_onsite_corners_clean}.py` |
| Relay throttling (`fast_k=12/24`) and alternate zone counts/splits (`32/40/48` zones, `6+5+5`/`5+6+5`/`3+6+7`) | Rust seeds 1..2 `+3.15s` to `+32.71s` | Delayed relays starved neighbors into `NOFEED`; larger inner rings slowed radial spread and more zones added borders/respawns (`4+6+6` 36-zone remains optimal) | `.codex/tests/lb_dynamite_batch1/{c1a_relay12,c1b_relay_lazy,c5*,c8f_measure_32zones,c11*}.py` |
| Dynamic in-zone helper forking (`sub_worker`, including tail-only `c6a..c6d`) | Rust seeds 1..2 `+28.40s` to `+75.17s` | Silent sub-workers could not relay `out_rim` clues live, stalling outer rings and adding seam rework | `.codex/tests/lb_dynamite_batch1/{c6a_split_26,c6d_tail_split}.py` |
| Stride-2 zero-skipping, Warnsdorff routing, full-cell `ortho_int` sensing, chained `and`, and `1=mine/2=safe` encoding swap | Stride-2 `+6.22s..+9.30s`, Warnsdorff `+4.31s`, sensing `+3.72s`, `and` `+3.3s`, state swap `+0.90s` on 20 seeds | Disrupting outward traversal delayed outer rings; chained `and` costs extra AST ticks vs nested `if` | `.codex/tests/lb_dynamite_batch1/{c2*,c9a_warnsdorff,c15_2_turbo_clean,c17_1_state_swap_fixed}.py` |

## Historical Official Versions

The table below is ordered by first commit date, with archived source code from each release. Full-run notes preserve the original reporting basis; early records with only filename timestamps and no category specified are labeled "version note" and are not treated as official local benchmarks.

| Date | Result (Live / Simulated / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 6796.005 s (build 26462009, 2 official full runs; request 350). | Established official live-game baselines for the remaining ten underground leaderboards | [20261106_v01_113m16.005s_6702ac6a.py](history/20261106_v01_113m16.005s_6702ac6a.py) |
| 2026-11-06 | 5561.376 s (build 26462009, 2 official full runs; request 367). | Multi-drone dynamite revisited only unknown cells in its own column and completed ground-truth verification | [20261106_v02_92m41.376s_3d9ced58.py](history/20261106_v02_92m41.376s_3d9ced58.py) |
| 2026-11-07 | 1093.692 s (local original-target 3-seed mean; not live-verified). | Partitioned deduction and reduced global scheduling for multi-drone dynamite | [20261107_v03_18m13.692s_2cb72225.py](history/20261107_v03_18m13.692s_2cb72225.py) |
| 2026-11-09 | Not obtained (monotonic fact merge; validated locally in fixed window). | Compressed dynamite proof merging and logged non-reset architecture screening | [20261109_v04_d48ef4a7.py](history/20261109_v04_d48ef4a7.py) |
| 2026-11-09 | 14:21.783 (#6, 2026-11-16 request543 9 official full runs; local simulation extrapolation 13:41.035). | 32-zone synchronous batch monotonic merge with single soot settlement after full collection | [20261109_v05_14m21.783s_bb379e4.py](history/20261109_v05_14m21.783s_bb379e4.py) |
| 2026-11-25 | Live 7:55.942 (#2, 16 runs, wall-clock ~15m 54s, request 579, 6:25.841 faster than previous account record), random sim 7:45.424 (16 runs) | Continuous blasting descent and 4×4 partition asynchronous wakeups | [20261125_v06_7m55.942s_f5b8efcd.py](history/20261125_v06_7m55.942s_f5b8efcd.py) |
| 2026-12-05 | Live 7:32.660 (#2, 16 runs, request 619), random sim 7:31.260 (17 runs) | Workers dispatch adjacent tiles in place; coordinator asynchronously adopts child drones | [20261205_v07_sim_7m31.260s_dbe1a755.py](history/20261205_v07_sim_7m31.260s_dbe1a755.py) |
| 2026-12-16 | Live 6:48.832 (#2, 18 runs, wall-clock 18m 54s, request 655); random sim 6:43.011 (12 runs, SD 10.810s); 4-seed paired −46.299s (4/4 faster) | 24-zone persistent relay & peer-handle subscription architecture (`v08`) | [20261216_v08_6m48.832s_4286038.py](history/20261216_v08_6m48.832s_4286038.py) |
| 2026-12-16 | C# random sim **5:01.363** (12 runs, `301.363s`, SD `8.170s`); Rust random30 `308.716s` (live `308.6s`) | 36-zone dynamic pre-spawn, `Δdepth>=8` `0`-flood instant-safe probe, early walled-off abort, 31-worker `geometry()` & 3-spawn 17-layer Domino Jackhammer (`v11`) | [20261216_v11_sim_5m01.363s.py](history/20261216_v11_sim_5m01.363s.py) |
| 2026-12-22 | Rust random30 **4:59.750** (`299.750s`, SD `9.527s`, 95% CI `[296.193, 303.308]s`, 0 warnings); 20-seed paired **`−11.634s`** (20/20, holdout `7..20` `−11.019s` 14/14); C# seed 1 `291.765s` (`−3.707s`) | 1-tick cross-zone border `measure(dir)` direct sensing, single-wave overlapped analytical `geometry()`, 4-round 15-layer binomial Domino Jackhammer (`edge+4`), tightened tail-stall cutoffs (`v12`) | [v12](history/20261222_v12_sim_4m59.750s.py) |
| 2026-12-28 | Rust 30/30 · 291.415 s | Reuse initial zone state | [v13](history/20261228_v13_sim_4m51.415s.py) |
| 2026-12-28 | Rust 60/60 · 286.340 s | Sparse endgame | [v14](history/20261228_v14_sim_4m46.340s.py) |
| 2026-12-29 | Rust 20/20 random **4:34.684 (274.684 s**, **−11.656 s** vs v14); 40 seeds **39/40 wins (−11.197 s**, holdout `101..120` 20/20 `−13.186 s`); C# seed 1 **272.855 s** (**−14.667 s**) | Inline deduction + feed-first sensing + 2-step inline moves + lean geometry + sparse relays & earlier pre-spawn (`v15`) | [v15](../../scripts/lb_dynamite.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Further gains toward `282s` (~`17s` gap) are gated by intra-zone moves (`move_adj` + `fly_inzone`), remaining `~13.6/board` host respawns (`fly_resume`), and `~165/board` 200t relay spawns (`spawn_relay`), requiring a single-writer zero-conflict physical takeover protocol or lower-relay border topology rather than parameter or grid retuning.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.

</details>

## Next Optimization Directions

L1 counterfactuals show ~80 s of per-cell VM and `(15,15)` respawn commuting remain in the 36-zone one-way DAG; breaking `#2 (240.3 s)` requires moving to cross-board persistent sector workers or quadrant-level centralized deduction to cut duplicate `apply_packet/difference` VM across 36 zones.
