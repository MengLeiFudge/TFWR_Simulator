# 游戏控制

[English](README.md) | 简体中文

`game_mcp/` 集中维护游戏协调器与[游戏内模组](mod/README.zh-CN.md)。Python 包 `tfwr_orchestrator` 负责部署、请求与结果采集。

日常资源生产使用[单文件资源脚本](../resource_farming/README.zh-CN.md)，排行榜同步工具只处理榜单脚本。

如果你只想知道“第一次怎么把整个仓库跑起来”，先看仓库根目录 `README.md`。  
如果你要继续看 Python 协调器到底负责什么、CLI 怎么分工、路径怎么推导，看这里。

## 子项目职责

它负责以下工作：

1. 解析 `.env` / `TFWR_SAVE_ROOT` / `TFWR_GAME_ROOT` / `TFWR_BEPINEX_ROOT`
2. 部署排行榜脚本并为 AI 跑榜生成 `test.py`
3. 通过 `state.json` 请求 Unity 模组执行脚本，并读取：
   - 游戏 `output.txt`
   - `BepInEx/LogOutput.log`
   - Unity `Player.log`
4. 从 Steam 公开榜批量缓存成绩，并结合本地模拟生成进度总表、公开快照和人工面板

## 目录约定

- `src/tfwr_orchestrator/`
  - 真实业务逻辑
- `tools/*.py`
  - CLI 入口
  - 只负责参数接线，不重复实现业务逻辑

当前核心实现文件：

- `src/tfwr_orchestrator/config.py`
- `src/tfwr_orchestrator/leaderboard_sync.py`
- `src/tfwr_orchestrator/real_game_runner.py`
- `src/tfwr_orchestrator/output_capture.py`
- `src/tfwr_orchestrator/leaderboard_cache.py`
- `src/tfwr_orchestrator/leaderboard_steam.py`

## 配置输入与路径推导

配置默认来自仓库根目录 `.env`：

- `TFWR_SAVE_ROOT`
  - 指向真实 `Save0`
  - 用于推导 `gamesave/`
  - 用于推导游戏 `output.txt` 和 Unity `Player.log`
- `TFWR_GAME_ROOT`
  - 指向游戏安装目录
  - 用于定位游戏 EXE 和游戏资源
- `TFWR_BEPINEX_ROOT`（可选）
  - 指向手动安装或 R2 profile 的 `BepInEx` 目录
  - 未设置时使用 `TFWR_GAME_ROOT/BepInEx`
  - 用于推导 `config/mlj.tfwr.oracle-runner.state.json` 和 `LogOutput.log`
  - 运行 CLI 时可用 `--bepinex-root` 显式覆盖

补充说明：

- 如果 shell 已设置同名环境变量，代码会优先使用环境变量
- 在 WSL 中运行时，可以直接保留 `C:\...` / `D:\...` 写法，`config.py` 会自动转换为 `/mnt/c/...` / `/mnt/d/...`
- 仓库根目录真实存档链接目录名固定为 `gamesave/`

## CLI 入口

### `refresh_gamesave_link.py`

重建仓库根目录 `gamesave/` 到真实 `Save0` 的链接：

```bash
python3 game_mcp/tools/refresh_gamesave_link.py
```

### `sync_leaderboard_scripts.py`

同步榜单脚本（固定子命令模式）。写入 `gamesave/` 时，在同一状态锁内检查空闲状态并完成复制，覆盖前自动备份到 `.codex/tmp/leaderboard-sync/<唯一编号>/`，缺少已有目标文件时拒绝新增。

```bash
python3 game_mcp/tools/sync_leaderboard_scripts.py push-script lb_hay_single
python3 game_mcp/tools/sync_leaderboard_scripts.py push-start
python3 game_mcp/tools/sync_leaderboard_scripts.py push-all
python3 game_mcp/tools/sync_leaderboard_scripts.py pull-script lb_hay_single
python3 game_mcp/tools/sync_leaderboard_scripts.py pull-all
```

### `run_real_game_script.py`

启动或复用真实游戏，通过状态机请求模组执行目标脚本（固定子命令模式，stdout 始终只输出一个 JSON，过程日志走 stderr）。**所有危险或切换语义的操作都拆分为独立子命令，所有可选参数均有安全默认值；除显式 `cancel` / `replace` / `force-*` 外，任何等待、超时或看门狗告警均绝不向游戏发送取消指令。**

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

