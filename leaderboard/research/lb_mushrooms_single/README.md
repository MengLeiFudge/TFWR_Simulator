# Mushrooms · Single-Drone (`lb_mushrooms_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

On 2026-12-12, the local native simulation mean reached **4:54.329**, 19.277 seconds lower than the previous version's random sampling mean; on 2026-12-13, a live-game full official run achieved **4:53.783** (Steam **#3**, request `625`, 25 runs, wall-clock 31.766 s; previous live record 5:15.231, request `620`), leaving a 65.822-second (+28.9%) gap to the public snapshot #1 of **3:47.961**. [Current Script](../../scripts/lb_mushrooms_single.py) · [Progress Overview](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

- Measures top and bottom heights of the mushroom stratum at `(0,0)`, accepting only 5-layer and 6-layer fields. Uncovers column by column along a 28-cell spine passing through four bridge cells, using digs to propagate collapse across adjacent rock layers, then reads top mushroom colors at actual cell heights.
- Pairing prioritizes in-place direct push, adjacent reverse push, two-step bridge push, and convergence before popping pairs from a ready-edge stack. Ready edges encode source cell and direction as an integer and verify current colors and heights upon popping. Color staging pushes toward the lowest adjacent column. The field switches when remaining blocks drop to 96, or when ready edges are exhausted after 6 consecutive staging pushes.
- Routes, distances, per-cell probing, and staging direction selection are expanded by the generator. After modifying the strategy, regenerate with `python leaderboard/research/generate.py leaderboard/research/lb_mushrooms_single/lb_mushrooms_single.codegen.json` and pass `--check` to verify output. [Template](lb_mushrooms_single.py) · [Generator](mushroom_single_gen.py)

Native simulation used game build `26732695`, 8×8 vanilla leaderboard initial conditions, and the 30,000-mushroom target.

| Validation | Result |
| --- | --- |
| Fixed seeds 1–24 | Baseline 317.998s, new 293.554s, 24/24 runs faster. Paired mean difference −24.444s (−7.69%), 95% CI [−26.304, −22.584]s. Wall-clock times 2.25s and 2.59s respectively. |
| Vanilla game random | 30/30 runs, totaling 8,829.863 game seconds. Mean 294.329s, SD 8.461s, SE 1.545s, standard 95% CI [291.170, 297.488]s, range 276.803–315.385s. Wall-clock 3.54s. |
| Correctness and syntax | Zero failures, zero warnings, and zero dropped outputs in both paired and random suites. Passed vanilla syntax and `generate.py --check`; vanilla AST 78,206 / 100,000 nodes. |
| Seed 1 hot spots | Full run 308.155 → 281.075s. Moves 3,257 → 3,118, pushes 2,871 → 2,772, digs 985 → 872, interpreter 299,540 → 247,371 ticks. Spine re-entry rock digs fell from 149 to 7. |

