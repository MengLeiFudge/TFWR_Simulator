"""对齐固定 seed 的模拟报告，计算候选减基线的配对差。"""
import argparse
import json
import math
from pathlib import Path
import statistics
import sys

from session import COMPARISON_ENVIRONMENT, student_t_critical

SEEDED = {'seeded_simulate', 'seeded_leaderboard_screening'}


def load(path):
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    rows = data.get('detail', data.get('reports', [data]))
    shared = data.get('shared_wall_limit')
    environment = data.get('environment')
    if 'detail' not in data:
        for row in rows:
            if 'initial_state' not in row:
                continue
            signature = {key: row[key] for key in COMPARISON_ENVIRONMENT}
            if shared is not None:
                signature['limits'] = {**signature['limits'], 'wall_seconds': shared}
            if environment is not None and signature != environment:
                raise ValueError(f'{path} 的逐轮运行环境不一致')
            environment = signature
    if not environment or any(key not in environment for key in COMPARISON_ENVIRONMENT):
        raise ValueError(f'{path} 缺少环境指纹，请用当前模拟器重新生成报告')
    if data.get('environment_error'):
        raise ValueError(f'{path} 的逐轮运行环境不一致')
    if environment['random_mode'] not in SEEDED:
        raise ValueError(f'{path} 须使用固定种子和可重放随机模式')
    if not all(environment[key] for key in ('assembly_sha256', 'resources_sha256', 'game_assemblies', 'limits')):
        raise ValueError(f'{path} 缺少程序集、资源或预算指纹')
    indexed = {}
    for row in rows:
        seed = row.get('seed')
        if type(seed) is not int or seed in indexed:
            raise ValueError(f'{path} 有缺失或重复的 seed {seed}')
        indexed[seed] = row
    if not indexed:
        raise ValueError(f'{path} 没有逐轮结果')
    rules = data.get('counterfactual_rules') or next((row['counterfactual_rules'] for row in rows
                                                     if row.get('counterfactual_rules')), {})
    return environment, 'shared' if shared is not None else 'per_round', indexed, rules


def failure(row):
    if (row.get('error') is None and row.get('stop_reason') == 'finished' and row.get('state_complete', True)
            and row.get('goal_reached') is not False and type(row.get('game_seconds')) in (int, float)
            and math.isfinite(row['game_seconds'])):
        return None
    return {'stop_reason': row.get('stop_reason'), 'goal_reached': row.get('goal_reached'), 'error': row.get('error')}


def stats(values):
    count = len(values)
    mean = statistics.fmean(values) if count else None
    sd = statistics.stdev(values) if count > 1 else None
    se = sd / math.sqrt(count) if sd is not None else None
    margin = student_t_critical(.05, count - 1) * se if se is not None else None
    faster = sum(value < 0 for value in values)
    return {'pairs': count, 'mean': mean, 'sd': sd, 'se': se,
            'ci95': [mean - margin, mean + margin] if margin is not None else None,
            'faster': faster, 'win_rate': faster / count if count else None,
            'best': min(values, default=None), 'worst': max(values, default=None)}


def compare(base, candidate):
    base_env, base_scope, base_rows, base_rules = load(base)
    cand_env, cand_scope, cand_rows, cand_rules = load(candidate)
    changed = [key for key in COMPARISON_ENVIRONMENT if base_env[key] != cand_env[key]]
    if base_scope != cand_scope:
        changed.append('wall_scope')
    if changed:
        raise ValueError(f'共同运行环境不匹配（{candidate}）: {", ".join(changed)}')
    if base_rows.keys() != cand_rows.keys():
        raise ValueError(f'seed 集合不匹配（{candidate}）: 仅基线 {sorted(base_rows.keys() - cand_rows.keys())}，'
                         f'仅候选 {sorted(cand_rows.keys() - base_rows.keys())}')
    differences = []
    failures = []
    phases = {}
    for seed, first in base_rows.items():
        second = cand_rows[seed]
        first_error, second_error = failure(first), failure(second)
        if first_error or second_error:
            failures.append({'seed': seed, 'base': first_error, 'candidate': second_error})
            continue
        differences.append(second['game_seconds'] - first['game_seconds'])
        for field in ('phases', 'checkpoints'):
            left, right = first.get(field) or {}, second.get(field) or {}
            for name in left.keys() & right.keys():
                a, b = left[name], right[name]
                if all(type(value) in (int, float) and math.isfinite(value) for value in (a, b)):
                    phases.setdefault(f'{field}.{name}', []).append(b - a)
    return {'base': str(base), 'candidate': str(candidate), 'seed_count': len(base_rows),
            'counterfactual': bool(base_rules or cand_rules), 'base_rules': base_rules, 'candidate_rules': cand_rules,
            'differences_game_seconds': stats(differences), 'failures': failures,
            'checkpoints_game_seconds': {name: stats(phases[name]) for name in sorted(phases)}}


def show(report):
    print(f'{report["base"]} → {report["candidate"]}')
    if report['counterfactual']:
        print(f'反事实筛选  基线规则 {report["base_rules"]}  候选规则 {report["candidate_rules"]}')
    print(f'共同 seed {report["seed_count"]}  失败对 {len(report["failures"])}')
    for row in report['failures']:
        print(f'  seed {row["seed"]}  基线 {row["base"] or "成功"}  候选 {row["candidate"] or "成功"}')
    print(f'{"候选 − 基线（游戏秒）":<27}   n   均差       SD       SE      95% t-CI                 更快     最佳     最差')
    for name, row in {'总时间': report['differences_game_seconds'], **report['checkpoints_game_seconds']}.items():
        def fmt(value):
            return '—' if value is None else f'{value:+.4f}'
        ci = ', '.join(map(fmt, row['ci95'])) if row['ci95'] else '—'
        print(f'{name:<26} {row["pairs"]:>3} {fmt(row["mean"]):>8} {fmt(row["sd"]):>8} {fmt(row["se"]):>8}'
              f'  {ci:<22} {row["faster"]:>3}/{row["pairs"]:<3} {fmt(row["best"]):>8} {fmt(row["worst"]):>8}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base', type=Path)
    parser.add_argument('candidates', type=Path, nargs='+')
    parser.add_argument('--json', metavar='PATH', help='写入 JSON，使用 - 输出到标准输出')
    args = parser.parse_args()
    try:
        reports = [compare(args.base, path) for path in args.candidates]
        if args.json == '-':
            print(json.dumps(reports, ensure_ascii=False, indent=2))
        else:
            for report in reports:
                show(report)
            if args.json:
                Path(args.json).write_text(json.dumps(reports, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f'配对报告失败：{error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