| 子命令 | 行为与安全边界 |
| --- | --- |
| `submit` | 异步投递（默认 `test`），立刻返回 `request_id`；遇运行中任务返回 `busy`，绝不覆盖 |
| `replace` | 独立高危子命令：显式停止当前活动/未回收请求并异步投递新脚本（默认 `test`） |
| `wait` | 纯只读等待当前或 `--request-id` 终态并归位 `idle`；内置 8 小时上限、3 分钟无心跳检测与 30 分钟无新完成轮检测，**任何超时/告警/中断仅退出客户端并回报现场，绝不取消游戏任务** |
| `status` | 纯只读查看当前或 `--request-id` 状态，不回收、运行中不读 `output.txt` |
| `result` | 终态收取三份完整输出并归档、归位 `idle` |
| `cancel` | 唯一取消运行中脚本的子命令（默认当前活动请求，也可传 `--request-id`） |
| `run-short` | 仅限非榜单短脚本的提交并等待（硬封禁 `test`/`lb_*` 及含 `leaderboard_run(` 的脚本；超时绝不取消任务） |
| `health` | 纯只读查询进程、状态、路径与模组版本 |
| `prepare` / `quit` | 空闲时准备进入工作区 / 保存并退出游戏；遇活动外部请求拒绝打断（返回 `busy`） |
| `force-prepare` / `force-quit` | 显式强制停止当前外部请求后执行 `prepare` / `quit` |
| `save` / `play` / `stop` / `ok` / `list` | 保存 / 进入工作区 / 停手动执行 / 关闭结果页 / 列出窗口清单（均不打断活动外部请求） |
| `open` / `close` / `minimize` / `unminimize` / `dock` / `arrange` | 窗口管理（默认目标 `test`，`arrange` 仅按 `--scripts` 叠放并折叠指定窗口） |

### `run_real_game_queue.py`

面向实机单通道独占执行的**声明式优先级队列**（固定子命令模式）：调用方随时声明要跑哪些榜（不碰 `Save0`、不撞 `busy`、自动去重），唯一消费者按**最快实机优先**串行完成「`idle` 校验 → 同步存档并自动备份 → `submit` → `wait` → 刷新公开榜缓存 → 同步 `lb_start.py`」。

```bash
# 随时声明要跑的榜单（自动去重，不碰游戏与存档）
python3 game_mcp/tools/run_real_game_queue.py add lb_maze lb_mushrooms
python3 game_mcp/tools/run_real_game_queue.py add-improved

# 查看按最快实机排好序的待跑清单与历史
python3 game_mcp/tools/run_real_game_queue.py list

# 队尾挂上「全部跑完自动安全关游戏」（若由消费者经 Steam 自动启动游戏会自动登记）
python3 game_mcp/tools/run_real_game_queue.py add-quit

# 启动常驻消费者（空队待命）或一次性跑完并关游戏
python3 game_mcp/tools/run_real_game_queue.py start
python3 game_mcp/tools/run_real_game_queue.py drain

# 柔和停队（等当前正在跑的榜自然跑完后退出，绝不中途取消）
python3 game_mcp/tools/run_real_game_queue.py stop
```

### `run_leaderboard_batch.py`

面向 AI 的统一实机打榜与进度查询入口（固定子命令模式）：

```bash
# 1 秒纯只读查看当前运行中实机请求的精简 JSON 进度
python3 game_mcp/tools/run_leaderboard_batch.py progress

# 只读预看全部模拟突破榜或指定榜的执行排序与重试计划
python3 game_mcp/tools/run_leaderboard_batch.py plan-improved
python3 game_mcp/tools/run_leaderboard_batch.py plan lb_maze lb_ores

# 执行全部突破榜或指定榜单的完整实机打榜（默认最快优先、8h 安全等待上限、永不自动取消）
python3 game_mcp/tools/run_leaderboard_batch.py run-improved
python3 game_mcp/tools/run_leaderboard_batch.py run lb_maze lb_ores
```

