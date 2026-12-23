# Project Architecture & Boundaries

English | [简体中文](architecture.zh-CN.md)

This repository uses local simulation as the primary verification loop for scripts and live Steam runs to confirm mechanics and official leaderboard scores. Scripts fall into three categories—general resource farming, leaderboard optimization, and one-shot achievements—sharing game-mechanics knowledge while maintaining separate goals and acceptance gates.

| Directory | Responsibility | Entry Point |
| --- | --- | --- |
| `local_simulator/` | Local Rust (`tfwr-sim`) and C# headless simulators, counterfactual action budgets, RNG & timing alignment | [Simulators](../local_simulator/README.md) |
| `game_mcp/` | Local path resolution, script deployment, mod RPC, declarative live queue, output capture, and leaderboard cache tools | [Game Control](../game_mcp/README.md) |
| `game_mcp/mod/` | In-game BepInEx state machine (`TFWR Oracle Runner`), script execution, workspace control, leaderboard logging, and clean exit | [Oracle Mod](../game_mcp/mod/README.md) |
| `mods/fast_workspace/` | Pure Unity UI workspace load-time & RAM optimization mod (`TFWRFastWorkspace`, zero simulation changes) | [FastWorkspace Mod](../mods/fast_workspace/README.md) |
| `resource_farming/` | Continuous full-tech resource production scripts reusing mature multi-drone algorithms | [Resource Farming](../resource_farming/README.md) |
| `leaderboard/` | Active leaderboard scripts, per-board research notes, codegen recipes, historical archives, and live/sim progress data | [Leaderboard](../leaderboard/README.md) |
| `achievement/` | One-shot full-tech achievement scripts that exit upon completion | [Achievements](../achievement/README.md) |
| `references/` | Decompiled sources, unlock/leaderboard snapshots, and external research references | [References](../references/README.md) |
| `docs/` | Project architecture, techniques manual, validation gates, and cross-module references | [Docs Index](README.md) |
| `typings/` | Game API type stubs and editor type-checking configuration | [Typings](../typings/README.md) |

## Execution & Data Flow

The default local pipeline runs `script → Rust tfwr-sim / C# headless interpreter & world model → game-seconds, net inventory & execution traces` without launching the game. `local_simulator/headless/` hosts scenario setup, resource lifecycles, process budgets, and reporting, while `Native/` mirrors original game mechanics. See [C# Validation](../local_simulator/headless/validation.md) for coverage and error bounds.

The live-game pipeline runs `script → game_mcp queue/sync into existing Save0 files → state.json → game_mcp/mod → live execution → 3 log streams → game_mcp collection`. `gamesave/` is strictly a link to local `Save0`, not a source tree. Save scripts are frozen while a live request is running and may only be overwritten once the terminal state is collected and the game returns to `idle`.

All local paths are centralized in `game_mcp/src/tfwr_orchestrator/config.py`. Public leaderboard data lives in `leaderboard/leaderboard_cache.json` and local simulation progress lives in `leaderboard/leaderboard_progress.json`; `leaderboard_cache.py` merges both into the 6-column progress table, public snapshot, and manual panel `leaderboard/scripts/lb_start.py`.

`leaderboard_sync.py` copies a single target strategy under the save transaction lock and writes the 2-line AI launcher `test.py`; `lb_start.py` is synced via `push-start` or `push-all`.

Resource scripts are named by resource or `<resource>_<mechanism>.py` (e.g. `rice.py`, `bone_dinosaur.py`). Each file manages its own tile allocation, child drone cleanup, and underground entry. Calling with `target=-1` runs continuously; finite targets exit once net inventory reaches the requested amount.

Code-generated leaderboard scripts maintain their readable template, generator, and `*.codegen.json` recipe under `leaderboard/research/<lb_xxx>/`. Always edit templates/generators and rebuild rather than hand-editing generated outputs in `leaderboard/scripts/`. Retired official versions and rejected candidates live under `leaderboard/research/<lb_xxx>/history/` indexed by `history_manifest.json`; raw experiment artifacts stay in `.codex/`.

## Local Entry Points

Build the C# headless simulator (`local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll`) and Rust simulator (`local_simulator/tfwr-sim/`) before first use. The internal Python orchestrator package is `tfwr_orchestrator`, invoked directly via the locked-down subcommand CLIs under `game_mcp/tools/`.
