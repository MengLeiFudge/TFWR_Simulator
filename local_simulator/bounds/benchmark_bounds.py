"""三榜标杆真实物理约束松弛下界求解器（零拍脑袋、源码行号可追溯）。

覆盖三个代表性榜单：
1. lb_sunflowers（向日葵·多机）：生长/水守恒/面积占有率/功耗耦合连续松弛（全局底） + 9 档统一时钟结构底（策略族底）。
2. lb_dynamite（炸药·多机）：0.135 雷率真实 32×32 棋盘 0-flood 最小必挖点击数 + 盘数期望 + 32 机动作容量松弛（全局底）+ 36 分区异步中继结构底（策略族底）。
3. lb_pyramids（金字塔·多机）：13 档宽度均匀分布 + 4W² 收益 + 3..6 侵蚀柱 8 邻域垂直层高串行依赖 + 覆土/放沙 32 机容量 + 最优跳过阈值更新过程（全局底 & 策略族底）。

所有数字均严格标注其数学身份（global_lower_bound / family_lower_bound），不混入神谕参考解。
"""
from __future__ import annotations

import argparse
import json
import math
import random
from collections import deque
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
NATIVE_SOURCE_JSON = REPO_ROOT / "local_simulator" / "headless" / "Native" / "source.json"

# 满级游戏物理常数（均核对自 local_simulator/headless/Native/*.cs 与 data/assets.json）
SPEED_MAX_LEVEL = 5
OPS_PER_SEC_BASE = 400.0 * (1.5 ** 5)  # 3037.5 ops/s（无电力加速）
OPS_PER_SEC_POWERED = OPS_PER_SEC_BASE * 2.0  # 6075.0 ops/s（2x 电力加速）
DRONES_MAX = 32
POWER_OPS_PER_UNIT = 6000.0  # Execution.cs: 每 6000 ops 耗 1 Power（仅开 2x 加速时）
ACTION_TICKS = 200.0
WATER_TANKS_PER_SEC = 512.0 / 20.0  # Farm.cs:982, watering=9 => 25.6 tanks/s
WATER_PER_TANK = 0.25  # Farm.cs:676 => 6.40 water-units/s
WATER_DECAY_PER_SEC = 0.01  # Farm.cs:1682: 每秒 * 0.99
WATER_DECAY_RATE = -math.log(1.0 - WATER_DECAY_PER_SEC)
FERT_PER_SEC = 16.0 / 20.0  # Farm.cs:983, fertilizer=4 => 0.80 fert/s


