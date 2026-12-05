# 地下重置（`lb_fastest_underground_reset`）

## 当前策略与成绩

当前版保留 `u9g@fa01a2a` 地表前缀与完整矿业采购链。四机交接后在 8×8、Mazes 1 筹 32,000 金买八机。铁和石英各由两支四机队分列勘探，探费按队分配，汇合后才清场。石英保留同井复采。煤按列，蘑菇和扫雷按矩形分区，竹子的行界和种子预算共用同一套分配。末段仍用 Mining 8、Dynamite 4、Mushrooms 3、Bamboo 4 和 12×12 盘面，支付 20,000 炸药和 200,000 竹子。 [执行脚本](../../scripts/leaderboard/lb_fastest_underground_reset.py) · [公开快照](../../references/leaderboards/status_snapshot.md)

2026-12-06 原版地下重置场景 `game_leaderboard_random` **12/12 轮完成**，累计 **21,829.890 游戏秒**，均值 **30:19.157**，比 `e2dba82` 快 **68.094 秒**。SD 73.637 秒，95% CI **[29:32.371, 31:05.944]**，范围 **28:43.637–32:38.051**。三批各四轮，有效批次墙钟合计 438.970 秒，0 失败、0 警告、0 丢输出。原生语法通过，AST 96,575。回执见 `.codex/tmp/underground-wave16a/random-accept.json`。

2026-11-25 请求 `575` 的 4 轮完整统计均值为 **36:43.926（#4）**，是快照中的账号实机成绩。 [进度总表](leaderboard_progress.md)

### 四机与八机固定种子对照

种子 1–4 的完整对照均为 4/4 完赛，零失败、零警告、零丢输出。表内阶段为累计时间，断电为地下补电与采集打点推算的区间。四机基线阶段使用独立打点版，完赛时间使用关闭打点的正式源。

| 路线与地下机数 | 四机交接→购机后 | Iron 4 | Quartz 3 | Mushrooms 1 | Dynamite 4 | 20,000 炸药 | 完赛均值 | 断电（秒） |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `e2dba82` 四机 | 10:47.325 | 17:36.195 | 21:09.763 | 22:32.498 | 25:52.768 | 29:42.115 | 30:44.002 | 0–26.50 |
| 8×8／Mazes 1 买八机，地下四机 | 10:47.073→12:40.835 | 19:55.263 | 23:16.128 | 24:40.075 | 28:39.578 | 32:54.493 | 34:16.328 | 0–104.58 |
| 8×8／Mazes 1 买八机，地下八机 | 10:45.708→12:39.865 | 17:28.413 | 20:10.100 | 21:28.410 | 25:09.713 | 29:27.860 | 30:30.958 | 0.02–43.35 |
| 12×12／Mazes 3 买八机，地下四机 | 10:47.073→14:53.428 | 24:01.613 | 27:36.708 | 29:08.440 | 32:11.288 | 35:53.295 | 36:55.784 | 0.04–52.01 |
| 12×12／Mazes 3 买八机，地下八机 | 10:45.708→14:54.170 | 21:20.688 | 24:16.773 | 25:36.020 | 27:59.043 | 30:43.518 | 31:41.739 | 0–31.42 |

8×8 购机用时 113.763 秒，地下八机比同路线地下四机省 225.370 秒。12×12 购八机总计 246.355 秒，前置扩田 50.133 秒、扩田到 Mazes 3 为 168.973 秒、Mazes 3 到八机 27.215 秒。八机后增购十六机另需 63.470 秒，四个种子均付清。八机相对原版的净收益较小，十六机仅验证到付款。

关闭打点后，8×8 八机生产版在固定种子上均值 **30:26.103**，比四机省 **17.899 秒**，2/4 更快，配对节省的 95% CI 为 [−69.615, 105.412] 秒，墙钟 144.383 秒。阶段与配对回执见 `.codex/tmp/underground-wave16a/{screen-summary,pairs}.json`。

### 四机版与地表移植版的阶段对账

同一 C# 构建、种子 1–4，`72793f4` 均值 31:12.975，`e2dba82` 为 30:44.002。4/4 更快，分别省 16.735、39.859、51.105、8.194 秒，均省 28.973 秒，配对 95% CI 为 [−2.717, 60.663] 秒。`e2dba82` 四轮均完成，零警告，批次墙钟 112.197 秒。下表使用独立打点版本。

