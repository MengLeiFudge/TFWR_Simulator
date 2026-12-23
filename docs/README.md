# Project Documentation

English | [简体中文](README.zh-CN.md)

Only the seven core documents below live in the `docs/` root directory. Record new findings in the appropriate document rather than creating dated, milestone, or single-run verification reports.

| Document | Contents |
| --- | --- |
| [README.md](README.md) | Reading entry point and document ownership |
| [tfwr-techniques.md](tfwr-techniques.md) | Comprehensive TFWR mechanics, tick-saving idioms, multi-drone sync, offline codegen, and per-mode strategy guide (Chinese) |
| [architecture.md](architecture.md) | Module responsibilities, script classification, data flow, and directory boundaries |
| [script-validation.md](script-validation.md) | Game syntax, local correctness and efficiency checks, and save-replacement requirements |
| [script-rate-validation.md](script-rate-validation.md) | Resource-farming algorithms, rate methodology, adopted/rejected findings, and achievement conditions |
| [block-mining.md](block-mining.md) | Deep drilling, explosive drops, block-mining windows, and Iron/Quartz prospecting mechanics |
| [wsl-file-read.md](wsl-file-read.md) | Short reads on Windows-mounted drives, 64KB boundaries, and full-file integrity checks |

[leaderboard/](../leaderboard/README.md) holds the 30 four-section per-board documents, interpreter cost notes, GitHub/Bilibili source research, progress Markdown, and research JSON. Status tables uniformly use six columns: Leaderboard, Live, Sim, `#1`, `#3`, and `#10`. Each public rank time is followed by the percentage gap of the faster of Live vs. Sim relative to that rank; concrete strategies and next steps belong in each individual board document. See [Leaderboard Progress](../leaderboard/leaderboard_progress.md) for the current summary table and [Public Snapshot](../leaderboard/status_snapshot.md) for source dates and account lookup status.

Active implementations live in [leaderboard/scripts](../leaderboard/scripts/README.md), while historical and retired code lives in [per-board research and history](../leaderboard/research/). Each board document explains rejection reasons and links to source code; `history_manifest.json` maps original experiment paths and Git commits. Public caches and snapshots live under `leaderboard/`.

Usage instructions live alongside their modules in [resource farming scripts](../resource_farming/README.md), [achievement scripts](../achievement/README.md), [simulator](../local_simulator/README.md), [game control](../game_mcp/README.md), and [mod](../game_mcp/mod/README.md). Raw logs, frozen reports, and in-progress drafts stay in `.codex/`; formal docs retain reusable conclusions and core numbers so they can be understood without relying on temporary files.
