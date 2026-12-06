# TFWR Oracle Workflow 代理约束

本文件仅保存**必须全局遵守的代理边界、核心工作流与权威文档索引**。命令参数、安装步骤和分模块细则留在对应子文档，不在此重复。

## 核心目标与事实源

1. **优化目标**：排行榜统一以当前公开 `#1` 为目标，`#3`/`#10` 仅作分布参照；只按游戏预期机制优化，不利用漏洞（包括结算窗口重复收取同一迷宫宝藏）。
2. **事实优先级**：真实游戏结果 > `output.txt` / BepInEx `LogOutput.log` / 真实 `Save0/__builtins__.py` > 仓库推断；Unity `Player.log` 核对引擎错误。发生冲突时修认知或工具，不覆盖真实结果；模型、估算和 ETA 均不当作实测成绩。
3. **入口分工**：
   - `leaderboard/scripts/lb_*.py`：各榜当前唯一最快可执行实现（`lb_start.py` 为人工总览面板）。
   - `leaderboard/research/<lb_xxx>/`：分榜研究记录、母版/生成器/配方与历史归档（`history/`）。
   - `resource_farming/`：单文件资源生产脚本，按全科技适配当前田边与机位（优先复用成熟多机算法）。
   - `achievement/`：专用成就脚本（循环导入成就允许多文件）；`gamesave/` 指向本机 `Save0`。

## 五层验证工作流（越靠前越便宜，能算死的绝不写脚本）

遇到任何优化想法，**必须从 L0/L1 逐层过筛，禁止跳过粗算直接写完整游戏脚本或无界调参**：

1. **L0 事实与源码核对**：先查反编译源码、资产表与当前公开 `#1` 分布，算清理论动作底与硬限制；若引入外部源码，先读懂并写结构化分析报告（标出核心机制与工作流创新）→ 有用则直接适配为本地强基线（无明确开源许可者严禁对外 push 或发布）→ 再持续优化。
2. **L1 数学粗算与上限证伪（最关键）**：
   - 优先用闭式估算、概率/MDP 期望、极轻量内存模型，或对现有脚本跑 `--hot-spots`、`--act-cost`、`--poll-ripe`、`--barrier-trace` 做反事实测天花板。
   - **能用数学或反事实判定净收益不足的方向，直接止步（NO-GO），绝不为它写完整游戏脚本**；禁止无界全组合搜索。
   - 已有较好时间仍超过 `2×#1`（`>+100.0%`）时，优先判定策略大方向不对，直接重列替代假设，不在旧骨架上微调。
3. **L2 最小原型与配对筛选**：
   - 仅对通过 L1 的方向写最小候选，必须先过原版 `--syntax-only` 语法检查（禁用三元表达式、推导式、lambda 等 CPython 专属写法；CPython 通过不算通过）。
   - 用 `--hot-spots` 核对预期机制确实兑现且未被解释器/建表/等熟反噬，再用固定种子小样本配对（`pair_report.py`）筛选；探针放 `.codex/tests/<主题>/`，预计超 60s 须有进度、连续 30s 无有效输出即停并缩规模。
4. **L3 正式随机验收与入库**：
   - 排行榜正式本地成绩必须用原版初始条件 + 默认游戏随机（`session.py`），自动累计 **≥ 7200 游戏秒且 ≥ 12 个完整轮次**，0 失败 / 0 警告，报告均值、95% 置信区间与现实耗时；去掉安全检查（如 `can_harvest`/`num_items`）时须追加大样本逐轮压测确认零掉产。
   - 严格快于当前实现后，归档旧版至 `history/`，更新分榜研究文档与 `leaderboard_progress.json` 并离线重建总表和 `lb_start.py`。
5. **L4 实机验证与正式提交**：只在满足下方实机准入且确实需要刷新公开排名或核对边界误差时执行；完整打榜结束后刷新该榜公开缓存、重建进度表与 `lb_start.py`，并在游戏 `idle` 时用 `cur2save --sync-lb-start` 同步 `lb_start.py` 到存档。

## 存档与部署

1. **文件数冻结**：禁止向真实 `Save0` / `gamesave` 添加或删除任何文件（用户明确授权首次创建 `test.py` 或恢复误删原件除外）；禁止在 `Save0` 生成编译缓存。`simulate.py` 与 `__builtins__.py` 默认保留；外部脚本不得直接复制为存档新依赖。
2. **替换前置门禁**：任何拟在游戏内执行的脚本及实际导入依赖，覆盖存档已有文件前必须通过本地模拟器的**原版语法、正确性与同条件严格提速对照**（批量机制须兑现完整周期，静态检查/LSP 不能替代效率报告，细则见 [script-validation.md](docs/script-validation.md)）。复制前确认游戏 `idle` 并备份；复制本身不授权启动游戏。
3. **运行期冻结与面板同步**：AI 排行榜任务默认部署已有 `lb_xxx.py` 与 `test.py`（显式 `--target-script test`）。从请求投递至终态确认并回到 `idle` 期间，冻结存档内全部 `.py`，不得同步、覆盖或恢复（可在仓库内修改不相交的其他榜）。临时验证结束后恢复备份；打榜更新成绩并重建 `lb_start.py` 后，须在 `idle` 状态执行 `cur2save --sync-lb-start` 同步最新面板到存档。

