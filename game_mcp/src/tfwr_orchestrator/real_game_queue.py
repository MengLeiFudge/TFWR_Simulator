from __future__ import annotations

import argparse
from contextlib import contextmanager
from collections.abc import Iterator
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from typing import Any

from .config import (
    resolve_bepinex_root,
    resolve_game_root,
    resolve_oracle_queue_path,
    resolve_oracle_state_path,
)
from .leaderboard_batch import (
    DEFAULT_HEARTBEAT_TIMEOUT,
    DEFAULT_NO_PROGRESS_TIMEOUT,
    DEFAULT_PER_ATTEMPT_WAIT_TIMEOUT,
    DEFAULT_RETRY_BUDGET_SECONDS,
    DEFAULT_RETRY_THRESHOLD_SECONDS,
    RUN_REAL_GAME_TOOL,
    SUBPROCESS_NO_WINDOW,
    _run_json_command,
    discover_improved_boards,
    ensure_game_ready_for_sync,
    format_duration,
    format_game_clock,
    load_historical_real_walls,
    load_live_records,
    load_simulation_targets,
    normalize_board_name,
    query_game_status,
    refresh_board_cache,
    run_single_async_attempt,
    sync_board_to_save,
    sync_lb_start_to_save,
)
from .leaderboard_cache import APP_ID
from .real_game_runner import (
    find_game_process_id,
    is_windows_process_running,
    read_state_file,
)

QUEUE_LOCK_ATTEMPTS = 40
QUEUE_LOCK_RETRY_SECONDS = 0.05
MAX_HISTORY_ITEMS = 100


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _default_queue_data() -> dict[str, Any]:
    return {
        "schema_version": 1,
        "pending_boards": [],
        "quit_after_empty": False,
        "stop_requested": False,
        "worker": None,
        "active": None,
        "history": [],
    }


@contextmanager
def queue_transaction(queue_path: Path) -> Iterator[None]:
    """独占锁保护 queue.json 的原子读写；锁内不做耗时游戏等待。"""
    queue_path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = Path(str(queue_path) + ".lock")
    fd: int | None = None
    for attempt in range(QUEUE_LOCK_ATTEMPTS):
        try:
            fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            break
        except FileExistsError:
            if attempt + 1 >= QUEUE_LOCK_ATTEMPTS:
                raise RuntimeError(
                    f"队列锁持续被占用: {lock_path}。若进程异常退出，确认无运行中队列命令后删除该锁文件。"
                ) from None
            time.sleep(QUEUE_LOCK_RETRY_SECONDS)
    try:
        if fd is not None:
            os.write(fd, f"{os.getpid()}\n".encode("ascii"))
            os.close(fd)
            fd = None
        yield
    finally:
        if fd is not None:
            os.close(fd)
        lock_path.unlink(missing_ok=True)


def read_queue_data(queue_path: Path) -> dict[str, Any]:
    if not queue_path.is_file():
        return _default_queue_data()
    raw = json.loads(queue_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"队列文件格式损坏: {queue_path}")
    data = _default_queue_data()
    data.update(raw)
    if not isinstance(data["pending_boards"], list):
        data["pending_boards"] = []
    if not isinstance(data["history"], list):
        data["history"] = []
    return data


def write_queue_data(queue_path: Path, data: dict[str, Any]) -> None:
    queue_path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    temp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            delete=False,
            dir=queue_path.parent,
            prefix=f"{queue_path.name}.",
            suffix=".tmp",
        ) as handle:
            handle.write(payload)
            temp_path = Path(handle.name)
        os.replace(str(temp_path), str(queue_path))
    except Exception:
        if temp_path is not None and temp_path.exists():
            temp_path.unlink(missing_ok=True)
        raise


