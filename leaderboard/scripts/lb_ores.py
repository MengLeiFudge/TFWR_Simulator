from __builtins__ import *
# 完整轮时间：1:00.977（2026-12-30 v13 Rust 固定 1–10 种子均值，9/10 胜省 0.838s；1–20 种子 61.216s，15/20 胜省 0.597s；原版 C# seed 1 完赛 63.215s，0 错误）。


def lb_ores():
    size = get_world_size()
    workers = min(size, max_drones())
    deadline = get_time() + 7200
    goal = 20000
    iq = Items.Quartz
    ii = Items.Iron
    # 16 Pair shafts on 4x4 grid (x,y in {4,12,20,28}); Partner 0 stays at -31, Partner 1 splits (+4,0)/(0,+4).
    # Ordered by torus distance from (0,0) descending so farthest pairs launch first; main drone is wid 0 at (4,4).
    order = (
        10, 11, 12, 13, 18, 19, 20, 21,
        2, 3, 4, 5, 8, 9, 14, 15,
        16, 17, 22, 23, 26, 27, 28, 29,
        6, 7, 24, 25, 30, 31, 1, 0
    )
    for cycle in range(128):
        cur_q = num_items(iq)
        if cur_q >= goal:
            quick_print("ores_done", True, get_time(), cur_q)
            return
        if cycle:
            clear()
        rem_q = goal - cur_q
        cur_iron = num_items(ii)
        need_iron = rem_q // 5 + 130
        is_final = rem_q <= 3950
        stop_goal = 0
        if rem_q <= 4250:
            stop_goal = goal
        if is_final:
            if cur_iron >= need_iron:
                iron_cap = 0
            else:
                iron_cap = rem_q // 5 + 50
            if not iron_cap and rem_q <= 1000:
                anc_d = -12
            else:
                anc_d = -31
        else:
            anc_d = -31
            if not cycle:
                iron_cap = 1450
            else:
                iron_cap = 1150
            if rem_q <= 7500:
                dyn_cap = rem_q // 5 + 210
                if dyn_cap < 550:
                    dyn_cap = 550
                if dyn_cap < iron_cap:
                    iron_cap = dyn_cap
        q_stop = 0
        cycle_start = get_time()
        if is_final:
            t_clear = cycle_start + 35.0
            t_min_adapt = cycle_start + 35.0
        elif cycle == 5 and rem_q > 3950:
            q_stop = cur_q + rem_q // 2
            t_clear = cycle_start + 9.2
            t_min_adapt = cycle_start + 7.5
        elif cycle == 4 and rem_q >= 6800 and rem_q <= 7900:
            t_clear = cycle_start + 11.1
            t_min_adapt = cycle_start + 8.9
        else:
            t_clear = cycle_start + 10.05
            t_min_adapt = cycle_start + 7.6
        use_q8 = (is_final and rem_q <= 3200 and cur_iron >= 200)
        cfg = (order, size, goal, stop_goal, q_stop, is_final, iron_cap, anc_d, t_clear, t_min_adapt, 24, deadline, use_q8)
        ok = ore_launch(0, workers, cfg, True)
        if not ok:
            quick_print("ores_failed", "cycle", cycle)
            return
    quick_print("ores_failed", "cycle_limit", get_time(), num_items(iq))


def ore_launch(lo, hi, cfg, is_main):
    if hi - lo == 1:
        order, size, goal, stop_goal, q_stop, is_final, iron_cap, anc_d, t_clear, t_min_adapt, min_active, deadline, use_q8 = cfg
        return ore_worker(order[lo], size, goal, stop_goal, q_stop, is_final, iron_cap, anc_d, t_clear, t_min_adapt, min_active, deadline, is_main, use_q8)
    mid = (lo + hi) // 2
    handle = spawn_drone(ore_launch, lo, mid, cfg, False)
    if handle == None:
        return False
    return ore_launch(mid, hi, cfg, is_main)


def ore_pair_xy(wid, size):
    pid = wid // 2
    r = pid // 4
    c = pid % 4
    sx = c * 8 + 4
    sy = r * 8 + 4
    if not (wid % 2):
        return (sx, sy, sx, sy)
    if not ((r + c) % 2):
        return (sx, sy, (sx + 4) % size, sy)
    return (sx, sy, sx, (sy + 4) % size)


