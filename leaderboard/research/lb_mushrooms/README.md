# Mushrooms · Multi-Drone (`lb_mushrooms`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

The local vanilla simulation mean is **1:46.739**, 7.802 seconds lower than the previous version's random sampling mean, leaving a 26.055-second (+32.3%) gap to the public snapshot #1 of **1:20.684**. On 2026-12-13, request `633` completed 68 runs in 730.001 wall-clock seconds, achieving a live-game mean of **1:47.207 (Steam #3)**, 6.683 seconds faster than the previous account record of **1:53.890**. [Current Script](../../scripts/lb_mushrooms.py) · [Progress Overview](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

- The coordinator digs through overburden at `(0,0)` to check layer thickness, confirming a sixth layer via the current ground type. Normally 5–6 layer fields are accepted; 4-layer fields are accepted when ≤26,000 mushrooms remain, and 3-layer fields when ≤16,000 remain. A binary tree dispatches 32 drones, sending farther partitions first.
- Each drone owns a `4×8` partition. The generator picks the entry corner by toroidal distance on the 32×32 field and flips a 16-cell U-shaped spine accordingly. While digging along the two inner columns, it reads actual heights and top colors of the flanking cells.
- Pairing tries direct push, reverse push, bridge push, and convergence in order before popping from an integer ready-edge stack. When targets are distant, it first tries stacking onto a lower neighbor to expose new colors. Direct push, reverse push, stack enqueueing, and staging direction selection are generated per cell, while bridging shares prebuilt two-step routes per cell. Whenever `push()` fails or an expected mushroom reads as null, the affected heights and colors are re-read.
- 6-, 5-, 4-, and 3-layer fields use shared matching cutoffs of 12.0, 10.0, 7.5, and 6.0 seconds respectively. The cutoff is checked before every matching iteration, and fields with ≤55,000 mushrooms remaining additionally check shared inventory every four iterations.
- After editing the template, regenerate via `python leaderboard/research/generate.py leaderboard/research/lb_mushrooms/lb_mushrooms.codegen.json` and pass `--check` to verify. [Template](lb_mushrooms.py) · [Generator](mushroom_multi_gen.py)

Native simulation used game build `26732695`, 32×32 vanilla leaderboard initial conditions, 32 drones, and the 240,000-mushroom target.

| Validation | Result |
| --- | --- |
| Fixed seeds 1–24 | Baseline 114.261s, new 107.849s, 23/24 runs faster. Paired mean difference −6.412s (−5.61%), standard 95% CI [−7.489, −5.335]s. Wall-clock times 42.51s and 73.70s respectively. |
| Fixed seeds 1–16 & holdout seeds 17–24 | Seeds 1–16 mean diff −6.475s, 16/16 runs faster. Seeds 17–24 mean diff −6.286s, 7/8 runs faster, standard 95% CI [−9.192, −3.381]s. |
| Vanilla game random | 24/24 runs, totaling 2,561.736 game seconds, mean 106.739s, SD 5.191s, SE 1.060s, standard 95% CI [104.547, 108.931]s, range 98.670–117.373s. Wall-clock 80.98s. |
| Syntax and correctness | Passed vanilla syntax and `generate.py --check`; vanilla AST 22,039 / 100,000 nodes. Both paired and random runs had 0 failures, 0 warnings, and 0 dropped outputs. |

