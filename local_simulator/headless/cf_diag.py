"""联合反事实敏感性与交互收益诊断工具（三套账之第三套：反事实敏感性账）。

对同一组固定种子运行基线、单因素干预（--vm-scale / --act-cost / --poll-ripe）
与成对联合干预，按种子配对计算：
  - 单因素净收益 G_A = T - T_A
  - 联合净收益   G_{AB} = T - T_{AB}
  - 交互项       I_{A,B} = T_A + T_B - T - T_{AB} = G_{AB} - (G_A + G_B)
    * I > 0：协同（两项瓶颈并存，须一起突破才能释放真实工期）
    * I < 0：重叠/相互吸收（两项消除同一段等待或竞争同一瓶颈，绝不可线性相加）
    * I ≈ 0：当前窗口内近似独立
"""
from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
SESSION_PY = REPO_ROOT / "local_simulator" / "headless" / "session.py"
SUBPROCESS_NO_WINDOW = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0


def run_case(
    script: str,
    leaderboard: str,
    seed_start: int,
    sample_runs: int,
    backend: str,
    extra_tokens: list[str],
    out_json: Path,
    wall_seconds: float,
) -> dict[str, Any]:
    cmd = [
        sys.executable,
        str(SESSION_PY),
        script,
        "--leaderboard",
        leaderboard,
        "--seed-start",
        str(seed_start),
        "--sample-runs",
        str(sample_runs),
        "--backend",
        backend,
        "--total-wall-seconds",
        str(wall_seconds),
        "--output",
        str(out_json),
    ]
    if extra_tokens:
        cmd.append("--extra=" + " ".join(extra_tokens))
    proc = subprocess.run(
        cmd,
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        creationflags=SUBPROCESS_NO_WINDOW,
    )
    if not out_json.is_file():
        raise RuntimeError(f"session.py 未产出报告（rc={proc.returncode}）:\n{proc.stderr[-800:]}")
    return json.loads(out_json.read_text(encoding="utf-8"))


def extract_seed_times(report: dict[str, Any]) -> tuple[dict[int, float], list[int]]:
    times: dict[int, float] = {}
    failed: list[int] = []
    for row in report.get("detail") or []:
        seed = int(row["seed"])
        if row.get("state_complete") and row.get("goal_reached") and isinstance(row.get("game_seconds"), (int, float)):
            times[seed] = float(row["game_seconds"])
        else:
            failed.append(seed)
    return times, failed