def _is_pid_alive(pid: int | None) -> bool:
    if not isinstance(pid, int) or pid <= 0:
        return False
    if pid == os.getpid():
        return True
    if os.name == "nt":
        return is_windows_process_running(pid)
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def _cleanup_stale_worker(data: dict[str, Any]) -> bool:
    worker = data.get("worker")
    if not isinstance(worker, dict):
        return False
    pid = worker.get("pid")
    if _is_pid_alive(pid):
        return False
    data["worker"] = None
    data["active"] = None
    data["stop_requested"] = False
    return True


def sort_boards_fastest_first(boards: list[str]) -> tuple[list[str], dict[str, dict[str, Any]]]:
    """按历史完整实机墙钟升序排列，未知墙钟排在已知榜后按名字稳定排序。"""
    hist = load_historical_real_walls(set(boards))
    ordered = sorted(
        boards,
        key=lambda b: (
            hist.get(b, {}).get("wall_seconds", math.inf),
            b,
        ),
    )
    return ordered, hist


def verify_r2_doorstop_config(game_root: Path, bepinex_root: Path) -> None:
    """经 Steam 启动 R2 profile 前核对 doorstop_config.ini 的 target_assembly。"""
    ini_path = game_root / "doorstop_config.ini"
    if not ini_path.is_file():
        raise RuntimeError(f"未找到 {ini_path}，拒绝在未确认 BepInEx 注入配置时启动游戏。")
    expected = (bepinex_root / "core" / "BepInEx.Preloader.dll").resolve()
    target_val: str | None = None
    for line in ini_path.read_text(encoding="utf-8", errors="replace").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", ";")):
            continue
        if "=" not in stripped:
            continue
        k, v = stripped.split("=", 1)
        if k.strip().lower() == "target_assembly":
            target_val = v.strip().strip('"').strip("'")
            break
    if not target_val:
        raise RuntimeError(f"{ini_path} 中缺少 target_assembly，请先通过 R2 激活对应 profile。")
    actual = Path(target_val)
    if not actual.is_absolute():
        actual = (game_root / actual).resolve()
    else:
        actual = actual.resolve()
    if actual != expected:
        raise RuntimeError(
            f"doorstop_config.ini target_assembly 指向 {actual}，与当前 profile 期望的 {expected} 不一致；"
            "请先在 R2 切换到目标 profile。"
        )


def launch_game_via_steam(*, game_root: Path, bepinex_root: Path, state_path: Path, startup_timeout: float = 90.0) -> int:
    """核对 doorstop_config.ini 后经 Steam URI 启动游戏，并等待模组进入响应状态。"""
    verify_r2_doorstop_config(game_root, bepinex_root)
    steam_uri = f"steam://rungameid/{APP_ID}"
    print(f"[queue] 游戏未运行，已核对 doorstop_config.ini，经 Steam 启动: {steam_uri}", flush=True)
    if os.name == "nt":
        os.startfile(steam_uri)  # type: ignore[attr-defined]
    else:
        subprocess.Popen(["cmd.exe", "/c", "start", "", steam_uri], creationflags=SUBPROCESS_NO_WINDOW)

    deadline = time.monotonic() + startup_timeout
    pid: int | None = None
    while time.monotonic() < deadline:
        pid = find_game_process_id()
        if pid is not None and state_path.is_file():
            try:
                st = query_game_status()
                if isinstance(st, dict) and st.get("kind") == "real_game":
                    break
            except Exception:
                pass
        time.sleep(1.0)
    if pid is None:
        raise RuntimeError(f"等待 Steam 启动 TheFarmerWasReplaced.exe 超时（{int(startup_timeout)}s）。")

    # 进入工作区（仅在空闲时 prepare，不打断任何外部活动）
    time.sleep(2.0)
    _, prep, raw = _run_json_command(
        [sys.executable, str(RUN_REAL_GAME_TOOL), "prepare", "--total-timeout", "90"],
        allow_nonzero=True,
    )
    if not isinstance(prep, dict) or not prep.get("workspace_ready"):
        raise RuntimeError(f"Steam 启动后 prepare 未就绪: {raw}")
    print(f"[queue] 游戏已通过 Steam 启动并进入工作区 (pid={pid})。", flush=True)
    return pid


