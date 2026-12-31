"""读取常规和地下公开榜，核对当前账号，并生成进度文档和人工面板。"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import nullcontext
from dataclasses import asdict, dataclass, replace
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import OpenerDirector, ProxyHandler, Request, build_opener
import xml.etree.ElementTree as ET

from .config import (
    LEADERBOARD_BOUNDS_SPEC_PATH,
    LEADERBOARD_CACHE_PATH,
    LEADERBOARD_LOCAL_PROGRESS_PATH,
    LEADERBOARD_PROGRESS_PATH,
    LEADERBOARD_RESEARCH_ROOT,
    LEADERBOARD_ROOT,
    LEADERBOARD_SNAPSHOT_PATH,
    LEADERBOARD_START_PATH,
    normalize_config_path,
    resolve_steam_manifest_path,
)
from .leaderboard_sync import render_leaderboard_call

APP_ID = 2060160
SCHEMA_VERSION = 2
PAGE_SIZE = 100
MAX_RESPONSE_BYTES = 2 * 1024 * 1024
# Steam社区榜单ID，与游戏Leaderboards枚举及lb_*.py对应。
BOARD_IDS = {
    "lb_cactus": 17869881,
    "lb_cactus_single": 17827398,
    "lb_carrots": 17869887,
    "lb_carrots_single": 17827400,
    "lb_dinosaur": 17869889,
    "lb_fastest_reset": 17869903,
    "lb_hay": 17869890,
    "lb_hay_single": 17827401,
    "lb_maze": 17869891,
    "lb_maze_single": 17827402,
    "lb_pumpkins": 17869892,
    "lb_pumpkins_single": 17827408,
    "lb_sunflowers": 17869894,
    "lb_sunflowers_single": 17827413,
    "lb_wood": 17869895,
    "lb_wood_single": 17827415,
    "lb_bamboo": 21488263,
    "lb_bamboo_single": 21444624,
    "lb_rice": 21444638,
    "lb_rice_single": 21444639,
    "lb_ores": 21444636,
    "lb_ores_single": 21444637,
    "lb_mushrooms": 21444618,
    "lb_mushrooms_single": 21444535,
    "lb_dynamite": 21444631,
    "lb_dynamite_single": 21444632,
    "lb_pyramids": 21488014,
    "lb_pyramids_single": 21488443,
    "lb_treasure_map": 21469574,
    "lb_fastest_underground_reset": 21444633,
}
RESET_BOARDS = {"lb_fastest_reset", "lb_fastest_underground_reset"}
# 人工面板按玩法配对排列，目标来自游戏的排行榜资源和结算规则。
PANEL_GOALS = {
    "lb_hay_single": "num_items(Items.Hay) >= 100_000_000",
    "lb_hay": "num_items(Items.Hay) >= 2_000_000_000",
    "lb_wood_single": "num_items(Items.Wood) >= 500_000_000",
    "lb_wood": "num_items(Items.Wood) >= 10_000_000_000",
    "lb_carrots_single": "num_items(Items.Carrot) >= 100_000_000",
    "lb_carrots": "num_items(Items.Carrot) >= 2_000_000_000",
    "lb_pumpkins_single": "num_items(Items.Pumpkin) >= 10_000_000",
    "lb_pumpkins": "num_items(Items.Pumpkin) >= 200_000_000",
    "lb_cactus_single": "num_items(Items.Cactus) >= 131_072",
    "lb_cactus": "num_items(Items.Cactus) >= 33_554_432",
    "lb_dinosaur": "num_items(Items.Bone) >= 33_488_928",
    "lb_maze_single": "num_items(Items.Gold) >= 616_448",
    "lb_maze": "num_items(Items.Gold) >= 9_863_168",
    "lb_sunflowers_single": "num_items(Items.Power) >= 10_000",
    "lb_sunflowers": "num_items(Items.Power) >= 100_000",
    "lb_fastest_reset": "num_unlocked(Unlocks.Leaderboard) > 0",
    "lb_rice_single": "num_items(Items.Rice) >= 100_000",
    "lb_rice": "num_items(Items.Rice) >= 2_000_000",
    "lb_bamboo_single": "num_items(Items.Bamboo) >= 25_000_000",
    "lb_bamboo": "num_items(Items.Bamboo) >= 500_000_000",
    "lb_ores_single": "num_items(Items.Quartz) >= 4_000",
    "lb_ores": "num_items(Items.Quartz) >= 20_000",
    "lb_mushrooms_single": "num_items(Items.Mushroom) >= 30_000",
    "lb_mushrooms": "num_items(Items.Mushroom) >= 240_000",
    "lb_dynamite_single": "num_items(Items.Dynamite) >= 100_000",
    "lb_dynamite": "num_items(Items.Dynamite) >= 10_000_000",
    "lb_treasure_map": "num_items(Items.Gold) >= 115_000",
    "lb_pyramids_single": "num_items(Items.Power) >= 30_000",
    "lb_pyramids": "num_items(Items.Power) >= 150_000",
    "lb_fastest_underground_reset": "num_unlocked(Unlocks.Underground_Leaderboard) > 0",
}


@dataclass(frozen=True)
class RankEntry:
    """公开排名及整数毫秒成绩，不含玩家身份。"""

    rank: int
    time_ms: int


@dataclass(frozen=True)
class AccountSnapshot:
    """账号核对事实；identity仅为LastOwner摘要，用于阻止不同账号混用缓存。"""

    status: str = "unverified"
    retrieved_at: str | None = None
    rank: int | None = None
    time_ms: int | None = None
    identity: str | None = None
    refresh_error: str | None = None


@dataclass(frozen=True)
class BoardSnapshot:
    """连续前N名及实际抓取时间；刷新失败时保留原事实和日期。"""

    script: str
    source: str
    retrieved_at: str
    total_entries: int
    entries: tuple[RankEntry, ...]
    limit: int = 100
    account: AccountSnapshot = AccountSnapshot()
    refresh_error: str | None = None
    transport: str = "steam_xml"


@dataclass(frozen=True)
class LocalProgress:
    """研究记录中的最好有效模拟时间与依据。"""

    label: str
    simulation_seconds: float | None
    simulation_basis: str
    evidence: str
    direction: str = ""


def board_url(script: str) -> str:
    return f"https://steamcommunity.com/stats/{APP_ID}/leaderboards/{BOARD_IDS[script]}/"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def validate_date(value: str) -> None:
    if datetime.fromisoformat(value).utcoffset() is None:
        raise ValueError("抓取时间必须包含时区。")


def validate_snapshot(board: BoardSnapshot, limit: int | None = None) -> None:
    """拒绝缺页、乱序、非法成绩及互相矛盾的账号记录。"""
    if board.script not in BOARD_IDS or board.source != board_url(board.script):
        raise ValueError(f"{board.script}: 来源与榜单ID不一致。")
    if board.transport not in {"steam_xml", "steamworks"}:
        raise ValueError(f"{board.script}: 排行榜读取来源无效。")
    limit = board.limit if limit is None else limit
    if type(limit) is not int or not 1 <= limit <= 1000:
        raise ValueError(f"{board.script}: limit必须在1..1000。")
    if type(board.total_entries) is not int or board.total_entries < 0:
        raise ValueError(f"{board.script}: 总人数必须是非负整数。")
    validate_date(board.retrieved_at)
    if len(board.entries) != min(limit, board.total_entries):
        raise ValueError(f"{board.script}: 排名覆盖不完整。")
    previous = 0
    for rank, entry in enumerate(board.entries, start=1):
        if type(entry.rank) is not int or entry.rank != rank:
            raise ValueError(f"{board.script}: 排名必须从1连续递增。")
        if type(entry.time_ms) is not int or entry.time_ms <= 0 or entry.time_ms < previous:
            raise ValueError(f"{board.script}: #{rank}成绩必须为正整数毫秒并按时间升序。")
        previous = entry.time_ms
    account = board.account
    if account.status not in {"listed", "not_listed", "unverified"}:
        raise ValueError(f"{board.script}: 账号核对状态无效。")
    if account.status == "unverified":
        if any(value is not None for value in (account.rank, account.time_ms, account.retrieved_at, account.identity)):
            raise ValueError(f"{board.script}: 未核实账号不能携带成绩或查询时间。")
        return
    if account.retrieved_at is None or account.identity is None or not re.fullmatch(r"[a-f0-9]{64}", account.identity):
        raise ValueError(f"{board.script}: 已核实账号缺少日期或身份摘要。")
    validate_date(account.retrieved_at)
    if account.status == "not_listed":
        if account.rank is not None or account.time_ms is not None:
            raise ValueError(f"{board.script}: 未上榜账号不能携带成绩。")
        return
    if (type(account.rank) is not int or not 1 <= account.rank <= board.total_entries
            or type(account.time_ms) is not int or account.time_ms <= 0):
        raise ValueError(f"{board.script}: 账号成绩或名次无效。")
    if account.rank <= len(board.entries) and board.entries[account.rank - 1].time_ms != account.time_ms:
        raise ValueError(f"{board.script}: 账号成绩与公开排名不一致。")


def read_public_page(opener: OpenerDirector, url: str, timeout: float) -> bytes:
    """有限重试只读请求；不在日志中输出含账号的请求地址。"""
    request = Request(url, headers={
        "User-Agent": "TFWR-Orchestrator/0.2", "Accept": "application/xml",
        "Cache-Control": "no-cache", "Pragma": "no-cache",
    })
    for attempt in range(3):
        try:
            with opener.open(request, timeout=timeout) as response:
                payload = response.read(MAX_RESPONSE_BYTES + 1)
            if len(payload) > MAX_RESPONSE_BYTES:
                raise ValueError("响应超过2MiB上限。")
            return payload
        except (OSError, URLError) as exc:
            if attempt == 2 or (isinstance(exc, HTTPError) and exc.code not in {429, 500, 502, 503, 504}):
                raise
            print(f"公开请求中断（{type(exc).__name__}），重试{attempt + 2}/3。", file=sys.stderr, flush=True)
            time.sleep(attempt + 1)
    raise AssertionError("unreachable retry state")


def read_entries(opener: OpenerDirector, script: str, query: dict[str, str | int], timeout: float) -> tuple[int, list[ET.Element]]:
    """每次请求使用新查询标记，校验XML归属与返回条数后才读取成绩。"""
    url = board_url(script) + "?" + urlencode({"xml": 1, **query, "refresh": time.time_ns()})
    root = ET.fromstring(read_public_page(opener, url, timeout))
    if root.findtext("appID") != str(APP_ID) or root.findtext("leaderboardID") != str(BOARD_IDS[script]):
        raise ValueError("响应不是请求的TFWR榜单。")
    total = int(root.findtext("totalLeaderboardEntries", ""))
    rows = root.findall("./entries/entry")
    if total < 0 or int(root.findtext("resultCount", "")) != len(rows):
        raise ValueError("响应总人数或条目计数无效。")
    return total, rows


def account_identity(owner: str) -> str:
    return hashlib.sha256(owner.encode("ascii")).hexdigest()


def error_text(exc: Exception, owner: str | None) -> str:
    text = f"{type(exc).__name__}: {exc}"
    return text.replace(owner, "[account]") if owner else text


def fetch_board(script: str, limit: int, timeout: float, proxy: str | None,
                owner: str | None, previous: BoardSnapshot | None) -> BoardSnapshot:
    """公开事实和账号核对独立更新；账号查询失败保留同身份的旧账号日期。"""
    opener = build_opener(ProxyHandler({"http": proxy, "https": proxy}) if proxy else ProxyHandler())
    entries: list[RankEntry] = []
    own_rows: list[ET.Element] = []
    total: int | None = None
    for start in range(1, limit + 1, PAGE_SIZE):
        end = min(limit, start + PAGE_SIZE - 1)
        page_total, rows = read_entries(opener, script, {"start": start, "end": end}, timeout)
        if len(rows) != max(0, min(end, page_total) - start + 1):
            raise ValueError("公开响应缺页。")
        if total is not None and total != page_total:
            raise ValueError("分页期间榜单人数变化。")
        total = page_total
        entries.extend(RankEntry(int(row.findtext("rank", "")), int(row.findtext("score", ""))) for row in rows)
        if owner:
            own_rows.extend(row for row in rows if row.findtext("steamid") == owner)
        if end >= total:
            break
    assert total is not None
    board = BoardSnapshot(script, board_url(script), utc_now(), total, tuple(entries), limit)
    validate_snapshot(board)
    if not owner:
        return board
    try:
        if not own_rows and len(entries) < total:
            account_total, rows = read_entries(opener, script, {"steamid": owner}, timeout)
            if account_total != total:
                raise ValueError("账号查询期间榜单人数变化。")
            own_rows = [row for row in rows if row.findtext("steamid") == owner]
            if rows and not own_rows:
                raise ValueError("账号响应未包含请求的账号，不能判定未上榜。")
        if len(own_rows) > 1:
            raise ValueError("同榜出现多条当前账号记录。")
        if own_rows:
            row = own_rows[0]
            account = AccountSnapshot("listed", utc_now(), int(row.findtext("rank", "")),
                                      int(row.findtext("score", "")), account_identity(owner))
        else:
            account = AccountSnapshot("not_listed", utc_now(), identity=account_identity(owner))
        board = replace(board, account=account)
        validate_snapshot(board)
    except (OSError, URLError, ValueError, ET.ParseError) as exc:
        account = previous.account if previous and previous.account.identity == account_identity(owner) else AccountSnapshot()
        # 旧名次可能已越界或与新公开成绩冲突；此时不能继续称为当前账号记录。
        try:
            validate_snapshot(replace(board, account=account))
        except ValueError:
            account = AccountSnapshot()
        board = replace(board, account=replace(account, refresh_error=error_text(exc, owner)))
    return board


def load_cache(path: Path, identity: str | None) -> dict[str, BoardSnapshot]:
    """读取事实缓存；兼容旧16榜结构，缺榜保持缺失，不伪造空榜。"""
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw["schema_version"] not in {1, SCHEMA_VERSION} or raw["app_id"] != APP_ID:
        raise ValueError("缓存版本或游戏ID不匹配。")
    boards = {}
    for row in raw["boards"]:
        account = AccountSnapshot(**row.get("account", {}))
        board = BoardSnapshot(
            row["script"], row["source"], row["retrieved_at"], row["total_entries"],
            tuple(RankEntry(**entry) for entry in row["entries"]), row.get("limit", raw.get("limit", 100)),
            account, row.get("refresh_error"), row.get("transport", "steam_xml"),
        )
        validate_snapshot(board)
        if board.script in boards:
            raise ValueError(f"重复缓存榜单：{board.script}。")
        if identity is None or account.identity != identity:
            board = replace(board, account=AccountSnapshot())
        boards[board.script] = board
    return boards


def load_local_progress(path: Path) -> dict[str, LocalProgress]:
    """只读取结构化研究状态，不把历史正式复跑当成账号成绩或模拟。"""
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw["schema_version"] != 1 or set(raw["boards"]) != set(BOARD_IDS):
        raise ValueError("本地研究状态必须完整覆盖当前30榜。")
    results = {}
    for script, row in raw["boards"].items():
        result = LocalProgress(**row)
        seconds = result.simulation_seconds
        if seconds is not None and (type(seconds) not in {int, float} or not math.isfinite(seconds) or seconds <= 0):
            raise ValueError(f"{script}: 模拟时间须为正的有限游戏秒或null。")
        if not all(isinstance(text, str) and text.strip() for text in
                   (result.label, result.simulation_basis, result.evidence)):
            raise ValueError(f"{script}: 缺少榜名、模拟依据或证据。")
        if not isinstance(result.direction, str):
            raise ValueError(f"{script}: direction 须为字符串。")
        results[script] = result
    return results


def format_time(milliseconds: int) -> str:
    minutes, remainder = divmod(milliseconds, 60_000)
    seconds, fraction = divmod(remainder, 1000)
    return f"{minutes}:{seconds:02d}.{fraction:03d}"


def format_account(account: AccountSnapshot) -> str:
    if account.status == "not_listed":
        return "未上榜"
    if account.time_ms is not None:
        return f"{format_time(account.time_ms)}（#{account.rank}）"
    return "未核实"


def checkpoint(board: BoardSnapshot | None, rank: int, best_seconds: float | None = None) -> str:
    if board is None or not board.entries:
        return "未取得"
    if rank <= len(board.entries):
        entry = board.entries[rank - 1]
        suffix = ""
    elif rank > board.total_entries and len(board.entries) == board.total_entries:
        entry = board.entries[-1]
        suffix = f"（#{entry.rank}，末名）"
    else:
        return "未缓存"
    label = format_time(entry.time_ms)
    if best_seconds is not None:
        label += f"（{(best_seconds * 1000 / entry.time_ms - 1) * 100:+.1f}%）"
    return label + suffix


def best_time(board: BoardSnapshot | None, result: LocalProgress) -> float | None:
    values = [result.simulation_seconds] if result.simulation_seconds is not None else []
    if board is not None and board.account.time_ms is not None:
        values.append(board.account.time_ms / 1000)
    return min(values) if values else None


def relative_time(board: BoardSnapshot | None, result: LocalProgress) -> float | None:
    if board is None or not board.entries:
        return None
    seconds = best_time(board, result)
    return seconds * 1000 / board.entries[0].time_ms if seconds is not None else None


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").replace("\r", " ")


def document_link(path: Path, output: Path) -> str:
    return Path(os.path.relpath(path, output.parent)).as_posix()


def score_columns(board: BoardSnapshot | None, result: LocalProgress) -> tuple[str, str, str, str, str]:
    seconds = best_time(board, result)
    account = format_account(board.account) if board else "未核实"
    simulation = format_time(round(result.simulation_seconds * 1000)) if result.simulation_seconds is not None else "未取得"
    return account, simulation, checkpoint(board, 1, seconds), checkpoint(board, 3, seconds), checkpoint(board, 10, seconds)


def progress_columns(board: BoardSnapshot | None, result: LocalProgress) -> tuple[str, str, str]:
    seconds = best_time(board, result)
    account = format_account(board.account) if board else "未核实"
    simulation = format_time(round(result.simulation_seconds * 1000)) if result.simulation_seconds is not None else "未取得"
    return account, simulation, checkpoint(board, 1, seconds)


def public_date_note(boards: dict[str, BoardSnapshot], quote: str = "") -> str:
    if not boards:
        return "尚无有效公开数据。"
    dates = sorted(datetime.fromisoformat(board.retrieved_at).astimezone(timezone.utc).isoformat() for board in boards.values())
    return f"公开数据 UTC 范围：{quote}{dates[0]}{quote} 至 {quote}{dates[-1]}{quote}。"


def render_lb_start(boards: dict[str, BoardSnapshot], results: dict[str, LocalProgress]) -> str:
    lines = ["from __builtins__ import *", f"# {public_date_note(boards)}"]
    for script, goal in PANEL_GOALS.items():
        account, simulation, first, third, tenth = score_columns(boards.get(script), results[script])
        lines.extend(["", f"# {render_leaderboard_call(script)}",
                      f"# 目标：{goal} | 我方：实机 {account} / 模拟 {simulation}",
                      f"# 榜单：#1 {first} | #3 {third} | #10 {tenth}"])
    return "\n".join(lines) + "\n"


# 每榜量化破局抓手 / 断层说明（不写入 bounds_spec.json / leaderboard_progress.json，避免污染盲测驾驶舱或写入排名）。
# 规则：每条必须标注明确预计秒数，严禁无量化秒数的空话。
BREAKTHROUGH_NOTES: dict[str, str] = {
    "lb_hay_single": "重抽收割占 40.95s、等熟 6.3s、VM 4.6s；改重抽/换支撑策略降 10% 重抽预计省约 3.5–4.5s（仅压 VM 最多省约 2s）",
    "lb_hay": "开场重抽 3,705 次且慢机尾差占主头（VM 全砍仅省 1.6s）；重做暖场与缺水重抽收敛慢机尾差预计省约 2.0–3.0s",
    "lb_wood_single": "移动占 67.5s、种收 114s、VM 仅 1.7s；合并双支撑改写并重排干湿圈降 10% 移动与补种预计省约 6–9s（旧路微调仅约 0.1s）",
    "lb_wood": "暖场占 19.2% 步数（移动半价省 20s，VM 仅 2.6s）；消除缺水树跨圈重复预约与改写预计省约 3.5–5.0s",
    "lb_carrots_single": "204 次重抽额外种收占 13.43s、移动半价省 38.4s；重写双走廊伴生重排压减重抽与跨步预计省约 7–10s（旧序仅余 16 步约 0.5s）",
    "lb_carrots": "暖场占 25.1% 步数（移动/种收半价各省 15s，VM 仅 2.9s）；重算永久草布局压缩暖场与空访预计省约 4–6s",
    "lb_pumpkins_single": "移动占 ~157s、补种 ~120s（VM 仅 1.7s）；按二次枯死风险重构顺路复查与补种路径降 6–8% 移动补种预计省约 8–11s",
    "lb_pumpkins": "主机 wait_for 占 32.8s、终局移动 23k 步；重构末段远距死苗动态窃活与切块均衡削平等待预计省约 8–12s",
    "lb_cactus_single": "移动+交换合计 5.86s（占 53%），单机 337 动作容不下逐行插排；跨轴单换消双逆序降 ~18 动作预计省约 0.6–0.8s",
    "lb_cactus": "32 机极紧（VM 全砍仅省 0.12s，swap 半价省 0.20s）；按值域分带削慢机 2–3 动作尾延迟预计省约 0.05–0.10s",
    "lb_dinosaur": "#1/#2 与 #3 断层 67s；现版单局 470–749 尾空走 153s、移动半价省 160s；改多局最优尾长拆局/缩图/并环抄近路预计省约 90–120s",
    "lb_maze_single": "#1–#3 与 #4 断层 5s；探索占 58.3s、周期扫描占 49.3s（移动半价省 45.8s、VM 13.5s）；改迷宫尺寸/早重开与在线最短探索预计省约 12–16s",
    "lb_maze": "箱距 P50/P95 为 0.075/0.239s、堵墙清场与空窗漏收占主头；重配 32 机驻点降 15% 空窗与堵墙预计省约 1.0–1.5s",
    "lb_sunflowers_single": "3,524 步移动占 116s（半价省 51.4s）、播种 42s；重算保留低瓣花数与末桶补种合并路径降 10–12% 步数预计省约 11–15s",
    "lb_sunflowers": "正式收获含 636 次零电/247 次一电罚单且错档等熟耗 3.7M VM；重构多机花瓣分档与跨波预走消罚单预计省约 8–11s",
    "lb_fastest_reset": "南瓜 15k 步与恐龙末段 11.5k 步占大头（移动半价省 100s）；升级恐龙并环与重排中后期并行筹金路线预计省约 50–70s",
    "lb_rice_single": "9 带 A23/B41 已贴近 1,349 步族下界（现 1,359 步、VM 0.12s），同族微调上限不足 0.2s，再省 >0.5s 须跨带新拓扑",
    "lb_rice": "仍停旧版，等待函数占 11.57s；迁入单机 B1→A3→B2 换序省约 1.0–1.5s + 19 盲挖/选水约 0.4–0.6s + 末带按列早退约 1.2–1.8s，合计预计省约 2.6–3.9s",
    "lb_bamboo_single": "#1–#4 扎堆领先 9–14s；前三段固定环移动占 84.0s（52.5%）；抛弃全图筛高噪长环，改小图/混噪留根切长与水肥新范式预计省约 12–16s",
    "lb_bamboo": "#1–#3 扎堆领先 ~10s；行环+矩形环移动占 98.9%（VM 全砍仅 0.7s）；同步单机新留根切长与水肥范式预计省约 9–12s",
    "lb_ores_single": "覆土占 56.8s、移动 23.0s；优化剩余铁/隐脉转场续采 vs 重开决策预计可再省约 4–8s",
    "lb_ores": "移动半价省 4.7s、覆土占 13.3%、6 轮派机 186 次；改按铁库存与最近矿距触发换井/并脉降移动与覆土预计省约 2.5–3.5s",
    "lb_mushrooms_single": "#1–#3 扎堆领先 16–20s；移动占 95.2s（半价省 48.4s）、VM 半价省 12.9s、探岩 17.4s；改揭盖留同色边与新推合配对范式预计省约 18–24s",
    "lb_mushrooms": "移动半价省 14.8s、VM 半价省 4.1s、主机揭层与收尾 15.4s；迁入单机新推合范式并按探井返回重排接缝预计省约 5–7s",
    "lb_dynamite_single": "#1–#3 扎堆领先 10–12s；移动占 100.8s（71.5%，半价省 51.1s）、VM 半价省 10.0s；改最优概率猜雷/早弃盘与断路出口还原预计省约 12–16s",
    "lb_dynamite": "36 区中继架构 VM 半价省 48.7s、移动半价省 58.8s、派机省 11.6s（合计失血 >180s）；抛弃 36 区重派改无中继全并发新架构预计省约 120–210s",
    "lb_treasure_map": "路径解码占 2.63s、移动 5.40s、垂直挖掘 3.44s；改零开销解码结构预计省约 1.2–1.8s + 跨层坍塌短路径预计省约 0.8–1.2s",
    "lb_pyramids_single": "3,888 次重清占 128s、移动半价省 97.5s；改 5/7 边混筛与深孔早弃阈值降 5% 重清+移动预计省约 6–10s",
    "lb_pyramids": "实机追平模拟可再省约 1.1s；压平露塔扫描（~1.05s/座）与 53 座大塔补柱回填（~95s）预计可再省约 8–15s",
    "lb_fastest_underground_reset": "实机追平模拟先省约 11.2s；前期地表占 73.7%（812s）且主机 wait_for 28.1s，重构前期科技路线与地下交接重叠预计再省约 45–60s",
}


def format_top_ranks(board: BoardSnapshot | None, limit: int = 4) -> str:
    """格式化公开榜前 N 名分布，直接反映断层位置。"""
    if board is None or not board.entries:
        return "未取得"
    return " / ".join(f"#{entry.rank} `{format_time(entry.time_ms)}`" for entry in board.entries[:limit])


def format_note_with_live_delta(board: BoardSnapshot | None, result: LocalProgress, script: str) -> str:
    """动态拼接当前实测与 #1/#2 的秒数差和量化破局抓手说明。"""
    body = BREAKTHROUGH_NOTES.get(script, "待补量化拆账（缺预计秒数）")
    if board is None or not board.entries:
        return body
    if board.account.rank == 1 and board.account.time_ms is not None:
        if len(board.entries) >= 2:
            lead = (board.entries[1].time_ms - board.account.time_ms) / 1000.0
            return f"已登顶（领先 #2 `{lead:.3f}s`）；{body}"
        return f"已登顶；{body}"
    seconds = best_time(board, result)
    if seconds is None:
        return body
    gap = seconds - board.entries[0].time_ms / 1000.0
    return f"距 #1 `{gap:+.2f}s`；{body}"


