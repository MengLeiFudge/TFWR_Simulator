# 项目文档

[English](README.md) | 简体中文

`docs/`根目录仅保留以下七份核心文档。新增结论先更新所属文档，不新增日期、阶段或单次验证报告。

| 文档 | 内容 |
| --- | --- |
| [README.md](README.zh-CN.md) | 阅读入口与文档归属 |
| [tfwr-techniques.zh-CN.md](tfwr-techniques.zh-CN.md) | 游戏机制、解释器省 tick、多机同步、离线编译与全玩法优化技巧手册 |
| [architecture.zh-CN.md](architecture.zh-CN.md) | 模块职责、脚本分类、数据流和目录边界 |
| [script-validation.md](script-validation.md) | 游戏语法、本地正确性与效率、存档替换要求 |
| [script-rate-validation.md](script-rate-validation.md) | 功能算法、速率口径、已采用／未采用结论及成就条件 |
| [block-mining.zh-CN.md](block-mining.zh-CN.md) | 深钻、爆破掉落、建材窗口和铁／石英勘探机制 |
| [wsl-file-read.md](wsl-file-read.md) | Windows挂载盘短读、64KB边界和整文件完整性检查 |

[leaderboard/](../leaderboard/README.zh-CN.md)保存30份单榜四节文档、解释器费用、GitHub／B站来源研究，以及进度MD／研究JSON。状态统一为六列：排行榜、实机、模拟、#1、#3、#10；各公开名次时间后附实机与模拟较快值相对该名次的差距百分比，具体策略与下一步归各单榜文档。当前总表见[排行榜进度](../leaderboard/leaderboard_progress.md)，来源日期及账号查询状态见[公开快照](../leaderboard/status_snapshot.md)。

当前实现归[leaderboard/scripts](../leaderboard/scripts/README.zh-CN.md)，历史和淘汰代码归[按榜研究与历史](../leaderboard/research/)，每榜文档记录原因并链接源码；`history_manifest.json`提供原实验路径及Git提交映射。公开缓存和快照位于 `leaderboard/`。

运行说明就近归[功能脚本](../resource_farming/README.zh-CN.md)、[成就脚本](../achievement/README.zh-CN.md)、[模拟器](../local_simulator/README.zh-CN.md)、[游戏控制](../game_mcp/README.zh-CN.md)和[模组](../game_mcp/mod/README.zh-CN.md)。原始日志、冻结报告与进行中草稿留`.codex/`；正式文档保留可复用结论和核心数值，不依赖临时文件才能理解。
