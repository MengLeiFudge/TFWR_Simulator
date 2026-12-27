# Treasure Map (`lb_treasure_map`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_treasure_map` · `Core:c40433ef7f29` · **gold ≥ 115,000** · Single drone · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=0.390 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥0.390 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** Width ≤8. At least 7188 generated nodes are needed, independent of actual steps. With remaining r and path length p, collection leaves max(0,r−p). Valid shortcuts preserve rewards. Compare time to chest against abandonment. Beyond p≥r extra nodes have no terminal value.

Evidence · World 3304–3378,3446–3498,3512–3548,3863–3876. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Erase loops before paying for shortest paths.** World 3446–3548, 3586–3646 and 3681–3826 reward the original path. Accumulate 7188 nodes. In 512 synthetic size-8 trials, start coordinates 2–5, eight levels with 1–8 features each, mix random targets, returns and loops 5:3:2 and ignore generation rejection. Mean maps 9.584. Horizontal moves average 7533.77 raw, 565.16 following each cell’s last exit per level, and 355.00 by toroidal BFS on same-level path cells. BFS gains just 6.92 s over last exits, erased by 5.58 extra ticks per raw horizontal character. Check depth, retained hardness, 0.02 s polling and invalidation recovery before taking shortcuts. Search and digging are outside this geometric model.

**Internal comparison (21.268 s simulated reference).** Loop erasure leaves 646.01−565.16=80.85 actions, insufficient even for nine standard actions per map. Compress both movement and decoding.

**Value of planning descents globally.** Width eight, 32-bit recurrence x←1664525x+1013904223 from 11421, drawing ⌊nx/2³²⌋. Approximate World 3446–3504, 3660–3809 with eight levels, 1…8 features each, random targets, returns and loops weighted 5:3:2. Assume the final descent succeeds with no obstacles. Accumulate 7188 generated nodes. Across 512 trials and 4907 maps the mean horizontal length is 7533.77. Use wrapped cardinal edges within each footprint. Intersections with the next footprint permit descent. Last-occurrence traversal costs 565.16 steps, shortest paths to fixed exits 355, nearest intersections 127.695. Propagating all intersection costs by multi-source relaxation gives 109.320. This leaves only 3675 extra ticks per trial, 0.488 per horizontal character or about 48 per level. Breaking ties by future straight drops gives roughly 124.77 steps, worth under 0.1 s. Generation failures, collapse and dependent seeds are outside this model.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L3346,3606,3863](../../../local_simulator/headless/Native/World.cs#L3346) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig enabled, plant disabled · generation inputs TreasureMapFeature (2, 32) · [Shared rules](../README.md#resource-board-premises)

Measuring basalt locates a map. Measuring the map generates a path if uncached. Active paths are reused by origin. Check path validity and goal terrain at arrival, then harvest the chest separately.

Track node count n and remaining gold r. 7,187 nodes pay 114,992 and 7,188 pay 115,008. For one direction string compare a valid shortcut and a broken path. Track visited cells, furthest progress, collapse and invalidation. Compare continuing, abandoning and seeking a new map. Repeated observation is not a free redraw.

Source lines · World 3304–3378,3512–3548,3589–3620,3863–3876

**Conditional check.** At 160 gold remaining, nine characters give ten nodes and suffice. Eight give 144 and require another chest. Test terminal feasibility against ⌈r/16⌉ nodes.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). Simulation 168 excludes maze bushes. World 3264, 3304–3413, 3446–3504, 3586–3646, 3863–3876. Measurement generates the path, digging binds it and leaving it invalidates it. Arrival makes a chest. Harvest pays 16 per node, requiring 7188 nodes. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** World 5042, 5858–5890. Reserved surface and basalt over the map give depth ≥2. Eight mandatory descents remain even if the last optional step fails. Pre-digging counts toward maximum depth. Revelation clears the same level and collapse cannot deepen the maximum (Farm 1854). No pushable blocks or initial explosives. Grant hardness one at top digging speed, at least 1/1.5⁸ seconds per dig rounded down to 39 ms. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=0.390 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

