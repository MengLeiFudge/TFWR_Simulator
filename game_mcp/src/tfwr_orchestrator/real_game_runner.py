from __future__ import annotations

import argparse
from contextlib import contextmanager, redirect_stdout
from collections.abc import Iterator
from dataclasses import asdict, dataclass
import json
import math
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time
import sys
from typing import Any, Sequence, cast

from .config import (
    load_local_env,
    normalize_config_path,
    resolve_bepinex_log_path,
    resolve_bepinex_root,
    resolve_game_root,
    resolve_oracle_state_path,
    resolve_output_path,
    resolve_request_record_path,
    resolve_request_result_path,
    resolve_request_key_path,
    resolve_save_root,
    resolve_unity_log_path,
    to_windows_path,
)
from .leaderboard_cache import APP_ID
from .output_capture import (
    CapturedOutputs,
    FileSignature,
    LogCursor,
    OutputBaseline,
    capture_output_baseline,
    capture_request_outputs,
    file_signature,
    read_appended_lines,
    read_log_tail,
    serialize_baseline,
    deserialize_baseline,
)


load_local_env()


STATE_IO_MAX_ATTEMPTS = 20
STATE_IO_RETRY_SECONDS = 0.05
RESULT_TAIL_LINES = 80
LEADERBOARD_SUCCESS_SUMMARY_RE = re.compile(
    r"\[[^\]\r\n]+\]\s+finished=true\s+runs=[1-9][0-9]*\s+average="
)
LEADERBOARD_SUMMARY_RE = re.compile(
    r"\[[^\]\r\n]+\]\s+finished=(true|false)\s+runs=([1-9][0-9]*)\s+average=([0-9]+:[0-9]{2}\.[0-9]{3})"
)
LEADERBOARD_RUN_RE = re.compile(
    r"\[[^\]\r\n]+\]\s+run=([1-9][0-9]*)\s+time=([0-9]+:[0-9]{2}\.[0-9]{3})"
)
CONTROLLED_STOP_PREFIXES = ("reached stable leaderboard runs",)
LEADERBOARD_STABILITY_THRESHOLD = 0.10
RESOURCE_TARGETS_BY_SCRIPT = {
    "lb_hay": (("hay", 2_000_000_000.0),),
    "lb_hay_single": (("hay", 100_000_000.0),),
    "lb_wood": (("wood", 10_000_000_000.0),),
    "lb_wood_single": (("wood", 500_000_000.0),),
    "lb_carrots": (("carrot", 2_000_000_000.0),),
    "lb_carrots_single": (("carrot", 100_000_000.0),),
    "lb_pumpkins": (("pumpkin", 200_000_000.0),),
    "lb_pumpkins_single": (("pumpkin", 10_000_000.0),),
    "lb_cactus": (("cactus", 33554432.0),),
    "lb_cactus_single": (("cactus", 131072.0),),
    "lb_dinosaur": (("bone", 33_488_928.0),),
    "lb_maze": (("gold", 9863168.0),),
    "lb_maze_single": (("gold", 616448.0),),
    "lb_sunflowers": (("power", 100_000.0),),
    "lb_sunflowers_single": (("power", 10_000.0),),
}
ITEM_SNAPSHOT_RE = re.compile(r"\bitem_snapshot\b(?P<body>.*)$")
LEADERBOARD_SCRIPT_RE = re.compile(r"\[([^\]\r\n]+?)(?:\.py)?\](?=\s+(?:start\b|run=|finished=))")
LEADERBOARD_RUN_CALL_RE = re.compile(r"^\s*(?!#).*\bleaderboard_run\s*\(", re.MULTILINE)
REPO_ROOT = Path(__file__).resolve().parents[3]
LEGACY_REPO_ROOT = REPO_ROOT.with_name("tfwr_simulator")
SUSPICIOUS_PYTHON_CPU_SECONDS = 300.0

class TaskError(RuntimeError):
    """携带稳定错误码的任务接口错误；details用于机器读取。"""

    def __init__(self, code, message, **details):
        super().__init__(message)
        self.code = code
        self.details = details


def resolve_effective_action(args: argparse.Namespace) -> str:
    """先确定最终动作再校验参数：--json、--request-only 和幂等键都归为异步提交。"""
    if args.action:
        return args.action
    if args.status_only:
        return 'status'
    if args.request_only or args.json or args.idempotency_key:
        return 'submit'
    return 'run'


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "启动或复用真实 TFWR 游戏，通过 state.json 请求 Unity 模组执行目标脚本，"
            "并在结束后分别读取脚本 output.txt、BepInEx/LogOutput.log 和 Unity Player.log。"
        )
    )
    parser.add_argument('--action', choices=('run', 'submit', 'status', 'wait', 'cancel', 'result', 'health') + CONTROL_ACTIONS,
                        help='AI任务操作；指定后stdout只输出一个JSON对象。排行榜验证强制 --action submit（底层禁止同步 run）')
    parser.add_argument('--json', action='store_true',
                        help='使用JSON任务接口；默认提交（submit）后立即返回；非榜单短脚本同步等待可加 --action run')
    parser.add_argument('--request-id', type=int, help='查询、等待、取消或收取的请求ID')
    parser.add_argument('--idempotency-key', help='提交重试键；相同键和参数复用原请求，不重复启动')
    parser.add_argument('--replace', action='store_true', help='明确允许新请求停止并替换当前活动请求')
    parser.add_argument("--game-root", default=None, help="显式指定游戏安装目录。")
    parser.add_argument("--save-root", default=None, help="显式指定 Save0 目录。")
    parser.add_argument(
        "--bepinex-root",
        default=None,
        help="BepInEx 目录，可指向 R2 profile/BepInEx；也可设置 TFWR_BEPINEX_ROOT。R2 模式请先通过 R2 启动游戏。",
    )
    parser.add_argument(
        "--target-script",
        default=None,
        help="目标窗口名，可带或不带 .py；run 缺省 lb_start；arrange 须显式传入逗号分隔脚本名或使用 --scripts。",
    )
    parser.add_argument(
        "--scripts",
        nargs="+",
        default=None,
        help="arrange 专用：显式指定要按序重排并一键折叠的一个或多个脚本名（不触碰其余窗口）。",
    )
    parser.add_argument(
        "--second-script",
        default=None,
        help="dock/arrange 的锚点窗口；open 的停靠窗口，缺省 stand。",
    )
    parser.add_argument(
        "--code-file",
        default=None,
        help="open 读取的源码文件绝对路径；省略则创建空窗口。",
    )
    parser.add_argument(
        "--startup-timeout",
        type=float,
        default=30.0,
        help="旧版文本流程等待模组进入idle的最长时间，默认30秒；JSON提交遇忙立即返回。",
    )
    parser.add_argument(
        "--total-timeout",
        type=float,
        default=None,
        help="客户端愿意等待的现实秒数；run/wait/文本同步模式必须显式给出，submit不接受，控制命令省略时按300秒。",
    )
    parser.add_argument(
        "--poll-interval",
        type=float,
        default=0.5,
        help="轮询状态机并在结束后读取 output/log 输出的时间间隔，默认 0.5 秒。",
    )
    parser.add_argument(
        "--output-stall-timeout",
        type=float,
        default=30.0,
        help="请求运行后 BepInEx 日志连续无新增输出的最长墙钟秒数，默认 30 秒；设为 0 可关闭。",
    )
    parser.add_argument(
        "--max-leaderboard-runs",
        type=int,
        default=2,
        help=(
            "打榜迭代验证时至少等待的完成轮数；默认 2。达到该轮数后，"
            "只有最近两轮时间差异不超过 10%% 才主动停止；设为 0 表示不按轮次停止。"
        ),
    )
    parser.add_argument(
        "--request-only",
        action="store_true",
        help="只提交请求并返回；默认拒绝覆盖活动请求，替换须显式加 --replace。"
    )
    parser.add_argument(
        "--status-only",
        action="store_true",
        help=(
            "读取 state.json、BepInEx 与 Unity 日志尾部；请求尚未结束时默认跳过游戏 output.txt，"
            "避免和游戏 Logger 抢文件句柄。"
        ),
    )
    parser.add_argument(
        "--status-lines",
        type=int,
        default=80,
        help="文本状态和JSON回执中每份输出的尾部行数，默认80；完整结果仍留存。",
    )
    parser.add_argument(
        "--include-game-output",
        action="store_true",
        help="--status-only 即使 state=running 也读取游戏 output.txt；仅在确认游戏不在写日志时使用。",
    )
    parser.add_argument(
        "--full-logs",
        action="store_true",
        help="在 JSON stdout 中输出完整日志尾部数组（含 item_snapshot 与 unity_log_lines）；默认精简输出以防截断，完整日志仍留存在 result_path。",
    )
    args = parser.parse_args(argv)
    args.effective_action = resolve_effective_action(args)
    if args.action is not None and args.request_only:
        parser.error('--request-only 不能与 --action 同用；异步投递直接写 --action submit')
    if args.action is not None and args.status_only:
        parser.error('--status-only 不能与 --action 同用；状态查询写 --action status')
    if args.idempotency_key is not None:
        if args.effective_action not in SUBMIT_ACTIONS:
            parser.error('--idempotency-key 只用于提交类操作')

    if args.total_timeout is not None and (not math.isfinite(args.total_timeout) or args.total_timeout <= 0):
        parser.error('--total-timeout 须为大于0的有限现实秒数')
    if args.effective_action == 'submit' and args.total_timeout is not None:
        parser.error('submit只投递不等待，不接受--total-timeout；按ID监控请提交后用--action wait')
    if args.effective_action in ('run', 'wait') and args.total_timeout is None:
        parser.error(f'{args.effective_action}是同步等待入口，必须显式提供--total-timeout（客户端愿意等待的现实秒）')
    if args.total_timeout is None:
        args.total_timeout = 300.0
    for name in ('startup_timeout', 'total_timeout', 'poll_interval', 'output_stall_timeout'):
        value = getattr(args, name)
        if not math.isfinite(value) or value < 0 or (name in ('startup_timeout', 'total_timeout', 'poll_interval') and value == 0):
            parser.error(f'{name} 必须是有效的非负秒数；启动/等待/轮询须大于0')
    if args.request_id is not None and not 0 <= args.request_id <= 2147483647:
        parser.error('request-id须为非负Int32')
    if args.max_leaderboard_runs < 0 or args.status_lines < 0:
        parser.error('max-leaderboard-runs和status-lines不能为负数')
    if args.idempotency_key is not None and not 1 <= len(args.idempotency_key.strip()) <= 200:
        parser.error('idempotency-key须为1～200个字符')
    if args.request_only and args.status_only:
        parser.error('request-only与status-only不能同时使用')
    if args.action and (args.request_only or args.status_only):
        parser.error('action不能与request-only/status-only同时使用')
    if args.request_id is not None and args.action not in ('status', 'wait', 'cancel', 'result'):
        parser.error('request-id只能用于status/wait/cancel/result')
    if args.idempotency_key and args.action not in (None, *SUBMIT_ACTIONS):
        parser.error('idempotency-key只能用于提交脚本或控制命令')
    if args.include_game_output and (args.action or args.json or args.idempotency_key):
        parser.error('JSON任务接口仅在收取终态时读取output.txt，不支持include-game-output')
    if args.idempotency_key and args.status_only:
        parser.error('idempotency-key不能用于status-only')
    if args.replace and (args.status_only or args.action not in (None, *SUBMIT_ACTIONS)):
        parser.error('replace只能用于提交脚本或控制命令')
    if args.scripts is not None and args.action != 'arrange':
        parser.error('--scripts 仅用于 --action arrange')
    if args.action == 'arrange':
        raw_items: list[str] = []
        if args.scripts:
            raw_items.extend(args.scripts)
        if args.target_script:
            raw_items.append(args.target_script)
        names: list[str] = []
        seen_names: set[str] = set()
        for item in raw_items:
            for part in re.split(r'[,;\r\n]+', item):
                norm = normalize_target_script_name(part)
                if norm and norm not in seen_names:
                    seen_names.add(norm)
                    names.append(norm)
        if not names:
            parser.error('arrange 必须显式指定至少一个脚本（使用 --scripts a b ... 或 --target-script a,b），禁止重排全部窗口')
        args.target_script = ','.join(names)
    if args.target_script is None and args.action not in WINDOW_ACTIONS:
        args.target_script = 'lb_start'
    if args.effective_action == 'run':
        violation = find_sync_leaderboard_violation(
            args.target_script,
            max_leaderboard_runs=args.max_leaderboard_runs,
            save_root=args.save_root,
            check_file_content=True,
        )
        if violation is not None:
            parser.error(violation)
    return args


