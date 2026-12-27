# Mushrooms · Multi-Drone (`lb_mushrooms`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_mushrooms` · `Core:c40433ef7f29` · **mushroom ≥ 240,000** · No single-drone restriction · Full unlocks · Starting stock power=1000000000

**v14 passed local L3.** T=73.300 s, L=15.407 s, ε=0.001 s. U and Δ remain open.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥15.407 s |
| L0.3 | Proved | T=73.300 [Routes](#independent-route-comparison) [v14](#v14-shared-entry-shafts) |
| L1 | Proved | [v14](#v14-shared-entry-shafts) Shaft budget |
| L2 | Proved | [v14](#v14-shared-entry-shafts) 2/2 + 8/8 |
| L3 | Proved | [v14](#v14-shared-entry-shafts) 39/40 + 30/30 + 30/30 |
| L4 | Open | Live run pending authorization |

**Premise review · open.** At 16 per pair at least 15000 pushes consume 30000 blocks. The ideal average is 468.75 pushes per worker. A match advances the source by one and the destination by −1+2. The depth gap survives. Compare stationary four-neighbor pushes and cross-layer transfers without charging one move per pair.

Evidence · Farm 446–496 · World 1720–1725,1844–1876. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Independent shafts versus four directions.** Checkerboard each 4×8 zone and use internal edges only. Sixteen fixed edges average 16/6 matches under fresh independent colors. Approximating prior survival per endpoint by q=5/6 gives (14+14q²+12q⁴+12q⁶)/6≈5.59 pairs across four passes. Depth and contention can break this estimate. Alternatively use 32 shafts, repeating on the same arm, with 24 quotas of 469 and eight of 468. At 4128 overhead ticks per segment, 1.75 pairs and 200 ticks per push, the slow quota needs about 197.55 s. At 5.59 pairs a sweep must cost under about 13186 non-push ticks per zone round. Check cascading collapse, barriers and the final deficit (Farm 1854–1923, World 1844–1876).

**Internal comparison (73.847 s simulated reference).** After pushing, only 757.05 overhead ticks remain per pair. Reject the 2359-tick model and share shallow exposure across columns.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L1720,1822,1844,1872,5469](../../../local_simulator/headless/Native/World.cs#L1720) · [Farm.cs L446](../../../local_simulator/headless/Native/Farm.cs#L446) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig enabled, plant disabled · generation inputs MushroomFeature (2, 32) · [Shared rules](../README.md#resource-board-premises)

Consecutive types differ vertically within a generated stratum. A wrapped push requires the destination at least one deeper. Matching the block below pays 16 and clears both. Observe newly exposed types without assuming independence.

15,000 pairs require 30,000 blocks. Direct edges by legal push and include source, destination and lower block in conflicts. Recheck the second edge after a competing push changes depth. Compare shared border pairs and independent clearing.

Source lines · Farm 446–495 · World 1822–1876,5470–5506

**Conditional check.** A maximum six-layer stratum holds 6,144 blocks. Four leave 5,424 missing. Five leave only 720 blocks spare. Exceeding that loss through digging, collapse or unmatched blocks forces a sixth source.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). World 1720, 1844–1892, 5469–5510 and Farm 446–496. Colors are drawn on generation. Push toward a column at least one deeper. Only matching pairs pay 16, even across strata. Digging, mismatch and collapse pay nothing. Both depths increase by one so a move after each pair is optional. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** At least 1875 pairs solo or 15000 with workers. Execution 2222 and Farm 496 charge 200 per successful push. With 32 slots, 15000 actions need ≥93600 ticks even granting all workers up front and waiving the last window. Each slot submits once per 200 ticks. Replacing it incurs spawn delay. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=15.407 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

#### v14 Shared entry shafts

**Decision and scope.** Each match pays 16, so 240,000 needs 15,000 matches. Keep the six-layer, seven-field pacing and dual spines. Eight fields previously added 0.292 s on development and saved 0.047 s on holdout. Boundary recovery tied on three pairs. Share only the cover shaft. The template launch_pair and generator shared_entries leave the origin and (5,0) independent. The 5×6, 6×5, 5×7 and 6×6 blocks form 5, 4, 4 and 2 pairs with minimum depths 3, 3, 5 and 6. Use independent entries on shallow fields. A digs even remaining depths and breaks the first mushroom. B digs odd depths and steps back across the seam after the cave-in. Both reread depth and fall back to normal uncovering after 2.02 and 2 s respectively. Each works locally within the 32-drone limit. Probe again on a shortfall and allow thinner fields at 21,000 remaining or less. Check actual stock before finishing. See Farm 1854–1871 and World 1844–1892, 5241–5278. Retries have no deterministic cap.

**Budget and review.** Astra, 2026-12-28. At 475 ticks per rock layer and 200 per move, subtract 4, 4, 8 or 10 extra moves per pair. Seven fields save an estimated 7×(9×0.301+4×0.194+2×0.148)/32≈0.828 s. Allow 0.28 s for synchronization, setup, order and tail effects. From 73.847 s this gives T=73.30 s. Halving move, VM or both in four baseline seeds saved 14.75, 4.05 and 18.86 s respectively. None enters this budget. In C# seed 1 the seventh field’s main partner launched at 63.022 instead of 63.350 s and the remaining time fell from 10.077 to 9.753 s. Digs fell from 4,203 to 3,802 and moves rose from 28,420 to 28,798 with 532 spawns each. API cost fell 122,163 ticks and VM cost rose 3,237. Time fell from 73.427 to 72.775 s with 240,000 credited in 100.057 wall seconds. The branch function flagged by the audit was defined only 52 times. Parity and deadline guards prevent extra digs. The top fifteen interpreter lines below cover existing matching, validation and routing. Native syntax and node limits passed along with 478 layout, timing and fallback checks.

**Local validation.** Candidate 26607af5d062 saved 0.597 s on two pairs and 0.578 s on eight with eight wins in 2.66 wall seconds. Rust 1–20 took 73.884→73.255 s with 19 wins and a paired 95% interval of [−0.819,−0.441]. Seeds 101–120 took 73.941→73.251 s with 20 wins and [−0.845,−0.534]. Default random sampling averaged 72.906 s over 30 runs. Another 30 averaged 73.605 s and missed the target. Wall times were 3.42 and 2.73 s. All 60 averaged 73.256 s, SD 1.659, approximate 95% interval [72.827,73.684]. Both paired means, the default and the pooled point estimate met the forecast. The interval crosses T. No failures, warnings or dropped output. See `.codex/tests/wave3/{mushShare/v1,mushCheck/l3}/`.

Candidate line and interpreter ticks · `453=29788, 472=22666, 474=15936, 454=14839, 553=13126, 469=11333, 470=11333, 564=10179, 498=8554, 473=7968, 519=7905, 486=7280, 461=7086, 496=7086, 491=6730`

#### v13

On 2026-12-25, upgrading to **interior-gravity high-z idle stacking (`T42_ADJ` weighted `w=1.2` + interior-sink `stk42` + `z>=4` priority) + Ring-2/3 `bf` match recovery (`T42_BFR` / `exec_bf_at`) + `z>=1` empty-column fusion + horizontal 12-dig `5×6` uncover + strict `K=7` yield gating (`v13`)** lowered the Rust unbiased random mean across **80/80 runs** to **1:13.847** (`73.847s ± 0.399s`, SD `1.792s`, 95% CI `[1:13.448, 1:14.246]`, min **`1:09.796`** sub-1:10, 0 failures, 0 warnings, **`−2.690s`** vs prior `1:16.537`). Fixed-seed pairing won **40/40** (Rust dev20 **`1:13.885`**, **`−2.805s`** 95% CI `[−3.106, −2.505]s` 20/20; holdout20 **`1:13.941`**, **`−2.813s`** 95% CI `[−3.251, −2.375]s` 20/20); native C# 4-seed averaged **`1:13.577`** (`73.427 / 75.001 / 74.025 / 71.856s`, **`−2.889s`** vs `1:16.466`, 0 failures, 0 warnings); estimated native AST is **`~88,063 / 100,000`** (smaller than prior `89,382`), with `--syntax-only`, `generate.py --check`, and `micro_audit` (0 warnings) passing cleanly. [Current Script](../../scripts/lb_mushrooms.py) · [Progress Overview](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

- **Key breakthroughs (`−2.69s` to `−2.89s`)**:
  1. **Interior-gravity high-z stacking (`−1.70s` + `−0.30s`)**: Replaces raster `scan_cur` with distance-and-interior-weighted `T42_ADJ[cur]` (`w=1.2`), orders `stk42` sinks toward degree-4 interior hubs, returns `z{a}` so Step 5 prioritizes `z >= 4` (then `3`, `2`) interior stacks, and removes the 1-shot cap on local `bda >= 2` gamble stacks (`pk_init = 3`).
  2. **Ring-2/3 `bf` match recovery & `z >= 1` empty-column fusion (`−0.70s`)**: After local `stk_fn[cur]()` misses with empty `ready`/`r1bf`, scans `T42_BFR[cur]` (distance 2–3) for guaranteed `bf42` bridge/fusion matches via `exec_bf_at`, slashing blind stack pushes; relaxes `db42`/`r1bf42` from `z > 1` to `if z:` so late-game `z == 1` mushrooms fuse across `z == 0` empty columns.
  3. **Horizontal 12-dig `5×6` uncover + strict `K = 7` yield gate (`−0.35s`)**: Rotates all 12 `5×6` blocks to horizontal dual-spines (`r0=1, r1=4`, cutting uncover from 13 digs/12 moves to 12 digs/11 moves) and deduplicates shared column-2 reads on `5×7`; improved late-field efficiency unlocks strict **`K = 7`** (`~34,286` mush/field, `idle_cap = 48`), saving an entire field of probing, commuting, and uncovering.

*(Prior baseline: 2026-12-23 `v12+` Rust random 95-run `1:16.537`, C# 4-seed `1:16.466`, archived in `history/20261225_prev_sim_1m16.537s.py`.)*

- **Recycled 16→32 Zero-Waste Domino Jackhammer (`probe_h6_recycled` + `launch_pair`)**: Strictly selects `H == 6` fields (~`0.18s` per field reject); all 16 jackhammer drones stay alive upon confirming `H == 6` and each spawns 1 partner (`16+16=32`), matching departure time to toroidal commute distance.
- **Full-Field Near-Square Tiling `Tiling C` (`12×(6×5/6) + 20×(5×6/7)`) & Dual-Spine Bridge Uncovering**: Horizontal 12-dig spines on `5×6` and vertical spines (with column-2 read dedup) on `5×7 / 6×5 / 6×6` clear 100% of all 1,024 rock tiles cleanly.
- **Unified `6×7` (42-Cell) `0t` Module-Scalar Engine**: Embeds all four shapes into `BOT, c0..c41, z0..z41` pure `0t` scalar globals with 6-tuple `ready`, 6-tuple `stk` (carrying `z{a}`), `fp()` Ring-2 delayed-cave-in self-healing, and `idle >= 48` safety valve.
- Regenerate via `python leaderboard/research/generate.py leaderboard/research/lb_mushrooms/lb_mushrooms.codegen.json` and verify with `--check`. [Template](lb_mushrooms.py) · [Generator](mushroom_multi_gen.py)

Native simulation used game build `26732695`, 32×32 vanilla leaderboard initial conditions, 32 drones, and the 240,000-mushroom target.

| Validation | Result |
| --- | --- |
| Rust dev paired (seeds 1–20) | Baseline `76.690s`, new **`73.885s`** (`1:13.885`, SD `1.327s`, range `71.789–76.270s`), **20/20 faster**, mean diff **`−2.805s`**, 95% t-CI **`[−3.106, −2.505]s`** (best `−4.373s`, worst `−1.804s`). |
| Rust holdout paired (seeds 101–120) | Baseline `76.753s`, new **`73.941s`** (`1:13.941`, SD `1.164s`, range `72.202–76.493s`), **20/20 faster**, mean diff **`−2.813s`**, 95% t-CI **`[−3.251, −2.375]s`** (best `−4.916s`, worst `−0.709s`). |
| Rust vanilla random (`game_leaderboard_random`) | **80/80 runs**, mean **`73.847s`** (**`1:13.847`**), SD `1.792s`, 95% t-CI **`[73.448, 74.246]s`** (`±0.399s`), range **`69.796–77.248s`**, 0 failures, 0 warnings. |
| Native C# parity (seeds 1–4) | Mean **`73.577s`** (`1:13.577`: seed 1 `73.427s` vs baseline `76.147s` `−2.720s`, seed 2 `75.001s`, seed 3 `74.025s`, seed 4 `71.856s`), 4/4 pass, 0 failures, 0 warnings. |
| Syntax, audit & AST | Passed `--syntax-only`, `generate.py --check`, and `micro_audit.py` (0 HIGH/MED/LOW); est. native AST **`~88,063 / 100,000`** (`18,364` lines, `−421` lines vs prior). |

L1 hotspot profiles and round receipts are stored in `.codex/tmp/lb_mushrooms_dec25/`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Recycled 16-drone probe accepting `H == 5` (all or shallow `top_d <= 2..6`) | Rust 6-seed `76.73–78.18s` (`+0.70` to `+2.16s` slower than `H == 6`) | Halved probe rolls (`−1.2–1.3s`), but 5-layer `p+m` degradation overwhelmed probe savings | `.codex/tmp/lb_mushrooms_dec25/cand_H56_*.py` |
| Trimming `5×7 → 5×6` into a 36-cell `6×6` engine (984 cells) & inlining `0t r1d` | 36-cell `+0.40s` slower; adding `r1d` `+1.11` to `+1.47s` slower | Dropping 40 cells raised late-field grind; 12 `r1d` checks inflated `db` VM cost | `.codex/tmp/lb_mushrooms_dec25/cand_E1*.py`, `cand_E2*.py` |
| Deferring `bf42` fusion/bridge into strict cost ladder; `stk42` `max z_b` peak stacking | Deferring fusion `+1.03s`, all `bf42` `+0.51s`; `max z_b` `+6.04s` | Immediate local `bf42` refreshes local chains; `max z_b` buries tall columns | `.codex/tmp/lb_mushrooms_dec25/cand_D3*.py`, `cand_H4a*.py` |
| Inlining `direct_loop` in `db42` / toroidal shift of `Tiling C` / `bda >= 1` intercept | `+2.10s`, `+4.59s`, `+1.27..+2.91s` slower respectively | Loop flags inflated hot-path VM; shift broke `(0,0)` zero-rock adjacency; `dist=2` ready beats 4–5 act `r1bf` | `.codex/tmp/lb_mushrooms_dec25/cand_G11*.py`, `cand_G12*.py` |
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
| 2026-12-16 | Random sim **1:17.782** (16 runs, SD `2.039s`, 95% CI `[76.696, 78.868]s`); 6-seed holdout `−32.976s` (6/6, beating public `#1 1:20.684` by `2.90s`). | Near-square `Tiling C` + dual-spine bridge uncover + recycled 16→32 Domino Jackhammer + unified `6×7` `0t` scalar engine + strict `K=8` live yield gate (`v12`). | [20261222_prev_sim_1m17.782s.py](history/20261222_prev_sim_1m17.782s.py) |
| 2026-12-23 | Rust random **1:16.537** (95 runs, ±0.347s); native C# 4-seed **1:16.466**; live **1:16.841**. | Lean do-while uncover + 3 specialized loops + 4-peek + top-level immutable `T42_*` tables + zero `def_in_branch` (`v12+`). | [20261225_prev_sim_1m16.537s.py](history/20261225_prev_sim_1m16.537s.py) |
| 2026-12-25 | Rust random **1:13.847** (80 runs, ±0.399s, min `1:09.796`); Dev20/Holdout20 **40/40 win** (`−2.805s / −2.813s`); native C# 4-seed **1:13.577** (`−2.889s`). | Interior-gravity high-z stacking (`T42_ADJ w=1.2` + interior-sink `stk42` + `z>=4` priority) + Ring-2/3 `bf` recovery + `z>=1` empty-column fusion + horizontal 12-dig `5×6` uncover + strict `K=7` yield gate (`v13`). | [v13](history/20261225_v13_sim_1m13.847s.py) |
| 2026-12-28 | Rust 30 + 30 · 73.256 s | Shared entry shafts | [v14](../../scripts/lb_mushrooms.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Offline oracle analysis shows a global min-cost `p+m` floor of `~2.98–3.00` on `5×6 / 6×6` blocks at 61% yield; `v13` (`1:13.85` Rust random, `1:09.80` best run, `1:13.58` C# 4-seed) approaches this family's ceiling. Breaking `< 1:10` consistently will likely require cutting the `~4.0s` `spawn_drone` probe critical path or discovering a zero-rescan cross-block cooperation paradigm.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.

</details>

## Next Optimization Directions

Live testing awaits authorization. Compare the following layouts independently.

Require 15,000 pairs. Compare variable teams, cross-border matches and independent digging. Label each edge with observer, push direction and occupancy interval. Bound concurrency and construct a decentralized policy.