On 2026-12-23, **v9 (64-cell planar state machine + unified `0t` scalar layer-shift `shift_in()` + continuation-passing FIFO queue BFS + 64 static parent chains `via_i` + 16 unrolled fresh-well walks)** broke cleanly below the `+10%` line (`21.377s`) on both backends: native C# adaptive random averaged **0:21.268** across **289/289 runs** (`21.268s ± 0.250s`, SD `2.159s`, **`+9.4%`** vs `#1` `19.434s`), and Rust adaptive random averaged **0:21.051** across **286/286 runs** (`21.051s ± 0.249s`, SD `2.141s`, **`+8.3%`** vs `#1`). Paired zero-divergence validation won **44/44**: Rust dev20 **−1.0726s** (20/20), holdout20 **−1.1764s** (20/20), and C# 4-seed **−1.0947s** (4/4; C# seed 1 dropped from `19.919s / 121,008t` to **`18.939s / 115,054t`**, with init `3,684t → 907t`, BFS+backtrack `4,432t → 1,342t`, exact `2.000t/char` parse, and `shift_in = 0t`). Native AST is **`44,727 / 100,000`**, with `generate.py --check` and `micro_audit` clean, 0 failures, 0 warnings. The latest official live record is v8's **0:22.076** (Steam **#4**, request `659`, 328 runs), awaiting live refresh. [Current Script](../../scripts/lb_treasure_map.py) · [Generator](treasure_map_gen.py) · [Recipe](lb_treasure_map.codegen.json)

**v9 Paradigm Shift**:
1. **64-Cell Planar State Machine**: Replaces 512 3D node dicts with 64 planar `e_i`/`dp_i` handlers and transition dicts `T_i`, keeping `for letter in path: state[letter]()` at exact `2.000t/char` while cutting init from `3,684t` to `907t`.
2. **Unified `0t` Scalar Layer-Shift `shift_in()`**: Exploits the fixed 9-`'D'` depth invariant so one `0t` global scalar shift handles both `'D'` during parsing and layer advance during BFS, eliminating pre-map clears and Layer-8 special-casing.
3. **Continuation-Passing FIFO Queue & 64 Static `via_i`**: Eliminates `queue` list allocation/iteration via `set_head`/`set_0..63`/`head()`/`nxt_i()`, paired with 64 static `via_i` + 4 `mv_*` and 16 unrolled `fw_{tx}_{ty}` walks, cutting C# seed 1 BFS+backtrack from `4,432t` to `1,342t`.

