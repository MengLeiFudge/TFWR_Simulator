# C# Headless Script Simulator

English | [简体中文](README.zh-CN.md)

This is the local execution entry point for game scripts. Runtime requires only .NET 10—no Unity, Steam, BepInEx, or real save files. It directly executes the original game language interpreter, scheduler, farm, and underground world source code alongside an extracted snapshot of original game assets.

## Building and Running

From the repository root:

```bash
dotnet build local_simulator/headless/TFWRSimulator.csproj -c Release
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll resource_farming/block.py --preset all --item Dynamite=2000 --seconds 60 --wall-seconds 10 --json block-report.json
```

In WSL, build and run using Windows `dotnet.exe`, e.g., `"/mnt/c/Program Files/dotnet/dotnet.exe"`. Pass relative paths from the repository root to avoid handing WSL absolute paths to a Windows process.

```bash
# Check only the entry script and all static imports, including imports in unexecuted branches.
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll resource_farming/hay.py --syntax-only

# Replay randomness with explicit seeds; parallel runs match the seed count and share the wall-clock budget.
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus_single.py --seeds 0,1,123 --jobs 3 --seconds 30 --wall-seconds 10

# Specify only --jobs to draw 3 random seeds in parallel using the game's native leaderboard RNG.
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus_single.py --leaderboard cactus_single --jobs 3 --seconds 30 --wall-seconds 10

# Use the official leaderboard grid, materials, unlocks, single-drone cap, and underground feature configuration.
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_mushrooms_single.py --leaderboard mushrooms_single --seconds 30 --wall-seconds 10
```

Run with `--help` for the full option list. Default limits are 30 game seconds, 10 wall seconds, 2 million built-in calls, and 50 million interpreter nodes. The wall-clock cap is at most 600 seconds and does not multiply with the number of seeds; start with short windows and raise the cap only for inherently long single runs (such as Reset boards). The parent process reserves at most 1 second of grace time to collect reports, after which it terminates its worker processes and reports `hard_timeout`. Progress is printed to stderr roughly every 2 wall seconds; stdout emits JSON only.

## Estimating Expected Run Time

Select a leaderboard scenario with `--leaderboard`. By default, the sampler uses the original leaderboard RNG stream (`game_leaderboard_random`), re-initializing and running each trial to completion. When `--sample-runs` is omitted in random mode, it uses **adaptive early stopping** (`sampling_policy=adaptive`): it stops automatically as soon as **the simulated mean stabilizes** (at least `--min-stable-runs`, default 6, and 95% Student-t CI half-width `≤ max(--stable-abs 0.25s, mean × --stable-rel 0.25%)`) or reaches `--max-adaptive-runs` (default 30 runs) or the short wall-clock cap (Rust default `15s`), without chasing 7,200 cumulative game seconds. Pass `--sample-runs` for a fixed sample size, or combine with `--seed-start` for same-condition paired fixed-seed comparisons (the primary criterion for confirming real speedups). The Rust binary itself removes `--max-simulated-ns` and enforces hardcoded non-configurable `5s` per-seed and `15s` per-process wall-clock caps. The sampler reserves one logical core by default, with at least one worker. When set, `PI_HEAVY_WORKERS` supplies the queue budget. Windows allows one sampling batch per login session and reclaims child processes when the controller exits.

```bash
python3 local_simulator/headless/session.py leaderboard/scripts/lb_maze.py --leaderboard maze --sample-runs 20 --total-wall-seconds 120
```

Both `session.py` and `fast_screen.py` accept `--backend auto|rust|csharp` (default `auto`). Standard leaderboard runs (including `--act-cost` / `--poll-ripe` counterfactuals) automatically use the compiled Rust submodule (`local_simulator/tfwr-sim/target/{pgo,release}/tfwr-sim`) when available; runs with `--hot-spots`/`--barrier-trace`/override `--extra` flags, non-leaderboard scenarios, or explicit `--backend csharp` execute on C#. Stage 0 `--syntax-only` checks in `fast_screen.py` always use the original C# parser, and `pair_report.py` rejects cross-backend comparisons.

