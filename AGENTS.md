# TFWR Oracle Workflow 代理约束

本文件仅保存本项目必须遵守的硬边界、核心工作流与权威文档索引；参数明细与模块细则留在对应子文档。凡涉及本项目长期约定变动，按全局置顶铁律先直接更新本文件并顺手清理冗余/冲突，再回复改动行号。

## 核心目标、事实源与盲测隔离

1. **独立研发目标**：唯一目标是**合法机制下的极限最短用时**，决策完全独立于外部公开成绩与排名。严格区分**全局可证下界**、**策略族下界**、**神谕参考**与**合法实测均值**，禁将未证明启发式或神谕成绩充当全局硬底；只按预期机制优化，不利用漏洞（含结算窗口重复收取同一迷宫宝藏）。
2. **事实优先级**：真实游戏结果 > `output.txt` / BepInEx `LogOutput.log` / 真实 `Save0/__builtins__.py` > 仓库推断；Unity `Player.log` 核对引擎错误。冲突时修认知或工具，模型、估算与 ETA 不作实测。
3. **盲测隔离与目录分工**：
   - `leaderboard/research_dashboard.md` + `leaderboard/bounds_spec.json`（由 `game_mcp/tools/build_research_dashboard.py` 生成，零 `#1`/外部成绩）是 **AI 研发唯一准入面板**。所有推榜规划、L0–L3 研究、子代理/Pi 会话只读此驾驶舱与单榜研究文档，**严禁读取 `leaderboard_progress.md`、`leaderboard_cache.json`、`status_snapshot.md` 或联网查榜**。
   - `leaderboard_progress.md` / `leaderboard_cache.json` / `status_snapshot.md` / `lb_start.py` 仅作人类查看发榜状态与 L4 完赛汇总，外部成绩不回流至 AI 排期。
   - `leaderboard/scripts/lb_*.py` 为各榜唯一最快实现（禁在注释写 `#1`/排名）；`leaderboard/research/<lb_xxx>/` 放研究文档、生成器/配方与 `history/`；`resource_farming/` 放全科技单文件资源脚本；`achievement/` 放专用成就脚本（循环导入成就允许多文件）；`gamesave/` 指向本机 `Save0`。
4. **双模拟器分工与禁混比**：
   - **Rust（`local_simulator/tfwr-sim`）**：用于 L1 反事实（`--act-cost`/`--poll-ripe`）、L2 快筛、固定配对、大样本压测与 L3 稳定均值抽样；`session.py`/`fast_screen.py` 默认 `--backend auto` 自动路由 Rust。二进制已移除 `--max-simulated-ns` 并硬编码单轮 `5s` / 整进程 `15s` 墙钟上限。
   - **C#（`local_simulator/headless`）**：用于 `--hot-spots`/`--barrier-trace` 诊断、原版静态语法门禁 `--syntax-only`（含未执行分支导入）、自定义参数（`--preset`/`--save`/`--item`/`--unlock`/`--size`）及游戏刚更新或行为分歧时的兜底（`--backend csharp`）。
   - 两边固定 seed 派生不同，同组配对（`fast_screen.py`/`pair_report.py`）基线与候选**严禁跨后端混比**。

## 五层验证工作流（能算死绝不写脚本）