def ore_harvest_iron_here_and_adj(size, cap_iron, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii):
    while get_ground_type() == gi and num_items(ii) < cap_iron:
        if stop_goal:
            if num_items(iq) >= stop_goal:
                clear()
                return True
        if t_chk:
            now = get_time()
            if now >= t_chk or (now >= t_min_adapt and num_drones() <= min_active):
                return True
        if not dig():
            return False
    ox = get_pos_x()
    oy = get_pos_y()
    for d_dir, rev_dir, dx, dy in ((East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)):
        if num_items(ii) >= cap_iron:
            break
        nx = ox + dx
        ny = oy + dy
        if nx < 0 or nx >= size or ny < 0 or ny >= size:
            continue
        if get_ground_type(d_dir) == gi:
            if not move(d_dir):
                return False
            while get_ground_type() == gi and num_items(ii) < cap_iron:
                if stop_goal and num_items(iq) >= stop_goal:
                    clear()
                    return True
                if t_chk:
                    now = get_time()
                    if now >= t_chk or (now >= t_min_adapt and num_drones() <= min_active):
                        return True
                if not dig():
                    return False
            hx = get_pos_x()
            hy = get_pos_y()
            for d2, r2, dx2, dy2 in ((East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)):
                if num_items(ii) >= cap_iron:
                    break
                nx2 = hx + dx2
                ny2 = hy + dy2
                if nx2 < 0 or nx2 >= size or ny2 < 0 or ny2 >= size:
                    continue
                if get_ground_type(d2) == gi:
                    if not move(d2):
                        return False
                    while get_ground_type() == gi and num_items(ii) < cap_iron:
                        if stop_goal and num_items(iq) >= stop_goal:
                            clear()
                            return True
                        if t_chk:
                            now = get_time()
                            if now >= t_chk or (now >= t_min_adapt and num_drones() <= min_active):
                                return True
                        if not dig():
                            return False
                    if not move(r2):
                        return False
            if not move(rev_dir):
                return False
    return False


def ore_sweep_crater_iron(size, cap_iron, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii):
    if num_items(ii) >= cap_iron:
        return False
    if get_ground_type() == gi:
        return ore_harvest_iron_here_and_adj(size, cap_iron, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii)
    x = get_pos_x()
    if x + 1 < size and get_ground_type(East) == gi:
        return ore_harvest_iron_here_and_adj(size, cap_iron, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii)
    if x > 0 and get_ground_type(West) == gi:
        return ore_harvest_iron_here_and_adj(size, cap_iron, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii)
    y = get_pos_y()
    if y + 1 < size and get_ground_type(North) == gi:
        return ore_harvest_iron_here_and_adj(size, cap_iron, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii)
    if y > 0 and get_ground_type(South) == gi:
        return ore_harvest_iron_here_and_adj(size, cap_iron, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii)
    return False


def ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq):
    if num_items(iq) >= goal:
        return True
    if not is_main:
        return True
    if is_final:
        while num_items(iq) < goal and num_drones() > 1 and get_time() < deadline:
            continue
        if num_items(iq) >= goal:
            clear()
        return True
    while num_items(iq) < goal:
        if q_stop and num_items(iq) >= q_stop:
            break
        now = get_time()
        if now >= deadline:
            break
        if now >= t_clear or (now >= t_min_adapt and num_drones() <= min_active):
            if goal - num_items(iq) <= 450 and now < t_clear + 2.5:
                continue
            break
    if num_items(iq) >= goal:
        clear()
    return True


