"""生成藏宝图榜脚本（v8.1 VM/L7-split 零分歧提速版）：保留 v8 全部策略参数，
拆分 L1-6 / L7 消除 step==6 or 分支、Chunk 0 玄武岩与 tmap 省去首轮必假检查、
消除 do_skip/done8 布尔标记及热点 != None / == None / and / or 冗余开销。"""


def build_nodes_source():
    lines = ['def build_nodes():']
    for i in range(64):
        lines.append(f'    m8_{i} = {{0: 0}}')
    for y in range(8):
        row = y * 8
        nr = ((y + 1) % 8) * 8
        sr = ((y - 1) % 8) * 8
        for x in range(8):
            i = row + x
            lines.append(f'    m8_{i}["D"] = m8_{i}')
            lines.append(f'    m8_{i}["E"] = m8_{row + (x + 1) % 8}')
            lines.append(f'    m8_{i}["W"] = m8_{row + (x - 1) % 8}')
            lines.append(f'    m8_{i}["N"] = m8_{nr + x}')
            lines.append(f'    m8_{i}["S"] = m8_{sr + x}')
    for z in range(7, 0, -1):
        for i in range(64):
            lines.append(f'    m{z}_{i} = {{0: 0, "D": m{z + 1}_{i}}}')
        for y in range(8):
            row = y * 8
            nr = ((y + 1) % 8) * 8
            sr = ((y - 1) % 8) * 8
            for x in range(8):
                i = row + x
                lines.append(f'    m{z}_{i}["E"] = m{z}_{row + (x + 1) % 8}')
                lines.append(f'    m{z}_{i}["W"] = m{z}_{row + (x - 1) % 8}')
                lines.append(f'    m{z}_{i}["N"] = m{z}_{nr + x}')
                lines.append(f'    m{z}_{i}["S"] = m{z}_{sr + x}')
    entries = []
    for ty in range(2, 6):
        for tx in range(2, 6):
            lines.append(f'    s_{tx}_{ty} = {{"D": m1_{ty * 8 + tx}}}')
            dx = tx - 3
            dy = ty - 3
            steps = []
            if dx > 0:
                steps.extend(['East'] * dx)
            elif dx < 0:
                steps.extend(['West'] * (-dx))
            if dy > 0:
                steps.extend(['North'] * dy)
            elif dy < 0:
                steps.extend(['South'] * (-dy))
            nd = len(steps)
            if nd == 0:
                walk_lit = '()'
            elif nd == 1:
                walk_lit = f'({steps[0]},)'
            else:
                walk_lit = '(' + ', '.join(steps) + ')'
            entries.append(f'({tx}, {ty}): (s_{tx}_{ty}, {nd}, {walk_lit})')
    lines.append('    return {')
    for idx, ent in enumerate(entries):
        comma = ',' if idx + 1 < len(entries) else ''
        lines.append(f'        {ent}{comma}')
    lines.append('    }')
    return '\n'.join(lines)


