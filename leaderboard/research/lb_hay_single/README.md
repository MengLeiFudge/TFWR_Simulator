# Hay (Single-Drone) (`lb_hay_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_hay_single` · `Core:c40433ef7f29` · **hay ≥ 100,000,000** · Single drone · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=40.164 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥40.164 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** Grass regrows. At most 81,920 per harvest requires 1221 harvests. Fixed supports without selection match at most one of three species, giving mean ≤27,648 and at least 3617 fixed harvests to reach the goal in expectation under uniform requests. Widths 3–8 give 8,14,20,22,24,24 distinct destinations after excluding self. Compare rerolls, support rewrites and natural regrowth jointly.

Evidence · World 1384–1413,1478–1502 · Farm 2011. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Two cells versus four.** Bush supports give 23/72 per redraw on an adjacent pair. Grass regenerates after harvest. Cut mismatches immediately and alternate when matched. Mean actions 72/23+1=4.1304 versus 72/21+1=4.4286. Extra waiting or control beyond 59.6 ticks per harvest erases the benefit. The minimum four-action revisit lasts 0.131688 seconds and needs water ≥0.700 throughout. 1221 harvests take 166.03 seconds before overhead or 174.07 with 40 ticks each. A 178-second budget leaves 3.93 for setup, water and retirement. The full VM path is unverified.

