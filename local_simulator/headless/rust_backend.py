"""Rust 模拟器（local_simulator/tfwr-sim）后端适配层，供 session.py / fast_screen.py 调用。"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import time

BACKGROUND_WORKER_FLAGS = (
    getattr(subprocess, 'CREATE_NO_WINDOW', 0)
    | getattr(subprocess, 'BELOW_NORMAL_PRIORITY_CLASS', 0)
)
RUST_BACKEND_NAME = 'rust-tfwr-sim'
_IMPORT_RE = re.compile(r'^\s*(?:import\s+([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)|from\s+([A-Za-z_]\w*)\s+import\b)')


def find_rust_binary(root: Path) -> Path | None:
    """优先使用 PGO 版本，其次使用普通 Release 版本。"""
    suffix = '.exe' if os.name == 'nt' else ''
    sub = root / 'local_simulator' / 'tfwr-sim' / 'target'
    for profile in ('pgo', 'release'):
        candidate = sub / profile / f'tfwr-sim{suffix}'
        if candidate.is_file():
            return candidate
    return None


def _normalize_board(name: str) -> str:
    board = name.strip().lower()
    return board[3:] if board.startswith('lb_') else board


def load_leaderboard_meta(root: Path) -> dict[str, dict]:
    """从仓库资源表读取全部 30 个排行榜的 DLC 归属与类型，避免硬编码。"""
    assets_path = root / 'local_simulator' / 'headless' / 'data' / 'assets.json'
    if not assets_path.is_file():
        return {}
    data = json.loads(assets_path.read_text(encoding='utf-8'))
    result = {}
    for obj in data.get('objects') or ():
        fields = obj.get('fields')
        if not isinstance(fields, dict):
            continue
        name = fields.get('leaderboardName')
        if not name:
            continue
        result[str(name).lower()] = {
            'name': str(name),
            'dlc': int(fields.get('dlc', 0) or 0),
            'type': int(fields.get('leaderboardType', 0) or 0),
            'single_drone': bool(fields.get('singleDrone', False)),
        }
    return result


def collect_local_modules(root: Path, entry_rel: Path) -> list[Path]:
    """递归收集入口脚本同目录下实际 import 的本地模块，避免加载目录内全部无关脚本。"""
    entry_abs = (root / entry_rel).resolve()
    base_dir = entry_abs.parent
    visited = {entry_abs}
    deps: list[Path] = []
    queue = [entry_abs]
    while queue:
        current = queue.pop(0)
        try:
            text = current.read_text(encoding='utf-8-sig')
        except OSError:
            continue
        for line in text.splitlines():
            code = line.split('#', 1)[0]
            match = _IMPORT_RE.match(code)
            if not match:
                continue
            names = [n.strip() for n in match.group(1).split(',')] if match.group(1) else [match.group(2)]
            for mod in names:
                if not mod or mod == '__builtins__':
                    continue
                mod_path = (base_dir / f'{mod}.py').resolve()
                if mod_path.is_file() and mod_path not in visited:
                    visited.add(mod_path)
                    deps.append(mod_path)
                    queue.append(mod_path)
    return deps


def _has_unsupported_extra(extra: list[str], board: str | None) -> bool:
    """判断 --extra 中是否包含除 --leaderboard / --act-cost / --poll-ripe / --vm-scale 之外的 C# 专属参数。"""
    idx = 0
    while idx < len(extra):
        token = extra[idx]
        if token == '--leaderboard' and board is not None and idx + 1 < len(extra):
            idx += 2
            continue
        if token in ('--act-cost', '--poll-ripe', '--vm-scale') and idx + 1 < len(extra):
            idx += 2
            continue
        return True
    return False