| 里程碑 | 目标 | 旧版种子 1–4 | 打点版种子 1–4 |
| --- | ---: | ---: | ---: |
| 开浅井 | 3:30 | — | — |
| Expand 4、首电、Speed 4 | 6:45 | — | — |
| 四机 | 9:45（含 Mining 4） | 10:04.122 | 10:07.658 |
| Mining 4 | 9:45 | 12:34.045 | 12:38.908 |
| Mining 5、Quartz 1、Mushrooms 1 | 13:15 | 22:41.165 | 22:33.063 |
| Dynamite 1 付款 | 15:15（已连清两盘） | 25:27.060 | 25:19.453 |
| 12×12，Dynamite ≥3，Bamboo 4 | 17:45 | 26:39.548 | 26:25.880 |
| 20,000 净炸药 | 20:40 | 30:15.755 | 29:42.805 |
| 200,000 竹子并付款 | 21:45 | 31:12.975 | 30:45.188 |

精简地表实验在种子 1 于 6:50.760 开浅井，10:30.930 集齐 Expand 4、首电、Speed 4 和浅层稻米，15:10.010 开四机，随后卡在地下转地表的南瓜供应。采用版保留成熟地表路线，这两个早期节点没有独立打点。回执见 `.codex/tmp/underground-wave13b/{base,locked-pair,v14,v4}.json`。

### Dynamite 1 同片续盘

独立 8×8 实验在种子 1 于 25:02.080 付款。第一盘前为补电、建场及找层重开清过场，以下清场累计从进扫雷场起算。两盘之间保持地层，第二盘用首盘净产出的库存付下探弹耗。

| 种子 1 | 完成时刻 | 深度 | 手挖次数 / 硬度和 / 游戏秒 | 爆破弹耗 / 游戏秒 | 盘净增 / 盘后库存 | 场内累计清场 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 第一盘 | 27:52.310 | 54 | 54 / 86 / 7.56 | 0 / 0 | +106 / 106 | 2 |
| 第二盘 | 28:25.690 | 164 | 97 / 221 / 19.42 | 4 / 0.13 | +116 / 222 | 2 |

第二盘四发炸药共下探 12 层，结算毛增 120。种子 2–4 也都连续两盘，净增依次为 136＋148、106＋106、106＋162。该 Mining 6／Dynamite 3 路线只完成整榜 3/4，完整样本耗时 47:07.587–51:05.367。采用版沿用高等级筹资。回执见 `.codex/tmp/underground-wave13b/{pivot-trace,v8}.json`。

### 2026-12-04 地表前缀移植对照

种子 1–6 在当前 C# 构建下重跑，旧版 **34:58.305**，移植版 **32:06.178**，6/6 更快，平均省 **172.128 秒**，配对 95% CI **[21.921, 322.334] 秒**。两版墙钟分别为 24.168 和 143.042 秒。下表各行是从上一节点到本节点的独立耗时。最后一列为移植版原生随机样本。

| 阶段终点 | 旧版配对（秒） | 移植版配对（秒） | 配对节省（秒） | 移植版随机（秒） |
| --- | ---: | ---: | ---: | ---: |
| 8×8／四机／Poly1／F2 交接 | 864.788 | 645.355 | 219.433 | 642.852 |
| Mining 6 | 270.320 | 267.452 | 2.868 | 281.369 |
| Mining 8 | 528.772 | 537.685 | −8.913 | 526.365 |
| Dynamite 4 | 140.630 | 122.295 | 18.335 | 117.582 |
| Expand 6 | 32.820 | 32.242 | 0.578 | 32.493 |
| 终点筹资并付款 | 260.975 | 321.149 | −60.174 | 331.697 |

配对中，地表交接前省 3:39.433，交接后平均净耗时多 47.306 秒。终点筹资多出的约一分钟主要落在 20,000 炸药：从首次筹炸药到首次筹竹子的窗口由 199.915 秒变为 261.707 秒，竹子窗口由 61.052 秒变为 59.433 秒。旧、新均用同一地下筹资函数，阶段耗时仍受地表交接时的库存、供电及后续随机分支影响。配对原报告在 `.codex/tmp/u9g-wave8/underground-{base,pair}.json`。

移植版的原版游戏随机样本完成 12/12 轮，累计 23,188.299 游戏秒，均值 32:12.358，比 `5b9ac6d` 快 4:19.636。SD 67.875 秒，SE 19.594 秒，95% CI [31:29.233, 32:55.484]，范围 30:44.450–34:56.711，两批墙钟合计 284.034 秒。原生 AST 95,237，整批零失败、零丢输出，共 56 条物品短缺、12 条缺种提示。回执见 `.codex/tmp/u9g-wave8/underground-acceptance.json` 及 `underground-random-{1,2}.json`。

### 地下引擎沿革

