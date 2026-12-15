# Dynamite · Multi-Drone (`lb_dynamite`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

The current version uses in-place adjacent-tile handoff, achieving a local random simulation mean of **7:31.260**. On 2026-12-10, a live-game full official run achieved **7:32.660**, Steam **#2**, over 16 runs in 870.769 wall-clock seconds (request `619`). The previous account record was **7:55.942** (request `579`). [Current Script](../../scripts/lb_dynamite.py) · [Public Snapshot](../../status_snapshot.md) · [Progress Overview](../../leaderboard_progress.md)

- **In-place adjacent-tile dispatch.** The coordinator divides the 32×32 board into 64 tiles of 4×4 and reserves one adjacent tile for selected safe tasks. After finishing its first tile, if a worker obtains usable safe cells or clues for the neighboring tile, it spawns a child drone from its current position and returns both the first tile's results and the child handle to the coordinator. When drone slots are full, the original worker continues scanning the neighbor. Reservation flags persist until the corresponding task is collected, guaranteeing at most one worker digs in any tile at a time.
- **Asynchronous clue merging.** The coordinator collects finished workers with `has_finished()`, merges facts monotonically, and wakes neighboring tiles separately via safe-cell and soot-clue queues. Workers prioritize opening known safe cells in their tile, scanning the 2-cell-wide border and running set-difference deduction only when out of direct targets.
- **Diving and settlement.** Based on depth spacing between adjacent dynamite layers, the coordinator blasts continuously through rock layers and calls `clear()` once every 12 boards. Workers check height before every dig and skip known safe cells buried under more than 30 layers of overburden. Once safe-cell gains on a board reach 13,840 dynamite, the coordinator stops new dispatches, collects in-flight workers, and digs soot to settle. When the board stalls, it settles according to remaining margin or advances via global set-difference and lowest-mine-probability guessing.

### First-Board Diagnostics

The first board of seed 1 in the previous version was broken down with `--hot-spots` and action traces. Workers moved 2,421 steps, comprising 837 steps for first tile entry, 608 steps for tile re-entry, and 976 intra-tile steps. Coordinator dispatch, polling, and merging took 32,803, 22,136, and 17,336 ticks respectively, or roughly 5.40, 3.64, and 2.85 seconds. Sampled every 8 dispatches, the ready-unassigned queue averaged 1.05 tiles across 37 samples, peaking at 10 tiles. Earlier full-run hot-spot logs showed an average of only 9.95 drones doing productive work.

Both the old and new versions settled 301,312 dynamite on board 1. In-place handoff reduced worker movement to 1,924 steps and lowered coordinator dispatches from 135 to 92, with another 33 dispatched in place by workers. Raw traces and cost reports are saved in `.codex/tmp/s-dynamite/`.

### Local Validation

| Item | Result |
| --- | --- |
| Fixed seeds 1–6 | Previous `473.476s`, current `449.425s`, winning all 6 runs. Mean difference (candidate minus baseline) `−24.050s`, 95% paired t-interval `[−30.382, −17.719]s`. Wall-clock times `146.85s` and `177.11s` respectively. |
| Full game random | `game_leaderboard_random`, 17/17 runs, totaling `7,671.414s`, `valid: true`, 0 failures, 0 warnings, 0 dropped outputs. Sampled in three serial batches and accumulated in seed-draw order to threshold; total simulation wall-clock `366.00s`. |
| Random time distribution | Mean `451.260s`, SD `30.251s`, range `412.721–537.548s`. Standard 95% t-interval `[435.706, 466.813]s`; stopping-rule-adjusted 95% interval `[424.253, 478.267]s`. |
| Native parsing | `--syntax-only` passed; 5,861 AST nodes under leaderboard counting rules. |