- **最快实机优先**：默认 `--sort fastest` 按历史完整实机墙钟升序执行（`--sort input` 保持原序）。
- **10 分钟快榜重跑预算**：单场 `< 10 分钟`（`--retry-threshold-seconds 600`）且实机均速未达 `leaderboard_progress.json` 模拟均值时，在 **10 分钟单榜预算**（`--retry-budget-seconds 600`）内自动重跑直至达标；单场 `≥ 10 分钟` 的榜严格仅跑 1 次。
- **全流程安全封装**：检测到游戏正在运行会拒绝打断；仅在 `idle` 状态同步脚本；每榜完赛自动刷新 Steam 公开榜缓存，整批结束后自动同步 `lb_start.py` 到存档。

### `refresh_leaderboard_cache.py`

```bash
python3 game_mcp/tools/refresh_leaderboard_cache.py steam    # 通过本机 Steam SDK 只读刷新（可选 --script）
python3 game_mcp/tools/refresh_leaderboard_cache.py web      # 通过公开网页接口刷新（可选 --script/--proxy）
python3 game_mcp/tools/refresh_leaderboard_cache.py rebuild  # 纯离线重建进度总表、快照和 lb_start.py
```

### 排行榜缓存

```bash
# 刷新当前研究榜，可重复--script；用户查询全榜时省略--script
python3 game_mcp/tools/refresh_leaderboard_cache.py --script lb_maze
python3 game_mcp/tools/refresh_leaderboard_cache.py --script lb_bamboo --script lb_bamboo_single
python3 game_mcp/tools/refresh_leaderboard_cache.py
python3 game_mcp/tools/refresh_leaderboard_cache.py --offline
```

项目内固定支持常规16榜和地下14榜。默认通过Steam网页读取每榜前100名，无需Steam登录或API key；`--limit`允许1..1000，每100条分页。网页模式最多并发4个榜，单次响应上限2MiB，网络中断或临时服务错误最多尝试3次，每次网络超时由`--timeout`指定。请求带新查询标记和禁止缓存的请求头，每个成功榜保留实际UTC查询时间。

Steam网页出现TLS或代理错误时，可用已登录的Steam客户端读取相同公开榜，无需启动游戏：

```bash
py.exe -X utf8 game_mcp/tools/refresh_leaderboard_cache.py --steam --timeout 5
py.exe -X utf8 game_mcp/tools/refresh_leaderboard_cache.py --steam --script lb_mushrooms
```

`--steam`使用配置游戏目录随附的`steam_api64.dll`，要求64位Windows Python和已登录的Steam客户端。它串行分页，核对内部榜名与公开榜ID，独立查询当前账号，并验证客户端账号与安装清单LastOwner相同。此路径只绑定读取接口，不上传成绩、不启动或停止游戏、不写存档；无需安装额外依赖。`--timeout`限制每次SDK异步调用。它不接受`--proxy`，也不与`--offline`合用。缓存的`transport`及来源快照区分Steam网页和Steam SDK，保留真实查询日期。

当前账号从配置游戏安装目录对应Steam清单的`LastOwner`识别。先在已读排名中核对；账号不在已缓存范围时另查账号行，完整小榜没有该账号则记“未上榜”。无法识别账号时写“未核实”，不使用历史复跑或估计名次代替。缓存只保存账号身份摘要、名次和成绩，避免不同账号混用；不保存玩家姓名或Steam ID。

数据与报告各有固定归属：

- [公开事实缓存](../leaderboard/leaderboard_cache.json)：30榜来源、实际UTC查询时间、总人数、连续前N名以及账号核对记录。兼容读取旧16榜缓存；缺榜保持缺失。
- [本地研究状态](../leaderboard/leaderboard_progress.json)：每榜名称、`simulation_seconds`、`simulation_basis`及`evidence`。已有更快有效模拟即更新，不要求完成整个原目标；批量机制须先兑现完整周期。时间保留报告原精度，具体观察窗口、源版本及下一步研究方向归对应单榜文档。
- [排行榜进度](../leaderboard/leaderboard_progress.md)：由上述两份JSON生成六列纯成绩总表，按距#1倍率排序；各榜策略与历史归[按榜研究](../leaderboard/research/README.zh-CN.md)。
- [公开快照](../leaderboard/status_snapshot.md)：逐榜来源、原查询时间、账号核对时间及最近刷新错误。
- [人工总览面板](../leaderboard/scripts/lb_start.py)：每榜三行，显示启动命令、成功条件和与总表同源的五项成绩。