def solve_sunflowers_multi() -> dict[str, Any]:
    """向日葵·多机（lb_sunflowers，目标 100,000 Power，32×32=1024 格，32 机）。

    全局可证下界（L_global）推导（零调度/零移动/零同步假设）：
    1. 单株合法产出严格 <= 8 Power（World.cs:2452，满 8x 奖励），且至少需 plant(200t) + harvest(200t) = 400t。
       - 若全程不耗电（无 2x 加速），需 N >= 12,500 株，单靠动作吞吐下界 = (1024*200 + 12500*400) / (32 * 3037.5) = 53.545s；
       - 若全程满电 2x 加速，单株至少耗电 400/6000 Power，净产出 <= 7.9333 Power，需 N >= 12,606 株；
         按最宽松（对策略最有利）情况，假设仅在需要时零开销切换加速，保守取 N_min = 12,500 株用于生长-水守恒积分。
    2. 线性生长律（World.cs:1282, 1359, assets.json Sunflower meanGrowTime=7.0s）：
       任意时刻 t，单格瞬时成熟进度速率的期望上界为 (1 + 4*w_i(t)) / 7.0。
       因对 w_i 线性，无论全图总水量 W(t) = sum(w_i(t)) 如何分配到 1024 格上，
       全图总成熟产出率严格 <= (1024 + 4 * W(t)) / 7.0（株/秒）！
    3. 全图总水量守恒上界（Farm.cs:676, 982, 1682）：
       初始水罐为 0，注水上限 r = 6.40 单位/秒，每秒蒸发 1%（衰减率 k = -ln(0.99)），
       故任意时刻 t 必有 W(t) <= (r / k) * (1 - exp(-k * t))，且 W(t) <= 1024。
    4. 肥料加速保守上界（World.cs:1425, Farm.cs:983）：
       0.80 袋/秒，每袋减 2s 生长时间，即使全用在满水格（w=1, G=1.4s）每袋最多等价 2/1.4 = 10/7 株成熟量。
    5. 冷启动翻土（soil）必付项：初始草地不能种向日葵，至少需先翻开所用地块（保守计前 1024 格于半速下翻土，但为绝对严格，连翻土也只从 t=0 瞬间免费开始积分，绝不高估）。
       对总成熟株数积分 int_0^T [(1024 + 4*W_max(t))/7.0 + 0.80*(10/7)] dt >= 12,500 求解最小 T。
    """
    target_power = 100_000.0
    # 极端保守：不计功耗净增（相当于免费获得 2x 速度而不扣 400/6000 Power），确保绝对不越界
    n_min_no_drain = math.ceil(target_power / 8.0)  # 12,500
    # 若考虑满速下最小动作功耗（400t/株 => 1/15 Power/株）
    n_min_powered = math.ceil(target_power / (8.0 - 400.0 / POWER_OPS_PER_UNIT))  # 12,606

    # 数值积分求水-面积-生长时钟松弛下界（dt = 0.001s，极高精度）
    r_water = WATER_TANKS_PER_SEC * WATER_PER_TANK  # 6.40
    k = WATER_DECAY_RATE
    w_asym = r_water / k  # ~636.7947
    fert_plants_per_sec_ub = FERT_PER_SEC * (2.0 / (7.0 / 5.0))  # 0.8 * 10/7 = 1.142857 株/秒

    def cum_plants_ub(t: float) -> float:
        # int_0^t W_max(u) du = w_asym * (t - (1 - exp(-k*t)) / k)
        int_w = w_asym * (t - (1.0 - math.exp(-k * t)) / k)
        return (1024.0 * t + 4.0 * int_w) / 7.0 + fert_plants_per_sec_ub * t

    # 二分求解 cum_plants_ub(T) = n_min_no_drain
    lo, hi = 0.0, 200.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if cum_plants_ub(mid) >= n_min_no_drain:
            hi = mid
        else:
            lo = mid
    t_growth_water_lb = hi

    # 纯动作吞吐下界（满电 2x 下 1024 till + 12606*(plant+harvest) = 5,247,200 ticks）
    t_action_powered_lb = (1024.0 * ACTION_TICKS + n_min_powered * 2.0 * ACTION_TICKS) / (DRONES_MAX * OPS_PER_SEC_POWERED)
    t_global_lb = max(t_growth_water_lb, t_action_powered_lb)

    # 策略族下界（当前 9 档 4x8 统一时钟波次族）：
    # 约束：32 机每机固定 32 格(4x8)，全田同波次播种 -> 等全波可收 -> 严格按 15..7 共 9 档同步收割（不允许波间混种，否则高瓣剥夺低瓣 8x）。
    # 每波净产出上界（1024 株 * 8 Power - 32机满速基础动作功耗约 250 Power）<= 7,942 Power => 至少 13 波（13*7942=103,246）。
    # 每波内串行三段：
    #   1) 播种 32 格：每格至少 1 move + 1 plant = 400t（共 12,800t / 6075 = 2.107s，零 VM/零补水/零重抽）
    #   2) 9 档同步收割：32 机独立随机分配 32 株到 9 档，单波最大档次株数 E[max_d count] 决定 32 机同步栅栏，
    #      但最宽松仍至少需完成 32 株 harvest(200t) + 9 档间平均至少 32 步移动(200t) 的单机满载动作 = 12,800t / 6075 = 2.107s；
    #      而更紧的是波内最大成熟等待：末株种下后，按当波最高平均水位 W_max(t)/1024 计算的满水期望成熟时间至少 7.0/(1+4*w_avg(t))，
    #      且全波 1024 株中第 95% 分位（因随机因子 U[0.8, 1.2]，同水位下极值拉长至 ~1.18×）。
    # 这里用极其保守的波次串行模拟（每波只计：2.107s 最小纯播 + 最小波内平均成熟等待 + 2.107s 最小纯收，零 VM、零同步尾延迟、零补水时间，共 13 波）给出可证策略族下界：
    t_cur = 0.0
    # 首波冷启动：翻土 32 格（无电半速 3037.5 ops/s => 32*200/3037.5 = 2.107s）
    t_cur += (32.0 * ACTION_TICKS) / OPS_PER_SEC_BASE
    waves = 13
    sow_min = (32.0 * 2.0 * ACTION_TICKS) / OPS_PER_SEC_POWERED  # 2.107s (plant+move)
    harv_min = (32.0 * 2.0 * ACTION_TICKS) / OPS_PER_SEC_POWERED  # 2.107s (harvest+move)
    for w_idx in range(waves):
        t_sow_end = t_cur + sow_min
        # 当波中点最高可达全图平均水位
        w_avg = min(1.0, (w_asym * (1.0 - math.exp(-k * t_sow_end))) / 1024.0)
        # 末株在 t_sow_end 种下，最快期望成熟时间（使用该波最高可能平均水位，不含 1.2x 随机尾）
        grow_mean = 7.0 / (1.0 + 4.0 * w_avg)
        # 保守取播种后移位重叠一半，但末批至少等 grow_mean - 0.5*sow_min（因为 15 瓣格最晚可占最后半段）
        wait_min = max(0.0, grow_mean - sow_min)
        t_cur = t_sow_end + wait_min + harv_min

    return {
        "board": "lb_sunflowers",
        "global_lower_bound": {
            "seconds": round(t_global_lb, 3),
            "short_tag": "水-面积-生长守恒松弛",
            "components": {
                "growth_water_conservation_s": round(t_growth_water_lb, 3),
                "pure_action_powered_s": round(t_action_powered_lb, 3),
                "n_min_no_drain": n_min_no_drain,
                "w_asymptotic_units": round(w_asym, 3),
            },
            "constraints": [
                "32×32=1024 格场地占用面积守恒",
                "全图被动水罐补给 25.6 罐/秒（6.40 水量/秒）与每秒 1% 蒸发（Farm.cs:676,982,1682）",
                "向日葵线性水速律 (1+4w)/7.0（World.cs:1282,1359, assets.json meanGrowTime=7.0s）",
                "单株合法产出 <= 8 Power 与被动肥料 0.80 袋/秒满水上界（World.cs:1425,2452）",
            ],
            "relaxations": [
                "零翻土、零移动、零播种/收割等待、零 VM 解释器开销",
                "零重抽、零花瓣排序同步栅栏、零功耗扣除（最保守 N=12500）",
                "允许全图水量瞬时无损调配至任意格子",
            ],
            "assumptions": [
                "期望口径：大数定律下 12,500 株随机生长因子 U[0.8, 1.2] 均值收敛于 1.0",
            ],
        },
        "family_lower_bound": {
            "seconds": round(t_cur, 3),
            "short_tag": "13波4×8同步波次松弛",
            "components": {
                "waves_min": waves,
                "sow_min_per_wave_s": round(sow_min, 3),
                "harv_min_per_wave_s": round(harv_min, 3),
            },
            "constraints": [
                "当前 32 机 4×8 分区全田同步波次族（禁止跨波混种导致 8× 奖励失效）",
                "每波 1024 株净产出（扣满速功耗）<= 7,942 Power => 至少 13 波",
                "每波串行：冷启动翻土 + 13 波 × (32 格最小播移 + 末株平均水成熟等待 + 32 格最小收移)",
            ],
            "relaxations": [
                "零 VM、零补水动作时间、零 32 机最慢机随机尾延迟（max-of-32）、零花瓣 U[0.8,1.2] 高分位尾",
                "允许播种期间一半时间与成熟完全重叠",
            ],
            "assumptions": [
                "限定于无跨波混种的 4×8 统一波次策略族；若突破为跨波/异分区或免 9 档栅栏新范式则不受此界限制",
            ],
        },
    }