2026-11-25 的 `5b9ac6d` 连续深探版本已随机验收 12/12 轮，累计 26,303.925 游戏秒，均值 36:31.994，SD 79.501 秒，95% CI ±50.513 秒，范围 35:07.073–39:27.300。它移除了空搜 8 次后的致命退出，把 `ur_d_open_ground` 的并发结算终态置于竞态错误之前，盘内异常时换盘继续；原失败种子 `1438323200` 通过。其旧地表前缀已压到约 865 秒，以下地下机制由当前版沿用。

   - **连续深探扫雷 + 差集推理 + 零下行风险猜格**：`ur_dynamite_stock` 满清后不再 `clear()` 回浅层，利用 `GetMineRatio(z)` 随深度由 `0.10→0.17` 爬升及 112 层硬度重置，自适应限深搜索（浅层 `covers < 224`，深层 `z <= -250` 放宽至 `covers < 420`），叠加两线索差集推理与低风险破局猜格，单盘 12×12 炸药收益由 `2,832` 升至 `4,512～5,568`，末段 20k 炸药由 `~470s` 压至 **`~180–210s`**（-260s+）。
   - **保桩浇水竹子**：迁入 `hover(1)` 齐根保桩三趟收割并利用积累水箱浇水，200k 竹子所需稻米储备由 `6,112` 骤降至 `~1,120`，末段稻米+竹子由 `~133s` 压至 **`~60s`**（-70s+），并省去昂贵的 `Rice 5`（2000 Block）。
   - **四机并行矿采与浅层找菇**：`ur_i_stock` 改为主机 `prospect_iron()` 命中后 4 机并行掘目标柱及邻柱；`ur_q_stock` 三角定位后 4 机并行掘邻柱且同片多矿脉续采；`ur_mushroom_stock` 限制浅层搜索（`covers < 112` 避开 300+ 层全田揭盖）；筹资按 `Quartz → Iron → Coal` 依赖倒序避免重复采煤；`Mushrooms 2` 时一次筹齐 7,600 金覆盖后续 `Mushrooms 3 + Dynamite 1`；`Ore_Boost 1` 前移至 `Quartz 3` 之前；稻米收割去除 `do_a_flip()` 改为浇水轮询。

以下为旧版 `4ee5f51` 的 2026-11-17 历史对照记录：

2026-11-17按原版零库存地下重置目标比较，固定模型与资源，每批60墙钟秒、最多4进程、7000单轮游戏秒、500万API／1亿解释器节点。先用`session.py`完成共同seed1..7且各累计超过18000游戏秒；随后预先固定扩样到seed1..21，保留全部失败：

| 版本／样本 | 完成轮数／累计游戏秒 | 均值／标准差／标准误（秒） | 结论 |
| --- | --- | --- | --- |
| 改前视频开局＋共用大迷宫，seed1..7 | 7/7／19178.968474 | 2739.852639／123.073052／46.517241 | 同条件效率对照 |
| 当前四机独立小迷宫，seed1..7 | 7/7／18319.854894 | 2617.122128／72.299581／27.326673 | 7/7更快，均省122.730511秒（4.48%）；配对标准误26.134003秒 |
| 改前版，扩到seed1..21 | 20/21，整组无效 | 不报成功均值 | seed8扫雷连续8次查层扑空，未解锁终点 |
| 当前版，扩到seed1..21 | 21/21／55056.439806 | 2621.735229／94.524108／20.626851 | 作为当前模拟时间 |

效率节省只引用共同7轮有效对照，不拿旧版21轮中成功的20轮重算均值。当前版21轮通过不代表消除了原有查层限次风险；稻米4级组合也在新增seed8遇到扫雷8次扑空，其整组时间已撤回。原始会话、扩样批次、预算、源／模型指纹与前后存档回执统一索引在`.codex/reset-under-combinations-20261117/results.json`。最终正式路径seed1复现2681.264675502秒，目标实际支付、仅剩主机，ty零错误零警告（38条hint）。模型使用本地seed，不能作为已上传成绩。

首seed首次解锁向日葵602.53秒，双机984.62、四机并进入地下链1073.27秒；Mining6 1320.70、Mining8 1900.20、Dynamite4 2071.28、Expand6 2122.94秒，最终2681.264676秒。Mining7的90 Quartz、Mining8的250 Mushroom与各产量等级都仍是可比较的投资。扫雷查层208对应Quartz解锁后的7块循环白名单[3,5]，维持8次扑空退出；最终付款前补电目标500、其他链1000。末Power0、Block10568、Rice4180、Quartz360、Dynamite2588，尚未最小化；逐盘维护供电的代表已对照，见淘汰表。

Special_Soils只加成种在对应地块上的作物：Loam对Carrot/Sunflower、Perlite对Bamboo/Tree/Bush/Cactus各2倍，须计挖土、整地和回程。Jump榜内禁用，爆破钻需12M Dynamite远超终点20k，仍排除该投资。历史request542首轮找层失败整场作废，request550完整均值3118.780秒才是已上传记录。

## 淘汰与未采用方案

