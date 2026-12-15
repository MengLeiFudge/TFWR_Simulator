# Cactus · Single-Drone (`lb_cactus_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

2026-12-09 **Live-Game Official Full Statistics (`request_id=600`, `--max-leaderboard-runs 0`)**: **644/644 rounds passed**, totaling **`7,208.767` game seconds**, mean **`0:11.194` (`11.193738s`)**, SD `0.3114s`, range `10.180–12.267s`, wall-clock **`246.63s` (4m07s)**, zero failures, zero errors and zero warnings across `LogOutput.log`, `Player.log`, and `output.txt`. Updated the Steam public leaderboard to **World `#5 / 633` (`0:11.194`)** (faster than the previous live record `0:15.518 #20` by **`-4.324s`**, and only `+0.020s` from the local random simulation mean `0:11.174`, well within its 95% confidence interval). [Current Script](../../scripts/lb_cactus_single.py) · [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

Tills directly on the vanilla 8×8 leaderboard starting grid. Batch 1 plants 47 cacti; batch 2 plants 45 cacti reusing batch 1's tilled soil. Unrolled comparisons and movements resolve pure edges and part of the seams along the planting route, deferring the remaining repairs until after planting so tail plants grow while repairs run. Batch 1's harvest landing tile selects the entry order for batch 2's first seven tiles, after which both routes merge. At the tail, batch 1 applies fertilizer, water, fertilizer, fertilizer; batch 2 applies water, fertilizer, fertilizer (4 water units per watering, 1 fertilizer per application). When a wet plant is first swapped out of a wet tile, its conservative maturity time is recomputed. With five infected plants, total harvested yield is `32×(47²+45²)−16×(47×3+45×2) = 131792`. [Frozen Plan & Per-Round Accounting](../../../.codex/tmp/cactus-single-w41/report.md)

In native fixed-seed 1–200 pairing, the old `37f0417` version averaged **12.538 s** vs. **11.114 s** for the new version. The new version won 200/200 pairs, saving **1.424 s** on average with paired 95% CI **[1.345, 1.504] s**. The two groups harvested **132,512** and **131,792** cacti per round respectively, both with zero failures, zero warnings, and zero dropped outputs; reported wall-clock times were **3.92** and **5.02** s. After formatting to the official entry convention, only a 2-tick entry check was added compared with the frozen artifact, with identical per-round physical action counts and charges across all 200 seeds. [Fixed-Seed Comparison](../../../.codex/tmp/cactus-single-w42/pairs.json) · [Frozen Artifact Comparison](../../../.codex/tmp/cactus-single-w42/frozen-comparison.json)

Formal acceptance used `game_leaderboard_random` automatic sampling: **645/645** rounds each harvested **131,792 Cactus**, totaling **7,207.178 game seconds**, with zero failures, zero warnings, and zero dropped outputs. Mean **11.174 s**, SD **0.310 s**, 95% adaptive CI **[11.114, 11.234] s**, range **10.396–12.130 s**. Reported wall-clock time across 20 workers was **13.48 s**. The final script passed native syntax validation with **50,953 / 100,000** AST nodes. [Formal Random Report](../../../.codex/tmp/cactus-single-w42/accept_7200s.json) · [Per-Round Yields](../../../.codex/tmp/cactus-single-w42/accept_7200s-rounds.jsonl) · [Native AST](../../../.codex/tmp/cactus-single-w42/final-ast.json)

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason & Applicability | Reference Code |
| --- | --- | --- | --- |
| Full watering on tail plants of each batch in old 46/45 layout | C# fixed seeds 1–50 mean 12.674 s vs. dry planting 12.562 s | Tail repair already covered the maturity wait at the time; watering cost and wet-tail deferral added extra moves | [Old Random Report](../../../.codex/tmp/u9g-cactus-single/accept_7200s.json) |
| 46+45 min-edge tree, global nearest-repair (Wave 38) | Offline 200-seed accounting 15.437 s and 13.340 s respectively | Tree seams lengthen mixed components; interpreter cost of global lookup outweighs saved moves | [Wave 38](../../../.codex/tmp/cactus-single-w38/report.md) |
| 47+44 dry tail, online leaf selection (Wave 39–40) | Dry tail offline holdout 11.386 s. Four online leaf-selection sets ran 0.046–2.404 s slower than their training-selected fixed plans | Dry-tail budget is action-limited; keeping optional leaves alters seams, routing, and branching overhead | [Dry Tail & Layouts](../../../.codex/tmp/cactus-single-w39/report.md) · [Leaf-Selection Pairing](../../../.codex/tmp/cactus-single-w40/report.md#A3--免费多余土格与在线选叶) |
| 45+46 two-fertilizer plan, 64-tile single pass (Wave 40) | Two-fertilizer native holdout 11.301 s, yield exactly 131,072. Full-field online-optimal trial still needed 288.045 moves+swaps | Two-fertilizer version was surpassed by 47+45; full-field online physical actions exceed budget | [Wave 40](../../../.codex/tmp/cactus-single-w40/report.md) |
| 47+45 immediate-repair 6-fertilizer, 46+45 large table, fixed batch-2 entry (Wave 41) | 6-fertilizer holdout 11.311 s, yield 131,072. Large-table holdout 11.115 s, train & sealed 11.157/11.172 s, AST 83,295. 47+45 fixed-entry holdout 11.162 s | Selected the 4-set natively verified 47+45 5-fertilizer 2-water variant, retaining a 720-cactus yield margin; dynamic entry saves ~0.003 s with the same recipe | [Wave 41 Native Full-Run Comparison](../../../.codex/tmp/cactus-single-w41/report.md) |
| Full-field Morton insertion | 3 seeds 19.106118 s | Eliminating target selection scans helps, but full partial-order maintenance and swaps remain high; replaced by sparse two-round design | [20261108_rejected_cactus_morton_v1.py](history/20261108_rejected_cactus_morton_v1.py) |
| Small-value buckets feeding southwest frontier | Full 27.120 s, 161 swaps | Failed to realize the 60–90 swap budget; transport and table maintenance too costly | [20261108_rejected_cactus_bucket_frontier_v1.py](history/20261108_rejected_cactus_bucket_frontier_v1.py) |
| Young-swap dependency DAG reordering | Endpoint-ready variant 20.649 s, 189 moves, 166 swaps | ~4.583 s interpreter cost; fewer cruises did not offset planning overhead | [20261108_rejected_cactus_young_dag_v1.py](history/20261108_rejected_cactus_young_dag_v1.py) |
| Incremental inverted-edge resolution | Full 24.766 s, 183 swaps, 190 moves | ~8.162 s state maintenance did not cut enough actual swaps | [20261108_rejected_cactus_local_edges_v1.py](history/20261108_rejected_cactus_local_edges_v1.py) |
| Row-wise Young insertion checking maturity only at harvest start tile | Some seeds chained only 60 cacti; adding maturity guard gave 21.900098 s over 3 seeds | Local maturity does not guarantee full-component maturity; fixed version still did not beat parent | [20261028_rejected_mature_insertion.py](history/20261028_rejected_mature_insertion.py) |
| Expanding world for sparse field, infection doubling, wrap-around swaps, immature replanting | Mechanism invalid | Single-drone board bans Expand upgrades; infection halves Cactus into Weird Substance; `swap` does not wrap and size cache does not refresh | Mechanism check, no candidate code |
| Unrolling into scalar code (per-tile global scalars, no dicts) | Same layout 16.54→16.31 s (seed 1) | `insert_value` measured 206 ops/tile; unrolling saved only 0.23 s since primary cost is physical actions | `.codex/tests/cactus-sparse/gen_single.py`; offline 200-seed verified zero residual inversions |
| Single primary swap only, deferring cascades to maturity wait | Round 1 planting 8.37→6.22 s; offline 200-seed left 268 violations | Cascades raised predecessor values of already-planted east/north neighbors, repeatedly breaking sorted edges | `.codex/tests/cactus-sparse/gen_single2.py` |
| Parity-layered planting (all even tiles first, then odd tiles) | Sim 12.01 s, yield only 512 (expected 132640) | All four neighbors are already planted; single local comparison cannot restore all edge constraints | Not archived |
| Optimizing planting order via cost model | Model predicted 0.7 s saving; C# 4-seed mean 16.09 s vs. original 15.93 s | Fixed weights diverged from vanilla tick charging | `.codex/tests/cactus-sparse/opt_order.py` |
| Replanting to reroll sizes | Immature replant keeps size unchanged; mature replant costs ~1.13 s each | Only `Cactus.OnFullyGrown` clears the tile cache; maturity wait per trial vastly exceeds an adjacent swap | `.codex/tests/cactus-sparse/probe_reroll.py` |

## Historical Official Versions

Ordered by first commit date; archives contain the corresponding source code. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without category are labeled "Version Note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Imported TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial update of selected leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-24 | Unrecorded | Improved single-drone cactus board-clearing strategy | [20260424_v03_6e11b25c.py](history/20260424_v03_6e11b25c.py) |
| 2026-05-01 | Unrecorded | Tested leaderboard candidate directions | [20260501_v04_0235ef56.py](history/20260501_v04_0235ef56.py) |
| 2026-05-31 | Version Note 21.199s | Refactor: consolidated leaderboard script sources of truth | [20260531_v05_21.199s_0224fb21.py](history/20260531_v05_21.199s_0224fb21.py) |
| 2026-10-29 | 0:20.308 (2026-10-28, official full 355 rounds, request179). | Anti-diagonal insertion and maturity-gated closing for single-drone cactus | [20261029_v06_20.308s_7b994a31.py](history/20261029_v06_20.308s_7b994a31.py) |
| 2026-10-30 | 0:20.056 (2026-10-30, official full 359 rounds, request216). | Wrap-around target selection completed 20.056 s official run | [20261030_v07_20.056s_6f9000de.py](history/20261030_v07_20.056s_6f9000de.py) |
| 2026-11-09 | Not obtained (Morton-order SW insertion; local full target verified). | Integrated minesweeper difference reasoning and cactus local cruising; documented structural screening | [20261109_v08_4f99c999.py](history/20261109_v08_4f99c999.py) |
| 2026-11-09 | Live 0:15.518 (465 rounds, request454); C# vanilla random 0:15.501 (480 rounds, 7440.4 game seconds). | 47/44 sparse connected two-round layout, SW-predecessor insertion sort, 1 s wait after final plant. | [20261109_v09_15.518s_bb379e4b.py](history/20261109_v09_15.518s_bb379e4b.py) |
| 2026-12-04 | Sim 0:12.465 (600 rounds game random) | 46+45 dry planting, inline compare on pure edges, mixed-component tail repair covering maturity wait | [v10 Archive](history/20261204_v10_12.465s_37f0417.py) |
| 2026-12-09 | **Live `#5` 0:11.194** (644 rounds, request 600); Sim **0:11.174** (645 rounds game random) | 47+45 partially deferred repair, 5-fertilizer 2-water, and landing-tile-selected batch-2 entry | [Current Implementation](../../scripts/lb_cactus_single.py) |

The v10 46+45 dry-planting version borrowed pure edges and the tail-repair clock from `u9g/the-farmer-was-replaced@18e47e6`, harvesting 132,512 cacti total. On fixed seeds 1–50 it dropped from 15.462 s (old 47+44) to 12.562 s, while the wet-tail variant on the same layout ran 12.674 s. Formal random sampling totaled 7,479.217 game seconds, 95% CI [12.426, 12.505] s, wall-clock 54.20 s. [v10 Local Acceptance](../../../.codex/tmp/u9g-cactus-single/accept_7200s.json)

Three additional full-round seeds of the 47/44 version ran 16.52404563, 15.78297141, and 15.50033604 s (mean 15.93578436 s). On 2026-11-13, using source SHA256 `e8027520c65b561ec4e16d4cf015c63871ba5673c9114f8f9230f98f8f18125c` as baseline, two fixed code-unrolling variants were reconciled on seeds 0, 1, and 123:

| Local Version | seed 0 game s | seed 1 game s | seed 123 game s | Mean game s | Ticks saved/round |
| --- | ---: | ---: | ---: | ---: | ---: |
| Frozen baseline | 15.90132600 | 16.52404563 | 15.78675744 | 16.07070969 | 0 |
| Unroll 2 batches, eliminate round branches | 15.87103776 | 16.49375739 | 15.75646920 | 16.04042145 | 184 |
| Also unroll fixed coordinates, drop unused layout tables | 15.84009108 | 16.46281071 | 15.72552252 | 16.00947477 | 372 |

The unrolled variants matched the baseline in sequence, arguments, and return values for all physical actions and non-time observations. On baseline seed 1, maturity polling accounted for 11,890 / 17,724 ticks of interpreter cost. Prototypes, traces, and itemized cost audits are in `.codex/tests/tick-optimizer-cactus-20261113/`.

## Next Optimization Directions

- Jointly reduce cross-component movement and seam swaps. On the Wave 41 native holdout set, 47+45 averaged 182.800 moves+swaps. Given that set's water/fertilizer, interpreter, and wait costs, matching 10.545 s requires cutting this to roughly 164.147. [Action Budget](../../../.codex/tmp/cactus-single-w41/report.md)
- A single 64-cactus harvest reaches 131,072 cacti, though existing single-pass online trials remain far from the action lower bound. If screening this direction further, model sizes as revealed at planting time and price movement, swaps, and maturity wait together. [Full-Field Online Comparison](../../../.codex/tmp/cactus-single-w40/report.md)

Record mechanisms, budgets, confidence levels, and stopping criteria for new directions per the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination); write new results back to this page and the research state JSON.
