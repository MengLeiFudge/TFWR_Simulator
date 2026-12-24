"""用完整模拟轮次估计单轮期望时间。"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import hashlib
import json
import math
import os
from pathlib import Path
from queue import Empty, Queue
import re
import secrets
import statistics
import subprocess
import sys
import tempfile
from threading import Lock
import time

from command_job import MAX_SECONDS, own_process_tree
from rust_backend import RUST_BACKEND_NAME, resolve_backend, sample_rust_reports


FIXED_CONFIDENCE_LEVEL = 0.95
DEFAULT_SAMPLE_RUNS = 30
DEFAULT_MAX_ADAPTIVE_RUNS = 30
DEFAULT_RUST_TOTAL_WALL_SECONDS = 15.0
DEFAULT_MIN_STABLE_RUNS = 6
DEFAULT_STABLE_REL_MARGIN = 0.0025
DEFAULT_STABLE_ABS_MARGIN = 0.25
COMPARISON_ENVIRONMENT = ('backend', 'preset', 'leaderboard', 'random_mode', 'input_hashes',
                          'initial_state', 'scenario_parameters', 'goal', 'leaderboard_goal', 'leaderboard_has_overrides',
                          'assembly_sha256', 'resources_sha256', 'game_build_id', 'game_assemblies', 'limits')
BACKGROUND_WORKER_FLAGS = (getattr(subprocess, 'CREATE_NO_WINDOW', 0) |
                           getattr(subprocess, 'BELOW_NORMAL_PRIORITY_CLASS', 0))


def clocktext(seconds):
    """把秒数写成 分:秒.毫秒，便于和公开成绩直接对照。"""
    total = round(seconds, 3)
    return f'{int(total // 60)}:{total % 60:06.3f}'


def student_t_critical(alpha, degrees):
    def two_sided_tail(t):
        # 代换 x = √df · cot(角度)，双尾概率化为 sin^(df-1) 积分之比。
        angle = math.atan2(math.sqrt(degrees), t)
        sine = math.sin(angle)
        cosine = math.cos(angle)
        power = degrees - 1
        base = power % 2
        partial = 2 * math.sin(angle / 2) ** 2 if base else angle
        full = 1.0 if base else math.pi / 2
        boundary = sine ** (base + 1) * cosine
        for exponent in range(base + 2, power + 1, 2):
            factor = (exponent - 1) / exponent
            partial = factor * partial - boundary / exponent
            full *= factor
            boundary *= sine * sine
        return partial / full

    low, high = 0.0, 1.0
    while two_sided_tail(high) > alpha:
        high *= 2
    for _ in range(40):
        middle = (low + high) / 2
        if two_sided_tail(middle) > alpha:
            low = middle
        else:
            high = middle
    return high


def _sha256_file(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def _resolve_configured_game_root(root):
    src_root = root / 'game_mcp' / 'src'
    if src_root.is_dir():
        if str(src_root) not in sys.path:
            sys.path.insert(0, str(src_root))
        from tfwr_orchestrator.config import GAME_ROOT_ENV_VAR, load_local_env, normalize_config_path
        load_local_env(root / '.env')
        configured = os.environ.get(GAME_ROOT_ENV_VAR, '').strip()
        if not configured:
            return None
        return normalize_config_path(configured).resolve()
    configured = os.environ.get('TFWR_GAME_ROOT', '').strip()
    if not configured and (root / '.env').is_file():
        for raw_line in (root / '.env').read_text(encoding='utf-8').splitlines():
            line = raw_line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            key, val = line.split('=', 1)
            if key.strip() == 'TFWR_GAME_ROOT':
                val = val.strip()
                if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
                    val = val[1:-1]
                configured = val.strip()
                break
    return Path(configured).expanduser().resolve() if configured else None


def ensure_game_version_current(root, assembly):
    """每次启动抽样前核对本机游戏 DLL、反编译清单、Native 源码与资源表；不一致直接中止。"""
    issues = []
    recorded_build = None
    installed_build = None
    manifest_assemblies = {}

    manifest_path = root / 'references' / 'DecompiledSource' / 'source-manifest.json'
    if not manifest_path.is_file():
        issues.append(f'缺少反编译清单: {manifest_path}')
    else:
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        recorded_build = manifest.get('steam_build_id')
        for item in manifest.get('assemblies', []):
            name = item.get('assembly')
            if name:
                manifest_assemblies[name] = item

    native_path = root / 'local_simulator' / 'headless' / 'Native' / 'source.json'
    if not native_path.is_file():
        issues.append(f'缺少 Native 源码清单: {native_path}')
    elif 'Core.dll' in manifest_assemblies:
        native_core = json.loads(native_path.read_text(encoding='utf-8')).get('Core')
        expected_core = manifest_assemblies['Core.dll'].get('source_sha256')
        if native_core != expected_core:
            issues.append(f'Native/source.json Core ({str(native_core)[:12]}) ≠ source-manifest.json ({str(expected_core)[:12]})')

    repo_assets_path = root / 'local_simulator' / 'headless' / 'data' / 'assets.json'
    built_assets_path = assembly.parent / 'data' / 'assets.json'
    assets_path = built_assets_path if built_assets_path.is_file() else repo_assets_path
    asset_assemblies = {}
    if not assets_path.is_file():
        issues.append(f'缺少模拟器资源表: {assets_path}')
    else:
        assets = json.loads(assets_path.read_text(encoding='utf-8'))
        asset_assemblies = assets.get('source_assemblies') or {}
        if repo_assets_path.is_file() and built_assets_path.is_file() and _sha256_file(repo_assets_path) != _sha256_file(built_assets_path):
            issues.append('已构建目录中的 data/assets.json 与仓库源码不同步，请重新执行 dotnet build')

    game_root = _resolve_configured_game_root(root)
    if game_root is not None:
        for parent in (game_root, *game_root.parents):
            acf = parent / 'steamapps' / 'appmanifest_2060160.acf'
            if acf.is_file():
                m = re.search(r'"buildid"\s+"(\d+)"', acf.read_text(encoding='utf-8', errors='ignore'))
                if m:
                    installed_build = m.group(1)
                break
        managed_dir = game_root / 'TheFarmerWasReplaced_Data' / 'Managed'
        if not managed_dir.is_dir():
            issues.append(f'未找到本机游戏 Managed 目录: {managed_dir}')
        else:
            for name in ('Core.dll', 'Utils.dll'):
                dll_path = managed_dir / name
                if not dll_path.is_file():
                    issues.append(f'缺少本机游戏程序集: {dll_path}')
                    continue
                actual_sha = _sha256_file(dll_path)
                asset_sha = asset_assemblies.get(name)
                if not asset_sha:
                    issues.append(f'模拟器 assets.json 未记录 {name} 的源哈希')
                elif actual_sha.lower() != str(asset_sha).lower():
                    issues.append(f'{name}: 本机 {actual_sha[:12]} ≠ 模拟器 assets.json {str(asset_sha)[:12]}')
                if name == 'Core.dll' and name in manifest_assemblies:
                    mf_sha = manifest_assemblies[name].get('assembly_sha256', '')
                    if actual_sha.lower() != str(mf_sha).lower():
                        issues.append(f'{name}: 本机 {actual_sha[:12]} ≠ 反编译清单 {str(mf_sha)[:12]}')
            ac_path = managed_dir / 'Assembly-CSharp.dll'
            if ac_path.is_file() and 'Assembly-CSharp.dll' in manifest_assemblies:
                actual_ac = _sha256_file(ac_path)
                mf_ac = manifest_assemblies['Assembly-CSharp.dll'].get('assembly_sha256', '')
                if actual_ac.lower() != str(mf_ac).lower():
                    issues.append(f'Assembly-CSharp.dll: 本机 {actual_ac[:12]} ≠ 反编译清单 {str(mf_ac)[:12]}')

    if issues:
        build_info = f'（本机 Steam 构建 {installed_build}，记录构建 {recorded_build}）' if installed_build and recorded_build else ''
        detail = '\n  - '.join(issues)
        raise SystemExit(
            f'检测到本机游戏与模拟器版本不一致{build_info}，禁止继续运行：\n  - {detail}\n\n'
            '请先执行以下指令同步反编译源码、模拟器与资源表，再重新运行：\n'
            '  1. 刷新反编译事实源：python game_mcp/tools/refresh_decompiled_sources.py\n'
            '  2. 反编译 Utils.dll 并将新版 Core.cs / Utils.cs 导入模拟器：python local_simulator/headless/import_native.py <decompiled_dir>\n'
            '  3. 重新导出资源表：python local_simulator/headless/export_assets.py local_simulator/headless/data/assets.json\n'
            '  4. 重新构建模拟器：dotnet build local_simulator/headless/TFWRSimulator.csproj -c Release'
        )


def sample_reports(root, assemblies, script, args, temp_root, deadline=None):
    remaining = None if getattr(args, 'adaptive', False) else (args.sample_runs or DEFAULT_SAMPLE_RUNS) - args.completed
    seed = args.seed_start + args.completed if args.seed_start is not None else (None if args.board else 1)
    explicit = args.explicit_seeds
    random_mode = 'game' if args.board and seed is None and explicit is None else 'seeded'
    command = [args.dotnet, str(assemblies), str(script), '--worker-batch', '--recycle-slow-worker',
               '--seconds', f'{args.run_seconds:g}', '--wall-seconds', f'{args.wall_seconds:g}',
               '--max-api-calls', str(args.max_api_calls), '--max-nodes', str(args.max_nodes)]
    if '--leaderboard-random' not in args.extra:
        command += ['--leaderboard-random', random_mode]
    active = {}
    lock = Lock()
    stopped = False
    packets = Queue()
    drawn = set()
    last = time.monotonic()

    def run_chunk(chunk):
        # Each completed frame survives a crashed worker. The failed seed is recorded once,
        # and a fresh worker takes only the unstarted tail.
        next_run = 0
        while next_run < len(chunk):
            seeds = ','.join(str(value) for _, value in chunk[next_run:])
            with tempfile.TemporaryFile(dir=temp_root) as errors:
                with lock:
                    if stopped or (deadline is not None and time.monotonic() >= deadline):
                        return
                    with_args = [*command, '--seeds', seeds, *args.extra]
                    process = subprocess.Popen(with_args, cwd=root, stdout=subprocess.PIPE, stderr=errors,
                                               text=True, encoding='utf-8-sig', creationflags=BACKGROUND_WORKER_FLAGS)
                    assert process.stdout is not None  # stdout=PIPE
                    status = [time.monotonic() + args.wall_seconds + 1, False]
                    active[process] = status
                failure = None
                recycle = False
                try:
                    for line in process.stdout:
                        try:
                            data = json.loads(line)
                            if not isinstance(data, dict):
                                raise ValueError('工作进程报告不是 JSON 对象')
                            if 'seed' not in data and data.get('error') and next_run == 0:
                                for index, value in chunk:
                                    packets.put((index, {**data, 'seed': value}))
                                return
                            index, value = chunk[next_run]
                            if data.get('seed') != value:
                                raise ValueError('工作进程报告的 seed 与提交顺序不一致')
                        except (ValueError, IndexError) as error:
                            failure = str(error)
                            break
                        next_run += 1
                        with lock:
                            status[0] = time.monotonic() + args.wall_seconds + 1
                        recycle = data.pop('worker_recycle', False)
                        packets.put((index, data))
                        if recycle or next_run == len(chunk):
                            break
                finally:
                    with lock:
                        active.pop(process)
                        if process.poll() is None:
                            process.kill()
                    process.stdout.close()
                    process.wait()
                if not recycle and next_run < len(chunk):
                    errors.seek(max(0, errors.seek(0, os.SEEK_END) - 800))
                    detail = errors.read().decode('utf-8', errors='replace').strip()
                    index, value = chunk[next_run]
                    packets.put((index, {'seed': value, 'stop_reason': 'hard_timeout' if status[1] else 'worker_error',
                                         'error': failure or detail or '工作进程未返回完整轮次'}))
                    next_run += 1

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        try:
            while remaining is None or remaining > 0:
                if remaining is None:
                    count = max(args.jobs, args.min_stable_runs) if not drawn else args.jobs
                else:
                    count = min(remaining, args.jobs * 8)
                seeds = []
                for _ in range(count):
                    if explicit is not None:
                        value = next(explicit)
                    elif seed is not None:
                        value = seed
                        seed += 1
                    else:
                        value = secrets.randbelow(2_147_483_647)
                        while value in drawn:
                            value = secrets.randbelow(2_147_483_647)
                        drawn.add(value)
                    seeds.append(value)
                assignments = list(enumerate(seeds))
                lanes = min(args.jobs, count)
                workers = [pool.submit(run_chunk, assignments[i::lanes]) for i in range(lanes)]
                ready = {}
                for i in range(count):
                    while i not in ready:
                        if deadline is not None and time.monotonic() >= deadline:
                            return
                        try:
                            index, report = packets.get(timeout=0.1)
                            ready[index] = report
                        except Empty:
                            for worker in workers:
                                if worker.done():
                                    worker.result()
                        with lock:
                            now = time.monotonic()
                            if deadline is not None and now >= deadline:
                                stopped = True
                                for process in active:
                                    if process.poll() is None:
                                        process.kill()
                                return
                            for process, status in active.items():
                                if status[0] <= now and process.poll() is None:
                                    status[1] = True
                                    process.kill()
                    now = time.monotonic()
                    # Count results in draw order even when short rounds complete first.
                    yield [ready.pop(i)], now - last
                    last = now
                for worker in workers:
                    worker.result()
                if remaining is not None:
                    remaining -= count
        finally:
            with lock:
                stopped = True
                for process in active:
                    if process.poll() is None:
                        process.kill()


def main():
    started = time.monotonic()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('script', type=Path, help='入口脚本，相对于仓库根目录')
    parser.add_argument('--leaderboard', help='排行榜盘面名，省略则用preset')
    parser.add_argument('--sample-runs', type=int,
                        help=f'固定抽样轮数（默认随机模式不传时自动按“均值稳定即停、最多 {DEFAULT_MAX_ADAPTIVE_RUNS} 轮”自适应早停，不再凑 7200 游戏秒；固定种子不传时默认 {DEFAULT_SAMPLE_RUNS} 轮）')
    parser.add_argument('--max-adaptive-runs', type=int, default=DEFAULT_MAX_ADAPTIVE_RUNS,
                        help=f'自适应随机抽样的最大完成轮数（默认 {DEFAULT_MAX_ADAPTIVE_RUNS} 轮，均值先稳则提前结束）')
    parser.add_argument('--min-stable-runs', type=int, default=DEFAULT_MIN_STABLE_RUNS,
                        help=f'自适应随机抽样判定均值稳定前的最少完成轮数（默认 {DEFAULT_MIN_STABLE_RUNS}）')
    parser.add_argument('--stable-rel', type=float, default=DEFAULT_STABLE_REL_MARGIN,
                        help=f'自适应随机抽样 95%% t-CI 半宽相对阈值（占均值比例，默认 {DEFAULT_STABLE_REL_MARGIN:g}）')
    parser.add_argument('--stable-abs', type=float, default=DEFAULT_STABLE_ABS_MARGIN,
                        help=f'自适应随机抽样 95%% t-CI 半宽绝对阈值（游戏秒，默认 {DEFAULT_STABLE_ABS_MARGIN:g}）')

    parser.add_argument('--seed-start', type=int, default=None,
                        help='给定起始种子时按其重放随机（配对筛选）；默认不给，由模拟器按游戏方式随机取种子')
    parser.add_argument('--run-seconds', type=float, default=7200.0, help='仅 C# 后端使用的单轮游戏时间上限（Rust 后端已写死单轮 5s / 整进程 15s 墙钟硬上限）')
    parser.add_argument('--wall-seconds', type=float, default=10.0, help='单轮墙钟上限，默认 10 秒（Rust 后端本体另硬锁单轮 5 秒）')
    parser.add_argument('--total-wall-seconds', type=float, default=None,
                        help=f'整批抽样的硬墙钟上限（Rust 默认 {DEFAULT_RUST_TOTAL_WALL_SECONDS:g} 秒，C# 默认及最大 {MAX_SECONDS} 秒）')
    parser.add_argument('--resume-from', type=Path, help='从整批超时的固定连续种子报告继续，沿用原起始种子和总轮数')
    parser.add_argument('--fail-fast', action='store_true',
                        help='固定样本遇到首轮失败、警告或丢输出时立即终止剩余轮次')
    parser.add_argument('--stop-if-slower-than', type=Path, default=None,
                        help='固定种子筛选对照基线报告 JSON：达到 --min-screen-runs 后若配对均差超出 --slower-margin 立即提前淘汰')
    parser.add_argument('--min-screen-runs', type=int, default=2,
                        help='配合 --stop-if-slower-than 使用，最少先完成多少个配对种子再判定早停，默认 2')
    parser.add_argument('--slower-margin', type=float, default=0.0,
                        help='配合 --stop-if-slower-than 使用，允许候选慢于基线的最大容差（游戏秒），默认 0.0')
    parser.add_argument('--max-api-calls', type=int, default=100000000, help='单轮内置调用上限，默认1亿次')
    parser.add_argument('--max-nodes', type=int, default=5000000000, help='单轮解释器节点上限，默认50亿')
    parser.add_argument('--extra', action='append', default=[], help='透传给模拟器的额外参数，如 "--size 32"')
    parser.add_argument('--backend', choices=('auto', 'rust', 'csharp'), default='auto',
                        help='模拟后端：auto（默认，常规排行榜与 --act-cost/--poll-ripe 反事实自动走 Rust，其余诊断或非榜单走 C#）、rust 或 csharp')
    parser.add_argument('--dotnet', default='dotnet')
    parser.add_argument('--output', type=Path, help='报告路径，默认写 .codex/tmp/sessions/<榜单或脚本>-sample.json')
    parser.add_argument('--no-output', action='store_true', help='只在标准输出打印结论，不写报告文件')
    parser.add_argument('--show-env', action='store_true',
                        help='在 stdout 中包含完整的 environment 与 dependencies 元数据（默认仅写入 --output 文件以保持 stdout 精简）')
    args = parser.parse_args()
    cpu_count = getattr(os, 'process_cpu_count', os.cpu_count)
    available = cpu_count() or 1
    args.jobs = max(1, min(available, int(os.environ.get('PI_HEAVY_WORKERS', available - 1)), 64))
    if args.sample_runs is not None and args.sample_runs < 1:
        parser.error('--sample-runs 须为正整数')
    if args.max_adaptive_runs < 2:
        parser.error('--max-adaptive-runs 须不小于 2')
    if args.min_stable_runs < 2:
        parser.error('--min-stable-runs 须不小于 2')
    if args.stable_rel < 0 or args.stable_abs < 0:
        parser.error('--stable-rel 与 --stable-abs 须为非负数')
    if args.total_wall_seconds is not None and not 0 < args.total_wall_seconds <= MAX_SECONDS:
        parser.error(f'整批墙钟上限须大于 0 且不超过 {MAX_SECONDS} 秒')
    if not 0 < args.wall_seconds <= MAX_SECONDS:
        parser.error(f'单轮墙钟上限须大于 0 且不超过 {MAX_SECONDS} 秒')
    if args.min_screen_runs < 1:
        parser.error('--min-screen-runs 须为正整数')
    root = Path(__file__).resolve().parents[2]
    assembly = Path(__file__).resolve().parent / 'bin/Release/net10.0/TFWRSimulator.dll'
    ensure_game_version_current(root, assembly)
    assemblies = assembly.relative_to(root)
    script = args.script if args.script.is_absolute() else root / args.script
    script = script.relative_to(root)
    args.extra = [part for item in args.extra for part in item.split()]
    board = args.leaderboard
    if board:
        args.extra.extend(['--leaderboard', board])
    elif '--leaderboard' in args.extra:
        board = args.extra[args.extra.index('--leaderboard') + 1]
    elif '--scenario' in args.extra:
        try:
            scenario = root / args.extra[args.extra.index('--scenario') + 1]
            data = json.loads(scenario.read_text(encoding='utf-8-sig'))
            board = data.get('leaderboard') if isinstance(data, dict) else None
        except (IndexError, ValueError, OSError) as error:
            parser.error(f'无法读取 --scenario：{error}')
    temp_root = root / '.codex/tmp/sessions'
    temp_root.mkdir(parents=True, exist_ok=True)
    if args.no_output:
        args.output = None
    elif args.output is None:
        args.output = temp_root / f'{args.leaderboard or script.stem}-sample.json'
    args.board = board
    counterfactual = bool({'--act-cost', '--poll-ripe'}.intersection(args.extra))
    if {'--jobs', '--worker', '--worker-batch', '--recycle-slow-worker'}.intersection(args.extra):
        parser.error('抽样器自行分配工作进程')
    args.explicit_seeds = None
    seed_options = [i for i, flag in enumerate(args.extra) if flag in ('--seed', '--seeds')]
    if seed_options:
        if len(seed_options) != 1 or args.seed_start is not None:
            parser.error('固定抽样只能指定一份 seed 清单')
        index = seed_options[0]
        try:
            seeds = [int(value) for value in args.extra[index + 1].split(',')]
        except (IndexError, ValueError):
            parser.error('seed 清单必须由非负整数组成')
        if (len(seeds) != (args.sample_runs or DEFAULT_SAMPLE_RUNS) or len(set(seeds)) != len(seeds)
                or any(value < 0 or value >= 2**31 for value in seeds)):
            parser.error('seed 清单必须与抽样轮数一致，且为互异的非负 32 位整数')
        args.explicit_seeds = iter(seeds)
        del args.extra[index:index + 2]
    if counterfactual and args.seed_start is None and args.explicit_seeds is None:
        parser.error('反事实只支持固定种子样本，请指定 --seed-start 或 --seeds')
    baseline_by_seed = {}
    locked_backend = args.backend
    if args.stop_if_slower_than is not None:
        if args.seed_start is None and args.explicit_seeds is None:
            parser.error('--stop-if-slower-than 只支持固定种子筛选，请指定 --seed-start 或 --seeds')
        base_path = args.stop_if_slower_than if args.stop_if_slower_than.is_absolute() else root / args.stop_if_slower_than
        base_data = json.loads(base_path.read_text(encoding='utf-8-sig'))
        base_backend = (base_data.get('environment') or {}).get('backend') or base_data.get('backend')
        if locked_backend == 'auto' and base_backend:
            locked_backend = 'rust' if base_backend == RUST_BACKEND_NAME else 'csharp'
        for row in base_data.get('detail', base_data.get('reports', [base_data])):
            if isinstance(row.get('seed'), int) and isinstance(row.get('game_seconds'), (int, float)):
                baseline_by_seed[row['seed']] = float(row['game_seconds'])
        if not baseline_by_seed:
            parser.error(f'基线报告 {base_path} 中未找到有效逐轮 seed 数据')
    confidence = FIXED_CONFIDENCE_LEVEL
    runs = []
    provenance = None
    previous_wall = 0.0
    seeded = args.seed_start is not None or args.explicit_seeds is not None
    adaptive = args.sample_runs is None and not seeded
    args.adaptive = adaptive
    sample_target = None if adaptive else (args.sample_runs or DEFAULT_SAMPLE_RUNS)
    if args.resume_from:
        if args.seed_start is None or baseline_by_seed or counterfactual:
            parser.error('--resume-from 仅支持 --seed-start 连续种子抽样，不支持配对早停或反事实')
        try:
            saved = json.loads((root / args.resume_from).read_text(encoding='utf-8-sig'))
        except (OSError, ValueError) as error:
            parser.error(f'无法读取续跑报告：{error}')
        if not isinstance(saved, dict) or not isinstance(saved.get('detail'), list):
            parser.error('续跑需要 session.py 输出的抽样报告')
        saved_backend = (saved.get('environment') or {}).get('backend') or saved.get('backend')
        if locked_backend == 'auto' and saved_backend:
            locked_backend = 'rust' if saved_backend == RUST_BACKEND_NAME else 'csharp'
        runs = saved['detail']
        if (saved.get('script') != str(script) or saved.get('leaderboard') != board
                or saved.get('sample_runs') != sample_target or saved.get('counterfactual')
                or saved.get('seed_start') != args.seed_start or saved.get('sample_args') != args.extra
                or not saved.get('batch_timed_out') or saved.get('environment_error')
                or not 0 < len(runs) < sample_target
                or any(row['seed'] != args.seed_start + i or not row['goal_reached']
                       or row['warnings'] or row['output_dropped'] for i, row in enumerate(runs))):
            parser.error('续跑要求同一脚本、榜单、种子范围和总轮数，且超时前各轮均正常完赛')
        provenance = {key: saved[key] for key in ('environment', 'script_sha256', 'dependencies',
                                                 'diagnostics', 'counterfactual', 'counterfactual_rules')}
        previous_wall = saved['wall_seconds']
    backend_kind, rust_binary = resolve_backend(root, locked_backend, board, args.extra)
    if args.total_wall_seconds is None:
        args.total_wall_seconds = DEFAULT_RUST_TOTAL_WALL_SECONDS if backend_kind == 'rust' else MAX_SECONDS
    if backend_kind == 'csharp' and not (root / assemblies).exists():
        raise SystemExit('未找到已构建的 C# 模拟器，先运行 dotnet build local_simulator/headless/TFWRSimulator.csproj -c Release')
    args.completed = len(runs)
    deadline = started + args.total_wall_seconds
    if backend_kind == 'rust':
        assert rust_binary is not None
        stream = sample_rust_reports(root, rust_binary, _resolve_configured_game_root(root), script, args, deadline=deadline)
    else:
        stream = sample_reports(root, assemblies, script, args, temp_root, deadline=deadline)
    times = [row['game_seconds'] for row in runs]
    paired_diffs = []
    early_stopped = False
    early_stop_reason = None
    stop_criterion = None if adaptive else 'fixed'
    total = sum(times)
    wall = previous_wall

    reason = None
    modes = {row['random_mode'] for row in runs if row['random_mode'] is not None}
    environment_error = None
    with closing(stream) as reports_stream:
        for reports, elapsed in reports_stream:
            wall += elapsed
            for report in reports:
                if 'initial_state' in report:
                    context = {
                        'environment': {key: report[key] for key in COMPARISON_ENVIRONMENT},
                        'script_sha256': report['dependencies'][report['script']],
                        'dependencies': report['dependencies'],
                        'diagnostics': report['diagnostics'],
                        'counterfactual': report['counterfactual'],
                        'counterfactual_rules': report.get('counterfactual_rules', {}),
                    }
                    if provenance is None:
                        provenance = context
                    elif context != provenance:
                        if args.completed:
                            parser.error('续跑时脚本、依赖或模拟环境发生变化，已停止，保留原报告')
                        environment_error = f"seed={report['seed']} 的脚本或运行环境在抽样期间变化"
                        reason = environment_error
                reached = report.get('goal_reached') is True and report.get('stop_reason') == 'finished'
                warnings = [m for m in report.get('messages', []) if m.startswith('Warning: ')]
                dropped = report.get('output_dropped', 0)
                runs.append({'seed': report.get('seed'), 'game_seconds': report.get('game_seconds'),
                             'goal_reached': reached, 'stop_reason': report.get('stop_reason'),
                             'random_mode': report.get('random_mode'),
                             'error': report.get('error'),
                             'warnings': warnings,
                             'output_dropped': dropped,
                             **{key: report[key] for key in ('state_complete', 'world_nanoseconds', 'wall_phases',
                                                           'phases', 'checkpoints', 'counterfactual_hits', 'barrier_trace') if key in report}})
                if report.get('random_mode') is not None:
                    modes.add(report['random_mode'])
                if reached:
                    times.append(report['game_seconds'])
                    total += times[-1]
                    if report.get('seed') in baseline_by_seed:
                        paired_diffs.append(times[-1] - baseline_by_seed[report['seed']])
                elif reason is None:
                    reason = (f"seed={report.get('seed')} stop_reason={report.get('stop_reason')} "
                              f"error={report.get('error')}")
                if args.fail_fast and (not reached or dropped):
                    early_stopped = True
                    early_stop_reason = reason or f"seed={report.get('seed')} dropped={dropped}"
                    if reason is None:
                        reason = early_stop_reason
            if len(runs) % args.jobs == 0:
                print(f'模拟墙钟={wall:.1f}秒 已抽样={len(runs)}轮 累计={total:.1f}游戏秒', file=sys.stderr)
            if early_stopped:
                print(f'早停触发：{early_stop_reason}', file=sys.stderr)
                break
            if baseline_by_seed and len(paired_diffs) >= args.min_screen_runs:
                mean_diff = statistics.fmean(paired_diffs)
                if mean_diff > args.slower_margin:
                    early_stopped = True
                    early_stop_reason = (f'前 {len(paired_diffs)} 轮配对均差 {mean_diff:+.3f}s > '
                                         f'阈值 {args.slower_margin:+.3f}s，提前淘汰')
                    print(f'早停触发：{early_stop_reason}', file=sys.stderr)
                    break
            if adaptive and reason is None and times:
                if len(times) >= args.min_stable_runs:
                    cur_mean = statistics.fmean(times)
                    cur_sd = statistics.stdev(times)
                    cur_se = cur_sd / math.sqrt(len(times))
                    cur_margin = student_t_critical(1 - confidence, len(times) - 1) * cur_se
                    cur_thresh = max(args.stable_abs, cur_mean * args.stable_rel)
                    if cur_margin <= cur_thresh:
                        stop_criterion = 'stable'
                        print(f'自适应结束：均值已稳定（{len(runs)}轮 均值={cur_mean:.3f}s ±{cur_margin:.3f}s ≤ {cur_thresh:.3f}s）', file=sys.stderr)
                        break
                if len(times) >= args.max_adaptive_runs:
                    stop_criterion = 'max_adaptive_runs'
                    print(f'自适应结束：已达最大稳定样本上限 {len(runs)} 轮（均值={statistics.fmean(times):.3f}s）', file=sys.stderr)
                    break
            if time.monotonic() >= deadline:
                early_stopped = True
                early_stop_reason = f'达到整批墙钟上限 {args.total_wall_seconds:g}s'
                if reason is None:
                    reason = early_stop_reason
                print(f'早停触发：{early_stop_reason}', file=sys.stderr)
                break
    batch_timed_out = time.monotonic() >= deadline and (
        stop_criterion is None if adaptive else len(runs) < sample_target
    )
    if batch_timed_out and not early_stopped:
        early_stopped = True
        early_stop_reason = f'达到整批墙钟上限 {args.total_wall_seconds:g}s'
        if reason is None:
            reason = early_stop_reason
    wall = previous_wall + time.monotonic() - started
    valid = (
        reason is None and not early_stopped
        and ((stop_criterion is not None and len(runs) > 0) if adaptive else len(runs) == sample_target)
    )
    mean = statistics.fmean(times) if times else None
    sd = statistics.stdev(times) if len(times) > 1 else None
    se = sd / math.sqrt(len(times)) if sd is not None else None
    mode = next(iter(modes)) if len(modes) == 1 else None
    margin = margin95 = None
    if valid and not counterfactual and se is not None and mode == 'game_leaderboard_random':
        margin = student_t_critical(1 - confidence, len(times) - 1) * se
        margin95 = margin
    effective_jobs = min(args.jobs, 64, len(runs) or args.jobs) if adaptive else min(args.jobs, 64, sample_target)
    est_real_runs = est_real_wall = est_real_clock = None
    if mean is not None and mean > 0:
        est_real_runs = math.ceil(7200.0 / mean)
        if backend_kind == 'csharp':
            exec_samples = [
                float(run['wall_phases']['execute'])
                for run in runs
                if run.get('goal_reached') and isinstance(run.get('wall_phases'), dict)
                and isinstance(run['wall_phases'].get('execute'), (int, float))
            ]
            if exec_samples:
                mean_exec_s = statistics.fmean(exec_samples)
            elif runs:
                mean_exec_s = wall * min(effective_jobs, len(runs)) / len(runs)
            else:
                mean_exec_s = 0.0
            # 依据本机 30 榜真实完整实机回执拟合的参考换算（非实测实机成绩）：
            # 0.85 × 单轮纯执行墙钟 × 预计7200s轮数 + 0.36s/轮 切场重置开销
            est_real_wall = round(0.85 * mean_exec_s * est_real_runs + 0.36 * est_real_runs, 1)
            sec_int = int(round(est_real_wall))
            h, rem = divmod(sec_int, 3600)
            m, s_rem = divmod(rem, 60)
            est_real_clock = f'{h}h{m:02d}m{s_rem:02d}s' if h else (f'{m}m{s_rem:02d}s' if m else f'{s_rem}s')
    summary = {
        'backend': (provenance['environment']['backend'] if provenance else (RUST_BACKEND_NAME if backend_kind == 'rust' else 'csharp-native')),
        'script': str(script), 'leaderboard': board, 'random_mode': mode,
        'mode': 'sample', 'sample_runs': len(runs) if adaptive else sample_target,
        'sampling_policy': 'adaptive' if adaptive else 'fixed',
        'stop_criterion': stop_criterion,
        'jobs': effective_jobs,
        'confidence_level': confidence if margin is not None else None,
        'runs': len(runs), 'runs_reached': len(times), 'total_game_seconds': round(total, 6),
        'valid': valid, 'invalid_reason': reason,
        'early_stopped': early_stopped, 'early_stop_reason': early_stop_reason,
        'batch_timed_out': batch_timed_out,
        'seed_start': args.seed_start, 'sample_args': args.extra,
        'runs_with_warnings': sum(bool(run['warnings']) for run in runs),
        'output_dropped': sum(run['output_dropped'] for run in runs),
        'mean_game_seconds': mean if valid and not counterfactual else None,
        'successful_mean_game_seconds': mean,
        'stdev_game_seconds': sd, 'stderr_game_seconds': se,
        'mean_ci_half_width_game_seconds': margin,
        'mean_ci95_half_width_game_seconds': margin95,
        'min_game_seconds': min(times) if times else None, 'max_game_seconds': max(times) if times else None,
        'mean_clock': clocktext(mean) if valid and not counterfactual and mean is not None else None,
        'estimated_real_game_runs': est_real_runs,
        'estimated_real_game_wall_seconds': est_real_wall,
        'estimated_real_game_wall_clock': est_real_clock,
        'counterfactual': counterfactual,
        'wall_seconds': round(wall, 2), 'environment_error': environment_error, 'detail': runs,
        **(provenance or {})}
    if args.output:
        path = args.output if args.output.is_absolute() else root / args.output
        path.parent.mkdir(parents=True, exist_ok=True)
        pending = path.with_suffix(f'.{os.getpid()}.tmp')
        pending.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        pending.replace(path)
    omit_stdout = {'detail'} if args.show_env else {'detail', 'environment', 'dependencies'}
    print(json.dumps({key: value for key, value in summary.items() if key not in omit_stdout}, ensure_ascii=False, indent=2))
    return 0 if valid else 1


if __name__ == '__main__':
    own_process_tree('session')
    sys.exit(main())
