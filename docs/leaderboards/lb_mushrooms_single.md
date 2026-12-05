# 蘑菇·单机（`lb_mushrooms_single`）

## 当前策略与成绩

公开账号最高为 **5:24.838（#3）**，来自 2026-11-25 请求 567 的 23 轮官方统计。当前脚本的本地原生模拟均值为 **5:13.606**，距公开 #1 的 3:47.961 为 +37.6%。[当前脚本](../../scripts/leaderboard/lb_mushrooms_single.py) · [进度总表](leaderboard_progress.md) · [公开快照](../../references/leaderboards/status_snapshot.md)

- 主机在 `(0,0)` 探测覆盖层和高度，接受 5 层与 6 层场。沿 28 个行走格只在三条脊线的 24 个位置揭盖，四个桥接格由相邻挖掘露出。两条外侧脊线遇到可向上一格直推的同色顶块就顺路配对，再按需揭开侧面。
- 匹配阶段保留原地直推、相邻反推、两步过桥、汇合和就绪边栈。顶色用 `measure()` 读取，邻接、揭盖读格和移动路线用静态表。剩余块数降到 96 或连续蓄色用尽时换场。

2026-12-05 原生验收使用构建 `26732695`、原版排行榜初始条件和 30,000 蘑菇目标。

| 验收 | 结果 |
| --- | --- |
| 固定种子 1–12 | 基线 323.164s，候选 316.236s，9/12 轮提速，配对均差 −6.929s，95% 区间 [−11.730, −2.128]s。两侧墙钟分别 1.40s 和 1.33s。 |
| 原版游戏随机 | 23/23 轮，累计 7,212.938 游戏秒，均值 313.606s，SD 8.036s，停采调整后 95% 区间 [307.310, 319.902]s，范围 300.878–336.203s。墙钟 1.83s。 |
| 正确性与语法 | 随机和配对均零失败、零警告、零丢输出。`--syntax-only` 通过，原生 AST 5,767 个节点。 |

逐轮回执在 `.codex/tmp/mushrooms-wave12b/` 的 `single-pair.json` 和 `single-random.json`。

## 淘汰与未采用方案

| 尝试方案 | 实测／模拟表现 | 原因与适用范围 | 参考代码 |
| --- | --- | --- | --- |
| 仅接受 6 层场（`H_MIN=6`）配本版表面场 | seed1-3 均 390.14 秒，对 `H_MIN=5` 373.77 秒（v2 口径） | 多米诺揭盖把单场揭盖压至 ~2.3 秒后，丢弃 5 层场的串行重掷成本高于 6 层多出的产量 | v2 消融验证（可由 `h_min=6` 重建） |
| 禁用异色堆叠（`max_idle=0`） | seed1-3 均 475.08 秒，对 `max_idle=10` 373.77 秒（v2 口径） | 无异色蓄色时中盘过早枯竭，换场次数从 39 暴增至 128 | v2 消融验证（可由 `max_idle=0` 重建） |
| 禁用本地过桥或 `d=1` 邻格前推 | 禁过桥 402.32 秒（+28.6s）；禁前推 324.71 秒对 318.33 秒（v5） | 8×8 环面上本地 1 步前推与 2 步过桥均显著减少跨盘移动与非匹配推送 | v2/v5 消融验证（可由参数重建） |
| `ready` 栈多槽前瞻（`PEEK_K=4/8`） | seed1-3 均 332.94 / 332.96 秒，对 `PEEK_K=0` 328.16 秒 | 额外弹出重插的解释器费用高于偶发减步收益 | v4 消融验证（可由参数重建） |
| 4 行加密脊线（`y=0,2,4,6`, 35 格）与隔格双挖 | 离线同口径 API 251.6s / 248.1s，对 28 格脊线 238.9s | 多挖 7+ 格的挖掘和失块成本超过初始多出的高度差边 | `.codex/tests/mushrooms/sim_lab4.py` 结论 |
| 覆盖厚度上限截断（`C_MAX=5/8`） | seed1-3 均 392.29 / 386.89 秒，对不截断 373.77 秒 | 多米诺揭盖使每场覆盖层仅在 `(0,0)` 挖一次，提前弃深场反而增加总重掷次数 | v2 消融验证（可由 `C_MAX` 重建） |
| 双源确定配对队列 | 完整909.809017秒，move10176/dig3373/push3192 | 每对5.43move/1.80dig/1.70push，未兑现2move/1dig预算 | [20261109_rejected_mushroom_pair_queue_v1.py](../../references/leaderboard_history/lb_mushrooms_single/20261109_rejected_mushroom_pair_queue_v1.py) |
| 直接队列/全田就绪边/最高柱混合 | 完整941.855/944.217/1069.597秒 | 全田维护和开孔没有创造更多可兑现配对；最高柱代表API单独约583秒 | [20261108_rejected_mushroom_ready_edges_v1.py](../../references/leaderboard_history/lb_mushrooms_single/20261108_rejected_mushroom_ready_edges_v1.py) |
| 双行输送/连续局部合并/三推定向滑块 | 1814.870/1481.578秒；三推预算到2617秒仅10768 | 搬运和全田规划太贵，失配材料与重复准备多 | [20261108_rejected_mushroom_routed_sliding_v1.py](../../references/leaderboard_history/lb_mushrooms_single/20261108_rejected_mushroom_routed_sliding_v1.py) |
| 固定接收井/五格双向枢纽 | 完整1113.237/1563.424秒 | 局部颜色耗尽、频繁换片，平均动作预算未兑现 | [20261108_rejected_mushroom_bidirectional_hubs_v1.py](../../references/leaderboard_history/lb_mushrooms_single/20261108_rejected_mushroom_bidirectional_hubs_v1.py) |
| 黑白格源接收/4格小田 | 完整2890.594/959.772秒 | 额外空巡和97次换片的准备抵消局部缩短 | [20261108_rejected_mushroom_small_world_v1.py](../../references/leaderboard_history/lb_mushrooms_single/20261108_rejected_mushroom_small_world_v1.py) |
| 十字自动揭盖/空接收柱 | 十字三seed828.444/843.154秒；空接收正式1344.643秒对1335.308秒 | 少挖损失配对机会，后者本地小收益未在正式样本确认 | [20261106_rejected_empty_receiver_26462009.py](../../references/leaderboard_history/lb_mushrooms_single/20261106_rejected_empty_receiver_26462009.py) |
| 固定局部模板 | 完整953.632644秒 | 配对动作和供料利用率均未支持较小预算 | [20261109_rejected_mushroom_local_templates_v1.py](../../references/leaderboard_history/lb_mushrooms_single/20261109_rejected_mushroom_local_templates_v1.py) |
| 两趟扫描，先配对后削峰 | seed1首个完整场2352/81.11秒，对原版2240/54.92秒；合并局部揭盖80.73秒 | 材料保留增加112，重复巡视多约26秒，净速率更差，不采用 | 从 `0102d33:scripts/leaderboard/lb_mushrooms_single.py` 改造；多机同构[代表](../../references/leaderboard_history/lb_mushrooms/20261116_rejected_retain_first_pass.py) |

