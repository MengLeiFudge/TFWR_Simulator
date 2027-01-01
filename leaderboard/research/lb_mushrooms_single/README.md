# Mushrooms · Single-Drone (`lb_mushrooms_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

#### v16 Packed route functions

Movement, the radius-three search and the fallback use one-based packed positions to select existing routes.

Rust 1–8 improved from 243.110 to 242.971 s (8/8). Independent seeds 2101–2120 improved from 246.096 to 245.955 s (20/20), saving 0.141 s on average, paired difference 95% CI [-0.1467, -0.1348] s. C# seed 1 finished in 241.031 s with 30000 mushroom. Native nodes: 99227. Appending the full table took 100194 nodes. Replacing the old two-axis index freed the required space.

### Proof progress

`lb_mushrooms_single` · `Core:c40433ef7f29` · **mushroom ≥ 30,000** · Single drone · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=61.695 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥61.695 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** At 16 per pair at least 1875 pushes consume 3750 blocks. Waiving the last cooldown leaves 61.695828 seconds for pushes. A match advances the source by one and the destination by −1+2. The depth gap survives. Compare stationary four-neighbor pushes and cross-layer transfers without charging one move per pair.

Evidence · Farm 446–496 · World 1720–1725,1844–1876. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Cross station versus sweeping.** Farm 446–496 and World 1844–1876, 5469–5514. Four independent fresh legal neighbors match with probability 1−(5/6)⁴≈51.77%. A match preserves depth difference. Within a stratum both fresh successors exclude the last color. Conditional independence gives 1/5 for a repeat and mean run length at most 1.25. Budget 16 digs at 238 ticks plus 320 control ticks per station segment and 200 per pair. At 1.75 pairs this gives about 789.78 s of core work. Compare sweep overhead against 4128/1.75≈2359 ticks per pair before mismatch travel and opening. Neighbors collapsed to equal depth still require a step of separation.

**Internal comparison (250.175 s simulated reference).** After pushing, only 610.56 overhead ticks remain per pair. Reject the 2359-tick model and share shallow exposure across columns.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L1720,1822,1844,1872,5469](../../../local_simulator/headless/Native/World.cs#L1720) · [Farm.cs L446](../../../local_simulator/headless/Native/Farm.cs#L446) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig enabled, plant disabled · generation inputs MushroomFeature (2, 32) · [Shared rules](../README.md#resource-board-premises)

Consecutive types differ vertically within a generated stratum. A wrapped push requires the destination at least one deeper. Matching the block below pays 16 and clears both. Observe newly exposed types without assuming independence.

1,875 pairs consume at least 3,750 blocks. Enumerate depth differences 0, 1 and 2, reject illegal pushes and update both tops for matches and misses. Compare local reveals and resets until the last pair, including extra-field probability.

Source lines · Farm 446–495 · World 1822–1876,5470–5506

**Conditional check.** One full 8×8 six-layer stratum holds 384 blocks, or at most 192 internal pairs. Even cross-stratum matching needs ⌈3750/384⌉=10 supplying strata. This does not imply ten resets.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). World 1720, 1844–1892, 5469–5510 and Farm 446–496. Colors are drawn on generation. Push toward a column at least one deeper. Only matching pairs pay 16, even across strata. Digging, mismatch and collapse pay nothing. Both depths increase by one so a move after each pair is optional. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** At least 1875 pairs solo or 15000 with workers. Execution 2222 and Farm 496 charge 200 per successful push. With 1 slots, 1875 actions need ≥374800 ticks even granting all workers up front and waiving the last window. Each slot submits once per 200 ticks. Replacing it incurs spawn delay. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=61.695 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

