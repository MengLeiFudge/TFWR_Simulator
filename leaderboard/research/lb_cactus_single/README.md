# Cactus · Single-Drone (`lb_cactus_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_cactus_single` · `Core:c40433ef7f29` · **cactus ≥ 131,072** · Single drone · Full unlocks · Starting stock pumpkin=1000000000, power=1000000000

**Only L0.3 is open.** L=4.181 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥4.181 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** A component of n gives at most 32n². Total plants ≥64 by convexity. With cap 56, concentrating the first batch still needs 31 more plants, at least 23 extra plants plus one harvest versus one full field. Compare saved sorting, travel and maturity time. Test local connectivity before assuming every cell must move.

Evidence · World 237–350,387–457 · Farm 1758–1805. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Two swaps from one position.** World 237–457. Sort rows then columns. Order statistics preserve row order. Look one cell ahead during column insertion and swap both ways before moving. For displacement k the extra actions including return drop from k+2max(k−1,0) to k+2max(k−2,0). On 1000 independent uniform digit grids of side 8, planting with row insertion adds 221.632 actions on average. Column work falls from 182.140 to 138.358. Reject if endpoints, transitions and branches cost another 8756 ticks (1.441 s). A westmost 9 followed by seven zeros costs 19 to retain versus 2+0.9×19=19.1 even with an independent redraw.

**Internal comparison (11.095 s simulated reference).** The session allows 337.01 actions. Tilling and planting 128 plus row insertion 221.63 already exceed it. Seek swaps that repair both axes.

**Exact expectation for fixed-axis sorting.** Assume one full 8×8 field, one till and plant per cell, independent uniform digits, no redraws and adjacent swaps along rows before columns. Even with all sorting travel absorbed, tilling, planting, 63 moves and a final harvest cost 192 actions. The first axis averages 8×28×0.45=100.8 swaps. Write Fₖ(d)=P[Bin(8,(d+1)/10)≥k] and Fₖ(−1)=0. Two independent rows tie at rank k with probability Σ₍d=0…9₎(Fₖ(d)−Fₖ(d−1))². By symmetry the second axis averages 14 times the sum of non-tie probabilities, or 84.457686 inversions. The total is at least 377.257686 actions in expectation, 12.420 s at full speed. This misses the reference. Interleaving axes, selective redraws and alternative soil preparation remain separate cases.

**Batch cap.** If every harvest covers at most 24 plants, 175 plants yield at most 7×24²+7²=4081 square units. At least 176 plants are required. Between credited plantings one drone must move while preserving the plant, swap, harvest or wait for equivalent time. A final harvest remains. This costs 352 standard actions or 11.588 s. Discounted dinosaur moves overwrite the departing cell (World 3978–4024). This bound excludes harvests connecting more than 24 plants across zones.