## 历史正式版本演进

下表按首次提交日期排列，归档包含当时源码。完整轮注释保留原口径；仅有文件名时间而未注明类别的早期记录写为“版本注记”，不当作本机正式成绩。

| 日期 | 成绩（实机／模拟／版本注记） | 核心改动 | 归档代码 |
| --- | --- | --- | --- |
| 2026-11-06 | 1335.308秒（构建26462009，6轮官方完整统计；请求349）。 | 补齐其余十个地下榜的正式实机基线 | [20261106_v01_22m15.308s_22bf18ce.py](../../references/leaderboard_history/lb_mushrooms_single/20261106_v01_22m15.308s_22bf18ce.py) |
| 2026-11-06 | 1164.739秒（构建26462009，7轮官方完整统计；请求378）。 | 蘑菇单机三格高度带完成整轮复验 | [20261106_v02_19m24.739s_af973d71.py](../../references/leaderboard_history/lb_mushrooms_single/20261106_v02_19m24.739s_af973d71.py) |
| 2026-11-09 | 13:32.194（2026-11-09，build26462009，官方完整9轮，request473）。 | 补齐蘑菇失败恢复并记录十二榜实机成绩 | [20261109_v03_13m32.194s_45bb4345.py](../../references/leaderboard_history/lb_mushrooms_single/20261109_v03_13m32.194s_45bb4345.py) |
| 2026-11-15 | 旧seed1/2/3完整均791.82913461秒。 | 六层筛选、feed结果缓存；上一轮替换前的冻结实现 | [20261115_baseline_0102d33.py](../../references/leaderboard_history/lb_mushrooms_single/20261115_baseline_0102d33.py) |
| 2026-11-16 | 12:37.850（#7，request540 10轮官方完整统计）；模拟 12:34.068（30轮）。 | 固定蛇行路线、先挑候选再配对、逐层扫描 | [20261116_v04_12m37.850s_c84ec62.py](../../references/leaderboard_history/lb_mushrooms_single/20261116_v04_12m37.850s_c84ec62.py) |
| 2026-11-25 | 实机 5:24.838（#3，23 轮）；模拟 5:22.248（23 轮，95% 自适应置信区间 ±5.366 秒）。 | 多米诺揭盖、埋压栈缓存、异色蓄色及过桥汇合 | [20261125_v05_5m24.838s_06899954.py](../../references/leaderboard_history/lb_mushrooms_single/20261125_v05_5m24.838s_06899954.py) |
| 2026-12-05 | 模拟 5:13.606（23 轮），当前版实机待验证。 | 24 格揭盖、途中配对与静态查表 | [当前版](../../scripts/leaderboard/lb_mushrooms_single.py) |

## 下一步优化方向

- 继续比较颜色导向的异色蓄色选向和低密度换场时机。离线模型高估了本轮解释器收益，下一轮以原生热点统计和固定种子配对核算剩余动作、解释器与覆盖层塌落的成本。

新方向按[共用策略选择流程](README.md#策略选择与淘汰)记录机制、预算、置信度和停止条件；新结果写回本页及研究状态JSON。
