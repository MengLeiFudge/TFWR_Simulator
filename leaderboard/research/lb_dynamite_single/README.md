# Dynamite · Single-Drone (`lb_dynamite_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

#### v15 Shared displacement for safe-cell distance and movement

Cache the origin once per decision. Keep vertical pruning and use packed distances for safe cells and guesses. Reuse the existing movement functions.

Rust 1–8 improved from 141.551 to 141.368 s (8/8). Independent seeds 2101–2120 improved from 146.713 to 146.506 s (20/20), saving 0.207 s on average, paired difference 95% CI [-0.2272, -0.1871] s. C# seed 1 finished in 137.093 s with 100076 dynamite. Native nodes: 98754. Changing only the route index saved 0.063 s.

### Proof progress

`lb_dynamite_single` · `Core:c40433ef7f29` · **dynamite ≥ 100,000** · Single drone · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=0.032 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥0.032 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** Up to 9 planned mines. In the standard intact-layer model 16(d+m²) gives at most 2176, requiring 46 layers, or 53 if each loses one surrounded mine at fixed safe count. A loss of 272 exceeds total slack 96. Zero hardness does not cost 200 ticks. Flooding exposes cells without collecting them. Compare early scoring and further enclosure, accounting for failed placement, failures and spending. The live board filters the explosive drill.

Evidence · World 2555–2584,2619–2751,2809–2857 · Core 12340. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Width 4 versus 8.** Start at (1,1), index x+4y. With both mines placed there are 21 layouts and 20 observation classes after reading the protected square. Only {3,13} and {7,12} collide. Cell 11 is safe with distinct counts 0 and 1. Check stock and guard missed placements. A 348-board budget of 14 moves, 15 resets and 100 VM ticks per board costs about 338 seconds before probing and endgame. The route is unverified.

On 500 width-8 layouts with 9 uniform mines outside the center protection, close zero and full constraints and then subset differences. Mean D+K² grows from 97.016 to 111.728. Total cycle cost may grow by less than 15.16%. To beat a conditional 341.18 seconds, width 8 must stay below 185.26 action equivalents per board. This omits travel, inference and scoring overhead.

**Internal comparison (147.514 s simulated reference).** At 111.728 units per map only 80.10 actions fit before truncation. The 341.18 s size-4 assumption cannot establish competitiveness.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L2652,2691,2731,2747,5825](../../../local_simulator/headless/Native/World.cs#L2652) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig enabled, plant disabled · generation inputs DynamiteStratum (2, 32) · [Shared rules](../README.md#resource-board-premises)

The board ratio is 0.135. Exclude the first cell and in-bounds neighbors. Each planned mine gets 100 attempts without duplicates. With f eligible cells of A the independent uniform model gives miss probability (1−f/A)¹⁰⁰. Placement uses the actual set but clearing uses the planned count. Each collected dud pays 16. The official entry excludes the explosive drill.

On 8×8 the plan is nine mines. Placing and enclosing all nine and collecting 55 duds pays 16×(55+81)=2,176. Include eight actual mines with the same 55-dud trigger. Condition possible maps on counts and first dig before comparing one more dig, detonation and descent.

Source lines · World 2553–2578,2604–2652,2691–2751,2809–2857,4134

**Conditional check.** Under full placement and perfect settlement, 46 layers pay 100,096 with 96 spare. Losing one enclosure reduces 81 to 64 and costs 272, exceeding the margin. Condition risk decisions on remaining demand.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). World 2555–2584, 2619–2777, 2809–2857. First contact registers the puzzle. Each safe dig earns 16 and settlement pays 16m² for actual surrounded mines. Subtract spending and count actual entity harvests separately. Residual blocks after blasts preclude assuming one payment per depth. Core 12340 excludes the drill hat. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** World 5042, 5806–5844 and Core 5787–5825 exclude mines at the surface. No starting dynamite or planting. Even instant exposure needs a first covering dig or spawn delay before a worker can score, both ≥200 ticks (Simulation 270, Execution 1917–1946, 2108). Later mines can have zero hardness. Grant all later work for free. This cannot decide the solver. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=0.032 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