**Redrawing by halves.** Restrict each 8×4 half to five digits by independent rejection, followed by swaps inside that half. Expect 64 rejections costing at least two actions each. Grant free maturation since early removal retains the cache (World 450–457). Let B mark the top two allowed digits, k=ΣB and S=Σ(x/2+y−3.25)B in local zero-based coordinates. Initially E[S]=0. In a monotone half let R and C count unordered unequal indicator pairs within rows and columns. Then S=R/4+C/2. Routing ordered unequal pairs via a rectangle corner uses at least one unequal leg, giving k(32−k)≤4R+8C and S≥k(32−k)/16. Each swap adds at most one. Each half therefore needs at least 32×31×0.4×0.6/16=14.88 swaps in expectation. With the same setup and travel this gives 349.76 actions or 11.515 s. Cross-half swaps and adaptive acceptance require separate analysis.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L237,313,326,387,450](../../../local_simulator/headless/Native/World.cs#L237) · [Farm.cs L2084](../../../local_simulator/headless/Native/Farm.cs#L2084) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig disabled · [Shared rules](../README.md#resource-board-premises)

Draw 0 through 9 only for an unset cache. Maturation invalidates it. Swaps move cached numbers. Pop counts the current ripe plant before requiring all same-depth neighbors to be sorted for recursion. Score the actual traversal rather than a preview or global inversion count.

Place the same numbers on two shapes with different missing corners. List readiness, observed values and exchange edges. Compare 64 against 56+31 carrying forward the actual cache. Replanting without invalidation is not a fresh draw.

Source lines · World 237–260,326–348,387–459 · Farm 1782–1784

**Conditional check.** With batch cap 56, the residual after 56 is 960 squared units. 30² fails and 31² suffices. Two batches capped at 56 need at least 87 plants by convexity. This does not constrain larger first batches.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the header build, stock and limits and [shared scoring](../README.md#resource-board-premises). The global stopping unit is 0.001 s. Each seed costs 64 pumpkins. World 237–457 caches digits before maturity. Actual Pop of n plants pays 32n² less 16nw for w infected plants. Ignore previews. Since Σn²≤(Σn)², at least one field worth of plants and one harvest are necessary. Core 12342 disables mining DLC. Farm 2327–2340 and Execution 2108, 2244 rule out boosted underground soils and jumps. No starting target stock. Spending never increases net output. Asset drops and callbacks, World 842, 1287, 1384–1413, 1456–1525 and Farm 520–614, 1328–1343 exclude passive target income. Only visible histories, successful returns and observed stock may guide actions. Account for draws on restart and timer ordering. Canceled workers retain only posted income. Exit all workers with enough inventory. Shortfall, cancellation, code overflow or nontermination cannot score. Retain dependent seeds through the last round at 7200 s.

**L0.2.** At least 65 successful standard actions. Execution 1410–1506, 1525–1572, 1917–1945 and 2288 charge 200 operations each. One worker, waive the final cooldown. Between credited plantings, departure while preserving the crop needs a standard move or swap. Discounted dinosaur moves overwrite the departing cell (World 3978–4024). Staying requires fertilizer or natural maturation beyond two action times. Charge one extra action per disjoint gap. At 164610 ns per operation, 25400 ticks give L=4.181 s after conservative millisecond truncation. The margin exceeds 150 ns for session conversion. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

2026-12-27 **v12 (binary `pos_dispatch`, multiply-free edge scoring, deterministic maturity margin tightening)** — passes native `--syntax-only` (Python AST `71,546` < prior `74,671`) and `micro_audit.py` OK, keeping the `47+45` `FWFF/WFF` recipe (`131,792` Cactus/round, `+720` safety margin):
- **Rust 500-seed fixed paired (`seeds 1..500`, 0 failures, 0 warnings, 0 yield drops)**: `11.1404 s → 11.0946 s` (**`−0.0458 s`**, 95% t-CI `[−0.0468, −0.0448] s`, **`500/500` wins**, worst seed `−0.0176 s`).
- **Rust 3 disjoint paired blocks**: `1..20` `−0.0455 s` (`20/20`), `101..120` `−0.0462 s` (`20/20`), `201..260` `−0.0459 s` (`60/60`, CI `[−0.0487, −0.0430] s`).
- **Rust random adaptive (`10` runs)**: **`0:10.971` (`10.9713 s`) ± `0.236 s`** (`10/10` passed).
- **Native C# 4-seed paired (`seeds 1..4`)**: `11.0746 s → 11.0298 s` (**`−0.0448 s`**, 95% t-CI `[−0.0677, −0.0219] s`, **`4/4` wins**, `0` warnings).

Key changes over v11: (1) replaced linear `if/elif pos ==` in `fix` with binary search `if pos < mid:`, eliminated first-pass entry dispatch and dead branch at L6678; (2) simplified `6*(v_a - v_b) - 5*d` to multiply-free compile-time constant offsets `v_a - v_b - (5/6)*d` with nested `if + continue` lazy checks for `rivals <= 2` and unrolled 2-neighbor `while again`; (3) verified Cactus deterministic `meanGrowTime = 1.0, growTimeDeviationPercent = 0.0` in `assets.json` and tightened conservative margins `1.002 / 0.210334 → 1.0005 / 0.2088`. [Current Script](../../scripts/lb_cactus_single.py) · [Progress Summary](../../leaderboard_progress.md)

Prior version **v11** (2026-12-09 live `0:11.194`, 644/644 rounds):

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
| Asymmetric `56+31` zero-infection connected split | 30-seed batch-1 `237.77` moves+swaps (`+143.33` actions ≈ `+4.72 s` vs baseline `94.43`) | Graph bound `|E| >= 4n1 - 144` forces `>=80` edges / `>=25` cycles and collapses 4 isolated quadrants into a 55-tile giant component | 2026-12-27 L2 audit |
| Jointly ordering final two disjoint inverted edges in tail fix | Exact DP ceiling `0.000` actions (batch 0 tail) / `0.080` actions (batch 1 tail); actual ordering regressed `+0.04–+0.57` actions | Breaks max `(v_a - v_b)` anti-cascade priority; full 10-component oracle monotonic DP ceiling is only `−0.045 s` | 2026-12-27 L2 audit |
| `FWFF/WFFF` 6-fertilizer variant (`131,072` zero margin) | Rust 500-seed `−0.0445 s` (`492/500`) vs `WFF` `−0.0458 s` (`500/500`) | Extra `+1` fertilizer (`0.0329 s`) slightly exceeds mean wait saved (`0.0316 s`) and removes `+720` yield safety margin | 2026-12-27 L3 comparison |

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
| 2026-12-09 | Live `0:11.194` (644 rounds, request 600); Sim `0:11.174` (645 rounds game random) | 47+45 partially deferred repair, 5-fertilizer 2-water, and landing-tile-selected batch-2 entry | [v11 Archive](history/20261225_v11_11.194s_811a213.py) |
| 2026-12-27 | Rust 500-seed **`11.095 s`** (`500/500`, `−0.0458 s`); Rust random `10.971 s` (`10/10`); C# 4-seed `11.030 s` (`4/4`, `−0.0448 s`) | Binary `pos_dispatch`, multiply-free constant-offset edge scoring, lazy nested rival checks, deterministic maturity margin tightening (`131,792` yield kept) | [Current Implementation](../../scripts/lb_cactus_single.py) |

The v10 46+45 dry-planting version borrowed pure edges and the tail-repair clock from `u9g/the-farmer-was-replaced@18e47e6`, harvesting 132,512 cacti total. On fixed seeds 1–50 it dropped from 15.462 s (old 47+44) to 12.562 s, while the wet-tail variant on the same layout ran 12.674 s. Formal random sampling totaled 7,479.217 game seconds, 95% CI [12.426, 12.505] s, wall-clock 54.20 s. [v10 Local Acceptance](../../../.codex/tmp/u9g-cactus-single/accept_7200s.json)

Three additional full-round seeds of the 47/44 version ran 16.52404563, 15.78297141, and 15.50033604 s (mean 15.93578436 s). On 2026-11-13, using source SHA256 `e8027520c65b561ec4e16d4cf015c63871ba5673c9114f8f9230f98f8f18125c` as baseline, two fixed code-unrolling variants were reconciled on seeds 0, 1, and 123:

| Local Version | seed 0 game s | seed 1 game s | seed 123 game s | Mean game s | Ticks saved/round |
| --- | ---: | ---: | ---: | ---: | ---: |
| Frozen baseline | 15.90132600 | 16.52404563 | 15.78675744 | 16.07070969 | 0 |
| Unroll 2 batches, eliminate round branches | 15.87103776 | 16.49375739 | 15.75646920 | 16.04042145 | 184 |
| Also unroll fixed coordinates, drop unused layout tables | 15.84009108 | 16.46281071 | 15.72552252 | 16.00947477 | 372 |

The unrolled variants matched the baseline in sequence, arguments, and return values for all physical actions and non-time observations. On baseline seed 1, maturity polling accounted for 11,890 / 17,724 ticks of interpreter cost. Prototypes, traces, and itemized cost audits are in `.codex/tests/tick-optimizer-cactus-20261113/`.

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Jointly reduce cross-component movement and seam swaps. On the Wave 41 native holdout set, 47+45 averaged 182.800 moves+swaps. Given that set's water/fertilizer, interpreter, and wait costs, matching 10.545 s requires cutting this to roughly 164.147. [Action Budget](../../../.codex/tmp/cactus-single-w41/report.md)
- A single 64-cactus harvest reaches 131,072 cacti, though existing single-pass online trials remain far from the action lower bound. If screening this direction further, model sizes as revealed at planting time and price movement, swaps, and maturity wait together. [Full-Field Online Comparison](../../../.codex/tmp/cactus-single-w40/report.md)

Record mechanisms, budgets, confidence levels, and stopping criteria for new directions per the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination); write new results back to this page and the research state JSON.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Healthy batches of 56 and 31 give 131,104, only 32 spare. One infection costs at least 496. Check output first, then bound sorting, travel and maturation for single, asymmetric and multiple batches. An edge count cannot determine a component shape.
