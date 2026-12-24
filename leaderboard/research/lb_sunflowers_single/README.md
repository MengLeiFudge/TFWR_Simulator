# Sunflowers (Single-Drone) (`lb_sunflowers_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

On 2026-12-24, upgraded to **v15 (`r3b_09_V1_ch9_on`, `free` + inline radius-≤2 `rp_near` replanting, `(dist, qx, qy)` neighbor ordering, `plen` tracking, `0.80` fert water threshold, `plen >= 7` early roll break, nested hot-loop `if`s)**:
- **Rust adaptive random (`31/31` runs, `7,294.75 s`, `0` warnings, `0` dropped)**: **`3:55.315` (`235.315 s`) ± `0.648 s`** (95% CI, `SD = 1.767 s`, `SE = 0.317 s`).
- **Rust 40-seed paired (`dev 1..20 + holdout 1001..1020`) vs v14**: Dev `236.298 s → 235.268 s` (`−1.031 s`, `16/20`), Holdout `236.692 s → 235.590 s` (`−1.102 s`, `17/20`), combined **`−1.066 s`** (95% CI `[−1.553, −0.580] s`, **`33/40` wins**).
- **Native C# 4-seed paired (`1..4`) vs v14**: `235.426 s → 233.560 s` (**`−1.866 s`**, **`4/4` wins**, `0` warnings).
- Passed `generate.py --check`, native `--syntax-only`, exact native AST `82,270` (`<= 100,000`), and `micro_audit.py` (`0` warnings/errors). Archived v14 to `history/20261222_v14_3m56.654s_14d29d3.py`. [Execution Script](../../scripts/lb_sunflowers_single.py) · [Template](lb_sunflowers_single.py) · [Generator](sunflower_single_gen.py) · [Recipe](lb_sunflowers_single.codegen.json) · [Public Snapshot](../../status_snapshot.md)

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
| 2026-12-12 | Live 4:06.793 (#8, 30 runs, request 624); native random 30-run sim mean 4:07.113 | Tiered rolling replant, per-petal water thresholds, and 64×64 sweep table | [20261212_v12_4m07.113s_c4eb6a0e.py](history/20261212_v12_4m07.113s_c4eb6a0e.py) |
| 2026-12-17 | Live 4:02.279; C# random 40-run mean 4:02.289 | `set()` buckets, radius-≤3 `near` table, `next_pos` cyclic table, fast boot | [20261217_v13_4m02.289s.py](history/20261217_v13_4m02.289s.py) |
| 2026-12-22 | C# random 40-run mean 3:56.654; Rust random 50-run 3:56.439 | 1D slot offset tables + inline `go_near`/`go_near_ripe`, conditional 11-petal rolling, split normal/endgame loops | [20261222_v14_3m56.654s_14d29d3.py](history/20261222_v14_3m56.654s_14d29d3.py) |
| 2026-12-24 | Rust adaptive random **3:55.315** (31/31 runs, `±0.648 s`); Rust 40-seed `−1.066 s` (`33/40`); C# 4-seed `−1.866 s` (`4/4`) | `free` + inline radius-≤2 `rp_near` replanting, `(dist, qx, qy)` ordering, `plen` tracking, `0.80` fert water threshold, `plen >= 7` early roll break, nested `if`s | [Current Script](../../scripts/lb_sunflowers_single.py) |

In the 2026-11-15 seed 0/1/123 full comparison, v10 improved from `fa567eb`'s 294.318081 s down to 272.152114 s. After pre-generating wrap-around tables from the same template, the three seeds saved a further 5.749, 2.184, and 2.411 s respectively. [Historical Source](../../github_strategy_research.md#gemini交接的公开机制) · [Archive Index](../history_manifest.json)

## Next Optimization Directions

- Compare high-petal reroll counts against travel costs between adjacent petal tiers while keeping full-run accounting for first Power, watering, and 10,000 net Power. Include intra-bucket planning interpreter overhead when valuing travel savings.

New directions follow the [Shared Strategy Selection Workflow](../../README.md#strategy-selection-and-elimination) to record mechanisms, budgets, confidence levels, and stop conditions; new results are written back to this page and the research status JSON.
