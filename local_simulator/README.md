# Local Simulator

English | [简体中文](README.zh-CN.md)

`local_simulator/` provides two full-script simulators alongside simplified C# action models (Dinosaur, Cactus, Companion) for budget screening:

- **[Rust Simulator (`tfwr-sim/` fork submodule)](tfwr-sim/README.md)**: Standalone bytecode-VM simulator for fast batch sampling, fixed-seed screening, `--vm-scale` / `--act-cost` / `--poll-ripe` counterfactual upper-bound tests, and large-sample stress tests across all 30 official leaderboards (built locally via `cargo build --release --locked --ignore-rust-version` under `local_simulator/tfwr-sim`, or `cargo build --release --locked` on Rust 1.99+).
- **[C# Headless Simulator (`headless/`)](headless/README.md)**: Directly executes the original game language, scheduler, and world source code; required for `--syntax-only` static import validation, `--hot-spots` tick profiling, `--barrier-trace` multi-drone diagnostics, custom `--preset`/`--save`/`--item`/`--unlock` scenarios, and fallback verification immediately after a game update.

`local_simulator/headless/session.py` and `fast_screen.py` default to `--backend auto`: Stage 0 syntax checks always run through the original C# parser, standard leaderboard runs (including `--vm-scale` / `--act-cost` / `--poll-ripe` counterfactuals) automatically route to the compiled Rust binary when available, and runs with `--hot-spots`/`--barrier-trace`/custom `--extra` flags (or explicit `--backend csharp`) run on C#. Because the two simulators use different deterministic RNG streams for seeded mode, baseline and candidate reports in the same paired comparison must always use the same backend (`pair_report.py` enforces this via `environment.backend`).

It runs without launching the game and serves as the primary validation path for scripts. CPython behavior cannot be used as a reference for game syntax. Capabilities and accuracy are specified separately:

- The [C# full script simulator](headless/README.md) supports above-ground, underground, multi-drone execution, and all 30 official leaderboard scenarios. See the [Validation Record](headless/validation.md) for verified methods, archived real-game replays, performance, and remaining boundaries.
- The C# action models below only validate simplified mechanics and action budgets; they do not execute game scripts. See the [Randomness Study](randomness.md) for RNG comparison coverage.
- Final ranking conclusions are still governed by real-game results produced via `game_mcp/`.

Pick a regular farm entry point from [Resource Farming Scripts](../resource_farming/README.md), or reproduce leaderboard scenarios using [Leaderboard Scripts](../leaderboard/scripts/README.md).

## Simulation Accuracy and Validation

The goal of the script simulator is to load the exact scripts used in-game and, under identical initial conditions and a single seed, reproduce the game's `simulate` execution, resources, RNG trajectory, and timing as closely as possible. Official resource leaderboards and Reset use a system cryptographic RNG and cannot be replayed exactly by a local seed. The initial long-horizon validation window is about 900 game seconds, requiring single-run absolute time error below 1 second while checking intermediate states and the first divergence; multi-seed averages or end-of-run error cancellation are not substitutes. Passing scope must correspond to a specific build and fresh replay evidence; archived replays are not counted as new live-game runs.

**Leaderboard simulation scores estimate the long-run expected single-run completion time.** Using the leaderboard's initial conditions and default game randomness, the sampler automatically runs until reaching at least 7200 cumulative game seconds and at least 12 completed runs. Reports must include run count, mean, standard deviation, and standard error; single-run results are for directional screening only. Simulator accuracy validation still uses same-seed long-horizon step-by-step replays, recording the first divergence and error within 900 game seconds. See [Estimating Expected Run Time](headless/README.md#estimating-expected-run-time) for the sampling methodology.

By default, validation checks return values, state transitions, resource consumption, RNG draws, and time costs per game API/method, followed by directly related boundaries and interactions; it does not run full leaderboard scripts for every board just to validate the simulator. Method-level coverage does not imply all crops, parameter combinations, and multi-drone interactions are covered. See the [Validation Record](headless/validation.md) for scope.

Known discrepancies must note direction, scenario, and evidence. Locate the first divergence in script operations, event ordering, and RNG stream rather than applying empirical scaling factors to full-run times. When errors or uncovered semantics could change candidate ordering, model conclusions are not used to rank candidates; final scores must still be confirmed via real-game leaderboard runs. The simplified C# action models continue to serve solely for mechanism budgeting and distribution screening.

## Running Cactus Scripts Directly

After installing .NET 10, build from the repository root and run the assembly directly:

```bash
dotnet build local_simulator/headless/TFWRSimulator.csproj -c Release
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus_single.py --seed 1 --seconds 30 --wall-seconds 10
```

In WSL, use Windows `dotnet.exe`. Output includes simulated game time advanced, net inventory, API counts, source hashes, and stop reason. Use `--preset max/all/reset` to select unlocks, `--item` and `--unlock` to override materials and levels, `--save` for read-only import of unlocks/inventory, or `--scenario` to specify a preset/override combination. Underground leaderboards use options such as `--leaderboard mushrooms_single`. See the [C# Entry Point Guide](headless/README.md) for full parameters, budgets, and trace semantics.

## Running C# Action Models

The current project uses the locally available .NET SDK targeting `net10.0`.

```bash
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- all
```

The C# project also provides a bounded benchmark for the underground kernel to check performance limits of array state, explosion propagation, and cave-in propagation:

```bash
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- underground-kernel --steps 1000 --max-depth 4096
```

This command is a historical synthetic benchmark that only exercises data structures and propagation paths; it does not execute real scripts and cannot be used as simulator performance or correctness validation evidence. Real scripts should always use `headless/`.

Run an individual model:

```bash
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 50
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --chase-limit-num 9 --chase-limit-den 25
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --extra-chase-limit-num 3 --extra-chase-limit-den 8 --extra-chase-min-apple-x 8
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --fill-step-num 1 --fill-step-den 2
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --phase-stats
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --cycle-adjacent-max-skip 16
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --use-move-result false --cycle-greedy-shortcut-max-skip 4
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --fill-step-num 14 --fill-step-den 15 --recover-detour
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --cycle-bfs-shortcut
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --check-tick-cost 1
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --use-move-result --check-tick-cost 1
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --use-move-result --cycle-wait-stats
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --cycle-entry-stats
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --chase-vertical-use-move-result
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --chase-skip-left-x 1
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --recover-west-stop-x 1
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --recover-bfs-to-origin
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --chase-limit-num 362 --chase-limit-den 1000 --recover-south-edge-probe
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --chase-limit-num 362 --chase-limit-den 1000 --recover-south-edge-cycle
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- dinosaur --size 32 --runs 100 --policy lb-current-game --recover-use-move-result
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- cactus --size 32 --samples 2000
dotnet run --project local_simulator/TFWRMechanismModel.csproj -- companion --size 5 --crop grass --accept bush --target 4,3 --blocked 4,4
```

## Leaderboard Screening Criteria

First convert the current public #1 time into a primary-mechanism budget, then follow [Strategy Selection and Elimination](../leaderboard/README.md#strategy-selection-and-elimination) to enumerate directions, verify mechanics, and calculate full costs and gain confidence. #3/#10 and top-rank distributions serve as references, while every leaderboard targets #1; see the [Leaderboard Progress Summary](../leaderboard/leaderboard_progress.md) for current status. Models are run manually and do not auto-trigger deployment; real-game runs require explicit user authorization, or a valid simulation `≤ 2×#1` that is faster than the account's public best record. When differences approach model error, defer to real-game runs under the admission gate, with live return values and outcomes taking precedence.

- Resource leaderboards focus on effective harvest cycle time, companion hit rate, reroll count, and support maintenance actions.
- Dinosaur focuses on total movement budget to collect all `1023` apples, per-phase move/apple, action ticks, and collision rate.
- Cactus focuses on moves, swaps, and measures needed to complete sorting, plus the parallel wall-clock lower bound.
- The simplified C# action models below exclude script interpretation, `1t` checks, logging, and local search costs from `action_ticks` by default; Dinosaur supports `--check-tick-cost` for diagnostic budgeting. The C# full script simulator charges original interpreter operation costs and uses the original scheduler for drones and timed events.
- Only prioritize `1t` call compression when action structure is already close to the target budget or the gap between candidates is small; otherwise improve the strategy structure first.

## Current Models

### Dinosaur

- `lb-current-game` is an action proxy for early apple chasing followed by a fixed Hamiltonian cycle, preserving the one-step delay mechanic along with the updated `DinosaurHat.FindFreeCells/TryChooseTarget/OnMove` and last-apple observation rules. It does not execute the official script and does not guarantee identical per-seed trajectories or full run times.
- Default Dinosaur options currently match `lb_dinosaur.py` in this repository: `chase_limit=9/25`, `fill_step=15/16`, recovery detours along the Hamiltonian path, and using the `move()` return value instead of pre-move checks. To reproduce the old baseline, explicitly pass `--chase-limit-num 1 --chase-limit-den 3 --fill-step-num 1 --fill-step-den 1 --recover-detour-max-steps 0 --use-move-result false`.
- Other Dinosaur policies remain abstract snake models used only for coarse screening of GIF / Hamiltonian shortcut ideas and cannot be migrated directly into real scripts as proven conclusions.
- Default output includes `lb-current-game`, `cycle`, `gif-safe-chase`, `gif-bfs-safe-chase`, and `hamilton-shortcut-probe`.
- `gif-safe-chase` is a lightweight neighbor rule: advance only in Hamiltonian order without crossing the actual tail window.
- `gif-bfs-safe-chase` is a local theoretical candidate closer to the GIF: it uses BFS to find Hamiltonian-monotone short paths to apples within the safe window; it only validates the action-model direction and has not been compressed into a call structure affordable in game scripts.
- `hamilton-shortcut-probe` is a screening probe, not a verified safe rule; a non-zero collision rate indicates the shortcut breaks subsequent recovery structure.
- `--policy <name>` runs a single Dinosaur policy to avoid running expensive candidates together.
- `--chase-limit-num` / `--chase-limit-den` apply only to `lb-current-game`, screening the early apple-chase threshold `length < size*size*num/den`; the model uses multiplication to avoid integer-division truncation of the Python script's floating-point threshold.
- `--extra-chase-limit-num` / `--extra-chase-limit-den` apply only to `lb-current-game`, screening an extra chase window beyond the base `chase_limit` for gated apples only; disabled by default (`0/1`).
- `--extra-chase-min-apple-x` applies only to the extra chase window, requiring apples in the extra phase to have a sufficiently large X coordinate so repeated low-X apples do not disrupt bottom-left recovery geometry.
- `--extra-chase-fill-step-num` / `--extra-chase-fill-step-den` apply only to the extra chase window, testing whether fewer `chase_fill` release steps can be taken during the extra phase; default `-1/1` reuses the base `fill_step`. Screening shows fewer release steps cause severe collisions and are not viable for scripts.
- `--fill-step-num` / `--fill-step-den` apply only to `lb-current-game`, screening what fraction of `length` steps `chase_fill` advances along the safe cycle each round; current default `15/16` matches the production script.
- `--chase-vertical-use-move-result` is a local negative probe: during vertical chase adjustment, try `move(North/South)` first and fall back to `West` on failure. The model showed fewer checks, but live request `749` failed to complete any leaderboard run within `300s`, so it is rejected for script adoption.
- `--chase-skip-left-x` is a local negative probe: skip chasing for the round when the target apple's X is below this value. It causes early low-X apples to be skipped indefinitely and stalls; it is not part of the active script design.
- `--phase-stats` outputs per-phase mean moves, action ticks, apple counts, and tick shares for `lb-current-game` to pinpoint which phase to optimize next.
- `--cycle-adjacent-max-skip` applies only to `cycle_finish` in `lb-current-game`, screening an O(4) shortcut that steps directly onto an immediately adjacent known apple within the forward Hamiltonian window; disabled by default (`0`).
- `--cycle-greedy-shortcut-max-skip` is a local negative probe: assumes `cycle_finish` continuously knows the next apple and uses O(4) neighbor checks to pick a direction closer to the apple within the forward Hamiltonian window. Screening shows it significantly increases wait steps and checks, getting worse as the window grows; rejected for script adoption.
- `--recover-detour` applies only to `recover_west` / `recover_south` in `lb-current-game` and is a legacy alias for one-step detour; current production script behavior defaults to `--recover-detour-max-steps <size*size>`.
- `--recover-detour-max-steps` applies only to recovery phases in `lb-current-game`, setting the maximum number of steps to detour along the Hamiltonian path when the primary direction is blocked.
- `--recover-west-stop-x` is a local negative probe: stop westward recovery at the given column and switch immediately to southward recovery. It breaks the bottom-left shape for the next `chase_fill` and is rejected by screening.
- `--recover-bfs-to-origin` is a local negative upper-bound probe: after each apple chase, attempt a bounded BFS back to `(0,0)` with virtual execution verifying the next Hamiltonian exit from the origin remains open. Used only to test whether routing directly to the origin yields structural gain; rejected by screening.
- `--recover-bfs-max-depth` / `--recover-bfs-max-nodes` bound the search size of `--recover-bfs-to-origin`; defaults are `64` and `size*size`, respectively.
- `--recover-south-edge-probe` is a local negative probe: tries a simple escape direction when `recover_south` is blocked heading South at `x=0`. Not part of the active script; enable only when needed for model screening.
- `--recover-south-edge-cycle` is a local negative probe: detours along the Hamiltonian path back to the left edge and resumes heading South when `recover_south` is blocked at `x=0`. Not part of the active script; enable only when needed for model screening.
- `--recover-use-move-result` is a local negative probe: tries `move(West/South)` directly during recovery instead of `can_move()` pre-checks. Failed `move()` costs `1` tick and alters tail-release timing; rejected by screening.
- `--cycle-bfs-shortcut` is a local upper-bound probe: assumes `cycle_finish` continuously knows the next apple and reuses Hamiltonian-monotone small-window BFS for shortcuts. Not directly portable to game scripts; `measure()` and search costs must be accounted for separately before adoption.
- `--check-tick-cost` is diagnostic only, folding script-side `can_move()` / `measure()` counts into `avg_total_ticks_with_checks` at the specified tick cost; defaults to `0` and does not modify `action_ticks`.
- `--cycle-use-move-result` applies only to the fixed `cycle_finish` phase, replacing `can_move()` pre-checks with `move()` return values to evaluate late-game `1t` check compression.
- `--use-move-result` applies to `update_and_move()` and fixed `cycle_finish` in `lb-current-game`, replacing pre-move checks with `move()` return values; outer `can_move(North/South)` calls needed for branching still count toward check totals.
- `--cycle-wait-stats` outputs the apple wait distribution in `cycle_finish`: average wait moves per apple, forward Hamiltonian distance distribution from head to apple, and Manhattan-neighbor hit rate, to evaluate whether local shortcuts have enough opportunity density.
- `--cycle-entry-stats` outputs average script length, grid dinosaur count, remaining apples, and early-phase moves / action ticks / checks upon entering `cycle_finish`, to verify whether early-phase changes truly save cost rather than shifting it to the second half.
- `--include-heavy` additionally runs heavier local probes; not part of the default validation entry point.
- `action_ticks` counts only `move()` action cost.
- Apple `measure()`, local pathfinding search, and other cheap checks are excluded from `action_ticks`; `can_move()` / `measure()` are reported separately as script check counts.
- `--max-moves` is a local anti-hang cap, not a game mechanic; a pure 32x32 cycle can require hundreds of thousands of moves, so the default is intentionally set well above that scale.
- Default `--runs` is intentionally small for fast screening; explicitly increase sample count when comparing close candidates.

Model basis:

- The updated `DinosaurHat.FindFreeCells()` pushes neighbors onto a stack in N/E/S/W order from the head and traverses the flat farm LIFO, excluding head, Dinosaur, and Apple; `TryChooseTarget()` samples by list index and excludes the new apple itself. See the [Decompiled Source Manifest](../references/DecompiledSource/source-manifest.json) for source version.
- `Apple.Measure()` normally returns the current apple's preselected `nextPos`; on the last apple, if the preselected tile is already occupied by a Dinosaur and only one free tile remains, it returns that free tile.
- `DinosaurHat.OnMove()` consumes the apple, spawns the next apple, and executes `ops -= floor(ops * 0.03)` only when leaving the current apple tile.
- At the end of each step, `DinosaurHat.OnMove()` checks `target.nextPos == oldPos` and reselects the target using the free-cell list prior to the body update; the action proxy preserves this exact candidate snapshot.
- `DinosaurHat.BoneCount()` counts `Dinosaur` entities on the grid; model completion uses grid dinosaur count rather than internal tail linked-list length.
- `Drone.Move()` returns a boolean; when movement is blocked, it returns `false` without calling `DinosaurHat.OnMove()` or changing drone position, at a scheduler failure cost of `1` tick. Therefore `lb_dinosaur.py` can replace some `can_move(dir)` pre-checks with `move(dir)` return values without altering its path.

### Cactus

- Simulates random cactus values `0..9`.
- Uses the window3 cocktail-style single-pass sorting proxy from the current `lb_cactus.py`.
- Sorts all rows first, then all columns.
- `action_ticks` counts only `move()+swap()`.
- `measure()` count is reported separately and not folded into action ticks.

Model basis:

- `Cactus.OnRestart()` in `references/DecompiledSource/Core/Core.decompiled.cs` uses `randomCactus.Next(10)`.
- `leaderboard/scripts/lb_cactus.py` currently sorts rows followed by columns.

### Companion

- Simulates type and position distributions of `Growable.ChooseCompanion()`.
- Default scenario matches the Bush-only check commonly used in single-hay / multi-hay analysis:
  - world size `5`
  - target `(4,3)`
  - blocked `(4,4)`
  - crop `grass`
  - accept `bush`
- Supports specifying eligible companion support tiles via `--support x,y;x,y`.
- Quote multiple coordinates in the shell, e.g. `--support '1,2;2,2'`.
- When support is unspecified, all tiles within Manhattan radius `3` of the target excluding target and blocked tiles are treated as eligible support.

Model basis:

- `Growable.ChooseCompanion()` resamples offsets in `[-3,3]`, requiring Manhattan distance `<= 3` and not the current tile.
- Companion type is drawn from `grass / bush / carrot / tree`, resampling until it differs from the current crop.

## Scope and Guidelines

- This tool is suited for eliminating theoretically unviable routes early.
- When a candidate performs comparably or better here, migrate it to `leaderboard/scripts/lb_*.py` for real-game validation.
- If real-game results conflict with this model, real-game behavior takes precedence and the model must be corrected.

## Decompiled Source of Truth and Native Sync

`references/DecompiledSource/` must match the current installed game build; `local_simulator/headless/Native/` contains game logic extracted from it.

```bash
python3 game_mcp/tools/refresh_decompiled_sources.py --check   # Check only; exit non-zero if outdated
python3 game_mcp/tools/refresh_decompiled_sources.py           # Default: re-decompile and rewrite manifest if outdated
```

The check compares the SHA256 hashes of `Core.dll`, `Assembly-CSharp.dll`, and `mscorlib.dll` in the Managed directory against `source-manifest.json`, and reads Steam's `appmanifest_2060160.acf` to report the build ID. `session.py` runs `--check` on startup and prints a notice if outdated.

To migrate `Native/`: diff the newly decompiled source against the previous revision (`git show` on the prior commit) and inspect each hunk by class; port only changes in extracted simulation classes such as `Execution`, `Farm`, `World`, and `Language`, ignoring out-of-scope UI and save classes (`MainSim`, `Logger`, `Saver`, `Menu`, `SaveChooser`, etc.). On 2026-11-17, build 26462009 was audited: the only simulation-relevant changes were local caching of `ProgramState` in `Execution` and the `null`-check order in `ImportNode`, both already up to date in `Native/`; all other changes were in non-extracted classes, so no `Native/` update was needed.
