"""白名单 AI 研发驾驶舱生成器与分层下界校核工具。

设计边界（V2 三模块架构）：
1. 模块 B（信息隔离）：生成 `leaderboard/research_dashboard.md` 时只做白名单字段提取——
   仅从 `leaderboard_progress.json` 读取 `label`/`simulation_seconds`/`evidence`（绝不读自由文本 `simulation_basis`），
   仅从 `load_live_records()` 读取当前账号自有实机成绩（绝不读 `#1` 或排名），
   结合单榜进度表的放行状态、界值与 `leaderboard/bounds_spec.json` 输出零公开榜污染的 AI 研发驾驶舱，并内置正则泄漏拦截。
2. 模块 A（极限研究）内部校核 `--verify-internal`：零接触公开榜缓存，核对本仓库合法模拟与自有实机是否击穿
   全局逐路径下界。族内界另核适用范围，期望界不能用单次观测证伪。
3. 独立外部线索校核 `--audit-external`：仅由人类侧后台运行，将公开榜异常线索写入 `.codex/tmp/bounds_external_audit.md`，
   绝不回流至 AI 研发驾驶舱或 `bounds_spec.json`。
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from decimal import Decimal
import json
from pathlib import Path
import re
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
SRC_ROOT = REPO_ROOT / "game_mcp" / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from tfwr_orchestrator.config import (  # noqa: E402
    LEADERBOARD_BOUNDS_SPEC_PATH,
    LEADERBOARD_CACHE_PATH,
    LEADERBOARD_LOCAL_PROGRESS_PATH,
    LEADERBOARD_RESEARCH_DASHBOARD_PATH,
    LEADERBOARD_SCRIPT_ROOT,
)
from tfwr_orchestrator.leaderboard_batch import load_live_records  # noqa: E402

BOARD_ORDER: list[str] = [
    # 常规榜（玩法成对）
    "lb_hay_single",
    "lb_hay",
    "lb_wood_single",
    "lb_wood",
    "lb_carrots_single",
    "lb_carrots",
    "lb_pumpkins_single",
    "lb_pumpkins",
    "lb_cactus_single",
    "lb_cactus",
    "lb_dinosaur",
    "lb_maze_single",
    "lb_maze",
    "lb_sunflowers_single",
    "lb_sunflowers",
    "lb_fastest_reset",
    # 地下榜（玩法成对）
    "lb_rice_single",
    "lb_rice",
    "lb_bamboo_single",
    "lb_bamboo",
    "lb_ores_single",
    "lb_ores",
    "lb_mushrooms_single",
    "lb_mushrooms",
    "lb_dynamite_single",
    "lb_dynamite",
    "lb_treasure_map",
    "lb_pyramids_single",
    "lb_pyramids",
    "lb_fastest_underground_reset",
]

RNG_CLASS_LABELS = {
    "static_terrain": "静态地形",
    "action_driven_stream": "动作随机流",
    "state_dependent_event": "状态依赖随机",
    "mixed": "混合随机",
}

PRIORITY_LABELS = {
    "P1": "P1 优先",
    "P2": "P2 次优先",
    "P3": "P3 定大方向",
    "P4": "P4 暂缓",
}

PRIORITY_ORDER = {"P1": 1, "P2": 2, "P3": 3, "P4": 4}

# 白名单盲测防泄漏硬断言：AI 研发驾驶舱中严禁出现公开榜名次/第一名等字样。
LEAK_PATTERNS = [
    re.compile(r"#\s*\d+"),
    re.compile(r"top\s*1", re.IGNORECASE),
    re.compile(r"公开榜首|世界第一|公开第一|全服第一|超\s*#?1|排名"),
]


def format_clock(seconds: float | None) -> str:
    if seconds is None:
        return "—"
    m = int(seconds // 60)
    rem = seconds - m * 60
    return f"{m}:{rem:06.3f}"


def load_whitelist_progress() -> dict[str, dict[str, Any]]:
    """严格白名单读取本地模拟进度：只取 label / simulation_seconds / evidence，丢弃自由文本。"""
    raw = json.loads(LEADERBOARD_LOCAL_PROGRESS_PATH.read_text(encoding="utf-8"))
    out: dict[str, dict[str, Any]] = {}
    for board, entry in (raw.get("boards") or {}).items():
        sim = entry.get("simulation_seconds")
        out[board] = {
            "label": str(entry.get("label") or board),
            "simulation_seconds": float(sim) if isinstance(sim, (int, float)) else None,
            "evidence": str(entry.get("evidence") or f"research/{board}/README.md"),
        }
    return out


def load_bounds_spec() -> dict[str, Any]:
    return json.loads(LEADERBOARD_BOUNDS_SPEC_PATH.read_text(encoding="utf-8"))


def format_bound_cell(bound: dict[str, Any] | None, *, prefix: str = "≥") -> str:
    if not bound:
        return "未建立"
    status = bound.get("status", "unestablished")
    sec = bound.get("seconds")
    if status == "certified" and isinstance(sec, (int, float)):
        tag = f"（{bound['short_tag']}）" if bound.get("short_tag") else ""
        return f"{prefix}{format_clock(float(sec))}{tag}"
    if status == "invalidated":
        return "已证伪(待复查)"
    if status == "loose" and isinstance(sec, (int, float)):
        return f"松界 {prefix}{format_clock(float(sec))}"
    return "未建立"


def best_legal_time(sim_s: float | None, own_live_s: float | None) -> float | None:
    vals = [v for v in (sim_s, own_live_s) if isinstance(v, (int, float))]
    return min(vals) if vals else None


STAGES = ("L0.1", "L0.2", "L0.3", "L1", "L2", "L3", "L4")


def read_proof_progress(path: Path, build: str, lower: Decimal | None) -> tuple[str, Decimal | None, Decimal | None, Decimal | None]:
    """只取首个进度表的状态和数值，不把研究日志原文带入驾驶舱。"""
    states = ("已证", "待证", "阻断") if path.name == "README.zh-CN.md" else ("Proved", "Open", "Blocked")
    current = "完成"
    target = upper = tolerance = None
    with path.open(encoding="utf-8") as doc:
        for line in doc:
            if line.startswith("### "):
                break
        header = next((line for line in doc if line.strip()), "")
        if not build or f"`{build}`" not in header or f"`{path.parent.name}`" not in header:
            raise ValueError(f"{path} 榜键或游戏指纹不符")
        for line in doc:
            if line.startswith("| --- |"):
                break
            if line.startswith("##"):
                raise ValueError(f"{path} 缺少推榜进度表")
        for stage in STAGES:
            row = next(doc, "").strip().strip("|").split("|", 2)
            if len(row) != 3 or row[0].strip() != stage:
                raise ValueError(f"{path} 缺少 {stage} 或层次顺序错误")
            status, evidence = row[1].strip(), row[2].strip()
            if current != "完成":
                if status != states[2]:
                    raise ValueError(f"{path} {current} 未通过，{stage} 必须阻断")
                continue
            if status == states[1]:
                current = stage
                continue
            if status != states[0] or not re.search(r"\[[^\]]+\]\(\S+\)", evidence):
                raise ValueError(f"{path} {stage} 状态错误或缺少证据链接")
            if stage == "L0.1":
                match = re.search(r"ε=(\d+(?:\.\d+)?)(?![\w.])", evidence)
                if not match:
                    raise ValueError(f"{path} 缺少预先登记的 ε（游戏秒）")
                tolerance = Decimal(match[1])
            if stage == "L0.2" and lower is None:
                raise ValueError(f"{path} 缺少当前游戏版本的认证全局下界")
            if stage == "L0.3":
                match = re.search(r"(?:^| )T=(\d+(?:\.\d+)?)(?= |$)", evidence)
                if not match or len(set(re.findall(r"\[[^\]]+\]\((\S+?)\)", evidence))) < 2:
                    raise ValueError(f"{path} 缺少工程目标 T 或独立的路线比较、可行性证据链接")
                target = Decimal(match[1])
                if lower is None or target <= 0 or target < lower:
                    raise ValueError(f"{path} 工程目标无效或低于全局下界")
                if "U=" in evidence:
                    bound = re.search(r"(?:^| )U=(\d+(?:\.\d+)?) +ε=(\d+(?:\.\d+)?)(?= |$)", evidence)
                    if not bound or Decimal(bound[2]) != tolerance:
                        raise ValueError(f"{path} 上界格式错误或与 L0.1 登记的 ε 不一致")
                    upper = Decimal(bound[1])
                    if upper < target:
                        raise ValueError(f"{path} 工程目标比同策略的认证上界更慢")
    return current, target, upper, tolerance


def proof_summary(key: str, board: dict[str, Any], build: str) -> tuple[str, str]:
    bound = board.get("global_lower_bound") or {}
    lower = None
    if bound.get("status") == "certified":
        if bound.get("game_build") != build.removeprefix("Core:"):
            raise ValueError(f"{key} 下界证明与游戏版本不一致")
        lower = Decimal(str(bound["seconds"]))
        if not lower.is_finite() or lower < 0:
            raise ValueError(f"{key} 下界秒数无效")
    folder = REPO_ROOT / "leaderboard" / "research" / key
    progress = read_proof_progress(folder / "README.zh-CN.md", build, lower)
    if read_proof_progress(folder / "README.md", build, lower) != progress:
        raise ValueError(f"{key} 中英文证明进度或目标不一致")
    stage, target, upper, tolerance = progress
    if target is None and (board.get("locked_paradigm") or board.get("paradigm_stage") == "aligned_tuning"):
        raise ValueError(f"{key} 目标未证，不能锁定路线")
    if (board.get("priority") == "P4" or board.get("paradigm_stage") == "paused_near_limit"
            or board.get("research_status") == "near_global_limit"):
        if (stage != "完成" or upper is None or lower is None or tolerance is None
                or upper - lower > tolerance):
            raise ValueError(f"{key} 缺少完整验收或全局精度证明，不得判近限")
    if target is None or lower is None:
        return stage, "待比较"
    detail = f"，U={upper}s，Δ={upper-lower}s" if upper is not None else ""
    return stage, f"T={target}s{detail}"


def render_dashboard(spec: dict[str, Any], progress: dict[str, dict[str, Any]], own_live: dict[str, dict[str, Any]]) -> str:
    boards_spec = spec["boards"]
    if set(boards_spec) != set(BOARD_ORDER) or any(
        b.get("category") not in ("normal", "underground") for b in boards_spec.values()
    ):
        raise ValueError("榜单清单或分类不完整")
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    build = spec["game_build"]
    lines = [
        "# AI 研发驾驶舱（白名单盲测视图）",
        "",
        f"{now_utc} ｜ {build} ｜ [极限档案](bounds_spec.json) ｜ [逐层证明与放行](research/README.zh-CN.md#逐层证明与放行)",
        "",
        "点击榜名查看证明。当前层是首个缺口，只能处理该层。L0.3 比较主要路线并证明可行性，L1 核准预算后才可写候选。",
        "",
        "L 是所有合法策略的用时下界。T 是待兑现的工程目标。U 是另行证明的策略上界，Δ=U−L 只用于判断全局差距。模拟均值与自有实机纪录仅供回查。",
        "",
    ]
    for category, title in (("normal", "常规排行榜"), ("underground", "地下排行榜")):
        keys = [k for k in BOARD_ORDER if boards_spec[k]["category"] == category]
        keys.sort(key=lambda k: PRIORITY_ORDER[boards_spec[k]["priority"]])
        lines.extend([
            f"## {title}（{len(keys)} 榜）",
            "",
            "| 榜单 | 当前层 | 全局下界 L | 工程目标 T | 待证命题或获准任务 | 模拟 / 自有实机 | 随机类型 | 优先级 |",
            "| --- | --- | ---: | ---: | --- | ---: | --- | --- |",
        ])
        for key in keys:
            board = boards_spec[key]
            stage, target = proof_summary(key, board, build)
            label = board.get("label") or key
            link = f"[{label}](research/{key}/README.zh-CN.md#推榜进度)"
            lower = format_bound_cell(board.get("global_lower_bound"))
            sim = format_clock((progress.get(key) or {}).get("simulation_seconds"))
            live = format_clock((own_live.get(key) or {}).get("live_seconds"))
            rng = RNG_CLASS_LABELS.get(board.get("rng_class"), "未分类")
            priority = PRIORITY_LABELS[board["priority"]]
            lines.append(
                f"| {link} | {stage} | {lower} | {target} | {board['bottleneck_next']} | {sim} / {live} | {rng} | {priority} |"
            )
        lines.append("")

    text = "\n".join(lines)
    # 白名单防泄漏硬门禁
    for pat in LEAK_PATTERNS:
        m = pat.search(text)
        if m:
            raise RuntimeError(f"白名单盲测门禁拦截：研发驾驶舱出现禁止模式 {pat.pattern!r} -> {m.group(0)!r}")
    return text


def verify_internal(spec: dict[str, Any], progress: dict[str, dict[str, Any]], own_live: dict[str, dict[str, Any]]) -> int:
    """核对内部观测、全局逐路径界与上下层下界的关系。"""
    boards_spec = spec.get("boards") or {}
    violations: list[str] = []
    checked = 0
    for key in BOARD_ORDER:
        b = boards_spec.get(key) or {}
        sim_s = (progress.get(key) or {}).get("simulation_seconds")
        own_s = (own_live.get(key) or {}).get("live_seconds")
        cur_s = best_legal_time(sim_s, own_s)
        if cur_s is None:
            continue
        for field, kind in (("global_lower_bound", "全局可证底"), ("family_lower_bound", "策略族底")):
            bound = b.get(field) or {}
            if bound.get("status") != "certified":
                continue
            sec = bound.get("seconds")
            if not isinstance(sec, (int, float)):
                violations.append(f"{key} {kind} 标为 certified 但缺少数值 seconds")
                continue
            checked += 1
            # 只有逐路径界能由单场成绩直接证伪。族内证明还须人工确认实测属于同一策略族。
            if (field == "global_lower_bound" and bound.get("objective") == "pathwise_lower_bound"
                    and cur_s + 1e-6 < float(sec)):
                violations.append(
                    f"INVALIDATED: {key} {kind} ({sec:.3f}s) 被本仓库合法实测 ({cur_s:.3f}s) 击穿！请立即撤销证明并重查约束。"
                )
        # 一致性检查：若全局底与策略族底同时 certified，必须满足 global <= family
        gb = b.get("global_lower_bound") or {}
        fb = b.get("family_lower_bound") or {}
        if gb.get("status") == "certified" and fb.get("status") == "certified":
            if float(gb["seconds"]) > float(fb["seconds"]) + 1e-6:
                violations.append(
                    f"INCONSISTENT: {key} 全局底 ({gb['seconds']:.3f}s) > 策略族底 ({fb['seconds']:.3f}s)，违反单调性！"
                )

    if violations:
        for v in violations:
            print(v, file=sys.stderr)
        return 1
    print(f"INTERNAL_VERIFY_OK: 已核验 {checked} 项已证下界，未发现全局逐路径界冲突或层级倒置。")
    return 0


def audit_external(spec: dict[str, Any], out_path: Path) -> int:
    """独立人类侧外部线索校核（输出至 .codex/tmp，绝不写回 AI 驾驶舱）。"""
    if not LEADERBOARD_CACHE_PATH.is_file():
        print("公开榜缓存不存在，跳过外部线索校核。")
        return 0
    cache = json.loads(LEADERBOARD_CACHE_PATH.read_text(encoding="utf-8"))
    top1_map: dict[str, float] = {}
    for b in cache.get("boards") or []:
        sc = b.get("script")
        entries = b.get("entries") or []
        if sc and entries and isinstance(entries[0].get("time_ms"), (int, float)):
            top1_map[sc] = entries[0]["time_ms"] / 1000.0

    anomalies: list[str] = []
    boards_spec = spec.get("boards") or {}
    for key in BOARD_ORDER:
        b = boards_spec.get(key) or {}
        gb = b.get("global_lower_bound") or {}
        if gb.get("status") != "certified" or not isinstance(gb.get("seconds"), (int, float)):
            continue
        t1 = top1_map.get(key)
        if t1 is not None and t1 < float(gb["seconds"]):
            anomalies.append(
                f"- `{key}`：全局可证底 `{float(gb['seconds']):.3f}s` 高于外部公开历史最佳 `{t1:.3f}s`。"
                "性质：外部异常线索（可能因旧版本/样本方差/遗漏合法机制，须人工复查源码后再决定是否修订约束，禁止直接回流数值给 AI）。"
            )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    body = [
        "# 外部公开成绩孤立审计报告（仅人类侧可读）",
        "",
        f"审计时间：`{now_utc}`",
        "",
        "> 本文件位于 `.codex/tmp/`，严禁纳入 AI 研发上下文。若存在外部异常线索，由人类核查版本与机制后，以纯机制事实修订 `bounds_spec.json`。",
        "",
    ]
    if anomalies:
        body.extend(["## 发现外部异常线索", ""] + anomalies + [""])
    else:
        body.extend(["## 结果", "", "当前所有已证全局下界均未与外部公开记录产生冲突。", ""])
    out_path.write_text("\n".join(body), encoding="utf-8")
    print(f"EXTERNAL_AUDIT_WRITTEN: {out_path} (anomalies={len(anomalies)})")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="生成白名单 AI 研发驾驶舱并执行分层下界校验。")
    parser.add_argument("--build", action="store_true", help="重建 leaderboard/research_dashboard.md")
    parser.add_argument("--verify-internal", action="store_true", help="执行零公开榜内部下界强证伪校验")
    parser.add_argument("--audit-external", action="store_true", help="执行人类侧独立外部线索校核（输出到 .codex/tmp）")
    parser.add_argument(
        "--external-out",
        type=Path,
        default=REPO_ROOT / ".codex" / "tmp" / "bounds_external_audit.md",
        help="外部线索审计报告输出路径",
    )
    args = parser.parse_args(argv)
    if not (args.build or args.verify_internal or args.audit_external):
        args.build = True
        args.verify_internal = True

    spec = load_bounds_spec()
    progress = load_whitelist_progress()
    own_live = load_live_records()

    rc = 0
    md = ""
    if args.build or args.verify_internal:
        try:
            md = render_dashboard(spec, progress, own_live)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
    if args.verify_internal:
        rc = verify_internal(spec, progress, own_live)
    if args.build and rc == 0:
        LEADERBOARD_RESEARCH_DASHBOARD_PATH.write_text(md, encoding="utf-8")
        print(f"DASHBOARD_WRITTEN: {LEADERBOARD_RESEARCH_DASHBOARD_PATH}")
    if args.audit_external:
        rc = max(rc, audit_external(spec, args.external_out))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
