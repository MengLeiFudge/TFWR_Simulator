# 恐龙（`lb_dinosaur`）

## 当前策略与成绩

2026-12-05 的 C# 游戏随机验收均值为 **9:10.128**，比上版 **9:12.453** 少 **2.325 秒**。账号现有实机记录为请求 `581` 的 **10:57.023**，11 轮完整统计，现实用时 333.2 秒。现行脚本尚未实机打榜。[现行脚本](../../scripts/leaderboard/lb_dinosaur.py) · [进度总表](leaderboard_progress.md) · [公开快照](../../references/leaderboards/status_snapshot.md)

前段查离线方向表，在交错网格内追果。第 470 果开始用格点方向表将身体并入梳形环，随后根据目标选择最多 12 行的完整覆盖路径。整段位于头尾之间的前向空弧时才换路径。生成器预接分带末尾的转向，并为 1～32 步生成展开的 `move` 序列。分带内有苹果时仍在离开苹果前测量下一颗。最后离开第 1023 颗苹果并换帽结算。[生成器](../../local_simulator/optimizer/dinosaur_gen.py) · [母版](../../scripts/templates/leaderboard/lb_dinosaur.py) · [配方](../../scripts/templates/leaderboard/lb_dinosaur.codegen.json)

| C# 固定种子 1～20 | 满盘 | 平均游戏秒 | 墙钟秒 |
| --- | ---: | ---: | ---: |
| v16 | 20/20 | 548.323 | 54.88 |
| 直段展开与并环方向表 | 20/20 | **543.099** | 54.89 |

20 个种子全部提速，候选减去 v16 的配对均值为 **−5.224 秒**，95% CI 为 **[−5.350, −5.099] 秒**。两组均为零失败、零警告、零丢输出。[配对报告](../../.codex/tmp/dino-wave13c/pairs.json)

正式生成版以 Windows 队列提供的 5 路并行自动抽样，14/14 轮达到 **33,488,928 Bone**，累计 **7,701.793 游戏秒**，`valid: true`，零失败、零警告、零丢输出。均值 **550.128 秒**，标准差 **11.671 秒**，95% 自适应置信区间为 **[538.790, 561.467] 秒**，样本范围 **531.397～569.610 秒**。报告墙钟 **47.59 秒**，首次累计超过 7,200 游戏秒用时 47.606 秒。验收后写回完整轮时间注释并重新生成，最终原生 AST 为 **7,113** 节点。[随机报告](../../.codex/tmp/dino-wave13c/random-accept.json) · [抽样时源码](../../.codex/tmp/dino-wave13c/random-accept-source.py) · [原生节点计数](../../.codex/tmp/dino-wave13c/official-ast.jsonl)

## 淘汰与未采用方案

