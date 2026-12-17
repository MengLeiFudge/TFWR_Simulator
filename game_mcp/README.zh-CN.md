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

同步榜单脚本。写入 `gamesave/` 时，在同一状态锁内检查空闲状态并完成复制，覆盖前自动备份到 `.codex/tmp/leaderboard-sync/<唯一编号>/`，由 `.codex` 回收工具按临时产物清理；缺少已有目标文件时拒绝新增。协议3及以上（当前4）要求 `idle` 且实时执行、打榜、结果页与后台保存字段（`executing`、`leaderboard_running`、`leaderboard_screen`、`saving`）均明确为 `false`；协议1/2（包括0.2.4）允许实时字段缺失，此时依赖 `idle`，已有忙碌标记仍会阻止覆盖。旧协议不能据此确认手动脚本是否运行，需先停止手动执行；同步期间不要手动启动脚本。活动请求、状态缺失或读取失败时均拒绝覆盖；协议3取结果后还需等模组刷新实时字段。`save2cur` 只读存档，不要求游戏空闲。默认只同步单个目标脚本：

```bash
python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --script lb_hay_single
```

单榜部署覆盖目标脚本，并将两行启动代码写入存档中已有的 `test.py`。手动打榜使用 `lb_start.py`，通过 `--sync-lb-start` 单独同步面板。显式传 `--all` 则同步全部榜单脚本和人工面板。反向 `save2cur --all` 只回收榜单策略脚本。

```bash
python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --sync-lb-start
python3 game_mcp/tools/sync_leaderboard_scripts.py cur2save --all
```

### `run_real_game_script.py`

