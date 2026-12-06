# TFWR 脚本与模拟工具

这个仓库收录了 The Farmer Was Replaced 的资源生产、成就和排行榜脚本。可以先用 C# 模拟器在本地比较脚本，再通过 BepInEx 模组在游戏里验证。排行榜优化以公开第一名为目标，使用游戏预期机制。账号成绩和排名以 Steam 公开记录为准。

## 本地模拟

安装 .NET 10 SDK 后，从仓库根目录构建模拟器。下面用固定种子和单机仙人掌榜的初始条件，观察脚本在最多 30 游戏秒内的表现。

```bash
dotnet build local_simulator/headless/TFWRSimulator.csproj -c Release
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus_single.py --leaderboard cactus_single --seed 1 --seconds 30 --wall-seconds 10
```

在 WSL 中用 Windows 的 `dotnet.exe`，从仓库根目录传相对路径。无界面模拟器使用仓库中的原版解释器、调度器和资源表，可以独立于游戏进程和真实存档运行。设置了 `TFWR_GAME_ROOT` 时，模拟器会核对本机游戏程序集与仓库记录是否一致。

命令会输出实际游戏时间、库存变化和停止原因。单个种子适合筛选方向。语法检查和整轮用时估算见[无界面模拟器用法](local_simulator/headless/README.md)。各项机制的模拟误差见[验收记录](local_simulator/headless/validation.md)。

## 仓库分工

| 目录 | 职责 |
| --- | --- |
| [local_simulator/](local_simulator/README.md) | 无需启动游戏的脚本模拟器，以及简化动作模型 |
| [game_mcp/](game_mcp/README.md) | 路径配置、脚本部署和结果采集，以及在游戏内执行指令的 BepInEx 模组 |
| [resource_farming/](resource_farming/README.md) | 按地图和机位分工的单文件资源生产脚本 |
| [leaderboard/](leaderboard/README.md) | 可部署的排行榜脚本、分榜策略、公开成绩和历代策略代码 |
| [achievement/](achievement/README.md) | 全科技下的一次性成就脚本 |
| [references/](references/README.md) | 游戏反编译源码、科技和成就快照，以及外部研究来源 |
| [docs/](docs/README.md) | 项目结构、游戏机制与脚本验证 |
| [typings/](typings/README.md) | 游戏 API 的类型声明和编辑器配置 |
| `gamesave/` | 指向本机真实 `Save0` 的部署链接，由配置命令生成 |

## 首次配置

实机运行需要 BepInEx 5 Mono 和 `TFWR_Oracle_Runner` 模组。排行榜任务须先在存档里解锁对应榜单。客户端使用 Python 3.11 或更新版本，从仓库根目录直接运行命令即可。Windows 上可以把示例中的 `python3` 换成 `python`。

将 [`.env.example`](.env.example) 复制为 `.env`，把下面三项改成本机路径。

```env
TFWR_SAVE_ROOT=C:\Users\YourName\AppData\LocalLow\TheFarmerWasReplaced\TheFarmerWasReplaced\Saves\Save0
TFWR_GAME_ROOT=D:\Steam\steamapps\common\The Farmer Was Replaced
TFWR_BEPINEX_ROOT=C:\Users\YourName\AppData\Roaming\r2modmanPlus-local\TheFarmerWasReplaced\profiles\Default\BepInEx
```

`TFWR_BEPINEX_ROOT` 指向所选 R2 profile 的 `BepInEx` 目录。手动安装时可以留空，客户端会使用游戏目录下的 `BepInEx`。环境变量优先于 `.env`，WSL 可以沿用示例中的 Windows 路径。

