# 参考资料

[English](README.md) | 简体中文

本目录保存游戏与外部研究的来源事实。引用时保留版本、来源和获取时间；机制解释、失败原因与采用判断写入[项目文档](../docs/README.zh-CN.md)或所属模块的README。

| 位置 | 内容 |
| --- | --- |
| `DecompiledSource/` | 游戏反编译源码及`source-manifest.json`来源清单 |
| [unlocks/](unlocks/README.zh-CN.md) | 科技前置、费用和解锁事实快照 |
| [achievements/steam-schinese.json](achievements/steam-schinese.json) | Steam官方中文成就名称、说明、API ID和来源时间；逐项入口映射归[成就目录](../achievement/README.zh-CN.md#完整成就映射) |
| [leaderboard/leaderboard_cache.json](../leaderboard/leaderboard_cache.json) | 公开榜单、抓取时间、账号最高记录与查询状态 |
| [leaderboard/status_snapshot.md](../leaderboard/status_snapshot.md) | 30榜公开#1／#3／#10或末名、人数、账号最高及排名，逐榜保留来源和查询时间 |
| [按榜研究与历史](../leaderboard/research/) | 30榜旧正式版本与淘汰候选代码，按 `<lb_xxx>/history/` 独立存放，隔离类型检查和存档同步 |
| [历史清单](../leaderboard/research/history_manifest.json) | 各榜版本清单、原`.codex`路径及Git提交到归档代码的映射 |
| [bilibili/strategy_sources_20261112.json](bilibili/strategy_sources_20261112.json) | 视频、评论、文章和恐龙作者固定commit、指纹与许可；采用判断归[B站研究](../leaderboard/bilibili_strategy_research.md) |

排行榜当前可执行实现归[leaderboard/scripts](../leaderboard/scripts/README.zh-CN.md)，已接入固定生成的可读母版、转换器和当前配方按[生成流程](../leaderboard/interpreter_cost_notes.md#文件存放与人工修改)保存，不归入历史资料。每榜策略、淘汰原因、历史成绩及后续方向归[leaderboard](../leaderboard/README.zh-CN.md)。归档文件不是可部署入口；复用前重新读源码、依赖和现行机制，再验证。

旧正式版按日期、版本号、成绩和提交号命名，候选按日期、方向及有效时间命名。档名时间可能只是局部窗口或停止时刻，以对应单榜文档的口径为准。能从母版／转换器Git版本及参数复现的临时变体，只在单榜文档保留结果、参数和淘汰原因，不重复归档整份展开代码；旧正式可执行版仍保留归档及提交映射。公开缓存与快照归 `leaderboard/`。原始实验回执留`.codex/`，长期结论写回既有正式文档。

C# 模拟所需[资源表](../local_simulator/headless/data/assets.json)与模拟器同放。现行资源入口和最新产出见[资源生产脚本](../resource_farming/README.zh-CN.md)。
