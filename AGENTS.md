# TFWR Oracle Workflow 代理约束

本文件仅保存**必须全局遵守的代理边界、核心工作流与权威文档索引**。命令参数、安装步骤和分模块细则留在对应子文档，不在此重复。

## 核心目标与事实源

1. **优化目标与独立研发原则**：唯一优化目标是**合法机制下的极限最短用时**，**研发决策完全独立于一切外部公开成绩与排名**。使用真实游戏机制、可证明的必要条件与逐步收紧的约束模型研究理论极限；严格区分**全局可证下界**、**策略族下界**、**神谕参考**与**合法实测均值**，未经证明的启发式或神谕成绩严禁充当全局硬底。排期、换范式与停机统一依据 [研发驾驶舱](leaderboard/research_dashboard.md)、[极限档案](leaderboard/bounds_spec.json) 与当前合法实现的关键路径/反事实/可兑现收益，绝不以 `#1`、排名或相对 `#1` 差距作为目标、排期尺子、换路线门槛或封箱条件。只按游戏预期机制优化，不利用漏洞（包括结算窗口重复收取同一迷宫宝藏）。
2. **事实优先级**：真实游戏结果 > `output.txt` / BepInEx `LogOutput.log` / 真实 `Save0/__builtins__.py` > 仓库推断；Unity `Player.log` 核对引擎错误。发生冲突时修认知或工具，不覆盖真实结果；模型、估算和 ETA 均不当作实测成绩。
3. **入口分工与盲测隔离**：
   - `leaderboard/research_dashboard.md` + `leaderboard/bounds_spec.json`：**AI 研发唯一准入驾驶舱**（由白名单生成器 `game_mcp/tools/build_research_dashboard.py` 产出，零 `#1`、零公开排名、零外部成绩）。所有推榜规划、L0–L3 研究、子代理/Pi 会话默认只读此驾驶舱与对应单榜研究结论，**严禁读取 `leaderboard_progress.md`、`leaderboard_cache.json`、`status_snapshot.md` 或联网查榜**。
   - `leaderboard/leaderboard_progress.md` / `leaderboard_cache.json` / `status_snapshot.md` / `lb_start.py`：仅作**人类查看发榜状态与 L4 实机完赛后的汇总视图**；外部公开成绩不回流至 AI 研发排期。
   - `leaderboard/scripts/lb_*.py`：各榜当前唯一最快可执行实现（`lb_start.py` 为人工总览面板）；脚本注释严禁写入 `#1` 或公开排名。
   - `leaderboard/research/<lb_xxx>/`：分榜研究记录、母版/生成器/配方与历史归档（`history/`）。
   - `resource_farming/`：单文件资源生产脚本，按全科技适配当前田边与机位（优先复用成熟多机算法）。
   - `achievement/`：专用成就脚本（循环导入成就允许多文件）；`gamesave/` 指向本机 `Save0`。
4. **双模拟器分工与禁止混比**：
   - **Rust 模拟器（`local_simulator/tfwr-sim` Fork 子模块）**：用于 **L1 反事实上限测算（`--act-cost`/`--poll-ripe`）、L2 快速筛选、固定种子配对、去安全检查大样本压测与 L3 稳定均值抽样**（尤其 `cactus`/`dinosaur`/`maze`/`dynamite`/重置等重负载榜）；`session.py` 与 `fast_screen.py` 默认 `--backend auto` 在常规排行榜（含反事实）且已编译 `tfwr-sim` 时自动路由到 Rust。**`tfwr-sim` 已彻底移除 `--max-simulated-ns`，并在二进制本体强制写死单轮 `5s` / 整进程 `15s` 不可绕过的真实墙钟硬上限**，防止任何死循环或大批量调用遗留僵尸进程。
   - **C# 模拟器（`local_simulator/headless`）**：用于 **L0/L1 源码级热点与屏障诊断**（`--hot-spots`/`--barrier-trace`）、**原版静态语法门禁**（`--syntax-only`，含未执行分支导入）、**自定义场景/覆盖**（`--preset`/`--save`/`--item`/`--unlock`/`--size`）、以及**游戏刚更新 `tfwr-sim` 尚未跟版或存在行为分歧时的原版兜底验证**（`--backend csharp`）。
   - **禁止跨后端混比**：两边固定 seed 的随机派生算法不同，同组配对对比（`fast_screen.py` / `pair_report.py`）的基线与候选必须使用同一后端。

## 五层验证工作流（越靠前越便宜，能算死的绝不写脚本）

