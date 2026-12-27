# Cactus · Multi-Drone (`lb_cactus`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_cactus` · `Core:c40433ef7f29` · **cactus ≥ 33,554,432** · No single-drone restriction · Full unlocks · Starting stock pumpkin=1000000000, power=1000000000

**Only L0.3 is open.** L=1.185 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥1.185 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** A component of n gives at most 32n². Total plants ≥1024 by convexity. With cap 961, concentrating the first batch still needs 354 more plants, at least 291 extra plants plus one harvest versus one full field. Compare saved sorting, travel and maturity time. Test local connectivity before assuming every cell must move.

Evidence · World 237–350,387–457 · Farm 1758–1805. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Compare critical lines.** Split into positive and negative halves, moving one step on the negative side, then fork at 8, 4, 2 and 1. Longest deployment takes five forks plus 16 moves. Take separate row and column maxima. On 1000 independent uniform digit grids, mean maximum inversions sum to 287.100+204.325. Insertion including returns costs 807.371+563.716, or 757.550+521.665 with two swaps per stop. Assuming fixed costs of 1039 for bidirectional bubble and 200 for preplanted insertion gives 1530.425 versus 1479.215 actions. The latter can spend only 10242 additional ticks. Verify lookahead on both axes, endpoints, synchronization and ripeness (World 237–457).

