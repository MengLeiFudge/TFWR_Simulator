from __builtins__ import *
# 完整轮时间：4:56.875（2027-01-01 v07，Rust 1–8 均值，独立 2101–2120 全胜，均省 0.042 秒）

def lb_ores_single():
    size = get_world_size()
    deadline = get_time() + 7200
    goal = 4000
    gq = Grounds.Quartz
    gi = Grounds.Iron
    gc = Grounds.Coal
    gd = Grounds.Dirt
    iq = Items.Quartz
    ii = Items.Iron
    ib = Items.Block
    ores = {gq, gi, gc}
    cur_q = num_items(iq)
    origin = {
        961: [(0, 0, -32)],
        962: [(0, 1, -32), (1, 0, -32)],
        963: [(1, 1, -32)],
        965: [(0, 2, -32), (2, 0, -32)],
        966: [(1, 2, -32), (2, 1, -32)],
        969: [(2, 2, -32)],
        970: [(0, 3, -32), (3, 0, -32)],
        971: [(1, 3, -32), (3, 1, -32)],
        974: [(2, 3, -32), (3, 2, -32)],
        977: [(0, 4, -32), (4, 0, -32)],
        978: [(1, 4, -32), (4, 1, -32)],
        979: [(3, 3, -32)],
        981: [(2, 4, -32), (4, 2, -32)],
        986: [(0, 5, -32), (3, 4, -32), (4, 3, -32), (5, 0, -32)],
        987: [(1, 5, -32), (5, 1, -32)],
        990: [(2, 5, -32), (5, 2, -32)],
        993: [(4, 4, -32)],
        995: [(3, 5, -32), (5, 3, -32)],
        997: [(0, 6, -32), (6, 0, -32)],
        998: [(1, 6, -32), (6, 1, -32)],
        1001: [(2, 6, -32), (6, 2, -32)],
        1002: [(4, 5, -32), (5, 4, -32)],
        1006: [(3, 6, -32), (6, 3, -32)],
        1010: [(0, 7, -32), (7, 0, -32)],
        1011: [(1, 7, -32), (5, 5, -32), (7, 1, -32)],
        1013: [(4, 6, -32), (6, 4, -32)],
        1014: [(2, 7, -32), (7, 2, -32)],
        1019: [(3, 7, -32), (7, 3, -32)],
        1022: [(5, 6, -32), (6, 5, -32)],
        1024: [(0, 0, -33)],
    }
    east = {
        961: [(1, 0, -32)],
        962: [(0, 0, -32), (1, 1, -32), (2, 0, -32)],
        963: [(0, 1, -32), (2, 1, -32)],
        965: [(1, 2, -32), (3, 0, -32)],
        966: [(0, 2, -32), (2, 2, -32), (3, 1, -32)],
        969: [(3, 2, -32)],
        970: [(1, 3, -32), (4, 0, -32)],
        971: [(0, 3, -32), (2, 3, -32), (4, 1, -32)],
        974: [(3, 3, -32), (4, 2, -32)],
        977: [(1, 4, -32), (5, 0, -32)],
        978: [(0, 4, -32), (2, 4, -32), (5, 1, -32)],
        979: [(4, 3, -32)],
        981: [(3, 4, -32), (5, 2, -32)],
        986: [(1, 5, -32), (4, 4, -32), (5, 3, -32), (6, 0, -32)],
        987: [(0, 5, -32), (2, 5, -32), (6, 1, -32)],
        990: [(3, 5, -32), (6, 2, -32)],
        993: [(5, 4, -32)],
        995: [(4, 5, -32), (6, 3, -32)],
        997: [(1, 6, -32), (7, 0, -32)],
        998: [(0, 6, -32), (2, 6, -32), (7, 1, -32)],
        1001: [(3, 6, -32), (7, 2, -32)],
        1002: [(5, 5, -32), (6, 4, -32)],
        1006: [(4, 6, -32), (7, 3, -32)],
        1010: [(1, 7, -32)],
        1011: [(0, 7, -32), (2, 7, -32), (6, 5, -32)],
        1013: [(5, 6, -32), (7, 4, -32)],
        1014: [(3, 7, -32)],
        1019: [(4, 7, -32)],
        1022: [(6, 6, -32), (7, 5, -32)],
        1024: [(1, 0, -33)],
    }
    for cycle in range(128):
        if cur_q >= goal:
            quick_print("ores_done", True, get_time(), cur_q)
            return
        rem_q = goal - cur_q
        iron_need = rem_q // 12 + 20
        if iron_need > 84:
            iron_need = 84
        first_d0 = None
        if num_items(ii) < 12:
            if not ore_fund(iron_need, size, deadline, cycle > 0):
                quick_print("ores_failed", "fund", cycle, get_time())
                return
        else:
            for _rr in range(20):
                clear()
                if not dig():
                    return
                if num_items(ii) < 16:
                    if not ore_dig_to(-5):
                        return
                    break
                d_try = prospect_quartz()
                if d_try != None:
                    r_try = (d_try * d_try + 0.5) // 1
                    if r_try <= 1024:
                        first_d0 = d_try
                        break
            if first_d0 == None and get_pos_z() > -5:
                if not ore_dig_to(-5):
                    return
        before = cur_q
        spheres = []
        tried = {}
        just_mined = False
        voronoi_steps = 0
        for step in range(44):
            if cur_q >= goal:
                break
            if num_items(ii) < 5:
                break
            adj_d = None
            if get_ground_type(East) == gq:
                adj_d = East
            elif get_ground_type(West) == gq:
                adj_d = West
            elif get_ground_type(North) == gq:
                adj_d = North
            elif get_ground_type(South) == gq:
                adj_d = South
            if adj_d != None:
                if not move(adj_d):
                    return
                while get_ground_type() == gq:
                    dig()
                    cur_q += 8
                    if cur_q >= goal:
                        break
                just_mined = True
                voronoi_steps = 0
                continue
            x0 = get_pos_x()
            y0 = get_pos_y()
            z0 = get_pos_z()
            if first_d0 != None:
                d0 = first_d0
                first_d0 = None
            else:
                d0 = prospect_quartz()
            if d0 == None:
                if z0 > -11:
                    if not ore_dig_to(-11):
                        return
                    continue
                break
            r0 = (d0 * d0 + 0.5) // 1
            spheres.append((x0, y0, z0, r0))
            target = None
            if step == 0 and z0 == -1 and x0 == 0 and y0 == 0 and r0 in origin:
                pts = origin[r0]
                if len(pts) == 1:
                    target = pts[0]
                else:
                    target = ore_first(pts, east, r0, spheres)
                if target == None:
                    if get_pos_x() != 0:
                        if not move(West):
                            return
                    if not ore_dig_to(-5):
                        return
                    z0 = get_pos_z()
                    d0 = prospect_quartz()
                    if d0 == None:
                        break
                    r0 = (d0 * d0 + 0.5) // 1
                    spheres.append((0, 0, z0, r0))
            if just_mined and r0 <= 2:
                target = ore_track_shift(x0, y0, z0, r0, size, spheres, gq, gi, gc)
                just_mined = False
                if target == None:
                    x0 = get_pos_x()
                    y0 = get_pos_y()
                    z0 = get_pos_z()
                    if num_items(ii) < 5:
                        break
                    d0 = prospect_quartz()
                    if d0 == None:
                        break
                    r0 = (d0 * d0 + 0.5) // 1
                    spheres.append((x0, y0, z0, r0))
            if target == None:
                res = ore_triangulate(x0, y0, z0, r0, size, spheres, tried, voronoi_steps < 2, gq, ii)
                if res == None:
                    if z0 > -11:
                        if not ore_move_to(x0, y0, size) or not ore_dig_to(-11):
                            return
                        continue
                    break
                if res[0] == -1:
                    voronoi_steps += 1
                    if not ore_move_to(res[1], res[2], size):
                        return
                    just_mined = False
                    continue
                target = res
            voronoi_steps = 0
            tx, ty, tz = target
            if z0 > -16:
                if not ore_move_to(tx, ty, size):
                    return
            elif not ore_approach_target(tx, ty, tz, size, gq, ores, gd, ib):
                return
            z_arr = get_pos_z()
            g_arr = get_ground_type()
            if g_arr != gq and z_arr <= tz:
                tried[tx * size + ty] = tz
                just_mined = False
                continue
            if z_arr > -16:
                for _ in range(z_arr + 16):
                    dig()
                z_arr = -16
            if z_arr > -32:
                iron_cap = (goal - cur_q) // 12 + 10
                if iron_cap > 60:
                    iron_cap = 60
                if num_items(ii) >= iron_cap:
                    for _ in range(z_arr + 32):
                        dig()
                else:
                    if z_arr == -16:
                        for _ in range(8):
                            dig()
                            dig()
                            if num_items(ii) < iron_cap:
                                if get_ground_type(East) == gi or get_ground_type(West) == gi or get_ground_type(North) == gi or get_ground_type(South) == gi:
                                    ore_harvest_adj_iron(size, iron_cap)
                    else:
                        for layer in (-18, -20, -22, -24, -26, -28, -30, -32):
                            while get_pos_z() > layer:
                                dig()
                            if num_items(ii) < iron_cap:
                                if get_ground_type(East) == gi or get_ground_type(West) == gi or get_ground_type(North) == gi or get_ground_type(South) == gi:
                                    ore_harvest_adj_iron(size, iron_cap)
            while get_ground_type() != gq and get_pos_z() > tz:
                if not dig():
                    return
            if get_ground_type() == gq:
                while get_ground_type() == gq:
                    dig()
                    cur_q += 8
                    if cur_q >= goal:
                        break
                just_mined = True
            else:
                tried[tx * size + ty] = get_pos_z()
                just_mined = False
        quick_print("ores_cycle", cycle, cur_q - before, get_time(), cur_q, num_items(ii))
    quick_print("ores_failed", "cycle_limit", get_time())