def extract_counterfactual_args(extra: list[str]) -> tuple[list[str], list[str], str | None]:
    """提取透传给 Rust 后端的 --act-cost / --poll-ripe / --vm-scale 规则。"""
    act_costs: list[str] = []
    poll_ripes: list[str] = []
    vm_scale: str | None = None
    idx = 0
    while idx < len(extra):
        token = extra[idx]
        if token == '--act-cost' and idx + 1 < len(extra):
            act_costs.append(extra[idx + 1])
            idx += 2
            continue
        if token == '--poll-ripe' and idx + 1 < len(extra):
            poll_ripes.append(extra[idx + 1])
            idx += 2
            continue
        if token == '--vm-scale' and idx + 1 < len(extra):
            vm_scale = extra[idx + 1]
            idx += 2
            continue
        idx += 1
    return act_costs, poll_ripes, vm_scale


def resolve_backend(root: Path, requested: str, board: str | None, extra: list[str]) -> tuple[str, Path | None]:
    """解析最终运行后端；auto 仅在满足全部安全条件时启用 Rust，显式 rust 不满足则报错。"""
    if requested == 'csharp':
        return 'csharp', None
    binary = find_rust_binary(root)
    reasons = []
    if binary is None:
        reasons.append(
            '未找到已编译的 local_simulator/tfwr-sim/target/release/tfwr-sim.exe'
            '（可在子模块内执行 cargo build --release --locked --ignore-rust-version）'
        )
    if not board:
        reasons.append('Rust 后端当前仅对接 --leaderboard 排行榜场景')
    if _has_unsupported_extra(extra, board):
        reasons.append('存在 --extra 诊断或自定义覆盖参数，须由 C# 模拟器执行')
    if reasons:
        if requested == 'rust':
            raise SystemExit('无法使用 Rust 后端：' + '；'.join(reasons))
        return 'csharp', None
    return 'rust', binary


def _read_recorded_build_id(root: Path) -> str | None:
    manifest_path = root / 'references' / 'DecompiledSource' / 'source-manifest.json'
    if not manifest_path.is_file():
        return None
    try:
        return json.loads(manifest_path.read_text(encoding='utf-8')).get('steam_build_id')
    except (OSError, ValueError):
        return None


def _binding_matches_game(binding_path: Path, root: Path) -> bool:
    if not binding_path.is_file():
        return False
    manifest_path = root / 'references' / 'DecompiledSource' / 'source-manifest.json'
    if not manifest_path.is_file():
        return True
    try:
        binding = json.loads(binding_path.read_text(encoding='utf-8'))
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return False
    game_hashes = binding.get('game_hashes') or {}
    if not isinstance(game_hashes, dict) or not game_hashes:
        return False
    # 若 binding 记录了 Core.dll 哈希，则必须与反编译清单一致。
    for item in manifest.get('assemblies') or ():
        if item.get('assembly') == 'Core.dll':
            expected = str(item.get('assembly_sha256') or '').lower()
            for key, value in game_hashes.items():
                if Path(key).name.lower() == 'core.dll':
                    return str(value).lower() == expected
    return True


def ensure_rust_assets(root: Path, binary: Path, game_root: Path | None) -> Path:
    """在仓库内 .codex/tmp/tfwr-sim-assets 维护与当前游戏版本同步的 Rust 资产缓存。"""
    assets_dir = root / '.codex' / 'tmp' / 'tfwr-sim-assets'
    data_path = assets_dir / 'data.json'
    binding_path = assets_dir / 'binding.json'
    if data_path.is_file() and _binding_matches_game(binding_path, root):
        return assets_dir
    assets_dir.mkdir(parents=True, exist_ok=True)
    cmd = [str(binary), 'extract', '--assets-dir', str(assets_dir)]
    if game_root is not None:
        cmd.extend(['--game-root', str(game_root)])
    proc = subprocess.run(
        cmd, cwd=root, capture_output=True, text=True, encoding='utf-8',
        creationflags=BACKGROUND_WORKER_FLAGS,
    )
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip()[:400]
        raise SystemExit(f'Rust 模拟器提取游戏资产失败：{detail}')
    return assets_dir