| 尝试方案 | 实测／模拟表现 | 原因与适用范围 | 参考代码 |
| --- | --- | --- | --- |
| Wave 15A 首菇前减科技，首菇后不回补（A） | 54:55.836，4/4 完赛，双门槛 628.130／1432.707 秒 | 低矿产倍率拉长首菇后的采购 | `.codex/tmp/underground-wave15a/a_lean.json` |
| Wave 15A 首菇后回补 Ore Boost（B） | 50:07.934，4/4 完赛，双门槛 628.885／1332.750 秒 | 单补 Ore Boost 仍耗时 | `.codex/tmp/underground-wave15a/b_oreboost.json` |
| Wave 15A 首菇后回补 Quartz 2（C） | 51:32.559，4/4 完赛，双门槛 628.885／1184.017 秒 | 石英提产仍未收回降级损失 | `.codex/tmp/underground-wave15a/c_q2.json` |
| Wave 15A Mining 6、首菇后 Quartz 2（D） | 42:56.495，4/4 完赛，双门槛 628.077／909.500 秒 | 四包中最快，整轮仍比四机完整矿业链慢 732.493 秒 | `.codex/tmp/underground-wave15a/d_q2_m6.json` |
| Wave 15A 提前 Ore Boost，及叠加 Iron 3 上限 | 31:40.529／31:55.517，各 4/4 完赛 | 比同种子四机基线 30:44.002 多 56.527／71.515 秒 | `.codex/tmp/underground-wave15a/{boost_early,boost_early_i3}.json` |
| 提前 12×12 和 Mazes 3 后买八机 | 31:41.739，4/4 完赛 | D4 到 20,000 炸药缩到 164.475 秒，整轮采购仍比 8×8 八机路线贵 | `.codex/tmp/underground-wave16a/m2_parallel.json` |
| Mining 5 后直付 Dynamite 1，8×8 先连盘 | 种子 1–4 连清两盘，后续都卡在补南瓜 | 低科技路线的地表交接缺少有效供料，D1 自举只验证到连续第二盘 | `.codex/tmp/underground-wave13b/hybrid.json` |
| Mining 6／Dynamite 3，先 8×8 连盘再扩田 | 3/4 整轮完成，种子 3 到游戏时间上限 | 低采矿等级与低炸药产出的组合拉长后半程 | `.codex/tmp/underground-wave13b/v8.json` |
| Mining 7／Dynamite 3 与中档铁、石英 | 4/4，均值 38:21.965，比同种子基线慢 428.990 秒 | 省下的采购费用被末段产出损失抵消 | `.codex/tmp/underground-wave13b/v9.json` |
| Mining 7／Dynamite 4 加普通爆破 | 4/4，均值 31:54.799，慢 41.824 秒 | 组合整轮回退，保留 Mining 8 | `.codex/tmp/underground-wave13b/v10.json` |
| 提前筹 200 石英和整批 830 蘑菇，另减一次勘探 | 4/4，均值 32:03.428，慢 50.453 秒 | 提前采购的组合未回本 | `.codex/tmp/underground-wave13b/v11.json` |
| 提前 12×12，Mining 8／Iron 3／Quartz 2／Dynamite 4 | 4/4，均值 38:06.251，慢 413.276 秒 | 扩田采购和低档矿物产量拖慢整链 | `.codex/tmp/underground-wave13b/v12.json` |
| 带方向参数调用 `dig` | 游戏 API 返回 `error_expected_no_args` | 最终用无参手挖或普通爆破 | `.codex/tmp/underground-wave13b/v7.json` |
| 早12格＋八机，其余原包 | 3轮均2863.553615秒，对同批2724.105314秒，慢139.448秒；单seed1却更快 | 32000Gold投资未回本；不能把单轮优势当采用依据 | 从`8e6be61`重建：将Pumpkins3/Expand6移到矿物链前，再插Megafarm3；原资源筹资函数不变 |
| 八机提前16格＋Carrots4/Pumpkins4 | seed1完整3226.182146秒；低M6/D3/B3代表3367.906231秒 | 新供料／扩田投资超过末段少跑扫雷盘的收益；关闭所测组合，不调参数挽救 | 从`8e6be61`重建：链前P3/E6/Megafarm3/C4/P4/E7；低包再将Mining/Mushrooms/Dynamite/Bamboo上限改6/2/3/3 |
| 双机＋早12格＋M6/D3/B3 | seed1完整4746.822837秒 | 少8000Gold不能抵偿大幅降低的供料和扫雷吞吐 | 以上低包去Megafarm3，并省前缀`ur_s_next_megafarm`；保留供电 |
| 提前矿脉强化＋Quartz4 | 3轮均2756.718259秒，慢32.612945秒；八机组合seed1 2799.536869秒 | 多800Iron投资没有稳定回收；只排除对应顺序 | 从`8e6be61`将Quartz3改先Q1→Ore_Boost1→Q4；八机版叠加早12/8机 |
| 早12格／八机／Mazes2／Poly2 | seed1实际2947.285501秒，慢134.812秒 | D1真实筹10000Bone并付伴生2，但筹资、补电和后续采矿使整轮更慢；不否定其他高伴生时点 | [实际付款的Poly2组合](../../references/leaderboard_history/lb_fastest_underground_reset/20261117_rejected_early12_eight_poly2_maze2.py) |
| 八机12格＋Quartz4/Dynamite5 | 3轮均2922.254685秒，慢198.149371秒 | 额外800Iron与800Quartz未回收，不能仅看末段盘数减半 | 早12/八机版在M8后买Q4，Dynamite目标级改5 |
| 联合预备后续7600Gold的Weird，买Trees3/Carrots4/Watering4 | 七轮均2700.565122秒，对同批基线2739.852639秒；只比八机小宫版2693.732687秒更慢 | 相对八机小宫没有新增收益，且只4/7快于原基线，不替换已采用四机版 | 八机小宫首次筹32000Gold时额外预备后续金币Weird及派机开销；先T3，再C4/W4，实际付款 |
| 八机购买时点移到M6后 | 七轮均2693.129490秒，只有5/7快于原基线；只省46.723秒，配对标准误48.283秒 | 不足以替代四机小宫；提前八机、延后扩田的另一代表seed6未解锁，整场无效 | 当前`ur_route_gold`加早P3/E6/Megafarm3；将其中P3/E6或全部移到M6后，宫数限定在地图容量内 |
| 四机小宫＋Rice4 | 前7轮均2587.129552秒，扩样21轮有seed8扫雷8次扑空，整组无效 | 必须保留失败；不能把43:07当可用成绩，也不能说是缺米造成 | [稻米4级失败组合](../../references/leaderboard_history/lb_fastest_underground_reset/20261117_rejected_small_maze_rice4_seed8_failure.py) |
| 四机小宫，逐盘低电时补到500 | 七轮均2613.115326秒，对四机小宫2617.122128秒只省4.007秒，配对标准误13.263秒 | 补电与随机盘变化未给出可区分收益，继续保留采用版 | 当前源`ur_dynamite_stock`每盘开始若Power<100则真实`ur_power_stock(500)`；R4/M7叠加代表seed1为2770.828130秒 |
| Ore_Boost2、Jump、12M炸药爆破钻 | 机制／成本直接排除，不模拟不可能代表 | Ore_Boost最高1级；Jump榜内禁用；钻头费远超终点2万炸药 | 原版UnlockSO、API与榜内规则 |
| 只加胡萝卜一田预备与提前供电 | 7200秒会话3轮均3057.933735秒，对同批2991.607495秒 | 首seed四机前缀1424.16秒虽比1483.03早，整轮反慢66.326秒；不采用，不能否定视频固定布局与路径 | [前缀候选](../../references/leaderboard_history/lb_fastest_underground_reset/20261116_rejected_carrot_forecast_prefix.py) |
| 轻量Mining6/D3/B3或M7/D3/B4 | 完整3941.048～4334.263秒及4002.216秒 | 少科技费没有抵消慢矿采、蘑菇与更多扫雷盘 | [20261111_rejected_sim_72m14.263s_package_m6_d3_b3_funded.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261111_rejected_sim_72m14.263s_package_m6_d3_b3_funded.py) |
| Mining7/D4/B4及中档矿物等级 | 合并供料三seed3309.435秒；Iron4/Quartz2首seed3249.595秒 | 少90石英或低一级增产的整条成本仍高于当时3182.025秒 | [20261111_rejected_sim_54m09.595s_balanced_ore_i4_q2.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261111_rejected_sim_54m09.595s_balanced_ore_i4_q2.py) |
| 单机早下地、藏宝图筹Gold后买机 | 首双机2068.51秒，完整4783.336秒；旧早下地7000秒未完成 | 较短地上前缀被串行矿采和筹Gold回吐，只关闭所测组合 | [20261111_rejected_sim_79m43.336s_minimal_treasure_light_ore_complete.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261111_rejected_sim_79m43.336s_minimal_treasure_light_ore_complete.py) |
| 无电感染先四机/不买伴生 | 完整3644.515/3750.546秒 | 缺电且推迟提速/增产，四机1619.88秒仍晚，不能否定有电早并行 | [20261111_rejected_infected_lean.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261111_rejected_infected_lean.py) |
| 独占列并行采铁、额外备煤 | 采铁代表3503.526秒；备煤共同八seed均3136.516秒 | 阶段备煤虽省约27.5秒，地形/供料及后续费用回吐 | [20261111_rejected_parallel_iron.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261111_rejected_parallel_iron.py) |
| 所有筹金小宫、蘑菇查层48/80 | 中期小宫三seed3024.479秒对3006.673秒；查层八seed3142.196/3075.309秒 | 单项均未改善；部分组合有失败seed，不能删坏样本报均值 | [20261112_rejected_followup_under-seg80.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261112_rejected_followup_under-seg80.py) |
| Rice6/Bamboo5及米预留减半 | 八seed3072.353/3147.393秒；米减半组seed8找层失败 | 升级未回本、减少种子储备后完整组合未通过，保留联产时点账 | [20261112_rejected_followup_rice6-late.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261112_rejected_followup_rice6-late.py) |
| 全程减供电/末段仅300 | 前者途中断电，后者又补一整批 | 需区分前期工作量和末段余额；末段500才有同条件完整收益 | [20261112_rejected_followup_power-late300.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261112_rejected_followup_power-late300.py) |
| 常规蘑菇按片路线复用迁入 | 八seed3052.779018秒，对3034.092696秒，仅3/8更快 | 全科技局部收益不等于低科技整轮收益；只缓存或其他派发仍开放 | [20261112_rejected_followup_mushroom-route.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261112_rejected_followup_mushroom-route.py) |
| 竹子完整功能版迁入 | 末段20万组件三seed87.543秒，对现源63.877秒 | 500M重派收益不在该目标触发，筛种和升降增加成本 | [20261112_rejected_followup_bamboo-retained-stumps.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261112_rejected_followup_bamboo-retained-stumps.py) |
| 早Special_Soils、Treasure_Map3、Petrified_Pumpkins4 | 历史晚土组合六seed10172.228秒，其他代表更慢 | 局部2倍增产不足以抵偿整链投资/访问，历史结果不能套到当前路线 | [归档入口](../../references/leaderboard_history/lb_fastest_underground_reset/)（原记录未标独立源） |
| 稻米同田连续找Clay、三趟种收 | 2026-11-15共同seed1/2/3完整均3028.405526312秒，对父版2991.607494878秒，慢36.798秒 | 普通地层的深挖、成熟、塌方和供料全部计入；专用稻米榜的收益不能直接迁移，关闭这一实现 | [深挖模块](../../references/leaderboard_history/lb_fastest_underground_reset/20261115_rejected_reset_deep_rice.py)，原报告`under-rice-seed*.json` |
| 竹子每机单井闭环、首花及次花全筛 | 早期200目标seed1耗尽Rice、Bamboo0；仅末段启用仍在126605/200000时耗尽Rice | 旧6112米储备不能支付140株完整花节筛选；禁止补虚拟种子或将提前退出当完成 | [全筛模块](../../references/leaderboard_history/lb_fastest_underground_reset/20261115_rejected_reset_closed_bamboo_full.py)，原报告`under-bamboo[-late]-seed1.json` |
| 竹子闭环仅筛首花、保留竹桩 | 共同三seed完整均3045.906270510秒，对2991.607494878秒，慢54.299秒 | 能完成目标；省去二次筛选后整轮仍无改善，不替换现源 | [首花模块](../../references/leaderboard_history/lb_fastest_underground_reset/20261115_rejected_reset_closed_bamboo_first.py)，原报告`under-bamboo-first-seed*.json` |
| 后期供电复用四机分瓣生产、达标免收余档 | 共同三seed完整均3028.261093838秒，对2991.607494878秒，慢36.654秒 | 补电局部缩短但整轮未改善；真实Carrot、水、成熟及后续生产均计入，未实现统一时钟 | 从`5f34716`重建：`ur_s_parallel_solar_reserve(size,target=0)`每瓣前检查目标；`ur_power_stock`保留实际筹种和clear，后接该调用，替代原串行种收；原源`under-power/lb_fastest_underground_reset.py` |