遇到任何优化想法，**必须从 L0/L1 逐层过筛，禁止跳过粗算直接写完整游戏脚本或无界调参**：

1. **L0 源码公理与大方向一次定案（不看旧脚本、不看 `#1`）**：先从反编译源码 `Native/*.cs`、资产表 `assets.json` 与三大工程硬约束（多机无共享内存通信、100k 原生 AST 上限、真实随机分布与尾延迟）出发，穷举全部合法产出来源、状态转移、并发提交与结算分支，**直接从零松弛反推该榜的唯一最优大方向（战略范式）并定案**——只要游戏源码不变，大方向一次锁死，不再反复怀疑或盲目换线。同时区分静态地形、动作顺序随机流与状态依赖随机事件，严禁把未证明启发式冒充为全局硬底。若引入外部源码，先读懂并写结构化分析报告→有用则适配为本地强基线（无明确开源许可者严禁对外 push 或发布）→再持续优化。
2. **L1 对照现脚本判别与细节三套账诊断（最关键）**：
   - 先拿 L0 定案的大方向直接对照现脚本：**若现脚本大方向本身偏离最优范式，直接推翻换范式，不浪费时间给注定淘汰的旧代码做细账**；**若现脚本大方向已对齐，才启动三套互不混淆的诊断账**（**实际费用账** `--hot-spots`、**关键路径账** `--barrier-trace` / 事件依赖、**反事实敏感性账** `--vm-scale` / `--act-cost` / `--poll-ripe` 单项与成对联合交互 $I_{A,B}$）持续压榨该大方向内的动作、同步尾延迟与热环 VM（禁止将非线性吸收的反事实收益强行线性相加）。
   - **能用数学松弛或联合反事实判定净收益不足的方向，直接止步（NO-GO），绝不为它写完整游戏脚本**；禁止无界全组合搜索。
   - 若本仓库合法脚本击穿某项已记录下界，立即撤销该证明（`invalidated`）并排查约束模型。
3. **L2 最小原型与配对筛选（强制代码硬门禁）**：
   - 仅对通过 L1 的方向写最小候选，必须先过原版 `--syntax-only` 语法检查（禁用三元表达式、推导式、lambda 等 CPython 专属写法；CPython 通过不算通过）。
   - **必须用 `local_simulator/headless/fast_screen.py`（或 `session.py` 的 `--total-wall-seconds`、`--fail-fast`、`--stop-if-slower-than`）执行两阶段硬门禁筛选**：Stage 1 仅跑 2 个固定种子（默认 30s 硬墙钟上限、按基线最大轮 × 1.35 封顶单轮游戏秒），失败或慢于基线立即终止并杀死剩余工作进程；**严禁对 Stage 1 未提速的原型跑 8 种子 / 20 种子或全量逐事件轨迹审计**。
   - 仅通过 Stage 2 小样本确认后，再用 `--hot-spots` 与完整配对（`pair_report.py`）复核；探针放 `.codex/tests/<主题>/`，预计超 60s 须有进度、连续 30s 无有效输出即停并缩规模。
4. **L3 正式本地验收与入库**：
   - 以**同条件固定 seed 配对（`pair_report.py`）证实严格提速**为主判据（高方差榜加独立留出 seed 块防过拟合），并配合默认游戏随机抽样（`session.py`，0 失败）：**本机模拟只求尽快收敛出稳定均值（满 6 轮起评、95% CI 收敛即停，最多 30 轮且受 Rust 15s 硬墙钟兜底），不再硬凑实机才需要的 `7200` 游戏秒**；C# 交叉验证仅用极小样本（1–4 种子）核对行为一致性，不用于大样本抽样。只有实机队列（`run_real_game_queue.py`）才允许长时间运行以完成 Steam 7200 游戏秒完整统计。**不设“0 警告”硬门禁**——游戏警告仅表示某次 API 操作未执行（如 `while not plant(Rice): dig()` 触发的 `warning_cant_plant_on_ground`），不代表逻辑错误，验收时只需确认 0 失败、0 丢产且无非预期的异常警告；去掉安全检查（如 `can_harvest`/`num_items`）时仍须追加大样本逐轮压测确认零掉产。
   - 确认严格快于当前实现后，在大范式已稳定、准备最终入库收口前，运行 `python local_simulator/headless/micro_audit.py <script>` 静态扫除低级省 tick 遗漏（如循环内 `pass` 改 `continue`、可合并的试做判返回值、`== 0` 改 `not x` 等），并核对 1-seed `--hot-spots` 纯解释器 Top-15（单行占比 `≥ 0.1%` 须清账）；完成后归档旧版至 `history/`，更新分榜研究文档、`leaderboard_progress.json`（保持客观模拟描述、严禁写入 `#1`/排名）与 `bounds_spec.json`，执行 `python game_mcp/tools/build_research_dashboard.py --build --verify-internal` 重建 AI 驾驶舱并做内部下界证伪校验，再离线重建人类总表和 `lb_start.py`。
   - **非笼统封箱口径**：禁止泛泛宣布某榜“已封箱”，须明确归类为三态之一——**已证近全局极限**（全局可证下界紧贴实测且误差已控）、**当前策略族近极限**（停旧结构微调、转新范式探索）、**暂无有效方向**（暂停投入但保留未决问题与重启条件，不宣称已到全局极限）。