def ore_first(points, east, r0, spheres):
    if len(points) == 1:
        return points[0]
    if not dig():
        return None
    if not move(East):
        return None
    z1 = get_pos_z()
    d1 = prospect_quartz()
    if d1 == None:
        r1 = 1025
    else:
        r1 = (d1 * d1 + 0.5) // 1
    spheres.append((1, 0, z1, r1))
    hit = None
    for x, y, z in points:
        if (x - 1) ** 2 + y * y + (z - z1) ** 2 >= r1:
            if hit != None:
                hit = None
                break
            hit = (x, y, z)
    if hit != None:
        return hit
    if z1 == -1 and r1 in east:
        for x, y, z in east[r1]:
            if x * x + y * y + (z + 1) ** 2 >= r0:
                if hit != None:
                    return None
                hit = (x, y, z)
    return hit


def ore_harvest_adj_iron(size, cap_iron):
    ox = get_pos_x()
    oy = get_pos_y()
    for d_dir, rev_dir, dx, dy in ((East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)):
        if num_items(Items.Iron) >= cap_iron:
            break
        nx = ox + dx
        ny = oy + dy
        if nx < 0 or nx >= size or ny < 0 or ny >= size:
            continue
        if get_ground_type(d_dir) == Grounds.Iron:
            if not move(d_dir):
                return
            while get_ground_type() == Grounds.Iron and num_items(Items.Iron) < cap_iron:
                if not dig():
                    return
            if not move(rev_dir):
                return