def normalize_target_script_name(target_script: str | None) -> str | None:
    if target_script is None:
        return None
    value = target_script.strip()
    if not value:
        return None
    if value.endswith(".py"):
        value = value[:-3]
    return value or None


def is_leaderboard_script_name(target_script: str | None) -> bool:
    name = normalize_target_script_name(target_script)
    if not name:
        return False
    lower = name.lower()
    return lower in ("test", "lb_start") or lower.startswith("lb_")


def script_contains_leaderboard_run(
    target_script: str | None,
    *,
    save_root: str | Path | None = None,
) -> bool:
    name = normalize_target_script_name(target_script)
    if not name:
        return False
    root = resolve_save_root(save_root, required=False)
    if root is None:
        return False
    script_path = root / f"{name}.py"
    try:
        text = script_path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return False
    return bool(LEADERBOARD_RUN_CALL_RE.search(text))


def find_sync_leaderboard_violation(
    target_script: str | None,
    *,
    max_leaderboard_runs: int = 2,
    save_root: str | Path | None = None,
    check_file_content: bool = True,
) -> str | None:
    target = normalize_target_script_name(target_script)
    if is_leaderboard_script_name(target):
        return (
            f"排行榜验证脚本（{target}）禁止使用同步 run 模式；"
            "必须使用 --action submit 异步投递，再按返回的 request_id 使用 "
            "--action status / --action wait（完整统计加 --max-leaderboard-runs 0） / --action result 监控与收取。"
        )
    if max_leaderboard_runs == 0:
        return (
            "排行榜完整统计（--max-leaderboard-runs 0）禁止使用同步 run 模式；"
            "必须使用 --action submit 异步投递，再用 --action wait --request-id <id> --max-leaderboard-runs 0 --total-timeout <秒> 监控。"
        )
    if check_file_content and script_contains_leaderboard_run(target, save_root=save_root):
        return (
            f"目标脚本 {target}.py 包含 leaderboard_run(...) 调用，属于排行榜验证，禁止使用同步 run 模式；"
            "必须使用 --action submit 异步投递，再按 request_id 监控与收取。"
        )
    return None


CONTROL_PROTOCOLS = {
    'prepare': 2, 'quit': 2,
    'save': 3, 'play': 3, 'stop': 3, 'ok': 3,
    'open': 3, 'close': 3, 'minimize': 3, 'unminimize': 3,
    'dock': 3, 'arrange': 3, 'list': 3,
}
CONTROL_ACTIONS = tuple(CONTROL_PROTOCOLS)
SUBMIT_ACTIONS = ('run', 'submit', *CONTROL_ACTIONS)
TERMINAL_STATUSES = ('done', 'failed', 'superseded')
WINDOW_ACTIONS = ('open', 'close', 'minimize', 'unminimize', 'dock', 'arrange')


def required_protocol_version(command: str) -> int:
    """运行请求不带时限字段，需要0.3.1（协议4）；控制命令按各自最低版本。"""
    if command in ('run', 'submit'):
        return 4
    return CONTROL_PROTOCOLS.get(command, 1)


def build_requested_state(
    *,
    request_id: int,
    target_script: str,
) -> dict[str, object]:
    return {
        "request_id": request_id,
        "status": "requested",
        "target_script": normalize_target_script_name(target_script),
        "started_at": None,
        "finished_at": None,
        "last_error": None,
    }


def build_idle_state(*, request_id: int, protocol_version: int = 1) -> dict[str, object]:
    return {
        "request_id": request_id,
        "status": "idle",
        "protocol_version": protocol_version,
        "target_script": None,
        "started_at": None,
        "finished_at": None,
        "last_error": None,
    }


def build_stop_requested_state(current_state: dict[str, object], message: str) -> dict[str, object]:
    return {
        "request_id": cast(int, current_state["request_id"]),
        "status": "stop_requested",
        "command": current_state.get("command"),
        "protocol_version": current_state.get("protocol_version", 1),
        "target_script": normalize_target_script_name(str(current_state.get("target_script") or "")),
        "started_at": current_state.get("started_at"),
        "finished_at": None,
        "last_error": message,
    }


def read_tail_lines(path: Path | None, max_lines: int) -> tuple[str, ...]:
    return read_log_tail(path, max_lines)


def read_text_with_retries(path: Path) -> str:
    last_error: BaseException | None = None
    for attempt in range(STATE_IO_MAX_ATTEMPTS):
        try:
            return path.read_text(encoding="utf-8", errors="ignore")
        except (OSError, PermissionError) as exc:
            last_error = exc
            if attempt + 1 >= STATE_IO_MAX_ATTEMPTS:
                break
            time.sleep(STATE_IO_RETRY_SECONDS)
    raise RuntimeError(f"读取文件失败: {path}") from last_error


def next_request_id(current_state: dict[str, object] | None) -> int:
    """在文件事务内分配递增 ID；缺失状态不能视为新会话。"""
    if current_state is None:
        raise RuntimeError("模组状态文件尚未生成，请先通过对应的 BepInEx/profile 启动游戏。")
    request_id = cast(int, current_state["request_id"]) + 1
    if request_id > 2_147_483_647:
        raise RuntimeError("请求编号已耗尽，请停止客户端和游戏后归档并移除状态文件，再启动游戏。")
    return request_id


def resolve_game_executable(game_root: str | Path | None = None) -> Path:
    root = resolve_game_root(game_root)
    assert root is not None
    candidates = sorted(
        path
        for path in root.iterdir()
        if path.is_file() and path.suffix.lower() == ".exe" and "CrashHandler" not in path.name
    )
    if not candidates:
        raise FileNotFoundError(f"游戏目录下未找到可执行文件: {root}")
    return candidates[0]


def read_state_file(state_path: Path) -> dict[str, object] | None:
    """只有文件不存在时返回 None；损坏或占用不能触发请求编号重置。"""
    last_error: Exception | None = None
    for attempt in range(STATE_IO_MAX_ATTEMPTS):
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
            if not isinstance(state, dict):
                raise ValueError("状态必须是 JSON 对象")
            request_id = state.get("request_id")
            if type(request_id) is not int or not 0 <= request_id <= 2_147_483_647:
                raise ValueError("request_id 必须是非负的 32 位整数")
            status = state.get("status")
            if not isinstance(status, str) or status not in {"idle", "requested", "running", "stop_requested", "done", "failed", "superseded"}:
                raise ValueError("未知状态 status")
            return state
        except FileNotFoundError:
            return None
        except (ValueError, OSError) as exc:
            last_error = exc
            if attempt + 1 < STATE_IO_MAX_ATTEMPTS:
                time.sleep(STATE_IO_RETRY_SECONDS)
    raise RuntimeError(f"读取状态文件失败，请检查内容和权限: {state_path}") from last_error


