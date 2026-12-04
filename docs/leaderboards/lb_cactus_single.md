# 仙人掌·单机（`lb_cactus_single`）

## 当前策略与成绩

当前脚本 [lb_cactus_single.py](../../scripts/leaderboard/lb_cactus_single.py) 的 C# 原版场景游戏随机均值为 **0:12.465**。最近公开缓存中账号最高 **0:15.518（#18）**。

公开数据取自 [Steam 榜单](https://steamcommunity.com/stats/2060160/leaderboards/17827398/)，最近榜单抓取和账号查询均在 `2026-11-26 00:39:31 UTC`。名次差距见 [进度总表](leaderboard_progress.md)，来源见 [公开快照](../../references/leaderboards/status_snapshot.md)。

8×8 地图上两批种 46、45 株，第二批只用第一批已翻土的地。每批有 19 条纯低→纯高边，在后播端点原地比较一次。有入边也有出边的格子组成最多 4 格的混合分量，播完以后再逐组修复。尾修覆盖末株的成熟等待，`get_time()` 在末株 `plant()` 返回后记时，再用 `+0.9676` 设成熟下界。两批净入库 `(46²+45²)×32 = 132512`，超过 131072 目标。纯边与尾修机制来自 `u9g/the-farmer-was-replaced@18e47e6`。

固定种子 1–50 配对中，旧 47／44 版、46／45 干种、同布局浇两株湿尾的均值分别是 **15.462、12.562、12.674 秒**，三组均 50／50 达标。干种比旧版在全部 50 个种子上更快，平均省 **2.900 秒**，配对 95% CI 为 **[2.699, 3.100] 秒**。干种比浇水平均再省 **0.112 秒**，在 46／50 个种子上领先。两份候选原生 AST 分别为 3,219 和 3,299 节点。

采用干种版后，三批各 200 轮串行抽样，**600／600** 完成，累计 **7479.217 游戏秒**。均值 **12.465 秒**，SD **0.496 秒**，固定样本 95% CI **[12.426, 12.505] 秒**，最短 **11.024 秒**，最长 **14.173 秒**。20 路并行时累计墙钟 **54.20 秒**，零失败、零告警、零丢输出。合并报告位于 `.codex/tmp/u9g-cactus-single/accept_7200s.json`。

## 淘汰与未采用方案

| 尝试方案 | 实测／模拟表现 | 原因与适用范围 | 参考代码 |
| --- | --- | --- | --- |
| 46／45 布局每批末株浇满水 | C# 固定种子 1–50 均值 12.674 秒，干种 12.562 秒 | 干种尾修已覆盖成熟时间，浇水费和湿尾延后造成额外走位 | `.codex/tests/u9g-cactus-single/cand_b.py`，配对结果见当前策略 |
| 满田Morton插入 | 三seed19.106118秒 | 取消选点扫描有收益，但完整偏序与交换仍多，由稀疏两轮替代 | [20261108_rejected_cactus_morton_v1.py](../../references/leaderboard_history/lb_cactus_single/20261108_rejected_cactus_morton_v1.py) |
| 按小值桶接入西南前沿 | 完整27.120秒、161swap | 未兑现60～90交换预算，运输与表维护较贵 | [20261108_rejected_cactus_bucket_frontier_v1.py](../../references/leaderboard_history/lb_cactus_single/20261108_rejected_cactus_bucket_frontier_v1.py) |
| Young交换依赖图重排 | 端点就绪版20.649秒、189move、166swap | 解释器约4.583秒，少巡航未覆盖规划成本 | [20261108_rejected_cactus_young_dag_v1.py](../../references/leaderboard_history/lb_cactus_single/20261108_rejected_cactus_young_dag_v1.py) |
| 增量逆序边消解 | 完整24.766秒、183swap、190move | 状态维护约8.162秒，没有降低足够的实际交换 | [20261108_rejected_cactus_local_edges_v1.py](../../references/leaderboard_history/lb_cactus_single/20261108_rejected_cactus_local_edges_v1.py) |
| 按行Young插入只检查收割起点成熟 | 部分seed仅连锁60株；补成熟保护后三seed21.900098秒 | 局部成熟不保证全组成熟；修正后也未优于父版 | [20261028_rejected_mature_insertion.py](../../references/leaderboard_history/lb_cactus_single/20261028_rejected_mature_insertion.py) |
| 放大世界做稀疏田、感染翻倍、环绕交换、未成熟重种 | 机制不成立 | 单机榜禁Expand升级，感染减半Cactus转Weird，swap不环绕且数字缓存未刷新 | 机制判定，无候选代码 |
| 展开成标量代码（每格全局标量、无字典） | 同布局16.54→16.31秒（seed1） | 每格`insert_value`实测206个操作，展开后只省0.23秒，主要成本来自动作 | `.codex/tests/cactus-sparse/gen_single.py`，离线200seed验证排序零残留 |
| 只做一次主交换、级联推迟到成熟等待 | 首轮种植8.37→6.22秒，离线200seed残留268处违约 | 级联抬高了已播东／北邻格的前驱值，重复破坏已排序边 | `.codex/tests/cactus-sparse/gen_single2.py` |
| 奇偶分层种植（偶数格全先种，再种奇数格） | 模拟12.01秒，产量仅512（应为132640） | 四个邻居都已播种，局部单次比较无法恢复全部边约束 | 无候选归档 |
| 按代价模型优化种植顺序 | 模型预估省0.7秒，C#四seed均值16.09秒对原版15.93秒 | 固定权重与原版扣费有出入 | `.codex/tests/cactus-sparse/opt_order.py` |
| 重种换编号 | 未成熟重种编号不变；成熟重种每次约1.13秒 | `Cactus.OnFullyGrown` 才清除地块缓存；试验所需的成熟时间远高于一次相邻交换 | `.codex/tests/cactus-sparse/probe_reroll.py` |

## 历史正式版本演进

下表按首次提交日期排列，归档包含当时源码。完整轮注释保留原口径；仅有文件名时间而未注明类别的早期记录写为“版本注记”，不当作本机正式成绩。

| 日期 | 成绩（实机／模拟／版本注记） | 核心改动 | 归档代码 |
| --- | --- | --- | --- |
| 2026-04-18 | 未记录 | 导入 TFWR_Simulator | [20260418_v01_5bf0cea6.py](../../references/leaderboard_history/lb_cactus_single/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | 未记录 | 初步更新部分打榜脚本 | [20260422_v02_aa7209f3.py](../../references/leaderboard_history/lb_cactus_single/20260422_v02_aa7209f3.py) |
| 2026-04-24 | 未记录 | 改进单机仙人掌成盘策略 | [20260424_v03_6e11b25c.py](../../references/leaderboard_history/lb_cactus_single/20260424_v03_6e11b25c.py) |
| 2026-05-01 | 未记录 | 测试榜单候选方向 | [20260501_v04_0235ef56.py](../../references/leaderboard_history/lb_cactus_single/20260501_v04_0235ef56.py) |
| 2026-05-31 | 版本注记 21.199s | 调整：收敛 leaderboard 脚本真源 | [20260531_v05_21.199s_0224fb21.py](../../references/leaderboard_history/lb_cactus_single/20260531_v05_21.199s_0224fb21.py) |
| 2026-10-29 | 0:20.308（2026-10-28，官方完整355轮，request179）。 | 单机仙人掌采用反对角线插入与成熟收口 | [20261029_v06_20.308s_7b994a31.py](../../references/leaderboard_history/lb_cactus_single/20261029_v06_20.308s_7b994a31.py) |
| 2026-10-30 | 0:20.056（2026-10-30，官方完整359轮，request216）。 | 单机仙人掌环绕选点完成20.056秒打榜 | [20261030_v07_20.056s_6f9000de.py](../../references/leaderboard_history/lb_cactus_single/20261030_v07_20.056s_6f9000de.py) |
| 2026-11-09 | 未取得（Morton顺序西南插入；本地完整目标已验证）。 | 迁入炸药差集推理与仙人掌局部巡航并记录结构筛选 | [20261109_v08_4f99c999.py](../../references/leaderboard_history/lb_cactus_single/20261109_v08_4f99c999.py) |
| 2026-11-09 | 实机 0:15.518（465 轮，request454）；C# 原版随机 0:15.501（480 轮，累计 7440.4 游戏秒）。 | 47／44 稀疏连通两轮，按西南前驱插入排序，末株后等 1 秒。 | [20261109_v09_15.518s_bb379e4b.py](../../references/leaderboard_history/lb_cactus_single/20261109_v09_15.518s_bb379e4b.py) |

47／44 版另外三 seed 完整轮分别为 16.52404563、15.78297141、15.50033604 秒，均值 15.93578436 秒。2026-11-13 以源码 SHA256 `e8027520c65b561ec4e16d4cf015c63871ba5673c9114f8f9230f98f8f18125c` 为基线，用 seed 0、1、123 对账两种固定代码展开。

| 本地版本 | seed 0 游戏秒 | seed 1 游戏秒 | seed 123 游戏秒 | 均值游戏秒 | 每轮省 tick |
| --- | ---: | ---: | ---: | ---: | ---: |
| 冻结原版 | 15.90132600 | 16.52404563 | 15.78675744 | 16.07070969 | 0 |
| 展开两批，消除轮次分支 | 15.87103776 | 16.49375739 | 15.75646920 | 16.04042145 | 184 |
| 另展开固定坐标，删除无引用布局表 | 15.84009108 | 16.46281071 | 15.72552252 | 16.00947477 | 372 |

展开版的物理动作以及非时间观测的顺序、参数和返回值均与原版一致。原版 seed 1 的成熟轮询占解释器费用 11,890／17,724 tick。原型、轨迹及逐项费用核对在 `.codex/tests/tick-optimizer-cactus-20261113/`。
## 下一步优化方向

- 优先减少混合分量之间的通勤。46／45 干种版离线平均移动 156.48 步、交换 61.04 次，残余成熟等待接近零。先用同 seed 核对按当前落点挑下一处逆序，计入运行时查找和短路收益。
- 初始逆序边数用于估计修复压力。独立均匀抽取 0–9 时，单边逆序概率为 0.45，一次交换可同时修好多条边。历史原生归档中，成功 `swap` 和 `move` 都扣 200 tick（约 0.032922 秒）。
- 世界固定 8×8。满田一收虽可得到 `32×64² = 131072`，历史完整轮花 21.12 秒。后续若比较少播一轮，先核对增加的邻边、交换和移动能否抵消省下的动作。

新方向按[共用策略选择流程](README.md#策略选择与淘汰)记录机制、预算、置信度和停止条件；新结果写回本页及研究状态JSON。