5. **L4 实机验证与正式提交**：**只要本地模拟相对实机纪录取得明显突破，即可自动发起实机验证并提交完整统计，无需再次询问用户**（仅小幅微调或不明显收益暂不实机）；完整打榜结束后刷新该榜公开缓存、重建进度表与 `lb_start.py`，并在游戏 `idle` 时用 `cur2save --sync-lb-start` 同步 `lb_start.py` 到存档。

## 主控协调与 Pi GPT 监工职责（严禁空转烧额度）

1. **主控代理定位（前置排雷、动态路由、硬 SLA 监工与独立验收）**：
   - **前置排雷门禁（开派前必须做完）**：在派发工程改造前，须先完成目标榜的 **L0 源码大方向定案** 与 **L1 三套账查账**（真实 `--hot-spots`、源码机制核对与反事实空间）；确认存在足够净空间才投入工程落地，理论空间不足的方向当场 **NO-GO 毙掉**。
   - **动态路由（单 Pi 主会话统筹，不外层多开）**：
     - **短脚本 + 秒级反馈（<150 行、单轮 ~1s 级）**：主控直接改动并用 `fast_screen.py` 验证落地，省掉交接损耗。
     - **大规模 L0 定案或中重度工程改造（全榜源码定案、波次/调度重写、大生成器重构、复杂求解）**：只派 **1 个 Pi GPT 主会话**复用执行（直接沿用用户为 Pi 设置的默认模型与思考强度），由其自行按需编排内部并行子代理推进；主控提供清晰的盲测边界、文件路径、精确门槛与验收口径。
     - **禁止不同榜并发跑本地模拟器**：下游跑模拟/编码期间，主控只做纯静态分析、下一榜 L1 数学准备或独立复核。
2. **Pi GPT 委派边界**：
   - **统一使用 Pi 默认 GPT（不再考虑 DeepSeek）**：本仓涉及强算法、精确 tick 账与非 CPython 原版语法，所有委派统一走 Pi 默认配置的 GPT 模型与思考强度（如 `gpt-6.3-astra`），直接交给单个 Pi GPT 主会话自行安排内部并行子代理（仍遵守盲测隔离与禁止并发跑本地模拟器）。
   - **两类任务严格分开派发**：
     - **L0 源码大方向定案**：纯盲测只读分析（严禁携带 `#1` 或公开排名，不跑批量本地模拟器、不写游戏脚本原型），一次推透唯一最优战略范式与现脚本判别。
     - **L1–L3 工程实现与验收**：仅对 L0/L1 已定型方向展开实现，必须走 `fast_screen.py` 硬门禁与 L3 配对验收；L0/L1 尚未定型时严禁开写脚本或盲调参数。
