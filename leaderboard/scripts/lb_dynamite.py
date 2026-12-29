from __builtins__ import *
# 完整轮时间：4:34.684（2026-12-29 v15，Rust 随机 20/20 轮均值 274.684s SD 10.784s，固定 40 种子 39/40 胜均省 -11.197s，C# seed 1 272.855s 零错误）
# v15：内联 infer/apply_packet 推理、优先收包与边界直读、2 步内联移动、快速建图与稀疏中继（len>=10/14）+ 提早外区预派（nr<30, dug>=6）。
# 状态 0 未知，1 安全，2 雷，3 已开零或已证内部零，4..11 已开数字。


def lb_dynamite():
    geo = geometry()
    template = spawn_drone(board_template, geo[0], geo[2])
    prev = 0
    force_no_probe = False
    for cycle in range(180):
        if num_items(Items.Dynamite) >= 10000000:
            return
        found = False
        prev_before = prev
        if not cycle:
            prev_before = 0
            force_no_probe = False
            found = descend_rock()
        else:
            if cycle % 18 and prev and num_items(Items.Dynamite) > 20:
                edge = (prev // 16 + 1) * 16
                for _ in range(12):
                    if get_ground_type() == Grounds.Dynamite:
                        found = True
                        break
                    if -get_pos_z() + 4 <= edge:
                        use_item(Items.Dynamite)
                    else:
                        break
                if not found:
                    found = descend_rock()
            if not found:
                clear()
                prev_before = 0
                force_no_probe = False
                fly(0, 495)
                found = descend_rock()
        if not found:
            return
        depth = get_pos_z()
        prev = -depth
        if force_no_probe:
            safe_probe = False
            force_no_probe = False
        else:
            safe_probe = (not prev_before) or (prev - prev_before >= 8)
        before = num_items(Items.Dynamite)
        dig()
        if measure():
            prev = 0
            continue
        hit_mine = solve_board(geo, depth, before, safe_probe, template)
        if hit_mine:
            force_no_probe = True
        if num_items(Items.Dynamite) >= 10000000:
            return
        if get_ground_type() == Grounds.Soot and measure() != None:
            if spawn_drone(jh_dig) != None:
                for _ in range(30):
                    if get_ground_type() != Grounds.Soot:
                        break
            else:
                dig()


def jh_dig():
    dig()


def jh_leaf(target_z):
    while True:
        z = get_pos_z()
        if z <= target_z:
            if z == target_z:
                g = get_ground_type()
                if g != Grounds.Dynamite and g != Grounds.Soot:
                    dig()
            return
        g = get_ground_type()
        if g == Grounds.Dynamite or g == Grounds.Soot:
            return


def jh_tree(z0, lo, hi):
    while hi - lo > 1:
        if get_ground_type() == Grounds.Dynamite:
            return
        mid = (lo + hi) // 2
        h = spawn_drone(jh_tree, z0, mid, hi)
        if h == None:
            return
        hi = mid
    jh_leaf(z0 - lo)


def descend_rock():
    for _ in range(3):
        if get_ground_type() == Grounds.Dynamite:
            return True
        z0 = get_pos_z()
        spawn_drone(jh_tree, z0, 7, 15)
        if get_ground_type() == Grounds.Dynamite:
            return True
        spawn_drone(jh_tree, z0, 3, 7)
        if get_ground_type() == Grounds.Dynamite:
            return True
        spawn_drone(jh_tree, z0, 1, 3)
        if get_ground_type() == Grounds.Dynamite:
            return True
        spawn_drone(jh_leaf, z0)
        stop_z = z0 - 15
        last_z = z0
        stale = 0
        for _ in range(300):
            g = get_ground_type()
            if g == Grounds.Dynamite:
                return True
            z = get_pos_z()
            if z <= stop_z:
                break
            if z < last_z:
                last_z = z
                stale = 0
            else:
                stale += 1
                if stale >= 35:
                    break
        if get_ground_type() == Grounds.Dynamite:
            return True
    for _ in range(25):
        if get_ground_type() == Grounds.Dynamite:
            return True
        if not dig():
            return False
    return get_ground_type() == Grounds.Dynamite


def probe_safe_here(depth, x, y):
    if get_pos_z() != depth:
        return False
    if get_ground_type() != Grounds.Dynamite:
        return False
    if x > 0 and get_pos_z(West) < depth:
        return False
    if x < 31 and get_pos_z(East) < depth:
        return False
    if y > 0 and get_pos_z(South) < depth:
        return False
    if y < 31 and get_pos_z(North) < depth:
        return False
    return True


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


BAND = (0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5)
SECTORS = (
    (32, 32, 32, 32, 32, 32, 24, 24, 24, 24, 24, 24, 16, 16, 16, 16, 17, 17, 17, 17, 25, 25, 25, 25, 25, 25, 33, 33, 33, 33, 33, 33),
    (28, 28, 28, 28, 28, 28, 12, 12, 12, 12, 12, 12, 4, 4, 4, 4, 5, 5, 5, 5, 13, 13, 13, 13, 13, 13, 29, 29, 29, 29, 29, 29),
    (20, 20, 20, 20, 20, 20, 8, 8, 8, 8, 8, 8, 0, 0, 0, 0, 1, 1, 1, 1, 9, 9, 9, 9, 9, 9, 21, 21, 21, 21, 21, 21),
    (22, 22, 22, 22, 22, 22, 10, 10, 10, 10, 10, 10, 2, 2, 2, 2, 3, 3, 3, 3, 11, 11, 11, 11, 11, 11, 23, 23, 23, 23, 23, 23),
    (30, 30, 30, 30, 30, 30, 14, 14, 14, 14, 14, 14, 6, 6, 6, 6, 7, 7, 7, 7, 15, 15, 15, 15, 15, 15, 31, 31, 31, 31, 31, 31),
    (34, 34, 34, 34, 34, 34, 26, 26, 26, 26, 26, 26, 18, 18, 18, 18, 19, 19, 19, 19, 27, 27, 27, 27, 27, 27, 35, 35, 35, 35, 35, 35),
)


def sector(c):
    return SECTORS[BAND[c // 32]][c % 32]


RINGS = (0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4)


def ring_of(g):
    return RINGS[g]


def cell_near(c):
    x = c % 32
    y = c // 32
    if x and x < 31 and y and y < 31:
        return (c - 33, c - 32, c - 31, c - 1, c + 1, c + 31, c + 32, c + 33)
    ns = []
    y0 = y - 1
    if y0 < 0:
        y0 = 0
    y1 = y + 2
    if y1 > 32:
        y1 = 32
    x0 = x - 1
    if x0 < 0:
        x0 = 0
    x1 = x + 2
    if x1 > 32:
        x1 = 32
    for j in range(y0, y1):
        row = j * 32
        for i in range(x0, x1):
            n = row + i
            if n != c:
                ns.append(n)
    return ns


def zone_bounds(g):
    q = g % 4
    t = g // 4
    if t == 0:
        u0, u1, v0, v1 = 0, 4, 0, 4
    elif t == 1:
        u0, u1, v0, v1 = 0, 4, 4, 10
    elif t == 2:
        u0, u1, v0, v1 = 4, 10, 0, 4
    elif t == 3:
        u0, u1, v0, v1 = 4, 10, 4, 10
    elif t == 4:
        u0, u1, v0, v1 = 0, 4, 10, 16
    elif t == 5:
        u0, u1, v0, v1 = 10, 16, 0, 4
    elif t == 6:
        u0, u1, v0, v1 = 4, 10, 10, 16
    elif t == 7:
        u0, u1, v0, v1 = 10, 16, 4, 10
    else:
        u0, u1, v0, v1 = 10, 16, 10, 16
    if not (q % 2):
        x0 = 16 - u1
        x1 = 16 - u0
    else:
        x0 = 16 + u0
        x1 = 16 + u1
    if q < 2:
        y0 = 16 - v1
        y1 = 16 - v0
    else:
        y0 = 16 + v0
        y1 = 16 + v1
    return x0, x1, y0, y1


def zone_map_direct(g):
    x0, x1, y0, y1 = zone_bounds(g)
    q = g % 4
    local = set()
    cells = []
    for y in range(y0, y1):
        row = y * 32
        for x in range(x0, x1):
            c = row + x
            cells.append(c)
            local.add(c)
    # Analytical entry (closest corner to (15,15))
    if not (q % 2):
        ex = x1 - 1
        dx_out = -1
    else:
        ex = x0
        dx_out = 1
    if q < 2:
        ey = y1 - 1
        dy_out = -1
    else:
        ey = y0
        dy_out = 1
    entry = ey * 32 + ex
    my_ring = RINGS[g]
    links = set()
    rim = set()
    out_rim = set()
    strict_int = set()
    clues = {}
    dirs = {495: []}
    ext_dir = {}
    pub_set = set()
    for c in cells:
        cx = c % 32
        cy = c // 32
        steps = []
        nx = cx + dx_out
        if nx >= x0 and nx < x1:
            steps.append(c + dx_out)
        ny = cy + dy_out
        if ny >= y0 and ny < y1:
            steps.append(c + dy_out * 32)
        nx2 = cx - dx_out
        if nx2 >= x0 and nx2 < x1:
            steps.append(c - dx_out)
        ny2 = cy - dy_out
        if ny2 >= y0 and ny2 < y1:
            steps.append(c - dy_out * 32)
        dirs[c] = steps
        nc = cell_near(c)
        clues[c] = nc
        on_b = (cx == x0 and x0 > 0) or (cx == x1 - 1 and x1 < 32) or (cy == y0 and y0 > 0) or (cy == y1 - 1 and y1 < 32)
        if on_b:
            rim.add(c)
            pub_set.add(c)
            el = []
            if cx == x0 and cx > 0:
                el.append((West, c - 1))
            if cx == x1 - 1 and cx < 31:
                el.append((East, c + 1))
            if cy == y0 and cy > 0:
                el.append((South, c - 32))
            if cy == y1 - 1 and cy < 31:
                el.append((North, c + 32))
            if el:
                ext_dir[c] = el
            is_out = False
            for n in nc:
                if n not in local:
                    k = sector(n)
                    links.add(k)
                    if n not in clues:
                        clues[n] = cell_near(n)
                    if RINGS[k] > my_ring:
                        is_out = True
                else:
                    pub_set.add(n)
            if is_out:
                out_rim.add(c)
        else:
            strict_int.add(c)
    init_state = {}
    for c in clues:
        init_state[c] = 0
        for n in clues[c]:
            init_state[n] = 0
    scope = init_state
    if 495 in init_state:
        init_state[495] = 3
    if g < 4:
        for n in cell_near(495):
            if n in init_state:
                init_state[n] = 1
    init_targets = []
    init_rem = len(local)
    if g < 4:
        for c in local:
            if init_state[c] == 1:
                init_targets.append(c)
            elif init_state[c] >= 2:
                init_rem -= 1
    link_list = []
    for k in links:
        link_list.append(k)
    # Exact O(1) probes matching v11's dist>=2 closest-to-495 (includes diagonal strict_int probe!)
    probes = []
    if g >= 4:
        # Row-major ties at distance two choose the negative-y or horizontal step first.
        if dy_out < 0:
            chosen = [entry, entry - 64]
        else:
            chosen = [entry, entry + 2 * dx_out]
        if g >= 12:
            chosen.append(entry + dx_out + 32 * dy_out)
        for p in chosen:
            px = p % 32
            py = p // 32
            extra = []
            if px > 0 and (p - 1) in strict_int:
                extra.append((West, p - 1))
            if px < 31 and (p + 1) in strict_int:
                extra.append((East, p + 1))
            if py > 0 and (p - 32) in strict_int:
                extra.append((South, p - 32))
            if py < 31 and (p + 32) in strict_int:
                extra.append((North, p + 32))
            probes.append((p, extra))
    edge_cands = []
    if not x0 or x1 == 32:
        ex_b = 0
        if x1 == 32:
            ex_b = 31
        for y in range(y0 + 1, y1, 3):
            if y < 31:
                edge_cands.append(y * 32 + ex_b)
    if not y0 or y1 == 32:
        ey_b = 0
        if y1 == 32:
            ey_b = 31
        for x in range(x0 + 1, x1, 3):
            if x < 31:
                c = ey_b * 32 + x
                if c not in edge_cands:
                    edge_cands.append(c)
    if not edge_cands:
        mx = (x0 + x1) // 2
        my = (y0 + y1) // 2
        edge_cands.append(my * 32 + mx)
        edge_cands.append(entry)
    if g < 4:
        wait_s = 0.45
        fast_k = 4
    elif g < 16:
        wait_s = 1.40
        fast_k = 4
    elif g < 32:
        wait_s = 2.80
        fast_k = 5
    else:
        wait_s = 3.50
        fast_k = 6
    zone = (local, clues, dirs, rim, out_rim, pub_set, entry, probes, init_state, init_targets, init_rem, wait_s, fast_k, ext_dir)
    return zone, link_list, scope, edge_cands


def zone_map_direct_pair(g1, g2):
    return zone_map_direct(g1), zone_map_direct(g2)


def spawn_geo_batch(gs):
    hs = []
    for item in gs:
        if len(item) == 2:
            hs.append(spawn_drone(zone_map_direct_pair, item[0], item[1]))
        else:
            hs.append(spawn_drone(zone_map_direct, item[0]))
    return hs


def geometry():
    # 3 helpers spawn 8 tiny pairs (<=48 cells) + 20 singles (<=36 cells) = 28 workers (+3 helpers = 31 <= 31)!
    # Host runs ONLY 3 spawns (0.10s) then IMMEDIATELY overlaps fly(0, 495) (0.99s)!
    b0 = spawn_drone(spawn_geo_batch, [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (16, 17), (18, 19)])
    b1 = spawn_drone(spawn_geo_batch, [(12,), (13,), (14,), (15,), (20,), (21,), (22,), (23,), (24,), (25,)])
    b2 = spawn_drone(spawn_geo_batch, [(26,), (27,), (28,), (29,), (30,), (31,), (32,), (33,), (34,), (35,)])
    fly(0, 495)
    b0_hs = wait_for(b0)
    b1_hs = wait_for(b1)
    b2_hs = wait_for(b2)
    maps = []
    links = []
    scopes = []
    edges = []
    for _ in range(36):
        maps.append(None)
        links.append(None)
        scopes.append(None)
        edges.append(None)
    p_gs = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (16, 17), (18, 19)]
    for idx in range(8):
        g1, g2 = p_gs[idx]
        h = b0_hs[idx]
        if h != None:
            r1, r2 = wait_for(h)
        else:
            r1, r2 = zone_map_direct_pair(g1, g2)
        maps[g1], links[g1], scopes[g1], edges[g1] = r1
        maps[g2], links[g2], scopes[g2], edges[g2] = r2
    s1_gs = [12, 13, 14, 15, 20, 21, 22, 23, 24, 25]
    for idx in range(10):
        g = s1_gs[idx]
        h = b1_hs[idx]
        if h != None:
            r = wait_for(h)
        else:
            r = zone_map_direct(g)
        maps[g], links[g], scopes[g], edges[g] = r
    s2_gs = [26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
    for idx in range(10):
        g = s2_gs[idx]
        h = b2_hs[idx]
        if h != None:
            r = wait_for(h)
        else:
            r = zone_map_direct(g)
        maps[g], links[g], scopes[g], edges[g] = r
    r2maps = []
    for q in range(4):
        r2maps.append((maps[12 + q], maps[16 + q], maps[20 + q], maps[24 + q]))
    return maps, r2maps, links, scopes, edges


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


def infer(todo, state, local, rim, pub_set, targets, pub, live, watch):
    outgoing = False
    sig = False
    mines = 0
    chg = False
    while todo:
        group, v = todo.pop()
        for n in group:
            if not state[n]:
                chg = True
                state[n] = v
                if n in local:
                    if v == 1:
                        targets.append(n)
                        if n in rim:
                            pub[n] = 1
                    else:
                        mines += 1
                        if n in pub_set:
                            pub[n] = 2
                            if n in rim:
                                sig = True
                else:
                    pub[n] = v
                    outgoing = True
                if n in watch:
                    for c in watch.pop(n):
                        if c in live:
                            u, left = live[c]
                            u.pop(n)
                            if v == 2:
                                left -= 1
                            if not left:
                                live.pop(c)
                                todo.append((u, 1))
                            elif left == len(u):
                                live.pop(c)
                                todo.append((u, 2))
                            elif v == 2:
                                live[c] = (u, left)
    return outgoing, sig, mines, chg


def difference(live, watch, todo):
    for c in live:
        a, ra = live[c]
        la = len(a)
        seen = set()
        for n in a:
            for b in watch[n]:
                if b > c:
                    if b not in seen:
                        if b in live:
                            seen.add(b)
                            v, rv = live[b]
                            lv = len(v)
                            if ra > rv:
                                diff = ra - rv
                                if la - lv > diff:
                                    continue
                                ca = []
                                ok = True
                                for x in a:
                                    if x not in v:
                                        ca.append(x)
                                        if len(ca) > diff:
                                            ok = False
                                            break
                                if ok and len(ca) == diff:
                                    cb = []
                                    for x in v:
                                        if x not in a:
                                            cb.append(x)
                                    todo.append((ca, 2))
                                    todo.append((cb, 1))
                                    return True
                            elif rv > ra:
                                diff = rv - ra
                                if lv - la > diff:
                                    continue
                                cb = []
                                ok = True
                                for x in v:
                                    if x not in a:
                                        cb.append(x)
                                        if len(cb) > diff:
                                            ok = False
                                            break
                                if ok and len(cb) == diff:
                                    ca = []
                                    for x in a:
                                        if x not in v:
                                            ca.append(x)
                                    todo.append((cb, 2))
                                    todo.append((ca, 1))
                                    return True
                            else:
                                if la == lv:
                                    continue
                                if la < lv:
                                    sub = True
                                    for x in a:
                                        if x not in v:
                                            sub = False
                                            break
                                    if sub:
                                        cb = []
                                        for x in v:
                                            if x not in a:
                                                cb.append(x)
                                        todo.append((cb, 1))
                                        return True
                                else:
                                    sub = True
                                    for x in v:
                                        if x not in a:
                                            sub = False
                                            break
                                    if sub:
                                        ca = []
                                        for x in a:
                                            if x not in v:
                                                ca.append(x)
                                        todo.append((ca, 1))
                                        return True
    return False


def apply_packet(packet, state, local, near, targets, live, watch, todo, rem_loc):
    received = False
    for n in packet:
        if n in state:
            v = packet[n]
            old = state[n]
            if v > old:
                received = True
                state[n] = v
                if not old:
                    if n in watch:
                        for c in watch.pop(n):
                            if c in live:
                                u, left = live[c]
                                u.pop(n)
                                if v == 2:
                                    left -= 1
                                if not left:
                                    live.pop(c)
                                    todo.append((u, 1))
                                elif left == len(u):
                                    live.pop(c)
                                    todo.append((u, 2))
                                elif v == 2:
                                    live[c] = (u, left)
                if n in local:
                    if v == 1:
                        targets.append(n)
                    elif old < 2:
                        rem_loc -= 1
                if v >= 4:
                    if n in near:
                        add_clue(n, state, near, live, watch, todo)
    return received, rem_loc


def read_ext_at(pos, ext_dir, depth, state, near, live, watch, todo):
    got = False
    if pos in ext_dir:
        for edir, enb in ext_dir[pos]:
            if state[enb] < 3:
                if get_pos_z(edir) == depth - 1:
                    em = measure(edir)
                    if em != None:
                        ev = 3 + em
                        old_e = state[enb]
                        state[enb] = ev
                        got = True
                        if not old_e:
                            if enb in watch:
                                resolve(enb, ev, live, watch, todo)
                        if em:
                            add_clue(enb, state, near, live, watch, todo)
                        else:
                            todo.append((near[enb], 1))
    return got


def start_zone(g, zone, depth, cutoff, safe_probe, feeds, deadline, has_all):
    local, near, dirs, rim, out_rim, pub_set, entry, probes, state, targets, rem_loc, wait_s, fast_k, ext_dir = zone
    pos = 495
    last_extra = []
    todo = []
    live = {}
    watch = {}
    if g >= 4:
        if safe_probe and probes:
            for p, extra in probes:
                fly(pos, p)
                pos = p
                last_extra = extra
                hit = False
                if probe_safe_here(depth, p % 32, p // 32):
                    state[p] = 1
                    targets.append(p)
                    hit = True
                for d_dir, nb in extra:
                    if get_pos_z(d_dir) == depth:
                        if not state[nb]:
                            state[nb] = 1
                            targets.append(nb)
                            hit = True
                if read_ext_at(p, ext_dir, depth, state, near, live, watch, todo):
                    if todo:
                        hit = True
                if hit:
                    break
        else:
            pos = entry
            fly(495, pos)
            read_ext_at(pos, ext_dir, depth, state, near, live, watch, todo)
    return run_zone(zone, depth, cutoff, safe_probe, last_extra, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, False, has_all, False, g >= 32)


def launch_deferred(g, zone, depth, cutoff, safe_probe, catchup, feeds, deadline, has_all):
    local, near, dirs, rim, out_rim, pub_set, entry, probes, state, targets, rem_loc, wait_s, fast_k, ext_dir = zone
    todo = []
    live = {}
    watch = {}
    for packet in catchup:
        rec, rem_loc = apply_packet(packet, state, local, near, targets, live, watch, todo, rem_loc)
        if not rem_loc:
            return {}, None, 0, 0, None
    pos = 495
    last_extra = []
    if not targets:
        if safe_probe and probes:
            for p, extra in probes:
                fly(pos, p)
                pos = p
                last_extra = extra
                hit = False
                if not state[p] and probe_safe_here(depth, p % 32, p // 32):
                    state[p] = 1
                    targets.append(p)
                    resolve(p, 1, live, watch, todo)
                    hit = True
                for d_dir, nb in extra:
                    if not state[nb] and get_pos_z(d_dir) == depth:
                        state[nb] = 1
                        targets.append(nb)
                        resolve(nb, 1, live, watch, todo)
                        hit = True
                if read_ext_at(p, ext_dir, depth, state, near, live, watch, todo):
                    if todo:
                        hit = True
                if hit:
                    break
        else:
            pos = entry
            fly(495, pos)
            read_ext_at(pos, ext_dir, depth, state, near, live, watch, todo)
    return run_zone(zone, depth, cutoff, safe_probe, last_extra, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, False, has_all, False, g >= 32)


def resume_zone(zone, depth, cutoff, safe_probe, saved, catchup, feeds, deadline):
    local, near, dirs, rim, out_rim, pub_set, entry, probes, _, _, _, wait_s, fast_k, ext_dir = zone
    state, targets, todo, live, watch, rem_loc, started = saved
    for packet in catchup:
        rec, rem_loc = apply_packet(packet, state, local, near, targets, live, watch, todo, rem_loc)
        if not rem_loc:
            return {}, None, 0, 0, None
    return run_zone(zone, depth, cutoff, safe_probe, [], state, feeds, 495, targets, todo, live, watch, deadline, rem_loc, started, True, True, True)


def run_zone(zone, depth, cutoff, safe_probe, last_extra, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, started, has_all, sent_out, sent_outer):
    local, near, dirs, rim, out_rim, pub_set, entry, probes, _, _, _, wait_s, fast_k, ext_dir = zone
    pub = {}
    count = 0
    skipped = 0
    signal = False
    fast_sig = False
    just_outer = False
    diff_ok = True
    while True:
        if todo:
            outgoing, sig, mines, chg = infer(todo, state, local, rim, pub_set, targets, pub, live, watch)
            if chg:
                diff_ok = True
            rem_loc -= mines
            if outgoing:
                fast_sig = True
                signal = True
            elif sig:
                signal = True
        if not rem_loc:
            return pub, None, skipped, 0, None
        c = -1
        for n in dirs[pos]:
            if state[n] == 1:
                c = n
                break
        if c < 0:
            px = pos % 32
            py = pos // 32
            best = 80
            i = 0
            nt = len(targets)
            while i < nt:
                n = targets[i]
                if state[n] != 1:
                    nt -= 1
                    targets[i] = targets[nt]
                    targets.pop()
                    continue
                d = abs(n % 32 - px) + abs(n // 32 - py)
                if d < best:
                    c = n
                    best = d
                    if d <= 2:
                        if sent_outer or n in out_rim:
                            break
                elif d == best and not sent_outer and n in out_rim:
                    c = n
                    if d <= 2:
                        break
                i += 1
        if c < 0:
            if pos in ext_dir:
                if read_ext_at(pos, ext_dir, depth, state, near, live, watch, todo):
                    diff_ok = True
                    continue
            if feeds:
                nf_q = len(feeds)
                iq = 0
                got_q = False
                while iq < nf_q:
                    if not has_finished(feeds[iq]):
                        iq += 1
                        continue
                    pkt_q, nxt_q, ign1, ign2, ign3 = wait_for(feeds[iq])
                    if nxt_q == None:
                        nf_q -= 1
                        feeds[iq] = feeds[nf_q]
                        feeds.pop()
                    else:
                        feeds[iq] = nxt_q
                    if pkt_q:
                        rec_q, rem_loc = apply_packet(pkt_q, state, local, near, targets, live, watch, todo, rem_loc)
                        if rec_q:
                            got_q = True
                        if not rem_loc:
                            return pub, None, skipped, 0, None
                if got_q:
                    diff_ok = True
                    continue
            if diff_ok:
                if difference(live, watch, todo):
                    diff_ok = False
                    if num_items(Items.Dynamite) >= cutoff:
                        return pub, None, skipped, 0, None
                    continue
            if num_items(Items.Dynamite) >= cutoff:
                return pub, None, skipped, 0, None
            if not feeds:
                if pos in ext_dir:
                    if read_ext_at(pos, ext_dir, depth, state, near, live, watch, todo):
                        diff_ok = True
                        continue
                return pub, None, skipped, -rem_loc, (state, targets, todo, live, watch, rem_loc, started)
            if started:
                if has_all:
                    nd = get_time() + 3.50
                else:
                    nd = get_time() + wait_s
                if nd > deadline:
                    deadline = nd
            elif get_time() >= deadline:
                return pub, None, skipped, rem_loc, (state, targets, todo, live, watch, rem_loc, started)
        if pub:
            do_hand = False
            if c < 0:
                do_hand = True
            elif just_outer:
                do_hand = True
                sent_outer = True
                sent_out = True
            elif fast_sig:
                if not sent_out or len(pub) >= 10:
                    do_hand = True
                    sent_out = True
            elif signal:
                if len(pub) >= 14:
                    do_hand = True
            if do_hand:
                h = spawn_drone(run_zone, zone, depth, cutoff, safe_probe, last_extra, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, started, has_all, sent_out, sent_outer)
                if h != None:
                    return pub, h, skipped, 0, None
                count = 0
                just_outer = False
        if c < 0:
            received = False
            nf = len(feeds)
            chk = 0
            can_reprobe = safe_probe and not started and pos in local
            while not received and nf and get_time() < deadline:
                if read_ext_at(pos, ext_dir, depth, state, near, live, watch, todo):
                    received = True
                    break
                if chk >= 3:
                    chk = 0
                    if num_items(Items.Dynamite) >= cutoff:
                        return pub, None, skipped, 0, None
                    if can_reprobe:
                        if not state[pos] and probe_safe_here(depth, pos % 32, pos // 32):
                            state[pos] = 1
                            targets.append(pos)
                            resolve(pos, 1, live, watch, todo)
                            received = True
                        for d_dir, nb in last_extra:
                            if not state[nb] and get_pos_z(d_dir) == depth:
                                state[nb] = 1
                                targets.append(nb)
                                resolve(nb, 1, live, watch, todo)
                                received = True
                        if received:
                            break
                else:
                    chk += 1
                i = 0
                while i < nf:
                    if not has_finished(feeds[i]):
                        i += 1
                        continue
                    packet, nxt, ign1, ign2, ign3 = wait_for(feeds[i])
                    if nxt == None:
                        nf -= 1
                        feeds[i] = feeds[nf]
                        feeds.pop()
                    else:
                        feeds[i] = nxt
                    if packet:
                        rec, rem_loc = apply_packet(packet, state, local, near, targets, live, watch, todo, rem_loc)
                        if rec:
                            received = True
                        if not rem_loc:
                            return pub, None, skipped, 0, None
                if not received and nf:
                    for pause in range(12):
                        pass
                        pass
                        pass
                        pass
                        pass
                        pass
            if not received:
                if not nf:
                    return pub, None, skipped, -rem_loc, (state, targets, todo, live, watch, rem_loc, started)
                return pub, None, skipped, rem_loc, (state, targets, todo, live, watch, rem_loc, started)
            diff_ok = True
            continue
        rem_loc -= 1
        need = False
        for n in near[c]:
            k = state[n]
            if not k:
                need = True
                break
            elif k == 2:
                need = True
                break
        if not need:
            state[c] = 3
            if c in pub_set:
                pub[c] = 3
            skipped += 1
            continue
        dm = c - pos
        if dm:
            if dm == 1:
                move(East)
            elif dm == -1:
                move(West)
            elif dm == 32:
                move(North)
            elif dm == -32:
                move(South)
            elif dm == 33:
                move(East)
                move(North)
            elif dm == 31:
                move(West)
                move(North)
            elif dm == -31:
                move(East)
                move(South)
            elif dm == -33:
                move(West)
                move(South)
            elif dm == 2:
                move(East)
                move(East)
            elif dm == -2:
                move(West)
                move(West)
            elif dm == 64:
                move(North)
                move(North)
            elif dm == -64:
                move(South)
                move(South)
            else:
                fly(pos, c)
            pos = c
        if not (count % 8):
            if num_items(Items.Dynamite) >= cutoff:
                return pub, None, skipped, 0, None
        z = get_pos_z()
        if z == depth:
            dig()
        elif z > depth:
            if z - depth > 30:
                state[c] = 3
                if c in pub_set:
                    pub[c] = 3
                continue
            while z > depth:
                if not dig():
                    return pub, None, skipped, rem_loc, (state, targets, todo, live, watch, rem_loc, started)
                z = get_pos_z()
            if z == depth:
                dig()
        number = measure()
        if number == None:
            return pub, None, skipped, 0, None
        v = 3 + number
        state[c] = v
        if c in pub_set:
            pub[c] = v
        count += 1
        started = True
        diff_ok = True
        if c in rim:
            signal = True
            if not sent_outer and c in out_rim:
                just_outer = True
            if c in ext_dir:
                for edir, enb in ext_dir[c]:
                    if state[enb] < 3:
                        if get_pos_z(edir) == depth - 1:
                            em = measure(edir)
                            if em != None:
                                ev = 3 + em
                                old_e = state[enb]
                                state[enb] = ev
                                if not old_e:
                                    resolve(enb, ev, live, watch, todo)
                                if em:
                                    add_clue(enb, state, near, live, watch, todo)
                                else:
                                    todo.append((near[enb], 1))
        if number:
            add_clue(c, state, near, live, watch, todo)
        else:
            todo.append((near[c], 1))


def guess_cells(cands, depth, cutoff):
    pos = 495
    pkt = {}
    tried = []
    for gc in cands:
        fly(pos, gc)
        pos = gc
        if num_items(Items.Dynamite) >= cutoff:
            return pkt, -1, tried
        z = get_pos_z()
        if z - depth > 30:
            continue
        while z > depth:
            if not dig():
                return pkt, -2, tried
            z = get_pos_z()
        if z == depth:
            if get_ground_type() == Grounds.Dynamite:
                dig()
        tried.append(gc)
        number = measure()
        if number == None:
            return pkt, -2, tried
        pkt[gc] = 3 + number
        if not number:
            for n in cell_near(gc):
                pkt[n] = 1
            return pkt, 1, tried
    return pkt, 1, tried


def pick_o1_edge_cands(saved, maps, edges, rem, guessed, max_k):
    # O(1) zero-state-rebuild candidate picker for walled-off boards (done < 720)!
    # Prefer outer edge zones (16..35) with largest rem[g], falling back to inner zones.
    cands = []
    used_g = set()
    for _ in range(3):
        best_g = -1
        best_r = 0
        for g in range(35, 15, -1):
            if g not in used_g and rem[g] > best_r:
                best_r = rem[g]
                best_g = g
        if best_g < 0:
            for g in range(15, -1, -1):
                if g not in used_g and rem[g] > best_r:
                    best_r = rem[g]
                    best_g = g
        if best_g < 0:
            break
        used_g.add(best_g)
        sv = saved[best_g]
        if sv != None:
            st = sv[0]
        else:
            st = None
        for c in edges[best_g]:
            if c not in guessed:
                if st == None or c not in st or not st[c]:
                    cands.append(c)
                    if len(cands) >= max_k:
                        return cands
    if not cands:
        for g in range(35, -1, -1):
            if rem[g]:
                sv = saved[g]
                if sv != None:
                    st = sv[0]
                else:
                    st = None
                for c in maps[g][0]:
                    if c not in guessed:
                        if st == None or c not in st or not st[c]:
                            cands.append(c)
                            if len(cands) >= max_k:
                                return cands
    return cands


def pocket_state(saved, rescues, maps, rem):
    # At deadlock, live constraints retain their eight-cell neighborhoods.
    state = {}
    clues = {}
    for g in range(36):
        if rem[g]:
            sv = saved[g]
            if sv != None:
                st = sv[0]
                near = maps[g][1]
                for c in sv[3]:
                    neighbors = near[c]
                    clues[c] = neighbors
                    state[c] = st[c]
                    for n in neighbors:
                        v = st[n]
                        if n not in state or v > state[n]:
                            state[n] = v
                for c in maps[g][0]:
                    v = st[c]
                    if c not in state or v > state[c]:
                        state[c] = v
    for pkt in rescues:
        for c in pkt:
            if c not in state or pkt[c] > state[c]:
                state[c] = pkt[c]
    return state, clues


def pick_rescue_cands(saved, rescues, maps, edges, rem, done, guessed, fp_state):
    if done < 720:
        return pick_o1_edge_cands(saved, maps, edges, rem, guessed, 5)
    if fp_state != None:
        state, clues = fp_state
    else:
        state, clues = pocket_state(saved, rescues, maps, rem)
    risk = {}
    for c in clues:
        v = state[c]
        unk = []
        m = 0
        for n in clues[c]:
            sv = state[n]
            if not sv:
                unk.append(n)
            elif sv == 2:
                m += 1
        if unk:
            r = ((v - 3) - m) / len(unk)
            for n in unk:
                if n not in risk or r > risk[n]:
                    risk[n] = r
    best_f = -1
    best_p = 1.0
    for n in risk:
        if n in guessed:
            continue
        if not rem[sector(n)]:
            continue
        r = risk[n]
        if r < best_p:
            best_p = r
            best_f = n
    if best_f >= 0 and (done >= 800 or best_p <= 0.25):
        return [best_f]
    if done < 800:
        cands = pick_o1_edge_cands(saved, maps, edges, rem, guessed, 3)
        if cands:
            return cands
    if best_f >= 0:
        return [best_f]
    return pick_o1_edge_cands(saved, maps, edges, rem, guessed, 2)


def spawn_r1_pair(g1, m1, f1, g2, m2, f2_base, depth, cutoff, safe_probe, deadline):
    h1 = spawn_drone(start_zone, g1, m1, depth, cutoff, safe_probe, f1, deadline, False)
    while h1 == None:
        h1 = spawn_drone(start_zone, g1, m1, depth, cutoff, safe_probe, f1, deadline, False)
    f2 = []
    for h in f2_base:
        f2.append(h)
    f2.append(h1)
    h2 = spawn_drone(start_zone, g2, m2, depth, cutoff, safe_probe, f2, deadline, False)
    while h2 == None:
        h2 = spawn_drone(start_zone, g2, m2, depth, cutoff, safe_probe, f2, deadline, False)
    return h1, h2


def spawn_r2_quad(q, rm, depth, cutoff, safe_probe, h_in, h4a, h4b, h8a, h8b, deadline):
    m12, m16, m20, m24 = rm
    h12 = spawn_drone(start_zone, 12 + q, m12, depth, cutoff, safe_probe, [h_in, h4a, h8a], deadline, False)
    while h12 == None:
        h12 = spawn_drone(start_zone, 12 + q, m12, depth, cutoff, safe_probe, [h_in, h4a, h8a], deadline, False)
    h16 = spawn_drone(start_zone, 16 + q, m16, depth, cutoff, safe_probe, [h4a, h4b, h12], deadline, False)
    while h16 == None:
        h16 = spawn_drone(start_zone, 16 + q, m16, depth, cutoff, safe_probe, [h4a, h4b, h12], deadline, False)
    h20 = spawn_drone(start_zone, 20 + q, m20, depth, cutoff, safe_probe, [h8a, h8b, h12], deadline, False)
    while h20 == None:
        h20 = spawn_drone(start_zone, 20 + q, m20, depth, cutoff, safe_probe, [h8a, h8b, h12], deadline, False)
    h24 = spawn_drone(start_zone, 24 + q, m24, depth, cutoff, safe_probe, [h4a, h12, h16], deadline, False)
    return h12, h16, h20, h24


def finish_pockets(saved, rescues, maps, rem, dirty):
    state, clues = pocket_state(saved, rescues, maps, rem)
    missing = set()
    for g in range(36):
        if rem[g]:
            for c in maps[g][0]:
                if c not in state or state[c] < 2:
                    missing.add(c)
    if not missing or len(missing) > 120 or not clues:
        return 0, None, (state, clues)
    live = {}
    watch = {}
    todo = []
    for c in clues:
        for n in clues[c]:
            if n in missing and not state[n]:
                add_clue(c, state, clues, live, watch, todo)
                break
    targets = []
    pub = {}
    empty_set = set()
    for step in range(10):
        if todo:
            infer(todo, state, missing, empty_set, empty_set, targets, pub, live, watch)
        if not difference(live, watch, todo):
            break
    if todo:
        infer(todo, state, missing, empty_set, empty_set, targets, pub, live, watch)
    if len(targets) < 3:
        return 0, None, (state, clues)
    extra = {}
    for c in targets:
        extra[c] = 1
        dirty.add(sector(c))
    for c in missing:
        if c in state and state[c] == 2:
            extra[c] = 2
    return len(targets), extra, (state, clues)


def board_template(maps, links):
    handles = []
    rem = []
    logs = []
    extra_pkts = []
    saved = []
    launched = []
    watch_dead = []
    cursor = []
    ends = []
    subscriptions = []
    # start_zone, spawn_r1_pair and spawn_r2_quad initial feed IDs by zone.
    first = ((), (0,), (0, 1), (0, 1, 2), (0, 1), (1, 0, 4), (2, 3), (3, 2, 6), (0, 2), (1, 3), (2, 0, 8), (3, 1, 9), (0, 4, 8), (1, 5, 9), (2, 6, 10), (3, 7, 11), (4, 5, 12), (5, 4, 13), (6, 7, 14), (7, 6, 15), (8, 10, 12), (9, 11, 13), (10, 8, 14), (11, 9, 15), (4, 12, 16), (5, 13, 17), (6, 14, 18), (7, 15, 19))
    for g in range(36):
        handles.append(None)
        rem.append(maps[g][10])
        logs.append([])
        extra_pkts.append([])
        saved.append(None)
        launched.append(g < 28)
        watch_dead.append(g >= 28)
        cur = {}
        for k in links[g]:
            cur[k] = 0
        cursor.append(cur)
        ends.append([])
        subs = []
        if g < 28:
            for k in first[g]:
                if k in cur:
                    subs.append((k, 0))
        subscriptions.append(subs)
    return handles, rem, logs, extra_pkts, saved, launched, watch_dead, cursor, ends, subscriptions


def solve_board(geo, depth, before, safe_probe, template):
    maps, r2maps, links, scopes, edges = geo
    cutoff = before + 20000
    if cutoff > 10000000:
        cutoff = 10000000
    need_dyn = 10000000 - before
    goal_done = 884
    if need_dyn <= 12000:
        goal_done = 380
    elif need_dyn <= 25000:
        goal_done = 480
    elif need_dyn <= 42000:
        goal_done = 570
    elif need_dyn <= 65000:
        goal_done = 660
    elif need_dyn <= 85000:
        goal_done = 720
    elif need_dyn <= 108000:
        goal_done = 770
    elif need_dyn <= 138000:
        goal_done = 815
    elif need_dyn <= 188000:
        goal_done = 850
    elif need_dyn <= 245000:
        goal_done = 870
    elif need_dyn <= 274000:
        goal_done = 880
    deadline = get_time() + 4.5
    handles, rem, logs, extra_pkts, saved, launched, watch_dead, cursor, ends, subscriptions = wait_for(template)
    # Staggered Wave 0 + Wave 1 (zones 0..11)
    h0 = spawn_drone(start_zone, 0, maps[0], depth, cutoff, False, [], deadline, False)
    while h0 == None:
        h0 = spawn_drone(start_zone, 0, maps[0], depth, cutoff, False, [], deadline, False)
    h1 = spawn_drone(start_zone, 1, maps[1], depth, cutoff, False, [h0], deadline, False)
    while h1 == None:
        h1 = spawn_drone(start_zone, 1, maps[1], depth, cutoff, False, [h0], deadline, False)
    p0 = spawn_drone(spawn_r1_pair, 4, maps[4], [h0, h1], 5, maps[5], [h1, h0], depth, cutoff, safe_probe, deadline)
    h2 = spawn_drone(start_zone, 2, maps[2], depth, cutoff, False, [h0, h1], deadline, False)
    while h2 == None:
        h2 = spawn_drone(start_zone, 2, maps[2], depth, cutoff, False, [h0, h1], deadline, False)
    p2 = spawn_drone(spawn_r1_pair, 8, maps[8], [h0, h2], 10, maps[10], [h2, h0], depth, cutoff, safe_probe, deadline)
    h3 = spawn_drone(start_zone, 3, maps[3], depth, cutoff, False, [h0, h1, h2], deadline, False)
    while h3 == None:
        h3 = spawn_drone(start_zone, 3, maps[3], depth, cutoff, False, [h0, h1, h2], deadline, False)
    p1 = spawn_drone(spawn_r1_pair, 6, maps[6], [h2, h3], 7, maps[7], [h3, h2], depth, cutoff, safe_probe, deadline)
    h9, h11 = spawn_r1_pair(9, maps[9], [h1, h3], 11, maps[11], [h3, h1], depth, cutoff, safe_probe, deadline)
    handles[0] = h0
    handles[1] = h1
    handles[2] = h2
    handles[3] = h3
    if p0 != None:
        h4, h5 = wait_for(p0)
    else:
        h4, h5 = spawn_r1_pair(4, maps[4], [h0, h1], 5, maps[5], [h1, h0], depth, cutoff, safe_probe, deadline)
    if p1 != None:
        h6, h7 = wait_for(p1)
    else:
        h6, h7 = spawn_r1_pair(6, maps[6], [h2, h3], 7, maps[7], [h3, h2], depth, cutoff, safe_probe, deadline)
    if p2 != None:
        h8, h10 = wait_for(p2)
    else:
        h8, h10 = spawn_r1_pair(8, maps[8], [h0, h2], 10, maps[10], [h2, h0], depth, cutoff, safe_probe, deadline)
    handles[4] = h4
    handles[5] = h5
    handles[6] = h6
    handles[7] = h7
    handles[8] = h8
    handles[9] = h9
    handles[10] = h10
    handles[11] = h11
    # Wave 2: zones 12..27 (4 parallel spawners; deferred outer 28..35 pre-spawn as cores finish!)
    t0 = spawn_drone(spawn_r2_quad, 0, r2maps[0], depth, cutoff, safe_probe, h0, h4, h5, h8, h10, deadline)
    t1 = spawn_drone(spawn_r2_quad, 1, r2maps[1], depth, cutoff, safe_probe, h1, h5, h4, h9, h11, deadline)
    t2 = spawn_drone(spawn_r2_quad, 2, r2maps[2], depth, cutoff, safe_probe, h2, h6, h7, h10, h8, deadline)
    q3_h = spawn_r2_quad(3, r2maps[3], depth, cutoff, safe_probe, h3, h7, h6, h11, h9, deadline)
    if t0 != None:
        q0_h = wait_for(t0)
    else:
        q0_h = spawn_r2_quad(0, r2maps[0], depth, cutoff, safe_probe, h0, h4, h5, h8, h10, deadline)
    if t1 != None:
        q1_h = wait_for(t1)
    else:
        q1_h = spawn_r2_quad(1, r2maps[1], depth, cutoff, safe_probe, h1, h5, h4, h9, h11, deadline)
    if t2 != None:
        q2_h = wait_for(t2)
    else:
        q2_h = spawn_r2_quad(2, r2maps[2], depth, cutoff, safe_probe, h2, h6, h7, h10, h8, deadline)
    quad_res = (q0_h, q1_h, q2_h, q3_h)
    offsets = (12, 16, 20, 24)
    for q in range(4):
        qh = quad_res[q]
        for j in range(4):
            handles[offsets[j] + q] = qh[j]
    for q in range(4):
        g = 24 + q
        if handles[g] == None:
            h24 = spawn_drone(start_zone, g, maps[g], depth, cutoff, safe_probe, [handles[4 + q], handles[12 + q], handles[16 + q]], deadline, False)
            while h24 == None:
                h24 = spawn_drone(start_zone, g, maps[g], depth, cutoff, safe_probe, [handles[4 + q], handles[12 + q], handles[16 + q]], deadline, False)
            handles[g] = h24
    active = []
    act_h = []
    for g in range(28):
        active.append(g)
        act_h.append(handles[g])
    unlaunched = [28, 29, 30, 31, 32, 33, 34, 35]
    dirty = set()
    guessed = set()
    skipped = 0
    dead_cnt = 8
    endgame = -1
    fp_state = None
    guesses = 0
    guessing = False
    guess_h = None
    last_dug = 0
    last_any_dug = 0
    now0 = get_time()
    last_prog_t = now0
    last_any_t = now0
    dug = 0
    done = 0
    idle_chk = 0
    rescues = []
    for turn in range(4000):
        i = 0
        changed = False
        nr = len(active)
        while i < nr:
            if not has_finished(act_h[i]):
                i += 1
                continue
            changed = True
            g = active[i]
            pub, nxt, skip, rem_loc, save = wait_for(act_h[i])
            skipped += skip
            handles[g] = nxt
            if pub:
                logs[g].append(pub)
                if dead_cnt:
                    for k in links[g]:
                        if watch_dead[k]:
                            svk = saved[k]
                            if svk != None:
                                stk = svk[0]
                                for c in pub:
                                    if c in stk:
                                        if pub[c] > stk[c]:
                                            cursor[k][g] = len(logs[g]) - 1
                                            dirty.add(k)
                                            watch_dead[k] = False
                                            dead_cnt -= 1
                                            break
                            else:
                                sk = scopes[k]
                                for c in pub:
                                    if c in sk:
                                        dirty.add(k)
                                        watch_dead[k] = False
                                        dead_cnt -= 1
                                        break
            if nxt == None:
                nr -= 1
                active[i] = active[nr]
                act_h[i] = act_h[nr]
                active.pop()
                act_h.pop()
                ends[g].append(len(logs[g]))
                # Negative remaining count marks fully drained chains.
                drained = rem_loc < 0
                if drained:
                    rem_loc = -rem_loc
                rem[g] = rem_loc
                if rem_loc > 0 and save != None:
                    saved[g] = save
                    st_g = save[0]
                    cur_g = cursor[g]
                    if drained:
                        for k, generation in subscriptions[g]:
                            ek = ends[k]
                            if generation < len(ek):
                                cur_g[k] = ek[generation]
                            else:
                                # The host has collected only a prefix of this chain.
                                cur_g[k] = len(logs[k])
                    found_new = False
                    if extra_pkts[g]:
                        found_new = True
                    else:
                        for k in links[g]:
                            lk = logs[k]
                            idx = cur_g[k]
                            nlk = len(lk)
                            if idx < nlk:
                                hit = False
                                while idx < nlk:
                                    pkt = lk[idx]
                                    for c in pkt:
                                        if c in st_g:
                                            if pkt[c] > st_g[c]:
                                                hit = True
                                                break
                                    if hit:
                                        break
                                    idx += 1
                                cur_g[k] = idx
                                if hit:
                                    found_new = True
                                    break
                    if found_new:
                        dirty.add(g)
                    else:
                        watch_dead[g] = True
                        dead_cnt += 1
                else:
                    saved[g] = None
            else:
                act_h[i] = nxt
                i += 1
        # Check PURE not-active Zero-Downside Deadlock Rescue guesser
        if guessing:
            if has_finished(guess_h):
                changed = True
                gpkt, gstat, tried = wait_for(guess_h)
                guess_h = None
                guessing = False
                for tc in tried:
                    guessed.add(tc)
                if gstat == -2:
                    return True
                if gpkt:
                    # One archive entry for the global solver, one pending copy per recipient.
                    rescues.append(gpkt)
                    touched = set()
                    recipients = set()
                    for c in gpkt:
                        gg = sector(c)
                        if gg not in touched:
                            touched.add(gg)
                            recipients.add(gg)
                            for k in links[gg]:
                                recipients.add(k)
                    for k in recipients:
                        if not rem[k]:
                            continue
                        relevant = k in touched
                        if not relevant:
                            if saved[k] != None:
                                stk = saved[k][0]
                                for c in gpkt:
                                    if c in stk and gpkt[c] > stk[c]:
                                        relevant = True
                                        break
                            else:
                                sk = scopes[k]
                                for c in gpkt:
                                    if c in sk:
                                        relevant = True
                                        break
                        if relevant:
                            extra_pkts[k].append(gpkt)
                            if watch_dead[k]:
                                dirty.add(k)
                                watch_dead[k] = False
                                dead_cnt -= 1
                    now_g = get_time()
                    last_prog_t = now_g
                    last_any_t = now_g
        if not nr:
            idle_chk = 1
        if changed or idle_chk:
            idle_chk = 0
            cur_dyn = num_items(Items.Dynamite)
            if cur_dyn >= cutoff:
                return False
            dug = (cur_dyn - before) // 16
            done = dug + skipped
            now = get_time()
            if dug > last_any_dug:
                last_any_dug = dug
                last_any_t = now
                if dug >= last_dug + 3:
                    last_dug = dug
                    last_prog_t = now
            if done >= goal_done:
                return False
            if done >= 800:
                stall = now - last_prog_t
                if done >= 876:
                    if nr <= 2 and stall >= 0.14:
                        return False
                elif done >= 868:
                    if nr <= 3 and stall >= 0.25:
                        return False
                elif done >= 855:
                    if nr <= 4 and stall >= 0.55:
                        return False
                elif nr <= 2 and stall >= 1.40:
                    return False
            elif dug <= 120:
                # Instant abort on early walled-off boards (saves 7-10s vs guessing & preserves safe_probe=True!)
                if now - last_any_t >= 0.70:
                    if handles[0] == None and handles[1] == None and handles[2] == None and handles[3] == None:
                        return False
        else:
            idle_chk = 1
        # Pre-spawn deferred outer zones 28..35 as soon as slots open (< 28 active) and board is rolling (dug >= 15)!
        if unlaunched:
            if nr < 30 and dug >= 6:
                now = get_time()
                ui = 0
                while ui < len(unlaunched) and nr < 30:
                    g = unlaunched[ui]
                    if launched[g]:
                        unlaunched.pop(ui)
                        continue
                    has_live_nbr = False
                    for k in links[g]:
                        if handles[k] != None:
                            has_live_nbr = True
                            break
                    if not has_live_nbr and g not in dirty:
                        ui += 1
                        continue
                    feeds = []
                    subs = []
                    catchup = extra_pkts[g]
                    cur_g = cursor[g]
                    for k in links[g]:
                        hk = handles[k]
                        if hk != None:
                            feeds.append(hk)
                            subs.append((k, len(ends[k])))
                        lk = logs[k]
                        idx = cur_g[k]
                        nlk = len(lk)
                        cur_g[k] = nlk
                        while idx < nlk:
                            catchup.append(lk[idx])
                            idx += 1
                    h = spawn_drone(launch_deferred, g, maps[g], depth, cutoff, safe_probe, catchup, feeds, now + 4.5, g >= 32)
                    if h != None:
                        if extra_pkts[g]:
                            extra_pkts[g] = []
                        subscriptions[g] = subs
                        handles[g] = h
                        active.append(g)
                        act_h.append(h)
                        launched[g] = True
                        if watch_dead[g]:
                            watch_dead[g] = False
                            dead_cnt -= 1
                        if g in dirty:
                            dirty.remove(g)
                        nr += 1
                        unlaunched.pop(ui)
                    else:
                        break
        if dirty:
            now = get_time()
            # Outer-first dispatch + advance cur_g[k] into extra_pkts[g] ONCE so h==None NEVER re-scans logs!
            ready_hi = []
            ready_lo = []
            for g in dirty:
                if handles[g] == None:
                    if g >= 16:
                        ready_hi.append(g)
                    else:
                        ready_lo.append(g)
            for g in ready_lo:
                ready_hi.append(g)
            for g in ready_hi:
                dirty.remove(g)
                if not rem[g]:
                    continue
                feeds = []
                subs = []
                cur_g = cursor[g]
                ep_g = extra_pkts[g]
                sv_g = saved[g]
                # The wakeup already proved novelty. Workers filter the unread suffix.
                for k in links[g]:
                    hk = handles[k]
                    if hk != None:
                        feeds.append(hk)
                        subs.append((k, len(ends[k])))
                    lk = logs[k]
                    idx = cur_g[k]
                    nlk = len(lk)
                    if idx < nlk:
                        while idx < nlk:
                            ep_g.append(lk[idx])
                            idx += 1
                        cur_g[k] = nlk
                if not ep_g:
                    watch_dead[g] = True
                    dead_cnt += 1
                    continue
                if not launched[g]:
                    h = spawn_drone(launch_deferred, g, maps[g], depth, cutoff, safe_probe, ep_g, feeds, now + 4.5, g >= 32)
                elif sv_g != None:
                    h = spawn_drone(resume_zone, maps[g], depth, cutoff, safe_probe, sv_g, ep_g, feeds, now + 3.5)
                else:
                    continue
                if h != None:
                    subscriptions[g] = subs
                    extra_pkts[g] = []
                    handles[g] = h
                    active.append(g)
                    act_h.append(h)
                    launched[g] = True
                    nr += 1
                else:
                    dirty.add(g)
                    break
        if not nr:
            if not guessing:
                if endgame < 0 and done >= 780 and done < 875:
                    endgame, pocket_pkt, fp_state = finish_pockets(saved, rescues, maps, rem, dirty)
                    if endgame:
                        for g in dirty:
                            extra_pkts[g].append(pocket_pkt)
                            if watch_dead[g]:
                                watch_dead[g] = False
                                dead_cnt -= 1
                        last_prog_t = get_time()
                        continue
                # Instant abort if walled off early (< 220); only rescue-guess when 220 <= done < 850!
                if done < 220:
                    return False
                if done < 850 and guesses < 4:
                    cands = pick_rescue_cands(saved, rescues, maps, edges, rem, done, guessed, fp_state)
                    fp_state = None
                    if cands:
                        gh = spawn_drone(guess_cells, cands, depth, cutoff)
                        if gh != None:
                            guess_h = gh
                            guessing = True
                            guesses += 1
                            last_prog_t = get_time()
                            continue
                return False
        if not changed:
            if nr > 4:
                for pause in range(28):
                    pass
                    pass
                    pass
                    pass
            else:
                for pause in range(10):
                    pass
                    pass
                    pass
                    pass
    return False


if __name__ == "__main__":
    lb_dynamite()