**Internal comparison (164.124 s simulated reference).** Only 816.58 ticks per credit. The pair model already spends 826.09. Recover requests for other support types currently discarded.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L842,1287,1384,1456,1478](../../../local_simulator/headless/Native/World.cs#L842) · [Farm.cs L2011](../../../local_simulator/headless/Native/Farm.cs#L2011) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig disabled · [Shared rules](../README.md#resource-board-premises)

At entity restart, reject offsets wrapping to self or exceeding Manhattan radius three before wrapping. Count accepted offsets per destination and choose among three other species. Check support species at harvest and charge seed, occupancy and rewrites.

On 3×3 four of 24 offsets return to self. Each axial destination has weight two and each diagonal three out of 20. Enumerate support graphs with these weights and track age, water and known requests. Advance all other ages when choosing between waiting and cutting for regrowth.

Source lines · World 1456–1522 · Farm 591–613,2011

**Conditional check.** On 3×3 with one active cell and eight fixed supports of one eligible species the hit rate is 20/60. A second unsupported active cell reduces this to 18/60 axially or 17/60 diagonally. Active count alone loses geometry.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Grass pays at most 512×160 per ripe harvest. Regrowth and rerolls pay nothing. Farm 2011 permits free regrowth. Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 1221 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. One worker, waive the final cooldown. At 164610 ns per operation, 244000 ticks give L=40.164 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

Uses a **5-P 5-tile dynamic active zone** `((0,2),(1,2),(2,2),(0,1),(1,1))` on a 3×3 field (only 4 fixed Bushes), preserving horizontal mirror symmetry `x'=(1-x) mod 3` and three canonical landing decode tables (sharing 9 coordinates and 27 companion-request keys). By embedding fidelity-preserving fallback projection (`max_keep=2600`, `wait=370`) inside Bellman RVI iterations, the original 29,080 read states are losslessly compressed into **857 minimized read states, 71 actions, and 224 dedicated successors**, maintaining 100% entity and companion soundness well below the 100,000 native AST limit. The opening walks East, East, North, North from `(0,0)` to plant all four Bushes and arrive directly at `(2,2)`, saving another move and plant (400t) over the previous T-shaped layout. [Current Script](../../scripts/lb_hay_single.py) · [Generator](hay_single_gen.py) · [Recipe](lb_hay_single.codegen.json) · [Frozen State Table](lb_hay_single.policy.json)

On 2026-12-09, native `hay_single` game-random sampling completed **200/200** runs, totaling **32,824.869 game seconds**, mean **2:44.124**, SD **2.092 s**, 95% CI **[2:43.833, 2:44.416]**, wall time **6.59 s** (first crossing 7200 game seconds in **2.702 s**, 20 parallel workers), zero failures, zero warnings, zero dropped output. Paired on fixed seeds 1–256 against the previous `ba13e08` version, **167/256** were faster (**2:45.047 → 2:44.061**), net average saving **0.986 s** (95% paired CI **[0.742, 1.230] s**), 256/256 passing, zero warnings. Both native `--syntax-only` and `generate.py --check` passed. Receipts are in `.codex/tmp/hay-single-5p/`.

On 2026-12-09, the official full live-game run (request `606`, **44/44** runs, `finished=true`, wall time **18.8 s**, zero errors and zero warnings) achieved a mean of **2:44.237** (differing from the local 200-run random mean **2:44.124** by only **0.113 s / 0.07%**). Refreshed via Steam SDK on 2026-12-09 14:53 UTC, it reached world **#1 (out of 1,883 players)**, **0.141 s** ahead of the former #1 (now #2) at **2:44.378** and **0.607 s** ahead of #3 at **2:44.844**. [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

### Prior T-Shape Baseline and Seed 1 Native Cost (Archived Reference)

Opening includes initialization and the first native Grass harvest; the rest are categorized by actual API calls inside the counted loop. The table below compares `dea9493` and `04149e9` (first adoption of the T-shaped active zone).

| Item (ticks) | `dea9493` 2×2 | T-Shaped 4-Tile |
| --- | ---: | ---: |
| Opening API / interpreter | 2,400 / 1,029 | 2,602 / 1,921 |
| Harvest (incl. rerolls) | 592,400 | 638,400 |
| Movement | 312,200 | 305,400 |
| Support planting | 73,200 | 67,200 |
| `harvest_wait` watering / maturity check | 8,200 / 8,904 | 8,400 / 9,002 |
| `harvest_full` watering / maturity check | 1,400 / 1,390 | 1,600 / 1,449 |
| `get_companion()` | 2,962 | 3,192 |
| Remaining APIs | 56 | 59 |
| Production interpreter | 16,198 | 17,152 |
| **Full run** | **1,020,339** | **1,056,377** |

Across 256 runs, average moves per run dropped **1,561.75 → 1,518.29**, support plantings dropped **372.58 → 332.06**, and harvests including rerolls went **2,894.34 → 2,946.86**. Those three native action categories saved ~**6,292t** on average, partially offset by extra watering, ripeness waiting, and startup. The generator reads the frozen 1,225 read states and mechanically rebuilds the execution script. Any pricing change requires re-solving and verifying the state table.

## Eliminated and Unused Approaches

**2026-12-28** · After matching the C# seed 1 script hash, sum shortest distances from the origin through 3308 successful 200-tick non-movement actions on a 3×3 torus. Holding locations and order fixed requires at least 1564 steps against 1564 observed, leaving at most 0 steps (0.000000 s) at unchanged other costs. Skipping stations requires changing how companion requests are resolved. The current action order leaves no shorter transfer. This applies only to that trace. See ./.codex/tmp/all25_deep/lb_hay_single/base/bar.jsonl.

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Add 0.85 / 0.98 gate to 2×2 in-place watering | Fixed-seed mean 2:45.897 / 2:45.711 vs native 2:45.707 | The 0.98 gate cut seed 1 in-place watering from 41 to 31 times, but in-place ripeness-wait APIs rose by 1,921t, offsetting most action savings | `.codex/tmp/hay-single-v3/{gate85,gate98}.json` |
| 2×2 opening 4-tank watering with gate | Fixed-seed mean 2:45.692 | Saved 0.015 s on average, smaller than the adopted layout change | `.codex/tmp/hay-single-v3/warm.json` |
| Raise 2×2 in-place wait price to 500 / 600 / 800 | All three fixed-seed means were 2:46.330, eliminating in-place ripeness wait | Extra round-trips slowed full runs by 0.624 s | `.codex/tmp/hay-single-v3/nostall500.json` |
| 2×2 absolute directions, hot single-layer table, inline `None` reroll | Fixed-seed means 2:46.011 / 2:46.524 / 2:46.677 | Native reference swaps themselves cost 0t. Absolute tables and extra dispatch added startup or production overhead | `.codex/tmp/hay-single-v3/{absolute,absolute_direct,none_loop}.json` |
| Extend 2×2 age memory | `age_warm` fixed-seed mean 2:45.234; independent 226 runs saved 0.191 s on average with paired 95% CI crossing zero | Small-sample gain shrank on an independent batch; adopted T-shape combination instead | `.codex/tmp/hay-single-v3/age_warm_native_h-holdout.json` |
| 3×3 4-tile with per-read-state expanded branches | Full expansion native AST 103,393. After compressing and inlining top 180 hot read states, fixed-seed mean 2:48.297 | Seed 1 interpreter cost 30,707t due to heavy reroll check and dispatch overhead | `.codex/tmp/hay-single-dyn/a_hot180.json` |
| 3×3 4-tile, two-level table with per-read-state temp tuples | Fixed-seed mean 2:47.516, seed 1 interpreter 25,448t | Sharing actions and pre-binding successors eliminates both temporary tuples and per-read-state dispatch | `.codex/tmp/hay-single-dyn/a_table.json` |
| Pre-bound table pricing in-place wait at 455t | Fixed-seed mean 2:46.495 | Lowering wait pricing to 390t reduced walking and watered during waits | `.codex/tmp/hay-single-dyn/a_bound.json` |
| 5×5 version with fixed 2×2 active zone | Fixed-seed mean 2:46.048, 0.341 s slower than 3×3 | Planted 16 extra Bushes at startup and read 456 extra companions on seed 1 | `.codex/tmp/hay-single-dyn/size-pair.json` |
| Fixed 3-tank watering every 80 pairs, drop maturity check | Seeds 1–30 all passed, mean 2:49.013. Expanded test 255/256 passed; seed 168 missed two full companions | Reroll duration and decay count fluctuate, so a fixed period can run too dry | `.codex/tmp/hay-single-opt/fast_period80-stress-87.json` |
| Fixed 3-tank watering every 100 pairs | 26/30 passed on seeds 1–30 | Watering interval too long | `.codex/tmp/hay-single-opt/period100_split.json` |
| Unroll `for` main loop 2× / 4× / 8× / 16× | All four versions were 1,081,277t on seed 1 | `for range()` only charges for iterator creation and loop entry; unrolling yields zero gain | `.codex/tmp/hay-single-opt/unroll{2,4,8,16}-hot.json` |
| Reroll via local enum, indexing, unrolled first two draws, or valid set | Local and static enum tied at 15,832 interpreter ticks; indexing 21,120; unrolled first two draws 15,202; set 15,930 | Indexing costs ticks. Set keys charge by full companion-tuple size plus table setup. Filtering type first and checking coordinates on demand is faster | `.codex/tmp/hay-single-opt/water_*-hot.json` |
| Reduce water-level queries via safe deadline | Seeds 1–30 mean 2:49.577, 0.142 s slower than same skeleton checking water on every tile exit | Computing and updating deadlines cost more than the saved water queries | `.codex/tmp/hay-single-opt/fast_deadline.json` |
| In-place single grass, 4×4, and same-drone dynamic support changes | Historical single-grass window had no completed runs; some layouts were clearly slower than dual grass | Ripeness/reroll idle gaps or extra support round-trips could not be amortized | [Legacy Archive](history/) (multiple directions; see version table) |
| Remove opening water, dual-tank, and horizontal grass pair | Prior live-game runs never beat the ~172 s baseline | Disrupted opening ripeness and two-tile visitation cadence | [Legacy Archive](history/) (multiple directions; see version table) |
| GitHub high water level and near-target counting | Seed 1 175.42965069 s vs control 175.15623348 s | Added counting and water policy did not produce a full-run gain | [20261028_rejected_github_hay.py](history/20261028_rejected_github_hay.py) |
| Water 4 tanks below 0.8 on valid first draw and when unripe | Three seeds 174.950964810 / 179.191976850 / 173.542397040 s, mean 175.895112900 s, 0.48% slower | Kept actual maturity checks; same plant/harvest count as current, extra water queries and watering yielded no full-run gain; combination closed | Modified `f589e13` entry with these watering conditions; candidate `hay-single-water` and full report in that round's `.codex/` |
| Replace companion type / other-tile exclusion with 19-entry valid-tuple dict lookup | Three seeds 174.368245410 / 178.528433940 / 172.912599180 s, mean 175.269759510 s, 0.12% slower | Seed 1 nodes dropped 61358 → 45721 and API cost 1067537 → 1067337 ticks, yet full run was still 0.179 s slower; fewer nodes do not equal lower actual cost; representative closed | Based on `f589e13`, built radius-3 Bush request dict excluding the other grass tile and switched four reroll sites to full-tuple membership lookup; `hay-single-membership` report in that round's `.codex/` |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Import TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-24 | Unrecorded | Chore: organize leaderboard strategy scripts and iteration rules | [20260424_v02_8deede45.py](history/20260424_v02_8deede45.py) |
| 2026-05-31 | Version note 2m58.741s | Refactor: consolidate leaderboard script sources of truth | [20260531_v03_2m58.741s_0224fb21.py](history/20260531_v03_2m58.741s_0224fb21.py) |
| 2026-11-03 | Local game-random 2:51.672 (60/60), request 256 live 2:52.449 (42 runs), account best 2:51.998 | Dual-grass alternation, stop on inventory, water 1 tank when low water causes ripeness wait | [Pre-fixed-count Executable](history/20261103_v04_sim_2m51.672s_d8541c9f.py) |
| 2026-12-06 | Local game-random 2:50.581 (200/200), seeds 1–30 avg −1.237 s | Fixed-count harvests, water preservation on exit, filter Bush first and check coordinates on demand | [Executable a8feda3](history/20261206_v05_sim_2m50.581s_a8feda3.py) |
| 2026-12-06 | Local game-random 2:45.599 (200/200), seeds 1–30 avg −3.648 s | 2×2 dynamic role-switching on 3×3, pre-bound actions and successors | [Executable dea9493](history/20261206_v06_sim_2m45.599s_dea9493.py) |
| 2026-12-06 | Local game-random 2:45.476 (200/200), independent seeds 31–256 avg −0.438 s | Cross-edge T-shape, nearest-regrowth decisions, merged mirror read states | [Executable 04149e9](history/20261206_v07_sim_2m45.476s_04149e9.py) |
| 2026-12-06 | Local game-random 2:45.188 (200/200), live 2:45.081 (#3) | 5-step opening, shared decode keys, 224 direct successors | [Executable ba13e08](history/20261207_v08_2m45.081s_ba13e08.py) |
| 2026-12-09 | Full live 44 runs **2:44.237 (#1)**, local game-random 2:44.124 (200/200), fixed 256 seeds avg −0.986 s | 3×3 5-P 5-tile dynamic active zone, projected RVI 857-read-state table, and 4-step opening | [Current Execution Script](../../scripts/lb_hay_single.py) |

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

On 3×3, merge offsets by destination and condition on rejecting self hits. Compare fixed supports, rotating supports and moving to harvest at other stations using position, age, wishes and visible water. Hidden wishes may inform only the relaxation. Charge travel and later water deficits against waiting saved.