`--total-wall-seconds` defaults to 300 seconds and cannot exceed that limit. To split a fixed-seed run, start with `--seed-start 1 --sample-runs 20 --total-wall-seconds 120`. If the batch times out after completing clean runs, repeat the command with `--resume-from .codex/tmp/sessions/maze-sample.json`, replacing `maze` with the board name. The sampler checks the script, dependencies and simulation environment. Leave time for the report to finish writing before the outer timeout. A forced stop preserves only the last completed report.

On Windows, when Antigravity loads `.agents/hooks.json`, ordinary `run_command` calls run in a separate Windows PowerShell job with a 300-second limit. The job also ends when the parent terminal exits. For long in-game runs, invoke `python game_mcp/tools/run_leaderboard_batch.py` or `python game_mcp/tools/run_real_game_script.py` directly with simple arguments in a separate command.

By default, reports are written to `.codex/tmp/sessions/<board-or-script>-sample.json`, overwriting on re-runs with the same name. Pass `--no-output` to print only the summary. `--run-seconds` sets the per-run game-time limit (default: 7200 seconds). The sampler ingests results in draw order so parallel batches are accounted for deterministically.

Both fixed-sample and automatic estimation distribute seeds across parallel worker processes. Each worker executes up to 8 runs serially, reusing loaded assets and lexing results while re-parsing and constructing a fresh world per run. When a single run exceeds 1 second, the worker process is proactively recycled to bound accumulated runtime overhead. Workers stream one JSON result per run; if a timeout or abnormal exit occurs, results already received are preserved and remaining runs are redistributed within budget. For direct debugging, use `--worker-batch --seeds 1,2,3`, which emits one JSON line per run to stdout with per-run budgets.

### Fixed-Seed Paired Screening and Lightweight Hard Gate (`fast_screen.py`)

For L2 prototype screening, **prefer `fast_screen.py`**, which enforces two-stage early stopping and hard wall-clock limits in code so clearly slower prototypes never burn long validation runs:

```text
python local_simulator/headless/fast_screen.py --leaderboard maze --baseline leaderboard/scripts/lb_maze.py .codex/tmp/cand1.py .codex/tmp/cand2.py
```

- **Stage 0**: Original `--syntax-only` syntax check; failures are immediately rejected.
- **Stage 1 (default 2 seeds, 30s hard wall cap, per-run game-seconds capped at baseline max run × 1.35)**: Enables `--fail-fast` and `--stop-if-slower-than`; any failed/warned run or a 2-seed paired mean slower than baseline (default margin `0.0s`) immediately kills remaining workers and outputs `REJECT_STAGE1`, never advancing to Stage 2.
- **Stage 2 (default 6 seeds, 60s hard wall cap)**: Runs only on candidates passing Stage 1, also with early stopping; the entire batch is additionally bounded by `--batch-wall` (default 120s).
- Underlying `session.py` also supports `--total-wall-seconds`, `--fail-fast`, `--stop-if-slower-than BASE.json`, `--min-screen-runs`, and `--slower-margin`.

For a full paired comparison report, generate two reports with `session.py --sample-runs 20 --seed-start 1`. Both sides share the same board, initial state, asset table, assembly, and per-run budget. Entry scripts and dependencies record individual SHA-256 hashes, allowing comparison across script versions.

```text
python local_simulator/headless/pair_report.py baseline.json candidate.json --json pairs.json
```

The tool aligns runs by seed, lists runs that failed on either side, and computes candidate-minus-baseline mean difference, standard deviation, standard error, 95% t-interval, win rate, and extrema across jointly successful runs. Numeric `phases` or `checkpoints` with matching names are also compared on jointly successful runs in game seconds. Only seed-replayable reports are accepted; fixed-seed results are intended for screening.

### Action Cost and Maturity Counterfactuals

`--act-cost swap=0.05` scales the native action cost of successful swaps to 5%. `--act-cost move:lb_dinosaur.py:10-200=0.5` scales only successful moves within the specified line range of that module. Supported actions are `move`, `swap`, `plant`, `harvest`, `till`, `use_item`, `unlock`, and `spawn_drone`. A factor of `1` preserves the original cost; other factors round to the nearest integer with a minimum of 1 tick. When multiple rules match, the last specified rule wins.

`--poll-ripe MODULE.py:LINE` immediately executes the crop's native maturation logic whenever `can_harvest()` at that line encounters an unripe crop, which may alter maturity-driven RNG outcomes and states seen by other drones. Multiple rules can target separate source locations.