报告固定展示六列：“排行榜、实机、模拟、#1、#3、#10”。实机取账号公开最高并附排名；#1／#3／#10时间后各附`(min(有效实机,有效模拟)/该名次时间-1)×100%`，正数表示我们更慢，负数表示我们更快，无可比实机和模拟时只显示公开时间。榜上没有 #3 或 #10 时，使用已缓存的末名时间及排名计算差距。缓存未覆盖所需名次时显示“未缓存”。来源日期和刷新错误集中在公开快照，规则见[状态汇报](../leaderboard/README.zh-CN.md#排行榜状态汇报)。

联网刷新和 `--offline` 都会生成进度、快照和人工面板。离线重建沿用缓存原查询日期。联网仅替换校验成功的榜，失败保留旧数据及原日期并在来源说明；任一公开或账号查询失败退出码1。两份JSON可离线重建报告；`--cache`、`--local-progress`、`--progress`、`--snapshot`分别指定路径。公开缓存目录不放实验回执，批次原始报告留`.codex/`。

需要代理时传`--proxy http://代理地址:端口`，省略时使用系统/环境代理。代理仅监听Windows回环时，从仓库根目录使用Windows Python：

```bash
py.exe -X utf8 game_mcp/tools/refresh_leaderboard_cache.py --script lb_maze --proxy http://127.0.0.1:7890
```

通过`pip install -e game_mcp`安装后也可运行`tfwr-leaderboards`，参数相同。抓榜命令只读取公开成绩并更新仓库数据，不启动游戏或运行存档脚本。

### 资源快照与反编译工具

```bash
python3 game_mcp/tools/refresh_decompiled_sources.py --help
python3 game_mcp/tools/extract_unlock_snapshot.py --help
python3 game_mcp/tools/extract_leaderboard_snapshot.py --help
```

科技事实表默认固化到 `references/unlocks/`：

```bash
python3 game_mcp/tools/extract_unlock_snapshot.py --format json --output references/unlocks/unlock_snapshot.json
python3 game_mcp/tools/extract_unlock_snapshot.py --format markdown --output references/unlocks/unlock_snapshot.md
```

## 输出与轮内预测

- 游戏 `output.txt`：脚本打印和游戏原生文本，执行时清空重写，结束后回读。
- BepInEx `LogOutput.log`：模组生命周期、完成轮/汇总、每秒 `item_snapshot`、取消和超时原因。
- Unity `Player.log`：引擎异常和堆栈，与模组日志共同诊断。

整场实机排行榜预计还需多少现实秒，直接读 `item_snapshot` 的 `leaderboard_eta_real_seconds`。字段含义与出现时机见[模组日志说明](mod/README.zh-CN.md#输出)。

等待模式每 5 秒输出进度；`--status-only` 也能查看。首轮的 `progress_percent` 是当前库存/目标量，`prediction=true basis=inventory_linear` 明确标识线性预测：

- `eta_game_seconds` / `eta_game_time`：预计剩余游戏时间。
- `estimated_total_game_seconds` / `estimated_total_game_time`：当前游戏时间加剩余预测；与同版本整轮基线和阶段目标比较用这一项，公开排名时间仅供参考。
- `eta_real_seconds`：按当前实际加速率估算电脑占用时间，不用来比较策略。

估算只使用同一请求、同一轮的快照；缺采样、无正增长或 Fastest Reset 解锁目标时说明不可估算。批量收获前库存为零不能说明卡住，须看阶段日志。首轮完成后切换完成轮均值；`finished=false` 的取消摘要不计入成绩，也不把总均值复制成单轮样本来判定稳定。

## 最小联调顺序

```bash
python3 game_mcp/tools/refresh_gamesave_link.py
python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --script lb_hay_single
python3 game_mcp/tools/run_real_game_script.py --action run --target-script test --total-timeout 600
```

## 验证

帮助命令：

```bash
python3 game_mcp/tools/sync_leaderboard_scripts.py --help
python3 game_mcp/tools/run_real_game_script.py --help
python3 game_mcp/tools/refresh_decompiled_sources.py --help
python3 game_mcp/tools/extract_unlock_snapshot.py --help
python3 game_mcp/tools/extract_leaderboard_snapshot.py --help
```