Pairing results are in `.codex/tmp/s-dynamite/pair-child-delta.json`, and random acceptance results are in `.codex/tmp/s-dynamite/random-acceptance.json`.

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code / Reconstruction Basis |
| --- | --- | --- | --- |
| Independent dispatch per quadrant or full-region soot patrol | Seed 1 first two boards ~`21.14/19.60s` and `20.70/21.11s` respectively | Exchanging border clues only after regions progressed independently caused second-phase rework that offset short-range dispatch gains. | `.codex/tests/s-dynamite/regional.py`, `survey.py` |
| Reserving a third tile, earlier child fork, or tightening clue-queue concurrency | In 110s windows on seeds 1 and 2, three-tile relay yielded `2,475,490` and `2,146,226` net, early fork yielded `2,478,562` and `1,891,475`, vs. adopted version `2,450,562` and `2,198,594`. | Earlier reservation or premature forking reduced settlement throughput on seed 2. | `.codex/tests/s-dynamite/child_chain.py`, `child_early_fork.py` |
| Synchronous `wait_for` partitions (including 32 `4×8` / radial partitions + early soot settlement `multi_v7a..v13b`) | Best on seed 1 reached `733.7s` (`12:13.7`) | Global end-of-batch barrier left coordinator `wait_for` at `325s+` with `<5/32` average active drones; superseded by asynchronous `has_finished()` scheduling | Reconstructible by reverting current version to batch-synchronous `wait_for` barriers; earlier branch in [20261111_rejected_s_radial.py](history/20261111_rejected_s_radial.py) |
| Initial-wave Z-sweep and coordinator-centralized blind-dig dispatch (`multi_v4/v5/v8`) | Seed 1: `881.9s ~ 1250s` | Phase-0 Z-sweep cost `3.5~4.0s` per board without reducing batches; centralized blind digging incurred ~20 round-trip batches per board | Related centralized frontier dispatch in [20261108_rejected_active_frontier_v1.py](history/20261108_rejected_active_frontier_v1.py) |
| 1-cell halo instead of 2-cell halo (`multi_v11a/b`) | Seed 1: `837.2s ~ 940s` (~100s slower than 2-cell halo) | Cross-tile two-sided set-difference requires a 2-cell halo; shrinking to 1 cell lost ~50k dynamite per board | Reconstructible from `multi_v10b` by changing `tile_halo2` radius from 2 to 1 |
| Async without exact border wakeups + 32-tile `6×6` center (`multi_v14/v15a`) | Seed 1: `585.9s` (`v14`) / `567.3s` (`v15a`) | `6×6` center tile took 3.5s before waking the outer ring (slow three-wave spread), and waking all 8 neighbors caused `155` empty dispatches/board; switching to 64×(4×4) + dual-priority queues dropped to `520.6s`, then blasting descent dropped to `465.4s` | Reconstructible by reverting current version to 32 radial partitions and single-queue wakeups |
| Pure continuous blasting without deep-buried cell skip guard (`multi_v18a`) | Seed 1 `432.5s`, seed 2 `526.4s` (single board stalled for `69.4s`) | Soot settlement does not clear the whole board; after 20+ boards, isolated undug cells became buried 300+ layers deep, causing a worker to dig rock for 60s; eliminated by adding `clear()` every 12 boards + skipping when `z-depth>30` (marked `0`) | Reconstructible by removing `since_clear >= 12` and `get_pos_z() - depth > 30` guards from current version |
| Persistent polling with physical mine markers / unmarked public soot patrol | 80s net 167,632; seed 1 board 1 `71.92s` vs. `32.89s` | Blind walking and reading outside the zone cost far more than spawning, and mine markers could not propagate across zones | [20261108_rejected_persistent_state_v4.py](history/20261108_rejected_persistent_state_v4.py), [20261116_rejected_public_persistent.py](history/20261116_rejected_public_persistent.py) |
| Tree reduction, worker caching, in-place neighbor soot reads, global 138-mine SAFE fill, 8×4 transpose | All slower than contemporary monotonic-merge baselines | Duplicate maintenance or reduced concurrency yielded no net gain | [20261108_rejected_worker_cached_v2.py](history/20261108_rejected_worker_cached_v2.py), [20261109_rejected_connected_zero_v2.py](history/20261109_rejected_connected_zero_v2.py), [20261110_rejected_regions_8x4.py](history/20261110_rejected_regions_8x4.py) |

## Historical Official Versions

The table below is ordered by first commit date, with archived source code from each release. Full-run notes preserve the original reporting basis; early records with only filename timestamps and no category specified are labeled "version note" and are not treated as official local benchmarks.

| Date | Result (Live / Simulated / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 6796.005 s (build 26462009, 2 official full runs; request 350). | Established official live-game baselines for the remaining ten underground leaderboards | [20261106_v01_113m16.005s_6702ac6a.py](history/20261106_v01_113m16.005s_6702ac6a.py) |
| 2026-11-06 | 5561.376 s (build 26462009, 2 official full runs; request 367). | Multi-drone dynamite revisited only unknown cells in its own column and completed ground-truth verification | [20261106_v02_92m41.376s_3d9ced58.py](history/20261106_v02_92m41.376s_3d9ced58.py) |
| 2026-11-07 | 1093.692 s (local original-target 3-seed mean; not live-verified). | Partitioned deduction and reduced global scheduling for multi-drone dynamite | [20261107_v03_18m13.692s_2cb72225.py](history/20261107_v03_18m13.692s_2cb72225.py) |
| 2026-11-09 | Not obtained (monotonic fact merge; validated locally in fixed window). | Compressed dynamite proof merging and logged non-reset architecture screening | [20261109_v04_d48ef4a7.py](history/20261109_v04_d48ef4a7.py) |
| 2026-11-09 | 14:21.783 (#6, 2026-11-16 request543 9 official full runs; local simulation extrapolation 13:41.035). | 32-zone synchronous batch monotonic merge with single soot settlement after full collection | [20261109_v05_14m21.783s_bb379e4.py](history/20261109_v05_14m21.783s_bb379e4.py) |
| 2026-11-25 | Live 7:55.942 (#2, 16 runs, wall-clock ~15m 54s, request 579, 6:25.841 faster than previous account record), random sim 7:45.424 (16 runs) | Continuous blasting descent and 4×4 partition asynchronous wakeups | [20261125_v06_7m55.942s_f5b8efcd.py](history/20261125_v06_7m55.942s_f5b8efcd.py) |
| 2026-12-05 | Random sim 7:31.260 (17 runs) | Workers dispatch adjacent tiles in place; coordinator asynchronously adopts child drones | Current [lb_dynamite.py](../../scripts/lb_dynamite.py) |

## Next Optimization Directions

- Use fixed seeds to audit outer-ring tiles that are repeatedly dispatched. Prioritize merging border clues that can be handled along the same trip, then verify via full pairing whether repeat runs and late cell openings decrease.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