3. **硬速度 SLA、主动监工与即时接管（绝不干等慢会话）**：
   - **分批停手 vs 冲刺衔接与单榜硬预算**：正常限额下按当轮批准清单收尾即停手；在用户明确授权的连续冲刺窗口内，广度判别一旦淘汰备选大路线（等同锁定现有主干），必须**当场无缝转入高空间榜的 `--hot-spots`/`--barrier-trace` 三套账定点深挖**，严禁 0 提速停工反问。每个打榜工程任务须写死停机阀（最多 **3 轮** L2 探索、单榜墙钟上限 **15 分钟**，达收益或触顶即转 L3 收口/NO-GO），禁止为 `<0.5%` 微调继续拉长上下文空烧配额。
   - **中段纠偏铁律（严禁当旁观报幕员）**：巡检看到连续 3 个核心 P1 榜仅试 1 次表层改动即 `NO-GO`、未拆真实热点/关键路径时，必须当场 `steer` 切入三套账深度改造，绝不等到整波 0 产出才事后复盘。
   - **共享队列门禁**：派发重算力任务前须先检查 `heavy-queue.py status`；若检测到其他项目正在占用共享队列，立刻降并发（≤ 1–2）或暂停派发并报告，禁止在共享 FIFO 队列里互相排队空转。
   - **巡检核心目标**：巡检看的不是“有没有报错”，而是**落盘产出速度、路线方向是否正确、中间实测数值是否达标**；绝不被动等跑完再复盘。
   - **动态巡检与双硬时钟 SLA**（仅对高跑偏风险实验按需巡检，单次间隔 `≤ 600s`）：
     - **T+4 分钟硬卡点**：工程改造须已有实质代码或定量数据落盘；若仍在反复读文件、绕圈或偏离 L1 蓝图，立刻 `steer` 缩窄范围并给精确指令。
     - **T+8 分钟速度 SLA**：工程改造须已产出首批 `fast_screen.py` 2 种子配对实测；若因吞吐慢、排队拥堵或连续 2 轮不达标仍未产出有效结果，**立刻 `abort_session` 止损并由主控当场接管落地**，严禁陪慢会话空耗半小时以上。
   - **严禁擅自切模型**：不擅自更改已有 Pi 会话模型与思考强度；遇到上游 API `503/429` 限流退避时保持不中断等待。

## 存档与部署

1. **文件数冻结**：禁止向真实 `Save0` / `gamesave` 添加或删除任何文件（用户明确授权首次创建 `test.py` 或恢复误删原件除外）；禁止在 `Save0` 生成编译缓存。`simulate.py` 与 `__builtins__.py` 默认保留；外部脚本不得直接复制为存档新依赖。
2. **替换前置门禁**：任何拟在游戏内执行的脚本及实际导入依赖，覆盖存档已有文件前必须通过本地模拟器的**原版语法、正确性与同条件严格提速对照**（批量机制须兑现完整周期，静态检查/LSP 不能替代效率报告，细则见 [script-validation.md](docs/script-validation.md)）。复制前确认游戏 `idle` 并备份；复制本身不授权启动游戏。
3. **运行期冻结与面板同步**：AI 排行榜任务默认部署已有 `lb_xxx.py` 与 `test.py`（使用 `submit`）。从请求投递至终态确认并回到 `idle` 期间，冻结存档内全部 `.py`，不得同步、覆盖或恢复（可在仓库内修改不相交的其他榜）。临时验证结束后恢复备份；打榜更新成绩并重建 `lb_start.py` 后，须在 `idle` 状态执行 `python game_mcp/tools/sync_leaderboard_scripts.py push-start` 同步最新面板到存档。

## 代码、目录与记录边界

1. **路径与控制面**：路径、环境变量与 WSL 路径转换收口在 `game_mcp/src/tfwr_orchestrator/config.py`，其他文件不得硬编码用户路径。`state.json` 读写须通过协调器持同名 `.lock` 并核对当前 `request_id`，不按锁龄抢锁。
2. **排行榜脚本结构**：`leaderboard/scripts/lb_xxx.py` 首行 `from __builtins__ import *`，紧接完整轮时间注释，首函数与文件同名，末尾 `if __name__ == "__main__":` 调用同名入口。接入代码生成的榜单只在研究目录修改母版/生成器/配方，不手改生成物，入库前必须通过 `generate.py --check`。
3. **排程与计时**：每次本地模拟和游戏内模拟/打榜都必须留存现实耗时。本地抽样默认用满可用逻辑线程；**不同榜单的本地模拟必须串行**，同一榜单的一批样本可并行。
4. **查榜与缓存**：引用公开成绩前刷新当前研究榜缓存（查全榜时刷全部 30 榜）；查榜回复与进度总表固定七列（排行榜、实机、模拟、#1、大方向进度、当前瓶颈与下一步、优先级，按独立研发优先级 `P1→P4` 排序，口径见 [leaderboard/README.md](leaderboard/README.md#排行榜状态汇报)），具体策略与下一步放在对应单榜研究文档。
5. **目录整洁与双语规范**：正式目录不新增阶段/日期/单次验证过程 MD 或 JSON；单榜文档固定“当前策略与成绩 / 淘汰与未采用方案 / 历史正式版本演进 / 下一步优化方向”四节。**中英文双语分工**：对外面向玩家/GitHub 读者的核心文档（各目录 `README`、`docs/tfwr-techniques`、`docs/architecture`、`docs/block-mining`、`leaderboard/interpreter_cost_notes` 及模组 `CHANGELOG`）统一维护英文 `.md` + 中文 `.zh-CN.md` 并在顶部互链；自动生成的成绩表保持脚本重建；内部代理规范（`AGENTS.md`）、`strategy_review.md` 与 30 份单榜研究日志保持中文。临时产物统一放 `.codex/` 既定七目录（`drafts/ tests/ tmp/ trash/ deployments/ thunderstore/ sources/`），来源证据超 250 MiB 或 `.codex` 总量超 512 MiB 时先整理。