def _format_rust_error(row: dict) -> str | None:
    err = row.get('error')
    if not err:
        return None
    if isinstance(err, str):
        return err
    if isinstance(err, dict):
        key = err.get('key') or 'error'
        loc = err.get('location') or {}
        mod = loc.get('module')
        line = (loc.get('position') or {}).get('line')
        if mod and line:
            return f'{key} ({mod}.py:{line})'
        return str(key)
    return str(err)


def _map_status(status: str | None) -> str:
    return {
        'finished': 'finished',
        'simulation_limit': 'game_time_limit',
        'wall_timeout': 'wall_timeout',
        'runtime_error': 'error',
        'parse_error': 'error',
        'deadlocked': 'error',
        'native_runtime_fault': 'error',
        'engine_error': 'worker_error',
    }.get(status or '', status or 'worker_error')


def _build_normalized_report(
    row: dict,
    provenance: dict,
    *,
    script_rel: str,
    board: str,
    mining: bool,
    random_mode: str,
    run_seconds: float,
    wall_seconds: float,
    build_id: str | None,
    module_paths: dict[str, str],
    act_costs: list[str],
    poll_ripes: list[str],
    vm_scale: str | None,
) -> dict:
    status = row.get('status')
    stop_reason = _map_status(status)
    error = _format_rust_error(row)
    goal_met = row.get('goal_met') is True
    final_drones = row.get('final_drones')
    if status == 'finished' and final_drones not in (None, 1) and error is None:
        error = f'finished with {final_drones} drones still running'
    state_complete = status == 'finished' and error is None
    timing = row.get('timing') or {}
    exec_s = timing.get('execution_wall_seconds')
    init_s = timing.get('initialization_wall_seconds')

    raw_hashes = provenance.get('sources_sha256') or {}
    dependencies = {}
    for mod_name, sha in raw_hashes.items():
        dependencies[module_paths.get(mod_name, mod_name)] = sha
    if script_rel not in dependencies and len(raw_hashes) == 1:
        dependencies[script_rel] = next(iter(raw_hashes.values()))

    has_cf = bool(act_costs or poll_ripes or vm_scale is not None)
    cf_rules = {
        'act_cost': act_costs,
        'poll_ripe': poll_ripes,
        'vm_scale': float(vm_scale) if vm_scale is not None else None,
    } if has_cf else {}
    report = {
        'backend': RUST_BACKEND_NAME,
        'preset': None,
        'leaderboard': board,
        'random_mode': random_mode,
        'input_hashes': {},
        'initial_state': {'leaderboard': board, 'mining_dlc': mining},
        'scenario_parameters': {'world_size_override': 0, 'item_overrides': {}, 'unlock_overrides': {}},
        'goal': None,
        'leaderboard_goal': {'leaderboard': board, 'goal_type': row.get('goal_type')},
        'leaderboard_has_overrides': False,
        'assembly_sha256': provenance.get('engine_sha256'),
        'resources_sha256': provenance.get('asset_sha256'),
        'game_build_id': build_id,
        'game_assemblies': provenance.get('game_sha256') or {},
        'limits': {'game_seconds': run_seconds, 'wall_seconds': wall_seconds},
        'script': script_rel,
        'dependencies': dependencies,
        'diagnostics': {'trace': False, 'hot_spots': False, 'barrier_trace': False},
        'counterfactual': has_cf,
        'counterfactual_rules': cf_rules,
        'seed': row.get('seed'),
        'game_seconds': row.get('simulated_seconds'),
        'world_nanoseconds': row.get('simulated_ns'),
        'goal_reached': status == 'finished' and goal_met and error is None,
        'stop_reason': stop_reason,
        'state_complete': state_complete,
        'error': error,
        'messages': row.get('output') or [],
        'output_dropped': 0,
        'wall_phases': {
            'prepare': init_s,
            'execute': exec_s,
        },
    }
    if has_cf and isinstance(row.get('counterfactual_hits'), dict):
        report['counterfactual_hits'] = row['counterfactual_hits']
    return report


