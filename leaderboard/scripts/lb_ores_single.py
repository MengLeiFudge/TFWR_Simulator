from __builtins__ import *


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
    for cycle in range(128):
        cur_q = num_items(iq)
        if cur_q >= goal:
            quick_print("ores_done", True, get_time(), cur_q)
            return
        rem_q = goal - cur_q
        iron_need = rem_q // 14 + 24
        if iron_need > 80:
            iron_need = 80
        if num_items(ii) < 20:
            if not ore_fund(iron_need, size, deadline):
                quick_print("ores_failed", "fund", cycle, get_time())
                return
        clear()
        before = cur_q
        if not ore_dig_to(-5):
            return
        spheres = []
        tried = {}
        just_mined = False
        voronoi_steps = 0
        for step in range(44):
            cur_q = num_items(iq)
            if cur_q >= goal:
                break
            if num_items(ii) < 5:
                break
            if get_time() > deadline:
                return
            adj = ore_check_adj_quartz(size, gq)
            if adj != None:
                tx, ty, tz = adj
                if not ore_move_to(tx, ty, size):
                    return
                if not ore_mine_quartz_col(goal, gq, iq):
                    return
                just_mined = True
                voronoi_steps = 0
                continue
            x0 = get_pos_x()
            y0 = get_pos_y()
            z0 = get_pos_z()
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
            if not ore_approach_target(tx, ty, tz, size, gq, gi, gc, gd, ib):
                return
            z_arr = get_pos_z()
            g_arr = get_ground_type()
            if g_arr != gq and z_arr <= tz:
                tried[tx * size + ty] = tz
                just_mined = False
                continue
            iron_cap = (goal - cur_q) // 12 + 24
            if iron_cap > 96:
                iron_cap = 96
            found = False
            for _ in range(52):
                g = get_ground_type()
                if g == gq:
                    if not dig():
                        return
                    found = True
                    if num_items(iq) >= goal:
                        break
                    continue
                if found or get_pos_z() <= tz:
                    break
                if not dig():
                    return
                if g == gi and num_items(ii) < iron_cap - 16:
                    ore_harvest_adj_iron(size, iron_cap)
            if found:
                just_mined = True
            else:
                tried[tx * size + ty] = get_pos_z()
                just_mined = False
        quick_print("ores_cycle", cycle, num_items(iq) - before, get_time(), num_items(iq), num_items(ii))
    quick_print("ores_failed", "cycle_limit", get_time())


def ore_check_adj_quartz(size, gq):
    x = get_pos_x()
    y = get_pos_y()
    if x + 1 < size and get_ground_type(East) == gq:
        return (x + 1, y, get_pos_z(East))
    if x > 0 and get_ground_type(West) == gq:
        return (x - 1, y, get_pos_z(West))
    if y + 1 < size and get_ground_type(North) == gq:
        return (x, y + 1, get_pos_z(North))
    if y > 0 and get_ground_type(South) == gq:
        return (x, y - 1, get_pos_z(South))
    return None


def ore_mine_quartz_col(goal, gq, iq):
    for _ in range(52):
        if get_ground_type() == gq:
            if not dig():
                return False
            if num_items(iq) >= goal:
                return True
        else:
            break
    return True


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
            total += h_top + 7 * (n_c2 - 1)
        else:
            total += 7 * n_c2
    return total