def wait_until_game_idle(queue_path: Path, state_path: Path, poll_interval: float) -> bool:
    """如果游戏当前有正在执行的外部/手动任务，耐心等到其自然结束再出队，绝不打断。"""
    logged_waiting = False
    while True:
        with queue_transaction(queue_path):
            q = read_queue_data(queue_path)
            if q.get("stop_requested"):
                return False
        if find_game_process_id() is None:
            return True
        try:
            st = read_state_file(state_path)
        except Exception:
            time.sleep(poll_interval)
            continue
        if st is None:
            time.sleep(poll_interval)
            continue
        if st.get("leaderboard_screen") and not st.get("leaderboard_running"):
            _run_json_command([sys.executable, str(RUN_REAL_GAME_TOOL), "ok"], allow_nonzero=True)
            time.sleep(0.5)
            continue
        if (
            st.get("status") == "idle"
            and not st.get("executing")
            and not st.get("leaderboard_running")
            and not st.get("leaderboard_screen")
            and not st.get("saving")
            and not st.get("busy_windows")
        ):
            return True
        if st.get("status") in ("done", "failed") and not st.get("executing"):
            rid = st.get("request_id")
            if rid is not None:
                _run_json_command(
                    [sys.executable, str(RUN_REAL_GAME_TOOL), "result", "--request-id", str(rid)],
                    allow_nonzero=True,
                )
            time.sleep(0.5)
            continue
        if not logged_waiting:
            print(
                f"[queue] 检测到游戏正在执行 (request_id={st.get('request_id')}, status={st.get('status')})，"
                "队列将耐心等待其自然完成后再继续，绝不打断...",
                flush=True,
            )
            logged_waiting = True
        time.sleep(max(1.0, poll_interval))


def _execute_board(
    board: str,
    *,
    retry_threshold: float,
    retry_budget: float,
    wait_timeout: int,
    heartbeat_timeout: int,
    no_progress_timeout: int,
    no_refresh: bool,
) -> dict[str, Any]:
    sim_target = load_simulation_targets().get(board)
    print(f"\n[queue] 开始执行 {board} | 模拟目标={format_game_clock(sim_target)}", flush=True)
    board_t0 = time.monotonic()
    ensure_game_ready_for_sync()
    sync_board_to_save(board)

    attempts: list[dict[str, Any]] = []
    best_avg: float | None = None
    met_target = False
    first_wall: float | None = None
    watchdog_blocked = False
    attempt_no = 0

    while True:
        attempt_no += 1
        if attempt_no > 1:
            ensure_game_ready_for_sync()
        res = run_single_async_attempt(
            board,
            wait_timeout,
            heartbeat_timeout=heartbeat_timeout,
            no_progress_timeout=no_progress_timeout,
        )
        attempts.append(res)
        avg = res.get("average_game_seconds")
        awall = float(res["wall_seconds"])
        if first_wall is None:
            first_wall = awall

        if not res["ok"]:
            err_text = str(res.get("error") or "")
            if any(err_text.startswith(code) for code in ("wait_timeout", "heartbeat_stalled", "no_progress_stalled", "wait_interrupted")):
                watchdog_blocked = True
            print(
                f"[queue] [{board}] 第 {attempt_no} 次未完成 (req={res['request_id']}, wall={format_duration(awall)}): {err_text}",
                flush=True,
            )
            break

        if avg is not None and (best_avg is None or avg < best_avg):
            best_avg = float(avg)
        print(
            f"[queue] [{board}] 第 {attempt_no} 次完赛 req={res['request_id']} runs={res['completed_runs']} "
            f"avg={format_game_clock(avg)} wall={format_duration(awall)} (目标={format_game_clock(sim_target)})",
            flush=True,
        )

        if sim_target is None or (avg is not None and avg <= sim_target):
            met_target = True
            print(f"[queue] [{board}] 已达到模拟成绩目标，完成本榜。", flush=True)
            break
        if first_wall >= retry_threshold:
            print(
                f"[queue] [{board}] 单场墙钟 {format_duration(first_wall)} >= {format_duration(retry_threshold)}，仅跑 1 次。",
                flush=True,
            )
            break
        elapsed = time.monotonic() - board_t0
        if elapsed >= retry_budget:
            print(
                f"[queue] [{board}] 已耗 {format_duration(elapsed)} >= 预算 {format_duration(retry_budget)}，停止重跑。",
                flush=True,
            )
            break
        print(
            f"[queue] [{board}] 未达模拟目标 ({format_game_clock(avg)} > {format_game_clock(sim_target)})，"
            f"剩余预算 {format_duration(retry_budget - elapsed)}，继续第 {attempt_no + 1} 次重跑...",
            flush=True,
        )

    any_ok = any(a["ok"] for a in attempts)
    if any_ok and not no_refresh:
        refresh_board_cache(board)

    return {
        "board": board,
        "ok": any_ok,
        "met_sim_target": met_target,
        "simulation_target": sim_target,
        "best_average_game_seconds": best_avg,
        "total_wall_seconds": round(time.monotonic() - board_t0, 1),
        "attempts": attempts,
        "watchdog_blocked": watchdog_blocked,
        "finished_at": _utc_now(),
        "error": None if any_ok else (attempts[-1].get("error") if attempts else "unknown"),
    }


