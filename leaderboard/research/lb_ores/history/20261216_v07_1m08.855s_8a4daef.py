from __builtins__ import *
# 完整轮时间：1:08.855（原版 C# 游戏随机 30 轮均值，SD 1.091 秒，95% 区间 1:08.447–1:09.262，范围 1:06.069–1:10.689，0 警告，2026-12-16；较上版 1:16.588 提速 7.733 秒，超越公开 #1 1:13.784 共 4.929 秒）。


def lb_ores():
    size = get_world_size()
    workers = min(size, max_drones())
    deadline = get_time() + 7200
    goal = 20000
    # 16 Pair shafts on 4x4 grid: x in {4,12,20,28}, y in {4,12,20,28} (pid = r*4 + c, wid = pid*2 + slot).
    # Partner 0 stays at (sx, sy) (0 split moves); Partner 1 splits (+4, 0) or (0, +4) (4 split moves).
    # Ordered by torus distance from (0,0) descending so farthest pairs launch first; main drone is last (wid 0 at (4,4)).
    order = (
        10, 11, 12, 13, 18, 19, 20, 21,
        2, 3, 4, 5, 8, 9, 14, 15,
        16, 17, 22, 23, 26, 27, 28, 29,
        6, 7, 24, 25, 30, 31, 1, 0
    )
    for cycle in range(128):
        cur_q = num_items(Items.Quartz)
        if cur_q >= goal:
            quick_print("ores_done", True, get_time(), cur_q)
            return
        if cycle > 0:
            clear()
        rem_q = goal - cur_q
        cur_iron = num_items(Items.Iron)
        is_final = rem_q <= 3400 and cur_iron >= 450
        if is_final:
            iron_cap = 0
            if rem_q <= 1200:
                anc_d = -12
            else:
                anc_d = -31
        else:
            anc_d = -31
            if not cycle:
                iron_cap = 1800
            else:
                iron_cap = 1500
        cycle_start = get_time()
        if is_final:
            t_clear = cycle_start + 35.0
            t_min_adapt = cycle_start + 35.0
        else:
            t_clear = cycle_start + 10.4
            t_min_adapt = cycle_start + 6.8
        ok = ore_launch(0, workers, order, size, goal, is_final, iron_cap, anc_d, t_clear, t_min_adapt, 24, deadline, True)
        if not ok:
            quick_print("ores_failed", "cycle", cycle)
            return
    quick_print("ores_failed", "cycle_limit", get_time(), num_items(Items.Quartz))


def ore_launch(lo, hi, order, size, goal, is_final, iron_cap, anc_d, t_clear, t_min_adapt, min_active, deadline, is_main):
    if hi - lo == 1:
        return ore_worker(order[lo], size, goal, is_final, iron_cap, anc_d, t_clear, t_min_adapt, min_active, deadline, is_main)
    mid = (lo + hi) // 2
    handle = spawn_drone(ore_launch, lo, mid, order, size, goal, is_final, iron_cap, anc_d, t_clear, t_min_adapt, min_active, deadline, False)
    if handle == None:
        return False
    return ore_launch(mid, hi, order, size, goal, is_final, iron_cap, anc_d, t_clear, t_min_adapt, min_active, deadline, is_main)


def ore_pair_xy(wid, size):
    pid = wid // 2
    slot = wid % 2
    r = pid // 4
    c = pid % 4
    sx = c * 8 + 4
    sy = r * 8 + 4
    if slot == 0:
        return (sx, sy, sx, sy)
    if (r + c) % 2 == 0:
        return (sx, sy, (sx + 4) % size, sy)
    return (sx, sy, sx, (sy + 4) % size)


def ore_finish_now(goal):
    if num_items(Items.Quartz) >= goal:
        clear()
        return True
    return False


def ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
    now = get_time()
    if now > deadline:
        return True
    if not is_final:
        if now >= t_clear:
            return True
        if now >= t_min_adapt and num_drones() <= min_active:
            return True
    return False