def ore_approach_target(tx, ty, tz, size, gq, gi, gc, gd, ib):
    cx = get_pos_x()
    cy = get_pos_y()
    z_cur = get_pos_z()
    dx_nw = abs(tx - cx)
    dy_nw = abs(ty - cy)
    dist_nw = dx_nw + dy_nw
    if not dist_nw:
        return True
    for _ in range(2):
        if z_cur + dist_nw <= tz:
            break
        best_d = None
        best_gain = 0
        best_nx = cx
        best_ny = cy
        if cx + 1 < size:
            zn = get_pos_z(East)
            nd = abs(tx - (cx + 1)) + abs(ty - cy)
            g = (z_cur + dist_nw) - (zn + nd)
            if g > best_gain and (nd < dist_nw or g >= 2):
                best_gain = g
                best_d = East
                best_nx = cx + 1
                best_ny = cy
        if cx > 0:
            zn = get_pos_z(West)
            nd = abs(tx - (cx - 1)) + abs(ty - cy)
            g = (z_cur + dist_nw) - (zn + nd)
            if g > best_gain and (nd < dist_nw or g >= 2):
                best_gain = g
                best_d = West
                best_nx = cx - 1
                best_ny = cy
        if cy + 1 < size:
            zn = get_pos_z(North)
            nd = abs(tx - cx) + abs(ty - (cy + 1))
            g = (z_cur + dist_nw) - (zn + nd)
            if g > best_gain and (nd < dist_nw or g >= 2):
                best_gain = g
                best_d = North
                best_nx = cx
                best_ny = cy + 1
        if cy > 0:
            zn = get_pos_z(South)
            nd = abs(tx - cx) + abs(ty - (cy - 1))
            g = (z_cur + dist_nw) - (zn + nd)
            if g > best_gain and (nd < dist_nw or g >= 2):
                best_gain = g
                best_d = South
                best_nx = cx
                best_ny = cy - 1
        if best_d == None:
            break
        if not move(best_d):
            return False
        cx = best_nx
        cy = best_ny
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
    while rx + ry > 0:
        rem = rx + ry
        z_here = get_pos_z()
        if rx and ry:
            zx = get_pos_z(dx_d)
            zy = get_pos_z(dy_d)
            gx = get_ground_type(dx_d)
            gy = get_ground_type(dy_d)
            ax = gx != gq and gx != gi and gx != gc
            ay = gy != gq and gy != gi and gy != gc
            if zx <= z_here + 1 or zy <= z_here + 1:
                pick_x = zx <= zy
            elif ax and not ay:
                pick_x = True
            elif ay and not ax:
                pick_x = False
            else:
                pick_x = zx <= zy
            if pick_x:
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
        if gn != gq and gn != gi and gn != gc and get_ground_type() != gq:
            z_want = z_here + 1
            need_z = tz - (rem - 1)
            if z_want < need_z:
                z_want = need_z
            if z_next > z_want:
                k = z_want - z_here
                do_relay = False
                if rem == 1:
                    est_h = ore_est_dig_h(z_next, z_want, get_hardness(d))
                    if 85 * k + 100 < 100 * est_h:
                        do_relay = True
                elif z_here + rem <= -16 and k <= 12:
                    do_relay = True
                if do_relay and num_items(ib) >= k:
                    ok = True
                    for _ in range(k):
                        if not place(gd):
                            ok = False
                            break
                    if ok:
                        if not dig():
                            return False
        if rem == 1:
            z_here = get_pos_z()
            z_next = get_pos_z(d)
            gn = get_ground_type(d)
            while z_next > tz and z_here >= tz and z_next <= z_here + 1:
                if gn == gq or gn == gi or gn == gc or get_ground_type() == gq:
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


def ore_fund(goal_iron, size, deadline):
    for cycle in range(16):
        if num_items(Items.Iron) >= goal_iron:
            return True
        if get_time() > deadline:
            return False
        clear()
        for cx, cy in ((0, 0), (4, 4), (0, 4), (4, 0)):
            if num_items(Items.Coal) >= 12:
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
                if get_pos_z(td) > z0 + 1:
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
                if get_pos_z(td) > z0 + 1:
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
    for _ in range(52):
        if get_pos_z() <= depth:
            return True
        if not dig():
            return False
    return get_pos_z() <= depth


def ore_move_to(tx, ty, size):
    dx = (tx - get_pos_x()) % size
    direction = East
    if dx > size // 2:
        direction = West
        dx = size - dx
    for _ in range(dx):
        if not move(direction):
            return False
    dy = (ty - get_pos_y()) % size
    direction = North
    if dy > size // 2:
        direction = South
        dy = size - dy
    for _ in range(dy):
        if not move(direction):
            return False
    return True


if __name__ == "__main__":
    lb_ores_single()