def cmd_add(queue_path: Path, raw_boards: list[str]) -> dict[str, Any]:
    normalized: list[str] = []
    for raw in raw_boards:
        b = normalize_board_name(raw)
        if b not in normalized:
            normalized.append(b)
    added: list[str] = []
    already_pending: list[str] = []
    with queue_transaction(queue_path):
        data = read_queue_data(queue_path)
        _cleanup_stale_worker(data)
        pending: list[str] = list(data["pending_boards"])
        for b in normalized:
            if b in pending:
                already_pending.append(b)
            else:
                pending.append(b)
                added.append(b)
        data["pending_boards"] = pending
        write_queue_data(queue_path, data)
    ordered, _ = sort_boards_fastest_first(pending)
    return {
        "schema_version": 1,
        "kind": "real_game_queue",
        "action": "add",
        "added": added,
        "already_pending": already_pending,
        "pending_ordered": ordered,
        "quit_after_empty": data["quit_after_empty"],
    }


def cmd_remove(queue_path: Path, raw_boards: list[str]) -> dict[str, Any]:
    targets = {normalize_board_name(x) for x in raw_boards}
    removed: list[str] = []
    not_found: list[str] = []
    with queue_transaction(queue_path):
        data = read_queue_data(queue_path)
        _cleanup_stale_worker(data)
        pending: list[str] = list(data["pending_boards"])
        for b in sorted(targets):
            if b in pending:
                pending.remove(b)
                removed.append(b)
            else:
                not_found.append(b)
        data["pending_boards"] = pending
        write_queue_data(queue_path, data)
    ordered, _ = sort_boards_fastest_first(pending)
    return {
        "schema_version": 1,
        "kind": "real_game_queue",
        "action": "remove",
        "removed": removed,
        "not_found": not_found,
        "pending_ordered": ordered,
    }


def cmd_clear(queue_path: Path) -> dict[str, Any]:
    with queue_transaction(queue_path):
        data = read_queue_data(queue_path)
        _cleanup_stale_worker(data)
        cleared = list(data["pending_boards"])
        data["pending_boards"] = []
        write_queue_data(queue_path, data)
    return {
        "schema_version": 1,
        "kind": "real_game_queue",
        "action": "clear",
        "cleared": cleared,
        "active": data["active"],
    }


def cmd_set_quit(queue_path: Path, enabled: bool) -> dict[str, Any]:
    with queue_transaction(queue_path):
        data = read_queue_data(queue_path)
        _cleanup_stale_worker(data)
        data["quit_after_empty"] = enabled
        write_queue_data(queue_path, data)
    return {
        "schema_version": 1,
        "kind": "real_game_queue",
        "action": "add-quit" if enabled else "cancel-quit",
        "quit_after_empty": enabled,
        "pending_count": len(data["pending_boards"]),
    }