def parse_factor(raw: str) -> tuple[str, list[str]]:
    if "=" not in raw:
        raise argparse.ArgumentTypeError(f"--factor 需为 NAME=ARGS 形式: {raw}")
    name, spec = raw.split("=", 1)
    name = name.strip()
    if not name:
        raise argparse.ArgumentTypeError(f"空因子名: {raw}")
    return name, shlex.split(spec)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="运行单项及成对联合反事实敏感性诊断。")
    parser.add_argument("script", help="待诊断脚本路径（相对仓库根或绝对路径）")
    parser.add_argument("--leaderboard", required=True, help="排行榜名称（如 sunflowers / dynamite / pyramids）")
    parser.add_argument("--seed-start", type=int, default=1, help="起始固定种子（默认 1）")
    parser.add_argument("--sample-runs", type=int, default=4, help="连续固定种子数量（默认 4）")
    parser.add_argument("--backend", default="auto", choices=["auto", "rust", "csharp"], help="模拟器后端")
    parser.add_argument("--wall-seconds", type=float, default=60.0, help="单组最大墙钟秒数")
    parser.add_argument(
        "--factor",
        action="append",
        default=[],
        help="单因素反事实定义，格式 NAME=EXTRA_ARGS，例如 vm50='--vm-scale 0.5'（可重复）",
    )
    parser.add_argument(
        "--pair",
        action="append",
        default=[],
        help="成对联合干预，格式 NAME_A+NAME_B（可重复）",
    )
    parser.add_argument("--work-dir", type=Path, default=REPO_ROOT / ".codex" / "tmp" / "cf_diag", help="临时报告目录")
    parser.add_argument("--json", type=Path, help="输出汇总 JSON 路径")
    args = parser.parse_args(argv)

    seeds = list(range(args.seed_start, args.seed_start + args.sample_runs))
    factors: dict[str, list[str]] = {}
    for raw in args.factor:
        name, tokens = parse_factor(raw)
        factors[name] = tokens
    pairs: list[tuple[str, str]] = []
    for raw in args.pair:
        if "+" not in raw:
            raise SystemExit(f"--pair 需为 A+B 格式: {raw}")
        a, b = [x.strip() for x in raw.split("+", 1)]
        if a not in factors or b not in factors:
            raise SystemExit(f"--pair 引用了未定义因子: {raw}")
        pairs.append((a, b))

    args.work_dir.mkdir(parents=True, exist_ok=True)
    base_rep = run_case(
        args.script, args.leaderboard, args.seed_start, args.sample_runs, args.backend, [], args.work_dir / "base.json", args.wall_seconds
    )
    base_times, base_failed = extract_seed_times(base_rep)
    if not base_times:
        raise SystemExit(f"基线全部种子失败: failed={base_failed}")
    base_mean = sum(base_times.values()) / len(base_times)

    single_results: dict[str, dict[str, Any]] = {}
    single_times: dict[str, dict[int, float]] = {}
    for name, tokens in factors.items():
        rep = run_case(
            args.script,
            args.leaderboard,
            args.seed_start,
            args.sample_runs,
            args.backend,
            tokens,
            args.work_dir / f"f_{name}.json",
            args.wall_seconds,
        )
        tmap, failed = extract_seed_times(rep)
        single_times[name] = tmap
        common = sorted(set(base_times) & set(tmap))
        gains = [base_times[s] - tmap[s] for s in common]
        mean_t = sum(tmap[s] for s in common) / len(common) if common else None
        mean_gain = sum(gains) / len(gains) if gains else None
        single_results[name] = {
            "extra": tokens,
            "common_seeds": len(common),
            "failed_seeds": failed,
            "mean_seconds": mean_t,
            "gain_seconds": mean_gain,
            "gain_pct": (mean_gain / base_mean * 100.0) if (mean_gain is not None and base_mean > 0) else None,
            "wins": sum(1 for g in gains if g > 0),
        }

    pair_results: list[dict[str, Any]] = []
    for a, b in pairs:
        tokens = factors[a] + factors[b]
        rep = run_case(
            args.script,
            args.leaderboard,
            args.seed_start,
            args.sample_runs,
            args.backend,
            tokens,
            args.work_dir / f"p_{a}_{b}.json",
            args.wall_seconds,
        )
        tmap, failed = extract_seed_times(rep)
        common = sorted(set(base_times) & set(single_times[a]) & set(single_times[b]) & set(tmap))
        if common:
            g_a = sum(base_times[s] - single_times[a][s] for s in common) / len(common)
            g_b = sum(base_times[s] - single_times[b][s] for s in common) / len(common)
            g_ab = sum(base_times[s] - tmap[s] for s in common) / len(common)
            inter = g_ab - (g_a + g_b)
            mean_ab = sum(tmap[s] for s in common) / len(common)
            if inter > 0.05:
                relation = "synergy"
            elif inter < -0.05:
                relation = "overlap"
            else:
                relation = "near_independent"
        else:
            g_a = g_b = g_ab = inter = mean_ab = None
            relation = "incomparable"
        pair_results.append(
            {
                "pair": f"{a}+{b}",
                "extra": tokens,
                "common_seeds": len(common),
                "failed_seeds": failed,
                "mean_seconds": mean_ab,
                "gain_a": g_a,
                "gain_b": g_b,
                "gain_ab": g_ab,
                "interaction_i_ab": inter,
                "relation": relation,
            }
        )

    summary = {
        "script": args.script,
        "leaderboard": args.leaderboard,
        "backend": base_rep.get("backend"),
        "seeds": seeds,
        "baseline": {
            "mean_seconds": base_mean,
            "ok_seeds": len(base_times),
            "failed_seeds": base_failed,
        },
        "singles": single_results,
        "pairs": pair_results,
    }
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"=== 反事实敏感性诊断: {args.leaderboard} ({base_rep.get('backend')}, seeds={seeds}) ===")
    print(f"基线均值: {base_mean:.3f}s (ok={len(base_times)}/{len(seeds)})")
    for name, res in single_results.items():
        if res["gain_seconds"] is not None:
            print(
                f"  [单因素] {name:16s}: {res['mean_seconds']:.3f}s  G={res['gain_seconds']:+.3f}s ({res['gain_pct']:+.2f}%)  ok={res['common_seeds']}/{len(seeds)}"
            )
        else:
            print(f"  [单因素] {name:16s}: 不可比 failed={res['failed_seeds']}")
    for pr in pair_results:
        if pr["gain_ab"] is not None:
            print(
                f"  [联合]   {pr['pair']:16s}: {pr['mean_seconds']:.3f}s  G_ab={pr['gain_ab']:+.3f}s  "
                f"G_a+G_b={pr['gain_a'] + pr['gain_b']:+.3f}s  I_ab={pr['interaction_i_ab']:+.3f}s ({pr['relation']})"
            )
        else:
            print(f"  [联合]   {pr['pair']:16s}: 不可比 failed={pr['failed_seeds']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
