# C# 无界面脚本模拟器

[English](README.md) | 简体中文

这是游戏脚本的本地执行入口。运行时只需要.NET 10，不需要Unity、Steam、BepInEx或真实存档。它直接使用原版语言解释器、调度器、农场和地下世界源码，配套原版资源快照。

## 构建与运行

在仓库根目录执行：

```bash
dotnet build local_simulator/headless/TFWRSimulator.csproj -c Release
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll resource_farming/block.py --preset all --item Dynamite=2000 --seconds 60 --wall-seconds 10 --json block-report.json
```

WSL 中构建和执行使用 Windows `dotnet.exe`，例如 `"/mnt/c/Program Files/dotnet/dotnet.exe"`。从仓库根目录传相对路径，避免把 WSL 绝对路径传给 Windows 进程。

```bash
# 只检查入口及其全部静态导入，包括未执行分支中的导入。
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll resource_farming/hay.py --syntax-only

# 指定seed时按其重放随机，并行轮数与seed数一致，共享墙钟预算。
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus_single.py --seeds 0,1,123 --jobs 3 --seconds 30 --wall-seconds 10

# 只给jobs时按游戏方式随机取3个种子，并行跑3轮，随机机制同游戏。
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus_single.py --leaderboard cactus_single --jobs 3 --seconds 30 --wall-seconds 10

# 使用原版排行榜盘面、材料、科技、单机限制和地下特征配置。
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_mushrooms_single.py --leaderboard mushrooms_single --seconds 30 --wall-seconds 10
```

`--help` 显示完整参数。默认窗口为30游戏秒、10墙钟秒、200万次内置调用和5000万个解释器节点。墙钟上限最多600秒，不随seed数相乘；优先从短窗口开始，只有单轮本身很长（重置榜）才抬高。父进程给报告回收保留最多1秒宽限，超过后终止自己的工作进程并报告 `hard_timeout`。每约2墙钟秒输出进度到stderr；stdout只输出JSON。

## 估计单轮期望时间

用 `--leaderboard` 选择排行榜场景。默认使用原版排行榜随机流（`game_leaderboard_random`），每轮重新初始化并完整运行至目标；不传 `--sample-runs` 时默认开启**自适应早停**（`sampling_policy=adaptive`）：**只要模拟均值已稳定**（满 `--min-stable-runs` 默认 6 轮且 95% t-CI 半宽 `≤ max(--stable-abs 0.25s, 均值 × --stable-rel 0.25%)`）或达到 `--max-adaptive-runs`（默认 30 轮）或短墙钟上限（Rust 默认 `15s`）即自动结束，不再硬凑 7200 游戏秒。需要固定轮数时显式传 `--sample-runs`；搭配 `--seed-start` 则按固定种子序列做同条件配对对照（判断新版是否真正提速的主判据）。Rust 模拟器本体已彻底移除 `--max-simulated-ns` 并强制写死单轮 `5s` / 整进程 `15s` 不可绕过的真实墙钟硬上限。抽样器默认留出一个逻辑核，至少启动一个工作进程。队列指定 `PI_HEAVY_WORKERS` 时采用队列预算。Windows 下同一登录会话一次只运行一批抽样，控制进程退出时系统会回收它的子进程。

```bash
python3 local_simulator/headless/session.py leaderboard/scripts/lb_maze.py --leaderboard maze --sample-runs 20 --total-wall-seconds 120
```

`session.py` 与 `fast_screen.py` 均支持 `--backend auto|rust|csharp`（默认 `auto`）。常规排行榜及 `--act-cost`/`--poll-ripe` 反事实在检测到已编译的 Rust 子模块（`local_simulator/tfwr-sim/target/{pgo,release}/tfwr-sim`）时自动走 Rust 后端；包含 `--hot-spots`/`--barrier-trace`/自定义覆盖 `--extra` 参数、非排行榜场景或显式 `--backend csharp` 时走 C# 后端。`fast_screen.py` 的 Stage 0 `--syntax-only` 始终使用原版 C# Parser，`pair_report.py` 会拒绝跨后端混比。