`--vm-scale FACTOR` scales strictly non-API interpreter AST/bytecode op costs by `FACTOR` (`0.01 <= FACTOR <= 10.0`, preserving native 1t/200t API costs) using a per-drone Bresenham integer accumulator so scheduler `OpCount` remains strictly integral and zero-tick busy-wait loops never hang.

All three flags work directly on the simulator or via `session.py --extra "--vm-scale 0.5" --sample-runs 20 --seed-start 1`. For single-factor and paired-interaction sensitivity (`I_{A,B} = G_{AB} - (G_A + G_B)`), run `python local_simulator/headless/cf_diag.py <script> --leaderboard <board> --factor vm50="--vm-scale 0.5" --factor move50="--act-cost move=0.5" --pair vm50+move50`.

Counterfactual reports are tagged `counterfactual`, recording configuration and per-run `counterfactual_hits`. `session.py` accepts only fixed samples for counterfactuals and leaves official mean fields empty. Paired differences reflect the intervention's effect under the given scenario and help identify mechanisms worth optimizing.

### Multi-Drone Harvest Barrier Diagnostics

```text
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus.py --leaderboard cactus --seeds 1,2,3,4,5 --seconds 30 --wall-seconds 120 --barrier-trace cactus.jsonl
python local_simulator/headless/barrier_diag.py "cactus.seed-*.jsonl" --harvest-item cactus --min-gain 1000 --json cactus-hol.json
```

`--barrier-trace` is disabled by default. When enabled, it logs each harvest, plant, swap, item use, drone spawn, wait, move, and till with source location, drone ID and generation, before/after coordinates, issue and native commit timestamps, tick cost, and success status. For `wait_for()`, completion time is when the return value is received; for regular actions, completion time is when the effect commits, with post-action wait ticks reported separately. Multi-seed runs automatically split trace files per seed, and `session.py` can forward this flag via `--extra`.

Waves are segmented by successful harvests by default. Use `--harvest-site MODULE.py:LINE` to pin a settlement line, or `--harvest-item` with `--min-gain` to select immediate-inventory batch harvests. Repeatable `--signal MODULE.py:LINE` specifies protocol ready signals and summarizes the interval from the last matching signal to harvest.

Each drone slot's completion time runs from the previous wave's harvest to its last successful work event (or from world time zero for the first wave). Stochastic uplift is `mean(max_d T) − max_d mean(T)`, and static imbalance is `max_d mean(T) − mean_d mean(T)`. When temporary drone-slot lineups vary, statistics are grouped by identical lineup alongside a control over slots common to all samples. Top-2 slot gap, head-of-line rankings, and intervals between final work and harvest use all slots actually participating in each wave. These timings pinpoint drone slots and source lines to inspect; explicit readiness protocols can be further verified using signal intervals.

### Fixed-Sample Intervals

Fixed-sample runs aggregate all completed trials in draw order and, in `game_leaderboard_random` mode, compute the standard two-sided Student-t 95% interval half-width (`t_{0.975, n-1} × SE`, where `SE = SD / √n`), recorded in `mean_ci_half_width_game_seconds` and `mean_ci95_half_width_game_seconds`. On failures, timeouts, or environment mismatches, already-recorded runs are retained, official mean fields are left blank, and descriptive statistics over successful runs are preserved.

`runs_with_warnings` counts trials with recorded warnings, and per-run `detail[].warnings` preserves the raw warning text. Always inspect these warnings alongside `output_dropped` when reviewing simulation results. Insufficient-material warnings list the item, requested amount, actual stock, drone, source line, and call stack. When inventory is insufficient, the game returns `False`, and the run may still reach its goal.

When testing whether a candidate genuinely beats the baseline, prefer fixed-seed pairing (`--seed-start` + `pair_report.py`) to cancel RNG seed noise; fixed-run random sampling records unbiased means and verifies zero failures / zero warnings, increasing `--sample-runs` or adding an independent holdout seed block as needed on high-variance boards.

`--preset max` grants full base-game unlocks, `all` includes the underground DLC, and `reset` uses Reset starting conditions. Full-tech presets start with only 1 billion Pumpkin and 1 billion Power by default, with all other inventory at 0; supply needed materials explicitly for specific experiments. `--scenario` accepts `preset/items/unlocks/goal/leaderboard`; CLI `--item` and `--unlock` flags override last. `--save` imports unlocks and inventory read-only without restoring save terrain or runtime state; multiple level records for the same unlock take the highest level. Leaderboard, preset, and save cannot be mixed as initial-condition sources, including a `preset` inside a scenario JSON.