## 代码、目录与记录边界

1. **路径与控制面**：路径、环境变量与 WSL 路径转换收口在 `game_mcp/src/tfwr_orchestrator/config.py`，其他文件不得硬编码用户路径。`state.json` 读写须通过协调器持同名 `.lock` 并核对当前 `request_id`，不按锁龄抢锁。
2. **排行榜脚本结构**：`leaderboard/scripts/lb_xxx.py` 首行 `from __builtins__ import *`，紧接完整轮时间注释，首函数与文件同名，末尾 `if __name__ == "__main__":` 调用同名入口。接入代码生成的榜单只在研究目录修改母版/生成器/配方，不手改生成物，入库前必须通过 `generate.py --check`。
3. **排程与计时**：每次本地模拟和游戏内模拟/打榜都必须留存现实耗时。本地抽样默认用满可用逻辑线程；**不同榜单的本地模拟必须串行**，同一榜单的一批样本可并行。
4. **查榜与缓存**：引用公开成绩前刷新当前研究榜缓存（查全榜时刷全部 30 榜）；查榜回复固定七列（排行榜、实机、模拟、#1、#3、#10、改进方向，口径见 [leaderboard/README.md](leaderboard/README.md#排行榜状态汇报)）。
5. **目录整洁**：正式目录不新增阶段/日期/单次验证过程 MD 或 JSON；单榜文档固定“当前策略与成绩 / 淘汰与未采用方案 / 历史正式版本演进 / 下一步优化方向”四节。临时产物统一放 `.codex/` 既定七目录（`drafts/ tests/ tmp/ trash/ deployments/ thunderstore/ sources/`），来源证据超 250 MiB 或 `.codex` 总量超 512 MiB 时先整理。

## 实机验证与生命周期

1. **实机准入（两条独立路径）**：用户明确授权该实机任务；**或**有效本地模拟预估 `≤ 2×#1` 且严格快于当前账号公开最高记录（自动路径缺少可比值时不推定达标）。
2. **启动与退出**：R2 方式先核对游戏启动 INI 的 `target_assembly` 指向所选 profile 的 `BepInEx/core/BepInEx.Preloader.dll`，再经 Steam 启动并检查加载，不裸启 EXE。任务结束且近期不再验证时调用模组 `quit` 正常退出；异常先停止请求诊断，不自动强杀、不代选云存档冲突。
3. **执行与提交口径**：游戏内准备统一用模组 `prepare`，不用截图或坐标点击。**只有完整统计（`--max-leaderboard-runs 0`，累计约 7200 游戏秒且末轮成功）才提交成绩**；短样本仅作筛选，任一失败轮令整场作废。异步 `submit` 后按 ID 监控，连续 30 秒无新增 `LogOutput.log` 则停机诊断；运行中不高频读 `output.txt`，结束后再读并核对 `LogOutput.log` 与 `Player.log`；收口确认无残留高 CPU 进程。
4. **运行环境约束**：后台模拟、验证与批处理禁止弹出终端窗口或对话框（Windows 须无窗口创建并重定向输出）；Windows/WSL 构建 C# 使用 Windows `dotnet.exe`。

## Git 与发布

1. 保留无关 dirty；每个逻辑单元一个中文原子提交（如 `优化：`、`修复：`），Git 写操作串行。
2. 未经明确批准，严禁 `git push` 或发布 Thunderstore/R2。

## 权威子文档索引

| 主题 | 文档 |
| --- | --- |
| 使用说明与五层优化流程 | [README.md](README.md) |
| 模块分工与数据流 | [docs/architecture.md](docs/architecture.md) |
| 语法、正确性与效率验收口径 | [docs/script-validation.md](docs/script-validation.md) |
| 共用打榜方法、状态汇报与重置计价 | [leaderboard/README.md](leaderboard/README.md) |
| 解释器费用与代码生成规范 | [leaderboard/interpreter_cost_notes.md](leaderboard/interpreter_cost_notes.md) |
| C# 无界面模拟器、抽样、热点与反事实 | [local_simulator/headless/README.md](local_simulator/headless/README.md) |
| 游戏控制协议、模组、日志与缓存工具 | [game_mcp/README.md](game_mcp/README.md) |
| `.codex` 目录与清理规则 | [.codex/README.md](.codex/README.md) |
