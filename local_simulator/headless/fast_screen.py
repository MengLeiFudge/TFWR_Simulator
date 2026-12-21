"""L2 轻量硬门禁筛选器：先语法、再 2 种子快筛早停、通过才进小样本复核。"""
import argparse
import json
import math
from pathlib import Path
import statistics
import subprocess
import sys
import time

from command_job import MAX_SECONDS, own_process_tree
from pair_report import failure as pair_failure, stats as pair_stats
from rust_backend import RUST_BACKEND_NAME

ROOT = Path(__file__).resolve().parents[2]
HEADLESS = Path(__file__).resolve().parent
ASSEMBLY = HEADLESS / 'bin/Release/net10.0/TFWRSimulator.dll'
SESSION = HEADLESS / 'session.py'


def run_syntax_check(dotnet, script, remaining):
    started = time.monotonic()
    try:
        proc = subprocess.run(
            [dotnet, str(ASSEMBLY.relative_to(ROOT)), str(script), '--syntax-only'],
            cwd=ROOT, capture_output=True, text=True, encoding='utf-8-sig',
            timeout=remaining, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    except subprocess.TimeoutExpired:
        return False, round(time.monotonic() - started, 2), '语法检查超过剩余批次时间'
    elapsed = round(time.monotonic() - started, 2)
    if proc.returncode != 0:
        return False, elapsed, (proc.stderr or proc.stdout).strip()[:400]
    try:
        data = json.loads(proc.stdout)
        ok = data.get('stop_reason') == 'syntax_valid' and data.get('error') is None
        return ok, elapsed, data.get('error') or data.get('stop_reason')
    except ValueError:
        return False, elapsed, proc.stdout.strip()[:400]


def run_session(script, board, sample_runs, seed_start, run_seconds, wall_seconds,
                total_wall_seconds, output_path, dotnet, extra, backend='auto', fail_fast=False,
                stop_if_slower_than=None, min_screen_runs=2, slower_margin=0.0):
    pending = output_path.with_suffix(f'.{time.time_ns()}.pending.json')
    cmd = [
        sys.executable, '-X', 'utf8', str(SESSION), str(script),
        '--leaderboard', board,
        '--sample-runs', str(sample_runs),
        '--seed-start', str(seed_start),
        '--run-seconds', f'{run_seconds:g}',
        '--wall-seconds', f'{wall_seconds:g}',
        '--total-wall-seconds', f'{total_wall_seconds:g}',
        '--backend', backend,
        '--dotnet', dotnet,
        '--output', str(pending),
    ]
    if fail_fast:
        cmd.append('--fail-fast')
    if stop_if_slower_than is not None:
        cmd.extend([
            '--stop-if-slower-than', str(stop_if_slower_than),
            '--min-screen-runs', str(min_screen_runs),
            '--slower-margin', f'{slower_margin:g}',
        ])
    for item in extra:
        cmd.extend(['--extra', item])
    started = time.monotonic()
    if total_wall_seconds <= 0:
        return None, 0.0, '整批时间已用完'
    try:
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding='utf-8-sig',
                              timeout=total_wall_seconds, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    except subprocess.TimeoutExpired:
        pending.unlink(missing_ok=True)
        return None, round(time.monotonic() - started, 2), '模拟超过剩余时间'
    elapsed = round(time.monotonic() - started, 2)
    if not pending.is_file():
        return None, elapsed, (proc.stderr or proc.stdout).strip()[:500]
    report = json.loads(pending.read_text(encoding='utf-8-sig'))
    pending.replace(output_path)
    return report, elapsed, proc.stderr.strip()[:500]


def extract_rows(report):
    return report.get('detail') or report.get('reports') or ([report] if isinstance(report.get('seed'), int) else [])


def paired_diff_stats(base_report, cand_report, expected_count):
    base_env = base_report.get('environment') or {}
    cand_env = cand_report.get('environment') or {}
    for key in ('backend', 'preset', 'leaderboard', 'random_mode', 'initial_state',
                'assembly_sha256', 'resources_sha256', 'game_build_id'):
        if base_env and cand_env and base_env.get(key) != cand_env.get(key):
            raise ValueError(f'环境不匹配：{key}')
    base_by_seed = {r['seed']: r for r in extract_rows(base_report) if isinstance(r.get('seed'), int)}
    diffs = []
    for row in extract_rows(cand_report)[:expected_count]:
        seed = row.get('seed')
        if seed not in base_by_seed or pair_failure(row) or pair_failure(base_by_seed[seed]):
            raise ValueError(f'seed={seed} 缺失或未完赛')
        diffs.append(row['game_seconds'] - base_by_seed[seed]['game_seconds'])
    return pair_stats(diffs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--leaderboard', required=True, help='排行榜名称，如 maze / maze_single / cactus_single')
    parser.add_argument('--baseline', type=Path, required=True, help='基线脚本路径（或已有基线报告 .json）')
    parser.add_argument('candidates', type=Path, nargs='+', help='待快筛的候选脚本路径')
    parser.add_argument('--seed-start', type=int, default=1, help='起始固定 seed，默认 1')
    parser.add_argument('--stage1-runs', type=int, default=2, help='阶段 1 快筛轮数，默认 2')
    parser.add_argument('--stage2-runs', type=int, default=6, help='阶段 2 复核轮数（0 表示只跑阶段 1），默认 6')
    parser.add_argument('--stage1-margin', type=float, default=0.0,
                        help='阶段 1 允许候选慢于基线的最大容差（游戏秒），超出即淘汰，默认 0.0')
    parser.add_argument('--stage2-margin', type=float, default=0.0,
                        help='阶段 2 允许候选慢于基线的最大容差（游戏秒），超出即早停淘汰，默认 0.0')
    parser.add_argument('--run-seconds', type=float, default=None,
                        help='单轮游戏秒上限；省略时按基线最大轮 × 1.35 自动封顶')
    parser.add_argument('--stage1-wall', type=float, default=30.0, help='阶段 1 整批硬墙钟上限（秒），默认 30')
    parser.add_argument('--stage2-wall', type=float, default=60.0, help='阶段 2 整批硬墙钟上限（秒），默认 60')
    parser.add_argument('--batch-wall', type=float, default=120.0, help='全命令行所有候选的硬墙钟总上限（秒），默认 120')
    parser.add_argument('--out-dir', type=Path, default=Path('.codex/tmp/fast-screen'), help='报告输出目录')
    parser.add_argument('--extra', action='append', default=[], help='透传给 session.py 的 --extra')
    parser.add_argument('--backend', choices=('auto', 'rust', 'csharp'), default='auto',
                        help='模拟后端：auto（默认，自动匹配基线或优先 Rust）、rust 或 csharp')
    parser.add_argument('--dotnet', default='dotnet')
    args = parser.parse_args()

    if not all(0 < value <= MAX_SECONDS for value in (args.batch_wall, args.stage1_wall, args.stage2_wall)):
        parser.error(f'各阶段和整批墙钟上限须大于 0 且不超过 {MAX_SECONDS} 秒')
    if args.stage1_runs < 1:
        parser.error('--stage1-runs 须 ≥ 1')
    if args.stage2_runs < 0 or (args.stage2_runs > 0 and args.stage2_runs < args.stage1_runs):
        parser.error('--stage2-runs 须为 0 或 ≥ --stage1-runs')

    batch_started = time.monotonic()
    batch_deadline = batch_started + args.batch_wall
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    max_runs = max(args.stage1_runs, args.stage2_runs)

    # 1. 准备或读取基线报告
    base_input = args.baseline if args.baseline.is_absolute() else ROOT / args.baseline
    effective_backend = args.backend
    if base_input.suffix.lower() == '.json':
        base_full = json.loads(base_input.read_text(encoding='utf-8-sig'))
        base_full_path = base_input
        base_wall = 0.0
        base_backend = (base_full.get('environment') or {}).get('backend') or base_full.get('backend')
        if effective_backend == 'auto' and base_backend:
            effective_backend = 'rust' if base_backend == RUST_BACKEND_NAME else 'csharp'
    else:
        base_rel = base_input.relative_to(ROOT)
        base_full_path = out_dir / f'baseline_{args.leaderboard}_{args.seed_start}_{max_runs}.json'
        run_sec = args.run_seconds or 7200.0
        base_full, base_wall, err = run_session(
            base_rel, args.leaderboard, max_runs, args.seed_start, run_sec,
            min(args.stage2_wall, args.batch_wall), min(args.stage2_wall, args.batch_wall),
            base_full_path, args.dotnet, args.extra, backend=effective_backend, fail_fast=True
        )
        if not base_full or not base_full.get('valid'):
            print(f'[ERROR] 基线运行失败：{err or (base_full or {}).get("invalid_reason")}', file=sys.stderr)
            return 1
        base_backend = (base_full.get('environment') or {}).get('backend') or base_full.get('backend')
        if effective_backend == 'auto' and base_backend:
            effective_backend = 'rust' if base_backend == RUST_BACKEND_NAME else 'csharp'

    base_detail = extract_rows(base_full)
    if len(base_detail) < max_runs:
        print(f'[ERROR] 基线报告仅有 {len(base_detail)} 轮，少于所需 {max_runs} 轮', file=sys.stderr)
        return 1
    base_times = [r['game_seconds'] for r in base_detail[:max_runs] if isinstance(r.get('game_seconds'), (int, float))]
    run_seconds = args.run_seconds or max(10.0, math.ceil(max(base_times) * 1.35))
    base_s1_path = out_dir / 'base_stage1.json'
    base_s1_path.write_text(json.dumps({**base_full, 'detail': base_detail[:args.stage1_runs]}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    base_s2_path = out_dir / 'base_stage2.json' if args.stage2_runs else None
    if base_s2_path is not None:
        base_s2_path.write_text(json.dumps({**base_full, 'detail': base_detail[:args.stage2_runs]}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    base_s1_mean = statistics.fmean(r['game_seconds'] for r in base_detail[:args.stage1_runs])
    resolved_backend = (base_full.get('environment') or {}).get('backend') or base_full.get('backend') or effective_backend
    print(f'[BASE] {args.leaderboard} backend={resolved_backend} seed={args.seed_start}..{args.seed_start + max_runs - 1} '
          f'stage1({args.stage1_runs})={base_s1_mean:.3f}s run_cap={run_seconds:g}s wall={base_wall:.1f}s')

    results = []
    any_pass = False
    for idx, cand in enumerate(args.candidates):
        rem = batch_deadline - time.monotonic()
        if rem <= 2.0:
            results.append({'candidate': str(cand), 'verdict': 'SKIPPED_BATCH_WALL', 'reason': f'达到总墙钟上限 {args.batch_wall:g}s'})
            print(f'[STOP] 达到总墙钟上限 {args.batch_wall:g}s，跳过剩余候选')
            break

        cand_abs = cand if cand.is_absolute() else ROOT / cand
        cand_rel = cand_abs.relative_to(ROOT)
        tag = f'c{idx}_{cand_abs.stem}'

        # Stage 0: 原版语法检查
        syn_ok, syn_wall, syn_msg = run_syntax_check(args.dotnet, cand_rel, rem)
        if not syn_ok:
            results.append({'candidate': str(cand_rel), 'verdict': 'REJECT_SYNTAX', 'wall': syn_wall, 'reason': syn_msg})
            print(f'[REJECT_SYNTAX] {cand_rel} ({syn_wall}s): {syn_msg}')
            continue

        # Stage 1: 2 种子硬门禁快筛
        s1_budget = min(args.stage1_wall, batch_deadline - time.monotonic())
        s1_path = out_dir / f'{tag}_s1.json'
        s1_rep, s1_wall, s1_err = run_session(
            cand_rel, args.leaderboard, args.stage1_runs, args.seed_start,
            run_seconds, s1_budget, s1_budget, s1_path, args.dotnet, args.extra,
            backend=effective_backend, fail_fast=True, stop_if_slower_than=base_s1_path,
            min_screen_runs=args.stage1_runs, slower_margin=args.stage1_margin
        )
        if not s1_rep or not s1_rep.get('valid'):
            reason = (s1_rep or {}).get('early_stop_reason') or (s1_rep or {}).get('invalid_reason') or s1_err
            results.append({'candidate': str(cand_rel), 'verdict': 'REJECT_STAGE1', 'stage1_wall': s1_wall,
                            'stage1_mean': (s1_rep or {}).get('successful_mean_game_seconds'), 'reason': reason})
            print(f'[REJECT_STAGE1] {cand_rel} wall={s1_wall}s: {reason}')
            continue

        p1 = paired_diff_stats(base_full, s1_rep, args.stage1_runs)
        s1_diff = p1['mean']
        print(f'[PASS_STAGE1] {cand_rel} ({args.stage1_runs} seeds, wall={s1_wall}s) diff={s1_diff:+.3f}s win={p1["faster"]}/{p1["pairs"]}')

        if not args.stage2_runs or args.stage2_runs == args.stage1_runs:
            any_pass = True
            results.append({'candidate': str(cand_rel), 'verdict': 'PASS', 'stage1_wall': s1_wall,
                            'stage1_diff': s1_diff, 'stage1_win': f'{p1["faster"]}/{p1["pairs"]}'})
            continue

        # Stage 2: 小样本确认（依然带早停与硬墙钟上限）
        s2_budget = min(args.stage2_wall, batch_deadline - time.monotonic())
        s2_path = out_dir / f'{tag}_s2.json'
        s2_rep, s2_wall, s2_err = run_session(
            cand_rel, args.leaderboard, args.stage2_runs, args.seed_start,
            run_seconds, s2_budget, s2_budget, s2_path, args.dotnet, args.extra,
            backend=effective_backend, fail_fast=True, stop_if_slower_than=base_s2_path,
            min_screen_runs=args.stage1_runs, slower_margin=args.stage2_margin
        )
        if not s2_rep or not s2_rep.get('valid'):
            reason = (s2_rep or {}).get('early_stop_reason') or (s2_rep or {}).get('invalid_reason') or s2_err
            results.append({'candidate': str(cand_rel), 'verdict': 'REJECT_STAGE2',
                            'stage1_wall': s1_wall, 'stage2_wall': s2_wall, 'stage1_diff': s1_diff, 'reason': reason})
            print(f'[REJECT_STAGE2] {cand_rel} wall={s2_wall}s: {reason}')
            continue

        p2 = paired_diff_stats(base_full, s2_rep, args.stage2_runs)
        s2_diff = p2['mean']
        verdict = 'PASS' if (s2_diff is not None and s2_diff <= args.stage2_margin) else 'REJECT_STAGE2'
        if verdict == 'PASS':
            any_pass = True
        results.append({'candidate': str(cand_rel), 'verdict': verdict,
                        'stage1_wall': s1_wall, 'stage2_wall': s2_wall,
                        'stage1_diff': s1_diff, 'stage2_diff': s2_diff,
                        'stage2_ci95': p2['ci95'], 'stage2_win': f'{p2["faster"]}/{p2["pairs"]}'})
        print(f'[{verdict}] {cand_rel} ({args.stage2_runs} seeds, wall={s2_wall}s) '
              f'diff={s2_diff:+.3f}s win={p2["faster"]}/{p2["pairs"]}')

    summary = {'leaderboard': args.leaderboard, 'backend': resolved_backend,
               'total_wall_seconds': round(time.monotonic() - batch_started, 2),
               'stage1_runs': args.stage1_runs, 'stage2_runs': args.stage2_runs, 'results': results}
    summary_path = out_dir / 'fast_screen_summary.json'
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'[DONE] total_wall={summary["total_wall_seconds"]}s summary={summary_path}')
    return 0 if any_pass else 2


if __name__ == '__main__':
    own_process_tree('fast-screen')
    sys.exit(main())