def cmd_stop(queue_path: Path) -> dict[str, Any]:
    with queue_transaction(queue_path):
        data = read_queue_data(queue_path)
        _cleanup_stale_worker(data)
        worker_alive = data["worker"] is not None
        if worker_alive:
            data["stop_requested"] = True
            write_queue_data(queue_path, data)
    return {
        "schema_version": 1,
        "kind": "real_game_queue",
        "action": "stop",
        "worker_running": worker_alive,
        "stop_requested": worker_alive,
        "note": "将在当前榜自然完成后停止消费者（绝不中途取消正在运行的实机任务）" if worker_alive else "当前没有运行中的队列消费者",
    }


def cmd_list(queue_path: Path, history_limit: int) -> dict[str, Any]:
    with queue_transaction(queue_path):
        data = read_queue_data(queue_path)
        if _cleanup_stale_worker(data):
            write_queue_data(queue_path, data)
    pending = list(data["pending_boards"])
    ordered, hist = sort_boards_fastest_first(pending)
    sim_targets = load_simulation_targets()
    live_records = load_live_records()
    planned = []
    for b in ordered:
        hw = hist.get(b, {}).get("wall_seconds")
        planned.append(
            {
                "board": b,
                "historical_wall_seconds": hw,
                "historical_wall_text": format_duration(hw),
                "live_seconds": live_records.get(b, {}).get("live_seconds"),
                "simulation_target": sim_targets.get(b),
            }
        )
    return {
        "schema_version": 1,
        "kind": "real_game_queue",
        "action": "list",
        "queue_path": str(queue_path),
        "worker": data["worker"],
        "stop_requested": bool(data["stop_requested"]),
        "active": data["active"],
        "pending_ordered": planned,
        "quit_after_empty": bool(data["quit_after_empty"]),
        "recent_history": data["history"][-history_limit:] if history_limit > 0 else [],
    }