def ore_est_dig_h(z_top, z_bot, h_top):
    if z_top <= z_bot:
        return 0
    total = 0
    z = z_top
    if z > -16:
        end_d = z_bot
        if end_d < -16:
            end_d = -16
        total += z - end_d
        z = end_d
    if z > -32 and z > z_bot:
        end_r = z_bot
        if end_r < -32:
            end_r = -32
        total += 2 * (z - end_r)
        z = end_r
    if z > z_bot:
        n_c2 = z - z_bot
        if z_top <= -32:
            total += h_top * n_c2
        else:
            total += 7 * n_c2
    return total


def ore_approach_target(tx, ty, tz, size, gq, ores, gd, ib):
    cx = get_pos_x()
    cy = get_pos_y()
    z_cur = get_pos_z()
    dist_nw = abs(tx - cx) + abs(ty - cy)
    if not dist_nw:
        return True
    for _ in range(2):
        if z_cur + dist_nw <= tz:
            break
        best_d = None
        best_gain = 0
        base_v = z_cur + dist_nw
        if cx + 1 < size:
            nd = abs(tx - cx - 1) + abs(ty - cy)
            g = base_v - get_pos_z(East) - nd
            if g > best_gain and (nd < dist_nw or g >= 2):
                best_gain = g
                best_d = East
                bnx = cx + 1
                bny = cy
        if cx > 0:
            nd = abs(tx - cx + 1) + abs(ty - cy)
            g = base_v - get_pos_z(West) - nd
            if g > best_gain and (nd < dist_nw or g >= 2):
                best_gain = g
                best_d = West
                bnx = cx - 1
                bny = cy
        if cy + 1 < size:
            nd = abs(tx - cx) + abs(ty - cy - 1)
            g = base_v - get_pos_z(North) - nd
            if g > best_gain and (nd < dist_nw or g >= 2):
                best_gain = g
                best_d = North
                bnx = cx
                bny = cy + 1
        if cy > 0:
            nd = abs(tx - cx) + abs(ty - cy + 1)
            g = base_v - get_pos_z(South) - nd
            if g > best_gain and (nd < dist_nw or g >= 2):
                best_gain = g
                best_d = South
                bnx = cx
                bny = cy - 1
        if best_d == None:
            break
        if not move(best_d):
            return False
        cx = bnx
        cy = bny
        z_cur = get_pos_z()
        dist_nw = abs(tx - cx) + abs(ty - cy)
        if not dist_nw:
            return True
    if z_cur > -20 and dist_nw > 2:
        return ore_move_to(tx, ty, size)
    if cx < tx:
        dx_d = East
        rx = tx - cx
    else:
        dx_d = West
        rx = cx - tx
    if cy < ty:
        dy_d = North
        ry = ty - cy
    else:
        dy_d = South
        ry = cy - ty
    rem = rx + ry
    while rem > 1:
        z_here = get_pos_z()
        if rx and ry:
            zx = get_pos_z(dx_d)
            zy = get_pos_z(dy_d)
            if zx <= z_here + 1 or zy <= z_here + 1:
                if zx <= zy:
                    d = dx_d
                    rx -= 1
                    z_next = zx
                else:
                    d = dy_d
                    ry -= 1
                    z_next = zy
                gn = get_ground_type(d)
            else:
                gx = get_ground_type(dx_d)
                gy = get_ground_type(dy_d)
                ax = gx not in ores
                ay = gy not in ores
                if (ax and not ay) or (ax == ay and zx <= zy):
                    d = dx_d
                    rx -= 1
                    z_next = zx
                    gn = gx
                else:
                    d = dy_d
                    ry -= 1
                    z_next = zy
                    gn = gy
        elif rx:
            d = dx_d
            rx -= 1
            z_next = get_pos_z(dx_d)
            gn = get_ground_type(dx_d)
        else:
            d = dy_d
            ry -= 1
            z_next = get_pos_z(dy_d)
            gn = get_ground_type(dy_d)
        if z_here + rem <= -16:
            z_want = z_here + 1
            need_z = tz - rem + 1
            if z_want < need_z:
                z_want = need_z
            if z_next > z_want:
                k = z_want - z_here
                if k <= 12 and gn not in ores and get_ground_type() != gq and num_items(ib) >= k:
                    ok = True
                    for _ in range(k):
                        if not place(gd):
                            ok = False
                            break
                    if ok:
                        if not dig():
                            return False
        if not move(d):
            return False
        rem -= 1
    if rx:
        d = dx_d
    else:
        d = dy_d
    z_here = get_pos_z()
    z_next = get_pos_z(d)
    gn = get_ground_type(d)
    z_want = z_here + 1
    if z_want < tz:
        z_want = tz
    if z_next > z_want and gn not in ores and get_ground_type() != gq:
        k = z_want - z_here
        if num_items(ib) >= k:
            if z_next <= -32:
                est_h = get_hardness(d) * (z_next - z_want)
            else:
                est_h = ore_est_dig_h(z_next, z_want, get_hardness(d))
            if 85 * k + 100 < 100 * est_h:
                ok = True
                for _ in range(k):
                    if not place(gd):
                        ok = False
                        break
                if ok:
                    if not dig():
                        return False
                z_here = get_pos_z()
                z_next = get_pos_z(d)
                gn = get_ground_type(d)
    while z_next > tz and z_here >= tz and z_next <= z_here + 1:
        if gn in ores or get_ground_type() == gq:
            break
        if get_hardness() < get_hardness(d):
            prev_zn = z_next
            if not dig():
                return False
            z_here = get_pos_z()
            z_next = get_pos_z(d)
            if z_next >= prev_zn:
                break
            gn = get_ground_type(d)
        else:
            break
    if not move(d):
        return False
    return True