def _invoke_rust_batch(
    root: Path,
    binary: Path,
    assets_dir: Path,
    script: Path,
    dep_modules: list[Path],
    *,
    board: str,
    mining: bool,
    first_seed: int,
    count: int,
    jobs: int,
    repeatable: bool,
    run_seconds: float,
    fail_fast: bool,
    timeout: float,
    act_costs: list[str],
    poll_ripes: list[str],
    vm_scale: str | None,
) -> tuple[list[dict], dict]:
    cmd = [
        str(binary),
        str(root / script),
        '--leaderboard', board,
        '--seed', str(first_seed),
        '--count', str(count),
        '--jobs', str(max(1, min(jobs, count))),
        '--no-siblings',
        '--json',
        '--assets-dir', str(assets_dir),
    ]
    if mining:
        cmd.append('--mining-dlc')
    if repeatable:
        cmd.append('--repeatable')
    if fail_fast:
        cmd.append('--fail-fast')
    for spec in act_costs:
        cmd.extend(['--act-cost', spec])
    for spec in poll_ripes:
        cmd.extend(['--poll-ripe', spec])
    if vm_scale is not None:
        cmd.extend(['--vm-scale', vm_scale])
    for mod in dep_modules:
        cmd.extend(['--module', str(mod)])

    try:
        proc = subprocess.run(
            cmd, cwd=root, capture_output=True, text=True, encoding='utf-8',
            timeout=min(max(0.1, timeout), 20.0), creationflags=BACKGROUND_WORKER_FLAGS,
        )
    except subprocess.TimeoutExpired:
        rows = [
            {'seed': first_seed + i, 'status': 'hard_timeout', 'error': {'key': 'hard_timeout'}}
            for i in range(count)
        ]
        return rows, {}

    text = proc.stdout.strip()
    if not text:
        detail = proc.stderr.strip()[:400] or f'tfwr-sim 退出码 {proc.returncode}'
        rows = [
            {'seed': first_seed + i, 'status': 'engine_error', 'error': {'key': detail}}
            for i in range(count)
        ]
        return rows, {}
    data = json.loads(text)
    if data.get('status') == 'parse_error':
        rows = [{**data, 'seed': first_seed + i} for i in range(count)]
        return rows, data
    return data.get('runs') or [], data


def _group_contiguous(seeds: list[int]) -> list[tuple[int, int]]:
    if not seeds:
        return []
    groups = []
    start = prev = seeds[0]
    for value in seeds[1:]:
        if value == prev + 1:
            prev = value
        else:
            groups.append((start, prev - start + 1))
            start = prev = value
    groups.append((start, prev - start + 1))
    return groups