本批原源、完整报告和指纹索引留`.codex/gemini-reset-maze-20261115/results.json`（原始材料已于 2026-11-17 清理）。稻米和竹子模块重建时分别复制为`deep_rice.py`、`closed_bamboo.py`，取`5f34716`入口，在末尾main之前静态导入`reset_rice_stock`或`reset_bamboo_stock`，以同名`ur_rice_stock`或`ur_bamboo_stock`返回其结果。末段竹子代表将原`ur_bamboo_stock`改名`ur_bamboo_stock_original`，新入口对goal<10000沿用原版，其余调用模块；`ur_need`的实际稻米预算保持不变。归档及原路径/SHA256映射见[manifest](../../references/leaderboard_history/manifest.json)。

2026-11-15这批完整比较均为原版零库存重置场景、同一seed、原目标，每例15墙钟秒，最多两进程；三个新整轮代表均正常完成、目标达成、状态完整、效率有效并回收全部工人。因初筛均值已退步，没有选择性扩seed或与旧八seed均值混比，也没有撤回八seed3026.821846秒的有效旧候选。这里只关闭已测的低科技组合，不否定同田、闭环或并行供电的全部构造。

## 历史正式版本演进

下表按首次提交日期排列，归档包含当时源码。完整轮注释保留原口径；仅有文件名时间而未注明类别的早期记录写为“版本注记”，不当作本机正式成绩。