@contextmanager
def state_transaction(state_path: Path) -> Iterator[None]:
    """与模组共用独占创建的短时锁；锁内只读改写状态，不等待游戏执行。"""
    state_path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = Path(str(state_path) + ".lock")
    for attempt in range(STATE_IO_MAX_ATTEMPTS):
        try:
            fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            break
        except FileExistsError:
            if attempt + 1 >= STATE_IO_MAX_ATTEMPTS:
                raise RuntimeError(
                    f"状态文件锁持续被占用: {lock_path}。若进程异常退出，请先停止游戏和全部客户端，再移除残留锁。"
                ) from None
            time.sleep(STATE_IO_RETRY_SECONDS)
    try:
        os.close(fd)
        yield
    finally:
        lock_path.unlink(missing_ok=True)


def write_state_file(state_path: Path, state: dict[str, object]) -> None:
    """原子替换协议状态或客户端回执；调用方须持有所属状态文件的事务锁。"""
    state_path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(state, ensure_ascii=True, indent=2, sort_keys=True) + "\n"
    last_error: BaseException | None = None

    for attempt in range(STATE_IO_MAX_ATTEMPTS):
        temp_path: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                delete=False,
                dir=state_path.parent,
                prefix=f"{state_path.name}.",
                suffix=".tmp",
            ) as handle:
                handle.write(payload)
                temp_path = Path(handle.name)
            os.replace(str(temp_path), str(state_path))
            return
        except (OSError, PermissionError) as exc:
            last_error = exc
            if temp_path is not None and temp_path.exists():
                temp_path.unlink(missing_ok=True)
            if attempt + 1 >= STATE_IO_MAX_ATTEMPTS:
                break
            time.sleep(STATE_IO_RETRY_SECONDS)

    raise RuntimeError(f"写入状态文件失败: {state_path}") from last_error


# 直接从 exe 启动时必须自己声明 Steam 身份，否则 Steam 不初始化、DLC 检测得到 0 项解锁。
STEAM_LAUNCH_ENV = {"SteamAppId": str(APP_ID), "SteamGameId": str(APP_ID)}


def launch_windows_game(exe_path: Path) -> tuple[int, bool]:
    if os.name == "nt":
        process = subprocess.Popen([str(exe_path)], env={**os.environ, **STEAM_LAUNCH_ENV})
        return (process.pid, False)

    windows_exe = to_windows_path(exe_path)
    environment = "; ".join(f"$env:{key}='{value}'" for key, value in STEAM_LAUNCH_ENV.items())
    command = [
        "powershell.exe",
        "-NoProfile",
        "-Command",
        f"{environment}; $p = Start-Process -FilePath '{windows_exe}' -PassThru; $p.Id",
    ]
    completed = subprocess.run(command, check=True, capture_output=True, text=True)
    pid_text = completed.stdout.strip().splitlines()[-1]
    return (int(pid_text), True)


def find_game_process_id(process_name: str = "TheFarmerWasReplaced.exe") -> int | None:
    completed = subprocess.run(["tasklist.exe", "/FI", f"IMAGENAME eq {process_name}"], check=False, capture_output=True, timeout=5)
    if completed.returncode != 0:
        return None
    return extract_pid_from_tasklist_output(completed.stdout.decode("utf-8", errors="ignore"), process_name)


def extract_pid_from_tasklist_output(text: str, process_name: str) -> int | None:
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line.startswith(process_name):
            continue
        parts = line.split()
        if len(parts) >= 2 and parts[1].isdigit():
            return int(parts[1])
    return None


def ensure_game_running(exe_path: Path, *, bepinex_root: Path | None = None) -> tuple[int, bool]:
    """手动安装可自动启动；外置 profile 由 R2 负责启动参数。"""
    existing_pid = find_game_process_id(exe_path.name)
    if existing_pid is not None:
        return (existing_pid, False)
    if bepinex_root is not None and bepinex_root.resolve() != (exe_path.parent / "BepInEx").resolve():
        raise RuntimeError(f"请先通过 R2 启动对应 profile 的模组游戏，再连接: {bepinex_root}")
    return launch_windows_game(exe_path)


def acknowledge_terminal_state(state_path: Path, request_id: int | None = None) -> dict[str, object]:
    """只确认锁内仍属于指定请求的终态，不能把后来的请求清成 idle。"""
    with state_transaction(state_path):
        current = read_state_file(state_path)
        if current is None:
            raise FileNotFoundError(f"状态文件不存在: {state_path}")
        if request_id is not None and current["request_id"] != request_id:
            return current
        if current["status"] not in {"done", "failed", "superseded"}:
            return current
        idle_state = build_idle_state(request_id=cast(int, current["request_id"]), protocol_version=cast(int, current.get("protocol_version", 1)))
        write_state_file(state_path, idle_state)
        return idle_state


def request_script_stop(state_path: Path, request_id: int, message: str) -> bool:
    """取消仍待启动或正在运行的指定请求；已完成或已被替换时不写入。"""
    with state_transaction(state_path):
        current = read_state_file(state_path)
        if current is None or current["request_id"] != request_id:
            return False
        if current["status"] not in {"requested", "running"}:
            return False
        write_state_file(state_path, build_stop_requested_state(current, message))
        return True


def wait_for_status(
    *,
    state_path: Path,
    pid: int,
    request_id: int,
    accepted_statuses: set[str],
    timeout_seconds: float,
    poll_interval: float,
    baseline: OutputBaseline,
    output_stall_timeout: float,
    max_leaderboard_runs: int,
) -> dict[str, object]:
    deadline = time.monotonic() + timeout_seconds
    last_output_activity_at = time.monotonic()
    log_cursor = LogCursor(baseline.mod_output_path, baseline.mod_output_signature)
    monitor = new_task_monitor()
    run_times = monitor['runs']
    next_process_check_at = 0.0
    stop_requested_for_stall = False
    controlled_stop_message: str | None = None
    last_live_progress_at = 0.0
    last_live_progress_line = ""
    leaderboard_screen_logged = False
    while time.monotonic() < deadline:
        loop_now = time.monotonic()
        current = read_state_file(state_path)
        if current is not None:
            current_request_id = cast(int, current["request_id"])
            status = str(current.get("status", ""))
            if current_request_id > request_id or (current_request_id == request_id and status == 'idle'):
                receipt = read_record(resolve_request_record_path(state_path, request_id))
                if receipt and receipt.get('result') is not None:
                    return receipt['result']
            if current.get('leaderboard_screen'):
                # 结果页打开时游戏仍报告执行中、日志也不再增长；不把它当成停滞。
                last_output_activity_at = loop_now
                if not leaderboard_screen_logged:
                    print(
                        f"real_game_runner leaderboard_screen request_id={request_id}"
                        "：排行榜结果页已打开，等模组按 OK 关闭",
                        flush=True,
                    )
                    leaderboard_screen_logged = True
            else:
                leaderboard_screen_logged = False
            if current_request_id > request_id and "superseded" in accepted_statuses:
                return {
                    "request_id": request_id,
                    "status": "superseded",
                    "target_script": None,
                    "started_at": None,
                    "finished_at": current.get("finished_at"),
                    "last_error": f"superseded by request_id={current_request_id}",
                }
            if current_request_id == request_id and status in accepted_statuses:
                if controlled_stop_message is not None and status == "failed":
                    current = dict(current)
                    current["last_error"] = controlled_stop_message
                return current
            if current_request_id == request_id and status == "running":
                appended = log_cursor.read_lines()
                if appended:
                    last_output_activity_at = loop_now
                accumulate_task_lines(monitor, appended, request_id)

                if loop_now - last_live_progress_at >= 5.0:
                    last_live_progress_at = loop_now
                    summary = LEADERBOARD_SUMMARY_RE.search(monitor.get('summary', ''))
                    live_lines = format_leaderboard_average(run_times, summary)
                    if not live_lines and not monitor['full_statistics']:
                        snapshots = tuple(monitor[key] for key in ('first_snapshot', 'latest_snapshot') if key in monitor)
                        live_lines = build_progress_estimate_lines(CapturedOutputs((), snapshots), monitor.get('script'))
                    if live_lines and live_lines[-1] != last_live_progress_line:
                        last_live_progress_line = live_lines[-1]
                        print(f"real_game_runner live {last_live_progress_line}", flush=True)

                completed_runs = len(run_times)
                if (
                    max_leaderboard_runs > 0
                    and completed_runs >= max_leaderboard_runs
                    and leaderboard_runs_are_stable(run_times, LEADERBOARD_STABILITY_THRESHOLD)
                ):
                    average_time = sum(run_times) / completed_runs
                    message = (
                        f"reached stable leaderboard runs {completed_runs} "
                        f"avg={format_leaderboard_seconds(average_time)}"
                    )
                    if not request_script_stop(state_path, request_id, message):
                        continue
                    print(f"real_game_runner stable_runs request_id={request_id} {message}")
                    controlled_stop_message = message
                    max_leaderboard_runs = 0
                elif (
                    output_stall_timeout > 0
                    and
                    not stop_requested_for_stall
                    and loop_now - last_output_activity_at >= output_stall_timeout
                ):
                    message = (
                        f"mod log stalled for {output_stall_timeout:g}s "
                        f"after mod_lines={monitor.get('request_line_count', 0)}"
                    )
                    if not request_script_stop(state_path, request_id, message):
                        continue
                    stop_requested_for_stall = True
                    print(f"real_game_runner output_stall request_id={request_id} {message}")
        # 正常退出可能先于客户端轮询；先收取同一请求的终态，再判断进程是否消失。
        if loop_now >= next_process_check_at:
            try:
                process_running = is_windows_process_running(pid)
            except subprocess.TimeoutExpired:
                # 查询超时不能证明游戏退出；原有请求超时和日志停滞检测仍生效。
                print(f"real_game_runner process_check_timeout pid={pid}，继续监控请求状态与模组日志", file=sys.stderr, flush=True)
            else:
                if not process_running:
                    raise RuntimeError(f"游戏进程已退出: pid={pid}")
            next_process_check_at = time.monotonic() + 1.0
        time.sleep(min(max(0.05, poll_interval), max(0, deadline - time.monotonic())))
    raise TimeoutError(f"等待状态 {sorted(accepted_statuses)} 超时: request_id={request_id} state_path={state_path}")