def ore_fund(goal_iron, size, deadline, do_clear):
    for cycle in range(16):
        if num_items(Items.Iron) >= goal_iron:
            return True
        if get_time() > deadline:
            return False
        if do_clear or cycle > 0:
            clear()
        for cx, cy in ((0, 0), (4, 4), (0, 4), (4, 0)):
            if num_items(Items.Coal) >= 6:
                break
            if not ore_move_to(cx, cy, size) or not ore_dig_to(-16):
                return False
        for vein_step in range(12):
            if num_items(Items.Iron) >= goal_iron or num_items(Items.Coal) < 1:
                break
            reached = False
            for _ in range(2 * size):
                if num_items(Items.Coal) < 1:
                    break
                direction = prospect_iron()
                if direction == None:
                    reached = True
                    break
                if not move(direction):
                    return False
            if not reached:
                break
            found = False
            for _ in range(34):
                if num_items(Items.Iron) >= goal_iron:
                    return True
                if get_ground_type() == Grounds.Iron:
                    if not dig():
                        return False
                    found = True
                    ore_harvest_adj_iron(size, goal_iron)
                elif found or get_pos_z() <= -32:
                    break
                else:
                    if not dig():
                        return False
            if not found:
                break
        quick_print("ores_fund", cycle, num_items(Items.Coal), num_items(Items.Iron), get_time())
    return num_items(Items.Iron) >= goal_iron