1. **L0 源码公理与大方向定案**：从 `Native/*.cs`、`assets.json` 与三大硬约束（多机无共享内存、100k AST 上限、真实随机与尾延迟）出发，不看旧脚本直接从零反推唯一最优战略范式；区分静态地形、动作顺序随机流与状态依赖随机。**严禁拿现脚本局部补丁冒充 L0 大方向定案**；`locked_paradigm` 若仅源于旧框架失败经验而非源码公理证明，须标明“仅现框架经验，可推翻重算”。引入外部源码须先写分析报告再适配，无明确开源许可严禁对外 `push` 或发布。
2. **L1 现脚本判别与三套账**：大方向偏离则直接推翻换范式；已对齐再查**实际费用账**（`--hot-spots`）、**关键路径账**（`--barrier-trace`）与**反事实敏感性账**（`--vm-scale`/`--act-cost`/`--poll-ripe` 单项及成对交互 $I_{A,B}$，禁强行线性相加）。数学松弛或联合反事实净空间不足直接 NO-GO；合法脚本击穿已记下界立即标 `invalidated` 并排查模型。
3. **L2 最小原型硬门禁**：先过原版 `--syntax-only`（禁三元、推导式、lambda 等 CPython 专属写法）；必走 `fast_screen.py`（或 `session.py` 墙钟/早停参数）两阶段门禁——Stage 1 仅跑 2 种子（默认 30s 硬上限、1.35× 封顶单轮游戏秒），慢或失败立停杀进程，**严禁对 Stage 1 未提速原型扩跑 8/20 种子或全量逐事件轨迹**。探针放 `.codex/tests/<主题>/`，超 60s 须有进度、连续 30s 无有效输出即停并缩规模。
4. **L3 正式本地验收与入库**：
   - 主判据为同后端固定配对 `pair_report.py` 严格提速（高方差榜加独立留出 seed 块），辅以随机抽样 `session.py`（满 6 轮起评、95% CI 收敛即停、最多 30 轮，不硬凑 7200s；C# 仅 1–4 种子核一致）。不设“0 警告”硬门禁，须 0 失败、0 丢产、无非预期异常警告；去掉安全检查须追加大样本逐轮压测确认零掉产。
   - 准备最终入库前跑 `python local_simulator/headless/micro_audit.py <script>` 并核对 1-seed `--hot-spots` 纯解释器 Top-15（单行 `≥0.1%` 须清账）；随后归档旧版至 `history/`，更新单榜研究文档、`leaderboard_progress.json`（禁写 `#1`/排名）与 `bounds_spec.json`，执行 `python game_mcp/tools/build_research_dashboard.py --build --verify-internal` 重建驾驶舱并做内部证伪校验，再离线重建人类总表与 `lb_start.py`。
   - 禁止笼统宣称“已封箱”，停机状态须归类为三态之一：**已证近全局极限**（`near_global_limit`）/ **当前策略族近极限**（`near_family_limit`）/ **暂无有效方向**（`paused_no_lead`），并保留未决问题与重启条件。**严禁把“旧框架内局部微调 NO-GO”错标为 `paused_near_limit`（近限·暂缓）或降 `P4`**：`near_family_limit` 代表停旧框架微调、转 L0 换范式探索，在 `bounds_spec.json` 中保持 `paradigm_stage="unsettled"`（或 `"misaligned"`）与 `P2/P3`；仅当存在**紧致已证 `global_lower_bound` 贴近实测**，或**多范式探索已穷尽且反事实动作空间极窄**时，才允许标 `paused_near_limit` / `P4`。
5. **L4 自动实机验证**：本地模拟相对账号当前实机纪录取得明显突破（通过 L3）即自动发起实机打榜并提交完整统计，无需再问（小幅微调暂不实机）；完赛后刷新该榜公开缓存、重建进度表与 `lb_start.py`，并在游戏 `idle` 时执行 `python game_mcp/tools/sync_leaderboard_scripts.py push-start` 同步面板到存档。

## 主控路由与 Pi GPT 分工

