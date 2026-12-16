# Dynamite · Single-Drone (`lb_dynamite_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

The current version's vanilla random simulation mean is **3:12.301**, **10.073 seconds** faster than the previous version. Relative to the public #1 of **2:10.815**, the simulated gap narrowed from **+54.7%** to **+47.0%**. On 2026-12-16, a live-game full official run achieved **3:12.735**, Steam **#6**, over 38 runs in 45.1 wall-clock seconds (request `652`). Previous account records were **3:15.804** (request `618`) and **3:19.527** (request `571`). [Current Script](../../scripts/lb_dynamite_single.py) · [Public Snapshot](../../status_snapshot.md) · [Progress Overview](../../leaderboard_progress.md)

- **Adjacent safe cells first.** A static direction table prefers stepping inward toward the board interior when multiple 1-step routes exist; at dead ends, it prioritizes safe landings within 2 steps whose overburden is already cleared. Longer moves use an 8×8 wraparound displacement lookup table.
- **Incremental constraint propagation.** Undecided cells are encoded as `1` and known mines as `-16`. Summing the 8 neighbors yields both the unknown-cell count and known-mine count via remainder and quotient. Each unknown cell tracks only its associated active clues, updating those constraints when its state is determined.
- **Exact handling of 1–2 remaining mines.** Each active clue occupies one ternary digit, and each cell stores the clues it participates in. Adding two cells' encodings allows digit-by-digit comparison against remaining mine counts to identify forced mines, safe cells, and lowest-mine-probability guesses. More complex stalled boards continue to use two-sided set-difference and bounded enumeration. Once all mines are known, remaining safe cells are dug directly.
- **Continuous diving.** The drone returns to `(3,3)` and, using the minimum spacing between adjacent layers, blasts through rock layers when the dynamite layer is confirmed to be far away, switching to layer-by-layer digging when close.

### Movement and Interpreter Cost Breakdown

On seed 1, the previous version completed 47 boards. Out of 3,310 steps, roughly 257 were spent finding layers, 2,613 occurred before all mines were known, and 433 were cleanup after all mines were known. Across 12 paired seeds, average movement dropped from `3,493.42` to `3,483.25` steps, saving `0.335` seconds. On the same seed 1, the new script still ran 47 boards and increased movement to 3,340 steps, but reduced native interpreter cost from ~`44.65s` to `40.23s` and digging cost from `17.59s` to `16.34s`. Cost reports and action traces are saved in `.codex/tmp/a-dyn-single/`.

### Local Validation

| Item | Result |
| --- | --- |
| Fixed seeds 1–12 | 12/12 met target and all 12 were faster. Previous `202.585s`, new `194.977s`, mean speedup `7.608s`, 95% paired t-interval `[5.746, 9.470]s`. Wall-clock times `2.26s` and `2.01s` respectively. |
| Additional fixed seeds 13–48 | 36/36 faster, mean speedup `7.525s`, 95% paired t-interval `[6.533, 8.516]s`. |
| Full game random | `game_leaderboard_random`, 38/38 runs, totaling `7,307.421s`, `valid: true`, 0 failures, 0 warnings, 0 dropped outputs. Mean `192.301s`, SD `8.835s`, stopping-rule-adjusted 95% CI `[186.711, 197.890]s`, range `178.637–224.873s`, reported wall-clock `4.02s`. |
| Fixed-count random recheck | 96/96 runs, 0 failures, 0 warnings, 0 dropped outputs. Mean `193.154s`, 95% CI `[191.420, 194.889]s`, upper bound below 1.5× public #1 (`196.223s`). Wall-clock `10.28s`. |
| Native parsing | `--syntax-only` passed; 8,466 AST nodes under leaderboard counting rules. |

`.codex/tmp/a-dyn-single/` stores the pairing report `final-delta.json`, random acceptance `final-random.json`, and threshold recheck `threshold-random.json`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code / Reconstruction Basis |
| --- | --- | --- | --- |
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
| 2026-12-05 | Random sim 3:12.301 (38 runs) | Static short-hop tables and exact deduction for 1–2 remaining mines | Current [lb_dynamite_single.py](../../scripts/lb_dynamite_single.py) |

## Next Optimization Directions

- Complete reading of the `SweeperController` and `Dynamite` C# source confirmed that the full-board minimum movement floor for 8×8 with fixed 9 mines is `46×54 = 2,484` steps (`81.8s`); current seed 1 breaks down into `move 110.15s` (`3,340` steps) + `interp 43.96s` + `dig/use_item 20.62s`. Local table swaps, diving-window tweaks, and skipping interior `0` cells have all been empirically falsified; only a full paradigm rewrite targeting near-Hamiltonian low-backtrack routing (cutting intra-board `fast_move` 888 steps) paired with an ultra-lean bitmask/integer solver (cutting `interp` from `44s` to `<20s`) has headroom to approach `#1 (130.8s)`.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