def ore_track_shift(x0, y0, z0, r0, size, spheres, gq, gi, gc):
    if r0 == 1:
        if x0 + 1 < size:
            dx_dir = East
            back_x = West
            nx = x0 + 1
            ox = x0 - 1
        else:
            dx_dir = West
            back_x = East
            nx = x0 - 1
            ox = x0 + 1
        if not move(dx_dir):
            return None
        if get_ground_type() == gq:
            return (nx, y0, get_pos_z())
        z1 = get_pos_z()
        d1 = prospect_quartz()
        if d1 == None:
            return None
        r1 = (d1 * d1 + 0.5) // 1
        spheres.append((nx, y0, z1, r1))
        dz1 = z0 - z1
        if r1 <= dz1 * dz1:
            return (nx, y0, z0)
        if ox >= 0 and ox < size and (r1 == 4 + dz1 * dz1 or r1 == 4):
            if not move(back_x):
                return None
            if get_pos_z() == z0 and get_pos_z(back_x) == z0 + 1:
                gn = get_ground_type(back_x)
                if gn != gq and gn != gi and gn != gc and get_ground_type() != gq:
                    if get_hardness() < get_hardness(back_x):
                        if not dig():
                            return None
            return (ox, y0, z0)
        if not move(back_x):
            return None
        if y0 + 1 < size:
            dy_dir = North
            back_y = South
            ny = y0 + 1
            oy = y0 - 1
        else:
            dy_dir = South
            back_y = North
            ny = y0 - 1
            oy = y0 + 1
        if not move(dy_dir):
            return None
        if get_ground_type() == gq:
            return (x0, ny, get_pos_z())
        z2 = get_pos_z()
        d2 = prospect_quartz()
        if d2 == None:
            return None
        r2 = (d2 * d2 + 0.5) // 1
        spheres.append((x0, ny, z2, r2))
        dz2 = z0 - z2
        if r2 <= dz2 * dz2:
            return (x0, ny, z0)
        if oy >= 0 and oy < size and (r2 == 4 + dz2 * dz2 or r2 == 4):
            if not move(back_y):
                return None
            if get_pos_z() == z0 and get_pos_z(back_y) == z0 + 1:
                gn = get_ground_type(back_y)
                if gn != gq and gn != gi and gn != gc and get_ground_type() != gq:
                    if get_hardness() < get_hardness(back_y):
                        if not dig():
                            return None
            return (x0, oy, z0)
        return (x0, y0, z0 - 1)
    if r0 == 2:
        if x0 + 1 < size:
            dx_dir = East
            nx = x0 + 1
            ox = x0 - 1
        else:
            dx_dir = West
            nx = x0 - 1
            ox = x0 + 1
        if not move(dx_dir):
            return None
        z1 = get_pos_z()
        d1 = prospect_quartz()
        if d1 == None:
            return None
        r1 = (d1 * d1 + 0.5) // 1
        spheres.append((nx, y0, z1, r1))
        dz1 = z0 - z1
        if r1 == 1 or r1 == 1 + dz1 * dz1:
            tx = nx
        elif ox >= 0 and ox < size and (r1 == 5 or r1 == 5 + dz1 * dz1):
            tx = ox
        else:
            return None
        if y0 + 1 < size:
            ny = y0 + 1
            oy = y0 - 1
        else:
            ny = y0 - 1
            oy = y0 + 1
        if not ore_move_to(x0, ny, size):
            return None
        z2 = get_pos_z()
        d2 = prospect_quartz()
        if d2 == None:
            return None
        r2 = (d2 * d2 + 0.5) // 1
        spheres.append((x0, ny, z2, r2))
        dz2 = z0 - z2
        if r2 == 1 or r2 == 1 + dz2 * dz2:
            ty = ny
        elif oy >= 0 and oy < size and (r2 == 5 or r2 == 5 + dz2 * dz2):
            ty = oy
        else:
            return None
        if ty == ny:
            if get_pos_z() > z0:
                if tx > x0:
                    td = East
                else:
                    td = West
                z_td = get_pos_z(td)
                if z_td > z0 + 2 or (z_td == z0 + 2 and get_hardness() < get_hardness(td)):
                    if not dig():
                        return None
        else:
            if not ore_move_to(tx, y0, size):
                return None
            if get_pos_z() > z0:
                if ty > y0:
                    td = North
                else:
                    td = South
                z_td = get_pos_z(td)
                if z_td > z0 + 2 or (z_td == z0 + 2 and get_hardness() < get_hardness(td)):
                    if not dig():
                        return None
        return (tx, ty, z0)
    return None


