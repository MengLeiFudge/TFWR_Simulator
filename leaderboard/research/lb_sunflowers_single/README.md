# Sunflowers (Single-Drone) (`lb_sunflowers_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

This version achieves a native C# game-random 30-run mean of **4:07.113**. The 2026-12-13 official full live-game run scored **4:06.793**, Steam **#7**, 30 runs, wall time 15.144 s (request `624`; prior live record 4:23.402, #15, request `616`). [Execution Script](../../scripts/lb_sunflowers_single.py) · [Template](lb_sunflowers_single.py) · [Generator](sunflower_single_gen.py) · [Recipe](lb_sunflowers_single.codegen.json) · [Public Snapshot](../../status_snapshot.md)

In wave 1, after sowing 10 flowers, auto-supplied fertilizer is used to obtain the first Power. Once powered, flowers are harvested in descending petal order, waiting for regular flowers to mature to collect the full 8 Power. Rolling replanting activates when the highest remaining petal tier is 13–15, and at tier 12 requires fertilizer in stock. Compliant rerolls may use fertilizer to harvest 4 Power immediately while preserving eligibility for the next full bonus. Replanting resumes from the last harvested tile, skipping occupied tiles, and finally scales down the sowing count based on the remaining net Power deficit.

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

In the 2026-11-15 seed 0/1/123 full comparison, v10 improved from `fa567eb`'s 294.318081 s down to 272.152114 s. After pre-generating wrap-around tables from the same template, the three seeds saved a further 5.749, 2.184, and 2.411 s respectively. [Historical Source](../../github_strategy_research.md#gemini交接的公开机制) · [Archive Index](../history_manifest.json)

## Next Optimization Directions

- Compare high-petal reroll counts against travel costs between adjacent petal tiers while keeping full-run accounting for first Power, watering, and 10,000 net Power. Include intra-bucket planning interpreter overhead when valuing travel savings.

New directions follow the [Shared Strategy Selection Workflow](../../README.md#strategy-selection-and-elimination) to record mechanisms, budgets, confidence levels, and stop conditions; new results are written back to this page and the research status JSON.
