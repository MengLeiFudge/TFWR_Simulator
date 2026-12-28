# TFWR Oracle Workflow 代理约束

本文件仅保存本项目必须遵守的硬边界、核心工作流与权威文档索引；参数明细与模块细则留在对应子文档。凡涉及本项目长期约定变动，按全局置顶铁律先直接更新本文件并顺手清理冗余/冲突，再回复改动行号。

## 核心目标、事实源与盲测隔离

1. **独立研发目标**：目标是**在用户给定时间内逐榜跑出超越领先水平的合法成绩**。只依据游戏机制独立选路，先冻结目标或候选成绩，再由主控刷新公开榜核验竞争力。优先交付可复现的提速和关键证据，流程、证明数量和纸面预算不计作提速。路线缺乏竞争力立即换方向。严格区分**全局可证下界**、**策略族下界**、**神谕参考**与**合法实测均值**，禁将未证明启发式或神谕成绩充当全局硬底；只按预期机制优化，不利用漏洞（含结算窗口重复收取同一迷宫宝藏）。
2. **事实优先级**：真实游戏结果 > `output.txt` / BepInEx `LogOutput.log` / 真实 `Save0/__builtins__.py` > 仓库推断；Unity `Player.log` 核对引擎错误。冲突时修认知或工具，模型、估算与 ETA 不作实测。
3. **盲测隔离与目录分工**：
   - `leaderboard/bounds_spec.json` 与据此生成的 `leaderboard/research_dashboard.md` 是 **AI 研发唯一准入面板**。独立选路、推导与候选开发阶段不查公开榜，不向盲测子代理传递外部成绩。
   - **竞争力核验与进度汇报必须查公开成绩。** 主控通过正式工具刷新后查阅 `leaderboard_progress.md`、`leaderboard_cache.json`、`status_snapshot.md`，分别比较已冻结模拟成绩、自有实机纪录与公开最快成绩。模拟领先须标待实机，刷新失败注明时效。公开差距只检验竞争力，禁止据此倒推目标。`lb_start.py` 用于人工总览。
   - `leaderboard/scripts/lb_*.py` 为各榜唯一最快实现（禁在注释写 `#1`/排名）；`leaderboard/research/<lb_xxx>/` 放研究文档、生成器/配方与 `history/`；`resource_farming/` 放全科技单文件资源脚本；`achievement/` 放专用成就脚本（循环导入成就允许多文件）；`gamesave/` 指向本机 `Save0`。
4. **双模拟器分工与禁混比**：
   - **Rust（`local_simulator/tfwr-sim`）**：用于 L1 反事实（`--act-cost`/`--poll-ripe`）、L2 快筛、固定配对、大样本压测与 L3 稳定均值抽样；`session.py`/`fast_screen.py` 默认 `--backend auto` 自动路由 Rust。二进制已移除 `--max-simulated-ns` 并硬编码单轮 `5s` / 整进程 `15s` 墙钟上限。
   - **C#（`local_simulator/headless`）**：用于 `--hot-spots`/`--barrier-trace` 诊断、原版静态语法门禁 `--syntax-only`（含未执行分支导入）、自定义参数（`--preset`/`--save`/`--item`/`--unlock`/`--size`）及游戏刚更新或行为分歧时的兜底（`--backend csharp`）。
   - 两边固定 seed 派生不同，同组配对（`fast_screen.py`/`pair_report.py`）基线与候选**严禁跨后端混比**。

## 五层验证工作流（能算死绝不写脚本）