`--total-wall-seconds` 默认和上限均为 300 秒。要分批跑固定种子，首次指定 `--seed-start 1 --sample-runs 20 --total-wall-seconds 120`。若整批超时且已完成的轮次均无警告、无丢输出，重复原命令并追加 `--resume-from .codex/tmp/sessions/maze-sample.json`，将 `maze` 换成实际榜单。续跑会核对脚本、依赖和模拟环境。请给外层命令留出写报告的时间，强制中断时只能恢复到最近一次写完的报告。

Windows 上，Antigravity 加载项目的 `.agents/hooks.json` 后，普通 `run_command` 在独立的 Windows PowerShell 作业中执行，最长 300 秒，父终端退出也会触发回收。实机长任务请单独执行 `python game_mcp/tools/run_leaderboard_batch.py` 或 `python game_mcp/tools/run_real_game_script.py`，使用简单参数，勿串联其他命令。

报告默认写入 `.codex/tmp/sessions/<榜单或脚本>-sample.json`，同名重跑会覆盖文件。加 `--no-output` 只打印摘要。`--run-seconds` 是每轮的游戏时间上限，默认 7200 秒。抽样器按抽取顺序接收结果，同一批并行进程也能有序计入返回轮次。

固定样本和自动估计都将种子分到并行工作进程。每个进程串行运行至多 8 轮，复用资源和词法结果，每轮重新解析并建立独立世界。单轮执行超过 1 秒时主动更换进程，以控制长轮累积的运行开销。工作进程逐轮返回 JSON，遇到超时或异常退出时，已经收到的结果照常使用，剩余轮次在预算内重新分配。直接调试可用 `--worker-batch --seeds 1,2,3`，标准输出每行一份 JSON，预算按轮生效。

### 固定种子配对筛选与轻量硬门禁（`fast_screen.py`）

L2 原型筛选**优先使用 `fast_screen.py`**，由代码强制执行两阶段早停与硬墙钟上限，避免对明显慢于基线的原型消耗长验证时间：

```text
python local_simulator/headless/fast_screen.py --leaderboard maze --baseline leaderboard/scripts/lb_maze.py .codex/tmp/cand1.py .codex/tmp/cand2.py
```

- **Stage 0**：原版 `--syntax-only` 语法检查，失败直接淘汰。
- **Stage 1（默认 2 种子，硬墙钟 30s，单轮游戏秒按基线最大轮 × 1.35 封顶）**：开启 `--fail-fast` 与 `--stop-if-slower-than`，任一轮失败/告警或 2 种子配对均差慢于基线（默认容差 `0.0s`）立刻杀死剩余进程并 `REJECT_STAGE1`，绝不进入 Stage 2。
- **Stage 2（默认 6 种子，硬墙钟 60s）**：仅对通过 Stage 1 的候选执行，同样带早停；全批还受 `--batch-wall`（默认 120s）硬限制。
- `session.py` 底层同步支持 `--total-wall-seconds`、`--fail-fast`、`--stop-if-slower-than BASE.json`、`--min-screen-runs` 与 `--slower-margin`。

需要完整配对报告时，用 `session.py --sample-runs 20 --seed-start 1` 分别生成两份报告。两侧使用相同盘面、初始状态、资源表、程序集和单轮预算。入口和依赖各自记录 SHA-256，允许比较不同版本的脚本。

```text
python local_simulator/headless/pair_report.py baseline.json candidate.json --json pairs.json
```

工具按 seed 对齐，列出任一侧失败的轮次，并对共同成功轮计算候选减基线的均差、标准差、标准误、95% t 区间、胜率和极值。同名数值型 `phases` 或 `checkpoints` 也按共同成功轮比较，单位使用游戏秒。只接受可按 seed 重放的报告，固定种子结果用于筛选。

### 动作计费与成熟反事实

`--act-cost swap=0.05` 将成功交换的原生动作费用缩放到 5%。`--act-cost move:lb_dinosaur.py:10-200=0.5` 只缩放该模块指定行范围内的成功移动。支持 `move`、`swap`、`plant`、`harvest`、`till`、`use_item`、`unlock`、`spawn_drone`。因子 `1` 保留原费用，其余因子按最近整数计费，最低 1 tick。多条匹配时最后指定的规则生效。

