# TFWR 脚本与模拟工具

[English](README.md) | 简体中文

本仓库收录 *The Farmer Was Replaced* 的排行榜、资源生产与成就脚本，配套基于游戏原版源码构建的 **C# 无界面模拟器**（本地精准复现与性能拆账）以及 **BepInEx 模组控制端**（游戏内自动化验证与正式打榜）。排行榜以合法机制下最短用时为目标。研究依据是可复核的全局下界和合法策略上界。

## 快速开始：本地模拟

安装 .NET 10 SDK 后，在仓库根目录构建并运行无界面模拟器（无需启动游戏、Steam 或接触真实存档）：

```bash
dotnet build local_simulator/headless/TFWRSimulator.csproj -c Release

# 1. 原版语法前置检查（含全部静态导入）
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_hay_single.py --syntax-only

# 2. 单种子快速筛选 + 源码级 tick 热点拆账
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_hay_single.py --leaderboard hay_single --seed 1 --seconds 300 --wall-seconds 15 --hot-spots .codex/tmp/hot.json

# 3. 正式游戏随机抽样（固定轮数/墙钟封顶，默认 30 轮，输出均值与普通 95% CI）
python3 local_simulator/headless/session.py leaderboard/scripts/lb_hay_single.py --leaderboard hay_single --sample-runs 30 --total-wall-seconds 60
```

WSL 中请使用 Windows 的 `dotnet.exe` 并从仓库根目录传相对路径。配置了 `TFWR_GAME_ROOT` 时，模拟器启动会自动校验本机游戏程序集哈希与仓库快照一致。更多选项（两阶段快筛 `fast_screen.py`、固定种子配对 `pair_report.py`、反事实开关 `--act-cost` / `--poll-ripe`、多机屏障诊断 `barrier_diag.py`）见[无界面模拟器用法](local_simulator/headless/README.zh-CN.md)，模拟精度与实机误差见[验收记录](local_simulator/headless/validation.md)。

## 仓库分工

| 目录 | 职责 |
| --- | --- |
| [local_simulator/](local_simulator/README.zh-CN.md) | C# 原版无界面脚本模拟器（主力）及少量轻量动作模型 |
| [leaderboard/](leaderboard/README.zh-CN.md) | 现行打榜脚本、分榜研究/生成器/历史归档、公开缓存与进度总表 |
| [resource_farming/](resource_farming/README.zh-CN.md) | 按地图和机位适配的单文件资源生产脚本 |
| [achievement/](achievement/README.zh-CN.md) | 全科技一次性成就脚本 |
| [game_mcp/](game_mcp/README.zh-CN.md) | 路径配置、排行榜缓存、存档同步与 BepInEx 实机执行模组 |
| [references/](references/README.zh-CN.md) | 游戏反编译源码、科技/成就快照与外部研究来源 |
| [docs/](docs/README.zh-CN.md) | 项目架构、游戏机制与脚本验证规范 |
| [typings/](typings/README.zh-CN.md) | 游戏 API 类型声明与编辑器配置 |
| `gamesave/` | 指向本机真实 `Save0` 的链接，由配置脚本生成 |

## 推荐优化工作流（五层验证闭环）