def wait_for_ready_state(
    *,
    state_path: Path,
    pid: int,
    timeout_seconds: float,
    poll_interval: float,
) -> dict[str, object]:
    deadline = time.monotonic() + timeout_seconds
    while time.monotonic() < deadline:
        if not is_windows_process_running(pid):
            raise RuntimeError(f"游戏进程已退出: pid={pid}")
        current = read_state_file(state_path)
        if current is not None:
            status = str(current.get("status", ""))
            if status in {"done", "failed", "superseded"}:
                raise RuntimeError(f"请求{current['request_id']}尚未回收；先执行 --action result --request-id {current['request_id']}")
            elif status == "idle":
                return current
        time.sleep(max(0.05, poll_interval))
    raise TimeoutError(f"等待模组进入 idle 超时: state_path={state_path}")


def request_script_run(
    *,
    state_path: Path,
    target_script: str,
    replace_current: bool = False,
) -> int:
    """锁内检查空闲再提交；显式替换才允许覆盖活动请求。"""
    if not normalize_target_script_name(target_script):
        raise ValueError("target-script 不能为空。")
    with state_transaction(state_path):
        current = read_state_file(state_path)
        published = cast(int, (current or {}).get('protocol_version', 1))
        if published < 4:
            raise ValueError(
                f"模组协议版本{published}不支持无时限运行，请更新 TFWR Oracle Runner 到 0.3.1 并重启游戏。"
            )
        require_available(current, replace_current, state_path)
        request_id = allocate_request_id(state_path, current)
        write_state_file(
            state_path,
            build_requested_state(
                request_id=request_id,
                target_script=target_script,
            ),
        )
        return request_id


def is_windows_process_running(pid: int) -> bool:
    command = ["tasklist" if os.name == "nt" else "tasklist.exe", "/FI", f"PID eq {pid}"]
    completed = subprocess.run(command, check=False, capture_output=True, timeout=5)
    text = completed.stdout.decode("utf-8", errors="ignore")
    return completed.returncode == 0 and str(pid) in text