def public_date_compact(boards: dict[str, BoardSnapshot]) -> str:
    if not boards:
        return "无公开数据"
    dts = sorted(datetime.fromisoformat(board.retrieved_at).astimezone(timezone.utc) for board in boards.values())
    s0 = dts[0].strftime("%Y-%m-%d %H:%M")
    s1 = dts[-1].strftime("%Y-%m-%d %H:%M")
    if s0 == s1:
        return f"{s0} UTC"
    if s0[:10] == s1[:10]:
        return f"{s0}–{s1[11:]} UTC"
    return f"{s0} – {s1} UTC"


def render_report(boards: dict[str, BoardSnapshot], results: dict[str, LocalProgress],
                  refreshed: set[str], output: Path, title: str, offline: bool,
                  local_path: Path = LEADERBOARD_LOCAL_PROGRESS_PATH,
                  snapshot_path: Path = LEADERBOARD_SNAPSHOT_PATH,
                  bounds_path: Path = LEADERBOARD_BOUNDS_SPEC_PATH) -> str:
    """生成精简两表四列进度总表（按 PANEL_GOALS 玩法固定成对顺序排列，零废话表头、零附加分表）。"""
    del refreshed, offline
    panel_order = {script: idx for idx, script in enumerate(PANEL_GOALS)}
    lines = [
        f"# {title}",
        "",
        f"`{public_date_compact(boards)}` ｜ [公开快照]({document_link(snapshot_path, output)}) ｜ [研究状态]({document_link(local_path, output)}) ｜ [极限档案]({document_link(bounds_path, output)})",
        "",
    ]
    for underground, heading in ((False, "常规排行榜"), (True, "地下排行榜")):
        lines.extend([
            f"## {heading}",
            "",
            "| 排行榜 | 实机 / 模拟 | 前 4 名 | 破局抓手 / 断层说明 |",
            "| --- | ---: | --- | --- |",
        ])
        scripts = [script for script in BOARD_IDS if (BOARD_IDS[script] >= 21000000) == underground]
        scripts.sort(key=lambda script: (script in RESET_BOARDS, panel_order.get(script, 999), script))
        for script in scripts:
            board, result = boards.get(script), results[script]
            name = f"[{cell(result.label)}]({document_link(LEADERBOARD_RESEARCH_ROOT / script / 'README.md', output)})"
            account, simulation, _ = progress_columns(board, result)
            if (
                board is not None
                and board.account.time_ms is not None
                and result.simulation_seconds is not None
                and (board.account.time_ms / 1000.0 - result.simulation_seconds) >= 0.5
            ):
                simulation = f"{simulation}（待实机）"
            score_col = f"{account} / {simulation}"
            top4_col = format_top_ranks(board, 4)
            note_col = cell(format_note_with_live_delta(board, result, script))
            lines.append(f"| {name} | {score_col} | {top4_col} | {note_col} |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_snapshot(boards: dict[str, BoardSnapshot], refreshed: set[str], offline: bool,
                    output: Path = LEADERBOARD_SNAPSHOT_PATH,
                    cache_path: Path = LEADERBOARD_CACHE_PATH,
                    progress_path: Path = LEADERBOARD_PROGRESS_PATH) -> str:
    lines = ["# 排行榜公开成绩与当前账号快照", "",
             f"`{public_date_compact(boards)}` ｜ [公开缓存]({document_link(cache_path, output)}) ｜ [排行榜进度]({document_link(progress_path, output)})", "",
             "| 脚本 | 公开来源 | 公开查询UTC | 公开人数 | #1 | #3 | #10 | 账号最高 | 账号核对UTC |",
             "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |"]
    for script in BOARD_IDS:
        board = boards.get(script)
        if board is None:
            lines.append(f"| {script} | [Steam]({board_url(script)}) | 未取得 | — | 未取得 | 未取得 | 未取得 | 未核实 | 未取得 |")
            continue
        account = board.account
        source = "Steam SDK" if board.transport == "steamworks" else "Steam网页"
        lines.append(f"| {script} | [{source}]({board.source}) | {board.retrieved_at} | {board.total_entries} | "
                     f"{checkpoint(board, 1)} | {checkpoint(board, 3)} | {checkpoint(board, 10)} | {format_account(account)} | {account.retrieved_at or '未核实'} |")
    errors = [(script, kind, error) for script, board in boards.items()
              for kind, error in (("公开成绩", board.refresh_error), ("账号核对", board.account.refresh_error)) if error]
    if errors:
        lines.extend(["", "最近刷新未完成项：", ""])
        lines.extend(f"- {script} {kind}：{cell(error)}" for script, kind, error in errors)
    lines.append("")
    return "\n".join(lines)