1. **Astra 出方向 → 主控子代理攻关 → NO-GO 回流 Astra 复审（三段闭环）**：
   - **Pi 默认 GPT（Astra，单主会话，不考虑 DeepSeek）**：专职负责 L0 源码大方向定案、L1 新工具三套账（C# `--hot-spots`/`--barrier-trace` + 分阶段拆账 + 反事实矩阵）诊断出可执行蓝图，以及对子代理 `NO-GO` 榜单的二次复审；不把 GPT 额度耗在单榜漫长编码与文档收口上。
   - **主控范式门禁与子代理攻关**：Astra 落盘方向后，主控先核查范式门禁——**对已多轮微调且反事实动作/等待剩肉仍大的榜单，若路线只是同框架局部补丁/调参、未触动核心拓扑或关键等待瓶颈，直接退回 Astra 重做从零换范式 L0，严禁盲目派子代理空耗在旧壳子微调上**；确认触及真实大杠杆（或本身即新范式蓝图）后，主控立即派子代理（短脚本 <150 行可主控直接改）写代码、跑 `fast_screen.py` 与 L3 验收落地，绝不等全榜诊完才动手。
   - **NO-GO 回流复审**：凡攻关子代理判定 `NO-GO` 的榜单，主控必须汇总定量配对数据、证伪机理与实验目录回传 Astra 复审，**首问必须核查“现行 `locked_paradigm` 是否本身落后、需推翻旧架构从零换范式”**，再查实现漏招与正交路径，严禁把复审框定成只审微调实验回执；若 Astra 确认确为真 `NO-GO` 按 L3 规则准确归类，若给出新可执行路线则主控立即二次派子代理攻关。
2. **串行模拟与硬预算**：**不同榜单的本地模拟必须串行**（所有重负载统一走 `heavy-queue.py` 排队，同榜批次可用满逻辑线程）。单榜攻关硬预算：最多 **3 轮** L2 探索、单榜墙钟上限 **15 分钟**（重置长榜 20 分钟），不为 `<0.5%` 死磕；看到连续浅改 `NO-GO` 或偏离瓶颈中段立刻 `steer`。
3. **纠偏巡检与双时钟 SLA**：高跑偏风险实验按需巡检（间隔 `≤600s`），紧盯落盘产出、方向与实测数值——**T+4 分钟**须已有实质诊断/代码落盘（否则 `steer`）；**T+8 分钟**须产出首批配对实测（否则接管或止损）。

## 存档、代码与目录边界