在 r2modman（R2）中搜索作者为 `MengLei` 的 `TFWR_Oracle_Runner`，通过所选 profile 启动游戏后再连接客户端。安装及构建步骤见[模组说明](game_mcp/mod/README.md)，脚本运行所需的协议见[游戏控制命令](game_mcp/README.md#run_real_game_scriptpy)。

```bash
python3 game_mcp/tools/refresh_gamesave_link.py
python3 game_mcp/tools/run_real_game_script.py --status-only
```

核对 `gamesave/` 指向的 `Save0` 和状态输出中的 profile 路径，再从该 profile 的 `LogOutput.log` 确认模组已加载。部署会在游戏空闲时备份并覆盖 `Save0` 中的已有脚本。首次使用 AI 跑榜时，先在游戏里创建 `test.py` 窗口，供后续部署写入。临时验证结束后应在游戏空闲时恢复备份。

## 日常优化流程

1. 在[排行榜进度总表](leaderboard/leaderboard_progress.md)找目标榜，再读[对应榜单的策略和共用研究方法](leaderboard/README.md)。先按与公开第一名的用时倍率从高到低研究非快速重置榜，再把成熟方法用到快速重置榜。下面的命令刷新单个榜单的公开成绩和账号记录。更新本地研究数据后，可用 `--offline` 从缓存重建进度表、公开快照和人工总览面板。手动打榜的面板用法见[排行榜脚本说明](leaderboard/scripts/README.md)。

   ```bash
   python3 game_mcp/tools/refresh_leaderboard_cache.py --script lb_hay_single
   python3 game_mcp/tools/refresh_leaderboard_cache.py --offline
   ```

   全榜查询可省略 `--script`。默认抓取每榜前 100 名。数据来源、表格字段和抓取选项见[排行榜缓存](game_mcp/README.md#排行榜缓存)，各榜查询时间见[公开快照](leaderboard/status_snapshot.md)。
2. 先按同一组初始条件在本地比较候选。需要估算移动或交换成本时，可以单独运行仙人掌动作模型。

   ```bash
   dotnet run --project local_simulator/TFWRMechanismModel.csproj -- cactus --size 32 --samples 100
   ```

   准备在游戏中运行的脚本须通过游戏语法、正确性和效率检查。覆盖存档已有文件前，须证明候选在同条件下效率更高。模拟和部署分别运行，详细口径见[脚本验证与替换准入](docs/script-validation.md)。
3. 确认满足[实机准入条件](leaderboard/README.md#固定效率闭环)后，在游戏空闲时部署目标脚本。同步命令会覆盖存档中已有的 `lb_hay_single.py`，并把目标榜的启动代码写入已有的 `test.py`。用 `submit` 返回的 `request_id` 替换示例中的 `123`。以相同参数和同一个 `--idempotency-key` 重试时，客户端会沿用已有请求。发起新请求时请换一个键。

   ```bash
   python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --script lb_hay_single
   python3 game_mcp/tools/run_real_game_script.py --action submit --target-script test --idempotency-key hay-single-01
   python3 game_mcp/tools/run_real_game_script.py --action wait --request-id 123 --total-timeout 600
   ```

   `wait` 默认在至少完成两轮且最近两轮的用时相差不超过 10% 后请求停止。要提交成绩，从第一次 `wait` 起就加 `--max-leaderboard-runs 0`，并按实际加速率给足客户端等待时间。游戏累计约 7200 游戏秒并完成当轮后才结算，提交本场各轮的平均用时。中途有一轮失败，整场统计作废。

   `wait` 超时后游戏会继续执行。可以用同一 ID 继续等待，或用 `--action cancel --request-id 123` 请求停止，再收取结果。游戏准备、结果回收和正常退出的命令见 [游戏控制](game_mcp/README.md#ai任务接口)。
4. 运行期间可另开终端查看状态。有足够的首轮库存样本时，客户端会按库存净增长给出预计总用时 `estimated_total_game_seconds` 和预计剩余时间 `eta_game_seconds`。仙人掌、恐龙等机制在批量结算前应观察阶段进度，快速重置榜按解锁阶段估算。第一轮完成后可查看已完成轮次的均值。

   ```bash
   python3 game_mcp/tools/run_real_game_script.py --status-only --status-lines 20
   ```

分榜报告的格式见[策略文档](leaderboard/README.md)。已接入固定生成的脚本在[母版与配方](leaderboard/interpreter_cost_notes.md#母版与固定代码生成)中维护。旧版本和有参考价值的淘汰实现可以在[历史库清单](leaderboard/research/history_manifest.json)中查到。

## 三份输出

| 输出 | 内容与读取时机 |
| --- | --- |
| 游戏 `output.txt` | 脚本打印和游戏原生文本，每次执行会清空，结束后读取 |
| BepInEx `LogOutput.log` | 模组生命周期、每轮成绩、汇总和每秒资源快照，运行时从这里看进度 |
| Unity `Player.log` | 引擎错误和异常堆栈，排查故障时与 BepInEx 日志一起查看 |

`output.txt` 和 `Player.log` 都在 `Save0` 上两级的游戏持久数据目录。`LogOutput.log` 位于配置的 BepInEx 目录。客户端在运行期间默认跳过 `output.txt`，以免争用游戏正在写入的文件。等待模式在运行中连续 30 秒读不到新增的 BepInEx 日志时会请求停止，结果页等待关闭期间除外。

## 开发入口

- 各模块的数据流和存放边界见[项目结构](docs/architecture.md)。
- 功能脚本的算法、产出速率和成就条件见[算法与速率汇总](docs/script-rate-validation.md)。
- 游戏语言的声明和编辑器配置见[类型检查说明](typings/README.md)。
- 反编译源码与科技快照的更新命令见[资源快照与反编译工具](game_mcp/README.md#资源快照与反编译工具)。

本仓库采用 [MIT 协议](LICENSE)。