On 2026-12-30, upgraded to **v14 (full `0t` tuple AST packing unlocking `peano_dg` + `mark_all_unk_safe` zeroing & branch pruning + `clue_i` subtraction reuse + `sd()` algebraic simplification + tuple-free `pick_best_safe`)**: five stacked zero-drift pure-VM wins — (1) full `0t` tuple unpacking frees `>6,000` native AST nodes so `peano_dg=True` fits at `98,532 < 100,000` AST, removing `av0..63`, `AV_FNS`, and all `av+av+av` sums in `step_*` and `pick_best_safe` (`step_*` `25,106t → 21,397t`); (2) zeroing `w0..63` via `Z8` in `mark_all_unk_safe()` drops `if not all_safe:`, `if rm{nb}:`, and `if sl{nb}:` in `ms_i`/`mm_i`; (3) `s = u{i} - r; if not s:` reuses the subtraction in `clue_i` (`−638t`); (4) `ra + sb > sh` / `rb + sa > sh` simplifies `sd()` (`−500t`); (5) `pick_best_safe` stores `pick_bs` globally to avoid returning a 2-tuple. Streamlined verification: Rust fixed seeds `1..8` improved `142.692 → 141.551 s` (**`−1.141 s`, 8/8 sweep**, 0 failures); C# seed 1 improved `138.350 → 137.243 s` (**`−1.107 s`**, identical `739,105` API ticks, 0 errors/warnings); native AST `98,532 / 100,000`; C# `--syntax-only` and `generate.py --check` passed. Receipts in `.codex/tests/attack/lb_vm_smash_s7/`. Archived v13 to `history/20261229_v13_sim_2m22.692s.py`.

*(2026-12-29 v13)* **`0t` Peano `uc/u + mc/m` counters + `clue_u_first` guard before `measure()` + `opt_bd_md` + `0t` tuple-unpack AST compression**: maintains `0t` Peano unknown/mine counts in `ms_0..63`/`mm_0..63` to eliminate 8-neighbor sums & divmod in `clue_*`, short-circuits fully-known cells via `if u{i}:` before `measure()`, replaces `bd < 9` with `if md:`, and packs repeated 0/1 assignments via `O3/O4/O5/O8/Z8`. Streamlined verification: Rust fixed seeds `1..8` improved `145.716 → 142.692 s` (**`−3.024 s`, 8/8 sweep**, 0 failures); C# seed 1 improved `140.983 → 138.350 s` (**`−2.633 s`**, `goal_reached: true`, 0 errors); C# `--syntax-only` and `generate.py --check` passed. Receipts in `.codex/tests/attack/lb_dyn_single_v13/`. Archived v12 to `history/20261223_v12_sim_2m27.514s.py`.

*(2026-12-23 v12)* Standalone opening-9 static 8-step ring `op_s()` + extracted `0t` `clue_i()` / `dec_rem8()`:

