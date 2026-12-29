# TFWR 推榜工作流与项目边界

目标是在用户给定时间内，依据游戏机制找到最快的合法算法，给出脚本有望兑现的用时估计，并跑出可复现的领先成绩。只用预期机制，禁止利用漏洞，包括在结算窗口重复收取同一迷宫宝藏。

## 单榜工作流

从[研发驾驶舱](leaderboard/research_dashboard.md)和[极限档案](leaderboard/bounds_spec.json)进入单榜。以 `leaderboard/research/<lb_xxx>/README.zh-CN.md` 首节为准，同步英文版。按[逐层证明与放行](leaderboard/research/README.zh-CN.md#逐层证明与放行)记录版本、依赖、推导、反例、原始证据与裁决。

### 先分型再动手（以 `0-VM` 对照合法 `#1` 划线，一切以真模拟器实跑为准）

进入单榜先核实 `Native/*.cs`、`assets.json`、`Execution.cs:623–679`、`Helper.cs:99–120`、`Farm.cs:1644–1653` 的计分与可行域，用 5 分钟极简粗物理底剪掉明显不可能的尺寸/局数并验真公开 `#1`（**严禁把求紧致全局下界当开工卡口**）。随后用现版跑 Rust `--vm-scale 0.05` / `--act-cost` / `--poll-ripe` 与 C# `--hot-spots` / `--barrier-trace` 查账，按 `0-VM` 与合法 `#1` 的关系分两类打：

- **A 类（先收割执行层，再挑战大方向：`0-VM` 已明显快于合法 `#1`，或 `现版 − 0-VM` 足够打穿 `#1` / 大幅领先现版）**：这**只说明短期压 VM 就能快速出成绩，绝不代表当前算法大方向已最优**。先用 L2 短周期（10–15 分钟/轮）收割高性价比的 VM、`0t` 技巧与局部调度红利并快速入库；收完低垂执行层红利后，只要 `--act-cost` / `--poll-ripe` 显示 `0-VM` 里非产出动作（移动、空等、覆土、重开、撞车等）仍是主要大头，**同样切回 L0 用 `--vm-scale 0.05` 脏脚本赛马主动挑战大方向**，绝不以“打穿现行 `#1`”当算法封顶。
- **B 类（范式重设计榜：连 `0-VM` 都追不上合法 `#1`）**：当前路线族已触顶，**严禁在现版上做局部微调，也严禁套用 10–15 分钟短跑交差**。退回 L0 专攻单榜，不强求短时间内出正式脚本，先找出真能打穿 `#1` 的新范式再进 L2：
  1. **严禁手写离线近似模型代替游戏，一律写极简脏脚本直接进 `tfwr-sim.exe --vm-scale 0.05` 实跑**：哪怕要比较几十种解锁顺序、地图尺寸、分局或调度，也由程序批量生成极简脏脚本（不抠 0-tick、不管 AST、不写复杂工程）直接丢进 `tfwr-sim.exe --vm-scale 0.05`（2–4 种子）拿真引擎动作工期；再加上同类榜单实测 VM 占比（常规 3%–8%，重推理单机 8%–12%）即得误差可控（≤ 5%）的可实现粗估，彻底杜绝“公式拍脑袋漏机制、实跑反慢几十秒”。
  2. **赛马记录与放行门槛**：绕开旧脚本，同场实跑 3–5 条截然不同的新范式脏脚本，单榜首节用一张表记录同口径结果（策略组合、搜索范围、`--vm-scale 0.05` 实跑工期、粗估可实现用时、证据与裁决），当场淘汰慢路线。已明显快于 `#1` 时不再以 `#1` 为参照，按机制本身继续探索更优范式；只有某路线在 `--vm-scale 0.05` 实跑加合理 VM 预算后**显著打穿合法 `#1`（或大幅领先现版）**，才放行进 L2 写正式工程脚本。

### L2 快筛与 L3 验收

1. **节奏与 token 利用率。** 目标是在最短时间内连续交付实质大突破，严禁把预算耗在单次优化的重复复测上。A 类执行层优化每轮墙钟 10–15 分钟（4 分钟内有诊断或代码，8 分钟内有首批配对，无大收益即止损换榜）；B 类范式重设计以“脏脚本在 `tfwr-sim.exe --vm-scale 0.05` 实跑打穿 `#1`”为里程碑，不按 15 分钟硬催写正式代码。
2. **执行。** 重负载统一经 `heavy-queue.py` 排队，每次留存墙钟。探针放 `.codex/tests/<主题>/`，超过 60 秒须有进度，连续 30 秒无有效输出就停止并缩小规模。
3. **快筛。** 胜出原型先在隔离目录试跑：过 C# `--syntax-only` 和 AST 限制，再用 Rust 2 种子（墙钟 30 秒、单轮上限基线 1.35 倍）快筛；未显著提速、失败或掉产立即终止，不扩样。
4. **按收益精简验收（严禁叠跑重复批次）。** 复核代码差异和原始回执，禁止跨后端配对（[双模拟器](local_simulator/README.zh-CN.md)种子派生不同）。
   - **大幅清晰提速（Rust 单批 `6–10` 固定种子配对近全胜、零失败）**：只需该批配对 + C# `--syntax-only` + 1 轮 C# 跑通确认零报错即准入库，**严禁再叠跑 dev20 + holdout20 + rand20 等多组同类复测**，立刻入库推进下一项优化。
   - 仅当收益接近噪声、方差大或删除安全检查存在稳定性风险时，才补独立留出组或 6–12 轮随机抽样/压测。须零失败、零丢产、无非预期异常警告。
5. **入库。** 独立榜逐榜推进。`micro_audit.py` 仅在明确压 VM 时按需运行。归档旧版至 `history/`，更新单榜双语日志、`leaderboard_progress.json` 和 `bounds_spec.json`，运行 `python game_mcp/tools/build_research_dashboard.py --build --verify-internal` 并离线重建进度总表和 `lb_start.py`。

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
