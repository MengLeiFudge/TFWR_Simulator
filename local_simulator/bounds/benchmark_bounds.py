"""封闭世界源码审计认证的全局下界求解器（严格无策略前提、每条常数均核对自 Native/*.cs 与 assets.json）。

本求解器严格遵循四维证明标准：
1. 产出完备性：仅在已封闭所有合法目标物品写入入口的榜单上签发 `certified`；
2. 动作完备性：所有放宽均严格对策略有利（忽略蒸发、取最有利随机生长因子并留浮点/纳秒余量、允许肥料直接免费完成 1 株、允许最后一项动作零尾冷立即结算）；
3. 数学认证：全部为无策略前提的闭式或单调积分守恒不等式，不依赖任何蒙特卡洛采样均值、固定分区/波次或启发式假设；
4. 宁缺毋滥：原 v1 中证明存在漏洞的向日葵旧蒸发界/策略族界、炸药错误 0-flood 界、金字塔错误分布/串行界已全部撤销。

严格全局可证下界（certified）：
- 恐龙、竹子、蘑菇、金字塔、炸药、藏宝图和重置：见 solve_special_bounds 与对应单榜证明。
- 干草、木头、胡萝卜、南瓜、仙人掌与迷宫双榜：必要动作窗口与有效播种间隔，见对应研究日志。
- lb_ores_single / lb_ores：石英单机覆土与硬度界、多机清场分段界（Simulation.cs:270-273, Farm.cs:1306-1309, assets.json）
- lb_sunflowers / lb_sunflowers_single：播种容量与水守恒、单机连续有效播种下界（Farm.cs:676,982,983,1674-1685, World.cs:1282,1359,1522,2452）
- lb_rice / lb_rice_single：单机种收容量与面积水守恒下界（同上 + assets.json EntitySO.rice meanGrowTime=6.0s）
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

    action_s = 200 * 164_610 / 1_000_000_000
    startup = []
    if board == "lb_rice":
        # 允许 32 机从零时刻起免费到位。每个半开窗每机至多新增一株存活稻。
        for missing in range(area_tiles - 32, 0, -32):
            startup.append((0.032921, missing))
    elif board == "lb_sunflowers":
        # 最早自然产电 5.599/5 秒，第一袋肥料在 1.25 秒。前 16 档必定无电。
        for slot in range(36):
            live = 2**slot if slot < 5 else 32 * (slot - 4)
            width = 0.032921 * (2 if slot < 16 else 1)
            startup.append((width, area_tiles - live))

    def supply_work(t: float) -> float:
        if t <= t_sat:
            int_w = 0.5 * WATER_UNITS_PER_SEC * t * t
        else:
            int_w = 0.5 * WATER_UNITS_PER_SEC * t_sat * t_sat + area_tiles * (t - t_sat)
        lost = elapsed = 0.0
        for width, missing in startup:
            lost += missing * min(width, max(0.0, t - elapsed))
            elapsed += width
        return area_tiles * t - lost + 4.0 * int_w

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
    tag = "无蒸发最有利生长水守恒"
    extra = []
    if board == "lb_sunflowers_single":
        tag = "单机有效播种间隔"
        lo = max(lo, (3 * n_min - 2) * action_s)
        extra.append("每次有效播种和收获各 200 操作，两次有效播种之间另需一个标准动作等价时间，末收免冷却。")
    elif board == "lb_rice_single":
        tag = "单机种收间隔与蛇帽摊销"
        # 先付苹果步才能降价。区间开始前已在田的稻至多占满一张图。
        move = 400
        growth_cost = 0
        for _ in range(area_tiles):
            move -= 3 * move // 100
            growth_cost += move
            if growth_cost < area_tiles * max(0, 200 - move):
                raise ValueError("蛇帽加速费用不足以覆盖原有植株，须重新推导收后间隔")
        base = (4 * n_min - 2) * action_s
        saving = (200 - move) * 164610 / 1_000_000_000
        # 同一帽段内新种且原地催熟的稻，按每袋最多省一次收后移动。
        relaxed = base / (1 + FERT_PER_SEC * saving)
        lo = max(lo, min(base - math.floor(FERT_PER_SEC * relaxed) * saving,
                         (math.floor(FERT_PER_SEC * relaxed) + 1) / FERT_PER_SEC))
        extra.append("每个相邻种收事件之间另计 200 操作。每段苹果步抵消已有在田稻的蛇帽折扣，每袋肥料至多再省 129 操作。")
    elif board == "lb_rice":
        tag = "稻米播种容量与供水"
        extra.append("允许开场已有 32 机，每 32.921 毫秒每机至多新增一株在田稻，累计缺口至少 522.522112 格秒。")
    elif board == "lb_sunflowers":
        tag = "播种容量与供水"
        extra.append("在田容量按单机起步分裂树计算，前 16 档无电，累计缺口至少 1158.885042 格秒。")
    lb_seconds = math.floor(lo * 1000.0) / 1000.0
    return {
        "board": board,
        "global_lower_bound": {
            "status": "certified",
            "seconds": lb_seconds,
            "short_tag": tag,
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
                *extra,
            ],
            "relaxations": [
                "完全忽略水随机蒸发（Farm.cs:1674-1685），允许水罐免费暂存与瞬时跨格调水",
                "假设所有植株均抽到最有利随机生长因子 0.8（堵死早弃/筛选选择偏差漏洞）",
                "假设每袋肥料直接免费完成 1 株完整成熟，忽略额外功耗、同步和解释器费用。",
            ],
            "assumptions": [
                "正式排行榜正常采收倍率为 1，不生成地底 Loam/金字塔等白名单外特征（Farm.cs:2364-2444）",
            ],
            "proof_method": tag + "逐路径松弛",
            "evidence_script": "local_simulator/bounds/benchmark_bounds.py",
        },
    }


def solve_ores_hardness_lb(*, board: str, target_quartz: float, max_drones: int) -> dict[str, Any]:
    """两项矿榜的逐路径界。证明与原版计分转换见单榜日志的“石英证明”。"""
    n_blocks = math.ceil(target_quartz / QUARTZ_MAX_YIELD)
    components = {"n_quartz_blocks_min": n_blocks, "max_drones": max_drones}
    if max_drones == 1:
        # 每个石英区块至多四脉、每脉至多九格。进入前跨过两个非石英区块。
        cover = 32 * math.ceil(n_blocks / 36)
        hardness = cover + QUARTZ_HARDNESS * max(0, n_blocks - 1)
        millis = hardness * 1000 * 2**MINING_MAX_LEVEL // 3**MINING_MAX_LEVEL
        components["min_cover_digs"] = cover
        tag = "单机覆土与石英硬度"
        constraint = f"至少 {cover} 次跨层挖掘，各按硬度 1 计。放宽最后一块石英的冷却。"
    elif max_drones == 32:
        # clear 会撤销其他机的待执行状态。按每次重新开场后的首次产出间隔分段。
        waves = math.ceil(n_blocks / max_drones)
        millis = 190 * waves
        components["min_credit_windows"] = waves
        tag = "清场分段容量"
        constraint = "开场和每次清场后首块石英至少需 190ms，同段每个半开 190ms 窗口至多入账 32 块。"
    else:
        raise ValueError("石英证明仅覆盖原版单机和 32 机配置")
    return {
        "board": board,
        "global_lower_bound": {
            "status": "certified",
            "seconds": millis / 1000,
            "short_tag": tag,
            "objective": "pathwise_lower_bound",
            "components": components,
            "constraints": [
                f"矿榜无炸药来源且禁止种植，每块石英满级产出严格为 8，至少需挖 {n_blocks} 块石英（assets.json, Simulation.cs:168）",
                "石英硬度 maxHardness=10，满级 mining=8 时单块最短耗时 10/1.5^8 = 0.390184s（Simulation.cs:270-273, Farm.cs:1306-1309）",
                constraint,
            ],
            "relaxations": [
                "完全全知所有石英块三维坐标（零勘探、零寻路）",
                "忽略非必要覆土、移动和解释器开销，允许清场撤销其他机的未完动作",
            ],
            "assumptions": [
                "单次普通挖掘仅销毁并收取当前位置 1 块石英，无自然炸药触发爆破钻收集回调（LeaderboardSO.ores/ores_single）",
            ],
            "proof_method": "逐路径必要动作与清场分段，见单榜日志“石英证明”",
            "evidence_script": "local_simulator/bounds/benchmark_bounds.py",
        },
    }


def solve_action_bounds() -> dict[str, Any]:
    """普通地面资源榜。只计必经的成功动作，跳过最后一个收费窗口。"""
    result = {}
    for single in (True, False):
        side, drones = (8, 1) if single else (32, 32)
        crops = 1221 if single else 24415
        # 以 512 为产量单位。单机 51 收必须全为八边，52 收的最小可行面积为 3257。
        pumpkin = 3309 if single else 65169
        for key, actions, rule in (
            ("hay", crops, "每收至多 81920，草再生免费"),
            ("wood", 2 * crops, "树至多 409600，灌木至多 81920，均需种收"),
            ("carrots", 2 * crops, "每株至多 81920，均需种收"),
            ("pumpkins", pumpkin, "每个 s 边方阵至多 512s²min(s,6)，至少种 s² 株并收一次"),
            ("cactus", side * side + 1, "每批 n 株至多 32n²，按总株数平方放宽"),
            ("maze", 303, "每笔至多 32 倍面积，至少 301 笔、一次种灌木及一次建阵"),
        ):
            board = f"lb_{key}" + ("_single" if single else "")
            # 第 i 个半开窗最多 2**i 个执行者。前五窗即使不扣派机也只有 31 个槽。
            windows = actions - 1 if single else 5 + (actions - 32) // drones
            ticks = windows * 200
            constraints = [rule, f"至少 {actions} 个标准动作，最后一窗免费"]
            if single and key in ("wood", "carrots", "cactus"):
                plants = side * side if key == "cactus" else crops
                ticks += (plants - 1) * 200
                constraints.append("相邻有效播种间，保留植株的移动、交换、施肥或自然生长另需至少 200 操作等价时间")
            result[board] = {
                "board": board,
                "global_lower_bound": {
                    "status": "certified",
                    "seconds": ticks * 164610 // 1_000_000 / 1000,
                    "short_tag": "有效播种间隔" if ticks > windows * 200 else "必要动作容量",
                    "objective": "pathwise_lower_bound",
                    "components": {"min_actions": actions, "max_drones": drones, "min_ticks": ticks},
                    "constraints": constraints,
                    "relaxations": ["赠满倍率、最有利随机与免费控制，不计最后窗口冷却"],
                    "assumptions": ["普通资源榜禁挖，原版正常计时与收获倍率"],
                    "proof_method": "见单榜必要工期证明及共用动作窗口推导",
                    "evidence_script": "local_simulator/bounds/benchmark_bounds.py",
                },
            }
    return result


def bamboo_capacity_ms(area: int, drones: int, target: int) -> int:
    """每刀宽免一节，其余须成熟或施肥。取容量仍不足的最后一个整毫秒。"""
    def sufficient(ms: int) -> bool:
        wet = min(ms, area * 10000 // 64)
        # 格微秒。满水前额外生长积分为 12.8 t²，满水后接切线。
        work = area * ms * 1000 + 128 * wet * wet // 10 + 4000 * area * (ms - wet)
        cuts = drones * (1 + ms * 1_000_000 // (33 * 164610))
        growth = work // 999_000 + 8 * ms // 10000
        return 128 * (cuts + 17 * growth) >= target

    lo, hi = 0, 1
    while not sufficient(hi):
        lo, hi = hi, hi * 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if sufficient(mid):
            hi = mid
        else:
            lo = mid
    return lo


def solve_special_bounds() -> dict[str, Any]:
    """按单帽串行、竹节再生、地下动作与重置前置材料分别计价。"""
    result = {}

    def register(key: str, ms: int, tag: str, rule: str, **parts: int) -> None:
        board = "lb_" + key
        result[board] = {
            "board": board,
            "global_lower_bound": {
                "status": "certified",
                "seconds": ms / 1000,
                "short_tag": tag,
                "objective": "pathwise_lower_bound",
                "components": parts,
                "constraints": [rule],
                "relaxations": ["只收必要事件，未计部分免费，赠最有利随机和调度"],
                "assumptions": ["原版正常计时，禁用计时异常与重复结算漏洞"],
                "proof_method": "见对应研究日志的必要工期证明",
                "evidence_script": "local_simulator/bounds/benchmark_bounds.py",
            },
        }

    ticks, move = 200, 400
    for _ in range(1022):
        move -= move * 3 // 100
        ticks += move
    register("dinosaur", ticks * 164610 // 1_000_000, "单帽分段平方界",
             "各段长度平方和至少 1023²，末步免冷却，单位平方工时随长度递减", min_ticks=ticks)
    for suffix, area, drones, bamboo, pushes, towers in (
        ("_single", 64, 1, 25_000_000, 1875, 154), ("", 1024, 32, 500_000_000, 15000, 45),
    ):
        register("bamboo" + suffix, bamboo_capacity_ms(area, drones, bamboo), "竹节再生与供水",
                 "每刀 k²≤1+17(k−1)，累计超出刀数的节数受生长量限制",
                 area=area, max_drones=drones, target=bamboo)
        for name, count, tag, rule in (
            ("mushrooms", pushes, "同色配对容量", "每次成功同色配对至多 16，允许跨层"),
            ("pyramids", towers * 4, "缺柱与收花容量", "每塔至少三列补块并收花，忽略耗电"),
        ):
            ticks = (count - 1) // drones * 200
            register(name + suffix, ticks * 164610 // 1_000_000, tag, rule,
                     min_actions=count, max_drones=drones, min_ticks=ticks)
        register("dynamite" + suffix, 32, "首次揭层前置",
                 "初始无炸药，地表无雷，首次揭层前至少一个收费窗口", min_ticks=200)
    register("treasure_map", 390, "到箱必经深度",
             "首图深度至少 2，另有 8 次必经下降，硬度按 1，每次只计 39 毫秒", depth=10)
    for name in ("fastest_reset", "fastest_underground_reset"):
        register(name, 40000, "首次种植和扩地",
                 "必须取得种植与一扩，共需 80 草，先买一速另付 20 草", hay=80)
    return result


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
    boards.update(solve_action_bounds())
    boards.update(solve_special_bounds())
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