def run_worker(args: argparse.Namespace, queue_path: Path, *, drain_mode: bool) -> int:
    state_path = resolve_oracle_state_path(args.game_root, bepinex_root=args.bepinex_root)
    game_root = resolve_game_root(args.game_root)
    bepinex_root = resolve_bepinex_root(args.game_root, bepinex_root=args.bepinex_root)
    assert game_root is not None and bepinex_root is not None

    with queue_transaction(queue_path):
        data = read_queue_data(queue_path)
        _cleanup_stale_worker(data)
        if data["worker"] is not None:
            payload = {
                "schema_version": 1,
                "kind": "real_game_queue",
                "action": args.command,
                "error": {
                    "code": "worker_already_running",
                    "message": f"队列消费者已在运行 (pid={data['worker'].get('pid')})，无需重复启动。",
                    "worker": data["worker"],
                },
            }
            print(json.dumps(payload, ensure_ascii=False))
            return 3
        if drain_mode:
            data["quit_after_empty"] = True
        data["stop_requested"] = False
        data["worker"] = {
            "pid": os.getpid(),
            "mode": "drain" if drain_mode else "resident",
            "started_at": _utc_now(),
            "heartbeat_at": _utc_now(),
        }
        write_queue_data(queue_path, data)

    completed_since_sync = 0
    had_failure = False
    idle_logged = False

    try:
        while True:
            with queue_transaction(queue_path):
                data = read_queue_data(queue_path)
                if data["worker"]:
                    data["worker"]["heartbeat_at"] = _utc_now()
                stop_now = bool(data["stop_requested"])
                pending = list(data["pending_boards"])
                quit_tail = bool(data["quit_after_empty"])
                write_queue_data(queue_path, data)

            if stop_now:
                print("[queue] 收到柔和停队请求，消费者正常退出。", flush=True)
                break

            if not pending:
                if completed_since_sync > 0 and not args.no_sync_lb_start and find_game_process_id() is not None:
                    try:
                        if wait_until_game_idle(queue_path, state_path, args.poll_interval):
                            ensure_game_ready_for_sync()
                            sync_lb_start_to_save()
                            completed_since_sync = 0
                    except Exception as exc:
                        print(f"[queue] 警告: 同步 lb_start.py 跳过: {exc}", flush=True)

                if quit_tail:
                    if find_game_process_id() is not None:
                        if not wait_until_game_idle(queue_path, state_path, args.poll_interval):
                            break
                        print("[queue] 待跑榜单已全部清空，执行队尾自动 quit 安全关闭游戏...", flush=True)
                        code, res, raw = _run_json_command(
                            [sys.executable, str(RUN_REAL_GAME_TOOL), "quit"],
                            allow_nonzero=True,
                        )
                        if code == 0 and isinstance(res, dict) and res.get("game_exited"):
                            print("[queue] 游戏已安全保存并退出。", flush=True)
                        else:
                            print(f"[queue] 警告: 自动 quit 未确认退出 (rc={code}): {raw[:300]}", flush=True)
                    with queue_transaction(queue_path):
                        data = read_queue_data(queue_path)
                        data["quit_after_empty"] = False
                        write_queue_data(queue_path, data)

                if drain_mode:
                    print("[queue] drain 模式已完成全部任务，消费者退出。", flush=True)
                    break

                if not idle_logged:
                    print("[queue] 队列已空，常驻待命中（随时可用 add 声明新榜，用 stop 结束待命）...", flush=True)
                    idle_logged = True
                time.sleep(args.poll_interval)
                continue

            idle_logged = False

            # 确保游戏已就绪（若由消费者通过 Steam 自动启动，默认把 quit 挂到队尾）
            if find_game_process_id() is None:
                if args.no_auto_launch:
                    print("[queue] 游戏未运行且指定了 --no-auto-launch，等待游戏启动...", flush=True)
                    time.sleep(max(2.0, args.poll_interval))
                    continue
                launch_game_via_steam(
                    game_root=game_root,
                    bepinex_root=bepinex_root,
                    state_path=state_path,
                )
                with queue_transaction(queue_path):
                    data = read_queue_data(queue_path)
                    data["quit_after_empty"] = True
                    write_queue_data(queue_path, data)
                print("[queue] 游戏由队列自动启动，已自动在队尾登记 quit（全部跑完自动关游戏）。", flush=True)

            # 如果当前已有任务在跑，耐心等到 idle，绝不打断
            if not wait_until_game_idle(queue_path, state_path, args.poll_interval):
                print("[queue] 等待空闲期间收到柔和停队请求，消费者正常退出。", flush=True)
                break

            # 动态选择此刻最快的待跑榜并原子出队
            chosen_board: str | None = None
            with queue_transaction(queue_path):
                data = read_queue_data(queue_path)
                if data["stop_requested"]:
                    break
                ordered, _ = sort_boards_fastest_first(list(data["pending_boards"]))
                if ordered:
                    chosen_board = ordered[0]
                    data["pending_boards"].remove(chosen_board)
                    data["active"] = {
                        "board": chosen_board,
                        "started_at": _utc_now(),
                    }
                    write_queue_data(queue_path, data)
            if chosen_board is None:
                continue

            try:
                record = _execute_board(
                    chosen_board,
                    retry_threshold=args.retry_threshold_seconds,
                    retry_budget=args.retry_budget_seconds,
                    wait_timeout=args.wait_timeout,
                    heartbeat_timeout=args.heartbeat_timeout,
                    no_progress_timeout=args.no_progress_timeout,
                    no_refresh=args.no_refresh,
                )
            except Exception as exc:
                record = {
                    "board": chosen_board,
                    "ok": False,
                    "met_sim_target": False,
                    "simulation_target": load_simulation_targets().get(chosen_board),
                    "best_average_game_seconds": None,
                    "total_wall_seconds": 0.0,
                    "attempts": [],
                    "watchdog_blocked": False,
                    "finished_at": _utc_now(),
                    "error": str(exc),
                }

            with queue_transaction(queue_path):
                data = read_queue_data(queue_path)
                data["active"] = None
                data["history"] = (data["history"] + [record])[-MAX_HISTORY_ITEMS:]
                write_queue_data(queue_path, data)

            if record["ok"]:
                completed_since_sync += 1
            else:
                had_failure = True
                if record.get("watchdog_blocked"):
                    print(
                        f"[queue] [{chosen_board}] 触发看门狗告警且游戏任务仍在运行，消费者立即暂停并保留现场，绝不强推下一榜。",
                        flush=True,
                    )
                    break

    except KeyboardInterrupt:
        print("[queue] 收到中断信号，消费者退出（游戏内正在运行的任务不受影响）。", flush=True)
    finally:
        with queue_transaction(queue_path):
            data = read_queue_data(queue_path)
            if isinstance(data.get("worker"), dict) and data["worker"].get("pid") == os.getpid():
                data["worker"] = None
                data["active"] = None
                data["stop_requested"] = False
                write_queue_data(queue_path, data)

    return 1 if had_failure else 0


