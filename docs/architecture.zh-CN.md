# 项目结构与边界

[English](architecture.md) | 简体中文

本项目以本地模拟作为脚本的主要验证方式，以真实游戏结果确认机制与成绩。脚本分为普通资源生产、排行榜优化和一次性成就任务三类，共用游戏机制知识，各自保留运行目标与验收条件。

| 目录 | 拥有的职责 | 入口 |
| --- | --- | --- |
| `local_simulator/` | 执行游戏脚本的本地模型、简化动作预算、随机数与时间对齐 | [模拟器](../local_simulator/README.zh-CN.md) |
| `game_mcp/` | 本机路径、脚本部署、模组请求、实机队列、结果采集、公开数据工具 | [游戏控制](../game_mcp/README.zh-CN.md) |
| `game_mcp/mod/` | 游戏内请求状态机、脚本运行、窗口准备、成绩日志与退出 | [模组](../game_mcp/mod/README.zh-CN.md) |
| `mods/fast_workspace/` | 纯 Unity UI 工作区加载性能优化模组（零改动模拟逻辑） | [优化模组](../mods/fast_workspace/README.zh-CN.md) |
| `resource_farming/` | 全科技下持续生产资源，复用成熟功能与多机算法 | [运行约定](../resource_farming/README.zh-CN.md) |
| `leaderboard/` | 排行榜脚本、按榜研究、生成规则、归档与成绩数据 | [排行榜](../leaderboard/README.zh-CN.md) |
| `achievement/` | 全科技下完成一次成就任务后退出 | [成就脚本](../achievement/README.zh-CN.md) |
| `references/` | 反编译、解锁、成就及外部研究来源 | [参考资料](../references/README.md) |
| `docs/` | 项目结构、技巧手册、脚本验证与跨模块参考文档 | [文档索引](README.zh-CN.md) |
| `typings/` | 游戏 API 声明及编辑器类型检查配置 | [类型检查](../typings/README.zh-CN.md) |

## 执行与数据流

本地默认路径是“脚本 → Rust `tfwr-sim` / C# 原版解释器与世界模型 → 游戏时间、净库存与执行轨迹”，无需启动游戏。`local_simulator/headless/` 的无界面宿主负责资源生命周期、场景、进程预算和报告；`Native/` 保留原版机制。覆盖与误差见[C#验收记录](../local_simulator/headless/validation.md)。

实机路径是“脚本 → `game_mcp` 实机队列/同步工具部署至已有存档文件 → 请求状态文件 → `game_mcp/mod` → 游戏执行 → 三份日志 → `game_mcp` 采集”。`gamesave/` 只是本机 Save0 链接，不是源码目录。运行期间冻结存档脚本，终态确认后才能再次部署。

路径统一由 `game_mcp/src/tfwr_orchestrator/config.py` 推导。公开成绩和账号记录归 `leaderboard/leaderboard_cache.json`，本地模拟状态归 `leaderboard/leaderboard_progress.json`。`leaderboard_cache.py` 读取两份 JSON，生成六列成绩总表、公开快照和 `leaderboard/scripts/lb_start.py` 人工面板。离线重建保留原查询时间。

`leaderboard_sync.py` 单榜部署时复制目标策略，并在存档事务锁内写入 AI 入口 `test.py`。人工面板按显式面板同步或全量部署复制至存档。

资源脚本按资源名或 `资源_机制.py` 命名，例如 `rice.py`、`bone_dinosaur.py`。每个文件自行分配地块、回收子机和处理所需的地下入口。`入口(target=-1)` 无参持续生产，有限目标按实际库存判断并在正常结算后返回。水和化肥由游戏自动补给。

资源入口独立运行，来源、许可、材料和地图前提见[资源脚本](../resource_farming/README.zh-CN.md)。全部入口满足[脚本准入](script-validation.md)，算法、实际窗口和完整周期结论归[速率与成就](script-rate-validation.md)。初版不扩低科技，模拟器仍可配置科技供重置及指定场景。现有自动同步只处理排行榜，功能部署也须遵守已有存档边界。

接入固定生成的排行榜脚本，在 `leaderboard/research/<lb_xxx>/` 维护母版、生成器和 `*.codegen.json` 配方。配方保存选中参数和生成链指纹。母版、规则、配方及当前最好生成物一起入 Git；可执行路径、游戏导入及部署入口保持现有结构，只手改母版及规则。未接入者直接维护现有脚本，目录按实际接入创建。完整步骤与重建要求归[母版与固定代码生成](../leaderboard/interpreter_cost_notes.zh-CN.md#母版与固定代码生成)。

旧正式实现与未采用候选归 `leaderboard/research/<lb_xxx>/history/`，`history_manifest.json` 维护源码、原实验路径及提交映射。可从母版／转换器 Git 版本及参数复现的临时变体只保留淘汰结论，避免重复归档展开大文件；旧正式可执行版仍归档。归档不参与类型检查或部署扫描。同名单榜文档保留当前策略、淘汰表、版本演进和下一步四节。原始实验回执留 `.codex/`。

## 本地入口

使用当前目录中的命令与导入路径；默认 C# 模拟器入口为 `dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll`，Rust 模拟器入口在 `local_simulator/tfwr-sim/`，首次先构建对应项目。游戏控制内部 Python 包名为 `tfwr_orchestrator`，直接运行 `game_mcp/tools/` 下的固定子命令脚本即可。

冻结的 `.codex/` 实验和历史附件按原提交复现。项目不保留独立单元测试代码与测试项目；脚本主要通过本地模拟验证，机制与成绩按授权进行实机对照，工具代码变更使用静态检查及必要编译。