On 2026-12-30, upgraded to **v15 (`0t` Peano `(zc, z, g2)` chain + static `r1bf_0..63` + `SetNode` boolean OR-gates in `sh2/sh3/find_any_r` + inline `db_a` same-cell loop)**: five stacked zero-drift pure-VM wins — (1) `0t` Peano `(zc, z, g2)` eliminates `z -= 1` and `z > 1` in `dcur`/`dae`; (2) static `r1bf_0..63()` + `exec_r1bf_p` replaces `r1bf_scan` (`7,359t → 3,170t`); (3) `SetNode` `if True in {...}:` gating in `sh2`, `sh3` (plus flat `SH3_TAB` freeing `~7,250` native AST nodes and halving `sh3` VM), and `find_any_r`; (4) inline `while True:` loop inside `db_a` with direct static `sh2_a`/`r1bf_a`/`sh3` calls (main loop `12,969t → 8,309t`); (5) safe `if z:` elision on 56 cells in `dcur_a` plus parameterized `init_z(spec)` freeing `~3,800` AST for unrolled `stk_at`/`find_r1stk`. Streamlined verification: Rust fixed seeds `1..8` improved `244.526 → 243.110 s` (**`−1.416 s`, 8/8 sweep**, 0 failures); C# seed 1 improved `242.652 → 241.176 s` (**`−1.476 s`**, identical `1,340,893` API ticks, 0 errors/warnings); native AST `99,955 / 100,000`; C# `--syntax-only` and `generate.py --check` passed. Receipts in `.codex/tests/attack/lb_vm_smash_s7/`. Archived v14 to `history/20261229_v14_sim_4m04.526s.py`.

*(2026-12-29 v14)* **Zero-list `0t` scalar flags + 8-row dirty summary + inline `sh1` inside `db_a` + tightened tail `q=96/128, idle=2`**: replaces the `ready` list, `v_0..255`, and 8-peek scan with 63 `0t` booleans `r1..r63` + 8 row flags `row0..row7`; checks dist-1 `sh1` inline inside `db_a` before `bf_a`; replaces `MOVE_ROUTE` with `RT8 + X1/Y1` (smaller AST `126,385 < 129,455`); and trims dry-field tail pushes (`q5=96, q6=128, idle_lim=2`). Streamlined verification: Rust fixed seeds `1..8` improved `248.997 → 244.526 s` (**`−4.472 s`, 7/8 wins**, 0 warnings; `1..4` `−5.639 s`, 4/4 wins); C# seed 1 improved `248.818 → 242.652 s` (**`−6.166 s`**, `−2.179 s` API + `−3.986 s` VM, 0 errors/warnings); C# `--syntax-only` and `generate.py --check` passed. Receipts in `.codex/tests/attack/lb_mush_single_vnext/`. Archived v13 to `history/20261227_v13_sim_4m10.175s.py`.

*(2026-12-27 v13)* Final-field partial band uncovering (1/2 bands + zero non-final overhead + exact band expansion): retains the 1-based static `db_a` + 0t scalar + 25-dig `S25_64` spine while triggering partial uncovering on the final field by `rem_matches` (`<=24 / <=52` for h5, `<=32 / <=68` for h6), avoiding full 64-cell uncovering and expanding via `expand_b2`/`expand_b3` when exhausted. Against the prior version: Rust fixed `1..20` improved `250.409 → 250.022 s` (**`−0.387 s`**, 95% CI `[−0.632, −0.142] s`), holdout `101..120` improved `250.920 → 250.329 s` (**`−0.591 s`**, 95% CI `[−0.895, −0.286] s`), triggered tail fields save `0.7–1.8 s` each; Rust default random 30/30 runs averaged `252.802 s` (SD `6.049 s`, 0 warnings); C# seed 1 improved `249.454 → 248.818 s` (**`−0.636 s`**, 0 warnings), `micro_audit` 0 HIGH/MEDIUM, `generate.py --check` passed. Archived previous version to `history/20261217_sim_4m10.037s.py`.