| 日期 | 成绩（实机／模拟／版本注记） | 核心改动 | 归档代码 |
| --- | --- | --- | --- |
| 2026-11-06 | 31535.109秒（构建26462009，1轮官方完整统计；请求355）。 | 补齐其余十个地下榜的正式实机基线 | [20261106_v01_525m35.109s_87447cee.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261106_v01_525m35.109s_87447cee.py) |
| 2026-11-06 | 29133.641秒（构建26462009，1轮官方完整统计；请求366）。 | 地下重置提前准备补给科技与满级速度 | [20261106_v02_485m33.641s_5200e71b.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261106_v02_485m33.641s_5200e71b.py) |
| 2026-11-06 | 25147.408秒（构建26462009，1轮官方完整统计；请求371）。 | 地下重置支付资源升级Mining8缩短末段挖掘 | [20261106_v03_419m07.408s_05774719.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261106_v03_419m07.408s_05774719.py) |
| 2026-11-06 | 22699.482秒（构建26462009，1轮官方完整统计；请求391）。 | 地下重置提前投资煤铁产量并复用扫雷状态 | [20261106_v04_378m19.482s_34edeb18.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261106_v04_378m19.482s_34edeb18.py) |
| 2026-11-06 | 22108.401秒（构建26462009，1轮官方完整统计；请求394）。 | 地下重置用公开石英距离定位并全额计入勘探成本 | [20261106_v05_368m28.401s_95e81154.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261106_v05_368m28.401s_95e81154.py) |
| 2026-11-07 | 18140.125秒（构建26462009，1轮官方完整统计；请求401）。 | 地下重置通过付费勘探减少采铁开挖 | [20261107_v06_302m20.125s_f9c155a2.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261107_v06_302m20.125s_f9c155a2.py) |
| 2026-11-07 | 16670.354秒（构建26462009，1轮官方完整统计；请求404）。 | 地下重置扫雷按需清理覆盖层 | [20261107_v07_277m50.354s_5167e0ae.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261107_v07_277m50.354s_5167e0ae.py) |
| 2026-11-07 | 15440.645秒（构建26462009，1轮官方完整统计；请求411）。 | 地下重置在大田与Mining5后升级Coal3 | [20261107_v08_257m20.645s_20d5421c.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261107_v08_257m20.645s_20d5421c.py) |
| 2026-11-07 | 15255.250秒（构建26462009，1轮官方完整统计；请求415）。 | 地下重置用前置采矿库存升级Rice5 | [20261107_v09_254m15.250s_9d317937.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261107_v09_254m15.250s_9d317937.py) |
| 2026-11-07 | 13559.391秒（构建26462009，1轮官方完整统计；请求418）。 | 地下重置采完首段煤后重生 | [20261107_v10_225m59.391s_b4d62610.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261107_v10_225m59.391s_b4d62610.py) |
| 2026-11-08 | 11912.122秒（本地原目标三seed均值；当前供能与增量扫雷版本未实机验证）。 | 迁入地下功能与榜单的高效结构并固化模拟证据 | [20261108_v11_198m32.122s_feca66ac.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261108_v11_198m32.122s_feca66ac.py) |
| 2026-11-10 | 11067.625秒（本地原目标三seed均值；Dynamite3后Expand5版本未实机验证）。 | 地下Reset末段提前纳入Expand5 | [20261110_v12_184m27.625s_59c3edc1.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261110_v12_184m27.625s_59c3edc1.py) |
| 2026-11-11 | 54:39.570（2026-11-11官方完整3轮，request497）；C#原目标3seed均值3390.747秒。 | 地下重置打榜压缩至一小时以内 | [20261111_v13_54m39.570s_05212f0a.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261111_v13_54m39.570s_05212f0a.py) |
| 2026-11-11 | 未取得；C#原目标3seed均值3182.025秒（2026-11-11，当前策略未实机）。 | 调整双重置迷宫筹资与矿物投资路线 | [20261111_v14_53m02.025s_8ec59b43.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261111_v14_53m02.025s_8ec59b43.py) |
| 2026-11-12 | 未取得；C#原目标3seed均值3067.141秒（2026-11-12，当前策略未实机）。 | 重置榜按原料订单保留伴生产区 | [20261112_v15_51m07.141s_425a5024.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261112_v15_51m07.141s_425a5024.py) |
| 2026-11-12 | 未取得；C#原目标3seed均值3006.673秒（2026-11-12，当前策略未实机）。 | 迁入重置榜常驻采集与分区复用 | [20261112_v16_50m06.673s_5f25fe9a.py](../../references/leaderboard_history/lb_fastest_underground_reset/20261112_v16_50m06.673s_5f25fe9a.py) |
| 2026-11-16 | 改前7200秒会话3轮均2991.607495秒，非新实机 | 冻结旧固定前缀，作为视频混种与路径的共同对照 | [旧固定前缀](../../references/leaderboard_history/lb_fastest_underground_reset/20261116_v17_sim_49m51.607s_3973de2.py) |
| 2026-11-17 | 视频混种原3轮均2724.105314秒；本轮7轮2739.852639秒，新增seed8失败，21轮均值无效 | 作为小迷宫筹金改动的冻结对照，保留失败范围 | [8e6be61正式源](../../references/leaderboard_history/lb_fastest_underground_reset/20261117_v18_sim_45m24.105s_8e6be61.py) |
| 2026-11-17 | 实机 43:21.273（#4）；本地 seed1..21 均 43:41.735；2026-11-21 随机复测 19/20 失败（seed=1438323200） | 四机独立小迷宫筹金，仍含 `empty>=8` 与 `ur_d_open_ground` 竞态 | [4ee5f51正式源](../../references/leaderboard_history/lb_fastest_underground_reset/20261117_v19_sim_43m41.735s_4ee5f51.py) |
| 2026-11-25 | 实机 36:43.926（#4，4 轮，请求 575），随机模拟 36:31.994（12 轮） | 连续向下探测扫雷、保桩浇水采竹和四机矿采 | [执行版 5b9ac6d](../../references/leaderboard_history/lb_fastest_underground_reset/20261125_v20_sim_36m31.994s_5b9ac6d.py) |
| 2026-12-04 | 随机模拟 32:12.358（12/12），种子 1–6 配对省 172.128 秒 | 移植 `u9g@fa01a2a` 地表生产与四机筹金，接续地下科技链 | [执行版 72793f4](../../references/leaderboard_history/lb_fastest_underground_reset/20261204_v21_sim_32m12.358s_72793f4.py) |
| 2026-12-05 | 随机模拟 31:27.252（12/12），种子 1–4 配对省 28.973 秒 | 同井续采石英，按硬度和层位爆破下探 | [执行版 e2dba82](../../references/leaderboard_history/lb_fastest_underground_reset/20261205_v22_sim_31m27.252s_e2dba82.py) |
| 2026-12-06 | 随机模拟 30:19.157（12/12），种子 1–4 配对省 17.899 秒 | 8×8 买八机，双队矿采，末段按实际机数分区 | [当前执行脚本](../../scripts/leaderboard/lb_fastest_underground_reset.py) |