**逐榜逐层证明，先记录再放行。** 每榜以 `leaderboard/research/<lb_xxx>/README.zh-CN.md` 首节的推榜进度为准，同步英文版。按[证明与放行规则](leaderboard/research/README.zh-CN.md#逐层证明与放行)写清目标、适用版本、依赖、推导、反例、证据位置和裁决。正式放行与入库前须核对同一路线全部上层已证，并通过 `python game_mcp/tools/build_research_dashboard.py --verify-internal`。重大方向的隔离试跑按下文并行分工执行。缺证、争议、失效或记录不一致只阻断该榜该路线的正式放行，其他独立榜继续推进。遇到缺口须实际尝试补证、收紧界或换构造，记录尝试、结果和剩余障碍。首批完成、证明未闭合或只列出下一步，均不能作为整批停工理由。DeepSeek 仅作线索检索，涉及推榜证明与放行的结论须由 Astra 独立核对原文、推导和反例。历史成绩、优先级和 `locked_paradigm` 均不能代替证明。前提被推翻时撤销依赖它的放行，保留原始记录。

1. **L0 源码公理、成绩夹逼与大方向定案**：从 `Native/*.cs`、`assets.json` 与三大硬约束（多机无共享内存、100k AST 上限、真实随机与尾延迟）出发，不看旧脚本，从零比较竞争范式，证明最优或给出误差有界的可达策略，不能判唯一时保留并列解；区分静态地形、动作顺序随机流与状态依赖随机。**严禁拿现脚本局部补丁冒充 L0 大方向定案**；L0 未证时 `locked_paradigm` 留空。引入外部源码须先写分析报告再适配，无明确开源许可严禁对外 `push` 或发布。
2. **L1 现脚本判别与三套账**：大方向偏离则直接推翻换范式；已对齐再查**实际费用账**（`--hot-spots`）、**关键路径账**（`--barrier-trace`）与**反事实敏感性账**（`--vm-scale`/`--act-cost`/`--poll-ripe` 单项及成对交互 $I_{A,B}$，禁强行线性相加）。反事实只诊断给定执行路径，不裁决其他策略。合法实测击穿适用的逐路径下界时立即标 `invalidated` 并排查模型。
3. **L2 最小原型硬门禁**：先过原版 `--syntax-only`（禁三元、推导式、lambda 等 CPython 专属写法）；必走 `fast_screen.py`（或 `session.py` 墙钟/早停参数）两阶段门禁——Stage 1 仅跑 2 种子（默认 30s 硬上限、1.35× 封顶单轮游戏秒），慢或失败立停杀进程，**严禁对 Stage 1 未提速原型扩跑 8/20 种子或全量逐事件轨迹**。探针放 `.codex/tests/<主题>/`，超 60s 须有进度、连续 30s 无有效输出即停并缩规模。
4. **L3 正式本地验收与入库**：
   - 主判据为同后端固定配对 `pair_report.py` 严格提速（含独立留出 seed 块），核对同一策略的计时上界与实测偏差，未兑现目标不得判完工，辅以随机抽样 `session.py`（满 6 轮起评、95% CI 收敛即停、最多 30 轮，不硬凑 7200s；C# 仅 1–4 种子核一致）。不设“0 警告”硬门禁，须 0 失败、0 丢产、无非预期异常警告；去掉安全检查须追加大样本逐轮压测确认零掉产。
   - 准备最终入库前跑 `python local_simulator/headless/micro_audit.py <script>` 并核对 1-seed `--hot-spots` 纯解释器 Top-15（单行 `≥0.1%` 须清账）；随后归档旧版至 `history/`，更新单榜研究文档、`leaderboard_progress.json`（禁写 `#1`/排名）与 `bounds_spec.json`，执行 `python game_mcp/tools/build_research_dashboard.py --build --verify-internal` 重建驾驶舱并做内部证伪校验，再离线重建人类总表与 `lb_start.py`。
   - **领先后主动反证。** 超过原公开最快成绩或已居首时，公开纪录不再约束剩余空间。立即回到 L0，暂时放下现有脚本，构造能大幅击败自己的不同做法，核算哪些成本对所有合法路线都不可避免。记录最强反例、未排除的路线及仍可能节省的时间，无法量化就写明未知。领先幅度、守榜时长和无人超越都不能作为判停证据。
   - **判停前按顺序自查，前两层是规划，第三层是执行。** 主控在单榜日志现有四节内留存以下内部证据，上层有疑点就回到该层，禁止以下层优化替上层背书。三层通过是必要条件，判停范围仍按下一条裁决。
     1. **规划层一，证明大前提正确。** 脱离旧代码，从目标反推哪些步骤真的必需，尝试删掉、合并、重叠整段流程或换根本做法。记录所选前提的证据、其他大前提、排除理由和量化差距。
     2. **规划层二，证明此前提下的方向正确。** 固定已核实的前提，比较不同算法、布局、调度与关键细节组合，解释为什么选这条路线。保留所有试过的较差方案、同条件差值和失败原因。两层都要区分未试、实测落败与已证排除，差距无法解释时不得定案。
     3. **执行层，落实零 tick 优化。** 对选定路线逐项核对解释器费用表，所有合法、适用且能净省费用的零 tick 技巧必须落实到脚本。以源码位置、微审计、热点及整场复测核验；不适用或抵消收益的须给依据。遗漏任一有效技巧不得判无空间。已经优化不等于已证最少 tick，也不要求先证明全局最少 tick 才能完成执行层自查。
   - **只按证明范围判停。** 仅在全局上下界满足精度、合法实现兑现该目标后，才允许标 `near_global_limit` 和 `paused_near_limit` / `P4`。`near_family_limit` 必须有族内上下界，转 L0 探索其他范式。`paused_no_lead` 表示暂无方向，保留缺口与重启条件。后两者保留 `unsettled` 或 `misaligned`，不降 P4。候选失败、预算耗尽、反事实小均不能证明近限。
5. **L4 自动实机验证**：本地模拟相对账号当前实机纪录取得明显突破（通过 L3）即自动发起实机打榜并提交完整统计，无需再问（小幅微调暂不实机）；完赛后刷新该榜公开缓存、重建进度表与 `lb_start.py`，并在游戏 `idle` 时执行 `python game_mcp/tools/sync_leaderboard_scripts.py push-start` 同步面板到存档。

## 推榜放行与工程验收

1. **先有成绩再写代码。** 各榜先核实机制与必要成本，实际比较所有能想到且有竞争力的路线，写清实算、反证、未试项与风险，选出当前最有希望争第一的可执行方案。按[单榜规则](leaderboard/research/README.zh-CN.md#逐层证明与放行)给出目标秒数和完整预算。工程放行不要求全局最优误差达到 1 毫秒。公开对照明显落后或快得异常时，先查成本、实现和漏掉的范式。未解释差距不得定案。
   - **派工前核对可行域。** 主控从 `LeaderboardSO` 和原版限制提取榜键、目标、库存、科技、地图与机数上限、禁用动作，随任务下发。执行者先用 `Execution.cs:623–679`、`Helper.cs:99–120`、`Farm.cs:1644–1653` 复核；越界路线在估时前自行淘汰并改用合法构造，主控复核不能代替这一步。
   - **大方向一旦明确即并行试跑。** 主控核准合法边界、给出目标秒数和可检验的大幅提速机制后，立即派工程子代理在隔离目录写候选、排队打本地榜并返回差异和原始回执。主控同时继续探索更快范式、补证与复审，不等其他榜或完整 L0.3、L1 证明。试跑不自动放行，仍执行语法、两阶段筛选、正式逐层验收和实机授权边界。失败先复核大前提和路线，再查实现。
2. **串行模拟与硬预算**：**不同榜单的本地模拟必须串行**（所有重负载统一走 `heavy-queue.py` 排队，同榜批次可用满逻辑线程）。单榜攻关硬预算：最多 **3 轮** L2 探索、单榜墙钟上限 **15 分钟**（重置长榜 20 分钟），只实施检验目标所需的改动，禁止以小幅提速代替主要路线比较。偏离证明路线立即纠偏，预算耗尽回到最早未证环节。
3. **工程巡检与双时钟 SLA**：仅从获准实施时起计，按方向派工即启动该路线的工程计时。高跑偏风险实验按需巡检（间隔 `≤600s`），紧盯落盘产出、方向与实测数值——**T+4 分钟**须已有实质诊断/代码落盘（否则 `steer`）；**T+8 分钟**须产出首批配对实测（否则接管或止损）。

## 存档、代码与目录边界

1. **存档冻结与门禁**：`Save0`/`gamesave` 文件数冻结（授权首次建 `test.py` 或恢复误删原件除外），禁编译缓存，保留 `simulate.py` 与 `__builtins__.py`，外部脚本不直拷成新依赖。覆盖前须通过本地语法、正确性与严格提速门禁（见 [script-validation.md](docs/script-validation.md)），先确认 `idle` 并备份（复制不授权启动游戏）。实机请求投递至终态并回到 `idle` 期间冻结存档内全部 `.py`，临时验证结束恢复备份。
2. **控制面与脚本格式**：路径、环境变量与 WSL 转换收口在 `game_mcp/src/tfwr_orchestrator/config.py`；`state.json` 读写须经协调器持 `.lock` 并核对 `request_id`，不按锁龄抢锁。`lb_xxx.py` 首行 `from __builtins__ import *` → 完整轮时间注释 → 同名首函数 → 末尾 `if __name__ == "__main__":` 调用同名入口；代码生成榜只改研究目录母版/生成器/配方，入库前必须通过 `generate.py --check`。
3. **计时、查榜与目录整洁**：每次模拟/打榜留存现实耗时。引用公开成绩前刷新缓存（全榜刷 30 榜），查榜回复与进度总表固定七列按 `P1→P4` 排序（见 [leaderboard/README.md](leaderboard/README.md#排行榜状态汇报)）。正式目录不加过程 MD/JSON；单榜文档固定“当前策略与成绩 / 淘汰与未采用方案 / 历史正式版本演进 / 下一步优化方向”四节。对外核心文档（各 README、`docs/tfwr-techniques`/`architecture`/`block-mining`、`interpreter_cost_notes`、模组 `CHANGELOG`）维护英文 `.md` + 中文 `.zh-CN.md` 顶部互链；`AGENTS.md`、`strategy_review.md` 保持中文，单榜证明以中文研究日志为准。`.codex/` 限既定七目录（`drafts/ tests/ tmp/ trash/ deployments/ thunderstore/ sources/`），来源超 250 MiB 或总量超 512 MiB 先整理。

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
| 全 30 榜证明、诊断与排期 | [leaderboard/strategy_review.md](leaderboard/strategy_review.md) |
| 解释器费用与代码生成规范 | [leaderboard/interpreter_cost_notes.md](leaderboard/interpreter_cost_notes.md) · [leaderboard/interpreter_cost_notes.zh-CN.md](leaderboard/interpreter_cost_notes.zh-CN.md) |
| 双本地模拟器（Rust `tfwr-sim` / C# `headless`）与动作模型 | [local_simulator/README.md](local_simulator/README.md) · [local_simulator/README.zh-CN.md](local_simulator/README.zh-CN.md) |
| C# 无界面模拟器、抽样、热点与反事实 | [local_simulator/headless/README.md](local_simulator/headless/README.md) |
| 游戏控制协议、模组、日志与缓存工具 | [game_mcp/README.md](game_mcp/README.md) |
| `.codex` 目录与清理规则 | [.codex/README.md](.codex/README.md) |
