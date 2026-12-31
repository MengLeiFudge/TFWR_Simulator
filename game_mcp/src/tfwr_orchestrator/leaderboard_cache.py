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


PARADIGM_STAGE_LABELS = {
    "aligned_tuning": "已对齐·压细节",
    "misaligned": "偏离·待换范式",
    "unsettled": "待定案",
    "paused_near_limit": "近限·暂缓",
}

PRIORITY_LABELS = {
    "P1": "P1 立刻推",
    "P2": "P2 确定改善",
    "P3": "P3 定大方向",
    "P4": "P4 暂缓",
}

PRIORITY_ORDER = {"P1": 1, "P2": 2, "P3": 3, "P4": 4}


def load_roadmap_summary(bounds_path: Path = LEADERBOARD_BOUNDS_SPEC_PATH) -> dict[str, tuple[str, str, str, int]]:
    """从 bounds_spec.json 单向只读各榜的大方向进度、当前瓶颈与独立研发优先级。"""
    if not bounds_path.is_file():
        return {}
    try:
        data = json.loads(bounds_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    out: dict[str, tuple[str, str, str, int]] = {}
    for script, entry in (data.get("boards") or {}).items():
        stage_key = str(entry.get("paradigm_stage") or "unsettled")
        prio_key = str(entry.get("priority") or "P3")
        stage_txt = PARADIGM_STAGE_LABELS.get(stage_key, stage_key)
        prio_txt = PRIORITY_LABELS.get(prio_key, prio_key)
        prio_rank = PRIORITY_ORDER.get(prio_key, 9)
        note = str(entry.get("bottleneck_next") or "待补源码定案与三套账").strip()
        out[script] = (stage_txt, note, prio_txt, prio_rank)
    return out


# 人类侧推进分档与前 5 名断层说明（不写入 bounds_spec.json / leaderboard_progress.json，避免污染盲测驾驶舱或写入排名）。
NEAR_STRIKE_BOARDS: tuple[str, ...] = (
    "lb_rice",
    "lb_pyramids_single",
    "lb_ores",
)

BIG_CLIFF_BOARDS: tuple[str, ...] = (
    "lb_dynamite",
    "lb_dinosaur",
    "lb_mushrooms_single",
    "lb_mushrooms",
    "lb_bamboo_single",
    "lb_bamboo",
    "lb_dynamite_single",
    "lb_maze_single",
    "lb_treasure_map",
    "lb_sunflowers",
    "lb_sunflowers_single",
    "lb_cactus_single",
)

CLIFF_NOTES: dict[str, str] = {
    "lb_rice": "仍停在旧版框架；刚在稻米单机登顶验证的 B1→A3→B2 换序、非闭环错层、首格 19 盲挖、选择性动态测水与末带按列早退均未迁入多机版，是短期最稳的破局点。",
    "lb_pyramids_single": "距榜首不到 1%，重点拆解榜首在 5/7 边筛塔、深孔提前弃塔阈值与补块路径上的结构差。",
    "lb_ores": "单机已登顶，多机距榜首仅余约 2 秒多，聚焦换井/留井触发条件与矿脉并行分派。",
    "lb_dynamite": "全 30 榜最剧烈断层；当前 36 区重派与中继光 VM 与通勤就吃掉百秒以上，而 32 机零硬度纯挖 32 盘物理下界仅约 30 秒，须彻底抛弃 36 区中继架构、摸透榜首无通信/新并行范式。",
    "lb_dinosaur": "前两名与其他名次间存在超 1 分钟真空断层，100% 属全新蛇身策略（多局最优尾长拆分 / 缩图 / 动态并环抄近路），而非固定双树框架可微调追平。",
    "lb_mushrooms_single": "前三名集体领先 16–20 秒，说明单机揭盖、留边与配色推合规则本身存在更优范式；攻破后可直接反哺蘑菇多机。",
    "lb_mushrooms": "榜首较后段拉开明显身位，须结合单机新推合范式与多机跨区共钻/接缝重排整体提速。",
    "lb_bamboo_single": "前四名集体快 9–14 秒，且连带竹子多机同步落后约 10 秒，表明当前“全图筛高噪格 + 固定三段切”路线落伍，须重探图尺寸、混噪留根切长与水肥节奏。",
    "lb_bamboo": "前三名稳定领先约 10 秒，与单机同源受制于旧的筛选与三段切范式，需先破单机/通用竹子新范式再迁入多机。",
    "lb_dynamite_single": "前三名集体快 10–12 秒，且单机无多机通信干扰，最适合直接反推最优扫雷推理、概率猜雷与弃盘决策范式。",
    "lb_maze_single": "前三名扎堆领先 12 秒以上，并与第 4 名出现明显断层，核心差在迷宫尺寸选择、重开时机与在线探索/寻路范式。",
    "lb_treasure_map": "前四名整体快 1.3–2.3 秒，现版删环后动作已紧，须从路径解析结构与逐层坍塌策略换代破局。",
    "lb_sunflowers": "前四名领先 8–9 秒，须重构多机花瓣分档、预走与跨波重叠成熟调度而非继续调参。",
    "lb_sunflowers_single": "前四名领先约 8–13 秒，须联合重算保留低瓣花数量、末桶路径与补种时机。",
    "lb_cactus_single": "前三名领先约 0.6 秒（6%），单机 337 动作容不下逐行插排，须求跨轴一次交换同时消除两向错序的新排序结构。",
}


def format_top_ranks(board: BoardSnapshot | None, limit: int = 4) -> str:
    """格式化公开榜前 N 名分布，自动反映最新断层位置。"""
    if board is None or not board.entries:
        return "未取得"
    parts = [f"#{entry.rank} `{format_time(entry.time_ms)}`" for entry in board.entries[:limit]]
    return " / ".join(parts)


def format_gap_to_rank(board: BoardSnapshot | None, result: LocalProgress, rank: int = 1) -> str:
    """返回当前最优（实机/模拟取快）相对指定名次的秒数差与百分比。"""
    if board is None or len(board.entries) < rank:
        return "—"
    seconds = best_time(board, result)
    if seconds is None:
        return "—"
    target_s = board.entries[rank - 1].time_ms / 1000.0
    diff_s = seconds - target_s
    diff_pct = (seconds / target_s - 1.0) * 100.0
    return f"{diff_s:+.2f}s（{diff_pct:+.1f}%）"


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


def render_cliff_section(boards: dict[str, BoardSnapshot], results: dict[str, LocalProgress],
                         output: Path) -> list[str]:
    """根据最新缓存的前名次分布与结构诊断，生成断层分析与推进分档表。"""
    panel_order = {script: idx for idx, script in enumerate(PANEL_GOALS)}
    lines: list[str] = [
        "## 前 5 名断层分析与推进分档",
        "",
    ]

    champions = [
        script for script in PANEL_GOALS
        if (b := boards.get(script)) is not None and b.account.rank == 1
    ]
    if champions:
        lines.extend([
            "### 已登顶（`#1`）",
            "",
            "| 排行榜 | 实机 / 模拟 | 前 3 名 | 领先 `#2` |",
            "| --- | ---: | --- | ---: |",
        ])
        for script in champions:
            board, result = boards.get(script), results[script]
            name = f"[{cell(result.label)}]({document_link(LEADERBOARD_RESEARCH_ROOT / script / 'README.md', output)})"
            account, simulation, _ = progress_columns(board, result)
            lead = "—"
            if board is not None and len(board.entries) >= 2 and board.account.time_ms is not None:
                diff = (board.account.time_ms - board.entries[1].time_ms) / 1000.0
                lead = f"{diff:+.3f}s"
            lines.append(f"| {name} | {account} / {simulation} | {format_top_ranks(board, 3)} | {lead} |")
        lines.append("")

    champ_set = set(champions)

    near_list = [s for s in NEAR_STRIKE_BOARDS if s not in champ_set and s in results]
    if near_list:
        lines.extend([
            "### 近距破局",
            "",
            "| 排行榜 | 实机 / 模拟 | 前 3 名 | 距 `#1` | 破局抓手 |",
            "| --- | ---: | --- | ---: | --- |",
        ])
        for script in near_list:
            board, result = boards.get(script), results[script]
            name = f"[{cell(result.label)}]({document_link(LEADERBOARD_RESEARCH_ROOT / script / 'README.md', output)})"
            account, simulation, _ = progress_columns(board, result)
            note = CLIFF_NOTES.get(script, "待补结构抓手说明")
            lines.append(
                f"| {name} | {account} / {simulation} | {format_top_ranks(board, 3)} | "
                f"{format_gap_to_rank(board, result, 1)} | {cell(note)} |"
            )
        lines.append("")

    cliff_list = [s for s in BIG_CLIFF_BOARDS if s not in champ_set and s in results]
    if cliff_list:
        lines.extend([
            "### 大断层重写",
            "",
            "| 排行榜 | 实机 / 模拟 | 前 4 名断层 | 距 `#1` | 断层说明 |",
            "| --- | ---: | --- | ---: | --- |",
        ])
        for script in cliff_list:
            board, result = boards.get(script), results[script]
            name = f"[{cell(result.label)}]({document_link(LEADERBOARD_RESEARCH_ROOT / script / 'README.md', output)})"
            account, simulation, _ = progress_columns(board, result)
            note = CLIFF_NOTES.get(script, "前名次显著领先，须重审大方向范式")
            lines.append(
                f"| {name} | {account} / {simulation} | {format_top_ranks(board, 4)} | "
                f"{format_gap_to_rank(board, result, 1)} | {cell(note)} |"
            )
        lines.append("")

    listed = champ_set | set(near_list) | set(cliff_list)
    deferred = sorted(
        (s for s in PANEL_GOALS if s not in listed and s in results),
        key=lambda script: (script in RESET_BOARDS, panel_order.get(script, 999), script),
    )
    if deferred:
        lines.extend([
            "### 常规高卷与双重置（排后）",
            "",
            "| 排行榜 | 实机 / 模拟 | 前 3 名 | 距 `#1` |",
            "| --- | ---: | --- | ---: |",
        ])
        for script in deferred:
            board, result = boards.get(script), results[script]
            name = f"[{cell(result.label)}]({document_link(LEADERBOARD_RESEARCH_ROOT / script / 'README.md', output)})"
            account, simulation, _ = progress_columns(board, result)
            lines.append(
                f"| {name} | {account} / {simulation} | {format_top_ranks(board, 3)} | "
                f"{format_gap_to_rank(board, result, 1)} |"
            )
        lines.append("")
    return lines


def render_report(boards: dict[str, BoardSnapshot], results: dict[str, LocalProgress],
                  refreshed: set[str], output: Path, title: str, offline: bool,
                  local_path: Path = LEADERBOARD_LOCAL_PROGRESS_PATH,
                  snapshot_path: Path = LEADERBOARD_SNAPSHOT_PATH,
                  bounds_path: Path = LEADERBOARD_BOUNDS_SPEC_PATH) -> str:
    """从公开缓存、研究状态与研发档案生成七列进度总表（按玩法固定成对顺序排列，附前 5 名断层分析）。"""
    panel_order = {script: idx for idx, script in enumerate(PANEL_GOALS)}
    roadmap = load_roadmap_summary(bounds_path)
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
            "| 排行榜 | 实机 | 模拟 | #1 | 大方向进度 | 当前瓶颈与下一步 | 优先级 |",
            "| --- | ---: | ---: | ---: | --- | --- | --- |",
        ])
        scripts = [script for script in BOARD_IDS if (BOARD_IDS[script] >= 21000000) == underground]
        scripts.sort(key=lambda script: (script in RESET_BOARDS, panel_order.get(script, 999), script))
        for script in scripts:
            board, result = boards.get(script), results[script]
            name = f"[{cell(result.label)}]({document_link(LEADERBOARD_RESEARCH_ROOT / script / 'README.md', output)})"
            account, simulation, top1 = progress_columns(board, result)
            if (
                board is not None
                and board.account.time_ms is not None
                and result.simulation_seconds is not None
                and (board.account.time_ms / 1000.0 - result.simulation_seconds) >= 0.5
            ):
                simulation = f"{simulation}（待实机）"
            stage_txt, note, prio_txt, _ = roadmap.get(script, ("待定案", "待补源码定案与三套账", "P3 定大方向", 3))
            lines.append("| " + " | ".join((name, account, simulation, top1, cell(stage_txt), cell(note), cell(prio_txt))) + " |")
        lines.append("")
    lines.extend(render_cliff_section(boards, results, output))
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