`--poll-ripe MODULE.py:LINE` 在该行的 `can_harvest()` 遇到未成熟作物时立即执行该作物的原生成熟逻辑，可能改变成熟事件驱动的随机结果及其他无人机所见的状态。多条规则可以分别指定源码位置。

`--vm-scale FACTOR` 仅缩放非 API 的纯解释器 AST/字节码节点费用（合法范围 `0.01..10.0`，不改动 1t/200t 原生 API 费用），内部按机位使用整数残差累加器（Bresenham）确保调度器 `OpCount` 始终严格为整数，杜绝忙等循环零 tick 死锁。

三类选项均可直接传给模拟器，或经 `session.py --extra "--vm-scale 0.5" --sample-runs 20 --seed-start 1` 配对实验；如需评估单项及成对交互收益 $I_{A,B} = G_{AB} - (G_A + G_B)$，直接运行 `python local_simulator/headless/cf_diag.py <script> --leaderboard <board> --factor vm50="--vm-scale 0.5" --factor move50="--act-cost move=0.5" --pair vm50+move50`。

反事实报告标记 `counterfactual`，记录配置和每轮 `counterfactual_hits`。`session.py` 只接受固定样本并留空正式均值字段。配对差反映所设干预在给定场景下的效果，用于筛选值得优化的机制。

### 多机收割屏障诊断

```text
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus.py --leaderboard cactus --seeds 1,2,3,4,5 --seconds 30 --wall-seconds 120 --barrier-trace cactus.jsonl
python local_simulator/headless/barrier_diag.py "cactus.seed-*.jsonl" --harvest-item cactus --min-gain 1000 --json cactus-hol.json
```

`--barrier-trace` 默认关闭。开启后逐次记录收割、种植、交换、用物品、起飞子机、等待、移动和翻地的源码位置、无人机及代次、前后坐标、发起和原生提交时间、计费与成功状态。`wait_for()` 的完成时间是收到返回的时刻，普通动作的完成时间是效果结算时刻，动作后等待的 tick 单列。多 seed 自动分文件，`session.py` 可通过 `--extra` 传入该选项。

默认按成功收割划波。可以用 `--harvest-site MODULE.py:LINE` 选定结算行，或用 `--harvest-item` 与 `--min-gain` 选择立即入库的批量收割。用可重复的 `--signal MODULE.py:LINE` 指定协议中的就绪信号，汇总最后一次匹配信号到收割的间隔。

每个机位的完成时间从上一波收割算到它最后一次成功工作，首波从世界时间零点起算。随机抬升为 `mean(max_d T) − max_d mean(T)`，静态不均为 `max_d mean(T) − mean_d mean(T)`。临时机位阵容变化时，按相同阵容统计，并补充所有样本共有机位的对照。头两机差、队头排行、末次工作和收割的间隔使用各波实际参与的全部机位。这些时间用于定位值得检查的机位和源码行，显式就绪协议可以用信号间隔进一步核实。

### 固定样本区间

固定样本抽样按抽取顺序汇总全部完成轮，结束后在 `game_leaderboard_random` 模式下计算标准双侧 Student-t 95% 区间半宽（`t_{0.975, n-1} × SE`，其中 `SE = SD / √n`），写入 `mean_ci_half_width_game_seconds` 与 `mean_ci95_half_width_game_seconds`。遇到失败、超时或环境不一致时保留已计入轮次，正式均值留空，保留成功轮的描述统计。

`runs_with_warnings` 统计有已记录警告的轮数，逐轮 `detail[].warnings` 保留警告原文。检查模拟结果时同时核对这些警告和 `output_dropped`。缺料警告列出物品、请求量、实际库存、无人机、源码行与调用链。库存不足时游戏返回 `False`，本轮仍可能完成目标。

比较候选与基线是否真正提速时，优先使用固定 seed 配对（`--seed-start` + `pair_report.py`）消除随机种子噪声；固定轮数随机抽样用于记录无偏均值和检查零失败／零警告，高方差榜可按需加大 `--sample-runs` 或追加独立留出 seed 块。