先在[单榜研究日志](leaderboard/research/README.zh-CN.md#逐层证明与放行)证明目标成绩，再进入工程。每层通过后才能做下一层。公开进度表与缓存仅供人类查阅。

1. **L0 从源码推导成绩**。用[盲测驾驶舱](leaderboard/research_dashboard.md)定位榜键，先核原版规则，独立建立全局下界和合法策略上界。记录目标秒数、误差及可复核证据，区间未收紧到声明精度时继续推导。
2. **L1 对照与预算**。证明通过后再读现脚本，按热点、关键路径和联合反事实核对可兑现的时间预算。放行记录必须指向同一版本和路线。
3. **L2 最小原型与两阶段快筛**。仅对获准路线写候选，先过原版语法与 AST 检查。首轮两种子未严格提速或未达标立即停止。下方 `fast_screen.py` 两阶段通过后，才可执行后续 L3 配对示例。

   ```bash
   python3 local_simulator/headless/fast_screen.py --leaderboard hay_single --baseline leaderboard/scripts/lb_hay_single.py .codex/tmp/cand.py
   python3 local_simulator/headless/session.py baseline.py --leaderboard hay_single --sample-runs 30 --seed-start 1 --output .codex/tmp/base.json
   python3 local_simulator/headless/session.py candidate.py --leaderboard hay_single --sample-runs 30 --seed-start 1 --output .codex/tmp/cand.json
   python3 local_simulator/headless/pair_report.py .codex/tmp/base.json .codex/tmp/cand.json
   ```

4. **L3 正式本地验收 + 代码生成校验**：
   - 以固定 seed 配对证实提速为主判据（另加独立留出 seed 块），再用 `session.py` 跑固定轮数／墙钟封顶的原版默认随机抽样（6 轮起评，95% CI 收敛即停，最多 30 轮，0 失败）报无偏均值；不把有意为之的无害操作警告（如 `while not plant(Rice): dig()`）当作硬门禁，只需确认 0 失败、0 丢产、无非预期异常警告；涉及定次收获等激进优化时额外跑大样本压测。
   - 若使用固定代码生成（如 `lb_hay_single`），改完母版/生成器后重建并校验指纹：

   ```bash
   python3 leaderboard/research/generate.py --check leaderboard/research/lb_hay_single/lb_hay_single.codegen.json
   ```

   - 确认严格更快且兑现已证目标后，归档旧版至同榜 `history/`，更新研究记录与进度表并提交。详细替换与放行口径见[脚本验证与替换准入](docs/script-validation.md)。

5. **L4 实机部署与完整统计提交（仅限用户明确授权）**：
   - 获得用户明确授权后，在游戏空闲时同步已有脚本并提交执行（用 `submit` 返回的 `request_id` 替换 `123`）：

   ```bash
   python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --script lb_hay_single
   python3 game_mcp/tools/run_real_game_script.py --action submit --target-script test --idempotency-key hay-single-01
   python3 game_mcp/tools/run_real_game_script.py --action wait --request-id 123 --max-leaderboard-runs 0 --total-timeout 1800
   ```

   - **只有完整统计（`--max-leaderboard-runs 0`，累计约 7200 游戏秒且本轮成功）才会上传成绩**；去掉该参数默认在两轮稳定后停止，仅作快速筛选。运行中可用 `run_real_game_script.py --status-only` 观察进度；完整控制命令与协议见[游戏控制](game_mcp/README.zh-CN.md#ai任务接口)。

## 实机首次配置

实机运行需要 BepInEx 5 Mono、`TFWR_Oracle_Runner` 模组与 Python 3.11+（Windows 上 `python3` 可换 `python`），且存档内须已解锁对应排行榜。

将 [`.env.example`](.env.example) 复制为 `.env` 并填写本机路径：

```env
TFWR_SAVE_ROOT=C:\Users\YourName\AppData\LocalLow\TheFarmerWasReplaced\TheFarmerWasReplaced\Saves\Save0
TFWR_GAME_ROOT=D:\Steam\steamapps\common\The Farmer Was Replaced
TFWR_BEPINEX_ROOT=C:\Users\YourName\AppData\Roaming\r2modmanPlus-local\TheFarmerWasReplaced\profiles\Default\BepInEx
```

`TFWR_BEPINEX_ROOT` 指向所选 r2modman（R2）profile 的 `BepInEx` 目录（手动安装可留空，回退游戏目录 `BepInEx`）。在 R2 中安装作者 `MengLei` 的 `TFWR_Oracle_Runner` 并经所选 profile 启动游戏后，执行连接自检（详见[模组说明](game_mcp/mod/README.zh-CN.md)）：

```bash
python3 game_mcp/tools/refresh_gamesave_link.py
python3 game_mcp/tools/run_real_game_script.py --status-only
```

首次使用 AI 跑榜需先在游戏内创建 `test.py` 窗口供后续写入；部署会自动备份并仅覆盖 `Save0` 中已有的目标脚本。

## 三份输出

| 输出 | 位置与用途 |
| --- | --- |
| 游戏 `output.txt` | 脚本打印与游戏原生输出（每次运行清空，结束后读取） |
| BepInEx `LogOutput.log` | 模组生命周期、每轮成绩、汇总与每秒快照（运行时观察进度） |
| Unity `Player.log` | 引擎错误与异常堆栈（排查异常时与 `LogOutput.log` 对照） |

## 开发入口

- 模块分工与数据流：[项目结构](docs/architecture.md)
- 代理行为约束与边界：[AGENTS.md](AGENTS.md)
- 解释器费用与代码生成：[interpreter_cost_notes.md](leaderboard/interpreter_cost_notes.md)
- 功能脚本算法与产出速率：[算法与速率汇总](docs/script-rate-validation.md)
- 游戏语言类型检查：[typings/README.zh-CN.md](typings/README.zh-CN.md)
- 反编译与资产快照更新：[资源快照与反编译工具](game_mcp/README.zh-CN.md#资源快照与反编译工具)

本仓库采用 [MIT 协议](LICENSE)。