### 2026-11-25 新增淘汰与对照记录

| 尝试方案 | 实测／模拟表现 | 原因与适用范围 | 重建依据 |
| --- | --- | --- | --- |
| 跳过 `Ore_Boost 1`（`ur_v3b`） | seed1..6 均 `36:28.018`（比保留 `Ore_Boost 1` 的 `35:27.359` 慢 **+60.7s**，6/6 更慢） | `Ore_Boost 1` 对后续 400+ 石英与铁矿提速远超自身成本，保留并前移至 `Quartz 3` 前 | `.codex/tests/reset/build_ur_v3.py` |
| 4 机分 2 列带各自 `prospect_iron()`（`ur_v1`） | 400 铁耗 ~147s 且反复重采 96 煤；4 机全沟网（`trench48/64`）耗 142s/192s | 窄带内勘探越界浪费煤；改为主机勘探+命中后 4 机掘相邻柱仅 **51.7s** | `.codex/tests/reset/probe_iron.py` |
| 连续扫雷不限单次跨层上限（`covers < 700`，`ur_v2`） vs 全局短上限（`covers < 256`，`ur_v3a`） | `covers < 700` 遇 678 层空洞耗时 ~100s；`covers < 256` 频繁清掉 `-430` 深层 | 改为浅层 `224` / 深层（`z <= -250`）`420` 自适应上限（`ur_v4` seed1..6 `35:10.521`） | `.codex/tests/reset/build_ur_v4.py` |

## 下一步优化方向

- 8×8 八机版从地下交接到首菇平均 528.545 秒，四机版为 705.173 秒。下一轮优先缩短四机到八机的筹金与供电成本，并单独拆查 D4 至 20,000 炸药的 258.148 秒。十六机路线须覆盖 63.470 秒的增购时间，再比较完整下游收益。