def ore_worker(wid, size, goal, stop_goal, q_stop, is_final, iron_cap, anc_d, t_clear, t_min_adapt, min_active, deadline, is_main, use_q8):
    gq = Grounds.Quartz
    gi = Grounds.Iron
    gc = Grounds.Coal
    iq = Items.Quartz
    ii = Items.Iron
    t_chk = 0
    if is_main and not is_final:
        t_chk = t_clear

    if use_q8:
        qid = wid // 4
        sub = wid % 4
        pts = ((4, 4), (20, 4), (12, 12), (28, 12), (4, 20), (20, 20), (12, 28), (28, 28))
        offs = ((0, 0), (4, 0), (0, 4), (-4, 0))
        sx, sy = pts[qid]
        ox, oy = offs[sub]
        spx = (sx + ox) % size
        spy = (sy + oy) % size
    else:
        sx, sy, spx, spy = ore_pair_xy(wid, size)
    if not ore_move_to(sx, sy, size):
        return False

    # Cooperative 2x Domino Jackhammer down to anc_d (-31 or -12).
    if anc_d <= -16 and not stop_goal:
        while get_pos_z() > -16:
            if not dig():
                return False
    for _ in range(34):
        if get_pos_z() <= anc_d:
            break
        if stop_goal:
            if num_items(iq) >= stop_goal:
                clear()
                return True
        g = get_ground_type()
        if not dig():
            return False
        if g == gi:
            if iron_cap:
                if num_items(ii) < iron_cap:
                    if ore_harvest_iron_here_and_adj(size, iron_cap, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii):
                        return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)

    # Split partner walks 4 steps out of crater while sweeping exposed Iron.
    cx0 = get_pos_x()
    cy0 = get_pos_y()
    if cx0 != spx or cy0 != spy:
        dx = (spx - cx0) % size
        xdir = East
        if dx > size // 2:
            xdir = West
            dx = size - dx
        for _ in range(dx):
            if not move(xdir):
                return False
            if iron_cap and num_items(ii) < iron_cap:
                if ore_sweep_crater_iron(size, iron_cap, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii):
                    return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
        dy = (spy - cy0) % size
        ydir = North
        if dy > size // 2:
            ydir = South
            dy = size - dy
        for _ in range(dy):
            if not move(ydir):
                return False
            if iron_cap and num_items(ii) < iron_cap:
                if ore_sweep_crater_iron(size, iron_cap, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii):
                    return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)

    if iron_cap and num_items(ii) < iron_cap:
        if ore_sweep_crater_iron(size, iron_cap, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii):
            return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)

    # Low-iron crater rim sweep (triggers only when Iron < 220).
    if iron_cap and num_items(ii) < 220:
        pdir = East
        if wid % 2:
            pdir = West
        for _ in range(4):
            if num_items(ii) >= 420:
                break
            if not move(pdir):
                return False
            if ore_sweep_crater_iron(size, iron_cap, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii):
                return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
        if num_items(ii) < 150 and num_items(Items.Coal) >= 2:
            reached = False
            while num_items(Items.Coal) > 0 and num_items(ii) < iron_cap:
                d = prospect_iron()
                if d == None:
                    reached = True
                    break
                if not move(d):
                    return False
            if reached:
                found_i = False
                for _ in range(34):
                    if num_items(ii) >= iron_cap:
                        break
                    g = get_ground_type()
                    if g == gi:
                        if stop_goal and num_items(iq) >= stop_goal:
                            clear()
                            return True
                        if not dig():
                            return False
                        found_i = True
                        ore_harvest_iron_here_and_adj(size, iron_cap, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii)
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
    cached_d0 = None
    for step in range(44):
        if stop_goal and num_items(iq) >= stop_goal:
            clear()
            return True
        if t_chk:
            if q_stop and num_items(iq) >= q_stop:
                return True
            now = get_time()
            if (now >= t_chk or (now >= t_min_adapt and num_drones() <= min_active)) and (goal - num_items(iq) > 450 or now >= t_chk + 2.5):
                return True
            if now > deadline:
                return True
        if num_items(ii) < 32:
            if not is_final and get_time() < t_clear - 1.5:
                pdir = East
                if wid % 2:
                    pdir = West
                for _ in range(4):
                    if not move(pdir):
                        return False
                    ore_sweep_crater_iron(size, max(iron_cap, 550), stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii)
                    if num_items(ii) >= 64:
                        break
                if num_items(ii) >= 32:
                    continue
            return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)

        x0 = get_pos_x()
        y0 = get_pos_y()
        direction = None
        if get_ground_type(East) == gq:
            direction = East
        elif get_ground_type(West) == gq:
            direction = West
        elif get_ground_type(North) == gq:
            direction = North
        elif get_ground_type(South) == gq:
            direction = South
        if direction != None:
            if not move(direction):
                return False
            last_dz = 1
            zp = get_pos_z()
            for _ in range(20):
                if get_ground_type() == gq:
                    if stop_goal:
                        if num_items(iq) >= stop_goal:
                            clear()
                            return True
                    if t_chk:
                        now = get_time()
                        if now >= t_chk:
                            return True
                        if now >= t_min_adapt:
                            if num_drones() <= min_active:
                                return True
                    if not dig():
                        return False
                    zn = get_pos_z()
                    last_dz = zp - zn
                    zp = zn
                else:
                    break
            veins += 1
            fails = 0
            skips = 0
            if last_dz > 1:
                just_mined = False
                if last_dz >= 3:
                    if not ore_disperse(wid, veins, 5):
                        return False
                elif not ore_disperse(wid, veins, 3):
                    return False
            else:
                just_mined = True
            continue

        z0 = get_pos_z()
        if cached_d0 != None:
            d0 = cached_d0
            cached_d0 = None
        else:
            if num_items(ii) < 32:
                return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
            d0 = prospect_quartz()
        if d0 == None:
            if z0 > -11:
                if not ore_dig_to(-11, stop_goal, iq):
                    return False
                continue
            return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
        r0 = (d0 * d0 + 0.5) // 1
        if veins:
            if not is_final:
                if z0 <= -32:
                    if r0 > 225:
                        return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)

        target = None
        if just_mined:
            if r0 <= 2:
                target = ore_track_shift(x0, y0, z0, r0, size, gq, ii)
                just_mined = False
                if target == None:
                    x0 = get_pos_x()
                    y0 = get_pos_y()
                    z0 = get_pos_z()
                    if num_items(ii) < 32:
                        return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
                    d0 = prospect_quartz()
                    if d0 == None:
                        return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
                    r0 = (d0 * d0 + 0.5) // 1
        if target == None:
            res = ore_triangulate(x0, y0, z0, r0, size, tried, gq, ii)
            if res == None:
                if z0 > -11:
                    if not ore_move_to(x0, y0, size) or not ore_dig_to(-11, stop_goal, iq):
                        return False
                    continue
                return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
            if res[0] == -1:
                fails += 1
                if fails >= 6:
                    return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
                if not ore_move_to(res[1], res[2], size):
                    return False
                just_mined = False
                continue
            target = res

        fails = 0
        tx, ty, tz = target
        status = ore_approach_target(tx, ty, tz, size, stop_goal, t_chk, t_min_adapt, min_active, gq, gi, gc, iq)
        if status == 1:
            return True
        if not status:
            return False

        z_arr = get_pos_z()
        g_arr = get_ground_type()
        bad_arr = False
        da_save = None
        if g_arr != gq:
            if z_arr <= tz:
                bad_arr = True
            elif (z_arr - tz >= 2 and tz <= -34) and num_items(ii) >= 32:
                da = prospect_quartz()
                if da == None:
                    bad_arr = True
                else:
                    gap = z_arr - tz
                    if (da * da + 0.5) // 1 > gap * gap:
                        bad_arr = True
                        da_save = da
        if bad_arr:
            tried[tx * size + ty] = tz
            skips += 1
            just_mined = False
            if skips >= 5:
                return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
            if da_save != None:
                cached_d0 = da_save
            elif not ore_disperse(wid, skips, 3):
                return False
            continue

        zp = z_arr
        g = g_arr
        if g != gq:
            if zp - tz >= 2:
                if num_items(Items.Block) >= 1:
                    best_d = None
                    best_r = None
                    best_z = zp - 1
                    min_z = tz - 5
                    ax = get_pos_x()
                    ay = get_pos_y()
                    if ax + 1 < size:
                        zn_nb = get_pos_z(East)
                        if zn_nb < best_z:
                            if zn_nb >= min_z:
                                gn_nb = get_ground_type(East)
                                if gn_nb != gq:
                                    if gn_nb != gi:
                                        if gn_nb != gc:
                                            best_z = zn_nb
                                            best_d = East
                                            best_r = West
                    if ax > 0:
                        zn_nb = get_pos_z(West)
                        if zn_nb < best_z:
                            if zn_nb >= min_z:
                                gn_nb = get_ground_type(West)
                                if gn_nb != gq:
                                    if gn_nb != gi:
                                        if gn_nb != gc:
                                            best_z = zn_nb
                                            best_d = West
                                            best_r = East
                    if ay + 1 < size:
                        zn_nb = get_pos_z(North)
                        if zn_nb < best_z:
                            if zn_nb >= min_z:
                                gn_nb = get_ground_type(North)
                                if gn_nb != gq:
                                    if gn_nb != gi:
                                        if gn_nb != gc:
                                            best_z = zn_nb
                                            best_d = North
                                            best_r = South
                    if ay > 0:
                        zn_nb = get_pos_z(South)
                        if zn_nb < best_z:
                            if zn_nb >= min_z:
                                gn_nb = get_ground_type(South)
                                if gn_nb != gq:
                                    if gn_nb != gi:
                                        if gn_nb != gc:
                                            best_z = zn_nb
                                            best_d = South
                                            best_r = North
                    if best_d != None:
                        if move(best_d):
                            z_nb_cur = get_pos_z()
                            if z_nb_cur <= zp - 2:
                                if z_nb_cur >= tz - 1:
                                    if place(Grounds.Dirt):
                                        if get_pos_z() == z_nb_cur + 1:
                                            if get_ground_type() == Grounds.Dirt:
                                                dig()
                                elif tz - z_nb_cur <= 5:
                                    gap_nb = tz - z_nb_cur
                                    if num_items(Items.Block) >= gap_nb:
                                        ok_p = True
                                        zc = z_nb_cur
                                        for _ in range(gap_nb):
                                            if not place(Grounds.Dirt):
                                                ok_p = False
                                                break
                                            zn_c = get_pos_z()
                                            if zn_c != zc + 1:
                                                ok_p = False
                                                break
                                            zc = zn_c
                                        if ok_p:
                                            if get_ground_type() == Grounds.Dirt:
                                                dig()
                            move(best_r)
                            zp = get_pos_z()
                            g = get_ground_type()

        while g != gq and zp > tz:
            if stop_goal:
                if num_items(iq) >= stop_goal:
                    clear()
                    return True
            if t_chk:
                now = get_time()
                if now >= t_chk:
                    return True
                if now >= t_min_adapt:
                    if num_drones() <= min_active:
                        return True
            if not dig():
                return False
            zp = get_pos_z()
            if g == gi:
                if iron_cap:
                    if num_items(ii) < iron_cap - 150:
                        if ore_harvest_iron_here_and_adj(size, iron_cap, stop_goal, t_chk, t_min_adapt, min_active, gi, iq, ii):
                            return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
                        zp = get_pos_z()
            g = get_ground_type()
        found = False
        last_dz = 1
        while g == gq:
            if stop_goal:
                if num_items(iq) >= stop_goal:
                    clear()
                    return True
            if t_chk:
                now = get_time()
                if now >= t_chk:
                    return True
                if now >= t_min_adapt:
                    if num_drones() <= min_active:
                        return True
            if not dig():
                return False
            zn = get_pos_z()
            last_dz = zp - zn
            zp = zn
            found = True
            g = get_ground_type()
        if found:
            veins += 1
            skips = 0
            if last_dz > 1:
                just_mined = False
                if last_dz >= 3:
                    if not ore_disperse(wid, veins, 5):
                        return False
                elif not ore_disperse(wid, veins, 3):
                    return False
            else:
                just_mined = True
        else:
            tried[tx * size + ty] = get_pos_z()
            skips += 1
            just_mined = False
            if skips >= 5:
                return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)
            if not ore_disperse(wid, skips, 3):
                return False
    return ore_main_hold(is_main, is_final, goal, q_stop, t_clear, t_min_adapt, min_active, deadline, iq)