## 实机验证与生命周期

1. **实机准入（明显突破自动实机）**：**只要本地模拟相对账号当前公开实机纪录取得明显突破（通过 L3 验收），即可自动启动实机并走异步流程完成完整打榜，无需再次征询用户**；小幅微调或未达明显突破时仍只入库本地模拟。
2. **启动与退出**：R2 方式先核对游戏启动 INI 的 `target_assembly` 指向所选 profile 的 `BepInEx/core/BepInEx.Preloader.dll`，再经 Steam 启动并检查加载，不裸启 EXE。任务结束且近期不再验证时调用模组 `quit` 正常退出；异常先停止请求诊断，不自动强杀、不代选云存档冲突。
3. **执行与提交口径**：游戏内准备统一用 `run_real_game_script.py prepare`，不用截图或坐标点击。全部控制/同步/刷榜 CLI 均已**封死为固定子命令模式**（所有可选参数均具安全默认值，拒绝旧版模式开关与隐式取消参数）：
   - **优先使用声明式实机队列 `python game_mcp/tools/run_real_game_queue.py <子命令>`**（随时用 `add <榜单...>` / `add-improved` 声明待跑榜，自动去重且不碰游戏与存档；`list` 只读查排期；`add-quit`/`cancel-quit` 管理队尾自动关游戏；唯一消费者 `start` 常驻监听或 `drain` 一次性跑完关游戏，均按**最快实机优先**串行执行「`idle` 校验 → 写存档备份 → `submit` → `wait` → 刷公开榜缓存 → 同步 `lb_start.py`」，若由消费者自动经 Steam 启动游戏会自动将 `quit` 登记到队尾，`stop` 柔和停队绝不中途杀榜）。一次性无队列批跑仍可用 `python game_mcp/tools/run_leaderboard_batch.py <子命令>`（`progress`/`plan`/`plan-improved`/`run`/`run-improved`）。
   - **底层单步控制统一使用 `python game_mcp/tools/run_real_game_script.py <子命令>`**：`submit` 异步投递（遇忙拒覆盖；显式替换用独立子命令 `replace`），`wait` 纯只读等待终态（默认 8 小时总等待上限 + 3 分钟无心跳检测 + 30 分钟排行榜无新完成轮检测；**任何超时、看门狗告警或中断只退出客户端并汇报现场状态，绝不向游戏发 `stop_requested`**），`status` 只读查询，`result` 回收终态，`cancel` 为唯一取消运行中脚本的指令；非榜单短脚本用 `run-short`（硬封禁 `test`/`lb_*` 及含 `leaderboard_run(` 的脚本）；控制命令常规版（`prepare`/`quit`/`save`/`play`/`stop`/`ok`/`list` 等）遇活动请求拒绝打断，强制版独立拆为 `force-prepare`/`force-quit`；窗口重排 `arrange` 仅作用于 `--scripts` 显式列出的脚本。
   - **只有完整统计（累计约 7200 游戏秒且末轮成功 `full_statistics=true`）才提交成绩**，任一失败轮令整场作废；运行中不高频读 `output.txt`，结束后核对 `LogOutput.log` 与 `Player.log` 并确认无残留高 CPU 进程。
4. **运行环境约束**：后台模拟、验证与批处理禁止弹出终端窗口或对话框（Windows 须无窗口创建并重定向输出）；Windows/WSL 构建 C# 使用 Windows `dotnet.exe`。

## Git 与发布

1. 保留无关 dirty；每个逻辑单元一个中文原子提交（如 `优化：`、`修复：`），Git 写操作串行。
2. **本仓库自动推送**：在 `TFWR_Simulator` 主仓库完成提交后，自动 `git push` 推送当前分支到远端（禁止 `--force` 强推，无明确开源许可的外部源码仍严禁对外推送）；若提交更新了子模块指针（如 `local_simulator/tfwr-sim`），同步前先确认对应子模块提交已推送。发布 Thunderstore/R2 仍须单独明确批准。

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
