from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from tfwr_orchestrator.config import (
    LEADERBOARD_CACHE_PATH,
    LEADERBOARD_LOCAL_PROGRESS_PATH,
    LEADERBOARD_SCRIPT_ROOT,
    REPO_ROOT,
    resolve_bepinex_log_path,
    resolve_oracle_state_path,
)

TOOLS_DIR = REPO_ROOT / "game_mcp" / "tools"
RUN_REAL_GAME_TOOL = TOOLS_DIR / "run_real_game_script.py"
SYNC_TOOL = TOOLS_DIR / "sync_leaderboard_scripts.py"
REFRESH_CACHE_TOOL = TOOLS_DIR / "refresh_leaderboard_cache.py"

DEFAULT_RETRY_THRESHOLD_SECONDS = 600.0
DEFAULT_RETRY_BUDGET_SECONDS = 600.0
DEFAULT_PER_ATTEMPT_WAIT_TIMEOUT = 28800
DEFAULT_HEARTBEAT_TIMEOUT = 180
DEFAULT_NO_PROGRESS_TIMEOUT = 1800
SUBPROCESS_NO_WINDOW = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0


def safe_print(message: str = "") -> None:
    """向标准输出写进度日志；若父进程管道已断开（如 Windows Errno 22 / BrokenPipe），静默跳过不中断执行。"""
    try:
        print(message, flush=True)
    except (OSError, ValueError):
        pass


