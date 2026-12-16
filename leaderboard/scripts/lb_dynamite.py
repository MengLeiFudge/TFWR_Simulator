from __builtins__ import *
# 本地模拟随机 12 轮均值：6:43.011（403.011s，SD 10.810s，95% CI ±6.868s，2026-12-16）；32x32，24 个常驻区交接订阅架构。
# 状态 0 未知，1 安全，2 雷，3 已开零或已证内部零，4..11 已开数字。

def lb_dynamite():
    geo = geometry()
    prev = 0
    for cycle in range(180):
        if num_items(Items.Dynamite) >= 10000000:
            return
        start = get_time()
        found = False
        if cycle % 12 and prev and num_items(Items.Dynamite) > 20:
            edge = (prev // 16 + 1) * 16
            for _ in range(36):
                if get_ground_type() == Grounds.Dynamite:
                    found = True
                    break
                if -get_pos_z() + 7 <= edge:
                    use_item(Items.Dynamite)
                elif not dig():
                    break
        if not found:
            clear()
            fly(0, 495)
            for _ in range(25):
                if get_ground_type() == Grounds.Dynamite:
                    found = True
                    break
                if not dig():
                    break
        if not found:
            return
        depth = get_pos_z()
        prev = -depth
        before = num_items(Items.Dynamite)
        dig()
        if measure() != 0:
            prev = 0
            continue
        t = get_time()
        solve_board(geo, depth, before)
        if get_ground_type() == Grounds.Soot and measure() != None:
            dig()


def fly(a, b):
    dx = (b - a) % 32
    dy = (b // 32 - a // 32) % 32
    if dx <= 16:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(32 - dx):
            move(West)
    if dy <= 16:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(32 - dy):
            move(South)


def sector(c):
    x = c % 32
    y = c // 32
    q = 0
    if x >= 16:
        x = 31 - x
        q += 1
    if y >= 16:
        y = 31 - y
        q += 2
    # 每个象限分成两列三行，区面积为 40、48、40。
    if x >= 8 and y >= 11:
        return q
    if x >= 8 and y >= 5:
        return 4 + q
    if x >= 8:
        return 12 + q
    if y >= 11:
        return 8 + q
    if y >= 5:
        return 16 + q
    return 20 + q


def make_rows(y0):
    rows = []
    for y in range(y0, y0 + 2):
        for x in range(32):
            c = x + 32 * y
            ns = []
            for j in range(max(0, y - 1), min(32, y + 2)):
                for i in range(max(0, x - 1), min(32, x + 2)):
                    n = j * 32 + i
                    if n != c:
                        ns.append(n)
            dx = -1
            dy = -32
            if x >= 16:
                dx = 1
            if y >= 16:
                dy = 32
            order = []
            for n in (c + dx, c + dy, c - dx, c - dy):
                if n in ns:
                    order.append(n)
            rows.append((ns, order, sector(c)))
    return rows


def geometry():
    handles = []
    for j in range(16):
        handles.append(spawn_drone(make_rows, 2 * j))
    cells = []
    links = []
    for g in range(24):
        cells.append([])
    near = []
    order = []
    owner = []
    blank = []
    for h in handles:
        for ns, dirs, g in wait_for(h):
            cells[g].append(len(near))
            near.append(ns)
            order.append(dirs)
            owner.append(g)
            blank.append(0)
    jobs = []
    for g in range(24):
        jobs.append(spawn_drone(zone_map, g, cells[g], near, order, owner))
    maps = []
    border_zones = {}
    for h in jobs:
        local, neighbors, border = wait_for(h)
        maps.append(local)
        links.append(neighbors)
        for c in border:
            border_zones[c] = border[c]
    return maps, links, border_zones, owner, blank, near


def dist(a, b):
    return abs(a % 32 - b % 32) + abs(a // 32 - b // 32)


def zone_map(g, cells, near, order, owner):
    # 一圈内的数字可立约束，第二圈只提供格子状态。
    local = set()
    links = set()
    border = {}
    clues = {}
    dirs = {495: []}
    scope = set()
    best = 80
    entry = 495
    for c in cells:
        local.add(c)
        d = dist(495, c)
        if d < best:
            entry = c
            best = d
        steps = []
        for n in order[c]:
            if owner[n] == g:
                steps.append(n)
        dirs[c] = steps
        clues[c] = near[c]
        other = set()
        for n in near[c]:
            k = owner[n]
            if k != g:
                other.add(k)
                links.add(k)
                clues[n] = near[n]
        if other:
            border[c] = other
    for c in clues:
        scope.add(c)
        for n in clues[c]:
            scope.add(n)
    rim = set()
    for c in border:
        rim.add(c)
    return (local, clues, dirs, scope, rim, entry), links, border


def add_clue(c, state, near, live, watch, todo):
    left = state[c] - 3
    unknown = {}
    for n in near[c]:
        k = state[n]
        if not k:
            unknown[n] = 1
        elif k == 2:
            left -= 1
    if not unknown:
        return
    if not left:
        todo.append((unknown, 1))
    elif left == len(unknown):
        todo.append((unknown, 2))
    else:
        live[c] = (unknown, left)
        for n in unknown:
            if n in watch:
                watch[n].append(c)
            else:
                watch[n] = [c]


def resolve(n, value, live, watch, todo):
    # 仅更新仍在等待 n 的约束。每个未知格只在首次确定时通知一次。
    if n not in watch:
        return
    for c in watch.pop(n):
        if c in live:
            u, left = live[c]
            u.pop(n)
            if value == 2:
                left -= 1
            if not left:
                live.pop(c)
                todo.append((u, 1))
            elif left == len(u):
                live.pop(c)
                todo.append((u, 2))
            elif value == 2:
                live[c] = (u, left)


def infer(todo, state, local, targets, delta, live, watch):
    outgoing = False
    mines = 0
    while todo:
        group, v = todo.pop()
        for n in group:
            if not state[n]:
                state[n] = v
                delta[n] = v
                if n in local:
                    if v == 1:
                        targets.append(n)
                    else:
                        mines += 1
                else:
                    outgoing = True
                resolve(n, v, live, watch, todo)
    return outgoing, mines


def difference(live, near, todo):
    for c in live:
        a, ra = live[c]
        for b in near[c]:
            if b <= c or b not in live:
                continue
            v, rv = live[b]
            ca = []
            cb = []
            for n in a:
                if n not in v:
                    ca.append(n)
            for n in v:
                if n not in a:
                    cb.append(n)
            if not ca and not cb:
                continue
            if ra - rv == len(ca):
                todo.append((ca, 2))
                todo.append((cb, 1))
                return True
            if rv - ra == len(cb):
                todo.append((cb, 2))
                todo.append((ca, 1))
                return True
    return False


def start_zone(g, zone, depth, snapshot, feeds, first, deadline):
    local, near, dirs, scope, rim, entry = zone
    state = {}
    targets = []
    todo = []
    watch = {}
    live = {}
    for c in scope:
        state[c] = snapshot[c]
    rem_loc = len(local)
    if not first or g < 4:
        for c in local:
            if state[c] == 1:
                targets.append(c)
            elif state[c] >= 2:
                rem_loc -= 1
    if not rem_loc:
        return {}, None, 0
    pos = 495
    if first and g >= 4:
        pos = entry
        fly(495, pos)
    if not first:
        for c in near:
            if state[c] >= 4:
                add_clue(c, state, near, live, watch, todo)
    return run_zone(zone, depth, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, False)


def run_zone(zone, depth, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, started):
    local, near, dirs, scope, rim, entry = zone
    delta = {}
    count = 0
    skipped = 0
    signal = False
    while True:
        if todo:
            outgoing, mines = infer(todo, state, local, targets, delta, live, watch)
            rem_loc -= mines
            if outgoing:
                signal = True
        if not rem_loc:
            return delta, None, skipped
        c = -1
        for n in dirs[pos]:
            if state[n] == 1:
                c = n
                break
        if c < 0:
            best = 80
            i = 0
            while i < len(targets):
                n = targets[i]
                if state[n] != 1:
                    targets[i] = targets[len(targets) - 1]
                    targets.pop()
                    continue
                d = dist(pos, n)
                if d < best:
                    c = n
                    best = d
                i += 1
        if c < 0:
            if difference(live, near, todo):
                continue
            if not feeds:
                return delta, None, skipped
            if started:
                deadline = get_time() + 0.8
            elif get_time() >= deadline:
                return delta, None, skipped
        # 后继保留是否已开工，避免每次交棒重新等待首波。
        if delta and (c < 0 or (signal and count >= 5)):
            h = spawn_drone(run_zone, zone, depth, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, started)
            if h != None:
                return delta, h, skipped
            count = 0
        if c < 0:
            received = False
            nf = len(feeds)
            while not received and nf and get_time() < deadline:
                i = 0
                while i < nf:
                    h = feeds[i]
                    if not has_finished(h):
                        i += 1
                        continue
                    packet, nxt, ignored = wait_for(h)
                    if nxt == None:
                        nf -= 1
                        feeds[i] = feeds[nf]
                        feeds.pop()
                    else:
                        feeds[i] = nxt
                    for n in packet:
                        if n in state:
                            v = packet[n]
                            old = state[n]
                            if v > old:
                                received = True
                                state[n] = v
                                if not old:
                                    resolve(n, v, live, watch, todo)
                                if n in local:
                                    if v == 1:
                                        targets.append(n)
                                    elif old < 2:
                                        rem_loc -= 1
                                        if not rem_loc:
                                            return delta, None, skipped
                                if v >= 4 and n in near:
                                    add_clue(n, state, near, live, watch, todo)
                if not received and nf:
                    # 每次扫完所有订阅再退避，避免按句柄逐一延迟。
                    for pause in range(12):
                        pass
                        pass
                        pass
                        pass
                        pass
                        pass
            if not received:
                return delta, None, skipped
            continue
        rem_loc -= 1
        need = False
        for n in near[c]:
            k = state[n]
            if not k or k == 2:
                need = True
                break
        if not need:
            state[c] = 3
            delta[c] = 3
            skipped += 1
            continue
        fly(pos, c)
        pos = c
        if get_pos_z() - depth > 30:
            state[c] = 3
            continue
        while get_pos_z() > depth:
            if not dig():
                return delta, None, skipped
        if get_pos_z() == depth and get_ground_type() == Grounds.Dynamite:
            dig()
        number = measure()
        if number == None:
            return delta, None, skipped
        state[c] = 3 + number
        delta[c] = 3 + number
        count += 1
        started = True
        if c in rim:
            signal = True
        if number:
            add_clue(c, state, near, live, watch, todo)
        else:
            todo.append((near[c], 1))


def finish_pockets(state, maps, owner, near, remaining, dirty):
    # 仅在所有句柄回收后检查未决格。跨区、相隔两格的线索也能共享未知格。
    missing = set()
    clues = set()
    for g in range(24):
        if remaining[g]:
            local, ns, dirs, scope, rim, entry = maps[g]
            for c in local:
                if state[c] < 2:
                    missing.add(c)
                    if not state[c]:
                        for b in near[c]:
                            if state[b] >= 4:
                                clues.add(b)
    if not missing:
        return 0
    live = {}
    watch = {}
    todo = []
    for c in clues:
        add_clue(c, state, near, live, watch, todo)
    pairs = {}
    for c in live:
        partners = set()
        u, left = live[c]
        for n in u:
            for b in watch[n]:
                if b > c:
                    partners.add(b)
        pairs[c] = partners
    targets = []
    delta = {}
    for step in range(12):
        if todo:
            infer(todo, state, missing, targets, delta, live, watch)
        if not difference(live, pairs, todo):
            break
    if todo:
        infer(todo, state, missing, targets, delta, live, watch)
    for c in delta:
        if state[c] == 2:
            remaining[owner[c]] -= 1
    for c in targets:
        dirty.add(owner[c])
    return len(targets)


def solve_board(geo, depth, before):
    maps, links, border_zones, owner, blank, all_near = geo
    state = list(blank)
    state[495] = 3
    for n in all_near[495]:
        state[n] = 1
    handles = []
    active = []
    remaining = []
    dirty = set()
    deadline = get_time() + 4.5
    for g in range(24):
        local, near, dirs, scope, rim, entry = maps[g]
        remaining.append(len(local))
        feeds = []
        for k in links[g]:
            if k < g:
                feeds.append(handles[k])
        h = spawn_drone(start_zone, g, maps[g], depth, state, feeds, True, deadline)
        while h == None:
            h = spawn_drone(start_zone, g, maps[g], depth, state, feeds, True, deadline)
        handles.append(h)
        active.append(g)
    remaining[0] -= 1
    skipped = 0
    repairs = 0
    endgame = -1
    for turn in range(4000):
        i = 0
        changed = False
        nr = len(active)
        while i < nr:
            g = active[i]
            h = handles[g]
            if not has_finished(h):
                i += 1
                continue
            changed = True
            delta, nxt, skip = wait_for(h)
            skipped += skip
            handles[g] = nxt
            if nxt == None:
                nr -= 1
                active[i] = active[nr]
                active.pop()
            else:
                i += 1
            for c in delta:
                v = delta[c]
                old = state[c]
                if old < v:
                    state[c] = v
                    k = owner[c]
                    if v >= 2 and old < 2:
                        remaining[k] -= 1
                    if k != g:
                        dirty.add(k)
                    if v != 3 and c in border_zones:
                        for k in border_zones[c]:
                            if k != g:
                                dirty.add(k)
        if not changed and active:
            for pause in range(16):
                pass
                pass
                pass
                pass
            continue
        if (num_items(Items.Dynamite) - before) // 16 + skipped >= 886:
            break
        ready = []
        for g in dirty:
            if handles[g] == None:
                ready.append(g)
        for g in ready:
            dirty.remove(g)
            if not remaining[g]:
                continue
            feeds = []
            for k in links[g]:
                if handles[k] != None:
                    feeds.append(handles[k])
            h = spawn_drone(start_zone, g, maps[g], depth, state, feeds, False, get_time() + 0.8)
            if h != None:
                handles[g] = h
                active.append(g)
                repairs += 1
            else:
                dirty.add(g)
                break
        if not active:
            if endgame < 0:
                endgame = finish_pockets(state, maps, owner, all_near, remaining, dirty)
                if endgame:
                    continue
            break
    for g in active:
        h = handles[g]
        while h != None:
            packet, h, ignored = wait_for(h)


if __name__ == "__main__":
    lb_dynamite()