def terminate_windows_process(pid: int) -> None:
    command = ["taskkill" if os.name == "nt" else "taskkill.exe", "/PID", str(pid), "/T", "/F"]
    subprocess.run(command, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def _print_captured_outputs(outputs: CapturedOutputs, *, game_output_skipped: bool = False) -> None:
    print(f"game_output_lines={len(outputs.game_output_lines)}")
    if game_output_skipped:
        print("game_output skipped state=running reason=avoid_output_lock")
    for line in outputs.game_output_lines:
        print(f"game_output {line}")
    print(f"mod_output_lines={len(outputs.mod_output_lines)}")
    for line in outputs.mod_output_lines:
        print(f"mod_output {line}")
    print(f"unity_log_lines={len(outputs.unity_log_lines)}")
    for line in outputs.unity_log_lines:
        print(f"unity_log {line}")

def target_requires_leaderboard_summary(target_script: str | None) -> bool:
    return normalize_target_script_name(target_script) == "lb_start"


def has_successful_leaderboard_summary(outputs: CapturedOutputs) -> bool:
    return any(
        LEADERBOARD_SUCCESS_SUMMARY_RE.search(line)
        for line in (*outputs.game_output_lines, *outputs.mod_output_lines)
    )


def count_leaderboard_runs(lines: tuple[str, ...]) -> int:
    return len(parse_leaderboard_run_times(lines))


def parse_leaderboard_run_times(lines: tuple[str, ...], include_summary: bool = False) -> tuple[float, ...]:
    run_times: list[float] = []
    for line in lines:
        match = LEADERBOARD_RUN_RE.search(line)
        if match is not None:
            seconds = parse_leaderboard_clock(match.group(2))
            if seconds is not None:
                run_times.append(seconds)
            continue
        if include_summary:
            summary_match = LEADERBOARD_SUMMARY_RE.search(line)
            if summary_match is None:
                continue
            if summary_match.group(1) != "true":
                continue
            seconds = parse_leaderboard_clock(summary_match.group(3))
            if seconds is not None:
                run_times = [seconds] * int(summary_match.group(2))
    return tuple(run_times)


def parse_leaderboard_clock(value: str) -> float | None:
    minute_text, separator, second_text = value.partition(":")
    if separator != ":":
        return None
    try:
        return int(minute_text) * 60.0 + float(second_text)
    except ValueError:
        return None


def format_leaderboard_seconds(seconds: float) -> str:
    if seconds < 0:
        seconds = 0.0
    total_milliseconds = int(seconds * 1000 + 0.5)
    total_seconds, milliseconds = divmod(total_milliseconds, 1000)
    minutes, second = divmod(total_seconds, 60)
    return f"{minutes}:{second:02d}.{milliseconds:03d}"


def leaderboard_runs_are_stable(run_times: Sequence[float], threshold: float) -> bool:
    if len(run_times) < 2:
        return False
    previous_time, latest_time = run_times[-2], run_times[-1]
    baseline = min(previous_time, latest_time)
    if baseline <= 0:
        return False
    return abs(latest_time - previous_time) / baseline <= threshold


def parse_item_snapshot(line: str) -> dict[str, str]:
    match = ITEM_SNAPSHOT_RE.search(line)
    if match is None:
        return {}
    values: dict[str, str] = {}
    for token in match.group("body").strip().split():
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        values[key] = value
    return values


def to_float(value: str | None) -> float | None:
    if value is None:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def infer_progress_script(outputs: CapturedOutputs, target_script: str | None) -> str | None:
    normalized = normalize_target_script_name(target_script)
    if normalized and normalized != "lb_start":
        return normalized
    combined_lines = (*outputs.game_output_lines, *outputs.mod_output_lines)
    for line in reversed(combined_lines):
        snapshot = parse_item_snapshot(line)
        script = snapshot.get("leaderboard_script")
        if script:
            return normalize_target_script_name(script)
        match = LEADERBOARD_SCRIPT_RE.search(line)
        if match is not None:
            return normalize_target_script_name(match.group(1))
    return None


def format_seconds(seconds: float) -> str:
    if seconds < 0:
        seconds = 0
    whole_seconds = int(seconds + 0.5)
    minutes, second = divmod(whole_seconds, 60)
    hours, minute = divmod(minutes, 60)
    if hours > 0:
        return f"{hours}:{minute:02d}:{second:02d}"
    return f"{minute}:{second:02d}"


def build_progress_estimate_lines(outputs: CapturedOutputs, target_script: str | None) -> tuple[str, ...]:
    """首轮按库存净增长估算剩余和总游戏秒数；批量收获前明确返回不可估算。"""
    if parse_leaderboard_run_times(outputs.mod_output_lines, include_summary=True):
        return ()
    script = infer_progress_script(outputs, target_script)
    if script == "lb_fastest_reset":
        return ("progress_estimate script=lb_fastest_reset prediction=true unavailable reason=unlock_objective",)
    if script is None or script not in RESOURCE_TARGETS_BY_SCRIPT:
        return ()
    snapshots = [
        snapshot for line in outputs.mod_output_lines
        if (snapshot := parse_item_snapshot(line))
        and normalize_target_script_name(snapshot.get("leaderboard_script")) == script
    ]
    if not snapshots:
        return ()
    latest = snapshots[-1]
    # 状态查看可能只读日志尾部；不能跨请求或跨轮次计算速率。
    snapshots = [s for s in snapshots if s.get("request_id") == latest.get("request_id")
                 and s.get("leaderboard_runs") == latest.get("leaderboard_runs")]
    if (to_float(latest.get("leaderboard_runs")) or 0) > 0:
        return ()
    first = snapshots[0]
    first_time = to_float(first.get("game_time") or first.get("sim_time"))
    latest_time = to_float(latest.get("game_time") or latest.get("sim_time"))
    first_real = to_float(first.get("real_elapsed"))
    latest_real = to_float(latest.get("real_elapsed"))
    lines: list[str] = []
    for item, target in RESOURCE_TARGETS_BY_SCRIPT[script]:
        value = to_float(latest.get(item))
        initial = to_float(first.get(item))
        prefix = f"progress_estimate script={script} item={item} target={target:.0f} prediction=true"
        if value is None or initial is None:
            lines.append(f"{prefix} unavailable reason=missing_item_value")
            continue
        percent = min(100.0, max(0.0, value / target * 100.0))
        prefix += f" current={value:.0f} progress_percent={percent:.3f}"
        if latest_time is not None:
            prefix += f" game_time={latest_time:.3f}"
        if value >= target:
            lines.append(f"{prefix} target_reached=true awaiting_settlement=true")
            continue
        if first_time is None or latest_time is None or latest_time <= first_time:
            lines.append(f"{prefix} unavailable reason=insufficient_game_time")
            continue
        if value <= initial:
            lines.append(f"{prefix} unavailable reason=no_positive_rate")
            continue
        rate = (value - initial) / (latest_time - first_time)
        remaining = (target - value) / rate
        total = latest_time + remaining
        fields = [prefix, "basis=inventory_linear",
                  f"rate_per_game_second={rate:.3f}",
                  f"eta_game_seconds={remaining:.3f} eta_game_time={format_seconds(remaining)}",
                  f"estimated_total_game_seconds={total:.3f} estimated_total_game_time={format_seconds(total)}"]
        if first_real is not None and latest_real is not None and latest_real > first_real:
            speed = (latest_time - first_time) / (latest_real - first_real)
            fields.extend([f"game_seconds_per_real_second={speed:.3f}",
                           f"eta_real_seconds={remaining / speed:.3f} eta_real_time={format_seconds(remaining / speed)}"])
        first_tick = to_float(first.get("game_tick"))
        latest_tick = to_float(latest.get("game_tick"))
        if first_tick is not None and latest_tick is not None and latest_tick >= first_tick:
            fields.append(f"tick_per_game_second={(latest_tick - first_tick) / (latest_time - first_time):.3f}")
        lines.append(" ".join(fields))
    return tuple(lines)


def build_leaderboard_average_lines(outputs: CapturedOutputs) -> tuple[str, ...]:
    # 模组日志为追加式完成轮真源；output.txt 可能复写或重复包含相同行，不能相加。
    run_times = parse_leaderboard_run_times(outputs.mod_output_lines)
    summaries = [match for line in outputs.mod_output_lines
                 if (match := LEADERBOARD_SUMMARY_RE.search(line)) and match.group(1) == "true"]
    return format_leaderboard_average(run_times, summaries[-1] if summaries else None)


def format_leaderboard_average(run_times: Sequence[float], summary: re.Match[str] | None) -> tuple[str, ...]:
    if not run_times and summary is None:
        return ()
    run_count = len(run_times)
    average_time = sum(run_times) / run_count if run_count else 0.0
    if summary is not None:
        run_count = int(summary.group(2))
        average_time = parse_leaderboard_clock(summary.group(3)) or 0.0
    # 总均值不能复制成 N 条相同单轮数据，否则会伪造 stable=true。
    stable = leaderboard_runs_are_stable(run_times, LEADERBOARD_STABILITY_THRESHOLD)
    fields = [
        "leaderboard_average",
        f"runs={run_count}",
        f"average={format_leaderboard_seconds(average_time)}",
        f"stable={str(stable).lower()}",
    ]
    if len(run_times) >= 2:
        previous_time, latest_time = run_times[-2], run_times[-1]
        baseline = min(previous_time, latest_time)
        if baseline > 0:
            fields.append(f"last_two_delta_ratio={abs(latest_time - previous_time) / baseline:.3f}")
    return (" ".join(fields),)


def is_controlled_stop(result: dict[str, object]) -> bool:
    error = str(result.get("last_error") or "")
    return any(error.startswith(prefix) for prefix in CONTROLLED_STOP_PREFIXES)


def print_status_only(args: argparse.Namespace) -> int:
    state_path = resolve_oracle_state_path(args.game_root, bepinex_root=args.bepinex_root)
    state = read_state_file(state_path)
    game_output_path = resolve_output_path(args.save_root, required=False)
    mod_output_path = resolve_bepinex_log_path(args.game_root, required=False, bepinex_root=args.bepinex_root)
    unity_log_path = resolve_unity_log_path(args.save_root, required=False)
    max_lines = max(0, int(args.status_lines))
    should_read_game_output = bool(args.include_game_output) or not (
        isinstance(state, dict) and state.get("status") in {"requested", "running", "stop_requested"}
    )
    # 有回执时从请求起点统计；旧请求只有有界日志尾部，不能据此宣称完整均值。
    receipt = None
    if state and state['request_id']:
        with state_transaction(state_path):
            receipt = read_record(resolve_request_record_path(state_path, cast(int, state['request_id'])))
    if receipt and receipt.get('result') is not None:
        saved = receipt['result']
        if receipt.get('result_file'):
            assert state is not None
            saved = read_record(resolve_request_result_path(state_path, cast(int, state['request_id'])))
            if saved is None:
                raise TaskError('result_unavailable', '完整结果文件缺失', request_id=state['request_id'])
        mod_lines = tuple(saved['outputs']['mod_output_lines'])
    elif receipt and 'baseline' in receipt:
        baseline = deserialize_baseline(receipt['baseline'])
        mod_lines = read_appended_lines(baseline.mod_output_path, baseline.mod_output_signature)
    else:
        mod_lines = read_log_tail(mod_output_path, max(1000, max_lines))
    outputs = CapturedOutputs(
        game_output_lines=read_tail_lines(game_output_path, max_lines) if should_read_game_output else (),
        mod_output_lines=mod_lines[-max_lines:] if max_lines else (),
        unity_log_lines=read_tail_lines(unity_log_path, max_lines),
    )

    print(f"real_game_runner status state={state_path}")
    print(f"real_game_runner status game_output={game_output_path}")
    print(f"real_game_runner status mod_output={mod_output_path}")
    print(f"real_game_runner status unity_log={unity_log_path}")
    if state is None:
        print("state missing")
    else:
        print(
            "state "
            f"request_id={state.get('request_id')} "
            f"status={state.get('status')} "
            f"target_script={state.get('target_script')} "
            f"command={state.get('command')} "
            f"last_error={state.get('last_error')}"
        )
    request_pattern = re.compile(rf"\brequest_id={state['request_id']}\b") if state else None
    progress_outputs = CapturedOutputs((), tuple(
        line for line in mod_lines if request_pattern and request_pattern.search(line)
    ))
    if receipt:
        for line in build_leaderboard_average_lines(progress_outputs):
            print(line)
        for line in build_progress_estimate_lines(progress_outputs, args.target_script):
            print(line)
    else:
        print('statistics unavailable reason=request_receipt_missing')
    for line in build_suspicious_python_process_lines():
        print(line)
    _print_captured_outputs(outputs, game_output_skipped=not should_read_game_output)
    return 0


@dataclass(frozen=True)
class ProcessSnapshot:
    pid: int
    ppid: int
    cpu_seconds: float
    cwd: Path | None
    cmdline: str


def read_process_snapshots(proc_root: Path = Path("/proc")) -> tuple[ProcessSnapshot, ...]:
    if not proc_root.exists():
        return ()
    snapshots: list[ProcessSnapshot] = []
    for process_dir in proc_root.iterdir():
        if not process_dir.name.isdigit():
            continue
        snapshot = read_process_snapshot(process_dir)
        if snapshot is not None:
            snapshots.append(snapshot)
    return tuple(snapshots)


def read_process_snapshot(process_dir: Path) -> ProcessSnapshot | None:
    try:
        status_text = (process_dir / "status").read_text(encoding="utf-8", errors="ignore")
        stat_fields = (process_dir / "stat").read_text(encoding="utf-8", errors="ignore").split()
        raw_cmdline = (process_dir / "cmdline").read_bytes()
    except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
        return None

    ppid = parse_status_int(status_text, "PPid")
    if ppid is None or len(stat_fields) <= 15:
        return None
    try:
        pid = int(process_dir.name)
        user_seconds = os.sysconf(os.sysconf_names["SC_CLK_TCK"])
        cpu_seconds = (int(stat_fields[13]) + int(stat_fields[14])) / user_seconds
    except (KeyError, ValueError, OSError):
        return None

    try:
        cwd = (process_dir / "cwd").resolve()
    except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
        cwd = None
    cmdline = raw_cmdline.replace(b"\0", b" ").decode("utf-8", errors="replace").strip()
    return ProcessSnapshot(pid=pid, ppid=ppid, cpu_seconds=cpu_seconds, cwd=cwd, cmdline=cmdline)


def parse_status_int(status_text: str, key: str) -> int | None:
    prefix = f"{key}:"
    for line in status_text.splitlines():
        if not line.startswith(prefix):
            continue
        value = line[len(prefix) :].strip().split(maxsplit=1)[0]
        try:
            return int(value)
        except ValueError:
            return None
    return None


def is_path_relative_to(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def is_suspicious_python_process(snapshot: ProcessSnapshot, roots: tuple[Path, ...]) -> bool:
    if snapshot.cwd is None:
        return False
    if not snapshot.cmdline.startswith("python3 -"):
        return False
    if snapshot.ppid != 1 and snapshot.cpu_seconds < SUSPICIOUS_PYTHON_CPU_SECONDS:
        return False
    return any(is_path_relative_to(snapshot.cwd, root) for root in roots)


def build_suspicious_python_process_lines(
    snapshots: tuple[ProcessSnapshot, ...] | None = None,
    roots: tuple[Path, ...] = (REPO_ROOT, LEGACY_REPO_ROOT),
) -> tuple[str, ...]:
    if snapshots is None:
        snapshots = read_process_snapshots()
    suspicious = [
        snapshot
        for snapshot in snapshots
        if is_suspicious_python_process(snapshot, tuple(root.resolve() for root in roots))
    ]
    if not suspicious:
        return ("process_guard suspicious_python=0",)
    lines = [f"process_guard suspicious_python={len(suspicious)}"]
    for snapshot in suspicious:
        cwd = str(snapshot.cwd) if snapshot.cwd is not None else ""
        lines.append(
            "process_guard suspicious_python "
            f"pid={snapshot.pid} ppid={snapshot.ppid} "
            f"cpu_seconds={snapshot.cpu_seconds:.1f} cwd={cwd} cmd={snapshot.cmdline}"
        )
    return tuple(lines)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.action or args.json or args.idempotency_key:
        return task_main(args)
    state_path = resolve_oracle_state_path(args.game_root, bepinex_root=args.bepinex_root)

    if args.status_only:
        return print_status_only(args)

    exe_path = resolve_game_executable(args.game_root)

    bepinex_root = resolve_bepinex_root(args.game_root, bepinex_root=args.bepinex_root)
    pid, launched_by_helper = ensure_game_running(exe_path, bepinex_root=bepinex_root)
    print(f"real_game_runner start pid={pid} exe={exe_path} launched={launched_by_helper}")
    print(f"real_game_runner state={state_path}")

    if args.request_only:
        request_id = request_script_run(
            state_path=state_path,
            target_script=args.target_script,
            replace_current=args.replace,
        )
        print(
            f"real_game_runner requested request_id={request_id} "
            f"target_script={normalize_target_script_name(args.target_script)} "
            f"mode=request_only 已投递，不等待；用 status/wait/result 按ID查询"
        )
        return 0

    violation = find_sync_leaderboard_violation(
        args.target_script,
        max_leaderboard_runs=args.max_leaderboard_runs,
        save_root=args.save_root,
        check_file_content=True,
    )
    if violation is not None:
        raise SystemExit(violation)

    if not args.replace:
        wait_for_ready_state(
            state_path=state_path,
            pid=pid,
            timeout_seconds=args.startup_timeout,
            poll_interval=args.poll_interval,
        )
    baseline = capture_output_baseline(
        save_root=args.save_root, game_root=args.game_root, bepinex_root=args.bepinex_root
    )
    request_id = request_script_run(
        state_path=state_path,
        target_script=args.target_script,
        replace_current=args.replace,
    )
    try:
        result = wait_for_status(
            state_path=state_path,
            pid=pid,
            request_id=request_id,
            accepted_statuses={"done", "failed", "superseded"},
            timeout_seconds=args.total_timeout,
            poll_interval=args.poll_interval,
            baseline=baseline,
            output_stall_timeout=args.output_stall_timeout,
            max_leaderboard_runs=args.max_leaderboard_runs,
        )
    except (TimeoutError, KeyboardInterrupt):
        request_script_stop(state_path, request_id, "client wait cancelled or timed out")
        result = wait_for_status(
            state_path=state_path, pid=pid, request_id=request_id,
            accepted_statuses={"done", "failed", "superseded"}, timeout_seconds=10,
            poll_interval=args.poll_interval, baseline=baseline,
            output_stall_timeout=0, max_leaderboard_runs=0,
        )
    if result.get("status") == "superseded":
        # 新请求可能正在写 output.txt；旧客户端不再读取输出或确认其他请求的状态。
        print(f"real_game_runner result request_id={request_id} status=superseded error={result.get('last_error')}")
        return 4
    with state_transaction(state_path):
        current = read_state_file(state_path)
        if current is None or current["request_id"] != request_id or current["status"] not in {"done", "failed"}:
            print(f"real_game_runner result request_id={request_id} status=superseded reason=state_changed_before_capture")
            return 4
        # 持锁读取最终输出，阻止新客户端在读取期间启动另一个请求并清空 output.txt。
        outputs = capture_request_outputs(baseline, execution_started=bool(current.get("started_at")))
        write_state_file(state_path, build_idle_state(request_id=request_id, protocol_version=cast(int, current.get("protocol_version", 1))))
    print(
        f"real_game_runner result request_id={request_id} status={result.get('status')} "
        f"error={result.get('last_error')}"
    )
    _print_captured_outputs(outputs)
    for line in build_leaderboard_average_lines(outputs):
        print(line)
    for line in build_progress_estimate_lines(outputs, args.target_script):
        print(line)
    if result.get("status") == "done":
        if target_requires_leaderboard_summary(args.target_script) and not has_successful_leaderboard_summary(outputs):
            print("real_game_runner leaderboard_summary_missing")
            return 5
        return 0
    if result.get("status") == "failed" and is_controlled_stop(result):
        return 0
    return 5


def read_record(path: Path) -> dict[str, Any] | None:
    """读取客户端回执，缺失与损坏分开处理；调用者持有所属状态文件锁。"""
    try:
        value = json.loads(path.read_text(encoding='utf-8'))
    except FileNotFoundError:
        return None
    if not isinstance(value, dict):
        raise TaskError('invalid_record', f'请求记录不是JSON对象: {path}')
    return value


def require_available(current: dict | None, replace_current: bool, state_path: Path | None = None) -> None:
    """终态可替换，但要求结果已归档；请求进行中才要求显式--replace。"""
    if current is None:
        raise TaskError('not_connected', '模组状态文件尚未生成，请启动对应profile的游戏')
    status = current['status']
    if status == 'idle' or replace_current:
        return
    if status in TERMINAL_STATUSES:
        receipt = None
        if state_path is not None:
            receipt = read_record(resolve_request_record_path(state_path, cast(int, current['request_id'])))
        if receipt is not None and receipt.get('result') is not None:
            return
        if receipt is None:
            raise TaskError(
                'result_not_collected',
                '上一个请求已结束但来自没有回执的旧入口，结果无法归档；确认丢弃请加 --replace',
                request_id=current['request_id'], status=status,
            )
        raise TaskError(
            'result_not_collected',
            '上一个请求已结束但结果还没归档；先 --action result 收结果，或用 --replace 明确丢弃',
            request_id=current['request_id'], status=status,
        )
    raise TaskError('busy', '当前请求尚未回收；先按ID等待并取结果，替换活动请求须显式指定--replace',
                    request_id=current['request_id'], status=status)


def allocate_request_id(state_path: Path, current: dict | None) -> int:
    """锁内持久预留ID；状态写入失败也不复用已有回执的编号。编号0保存计数器。"""
    next_id = next_request_id(current)
    counter_path = resolve_request_record_path(state_path, 0)
    counter = read_record(counter_path)
    if counter:
        next_id = max(next_id, int(counter['last_id']) + 1)
    if next_id > 2147483647:
        raise TaskError('request_id_exhausted', '请求ID已达到Int32上限')
    write_state_file(counter_path, {'last_id': next_id})
    return next_id


def submit_task(args: argparse.Namespace, state_path: Path) -> int:
    """幂等回执先于投递落盘；重试只读取原ID，模糊投递不会自动再次启动。"""
    command = args.action if args.action in CONTROL_ACTIONS else 'run'
    required_protocol = required_protocol_version(command)
    if command == 'arrange':
        raw_parts = [normalize_target_script_name(p) for p in re.split(r'[,;\r\n]+', args.target_script or '')]
        dedup: list[str] = []
        for p in raw_parts:
            if p and p not in dedup:
                dedup.append(p)
        target = ','.join(dedup) if dedup else None
    else:
        target = normalize_target_script_name(args.target_script) if command in ('run', *WINDOW_ACTIONS) else None
    if command in ('run', *WINDOW_ACTIONS) and not target:
        raise TaskError('invalid_target', f'{command}需要--target-script' + (' 或 --scripts' if command == 'arrange' else ''))
    if getattr(args, 'effective_action', args.action) == 'run':
        violation = find_sync_leaderboard_violation(
            target,
            max_leaderboard_runs=getattr(args, 'max_leaderboard_runs', 2),
            save_root=args.save_root,
            check_file_content=True,
        )
        if violation is not None:
            raise TaskError('sync_leaderboard_forbidden', violation, target_script=target)
    second = normalize_target_script_name(args.second_script)
    if command == 'dock' and not second:
        raise TaskError('invalid_target', 'dock需要--second-script')
    if second and command not in ('open', 'dock', 'arrange'):
        raise TaskError('invalid_argument', 'second-script只能用于open/dock/arrange')
    if args.code_file and command != 'open':
        raise TaskError('invalid_argument', 'code-file只能用于open')
    code_file = to_windows_path(normalize_config_path(args.code_file).resolve()) if args.code_file else None
    baseline = capture_output_baseline(save_root=args.save_root, game_root=args.game_root, bepinex_root=args.bepinex_root)
    paths = serialize_baseline(baseline)
    fingerprint = {'target_script': target,
                   'paths': {key: value for key, value in paths.items() if key.endswith('_path')}}
    if command != 'run':
        fingerprint['command'] = command
    if second is not None:
        fingerprint['second_script'] = second
    if code_file is not None:
        fingerprint['code_file'] = code_file
    key_path = resolve_request_key_path(state_path, args.idempotency_key) if args.idempotency_key else None
    # 两次锁内复核夹住进程预检；不在持锁期间启动进程或等待游戏。
    for phase in (0, 1):
        with state_transaction(state_path):
            if key_path is not None:
                previous = read_record(key_path)
                if previous is not None:
                    if previous.get('fingerprint') != fingerprint:
                        raise TaskError('idempotency_conflict', '幂等键已用于不同参数，请复用原参数或换一个键')
                    return int(previous['request_id'])
            current = read_state_file(state_path)
            require_available(current, args.replace, state_path)
            if required_protocol > 1 and cast(int, (current or {}).get('protocol_version', 1)) < required_protocol:
                raise TaskError(
                    'mod_upgrade_required',
                    f'{command}需要支持协议{required_protocol}的模组，请本地更新DLL并重启游戏',
                )
            if phase == 1:
                request_id = allocate_request_id(state_path, current)
                baseline = capture_output_baseline(save_root=args.save_root, game_root=args.game_root, bepinex_root=args.bepinex_root)
                receipt: dict[str, Any] = {'schema_version': 1, 'request_id': request_id, 'fingerprint': fingerprint,
                           'baseline': serialize_baseline(baseline), 'submitted_at': time.time(),
                           'result': None}
                write_state_file(resolve_request_record_path(state_path, request_id), receipt)
                if key_path is not None:
                    write_state_file(key_path, {'request_id': request_id, 'fingerprint': fingerprint})
                request = build_requested_state(request_id=request_id, target_script=target or '')
                if command != 'run':
                    request['command'] = command
                if second is not None:
                    request['second_script'] = second
                if code_file is not None:
                    request['code_file'] = code_file
                write_state_file(state_path, request)
                return request_id
        exe = resolve_game_executable(args.game_root)
        ensure_game_running(exe, bepinex_root=resolve_bepinex_root(args.game_root, bepinex_root=args.bepinex_root))
    raise AssertionError('请求未进入投递阶段')


def new_task_monitor() -> dict[str, Any]:
    return {'platform': os.name, 'runs': [], 'full_statistics': False, 'line_count': 0, 'tail': []}


def accumulate_task_lines(monitor: dict, lines: tuple[str, ...], request_id: int) -> None:
    """等待和持久化查询共用摘要，原始日志只保留有界尾部与首末库存样本。"""
    monitor['line_count'] += len(lines)
    monitor['tail'] = (monitor['tail'] + list(lines))[-RESULT_TAIL_LINES:]
    pattern = re.compile(rf'\brequest_id={request_id}\b')
    for line in lines:
        if not pattern.search(line):
            continue
        monitor['request_line_count'] = monitor.get('request_line_count', 0) + 1
        monitor['runs'].extend(parse_leaderboard_run_times((line,)))
        if LEADERBOARD_SUCCESS_SUMMARY_RE.search(line):
            monitor['full_statistics'] = True
        summary = LEADERBOARD_SUMMARY_RE.search(line)
        if summary and summary.group(1) == 'true':
            monitor['summary'] = line
        snapshot = parse_item_snapshot(line)
        script = normalize_target_script_name(snapshot.get('leaderboard_script'))
        match = LEADERBOARD_SCRIPT_RE.search(line)
        if script:
            monitor['script'] = script
        elif match:
            monitor['script'] = normalize_target_script_name(match.group(1))
        if snapshot and script:
            key = [script, snapshot.get('request_id'), snapshot.get('leaderboard_runs')]
            if key != monitor.get('snapshot_key'):
                monitor['snapshot_key'] = key
                monitor['first_snapshot'] = line
            monitor['latest_snapshot'] = line


def update_task_monitor(receipt: dict, baseline: OutputBaseline, request_id: int, *, terminal: bool = False) -> dict:
    """锁内恢复字节游标并归约新增行；只保留轮次、首末库存样本及有限尾部。"""
    monitor: dict[str, Any] | None = receipt.get('monitor')
    if monitor is None or monitor.get('platform') != os.name:
        # 文件身份在Windows/WSL间不可比较，换平台后从基线重建，不能重复累加旧摘要。
        monitor = new_task_monitor()
    signature = FileSignature(**monitor['signature']) if 'signature' in monitor else baseline.mod_output_signature
    cursor = LogCursor(baseline.mod_output_path, signature, bytes.fromhex(monitor.get('pending', '')))
    lines = cursor.read_lines()
    if (signature.inode and cursor.signature.inode
            and (signature.device, signature.inode) != (cursor.signature.device, cursor.signature.inode)) or cursor.signature.size < signature.size:
        monitor['rotated'] = True
    if terminal and cursor.pending:
        lines += (cursor.pending.rstrip(b'\r').decode('utf-8', errors='replace'),)
        cursor.pending = b''
    monitor['signature'] = asdict(cursor.signature)
    monitor['pending'] = cursor.pending.hex()
    accumulate_task_lines(monitor, lines, request_id)
    receipt['monitor'] = monitor
    return monitor


def save_task_result(state_path: Path, request_id: int, receipt: dict, report: dict) -> Path:
    """完整报告先归档，轻量回执后提交；调用者随后才能确认idle。"""
    archive_path = resolve_request_result_path(state_path, request_id)
    write_state_file(archive_path, report)
    outputs = report.get('outputs', {})
    receipt['result'] = {**report, 'output_lines': {key: len(lines) for key, lines in outputs.items()},
                         'outputs': {key: list(lines[-RESULT_TAIL_LINES:]) for key, lines in outputs.items()}}
    receipt['result_file'] = True
    receipt.pop('monitor', None)
    write_state_file(resolve_request_record_path(state_path, request_id), receipt)
    return archive_path


def saved_task_report(receipt: dict, state_path: Path, request_id: int, max_lines: int) -> dict:
    """兼容旧版内嵌结果；新版默认查询摘要，显式超过尾部容量才加载完整报告。"""
    report = receipt['result']
    path = resolve_request_record_path(state_path, request_id)
    if receipt.get('result_file'):
        path = resolve_request_result_path(state_path, request_id)
        if max_lines > RESULT_TAIL_LINES and any(count > RESULT_TAIL_LINES for count in report['output_lines'].values()):
            report = read_record(path)
            if report is None:
                raise TaskError('result_unavailable', '完整结果文件缺失', request_id=request_id)
    return present_task_report(report, path, max_lines)


def build_task_report(state: dict, outputs: CapturedOutputs, *, output_complete: bool, monitor: dict | None = None) -> dict[str, Any]:
    """执行状态、完成轮和完整统计分别报告，不把取消摘要当成真实完成轮。"""
    pattern = re.compile(rf"\brequest_id={state['request_id']}\b")
    scoped = CapturedOutputs((), tuple(line for line in outputs.mod_output_lines if pattern.search(line)))
    run_times = tuple(monitor['runs']) if monitor is not None else parse_leaderboard_run_times(scoped.mod_output_lines)
    full_statistics = monitor['full_statistics'] if monitor is not None else has_successful_leaderboard_summary(scoped)
    progress_script = state.get('target_script')
    if monitor is not None:
        scoped = CapturedOutputs((), tuple(monitor[key] for key in ('first_snapshot', 'latest_snapshot') if key in monitor))
        if not progress_script or normalize_target_script_name(progress_script) == 'lb_start':
            progress_script = monitor.get('script')
    reason = str(state.get('last_error') or '')
    reasons = (('reached stable leaderboard runs', 'sample_limit'),
               ('client cancelled', 'cancelled'), ('client wait', 'client_timeout'),
               ('run exceeded MaxRunSeconds', 'max_run_exceeded'), ('mod log stalled', 'log_stall'),
               ('script runtime error', 'script_error'))
    reason_code = next((code for prefix, code in reasons if reason.startswith(prefix)), None)
    if state['status'] == 'done':
        outcome = 'completed'
        if (state.get('command', 'run') in (None, 'run')
            and target_requires_leaderboard_summary(state.get('target_script')) and not full_statistics):
            outcome = 'missing_leaderboard_summary'
    elif state['status'] == 'failed':
        outcome = 'stopped' if is_controlled_stop(state) or reason.startswith('client ') else 'failed'
    else:
        outcome = str(state['status'])
    progress = []
    estimates = () if run_times or full_statistics else build_progress_estimate_lines(scoped, progress_script)
    for line in estimates:
        fields = {}
        for key, value in re.findall(r'(\w+)=([^\s]+)', line):
            number = to_float(value)
            fields[key] = number if number is not None else value
        progress.append(fields)
    return {'schema_version': 1, 'kind': 'real_game', **state, 'outcome': outcome, 'reason_code': reason_code,
            'full_statistics': full_statistics, 'completed_runs': len(run_times),
            'run_game_seconds': list(run_times),
            'average_game_seconds': sum(run_times) / len(run_times) if run_times else None,
            'progress': {'prediction': True, 'estimates': progress},
            'output_complete': output_complete, 'outputs': asdict(outputs)}


def task_result(state_path: Path, request_id: int, *, collect: bool = False, max_lines: int = 80) -> dict[str, Any]:
    """锁内增量查询；终态先归档完整输出和轻量回执，再确认匹配ID。"""
    with state_transaction(state_path):
        current = read_state_file(state_path)
        record_path = resolve_request_record_path(state_path, request_id)
        receipt = read_record(record_path) if request_id else None
        if receipt and receipt.get('result') is not None:
            result = saved_task_report(receipt, state_path, request_id, max_lines)
            if collect and current and current['request_id'] == request_id and current['status'] in ('done', 'failed'):
                write_state_file(state_path, build_idle_state(request_id=request_id, protocol_version=cast(int, current.get("protocol_version", 1))))
            return result
        if current is None:
            raise TaskError('not_connected', '找不到模组状态文件', request_id=request_id)
        if current['request_id'] != request_id:
            if receipt is None:
                raise TaskError('result_unavailable', '没有该请求的客户端回执或留存结果', request_id=request_id)
            status = 'superseded' if cast(int, current['request_id']) > request_id else 'submission_unknown'
            result = build_task_report({'request_id': request_id, 'status': status,
                'target_script': receipt['fingerprint']['target_script'],
                'last_error': '状态已不属于该请求，未读取其他请求的输出'}, CapturedOutputs((), ()), output_complete=False)
            if collect and status == 'superseded':
                record_path = save_task_result(state_path, request_id, receipt, result)
            return present_task_report(result, record_path, max_lines)
        terminal = current['status'] in ('done', 'failed')
        if collect and not terminal:
            raise TaskError('not_terminal', '请求尚未结束，请使用wait或cancel', request_id=request_id, status=current['status'])
        monitor = None
        if receipt and 'baseline' in receipt:
            baseline = deserialize_baseline(receipt['baseline'])
            monitor = update_task_monitor(receipt, baseline, request_id, terminal=terminal)
            if terminal and collect:
                outputs = capture_request_outputs(baseline, execution_started=bool(current.get('started_at')) and current.get('command', 'run') in (None, 'run'))
            else:
                mod_lines = tuple(monitor['tail'])
                if max_lines > RESULT_TAIL_LINES:
                    mod_lines = read_log_tail(baseline.mod_output_path, max_lines, start_signature=baseline.mod_output_signature)
                outputs = CapturedOutputs((), mod_lines, read_log_tail(baseline.unity_log_path, max_lines))
                write_state_file(record_path, receipt)
        else:
            outputs = CapturedOutputs((), ())
        complete = bool(monitor is not None and terminal and collect and not monitor.get('rotated'))
        # 完整终态以刚捕获的日志重算一次，包含游标读取后才刷出的结算行。
        report_monitor = None if complete else monitor
        report = build_task_report(current, outputs, output_complete=complete, monitor=report_monitor)
        if terminal and collect:
            receipt = receipt or {'schema_version': 1, 'request_id': request_id}
            record_path = save_task_result(state_path, request_id, receipt, report)
            write_state_file(state_path, build_idle_state(request_id=request_id, protocol_version=cast(int, current.get("protocol_version", 1))))
        elif monitor is not None:
            report['output_lines'] = {key: len(lines) for key, lines in report['outputs'].items()}
            report['output_lines']['mod_output_lines'] = monitor['line_count']
        return present_task_report(report, record_path, max_lines)


def present_task_report(report: dict, record_path: Path, max_lines: int) -> dict[str, Any]:
    """按实际可用尾部截断展示，保留统计行数和完整结果路径。"""
    result = dict(report)
    outputs = report.get('outputs', {})
    result['output_lines'] = report.get('output_lines', {key: len(lines) for key, lines in outputs.items()})
    result['outputs'] = {key: list(lines[-max_lines:]) if max_lines else [] for key, lines in outputs.items()}
    result['outputs_truncated'] = any(result['output_lines'][key] > len(lines) for key, lines in result['outputs'].items())
    result['result_path'] = str(record_path) if record_path.exists() else None
    return result


def wait_task(args: argparse.Namespace, state_path: Path, request_id: int, *, cancel_on_timeout: bool) -> dict[str, Any]:
    """run超时停止自己的任务；独立wait超时只结束等待，可随后按同一ID继续。"""
    report = task_result(state_path, request_id, max_lines=args.status_lines)
    if report['status'] in ('done', 'failed', 'superseded'):
        return task_result(state_path, request_id, collect=True, max_lines=args.status_lines)
    if report['status'] not in ('requested', 'running', 'stop_requested'):
        raise TaskError('not_active', '该请求没有可等待的活动状态', request_id=request_id, status=report['status'])
    with state_transaction(state_path):
        receipt = read_record(resolve_request_record_path(state_path, request_id))
    if receipt is None:
        raise TaskError('receipt_missing', '该请求来自旧客户端，缺少监控起点；可使用status/cancel/result', request_id=request_id)
    baseline = deserialize_baseline(receipt['baseline'])
    pid = find_game_process_id()
    if pid is None:
        report = task_result(state_path, request_id, max_lines=args.status_lines)
        if report['status'] in ('done', 'failed', 'superseded'):
            return task_result(state_path, request_id, collect=True, max_lines=args.status_lines)
        if cancel_on_timeout:
            request_script_stop(state_path, request_id, 'client game process unavailable')
        raise TaskError('game_not_running', '游戏进程未运行；请检查对应profile', request_id=request_id)
    try:
        wait_for_status(state_path=state_path, pid=pid, request_id=request_id,
                        accepted_statuses={'done', 'failed', 'superseded'}, timeout_seconds=args.total_timeout,
                        poll_interval=args.poll_interval, baseline=baseline,
                        output_stall_timeout=args.output_stall_timeout, max_leaderboard_runs=args.max_leaderboard_runs)
    except (TimeoutError, KeyboardInterrupt) as exc:
        if not cancel_on_timeout:
            raise TaskError('wait_interrupted', '等待已结束，任务仍由模组管理；使用同一ID继续等待或取消', request_id=request_id) from exc
        request_script_stop(state_path, request_id, 'client wait cancelled or timed out')
        wait_for_status(state_path=state_path, pid=pid, request_id=request_id,
                        accepted_statuses={'done', 'failed', 'superseded'}, timeout_seconds=10,
                        poll_interval=args.poll_interval, baseline=baseline, output_stall_timeout=0, max_leaderboard_runs=0)
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        if cancel_on_timeout:
            request_script_stop(state_path, request_id, 'client monitor failed')
        raise TaskError('monitor_failed', str(exc), request_id=request_id) from exc
    return task_result(state_path, request_id, collect=True, max_lines=args.status_lines)


def task_health(args: argparse.Namespace, state_path: Path) -> dict[str, Any]:
    """只查询连接线索；状态文件存在不代表工作区已就绪，也不代替实时心跳。"""
    with state_transaction(state_path):
        state = read_state_file(state_path)
    baseline = capture_output_baseline(save_root=args.save_root, game_root=args.game_root, bepinex_root=args.bepinex_root)
    lines = read_log_tail(baseline.mod_output_path, 500)
    versions = [match.group(1) for line in lines
                if (match := re.search(r'Loading \[TFWR Oracle Runner ([^\]]+)\]', line))]
    return {'schema_version': 1, 'kind': 'connection', 'state': state,
            'process_id': find_game_process_id(), 'state_path': str(state_path),
            'paths': {key: value for key, value in serialize_baseline(baseline).items() if key.endswith('_path')},
            'mod_version_from_log': versions[-1] if versions else None,
            'workspace_ready': None, 'note': '工作区就绪由模组接收请求后判断；版本来自有限日志尾部，缺失时为null'}


def compact_task_payload(result: dict[str, Any]) -> dict[str, Any]:
    """精简 stdout JSON，剔除 item_snapshot / Unity 冗长日志刷屏，完整内容仍在 result_path。"""
    if result.get('kind') != 'real_game' or 'outputs' not in result:
        return result
    compact = dict(result)
    outputs = result.get('outputs') or {}
    game_lines = list(outputs.get('game_output_lines') or [])[-10:]
    mod_all = list(outputs.get('mod_output_lines') or [])
    mod_filtered = [line for line in mod_all if 'item_snapshot' not in line][-5:]
    trimmed = (
        len(game_lines) < len(outputs.get('game_output_lines') or [])
        or len(mod_filtered) < len(mod_all)
        or bool(outputs.get('unity_log_lines'))
    )
    compact['outputs'] = {
        'game_output_lines': game_lines,
        'mod_output_lines': mod_filtered,
    }
    if trimmed:
        compact['outputs_truncated'] = True
    return compact


def task_main(args: argparse.Namespace) -> int:
    """stdout为一个JSON回执，监控文本走stderr；退出码与outcome一起解释。"""
    action = args.effective_action
    request_id = args.request_id
    try:
        with redirect_stdout(sys.stderr):
            state_path = resolve_oracle_state_path(args.game_root, bepinex_root=args.bepinex_root)
            if action == 'health':
                result = task_health(args, state_path)
            elif action in SUBMIT_ACTIONS:
                pid = find_game_process_id() if action == 'quit' else None
                request_id = submit_task(args, state_path)
                result = (wait_task(args, state_path, request_id, cancel_on_timeout=True) if action != 'submit'
                          else task_result(state_path, request_id, max_lines=args.status_lines))
                if action == 'prepare':
                    result['workspace_ready'] = result.get('outcome') == 'completed'
                elif action == 'quit' and result.get('outcome') == 'completed':
                    deadline = time.monotonic() + 10
                    while pid is not None and is_windows_process_running(pid) and time.monotonic() < deadline:
                        time.sleep(0.2)
                    result['game_exited'] = pid is None or not is_windows_process_running(pid)
                    if not result['game_exited']:
                        result.update(outcome='failed', reason_code='exit_not_confirmed')
            else:
                request_id = args.request_id
                if request_id is None:
                    if action != 'status':
                        raise TaskError('request_id_required', f'{action}需要--request-id')
                    with state_transaction(state_path):
                        state = read_state_file(state_path)
                    if state is None:
                        raise TaskError('not_connected', '模组状态文件尚未生成')
                    request_id = cast(int, state['request_id'])
                if action == 'wait':
                    result = wait_task(args, state_path, request_id, cancel_on_timeout=False)
                elif action == 'cancel':
                    changed = request_script_stop(state_path, request_id, 'client cancelled request')
                    result = task_result(state_path, request_id, max_lines=args.status_lines)
                    result['cancel_requested'] = changed
                else:
                    result = task_result(state_path, request_id, collect=action == 'result', max_lines=args.status_lines)
    except TaskError as exc:
        result = {'schema_version': 1, 'kind': 'request_error', 'error': {'code': exc.code, 'message': str(exc), **exc.details}}
        print(json.dumps(result, ensure_ascii=False))
        return 3 if exc.code == 'busy' else 5
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.SubprocessError) as exc:
        result = {'schema_version': 1, 'kind': 'request_error',
                  'error': {'code': type(exc).__name__, 'message': str(exc), 'request_id': request_id}}
        print(json.dumps(result, ensure_ascii=False))
        return 5
    output_payload = result if getattr(args, 'full_logs', False) else compact_task_payload(result)
    print(json.dumps(output_payload, ensure_ascii=False))
    return 5 if result.get('outcome') in ('failed', 'missing_leaderboard_summary', 'submission_unknown', 'superseded') else 0
