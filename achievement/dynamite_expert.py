from __builtins__ import *


# 在 32×32 农场完整解开 -600 或更深处的炸药层。
MAX_GAME_SECONDS = 300
UNKNOWN = -3
MINE = -1
SAFE = -2
DONE = 9
DIG_LIMIT = 2048
PHASE_LIMIT = 256


def dynamite_expert():
    deadline = get_time() + MAX_GAME_SECONDS - 5
    set_world_size(32)
    near = []
    for cell in range(1024):
        near.append(neighbors(cell, 32))
    for attempt in range(8):
        if get_time() >= deadline:
            break
        clear()
        move_to(16, 16, 32)
        change_hat(Hats.Explosive_Drill)
        while get_pos_z() > -600 and get_time() < deadline:
            if num_items(Items.Dynamite) < 1 or not dig():
                quick_print("炸药不足或深钻失败。")
                return
        change_hat(Hats.Mining_Hat)
        while get_ground_type() != Grounds.Dynamite and get_pos_z() > -1000:
            if get_time() + get_hardness() / (1.5 ** num_unlocked(Unlocks.Mining)) >= deadline:
                quick_print("5分钟预算内未找到可解地层。")
                return
            if get_hardness() >= 10000000 or not dig():
                return
        if get_ground_type() != Grounds.Dynamite:
            quick_print("-600至-1000内未找到炸药层，换田。")
            continue
        depth = get_pos_z()
        if depth > -600:
            break
        status, number = open_ground(depth, deadline)
        if status == "number":
            status = solve(32, depth, near, number, deadline)
        quick_print("炸药专家盘：", attempt + 1, "深度", depth, "状态", status, "游戏时间", get_time())
        if status == "ended":
            quick_print("已完整揭开-600以下炸药层的全部哑弹。")
            return
    quick_print("5分钟或8盘预算内未完整解盘；已停止并回收子机。")


