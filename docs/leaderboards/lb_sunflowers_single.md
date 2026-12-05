# 向日葵·单机（`lb_sunflowers_single`）

## 当前策略与成绩

本版原版 C# 完整随机抽样均值 **4:24.175**。公开账号最高 **4:32.418（缓存 #16）**，来自 2026-11-16 请求 539 的 27 轮实机均值（最好 4:26.553，最差 4:35.381）。 [当前脚本](../../scripts/leaderboard/lb_sunflowers_single.py) · [母版](../../scripts/templates/leaderboard/lb_sunflowers_single.py) · [配方](../../scripts/templates/leaderboard/lb_sunflowers_single.codegen.json) · [公开快照](../../references/leaderboards/status_snapshot.md)

8×8 田按瓣数分桶，选点时兼顾环绕距离和预计成熟，单株桶直接取目标，收割前用 `can_harvest()` 确认。巡田移动直接更新 `16*y+x` 坐标，收花继续使用预生成环绕表。低瓣补水阈值降至 0.2，滚动补种同时要求仍有 32 株以上、场上最高瓣至少为 12。末轮按净 Power 缺口少播种。早期 enihsyou／MIT 实现保留在历史记录。

2026-12-05 用原版 8×8、10,000 净 Power 场景验收。表中时间为游戏秒，墙钟单列。

| 对照 | 旧版 | 本版 |
| --- | ---: | ---: |
| 固定 seed 1–16 | 272.286500，16/16 达标 | 263.928952，16/16 达标 |
| 游戏随机自动抽样 | 272.848994，27/27 达标 | 264.175480，28/28 达标 |
| 随机累计游戏秒 | 7,366.923 | 7,396.913 |
| 随机 SD | 2.478631 | 1.724641 |
| 随机 95% 自适应 CI | [271.035771, 274.662216] | [262.933270, 265.417689] |
| 随机抽样墙钟 | 1.42 秒 | 1.31 秒 |

固定种子 16 对均改善，候选减旧版的均差为 −8.357548 秒，95% 配对 t 区间为 [−9.1903, −7.5248] 秒。两组固定种子和两组随机抽样均零失败、零警告、零丢输出。随机抽样使用 Windows 队列允许的 5 个工作进程。正式生成版有 2,584 个原生 AST 节点，随机验收后只更新第 2 行成绩注释。 [配对报告](../../.codex/tmp/sunflowers-wave13a/pairs.json) · [旧版随机报告](../../.codex/tmp/sunflowers-wave13a/baseline-random.json) · [生成版随机报告](../../.codex/tmp/sunflowers-wave13a/generated-random.json)

## 淘汰与未采用方案

| 尝试方案 | 实测／模拟表现 | 原因与适用范围 | 参考代码 |
| --- | --- | --- | --- |
| 全局最大值高频sweep或max-only/高瓣跳收 | 历史阈值候选约27～28分钟，慢于盲收10:23 | 收获密度崩溃，查询和等稀疏高瓣过贵；旧惩罚链解释已撤回 | [旧版合集](../../references/leaderboard_history/lb_sunflowers_single/)（多方向见版本表） |
| 固定九株7瓣永久支撑 | 正式338.927秒，后自然九株333.201秒 | 重抽支撑和固定生产位较贵，后由自然分桶方案替代 | [旧版合集](../../references/leaderboard_history/lb_sunflowers_single/)（多方向见版本表） |
| 只缩田到6×6 | 独立筛选见归档 | 减少移动同时减少有效生产格，须连同成熟与种收密度比较 | [20261024_rejected_size6.py](../../references/leaderboard_history/lb_sunflowers_single/20261024_rejected_size6.py) |
| 普通曼哈顿选花 | seed1 305.075783秒；环绕选点300.820286秒、查表更快 | 选点距离与真实环绕移动不一致，后由环绕查表替代 | [20261028_rejected_wrap_choice.py](../../references/leaderboard_history/lb_sunflowers_single/20261028_rejected_wrap_choice.py) |
| 直接滚动补种首代表 | seed1 294.617935504 秒，对同批 294.007406975 秒，退步 | 补种本身不足以回本；后续加入晚苗筛选、启动供电、按瓣补水与整数几何才获益 | `sunflower-rolling`，从 v10 撤去首轮晚 15 瓣重抽、启动收割、次高瓣 0.85 水位，并恢复动态二维距离 |