def ore_triangulate(x0, y0, z0, r0, size, spheres, tried, allow_escape, gq, ii):
    if x0 + 1 < size:
        nx1 = x0 + 1
        dx_dir = East
        back_x = West
    else:
        nx1 = x0 - 1
        dx_dir = West
        back_x = East
    if y0 + 1 < size:
        ny2 = y0 + 1
        dy_dir = North
    else:
        ny2 = y0 - 1
        dy_dir = South

    if not move(dx_dir):
        return None
    if get_ground_type() == gq:
        return (nx1, y0, get_pos_z())
    z1 = get_pos_z()
    d1 = prospect_quartz()
    if d1 == None:
        return None
    r1 = (d1 * d1 + 0.5) // 1
    spheres.append((nx1, y0, z1, r1))

    if z0 > -32:
        if not move(dy_dir):
            return None
        z2 = get_pos_z()
        if get_ground_type() == gq:
            return (nx1, ny2, z2)
        d2 = prospect_quartz()
        if d2 == None:
            return None
        r2 = (d2 * d2 + 0.5) // 1
        spheres.append((nx1, ny2, z2, r2))
        p = ore_solve_l_shape(nx1, y0, z1, r1, x0, z0, r0, ny2, z2, r2, size, tried)
        if p != None:
            return p
        if not move(back_x):
            return None
        z3 = get_pos_z()
        if get_ground_type() == gq:
            return (x0, ny2, z3)
        d3 = prospect_quartz()
        if d3 == None:
            return None
        r3 = (d3 * d3 + 0.5) // 1
        spheres.append((x0, ny2, z3, r3))
        p = ore_solve_l_shape(x0, y0, z0, r0, nx1, z1, r1, ny2, z3, r3, size, tried)
        if p != None:
            if (p[0] - nx1) ** 2 + (p[1] - ny2) ** 2 + (p[2] - z2) ** 2 >= r2:
                return p
        p = ore_solve_l_shape(x0, ny2, z3, r3, nx1, z2, r2, y0, z0, r0, size, tried)
        if p != None:
            if (p[0] - nx1) ** 2 + (p[1] - y0) ** 2 + (p[2] - z1) ** 2 >= r1:
                return p
        p = ore_solve_l_shape(nx1, ny2, z2, r2, x0, z3, r3, y0, z1, r1, size, tried)
        if p != None:
            if (p[0] - x0) ** 2 + (p[1] - y0) ** 2 + (p[2] - z0) ** 2 >= r0:
                return p
        if allow_escape and num_items(ii) >= 9:
            return ore_voronoi_escape(x0, y0, r0, nx1, y0, r1, x0, ny2, r3, nx1, ny2, r2, size)
        return ore_fallback_sphere(x0, y0, z0, r0, nx1, y0, z1, r1, x0, ny2, z3, r3, nx1, ny2, z2, r2, size, spheres, tried)

    if not move(back_x):
        return None
    if not move(dy_dir):
        return None
    if get_ground_type() == gq:
        return (x0, ny2, get_pos_z())
    z2 = get_pos_z()
    d2 = prospect_quartz()
    if d2 == None:
        return None
    r2 = (d2 * d2 + 0.5) // 1
    spheres.append((x0, ny2, z2, r2))

    p = ore_solve_l_shape(x0, y0, z0, r0, nx1, z1, r1, ny2, z2, r2, size, tried)
    if p != None:
        return p

    if not move(dx_dir):
        return None
    z3 = get_pos_z()
    if get_ground_type() == gq:
        return (nx1, ny2, z3)
    d3 = prospect_quartz()
    if d3 == None:
        return None
    r3 = (d3 * d3 + 0.5) // 1
    spheres.append((nx1, ny2, z3, r3))

    p = ore_solve_l_shape(nx1, ny2, z3, r3, x0, z2, r2, y0, z1, r1, size, tried)
    if p != None:
        if (p[0] - x0) ** 2 + (p[1] - y0) ** 2 + (p[2] - z0) ** 2 >= r0:
            return p
    p = ore_solve_l_shape(nx1, y0, z1, r1, x0, z0, r0, ny2, z3, r3, size, tried)
    if p != None:
        if (p[0] - x0) ** 2 + (p[1] - ny2) ** 2 + (p[2] - z2) ** 2 >= r2:
            return p
    p = ore_solve_l_shape(x0, ny2, z2, r2, nx1, z3, r3, y0, z0, r0, size, tried)
    if p != None:
        if (p[0] - nx1) ** 2 + (p[1] - y0) ** 2 + (p[2] - z1) ** 2 >= r1:
            return p
    if allow_escape and num_items(ii) >= 9:
        return ore_voronoi_escape(x0, y0, r0, nx1, y0, r1, x0, ny2, r2, nx1, ny2, r3, size)
    return ore_fallback_sphere(x0, y0, z0, r0, nx1, y0, z1, r1, x0, ny2, z2, r2, nx1, ny2, z3, r3, size, spheres, tried)


def ore_voronoi_escape(x0, y0, r0, x1, y1, r1, x2, y2, r2, x3, y3, r3, size):
    bx = x0
    by = y0
    br = r0
    if r1 < br:
        bx = x1
        by = y1
        br = r1
    if r2 < br:
        bx = x2
        by = y2
        br = r2
    if r3 < br:
        bx = x3
        by = y3
        br = r3
    if bx == x0 and x0 != x1:
        tx = bx + (x0 - x1)
    else:
        tx = bx + (x1 - x0)
    if by == y0 and y0 != y2:
        ty = by + (y0 - y2)
    else:
        ty = by + (y2 - y0)
    if tx < 0:
        tx = 0
    if tx >= size:
        tx = size - 1
    if ty < 0:
        ty = 0
    if ty >= size:
        ty = size - 1
    if tx == x0 and ty == y0:
        tx = bx
        ty = by
    return (-1, tx, ty)