def ore_harvest_iron_here_and_adj(size, cap_iron, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
    while get_ground_type() == Grounds.Iron and num_items(Items.Iron) < cap_iron:
        if ore_finish_now(goal):
            return True
        if is_main and ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
            return True
        if not dig():
            return False
    ox = get_pos_x()
    oy = get_pos_y()
    for d_dir, rev_dir, dx, dy in [(East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)]:
        if num_items(Items.Iron) >= cap_iron:
            break
        nx = ox + dx
        ny = oy + dy
        if nx < 0 or nx >= size or ny < 0 or ny >= size:
            continue
        if get_ground_type(d_dir) == Grounds.Iron:
            if not move(d_dir):
                return False
            while get_ground_type() == Grounds.Iron and num_items(Items.Iron) < cap_iron:
                if ore_finish_now(goal):
                    return True
                if is_main and ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
                    return True
                if not dig():
                    return False
            hx = get_pos_x()
            hy = get_pos_y()
            for d2, r2, dx2, dy2 in [(East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)]:
                if num_items(Items.Iron) >= cap_iron:
                    break
                nx2 = hx + dx2
                ny2 = hy + dy2
                if nx2 < 0 or nx2 >= size or ny2 < 0 or ny2 >= size:
                    continue
                if get_ground_type(d2) == Grounds.Iron:
                    if not move(d2):
                        return False
                    while get_ground_type() == Grounds.Iron and num_items(Items.Iron) < cap_iron:
                        if ore_finish_now(goal):
                            return True
                        if is_main and ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
                            return True
                        if not dig():
                            return False
                    if not move(r2):
                        return False
            if not move(rev_dir):
                return False
    return False


def ore_sweep_crater_iron(size, cap_iron, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
    if num_items(Items.Iron) >= cap_iron:
        return False
    if get_ground_type() == Grounds.Iron:
        return ore_harvest_iron_here_and_adj(size, cap_iron, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline)
    x = get_pos_x()
    y = get_pos_y()
    if x + 1 < size and get_ground_type(East) == Grounds.Iron:
        return ore_harvest_iron_here_and_adj(size, cap_iron, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline)
    if x > 0 and get_ground_type(West) == Grounds.Iron:
        return ore_harvest_iron_here_and_adj(size, cap_iron, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline)
    if y + 1 < size and get_ground_type(North) == Grounds.Iron:
        return ore_harvest_iron_here_and_adj(size, cap_iron, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline)
    if y > 0 and get_ground_type(South) == Grounds.Iron:
        return ore_harvest_iron_here_and_adj(size, cap_iron, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline)
    return False


def ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline):
    if num_items(Items.Quartz) >= goal:
        return True
    if not is_main:
        return True
    if is_final:
        while num_items(Items.Quartz) < goal and num_drones() > 1 and get_time() < deadline:
            continue
        if num_items(Items.Quartz) >= goal:
            clear()
        return True
    while num_items(Items.Quartz) < goal and get_time() < t_clear and get_time() < deadline:
        if get_time() >= t_min_adapt and num_drones() <= min_active:
            break
    if num_items(Items.Quartz) >= goal:
        clear()
    return True


def ore_worker(wid, size, goal, is_final, iron_cap, anc_d, t_clear, t_min_adapt, min_active, deadline, is_main):
    sx, sy, spx, spy = ore_pair_xy(wid, size)
    if not ore_move_to(sx, sy, size):
        return False

    # Cooperative 2x Domino Jackhammer down to anc_d (-31 or -12).
    my_coal = 0
    for _ in range(34):
        if get_pos_z() <= anc_d:
            break
        if ore_finish_now(goal):
            return True
        g = get_ground_type()
        if g == Grounds.Coal:
            my_coal += 2
        if get_pos_z() <= anc_d:
            break
        if not dig():
            return False
        if g == Grounds.Iron and iron_cap > 0 and num_items(Items.Iron) < iron_cap:
            if ore_harvest_iron_here_and_adj(size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
                return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)

    if get_pos_x() != spx or get_pos_y() != spy:
        dx = (spx - get_pos_x()) % size
        xdir = East
        if dx > size // 2:
            xdir = West
            dx = size - dx
        for _ in range(dx):
            if iron_cap > 0 and num_items(Items.Iron) < iron_cap:
                if ore_sweep_crater_iron(size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
                    return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
            if not move(xdir):
                return False
        dy = (spy - get_pos_y()) % size
        ydir = North
        if dy > size // 2:
            ydir = South
            dy = size - dy
        for _ in range(dy):
            if iron_cap > 0 and num_items(Items.Iron) < iron_cap:
                if ore_sweep_crater_iron(size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
                    return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
            if not move(ydir):
                return False

    if iron_cap > 0 and num_items(Items.Iron) < iron_cap:
        if ore_sweep_crater_iron(size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
            return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)

    if iron_cap > 0 and num_items(Items.Iron) < 280:
        pdir = East
        if wid % 2 == 1:
            pdir = West
        for _ in range(4):
            if num_items(Items.Iron) >= 500:
                break
            if not move(pdir):
                return False
            if ore_sweep_crater_iron(size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
                return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
        if num_items(Items.Iron) < 160 and my_coal >= 2:
            reached = False
            while my_coal > 0 and num_items(Items.Iron) < iron_cap:
                d = prospect_iron()
                my_coal -= 1
                if d == None:
                    reached = True
                    break
                if not move(d):
                    return False
            if reached:
                found_i = False
                for _ in range(34):
                    if num_items(Items.Iron) >= iron_cap:
                        break
                    g = get_ground_type()
                    if g == Grounds.Iron:
                        if ore_finish_now(goal):
                            return True
                        if not dig():
                            return False
                        found_i = True
                        ore_harvest_iron_here_and_adj(size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline)
                    elif found_i or get_pos_z() <= -32:
                        break
                    else:
                        if not dig():
                            return False

    tried = {}
    just_mined = False
    fails = 0
    skips = 0
    veins = 0
    for step in range(44):
        if ore_finish_now(goal):
            return True
        if is_main and ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
            return True
        if get_time() > deadline:
            return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
        if num_items(Items.Iron) < 32:
            if not is_final and get_time() < t_clear - 1.5:
                pdir = East
                if wid % 2 == 1:
                    pdir = West
                for _ in range(4):
                    if not move(pdir):
                        return False
                    ore_sweep_crater_iron(size, max(iron_cap, 600), goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline)
                    if num_items(Items.Iron) >= 64:
                        break
                if num_items(Items.Iron) >= 32:
                    continue
            return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)

        direction = ore_adjacent_quartz(size)
        if direction != None:
            if not move(direction):
                return False
            for _ in range(20):
                if get_ground_type() == Grounds.Quartz:
                    if ore_finish_now(goal):
                        return True
                    if is_main and ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
                        return True
                    if not dig():
                        return False
                else:
                    break
            just_mined = True
            veins += 1
            fails = 0
            skips = 0
            continue

        x0 = get_pos_x()
        y0 = get_pos_y()
        z0 = get_pos_z()
        d0 = ore_probe_quartz()
        if d0 == None:
            if z0 > -11:
                if not ore_dig_to(-11, goal):
                    return False
                continue
            return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
        r0 = (d0 * d0 + 0.5) // 1
        if not is_final and veins >= 1 and z0 <= -32 and r0 > 225:
            return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)

        target = None
        if just_mined and r0 <= 2:
            target = ore_track_shift(x0, y0, z0, r0, size)
            just_mined = False
            if target == None:
                x0 = get_pos_x()
                y0 = get_pos_y()
                z0 = get_pos_z()
                d0 = ore_probe_quartz()
                if d0 == None:
                    return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
                r0 = (d0 * d0 + 0.5) // 1
        if target == None:
            res = ore_triangulate(x0, y0, z0, r0, size, tried)
            if res == None:
                if z0 > -11:
                    if not ore_move_to(x0, y0, size) or not ore_dig_to(-11, goal):
                        return False
                    continue
                return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
            if res[0] == -1:
                fails += 1
                if fails >= 6:
                    return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
                if not ore_move_to(res[1], res[2], size):
                    return False
                just_mined = False
                continue
            target = res

        fails = 0
        tx, ty, tz = target
        status = ore_approach_target(tx, ty, tz, size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline)
        if status == 1:
            return True
        if not status:
            return False

        if get_pos_z() < tz and get_ground_type() != Grounds.Quartz:
            tried[(tx, ty)] = get_pos_z()
            skips += 1
            just_mined = False
            if skips >= 5:
                return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
            jx = tx
            jy = ty
            if not ((wid + skips) % 2):
                jx = (tx + 3 * (1 - 2 * ((wid // 2) % 2))) % size
            else:
                jy = (ty + 3 * (1 - 2 * ((wid // 4) % 2))) % size
            if not ore_move_to(jx, jy, size):
                return False
            continue

        found = False
        for _ in range(52):
            g = get_ground_type()
            if g == Grounds.Quartz:
                if ore_finish_now(goal):
                    return True
                if is_main and ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
                    return True
                if not dig():
                    return False
                found = True
                continue
            if found or get_pos_z() < tz:
                break
            if ore_finish_now(goal):
                return True
            if is_main and ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
                return True
            if not dig():
                return False
            if g == Grounds.Iron and iron_cap > 0 and num_items(Items.Iron) < iron_cap - 200:
                if ore_harvest_iron_here_and_adj(size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
                    return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
        if found:
            just_mined = True
            veins += 1
            skips = 0
        else:
            tried[(tx, ty)] = get_pos_z()
            skips += 1
            just_mined = False
            if skips >= 5:
                return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)
            jx = tx
            jy = ty
            if not ((wid + skips) % 2):
                jx = (tx + 3 * (1 - 2 * ((wid // 2) % 2))) % size
            else:
                jy = (ty + 3 * (1 - 2 * ((wid // 4) % 2))) % size
            if not ore_move_to(jx, jy, size):
                return False
    return ore_main_hold(is_main, is_final, goal, t_clear, t_min_adapt, min_active, deadline)


def ore_probe_quartz():
    if num_items(Items.Iron) < 32:
        return None
    return prospect_quartz()


def ore_adjacent_quartz(size):
    x = get_pos_x()
    if x + 1 < size and get_ground_type(East) == Grounds.Quartz:
        return East
    if x > 0 and get_ground_type(West) == Grounds.Quartz:
        return West
    y = get_pos_y()
    if y + 1 < size and get_ground_type(North) == Grounds.Quartz:
        return North
    if y > 0 and get_ground_type(South) == Grounds.Quartz:
        return South
    return None


def ore_approach_target(tx, ty, tz, size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
    cx = get_pos_x()
    cy = get_pos_y()
    dist_nw = abs(tx - cx) + abs(ty - cy)
    if dist_nw == 0:
        return 2
    if dist_nw > 14:
        if ore_move_to(tx, ty, size):
            return 2
        return 0
    while cx != tx or cy != ty:
        if is_main and ore_main_should_clear(t_clear, t_min_adapt, min_active, is_final, deadline):
            return 1
        if iron_cap > 0 and num_items(Items.Iron) < iron_cap - 300:
            if get_ground_type() == Grounds.Iron:
                if ore_harvest_iron_here_and_adj(size, iron_cap, goal, is_main, is_final, t_clear, t_min_adapt, min_active, deadline):
                    return 1
        if cx != tx and cy != ty:
            if cx < tx:
                dx_d = East
                nx_x = cx + 1
            else:
                dx_d = West
                nx_x = cx - 1
            if cy < ty:
                dy_d = North
                ny_y = cy + 1
            else:
                dy_d = South
                ny_y = cy - 1
            zx = get_pos_z(dx_d)
            zy = get_pos_z(dy_d)
            if zx <= zy:
                d = dx_d
                nx = nx_x
                ny = cy
                z_next = zx
            else:
                d = dy_d
                nx = cx
                ny = ny_y
                z_next = zy
        elif cx < tx:
            d = East
            nx = cx + 1
            ny = cy
            z_next = get_pos_z(d)
        elif cx > tx:
            d = West
            nx = cx - 1
            ny = cy
            z_next = get_pos_z(d)
        elif cy < ty:
            d = North
            nx = cx
            ny = cy + 1
            z_next = get_pos_z(d)
        else:
            d = South
            nx = cx
            ny = cy - 1
            z_next = get_pos_z(d)

        z_here = get_pos_z()
        if z_next > -31 and z_here >= -31 and z_here <= -24 and z_next - z_here >= 2:
            gn = get_ground_type(d)
            if gn != Grounds.Iron and gn != Grounds.Coal and gn != Grounds.Quartz:
                if ore_finish_now(goal):
                    return 1
                if not dig():
                    return 0
        elif nx == tx and ny == ty and z_here <= -32 and z_here >= tz:
            if (z_next <= -32 and z_next - z_here >= 2) or (z_next > -32 and z_next - 3 * z_here >= 70):
                gn = get_ground_type(d)
                if gn != Grounds.Iron and gn != Grounds.Quartz and gn != Grounds.Coal:
                    if ore_finish_now(goal):
                        return 1
                    if not dig():
                        return 0
        if not move(d):
            return 0
        cx = nx
        cy = ny
    return 2


def ore_track_shift(x0, y0, z0, r0, size):
    if r0 == 1:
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
        if get_ground_type() == Grounds.Quartz:
            return (nx, y0, get_pos_z())
        z1 = get_pos_z()
        d1 = ore_probe_quartz()
        if d1 == None:
            return None
        r1 = (d1 * d1 + 0.5) // 1
        dz1 = z0 - z1
        if r1 <= dz1 * dz1:
            return (nx, y0, z0)
        if ox >= 0 and ox < size and (r1 == 4 + dz1 * dz1 or r1 == 4):
            return (ox, y0, z0)
        if y0 + 1 < size:
            dy_dir = North
            ny = y0 + 1
            oy = y0 - 1
        else:
            dy_dir = South
            ny = y0 - 1
            oy = y0 + 1
        if not move(dy_dir):
            return None
        z2 = get_pos_z()
        d2 = ore_probe_quartz()
        if d2 == None:
            return None
        r2 = (d2 * d2 + 0.5) // 1
        dz2 = z0 - z2
        if r2 == 1 or r2 == 1 + dz2 * dz2:
            return (x0, ny, z0)
        if oy >= 0 and oy < size and (r2 == 5 or r2 == 5 + dz2 * dz2):
            return (x0, oy, z0)
        return None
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
        d1 = ore_probe_quartz()
        if d1 == None:
            return None
        r1 = (d1 * d1 + 0.5) // 1
        dz1 = z0 - z1
        if r1 == 1 or r1 == 1 + dz1 * dz1:
            tx = nx
        elif ox >= 0 and ox < size and (r1 == 5 or r1 == 5 + dz1 * dz1):
            tx = ox
        else:
            return None
        if y0 + 1 < size:
            dy_dir = North
            ny = y0 + 1
            oy = y0 - 1
        else:
            dy_dir = South
            ny = y0 - 1
            oy = y0 + 1
        if not move(dy_dir):
            return None
        if get_ground_type() == Grounds.Quartz:
            return (nx, ny, get_pos_z())
        z2 = get_pos_z()
        d2 = ore_probe_quartz()
        if d2 == None:
            return None
        r2 = (d2 * d2 + 0.5) // 1
        dz2 = z0 - z2
        if tx == nx:
            if r2 == 0 or r2 == dz2 * dz2:
                return (tx, ny, z0)
            if oy >= 0 and oy < size and (r2 == 4 or r2 == 4 + dz2 * dz2):
                return (tx, oy, z0)
            return None
        if r2 == 4 or r2 == 4 + dz2 * dz2:
            return (tx, ny, z0)
        if oy >= 0 and oy < size and (r2 == 8 or r2 == 8 + dz2 * dz2):
            return (tx, oy, z0)
        return None
    return None


def ore_triangulate(x0, y0, z0, r0, size, tried):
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
    if get_ground_type() == Grounds.Quartz:
        return (nx1, y0, get_pos_z())
    z1 = get_pos_z()
    d1 = ore_probe_quartz()
    if d1 == None:
        return None
    r1 = (d1 * d1 + 0.5) // 1

    if not move(dy_dir):
        return None
    z2 = get_pos_z()
    if get_ground_type() == Grounds.Quartz:
        return (nx1, ny2, z2)
    d2 = ore_probe_quartz()
    if d2 == None:
        return None
    r2 = (d2 * d2 + 0.5) // 1
    p = ore_solve_l_shape(nx1, y0, z1, r1, x0, z0, r0, ny2, z2, r2, size, tried)
    if p != None:
        return p
    if not move(back_x):
        return None
    z3 = get_pos_z()
    d3 = ore_probe_quartz()
    if d3 == None:
        return None
    r3 = (d3 * d3 + 0.5) // 1
    p = ore_solve_l_shape(x0, y0, z0, r0, nx1, z1, r1, ny2, z3, r3, size, tried)
    if p != None:
        return p
    p = ore_solve_l_shape(x0, ny2, z3, r3, nx1, z2, r2, y0, z0, r0, size, tried)
    if p != None:
        return p
    p = ore_solve_l_shape(nx1, ny2, z2, r2, x0, z3, r3, y0, z1, r1, size, tried)
    if p != None:
        return p
    return ore_voronoi_escape(x0, y0, r0, nx1, y0, r1, x0, ny2, r3, nx1, ny2, r2, size)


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
    if bx == x0:
        tx = bx + 2 * (x0 - x1)
    else:
        tx = bx + 2 * (x1 - x0)
    if by == y0:
        ty = by + 2 * (y0 - y2)
    else:
        ty = by + 2 * (y2 - y0)
    if tx < 0:
        tx = 0
    if tx >= size:
        tx = size - 1
    if ty < 0:
        ty = 0
    if ty >= size:
        ty = size - 1
    return (-1, tx, ty)


def ore_solve_l_shape(x0, y0, z0, r0, x1, z1, r1, y2, z2, r2, size, tried):
    dx1 = x1 - x0
    dy2 = y2 - y0
    sx_sum = x0 + x1
    sy_sum = y0 + y2
    drx = r0 - r1
    dry = r0 - r2

    if z0 <= -32 and z1 <= -32 and z2 <= -32:
        nx2 = sx_sum + dx1 * drx
        if nx2 % 2 == 0:
            x = nx2 // 2
            if x >= 0 and x < size:
                ny2 = sy_sum + dy2 * dry
                if ny2 % 2 == 0:
                    y = ny2 // 2
                    if y >= 0 and y < size:
                        if (x - x0) ** 2 + (y - y0) ** 2 == r0:
                            if not ((x, y) in tried and z0 >= tried[(x, y)]):
                                return (x, y, z0)

    z0_sq = z0 * z0
    bx2 = sx_sum + dx1 * (drx - z0_sq + z1 * z1)
    if bx2 % 2 != 0:
        return None
    by2 = sy_sum + dy2 * (dry - z0_sq + z2 * z2)
    if by2 % 2 != 0:
        return None
    bx = bx2 // 2
    by = by2 // 2
    mx = dx1 * (z0 - z1)
    my = dy2 * (z0 - z2)
    if z0 > -32:
        z_end = -40
    else:
        z_end = -48
    if mx == 0 and my == 0:
        if bx < 0 or bx >= size or by < 0 or by >= size:
            return None
        sq = r0 - (bx - x0) ** 2 - (by - y0) ** 2
        if sq < 0:
            return None
        dz = (sq ** 0.5 + 0.5) // 1
        if dz * dz != sq:
            return None
        for z in [z0 - dz, z0 + dz]:
            if z <= -32 and z >= -47:
                if not ((bx, by) in tried and z >= tried[(bx, by)]):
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
        y = by + my * z
        if 0 <= x and x < size and 0 <= y and y < size:
            if not ((x, y) in tried and z >= tried[(x, y)]):
                return (x, y, z)
    return None


def ore_dig_to(depth, goal):
    for _ in range(52):
        if get_pos_z() <= depth:
            return True
        if ore_finish_now(goal):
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
    lb_ores()