`items` and `unlocks` must be JSON objects. Within the same input layer, aliases such as `Coal` and `Items.Coal` refer to the same item and duplicate definitions error out; overriding across layers remains allowed. `--size 1..32` pins the farm size for the entire simulation. When validating `set_world_size()`, keep the default `0` so actual world size is governed by Expand unlocks and script calls. In leaderboard scenarios, explicit overrides for materials, unlocks, goals, or map size set `leaderboard_has_overrides=true` in the report; such component experiments cannot be treated as full-run scores under unmodified leaderboard conditions.

```json
{"preset":"all","items":{"Dynamite":2000},"unlocks":{},"goal":{"item":"Block","amount":1000000}}
```

The goal is used only for end-of-run reporting and does not prematurely terminate scripts. Continuous scripts stop at the time window; batch-settlement mechanics like Dinosaur still require the script to complete at least one full cycle before comparing efficiency. Deployment admission continues to follow [Script Validation Rules](../../docs/script-validation.md), and syntax boundaries are documented in [Original Language Validation](syntax-validation.md).

## Execution Scope and Boundaries

- Original Tokenizer, Parser, AST, and built-in functions: game language, module imports, scoping, containers, errors, and operation costing. Game scripts are never delegated to CPython.
- Original 199t scheduler, nanosecond events, drone states, and RNG streams; waiting on child drones, cancelling child drones, and resource contention follow the original implementation.
- Above-ground crops, companions, water/fertilizer, pumpkin merging, cactus, dinosaur, and mazes; underground generation, mining, explosions, cave-ins, ores, mushrooms, pyramids, minesweeper, and treasure maps.
- All 30 official leaderboard resource scenarios. Because the game uses a cryptographic RNG for resource leaderboards and Reset, this tool draws a fresh seed per run and labels reports `game_leaderboard_random`. Supplying `--seed` or `--seeds` switches to deterministic seed replay labeled `seeded_leaderboard_screening`, which is for paired screening under identical randomness only.
- Does not simulate visuals, audio, mouse picking, or Steam achievement delivery. Recursive `simulate/leaderboard_run` calls inside the simulation retain their warning behavior; choose the script and scenario via CLI. `tap` retains in-simulation timing without emitting external clicks.
- Warnings and errors are reported using original message keys without loading Chinese localization bundles. Graphic transforms exist only for display calls that do not affect mechanics; unsupported picking or weighted-animation evaluations throw explicitly. Internal exceptions during world generation also fail the run rather than silently producing a valid report.
- **Hard startup version-consistency check**: Every invocation of `TFWRSimulator` or `session.py` computes the live SHA256 of installed `Core.dll` / `Utils.dll` (when `TFWR_GAME_ROOT` is configured) and verifies it against `data/assets.json`, `Native/source.json`, and `references/DecompiledSource/source-manifest.json`; any mismatch immediately aborts with `game_version_mismatch` and prints the commands to sync decompiled sources, re-export assets, and rebuild, with no bypass flag.

Implementation completeness, method coverage, and long-horizon accuracy are judged separately. Reusing original source code does not imply every parameter combination has been verified in the live game. See the [Validation Record](validation.md) for coverage, errors, and migration status.

## Reports

Reports include SHA256 hashes of the script and all dependencies, simulator assembly and asset SHA256 hashes, scenario/save input SHA256 hashes, seed, effective initial unlocks/inventory/map, nanosecond time, net inventory, call counts, API ticks, drone and surface tile state, stop reason, and script output. `initial_state` reflects the effective state after original `Farm` initialization, including mandatory base unlocks and filtering unavailable DLC for the scenario; `input_hashes` identifies the exact JSON bytes read. `goal` records explicit goals and `leaderboard_goal` records the official leaderboard goal. Reports are observation summaries, not full world-state checkpoints.