Per-run receipts, vanilla AST counts, and hot-spot reports are saved in `.codex/tmp/mush-single-v2/`. After random sampling completed, only the header score comment of the generated script was updated, followed by rerunning fixed pairing, vanilla syntax check, and hot spots.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Accepting 4-layer fields; alternative spines | 2-seed mean diffs +3.146s, and +1.820s to +11.755s respectively | Under the connected spine, accepting thinner fields or relocating uncover positions did not improve local speed | `.codex/tmp/mush-single-v2/v2-screen/` |
| Nearest-first ready edges; precompiled color-first staging | Best 2-seed diffs −0.293s and −1.463s respectively; failed larger-sample check | Retained integer ready-edge stack and lowest-column staging in this pairing round | `.codex/tmp/mush-single-v2/v2-screen/`, `v3-screen/`, `v6-screen/` |
| Unrolling full push and state updates onto every adjacent edge | Vanilla parser rejected output exceeding 100,000 nodes; push-only unrolling had 2-seed mean diffs of +0.030s to +0.111s | Kept per-cell probing and shared column-state updates | `.codex/tmp/mush-single-v2/v6-screen/`, `v7b-screen/` |
| Accepting only 6-layer fields (`H_MIN=6`) with current surface field | Seeds 1–3 mean 390.14 s vs. `H_MIN=5` 373.77 s (v2 basis) | Once domino uncovering cut per-field uncovering to ~2.3 s, serial reroll cost from discarding 5-layer fields outweighed the extra yield of 6-layer fields | v2 ablation (reconstructible via `h_min=6`) |
| Disabling cross-color stacking (`max_idle=0`) | Seeds 1–3 mean 475.08 s vs. `max_idle=10` 373.77 s (v2 basis) | Without cross-color staging, mid-field matching dried up early, surging field switches from 39 to 128 | v2 ablation (reconstructible via `max_idle=0`) |
| Disabling local bridging or `d=1` neighbor forward-push | No bridging 402.32 s (+28.6s); no forward-push 324.71 s vs. 318.33 s (v5) | On the 8×8 torus, both local 1-step forward-push and 2-step bridging markedly cut cross-board travel and non-matching pushes | v2/v5 ablation (reconstructible via parameters) |
| Multi-slot lookahead on `ready` stack (`PEEK_K=4/8`) | Seeds 1–3 mean 332.94 / 332.96 s vs. `PEEK_K=0` 328.16 s | Interpreter cost of extra pop/reinsert operations exceeded occasional step savings | v4 ablation (reconstructible via parameters) |
| 4-row dense spine (`y=0,2,4,6`, 35 cells) and alternating double-dig | Offline same-basis API 251.6s / 248.1s vs. 28-cell spine 238.9s | Extra digging and lost blocks from 7+ additional cells outweighed initial extra height-difference edges | `.codex/tests/mushrooms/sim_lab4.py` conclusion |
| Overburden thickness cap cutoff (`C_MAX=5/8`) | Seeds 1–3 mean 392.29 / 386.89 s vs. uncapped 373.77 s | Domino uncovering digs overburden only once at `(0,0)` per field, so discarding deep fields early increased total rerolls | v2 ablation (reconstructible via `C_MAX`) |
| Dual-source deterministic pair queue | Full run 909.809017 s, move 10,176 / dig 3,373 / push 3,192 | 5.43 moves / 1.80 digs / 1.70 pushes per pair, failing to meet the 2-move/1-dig budget | [20261109_rejected_mushroom_pair_queue_v1.py](history/20261109_rejected_mushroom_pair_queue_v1.py) |
| Direct queue / full-field ready edges / highest-column hybrid | Full run 941.855 / 944.217 / 1,069.597 s | Full-field maintenance and pit-opening failed to create more realizable pairs; highest-column API alone took ~583 s | [20261108_rejected_mushroom_ready_edges_v1.py](history/20261108_rejected_mushroom_ready_edges_v1.py) |
| Dual-row conveyor / continuous local merge / three-push directional slider | 1,814.870 / 1,481.578 s; three-push reached only 10,768 at 2,617 s | Transport and full-field planning were too costly, with high material mismatch and repeated prep | [20261108_rejected_mushroom_routed_sliding_v1.py](history/20261108_rejected_mushroom_routed_sliding_v1.py) |
| Fixed receiver shaft / 5-cell bidirectional hubs | Full run 1,113.237 / 1,563.424 s | Local color depletion and frequent field switches missed average action budgets | [20261108_rejected_mushroom_bidirectional_hubs_v1.py](history/20261108_rejected_mushroom_bidirectional_hubs_v1.py) |
| Checkerboard source-receiver / 4-cell mini-field | Full run 2,890.594 / 959.772 s | Extra empty patrols and prep across 97 field switches offset local shortening | [20261108_rejected_mushroom_small_world_v1.py](history/20261108_rejected_mushroom_small_world_v1.py) |
| Cross auto-uncovering / empty receiver column | Cross 3-seed 828.444 / 843.154 s; empty receiver official 1,344.643 s vs. 1,335.308 s | Digging less lost pairing opportunities; small local gain of empty receiver did not hold in official sampling | [20261106_rejected_empty_receiver_26462009.py](history/20261106_rejected_empty_receiver_26462009.py) |
| Fixed local templates | Full run 953.632644 s | Neither pairing actions nor feed utilization supported a smaller budget | [20261109_rejected_mushroom_local_templates_v1.py](history/20261109_rejected_mushroom_local_templates_v1.py) |
| Two-pass scan: pair first, shave peaks second | Seed 1 first full field: 2,352 in 81.11 s vs. baseline 2,240 in 54.92 s; merged local uncover 80.73 s | Retained 112 more mushrooms but added ~26 s of repeat patrol, yielding worse net rate; rejected | Modified from `0102d33:scripts/leaderboard/lb_mushrooms_single.py`; isomorphic multi-drone [reference](../lb_mushrooms/history/20261116_rejected_retain_first_pass.py) |