`--preset max` 为基础游戏满科技，`all` 包含地下DLC，`reset` 为重置初始条件。满科技默认只有Pumpkin和Power各10亿，其余库存为0；具体实验应明确提供材料。`--scenario` 接受 `preset/items/unlocks/goal/leaderboard`；命令行 `--item`、`--unlock` 最后覆盖。`--save` 只读导入科技和库存，不恢复存档地形或运行状态；同一科技的多条等级记录取最高级。排行榜、preset与save作为初始条件来源不能混用，这也适用于场景JSON中的preset。

`items`和`unlocks`必须是对象。同一输入层中，`Coal`与`Items.Coal`等别名属于同一项，重复设置会报错；不同层之间仍允许覆盖。`--size 1..32` 固定整个模拟期间的田边。验证 `set_world_size()` 时沿用默认值 `0`，由 Expand 科技和脚本的尺寸设置决定实际田边。使用排行榜场景时，显式材料、科技、目标或地图覆盖会令报告的 `leaderboard_has_overrides=true`；这类组件实验不能当作原始排行榜条件下的整轮成绩。

```json
{"preset":"all","items":{"Dynamite":2000},"unlocks":{},"goal":{"item":"Block","amount":1000000}}
```

目标只用于结束时报告，不会替脚本提前终止。连续脚本到窗口即停止；恐龙等批量结算仍须由脚本完成至少一轮后才能比较效率。部署准入继续遵守[脚本验证规则](../../docs/script-validation.md)，语法边界见[原版语言检查](syntax-validation.md)。

## 执行范围与边界

- 原版Tokenizer、Parser、AST和内置函数：游戏语言、模块导入、作用域、容器、错误和操作计费。不会把游戏脚本交给CPython执行。
- 原版199t调度、纳秒事件、无人机状态及随机流；等待子机返回、取消子机和资源竞争沿用原版实现。
- 地上作物、伴生、水肥、南瓜合并、仙人掌、恐龙、迷宫；地下生成、开采、爆炸、塌方、矿物、蘑菇、金字塔、扫雷和藏宝图。
- 30个原版排行榜资源场景。原版对资源榜和Reset使用加密随机源，本工具每轮重新抽取种子，报告标记 `game_leaderboard_random`。给 `--seed` 或 `--seeds` 才改为按种子重放，报告标记 `seeded_leaderboard_screening`，该模式只用于同一随机下的配对筛选。
- 不模拟画面、音效、鼠标拾取或Steam成就到账。原版模拟内部的递归 `simulate/leaderboard_run` 保留警告行为；由CLI选择要模拟的脚本和场景。`tap` 保留模拟内计时，不发送外部点击。
- 警告和错误以原版消息键报告，不载入游戏的中文本地化资源。图形变换只服务不影响机制的显示调用；不支持的拾取/加权动画求值明确抛错。世界生成内部异常也会使运行失败，不静默产出有效报告。
- **启动版本一致性硬校验**：每次启动 `TFWRSimulator` 或 `session.py` 时都会即时计算本机已安装 `Core.dll` / `Utils.dll`（若已配置 `TFWR_GAME_ROOT`）的 SHA256，并与 `data/assets.json`、`Native/source.json` 及 `references/DecompiledSource/source-manifest.json` 比对；一旦不一致立即以 `game_version_mismatch` 中止并提示同步反编译、导出资源与重编译指令，不提供绕过参数。

实现完整性、方法覆盖与长期精度分开判断。直接采用原版源码并不等于所有参数组合都经过实机验证。已覆盖范围、误差和迁移状态见[验收记录](validation.md)。

## 报告

报告包含脚本与全部依赖SHA256、模拟程序集和资源SHA256、场景/存档输入SHA256、seed、实际初始科技/库存/地图、纳秒时间、净库存、调用数、API tick、无人机与表层格子状态、停止原因和脚本输出。`initial_state`来自原版Farm初始化后的有效状态，包含基础必有科技，并按当前场景过滤不可用DLC；`input_hashes`标识本次实际读取的JSON字节。`goal`记录显式目标，`leaderboard_goal`记录原版榜单目标。报告是观测摘要，不是可恢复整个世界的存档。