- **v12 Opening-9 Static 8-Step Ring (`enable_open9_ring=True`)**: Extracts `step_i()` post-dig clue logic into `0t` static `clue_i()`, adds 36 per-start `op_s()` rings digging the guaranteed-0 center without `measure()` and walking Warnsdorff-aligned 8 steps (skipping `clue_c()` on 0-outer-neighbor cells) before seamlessly handing off to `step_{r8}()`.
- *(Retained from v11)* **Direct Static Recursive Propagation & Final-Board Fast Exit**: Eliminates `pend`/`drain_pend` via self-disabling `0t` `ms_0..63`, uses `bd`/`jbd` integer sentinels, and exits final boards via `fast_tail9`/`tail_soot`.
- *(Retained from v10)* **Per-cell statically specialized 0t scalar state machine (`step_0..63` / `ms_0..63` / `mm_0..63` / `sub_0..63`)**: Splits all 64 cells' unknown/safe/mine/exposed/watch flags into 0t module-level scalar globals and uses direct 0t static recursion `step_{nb}()` instead of a trampoline loop. Converts all 16 static lookup tables to 1t `TupleNode` literals, replaces `fast_move` with a 64-entry negative-indexed zero-loop table `P_FNS[tx - cx][ty - cy]()`, and removes provably dead `retry_step/ensure_dug` checks from `step_i` based on `World.cs` `0`-cell BFS and `stability=1` orthogonal clearing.
- **`0t` Peano tuple-chain counters and in-place swap-pop reverse `run_sub`**: Uses nested `PyTuple` chains (`dec55/dec8/dec9`) for 0t unpacking decrements (`rem_safe, _ = rem_safe`, monotonic row counters `ra/rs`) in place of `-= 1`. On stalls, runs zero-copy in-place swap-pop reverse scanning over `active` (newest clues first, instant return on progress, `O(1)` dead-clue removal) while keeping `eager = off` to prevent VM bloat.
- **Adaptive 3-row blast descent and in-board rock control**: Uses `.NET System.Random` stratum spacing bands (`rk = (-ref_z) % 16`) in 36-element zero-padded `dive_lo/mid/hi` tables with chain-blast re-anchoring; pairs `box16` opening, `unex_pen = 10`, `unex_p_pen = 0.08`, full 8-neighbor `0`-cell exposure, and `cd_cw` clockwise perimeter + diagonal-first `j2_first`. Regenerate with `python leaderboard/research/generate.py leaderboard/research/lb_dynamite_single/lb_dynamite_single.codegen.json` and pass `--check` to verify output. [Generator](dynamite_single_gen.py) · [Recipe](lb_dynamite_single.codegen.json)

### Movement and Interpreter Cost Breakdown

On seed 1, total time dropped from `175.46s` to **`145.100s`** (46 boards, `-30.36s`): moves `3,340 → 3,097` (`110.15 → 101.96s`), digging `16.34 → 14.03s` (plus `use_item` `5.89s`), and native interpreter VM fell nearly in half from **`40.23s` to `21.89s`** (`step_*` `8.62s`, `lb_dynamite_single` `2.21s`, `pick_best_safe` `1.64s`, `sub_*` `1.19s`). Cost reports are stored in `.codex/tmp/subagent_wave2/dyn_single/`.

### Local Validation

| Item | Result |
| --- | --- |
| Dev fixed seeds 1–12 | 12/12 met target and 12/12 faster. Baseline `194.977s`, new `150.601s`, mean diff `−44.376s` (best `−63.0s`, wall `2.26s`). |
| Holdout fixed seeds 13–36 | 24/24 faster. Baseline `192.378s`, new `149.634s`, paired mean diff **`−42.744s`** (SD `7.091s`, SE `1.447s`, 95% t-CI `[−45.738, −39.749]s`, best `−62.195s`, worst `−31.461s`). |
| Vanilla game random | `game_leaderboard_random`, 48/48 runs, totaling `7,240.908s`, `valid: true`, 0 failures, 0 warnings, 0 dropped outputs. Mean **`150.852s` (2:30.852)**, SD `4.797s`, SE `0.692s`, standard 95% t-CI `[149.459, 152.245]s` (`±1.393s`), range `140.225–163.725s`, wall `10.29s`. |
| Native parsing & audit | `--syntax-only` and `generate.py --check` passed; `micro_audit.py` 0 warnings; vanilla AST ~`93,495 / 100,000` nodes. |

`.codex/tmp/subagent_wave2/dyn_single/` stores the 36-seed pairing, `v10_rand48.json`, and `v10_s1_hs.json`.

## Eliminated and Unused Approaches

**2026-12-28** · Check 2×2 U-shaped continuations using known safe exits only. Edge, inner-ring and central variants added 0.349, 0.443 and 6.964 s to 145.206 s on Rust seeds 1–2. Screens took 1.25, 0.94 and 0.92 wall seconds. The central version also changed the direction sentinel. Later visits do not establish earlier safety, and a net reduction of 110 moves remains unproven. See `.codex/tests/wave4/bombExit/paired.csv`.

