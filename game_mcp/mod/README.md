# TFWR Oracle Runner

English | [简体中文](README.zh-CN.md)

Enables external Python tools, editors, and automation workflows to invoke the real script execution entrypoints of *The Farmer Was Replaced* and collect execution status, leaderboard times, and resource snapshots.

The mod integrates with the game via BepInEx 5 and Harmony, with Thunderstore dependency `BepInEx-BepInExPack-5.4.2305`. It executes existing script windows inside the save rather than providing an external Python interpreter.

The client and local simulator are obtained from the GitHub repository; the Thunderstore package installs only the game mod. Background control interfaces require a protocol 2+ DLL.

Current source targets Steam build 26462009, routing native output through the current `MainSim` instance logger. The game's `Saver.Save(MainSim)` signature changed to return `Task<bool>`; DLLs compiled against the legacy `bool` signature throw `MissingMethodException` and block requests including `prepare`. `quit` waits for save confirmation before publishing completion and exits only after the request's terminal state is persisted to disk. Rebuild and replace the DLL against the current game assemblies, then restart the game to load it; this fix has shipped in release 0.2.3 and later.

## Background Control

`prepare` stops current execution, dismisses any open result screen, enters the workspace, and returns `workspace_ready=true`. Regular script requests also auto-enter the workspace from the main menu; if another script is already running, a regular request waits rather than interrupting it.

`quit` stops execution first, then invokes the game's save and exit entrypoints; if a confirmation dialog appears during saving, the game stays open and reports failure. The mod persists the terminal request state before exiting, and the client returns `game_exited=true` once the process terminates. Call `quit` when finishing a session if no live verification is planned soon.

```bash
python3 game_mcp/tools/run_real_game_script.py --action prepare
python3 game_mcp/tools/run_real_game_script.py --action quit
```

When an active external request exists, `--replace` is required; an existing terminal state must have its result collected first. When no external request is pending, the main menu and manual leaderboard result screens are left untouched.

## Version History

See [CHANGELOG.md](CHANGELOG.md) for per-version changes.