## Historical Official Versions

The table below is ordered by first commit date, with archived source code from each release. Full-run notes preserve the original reporting basis; early records with only filename timestamps and no category specified are labeled "version note" and are not treated as official local benchmarks.

| Date | Result (Live / Simulated / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 1335.308 s (build 26462009, 6 official full runs; request 349). | Established official live-game baselines for the remaining ten underground leaderboards | [20261106_v01_22m15.308s_22bf18ce.py](history/20261106_v01_22m15.308s_22bf18ce.py) |
| 2026-11-06 | 1164.739 s (build 26462009, 7 official full runs; request 378). | Single-drone mushrooms 3-cell height band completed full-run re-verification | [20261106_v02_19m24.739s_af973d71.py](history/20261106_v02_19m24.739s_af973d71.py) |
| 2026-11-09 | 13:32.194 (2026-11-09, build26462009, 9 official full runs, request473). | Added mushroom failure recovery and logged live scores across twelve leaderboards | [20261109_v03_13m32.194s_45bb4345.py](history/20261109_v03_13m32.194s_45bb4345.py) |
| 2026-11-15 | Legacy seeds 1/2/3 full mean 791.82913461 s. | 6-layer filtering and feed-result cache; frozen implementation before previous replacement | [20261115_baseline_0102d33.py](history/20261115_baseline_0102d33.py) |
| 2026-11-16 | 12:37.850 (#7, request540 10 official full runs); simulated 12:34.068 (30 runs). | Fixed snake route, candidate selection before pairing, layer-by-layer scanning | [20261116_v04_12m37.850s_c84ec62.py](history/20261116_v04_12m37.850s_c84ec62.py) |
| 2026-11-25 | Live 5:24.838 (#3, 23 runs); simulated 5:22.248 (23 runs, adaptive 95% CI ±5.366 s). | Domino uncovering, buried-stack cache, cross-color staging, and bridge convergence | [20261125_v05_5m24.838s_06899954.py](history/20261125_v05_5m24.838s_06899954.py) |
| 2026-12-05 | Simulated 5:13.606 (23 runs); 2026-12-10 live 5:15.231 (#3, 23 runs). | 24-cell uncovering, en-route pairing, and static lookup tables | [20261205_v06_5m13.606s_b4a0f91.py](history/20261205_v06_5m13.606s_b4a0f91.py) |
| 2026-12-12 | Simulated 4:54.329 (30 runs). | Connected spine, integer ready edges, and precompiled movement and neighbor probing | [Current Version](../../scripts/lb_mushrooms_single.py) |

## Next Optimization Directions

- Using actual movement and cross-color push costs as the baseline, continue evaluating schedulers that reduce cross-field travel while keeping interpreter overhead controlled. Movement on seed 1 still consumes 102.650 seconds, making it the single largest cost component.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