*(Historical v8.1: 2026-12-23 zero-divergence VM trims, 44/44 wins −0.040s, Rust 248-run random `22.158s`; historical v8: 2026-12-16 vanilla random 100/100 `21.924s`, live request `659` `0:22.076` #4.)*

The map remains 8×8 (`singleDrone` caps `expand` at level 5). Building on 2t/char static-graph parsing, four structural upgrades were landed:
1. **`m9`-Free 8-Layer Graph & `gmark = -mark` Final-Layer Specialization**: Setting `m8_i["D"] = m8_i` leaves `goal = node` pointing directly to the unique Layer-8 goal cell after parsing, eliminating all 64 `m9` objects (compressing `build_nodes()` to the 3,616t / 0.595s lower bound for 512 6-key dicts). Marking `goal[0] = -mark` immediately before Layer 8 replaces double-indexed `q["D"][0] == mark` checks with a single integer check on the deepest BFS layer.
2. **`UltraBFS` (0t/pop Queue + 1-Write Parent/Dir + `d=1` 2-Layer Lookahead + Zero-`route` `d=2/3`)**: Exploits native `PyListEnumerator` (index-based `i < list.Count`, supporting `append` while iterating at 0t/pop) via `for p in queue:`; pre-allocated constant tuples `PE/PW/PN/PS` combine visited-marking, move direction, and reverse-edge key into a single 1t write `q[0] = PE` (replacing 3 writes); layers 1–6 tie-break `d=1` hits toward 2-layer shafts (`qd["D"][0] == mark`); and `d=1/2/3` execute moves directly without allocating `route` or calling `pop()`.
3. **Zero-`clear()` First Map, Single-Lookup `fresh_info`, Symmetric `[3..4]×[3..4]` Center-Box Reuse & Exact-`dz` Hybrid Tunnel**: L0 verification confirmed `DummyGrasslandFeature` occupies `z=0` on Chunk 0 (`z_b ∈ {1..5}`, mean 3.0) while Chunk 1+ allows `z_b_rel ∈ {0..5}` (mean 2.5). Shaft reuse is tightened to `z_rel == 15` with center-box distance `db <= 2` or `z_rel == 14` with `db <= 1`, using `base_z = z_abs - 3` to accurately estimate unrevealed tile depth `dz` and choosing between cave-in tunneling and torus direct walk via `nd * 675 < td * 200 + dz * 475`. Fresh Chunk-0 runs unpack `(node, fnd, fwalk)` from `fresh_info[pos]` in one lookup.
4. **Real-Physics Piecewise Bellman Skipping `L*(rem)`**: Requires a 1-map finish when remaining gold `<= 13,000` (avoiding an extra ~2.0s map), lowers the threshold to `pl < 380` for `13,000–19,000` to land cleanly in the 1-map endgame, uses `pl < 500` for `19,000–23,000`, and `pl < 530` in steady state.

The public account score **0:22.882 (#4)** comes from the **315-run full live-game statistics** of request 609 on 2026-12-10 (best 17.369s, worst 29.199s, wall clock 92.7s, zero errors and zero warnings—improving on the previous 26.892s #15 record by 4.010 seconds and climbing 11 ranks). See the snapshot for public ranks and cache timestamps. [Public Snapshot](../../status_snapshot.md)

## Eliminated and Unused Approaches

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Executing the original route in full with only direction table lookup | 3-seed 289.540321s; official 274.988s | Reducing branching gave only small gains without eliminating large legal loops | [Legacy Archive](history/) (see version table for directions) |
| Legacy last-exit paired with same-chunk map search, 4/6-tile worlds | Legacy same-chunk 3-seed 42.629s; 4/6-tile first seed 57.566 / 40.381s | Under that path combination, map search and respawn amortization lost to 8-tile per-map reset; does not rule out new combinations of same-chunk tunneling with nearest descent points | [20261107_rejected_last_exit_size4.py](history/20261107_rejected_last_exit_size4.py) |
| Filtering maps by raw string length | 3-seed 41.912s with higher variance | Raw string length does not reflect necessary actions or net reward after loop removal | [20261107_rejected_last_exit_select1000.py](history/20261107_rejected_last_exit_select1000.py) |
| Legacy layer-by-layer BFS with per-map reset | First seed 35.123s vs. 34.584s on the same seed at the time | Planning overhead under that initialization and route did not pay back; does not mean all BFS designs fail | [20261107_rejected_layer_bfs_reset8.py](history/20261107_rejected_layer_bfs_reset8.py) |
| Single-pass stack-based loop elimination | No improvement in subsequent full comparisons | Parsing maintenance also costs ticks; lower asymptotic complexity alone is not enough to adopt | [20261110_rejected_stack.py](history/20261110_rejected_stack.py) |
| Same-chunk cave-in tunnel paired with legacy last-exit | Seeds 0/1/123: 47.10331611 / 35.99247033 / 38.50063290s, all slower than same-batch baseline | Changing only map finding is insufficient and must be compared together with nearest-descent routing; legacy same-chunk negative results do not rule out new combinations | Removed inter-run `clear` from `fa567eb` legacy entry and used current `treasure_tunnel`; original report kept in `.codex/` for that round |
| Looping over four neighbors before BFS to check direct descent | `f589e13` baseline 5-seed mean 28.538995374s; candidate 29.652516180 / 25.451998200 / 28.622880630 / 32.102077590 / 27.182213910s, mean 28.602337302s (0.22% slower) | Slower on all of seeds 0/1/123/2/42; necessary actions did not decrease and extra first-ring queries did not pay back; closes only this loop representative without extrapolating to other BFS designs | Checked East/West/North/South same-layer and next-layer membership at start of `f589e13`'s `treasure_exit`, moving and returning on hit else falling back to BFS; `treasure-first-ring` and fingerprints in `.codex/brigante-review-20261115/` (raw artifacts cleaned up on 2026-11-17) |
| Sideways `dig(direction)` | Frozen candidate passed static parsing, but seed 1 runtime threw `error_expected_no_args` | Vanilla `dig()` runtime entry accepts zero arguments only. Official candidates stay with zero-arg `dig()` and cave-in tunnels | `.codex/tmp/treasure-wave14c/sideways-runtime.json` |
| Full-map 3D reverse BFS | 100-seed offline 30.237s vs. 26.944s for current script in the same batch | Saved ~25 steps, but 3D search raised per-run planning time from 1.71s to 5.73s | `.codex/tests/a-treasure-map/calibrated100.json` |
| 4×4 / 6×6 / 7×7 | 100-seed side-dig offline model 39.678 / 29.183s; 1,000-map L1 estimate for 7×7 is 22.86s vs. 20.49s for 8×8 | Smaller maps reduce per-map reward, requiring more full descents to gather 115,000 Gold | `.codex/tests/a-treasure-map/final100.json` · `.codex/tmp/subagent_wave4/treasure_map/sim_full_tm2.py` |
| Building the 9-layer node graph via runtime loops | Fixed 30 seeds 24.367s (static generated version 22.610s) | Runtime nested loops and modulo graph-building overhead offset the 2t/char parsing gain | `.codex/tmp/tm_opt4/loop_k0.py` |
| 3D 0-1 bucketed BFS on the static graph (including `for p in wave:` + 1-write) | Legacy Stage 1 `+3.125s` slower; 1,000-map L1 benchmark showed forward 3D 0-1 BFS still `+2.53s` net slower and local 2-layer 0-1 BFS `+0.97s` net slower | 3D-optimal saves only 1.91 moves/map (−0.57s), while expanding ~118 nodes/map even at 0t/pop far outweighs the move savings | `.codex/tmp/tm_opt3/r5_3d_noskip.py` · `.codex/tmp/subagent_wave4/treasure_map/test_3d_01bfs.py` |
| Removing all intermediate tunnel `dig()` calls | Stage 1 2-seed `+0.083s` slower | Intermediate `dig()` at deep layers (`dz > nd`) triggers cave-ins that still net-save digs; omitting only at shallow layers is optimal | `.codex/tmp/tm_opt/c3_light_direct.py` |
| `clear()` rerolling for `z_b == 0` (`z0-Reroll`) | Native C# probe `probe_zb.py` confirmed Chunk 0 `z=0` is always `rock` (`z_b ∈ {1..5}`), causing an infinite loop | `DummyGrasslandFeature` in `World.cs` always occupies `z=0` when `startingDepth == 0`, preventing `z_b == 0` basalt on Chunk 0 (only Chunk 1+ allows `z_b_rel == 0`) | `.codex/tmp/subagent_wave4/treasure_map/l1_analysis.md` |
| Over-wide reuse (`z15<=4, z14<=2, z13<=0`) with `base_z = z_abs - 1` (`tm_v5`) | 100-seed mean 22.348s (SD 2.118s), slower than tightened `tm_v8` (dev 100-seed 22.053s) | `z15,d=4` (0.820s) and `z14,d=2` (0.766s) are slower than fresh `clear()` (0.746s), and `z_abs - 1` underestimated unrevealed depths, skipping profitable cave-in tunnels | `.codex/tmp/subagent_wave4/treasure_map/tm_v5.py` |

## Historical Official Versions

The table below is ordered by first commit date, and archives include the source code from that time. Full-run comments preserve their original reporting basis; early records with only a filename timestamp and no category specified are labeled "version note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | 277.200s (build 26462009, 26-run official full statistics; request 354). | Established formal live-game baselines for the remaining ten underground leaderboards | [20261106_v01_4m37.200s_8b327985.py](history/20261106_v01_4m37.200s_8b327985.py) |
| 2026-11-06 | 274.988s (build 26462009, 27-run official full statistics; request 384). | Per-character direction lookup for treasure maps with same-seed live comparison | [20261106_v02_4m34.988s_a76923e8.py](history/20261106_v02_4m34.988s_a76923e8.py) |
| 2026-11-15 | Vanilla 115,000 Gold 5-seed mean 28.539s. 2026-11-21 game-random 1920-run mean 26.944s | Continuous descent in the same shaft with layer-by-layer BFS for nearest descent point | [Continuous-shaft version](history/20261115_v03_sim_26.944s_f589e13.py) |
| 2026-12-05 | Game-random 295-run mean 24.423s | Shallow-shaft reset and near-chunk-end shaft continuation, with wrapping allowed in layer-by-layer search | [v04 archive](history/20261205_v04_sim_24.423s_b4a0f91.py) |
| 2026-12-10 | Game-random 316-run mean 22.807s; fixed 60-seed mean savings 1.536s; live 315-run 22.882s (#4) | Static 9-layer graph 2t/char parsing, single-mark zero-allocation BFS, shallow smart tunneling, and short-map skipping | [v05 archive](history/20261210_v05_sim_22.807s_72f4472.py) |
| 2026-12-16 | Game-random 100-run mean 21.924s (SD 2.306s); fixed 200-seed paired savings 0.509s (122/200 faster) | `m9`-free 8-layer graph with `gmark`, `for p in queue:` 1-write `UltraBFS`, `d=1` 2-layer lookahead, center-box exact-`dz` reuse, and real-physics piecewise Bellman skipping | [Current Script](../../scripts/lb_treasure_map.py) |

The 2026-11-15 five-run comparison used `fa567eb` as baseline: seeds 0 / 1 / 123 / 2 / 42 improved from 39.774 / 34.584 / 28.411 / 42.404 / 39.276s to 29.612 / 25.355 / 28.525 / 32.026 / 27.177s respectively. Raw reports were saved in `.codex/gemini-directions-20261115/` and cleaned up on 2026-11-17. [Source Record](../../github_strategy_research.md#gemini交接的公开机制)

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- **L0 Legal Physical Lower Bound Established** (`.codex/tmp/subagent_wave4/treasure_map/omniscient_bound.py`, 3,000-map exact waterfall):
  - Omniscient oracle (knowing `(tx, ty, z_b)` before moving, 0 VM, 3D-optimal, Bellman): **15.359s**.
  - Non-oracle pre-map floor (`DummyGrasslandFeature` forces `z_b ∈ {1..5}` on Chunk 0, mean find cost ≥ 0.705s): **17.060s** (+1.701s).
  - Adding greedy 1-layer BFS move gap (+0.567s; 3D and 2-layer 0-1 BFS are proven net-negative), the unbreakable `Language.cs`/`Values.cs` **2t/char parse lower bound** (+2.462s), the 512-dict `build_nodes()` floor (+0.595s), and `UltraBFS` + loop VM (+0.43–0.85s) puts the **strictly legal current-patch floor at ~21.1–21.9s**.
  - Public `#1` (19.434s) sits ~1.7s below the legal current-patch floor, consistent with either RNG phase/seed prediction (matching the −1.701s oracle term, noted as rejected in `github_strategy_research.md`) or a pre-patch `z_b == 0` mechanic; this project strictly forbids RNG exploits.
- At **21.924s**, local simulation sits right near the legal physical floor (0.91s from `#3 21.014s` and ~0.96s faster than the current live account record `#4 22.882s`). Further work should pause unless a genuinely new legal search structure emerges or the user authorizes a live-game submission.

New directions follow the [shared strategy selection process](../../README.md#strategy-selection-and-elimination) to record mechanics, budgets, confidence levels, and stopping conditions; new results are written back to this page and the research state JSON.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

With chest income alone and no spending, Σ(p+1)≥7,188. Optimize acceptance, abandonment, detours and reuse conditional on revealed paths, position and remaining demand. Do not inspect the next draw.