def ore_fallback_sphere(x0, y0, z0, r0, x1, y1, z1, r1, x2, y2, z2, r2, x3, y3, z3, r3, size, spheres, tried):
    best = None
    best_score = 100000000
    n_sp = len(spheres)
    start_sp = n_sp - 8
    if start_sp < 0:
        start_sp = 0
    for x in range(size):
        dx = x - x0
        dx2 = dx * dx
        if dx2 > r0:
            continue
        for y in range(size):
            dy = y - y0
            sq = r0 - dx2 - dy * dy
            if sq < 0:
                continue
            dz = (sq ** 0.5 + 0.5) // 1
            if dz * dz != sq:
                continue
            tk = x * size + y
            for z in (z0 - dz, z0 + dz):
                if z > -32 or z < -47:
                    continue
                if tk in tried and z >= tried[tk]:
                    continue
                valid = True
                for i in range(start_sp, n_sp):
                    sx, sy, sz, sr = spheres[i]
                    if (x - sx) ** 2 + (y - sy) ** 2 + (z - sz) ** 2 < sr:
                        valid = False
                        break
                if not valid:
                    continue
                score = (x - x1) ** 2 + (y - y1) ** 2 + (z - z1) ** 2 - r1
                score += (x - x2) ** 2 + (y - y2) ** 2 + (z - z2) ** 2 - r2
                score += (x - x3) ** 2 + (y - y3) ** 2 + (z - z3) ** 2 - r3
                if score < best_score:
                    best_score = score
                    best = (x, y, z)
    return best


def ore_solve_l_shape(x0, y0, z0, r0, x1, z1, r1, y2, z2, r2, size, tried):
    dx1 = x1 - x0
    dy2 = y2 - y0
    sx_sum = x0 + x1
    sy_sum = y0 + y2
    drx = r0 - r1
    dry = r0 - r2

    if z0 <= -32 and z1 <= -32 and z2 <= -32:
        nx2 = sx_sum + dx1 * drx
        if not (nx2 % 2):
            x = nx2 // 2
            if x >= 0 and x < size:
                ny2 = sy_sum + dy2 * dry
                if not (ny2 % 2):
                    y = ny2 // 2
                    if y >= 0 and y < size:
                        dx = x - x0
                        dy = y - y0
                        if dx * dx + dy * dy == r0:
                            tk = x * size + y
                            if not (tk in tried and z0 >= tried[tk]):
                                return (x, y, z0)

    z0_sq = z0 * z0
    bx2 = sx_sum + dx1 * (drx - z0_sq + z1 * z1)
    if bx2 % 2:
        return None
    by2 = sy_sum + dy2 * (dry - z0_sq + z2 * z2)
    if by2 % 2:
        return None
    bx = bx2 // 2
    by = by2 // 2
    mx = dx1 * (z0 - z1)
    my = dy2 * (z0 - z2)
    if z0 > -32:
        z_end = -40
    else:
        z_end = -48
    if not mx and not my:
        if bx < 0 or bx >= size or by < 0 or by >= size:
            return None
        dx = bx - x0
        dy = by - y0
        sq = r0 - dx * dx - dy * dy
        if sq < 0:
            return None
        dz = (sq ** 0.5 + 0.5) // 1
        if dz * dz != sq:
            return None
        tk = bx * size + by
        for z in (z0 - dz, z0 + dz):
            if z <= -32 and z >= -47:
                if not (tk in tried and z >= tried[tk]):
                    return (bx, by, z)
        return None
    ux = bx + mx * z0 - x0
    uy = by + my * z0 - y0
    a = mx * mx + my * my + 1
    b = ux * mx + uy * my
    c = ux * ux + uy * uy - r0
    discriminant = b * b - a * c
    if discriminant < 0:
        return None
    root = (discriminant ** 0.5 + 0.5) // 1
    if root * root != discriminant:
        return None
    for numerator in (root - b, -root - b):
        if numerator % a:
            continue
        z = z0 + numerator // a
        if z > -32 or z <= z_end:
            continue
        x = bx + mx * z
        if x < 0 or x >= size:
            continue
        y = by + my * z
        if y < 0 or y >= size:
            continue
        tk = x * size + y
        if not (tk in tried and z >= tried[tk]):
            return (x, y, z)
    return None


def ore_dig_to(depth):
    while get_pos_z() > depth:
        if not dig():
            return False
    return True


def ore_move_to(tx, ty, size):
    return mc_go(tx * 17 + ty)


# ====================================================================
# Movement utilities | World size: 8
# ====================================================================

# movement.move_block(8, checked=True)
def mc_go(destination, current=get_pos_x() * 17 + get_pos_y()):
    for direction in mc_world8_direction_policy[destination - current]:
        if not move(direction):
            return False
    return True

