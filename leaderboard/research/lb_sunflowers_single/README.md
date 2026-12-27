# Sunflowers (Single-Drone) (`lb_sunflowers_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_sunflowers_single` · `Core:c40433ef7f29` · **power ≥ 10,000** · Single drone · Full unlocks · Starting stock carrot=1000000000

**Only L0.3 is open.** L=123.391 seconds, global stopping ε=0.001 seconds. The fallback does not establish the fastest route. T remains open.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and power](#sunflower-proof) |
| L0.2 | Proved | [Necessary time](#sunflower-proof) ≥123.391 seconds |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** At least 1250 full credits. Emptying 64 plants pays at most 449 per batch after nine low credits, requiring 23 before debits. Keeping nine anchors leaves at most 440 per cycle. Compare immediate replacement against sorted emptying, including higher petals arriving mid-cycle.

Evidence · World 2424–2512 · Farm 982–984,1311–1325. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Keep nine versus emptying.** Holding the nine smallest preserves population but replanting may raise the maximum. Keeping nine yields at most 10560 over 24 batches of 55. Emptying gives 449 then 442 under repeated ideal sorting, only 173 spare over 23 batches. The 23×128 planting and harvest actions alone represent 98.13 power equivalents before billing phase adjustments.

For 1000 independent uniform petal grids, use descending bins, nearest toroidal cell with row-major ties and return to origin. Emptying costs a mean 222.59 moves and harvests, p95 234. Adding 128 planting and travel actions per batch gives 277.01 seconds at full speed over 24 batches before setup, water, waiting, VM and early cutoff. Compare merging the low-petal return with replanting.

**Internal comparison (235.009 s simulated reference).** At 24 batches the allowance is 297.43 actions against 350.59 for clearing. Merge replant travel while preserving the global maximum.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L2424,2446,2512,1391](../../../local_simulator/headless/Native/World.cs#L2424) · [Farm.cs L982](../../../local_simulator/headless/Native/Farm.cs#L982) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 evidence plan

Up to 8×8, one drone · dig disabled · [Shared rules](../README.md#resource-board-premises)

Petals are drawn from 7 through 15 on restart. Let q mean eligible and b mean penalized before harvest. Boost requires q and not b. The next b equals not q. Include immature plants in the maximum. Separate the first power credit from subsequent debits.

For healthy ripe plants with at least ten present before each harvest, a wrong–right–right sequence from no penalty credits 1+1+8. Retain locations and maturity intervals per petal count. Compare nine survivors plus replenishment with mixed waves.

Source lines · World 2446–2467,2510–2520 · Farm 1026–1034,1311–1325

### Sunflower proof

Astra reviewed Core c40433ef7f29 with ε=0.001 seconds from [session scoring](../README.md#session-scoring-proof). Start with zero power and one billion carrots. Apply the field, drone and clock limits above and optimize expected submitted seconds.

**L0.1 Credits and observations.** Only sunflower directly drops power among asset entities and grounds. No underground generation, digging, pyramids or loam are available here. Normal multiplier one, no companions, one carrot per plant. Core 1921–1949, 2950–3016 and 3050–3058 credit only ripe harvests. Evaluate eligibility and penalty before removal over all flowers including immature ones. Infection never raises yield. At most eight per flower requires 1250 plants. Clearing and replacement give no power. Fertilizer changes maturity and infection. Weird substance can toggle neighboring infections.

Retain species, petals, growth, water, infection, penalty, stock, unbilled work and timers. Decisions depend only on observations and history. Petals are drawn on planting and water changes remaining growth. Apply commits in Core 8722, 9007–9021 and 15580–15599 order. The first positive credit at the previous speed cap clears pending work and increases speed. Debit every 0.2 seconds, clamping insufficient power to zero. A debit before exit can undo a crossing. Include resizing, clearing, replanting, submaximal harvests and early cuts. Reject deficient exits, cancellation, overflow, errors and unbounded waiting.

**L0.2 Single drone.** Retain only the H plants that actually credit power. Each planting and harvest costs 200 ops (Core 15617–15650). Consecutive productive plantings require an additional 200-op time equivalent. Leaving the first flower intact requires ordinary travel, a swap or reset costing at least 200 ops. The dinosaur hat starts at 400 and reduced-cost movement with a tail overwrites the departure cell (World 3894, 3978–4020). Harvesting in place requires fertilization costing 200 ops or over one second of ripening even at full water. No other productive harvest can occupy that same cell during the wait. These H−1 gaps are disjoint. Waiving the last harvest cooldown gives (3H−2)×0.032922 ≥ 123.391656 seconds.

After conversion, slack above the lower millisecond exceeds 100 microseconds, covering truncation below 100 nanoseconds followed by tick rounding. Submitted lower bound 123.391 seconds. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py#L33).

**L0.3 Tail policy, outside tolerance.** Use one drone on 8×8. Clear each batch, till and plant all cells, then wait with ten one-second flips (Execution 2045–2050), exceeding the 8.401-second growth ceiling. Traverse once per petal count from 15 down to seven and collect matches only. The first 55 qualify, at worst the first carries a penalty. Nine fail the population test. Healthy gross yield is at least 54×8+10=442. Each batch uses at most 64 tills, 64 plantings, 64 harvests, 640 moves, 576 measurements, one clear and ten flips. Allow 6,076 ops per flip and 150 extra per cell per pass. Fewer than 360,000 ops cost at most 60 power equivalents per batch in aggregate. Allow 5,000 more ops for setup and exit. After 27 batches at least 10314−1 power remains. Even at unpowered speed the budget stays below 3,210 seconds. A switch requires a clean field and a separate transition budget.

**Second refinement.** The previous policy costs at most 833×200+576+10×6076+640×150=323,936 ops per batch. Allow 330,000 including loop overhead. Power debit is at most 55 per batch in aggregate. After 26 batches at least 26×(442−55)−1=10,061 remains. Even with outstanding fees the initial batch leaves over 380 power, covering the next one. Inductively all 25 later batches stay powered. Price 5,000 setup and exit ops at the slow rate. (335000×329219+25×330000×164610)/10⁹ < 1,469 seconds.

This analytical budget still needs branch-by-branch VM costing before certification.

**Remaining proof.** The 1470 s fallback budget is 1346.609 s above the lower bound. Global precision applies only to stopping. Derive the engineering target from session costs across competing routes. Tighten both endpoints. If a session takes at most H runs, the conditional fallback probability per run is at most p and sessions using fallback score at most B, the omitted contribution to expectation is at most min(1,Hp)×B. Here H can be ⌈7200/L⌉ because L bounds each run. B must include work before switching, transition cost and the final run.

### Existing implementation and observations

On 2026-12-24, upgraded to **v16 (split `while plen >= 4:` hot-path + maturity-aware 3-tile/2-tile tail TSP `tail_ripe`/`tail_fast` + `buckets[level] = set()` tail clear + dead-branch removal in bucket 7)**:
- **Rust 80-seed paired (`dev 1..40 + holdout 1001..1040`) vs v15**: Dev `235.539 s → 234.662 s` (**`−0.877 s`**, 95% CI `[−1.493, −0.262] s`, `30/40` wins), Holdout `235.588 s → 234.727 s` (**`−0.861 s`**, 95% CI `[−1.465, −0.257] s`, `31/40` wins), combined **`−0.869 s`** (95% CI **`[−1.291, −0.448] s`**, **`61/80` wins**, `0` warnings).
- **Rust adaptive random (`30/30` runs, `0` warnings, `0` dropped)**: official generated run **`3:55.180` (`235.180 s`) ± `0.658 s`** (`SD = 1.763 s`); candidate pre-check `30/30` runs **`3:54.839` (`234.839 s`) ± `0.771 s`** (60-run pooled mean `3:55.009`).
- **Native C# parity vs v15**: 12-seed holdout (`1001..1012`) `235.260 s → 234.485 s` (**`−0.775 s`**, `7/12` wins, `0` warnings); 16-seed combined (`1..4 + 1001..1012`) `234.835 s → 234.416 s` (`−0.419 s`, `8/16` wins); Seed 1 VM dropped `58,076 → 56,422 t` (`−1,654 t`), API calls dropped `20,022 → 18,848`.
- Passed `generate.py --check`, native `--syntax-only`, `micro_audit.py` (`0` warnings/errors), and native 100,000 AST limit (est. `~83,660` native AST nodes, `+~1,390` over v15 `82,270`). Archived v15 to `history/20261224_v15_3m55.315s.py`. [Execution Script](../../scripts/lb_sunflowers_single.py) · [Template](lb_sunflowers_single.py) · [Generator](sunflower_single_gen.py) · [Recipe](lb_sunflowers_single.codegen.json) · [Public Snapshot](../../status_snapshot.md)

Prior version (v15, 2026-12-24 Rust adaptive random 31 runs `3:55.315 ± 0.648 s`, Rust 40-seed `−1.066 s` vs v14) introduced `free` + inline radius-≤2 `rp_near` replanting, `(dist, qx, qy)` neighbor ordering, `plen` tracking, `0.80` fert water threshold, and `plen >= 7` early roll break.

Prior version (v14, 2026-12-22 C# random 40 runs `3:56.654`, Rust random 50 runs `3:56.439`) introduced 1D slot offset tables and inline radius-≤3 `go_near`/`go_near_ripe` helpers over v13 (`4:02.289`).

Verified on 2026-12-12 using the native 8×8, single-drone, 10,000 net Power scenario (times in seconds).

| Comparison | Baseline | Current |
| --- | ---: | ---: |
| Fixed seeds 1–24 mean | 263.953233 | 247.061254 |
| Fixed-seed wall time | 1.19 | 1.22 |
| Game-random 30-run mean | — | 247.113362 |
| Game-random SD / SE | — | 1.940030 / 0.354199 |
| Game-random 95% t-interval | — | [246.388943, 247.837781] |
| Game-random wall time | — | 1.27 |

All 24 paired fixed seeds improved, mean difference −16.891979 s, 95% paired t-interval [−18.032763, −15.751195] s. Zero failures, zero warnings, and zero dropped output across both random and paired runs. An additional water-stock check on seeds 1001–1100 passed 100/100 runs with zero warnings in 3.90 s wall time. The official generated script contains 15,645 native AST nodes and passed both native syntax checks and `generate.py --check`. [Paired Report](../../../.codex/tmp/sun-single-v2/l3-pairs.json) · [Game-Random Report](../../../.codex/tmp/sun-single-v2/l3-random.json) · [Water Stress Test](../../../.codex/tmp/sun-single-v2/water-stress.json) · [AST Count](../../../.codex/tmp/sun-single-v2/final-ast.jsonl)

Seed 1 completed in 248.624960 s. Movement dropped from 3,774 to 3,524 steps, plantings dropped from 1,583 to 1,410, and interpreter cost dropped from 133,054 to 107,628 ticks. First Power arrived at 2.908650 s, and the two petal-tiered harvest phases performed 1,185 official harvests yielding 8 Power each. [Cost Report](../../../.codex/tmp/sun-single-v2/final-hot.json) · [Harvest Trace](../../../.codex/tmp/sun-single-v2/final-trace.jsonl)

## Eliminated and Unused Approaches

**2026-12-28** · **Fixed harvest sets.** From 234.993278 s on C# seed 1, reaching 231.839 s by moves alone requires saving 96 steps. Fix each of 14 wave entries and the harvest sets for petals 10→9→8→7. On the 8-wide torus, subset DP carries minimum distance by visited set and endpoint across buckets, ignoring computation and ripeness. Reordering the last 3, 5, 7, 8 or all plants per bucket saves at most 2, 14, 34, 36 or 66 steps with fixed wave endpoints and 2, 14, 37, 39 or 73 with free endpoints. The 13 regular replants of 55 cells took 769 moves. Checkerboard counts B and W imply at least 54+max(0,|B−W|−1) per route, 716 total. Even free endpoints give at most 92 steps across the last-eight and replant segments. This does not bound different retained sets, subsequent entries or other seeds. Offline recomputation in .codex/tests/wave13/sun.cjs took 1.109 s.

**2026-12-28** · C# seed 1 on v16 took 234.993 s in 1.312 wall seconds with 3524 moves and 3 fertilizer left. At one unit per 1.25 s (Farm.cs 1337), it used 187−3=184. Only 185 arrive by 231.839 s. With other spending fixed, one spare unit cannot cover unrestricted rerolls. Under independent uniform petals the expected number of failures before drawing below 10 is two. Saving 3 s solely through full-speed moves requires 92 fewer steps. Count adjacent harvests preserving the global maximum and ten plants, including the penalty on the next harvest (World.cs 2446–2479).

**2026-12-28** · The offline two-column model added 2.33 steps to save 0.52 on replanting. Two screens saved 0.213 and 0.499 s on eight pairs (1.60 and 1.57 s wall). Alternating columns, preferring row zero on ties and reserving two fertilizer doses averaged 233.752 s with six wins and a paired 95% interval of [−1.616,+0.617]. The 230 s target remains open. The third variant was never run. See .codex/tests/wave3/sunPatch/.

| Attempted Approach | Live / Sim Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| High-frequency global-max sweep or max-only / high-petal skip harvest | Historical threshold candidates took ~27–28 min, slower than blind harvesting at 10:23 | Harvest density collapsed; querying and waiting for sparse high petals was too expensive; old penalty-chain explanation retracted | [Legacy Archive](history/) (multiple directions; see version table) |
| Fixed nine 7-petal permanent supports | Official 338.927 s; later natural nine flowers 333.201 s | Rerolling supports and dedicating fixed tiles was expensive; superseded by natural bucketing | [Legacy Archive](history/) (multiple directions; see version table) |
| Shrink field only to 6×6 | Independent screening in archive | Reduces travel while reducing active production tiles; must be weighed together with maturity and sow/harvest density | [20261024_rejected_size6.py](history/20261024_rejected_size6.py) |
| Plain Manhattan flower selection | Seed 1 305.075783 s; wrap-around selection 300.820286 s, table lookup faster | Selection distance did not match true torus wrap-around travel; superseded by wrap-around lookup table | [20261028_rejected_wrap_choice.py](history/20261028_rejected_wrap_choice.py) |
| Direct rolling replant first representative | Seed 1 294.617935504 s vs matched batch 294.007406975 s, regressed | Replanting alone does not break even; gains came only after adding late-sprout filtering, startup power, per-petal watering, and integer geometry | `sunflower-rolling`, reverting wave-1 late 15-petal reroll, startup harvest, second-highest-petal 0.85 water level, and dynamic 2D distance from v10 |
| Stop watering low petals and skip maturity checks | 7 zero-yield harvests among official seed 1 harvests | Late waves and late replants can still hit unripe flowers; official harvests retain maturity checks | [Harvest Trace](../../../.codex/tmp/sun-single-v2/v7a-trace.jsonl) |
| Keep freshly rolling-replanted higher-petal sprouts and step harvest tier back up | 2-seed fast screen at least 22.348 s slower; another candidate hit the per-run game-time cap | Highest petal tier frequently stalled on unripe new sprouts, blocking all lower petals | [Fast-Screen Report](../../../.codex/tmp/sun-single-v2/screen-v4/fast_screen_summary.json) |
| Pre-order low-petal buckets with adjacent swaps | 2-seed fast screen 3.207 s slower | Planning and list manipulation overhead exceeded saved travel | [Fast-Screen Report](../../../.codex/tmp/sun-single-v2/screen-v6/fast_screen_summary.json) |
| Static `d1r`/`d2r` cross-bucket lookahead on top of split 3-tile TSP | Rust 80-seed `r3_d2_plus1` `−0.486 s` (`46/80`) vs pure split TSP `−0.785 s` (`55/80`); C# 4-seed `+1.505 s` | Extra `+12.5k` AST + dynamic `dn_*` call VM overhead (`+2,573–4,680 t`) and rolling-induced bucket churn outweighed cross-bucket step savings | — |
| Inline Warnsdorff / wall-hugger / radius-3 `rp_near` over v15 `(dist, qx, qy)` | L1 1000-wave inline Warnsdorff `+0.20` to `+1.16 s` net slower; Rust 6-seed `rp_near` r=3 `+0.436 s` (`1/6`), `(qy, qx)` r=3 `+0.894 s` (`2/6`) | v15 `(dist, qx, qy)` already achieves ~`59.6` steps/wave (only ~`2` steps above full Warnsdorff); any dynamic neighbor-degree check costs more VM ticks than saved steps, and r=3 jumps disrupt boundary strips vs `next_pos` | — |

## Historical Official Versions

Ordered by initial commit date; archives preserve the source code at the time. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without a category are labeled "Version note" and are not treated as official local benchmarks.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Import TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-25 | Unrecorded | Migrate external candidate for single-drone Sunflowers | [20260425_v02_c4a691e2.py](history/20260425_v02_c4a691e2.py) |
| 2026-04-26 | Unrecorded | Optimize single-drone Sunflowers high-throughput route | [20260426_v03_d27deec7.py](history/20260426_v03_d27deec7.py) |
| 2026-05-31 | Version note 10m35.599s | Refactor: consolidate leaderboard script sources of truth | [20260531_v04_10m35.599s_0224fb21.py](history/20260531_v04_10m35.599s_0224fb21.py) |
| 2026-06-09 | Version note 10m35.599s | Reuse single-drone Sunflowers power queries | [20260609_v05_10m35.599s_d6152c1b.py](history/20260609_v05_10m35.599s_d6152c1b.py) |
| 2026-06-09 | Version note 10m35.599s | Remove single-drone Sunflowers statistics counters | [20260609_v06_10m35.599s_dcc8a765.py](history/20260609_v06_10m35.599s_dcc8a765.py) |
| 2026-10-24 | Version note 5m38.927s | Adopt lowest-petal support and record full leaderboard score | [20261024_v07_5m38.927s_6995176d.py](history/20261024_v07_5m38.927s_6995176d.py) |
| 2026-10-27 | 5:33.201 (2026-10-26, official full 22 runs, request 83). | Migrate seven live-ranked strategies and record full statistics | [20261027_v08_5m33.201s_9d2d3c31.py](history/20261027_v08_5m33.201s_9d2d3c31.py) |
| 2026-10-29 | 5:06.334 (official full 24 runs, request168); local 3-seed 306.495105 s, short 11-run 306.156 s. | Per-petal watering and corrected bucketed harvest patrol | [20261029_v09_5m06.334s_ed91277c.py](history/20261029_v09_5m06.334s_ed91277c.py) |
| 2026-11-15 | Live 4:32.418 (2026-11-16, 27 runs, range 4:26.553–4:35.381, request 539), native 3-seed sim mean 4:32.152 | Lower-petal rolling replant, per-petal maturity selection, and fixed wrap-around table | [20261115_v10_4m32.418s_f589e139.py](history/20261115_v10_4m32.418s_f589e139.py) |
| 2026-12-05 | Live 4:23.402 (#15, 28 runs, request 616); native random 28-run sim mean 4:24.175 | Late-sprout filtering, low-petal low-water threshold, and 16-stride wrap-around table | [20261205_v11_4m24.175s_b4a0f91.py](history/20261205_v11_4m24.175s_b4a0f91.py) |
| 2026-12-12 | Live 4:06.793 (#8, 30 runs, request 624); native random 30-run sim mean 4:07.113 | Tiered rolling replant, per-petal water thresholds, and 64×64 sweep table | [20261212_v12_4m07.113s_c4eb6a0e.py](history/20261212_v12_4m07.113s_c4eb6a0e.py) |
| 2026-12-17 | Live 4:02.279; C# random 40-run mean 4:02.289 | `set()` buckets, radius-≤3 `near` table, `next_pos` cyclic table, fast boot | [20261217_v13_4m02.289s.py](history/20261217_v13_4m02.289s.py) |
| 2026-12-22 | C# random 40-run mean 3:56.654; Rust random 50-run 3:56.439 | 1D slot offset tables + inline `go_near`/`go_near_ripe`, conditional 11-petal rolling, split normal/endgame loops | [20261222_v14_3m56.654s_14d29d3.py](history/20261222_v14_3m56.654s_14d29d3.py) |
| 2026-12-24 | Rust adaptive random **3:55.315** (31/31 runs, `±0.648 s`); Rust 40-seed `−1.066 s` (`33/40`); C# 4-seed `−1.866 s` (`4/4`) | `free` + inline radius-≤2 `rp_near` replanting, `(dist, qx, qy)` ordering, `plen` tracking, `0.80` fert water threshold, `plen >= 7` early roll break, nested `if`s | [20261224_v15_3m55.315s.py](history/20261224_v15_3m55.315s.py) |
| 2026-12-24 | Rust 80-seed **−0.869 s** (`[−1.291, −0.448] s`, `61/80`); Rust random **3:54.839–3:55.180** (30 runs); C# 12-seed holdout `−0.775 s` | Split `while plen >= 4:` loop + maturity-aware 3-tile/2-tile tail TSP (`tail_ripe`/`tail_fast`, unripe-last ordering), `buckets[level] = set()` tail clear, dead-branch removal in bucket 7 | [Current Script](../../scripts/lb_sunflowers_single.py) |

In the 2026-11-15 seed 0/1/123 full comparison, v10 improved from `fa567eb`'s 294.318081 s down to 272.152114 s. After pre-generating wrap-around tables from the same template, the three seeds saved a further 5.749, 2.184, and 2.411 s respectively. [Historical Source](../../github_strategy_research.md#gemini交接的公开机制) · [Archive Index](../history_manifest.json)

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Compare high-petal reroll counts against travel costs between adjacent petal tiers while keeping full-run accounting for first Power, watering, and 10,000 net Power. Include intra-bucket planning interpreter overhead when valuing travel savings.

New directions follow the [Shared Strategy Selection Workflow](../../README.md#strategy-selection-and-elimination) to record mechanisms, budgets, confidence levels, and stop conditions; new results are written back to this page and the research status JSON.

</details>

## Next Optimization Directions

Work only on L0.3. Condition on observed petals, maturity intervals and debit phase. Include extra-wave probabilities and tail cost.

At least 1,250 full-yield equivalents are needed. Compare retained plants, continuous interleaving and batch restarts with petal counts, maturity times, penalty and power. Never route using an unrevealed petal count.