Per-run receipts, pairing reports, and AST counts are stored in `.codex/tmp/mush-multi-v2/`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Fixed-orientation `4×8` compiled kernel | Fixed seeds 1–24 paired mean diff −5.358s, 24/24 faster. | Against the same baseline, entering the spine from the nearest corner achieved −6.412s mean diff. | `.codex/tmp/mush-multi-v2/l3_v6_pair.json` |
| 3-column single spine with `2×16` padding for the last two columns | Full-coverage variants yielded −2.090 to −2.212s paired mean diff over 6 seeds, with 95% CI crossing zero. | The initial 3-column variant opened an extra field on seed 1, and shorter uncovering did not offset field switching. Even with full-field coverage, 6-seed gains trailed the `4×8` design. | `.codex/tmp/mush-multi-v2/confirm-v5c/` |
| Checking cutoff only every four matching iterations | Under the same 14.0/11.0 s budgets, the compiled kernel was 2.350s slower than baseline on seed 1; both opened 8 valid fields. | The first seven fields produced 1,440 more mushrooms, yet individual field tails still cost ~0.5 s extra. Current version checks cutoff every matching iteration. | `.codex/tmp/mush-multi-v2/v2_diag.json` |
| Accepting only 6-layer fields (`H_MIN=6`) with current multi-drone surface field | Seeds 1–3 mean 114.64 s vs. `H_MIN=5 (T6=14,T5=11)` 113.08 s (v3 basis) | Although single-field value scales 32× with multi-drone, serial field-rejection rerolls took ~18s; accepting 5-layer fields with a shorter cutoff was slightly faster with lower variance | v3 ablation (reconstructible via `h_min=6`) |
| Removing or relaxing shared cutoff (`T=20.0s` / no cutoff) | `T=20.0s` seeds 1–3 mean 138.17 s (v3); v1 without cutoff had 24.57 s `wait_for` and 142.84 s mean | Long random tails among 32 drones left the other 31 idling heavily in `wait_for`; `T6=14.0s / T5=11.0s` balanced yield and zero tail wait | v1/v3 ablation (reconstructible via `t_budget`) |
| Overly tight cutoff (`T=9.0s / 10.0s`) | Seeds 1–3 mean 141.89 / 137.39 s vs. `T=13.0s` 124.20 s (v2 basis) | Cutting off productive mid-field matching too early forced 1–2 extra fields, increasing serial rerolls and uncovering travel | v2 ablation (reconstructible via `t_budget`) |
| Keeping `d=1` neighbor forward-push inside 4×8 multi-drone tiles | v2 enabled 137.39 s vs. disabled 136.96 s (same `T=10.0` basis) | A 4×8 tile has only 32 cells and LIFO ready edges are already adjacent; interpreter overhead of 12 forward-push checks exceeded occasional step savings | v2/v3 ablation (reconstructible via parameters) |
| Pure surface pairing (four probes) | Probe 1: 60,096 in 400 s; Probe 3: 142,048 in 400 s; Probe 4 (4-neighbor expansion, uncached, fixed movement): 150,704 in 178.7 s before batch cap | Chaining only "col A top color == col B top color and A higher" without cross-color stacking yielded only 588–790 merges per field | Probes and receipts in `.codex/tests/mush-surface/probe1..4.py` |
| Removing `carry_match` and keeping only direct push | Seeds 1–3: 757.9 / 733.9 / 821.3 s for only 30–45 merges | Two-step carry matching drives the bulk of yield; direct push contributes only a small fraction | `.codex/tests/mush-surface/cand6.py` |
| Running `feed_column` before `carry_match` | 273.9 / 276.5 / 277.1 s vs. baseline 263.6 / 265.8 / 267.3 s | Cheap direct pushes mutated states that could have enabled two-cell carry matches, slowing the full run | `.codex/tests/mush-surface/cand8.py` |
| Skipping 7-dig 6-layer check and accepting the first field | 331.0 / 333.6 / 303.7 s | A 6-layer field yields twice as much as a 3-layer field; field-selection cost is far smaller than the yield gap | `.codex/tests/mush-surface/cand10.py` |
| Switching cache to integer keys with bounds checks | Seeds 1–3: 269.9 / 272.3 / 273.8 s vs. baseline 263.6 / 265.8 / 267.3 s; interpreter 35.1M vs. 31.3M | Bounds checks on two-hop coordinates cost more than tuple hashing, resulting in a net slowdown | `.codex/tests/mush-surface/cand11.py` |
| Adjacent dual-column continuous same-color pairing | 8 full fields: 29,152 in 112.04 s (~260 Mushroom/s) | Material utilization fell far short of the ~16,000/field budget; movement savings did not pay back | [20261111_rejected_s_pairs.py](history/20261111_rejected_s_pairs.py) |
| Fixed columns per drone / checkerboard source-receiver async supply | Former: 16 fields 12,992 in 116.839 s; latter: 11 fields 34,192 in 119.294 s | Quickly dug away matchable blocks; mismatch losses outweighed transport savings | [20261109_rejected_mushroom_checkerboard_supply_v1.py](history/20261109_rejected_mushroom_checkerboard_supply_v1.py) |
| Three-cell height band combined with empty receiver | 137.483 s for only 70,816 / 240,000 with layer failure | Interaction of cross-layer transitions, partitions, and collapse violated shared height invariants | [20261106_rejected_band3.py](history/20261106_rejected_band3.py) |
| Inter-layer partition shifting | Seed 1: 579.165 s vs. 576.859 s after adding wrap guard | No pairing gain while interpreter cost rose; unguarded first version failed | [20261106_rejected_shifted_partitions_wrap_guard.py](history/20261106_rejected_shifted_partitions_wrap_guard.py) |
| Cross-pattern Rock auto-uncovering | Multi-drone full-field extrapolation mean 315.485 s vs. 311.497 s | Fewer digs also lost Mushrooms; higher windowed stock did not hold consistently | [20261108_rejected_mushroom_cross_cover_v2.py](history/20261108_rejected_mushroom_cross_cover_v2.py) |
| 8×4 transposed partition candidate | 3-seed full run 301.098 s vs. same-batch 306.999 s; unused | ~1.92% isolated gain was never combined under equal conditions with current 6-layer selection and cannot be spliced into a better current result | [20261110_rejected_blocks_4x8.py](history/20261110_rejected_blocks_4x8.py) |
| Seed-pit / long-pit, map-greedy, uphill pit-rim patrol | Local components stalled at 22–23 pairs, 17 pairs / 26 s, and 7 pairs / 40 s respectively | First exhausted local matches; latter two suffered heavy map maintenance or oscillating travel (small-region tests only, not full-leaderboard upper bounds) | [20261113_rejected_probe_grow.py](history/20261113_rejected_probe_grow.py) |
| Flat-layer push-when-possible and pruned pairing branches | 8×8 component only 30 pairs / ~19 s; 130 s final-layer batch 5,582 pairs vs. current source 6,361 pairs | Reducing AST nodes also reduced pairing density; ticks/cell alone is insufficient | [20261113_rejected_lb_mush_lean3.py](history/20261113_rejected_lb_mush_lean3.py) |
| Two-pass scan: retain mismatched blocks on pass 1, shave peaks on pass 2 | Seed 1 first 2 full fields: 62,432 in 100.78 s vs. baseline 58,624 in 68.60 s; merged local uncover still 97.15 s | ~6.5% more yield per field was outweighed by extra patrol time; fell short of projected 40k/field and rejected | [20261116_rejected_retain_first_pass.py](history/20261116_rejected_retain_first_pass.py) |
| Merging local uncovering only; fixed route still requiring `dig` to drop by exactly 1 | Seed 1 four fields: 136.23 s vs. baseline 143.63 s; 132.25 s after adding routes; seed 123 hit false `drop` error under old strict height check | Merged uncovering helped; final design combined prebuilt routes with allowing real cascading collapses without removing sensor reads | Git `0102d33` compared against previous official implementation |