| Field | Meaning | Purpose |
| --- | --- | --- |
| `game_seconds` | In-game time advanced in the simulated world | Computing resource production rates, game tasks, and achievement windows |
| `efficiency.items.<resource>.net_change` | Actual net inventory gain (negative for net consumption) | Subtracts starting stock while preserving runtime material consumption |
| `efficiency.items.<resource>.net_per_game_second` | Net gain divided by elapsed game seconds | Continuous production comparisons and Reset route costing |
| Single-seed report `wall_seconds` | Real elapsed time for that run from preparation through report generation | Monitoring local runner compute overhead |
| `wall_phases` | Real elapsed time (seconds) for validation, setup, execution, and report construction | Validation is counted only on each worker's first run; process startup and JSON write can be measured externally |
| `command_seconds` in benchmarks | External wall-clock time of the full command from launch to exit, including startup, output, and cleanup | Measuring user wait time and comparing end-to-end command speed |

`efficiency.elapsed_game_seconds` equals `game_seconds`, covering initialization, execution, movement, growth, and synchronization. When the state snapshot is complete and elapsed time is positive, `efficiency.valid=true`; on errors, incomplete state from interruption, or zero elapsed time, rates are `null`. Reaching the game-time window normally or hitting the wall-clock budget cleanly between scheduler steps still reports observed average rates. This flag only indicates that rates are computable; it does not prove batch outputs have settled, nor does it authorize deployment. When unlocks are purchased mid-run, the whole-run average rate cannot represent the post-upgrade steady-state rate. For Reset investment comparisons, see [Reset Leaderboard Tech-Path Costing](../../leaderboard/README.md#reset-leaderboard-tech-path-costing).

`command_seconds` is recorded by external performance sampling. In multi-seed reports, top-level `wall_seconds` reflects total batch elapsed time while child reports record per-run elapsed time, which can overlap during parallel execution. For example, 20 game seconds in 1.391 single-run seconds and 1.706 command seconds means ~1.706 real seconds simulated 20 game seconds (~11.7× game speed end-to-end).

- `finished`: Script terminated normally. `goal_reached` separately evaluates inventory/unlock goals.
- `game_time_limit`, `wall_time_limit`, `api_call_limit`, `node_limit`: Budget exhausted; cannot be marked as full task completion.
- `error`, `hard_timeout`, `worker_error`: Failure. When snapshots are incomplete, `state_complete=false` and the run cannot serve as efficiency evidence.
- At most 10,000 script outputs are stored; excess count is recorded in `output_dropped`. Truncated output is never treated as complete output.
- `--trace` writes JSONL recording built-in call arguments, commit times, and return values; `wait_for` logs actual return values upon child completion. Tracing adds local wall-clock overhead without adding game ticks. Multi-seed runs automatically append seed suffixes to filenames.
- `achievement_verification=not_recorded`: Meeting resource or script conditions does not equal a Steam unlock.

## Source-Level Cost Report

Pass `--hot-spots costs.json` to emit actual costs grouped by module path, source line, call path, and drone slot ID:

```bash
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus_single.py --leaderboard cactus_single --seed 1 --seconds 60 --wall-seconds 10 --hot-spots costs.json --json report.json
```

Disabled by default. Multi-seed runs produce `costs.seed-<seed>.json` linked to each seed and `hot_spots` path in the main report; keep both files together since the main report stores scenario, assembly, and asset provenance while the cost file stores dependency source hashes. Output paths must not overwrite scripts, scenarios, reports, or traces, and cannot be combined with `--syntax-only`. Collection adds wall-clock overhead without adding game ticks.

| Cost Field | Definition |
| --- | --- |
| `hot_spots[].interpreter_nodes` | Number of original AST execution observations; not equal to charged ticks |
| `hot_spots[].interpreter_ticks` | Exclusive interpreter ticks directly charged at this line; not double-counted onto callers |
| `hot_spots[].api_calls`, `completed_api_calls` | Built-in calls initiated / completed; includes `range`, `get_time`, etc., not just game actions |
| `hot_spots[].api_ticks` | Actual completion ticks of built-in calls, separate from interpreter ticks; reconciles with main report API totals |
| `hot_spots[].call_path` | Call path formed from module and function names; `<module>` denotes module initialization |
| `drones[].wait_for_latency_game_seconds` | World-time latency for this drone slot from issuing `wait_for` to receiving the result, including scheduling wait |

`hot_spots` is sorted descending by actual interpreter ticks by default. The same source line is split across distinct drone slots or call paths; reused slot IDs accumulate together. `pending_api_calls`, `state_complete`, and `execution_finished` mark observation boundaries—stopping at a time window is not a full-task ledger.

Total elapsed time always comes from `game_seconds` / `nanoseconds` advanced by the original scheduler; per-drone costs and waits overlap and must not be summed to estimate world time. The current report does not provide complete Idle attribution or a critical-path graph. On 2026-11-13, three-seed single-drone cactus runs with profiling off vs. on and before vs. after changes matched identically in time, inventory, state, and output, and all 8 archived real-game replays passed; multi-drone cactus seed 1 matched at 34.75345086 seconds across both runs covering 32 drone slots, with exact API and node count reconciliation and 43.39909728 cumulative `wait_for` seconds. These are targeted local checks and do not constitute fresh live-game validation. For transformation workflows and boundaries, see [Costing and Code Generation](../../leaderboard/interpreter_cost_notes.md#母版与固定代码生成).

## Structure and Provenance

| File | Responsibility |
| --- | --- |
| `Native/*.cs` | Automatically extracted original mechanics, interpreter, and scheduler source |
| `UnityValues.cs`, `HeadlessHost.cs`, `HostUtilities.cs` | Headless value types and asset/log/script host isolating display dependencies |
| `AssetLoader.cs`, `data/assets.json` | 202 original game assets restoring object references, fields, and OnEnable/Start lifecycles |
| `SimulationScenario.cs` | Unlocks, inventories, and official leaderboard scenarios |
| `SimulationWorker.cs`, `SimulationMonitor.cs`, `ExecutionProfile.cs` | Execution, budgets, progress, tracing, and optional source-level cost profiling |
| `SimulationOptions.cs`, `SimulationSupervisor.cs`, `SimulatorCli.cs` | CLI, out-of-process parallelism, hard timeouts, and JSON reporting |
| `import_native.py`, `export_assets.py` | Development-time source and asset generators; not invoked at simulation runtime |
| `fixtures/`, `verify.py` | Archived real-game scripts and observation replays without launching the game |

Source code was initially imported from local original `Core.dll` and `Utils.dll`; on 2026-11-18, it was re-audited against build 26732695 and cost-affecting deltas were ported (mining speed reset by actual 50% to `1.5^max(N-1,0)` uniformly divided by initial `1.5`, list destructuring charged 1 tick, aliased imports charged dynamically per call, free debug functions costing at least 1 tick when called non-statically, `set_world_size` prevented from shrinking below 2 tiles, and leaderboard scripts exceeding 100,000 nodes erroring out and cancelling the run), while remaining diffs were UI and error-handling changes with no timing impact. Original author code retains its original attribution; generated files are not independently rewritten algorithms. Binary SHA256 hashes are stored in `source_assemblies` inside the asset snapshot, and decompiled text SHA256 hashes are stored in `Native/source.json`. Both importer and exporter lock to this version; game updates require re-auditing adaptations and replay results rather than merely swapping assets.

To regenerate source files, decompile the two assemblies above into `Core.cs` and `Utils.cs` with ILSpy, then run:

```bash
python local_simulator/headless/import_native.py <decompiled-source-dir>
uv run --with UnityPy --with TypeTreeGeneratorAPI python local_simulator/headless/export_assets.py local_simulator/headless/data/assets.json
```

Game paths are resolved centrally via `game_mcp`'s config module. Generation reads only game installation files and never reads or writes `Save0`. All edits to `Native/` must go through the importer. Adaptations include removing Unity frame waits, adding repeatable CLI seed mode, interpreter observation hooks, asset lifecycles, and headless diagnostics; mechanics algorithms are never replaced with approximate models.

After rebuilding, replay the 8 archived real-game evidence fixtures:

```bash
python local_simulator/headless/verify.py --output replay.json
```

In WSL, also pass `--dotnet '/mnt/c/Program Files/dotnet/dotnet.exe'`. Each fixture has an 8-wall-second budget across two parallel processes. The 4 current-build fixtures require nanosecond-exact timing and byte-identical output; the 4 legacy-mechanics fixtures require verbatim output matching and are listed separately by version so they are not mistaken for full current-build coverage. `verify.py` is a development tool; routine simulations should invoke the C# assembly directly.
