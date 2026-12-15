# References

English | [简体中文](README.zh-CN.md)

This directory stores primary source facts from the game and external research. Preserve version, source, and retrieval timestamp whenever citing them; write mechanism explanations, failure causes, and adoption decisions into [Project Docs](../docs/README.md) or the relevant module's `README.md`.

| Location | Contents |
| --- | --- |
| `DecompiledSource/` | Decompiled game source code and `source-manifest.json` provenance manifest |
| [unlocks/](unlocks/README.md) | Fact snapshots of tech prerequisites, costs, and unlock effects |
| [achievements/steam-schinese.json](achievements/steam-schinese.json) | Official Steam Simplified Chinese achievement names, descriptions, API IDs, and fetch timestamp; per-achievement entry mapping is in [Achievements](../achievement/README.md#full-achievement-mapping) |
| [leaderboard/leaderboard_cache.json](../leaderboard/leaderboard_cache.json) | Public leaderboard standings, fetch timestamps, account best records, and query status |
| [leaderboard/status_snapshot.md](../leaderboard/status_snapshot.md) | Public #1/#3/#10 (or last place), entrant counts, account bests, and ranks across all 30 leaderboards, with per-board source and query timestamp |
| [Per-Board Research & History](../leaderboard/research/) | Archived prior production versions and rejected candidates for all 30 leaderboards, stored per board under `<lb_xxx>/history/` and isolated from type checking and save sync |
| [History Manifest](../leaderboard/research/history_manifest.json) | Per-board version inventory, original `.codex` paths, and mappings from Git commits to archived code |
| [bilibili/strategy_sources_20261112.json](bilibili/strategy_sources_20261112.json) | Pinned commits, fingerprints, and licenses for videos, comments, articles, and the dinosaur author; adoption analysis is in [Bilibili Research](../leaderboard/bilibili_strategy_research.md) |

Active executable leaderboard implementations live in [leaderboard/scripts](../leaderboard/scripts/README.md); readable templates, code generators, and active recipes for code-generated boards are stored according to the [Generation Workflow](../leaderboard/interpreter_cost_notes.md#文件存放与人工修改) rather than in history archives. Per-board strategies, rejection reasons, historical scores, and next steps belong in [leaderboard](../leaderboard/README.md). Archived files are not deployable entry points; re-read their source, dependencies, and current game mechanics and re-validate before reusing anything.

Prior production versions are named by date, version, score, and commit hash; candidates are named by date, direction, and valid timing. Timings in filenames may reflect only a partial window or stop timestamp—always check the corresponding per-board document for exact scope. Temporary variants reproducible from a template/generator Git revision and parameters keep only their results, parameters, and rejection reasons in the per-board document rather than archiving full generated expansions; prior production executables remain archived with commit mappings. Public caches and snapshots live under `leaderboard/`. Raw experiment receipts remain in `.codex/`, while durable conclusions are written back into formal documentation.

The [asset table](../local_simulator/headless/data/assets.json) required for C# simulation lives alongside the simulator. See [Resource Farming Scripts](../resource_farming/README.md) for current production entry points and latest rates.