def ore_approach_target(tx, ty, tz, size, stop_goal, t_chk, t_min_adapt, min_active, gq, gi, gc, iq):
    gd = Grounds.Dirt
    ib = Items.Block
    ores = {gq, gi, gc}
    cx = get_pos_x()
    cy = get_pos_y()
    dx_nw = abs(tx - cx)
    dy_nw = abs(ty - cy)
    dist_nw = dx_nw + dy_nw
    if not dist_nw:
        return 2
    if dist_nw > 14:
        if ore_move_to(tx, ty, size):
            return 2
        return 0
    dx_w = dx_nw
    if dx_w > size - dx_w:
        dx_w = size - dx_w
    dy_w = dy_nw
    if dy_w > size - dy_w:
        dy_w = size - dy_w
    if dist_nw > dx_w + dy_w + 2:
        if ore_move_to(tx, ty, size):
            return 2
        return 0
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
        rem -= 1
        if t_chk:
            now = get_time()
            if now >= t_chk or (now >= t_min_adapt and num_drones() <= min_active):
                return 1
        if rx:
            if ry:
                zx = get_pos_z(dx_d)
                zy = get_pos_z(dy_d)
                if zx <= zy:
                    d = dx_d
                    rx -= 1
                    z_next = zx
                else:
                    d = dy_d
                    ry -= 1
                    z_next = zy
            else:
                d = dx_d
                rx -= 1
                z_next = get_pos_z(dx_d)
        else:
            d = dy_d
            ry -= 1
            z_next = get_pos_z(dy_d)
        z_here = get_pos_z()
        if z_here <= -32:
            if z_next >= z_here + 3:
                if z_next > tz - rem:
                    if get_ground_type(d) not in ores:
                        if get_ground_type() not in ores:
                            if num_items(ib) >= 1:
                                if stop_goal and num_items(iq) >= stop_goal:
                                    clear()
                                    return 1
                                if place(gd):
                                    if get_pos_z() == z_here + 1:
                                        if get_ground_type() == gd:
                                            if not dig():
                                                return 0
        elif z_here <= -16:
            if z_next > -31:
                if z_next - z_here >= 2:
                    if get_ground_type(d) not in ores:
                        if stop_goal and num_items(iq) >= stop_goal:
                            clear()
                            return 1
                        if not dig():
                            return 0
        if not move(d):
            return 0
    if rx:
        d = dx_d
    else:
        d = dy_d
    z_next = get_pos_z(d)
    z_here = get_pos_z()
    if z_here <= -32:
        if get_ground_type(d) not in ores:
            if z_here < tz:
                gap = tz - z_here
                if gap <= 10:
                    if z_next > tz:
                        if z_next <= -32:
                            val = get_hardness(d) + (z_next - tz - 1) * 6
                        else:
                            val = (-32 - tz) * 6 + (z_next + 32) * 2
                        if 100 * val > 85 * gap + 100:
                            if get_ground_type() not in ores:
                                if num_items(ib) >= gap:
                                    if stop_goal and num_items(iq) >= stop_goal:
                                        clear()
                                        return 1
                                    zp_cur = z_here
                                    placed_ok = True
                                    for _ in range(gap):
                                        if not place(gd):
                                            placed_ok = False
                                            break
                                        zn_cur = get_pos_z()
                                        if zn_cur != zp_cur + 1:
                                            placed_ok = False
                                            break
                                        zp_cur = zn_cur
                                    if placed_ok:
                                        if get_pos_z() == tz:
                                            if get_ground_type() == gd:
                                                if not dig():
                                                    return 0
            elif z_next >= z_here + 2:
                if get_hardness() >= 4:
                    if get_ground_type() not in ores:
                        if num_items(ib) >= 1:
                            if stop_goal and num_items(iq) >= stop_goal:
                                clear()
                                return 1
                            if place(gd):
                                if get_pos_z() == z_here + 1:
                                    if get_ground_type() == gd:
                                        if not dig():
                                            return 0
                else:
                    if stop_goal and num_items(iq) >= stop_goal:
                        clear()
                        return 1
                    if not dig():
                        return 0
    elif z_here <= -16 and z_next > -31 and z_next - z_here >= 2:
        if get_ground_type(d) not in ores:
            if stop_goal and num_items(iq) >= stop_goal:
                clear()
                return 1
            if not dig():
                return 0
    if not move(d):
        return 0
    return 2