def format_duration(seconds: float | None) -> str:
    if seconds is None:
        return "unknown"
    total = int(round(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}h{m:02d}m{s:02d}s"
    if m:
        return f"{m}m{s:02d}s"
    return f"{s}s"


def format_game_clock(seconds: float | None) -> str:
    if seconds is None:
        return "-"
    m = int(seconds // 60)
    rem = seconds - m * 60
    return f"{m}:{rem:06.3f}"


def normalize_board_name(raw: str) -> str:
    name = raw.strip()
    if name.endswith(".py"):
        name = name[:-3]
    if not name.startswith("lb_"):
        name = f"lb_{name}"
    script_path = LEADERBOARD_SCRIPT_ROOT / f"{name}.py"
    if not script_path.is_file():
        raise FileNotFoundError(f"未找到排行榜脚本: {script_path}")
    if name == "lb_start":
        raise ValueError("lb_start 是面板脚本，不能作为打榜目标。")
    return name


def load_live_records() -> dict[str, dict[str, Any]]:
    """仅读取当前账号自有公开实机纪录（白名单脱敏，严禁向研发/排期链暴露 #1 或排名）。"""
    if not LEADERBOARD_CACHE_PATH.is_file():
        return {}
    data = json.loads(LEADERBOARD_CACHE_PATH.read_text(encoding="utf-8"))
    out: dict[str, dict[str, Any]] = {}
    for b in data.get("boards", []):
        sc = b.get("script")
        if not sc:
            continue
        acc = b.get("account") or {}
        t_ms = acc.get("time_ms")
        raw_status = acc.get("status")
        if isinstance(t_ms, (int, float)):
            status = "ranked"
            live_seconds: float | None = t_ms / 1000.0
        elif raw_status in ("unranked", "absent", "not_found"):
            status = "unranked"
            live_seconds = None
        else:
            status = "unknown"
            live_seconds = None
        out[sc] = {
            "live_seconds": live_seconds,
            "account_status": status,
        }
    return out


def discover_improved_boards(min_gain_seconds: float, excludes: set[str]) -> list[str]:
    sims = load_simulation_targets()
    lives = load_live_records()
    selected: list[str] = []
    for board, sim_s in sims.items():
        if board in excludes:
            continue
        rec = lives.get(board)
        if rec is None:
            continue
        live_s = rec.get("live_seconds")
        account_status = rec.get("account_status")
        # 仅对“确认未上榜”或“本地模拟显著快于自有实机纪录”的榜单准入，避免缓存未知态误触发。
        if account_status == "unranked" or (live_s is not None and (live_s - sim_s) >= min_gain_seconds):
            if (LEADERBOARD_SCRIPT_ROOT / f"{board}.py").is_file():
                selected.append(board)
    return selected


def print_live_progress() -> int:
    state_path = resolve_oracle_state_path()
    if not state_path.is_file():
        print(json.dumps({"connected": False, "error": f"状态文件不存在: {state_path}"}, ensure_ascii=False, indent=2))
        return 1
    state = json.loads(state_path.read_text(encoding="utf-8"))
    rid = state.get("request_id")
    status = state.get("status")
    executing = bool(state.get("executing"))
    lb_running = bool(state.get("leaderboard_running"))
    lb_screen = bool(state.get("leaderboard_screen"))
    started_at = state.get("started_at")
    elapsed_wall: float | None = None
    if started_at:
        try:
            t0 = datetime.fromisoformat(started_at.replace("Z", "+00:00"))
            elapsed_wall = max(0.0, (datetime.now(timezone.utc) - t0).total_seconds())
        except Exception:
            elapsed_wall = None

    board = None
    run_times: list[float] = []
    latest_snap: dict[str, Any] = {}
    log_path = resolve_bepinex_log_path(required=False)
    if log_path and log_path.is_file() and rid is not None:
        # 仅读取末尾最多 4 MB，避免大日志慢扫
        size = log_path.stat().st_size
        with log_path.open("rb") as fh:
            if size > 4 * 1024 * 1024:
                fh.seek(size - 4 * 1024 * 1024)
            text = fh.read().decode("utf-8", errors="replace")
        run_re = re.compile(rf"\[(lb_[^\]]+)\]\s+run=(\d+)\s+time=(\d+):(\d+\.\d+)\s+request_id={rid}\b")
        snap_re = re.compile(
            rf"item_snapshot\s+request_id={rid}\b.*?"
            r"real_elapsed=([0-9.]+)\s+game_time=([0-9.]+).*?"
            r"leaderboard_runs=(\d+)\s+leaderboard_total_time=([0-9.]+).*?leaderboard_script=(\S+)"
        )
        for m in run_re.finditer(text):
            board = m.group(1)
            run_times.append(int(m.group(3)) * 60.0 + float(m.group(4)))
        snaps = list(snap_re.finditer(text))
        if snaps:
            last = snaps[-1]
            board = board or last.group(5)
            latest_snap = {
                "real_elapsed": float(last.group(1)),
                "current_run_game_time": float(last.group(2)),
                "leaderboard_runs": int(last.group(3)),
                "leaderboard_total_game_time": float(last.group(4)),
            }

    total_game = sum(run_times)
    avg_game = (total_game / len(run_times)) if run_times else None
    est_total_runs = math.ceil(7200.0 / avg_game) if avg_game else None
    est_remaining_wall: float | None = None
    wall_ref = latest_snap.get("real_elapsed") or elapsed_wall
    if wall_ref and total_game > 0:
        cur_game_total = total_game + float(latest_snap.get("current_run_game_time") or 0.0)
        if cur_game_total > 0 and cur_game_total < 7200.0:
            est_remaining_wall = wall_ref * (7200.0 - cur_game_total) / cur_game_total

    payload = {
        "request_id": rid,
        "status": status,
        "executing": executing,
        "leaderboard_running": lb_running,
        "leaderboard_screen": lb_screen,
        "board": board,
        "completed_runs": len(run_times),
        "estimated_total_runs": est_total_runs,
        "total_game_seconds": round(total_game, 3),
        "current_average_clock": format_game_clock(avg_game),
        "last_5_runs": [format_game_clock(x) for x in run_times[-5:]],
        "current_run_game_time": latest_snap.get("current_run_game_time"),
        "elapsed_wall": format_duration(wall_ref),
        "estimated_remaining_wall": format_duration(est_remaining_wall) if est_remaining_wall is not None else None,
        "last_error": state.get("last_error"),
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2), flush=True)
    return 0


def load_simulation_targets() -> dict[str, float]:
    if not LEADERBOARD_LOCAL_PROGRESS_PATH.is_file():
        return {}
    data = json.loads(LEADERBOARD_LOCAL_PROGRESS_PATH.read_text(encoding="utf-8"))
    boards = data.get("boards", {})
    targets: dict[str, float] = {}
    for name, info in boards.items():
        val = info.get("simulation_seconds")
        if isinstance(val, (int, float)) and val > 0:
            targets[name] = float(val)
    return targets


def load_historical_real_walls(target_boards: set[str]) -> dict[str, dict[str, Any]]:
    """按请求号倒序扫描历史完整统计回执，命中所有目标榜后即止。"""
    try:
        req_dir = resolve_oracle_state_path().with_suffix(".requests")
    except Exception:
        return {}
    if not req_dir.is_dir():
        return {}

    def _req_num(p: Path) -> int:
        stem = p.name.split(".", 1)[0]
        return int(stem) if stem.isdigit() else -1

    found: dict[str, dict[str, Any]] = {}
    files = sorted(req_dir.glob("*.result.json"), key=_req_num, reverse=True)
    for path in files:
        if target_boards and len(found) >= len(target_boards):
            break
        try:
            d = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not d.get("full_statistics"):
            continue
        st, ft = d.get("started_at"), d.get("finished_at")
        if not st or not ft:
            continue
        script = None
        for line in d.get("outputs", {}).get("game_output_lines", []):
            if line.startswith("[lb_"):
                script = line.split("]", 1)[0][1:]
                break
        if not script:
            for line in d.get("outputs", {}).get("mod_output_lines", []):
                if "leaderboard_script=lb_" in line:
                    script = line.split("leaderboard_script=", 1)[1].split()[0]
                    break
        if not script or script in found:
            continue
        if target_boards and script not in target_boards:
            continue
        try:
            wall = (
                datetime.fromisoformat(ft.replace("Z", "+00:00"))
                - datetime.fromisoformat(st.replace("Z", "+00:00"))
            ).total_seconds()
        except Exception:
            continue
        found[script] = {
            "request_id": d.get("request_id"),
            "wall_seconds": round(wall, 1),
            "runs": d.get("completed_runs", 0),
            "average_game_seconds": d.get("average_game_seconds"),
        }
    return found


def _run_json_command(cmd: list[str], *, allow_nonzero: bool = False) -> tuple[int, dict[str, Any] | None, str]:
    proc = subprocess.run(
        cmd,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=SUBPROCESS_NO_WINDOW,
    )
    stdout = proc.stdout.strip()
    stderr = proc.stderr.strip()
    parsed: dict[str, Any] | None = None
    # 从 stdout 末尾寻找 JSON 对象（兼容前面可能有状态日志行）
    if stdout:
        brace = stdout.find("{")
        if brace >= 0:
            try:
                parsed = json.loads(stdout[brace:])
            except json.JSONDecodeError:
                parsed = None
    if proc.returncode != 0 and not allow_nonzero:
        detail = stderr or stdout or f"exit={proc.returncode}"
        raise RuntimeError(f"命令失败 ({' '.join(cmd)}): {detail}")
    return proc.returncode, parsed, (stderr or stdout)


def query_game_status() -> dict[str, Any]:
    _, payload, raw = _run_json_command(
        [sys.executable, str(RUN_REAL_GAME_TOOL), "status"],
        allow_nonzero=True,
    )
    if not isinstance(payload, dict):
        raise RuntimeError(f"无法解析游戏状态: {raw}")
    return payload


def ensure_game_ready_for_sync() -> None:
    st = query_game_status()
    # 若仅因排行榜结果页停留导致 executing=True（leaderboard_running=False 且 leaderboard_screen=True），先用 ok 安全关闭结果页。
    if st.get("leaderboard_screen") and not st.get("leaderboard_running"):
        safe_print("[batch] 检测到已结束的排行榜结果页，执行 ok 关闭...")
        _run_json_command(
            [sys.executable, str(RUN_REAL_GAME_TOOL), "ok"],
            allow_nonzero=True,
        )
        time.sleep(0.5)
        st = query_game_status()
    if st.get("executing") or st.get("leaderboard_running"):
        raise RuntimeError(
            f"游戏当前正在执行中（request_id={st.get('request_id')}, status={st.get('status')}），"
            "禁止中断正在进行的实机任务。"
        )
    if st.get("leaderboard_screen") or st.get("saving") or st.get("busy_windows"):
        safe_print("[batch] 检测到结果页或非空闲状态，执行 prepare 清理...")
        _, prep, raw = _run_json_command(
            [sys.executable, str(RUN_REAL_GAME_TOOL), "prepare"],
            allow_nonzero=True,
        )
        if not isinstance(prep, dict) or not prep.get("workspace_ready"):
            raise RuntimeError(f"prepare 未就绪: {raw}")


def sync_board_to_save(board: str) -> None:
    proc = subprocess.run(
        [sys.executable, str(SYNC_TOOL), "push-script", board],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=SUBPROCESS_NO_WINDOW,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"同步 {board} 到存档失败: {proc.stderr or proc.stdout}")
    # 等待游戏原生 FileSystemWatcher（fileChangeSettleTime=250ms）把新写入的脚本与 test.py
    # 完整应用到 CodeWindow，避免刚启动就被 ApplyExternalCode -> StopMainExecution 误停；
    # 超大脚本（如 480 KB+ 的 lb_mushrooms / lb_fastest_reset）重载 UI 需更久，按文件大小动态放宽。
    script_path = LEADERBOARD_SCRIPT_ROOT / f"{board}.py"
    file_bytes = script_path.stat().st_size if script_path.is_file() else 0
    settle_seconds = max(1.5, min(6.0, 1.2 + file_bytes / 120_000.0))
    time.sleep(settle_seconds)


def sync_lb_start_to_save() -> None:
    proc = subprocess.run(
        [sys.executable, str(SYNC_TOOL), "push-start"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=SUBPROCESS_NO_WINDOW,
    )
    if proc.returncode != 0:
        safe_print(f"[batch] 警告: 同步 lb_start.py 到存档失败: {proc.stderr or proc.stdout}")
    else:
        safe_print("[batch] 已在 idle 状态下同步最新 lb_start.py 到存档。")


def refresh_board_cache(board: str) -> bool:
    proc = subprocess.run(
        [sys.executable, str(REFRESH_CACHE_TOOL), "steam", "--script", board],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=SUBPROCESS_NO_WINDOW,
    )
    if proc.returncode != 0:
        # Steam SDK 失败时回退公开网页接口
        proc = subprocess.run(
            [sys.executable, str(REFRESH_CACHE_TOOL), "web", "--script", board],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=SUBPROCESS_NO_WINDOW,
        )
    if proc.returncode != 0:
        safe_print(f"[batch] 警告: 刷新 {board} 公开榜缓存失败: {proc.stderr or proc.stdout}")
        return False
    safe_print(f"[batch] 已刷新 {board} 公开榜缓存并重建进度表。")
    return True


def run_single_async_attempt(
    board: str,
    wait_timeout: int,
    *,
    heartbeat_timeout: int = DEFAULT_HEARTBEAT_TIMEOUT,
    no_progress_timeout: int = DEFAULT_NO_PROGRESS_TIMEOUT,
) -> dict[str, Any]:
    t0 = time.monotonic()
    _, sub, raw_sub = _run_json_command(
        [sys.executable, str(RUN_REAL_GAME_TOOL), "submit", "--target-script", "test"],
        allow_nonzero=False,
    )
    if not isinstance(sub, dict) or not sub.get("request_id"):
        raise RuntimeError(f"submit {board} 未返回 request_id: {raw_sub}")
    rid = int(sub["request_id"])
    safe_print(f"[batch] [{board}] 已异步投递 request_id={rid}，等待完整 7200s 统计（永不自动取消）...")
    code, res, raw_wait = _run_json_command(
        [
            sys.executable,
            str(RUN_REAL_GAME_TOOL),
            "wait",
            "--request-id",
            str(rid),
            "--total-timeout",
            str(wait_timeout),
            "--heartbeat-timeout",
            str(heartbeat_timeout),
            "--no-progress-timeout",
            str(no_progress_timeout),
        ],
        allow_nonzero=True,
    )
    wall = time.monotonic() - t0
    if not isinstance(res, dict):
        return {
            "request_id": rid,
            "ok": False,
            "full_statistics": False,
            "completed_runs": 0,
            "average_game_seconds": None,
            "wall_seconds": round(wall, 1),
            "error": f"wait exit={code}: {raw_wait[:300]}",
        }
    if res.get("kind") == "request_error":
        err = res.get("error") or {}
        return {
            "request_id": rid,
            "ok": False,
            "full_statistics": False,
            "completed_runs": int(err.get("completed_runs") or 0),
            "average_game_seconds": err.get("average_game_seconds"),
            "wall_seconds": round(wall, 1),
            "error": f"{err.get('code')}: {err.get('message')}",
        }
    ok = (res.get("outcome") == "completed") and bool(res.get("full_statistics"))
    return {
        "request_id": rid,
        "ok": ok,
        "full_statistics": bool(res.get("full_statistics")),
        "completed_runs": int(res.get("completed_runs") or 0),
        "average_game_seconds": res.get("average_game_seconds"),
        "wall_seconds": round(wall, 1),
        "error": res.get("last_error"),
    }


def _add_plan_options(p: argparse.ArgumentParser, *, allow_improved_filter: bool) -> None:
    if allow_improved_filter:
        p.add_argument(
            "--min-gain-seconds",
            type=float,
            default=0.5,
            help="本地模拟至少比实机快多少游戏秒才入选（默认 0.5 秒）",
        )
        p.add_argument(
            "--exclude",
            nargs="+",
            default=[],
            help="排除指定榜单名",
        )
    p.add_argument(
        "--sort",
        choices=("fastest", "input"),
        default="fastest",
        help="执行排序：fastest 按历史实机墙钟从快到慢（默认）；input 按输入顺序",
    )
    p.add_argument(
        "--retry-threshold-seconds",
        type=float,
        default=DEFAULT_RETRY_THRESHOLD_SECONDS,
        help="低于该单场实机墙钟秒数的榜单允许未达模拟成绩时重试（默认 600 秒 = 10 分钟）",
    )
    p.add_argument(
        "--retry-budget-seconds",
        type=float,
        default=DEFAULT_RETRY_BUDGET_SECONDS,
        help="每个快榜的重复运行总墙钟预算秒数（默认 600 秒 = 10 分钟）",
    )


def _add_run_options(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--wait-timeout",
        type=int,
        default=DEFAULT_PER_ATTEMPT_WAIT_TIMEOUT,
        help="单次异步 wait 的客户端安全上限秒数（默认 28800 秒 = 8 小时；到期仅退出等待，绝不取消游戏任务）",
    )
    p.add_argument(
        "--heartbeat-timeout",
        type=int,
        default=DEFAULT_HEARTBEAT_TIMEOUT,
        help="模组日志无心跳告警阈值秒数（默认 180 秒 = 3 分钟，0=关闭；触发仅退出等待，绝不取消游戏任务）",
    )
    p.add_argument(
        "--no-progress-timeout",
        type=int,
        default=DEFAULT_NO_PROGRESS_TIMEOUT,
        help="排行榜连续无新完成轮告警阈值秒数（默认 1800 秒 = 30 分钟，0=关闭；触发仅退出等待，绝不取消游戏任务）",
    )
    p.add_argument(
        "--no-refresh",
        action="store_true",
        help="每榜完赛后不自动刷新 Steam 公开榜缓存",
    )
    p.add_argument(
        "--no-sync-lb-start",
        action="store_true",
        help="整批结束后不自动同步 lb_start.py 到存档",
    )
    p.add_argument(
        "--stop-on-error",
        action="store_true",
        help="任一榜失败时立即终止整批（默认记录错误并继续后续榜单）",
    )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="run_leaderboard_batch.py",
        description="批量实机打榜与进度查询统一入口（固定子命令模式，永不自动取消运行中的实机任务）。",
    )
    sub = p.add_subparsers(dest="command", required=True, metavar="<command>")

    sub.add_parser(
        "progress",
        help="1 秒纯只读查询当前运行中实机请求的精简 JSON 进度，不触碰游戏与存档。",
    )

    p_plan_imp = sub.add_parser(
        "plan-improved",
        help="只读预看全部模拟突破榜的执行排序、历史墙钟与重试计划（不触碰游戏与存档）。",
    )
    _add_plan_options(p_plan_imp, allow_improved_filter=True)

    p_plan = sub.add_parser(
        "plan",
        help="只读预看指定榜单的执行排序与重试计划（不触碰游戏与存档）。",
    )
    p_plan.add_argument("boards", nargs="+", help="一个或多个榜单名（支持 lb_maze 或 maze）。")
    _add_plan_options(p_plan, allow_improved_filter=False)

    p_run_imp = sub.add_parser(
        "run-improved",
        help="自动筛选并按最快优先顺序执行全部模拟突破榜的完整实机打榜。",
    )
    _add_plan_options(p_run_imp, allow_improved_filter=True)
    _add_run_options(p_run_imp)

    p_run = sub.add_parser(
        "run",
        help="按最快优先顺序执行指定榜单的完整实机打榜。",
    )
    p_run.add_argument("boards", nargs="+", help="一个或多个榜单名（支持 lb_maze 或 maze）。")
    _add_plan_options(p_run, allow_improved_filter=False)
    _add_run_options(p_run)

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "progress":
        return print_live_progress()

    plan_only = args.command in ("plan", "plan-improved")
    if args.command in ("plan-improved", "run-improved"):
        excludes = {normalize_board_name(x) for x in args.exclude}
        raw_boards = discover_improved_boards(args.min_gain_seconds, excludes)
    else:
        excludes = set()
        raw_boards = list(args.boards)

    # 去重保序并校验脚本存在
    boards: list[str] = []
    seen: set[str] = set()
    for raw in raw_boards:
        b = normalize_board_name(raw)
        if b not in seen and b not in excludes:
            seen.add(b)
            boards.append(b)
    if not boards:
        print("没有符合条件的待实机榜单。", flush=True)
        return 0

    sim_targets = load_simulation_targets()
    live_records = load_live_records()
    hist_walls = load_historical_real_walls(set(boards))

    if args.sort == "fastest":
        boards.sort(key=lambda b: hist_walls.get(b, {}).get("wall_seconds", math.inf))

    # 打印执行计划表
    print("=== 实机打榜计划 ===", flush=True)
    print(
        f"{'#':>2s}  {'榜单':30s} {'历史实机墙钟':>10s} {'实机现状':>10s} {'模拟目标':>10s} {'重试规则':>18s}",
        flush=True,
    )
    total_est = 0.0
    known_all = True
    for idx, b in enumerate(boards, 1):
        hw = hist_walls.get(b, {}).get("wall_seconds")
        sim_t = sim_targets.get(b)
        live_t = live_records.get(b, {}).get("live_seconds")
        if hw is None:
            known_all = False
            rule = "首轮实测后判定"
        elif hw < args.retry_threshold_seconds:
            total_est += hw
            rule = f"<10m 预算{int(args.retry_budget_seconds//60)}m重跑"
        else:
            total_est += hw
            rule = ">=10m 仅跑1次"
        print(
            f"{idx:2d}  {b:30s} {format_duration(hw):>10s} {format_game_clock(live_t):>10s} {format_game_clock(sim_t):>10s} {rule:>18s}",
            flush=True,
        )
    print(
        f"单轮累计预计墙钟: {format_duration(total_est)}" + ("" if known_all else " (+未知榜)"),
        flush=True,
    )

    if plan_only:
        return 0

    # 启动前检查游戏状态（绝不打断正在运行的任务）
    ensure_game_ready_for_sync()

    batch_summary: list[dict[str, Any]] = []
    any_completed = False
    had_failure = False

    for idx, b in enumerate(boards, 1):
        sim_target = sim_targets.get(b)
        print(
            f"\n[batch] ({idx}/{len(boards)}) 开始 {b} | 模拟目标={format_game_clock(sim_target)}",
            flush=True,
        )
        try:
            ensure_game_ready_for_sync()
            sync_board_to_save(b)
        except Exception as exc:
            print(f"[batch] [{b}] 准备/同步失败: {exc}", flush=True)
            had_failure = True
            batch_summary.append({"board": b, "ok": False, "error": str(exc), "attempts": []})
            if args.stop_on_error:
                break
            continue

        attempts: list[dict[str, Any]] = []
        board_t0 = time.monotonic()
        best_avg: float | None = None
        met_target = False
        first_wall: float | None = None

        attempt_no = 0
        while True:
            attempt_no += 1
            if attempt_no > 1:
                ensure_game_ready_for_sync()
            res = run_single_async_attempt(
                b,
                args.wait_timeout,
                heartbeat_timeout=args.heartbeat_timeout,
                no_progress_timeout=args.no_progress_timeout,
            )
            attempts.append(res)
            avg = res.get("average_game_seconds")
            awall = float(res["wall_seconds"])
            if first_wall is None:
                first_wall = awall

            if not res["ok"]:
                print(
                    f"[batch] [{b}] 第 {attempt_no} 次失败 (req={res['request_id']}, wall={format_duration(awall)}): {res.get('error')}",
                    flush=True,
                )
                had_failure = True
                break

            any_completed = True
            if avg is not None and (best_avg is None or avg < best_avg):
                best_avg = float(avg)
            print(
                f"[batch] [{b}] 第 {attempt_no} 次完赛 req={res['request_id']} runs={res['completed_runs']} "
                f"avg={format_game_clock(avg)} wall={format_duration(awall)} (目标={format_game_clock(sim_target)})",
                flush=True,
            )

            # 判定是否达到模拟目标
            if sim_target is None or (avg is not None and avg <= sim_target):
                met_target = True
                print(f"[batch] [{b}] 已达到模拟成绩目标，结束本榜。", flush=True)
                break

            # >= 10 分钟的榜只跑一次
            if first_wall >= args.retry_threshold_seconds:
                print(
                    f"[batch] [{b}] 单场墙钟 {format_duration(first_wall)} >= {format_duration(args.retry_threshold_seconds)}，按规则仅跑 1 次。",
                    flush=True,
                )
                break

            # < 10 分钟的榜在 10 分钟重复运行预算内重跑（已耗 < 10m 即可开下一轮）
            elapsed = time.monotonic() - board_t0
            if elapsed >= args.retry_budget_seconds:
                print(
                    f"[batch] [{b}] 已耗 {format_duration(elapsed)} >= 预算 {format_duration(args.retry_budget_seconds)}，停止重跑（最佳 {format_game_clock(best_avg)}）。",
                    flush=True,
                )
                break

            print(
                f"[batch] [{b}] 未达模拟目标 ({format_game_clock(avg)} > {format_game_clock(sim_target)})，"
                f"剩余预算 {format_duration(args.retry_budget_seconds - elapsed)}，继续第 {attempt_no + 1} 次重跑...",
                flush=True,
            )

        if any(a["ok"] for a in attempts) and not args.no_refresh:
            refresh_board_cache(b)

        batch_summary.append(
            {
                "board": b,
                "ok": any(a["ok"] for a in attempts),
                "met_sim_target": met_target,
                "simulation_target": sim_target,
                "best_average_game_seconds": best_avg,
                "total_wall_seconds": round(time.monotonic() - board_t0, 1),
                "attempts": attempts,
            }
        )

        if not any(a["ok"] for a in attempts) and args.stop_on_error:
            break

    if any_completed and not args.no_sync_lb_start:
        try:
            ensure_game_ready_for_sync()
            sync_lb_start_to_save()
        except Exception as exc:
            print(f"[batch] 警告: 结束同步 lb_start.py 跳过: {exc}", flush=True)

    print("\n=== 批量实机总结 ===", flush=True)
    print(json.dumps(batch_summary, ensure_ascii=False, indent=2), flush=True)
    return 1 if had_failure else 0


if __name__ == "__main__":
    raise SystemExit(main())