**Internal comparison (6.717 s simulated reference).** Only 204.03 critical actions across phases. Both line budgets exceed seven times this allowance. Partition by value and check seams.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L237,313,326,387,450](../../../local_simulator/headless/Native/World.cs#L237) · [Farm.cs L2084](../../../local_simulator/headless/Native/Farm.cs#L2084) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

Draw 0 through 9 only for an unset cache. Maturation invalidates it. Swaps move cached numbers. Pop counts the current ripe plant before requiring all same-depth neighbors to be sorted for recursion. Score the actual traversal rather than a preview or global inversion count.

Order same-depth seam edges by writer, last swap and maturity. Two batches of 724 provide 1,048,352 squared units, short by 224. Two of 725 pass the quantity test. Check reuse, asynchronous batches and a single full harvest against seam reachability.

Source lines · World 237–260,326–348,387–459 · Farm 1782–1784

**Conditional check.** Two equal batches of 725 cost 426 more plants than one full field. Splitting 1,024 into positive a and b loses exactly 2ab squared units. Include added planting against sorting and growth overlap.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Each seed costs 64 pumpkins. World 237–457 caches digits before maturity. Actual Pop of n plants pays 32n² less 16nw for w infected plants. Ignore previews. Since Σn²≤(Σn)², at least one field worth of plants and one harvest are necessary. Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 1025 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. Half-open 200-operation windows permit one submission per slot. Replacement costs a spawn delay. Clearing destroys siblings and costs another window. Even granting free forks the first five windows hold at most 1+2+4+8+16 submissions, then 32 each. Waive the last window. At 164610 ns per operation, 7200 ticks give L=1.185 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-04, with explicit author permission and following a deep source audit ([u9g/the-farmer-was-replaced](../../github_strategy_research.md#2026-12-04u9gthe-farmer-was-replaced-深度拆解四路源码审计与工作流吸收), commit `18e47e6`, `post20`; still not pushed externally per repository policy), its `cactus_lb_entry.py` was directly adapted as a strong local baseline (static inspection confirmed the same 725 tiles, reduced the largest mixed-node connected component from `71` tiles in the previous version to `4` tiles, and showed that full-action 32-drone amortization in the old version was already `6.932s`, exceeding the new version's full-run `6.717s`):
- **Mixed-width chamfered anti-diagonal bands + zero 5-tile hub layout (`candG_18_26`, 725 tiles harvesting `33,640,000` over two rounds)**: Interleaves 2-wide and 3-wide bands and trims far-diagonal tiles next to junctions to eliminate large-hub variance; performs monotonic commutative CAS between pure-low and pure-high tiles, never cascading and requiring no wave lock.
- **Decoupled planting & sorting + polar Steiner-Kraft spawn tree**: In Round-A, 32 drones fan out radially via a nested-function spawn tree (eliminating top-level `def` ticks before the first spawn), while an offline C VRP / KDE-CDF optimizer directly minimizes the 32-drone order-statistic expectation $E[\max_d T_d]$; in Round-B, blocks are reassigned by toroidal distance via the Hungarian algorithm, hiding commutes inside Round-A slack.
- **Round-B 3-wide column "two-tile push-plant" + value routing (`pkB`/`pkC`)**: On the center tile, `plant → swap → plant` takes only 6 actions instead of 7 while opportunistically pushing extremes toward the target side based on `measure()`.
- **Offline AST abstract interpretation (`static_touch`) + static non-`None` proof + dynamic tail-repair work-stealing (`own`/`hlp`)**: Statically proves which tiles have no early swaps to unlock safe multi-tile watering and cross-round pre-watering (`TOP4_PREWAT`), eliminates `while measure(d) == None:` polling at `126/133` star points, dynamically spawns idle drones to finish tails in parallel past a deadline, replaces `pass` with `q = 0` (0 ticks), and deducts the 200t offset of the final `plant()` via `tl + 0.9676s` (`GSUB`). Native AST is approximately `82,296 / 100,000`.

**Local C# Native Full Acceptance (2026-12-04, vanilla Cactus leaderboard scenario + default `game_leaderboard_random`)**:
- **1,080/1,080 rounds passed** (5 serial batches merged, 1,080 distinct random seeds), totaling **`7,254.686` game seconds**, mean **`0:06.717` (`6.7173s`)**, SD `0.0568s`, SE `0.0017s`, 95% CI **`[6.7139, 6.7207]`** (`±0.0034s`), range **`6.573s ~ 6.950s`**, zero failures, zero dropped outputs (only 6/1080 rounds emitted 1 harmless short-path notice from `tw = use_item(Items.Water, 4)`), total wall-clock `1,020.69s`.
- Faster than the previous version `0:10.938` by **`-4.221 s` (`-38.6%`)**; the mean, upper 95% CI bound, and even **the slowest single round across all 1,080 runs (`6.950s`) beat public `#1` (`0:06.981`)** (mean ahead by `-0.264s` / `-3.8%`)! Separately tested fixed seeds 1–100 averaged **`0:06.728`** (100/100 passed, `114.81s` wall-clock). Raw receipts: `.codex/tmp/u9g-cactus/accept_7200s.json` (merged from `rand_part1..5.json`), `screen100.json`.
- **Live-Game Official Full Statistics (2026-12-09, `request_id=597`, `--max-leaderboard-runs 0`)**: **1,072/1,072 rounds passed**, totaling **`7,200.271` game seconds**, mean **`0:06.717` (`6.716671s`)**, SD `0.0545s`, range **`6.575s ~ 6.960s`**, wall-clock **`4,002.22s` (66m42s)**, zero failures, zero errors in both `LogOutput.log` and `Player.log` (only 4 harmless low-water watering-attempt notices in `output.txt`). Submitted and updated the Steam public leaderboard to **World `#1 / 2,617` (`0:06.717`)** (ahead of `#2 0:06.718` by `-0.001s` and `#3 0:06.981` by `-0.264s`, improving on the previous account record `0:11.632` by **`-4.915s`**). [Current Script](../../scripts/lb_cactus.py) · [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

*(Summary of previous historical version `0:10.938` (`8cf5e8f`):)* 32 drones planted 725 tiles across 20 two-wide diagonal bands and one central four-wide band, bridging diagonal bands only at boundaries; the host confirmed planting completion via pumpkin inventory and long-job completion via water inventory. On 2026-12-02, `game_leaderboard_random` passed 659/659 rounds totaling 7,208.411 game seconds, mean 0:10.938, adaptive 95% CI 10.874–11.003 s, zero warnings, zero dropped outputs. Report: `.codex/tmp/cactus-2wave/accept-cactus.json`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason & Applicability | Reference Code |
| --- | --- | --- | --- |
| Upper/lower half-field row/column pipelining | Full 40.351508 s vs. baseline 34.765467 s | Local column sorting, final merge, extra swaps, and spawning offset stage overlap | [20261029_rejected_band_pipeline_pipeline.py](history/20261029_rejected_band_pipeline_pipeline.py) |
| In-tile Young insertion on 4×8 blocks + global cleanup | Full 40.799905 s | Intra-block order is insufficient for global partial order; extra cleanup pass increases total work | [20261029_rejected_tile_insertion_tiles.py](history/20261029_rejected_tile_insertion_tiles.py) |
| Alternating horizontal/vertical local violation scans | Full 70.624933 s; 1251 fewer swaps but 26710 more moves | 15 scan passes and 961 spawns/waits are far too heavy | [20261029_rejected_local_relaxation.py](history/20261029_rejected_local_relaxation.py) |
| Active-edge FIFO | Full 65.976511 s | Avoids empty full-field scans but still pays heavy navigation, queue, and neighbor-edge maintenance | [20261030_rejected_active_edges.py](history/20261030_rejected_active_edges.py) |
| Global 2D insertion with dependency-layer dispatch | Planning 52.909605 s; 121.899960 s after 25 layers without harvesting | 9062 swaps and 94 layers of online planning/synchronization blow the budget | [20261030_rejected_global_insertion.py](history/20261030_rejected_global_insertion.py) |
| Dedicated merge of two half-columns | Full 43.593666 s | Round-trips and swaps for center-seam insertion do not pay back | [20261030_rejected_seam_merge.py](history/20261030_rejected_seam_merge.py) |
| enihsyou multi-drone insertion & KyleGough odd-even network | Former full 39.799900 s; latter conditional mandatory action budget at least 36.872640 s | Former has high movement; latter's synchronized comparator network plus field setup leaves no viable budget; versions and licenses in GitHub research | [20261028_rejected_github_algorithms_enihsyou.py](history/20261028_rejected_github_algorithms_enihsyou.py) |
| Connecting staircase tiles directly into one chain (single-tile bridge, boundary bridge, windowed replanning) | Single-tile bridge splits a staircase in two, increasing component count; boundary bridge is blocked by second-layer tiles forming chords; windowed replanning exhausts steps after 683→352 tiles | 45° staircase tiles partition by `(x+2y)%3∈{0,1}` into 21 disconnected staircases; bridging across staircases requires monotonic subsegments, so simple bridging fails | Generator and replanner in `.codex/tests/cactus-sparse/` (not committed) |
| Row/column serpentine single chain | 527 tiles connected, but each row requires full monotonic sorting | Intra-row sorting degrades to O(n²) swaps; ~3.9 rounds × full-row sorting is slower than staircase chain | Same as above `gen_path.py` |
| Greedy induced path / Warnsdorff ordering | 529 tiles and 346 tiles respectively | Enforces connectivity and degree ≤2 without controlling monotonic run length, increasing sorting cost | Same as above `gen_path2.py`, `gen_path3.py` |
| Replanting immature tiles to reroll sizes; wrap-around swaps | Mechanism invalid | Size cache only refreshes after maturity; `swap` does not wrap around, unaffected by `move` wrap-around | Mechanism check, no candidate code |
| Plant entire segment first then backtrack to sort (overlap maturity wait) | Prototype rounds 4.84 s, 4.46 s vs. same-drone interleaved 4.33 s, 3.36 s | Sorting traverses the whole block a second time (~0.66 s/drone), and broadcasting "all sorted" requires marker plants or counters whose round-trip and barrier wait eat back the entire 1 s maturity saving; maturity time is only saved, not gained | Prototypes in `.codex/tests/cactus-sparse/emit5.py`, `emit6.py` (not committed) |
| Backfilling empty tiles in the same block on 644-tile chain to reach 2 rounds | Adding 60/85/107 tiles raises swap density to 0.554/0.863/1.317 swaps/tile (vs. 0.377 on original chain) | Added tiles are mostly concave spots with all 4 neighbors occupied, requiring multi-hop bubbling on insertion; reaching 725 tiles needs 85 added tiles at ~2× per-tile cost, outweighing the saved round | Model in `.codex/tests/cactus-sparse/twigs.py` (not committed) |
| Watering to shorten maturity wait | Full watering (`use_item(Items.Water,4)`) cuts growth time 1.0→0.2 s with no yield loss, but max-level watering supplies only ~25.6 water/s; ~250 gating tiles/round need 1000 water (~40 s to accumulate) | `Growable.GrowTimeFactor=1/(1+4*waterVolume)` holds, but water supply rate does not; watering only 32 final plants still leaves half the tiles at 1 s, unchanged wait | Mechanism check (`Farm.cs` ReceiveWater, `World.cs` GrowTimeFactor), no candidate code |
| Two-round dense lattice (730/783 tiles) | Connected 730 tiles have 0.387 single-pass swaps/tile, but layered bubbling needs 2.42 swaps/tile (~5~6.4 actions/tile), slower than single chain's 3.16 | Connecting the 21 staircase bands requires filler tiles that stretch longest DAG path to 61 layers, forcing bubbling to backtrack down corridors; saved round cannot cover sorting | Models in `.codex/tests/cactus-sparse/lat2.py`, `lat_build.py` (not committed) |
| Spawning more drones | `max_drones()` measured at 32; `Helper.NumDrones=1<<megafarm` is already maxed on this leaderboard | Hard cap is 32 drones; cannot amortize further via parallelism | Mechanism check, no candidate code |
| Full 1024-tile field harvested in 1 round | Full-field diagonal-order model needs 9.14 swaps/tile and 8.25 cascade follow-ups | With i.i.d. uniform digits 0–9, fixed initial plants, and adjacent swaps only, expected swaps are at least 4,174.226. Both successful `swap` and `move` cost 200t; even perfectly amortized across 32 drones, pure swaps take ~4.29 s | Threshold potential & Young lower-set DP in `.codex/tests/cactus-2wave/digit_bound.py` |
| Appending "leaves" to 644-tile chain to reach 725 tiles for 2 rounds | 644-tile chain has degree distribution 624 deg-2 and 20 deg-3, edge density exactly 1.00/tile, 0.35 swaps/tile; only 58 empty tiles have 1 chain neighbor, reaching at most 702 tiles (0.51 swaps/tile), where 2×702²=985,608 < 1,048,576 (6% short) | Only leaves can be added: tiles adjacent to ≥2 chain tiles link distant segments, spiking DAG depth and swap density 0.35→0.51 (700 tiles)→1.09 (725 tiles)→2.12 (760 tiles) | Leaf-append script & `.codex/tests/cactus-sparse/chain644.json`; rejected |
| Trimming maturity wait from 1 s to 0.98 s | Full 30 game seconds yielded only 13,148,192 (target 33,554,432); not a single round popped cleanly as one block | Maturity lands between 0.98 and 1.0 s; any immature tile breaks `Pop` into only the mature segment, degrading chain yield from `32*L²` to a sum of two smaller squares | `.codex/tests/cactus-sparse/lb_mult_v2.py` (not committed); rejected |
| Turn 1 research: 725-tile grouped repair | C# seeds 1–6 all passed, mean 12.355 s, paired +0.683 s slower | Backtracking after planting full segments to repair mixed groups and seams, plus walking to grass tiles to sync | `.codex/tmp/cactus-2wave/candidate_v1.py` |
| Turn 2 research: 725-tile internal bridging | C# seeds 1–6 all passed, mean 11.939 s, paired +0.268 s slower | Fixed two-round planting routes and initial commutes already total 2,443 steps; internal bridge tiles add local sorting and backtracking | `.codex/tmp/cactus-2wave/candidate_v2.py` |
| Turn 3 research: even-width bands, dry field | C# seeds 1–12 all passed, mean 13.065 s, paired +1.405 s slower | Uses 12 late-planted tiles to signal sorting completion to the host, making finish time gated by their maturity | `.codex/tmp/cactus-2wave/candidate.py` |
| Turn 3 research: even-width bands with watered tail tiles | C# seeds 1–12 all passed, mean 12.509 s, paired +0.849 s slower | Watering shortens maturity of late-planted tiles, but still waits on slow drones planting late | `.codex/tmp/cactus-2wave/candidate_v3_tail.py` |

In the same C# fixed-seed batch, the water-signal variant averaged **10.856 s** vs. the old version's **11.659 s**, a paired delta of **−0.804 s**. All five candidates and the old version had zero warnings, zero dropped outputs, and zero leftover plants. Six paired batches ran serially with total reported wall-clock time of 58.99 s. Raw paired reports are archived at `.codex/tmp/cactus-2wave/native-*-pairs.json`.

The full-field swap lower bound weights each tile by `x+y`. For any digit threshold, take all tiles with value at most that threshold; once sorted, those tiles must form a southwest lower set. Dynamic programming enumerates the maximum weight of a lower set of each size, so any excess of initial weight over that maximum lower-bounds the required number of adjacent swaps. Under the binomial distribution, threshold 4 gives an expected excess of 4,174.226 swaps, exceeding the ~2,430 swaps allowed by a 2.5 s pure-swap budget. This bound applies to a single full-field round with fixed sizes; replanting or partial-field layouts must be priced separately.

The earlier `(x+y)%3∈{0,1}` layout had 683 tiles where compare-swaps between pure sources and pure sinks ran independently at ~0.264 swaps/tile in the offline model. Adding 9 bridge tiles (692 tiles) still sorted in one pass at ~0.392 swaps/tile. Expanding to 725 tiles via internal bridges introduced intermediate tiles with both predecessors and successors, causing naive traversal to fail to sort on all 4 tested seeds. Subsequent two-round designs switched to boundary bridging, concentrating sorting inside the four-wide band.

The sparse staircase-chain concept originated from a local invite-only private research repository (non-redistributable); this repository adopted only the mechanistic direction, while all paths, segment tables, sorting logic, and scheduling were independently generated and verified.

## Historical Official Versions

Ordered by first commit date; archives contain the corresponding source code. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without category are labeled "Version Note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Imported TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-23 | Unrecorded | Chore: completed leaderboard docs and organized per-board notes | [20260423_v02_54907897.py](history/20260423_v02_54907897.py) |
| 2026-05-31 | Version Note 37.265s | Refactor: consolidated leaderboard script sources of truth | [20260531_v03_37.265s_0224fb21.py](history/20260531_v03_37.265s_0224fb21.py) |
| 2026-11-19 | 0:34.634 (2026-11-03, official full 208 rounds, request249); local sim 0:34.753 | 32-drone tree dispatch for row/column tasks, unidirectional 3-tile window sorting, full 1024-tile harvest | [20261119_v04_34.634s_d30b5f59.py](history/20261119_v04_34.634s_d30b5f59.py) |
| 2026-11-19 | Local sim 0:12.898 (559 rounds; not run live) | Switched to 644-tile sparse staircase single chain, 32-drone segmented insertion sort, 3-round harvest | [20261119_v05_12.898s_a477c05.py](history/20261119_v05_12.898s_a477c05.py) |
| 2026-11-20 | Local sim 0:11.637 (game random 960 rounds) | Per-drone on-demand segment/tile construction; final round reuses segments planting only the first 512 tiles, leaving ~4% yield margin over 3 rounds | [Old 3-round script](history/20261120_v06_11.637s_b73eae3f.py) |
| 2026-12-02 | Local sim 0:10.938 (game random 659 rounds) | 725-tile even-width bands in 2 rounds; water inventory confirms completion of long jobs | [20261204_v07_10.938s_8cf5e8f.py](history/20261204_v07_10.938s_8cf5e8f.py) |
| 2026-12-04 | **Live World `#1` 0:06.717** (2026-12-09, official full 1,072 rounds, request 597); local sim **0:06.717** (game random 1,080 rounds, seeds 1–100 mean 0:06.728) | Adapted `u9g/cactus_lb_entry.py` (`18e47e6`, post20) locally: mixed-width chamfered zero-5-hub bands, decoupled radial planting + C optimizer minimizing $E[\max_d T_d]$, two-tile push-plant, static abstract-interpretation safe watering, and dynamic work-stealing | Current script |

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Without infection, Σn² must reach 1,048,576. One harvest requires 1,024 plants. Two of 725 also qualify. Compare tilling reuse, sorting dependencies and the last seam across feasible batch counts before claiming proximity to the limit.
