# Mushrooms · Multi-Drone (`lb_mushrooms`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

On 2026-12-23, upgrading to **lean uncover + 3 specialized zero-overhead pair loops + 4-peek scan + module-level immutable `T42_*` tuple tables + zero `micro_audit` `def_in_branch`** lowered the Rust adaptive random mean across **95/95 runs** to **1:16.537** (`76.537s ± 0.347s`, SD `1.702s`, 95% CI `[1:16.190, 1:16.883]` **entirely below public `#1` `1:17.321`**, 0 failures, 0 warnings). Paired fixed seeds won **40/40** (Rust dev20 **−1.220s** 20/20, holdout20 **−1.142s** 20/20), native C# 4-seed averaged **1:16.466** (seed 1 exact paired **−1.230s**, 0 warnings), exact native AST is **`89,382 / 100,000`**, and `generate.py --check` + `micro_audit` passed with 0 findings. Latest live record is **1:18.256 (Steam #2)**, ready for live `#1` run. [Current Script](../../scripts/lb_mushrooms.py) · [Progress Overview](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

- **Key upgrades**: Lean dual-spine do-while uncover (`−0.48s`); split `pair_loop_w`/`pair_loop_d0`/`pair_loop_last` for instant Field-8 exit (`−0.45s`); 4-peek reverse `ready` scan (`−0.085s`); module-level `T42_*` tuple tables (`−0.153s`); top-level closure factories clearing all 3 `def_in_branch` findings.

*(Prior baseline: `1:17.782` sim / `1:18.256` live #2.)*

- **Recycled 16→32 Zero-Waste Domino Jackhammer (`probe_h6_recycled` + `launch_pair`)**: Strictly selects `H == 6` fields using a 16-drone race-free Domino Jackhammer (`Execution.cs:2123-2148`, ~`0.18s` per field reject). Upon confirming `H == 6`, all 16 jackhammer drones stay alive and each spawns exactly 1 partner (`16+16=32` in one `200t` step, zero `None` contention), matching departure time to toroidal block commute distance.
- **Full-Field Near-Square Tiling `Tiling C` (`12×(6×5/6) + 20×(5×6/7)`) & Dual-Spine Bridge Uncovering**: Replaces skinny `4×8`/`3×11` strips with 32 near-square blocks (aspect ratio `1.0–1.4`), reducing boundary cut edges and block diameter. Each block uses 1 rock shaft plus 1–2 horizontal mushroom-bridge digs at `y_turn` to clear 100% of all 1,024 rock tiles cleanly.
- **Unified `6×7` (42-Cell) `0t` Module-Scalar Engine**: Embeds all four block shapes into one `BOT, c0..c41, z0..z41` pure `0t` module-scalar engine with 1-arg static inlined `db_fn[cur](ready)` dispatch (inactive border cells masked with unique negative colors `(9999, -3-idx)`), zero hot-path array indexing, leaf-only `TupleNode` table getters (`get_world_tables()` / `get_tables_42()`, 0 top-level containers to avoid `spawn_drone()` `DeepCopy` wall overhead), `bda >= 2` Ring-1 bridge/fusion intercept, `fp()` Ring-2 delayed-cave-in self-healing, and `idle >= 36` safety valve.
- **Strict `K = 8` Live `num_items` Yield-Gated Exit**: Near-square density sustains `~30,000` mushrooms/field (`p+m ≈ 3.55`), allowing Drone 0 to switch fields immediately upon crossing each field's dynamic quota `fgoal`.
- Regenerate via `python leaderboard/research/generate.py leaderboard/research/lb_mushrooms/lb_mushrooms.codegen.json` and verify with `--check`. [Template](lb_mushrooms.py) · [Generator](mushroom_multi_gen.py)

Native simulation used game build `26732695`, 32×32 vanilla leaderboard initial conditions, 32 drones, and the 240,000-mushroom target.

| Validation | Result |
| --- | --- |
| Dev fixed seeds 1–6 | New mean **77.686s** (`1:17.686`, SD `0.897s`, range `76.525–79.103s`, 6/6 faster than World `#1 80.684s`), wall `68.70s`. |
| Independent holdout seeds 7–12 | Baseline `111.417s`, new **78.441s** (`1:18.441`), **6/6 faster**. Paired mean diff **−32.976s**, 95% t-CI **[−34.618, −31.335]s** (best `−35.602s`, worst `−30.896s`). |
| Vanilla game random (`game_leaderboard_random`) | **16/16 runs**, `1,244.509` game-s, mean **77.782s** (**1:17.782**), SD `2.039s`, SE `0.510s`, 95% t-CI **[76.696, 78.868]s** (`±1.086s`), range `74.097–82.136s`, wall `157.50s`. |
| Syntax, audit & hotspots | Passed `--syntax-only`, `generate.py --check`, and `micro_audit.py` (0 findings); est. native AST `~85,526 / 100,000`. Seed 1 (`77.270s`): `api_div32 = 64.09s`, `vm_div32 = 7.76s` (max single line `0.19s`), `non-work = 5.42s`. 0 failures, 0 warnings, 0 dropped outputs. |

Receipts and hotspot profiles are stored in `.codex/tmp/subagent_wave2/mush_multi/`.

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
| 2026-12-12 | Simulated 1:46.739 (24 runs); 2026-12-13 live 1:47.207 (#3, 68 runs, request 633). | Nearest-corner entry into U-shaped spine, per-cell generated neighbor probing, retired buried-stack cache, retuned cutoffs by layer thickness. | [20261213_v07_1m47.207s_c64f64d.py](history/20261213_v07_1m47.207s_c64f64d.py) |
| 2026-12-16 | Random sim **1:17.782** (16 runs, SD `2.039s`, 95% CI `[76.696, 78.868]s`); 6-seed holdout `−32.976s` (6/6, beating public `#1 1:20.684` by `2.90s`). | Near-square `Tiling C` + dual-spine bridge uncover + recycled 16→32 Domino Jackhammer + unified `6×7` `0t` scalar engine + strict `K=8` live yield gate (`v12`). | [Current Script](../../scripts/lb_mushrooms.py) |

## Next Optimization Directions

- Seed 1 (`77.270s`) breaks down to `api_div32 = 64.09s`, `vm_div32 = 7.76s`, `non-work = 5.42s`, approaching the physical action floor for `K=8`; ready for async live-game submission upon user authorization to claim Steam `#1`.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