1. **存档冻结与门禁**：`Save0`/`gamesave` 文件数冻结（授权首次建 `test.py` 或恢复误删原件除外），禁编译缓存，保留 `simulate.py` 与 `__builtins__.py`，外部脚本不直拷成新依赖。覆盖前须通过本地语法、正确性与严格提速门禁（见 [script-validation.md](docs/script-validation.md)），先确认 `idle` 并备份（复制不授权启动游戏）。实机请求投递至终态并回到 `idle` 期间冻结存档内全部 `.py`，临时验证结束恢复备份。
2. **控制面与脚本格式**：路径、环境变量与 WSL 转换收口在 `game_mcp/src/tfwr_orchestrator/config.py`；`state.json` 读写须经协调器持 `.lock` 并核对 `request_id`，不按锁龄抢锁。`lb_xxx.py` 首行 `from __builtins__ import *` → 完整轮时间注释 → 同名首函数 → 末尾 `if __name__ == "__main__":` 调用同名入口；代码生成榜只改研究目录母版/生成器/配方，入库前必须通过 `generate.py --check`。
3. **计时、查榜与目录整洁**：每次模拟/打榜留存现实耗时。引用公开成绩前刷新缓存（全榜刷 30 榜），查榜回复与进度总表固定七列按 `P1→P4` 排序（见 [leaderboard/README.md](leaderboard/README.md#排行榜状态汇报)）。正式目录不加过程 MD/JSON；单榜文档固定“当前策略与成绩 / 淘汰与未采用方案 / 历史正式版本演进 / 下一步优化方向”四节。对外核心文档（各 README、`docs/tfwr-techniques`/`architecture`/`block-mining`、`interpreter_cost_notes`、模组 `CHANGELOG`）维护英文 `.md` + 中文 `.zh-CN.md` 顶部互链；`AGENTS.md`、`strategy_review.md` 与 30 份研究日志保持中文。`.codex/` 限既定七目录（`drafts/ tests/ tmp/ trash/ deployments/ thunderstore/ sources/`），来源超 250 MiB 或总量超 512 MiB 先整理。

## 实机执行与 Git（含自动推送特例）

1. **启动、退出与命令边界**（子命令参数明细见 [game_mcp/README.md](game_mcp/README.md)）：
   - R2 启动先核 INI `target_assembly` 指向所选 profile `BepInEx/core/BepInEx.Preloader.dll`，经 Steam 启动不裸启 EXE；结束用模组 `quit`，异常停请求诊断、不自动强杀、不代选云存档冲突；准备用 `run_real_game_script.py prepare`，不用截图或坐标点击。
   - 优先声明式队列 `python game_mcp/tools/run_real_game_queue.py`（`add`/`add-improved`/`list`/`start`/`drain`/`stop`/`add-quit`/`cancel-quit`，按最快实机优先串行执行，自动启动游戏时自动队尾登记 `quit`；一次性无队列批跑用 `run_leaderboard_batch.py`）。
   - 单步控制用 `python game_mcp/tools/run_real_game_script.py`：`submit`/`replace`、`wait`（只读等待，超时/告警/中断**绝不发 `stop_requested`**）、`status`/`result`、`cancel`（唯一取消指令）、`run-short`（硬禁榜单脚本）、常规控制遇忙拒打断（强制版 `force-prepare`/`force-quit`）、`arrange` 仅作用于 `--scripts`。
   - **仅完整统计（~7200 游戏秒且末轮成功 `full_statistics=true`）才提交成绩**，任一失败轮整场作废；运行中不高频读 `output.txt`，结束后核 `LogOutput.log`/`Player.log` 与无残留高 CPU。Windows/WSL 构建 C# 用 Windows `dotnet.exe`。
2. **Git 与本仓自动推送**：每个逻辑单元一个中文原子提交，Git 写操作串行。**本仓特例覆盖全局不推规则：`TFWR_Simulator` 主仓库提交后自动 `git push`**（禁 `--force`；无许可外部源码禁推；更新子模块指针前先确认子模块已推送）。发布 Thunderstore/R2 仍须单独明确批准。

## 权威子文档索引

| 主题 | 文档 |
| --- | --- |
| 使用说明与五层优化流程 | [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md) |
| 游戏机制与优化技巧手册 | [docs/tfwr-techniques.md](docs/tfwr-techniques.md) · [docs/tfwr-techniques.zh-CN.md](docs/tfwr-techniques.zh-CN.md) |
| 模块分工与数据流 | [docs/architecture.md](docs/architecture.md) · [docs/architecture.zh-CN.md](docs/architecture.zh-CN.md) |
| 语法、正确性与效率验收口径 | [docs/script-validation.md](docs/script-validation.md) |
| AI 盲测研发驾驶舱与极限档案 | [leaderboard/research_dashboard.md](leaderboard/research_dashboard.md) · [leaderboard/bounds_spec.json](leaderboard/bounds_spec.json) |
| 共用打榜方法、状态汇报与重置计价 | [leaderboard/README.md](leaderboard/README.md) · [leaderboard/README.zh-CN.md](leaderboard/README.zh-CN.md) |
| 全 30 榜极限状态、双通道假设与排期 | [leaderboard/strategy_review.md](leaderboard/strategy_review.md) |
| 解释器费用与代码生成规范 | [leaderboard/interpreter_cost_notes.md](leaderboard/interpreter_cost_notes.md) · [leaderboard/interpreter_cost_notes.zh-CN.md](leaderboard/interpreter_cost_notes.zh-CN.md) |
| 双本地模拟器（Rust `tfwr-sim` / C# `headless`）与动作模型 | [local_simulator/README.md](local_simulator/README.md) · [local_simulator/README.zh-CN.md](local_simulator/README.zh-CN.md) |
| C# 无界面模拟器、抽样、热点与反事实 | [local_simulator/headless/README.md](local_simulator/headless/README.md) |
| 游戏控制协议、模组、日志与缓存工具 | [game_mcp/README.md](game_mcp/README.md) |
| `.codex` 目录与清理规则 | [.codex/README.md](.codex/README.md) |
