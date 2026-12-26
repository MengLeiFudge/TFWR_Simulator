"""封闭世界源码审计认证的全局下界求解器（严格无策略前提、每条常数均核对自 Native/*.cs 与 assets.json）。

本求解器严格遵循四维证明标准：
1. 产出完备性：仅在已封闭所有合法目标物品写入入口的榜单上签发 `certified`；
2. 动作完备性：所有放宽均严格对策略有利（忽略蒸发、取最有利随机生长因子并留浮点/纳秒余量、允许肥料直接免费完成 1 株、允许最后一项动作零尾冷立即结算）；
3. 数学认证：全部为无策略前提的闭式或单调积分守恒不等式，不依赖任何蒙特卡洛采样均值、固定分区/波次或启发式假设；
4. 宁缺毋滥：原 v1 中证明存在漏洞的向日葵旧蒸发界/策略族界、炸药错误 0-flood 界、金字塔错误分布/串行界已全部撤销。

当前已签发 6 项严格全局可证下界（certified）：
- lb_ores_single / lb_ores：石英矿硬度容量下界（Simulation.cs:270-273, Farm.cs:1306-1309, assets.json）
- lb_sunflowers / lb_sunflowers_single：无蒸发+最有利生长因子+面积水守恒下界（Farm.cs:676,982,983,1674-1685, World.cs:1282,1359,1522,2452）
- lb_rice / lb_rice_single：无蒸发+最有利生长因子+面积水守恒下界（同上 + assets.json EntitySO.rice meanGrowTime=6.0s）
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
NATIVE_SOURCE_JSON = REPO_ROOT / "local_simulator" / "headless" / "Native" / "source.json"

# 经 Native/*.cs 与 data/assets.json 逐行核对的满科技物理常数
WATER_UNITS_PER_SEC = (512.0 / 20.0) * 0.25  # Farm.cs:676,982 (watering=9 => 25.6 tanks/s * 0.25 = 6.40)
FERT_PER_SEC = 16.0 / 20.0  # Farm.cs:983 (fertilizer=4 => 0.80 fert/s)
MINING_MAX_LEVEL = 8  # assets.json UnlockSO.mining maxUnlockLevel=8
QUARTZ_HARDNESS = 10  # assets.json GroundSO.quartz maxHardness=10
QUARTZ_MAX_YIELD = 1 << (4 - 1)  # assets.json UnlockSO.quartz maxUnlockLevel=4 => 8/block


def solve_water_area_growth_lb(
    *,
    board: str,
    target_items: float,
    max_yield_per_plant: float,
    area_tiles: int,
    mean_grow_time: float,
    grow_dev_pct: float = 0.20,
    safety_margin_s: float = 0.001,
) -> dict[str, Any]:
    """无蒸发、最有利生长因子、自由免费调水与肥料免费直出的保守全局守恒下界。

    严格不等式（对任意合法轨迹逐样本成立）：
      设 g = mean_grow_time * (1 - grow_dev_pct) - safety_margin_s（扣减浮点与纳秒计时截断余量）
      1) 任意时刻全图总水量 W(t) <= min(area_tiles, 6.4 * t)（忽略 Farm.cs:1674-1685 的随机蒸发，且允许水罐库存无限暂存与零耗时瞬时调水）；
      2) 任意时刻累计被动肥料 <= floor(0.8 * T)，最极端保守地假设每袋肥料直接免费完成 1 株完整成熟；
      3) 因每格生长速率 (1 + 4*w_i(t)) 对 w_i 线性，全图总生长工作量积分严格不超过：
         int_0^T [area_tiles + 4 * min(area_tiles, 6.4 * t)] dt
      4) 达成 N_min = ceil(target_items / max_yield_per_plant) 株必满足：
         g * (N_min - 0.8 * T) <= area_tiles * T + 4 * int_0^T min(area_tiles, 6.4 * t) dt
         （将 floor(0.8*T) 进一步放宽为 0.8*T，仍严格对策略有利）。
    """
    n_min = math.ceil(target_items / max_yield_per_plant)
    g_min = mean_grow_time * (1.0 - grow_dev_pct) - safety_margin_s
    t_sat = area_tiles / WATER_UNITS_PER_SEC  # 全图水满所需最早时刻

    def supply_work(t: float) -> float:
        if t <= t_sat:
            int_w = 0.5 * WATER_UNITS_PER_SEC * t * t
        else:
            int_w = 0.5 * WATER_UNITS_PER_SEC * t_sat * t_sat + area_tiles * (t - t_sat)
        return area_tiles * t + 4.0 * int_w

    def demand_work(t: float) -> float:
        return g_min * max(0.0, n_min - FERT_PER_SEC * t)

    lo, hi = 0.0, 500.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if supply_work(mid) >= demand_work(mid):
            hi = mid
        else:
            lo = mid
    # 向下取整到毫秒级保证保守不越界
    lb_seconds = math.floor(lo * 1000.0) / 1000.0
    return {
        "board": board,
        "global_lower_bound": {
            "status": "certified",
            "seconds": lb_seconds,
            "short_tag": "无蒸发最有利生长水守恒",
            "objective": "pathwise_lower_bound",
            "components": {
                "n_min_plants": n_min,
                "area_tiles": area_tiles,
                "g_min_conservative_s": round(g_min, 4),
                "t_water_saturation_s": round(t_sat, 3),
            },
            "constraints": [
                f"目标产量闭包：单株合法产出 <= {int(max_yield_per_plant)}，至少需成熟收获 {n_min} 株（Native 产出写入闭包核实）",
                f"最大地块面积 {area_tiles} 格，线性水速律 1+4w（World.cs:1282,1359）",
                f"被动水罐上限 6.40 水量/秒（Farm.cs:676,982）与被动肥料上限 0.80 袋/秒（Farm.cs:983）",
                f"最有利单株生长时间下界 g={g_min:.3f}s（meanGrowTime={mean_grow_time}s × 0.8 扣截断余量，World.cs:1522）",
            ],
            "relaxations": [
                "完全忽略水随机蒸发（Farm.cs:1674-1685），允许水罐免费暂存与瞬时跨格调水",
                "假设所有植株均抽到最有利随机生长因子 0.8（堵死早弃/筛选选择偏差漏洞）",
                "假设每袋肥料直接免费完成 1 株完整成熟，且零翻土/零移动/零播种/零收割/零功耗/零同步/零 VM",
            ],
            "assumptions": [
                "正式排行榜正常采收倍率为 1，不生成地底 Loam/金字塔等白名单外特征（Farm.cs:2364-2444）",
            ],
            "proof_method": "逐样本成立的无蒸发-最有利生长因子-面积水守恒积分松弛",
            "evidence_script": "local_simulator/bounds/benchmark_bounds.py",
        },
    }


def solve_ores_hardness_lb(*, board: str, target_quartz: float, max_drones: int) -> dict[str, Any]:
    """石英矿硬度容量严格全局下界（Simulation.cs:270-273, Farm.cs:1306-1309, World.cs:5742, assets.json）。

    源码铁证：
    - 矿榜白名单仅含 CoalFeature / IronVein / QuartzFeature，无自然炸药来源，且禁止种植（Simulation.cs:168）；
    - 每块满级石英产出严格为 1 << (4 - 1) = 8 Quartz；
    - 单块石英硬度 10，满级 mining=8 时 DiggingSpeedFactor = 1.5^7，GetDiggingOps(10) = ceil(10 / OpDuration / 1.5^8)，
      单块实际耗时严格 >= 10 / 1.5^8 = 0.390184423... s；
    - 允许全部 max_drones 架无人机免费瞬移至石英块上方且最后一块调用瞬间即结算（扣减 1 轮尾部冷却）：
      T >= (ceil(N_blocks / max_drones) - 1) * (10 / 1.5^8)。
    """
    n_blocks = math.ceil(target_quartz / QUARTZ_MAX_YIELD)
    t_per_block = QUARTZ_HARDNESS / (1.5 ** MINING_MAX_LEVEL)
    waves_minus_one = max(0, math.ceil(n_blocks / max_drones) - 1)
    # 向下取整到毫秒保证严格保守
    lb_seconds = math.floor((waves_minus_one * t_per_block) * 1000.0) / 1000.0
    return {
        "board": board,
        "global_lower_bound": {
            "status": "certified",
            "seconds": lb_seconds,
            "short_tag": f"{max_drones}机纯石英硬度容量",
            "objective": "pathwise_lower_bound",
            "components": {
                "n_quartz_blocks_min": n_blocks,
                "max_drones": max_drones,
                "t_per_quartz_block_s": round(t_per_block, 6),
                "serial_waves_minus_one": waves_minus_one,
            },
            "constraints": [
                f"矿榜无炸药来源且禁止种植，每块石英满级产出严格为 8，至少需挖 {n_blocks} 块石英（assets.json, Simulation.cs:168）",
                "石英硬度 maxHardness=10，满级 mining=8 时单块最短耗时 10/1.5^8 = 0.390184s（Simulation.cs:270-273, Farm.cs:1306-1309）",
                f"最大并行机位 D={max_drones}，允许末块零冷却立即入账",
            ],
            "relaxations": [
                "完全全知所有石英块三维坐标（零勘探、零寻路）",
                "零覆土挖掘（假设 0 块 Rock/Dirt/Coal/Iron 覆土）、零移动、零派机、零 VM 解释器开销",
            ],
            "assumptions": [
                "单次普通挖掘仅销毁并收取当前位置 1 块石英，无自然炸药触发爆破钻收集回调（LeaderboardSO.ores/ores_single）",
            ],
            "proof_method": "逐样本成立的石英硬度并行容量守恒不等式",
            "evidence_script": "local_simulator/bounds/benchmark_bounds.py",
        },
    }


def compute_all() -> dict[str, Any]:
    core_hash = json.loads(NATIVE_SOURCE_JSON.read_text(encoding="utf-8"))["Core"][:12]
    boards = {
        "lb_ores_single": solve_ores_hardness_lb(board="lb_ores_single", target_quartz=4_000.0, max_drones=1),
        "lb_ores": solve_ores_hardness_lb(board="lb_ores", target_quartz=20_000.0, max_drones=32),
        "lb_sunflowers_single": solve_water_area_growth_lb(
            board="lb_sunflowers_single",
            target_items=10_000.0,
            max_yield_per_plant=8.0,
            area_tiles=64,
            mean_grow_time=7.0,
        ),
        "lb_sunflowers": solve_water_area_growth_lb(
            board="lb_sunflowers",
            target_items=100_000.0,
            max_yield_per_plant=8.0,
            area_tiles=1024,
            mean_grow_time=7.0,
        ),
        "lb_rice_single": solve_water_area_growth_lb(
            board="lb_rice_single",
            target_items=100_000.0,
            max_yield_per_plant=128.0,
            area_tiles=64,
            mean_grow_time=6.0,
        ),
        "lb_rice": solve_water_area_growth_lb(
            board="lb_rice",
            target_items=2_000_000.0,
            max_yield_per_plant=128.0,
            area_tiles=1024,
            mean_grow_time=6.0,
        ),
    }
    for r in boards.values():
        r["global_lower_bound"]["game_build"] = core_hash
    return {"game_build": f"Core:{core_hash}", "boards": boards}


def main() -> int:
    parser = argparse.ArgumentParser(description="计算经封闭世界源码审计认证的严格全局下界。")
    parser.add_argument("--json", type=Path, help="输出 JSON 路径")
    args = parser.parse_args()
    results = compute_all()
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for key, r in results["boards"].items():
        g = r["global_lower_bound"]
        print(f"{key:22s} | {g['status']:9s} | >= {g['seconds']:7.3f}s | {g['short_tag']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