| 尝试方案 | 实测／模拟表现 | 原因与适用范围 | 参考代码 |
| --- | --- | --- | --- |
| 350 果稀疏局部改环（Wave 13C） | 离线 20 种子，多缝相对单缝少 1.898 秒移动，多 41.351 秒解释器开销 | 区间断接与查秩费用超过省下的移动费用 | [区间原型](../../.codex/tests/a-dino-r3/segments.template.py) · [350 果回执](../../.codex/tests/a-dino-r3/sparse-350-8g24-rejoin-ticks.json) |
| Comb／双走廊／四走廊／Hilbert 固定环与 O(1) 真尾秩捷径（Wave 15B） | 离线 528 组、10,560 条轨迹。最快的满盘组 20/20，平均 95,737 步，按 3t/步解释器预算估算 10:12.02 | 最快组合的纯移动已需 564.44 秒，超过 v16 整轮 552.453 秒，未达到 7:30 筛选线 | [筛选器](../../.codex/tests/a-dino-r4/screen_cycles.py) · [全部组合](../../.codex/tests/a-dino-r4/summary.csv) |
| 苹果事件 A* 与虚蛇复演 | Python 沙盒 4 个样本止于 59～66 果。仅 A* 插桩已折算 102～127 秒 | 逐格复演和增长出口检查仍在首次拒绝直达路径后陷入护尾停滞 | `.codex/tests/dinosaur-next/{undirected,astar_kernel}.py`，种子 1～4，512 节点搜索上限 |
| 16×16 动态生成树 | Python 沙盒配对换边和带生成树证书的直达搜索均 50/50 满盘，动作费分别为 766.896、604.371 秒 | 已接受的改写保留身体弧，目标不可嵌入闭环时仍需绕行。搜索费用进一步扩大差距 | `.codex/tests/dinosaur-next/{tree_exchange,tree_path}.py`，种子 1～50 |
| 双行 U 短切 | Python 沙盒 50/50 满盘，500～750 果从 28,306 增至 29,567 步 | 平均每轮跳过约 153 格次。目标落入缺口后要等真尾释放，绕行抵消收益 | `.codex/tests/dinosaur-next/gap_u.py`，种子 1～50，16 格缺口、850 果停切 |
| 紧凑方向表 | 原版语法通过，固定种子六轮均值 552.614 秒，比大表多 2.049 秒 | 体积 121,623 字节。相对坐标查表及压缩分带反查会增加执行费用，保留为加载验证的备选 | `.codex/tests/dinosaur-next/compact_source.py` 基于冻结的 `candidate_v2_policy.py` 重建 |
| 多机同时戴恐龙帽/其他机铺作物约束苹果 | 机制不成立 | 第二顶有效帽报错；普通作物不排除苹果，改变同高连通区可能移除苹果 | 机制判定，无候选代码 |
| 两轮750或近满尾重开 | 两轮代表1564.522秒；旧256→769尾阶段477.347秒 | 平方收益损失和重复启动过重，主要费用发生在中段，免费末尾也不能补齐差距 | [20261108_rejected_partial_v1.py](../../references/leaderboard_history/lb_dinosaur/20261108_rejected_partial_v1.py) |
| 直段逐果更新目标 | 完整932.927998秒，对旧775.380425秒 | 少移动未覆盖解释器约309.406秒；未兑现原预算 | [20261108_rejected_event_segments_v1.py](../../references/leaderboard_history/lb_dinosaur/20261108_rejected_event_segments_v1.py) |
| 吃果立即结束后段直列、横向入场 | 前者800秒仍未结算；后者43.126秒仅11552 Bone | 身体/自由区没有持续恢复保证，局部move合法不能证明整轮 | [20261109_rejected_adaptive_fill_v1.py](../../references/leaderboard_history/lb_dinosaur/20261109_rejected_adaptive_fill_v1.py) |
| 固定行蛇形回路接入 | 71.377秒仅4608 Bone；干净起步66.940秒仅288 Bone | 闭环接入与当前身体冲突，不是有效完成时间 | [20261110_rejected_row_cycle.py](../../references/leaderboard_history/lb_dinosaur/20261110_rejected_row_cycle.py) |
| 动态安全Hamilton换边 | 121.675秒组件仅4果，父同窗52果 | 维护回路和搜索太贵，安全不等于快 | [20261030_rejected_dynamic_cycle.py](../../references/leaderboard_history/lb_dinosaur/20261030_rejected_dynamic_cycle.py) |
| 仅改真实半盘计数 | 完整778.249秒，对旧775.380秒 | 该seed观察计数与真实尾长一致，额外统计未带来路线收益 | [20261108_rejected_actual_half_v1.py](../../references/leaderboard_history/lb_dinosaur/20261108_rejected_actual_half_v1.py) |
| 递归追果延后到3/4盘 | seed1完整866.18325213秒、33488928 Bone，对同条件684.08607339秒 | 到切换点已794.37秒；原递归恢复费用上升，不能仅延后阈值 | 从Git `0102d33:scripts/leaderboard/lb_dinosaur.py`把 `turn_point = A // 2` 改为 `A * 3 // 4` 可重建 |
| 真实尾事件表＋后段向北短切 | seed1到1200.05秒仅697实体，换帽结算15545888 Bone；补跑原路线到15墙钟秒仍未达目标 | 包含1024步身体整形、真实尾跳跃和64格余量；1498次短切未兑现完整周期，不计模拟成绩 | [20261116_rejected_tail_shortcuts.py](../../references/leaderboard_history/lb_dinosaur/20261116_rejected_tail_shortcuts.py) |
| 交错网格 v3（整行展开，未合并前段连续直行） | seed 1～12 均满盘。v3 均值 661.981 秒，v4 652.732 秒 | v4 在 11/12 个配对种子上更快，平均节省 9.248 秒，配对标准误 3.592 秒。seed 5 的 v4 慢 28.719 秒 | `.codex/tmp/leaderboard-closeout/dinosaur-v{3,4}-seeds*.json` 与两份 seed 1～3 报告 |
| 交错网格分别追到 400 或 680 果后接原梳形环 | seed 1～3 各全部满盘，分别为 661.948、725.023 秒，对照 645.147 秒。每批现实用时 13.19、14.05、14.47 秒 | 两种交接点在这组三轮都未见收益；继续追到 680 果会使恢复阶段更晚开始，也未引入新的中后段走位 | 从 `3f31df0` 母版仅改 `switch_L` 并重新生成 |
| 梳形环按真实蛇尾缺口短切（任意无果梳齿／只切下一行的目标） | 两组 seed 1～3 均未满盘，批次现实用时 18.40、24.50 秒。任意短切的 seed 1 补诊断至 1100 游戏秒，已走约 17 万步，仅累积 834 节，现实用时 18.29 秒 | 局部前跳会在蛇身环序里留空，后续果实仍可刷到空洞里；首版已耗时超过基线整轮，优先缩短较多果实的平均路程而非增加短切次数 | `.codex/tmp/dinosaur-shortcuts/{shortcut,near-target}.template.py`、对应 `*-screen.json` 及 `shortcut-raw.json` |
| 后半盘对完整空矩形切换横向／纵向走位 | seed 1～3 均满盘。启用换向 683.748 秒，禁用同代码的换向 685.123 秒，正式基线 645.147 秒。三批分别用时 16.08、15.68、14.47 现实秒 | 整块覆盖避免留下空洞。每段检查苹果与尾部位置的成本大于本组换向的 1.375 秒收益 | `.codex/tests/dinosaur-shortcuts/build_rectangles.py`，报告 `.codex/tmp/dinosaur-shortcuts/rectangle*-screen.json` |