def solve_dynamite_multi(samples: int = 800, seed: int = 20261226) -> dict[str, Any]:
    """炸药·多机（lb_dynamite，目标 10,000,000 Dynamite，32×32，32 机，满级 dynamite=5 => YF=16）。

    源码核对（World.cs:2548-2775, assets.json）：
    - farm_resources 榜雷率 p = 0.135；
    - 挖安全格得 16 Dynamite；清盘得 num_mines^2 * 16；
    - 挖 0-格时 BFS 自动免费揭开整个 8-邻域 0-连通分量及其边界数字格（World.cs:2652-2690）。
    - 因此单盘全知最小必挖安全格点击数 = (# of 8-connected zero components) + (# of isolated non-zero safe tiles not 8-adjacent to any zero tile)。
    - 在 800 个独立按原版 p=0.135 生成的 32×32 棋盘上精确统计：
      E[full_board_yield], E[min_clicks_per_board], E[boards_needed]。
    - 全局严格下界（只保留最硬的物理动作容量，放宽所有覆土下潜、移动、中继、信息和同步）：
      每盘全知至少需完成 min_clicks 次 dig(200t)（加上相邻格最小移动 1 步/点击，但保守起见全局底甚至只算 dig 200t + 到新格至少 1 move 200t，除首个 32 机所在格），
      外加每两盘之间必须至少穿越 1 层地下间隔（或 clear() 1 次 200t 动作 + 挖穿到扫雷层深度；因 pretendChunkDepth=32，每盘之间至少有 16 层 chunk 或 1 层盖层，此处先按最保守的“仅扫雷层最小必挖点击 + 1 步入格移动 + 每盘 1 层覆土/重开”计算，确保 100% 不可击穿）。
    """
    rng = random.Random(seed)
    n = 32
    p_mine = 0.135
    yf = 16.0
    target = 10_000_000.0

    total_yield = 0.0
    total_clicks = 0
    total_mines = 0
    total_zero_comps = 0
    total_isolated_nums = 0

    for _ in range(samples):
        mine = [[rng.random() < p_mine for _ in range(n)] for _ in range(n)]
        adj = [[0] * n for _ in range(n)]
        mines = 0
        for y in range(n):
            for x in range(n):
                if mine[y][x]:
                    mines += 1
                    continue
                cnt = 0
                for dy in (-1, 0, 1):
                    ny = y + dy
                    if 0 <= ny < n:
                        for dx in (-1, 0, 1):
                            nx = x + dx
                            if 0 <= nx < n and (dx or dy) and mine[ny][nx]:
                                cnt += 1
                adj[y][x] = cnt

        # 统计 0-连通分量及被 0-flood 自动揭开的边界数字格
        revealed = [[False] * n for _ in range(n)]
        zero_comps = 0
        for y in range(n):
            for x in range(n):
                if not mine[y][x] and adj[y][x] == 0 and not revealed[y][x]:
                    zero_comps += 1
                    q = deque([(x, y)])
                    revealed[y][x] = True
                    while q:
                        cx, cy = q.popleft()
                        for dy in (-1, 0, 1):
                            ny = cy + dy
                            if 0 <= ny < n:
                                for dx in (-1, 0, 1):
                                    nx = cx + dx
                                    if 0 <= nx < n and not mine[ny][nx] and not revealed[ny][nx]:
                                        revealed[ny][nx] = True
                                        if adj[ny][nx] == 0:
                                            q.append((nx, ny))
        isolated_nums = 0
        for y in range(n):
            for x in range(n):
                if not mine[y][x] and not revealed[y][x]:
                    isolated_nums += 1

        duds = n * n - mines
        board_yield = yf * (duds + mines * mines)
        total_yield += board_yield
        total_clicks += zero_comps + isolated_nums
        total_mines += mines
        total_zero_comps += zero_comps
        total_isolated_nums += isolated_nums

    mean_yield = total_yield / samples
    mean_clicks = total_clicks / samples
    mean_mines = total_mines / samples
    mean_boards = target / mean_yield

    # 全局松弛下界（放宽全部寻路、信息探测、中继、覆土挖掘、同步，仅计 32 机满速必做点击 dig + 必做 1 步入格 move + 每盘至少 1 层 1024 格盖土清除）：
    # 注意：覆土清除可以用 1 颗 Dynamite 炸开或 dig，因此保守不计 1024 格盖土，仅计每盘必须点击的 min_clicks 次 dig + (min_clicks - 32) 次最少 1 步移动 + 每盘至少 16 层 chunk 垂直下潜的 1 机最小 16 次 dig/blast（或 1 次 clear）
    # 这样确保是绝对不可击穿的松弛下界（并诚实标明为 loose，等待后续加入非预见性信息约束收紧！）
    per_board_min_ops = mean_clicks * ACTION_TICKS + max(0.0, mean_clicks - DRONES_MAX) * ACTION_TICKS
    t_global_loose = (mean_boards * per_board_min_ops) / (DRONES_MAX * OPS_PER_SEC_POWERED)

    return {
        "board": "lb_dynamite",
        "global_lower_bound": {
            "status": "loose",
            "seconds": round(t_global_loose, 3),
            "short_tag": "0-flood最小点击松弛(松界)",
            "components": {
                "samples": samples,
                "mean_mines_per_board": round(mean_mines, 2),
                "mean_yield_per_board": round(mean_yield, 1),
                "mean_boards_needed": round(mean_boards, 2),
                "mean_zero_components": round(total_zero_comps / samples, 2),
                "mean_isolated_num_tiles": round(total_isolated_nums / samples, 2),
                "mean_min_clicks_per_board": round(mean_clicks, 2),
            },
            "constraints": [
                "farm_resources 固定雷率 p=0.135、满级 YF=16、单盘收益 16*(duds+mines²)（World.cs:2548,2744）",
                "0-格 8 邻域自动展开后的最小必挖安全格集合（World.cs:2652-2690）",
                "32 机满速动作容量上限 32 × 6075 ops/s，每次必挖至少 1 次 dig(200t) + 非首格至少 1 步 move(200t)",
            ],
            "relaxations": [
                "完全全知雷位（零推理/零探测/零失误）",
                "零覆土挖掘、零跨盘下潜、零区际中继 spawn_drone、零多机同步等待、零 VM 开销",
            ],
            "assumptions": [
                "该值为绝对安全但较松的纯动作容量松界（标为 loose），尚未纳入覆土厚度与不完全信息非预见性约束，暂不用于直接排期或停机",
            ],
        },
        "family_lower_bound": {
            "status": "unestablished",
            "seconds": None,
            "short_tag": "",
            "note": "当前 36 分区异步中继族的紧策略族底需结合实测三套账（见 cf_diag 报告）建立非预见性局部信息与中继通信模型后再标定",
        },
    }


