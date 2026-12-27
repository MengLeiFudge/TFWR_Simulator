# Hay (Multi-Drone) (`lb_hay`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_hay` · `Core:c40433ef7f29` · **hay ≥ 2,000,000,000** · No single-drone restriction · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=25.218 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥25.218 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** Grass regrows. At most 81,920 per harvest requires 24415 harvests. Fixed supports without selection match at most one of three species, giving mean ≤27,648 and at least 72338 fixed harvests to reach the goal in expectation under uniform requests. A square and a P with exterior bushes hit 21/72 and 20/72. The P needs internal hits or shared support savings. Compare rerolls, support rewrites and natural regrowth jointly.

Evidence · World 1384–1413,1478–1502 · Farm 2011. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Two cells versus four.** Bush supports give 23/72 per redraw on an adjacent pair. Grass regenerates after harvest. Cut mismatches immediately and alternate when matched. Mean actions 72/23+1=4.1304 versus 72/21+1=4.4286. Extra waiting or control beyond 59.6 ticks per harvest erases the benefit. The minimum four-action revisit lasts 0.131688 seconds and needs water ≥0.700 throughout. Aligned pairs along the long axis of 32 regions of 8×4 stay four cells apart. Ideal pooled work is 103.75 seconds, 108.77 with 40 ticks per harvest. Three bottles for each of 64 cells need 7.5 seconds of supply before evaporation. The full VM path is unverified.