| 字段 | 含义 | 用途 |
| --- | --- | --- |
| `game_seconds` | 模拟世界推进的游戏时间 | 计算资源产出速率、游戏任务及成就窗口 |
| `efficiency.items.<资源>.net_change` | 本次实际入库净增长，消耗可以为负 | 扣除初始库存，保留运行材料消耗 |
| `efficiency.items.<资源>.net_per_game_second` | 净增长除以实际游戏秒 | 连续产出对照和重置路线计价 |
| 单seed报告的 `wall_seconds` | 该轮从准备到生成报告时的实际耗时 | 观察执行器的本地计算开销 |
| `wall_phases` | 校验、准备、执行、构造报告的实际耗时（秒） | 校验只在每个工作进程的首轮计入，进程启动与 JSON 写出可用外部时钟衡量 |
| 性能对照中的 `command_seconds` | 外部计时器测得整条命令从启动到退出的实际耗时，含进程启动、报告输出和回收 | 衡量用户等待时间，比较完整命令速度 |

`efficiency.elapsed_game_seconds`与`game_seconds`相同，计入本次初始化、执行、移动、成熟和同步。状态快照完整且时间大于0时，`efficiency.valid=true`；错误、中途打断导致不完整状态或零时间时，速率为null。正常到达游戏窗口、或在调度步之间到达墙钟预算，可以报告已观测到的平均速率。该标记只说明速率可以计算，不证明批量生产已经结算，也不代表允许部署。运行中购买科技时，整段平均速率不能当作升级后稳定速率。重置路线的投资比较见[科技路线计价](../../leaderboard/README.zh-CN.md#重置榜的科技路线计价)。

`command_seconds` 由外部性能采样记录。多seed报告顶层的 `wall_seconds` 表示整批实际耗时，子报告表示各轮耗时。并行时各轮耗时可以重叠。例如20游戏秒、1.391单轮秒、1.706命令秒，表示约1.706秒现实时间算完20秒游戏过程，按命令计约11.7倍游戏速度。

- `finished`：脚本正常结束。`goal_reached` 另行判断库存/科技目标。
- `game_time_limit`、`wall_time_limit`、`api_call_limit`、`node_limit`：预算耗尽，不能标作完整任务成功。
- `error`、`hard_timeout`、`worker_error`：失败。没有完整快照时 `state_complete=false`，不能当效率证据。
- 最多保存10000条脚本输出，超出数量写入 `output_dropped`；不把截断输出称为完整输出。
- `--trace` 输出JSONL，记录内置调用的参数、应用时间和结果；`wait_for` 在子机完成时记录实际返回值。轨迹增加本地开销，不增加游戏tick。多seed自动生成带seed后缀的文件。
- `achievement_verification=not_recorded`：资源或脚本条件不等于Steam已解锁。

## 源码费用报告

添加`--hot-spots costs.json`，按模块路径、源码行、调用路径和无人机机位ID输出实际费用：

```bash
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll leaderboard/scripts/lb_cactus_single.py --leaderboard cactus_single --seed 1 --seconds 60 --wall-seconds 10 --hot-spots costs.json --json report.json
```

默认不采集。多seed会生成`costs.seed-<seed>.json`，与主报告中的seed及`hot_spots`路径对应；主报告保存场景、程序集和资源依据，费用文件保存依赖源码哈希，两者一起保留。输出不能覆盖脚本、场景、报告或轨迹，不与`--syntax-only`合用。采集会增加墙钟开销，不额外收游戏tick。

| 费用字段 | 口径 |
| --- | --- |
| `hot_spots[].interpreter_nodes` | 原版AST执行观察次数，不等于收费tick |
| `hot_spots[].interpreter_ticks` | 该行实际调用解释器扣费方法的独占费用，不重复累加到调用者 |
| `hot_spots[].api_calls`、`completed_api_calls` | 内置函数发起／完成次数；包含`range`、`get_time`等，不只包括游戏动作 |
| `hot_spots[].api_ticks` | 内置函数实际完成费用，与解释器费用分开；与主报告API账单对照 |
| `hot_spots[].call_path` | 模块名及函数名组成的调用路径；`<module>`表示模块初始化 |
| `drones[].wait_for_latency_game_seconds` | 该机位从发起`wait_for`到取得返回值的世界时延，含调度等待 |

`hot_spots`默认按解释器实际费用降序排列。同一源码行在不同机位或调用路径下分列；机位ID复用时合并累计。`pending_api_calls`、`state_complete`和`execution_finished`标明观测边界，窗口停止不等于完整任务账单。

总耗时始终取原版调度器推进的`game_seconds`／`nanoseconds`；机位费用与等待可能重叠，不求和推算世界时间。当前报告没有完整的Idle归因或关键路径图。2026-11-13单机仙人掌三seed的统计关闭／开启及修改前后时间、库存、状态和输出完全一致，8组既有实机归档重放通过；多机仙人掌seed1两次均34.75345086秒、覆盖32机位，API和节点计数对账一致，`wait_for`累计43.39909728秒。以上是定向本地证据，不代表新实机验收。转换流程与边界见[计费及代码生成](../../leaderboard/interpreter_cost_notes.md#母版与固定代码生成)。

## 结构与来源

| 文件 | 职责 |
| --- | --- |
| `Native/*.cs` | 自动提取的原版机制、解释器与调度源码 |
| `UnityValues.cs`、`HeadlessHost.cs`、`HostUtilities.cs` | 无界面值类型、资源/日志/脚本宿主，隔离显示依赖 |
| `AssetLoader.cs`、`data/assets.json` | 202个原版资源，恢复对象引用、字段及OnEnable/Start生命周期 |
| `SimulationScenario.cs` | 科技、库存和原版排行榜场景 |
| `SimulationWorker.cs`、`SimulationMonitor.cs`、`ExecutionProfile.cs` | 执行、预算、进度、轨迹与可选源码实际费用 |
| `SimulationOptions.cs`、`SimulationSupervisor.cs`、`SimulatorCli.cs` | CLI、独立进程并行、硬超时及JSON报告 |
| `import_native.py`、`export_assets.py` | 开发时生成源码和资源，模拟运行时不调用 |
| `fixtures/`、`verify.py` | 归档实机脚本与观测重放，不启动真实游戏 |

源码来自本机原版Core.dll与Utils.dll的早期导入；2026-11-18按构建26732695重新核对并移植了会改变计费的差异（挖矿速度按实际50%重置为1.5^max(N-1,0)并统一除以初始1.5、列表解构计1 tick、别名导入按非静态每次扣费、免费调试函数非静态调用至少1 tick、set_world_size不缩到2格以下、排行榜脚本节点超10万即报错并取消该场），其余改动属界面与错误处理，不影响时间。原作者代码保持其原有归属，生成文件不是重新编写的独立算法。二进制SHA256保存在资源快照的 `source_assemblies`，反编译文本SHA256在 `Native/source.json`。导入器和导出器锁定该版本；游戏更新时必须重新审查适配与重放结果，不能只换资源。

生成源码的步骤是用ILSpy反编译上述两个程序集为 `Core.cs`、`Utils.cs`，然后运行：

```bash
python local_simulator/headless/import_native.py <反编译文本目录>
uv run --with UnityPy --with TypeTreeGeneratorAPI python local_simulator/headless/export_assets.py local_simulator/headless/data/assets.json
```

游戏路径统一由 `game_mcp` 的配置模块解析。生成步骤只读游戏安装文件，不读取或写入Save0。`Native/` 的修改必须通过导入器完成。适配点包括移除Unity帧等待、CLI的可重复seed模式、解释器观察钩子、资源生命周期和无界面诊断；机制算法不另写一套近似模型。

重新构建后可重放8组归档实机证据：

```bash
python local_simulator/headless/verify.py --output replay.json
```

WSL 另加 `--dotnet '/mnt/c/Program Files/dotnet/dotnet.exe'`。每例最多8墙钟秒，两个进程并行。当前构建的4组要求时间精确到纳秒且输出逐字相等；4组旧版机制归档要求输出逐字相等，单列版本，不能当作新版全覆盖。验证脚本只是开发工具，日常模拟直接运行C#程序集。