mc__ = None
mc_e = East
mc_n = North
mc_w = West
mc_s = South
mc_stay = ()
mc_n1 = (mc_n,)
mc_n2 = (mc_n,mc_n)
mc_n3 = (mc_n,mc_n,mc_n)
mc_n4 = (mc_n,mc_n,mc_n,mc_n)
mc_s3 = (mc_s,mc_s,mc_s)
mc_s2 = (mc_s,mc_s)
mc_s1 = (mc_s,)
mc_e1n1 = (mc_e,mc_n)
mc_e1n2 = (mc_e,mc_n,mc_n)
mc_e1n3 = (mc_e,mc_n,mc_n,mc_n)
mc_e1n4 = (mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e1s3 = (mc_e,mc_s,mc_s,mc_s)
mc_e1s2 = (mc_e,mc_s,mc_s)
mc_e1s1 = (mc_e,mc_s)
mc_e2n1 = (mc_e,mc_e,mc_n)
mc_e2n2 = (mc_e,mc_e,mc_n,mc_n)
mc_e2n3 = (mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e2n4 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e2s3 = (mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e2s2 = (mc_e,mc_e,mc_s,mc_s)
mc_e2s1 = (mc_e,mc_e,mc_s)
mc_e3n1 = (mc_e,mc_e,mc_e,mc_n)
mc_e3n2 = (mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e3n3 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e3n4 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e3s3 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e3s2 = (mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e3s1 = (mc_e,mc_e,mc_e,mc_s)
mc_e4n1 = (mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e4n2 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e4n3 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e4n4 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e4s3 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e4s2 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e4s1 = (mc_e,mc_e,mc_e,mc_e,mc_s)
mc_w3n1 = (mc_w,mc_w,mc_w,mc_n)
mc_w3n2 = (mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w3n3 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w3n4 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w3s3 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w3s2 = (mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w3s1 = (mc_w,mc_w,mc_w,mc_s)
mc_w2n1 = (mc_w,mc_w,mc_n)
mc_w2n2 = (mc_w,mc_w,mc_n,mc_n)
mc_w2n3 = (mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w2n4 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w2s3 = (mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w2s2 = (mc_w,mc_w,mc_s,mc_s)
mc_w2s1 = (mc_w,mc_w,mc_s)
mc_w1n1 = (mc_w,mc_n)
mc_w1n2 = (mc_w,mc_n,mc_n)
mc_w1n3 = (mc_w,mc_n,mc_n,mc_n)
mc_w1n4 = (mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w1s3 = (mc_w,mc_s,mc_s,mc_s)
mc_w1s2 = (mc_w,mc_s,mc_s)
mc_w1s1 = (mc_w,mc_s)
mc_world8_direction_policy = (
    mc_stay,mc_n1,mc_n2,mc_n3,mc_n4,mc_s3,mc_s2,mc_s1,mc__,mc__,mc_e1n1,mc_e1n2,mc_e1n3,mc_e1n4,mc_e1s3,mc_e1s2,mc_e1s1,
    (mc_e,),mc_e1n1,mc_e1n2,mc_e1n3,mc_e1n4,mc_e1s3,mc_e1s2,mc_e1s1,mc__,mc__,mc_e2n1,mc_e2n2,mc_e2n3,mc_e2n4,mc_e2s3,mc_e2s2,mc_e2s1,
    (mc_e,mc_e),mc_e2n1,mc_e2n2,mc_e2n3,mc_e2n4,mc_e2s3,mc_e2s2,mc_e2s1,mc__,mc__,mc_e3n1,mc_e3n2,mc_e3n3,mc_e3n4,mc_e3s3,mc_e3s2,mc_e3s1,
    (mc_e,mc_e,mc_e),mc_e3n1,mc_e3n2,mc_e3n3,mc_e3n4,mc_e3s3,mc_e3s2,mc_e3s1,mc__,mc__,mc_e4n1,mc_e4n2,mc_e4n3,mc_e4n4,mc_e4s3,mc_e4s2,mc_e4s1,
    (mc_e,mc_e,mc_e,mc_e),mc_e4n1,mc_e4n2,mc_e4n3,mc_e4n4,mc_e4s3,mc_e4s2,mc_e4s1,mc__,mc__,mc_w3n1,mc_w3n2,mc_w3n3,mc_w3n4,mc_w3s3,mc_w3s2,mc_w3s1,
    (mc_w,mc_w,mc_w),mc_w3n1,mc_w3n2,mc_w3n3,mc_w3n4,mc_w3s3,mc_w3s2,mc_w3s1,mc__,mc__,mc_w2n1,mc_w2n2,mc_w2n3,mc_w2n4,mc_w2s3,mc_w2s2,mc_w2s1,
    (mc_w,mc_w),mc_w2n1,mc_w2n2,mc_w2n3,mc_w2n4,mc_w2s3,mc_w2s2,mc_w2s1,mc__,mc__,mc_w1n1,mc_w1n2,mc_w1n3,mc_w1n4,mc_w1s3,mc_w1s2,mc_w1s1,
    (mc_w,),mc_w1n1,mc_w1n2,mc_w1n3,mc_w1n4,mc_w1s3,mc_w1s2,mc_w1s1,mc__,mc__,mc_n1,mc_n2,mc_n3,mc_n4,mc_s3,mc_s2,mc_s1,
)

if __name__ == "__main__":
    lb_ores_single()