def ore_track_shift(x0, y0, z0, r0, size, gq, ii):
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
        if get_ground_type() == gq:
            return (nx, y0, get_pos_z())
        z1 = get_pos_z()
        if num_items(ii) < 32:
            return None
        d1 = prospect_quartz()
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
        if num_items(ii) < 32:
            return None
        d2 = prospect_quartz()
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
        if num_items(ii) < 32:
            return None
        d1 = prospect_quartz()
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
        if get_ground_type() == gq:
            return (nx, ny, get_pos_z())
        z2 = get_pos_z()
        if num_items(ii) < 32:
            return None
        d2 = prospect_quartz()
        if d2 == None:
            return None
        r2 = (d2 * d2 + 0.5) // 1
        dz2 = z0 - z2
        if tx == nx:
            if not r2 or r2 == dz2 * dz2:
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


def ore_triangulate(x0, y0, z0, r0, size, tried, gq, ii):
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
    if num_items(ii) < 32:
        return None
    d1 = prospect_quartz()
    if d1 == None:
        return None
    r1 = (d1 * d1 + 0.5) // 1

    if not move(dy_dir):
        return None
    z2 = get_pos_z()
    if get_ground_type() == gq:
        return (nx1, ny2, z2)
    if num_items(ii) < 32:
        return None
    d2 = prospect_quartz()
    if d2 == None:
        return None
    r2 = (d2 * d2 + 0.5) // 1
    p = ore_solve_l_shape(nx1, y0, z1, r1, x0, z0, r0, ny2, z2, r2, size, tried)
    if p != None:
        return p
    if not move(back_x):
        return None
    z3 = get_pos_z()
    if get_ground_type() == gq:
        return (x0, ny2, z3)
    if num_items(ii) < 32:
        return None
    d3 = prospect_quartz()
    if d3 == None:
        return None
    r3 = (d3 * d3 + 0.5) // 1
    p = ore_solve_l_shape(x0, y0, z0, r0, nx1, z1, r1, ny2, z3, r3, size, tried)
    if p != None:
        dx = p[0] - nx1
        dy = p[1] - ny2
        dz = p[2] - z2
        if dx * dx + dy * dy + dz * dz >= r2:
            return p
    p = ore_solve_l_shape(nx1, ny2, z2, r2, x0, z3, r3, y0, z1, r1, size, tried)
    if p != None:
        dx = p[0] - x0
        dy = p[1] - y0
        dz = p[2] - z0
        if dx * dx + dy * dy + dz * dz >= r0:
            return p
    p = ore_solve_l_shape(x0, ny2, z3, r3, nx1, z2, r2, y0, z0, r0, size, tried)
    if p != None:
        dx = p[0] - nx1
        dy = p[1] - y0
        dz = p[2] - z1
        if dx * dx + dy * dy + dz * dz >= r1:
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
        tx = bx + (x0 - x1)
    else:
        tx = bx + (x1 - x0)
    if by == y0:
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
    return (-1, tx, ty)