def solve(size, depth, near, number, deadline):
    known = []
    for cell in range(size * size):
        known.append(UNKNOWN)
    known[(size // 2) * (size + 1)] = number
    groups = min(max_drones(), size)
    for _ in range(PHASE_LIMIT):
        if get_time() >= deadline:
            return "timeout"
        results = dispatch(0, groups, groups, known, near, size, depth, deadline)
        changed = False
        status = "running"
        for state, updates in results:
            if len(updates) > 0:
                changed = True
            if state == "error" or state == "mine" or state == "timeout":
                status = state
            elif state == "ended" and status == "running":
                status = state
            # 状态值按 UNKNOWN、SAFE、MINE、数字、DONE 递增，只保留本盘更强的事实。
            for cell in updates:
                known[cell] = max(known[cell], updates[cell])
        if status != "running" or not changed:
            break
    return status


def work_layout(group, groups, size):
    # owned保留原蛇形顺序，clue_cells只限定可读约束范围，不扩大开挖权。
    columns = min(8, groups)
    rows = groups // columns
    left = (group % columns) * size // columns
    right = (group % columns + 1) * size // columns
    bottom = (group // columns) * size // rows
    top = (group // columns + 1) * size // rows
    owned = []
    for y in range(bottom, top):
        if (y - bottom) % 2 == 0:
            for x in range(left, right):
                owned.append(x + y * size)
        else:
            for x in range(right - 1, left - 1, -1):
                owned.append(x + y * size)
    clue_cells = []
    for y in range(max(0, bottom - 2), min(size, top + 2)):
        for x in range(max(0, left - 2), min(size, right + 2)):
            clue_cells.append(x + y * size)
    return owned, set(owned), clue_cells


# 各层同时派工，容量不足时本机完成未派出的区域。
def dispatch(lo, hi, groups, known, near, size, depth, deadline):
    if hi - lo == 1:
        return [work(lo, groups, known, near, size, depth, deadline)]
    mid = (lo + hi) // 2
    handle = spawn_drone(dispatch, mid, hi, groups, known, near, size, depth, deadline)
    results = dispatch(lo, mid, groups, known, near, size, depth, deadline)
    if handle == None:
        right = dispatch(mid, hi, groups, known, near, size, depth, deadline)
    else:
        right = wait_for(handle)
    for result in right:
        results.append(result)
    return results


# 各区独立推理并连续开安全格；相邻区域只交换公开数字与确定证明。
def work(group, groups, known, near, size, depth, deadline):
    owned, owned_set, clue_cells = work_layout(group, groups, size)
    clues = set()
    for cell in clue_cells:
        if known[cell] >= 0 and known[cell] != DONE:
            clues.add(cell)
    updates = {}
    for step in range(PHASE_LIMIT):
        if get_time() >= deadline:
            return "timeout", updates
        if not propagate(known, clues, near, updates):
            return "error", updates
        targets = []
        for cell in owned:
            if known[cell] == SAFE:
                targets.append(cell)
        if len(targets) == 0:
            found = propagate_differences(known, clues, near, updates)
            if found < 0:
                return "error", updates
            if found > 0:
                continue
            return "running", updates
        while len(targets) > 0:
            cell = targets.pop()
            if not move_to(cell % size, cell // size, size):
                return "error", updates
            status, number = open_ground(depth, deadline)
            if status != "number":
                return status, updates
            known[cell] = number
            updates[cell] = number
            if number == 0:
                known[cell] = DONE
                updates[cell] = DONE
                for other in near[cell]:
                    if known[other] == UNKNOWN:
                        known[other] = SAFE
                        updates[other] = SAFE
                        if other in owned_set:
                            targets.append(other)
            else:
                clues.add(cell)
    return "error", updates


# 事实改变只唤醒相邻数字，已解决约束退出本盘队列。
def propagate(known, active, near, updates):
    pending = []
    queued = set()
    for clue in active:
        pending.append(clue)
        queued.add(clue)
    while len(pending) > 0:
        clue = pending.pop()
        queued.remove(clue)
        if clue not in active:
            continue
        remaining = known[clue]
        unknown = []
        for cell in near[clue]:
            value = known[cell]
            if value == MINE:
                remaining -= 1
            elif value == UNKNOWN:
                unknown.append(cell)
        if remaining < 0 or remaining > len(unknown):
            return False
        if remaining != 0 and remaining != len(unknown):
            continue
        active.remove(clue)
        known[clue] = DONE
        updates[clue] = DONE
        value = MINE
        if remaining == 0:
            value = SAFE
        for cell in unknown:
            known[cell] = value
            updates[cell] = value
            for other in near[cell]:
                if other in active and other not in queued:
                    pending.append(other)
                    queued.add(other)
    return True


# 仅在基本规则停滞时比较相邻公开数字；所有差集事实来自同一盘。
def propagate_differences(known, active, near, updates):
    constraints = {}
    for clue in active:
        remaining = known[clue]
        cells = set()
        for cell in near[clue]:
            if known[cell] == MINE:
                remaining -= 1
            elif known[cell] == UNKNOWN:
                cells.add(cell)
        constraints[clue] = (remaining, cells)
    facts = {}
    for clue in constraints:
        mines_a, cells_a = constraints[clue]
        for other in near[clue]:
            if other <= clue or other not in constraints:
                continue
            mines_b, cells_b = constraints[other]
            only_a = []
            only_b = []
            for cell in cells_a:
                if cell not in cells_b:
                    only_a.append(cell)
            for cell in cells_b:
                if cell not in cells_a:
                    only_b.append(cell)
            difference = mines_a - mines_b
            value_a = UNKNOWN
            value_b = UNKNOWN
            if difference == len(only_a):
                value_a = MINE
                value_b = SAFE
            elif -difference == len(only_b):
                value_a = SAFE
                value_b = MINE
            else:
                continue
            for cell in only_a:
                if cell in facts and facts[cell] != value_a:
                    return -1
                facts[cell] = value_a
            for cell in only_b:
                if cell in facts and facts[cell] != value_b:
                    return -1
                facts[cell] = value_b
    for cell in facts:
        known[cell] = facts[cell]
        updates[cell] = facts[cell]
    return len(facts)


# 只有实际要开格时才清理覆盖层，绝不在煤灰上为了读数再次dig。
def open_ground(depth, deadline):
    for _ in range(DIG_LIMIT):
        if get_time() + get_hardness() / (1.5 ** num_unlocked(Unlocks.Mining)) >= deadline:
            return "timeout", None
        if get_pos_z() <= depth:
            break
        if get_hardness() >= 10000000 or not dig():
            return "error", None
    z = get_pos_z()
    if z > depth:
        return "error", None
    if z == depth:
        if get_time() + get_hardness() / (1.5 ** num_unlocked(Unlocks.Mining)) >= deadline:
            return "timeout", None
        if get_ground_type() != Grounds.Dynamite or not dig():
            return "error", None
    z = get_pos_z()
    if z >= depth:
        return "error", None
    if z < depth - 1:
        return "ended", None
    if get_ground_type() != Grounds.Soot:
        return "error", None
    if get_entity_type() == Entities.Dynamite:
        return "mine", None
    number = measure()
    if number == None:
        return "ended", None
    if number not in range(9):
        return "error", None
    return "number", number


def neighbors(cell, size):
    x = cell % size
    y = cell // size
    result = []
    if y > 0:
        if x > 0:
            result.append(cell - size - 1)
        result.append(cell - size)
        if x + 1 < size:
            result.append(cell - size + 1)
    if x > 0:
        result.append(cell - 1)
    if x + 1 < size:
        result.append(cell + 1)
    if y + 1 < size:
        if x > 0:
            result.append(cell + size - 1)
        result.append(cell + size)
        if x + 1 < size:
            result.append(cell + size + 1)
    return result


def move_to(tx, ty, size):
    dx = (tx - get_pos_x()) % size
    dy = (ty - get_pos_y()) % size
    horizontal = East
    vertical = North
    if dx > size // 2:
        dx = size - dx
        horizontal = West
    if dy > size // 2:
        dy = size - dy
        vertical = South
    for _ in range(dx):
        if not move(horizontal):
            return False
    for _ in range(dy):
        if not move(vertical):
            return False
    return True


if __name__ == "__main__":
    dynamite_expert()
