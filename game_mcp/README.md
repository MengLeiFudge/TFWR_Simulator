# Game Control

English | [简体中文](README.zh-CN.md)

`game_mcp/` centralizes the game orchestrator and the [in-game mod](mod/README.md). The Python package `tfwr_orchestrator` handles deployment, request dispatch, and result collection.

Routine resource production uses the [single-file resource scripts](../resource_farming/README.md); leaderboard sync tools only operate on leaderboard scripts.

If you just want to know how to run the repository for the first time, start with the root `README.md`.  
If you want to understand what the Python orchestrator is responsible for, how the CLIs are divided, and how paths are resolved, read on here.

## Subproject Responsibilities

This subproject handles the following tasks:

1. Resolving `.env` / `TFWR_SAVE_ROOT` / `TFWR_GAME_ROOT` / `TFWR_BEPINEX_ROOT`
2. Deploying leaderboard scripts and generating `test.py` for AI leaderboard runs
3. Requesting script execution from the Unity mod via `state.json` and reading:
   - Game `output.txt`
   - `BepInEx/LogOutput.log`
   - Unity `Player.log`
4. Batch-caching public Steam leaderboard standings and combining them with local simulation results to generate the progress summary, public snapshot, and manual overview panel

## Directory Conventions

- `src/tfwr_orchestrator/`
  - Core business logic
- `tools/*.py`
  - CLI entrypoints
  - Argument wiring only; never duplicate business logic here

Current core implementation files:

- `src/tfwr_orchestrator/config.py`
- `src/tfwr_orchestrator/leaderboard_sync.py`
- `src/tfwr_orchestrator/real_game_runner.py`
- `src/tfwr_orchestrator/output_capture.py`
- `src/tfwr_orchestrator/leaderboard_cache.py`
- `src/tfwr_orchestrator/leaderboard_steam.py`

## Configuration Inputs and Path Resolution

Configuration is loaded by default from the repository root `.env`:

- `TFWR_SAVE_ROOT`
  - Points to the real `Save0` directory
  - Used to derive `gamesave/`
  - Used to derive game `output.txt` and Unity `Player.log`
- `TFWR_GAME_ROOT`
  - Points to the game installation directory
  - Used to locate the game EXE and game assets
- `TFWR_BEPINEX_ROOT` (optional)
  - Points to the `BepInEx` directory of a manual install or R2 profile
  - Defaults to `TFWR_GAME_ROOT/BepInEx` when unset
  - Used to derive `config/mlj.tfwr.oracle-runner.state.json` and `LogOutput.log`
  - Can be explicitly overridden at runtime with `--bepinex-root`

Additional notes:

- If a shell environment variable with the same name is set, it takes precedence over `.env`
- When running in WSL, you can keep Windows-style `C:\...` / `D:\...` paths; `config.py` automatically converts them to `/mnt/c/...` / `/mnt/d/...`
- The real-save link directory at the repository root is always named `gamesave/`

## CLI Entrypoints

### `refresh_gamesave_link.py`

Rebuilds the repository root `gamesave/` link pointing to the real `Save0`:

```bash
python3 game_mcp/tools/refresh_gamesave_link.py
```

### `sync_leaderboard_scripts.py`

Synchronizes leaderboard scripts. When writing to `gamesave/`, it checks idle state and performs the copy within the same state lock, automatically backing up overwritten files to `.codex/tmp/leaderboard-sync/<unique-id>/` (cleaned up as temporary artifacts by the `.codex` cleanup tool). It refuses to create new files if the target file does not already exist in the save. Protocol 3 and above (currently 4) require `idle` plus all live status fields (`executing`, `leaderboard_running`, `leaderboard_screen`, `saving`) explicitly set to `false`; protocol 1/2 (including 0.2.4) allow live fields to be absent and rely on `idle`, though any present busy flag still blocks overwriting. Older protocols cannot confirm whether a manual script is running—stop manual execution first and do not manually start scripts while syncing. Overwriting is rejected whenever there is an active request, a missing state file, or a read failure; under protocol 3, wait for the mod to refresh live fields after collecting results. `save2cur` only reads the save and does not require the game to be idle. By default, only a single target script is synced:

```bash
python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --script lb_hay_single
```

Single-board deployment overwrites the target script and writes the two-line launcher into the existing `test.py` in the save. Manual leaderboard runs use `lb_start.py`, synced separately via `--sync-lb-start`. Passing `--all` explicitly syncs all leaderboard scripts and the manual panel. Reverse `save2cur --all` only pulls back leaderboard strategy scripts.

```bash
python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --sync-lb-start
python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --all
```

### `run_real_game_script.py`

Launches or reuses the live game and requests the mod to execute the target script through the state machine. Mod-side execution has no inherent time limit and is asynchronous on the game side: **leaderboard validation (`test`, `lb_start`, `lb_*`, any script calling `leaderboard_run(...)`, or `--max-leaderboard-runs 0`) is hard-enforced asynchronous at the CLI/runner layer — synchronous `--action run` and legacy sync text mode are rejected**. Always submit with `--action submit` to get a `request_id`, then monitor and collect with `--action status` / `--action wait` (timeouts or interruptions never stop the in-game run) / `--action result`. Synchronous `--action run` is restricted to short non-leaderboard scripts and requires `--total-timeout` (on timeout or interruption, the client writes `stop_requested`). Control actions default to 300 seconds if `--total-timeout` is omitted. `--max-leaderboard-runs` (auto-stop after a short screen) only applies to waiting entrypoints—pure `submit` has no active monitor and will not auto-stop. Run requests require a protocol 4 mod (0.3.1); save timeouts use [SaveTimeoutSeconds](mod/README.md#configuration), and the mod-side safety cap is [MaxRunSeconds](mod/README.md#configuration).

```bash
python3 game_mcp/tools/run_real_game_script.py --action submit --target-script test
python3 game_mcp/tools/run_real_game_script.py --action wait --request-id 123 --max-leaderboard-runs 0 --total-timeout 600
```

Default workflow:

1. In manual-install mode, launches or reuses the game process; in R2 profile mode, attaches only to a game already launched via R2
2. Waits until the mod state machine is ready to accept requests
3. Writes `requested`
4. Polls `LogOutput.log` and the state machine while running, avoiding frequent reads of the game's `output.txt`
5. Waits for `done / failed / superseded`, reading newly appended log lines via a byte cursor while running
6. On `done / failed`, reads back the run's outputs and acknowledges the terminal state inside a file transaction; if superseded by a newer request, exits while preserving the newer request's state

The mod and client coordinate request ID allocation, stops, and terminal acknowledgments through an exclusively created `.lock` file. If a stale lock remains after a crash, stop the game and all clients first before removing the lock file. See [File Protocol](mod/README.md#file-protocol) for field definitions and custom-client requirements.

AI leaderboard runs and probes explicitly pass `--target-script test`. After a leaderboard run ends, verify `full_statistics=true` in the JSON receipt to confirm official full statistics. Regular resource scripts can pass their own entrypoint directly via `--target-script`. `--request-only` submits without waiting and refuses to overwrite an active request by default; pass `--replace` to explicitly replace one. A terminal state is not an active request, but overwriting it still requires the prior result to be archived first, otherwise `result_not_collected` is returned; use `--replace` if you intentionally want to discard the old result. The default text wait mode waits for `idle` first; on timeout or Ctrl+C it requests a stop for its own task and performs a bounded cleanup wait.

AI callers should use the JSON interface below. Legacy text submission and Python `request_script_run()` do not create full request receipts; they can be cancelled with `request_script_stop(state_path, request_id, reason)`, followed by waiting for `done/failed` and calling `acknowledge_terminal_state(state_path, request_id)`. Never write the state JSON directly; an old ID has no authority to stop or clear a newer request.

`--status-only` skips `output.txt` by default while status is `requested`/`running`/`stop_requested`; pass `--include-game-output` explicitly only after confirming the game is no longer writing. When a receipt exists, statistics are computed from that request's log slice; without a receipt, only a bounded log tail is shown and full statistics are marked unavailable.

#### AI Task Interface

When `--action` is specified, stdout emits a single JSON object and progress logs go to stderr. R2 mode connects to an already-launched profile; `prepare` and `quit` require a protocol 2 mod DLL, and the remaining control commands require protocol 3.

```bash
python3 game_mcp/tools/run_real_game_script.py --action health
python3 game_mcp/tools/run_real_game_script.py --action prepare
python3 game_mcp/tools/run_real_game_script.py --action submit --target-script test --idempotency-key cactus-candidate-01
python3 game_mcp/tools/run_real_game_script.py --action status --request-id 123
python3 game_mcp/tools/run_real_game_script.py --action wait --request-id 123 --total-timeout 90
python3 game_mcp/tools/run_real_game_script.py --action cancel --request-id 123
python3 game_mcp/tools/run_real_game_script.py --action result --request-id 123
python3 game_mcp/tools/run_real_game_script.py --action quit
```

Replace `123` with the `request_id` returned by `submit`, calling actions as needed. `--json` defaults to `--action submit` (fire-and-return); pass `--action run` explicitly to monitor continuously and collect results. `--request-only --json` is equivalent to `submit`.

| Action | Behavior |
| --- | --- |
| `submit` | Returns an ID immediately without continuous monitoring; does not accept `--total-timeout`. Returns `busy` if occupied; active requests can only be replaced with explicit `--replace`; terminal states may be overwritten by a new request once the previous result is archived |
| `status` | Inspects the specified ID or current request without acknowledging terminal state; skips reading `output.txt` while active |
| `wait` | Monitors by ID, collects terminal state, and returns to `idle`; timeout or interruption only ends the wait and can be resumed with the same ID |
| `cancel` | Stops only the matching ID; follow up with `wait`/`result` to collect the terminal state |
| `result` | On terminal state, reads all three outputs, archives the result first, and then returns to `idle`; archived results can be read repeatedly |
| `run` | Submits and waits for short non-leaderboard scripts only (hard-blocked for leaderboard validation); on client wait timeout or interruption, stops its own request and performs a bounded wait for cleanup |
| `health` | Queries process, state, paths, and mod version from bounded logs; `workspace_ready=null` (never treats file presence as workspace readiness) |
| `prepare` | Stops current game execution, dismisses any result screen, and enters the workspace; waits for completion and cleanup, returning `workspace_ready` |
| `quit` | Stops execution, saves, and exits the game cleanly; waits for completion and cleanup, then verifies process exit and returns `game_exited` |
| `save` | Stops execution and waits for save confirmation; the save phase uses only the mod's `Advanced.SaveTimeoutSeconds` setting |
| `play/stop/ok/list` | Enters the workspace, stops execution, dismisses the result screen, or lists windows; `list` output is returned in `result_text` |
| `open/close/minimize/unminimize` | Targets a window with `--target-script`; `open` also accepts `--code-file` for source code and `--second-script` for docking |
| `dock` | Docks the `--target-script` window to the tail of the `--second-script` window chain |
| `arrange` | Rearranges **only** the explicitly specified scripts (`--scripts a b ...` or comma-separated `--target-script a,b`, optional `--second-script` dock anchor) in order and folds (minimizes) all of them in one click without touching any other window |

Control actions do not execute save scripts. If an active external request exists, `--replace` is required; terminal states do not block new requests, provided the previous result has been archived (via `result`, or explicitly discarded with `--replace`). When a script is running manually with no external request ID, `prepare`/`quit` stop it directly. Failures to save or blocking confirmation dialogs return an error; unknown dialogs are never auto-dismissed. Call `quit` after verification finishes if the game will not be used again soon.

Idempotency keys persist within the same state directory. Matching key, command, target window, second window, source file path, and output path reuse the original ID; mismatched parameters return `idempotency_conflict`. All submission actions accept `--idempotency-key` and `--replace`, whereas query actions reject them. Use a fresh key when changing script contents or starting a new round. If an interruption occurs between writing the receipt and submitting to the state file, `submission_unknown` is returned and the run is not automatically re-started. Without a key, every submission creates a new request.

Receipts are stored alongside the state file in `config/mlj.tfwr.oracle-runner.state.requests/`, never inside `Save0`. `<id>.json` stores the output starting offsets, incremental query cursor, and terminal summary; `<id>.result.json` stores the terminal report containing all three full outputs; `key-<hash>.json` stores the idempotency index; and `0.json` reserves the monotonic ID counter. Newer versions remain compatible with legacy receipts that embed the full result inline. Receipts accumulate per request and are not auto-cleaned. The client only acknowledges `idle` after saving both the full report and summary; if acknowledgment fails, retry `result` with the same ID. `output_complete=false` is set for legacy requests lacking starting offsets or when the mod log is rotated/truncated. Requests that are superseded before saving are marked `superseded` and never read the newer request's output.

Receipts provide `outcome`, `reason_code`, `completed_runs`, `average_game_seconds`, and `full_statistics`. Only genuine `run=` log lines count toward completed runs; `progress.prediction=true` marks in-run estimates. By default, the client stops early once at least two runs have completed and the last two runs differ by no more than 10%, setting `reason_code=sample_limit`—this does not represent official full statistics. To wait for full statistics, set `--max-leaderboard-runs 0` and provide sufficient request and wait timeouts. Completed runs and summaries support normal existing save script names (such as `test`), matched by log format and request ID ownership.

In the JSON task interface, stdout is **compact by default** (keeping control fields, last 10 `game_output_lines`, and last 5 non-`item_snapshot` `mod_output_lines` so routine queries stay `< 1 KB` without truncation); pass `--full-logs` to expand full log tails (up to `--status-lines`, default 80). Complete terminal outputs are always archived at `result_path`. Active tasks read newly appended complete log lines from the saved byte cursor while preserving any partial trailing line, completed runs, and first/last inventory samples; repeated queries do not re-read the entire log from the request start. Legacy text `--status-only` retains its original log-counting behavior.

### `run_leaderboard_batch.py`

Unified AI entrypoint for live leaderboard execution and progress checks—just pass one or more board names (with or without `lb_` prefix) or `--all-improved`:

```bash
# View fastest-first schedule, historical real-game wall times, and retry rules (read-only)
python3 game_mcp/tools/run_leaderboard_batch.py --all-improved --plan-only

# 1-second concise JSON progress check of the currently running live leaderboard request
python3 game_mcp/tools/run_leaderboard_batch.py --live-progress

# Run one or more boards live (auto-sorted fastest first, strictly async submit+wait --max-leaderboard-runs 0)
python3 game_mcp/tools/run_leaderboard_batch.py pyramids_single maze_single mushrooms_single
```

- **Fastest-first scheduling**: Default `--sort fastest` orders boards by historical full-statistics real-game wall time ascending (`--sort input` preserves caller order).
- **10-minute retry budget for fast boards**: If a board's first full run finishes in `< 10 min` (`--retry-threshold-seconds 600`) and its live average is slower than `simulation_seconds` in `leaderboard_progress.json`, it automatically retries within a 10-minute per-board budget (`--retry-budget-seconds 600`) until the simulation target is met; boards taking `>= 10 min` run strictly once.
- **Safe automation**: Refuses to interrupt any active game run, syncs scripts strictly while `idle`, refreshes Steam leaderboard cache after each completed board, and syncs `lb_start.py` at the end.

`output_lines` and `outputs_truncated` indicate display truncation, while the complete terminal report lives at `result_path` (newer archives store the report object directly; legacy paths point to receipts containing a `result` field). Both BepInEx and Unity logs are preserved in results. Exit code 0 means the CLI action completed normally (still inspect `outcome`/`full_statistics`); busy is 3, execution or interface error is 5, and argument parsing error is 2. `submit` does not monitor continuously—callers must follow up with `wait` or implement bounded monitoring, cancellation, and result collection.

### Leaderboard Cache

```bash
# Refresh specific boards under study (--script is repeatable); omit --script to query all boards
python3 game_mcp/tools/refresh_leaderboard_cache.py --script lb_maze
python3 game_mcp/tools/refresh_leaderboard_cache.py --script lb_bamboo --script lb_bamboo_single
python3 game_mcp/tools/refresh_leaderboard_cache.py
python3 game_mcp/tools/refresh_leaderboard_cache.py --offline
```

The project supports a fixed set of 16 regular boards and 14 underground boards. By default, it fetches the top 100 entries per board from the Steam web endpoint without requiring Steam login or an API key; `--limit` accepts `1..1000`, paginated in chunks of 100. Web mode runs up to 4 boards concurrently with a 2MiB per-response limit and up to 3 attempts on network drops or transient service errors, using `--timeout` per network request. Requests include cache-busting query markers and no-cache headers, and each succeeded board records its actual UTC query timestamp.

When Steam web requests hit TLS or proxy errors, you can read the exact same public boards through a signed-in Steam client without launching the game:

```bash
py.exe -X utf8 game_mcp/tools/refresh_leaderboard_cache.py --steam --timeout 5
py.exe -X utf8 game_mcp/tools/refresh_leaderboard_cache.py --steam --script lb_mushrooms
```

`--steam` uses `steam_api64.dll` bundled in the configured game directory and requires 64-bit Windows Python plus a signed-in Steam client. It paginates serially, verifies internal board names against public board IDs, queries the current account independently, and checks that the client account matches `LastOwner` in the Steam app manifest. This path binds only read APIs—it never uploads scores, launches or stops the game, writes to saves, or needs extra dependencies. `--timeout` bounds each async SDK call. It cannot be combined with `--proxy` or `--offline`. Cached `transport` fields and source snapshots distinguish Steam web vs. Steam SDK and preserve real query dates.

The current account is identified from `LastOwner` in the Steam manifest matching the configured game directory. It is checked against fetched top entries first; if outside the cached range, an account-specific row lookup is issued, and if absent from a complete small board it is marked "unranked" ("未上榜"). When the account cannot be identified, it is recorded as "unverified" ("未核实") rather than substituting historical reruns or estimated ranks. The cache stores only an account identity digest, rank, and score (never player names or raw Steam IDs) to prevent cross-account mixing.

Each data file and generated report has a fixed owner:

- [Public fact cache](../leaderboard/leaderboard_cache.json): source, actual UTC query time, total entrants, contiguous top N entries, and account lookup records for all 30 boards. Remains compatible with legacy 16-board caches; missing boards remain missing.
- [Local research progress](../leaderboard/leaderboard_progress.json): per-board name, `simulation_seconds`, `simulation_basis`, and `evidence`. Updated whenever a faster valid simulation is achieved without waiting for the entire original goal, provided batch mechanics complete a full cycle. Times keep full reported precision; concrete observation windows, source versions, and next research directions belong in each board's doc.
- [Leaderboard progress](../leaderboard/leaderboard_progress.md): six-column score summary generated from the two JSON files above, sorted by gap ratio to `#1`; per-board strategies and history live in [per-board research](../leaderboard/research/README.md).
- [Public snapshot](../leaderboard/status_snapshot.md): per-board source, original query timestamp, account check timestamp, and latest refresh errors.
- [Manual overview panel](../leaderboard/scripts/lb_start.py): three lines per board showing launch command, success condition, and the same five score figures as the summary table.

Reports always show six columns: "Leaderboard, Live, Sim, #1, #3, #10" ("排行榜、实机、模拟、#1、#3、#10"). Live shows the account's public best plus rank; `#1` / `#3` / `#10` times each append `(min(valid Live, valid Sim) / rank time - 1) × 100%`, where positive means slower than that rank and negative means faster; if neither Live nor Sim is available, only the public time is shown. When a board has no `#3` or `#10`, the last cached entry's time and rank are used for the gap calculation. Uncached required ranks display "uncached" ("未缓存"). Source dates and refresh errors are consolidated in the public snapshot; see [status reporting](../leaderboard/README.md) for full rules.

Both online refreshes and `--offline` regenerate progress, snapshot, and the manual panel. Offline rebuilds preserve original cache query dates. Online refreshes only replace boards that pass validation—failures retain prior data and dates and note the error in the snapshot; any public or account lookup failure exits with code 1. The two JSON files suffice to rebuild reports offline; `--cache`, `--local-progress`, `--progress`, and `--snapshot` override paths individually. Keep experiment receipts out of the public cache directory; raw batch reports belong in `.codex/`.

When a proxy is needed, pass `--proxy http://host:port` (omitting it uses system/environment proxies). If the proxy listens only on Windows loopback, run Windows Python from the repository root:

```bash
py.exe -X utf8 game_mcp/tools/refresh_leaderboard_cache.py --script lb_maze --proxy http://127.0.0.1:7890
```

After installing with `pip install -e game_mcp`, you can also invoke `tfwr-leaderboards` with the same arguments. The cache command only fetches public standings and updates repository files; it never launches the game or runs save scripts.

## Resource Snapshots and Decompile Tools

```bash
python3 game_mcp/tools/refresh_decompiled_sources.py --help
python3 game_mcp/tools/extract_unlock_snapshot.py --help
python3 game_mcp/tools/extract_leaderboard_snapshot.py --help
```

The unlock fact table is saved by default under `references/unlocks/`:

```bash
python3 game_mcp/tools/extract_unlock_snapshot.py --format json --output references/unlocks/unlock_snapshot.json
python3 game_mcp/tools/extract_unlock_snapshot.py --format markdown --output references/unlocks/unlock_snapshot.md
```

## Output and In-Run Prediction

- Game `output.txt`: script prints and native game text; cleared and rewritten on each run, read back upon completion.
- BepInEx `LogOutput.log`: mod lifecycle events, completed runs/summaries, per-second `item_snapshot` lines, and cancellation/timeout reasons.
- Unity `Player.log`: engine exceptions and stack traces, examined alongside the mod log for diagnostics.

To see how many wall-clock seconds remain for an entire live leaderboard session, read `leaderboard_eta_real_seconds` directly from `item_snapshot`. See [mod output notes](mod/README.md#output) for field semantics and emission conditions.

Wait mode prints progress every 5 seconds; `--status-only` also displays it. During the first run, `progress_percent` is `current inventory / target amount`, and `prediction=true basis=inventory_linear` explicitly marks linear projection:

- `eta_game_seconds` / `eta_game_time`: estimated remaining game time.
- `estimated_total_game_seconds` / `estimated_total_game_time`: elapsed game time plus projected remainder; use this field when comparing against same-version full-run baselines and milestone targets (public rank times are reference only).
- `eta_real_seconds`: estimated wall-clock computer occupation time based on current speedup; never use this to compare strategies.

Estimates only use snapshots from the same request and same run; if samples are missing, growth is non-positive, or the target is a Fastest Reset unlock, the tool reports that no estimate is available. Zero inventory before a batch harvest does not indicate a stall—inspect stage logs instead. Once the first run finishes, output switches to the completed-run mean; `finished=false` cancellation summaries are never counted as scores, nor is an overall mean duplicated as single-run samples to judge stability.

## Minimal Integration Order

```bash
python3 game_mcp/tools/refresh_gamesave_link.py
python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --script lb_hay_single
python3 game_mcp/tools/run_real_game_script.py --action run --target-script test --total-timeout 600
```

## Verification

Help commands:

```bash
python3 game_mcp/tools/sync_leaderboard_scripts.py --help
python3 game_mcp/tools/run_real_game_script.py --help
python3 game_mcp/tools/refresh_decompiled_sources.py --help
python3 game_mcp/tools/extract_unlock_snapshot.py --help
python3 game_mcp/tools/extract_leaderboard_snapshot.py --help
```
