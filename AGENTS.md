# TFWR 推榜工作流与项目边界

目标是在用户给定时间内，依据游戏机制找到最快的合法算法，给出脚本有望兑现的用时估计，并跑出可复现的领先成绩。只用预期机制，禁止利用漏洞，包括在结算窗口重复收取同一迷宫宝藏。

## 单榜工作流

从[研发驾驶舱](leaderboard/research_dashboard.md)和[极限档案](leaderboard/bounds_spec.json)进入单榜。以 `leaderboard/research/<lb_xxx>/README.zh-CN.md` 首节为准，同步英文版。按[逐层证明与放行](leaderboard/research/README.zh-CN.md#逐层证明与放行)记录版本、依赖、推导、反例、原始证据与裁决。

### L0 粗物理底与多范式离线赛马

1. **核实计分与可行域。** 从 `Native/*.cs`、`assets.json` 的 `LeaderboardSO` 追到净产出、隐式回调、终止、失败和整场计分。按 `Execution.cs:623–679`、`Helper.cs:99–120`、`Farm.cs:1644–1653` 核对榜键、目标、库存、科技、地图与机数上限及禁用动作，淘汰越界构造。
2. **五分钟粗物理底（不卡开发）。** 只用极简必要运动或容量底做两件事：① 快速剪掉明显不可能的地图尺寸和局数；② 对公开 `#1` 做物理验真，识别旧版遗留或异常成绩。**严禁把求紧致全局下界设为写代码或试跑的前置卡口。**
3. **N 维离线粗原型赛马。** 绕开旧脚本，把地图、分局、拓扑、调度等作为联合变量（单改 A 慢、单改 B 慢不能排除 AB 同改），写出 3–5 条截然不同的极简独立离线程序（Python/Rust，不抠 0-tick、不写复杂工程）同场实跑。单榜首节用一张表记录赛马结果：每行列完整策略组合、搜索范围、零思考动作工期、粗估可实现用时、同口径差值、证据与裁决，当场淘汰慢路线。
4. **先定算法与目标 `T`，再进工程。** 对胜出路线核算动作、解释器、等待、通信、资源峰值与尾部风险，给出工程预测目标 `T`、区间与否决条件。松弛底、离线最优值、模拟均值和实机成绩分别标明口径，严禁混用。

### L1 反事实探底与开工放行

- **三套账与现版校准。** 拿现版脚本跑 Rust `--vm-scale 0.05` / `--act-cost` / `--poll-ripe` 反事实和 C# `--hot-spots` / `--barrier-trace` 查真实瓶颈，并用现版轨迹校准离线模型（解释不了现版先修模型）。
- **以“能否打穿 `#1`”定开工门槛。** 核对最新合法公开 `#1`（经粗物理底验真）：
  - 若现有路线连 0-VM（或离线 0 思考）都追不上合法 `#1`，**严禁做局部微调**，必须退回 L0 继续用新范式原型赛马，直到找出离线/0-VM 能明显打穿 `#1` 的算法；
  - 若已明显快于 `#1`，`#1` 失去参照意义，继续按机制本身与离线赛马探索更优范式；
  - 只有某条路线在离线/0-VM 下**显著领先合法 `#1`（或大幅领先现版）**且预算可兑现，才放行进入 L2 编写正式 TFWR 脚本。
- **隔离试跑与正式入库。** 胜出原型可直接按 L2 门禁在隔离目录试跑验证；正式入库须补齐双语单榜日志、通过 L3 全套验收与 `python game_mcp/tools/build_research_dashboard.py --verify-internal`。独立榜逐榜推进，不等整批完成。

### L2 快筛与 L3 验收

1. **预算。** 每榜最多 3 轮 L2，墙钟 15 分钟，重置榜 20 分钟。从获准实施起计，4 分钟内应有诊断或代码，8 分钟内应有首批配对，否则纠偏或止损。高风险实验巡检间隔不超过 600 秒。预算耗尽回到最早未证环节。
2. **执行。** 重负载统一经 `heavy-queue.py` 排队，不同榜模拟串行，同榜可并行。每次留存墙钟。探针放 `.codex/tests/<主题>/`，超过 60 秒须有进度，连续 30 秒无有效输出就停止并缩小规模。
3. **快筛。** 先过 C# `--syntax-only` 和 AST 限制，再用 `fast_screen.py` 或等效 `session.py` 两阶段筛选。第一阶段仅 2 种子，默认墙钟 30 秒、单轮游戏时间上限为基线的 1.35 倍。未严格提速、失败或掉产立即终止，不扩样、不跑全量轨迹。第二阶段也须净提速。
4. **验收。** 复核实际代码差异和原始回执。[双模拟器](local_simulator/README.zh-CN.md)的种子派生不同，禁止跨后端配对。Rust 用于快筛、反事实、配对、随机抽样和压测，C# 用于原版诊断、自定义条件、更新或分歧核对。用 `pair_report.py` 分别核对固定组与独立留出组，报告均差、胜数和 95% 置信区间。参与调参或诊断的种子不再算独立留出。
5. **兑现目标。** `session.py` 默认随机抽样满 6 轮起评，95% 区间收敛即停，最多 30 轮。C# 用 1–4 个种子核一致性。须零失败、零丢产、无非预期异常警告。删除安全检查后追加大样本逐轮压测。按[验收口径](docs/script-validation.md)核对严格提速和目标偏差，未兑现不得判完工。
6. **入库。** 跑 `micro_audit.py`，核对单种子纯解释器热点前 15 行，单行占比 ≥0.1% 须解释。归档旧版至 `history/`，更新单榜双语日志、`leaderboard_progress.json` 和 `bounds_spec.json`。运行 `python game_mcp/tools/build_research_dashboard.py --build --verify-internal`，再离线重建进度总表和 `lb_start.py`。

### 判停与交付

每榜交付应能并排看出必要成本、竞争路线及各自用时、最快可行算法与预测区间、实测结果和未解释空间。公开对照单列。没有可信估计时标明未知和阻碍，不能以松弛界填空。

判停前依次核实大前提、此前提下的算法方向、执行层优化。单榜日志保留所有试过的较差方案、同条件差值和失败原因，区分未试、实测落败与已证排除。按[解释器费用表](leaderboard/interpreter_cost_notes.zh-CN.md)落实所有合法且有净收益的零 tick 技巧，说明不适用项。执行优化不能证明规划正确或全局最优。

| 裁决 | 必要证据与后续动作 |
| --- | --- |
| `near_global_limit` | 全局 `U−L` 满足预先登记的精度，合法实现兑现目标，才可标 `paused_near_limit` / `P4` |
| `near_family_limit` | 有族内上下界，回到 L0 比较其他范式 |
| `paused_no_lead` | 暂无有效方向，记录剩余缺口与具体重启条件 |

后两类保留 `unsettled` 或 `misaligned`。领先幅度、守榜时长、连续失败、反事实收益小或预算耗尽均不能证明近限。

## L4 实机、存档与查榜

- 真实游戏结果优先，其次查 `output.txt`、BepInEx `LogOutput.log` 和真实 `Save0/__builtins__.py`。引擎错误查 `Player.log`。冲突时修正模型或工具。Windows/WSL 构建 C# 用 Windows `dotnet.exe`。
- 在实机授权范围内，通过 L3 且明显优于账号实机纪录时自动打榜，小幅微调暂缓。按[游戏控制协议](game_mcp/README.zh-CN.md)优先使用声明式队列。R2 启动前核对 INI 指向所选 profile 的预加载器，经 Steam 启动，用模组 `quit` 退出。用 `prepare` 准备，不靠截图点击。异常时停止投递并诊断，不强杀、不代选云存档冲突。
- `gamesave` 指向 `Save0`。冻结文件数，授权首次建 `test.py` 或恢复误删原件除外。禁编译缓存和新增脚本依赖，保留 `simulate.py`、`__builtins__.py`。覆盖前须通过本地门禁，确认 `idle` 并备份。复制不授权启动游戏。请求投递至终态并回到 `idle` 期间冻结全部存档 `.py`，临时验证后恢复备份。
- 路径、环境变量和 WSL 转换集中在 `game_mcp/src/tfwr_orchestrator/config.py`。协调器持 `.lock` 并核对 `request_id` 后才能读写 `state.json`，不按锁龄抢锁。`wait` 只读，超时不取消，只有 `cancel` 可取消。常规控制不打断忙碌任务，`run-short` 禁跑榜单，`arrange` 仅处理 `--scripts`。
- 只提交约 7200 游戏秒、末轮成功且 `full_statistics=true` 的完整统计，任一失败轮整场作废。运行中不高频读取 `output.txt`，结束核日志和残留负载。完赛刷新该榜、重建总表和面板，`idle` 时用 `sync_leaderboard_scripts.py push-start` 同步。
- 引用公开成绩或汇报进度前刷新相应榜，全榜查齐 30 榜，失败注明缓存时效。按[七列格式](leaderboard/README.zh-CN.md#排行榜状态汇报)和 P1→P4 展示。模拟领先标待实机，账号名次只认公开实机记录。

## 文件与发布

- `leaderboard/scripts/lb_*.py` 只留各榜最快版。首行 `from __builtins__ import *`，随后是完整轮时间注释、同名首函数和 `__main__` 同名调用。注释和 `leaderboard_progress.json` 禁写排名。生成榜只改[研究目录的母版、生成器或配方](leaderboard/research/codegen.md)，入库前须通过 `generate.py --check`。
- 单榜日志固定四节，依次为当前策略与成绩、淘汰与未采用方案、历史正式版本演进、下一步优化方向。正式目录不加过程 MD/JSON。各 README、`docs/tfwr-techniques`、`architecture`、`block-mining`、`interpreter_cost_notes` 和模组 `CHANGELOG` 保持英中双语顶部互链。`AGENTS.md`、`strategy_review.md` 保持中文。
- `resource_farming/` 放全科技单文件资源脚本，`achievement/` 放专用成就脚本，循环导入成就可用多文件。[`.codex/`](.codex/README.md) 仅留 `drafts/ tests/ tmp/ trash/ deployments/ thunderstore/ sources/`，来源超过 250 MiB 或总量超过 512 MiB 先整理。
- 每个逻辑单元一个中文原子提交，Git 写操作串行。除用户另有指示，主仓提交后自动 `git push`，禁强推。引入外部源码先写分析再适配，无明确开源许可禁对外推送或发布。更新子模块指针前确认已推送。Thunderstore/R2 发布须单独批准。