def ore_solve_l_shape(x0, y0, z0, r0, x1, z1, r1, y2, z2, r2, size, tried):
    dx1 = x1 - x0
    dy2 = y2 - y0
    sx_sum = x0 + x1
    sy_sum = y0 + y2
    drx = r0 - r1
    dry = r0 - r2

    if z0 <= -32:
        if z1 <= -32:
            if z2 <= -32:
                nx2 = sx_sum + dx1 * drx
                if not (nx2 % 2):
                    x = nx2 // 2
                    if x >= 0:
                        if x < size:
                            ny2 = sy_sum + dy2 * dry
                            if not (ny2 % 2):
                                y = ny2 // 2
                                if y >= 0:
                                    if y < size:
                                        dx = x - x0
                                        dy = y - y0
                                        if dx * dx + dy * dy == r0:
                                            tk = x * size + y
                                            if not (tk in tried and z0 >= tried[tk]):
                                                return (x, y, z0)

    if (sx_sum + drx + z0 + z1) % 2:
        return None
    if (sy_sum + dry + z0 + z2) % 2:
        return None
    z0_sq = z0 * z0
    bx2 = sx_sum + dx1 * (drx - z0_sq + z1 * z1)
    by2 = sy_sum + dy2 * (dry - z0_sq + z2 * z2)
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
        if z > -32:
            continue
        if z <= z_end:
            continue
        x = bx + mx * z
        if x < 0:
            continue
        if x >= size:
            continue
        y = by + my * z
        if y < 0:
            continue
        if y >= size:
            continue
        tk = x * size + y
        if not (tk in tried and z >= tried[tk]):
            return (x, y, z)
    return None


def ore_dig_to(depth, stop_goal, iq):
    for _ in range(52):
        if get_pos_z() <= depth:
            return True
        if stop_goal and num_items(iq) >= stop_goal:
            clear()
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


def ore_disperse(wid, veins, sa):
    h = (wid + veins) % 4
    if not h:
        d1 = East
    elif h == 1:
        d1 = West
    elif h == 2:
        d1 = North
    else:
        d1 = South
    for _ in range(sa):
        if not move(d1):
            return False
    return True

if __name__ == "__main__":
    lb_ores()