**2026-12-28** · World 2691–2699 and 2731–2747 check for unrevealed safe neighbors separately for each mine. Locating all mines does not guarantee the full square bonus on early settlement. Even skipping three safe stops while retaining the nine-mine reward saves 600 ticks against about 475 for soot, leaving 125 ticks at a loss of 48 dynamite. Replacing that output at the earlier seed 1 average of about 137 ticks per 16 dynamite costs more. Changing the corner opening exit still needs to cover later travel along both edges. Untested.

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code / Reconstruction Basis |
| --- | --- | --- | --- |
| Skipping provable interior 0 cells + in-place `dig(soot)` after boxing all 9 mines (`v4`) | C# 12-seed `172.331s` (`+9.89s` slower than `v3` `162.441s`) | `dig(soot)` costs `475t` and chain-blast left shallow rock (+42 dive digs = `+5.81s`); skipping zeros added `+3` boards and `+10.75s` VM | `.codex/tmp/subagent_wave2/dyn_single/dyn_single_v4.py` |
| `bs >= 3` / `bs >= 10` eager pre-deduction and `run_sub_local` (`v7`/`v9`) | 36-seed paired `v9` slower by `+1.16s` (holdout 7/24); 1,500-board `bs>=10` alone slower by `+0.44s` | Extra `sub_*`/`run_sub`/`dfs` VM exceeded occasional step savings; keep `eager = off` | `.codex/tmp/subagent_wave2/dyn_single/dyn_single_v9.py` |
| Removing `rc0..7` row counts (`v6`) and `nocorner1` ortho-only exposure (`v7`) | Removing `rc` raised `pick_best_safe` by `+2.24s`; `nocorner1` raised `dig_to_depth` by `+2.51s` | Restoring 0t dual-tuple row counts `ra/rs` and `box16` full 8-neighbor exposure lowered both mean and variance | `.codex/tmp/subagent_wave2/dyn_single/dyn_single_v6.py`, `v7.py` |
| Dynamic routing, snake routing, and pre-scheduled edge hugging | Dynamic routing by adjacent safe-cell degree averaged `7.878s` slower on seeds 1–12; static inward preference averaged `5.014s` faster. | Dynamic routing queries multiple safe cells at every landing; modest step savings did not pay back interpreter cost. | `.codex/tests/a-dyn-single/make_route.py`, `make_order.py` |
| Blasting at the nearer center cell on each board | Combined with the same deduction logic, averaged `13.036s` faster on the first 12 seeds and `6.864s` faster on the next 36 seeds. The adopted fixed start averaged `7.525s` faster on the latter 36 seeds. | Start position alters the opening safe zone and subsequent random boards; the fixed start delivered more consistent net gain across both seed blocks. | `.codex/tests/a-dyn-single/few_compact.py`, `few_compact_plain.py` |
| Adding adjacent-cell `measure` | Full run 391.166 s | Zero-expansion only clears overburden; unopened mine layers cannot yield extra soot numbers | [20261108_rejected_dynamite_sensors_v1.py](history/20261108_rejected_dynamite_sensors_v1.py) |
| Skipping interior logical 0 cells (including `v21` digging only mine-adjacent cells once all mines are known) | Legacy 396.117 s; new `v21` seeds 1..6 mean 229.774 s (vs. baseline 203.504 s) | On 8×8, 16 dynamite per cell is 0.74% of a board; skipping 0 cells breaks contiguous 1-step paths and increases board count and soot-settlement overhead | [20261108_rejected_dynamite_interior_v1.py](history/20261108_rejected_dynamite_interior_v1.py); `v21` built on `v20` by skipping 0 cells whose neighbors are all cleared and digging soot in place at the end |
| Changing only adjacent visit order (including snake / reverse `WSEN` / `ENWS` / `(0,0)` start) | Legacy 348.072 s; new snake `v23a` 210.07s, `(0,0)` start 217.37s, `ENWS` 215.00s | `(0,0)` guarantees only 4 safe cells vs. 9 for an interior 3×3; `S->W->E->N` with a near-corner start naturally forms a low-jump sweep | [20261108_rejected_dynamite_routes_v1.py](history/20261108_rejected_dynamite_routes_v1.py); reconstructible by modifying start position or `o0..o3` order in current version |
| Removing `exposed` and checking `get_pos_z` per cell (`v22a`) | Seeds 1..6 mean 205.780 s (`+2.28s` slower) | Lost the `+5` avoidance penalty for unexposed overburden cells, jumping prematurely into buried cells and causing extra rock digging | Reconstructible from `v20` by deleting `exposed[]` and looping `get_pos_z() > depth` before each `dig()` |
| Direct `use_item` on deep-buried cells of an active board (`v26a`) | Seeds 1..6 mean 220.117 s | Blast wave propagated down adjacent opened shafts (air hardness 0), prematurely detonating the active board | Reconstructible from `v25d` by calling `use_item(Items.Dynamite)` on an active board when `z - depth >= 8` |
| Shallow `clear()` + 1–2 surface-blast rerolls (`v28b/v28c`) | 16-seed mean 210.584 s (2-blast timed out / slow) | Discarded shallow 1–4 layer boards while still needing per-board `clear()`, inferior to continuous blasting descent | Reconstructible from `v28a` by surface-blasting after each `clear()` to check `z == -4/-8` |
| Batch/parallel planning and regional wrapping | ~2,692 / 4,133 s; regional wrapping showed no gain | Single-drone scheduling and full-board reconstruction cost outweighed local continuous solving | [20261106_rejected_dynamite_parallel_plan.py](history/20261106_rejected_dynamite_parallel_plan.py) |
| Legacy subset enumeration and guess solver | Legacy official 880.591 s, initial 1,437.266 s | Lacked incremental state and pruning; enumeration and prep costs were too high | [Legacy Archive](history/) (see version table for multiple branches) |
| From-scratch lazy `clues` solver rewrite (`lazy_edge` / `lazy_snake`) | 2 seeds `238.7s ~ 267.5s` (`+48s ~ +77s` slower) | Full `clues` rescans at dead ends repeatedly recomputed 8-neighbor sums, pushing `interp` from `40.2s` to `60.6s`, worse than current incremental `watch` | `.codex/tmp/dyn-single-v3/screen2/` |
| Exploiting `0`-flood `z==depth` to skip interior `0` cells + digging `soot` to blast once mine-neighbors finish | Changing only closing `soot` slowed seed 1 by `+4.55s` (`180.0s`); skipping interior `0` cells has a theoretical movement floor of `2,480` steps vs. `2,484` full-board, and prototype `proto_v4` ran `313.0s` | Skipping ~19.8 non-mine-adjacent cells raised yield per cell but increased total boards from `46` to `52` and broke 1-step contiguous paths; also `dig()` triggers 4-neighbor rock collapse that exposes mines, requiring sensing before `dig()` | `.codex/tmp/l1-pyr-dyn/proto_v2_soot_only.py`, `proto_v4.py` |
| Replacing static `step_order` (snake / outward / 1-step toroidal wrap) and diving on 16-layer chunk boundaries | Seeds 1–4: snake `203.4s`, non-wrapping snake `198.1s`, outward `195.1s`, toroidal-cohesive `197.9s` (vs. baseline `191.8s`); seeds 1–8: `cdive_{-6..10}` `201.4s ~ 256.4s`, `dz` windows `192.5s ~ 234.0s` (vs. baseline `192.5s`) | Current `(3,3)` blast start and `dz <= 5 or 12 <= dz <= 20` are already at a local optimum between preventing accidental blasts and minimizing rock digs; without a global 0-flood map, snake/toroidal orders add backtracking steps | `.codex/tmp/l1-pyr-dyn/route_*.py`, `cdive_*.py`, `dz_*.py` |