def sample_rust_reports(
    root: Path,
    binary: Path,
    game_root: Path | None,
    script: Path,
    args,
    deadline: float | None = None,
):
    """按与 session.sample_reports 相同的生成器协议产出归一化轮次报告。"""
    assets_dir = ensure_rust_assets(root, binary, game_root)
    board_key = _normalize_board(args.board)
    meta = load_leaderboard_meta(root)
    board_info = meta.get(board_key)
    board = board_info['name'] if board_info else board_key
    mining = bool(board_info and board_info['dlc'] != 0)
    dep_modules = collect_local_modules(root, script)
    module_paths = {script.stem: str(script)}
    for mod in dep_modules:
        module_paths[mod.stem] = str(mod.relative_to(root))
    build_id = _read_recorded_build_id(root)
    act_costs, poll_ripes, vm_scale = extract_counterfactual_args(args.extra)

    adaptive = getattr(args, 'adaptive', False)
    remaining = None if adaptive else (args.sample_runs or 30) - args.completed
    explicit = args.explicit_seeds
    seeded = args.seed_start is not None or explicit is not None
    random_mode = 'seeded_leaderboard_screening' if seeded else 'game_leaderboard_random'
    next_seed = (args.seed_start + args.completed) if args.seed_start is not None else 1

    # 构建需要执行的种子批次：自适应模式按小波次按需生成；带配对早停时先跑 min_screen_runs 批。
    def iter_batches():
        if adaptive:
            base = secrets.randbelow(2_000_000_000) + 1
            wave = 0
            while True:
                wave_size = max(args.jobs, getattr(args, 'min_stable_runs', 6)) if wave == 0 else args.jobs
                yield list(range(base, base + wave_size))
                base += wave_size
                wave += 1
        elif explicit is not None:
            all_seeds = list(explicit)
            if args.stop_if_slower_than is not None and args.min_screen_runs < len(all_seeds):
                yield all_seeds[:args.min_screen_runs]
                yield all_seeds[args.min_screen_runs:]
            else:
                yield all_seeds
        elif seeded:
            all_seeds = list(range(next_seed, next_seed + remaining))
            if args.stop_if_slower_than is not None and args.min_screen_runs < len(all_seeds):
                yield all_seeds[:args.min_screen_runs]
                yield all_seeds[args.min_screen_runs:]
            else:
                yield all_seeds
        else:
            # 原生 OS 熵模式每轮独立取系统熵，给定连续不重复编号即可一次多线程批量完成。
            base = secrets.randbelow(2_000_000_000) + 1
            yield list(range(base, base + remaining))

    for batch_seeds in iter_batches():
        if not batch_seeds:
            continue
        if deadline is not None and time.monotonic() >= deadline:
            return
        started = time.monotonic()
        rem_wall = (deadline - started) if deadline is not None else args.total_wall_seconds
        groups = _group_contiguous(batch_seeds)
        normalized: list[dict] = []

        if len(groups) == 1:
            first_seed, count = groups[0]
            rows, prov = _invoke_rust_batch(
                root, binary, assets_dir, script, dep_modules,
                board=board, mining=mining, first_seed=first_seed, count=count,
                jobs=args.jobs, repeatable=seeded, run_seconds=args.run_seconds,
                fail_fast=args.fail_fast, timeout=min(rem_wall, args.wall_seconds * count),
                act_costs=act_costs, poll_ripes=poll_ripes, vm_scale=vm_scale,
            )
            for row in rows:
                normalized.append(_build_normalized_report(
                    row, prov, script_rel=str(script), board=board, mining=mining,
                    random_mode=random_mode, run_seconds=args.run_seconds,
                    wall_seconds=args.wall_seconds, build_id=build_id, module_paths=module_paths,
                    act_costs=act_costs, poll_ripes=poll_ripes, vm_scale=vm_scale,
                ))
        else:
            with ThreadPoolExecutor(max_workers=min(args.jobs, len(groups))) as pool:
                futures = [
                    pool.submit(
                        _invoke_rust_batch,
                        root, binary, assets_dir, script, dep_modules,
                        board=board, mining=mining, first_seed=first_seed, count=count,
                        jobs=max(1, args.jobs // len(groups)), repeatable=seeded,
                        run_seconds=args.run_seconds, fail_fast=args.fail_fast,
                        timeout=min(rem_wall, args.wall_seconds * count),
                        act_costs=act_costs, poll_ripes=poll_ripes, vm_scale=vm_scale,
                    )
                    for first_seed, count in groups
                ]
                for future in futures:
                    rows, prov = future.result()
                    for row in rows:
                        normalized.append(_build_normalized_report(
                            row, prov, script_rel=str(script), board=board, mining=mining,
                            random_mode=random_mode, run_seconds=args.run_seconds,
                            wall_seconds=args.wall_seconds, build_id=build_id, module_paths=module_paths,
                            act_costs=act_costs, poll_ripes=poll_ripes, vm_scale=vm_scale,
                        ))

        elapsed = time.monotonic() - started
        if not normalized:
            return
        per_run_elapsed = elapsed / len(normalized)
        for report in normalized:
            yield [report], per_run_elapsed