def write_atomic(path: Path, text: str) -> None:
    """同目录临时文件写完后原子替换。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False)
    temporary = Path(handle.name)
    try:
        with handle:
            handle.write(text)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def _add_cache_path_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--cache", default=str(LEADERBOARD_CACHE_PATH), help="公开事实JSON路径。")
    parser.add_argument("--progress", default=str(LEADERBOARD_PROGRESS_PATH), help="进度Markdown路径。")
    parser.add_argument("--snapshot", default=str(LEADERBOARD_SNAPSHOT_PATH), help="公开来源及账号查询日期Markdown路径。")
    parser.add_argument("--local-progress", default=str(LEADERBOARD_LOCAL_PROGRESS_PATH), help="本地模拟研究状态JSON路径。")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="refresh_leaderboard_cache.py",
        description="刷新TFWR常规及地下30榜，核对账号并重建进度文档和人工面板（固定子命令模式）。",
    )
    subparsers = parser.add_subparsers(dest="mode", required=True, metavar="<command>")

    p_web = subparsers.add_parser("web", help="通过公开网页接口联网刷新榜单缓存并重建文档与面板。")
    p_web.add_argument("--script", action="append", choices=tuple(BOARD_IDS), help="仅刷新指定榜，可重复；省略默认全部30榜。")
    p_web.add_argument("--limit", type=int, default=100, help="每榜前N名，默认100，范围1..1000。")
    p_web.add_argument("--timeout", type=float, default=20, help="每次网络操作超时，默认20秒，范围(0,60]。")
    p_web.add_argument("--proxy", default=None, help="HTTP/HTTPS代理URL；省略时使用系统或环境代理。")
    _add_cache_path_args(p_web)

    p_steam = subparsers.add_parser("steam", help="通过游戏随附Steam SDK只读刷新（需已登录Steam客户端，无需启动游戏）。")
    p_steam.add_argument("--script", action="append", choices=tuple(BOARD_IDS), help="仅刷新指定榜，可重复；省略默认全部30榜。")
    p_steam.add_argument("--limit", type=int, default=100, help="每榜前N名，默认100，范围1..1000。")
    p_steam.add_argument("--timeout", type=float, default=20, help="每次网络操作超时，默认20秒，范围(0,60]。")
    _add_cache_path_args(p_steam)

    p_rebuild = subparsers.add_parser("rebuild", help="离线使用现有缓存及研究状态重建进度总表、公开快照和人工面板。")
    _add_cache_path_args(p_rebuild)

    args = parser.parse_args(argv)
    args.offline = args.mode == "rebuild"
    args.steam = args.mode == "steam"
    if not hasattr(args, "script"):
        args.script = None
    if not hasattr(args, "limit"):
        args.limit = 100
    if not hasattr(args, "timeout"):
        args.timeout = 20.0
    if not hasattr(args, "proxy"):
        args.proxy = None

    if not 1 <= args.limit <= 1000:
        parser.error("--limit必须在1..1000。")
    if not math.isfinite(args.timeout) or not 0 < args.timeout <= 60:
        parser.error("--timeout必须是(0,60]内的有限秒数。")
    if args.proxy and urlsplit(args.proxy).scheme not in {"http", "https"}:
        parser.error("--proxy必须是HTTP/HTTPS代理URL。")
    paths = [normalize_config_path(value) for value in (args.cache, args.progress, args.snapshot, args.local_progress)]
    cache_path, progress_path, snapshot_path, local_path = paths
    if len({path.resolve() for path in [*paths, LEADERBOARD_START_PATH]}) != len(paths) + 1:
        parser.error("输入与输出路径必须互不相同。")
    try:
        results = load_local_progress(local_path)
        owner = None
        try:
            match = re.search(r'"LastOwner"\s+"([0-9]{17})"', resolve_steam_manifest_path().read_text(encoding="utf-8"))
            owner = match.group(1) if match else None
            if owner is None:
                print("安装清单缺少LastOwner，账号成绩显示未核实。", file=sys.stderr)
        except (OSError, RuntimeError) as exc:
            print(f"无法读取当前账号：{exc}；公开榜仍可读取。", file=sys.stderr)
        if args.offline and not cache_path.is_file():
            raise FileNotFoundError(f"离线模式缺少公开缓存：{cache_path}；请先联网刷新。")
        boards = load_cache(cache_path, account_identity(owner) if owner else None) if cache_path.exists() else {}
        refreshed: set[str] = set()
        failures = 0
        attempted_at = utc_now()
        if not args.offline:
            selected = list(dict.fromkeys(args.script or BOARD_IDS))
            from .leaderboard_steam import SteamLeaderboardReader

            context = SteamLeaderboardReader(owner, args.timeout) if args.steam else nullcontext()
            with context as reader, ThreadPoolExecutor(max_workers=1 if reader else 4) as pool:
                pending = {
                    (pool.submit(reader.fetch, script, args.limit) if reader else
                     pool.submit(fetch_board, script, args.limit, args.timeout, args.proxy,
                                 owner, boards.get(script))): script for script in selected
                }
                for future in as_completed(pending):
                    script = pending[future]
                    try:
                        board = future.result()
                        boards[script] = board
                        refreshed.add(script)
                        if board.account.refresh_error:
                            failures += 1
                        print(f"已刷新{script}：{len(board.entries)}/{board.total_entries}条，账号{board.account.status}。", flush=True)
                    except (OSError, URLError, ValueError, RuntimeError, ET.ParseError) as exc:
                        failures += 1
                        error = error_text(exc, owner)
                        if script in boards:
                            boards[script] = replace(boards[script], refresh_error=error)
                        print(f"{script}刷新失败，保留旧数据及日期：{error}", file=sys.stderr, flush=True)
        if not boards:
            raise RuntimeError("没有有效公开缓存；既有报告未改写。请检查网络或--proxy后刷新。")
        progress = render_report(boards, results, refreshed, progress_path, "排行榜进度", args.offline,
                                 local_path, snapshot_path)
        snapshot = render_snapshot(boards, refreshed, args.offline, snapshot_path, cache_path, progress_path)
        panel = render_lb_start(boards, results)
        if not args.offline:
            payload = {"schema_version": SCHEMA_VERSION, "app_id": APP_ID, "last_attempt_at": attempted_at,
                       "boards": [asdict(boards[script]) for script in BOARD_IDS if script in boards]}
            write_atomic(cache_path, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
        write_atomic(progress_path, progress)
        write_atomic(snapshot_path, snapshot)
        write_atomic(LEADERBOARD_START_PATH, panel)
    except (OSError, ValueError, RuntimeError, KeyError, TypeError, AttributeError) as exc:
        print(f"排行榜更新失败：{exc}", file=sys.stderr)
        return 1
    print(f"公开缓存：{cache_path}\n进度：{progress_path}\n公开快照：{snapshot_path}\n人工面板：{LEADERBOARD_START_PATH}",
          f"\n有效缓存：{len(boards)}/30榜；本次联网刷新：{len(refreshed)}榜。", sep="")
    return 1 if failures else 0