## Historical Official Versions

The table below is ordered by first commit date, with archived source code from each release. Full-run notes preserve the original reporting basis; early records with only filename timestamps and no category specified are labeled "version note" and are not treated as official local benchmarks.

| Date | Result (Live / Simulated / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 1437.266 s (build 26462009, 6 official full runs; request 351). | Established official live-game baselines for the remaining ten underground leaderboards | [20261106_v01_23m57.266s_6702ac6a.py](history/20261106_v01_23m57.266s_6702ac6a.py) |
| 2026-11-06 | 1266.656 s (build 26462009, 6 official full runs; request 381). | Reused same-board solver state in single-drone dynamite and logged full re-verification | [20261106_v02_21m06.656s_4948b8b1.py](history/20261106_v02_21m06.656s_4948b8b1.py) |
| 2026-11-07 | 880.591 s (build 26462009, 9 official full runs; request 407). | On-demand overburden preparation for opening cells in single-drone dynamite | [20261107_v03_14m40.591s_b4936193.py](history/20261107_v03_14m40.591s_b4936193.py) |
| 2026-11-08 | 354.964 s (local original-target 3-seed mean; incremental solver version not live-verified). | Ported high-efficiency underground structures and recorded simulation evidence | [20261108_v04_5m54.964s_feca66ac.py](history/20261108_v04_5m54.964s_feca66ac.py) |
| 2026-11-09 | Not obtained (cached constraints, nearest-cell opening, and in-place settlement; passed local original target). | Cached minesweeper constraints and settled in place to reduce single-drone dynamite time | [20261109_v05_397be014.py](history/20261109_v05_397be014.py) |
| 2026-11-09 | 4:20.318 (#9, 2026-11-16 request541 28 official full runs; local 3-seed sim 4:18.986). | Aligned game multiplication types and fixed initialization; settled soot in place on stalls instead of guessing | [20261109_v06_4m20.318s_0cd0f82.py](history/20261109_v06_4m20.318s_0cd0f82.py) |
| 2026-11-25 | Live 3:19.527 (#6, 37 runs, request 571), random sim 3:22.374 (36 runs) | Continuous blasting descent and fast cleanup once all mines are known | [20261125_v07_3m19.527s_f5b8efcd.py](history/20261125_v07_3m19.527s_f5b8efcd.py) |
| 2026-12-05 | Live 3:12.735 (#6, 38 runs, request 652); random sim 3:12.301 (38 runs) | Static short-hop tables and exact deduction for 1–2 remaining mines | [20261205_v08_3m12.735s_c64f64d.py](history/20261205_v08_3m12.735s_c64f64d.py) |
| 2026-12-16 | Random sim 2:30.852 (48 runs, 95% CI ±1.393s); holdout 24-seed paired −42.744s (24/24 faster) | Per-cell statically specialized 0t scalar state machine + 0t Peano tuple counters + adaptive 3-row blast descent + in-place swap-pop reverse `run_sub` | [v10](history/20261216_v10_sim_2m30.852s_bebecb0.py) |
| 2026-12-23 | Rust random 49/49 **2:27.514 (147.514 s)**; 40 seeds 29/40 wins −2.923 s | Opening-9 static 8-step ring `op_s()` + `0t` `clue_i()` / `dec_rem8()` (`v12`) | [v12](history/20261223_v12_sim_2m27.514s.py) |
| 2026-12-29 | Rust 8 fixed seeds **2:22.692 (142.692 s**, 8/8 sweep **−3.024 s**); C# seed 1 **138.350 s** (**−2.633 s**, 0 errors) | `0t` Peano `uc/u + mc/m` + `clue_u_first` + `opt_bd_md` + `0t` AST compression (`v13`) | [v13](history/20261229_v13_sim_2m22.692s.py) |
| 2026-12-30 | Rust 1–8 · 141.551 s | Peano + clue_u_first | [v14](history/20270101_v14_sim_2m21.551s.py) |
| 2027-01-01 | Rust 1–8 · 141.368 s | Shared displacement for safe-cell distance and movement | [v15](../../scripts/lb_dynamite_single.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- VM is now down from `44s` to `21.89s` and `dig+use_item` down to `19.92s`; the largest remaining component is movement at `101.96s` (`3,097` steps, ~613 steps / `20.2s` above the 46-board 54-step Hamiltonian floor). Further breakthroughs require a low-VM near-Hamiltonian routing paradigm cutting cross-board jumps below `2,800` steps; current version is ready for authorized live benchmark submission to replace the `3:12.735` record.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

Value clearing, triggering settlement and restarting conditional on clues, mine count and frontier constraints. Weight layouts without replacement and with the first-dig exclusion zone. Hidden cells are dependent.