## 历史正式版本演进

下表按首次提交日期排列，归档包含当时源码。完整轮注释保留原口径；仅有文件名时间而未注明类别的早期记录写为“版本注记”，不当作本机正式成绩。

| 日期 | 成绩（实机／模拟／版本注记） | 核心改动 | 归档代码 |
| --- | --- | --- | --- |
| 2026-04-18 | 未记录 | 导入 TFWR_Simulator | [20260418_v01_5bf0cea6.py](../../references/leaderboard_history/lb_dinosaur/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | 未记录 | 初步更新部分打榜脚本 | [20260422_v02_aa7209f3.py](../../references/leaderboard_history/lb_dinosaur/20260422_v02_aa7209f3.py) |
| 2026-04-24 | 未记录 | 杂项：整理打榜策略脚本与迭代规则 | [20260424_v03_8deede45.py](../../references/leaderboard_history/lb_dinosaur/20260424_v03_8deede45.py) |
| 2026-04-25 | 未记录 | 迁入恐龙榜外部候选 | [20260425_v04_e295d1d9.py](../../references/leaderboard_history/lb_dinosaur/20260425_v04_e295d1d9.py) |
| 2026-05-31 | 版本注记 15m26.484s | 调整：收敛 leaderboard 脚本真源 | [20260531_v05_15m26.484s_0224fb21.py](../../references/leaderboard_history/lb_dinosaur/20260531_v05_15m26.484s_0224fb21.py) |
| 2026-06-09 | 版本注记 15m26.484s | 减少恐龙非目标格测量 | [20260609_v06_15m26.484s_4a0dfea6.py](../../references/leaderboard_history/lb_dinosaur/20260609_v06_15m26.484s_4a0dfea6.py) |
| 2026-06-09 | 版本注记 15m26.484s | 减少恐龙坐标回读 | [20260609_v07_15m26.484s_075dbef9.py](../../references/leaderboard_history/lb_dinosaur/20260609_v07_15m26.484s_075dbef9.py) |
| 2026-06-09 | 版本注记 15m26.484s | 压缩恐龙移动热路径 | [20260609_v08_15m26.484s_b7c81abc.py](../../references/leaderboard_history/lb_dinosaur/20260609_v08_15m26.484s_b7c81abc.py) |
| 2026-07-23 | 版本注记 15m26.484s | 恐龙榜算法更新 | [20260723_v09_15m26.484s_55514a27.py](../../references/leaderboard_history/lb_dinosaur/20260723_v09_15m26.484s_55514a27.py) |
| 2026-10-27 | 14:46.835（官方完整统计9轮）；本地seed1 902.299838秒，短时2轮872.558秒。 | 恐龙失败清理并完成官方打榜 | [20261027_v10_14m46.835s_9be4f1ce.py](../../references/leaderboard_history/lb_dinosaur/20261027_v10_14m46.835s_9be4f1ce.py) |
| 2026-10-29 | 13:38.714（官方完整9轮，request159）；本地三seed819.568663秒，短时2轮811.857秒。 | 采用恐龙边界绕行与后期填隙策略 | [20261029_v11_13m38.714s_0876dded.py](../../references/leaderboard_history/lb_dinosaur/20261029_v11_13m38.714s_0876dded.py) |
| 2026-10-30 | 13:20.066（2026-10-30，官方完整9轮，request226）；十果追果后西列整形交接。 | 恐龙短蛇追果与西列整形完成正式打榜 | [20261030_v12_13m20.066s_f66370a4.py](../../references/leaderboard_history/lb_dinosaur/20261030_v12_13m20.066s_f66370a4.py) |
| 2026-11-12 | 本版本尚未取得实机完整统计；仅有本地模拟对照。 | 迁入恐龙递归分区并提高骨头生产速率 | [20261112_v13_13bcd149.py](../../references/leaderboard_history/lb_dinosaur/20261112_v13_13bcd149.py) |
| 2026-11-12 | 同模型固定 seed 1、2 完成于 684.086／704.019 秒，seed 3 到 API 调用上限 | 递归矩形追果和后半盘固定回路 | [旧存档同版 ead31f5](../../references/leaderboard_history/lb_dinosaur/20261112_v14_ead31f5.py) |
| 2026-11-26 | 实机 10:57.023（11 轮，请求 581），模拟 10:37.741 | 交错网格追果与梳形回路 | [v15 归档](../../references/leaderboard_history/lb_dinosaur/20261126_v15_10m37.741s_996beaf.py) |
| 2026-12-02 | 模拟 9:12.453（14 轮游戏随机） | 离线方向表与后段分带批处理 | [v16 归档](../../references/leaderboard_history/lb_dinosaur/20261202_v16_9m12.453s_9d7e489.py) |
| 2026-12-05 | 模拟 9:10.128（14 轮游戏随机） | 并环方向查表与分带直段展开 | [现行实现](../../scripts/leaderboard/lb_dinosaur.py) |

v16 的 470 果大表在固定种子 1～6 平均 550.565 秒，同组 v15 为 657.539 秒。游戏随机为 14/14 满盘，累计 7,734.345 游戏秒，标准差 12.058 秒，95% 自适应置信区间为 [540.739, 564.168] 秒，报告墙钟 50.02 秒。[v16 随机回执](../../.codex/tmp/dinosaur-next/accept-dinosaur.json)


v15 的随机验收为 12/12 满盘，累计 7,652.889 游戏秒，标准差 16.836 秒，95% 自适应置信区间半宽 17.498 秒。回执为 `.codex/tmp/leaderboard-closeout/dinosaur-release-random-{1..4}.json`。更早版本的固定 seed 1、2 为 684.086／704.019 秒，第三个 seed 触及 API 调用预算。同条件 v15 为 661.370／651.505／622.568 秒。更早版本曾有两次实机整场因其中一轮未完成而作废。

## 下一步优化方向

原版 `Workspace.Load` 按排行榜相同的 `Node.slots` 遍历计数。现行 7,113 节点，排行榜上限为 100,000。大表的 1,024 条方向字符串各占一个字面量节点，构造列表按 1,024t 计费，约 0.169 游戏秒。源码长度对 Unity 编辑器加载的影响待实机核对。[解析器及列表计费](../../local_simulator/headless/Native/Language.cs) · [排行榜节点上限](../../local_simulator/headless/Native/Execution.cs)

继续缩短 470 果之前绕过蛇身的路程和中段前向空弧的穿行。优先验证可嵌回完整闭环的路径改写。每组同时统计每果步数、改写费用和回环收尾。短切后的身体顺序依赖真实尾尖，活跃弧内的缺口本身仍是苹果候选格。

- 满速有电的单机每 tick 约 0.165 ms，理论上限约 6075 t/s。用动作费用、有效工时和移动轨迹拆分热点。源码见 `Native/Simulation.cs` 的 `ChangeExecutionSpeed` 与 `Native/Farm.cs` 的 `MaxSpeedFactor`。
- `Dinosaur.OnMove` 每吃一个苹果降低移动单价，整数截断后最低 33t。后半盘重点削减每果走过的格数，并验证修改后还能回到可填满的回路。
- `DinosaurHat.OnMove` 在预选的 `nextPos` 与刚离开的旧头格重合时会重抽。固定环每果距离应从实际样本求，均匀空格的单次抽样不能代替整段前瞻机制。蛇尾可进入标志属于各节，末段碰撞分析按实际更新时序处理。
- 正式资源榜的 `randomSnake` 使用 `BufferedCryptoRandom`，按 `TryChooseTarget` 从可选空格抽取。固定 seed 用于本地配对，正式策略只能根据当前苹果和蛇身走位。

新方向按[共用策略选择流程](README.md#策略选择与淘汰)记录机制、预算、置信度和停止条件；新结果写回本页及研究状态JSON。