## 历史正式版本演进

下表按首次提交日期排列，归档包含当时源码。完整轮注释保留原口径；仅有文件名时间而未注明类别的早期记录写为“版本注记”，不当作本机正式成绩。

| 日期 | 成绩（实机／模拟／版本注记） | 核心改动 | 归档代码 |
| --- | --- | --- | --- |
| 2026-04-18 | 未记录 | 导入 TFWR_Simulator | [20260418_v01_5bf0cea6.py](../../references/leaderboard_history/lb_sunflowers_single/20260418_v01_5bf0cea6.py) |
| 2026-04-25 | 未记录 | 迁入单机向日葵外部候选 | [20260425_v02_c4a691e2.py](../../references/leaderboard_history/lb_sunflowers_single/20260425_v02_c4a691e2.py) |
| 2026-04-26 | 未记录 | 优化单向日葵高吞吐路线 | [20260426_v03_d27deec7.py](../../references/leaderboard_history/lb_sunflowers_single/20260426_v03_d27deec7.py) |
| 2026-05-31 | 版本注记 10m35.599s | 调整：收敛 leaderboard 脚本真源 | [20260531_v04_10m35.599s_0224fb21.py](../../references/leaderboard_history/lb_sunflowers_single/20260531_v04_10m35.599s_0224fb21.py) |
| 2026-06-09 | 版本注记 10m35.599s | 复用单机向日葵能量查询 | [20260609_v05_10m35.599s_d6152c1b.py](../../references/leaderboard_history/lb_sunflowers_single/20260609_v05_10m35.599s_d6152c1b.py) |
| 2026-06-09 | 版本注记 10m35.599s | 移除单机向日葵统计计数 | [20260609_v06_10m35.599s_dcc8a765.py](../../references/leaderboard_history/lb_sunflowers_single/20260609_v06_10m35.599s_dcc8a765.py) |
| 2026-10-24 | 版本注记 5m38.927s | 向日葵单机采用最低瓣支撑并记录完整打榜成绩 | [20261024_v07_5m38.927s_6995176d.py](../../references/leaderboard_history/lb_sunflowers_single/20261024_v07_5m38.927s_6995176d.py) |
| 2026-10-27 | 5:33.201（2026-10-26，官方完整22轮，request 83）。 | 迁入七项实机上榜策略并记录完整统计 | [20261027_v08_5m33.201s_9d2d3c31.py](../../references/leaderboard_history/lb_sunflowers_single/20261027_v08_5m33.201s_9d2d3c31.py) |
| 2026-10-29 | 5:06.334（官方完整24轮，request168）；本地三seed306.495105秒，短时11轮306.156秒。 | 单机向日葵分瓣用水并修正分桶巡收 | [20261029_v09_5m06.334s_ed91277c.py](../../references/leaderboard_history/lb_sunflowers_single/20261029_v09_5m06.334s_ed91277c.py) |
| 2026-11-15 | 实机 4:32.418（请求 539），原版三 seed 模拟均值 4:32.152 | 较低瓣滚动补种、按瓣成熟选择和固定环绕表 | [20261115_v10_4m32.418s_f589e139.py](../../references/leaderboard_history/lb_sunflowers_single/20261115_v10_4m32.418s_f589e139.py) |

v10 在 2026-11-15 的 seed 0/1/123 完整对照中，从 `fa567eb` 的 294.318081 秒降至 272.152114 秒。相同母版预生成环绕表后，三例分别再省 5.749、2.184、2.411 秒。 [历史来源](github_strategy_research.md#gemini交接的公开机制) · [归档索引](../../references/leaderboard_history/manifest.json)

## 下一步优化方向

- 比较高瓣重抽次数和相邻瓣档之间的移动费用，同时保留首电、补水与 10,000 净 Power 全轮计费。折算移动节省时一并计入桶内规划的解释器开销。

新方向按[共用策略选择流程](README.md#策略选择与淘汰)记录机制、预算、置信度和停止条件；新结果写回本页及研究状态JSON。
