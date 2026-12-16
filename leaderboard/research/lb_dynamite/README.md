# Dynamite · Multi-Drone (`lb_dynamite`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

The current version upgrades to a **36-zone dynamic pre-spawn multiplexing + `0`-flood instant-safe probe (`Δdepth >= 8`) + instant early walled-off abort + 3-spawn 17-layer Domino Jackhammer architecture (`v11`)**, slashing the official game-random simulation mean to **5:01.363** (`301.363s`, **−101.648s / −25.2%** faster than the prior **6:43.011** and **−7.793s faster than Steam World `#1` `5:09.156`**, with even the 95% CI upper bound `306.554s` beating `#1` by `2.60s`). Not yet live-verified; the current account public record remains **6:48.832** (Steam `#2`, prior `v08`, 2026-12-16 request `655`, 18 runs). [Current Script](../../scripts/lb_dynamite.py) · [Public Snapshot](../../status_snapshot.md) · [Progress Overview](../../leaderboard_progress.md)

- **36-zone (`4+6+6` grid) dynamic pre-spawn & zero-merge host.** Partitions the 32×32 board into 36 compact zones: spawns 28 inner/mid zones in a non-saturating tree at board start, then dynamically pre-spawns the 8 outer corners as soon as slots open (`nr < 29`). Workers publish only border deltas (`pub`) and hand off in place; the host drops global state merging entirely and uses `watch_dead` filtering + cursor advancement to eliminate host bottlenecking.
- **Universal `0`-flood instant-safe probe (`Δdepth >= 8`).** Proven via exact 3D BFS on `World.cs:587-660, 2653-2689` and `Farm.cs:1907`: full-sheet `soot` `Explode(1000f)` clears at most `6` layers (`h=1`), so whenever `prev - prev_before >= 8`, the next stratum is virgin rock. Outer workers check `get_pos_z() == depth` and 4 orthogonal neighbor depths (4 ticks) to prove `(15,15)` `0`-flood reachability with 0% mine risk, breaking 4-ring serial wave propagation.
- **Zero-variance early walled-off abort & exact endgame settling.** Early walled-off boards (`dug <= 120`, core `0..3` dead, `0.70s` zero global digs; or `not nr` with `done < 220`) abort immediately (`return False`, settling soot in `~2s` while keeping `safe_probe = True` on the next board) instead of wasting `16–21s` on blind rescue. Mid/late true deadlocks (`220 <= done < 850`) leverage the zero-downside theorem (`World.cs:2746-2751`) for O(1) 5-cell board-edge `0`-flood ignition; the final board exits early via `need_dyn`-graded `goal_done`.
- **31-worker single-wave `geometry()` & 3-spawn 17-layer Domino Jackhammer.** Overlaps `fly(0, 495)` with `make_rows`, builds all 36 zone maps in one balanced 31-worker wave, skips redundant `cycle == 0` `clear()`, and descends rock in 3 spawns covering 17 concurrent layers (`~4.5s` saved per run).

### First-Board Diagnostics

The first board of seed 1 in the previous version was broken down with `--hot-spots` and action traces. Workers moved 2,421 steps, comprising 837 steps for first tile entry, 608 steps for tile re-entry, and 976 intra-tile steps. Coordinator dispatch, polling, and merging took 32,803, 22,136, and 17,336 ticks respectively, or roughly 5.40, 3.64, and 2.85 seconds. Sampled every 8 dispatches, the ready-unassigned queue averaged 1.05 tiles across 37 samples, peaking at 10 tiles. Earlier full-run hot-spot logs showed an average of only 9.95 drones doing productive work.

Both the old and new versions settled 301,312 dynamite on board 1. In-place handoff reduced worker movement to 1,924 steps and lowered coordinator dispatches from 135 to 92, with another 33 dispatched in place by workers. Raw traces and cost reports are saved in `.codex/tmp/s-dynamite/`.

### Local Validation

