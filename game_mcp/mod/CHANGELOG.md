# Changelog

English | [简体中文](CHANGELOG.zh-CN.md)

## 0.3.2 — 2026-12-24

- Added `General.AutoImportNewScripts` (default `true`): automatically discovers newly added `.py` files copied into the active save directory on startup and during idle workspace ticks, stacking them in order and minimizing them without disturbing existing window layouts.
- Updated `arrange` to rearrange and collapse only the explicitly requested script windows rather than modifying every open window in the workspace.
- Improved leaderboard progress snapshot logging with real-time wall-clock ETA estimates (`leaderboard_eta_real_seconds`).

## 0.3.1 — 2026-11-18

- Published live `saving` field (from `Saver.IsSaving`) independent of terminal request states so external clients block save-script overwrites while background disk writes are in flight.
- Fixed race between instant `stop` and superseded requests so an active request taken over by a newer request never overwrites the newer terminal state with `failed`.
- Removed `timeout_seconds` from run requests (protocol version bumped to `4`); added `Advanced.MaxRunSeconds` (default `0`, range `0..86400`) as an unconditional mod-side safety cap.
- Changed `Advanced.ScriptReadyTimeoutSeconds` default to `0` (unlimited) and made missing target windows fail immediately once the workspace is ready.
- Duplicate or stale `request_id` requests now write `failed` with the latest handled ID instead of being silently ignored.
- Terminal states (`done`/`failed`/`superseded`) no longer block new requests directly.

## 0.3.0 — 2026-11-17

- Added control commands (`save`, `play`, `stop`, `ok`, `open`, `close`, `minimize`, `unminimize`, `dock`, `arrange`, `list`) and protocol version `3`.
- Added live status fields (`executing`, `leaderboard_running`, `leaderboard_screen`, `busy_windows`) and `General.AutoOkLeaderboardResult`.
- Switched saving to async `Saver.Save` with dedicated `Advanced.SaveTimeoutSeconds`.

## 0.2.4 — 2026-11-17

- Added dedicated `CHANGELOG.md` to the Thunderstore package; plugin binary identical to `0.2.3`.

## 0.2.3 — 2026-11-17

- Rebuilt against updated `Saver.Save(MainSim)` async `Task<bool>` signature so `quit` and `prepare` wait frame-by-frame for save completion without `MissingMethodException`.

## 0.2.2 — 2026-10-24

- Added `prepare` and `quit` control commands (protocol version `2`).

## 0.2.1 — 2026-10-24

- Fixed output file contention after stop, added per-request startup deadlines, and added Steam leaderboard diagnostics.
