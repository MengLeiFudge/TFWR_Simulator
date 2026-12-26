"""白名单 AI 研发驾驶舱生成器与分层下界校核工具。

设计边界（V2 三模块架构）：
1. 模块 B（信息隔离）：生成 `leaderboard/research_dashboard.md` 时只做白名单字段提取——
   仅从 `leaderboard_progress.json` 读取 `label`/`simulation_seconds`/`evidence`（绝不读自由文本 `simulation_basis`），
   仅从 `load_live_records()` 读取当前账号自有实机成绩（绝不读 `#1` 或排名），
   结合 `leaderboard/bounds_spec.json` 输出零公开榜污染的 AI 研发驾驶舱，并内置正则泄漏拦截。
2. 模块 A（极限研究）内部校核 `--verify-internal`：零接触公开榜缓存，核对本仓库合法模拟与自有实机是否击穿
   `global_lower_bound` 或 `family_lower_bound`；若击穿则立即报警并要求撤销对应证明。
3. 独立外部线索校核 `--audit-external`：仅由人类侧后台运行，将公开榜异常线索写入 `.codex/tmp/bounds_external_audit.md`，
   绝不回流至 AI 研发驾驶舱或 `bounds_spec.json`。
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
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

RESEARCH_STATUS_LABELS = {
    "active_optimization": "活跃优化",
    "near_family_limit": "策略族近限(转探索)",
    "near_global_limit": "已证近全局极限",
    "paused_no_lead": "暂无有效方向(暂缓)",
}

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


def format_oracle_cell(oracle: dict[str, Any] | None) -> str:
    if not oracle or oracle.get("status") in (None, "none", "unestablished"):
        return "—"
    sec = oracle.get("seconds")
    if isinstance(sec, (int, float)):
        tag = f"（{oracle['short_tag']}）" if oracle.get("short_tag") else ""
        return f"{format_clock(float(sec))}{tag}"
    return "—"


def format_gap_cell(current_s: float | None, bound: dict[str, Any] | None) -> str:
    if current_s is None or not bound:
        return "—"
    if bound.get("status") not in ("certified", "loose"):
        return "—"
    sec = bound.get("seconds")
    if not isinstance(sec, (int, float)) or sec <= 0:
        return "—"
    diff = current_s - float(sec)
    pct = (current_s / float(sec) - 1.0) * 100.0
    sign = "+" if diff >= 0 else ""
    return f"{sign}{diff:.2f}s（{sign}{pct:.1f}%）"


def best_legal_time(sim_s: float | None, own_live_s: float | None) -> float | None:
    vals = [v for v in (sim_s, own_live_s) if isinstance(v, (int, float))]
    return min(vals) if vals else None


def render_dashboard(spec: dict[str, Any], progress: dict[str, dict[str, Any]], own_live: dict[str, dict[str, Any]]) -> str:
    boards_spec: dict[str, Any] = spec.get("boards") or {}
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    game_build = spec.get("game_build", "unknown")

    lines: list[str] = [
        "# AI 研发驾驶舱（白名单盲测视图）",
        "",
        f"生成时间：`{now_utc}` ｜ 游戏核心指纹：`{game_build}` ｜ 数据源：[bounds_spec.json](bounds_spec.json) + 白名单本地模拟与账号自有实机时间。",
        "",
        "> 本表为 AI 推榜、L0–L3 查账、换范式与停机决策的**唯一准入面板**，严格隔离一切外部公开成绩。严禁将神谕参考（$O_h$）或未证明启发式视作硬下界；允许诚实标为“未建立”。",
        "",
        "## 口径说明",
        "",
        "- **当前合法最优**：取本地有效模拟均值与当前账号自有实机纪录中的较快者（仅内部记录，零外部参照）。",
        "- **全局可证底（$L_{\\text{global}}$）**：由真实必要约束松弛证明的理论下界，任何合法策略不可低于该值；未完成数学/求解器证明者标 `未建立`。",
        "- **策略族底（$L_{\\text{family}}$）**：限定当前架构/路线族后的可证下界；当前耗时贴近该值而全局仍有空间时，立即停止旧结构微调并转入新范式探索。",
        "- **神谕参考（$O_h$）**：放宽信息、算力或切换新拓扑后的可行解/反事实参考，**只用于发现机会，绝不当作不可突破的下界**。",
        "- **可兑现假设（双通道）**：`[确定]` 已有明确合法实现路径与实测证据的改善项；`[探索]` 面向新拓扑/新机制的专项探索项。",
        "",
    ]

    def emit_table(title: str, board_keys: list[str]) -> None:
        lines.extend(
            [
                f"## {title}",
                "",
                "| 榜单 | 随机类型 | 当前合法最优（模拟 / 自有实机） | 全局可证底 | 策略族底 | 距策略族底 | 神谕参考 | 研发状态 | 主导假设（确定 / 探索） |",
                "| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |",
            ]
        )
        for key in board_keys:
            p = progress.get(key) or {}
            b = boards_spec.get(key) or {}
            live_rec = own_live.get(key) or {}
            label = b.get("label") or p.get("label") or key
            sim_s = p.get("simulation_seconds")
            own_s = live_rec.get("live_seconds")
            cur_s = best_legal_time(sim_s, own_s)

            rng_text = RNG_CLASS_LABELS.get(b.get("rng_class", ""), b.get("rng_class", "未分类"))
            cur_cell = f"**{format_clock(cur_s)}**（{format_clock(sim_s)} / {format_clock(own_s)}）"
            g_cell = format_bound_cell(b.get("global_lower_bound"))
            f_cell = format_bound_cell(b.get("family_lower_bound"))
            f_gap = format_gap_cell(cur_s, b.get("family_lower_bound"))
            o_cell = format_oracle_cell(b.get("oracle_reference"))
            status_text = RESEARCH_STATUS_LABELS.get(b.get("research_status", ""), "待评估")

            hyps = b.get("hypotheses") or []
            if hyps:
                top_items = []
                for h in hyps[:2]:
                    prefix = "[确定]" if h.get("track") == "deterministic" else "[探索]"
                    gain = h.get("expected_gain") or "待量化"
                    top_items.append(f"{prefix}{h.get('title', '')}（{gain}）")
                hyp_cell = "；".join(top_items)
            else:
                hyp_cell = "待补三套账与约束建模"

            doc_link = f"[{label}](research/{key}/README.md)"
            lines.append(
                f"| {doc_link} | {rng_text} | {cur_cell} | {g_cell} | {f_cell} | {f_gap} | {o_cell} | {status_text} | {hyp_cell} |"
            )
        lines.append("")

    normal_keys = [k for k in BOARD_ORDER if (boards_spec.get(k) or {}).get("category") != "underground"]
    underground_keys = [k for k in BOARD_ORDER if (boards_spec.get(k) or {}).get("category") == "underground"]
    emit_table("常规排行榜（16 榜）", normal_keys)
    emit_table("地下排行榜（14 榜）", underground_keys)

    # 双通道活跃假设总表（按具体假设而非空洞理论差排期）
    det_rows: list[tuple[str, str, dict[str, Any]]] = []
    exp_rows: list[tuple[str, str, dict[str, Any]]] = []
    for key in BOARD_ORDER:
        b = boards_spec.get(key) or {}
        label = b.get("label") or (progress.get(key) or {}).get("label") or key
        for h in b.get("hypotheses") or []:
            if h.get("track") == "deterministic":
                det_rows.append((key, label, h))
            else:
                exp_rows.append((key, label, h))

    lines.extend(["## 独立研发决策双通道", ""])
    lines.extend(
        [
            "### 通道一：确定性改善（已有三套账/反事实证据与明确合法路径）",
            "",
            "| 榜单 | 假设 | 证据来源 | 预计合法净收益 | 研发成本 | 停机/验证门槛 |",
            "| --- | --- | --- | ---: | --- | --- |",
        ]
    )
    if det_rows:
        for key, label, h in det_rows:
            lines.append(
                f"| [{label}](research/{key}/README.md) | {h.get('title', '')} | {h.get('evidence', '')} | {h.get('expected_gain', '待量化')} | {h.get('cost', '中')} | {h.get('stop_rule', 'fast_screen 配对显著提速')} |"
            )
    else:
        lines.append("| — | 暂无已登记确定性假设 | — | — | — | — |")
    lines.append("")

    lines.extend(
        [
            "### 通道二：新范式探索（策略族近限或机制/拓扑缺口专项突破）",
            "",
            "| 榜单 | 探索方向 | 触发依据（策略族底 / 神谕 / 关键路径） | 潜力窗口 | 研发成本 | 止损条件 |",
            "| --- | --- | --- | ---: | --- | --- |",
        ]
    )
    if exp_rows:
        for key, label, h in exp_rows:
            lines.append(
                f"| [{label}](research/{key}/README.md) | {h.get('title', '')} | {h.get('evidence', '')} | {h.get('expected_gain', '待量化')} | {h.get('cost', '高')} | {h.get('stop_rule', '先用离线约束/反事实证伪，不盲写脚本')} |"
            )
    else:
        lines.append("| — | 暂无已登记探索假设 | — | — | — | — |")
    lines.append("")

    text = "\n".join(lines)
    # 白名单防泄漏硬门禁
    for pat in LEAK_PATTERNS:
        m = pat.search(text)
        if m:
            raise RuntimeError(f"白名单盲测门禁拦截：研发驾驶舱出现禁止模式 {pat.pattern!r} -> {m.group(0)!r}")
    return text


def verify_internal(spec: dict[str, Any], progress: dict[str, dict[str, Any]], own_live: dict[str, dict[str, Any]]) -> int:
    """内部强证伪校验：严禁读公开榜；若本仓库合法实测击穿任何 certified 下界则报错。"""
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
            # 允许 0.05s 的随机抽样波动容差仅作提示；若明确低于下界即触发确定性/统计冲突告警
            if cur_s + 1e-6 < float(sec):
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
    print(f"INTERNAL_VERIFY_OK: 已核验 {checked} 项已证下界，全部满足合法实测约束与单调性。")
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
    if args.build:
        md = render_dashboard(spec, progress, own_live)
        LEADERBOARD_RESEARCH_DASHBOARD_PATH.write_text(md, encoding="utf-8")
        print(f"DASHBOARD_WRITTEN: {LEADERBOARD_RESEARCH_DASHBOARD_PATH}")
    if args.verify_internal:
        rc = max(rc, verify_internal(spec, progress, own_live))
    if args.audit_external:
        rc = max(rc, audit_external(spec, args.external_out))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