| Item | Result |
| --- | --- |
| Native syntax & micro-audit | `--syntax-only` passed (`0.12s`, `1,635` lines); `micro_audit.py` clean except intentional backoff `pass` delays and cold outer checks. |
| Fixed seeds 1–4 paired | Previous `v08` `407.115s`, current `v11` `311.055s`, **winning 4/4 runs**. Mean difference **`−96.061s`** (SD `6.895s`, SE `3.448s`), 95% paired t-interval **`[−107.033, −85.089]s`** (best `−105.621s`, worst `−89.736s`). |
| Independent holdout seeds 5–12 | 8/8 runs, 0 failures, 0 warnings, mean **`305.022s` (`5:05.022`)**, SD `11.918s`, range `283.501–318.574s`, wall `137.24s`; combined 12-seed (`1..12`) mean `307.033s`. |
| Game random (12 runs) | `game_leaderboard_random`, 12/12 runs, totaling `3,616.355s`, `valid: true`, 0 failures, 0 warnings, 0 dropped outputs, wall-clock `182.25s` (12 parallel). |
| Random time distribution | Mean **`301.363s` (`5:01.363`)**, SD `8.170s`, SE `2.359s`, 95% t-interval **`[296.172, 306.554]s`** (`±5.191s`), range `291.155–317.037s`. |

Pairing & holdout reports are in `.codex/tmp/subagent_wave3/dyn_multi/{v11_s1_4,v11_s5_12}.json`, random acceptance in `.codex/tmp/subagent_wave3/dyn_multi/v11_l3_random12.json`, and seed 1 hotspots in `.codex/tmp/subagent_wave3/dyn_multi/v11_s1_hs.json`.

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
| Relaxed early-settle + global 138-mine pocket digging (`dyn_multi_v9`) | 4-seed mean `346.739s` (`+25.89s` slower than `v7`) | Chasing the final 10–25 cells added 1.5–2.5s of dead tail latency per board, outweighing extra payout | `.codex/tmp/subagent_wave3/dyn_multi/dyn_multi_v9.py` |
| Cap-saturating Wave 2B cross-axis feeds (`v8b`) and lowered `wait_s=1.70` + `dug<=380` live guessing (`v10`) | 4-seed `322.473s` / `321.605s` (slower than `v11` `311.055s`) | Wave 2B hit the 32-drone cap and stalled handoffs; `wait_s=1.70` triggered 13–21s respawn storms; blind early guessing carried 51% mine risk vs instant abort | `.codex/tmp/subagent_wave3/dyn_multi/{dyn_multi_v8b,dyn_multi_v10}.py` |
| Shorter host/worker polling backoff (`dyn_multi_v12`) | 12-seed `308.783s` (`+1.75s` slower than `v11` `307.033s`) | Higher poll frequency added slight VM/API contention, regressing holdout `5..12` by `+2.53s` | `.codex/tmp/subagent_wave3/dyn_multi/dyn_multi_v12.py` |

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
| 2026-12-05 | Live 7:32.660 (#2, 16 runs, request 619), random sim 7:31.260 (17 runs) | Workers dispatch adjacent tiles in place; coordinator asynchronously adopts child drones | [20261205_v07_sim_7m31.260s_dbe1a755.py](history/20261205_v07_sim_7m31.260s_dbe1a755.py) |
| 2026-12-16 | Live 6:48.832 (#2, 18 runs, wall-clock 18m 54s, request 655); random sim 6:43.011 (12 runs, SD 10.810s); 4-seed paired −46.299s (4/4 faster) | 24-zone persistent relay & peer-handle subscription architecture (`v08`) | [20261216_v08_6m48.832s_4286038.py](history/20261216_v08_6m48.832s_4286038.py) |
| 2026-12-16 | Random sim **5:01.363** (12 runs, `301.363s`, SD `8.170s`, 95% CI `[296.172, 306.554]s`, 0 warnings, **−7.793s faster than World #1 `5:09.156`**); 4-seed paired **−96.061s** (4/4); holdout `5..12` `305.022s` | 36-zone dynamic pre-spawn, `Δdepth>=8` `0`-flood instant-safe probe, early walled-off abort, 31-worker `geometry()` & 3-spawn 17-layer Domino Jackhammer (`v11`) | Current [lb_dynamite.py](../../scripts/lb_dynamite.py) |

## Next Optimization Directions

- This version already beats public `#1 (5:09.156)` by `−7.793s` (`5:01.363` sim, ready for async `--action submit` live run upon user approval). To push further toward `4:45`, `v11` seed 1 hotspots still show `612` host `resume_zone` spawns (`18.9s` host API + `39.1s` worker `fly()`) and `48.4%` idle drone capacity; future work can explore border-adjacent worker-to-worker spawning instead of host respawns from `(15,15)`.

Document mechanisms, budgets, confidence levels, and stop conditions for new directions following the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination), and write new results back to this page and the research status JSON.