**Internal comparison (106.737 s simulated reference).** The ideal share is 849.87 ticks per credit with 23.78 left after actions. Overlapping setup cannot rescue 40 control ticks.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L842,1287,1384,1456,1478](../../../local_simulator/headless/Native/World.cs#L842) · [Farm.cs L2011](../../../local_simulator/headless/Native/Farm.cs#L2011) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

At entity restart, reject offsets wrapping to self or exceeding Manhattan radius three before wrapping. Count accepted offsets per destination and choose among three other species. Check support species at harvest and charge seed, occupancy and rewrites.

Label active cells, fixed supports and shared borders on the torus. With exterior bushes, full-size squares of four and P sets of five hit 21/72 and 20/72 per cell. Branch on whether the neighboring rewrite precedes harvest. Check simultaneous tiling, shared water and setup for 32 zones.

Source lines · World 1456–1522 · Farm 591–613,2011

**Conditional check.** With fixed bushes and only external hits, independent draws require 72/21 versus 72/20 attempts per hit. The P layout needs 5% more requests. Break-even requires mean cost at most 20/21 of the square cost or productive internal hits.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Grass pays at most 512×160 per ripe harvest. Regrowth and rerolls pay nothing. Farm 2011 permits free regrowth. Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 24415 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. Half-open 200-operation windows permit one submission per slot. Replacement costs a spawn delay. Clearing destroys siblings and costs another window. Even granting free forks the first five windows hold at most 1+2+4+8+16 submissions, then 32 each. Waive the last window. At 164610 ns per operation, 153200 ticks give L=25.218 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-24, upgraded to **v12 (`cand_flat_opt1`, flat open-ended mid-flight startup `launch_0..launch_31` + SA-rebalanced bush assignments + 0-tick `continue` & nested `if` VM cleanup)**:
- **Rust unbiased random (`68/68` runs, `7,258.1` game-s, `0` fails, `0` warns)**: **`1:46.737` (`106.737 s`)** (SD `0.401 s`, SE `0.049 s`, 95% CI `[106.640, 106.834] s`, **`−0.284 s`** vs v11 `107.020 s`).
- **Rust 40-seed paired (`dev 1..20 + holdout 31..50`) vs v11**: Dev `107.196 s → 106.836 s` (`−0.360 s`, 95% CI `[−0.626, −0.094] s`, `15/20` wins), Holdout `107.107 s → 106.875 s` (`−0.232 s`, 95% CI `[−0.421, −0.042] s`, `13/20` wins), combined **`−0.296 s` (`28/40` wins)**.
- **Native C# 4-seed paired (`1..4`) vs v11**: `107.254 s → 107.040 s` (`−0.214 s`, `0` fails, `0` warns).
- Passed `generate.py --check`, native `--syntax-only`, exact native AST **`34,473`** (`<= 100,000`), and `micro_audit.py` **OK (0 findings)**. Core changes: parents spawn children mid-flight along SA-rebalanced open-ended 2-opt/Or-opt bush paths ending directly at `(x+1, y)` (`1,138 → 992` startup moves, avg ready `2.158 s → 1.848 s`), plus `pass → continue` in `harvest_full` and nested `if` in `warm_roll`. Archived v11 to `history/20261207_v11_1m46.997s_8b66af0.py`. [Execution Script](../../scripts/lb_hay.py) · [Codegen Recipe](lb_hay.codegen.json) · [Frozen Policy and Layout](lb_hay.policy.json) · [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

Prior version (v11, 2026-12-07 live `1:46.997`, C# random `1:47.052`) established the 32-drone 2×2 active zone + 551 fixed Bushes + 2-tile warmup architecture:

Worker drones are spawned along the way and begin production immediately after planting their own Bushes. Each active zone first plants the two northern tiles as temporary Bushes and alternates harvesting full-companion Hay 51 times on the two southern tiles, prioritizing the first water tank for newly regrown dry tiles. Temporary Bushes are planted together with fixed Bushes. At the end of warm-up, the temporary Bushes are cleared, the first water tank is applied to the two new Grass tiles along the way, and the drone transitions into 4-tile scheduling.

The 4-tile policy selects actions based on companion request, tile role, and 1-step grass age. The 72-key decode tables for each orientation share coordinate and companion-request keys; table references are swapped after moves, and 96 hot-path successors reference dispatch rows directly. Watering adds 1 tank once water stock reaches 12 tanks, up to 2 tanks at 32 tanks, and tops off to full at 72 tanks. The first 700 counted harvests (including warm-up) skip Hay inventory queries, checking every 4 harvests thereafter. Once any drone confirms stock has reached 2 billion, it clears the field; the native game switches that drone's execution state to the main drone and removes the rest.

On 2026-12-06, native `hay` game-random adaptive sampling completed **68/68** runs, totaling **7,279.514 game seconds**, mean **1:47.052**, SD **0.412 s**, adaptive 95% CI **[1:46.848, 1:47.255]**. Using all 5 parallel queue slots, wall time was **48.200 s**. Per-run final stock was **2,000,033,792–2,001,267,712**, all finishing normally with only the main drone remaining. Zero failures, zero warnings, zero dropped output, native AST **29,213**. Receipts and per-run stock logs are in `.codex/tmp/hay-multi-v2/final-formal*`.

Paired against `eec44b3` on fixed seeds 1–30, the mean improved **1:47.690 → 1:47.075**, **28/30** faster, average saving **0.615 s**, 95% paired CI **[0.499, 0.730] s**, wall time **25.980 / 21.530 s**. On 2026-12-07, the official full live-game run (request 587, **68/68** runs, `finished=true`, wall time **368.0 s**, zero errors and zero warnings, per-run range **1:46.234–1:47.569**) achieved a mean of **1:46.997**, differing from the local random mean **1:47.052** by only **0.055 s (0.05%)**. Refreshed via Steam SDK on 2026-12-06 18:42 UTC, the account's public best updated to **1:46.997 (#5)**, **+1.0% (1.062 s)** behind #1 **1:45.935**, **+0.8% (0.832 s)** behind #3 **1:46.165**, and **0.7% (0.728 s)** faster than #10 **1:47.725**. [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

### Seed 1 Cost Breakdown

Output in the first 20 s rose from **301,085,184** to **307,240,960** (+2.04%). Entries into wait loops dropped **696 → 503** times; maturity checks and waiting for ripeness dropped **278,022 → 107,971t**, and together with concurrent watering and movement totaled **1,433,822 → 1,259,371t**.

C# hotspot costs are converted in the table below by dividing the sum across all drone slots by `32 × 6,075t/s`. The gap while drones are not yet active during spawning is counted under other costs, while serial table construction on the main drone is priced on a single-drone basis.

| Item | `eec44b3` (s) | Dual-Grass Warm-Up Version (s) |
| --- | ---: | ---: |
| Table construction & function definitions | 0.088 | 0.085 |
| Spawning & setup | 1.721 | 1.843 |
| Production harvest, movement & planting | 101.001 | 101.585 |
| Watering | 0.756 | 0.743 |
| Maturity checks & waiting for ripeness | 1.559 | 0.681 |
| Production interpreter (excl. ripeness wait) | 1.731 | 1.744 |
| Remaining APIs (reading companions, etc.) & scheduling delta | 0.955 | 0.875 |
| **Full run** | **107.811** | **107.557** |

Pre-spawn module initialization and dispatch-table setup dropped **1,562 → 994t**, saving **0.093 s** in practice. In the same warm-up ablation, sharing step-sequence tuples alone saved **635t**, saving **0.100 s** on the 30-seed mean. Moving dispatch-table construction to run in parallel on worker drones yielded identical per-run game times across the same 30 seeds while wall time rose **27.080 → 27.930 s**, shifting table building from **688t/run** to **688t/drone**. Per-drone 4-tile decode setup still takes **484t**, deferred until after warm-up. Full-run hotspot wall times were **5.126 / 3.835 s**; the breakdown is in `.codex/tmp/hay-multi-v2/native-breakdown.txt`.

### Legacy Shared-Bush Layout and Startup Overlap

The legacy version used 32 horizontal pairs of Grass tiles under 436 shared Bushes, where each drone set up its tiles and began production after a single binary-tree spawn wave. That implementation previously submitted **1:50.512** over 66 full live-game runs.

In the 2026-11-15 phase, freezing the `fa567eb` baseline under the **native 2B Hay target**, full comparison on seeds 0 / 1 / 123:

| seed | Baseline (s) | Shared-Layout Version (s) |
| --- | ---: | ---: |
| 0 | 112.337106840 | 111.470599800 |
| 1 | 112.696615080 | 111.748296870 |
| 123 | 112.247065170 | 111.593728080 |

The shared-layout mean improved 112.426929030 → 111.604208250 s, a 0.73% reduction. On seed 1, actual `plant` calls dropped 768 → 436 and `move` dropped 26983 → 25663; the legacy figure of 960 was the count of logical support visits and should not be described as 960 plantings. Reports, geometry, and source fingerprints were stored in `.codex/gemini-directions-20261115/{hay-base,final-hay}-seed*.json` (raw materials cleaned up on 2026-11-17) and `hay-geometry.json`; pinned sources are in [Source Record](../../github_strategy_research.md#gemini交接的公开机制). The legacy request 255 official 65-run result of 112.014277 s is historical, and the earlier public best of 111.991 s came from an even older version.

After further review of upstream evolution and dispatch rules, taking the `f589e13` shared-layout version as baseline and changing only how preparation overlaps with production:

| seed | `f589e13` (s) | `5f34716` (s) |
| --- | ---: | ---: |
| 0 | 111.470599800 | 110.600965170 |
| 1 | 111.748296870 | 110.974959090 |
| 123 | 111.593728080 | 110.817262710 |

The mean improved 111.604208250 → 110.797728990 s, a 0.72% reduction, with all three seeds improving. Spawns dropped 62 → 31 while `plant` stayed at 436; seed 1 moves went 25663 → 25728, showing the gain came from startup overlap rather than fewer total moves. At 15 wall-clock seconds per case under the native initial scene and 2B target, all three runs of the final source finished normally, met the target, preserved state integrity with only the main drone remaining, and passed the native parser; assemblies, assets, and initial state matched the baseline. Low-water warnings from shared water-tank contention were kept without adding extra stock. Reports and fingerprints were stored in `.codex/brigante-review-20261115/{final-hay-seed*.json,results.json}` (raw materials cleaned up on 2026-11-17); sources and trade-offs are in [Follow-Up Research](../../github_strategy_research.md#指定仓库的演进与接续验证).

## Eliminated and Unused Approaches

**2026-12-28** · The 24-wide layout gives each of 32 regions four active cells and 14 bushes. Minimum cross-region distance is four. Eight warm-up laps and immediate scheduling added 0.052 and 0.471 s on the first two Rust seeds. Reserving the first five seconds of water by drone and cell saved 0.230 s on two pairs and 0.533 s on eight. Candidate `30154cae8a6f` saved 0.216 s on 1–20 but only 0.024 s on 101–120 with interval [−0.319,+0.272]. The holdout mean of 106.766 s missed 106.200 s. Keep the baseline. See `.codex/tests/wave3/{hay24,hayCheck/l3}/`.

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| 4-tile targeted first tank & dry-tile revisit pricing | Seed 1 first-20s output 300,687,360; fixed 30-seed mean saved 0.190 s, 23/30 faster | Warm-up concentrates limited water on two tiles first, yielding a larger full-run gain. Adding only the targeted first tank saved 0.122 s on average | `.codex/tests/hay-multi-v2/{hybrid.py,variants.py}` |
| Dual-grass warm-up, 1-tank reserve of 6 | First 68 runs averaged 1:46.914, with 1 run reporting low water | Multiple drones simultaneously drew water at low stock. Raised to 12 tanks and re-ran full sampling | `.codex/tmp/hay-multi-v2/reserve6-formal.json` |
| Switch to low-action table once water is plentiful | Against the same dual-grass warm-up control, fixed 30-seed mean was 0.155 s slower; accepting in-place wait only when watering helps was 0.168 s slower | Seed 1 direct wait averaged ~268t/occurrence; after watering-filter gating, waits averaged ~247t/occurrence and still did not break even over a full run | `.codex/tests/hay-multi-v2/hybrid.py` |
| 2-step grass-age dynamic 4-tile policy | Seed 1 took 119.9–120.5 s | Screened pricing converged to the same long-run cycle and nearly stopped replanting supports, raising the mathematical action floor to ~885.71t/harvest. The 1-step model reached ~799.41t/harvest while keeping native maturity checks | `.codex/tests/hay-multi-dyn/{solve.js,sweep.sh,sweep_low.sh}` |
| Check companion type before lookup after unpacking | Under the same 2-step grass-age policy, seed 1 was 121.006 s vs 119.908 s for direct 72-key lookup | Table-building savings were smaller than per-step type checking and dispatch overhead | `.codex/tests/hay-multi-dyn/{split,direct}.py` |
| Open setup path entering from nearest corner | All three candidates were slower than the adopted version on seed 1; the best on 4 seeds saved only ~0.033 s on average | The model saved a few steps, but early active supports and water allocation offset the gain | `.codex/tests/hay-multi-dyn/route_tune.py` |
| Pure rolling grass harvest | After fixing the target, historical external entry was still far slower than dual-grass polyculture | Lacks the 160× companion bonus; stock growth under real-time speedup is not a game-time score | [Archived Entries](history/) (original log did not cite a standalone source) |
| 4 production tiles with fixed Bush async queue | Component run 64.921855 s, net 551896064 Hay | Initialization, rerolls, and maturity rotation did not beat dual-grass throughput | [Archived Entries](history/) (original log did not cite a standalone source) |
| Two drones sharing dynamic supports, whole-generation freeze | Component run 62.699949 s, net 187724800 Hay | Centralized installation, dispatch, and waiting consumed the acceptance-rate gain | [Archived Entries](history/) (original log did not cite a standalone source) |
| Same drone chasing distant Tree/Carrot support; entity mailbox & helper | Historical same-drone dynamic support and communication budgets failed to break even | Round-trip travel, tilling, physical signaling, and losing resident producer drones cost more than rerolling in place; Carrot is mechanically valid as a support | [Archived Entries](history/) (original log did not cite a standalone source) |
| GitHub staggered-column layered spawn | Both seed 1 candidate and parent were 112.69529820 s | Fewer low-multiplier harvests did not speed up the full run; no replacement for ties | [20261028_rejected_github.py](history/20261028_rejected_github.py) |
| 31 units, Tree-only, 3-tank-only watering | Slower in prior live-game tests | Lower parallelism or weaker low-stock watering yielded no net gain | [Legacy Archive](history/) (multiple directions; see version table) |
| Higher periodic watering on top of shared supports | Three seeds 112.35768309 / 112.60443348 / 112.46007051 s, all slower than shared-support version and two slower than baseline | Extra 1-tank watering at 0.4 threshold for the first 13 cycles and 2-tank watering at 0.73 every 8 cycles thereafter did not pay off; representative closed | Reproducible by adding the above watering rules to current `hay_pair`; `hay-steady` report stored in that round's `.codex/` |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Import TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial updates to selected leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-24 | Unrecorded | Improve Hay leaderboard polyculture route | [20260424_v03_2160f4c6.py](history/20260424_v03_2160f4c6.py) |
| 2026-04-24 | Unrecorded | Tune Hay leaderboard watering thresholds | [20260424_v04_966327c5.py](history/20260424_v04_966327c5.py) |
| 2026-04-24 | Unrecorded | Increase Hay leaderboard watering intensity | [20260424_v05_f3edac6e.py](history/20260424_v05_f3edac6e.py) |
| 2026-04-25 | Unrecorded | Increase multi-drone Hay watering intensity | [20260425_v06_59977c47.py](history/20260425_v06_59977c47.py) |
| 2026-05-31 | Version note 2m48.124s | Refactor: consolidate leaderboard script sources of truth | [20260531_v07_2m48.124s_0224fb21.py](history/20260531_v07_2m48.124s_0224fb21.py) |
| 2026-06-09 | Version note 2m48.124s | Cache water-stock reads for resource leaderboards | [20260609_v08_2m48.124s_55e362fc.py](history/20260609_v08_2m48.124s_55e362fc.py) |
| 2026-11-15 | Local fixed 3-seed 1:50.798, live 1:50.512 (66 runs) | 436 shared supports; overlap setup with dual-grass production | [Executable 5f34716](history/20261115_v09_sim_1m50.798s_5f34716.py) |
| 2026-12-07 | Local game-random 1:47.673 (67/67), fixed seeds 1–30 avg −2.952 s | 32 dynamic 4-tile zones with tiered low-stock watering | [Executable eec44b3](history/20261207_v10_sim_1m47.673s_eec44b3.py) |
| 2026-12-07 | Local game-random 1:47.052 (68/68), fixed seeds 1–30 avg −0.615 s | Dual-grass warm-up, shared step-sequence tuples | [Current Execution Script](../../scripts/lb_hay.py) |

The native random 67-run benchmark for `eec44b3` totaled 7,214.059 game seconds, 95% CI [1:47.460, 1:47.885], wall time 52.990 s. It reduced seed 1's first-20s ripeness wait from 4.130 s (full-tank prototype) to 1.430 s and beat `5f34716` on all 30 fixed seeds (1–30) by an average of 2.952 s. Receipts are in `.codex/tmp/hay-multi-dyn/final-formal*`.

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Each cell sees three internal targets in a 2×2 square and four in a P pentomino. With bushes outside, immediate external hits are 21/72 and 20/72. Compare active set sizes, shared supports and adaptive assignments under the same reachable-state evaluation. Include setup, water contention and decoding. A sampled five-cell cost cannot settle the comparison.
