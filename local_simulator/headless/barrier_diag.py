"""从模拟器的多机轨迹提取收割波次和队头阻塞统计。"""
import argparse
from collections import Counter, defaultdict
import glob
import json
import math
from pathlib import Path
import statistics
import sys


WORK = {'move', 'plant', 'swap', 'use_item', 'till', 'harvest'}
NS = 1_000_000_000


def filename(path):
    return path.replace('\\', '/').rsplit('/', 1)[-1]


def site(row):
    return f'{filename(row["module"])}:{row["line"]}' if row.get('module') and row.get('line') else '<未知>'


def waves(path, item, minimum, harvest_sites, signal_sites):
    with path.open(encoding='utf-8-sig') as stream:
        header = json.loads(stream.readline())
        if (header.get('kind'), header.get('version')) != ('round', 1):
            raise ValueError(f'{path} 不是 v1 多机轨迹')
        origin = last = 0
        latest = {}
        last_signal = None
        for line in stream:
            row = json.loads(line)
            if row.get('kind') != 'api':
                raise ValueError(f'{path} 有未知事件类型')
            when = row['completed_ns']
            if when < last or row['issued_ns'] > when:
                raise ValueError(f'{path} 的事件时间逆序')
            last = when
            if not row['success']:
                continue
            location = site(row)
            gain = row.get('gain') or {}
            amount = gain.get(item, 0) if item else sum(gain.values())
            closes = (row['api'] == 'harvest' and amount >= minimum and (not item or item in gain)
                      and (not harvest_sites or location in harvest_sites))
            if closes:
                yield header, {'origin_ns': origin, 'harvest_ns': when, 'harvest_site': location,
                               'harvest_gain': gain, 'latest': latest, 'signal_ns': last_signal}
                origin = when
                latest = {}
                last_signal = None
            else:
                if row['api'] in WORK:
                    role = f'{row["drone"]}:{row["generation"]}'
                    latest[role] = (when, location)
                if location in signal_sites:
                    last_signal = when


def describe(values):
    return {'count': len(values), 'mean': statistics.fmean(values), 'min': min(values), 'max': max(values)} if values else None


def count_top(counter):
    return [{'name': name, 'count': count} for name, count in counter.most_common(5)]


def summarize(rows):
    times = defaultdict(list)
    signatures = defaultdict(list)
    gaps, delays, signal_delays = [], [], []
    role_heads, site_heads = Counter(), Counter()
    samples = []
    for seed, wave in rows:
        origin = wave['origin_ns']
        latest = wave['latest']
        roles = {role: (when - origin) / NS for role, (when, _) in latest.items()}
        signatures[tuple(sorted(roles))].append(roles)
        for role, duration in roles.items():
            times[role].append(duration)
        ranked = sorted(latest.items(), key=lambda entry: entry[1][0], reverse=True)
        gap = (ranked[0][1][0] - ranked[1][1][0]) / NS if len(ranked) > 1 else None
        if gap is not None:
            gaps.append(gap)
        lead_roles = [role for role, (when, _) in ranked if when == ranked[0][1][0]]
        role_heads.update(lead_roles)
        site_heads.update({latest[role][1] for role in lead_roles})
        work_ns = ranked[0][1][0]
        harvest_ns = wave['harvest_ns']
        delay = (harvest_ns - work_ns) / NS
        delays.append(delay)
        signal_delay = None
        if wave['signal_ns'] is not None:
            signal_delay = (harvest_ns - wave['signal_ns']) / NS
            signal_delays.append(signal_delay)
        samples.append({'seed': seed, 'origin_ns': origin, 'harvest_ns': harvest_ns, 'last_work_ns': work_ns,
                        'signal_ns': wave['signal_ns'], 'harvest_site': wave['harvest_site'], 'gain': wave['harvest_gain'],
                        'latest_roles': lead_roles, 'latest_sites': sorted({latest[role][1] for role in lead_roles}),
                        'top_two_gap_seconds': gap, 'last_work_to_harvest_seconds': delay,
                        'signal_to_harvest_seconds': signal_delay})
    common = sorted(set.intersection(*(set(signature) for signature in signatures)))
    sets = [(signature, cohort, 'same_roles') for signature, cohort in signatures.items()]
    if len(sets) > 1 and common:
        sets.insert(0, (common, [row for cohort in signatures.values() for row in cohort], 'shared_roles'))
    cohorts = []
    for roles, cohort, scope in sets:
        role_means = [statistics.fmean(row[role] for row in cohort) for role in roles]
        mean_max = statistics.fmean(max(row[role] for role in roles) for row in cohort)
        max_mean = max(role_means)
        cohorts.append({'scope': scope, 'roles': list(roles), 'samples': len(cohort), 'mean_max': mean_max,
                        'max_mean': max_mean, 'static_imbalance': max_mean - statistics.fmean(role_means),
                        'random_lift': max(0, mean_max - max_mean)})
    return {'samples': samples, 'role_seconds': {role: describe(values) for role, values in sorted(times.items())},
            'cohorts': cohorts, 'top_two_gap_seconds': describe(gaps), 'last_work_to_harvest_seconds': describe(delays),
            'signal_to_harvest_seconds': describe(signal_delays), 'top_roles': count_top(role_heads), 'top_sites': count_top(site_heads)}