Local comparison scripts: [Flat-Layer Sweep Push](history/20261113_rejected_probe_sweepB.py), [Map-Greedy](history/20261113_rejected_probe_hunt.py), [Pit-Rim Patrol](history/20261113_rejected_probe_walk.py). These were local-budget experiments without full-leaderboard scores.

## Historical Official Versions

The table below is ordered by first commit date, with archived source code from each release. Full-run notes preserve the original reporting basis; early records with only filename timestamps and no category specified are labeled "version note" and are not treated as official local benchmarks.

| Date | Result (Live / Simulated / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 572.673 s (build 26462009, 13 official full runs; request 348). | Established official live-game baselines for the remaining ten underground leaderboards | [20261106_v01_9m32.673s_22bf18ce.py](history/20261106_v01_9m32.673s_22bf18ce.py) |
| 2026-11-06 | 557.267 s (build 26462009, 13 official full runs; request 357). | Multi-drone mushrooms used empty receiver columns while retaining single-drone baseline | [20261106_v02_9m17.267s_1c3d2fc9.py](history/20261106_v02_9m17.267s_1c3d2fc9.py) |
| 2026-11-09 | Not obtained (algorithm only completed local efficiency validation). | Ported mushroom pairing and maze target closing and synced save | [20261109_v03_45bb4345.py](history/20261109_v03_45bb4345.py) |
| 2026-11-09 | 5:14.194 (2026-11-09, build26462009, 23 official full runs, request476). | Added mushroom failure recovery and logged live scores across twelve leaderboards | [20261109_v04_5m14.194s_bb379e4b.py](history/20261109_v04_5m14.194s_bb379e4b.py) |
| 2026-11-15 | Extrapolated 299.947553105 s from nine full fields; no new full live run obtained. | 6-layer filtering, single dispatch, layer-by-layer progression; frozen implementation before previous replacement | [20261115_baseline_0102d33.py](history/20261115_baseline_0102d33.py) |
| 2026-11-16 | 4:27.653 (#9 live); simulated 4:29.880 (27 runs, SE 1.50 s). | Reused already-read column tops, refreshed cache on demand, skipped `feed_column` after merges | [20261116_v05_4m27.653s_fc40489.py](history/20261116_v05_4m27.653s_fc40489.py) |
| 2026-11-25 | Live 1:53.890 (#3, 64 runs); simulated 1:54.541 (63 runs, adaptive 95% CI ±2.133 s). | Binary-tree dispatch, 4×8 domino uncovering, buried-stack cache, shared cutoff, and cross-color staging | [20261125_v06_1m54.541s_b4a0f91.py](history/20261125_v06_1m54.541s_b4a0f91.py) |
| 2026-12-12 | Simulated 1:46.739 (24 runs). | Nearest-corner entry into U-shaped spine, per-cell generated neighbor probing, retired buried-stack cache, retuned cutoffs by layer thickness. | [Current Version](../../scripts/lb_mushrooms.py) |
| 2026-12-13 | Live 1:47.207 (#3, 68 runs, request 633) | Live-game verification completed for U-shaped spine and per-cell generated pairing kernel | [Current Script](../../scripts/lb_mushrooms.py) |

## Next Optimization Directions

- Measure the remaining gap via per-field yield and action accounting. Even the tight-budget baseline on seed 1 still needs 8 valid fields, and a 5-layer field yields roughly two-thirds as much as a 6-layer field. Prioritize strategies that cut pairing travel and reduce the number of field switches.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