def _add_path_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--game-root", default=None, help="显式指定游戏安装目录。")
    p.add_argument("--bepinex-root", default=None, help="显式指定 BepInEx/profile 目录。")


def _add_worker_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--poll-interval", type=float, default=2.0, help="空闲/等待轮询间隔秒数（默认 2.0 秒）。")
    p.add_argument(
        "--retry-threshold-seconds",
        type=float,
        default=DEFAULT_RETRY_THRESHOLD_SECONDS,
        help="单场墙钟低于该值的快榜未达模拟目标时允许重跑（默认 600 秒 = 10 分钟）。",
    )
    p.add_argument(
        "--retry-budget-seconds",
        type=float,
        default=DEFAULT_RETRY_BUDGET_SECONDS,
        help="快榜重跑总墙钟预算秒数（默认 600 秒 = 10 分钟）。",
    )
    p.add_argument(
        "--wait-timeout",
        type=int,
        default=DEFAULT_PER_ATTEMPT_WAIT_TIMEOUT,
        help="单次实机等待客户端安全上限秒数（默认 28800 秒 = 8 小时；到期绝不取消游戏任务）。",
    )
    p.add_argument(
        "--heartbeat-timeout",
        type=int,
        default=DEFAULT_HEARTBEAT_TIMEOUT,
        help="无模组日志心跳告警阈值秒数（默认 180 秒 = 3 分钟，0=关闭；触发绝不取消游戏任务）。",
    )
    p.add_argument(
        "--no-progress-timeout",
        type=int,
        default=DEFAULT_NO_PROGRESS_TIMEOUT,
        help="排行榜无新完成轮告警阈值秒数（默认 1800 秒 = 30 分钟，0=关闭；触发绝不取消游戏任务）。",
    )
    p.add_argument("--no-auto-launch", action="store_true", help="游戏未运行时不自动经 Steam 启动。")
    p.add_argument("--no-refresh", action="store_true", help="完赛后不自动刷新 Steam 公开榜缓存。")
    p.add_argument("--no-sync-lb-start", action="store_true", help="清空队列后不自动同步 lb_start.py。")
    _add_path_args(p)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="run_real_game_queue.py",
        description=(
            "TFWR 实机声明式优先级队列（固定子命令模式）："
            "随时声明要跑的榜单，唯一消费者按最快实机优先串行完成「idle 校验 → 写存档备份 → 打榜 → 刷榜缓存 → 自动收尾关游戏」。"
        ),
    )
    sub = p.add_subparsers(dest="command", required=True, metavar="<command>")

    p_add = sub.add_parser("add", help="声明一个或多个待实机榜单（自动去重，不碰游戏与存档）。")
    p_add.add_argument("boards", nargs="+", help="一个或多个榜单名（支持 lb_maze 或 maze）。")
    _add_path_args(p_add)

    p_add_imp = sub.add_parser("add-improved", help="一键声明全部本地模拟显著突破榜（自动去重）。")
    p_add_imp.add_argument("--min-gain-seconds", type=float, default=0.5, help="模拟至少快于实机多少秒才入队（默认 0.5 秒）。")
    p_add_imp.add_argument("--exclude", nargs="+", default=[], help="排除指定榜单名。")
    _add_path_args(p_add_imp)

    p_rm = sub.add_parser("remove", help="撤销尚未开跑的排队榜单（绝不碰正在跑的）。")
    p_rm.add_argument("boards", nargs="+", help="要移除的榜单名。")
    _add_path_args(p_rm)

    p_clear = sub.add_parser("clear", help="清空全部尚未开跑的排队榜单（绝不碰正在跑的）。")
    _add_path_args(p_clear)

    p_aq = sub.add_parser("add-quit", help="在队尾登记：全部待跑榜清空后自动安全 quit 关游戏。")
    _add_path_args(p_aq)

    p_cq = sub.add_parser("cancel-quit", help="撤回队尾的自动 quit 关游戏登记。")
    _add_path_args(p_cq)

    p_list = sub.add_parser("list", help="纯只读查看当前运行中项、按最快实机排好序的待跑清单与历史记录。")
    p_list.add_argument("--history-limit", type=int, default=20, help="最多显示多少条历史记录（默认 20）。")
    _add_path_args(p_list)

    p_start = sub.add_parser("start", help="启动唯一常驻队列消费者（按最快实机优先处理，空队待命；若自行启动游戏则跑空自动关游戏）。")
    _add_worker_args(p_start)

    p_drain = sub.add_parser("drain", help="一次性跑完当前队列（含中途新加的榜），全部完成后自动关游戏并退出消费者。")
    _add_worker_args(p_drain)

    p_stop = sub.add_parser("stop", help="柔和停止常驻消费者（等当前正在跑的榜自然完成后退出，绝不中途杀榜）。")
    _add_path_args(p_stop)

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    queue_path = resolve_oracle_queue_path(args.game_root, bepinex_root=args.bepinex_root)

    if args.command == "add":
        print(json.dumps(cmd_add(queue_path, args.boards), ensure_ascii=False, indent=2))
        return 0
    if args.command == "add-improved":
        excludes = {normalize_board_name(x) for x in args.exclude}
        boards = discover_improved_boards(args.min_gain_seconds, excludes)
        if not boards:
            print(json.dumps({"schema_version": 1, "kind": "real_game_queue", "action": "add-improved", "added": [], "note": "无符合条件的模拟突破榜"}, ensure_ascii=False, indent=2))
            return 0
        res = cmd_add(queue_path, boards)
        res["action"] = "add-improved"
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0
    if args.command == "remove":
        print(json.dumps(cmd_remove(queue_path, args.boards), ensure_ascii=False, indent=2))
        return 0
    if args.command == "clear":
        print(json.dumps(cmd_clear(queue_path), ensure_ascii=False, indent=2))
        return 0
    if args.command == "add-quit":
        print(json.dumps(cmd_set_quit(queue_path, True), ensure_ascii=False, indent=2))
        return 0
    if args.command == "cancel-quit":
        print(json.dumps(cmd_set_quit(queue_path, False), ensure_ascii=False, indent=2))
        return 0
    if args.command == "list":
        print(json.dumps(cmd_list(queue_path, args.history_limit), ensure_ascii=False, indent=2))
        return 0
    if args.command == "stop":
        print(json.dumps(cmd_stop(queue_path), ensure_ascii=False, indent=2))
        return 0
    if args.command == "start":
        return run_worker(args, queue_path, drain_mode=False)
    if args.command == "drain":
        return run_worker(args, queue_path, drain_mode=True)
    raise AssertionError(f"未知命令: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