启动或复用真实游戏，通过状态机请求模组执行目标脚本。模组侧运行没有时限，游戏侧按异步处理：**排行榜验证（`test`、`lb_start`、`lb_*`、任意调用 `leaderboard_run(...)` 的脚本，或携带 `--max-leaderboard-runs 0`）在底层 CLI 硬性强制异步，禁止 `--action run` 与文本同步等待模式**，必须先 `--action submit` 投递拿到 `request_id`，再按需用 `--action status` / `--action wait`（中断或超时绝不停止游戏内任务） / `--action result` 监控与收取。`--action run` 仅限非榜单短脚本的同步等待，并须给出 `--total-timeout`（到期客户端写 `stop_requested` 并收终态）。控制类操作省略 `--total-timeout` 时按300秒。`--max-leaderboard-runs`（短筛后自动停止）只在等待型入口生效：纯 `submit` 投递后没人监控，就不会自动停。运行请求需要协议4的模组（0.3.1）；保存时限使用 [SaveTimeoutSeconds](mod/README.zh-CN.md#配置)，模组侧兜底上限见 [MaxRunSeconds](mod/README.zh-CN.md#配置)。

```bash
python3 game_mcp/tools/run_real_game_script.py --action submit --target-script test
python3 game_mcp/tools/run_real_game_script.py --action wait --request-id 123 --max-leaderboard-runs 0 --total-timeout 600
```

默认流程：

1. 手动安装模式启动或复用游戏进程；R2 profile 模式只连接已从 R2 启动的游戏
2. 等待模组状态机进入可请求状态
3. 写入 `requested`
4. 运行中轮询 `LogOutput.log` 与状态机，避免高频读取游戏 `output.txt`
5. 等待 `done / failed / superseded`；运行中通过游标读取新增日志行
6. `done / failed` 后在文件事务中回读本次输出并确认终态；被新请求覆盖时退出，保留新请求状态

模组与客户端通过独占创建的 `.lock` 文件协调请求 ID 分配、停止和终态确认。锁异常残留时先停止游戏和全部客户端，再移除残留锁。具体字段和自写客户端要求见 [文件协议](mod/README.zh-CN.md#文件协议)。

AI 跑榜和探针显式指定 `--target-script test`。跑榜结束后用 JSON 回执的 `full_statistics=true` 核对官方完整统计。普通功能脚本可用 `--target-script` 直接指定自身入口。`--request-only` 只提交请求，默认拒绝覆盖活动请求；明确替换须加 `--replace`。终态不是活动请求，但覆盖前要求结果已归档，否则返回 `result_not_collected`；确实要丢弃旧结果时用 `--replace`。默认文本等待模式先等待 idle，超时或 Ctrl+C 会请求停止自己的任务并有限等待清理。

AI调用推荐下述JSON接口。旧版文本提交及 Python `request_script_run()` 不建立完整请求回执；它们可用 `request_script_stop(state_path, request_id, reason)` 取消，再等待 `done/failed` 并调用 `acknowledge_terminal_state(state_path, request_id)`。不要直接写 JSON；旧 ID 无权停止或清除新请求。

`--status-only` 在 requested/running/stop_requested 时默认跳过 `output.txt`；确认游戏不再写入才显式加 `--include-game-output`。有回执时按本次请求日志统计；缺少回执时只显示有限日志尾部，并标记无法提供完整统计。

#### AI任务接口

指定 `--action` 后，stdout只返回一个JSON对象，过程日志写入stderr。R2模式连接已启动的profile；`prepare`和`quit`需要支持协议2，其余控制命令需要支持协议3的模组DLL。

```bash
python3 game_mcp/tools/run_real_game_script.py --action health
python3 game_mcp/tools/run_real_game_script.py --action prepare
python3 game_mcp/tools/run_real_game_script.py --action submit --target-script test --idempotency-key cactus-candidate-01
python3 game_mcp/tools/run_real_game_script.py --action status --request-id 123
python3 game_mcp/tools/run_real_game_script.py --action wait --request-id 123 --total-timeout 90
python3 game_mcp/tools/run_real_game_script.py --action cancel --request-id 123
python3 game_mcp/tools/run_real_game_script.py --action result --request-id 123
python3 game_mcp/tools/run_real_game_script.py --action quit
```

`123`替换为提交返回的 `request_id`；各操作按需调用。`--json` 默认动作为 `submit`（投递即返回）；要持续监控并收取结果，显式加 `--action run`。`--request-only --json` 与 `submit` 等价。

| 操作 | 行为 |
| --- | --- |
| `submit` | 立即返回ID，不持续监控，不接受 `--total-timeout`。遇忙返回 `busy`；活动请求只有显式 `--replace` 才能替换；终态可直接被新请求覆盖，但要求旧结果已归档 |
| `status` | 查看指定ID或当前请求，不确认终态；活动期间不读 `output.txt` |
| `wait` | 按ID监控、收取终态并回到idle；等待超时或中断只结束等待，可用相同ID继续 |
| `cancel` | 仅停止匹配ID；随后用wait/result收取终态 |
| `result` | 终态时读取三份输出，先留存结果再回到idle；已留存结果可重复读取 |
| `run` | 仅限非榜单短脚本的提交并等待（排行榜验证底层已硬封禁）；客户端等待超时或中断会停止自己的请求并有限等待回收 |
| `health` | 查询进程、状态、路径和有限日志中的模组版本；`workspace_ready=null`，不将文件存在当作工作区已就绪 |
| `prepare` | 停止当前游戏执行、确认结果页并进入工作区；等待完成并回收，返回 `workspace_ready` |
| `quit` | 停止、保存并正常退出游戏；等待完成并回收，再确认原进程退出，返回 `game_exited` |
| `save` | 停止执行并等待保存确认；保存阶段只使用模组 `Advanced.SaveTimeoutSeconds` 配置 |
| `play/stop/ok/list` | 进入工作区、停止程序、关闭结果页或读取窗口清单；`list` 的结果在 `result_text` |
| `open/close/minimize/unminimize` | 用 `--target-script` 指定窗口；`open` 可用 `--code-file` 指定源码和 `--second-script` 指定停靠窗口 |
| `dock` | 将 `--target-script` 窗口停靠到 `--second-script` 窗口链尾 |
| `arrange` | **仅重排显式指定的脚本**（`--scripts a b ...` 或逗号分隔 `--target-script a,b`，可选 `--second-script` 停靠锚点）并将其一键全部折叠，不触碰工作区内其余窗口布局 |

控制操作不运行存档脚本。已有活动外部请求时须显式加 `--replace`；终态不阻塞新请求，但要求旧结果已归档（先 `result`，或 `--replace` 明确丢弃）。手动执行没有外部请求ID时，prepare/quit直接停止它。保存失败或游戏确认窗口阻塞时返回失败；不默认选择未知弹窗。验收结束且近期不再使用游戏时调用quit。
幂等键在同一状态目录内持久有效。相同键、命令、目标窗口、第二窗口、源码文件路径与输出路径复用原ID；参数不同返回 `idempotency_conflict`。所有提交类操作均可用 `--idempotency-key` 和 `--replace`，查询操作不接受它们。更换脚本内容或发起新一轮应使用新键。中断发生在回执写入与状态投递之间时返回 `submission_unknown`，不会自动重复启动。未提供键时，每次提交都是新请求。

回执在状态文件旁的 `config/mlj.tfwr.oracle-runner.state.requests/`，不写Save0。`<id>.json`保存输出起点、增量查询游标及终态摘要，`<id>.result.json`保存含三份完整输出的终态报告，`key-<hash>.json`保存幂等索引，`0.json`预留递增ID。新版仍可读取旧版内嵌完整结果的回执。回执随请求累计，当前不自动清理。完整报告及摘要保存后才确认idle；确认失败可用同一ID重试result回收。旧客户端请求缺少起点，或监测到模组日志被替换/截断时，`output_complete=false`。被替换且尚未保存的请求标记 `superseded`，不读取新请求的输出。

回执分别提供 `outcome`、`reason_code`、`completed_runs`、`average_game_seconds` 与 `full_statistics`。只将真实 `run=` 日志计入完成轮；`progress.prediction=true` 表示轮内估算。默认达到至少两轮且最近两轮差异不超过10%时主动停止，`reason_code=sample_limit`，不等于官方完整统计。要等待完整统计，设 `--max-leaderboard-runs 0`，并给足请求和等待超时。完成轮和汇总支持已有存档脚本的普通名称（如 `test`），按日志格式及请求 ID 归属识别。

JSON任务接口的 stdout **默认精简输出**（保留控制面字段、末尾 10 行 `game_output_lines` 和末尾 5 行非 `item_snapshot` 的 `mod_output_lines`，单次响应 `< 1 KB` 避免截断）；需要展开完整尾部日志时显式传 `--full-logs`（条数由 `--status-lines` 控制，默认 80）。完整三份日志始终归档于 `result_path`。活动任务按保存的字节游标读取新增完整日志行，重复查询不从起点重读全日志；旧版文本 `--status-only` 保留原有行为。

### `run_leaderboard_batch.py`

面向 AI 的统一实机打榜与进度查询入口——只需传入一个或多个榜单名（支持省略 `lb_` 前缀），或使用 `--all-improved` / `--live-progress`：

```bash
# 只读查看按历史实机墙钟从快到慢排序的执行计划与重试策略
python3 game_mcp/tools/run_leaderboard_batch.py --all-improved --plan-only

# 1 秒查看当前运行中实机请求的精简 JSON 进度（已完成轮数、实时均速、已跑墙钟与预计剩余时间）
python3 game_mcp/tools/run_leaderboard_batch.py --live-progress

# 按最快优先顺序自动执行一个或多个榜单的异步实机完整统计
python3 game_mcp/tools/run_leaderboard_batch.py pyramids_single maze_single mushrooms_single
```

- **最快实机优先**：默认 `--sort fastest` 按历史完整实机墙钟升序执行（`--sort input` 保持原序）。
- **10 分钟快榜重跑预算**：单场 `< 10 分钟`（`--retry-threshold-seconds 600`）且实机均速未达 `leaderboard_progress.json` 模拟均值时，在 **10 分钟单榜预算**（`--retry-budget-seconds 600`）内自动重跑直至达标；单场 `≥ 10 分钟` 的榜严格仅跑 1 次。
- **全流程安全封装**：检测到游戏正在运行会拒绝打断；仅在 `idle` 状态同步脚本；每榜完赛自动刷新 Steam 公开榜缓存，整批结束后自动同步 `lb_start.py` 到存档。

`output_lines`、`outputs_truncated`标明展示截断，完整终态报告在 `result_path`；新版归档直接保存报告对象，旧版路径仍指向含 `result` 字段的回执。结果同时保留BepInEx与Unity日志。退出码0表示该操作正常结束，仍须检查 `outcome/full_statistics`；忙为3，执行或接口错误为5，参数解析错误为2。`submit`没有持续监控：调用者应及时wait，或自行有界监看并取消、回收。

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