def collect(paths, args):
    batches = defaultdict(list)
    seeds = set()
    for path in paths:
        for ordinal, (header, wave) in enumerate(waves(path, args.harvest_item, args.min_gain,
                                                       args.harvest_site, args.signal), 1):
            run = (header['script'], header['seed'])
            if ordinal == 1:
                if run in seeds:
                    raise ValueError(f'重复轨迹 {path}，seed={header["seed"]}')
                seeds.add(run)
            if wave['latest']:
                batches[(header['script'], ordinal)].append((header['seed'], wave))
    if not batches:
        raise ValueError('轨迹中没有符合筛选条件且包含工作的收割波次')
    return [{'script': script, 'wave': ordinal, **summarize(rows)}
            for (script, ordinal), rows in sorted(batches.items())]


def show(reports):
    for row in reports:
        print(f'第 {row["wave"]} 波  {filename(row["script"])}  {len(row["samples"])} 个样本')
        for cohort in row['cohorts']:
            if cohort['samples'] < 2 and len(row['cohorts']) > 1:
                continue
            print(f'  {len(cohort["roles"])} 个可比机位 / {cohort["samples"]} 个样本'
                  f'  mean(max)={cohort["mean_max"]:.6f}s  max(mean)={cohort["max_mean"]:.6f}s'
                  f'  静态不均={cohort["static_imbalance"]:.6f}s  随机抬升={cohort["random_lift"]:.6f}s')
        for key, label in [('top_two_gap_seconds', '头两机差'), ('last_work_to_harvest_seconds', '最后工作到收割'),
                           ('signal_to_harvest_seconds', '最后信号到收割')]:
            values = row[key]
            if values:
                print(f'  {label}  {values["mean"]:.6f}s [{values["min"]:.6f}, {values["max"]:.6f}]  n={values["count"]}')
        for key, label in [('top_roles', '队头机位'), ('top_sites', '队头源码')]:
            print(f'  {label}  ' + ', '.join(f'{entry["name"]} ×{entry["count"]}' for entry in row[key]))
        print('  机位:代次  样本数  平均完成秒  最早秒  最晚秒')
        for role, values in row['role_seconds'].items():
            print(f'  {role:>7} {values["count"]:>7} {values["mean"]:>11.6f} {values["min"]:>9.6f} {values["max"]:>9.6f}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('traces', nargs='+', help='一份或多份 JSONL，可使用通配符')
    parser.add_argument('--harvest-item', type=str.lower, help='筛选产出指定资源的收割')
    parser.add_argument('--min-gain', type=float, default=0, help='选为波次终点的最低即时入库量')
    parser.add_argument('--harvest-site', action='append', default=[], metavar='MODULE.py:LINE', help='限定结算调用行')
    parser.add_argument('--signal', action='append', default=[], metavar='MODULE.py:LINE', help='声明表示就绪的成功调用行')
    parser.add_argument('--json', metavar='PATH', help='JSON 输出路径，使用 - 输出到标准输出')
    args = parser.parse_args()
    try:
        if not math.isfinite(args.min_gain) or args.min_gain < 0:
            raise ValueError('--min-gain 必须为有限的非负数')
        paths = []
        for pattern in args.traces:
            matched = sorted(glob.glob(pattern))
            if not matched:
                raise ValueError(f'找不到轨迹 {pattern}')
            paths.extend(Path(path) for path in matched)
        reports = collect(paths, args)
        if args.json == '-':
            print(json.dumps(reports, ensure_ascii=False, indent=2))
        else:
            show(reports)
            if args.json:
                Path(args.json).write_text(json.dumps(reports, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'屏障诊断失败：{error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