On 2026-12-16, switching to a **1-based static inlined execution engine (`db_a`) + pure 0t module-level globals (`c0..c63` / `z0..z63`) + deterministic 25-dig `S25_64` spine** lowered the local native game-random mean to **4:12.943** (`252.943s`, **−41.386s** faster than the prior **4:54.329**). The latest official live full run remains **4:53.783** from 2026-12-13 (Steam **#3**, request `625`, 25 runs, awaiting authorization to refresh), shrinking the local simulation gap to public snapshot `#1` (**3:47.961**) down to 24.982 seconds (+11.0%). [Current Script](../../scripts/lb_mushrooms_single.py) · [Progress Overview](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

- **Minimal 25-dig 64/64 deterministic `S25_64` spine and 5-layer anti-cave-in**: Probes `(0,0)` with `d_rock >= 10` early abort, accepting only 5/6-layer fields; digs 1 extra bottom rock at `(0,0)` on 5-layer fields to prevent neighbor cave-in cascade. Uncovers along the 26-move, 25-mushroom-dig `S25_64` spine (wrapping `(6,7)→(6,0)` on the final step); all 64 relative heights (`Z_H5/Z_H6`) are 100% deterministic, eliminating all `get_pos_z()` calls and seeding `ready` from only the 53 deterministic cut edges.
- **Pure 0t scalar-global engine and static inlined execution**: Exploiting 0t module-global scalar access and 0t static calls in the vanilla interpreter, replaces `c_arr/z_arr` indexing with 128 0t scalars `c0..c63` / `z0..z63` (relative height `bottom==0` + `-2` sentinel). Collapses Steps 1+2 into a single 1-based `db_a(ready)` static executor for direct/reverse/bridge/fusion pushes, converts all static tables to `TupleNode` (1t startup), and embeds pre-bound callable handles in 0t-unpacked tuples `E_k / B_k`.
- **Zero-`buf` in-place 10-peek and free Ring-1 fusion harvest**: Scans the ready stack in place with `O(1)` swap-tail stale removal (with 0t validators `v_0..255()` and `DIST_M1`); after stack exhaustion, harvests `r1_fus` at zero extra probe cost during Ring-1 bridge checks. Regenerate with `python leaderboard/research/generate.py leaderboard/research/lb_mushrooms_single/lb_mushrooms_single.codegen.json` and pass `--check` to verify output. [Template](lb_mushrooms_single.py) · [Generator](mushroom_single_gen.py)

Native simulation used game build `26732695`, 8×8 vanilla leaderboard initial conditions, and the 30,000-mushroom target.

| Validation | Result |
| --- | --- |
| Dev fixed seeds 1–12 | Baseline 291.706s, new 255.902s, 12/12 faster, mean diff −35.803s (best −41.96s, range 247.189–269.759s, wall 1.74s). |
| Holdout fixed seeds 13–36 | Baseline 294.598s, new 256.564s, 24/24 faster, paired mean diff −38.035s (SD 5.486s, SE 1.120s, 95% t-CI [−40.351, −35.718]s, best −46.063s, worst −22.911s). |
| Vanilla game random | 40/40 runs, totaling 10,117.708 game seconds. Mean 252.943s (4:12.943), SD 5.530s, SE 0.874s, standard 95% t-CI [251.174, 254.711]s (±1.769s), range 244.403–268.586s, wall 5.76s. |
| Correctness and syntax | Zero failures, zero warnings, and zero dropped outputs across paired, holdout, and random suites. `micro_audit.py` clean; vanilla syntax and `generate.py --check` passed; vanilla AST ~89,981 / 100,000 nodes. |
| Seed 1 hot spots | Full run 281.075 → 254.862s (−26.21s). API 240.36 → 230.34s (moves 3,118 → 3,007, pushes 2,772 → 2,720, digs 872 → 776, zero `get_pos_z`); interpreter VM 40.72 → 24.52s (−16.20s, `uncover_field` 0.00s, `init_ready` 0.28s, startup 0.28s). |

Per-run receipts, vanilla AST counts, and hot-spot reports are saved in `.codex/tmp/subagent_wave2/mush_single/`.

## Eliminated and Unused Approaches

**2026-12-28** · Reject direct surface screening. Farm 2237–2246 and 2394–2438 insert the surface feature first. World 5042–5063, 5139 and 5473 reserve depth zero and reject overlapping mushrooms. Pretended depth 32 does not change the actual chunk origin. Seeds 1 and 2 went from 248.028 to 301.901 s, +53.873 s, 1.25 s wall. Drop the dependent alternate-cell digging variant. Assuming uniform height h from 3 to 6 and top depth z from 1 to 16−h, each draw costs 200+475 min(z,k) ticks at cutoff k. Add 238h when reached and 475 for height five. Divide by the probability of reaching height five or six to obtain 16387 ticks at k=1 versus 8684 at k=10, before control, travel and lost matches. See .codex/tests/wave3/mushSurface/surface/.

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Zero-Spine wavefront / 1-Row / Cross15 / 5×5–7×7 worlds | 30-seed API 234.34–270.85s (vs. `S25_64` 228.12s) | Low stability-dig coverage inflated travel; smaller worlds suffered `(0,0)` probe amortization | `.codex/tmp/subagent_wave2/mush_single/design.md` |
| Zero-`clear()` vertical dive / hybrid dive at `bottom%16==0` | 10.5 inter-chunk rocks worse than `clear()` 6.25 rocks; hybrid return to `(0,0)` averaged 4 moves (800t) | Net slower across all seeds; rejected | `.codex/tmp/subagent_wave2/mush_single/design.md` |
| Q4 quadrant stacks / stackless scan / `re_arr` cache / `buf`-refill 8-peek | C# 12-seed 286.90s (`v3`), 286.29s (`v4`), 274.45s (`v6`); stackless VM 70–112s | Quadrant walls split d=1 neighbors and cache maintenance cost too much VM; beaten by in-place 10-peek + 0t scalar engine (255.90s) | `.codex/tmp/subagent_wave2/mush_single/design.md` |
| Cave-in-free en-route side-push / unbounded 2-ply scan | 30-seed API 231.02s (+3.24s); unbounded 2-ply oracle API floor 226.89s (−0.89s) | Side-pushes break chains and deterministic heights; 2-ply API ceiling cannot offset VM cost | `.codex/tmp/subagent_wave2/mush_single/design.md` |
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
| 2026-12-12 | Live 4:53.783 (#3, 25 runs, request 625); simulated 4:54.329 (30 runs). | Connected spine, integer ready edges, and precompiled movement and neighbor probing | [20261212_v07_4m53.783s_a5bd9a5.py](history/20261212_v07_4m53.783s_a5bd9a5.py) |
| 2026-12-17 | C# random 40 runs 4:10.037 (`250.037 s`); fixed 1–24 paired −3.558 s | `bda>=2` static Ring-1 intercept + 0t nested tuple counters + zero pop-reappend `be` | [20261217_sim_4m10.037s.py](history/20261217_sim_4m10.037s.py) |
| 2026-12-27 | Rust 40 pairs strictly faster by **−0.387 / −0.591 s** (both CIs < 0); C# seed 1 **`248.818 s`** (−0.636 s); Rust random 30 runs `252.802 s` | Final-field 1/2-band partial uncovering with zero non-final overhead and exact band expansion | [v13](history/20261227_v13_sim_4m10.175s.py) |
| 2026-12-29 | Rust 8 fixed seeds **4:04.526 (244.526 s**, 7/8 wins **−4.472 s**); C# seed 1 **242.652 s** (**−6.166 s**, 0 warnings) | Zero-list `0t` scalar flags + 8-row summary + inline `sh1` in `db_a` + tail `q=96/128, idle=2` (`v14`) | [v14](history/20261229_v14_sim_4m04.526s.py) |
| 2026-12-30 | Rust 1–8 · 243.110 s | Peano + r1bf | [v15](history/20270101_v15_sim_4m03.110s.py) |
| 2027-01-01 | Rust 1–8 · 242.971 s | Packed route functions | [v16](../../scripts/lb_mushrooms_single.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Final-field partial band uncovering is now merged. Origin-bucketed distance-shell dispatch (`cand_a1`) cut C# seed 1 by `−7.093 s` (−24.5k VM, −18.6k API), though list-bucket `while bq:` still cost 9,287 VM ticks and high field-boundary variance hurt Rust seed 2; next explore **0t scalar-slot origin buckets** stacked onto partial band uncovering.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Require 1,875 pairs. Price revealing versus restarting given visible types, depths, push lanes and remaining demand. Compare incremental exposure, cross-layer carry and full clearing. Include the probability and cost of an extra field.