The local simulator in the repository provides predictions only—see [Simulator Validation and Limitations](https://github.com/MengLeiFudge/TFWR_Simulator/blob/master/local_simulator/headless/validation.md) for accuracy and verified coverage. Candidate strategies still require live-game verification.

## Installing with R2

1. Install the BepInExPack dependency above into your TFWR profile in r2modman.
2. Search for `TFWR_Oracle_Runner` in R2's online mod list, select the package by author `MengLei`, and install it (or import a release ZIP).
3. Launch the game via R2's modded launch button, or launch through Steam with the INI configuration below; external requests handle entering the workspace.
4. Check `BepInEx/config/mlj.tfwr.oracle-runner.cfg` and `BepInEx/LogOutput.log` inside the profile. The log prints the actual `state_file=` path.

Fresh configs default to `AutoPlayMainMenu=false`, leaving the main menu open when no external request is present. Set it to `true` to enter the workspace immediately on launch; existing configs keep their previous value.

For manual installs, use the `BepInEx` folder inside the game installation directory. BepInEx 5 and 6 have different plugin entrypoints, and this release requires BepInEx 5; when migrating, use a separate R2 profile so loader core files are not mixed. Update the client and mod together so both honor the file-lock protocol.

## Connecting the Python Client

Obtain the client from the [TFWR_Simulator repository](https://github.com/MengLeiFudge/TFWR_Simulator). Python 3.11 or newer is required. Run the commands below from the repository root (replace `python3` with `python` on Windows).

Fill in your local paths in the repository `.env`:

```env
TFWR_GAME_ROOT=D:\Steam\steamapps\common\The Farmer Was Replaced
TFWR_SAVE_ROOT=C:\Users\YourName\AppData\LocalLow\TheFarmerWasReplaced\TheFarmerWasReplaced\Saves\Save0
TFWR_BEPINEX_ROOT=C:\Users\YourName\AppData\Roaming\r2modmanPlus-local\TheFarmerWasReplaced\profiles\Default\BepInEx
```

`TFWR_BEPINEX_ROOT` points to the selected profile's **`BepInEx` directory**. You can find it by opening the profile folder from R2; paths vary by install method. When unset, the client defaults to `TFWR_GAME_ROOT/BepInEx`. It can also be overridden via `--bepinex-root`. WSL supports the Windows-style paths above.

Launch the game with that profile first, then call `prepare` or submit scripts. In R2 profile mode, the Python client only attaches to an existing game process; agents may follow the launch steps below when authorized for a live-game task.

To launch an R2-installed mod via Steam:

1. While the game is closed, back up `doorstop_config.ini` in the game directory.
2. Keep `enabled = true` and set `target_assembly` to the absolute Windows path of `core\BepInEx.Preloader.dll` under the chosen `TFWR_BEPINEX_ROOT`, verifying that the DLL exists. Point to the BepInEx Preloader, not the Oracle plugin DLL.
3. Launch the game via the Steam library or open `steam://rungameid/2060160`.
4. Check the selected profile's fresh `LogOutput.log` to confirm Oracle loaded and `state_file` points to the right location; after leaderboard runs, also verify Steam initialization and submission results.
5. Call `--action quit` when done to save and exit cleanly. Steam Cloud save conflicts must be resolved by the user—never auto-select on their behalf.

Check status:

```bash
python3 game_mcp/tools/run_real_game_script.py --status-only
```

Run an existing script `my_script.py`, wait for completion, and print results:

```bash
python3 game_mcp/tools/run_real_game_script.py --target-script my_script --total-timeout 600
```

Submit a request only and exit immediately:

```bash
python3 game_mcp/tools/run_real_game_script.py --target-script my_script --total-timeout 60 --request-only
```

`--request-only` refuses to overwrite an active request by default; pass `--replace` to replace one explicitly. Terminal states (`done`/`failed`/`superseded`) are not active requests and can be overwritten by a new request. For AI callers, use the `--action submit/status/wait/cancel/result/health` JSON task interface, which supports idempotent submission and result archiving over the same DLL protocol. Legacy text wait mode waits for `idle` first. This repository's leaderboard runs use `lb_start`-derived entrypoints; see the [Orchestrator Guide](https://github.com/MengLeiFudge/TFWR_Simulator/blob/master/game_mcp/README.md) for parameters and task lifecycle.

## Leaderboard Screen and Steam Data

After a manual run ends, the result screen remains open until the user presses OK or Esc. Before starting an external request, the mod dismisses any existing result screen; result screens produced by external requests are auto-dismissed by the mod. `simulate()` shares the game's execution overlay, but does not grant permission to dismiss subsequent manual result screens.

The score list on the right side of the result screen is fetched from Steam by the game itself, independently of the mod's auto-OK handling. In the logs, `steam_leaderboard load` records Steam initialization status, `find` records the leaderboard lookup result, and `entries` records whether list download failed and the entry count. When `initialized=False`, the game will not issue queries; check the Steam client and launch path first.

Launching the game EXE directly on a local machine reproduced Steam staying uninitialized with a blank result list. After cloud sync recovered and the same mod was launched through Steam, initialization succeeded, leaderboard lookup succeeded, and 300 entries downloaded cleanly, while manual result screens displayed normally and stayed open. Always launch the game through normal Steam/R2 paths after replacing the DLL. Steam Cloud sync prompts are handled by the user; the mod never selects saves on their behalf.

## Configuration

Config file: `<BepInEx root>/config/mlj.tfwr.oracle-runner.cfg`.

The `General` section holds everyday toggles; the `Advanced` section controls internal runner timings and normally needs no changes.

| Section | Setting | Default | Purpose |
| --- | --- | --- | --- |
| General | `Enabled` | `true` | Enables the runner |
| General | `AutoPlayMainMenu` | `false` | Whether to enter the workspace automatically when no external request is pending; request preparation is not restricted by this |
| General | `AutoOkLeaderboardResult` | `false` | Presses OK as soon as a leaderboard result screen appears, for external queues waiting on run completion |
| General | `AutoImportNewScripts` | `true` | Automatically imports `.py` files copied directly into the active save directory (both on load and while idle in workspace), stacking them in alphabetical order at the initial position and folding (minimizing) them by default without disturbing existing windows |
| Advanced | `DefaultTargetScript` | `lb_start` | Script window used when a request omits `target_script` |
| Advanced | `StartupPollIntervalMs` | `250` | State-file sync interval; minimum effective value 50ms |
| Advanced | `ScriptReadyTimeoutSeconds` | `0` | Wall-clock limit (0–3600s) for waiting on workspace readiness, an idle runner, or stop completion; 0 means unlimited and the request stays `requested` |
| Advanced | `MaxRunSeconds` | `0` | Unconditional wall-clock cap (0–86400s) for a single `run`; 0 means unlimited. Measured by elapsed run time without checking client liveness |
| Advanced | `SaveTimeoutSeconds` | `10` | Maximum wait for saving (0–60s); 0 means unlimited |
| Advanced | `RequestStopGracePeriodSeconds` | `3` | Grace window after stopping to observe `StopMainExecution()` taking effect |

## File Protocol

The state file lives at `<BepInEx root>/config/mlj.tfwr.oracle-runner.state.json` and carries control state only. Minimal request:

```json
{
  "request_id": 1,
  "status": "requested",
  "target_script": "my_script",
  "started_at": null,
  "finished_at": null,
  "last_error": null
}
```

- `request_id` is a monotonically increasing non-negative 32-bit integer; allocating a new ID and submitting must happen within the same lock acquisition.
- `run` takes no time parameter: once started, the mod watches the script until it finishes naturally and writes `done`; to stop it, the client writes `stop_requested` for the same request. Guarding against runaway scripts if a client disconnects is handled solely by `Advanced.MaxRunSeconds` (default `0`, unlimited).
- Omitting `command` or setting it to `run` executes a script. Control commands: `prepare` (stop in an idle workspace), `save` (save only, keep game open), `quit` (exit after save confirmation, equivalent to `save` + exit), `play`, `stop`, `ok`, `open`, `close`, `minimize`, `unminimize`, `dock`, `arrange`, `list`. The mod writes back `protocol_version=4`.
- `minimize`/`unminimize` collapse or expand a single window; `dock` attaches `target_script` to the tail of `second_script`'s chain; `arrange` rearranges **only** the explicitly specified scripts (comma-separated in `target_script`, optional `second_script` dock anchor) in order and folds (minimizes) all of them in one click without disturbing any other window.
- Immediate commands (`play`, `stop`, `ok`, `list`, `minimize`, `unminimize`) do not wait for idle—they execute on the frame received and write back their terminal state immediately (`stop` actively halts the running program).
- `save`, `quit`, `open`, `close`, `dock`, and `arrange` share the async save pipeline and only write their terminal state after save confirmation, governed strictly by `Advanced.SaveTimeoutSeconds`. On timeout, unconfirmed save, or an unclosed warning dialog, the request fails while preserving current state (background saving may still finish). Cancelling or superseding a request cancels exit without rolling back an in-flight disk save. If the state file vanishes during saving, a warning is logged and exit is aborted; on state read errors, the wait handle is kept with periodic warnings until reads recover.
- `open` reads source code from `code_file` (rejected if over 1 MB) and docks against `second_script` (default `stand`); `open`/`close`/`minimize`/`unminimize`/`dock`/`arrange` require `target_script`, and `dock` also requires `second_script`. `arrange` requires at least one explicit script name (comma-separated in `target_script`), stacks only those windows in order (optionally docking the head onto `second_script`), and minimizes all of them; `list` writes the window list to `result_text`.
- `protocol_version` is published solely by the mod and is read-only for clients; including or omitting it in requests has no effect. Unrecognized `command` values produce `failed` on both new and old DLLs, so clients do not need to declare a protocol version up front.
- Duplicate or stale `request_id` values are no longer silently dropped: the mod writes `failed` with `last_error` stating the highest processed ID so the client knows to use a larger ID.
- If the workspace is ready but the target window does not exist, the request fails immediately; all other waits (not in workspace, another script running, confirmation dialog open) stay `requested`—set `ScriptReadyTimeoutSeconds` to a positive value for a hard fallback timeout.
- Terminal states (`done`/`failed`/`superseded`) are not active requests and can be overwritten by a higher request ID; only `requested`/`running`/`stop_requested` are active. The mod does not auto-archive prior results; this repository's client enforces archiving before overwriting (see [Orchestrator Guide](https://github.com/MengLeiFudge/TFWR_Simulator/blob/master/game_mcp/README.md)).
- Live fields (`executing`, `leaderboard_running`, `leaderboard_screen`, `saving`, `busy_windows`) refresh every poll cycle without clobbering request fields. `saving` reads native `Saver.IsSaving` directly and continues reflecting background writes even after timeout or cancellation—always wait for `saving=false` before modifying save files. `busy_windows` reports only running windows known to the mod and may be empty when another window is started manually.
- When `AutoOkLeaderboardResult=true`, any leaderboard result screen is dismissed immediately for external queues waiting on completion; when `false`, only result screens belonging to this mod's requests are auto-dismissed.
- Normal script flow is `idle → requested → running → done/failed`; returning to `idle` is an optional client convention to keep the state file readable and is not enforced by the mod. Fast control requests can transition directly from `requested` to a terminal state with start/end timestamps.
- A `requested` or `running` task can be transitioned to `stop_requested` for the same request ID; once stopped, it enters `failed` with the stop reason recorded in `last_error`.
- A larger request ID supersedes an older request; the mod itself never writes `superseded`—clients infer it upon observing a larger ID and refrain from acknowledging or clearing the newer request.
- Mod-side state updates are queued and merged with live fields on the next sync tick for a single atomic write; write failures retain the snapshot and retry. Execution monitoring and leaderboard observation still run every frame.

Both sides protect read-modify-write cycles by exclusively creating `<state-file>.lock` (`FileMode.CreateNew` in C#, `O_CREAT | O_EXCL` in Python). While holding the lock, each side re-reads the state, writes to a temporary file in the same directory, atomically replaces the state file, and releases the lock. On contention or I/O errors, the mod defers to the next poll tick without sleeping on the main thread; the client performs bounded retries.

Custom clients must follow the same lock protocol; overwriting JSON directly provides no concurrency safety. Cancellations and terminal acknowledgments must also verify the active request ID. You can reuse `request_script_run`, `request_script_stop`, and `acknowledge_terminal_state` from the Python module.

If a process crashes and leaves a `.lock` file behind, stop the game and all clients first, then remove the stale lock and restart. Neither side steals locks based on lock age. Invalid JSON or unknown states report an error instead of resetting as a fresh session.

## Design Rationale

A live game instance is fundamentally different from a local simulator, and the protocol reflects that boundary:

- **Single-instance, serial**: Only one script runs at a time, and workspace entry, result screens, and saving all share a single timeline. Local simulation saturates all CPU cores and finishes a board in minutes, whereas the same session in-game can take two hours. The game side therefore exposes asynchronous commands only—submit returns immediately, and clients poll by ID whenever they want.
- **Game seconds vs. wall-clock seconds**: Leaderboards settle only after accumulating at least 7200 game seconds and finishing the final run. Speedup only changes wall-clock time. Script completion, save timeouts, startup readiness, and runaway guards are configured independently.
- **Forced stops never produce scores**: A run cut off by an external clock is incomplete and records `failed`; only a naturally finished script writes `done` and counts as a result.
- **Asymmetric failure cost**: A failed local simulation costs a few minutes; a failed live run wastes a two-hour session and risks polluting leaderboard standings. Monotonic request IDs, mod-only terminal transitions, and separated result archiving exist so you can always audit exactly what happened.
- **Wall-clock limits only prevent runaways**: External clocks only intervene on client disconnects or infinite loops, so those caps default to disabled or generous bounds and never enter score semantics.

## Output

- Game `output.txt`: script prints and native game output, derived from `TFWR_SAVE_ROOT`. Skipped by default while running to avoid contending with the game's write handle.
- `<BepInEx root>/LogOutput.log`: mod lifecycle events, leaderboard completed runs/summaries, per-second `item_snapshot` entries, and failure diagnostics. Flushed to disk before the mod syncs terminal state.
- Unity `Player.log`: engine logs and exception stack traces, located in the same persistent data root as `output.txt`; inspect alongside the BepInEx log when diagnosing issues.

The client reads newly appended complete log lines by byte offset, carrying partial trailing lines across reads and re-reading if the file is rotated or truncated. Because the game clears `output.txt` when starting a script, it is read from the beginning after completion; pre-start failures read only appended diagnostics. Final collection reads all three outputs and acknowledges the matching request inside a single file transaction so a new request cannot wipe outputs prematurely.

Once the first run of a live leaderboard session completes, the mod emits `leaderboard_eta_real_seconds` in `item_snapshot`. It estimates remaining runs from the mean game duration of completed runs, converts remaining game time using the observed real-time progression rate between the last two snapshots, and includes completion of the final run. This field is omitted during `simulate()`, pauses, zero progression, or insufficient samples.

In-run percentages and `estimated_total_game_seconds` are linear inventory-growth projections and do not substitute for leaderboard scores. Batch-harvest strategies may be unestimable prior to harvest; after the first run finishes, output switches to the true completed-run mean, and cancellation summaries are never mixed into scores.

## Display Frame Rate and VSync

If Unity `Player.log` logs `using refresh rate causes time drift` or `vsync is broken` while actual FPS remains in the hundreds with VSync enabled, open `Esc → Options → Graphics → Frame Rate` in-game and set a fixed `60 fps`. Return to the workspace, verify on-screen FPS sits near 60, and confirm that neither `Player.log` nor BepInEx `LogOutput.log` appends the warning again.

This is a Unity display-timing fallback notice. Fixing the frame rate is a verified local workaround that requires neither restarting the game nor adding a global graphics patch to the mod; the game persists the setting to `options.txt` in the persistent data directory. Display FPS, wall-clock compute speed, and in-game script time are tracked separately—never use FPS as a proxy for strategy performance.

## Building and Packaging

Use the Windows .NET SDK and pass the game and BepInEx 5 directories as MSBuild properties (the BepInEx directory can come from an R2 profile or an extracted BepInExPack):

```powershell
dotnet build game_mcp/mod/TFWROracleRunner.csproj -c Release -p:TFWRGameRoot="D:\Steam\steamapps\common\The Farmer Was Replaced" -p:TFWRBepInExRoot="C:\path\to\profile\BepInEx"
```

In WSL, invoke `dotnet.exe` and still pass Windows paths for both properties. MSBuild also honors process environment variables `TFWR_GAME_ROOT` and `TFWR_BEPINEX_ROOT`, though it does not read the repository `.env`.

Alternatively, run `py -3 game_mcp/tools/build_game_mod.py` on Windows; this wrapper reads `.env` and existing environment variables through the Python orchestrator to locate the repository, game, and BepInEx (requires Windows Python 3 via `py -3` and `dotnet.exe` on `PATH`). Any extra MSBuild arguments can be appended directly.

To package a Thunderstore/R2 ZIP:

```powershell
dotnet build game_mcp/mod/TFWROracleRunner.csproj -c Release -t:PackageThunderstore -p:TFWRGameRoot="D:\Steam\steamapps\common\The Farmer Was Replaced" -p:TFWRBepInExRoot="C:\path\to\profile\BepInEx"
```

Artifacts are written to `game_mcp/mod/bin/Release/netstandard2.1/`. The ZIP contains the manifest, README, MIT license, icon, and mod DLL; the loader comes from the dependency pack, and game assemblies are used as compile-time references only.

Publishing uses `game_mcp\mod\publish_mod.ps1`: default `-Check` verifies version consistency across all four locations and byte-for-byte package contents, `-Publish` uploads via the fixed machine-installed `tcli 0.2.4` (`%USERPROFILE%\.dotnet\tools\tcli.exe`, using `THUNDERSTORE_TOKEN_MengLei`) and verifies remote state, and `-Verify` checks an already-published release. Activation status is determined by the package API's `latest` entry, as the version endpoint can lag behind by seconds to minutes after publishing; total wait duration is bounded by `-WaitSeconds` (default `30`).

## License

This mod is licensed under the MIT License; see `LICENSE` inside the package for full terms. BepInEx, Harmony, and game assemblies remain subject to their respective owners' licenses.
