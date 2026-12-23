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

Synchronizes leaderboard scripts using locked-down subcommands. Writing to `gamesave/` checks idle state inside the state lock, backs up overwritten files to `.codex/tmp/leaderboard-sync/<unique-id>/`, and refuses to add new files.

```bash
python3 game_mcp/tools/sync_leaderboard_scripts.py push-script lb_hay_single
python3 game_mcp/tools/sync_leaderboard_scripts.py push-start
python3 game_mcp/tools/sync_leaderboard_scripts.py push-all
python3 game_mcp/tools/sync_leaderboard_scripts.py pull-script lb_hay_single
python3 game_mcp/tools/sync_leaderboard_scripts.py pull-all
```

### `run_real_game_script.py`

Locked-down subcommand CLI for live game control and task management (stdout always emits a single JSON object; progress goes to stderr). **All destructive or mode-switching actions are separate subcommands, all optional flags have safe defaults, and no wait timeout, watchdog alert, or interruption ever cancels a running in-game task** (only explicit `cancel`, `replace`, or `force-*` can stop an active request).

```bash
python3 game_mcp/tools/run_real_game_script.py health
python3 game_mcp/tools/run_real_game_script.py prepare
python3 game_mcp/tools/run_real_game_script.py submit
python3 game_mcp/tools/run_real_game_script.py status
python3 game_mcp/tools/run_real_game_script.py wait
python3 game_mcp/tools/run_real_game_script.py result
python3 game_mcp/tools/run_real_game_script.py cancel
python3 game_mcp/tools/run_real_game_script.py quit
```

| Subcommand | Behavior & Safety Boundary |
| --- | --- |
| `submit` | Async submit (default `test`); returns `request_id` immediately; returns `busy` if occupied and never overwrites |
| `replace` | Explicit destructive submit: stops current active/uncollected request and async submits a new script (default `test`) |
| `wait` | Pure read-only wait for current or `--request-id` task with built-in anti-zombie watchdogs (8h total wait cap, 3m log heartbeat stall, 30m leaderboard no-progress stall); **never sends `stop_requested`**—always exits client with live diagnostics only |
| `status` | Pure read-only query of current or `--request-id` task (skips `output.txt` while active) |
| `result` | Collects and archives terminal outputs and acknowledges `idle` |
| `cancel` | The only subcommand that sends `stop_requested` to a running script (defaults to current active request) |
| `run-short` | Submit + wait for short non-leaderboard scripts only (hard-blocks `test`, `lb_*`, and scripts calling `leaderboard_run(...)`; never cancels on timeout) |
| `health` | Read-only process, state, path, and mod version check |
| `prepare` / `quit` | Enter workspace / save and quit cleanly when idle (returns `busy` if an active external request is running) |
| `force-prepare` / `force-quit` | Explicitly stops active external request before running `prepare` / `quit` |
| `save` / `play` / `stop` / `ok` / `list` | Save / enter workspace / stop manual run / dismiss result dialog / list open windows |
| `open` / `close` / `minimize` / `unminimize` / `dock` / `arrange` | Window management (defaults to `test`; `arrange` only touches `--scripts`) |

### `run_real_game_queue.py`

Declarative **fastest-first priority queue** for single-channel live game execution (locked-down subcommands). Any caller can declare boards at any time without touching `Save0` or colliding with `busy`; a single worker consumes declarations fastest-first (`idle check → backup & sync → submit → wait → refresh cache → sync lb_start.py`).

```bash
python3 game_mcp/tools/run_real_game_queue.py add lb_maze lb_mushrooms
python3 game_mcp/tools/run_real_game_queue.py add-improved
python3 game_mcp/tools/run_real_game_queue.py list
python3 game_mcp/tools/run_real_game_queue.py add-quit
python3 game_mcp/tools/run_real_game_queue.py start   # resident worker (auto-registers tail quit if it launches Steam)
python3 game_mcp/tools/run_real_game_queue.py drain   # run all queued boards, then quit & exit
python3 game_mcp/tools/run_real_game_queue.py stop    # graceful stop after current board finishes
```

### `run_leaderboard_batch.py`

Locked-down subcommand entrypoint for live leaderboard execution and progress checks:

```bash
# 1-second concise read-only JSON progress check of the active live leaderboard run
python3 game_mcp/tools/run_leaderboard_batch.py progress

# Read-only fastest-first schedule preview (all improved boards or specific boards)
python3 game_mcp/tools/run_leaderboard_batch.py plan-improved
python3 game_mcp/tools/run_leaderboard_batch.py plan lb_maze lb_ores

# Execute full 7200s live leaderboard runs (8h safe wait cap, never auto-cancels)
python3 game_mcp/tools/run_leaderboard_batch.py run-improved
python3 game_mcp/tools/run_leaderboard_batch.py run lb_maze lb_ores
```

- **Fastest-first scheduling**: Default `--sort fastest` orders boards by historical full-statistics real-game wall time ascending (`--sort input` preserves caller order).
- **10-minute retry budget for fast boards**: If a board's first full run finishes in `< 10 min` (`--retry-threshold-seconds 600`) and its live average is slower than `simulation_seconds` in `leaderboard_progress.json`, it automatically retries within a 10-minute per-board budget (`--retry-budget-seconds 600`) until the simulation target is met; boards taking `>= 10 min` run strictly once.
- **Safe automation**: Refuses to interrupt any active game run, syncs scripts strictly while `idle`, refreshes Steam leaderboard cache after each completed board, and syncs `lb_start.py` at the end.

### Leaderboard Cache

```bash
python3 game_mcp/tools/refresh_leaderboard_cache.py steam    # Read-only refresh via Steam SDK (optional --script)
python3 game_mcp/tools/refresh_leaderboard_cache.py web      # Refresh via public web XML (optional --script/--proxy)
python3 game_mcp/tools/refresh_leaderboard_cache.py rebuild  # Pure offline rebuild of progress table, snapshot & lb_start.py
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