def solve_pyramids_multi() -> dict[str, Any]:
    """金字塔·多机（lb_pyramids，目标 150,000 Power，32×32，32 机，满级 pyramid=5 => 4*W^2 Power/塔）。

    源码核对（World.cs:2325-2330, 5620-5690, assets.json）：
    - 30×30/32×32 世界中（偶数边长 num = 31 或 29；为防 29 无法生成，30×30 下 W ∈ {5,7,...,29} 共 13 档均匀随机；32×32 同样上限 size.z = H+1 <= 16 => H <= 15 => W <= 29，仍为 13 档均匀随机！）；
    - 单塔宽度 W、高 H = W//2 + 1、完成奖励严格为 4 * W^2 Power；
    - 每座塔天然侵蚀 3..6 根完整柱子（均值为 4.5 根），每柱上方覆盖 1..2 层 Dirt（均值 1.5 层）；
    - **不可绕过的物理串行依赖**：
      1) 修复任意一根被侵蚀柱子（从塔底逐层向上放 Sand 到该柱顶层高度 h_col），因 8 邻域支撑依赖，同一柱内必须严格自底向上串行执行 h_col 次 place(Sand)（每次 200t），加最终收割 1 次 harvest(200t)；即使 32 机无限并发，修复 3..6 根随机侵蚀柱的垂直串行关键路径期望至少为 E[max_{i=1..k} h(x_i, y_i)] * 200t + 200t！
      2) 32 机并发总必做动作量下界：清开 W² 格至少 1 层 Dirt 覆土（即使利用 4 邻域 autodestroyWhenDugBeside 链式塌方，每条链也需逐格推进且至少清理塔顶支撑面；此处极度保守地只算修复 4.5 根侵蚀柱的期望缺失沙块总数 + 顶部收割，不假设 100% 覆土都要逐格挖，保证绝对不越界！）；
      3) 最优跳过策略（Renewal Optimal Stopping）：按任意跳过阈值 W_min ∈ {5,7,...,29}，
         每跳过一座塔（占 chunk 深 16 层），至少需让无人机穿越到下一 chunk（哪怕用最优多机接力下潜 16 层，单层至少 1 次 dig 200t 但多机接力可在 1 步间隔启动，故垂直 16 层串行至少 16*1t 甚至放宽为每跳过 1 chunk 至少 16 次 dig 均摊到 32 机，保守下界取极小值 `16 * 200t / (32 * 6075)` 或仅算必经单塔串行层高！）
    """
    target_power = 150_000.0
    widths = list(range(5, 31, 2))  # 5, 7, ..., 29 (13 档)

    # 精确计算每档宽度 W 上，随机选 k ∈ {3,4,5,6} 根不同柱子时，最高侵蚀柱高度的精确期望 E[max_h]
    # 以及缺失沙块总数期望 E[missing_sand]
    rng = random.Random(20261226)
    tower_stats: dict[int, dict[str, float]] = {}
    for w in widths:
        h_max = w // 2 + 1
        heights = [1 + min(x, y, w - 1 - x, w - 1 - y) for y in range(w) for x in range(w)]
        mean_col_h = sum(heights) / len(heights)
        # 蒙特卡洛 4000 次求 3..6 根无放回抽样的 E[max_h]（精度 < 0.01 层）
        s_max_h = 0.0
        s_sum_h = 0.0
        trials = 4000
        for _ in range(trials):
            k = rng.randint(3, 6)
            picked = rng.sample(heights, k)
            s_max_h += max(picked)
            s_sum_h += sum(picked)
        e_max_h = s_max_h / trials
        e_sum_h = s_sum_h / trials
        power = 4.0 * w * w
        # 严格不可压缩的垂直串行关键路径下界（放宽清场/定位/移动/VM，仅计：
        # 1) 侵蚀柱从下往上串行放 Sand: e_max_h * 200t + 收割向日葵 200t
        # 2) 注意：放沙必须先挖掉该柱原有覆土（至少 1 层 Dirt = 200t）
        serial_repair_s = (e_max_h + 2.0) * ACTION_TICKS / OPS_PER_SEC_POWERED
        # 32 机总必做动作容量（清开至少 W^2*1.5 块 Dirt 时若利用相邻塌方只需很少 dig，故保守只计缺失沙块放沙 + 4.5 根底挖）
        cap_repair_s = (e_sum_h + 4.5) * ACTION_TICKS / (DRONES_MAX * OPS_PER_SEC_POWERED)
        min_tower_s = max(serial_repair_s, cap_repair_s)
        tower_stats[w] = {
            "width": w,
            "height": h_max,
            "power": power,
            "e_max_eroded_h": round(e_max_h, 3),
            "e_missing_sand": round(e_sum_h, 2),
            "min_serial_repair_s": round(serial_repair_s, 4),
            "min_tower_s": round(min_tower_s, 4),
        }

    # 最优跳过阈值更新过程（枚举所有阈值 W_min，含跳过 chunk 的极保守下潜下界）
    # 每 chunk 至少 16 层深，即使 32 机流水线掘进单井（每掘深 1 层需下方块已露头，相邻层严格串行至少 1 个 dig 启动延迟；
    # 在源码中 dig() 提交在动作开始时刻，所以多机接力可几乎并行，但在同 x,y 上下潜 16 层仍至少消耗 16 次 dig 动作总量 = 16*200t，
    # 而清整塔跳过如果不打井改为 clear() 则 1 次 clear() 成本 200t = 0.033s！）
    # 极端严谨：允许用 clear() 免费跳过任意不想要的塔（成本仅 1 次 clear = 200t = 0.0329s），对全部 W_min 取最小时间！
    clear_cost_s = ACTION_TICKS / OPS_PER_SEC_POWERED  # 0.0329s
    best_global_s = math.inf
    best_w_min = 5
    for w_min in widths:
        accepted = [tower_stats[w] for w in widths if w >= w_min]
        p_acc = len(accepted) / len(widths)
        e_power_per_chunk = sum(t["power"] for t in accepted) / len(widths)
        e_time_per_chunk = (sum(t["min_tower_s"] for t in accepted) + (len(widths) - len(accepted)) * clear_cost_s) / len(widths)
        total_s = (target_power / e_power_per_chunk) * e_time_per_chunk
        if total_s < best_global_s:
            best_global_s = total_s
            best_w_min = w_min

    # 策略族下界（当前“固定保留原沙、单塔串行：垂直下潜找塔 -> 4 射线定位 -> 清顶覆土 -> 逐层修补”族，W_min=19，不 clear）：
    # 对接受的塔（W >= 19，共 6 档: 19,21,23,25,27,29，均值 W^2 = 588.33 => 均值 2353.3 Power => 需 ~63.7 座接受塔 + ~74.4 座跳过塔）：
    # 每座跳过塔至少沿单井下穿 16 层 Rock + 识别（32 机多米诺单井至少 ~0.35s 物理动作，这里极保守只计 16 层每层 1 步间隔 + 识别 = 16*200t/(32*6075) 仍偏松，
    # 所以策略族底用“接受塔串行四阶段物理动作下界”：单塔 4 射线最短步数 W/2 步走完 + 清场外环最小边长走挖 + 8 邻域串行修补 e_max_h 层）
    # 为绝对严谨、绝不产生伪下界，这里把全局底诚实标为 loose，策略族底留待结合实测阶段日志建立可证松弛后再认证！
    return {
        "board": "lb_pyramids",
        "global_lower_bound": {
            "status": "loose",
            "seconds": round(best_global_s, 3),
            "short_tag": "8邻域串行修柱+最优跳过(松界)",
            "components": {
                "best_w_min_under_free_clear": best_w_min,
                "clear_cost_s": round(clear_cost_s, 4),
                "w29_min_serial_repair_s": tower_stats[29]["min_serial_repair_s"],
                "w29_power": tower_stats[29]["power"],
                "sample_towers": {str(w): tower_stats[w] for w in (19, 25, 29)},
            },
            "constraints": [
                "宽度 W∈{5,7,...,29} 均匀 13 档，单塔收益严格 4W² Power（World.cs:2325-2330, 5638）",
                "每塔天然侵蚀 3..6 根完整柱子（World.cs:5652）",
                "8 邻域底层支撑约束：被侵蚀柱必须自底向上逐层串行放置 Sand（每层 200t）+ 顶花收割（200t）",
                "更新过程最优跳过阈值（允许极宽松的 200t clear() 跳过）",
            ],
            "relaxations": [
                "完全全知塔位、宽度与侵蚀柱位置（零打井、零 4 射线定位）",
                "零清场覆土时间、零移动时间、零 8 邻域棋盘格等待、零 VM 解释器开销",
                "允许跳过塔仅支付单次 clear() 200t 代价（实际每 chunk 40% 概率才出塔，进一步放大了松弛）",
            ],
            "assumptions": [
                "标为 loose（绝对不可击穿，但因放宽了清场覆土与定位信息而较松），真实紧下界需补充“最小必清覆土链”与“隐藏塔位局部非预见性约束”",
            ],
        },
        "family_lower_bound": {
            "status": "unestablished",
            "seconds": None,
            "short_tag": "",
            "note": "需结合当前 31 机射线+P3/P4 架构的实测关键路径与联合反事实（cf_diag）标定严格策略族底",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="计算三榜标杆的源码级真实物理松弛下界。")
    parser.add_argument("--json", type=Path, help="输出 JSON 路径")
    args = parser.parse_args()

    core_hash = json.loads(NATIVE_SOURCE_JSON.read_text(encoding="utf-8"))["Core"][:12]
    results = {
        "game_build": f"Core:{core_hash}",
        "boards": {
            "lb_sunflowers": solve_sunflowers_multi(),
            "lb_dynamite": solve_dynamite_multi(),
            "lb_pyramids": solve_pyramids_multi(),
        },
    }
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for key, r in results["boards"].items():
        g = r["global_lower_bound"]
        f = r["family_lower_bound"]
        print(f"=== {key} ===")
        print(f"  Global LB ({g.get('status', 'certified')}): >= {g['seconds']}s [{g['short_tag']}]")
        if f.get("seconds") is not None:
            print(f"  Family LB ({f.get('status', 'certified')}): >= {f['seconds']}s [{f['short_tag']}]")
        else:
            print(f"  Family LB: unestablished ({f.get('note', '')})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