TEMPLATE = '''from __builtins__ import *
# 完整轮时间：{finish}


def lb_treasure_map():
    fresh_info = build_nodes()
    BASALT = Grounds.Basalt
    TMAP = Grounds.Treasure_Map
    GOLD = Items.Gold
    PE = (East, "W")
    PW = (West, "E")
    PN = (North, "S")
    PS = (South, "N")
    mark = 0
    move(East)
    move(North)
    move(East)
    move(North)
    move(East)
    move(North)
    is_fresh = True
    base_z = 0
    while True:
        if is_fresh:
            dig()
        while get_ground_type() != BASALT:
            dig()
        pos = measure()
        node, fnd, fwalk = fresh_info[pos]
        if is_fresh:
            if fnd > 1:
                if -get_pos_z() > fnd:
                    left = fnd
                    for d in fwalk:
                        move(d)
                        left -= 1
                        if left:
                            dig()
                else:
                    for d in fwalk:
                        move(d)
            else:
                for d in fwalk:
                    move(d)
        else:
            tx, ty = pos
            tunnel_reuse(tx, ty, base_z)
        dig()
        while get_ground_type() != TMAP:
            dig()
        path = measure()
        pl = len(path)
        rem = 115000 - num_items(GOLD)
        if (pl + 1) * 16 < rem:
            if rem <= {bellman_1map_rem}:
                clear()
                move(East)
                move(North)
                move(East)
                move(North)
                move(East)
                move(North)
                is_fresh = True
                base_z = 0
                continue
            if rem <= {bellman_mid1_rem}:
                if pl < {bellman_mid1_len}:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            elif rem <= {bellman_mid2_rem}:
                if pl < {bellman_mid2_len}:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            elif pl < {bellman_steady_len}:
                clear()
                move(East)
                move(North)
                move(East)
                move(North)
                move(East)
                move(North)
                is_fresh = True
                base_z = 0
                continue
        mark += 1
        cur = node["D"]
        for letter in path:
            node = node[letter]
            node[0] = mark
        goal = node
        dig()
        for _ in range(6):
            below = cur["D"]
            if below[0] == mark:
                dig()
                cur = below
                continue
            cur[0] = None
            hit_mv = None
            hit_qd = None
            q = cur["E"]
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    if qd["D"][0] == mark:
                        move(East)
                        dig()
                        cur = qd
                        continue
                    hit_mv = East
                    hit_qd = qd
                    queue = []
                else:
                    q[0] = PE
                    queue = [q]
            else:
                queue = []
            q = cur["W"]
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    if qd["D"][0] == mark:
                        move(West)
                        dig()
                        cur = qd
                        continue
                    if not hit_mv:
                        hit_mv = West
                        hit_qd = qd
                elif not hit_mv:
                    q[0] = PW
                    queue.append(q)
            q = cur["N"]
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    if qd["D"][0] == mark:
                        move(North)
                        dig()
                        cur = qd
                        continue
                    if not hit_mv:
                        hit_mv = North
                        hit_qd = qd
                elif not hit_mv:
                    q[0] = PN
                    queue.append(q)
            q = cur["S"]
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    if qd["D"][0] == mark:
                        move(South)
                        dig()
                        cur = qd
                        continue
                    if not hit_mv:
                        hit_mv = South
                        hit_qd = qd
                elif not hit_mv:
                    q[0] = PS
                    queue.append(q)
            if hit_mv:
                move(hit_mv)
                dig()
                cur = hit_qd
                continue
            found = None
            last_p = None
            last_mv = None
            for p in queue:
                q = p["E"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        found = qd
                        last_p = p
                        last_mv = East
                        break
                    q[0] = PE
                    queue.append(q)
                q = p["W"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        found = qd
                        last_p = p
                        last_mv = West
                        break
                    q[0] = PW
                    queue.append(q)
                q = p["N"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        found = qd
                        last_p = p
                        last_mv = North
                        break
                    q[0] = PN
                    queue.append(q)
                q = p["S"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        found = qd
                        last_p = p
                        last_mv = South
                        break
                    q[0] = PS
                    queue.append(q)
            mv1, b1 = last_p[0]
            c = last_p[b1]
            c0 = c[0]
            if not c0:
                move(mv1)
                move(last_mv)
            else:
                mv2, b2 = c0
                c = c[b2]
                c0 = c[0]
                if not c0:
                    move(mv2)
                    move(mv1)
                    move(last_mv)
                else:
                    route = [last_mv, mv1, mv2]
                    while c0:
                        mv, b = c0
                        route.append(mv)
                        c = c[b]
                        c0 = c[0]
                    while route:
                        move(route.pop())
            dig()
            cur = found
        below = cur["D"]
        if below[0] == mark:
            dig()
            cur = below
        else:
            cur[0] = None
            q = cur["E"]
            found = None
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    move(East)
                    dig()
                    cur = qd
                    found = qd
                else:
                    q[0] = PE
                    queue = [q]
            else:
                queue = []
            if not found:
                q = cur["W"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        move(West)
                        dig()
                        cur = qd
                        found = qd
                    else:
                        q[0] = PW
                        queue.append(q)
            if not found:
                q = cur["N"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        move(North)
                        dig()
                        cur = qd
                        found = qd
                    else:
                        q[0] = PN
                        queue.append(q)
            if not found:
                q = cur["S"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        move(South)
                        dig()
                        cur = qd
                        found = qd
                    else:
                        q[0] = PS
                        queue.append(q)
            if not found:
                last_p = None
                last_mv = None
                for p in queue:
                    q = p["E"]
                    if q[0] == mark:
                        qd = q["D"]
                        if qd[0] == mark:
                            found = qd
                            last_p = p
                            last_mv = East
                            break
                        q[0] = PE
                        queue.append(q)
                    q = p["W"]
                    if q[0] == mark:
                        qd = q["D"]
                        if qd[0] == mark:
                            found = qd
                            last_p = p
                            last_mv = West
                            break
                        q[0] = PW
                        queue.append(q)
                    q = p["N"]
                    if q[0] == mark:
                        qd = q["D"]
                        if qd[0] == mark:
                            found = qd
                            last_p = p
                            last_mv = North
                            break
                        q[0] = PN
                        queue.append(q)
                    q = p["S"]
                    if q[0] == mark:
                        qd = q["D"]
                        if qd[0] == mark:
                            found = qd
                            last_p = p
                            last_mv = South
                            break
                        q[0] = PS
                        queue.append(q)
                mv1, b1 = last_p[0]
                c = last_p[b1]
                c0 = c[0]
                if not c0:
                    move(mv1)
                    move(last_mv)
                else:
                    mv2, b2 = c0
                    c = c[b2]
                    c0 = c[0]
                    if not c0:
                        move(mv2)
                        move(mv1)
                        move(last_mv)
                    else:
                        route = [last_mv, mv1, mv2]
                        while c0:
                            mv, b = c0
                            route.append(mv)
                            c = c[b]
                            c0 = c[0]
                        while route:
                            move(route.pop())
                dig()
                cur = found
        gmark = -mark
        goal[0] = gmark
        if cur[0] != gmark:
            cur[0] = None
            q = cur["E"]
            q0 = q[0]
            if q0 == gmark:
                move(East)
            else:
                if q0 == mark:
                    q[0] = PE
                    queue = [q]
                else:
                    queue = []
                q = cur["W"]
                q0 = q[0]
                if q0 == gmark:
                    move(West)
                else:
                    if q0 == mark:
                        q[0] = PW
                        queue.append(q)
                    q = cur["N"]
                    q0 = q[0]
                    if q0 == gmark:
                        move(North)
                    else:
                        if q0 == mark:
                            q[0] = PN
                            queue.append(q)
                        q = cur["S"]
                        q0 = q[0]
                        if q0 == gmark:
                            move(South)
                        else:
                            if q0 == mark:
                                q[0] = PS
                                queue.append(q)
                            last_p = None
                            last_mv = None
                            for p in queue:
                                q = p["E"]
                                q0 = q[0]
                                if q0 == mark:
                                    q[0] = PE
                                    queue.append(q)
                                elif q0 == gmark:
                                    last_p = p
                                    last_mv = East
                                    break
                                q = p["W"]
                                q0 = q[0]
                                if q0 == mark:
                                    q[0] = PW
                                    queue.append(q)
                                elif q0 == gmark:
                                    last_p = p
                                    last_mv = West
                                    break
                                q = p["N"]
                                q0 = q[0]
                                if q0 == mark:
                                    q[0] = PN
                                    queue.append(q)
                                elif q0 == gmark:
                                    last_p = p
                                    last_mv = North
                                    break
                                q = p["S"]
                                q0 = q[0]
                                if q0 == mark:
                                    q[0] = PS
                                    queue.append(q)
                                elif q0 == gmark:
                                    last_p = p
                                    last_mv = South
                                    break
                            mv1, b1 = last_p[0]
                            c = last_p[b1]
                            c0 = c[0]
                            if not c0:
                                move(mv1)
                                move(last_mv)
                            else:
                                mv2, b2 = c0
                                c = c[b2]
                                c0 = c[0]
                                if not c0:
                                    move(mv2)
                                    move(mv1)
                                    move(last_mv)
                                else:
                                    route = [last_mv, mv1, mv2]
                                    while c0:
                                        mv, b = c0
                                        route.append(mv)
                                        c = c[b]
                                        c0 = c[0]
                                    while route:
                                        move(route.pop())
        dig()
        harvest()
        if num_items(GOLD) >= 115000:
            return
        z_abs = -get_pos_z()
        z_rel = z_abs % 16
        if z_rel >= 14:
            cx = get_pos_x()
            cy = get_pos_y()
            if cx < 3:
                db = 3 - cx
            elif cx > 4:
                db = cx - 4
            else:
                db = 0
            if cy < 3:
                db += 3 - cy
            elif cy > 4:
                db += cy - 4
            if z_rel == 15:
                if db <= {reuse_z15_dist}:
                    is_fresh = False
                    base_z = z_abs - {reuse_base_z_offset}
                    continue
            elif db <= {reuse_z14_dist}:
                is_fresh = False
                base_z = z_abs - {reuse_base_z_offset}
                continue
        clear()
        move(East)
        move(North)
        move(East)
        move(North)
        move(East)
        move(North)
        is_fresh = True
        base_z = 0


def tunnel_reuse(tx, ty, base_z):
    x = get_pos_x()
    y = get_pos_y()
    dx = tx - x
    dy = ty - y
    if dx >= 0:
        adx = dx
        hx = East
    else:
        adx = -dx
        hx = West
    if dy >= 0:
        ady = dy
        hy = North
    else:
        ady = -dy
        hy = South
    nd = adx + ady
    if not nd:
        return
    if nd == 1:
        if adx:
            move(hx)
        else:
            move(hy)
        return
    dz = -get_pos_z() - base_z
    if adx > 4:
        tdx = 8 - adx
        thx = West
        if hx == West:
            thx = East
    else:
        tdx = adx
        thx = hx
    if ady > 4:
        tdy = 8 - ady
        thy = South
        if hy == South:
            thy = North
    else:
        tdy = ady
        thy = hy
    if nd * 675 < (tdx + tdy) * 200 + dz * 475:
        left = nd
        for _ in range(adx):
            move(hx)
            left -= 1
            if left:
                dig()
        for _ in range(ady):
            move(hy)
            left -= 1
            if left:
                dig()
    else:
        for _ in range(tdx):
            move(thx)
        for _ in range(tdy):
            move(thy)


{builder}


if __name__ == "__main__":
    lb_treasure_map()
'''


def generate(params, template):
    if template is not None:
        raise ValueError('独立生成器不接受母版文件')
    return TEMPLATE.format(
        finish=params['finish'],
        reuse_z15_dist=int(params['reuse_z15_dist']),
        reuse_z14_dist=int(params['reuse_z14_dist']),
        reuse_base_z_offset=int(params['reuse_base_z_offset']),
        bellman_1map_rem=int(params['bellman_1map_rem']),
        bellman_mid1_rem=int(params['bellman_mid1_rem']),
        bellman_mid1_len=int(params['bellman_mid1_len']),
        bellman_mid2_rem=int(params['bellman_mid2_rem']),
        bellman_mid2_len=int(params['bellman_mid2_len']),
        bellman_steady_len=int(params['bellman_steady_len']),
        builder=build_nodes_source(),
    )
