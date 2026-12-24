from __builtins__ import *
# 完整轮时间：2:57.454（2026-12-22 原版 C# 游戏随机 30/30 轮均值 177.454s，SD 0.845s，SE 0.154s，95% CI [177.138, 177.769]s，0 警告；C# 固定 seed 1–12 配对 11/12 胜，均省 1.883s；Rust 固定 seed 1–20 均省 1.899s [19/20]、留出 seed 101–120 均省 2.191s [20/20 全胜]、随机 30/30 轮均值 177.804s，0 警告）。
# PairHybridV4 (16x Parallel 2x32 Adaptive Row-vs-HL-Rect Hybrid + Monotonic Water-Tier Gate + Early-Skip f2 Lock):
# - Splits the 32x32 farm into 16 independent 2x32 row pairs (O(32) prefix-sum planning, ~0.04s VM).
# - Each pair adaptively chooses between two 1x32 rows (fast literal move(East)) and a cyclic 2xW H-rect
#   (len=14..36) + 2x(32-W) L-rect (sweep-capped L water, zero hover(17) in main loop, zero collisions).
# - Monotonic water-tier gate eliminates wet-row (n_low < num_crop) starvation of dry rows during ramp-up
#   and defers >0.75 overflow clamping until tank >= 75.
# - Early-skip f2 lock (cycle <= 3, unverified*4 > num_crop, new_lowest < 0.65) accelerates early f2=11
#   lock-in and watering ramp-up; endgame stops watering at 470M and switches to hover(0) at 484M.


def lb_bamboo():
    clear()
    spawn_pairs(0, 16)


def spawn_pairs(p0, count):
    while count > 1:
        half = count // 2
        spawn_drone(spawn_pairs, p0 + half, count - half)
        count = half
    y0 = p0 * 2
    if y0 <= 16:
        for _ in range(y0):
            move(North)
    else:
        for _ in range(32 - y0):
            move(South)
    run_pair(y0)


def move_fly(tx, ty):
    cx = get_pos_x()
    cy = get_pos_y()
    dx = (tx - cx) % 32
    if dx <= 16:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(32 - dx):
            move(West)
    dy = (ty - cy) % 32
    if dy <= 16:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(32 - dy):
            move(South)


def scan_row_here():
    row = []
    for _ in range(32):
        if get_ground_type() != Grounds.Soil:
            till()
        plant(Entities.Bamboo)
        m = measure()
        while m != 5 and m != 2:
            harvest()
            plant(Entities.Bamboo)
            m = measure()
        if m == 5:
            row.append(1)
        else:
            row.append(0)
            harvest()
            plant(Entities.Bamboo)
            while measure() != 4:
                harvest()
                plant(Entities.Bamboo)
        move(East)
    return row


def scan_row_north():
    move(North)
    return scan_row_here()


def cyc_h_val(n_steps, n_h, n_by, h_w):
    sw = n_steps * 0.032922
    t1 = 1.035
    if sw > t1:
        t1 = sw
    t2 = 1.29
    if sw > t2:
        t2 = sw
    t3 = 0.96
    if sw > t3:
        t3 = sw
    cyc = t1 + t2 + t3 + 0.08
    return (n_h * h_w + n_by * 0.10) * (3.48 / cyc)


def cyc_l_val(n_steps, l_w):
    sw = n_steps * 0.032922
    t1 = 0.85
    if sw > t1:
        t1 = sw
    t2 = 1.13
    if sw > t2:
        t2 = sw
    t3 = 0.82
    if sw > t3:
        t3 = sw
    cyc = t1 + t2 + t3 + 0.08
    return ((n_steps - 1) * l_w) * (3.30 / cyc)


def run_pair(y0):
    y1 = y0 + 1
    h_child = spawn_drone(scan_row_north)
    r0 = scan_row_here()
    r1 = wait_for(h_child)

    h_w = 2.55
    l_w = 0.90

    h0 = 0
    h1 = 0
    for x in range(32):
        h0 += r0[x]
        h1 += r1[x]

    hc0 = h0
    if hc0 > 31:
        hc0 = 31
    s0_H = cyc_h_val(32, hc0, 31 - hc0, h_w)
    s0_L = cyc_l_val(32, l_w)
    if h0 > 11 and s0_H >= s0_L:
        m0 = True
        b0 = s0_H
    else:
        m0 = False
        b0 = s0_L

    hc1 = h1
    if hc1 > 31:
        hc1 = 31
    s1_H = cyc_h_val(32, hc1, 31 - hc1, h_w)
    s1_L = cyc_l_val(32, l_w)
    if h1 > 11 and s1_H >= s1_L:
        m1 = True
        b1 = s1_H
    else:
        m1 = False
        b1 = s1_L

    best_score = b0 + b1
    use_rect = False
    best_x0 = 0
    best_W = 12

    ps = [0]
    acc = 0
    for x in range(64):
        xx = x % 32
        acc += r0[xx] + r1[xx]
        ps.append(acc)

    min_score = best_score + 0.2
    for W in range(7, 19):
        L_A = 2 * W
        L_B = 64 - L_A
        vB = cyc_l_val(L_B, l_w)
        max_hA = -1
        max_x0 = 0
        for x0 in range(32):
            cur_h = ps[x0 + W] - ps[x0]
            if cur_h > max_hA:
                max_hA = cur_h
                max_x0 = x0
        hcA = max_hA
        if hcA >= L_A:
            hcA = L_A - 1
        sc = cyc_h_val(L_A, hcA, L_A - 1 - hcA, h_w) + vB
        if sc > min_score:
            min_score = sc
            use_rect = True
            best_x0 = max_x0
            best_W = W

    if not use_rect:
        spawn_drone(run_fast_row_north, r1, m1)
        run_fast_row_here(r0, m0)
    else:
        xL = (best_x0 + best_W) % 32
        WL = 32 - best_W
        spawn_drone(run_rect_drone, y0, r0, r1, xL, WL, False)
        run_rect_drone(y0, r0, r1, best_x0, best_W, True)


def bamboo_wait(target):
    while get_time() + 1 < target:
        do_a_flip()
    while get_time() < target:
        for _ in range(16):
            pass


def run_fast_row_north(row, is_H):
    hover(17)
    move(North)
    run_fast_row_here(row, is_H)


def run_fast_row_here(row, is_H_row):
    goal = 500000000
    well_x = -1
    for x in range(32):
        if not row[x]:
            well_x = x
            break
    if well_x == -1:
        well_x = 0

    hover(17)
    if well_x <= 16:
        for _ in range(well_x):
            move(East)
    else:
        for _ in range(32 - well_x):
            move(West)
    if get_entity_type() != None:
        harvest()

    if not is_H_row:
        hover(1)
        for k in range(32):
            move(East)
            tx = (well_x + 1 + k) % 32
            if tx != well_x and row[tx] == 1:
                harvest()
                plant(Entities.Bamboo)
                while measure() != 4:
                    harvest()
                    plant(Entities.Bamboo)

    is_crop = []
    state = []
    num_crop = 0
    for k in range(32):
        tx = (well_x + 1 + k) % 32
        if is_H_row:
            if row[tx] == 1 and tx != well_x:
                is_crop.append(True)
                state.append(0)
                num_crop += 1
            else:
                is_crop.append(False)
                state.append(2)
        else:
            if tx != well_x:
                is_crop.append(True)
                state.append(0)
                num_crop += 1
            else:
                is_crop.append(False)
                state.append(2)

    if not num_crop:
        return

    if is_H_row:
        h1 = 5
        h2 = 10
        f1_m = 5
        f2_m = 10
        g1_loop = 4
        g1_rr = 5
        g2_steps = 5
        g3_steps = 4
    else:
        h1 = 4
        h2 = 8
        f1_m = 4
        f2_m = 8
        g1_loop = 3
        g1_rr = 4
        g2_steps = 4
        g3_steps = 3

    unverified = num_crop
    sweep = 32 * 0.032922
    new_lowest = 0.0
    w_avg = 0.0
    p3_end = get_time() - 2.0
    growth1 = g1_rr
    n_low = num_crop

    for cycle in range(512):
        w1 = new_lowest * 0.970
        target = p3_end + growth1 / (1 + 4 * w1) + 0.015 - sweep
        bamboo_wait(target)
        p1_start = get_time()
        hover(h1)
        if not unverified:
            for _ in range(32):
                move(East)
        else:
            allow_reroll = num_items(Items.Bamboo) < 425000000
            for k in range(32):
                move(East)
                if not state[k]:
                    nf = measure()
                    if nf == f2_m:
                        state[k] = 2
                        unverified -= 1
                    elif nf != f1_m:
                        if allow_reroll:
                            state[k] = 1
                        else:
                            state[k] = 2
                            unverified -= 1

        if cycle > 0 and not (cycle <= 3 and unverified * 4 > num_crop and new_lowest < 0.65):
            w2 = new_lowest * 0.960
            target = p1_start + g2_steps / (1 + 4 * w2) + 0.032
            bamboo_wait(target)
            p2_start = get_time()
            hover(h2)
            for _ in range(32):
                move(East)

            w3 = (w_avg * 0.80 + new_lowest * 0.20) * 0.985
            target = p2_start + g3_steps / (1 + 4 * w3) + 0.008
            bamboo_wait(target)

        cur_b = num_items(Items.Bamboo)
        if cur_b >= 484000000:
            hover(0)
            for _ in range(32):
                move(East)
                if num_items(Items.Bamboo) >= goal:
                    clear()
                    return
            for _ in range(3):
                if num_items(Items.Bamboo) >= goal:
                    clear()
                    return
                do_a_flip()
            if num_items(Items.Bamboo) >= goal:
                clear()
                return
            for k in range(32):
                move(East)
                if is_crop[k]:
                    plant(Entities.Bamboo)
                    state[k] = 2
            unverified = 0
            growth1 = g1_rr
            p3_end = get_time()
            continue

        hover(1)
        growth1 = g1_loop
        tank = num_items(Items.Water)
        do_row_water = False
        w_goal = 0.0
        min_tk = 999999
        if cur_b < 470000000:
            if is_H_row:
                cur_max = 0.75
                if tank >= 75:
                    cur_max = 0.75 + (tank - 75) * 0.003
                    if cur_max > 0.80:
                        cur_max = 0.80
                w_goal = new_lowest + 0.08
                if w_goal > cur_max:
                    w_goal = cur_max
                gate = 2 + new_lowest * 48
                if n_low < num_crop:
                    gate = new_lowest * 40
                if new_lowest < cur_max and tank >= n_low + gate:
                    do_row_water = True
                min_tk = 4
            else:
                w_goal = new_lowest + 0.08
                if w_goal > 0.76:
                    w_goal = 0.76
                gate = 16 + new_lowest * 52
                if n_low < num_crop:
                    gate = 12 + new_lowest * 44
                if new_lowest < 0.76 and tank >= n_low + gate:
                    do_row_water = True
                min_tk = 8

        next_lowest = 1.0
        w_sum = 0.0
        levels = []
        check_done = cur_b >= 472000000
        if not unverified and not check_done:
            for k in range(32):
                move(East)
                if is_crop[k]:
                    level = get_water()
                    if do_row_water:
                        if level < w_goal:
                            if num_items(Items.Water) >= min_tk:
                                if use_item(Items.Water, 1):
                                    level += 0.25
                                    if level > 1.0:
                                        level = 1.0
                    levels.append(level)
                    w_sum += level
                    if level < next_lowest:
                        next_lowest = level
        else:
            for k in range(32):
                move(East)
                if is_crop[k]:
                    if check_done and num_items(Items.Bamboo) >= goal:
                        clear()
                        return
                    if state[k] == 1:
                        harvest()
                        plant(Entities.Bamboo)
                        while measure() != f1_m:
                            harvest()
                            plant(Entities.Bamboo)
                        state[k] = 0
                        growth1 = g1_rr
                    level = get_water()
                    if do_row_water:
                        if level < w_goal:
                            if num_items(Items.Water) >= min_tk:
                                if use_item(Items.Water, 1):
                                    level += 0.25
                                    if level > 1.0:
                                        level = 1.0
                    levels.append(level)
                    w_sum += level
                    if level < next_lowest:
                        next_lowest = level
        new_lowest = next_lowest
        w_avg = w_sum / num_crop
        low_cut = new_lowest + 0.08
        n_low = 0
        for lv in levels:
            if lv < low_cut:
                n_low += 1
        p3_end = get_time()


def run_rect_drone(y0, r0, r1, x0, W, is_H):
    n_steps = 2 * W
    txs = []
    tys = []
    tvals = []
    raw_dirs = []
    for i in range(W):
        xx = (x0 + i) % 32
        txs.append(xx)
        tys.append(y0)
        tvals.append(r0[xx])
        if i < W - 1:
            raw_dirs.append(East)
        else:
            raw_dirs.append(North)
    for i in range(W):
        xx = (x0 + W - 1 - i) % 32
        txs.append(xx)
        tys.append(y0 + 1)
        tvals.append(r1[xx])
        if i < W - 1:
            raw_dirs.append(West)
        else:
            raw_dirs.append(South)

    wi = 0
    for k in range(n_steps):
        if not tvals[k]:
            wi = k
            break
    wx = txs[wi]
    wy = tys[wi]

    dirs = []
    is_crop = []
    need_conv = []
    state = []
    num_crop = 0
    has_conv = False
    for k in range(n_steps):
        idx_cur = (wi + k) % n_steps
        idx_nxt = (wi + k + 1) % n_steps
        dirs.append(raw_dirs[idx_cur])
        if k == n_steps - 1:
            is_crop.append(False)
            need_conv.append(False)
            state.append(2)
        elif is_H:
            if tvals[idx_nxt] == 1:
                is_crop.append(True)
                need_conv.append(False)
                state.append(0)
                num_crop += 1
            else:
                is_crop.append(False)
                need_conv.append(False)
                state.append(2)
        else:
            is_crop.append(True)
            state.append(0)
            num_crop += 1
            if tvals[idx_nxt] == 1:
                need_conv.append(True)
                has_conv = True
            else:
                need_conv.append(False)

    goal = 500000000
    hover(17)
    move_fly(wx, wy)
    if get_entity_type() != None:
        harvest()

    if not num_crop:
        return

    sweep = n_steps * 0.032922
    if is_H:
        h1 = 5
        h2 = 10
        f1_m = 5
        f2_m = 10
        g1_loop = 4
        g1_rr = 5
        g2_steps = 5
        g3_steps = 4
        p3_end = get_time() - 2.0
    else:
        h1 = 4
        h2 = 8
        f1_m = 4
        f2_m = 8
        g1_loop = 3
        g1_rr = 4
        g2_steps = 4
        g3_steps = 3
        l_ceil = (4.0 / sweep - 1.0) * 0.25 + 0.08
        if l_ceil > 0.76:
            l_ceil = 0.76
        elif l_ceil < 0.35:
            l_ceil = 0.35
        if has_conv:
            hover(1)
            for k in range(n_steps):
                move(dirs[k])
                if need_conv[k]:
                    harvest()
                    plant(Entities.Bamboo)
                    while measure() != 4:
                        harvest()
                        plant(Entities.Bamboo)
        p3_end = get_time() - 2.0

    unverified = num_crop
    new_lowest = 0.0
    w_avg = 0.0
    growth1 = g1_rr
    n_low = num_crop

    for cycle in range(512):
        w1 = new_lowest * 0.970
        target = p3_end + growth1 / (1 + 4 * w1) + 0.015 - sweep
        bamboo_wait(target)
        p1_start = get_time()
        hover(h1)
        if not unverified:
            for d in dirs:
                move(d)
        else:
            allow_reroll = num_items(Items.Bamboo) < 425000000
            for k in range(n_steps):
                move(dirs[k])
                if not state[k]:
                    nf = measure()
                    if nf == f2_m:
                        state[k] = 2
                        unverified -= 1
                    elif nf != f1_m:
                        if allow_reroll:
                            state[k] = 1
                        else:
                            state[k] = 2
                            unverified -= 1

        if cycle > 0 and not (cycle <= 3 and unverified * 4 > num_crop and new_lowest < 0.65):
            w2 = new_lowest * 0.960
            target = p1_start + g2_steps / (1 + 4 * w2) + 0.032
            bamboo_wait(target)
            p2_start = get_time()
            hover(h2)
            for d in dirs:
                move(d)

            w3 = (w_avg * 0.80 + new_lowest * 0.20) * 0.985
            target = p2_start + g3_steps / (1 + 4 * w3) + 0.008
            bamboo_wait(target)

        cur_b = num_items(Items.Bamboo)
        if cur_b >= 484000000:
            hover(0)
            for d in dirs:
                move(d)
                if num_items(Items.Bamboo) >= goal:
                    clear()
                    return
            for _ in range(3):
                if num_items(Items.Bamboo) >= goal:
                    clear()
                    return
                do_a_flip()
            if num_items(Items.Bamboo) >= goal:
                clear()
                return
            for k in range(n_steps):
                move(dirs[k])
                if is_crop[k]:
                    plant(Entities.Bamboo)
                    state[k] = 2
            unverified = 0
            growth1 = g1_rr
            p3_end = get_time()
            continue

        hover(1)
        growth1 = g1_loop
        tank = num_items(Items.Water)
        do_row_water = False
        w_goal = 0.0
        min_tk = 999999
        if cur_b < 470000000:
            if is_H:
                cur_max = 0.75
                if tank >= 75:
                    cur_max = 0.75 + (tank - 75) * 0.003
                    if cur_max > 0.80:
                        cur_max = 0.80
                w_goal = new_lowest + 0.08
                if w_goal > cur_max:
                    w_goal = cur_max
                gate = 2 + new_lowest * 48
                if n_low < num_crop:
                    gate = new_lowest * 40
                if new_lowest < cur_max and tank >= n_low + gate:
                    do_row_water = True
                min_tk = 4
            else:
                w_goal = new_lowest + 0.08
                if w_goal > l_ceil:
                    w_goal = l_ceil
                gate = 16 + new_lowest * 52
                if n_low < num_crop:
                    gate = 12 + new_lowest * 44
                if new_lowest < l_ceil and tank >= n_low + gate:
                    do_row_water = True
                min_tk = 8

        next_lowest = 1.0
        w_sum = 0.0
        levels = []
        check_done = cur_b >= 472000000
        if not unverified and not check_done:
            for k in range(n_steps):
                move(dirs[k])
                if is_crop[k]:
                    level = get_water()
                    if do_row_water:
                        if level < w_goal:
                            if num_items(Items.Water) >= min_tk:
                                if use_item(Items.Water, 1):
                                    level += 0.25
                                    if level > 1.0:
                                        level = 1.0
                    levels.append(level)
                    w_sum += level
                    if level < next_lowest:
                        next_lowest = level
        else:
            for k in range(n_steps):
                move(dirs[k])
                if is_crop[k]:
                    if check_done and num_items(Items.Bamboo) >= goal:
                        clear()
                        return
                    if state[k] == 1:
                        harvest()
                        plant(Entities.Bamboo)
                        while measure() != f1_m:
                            harvest()
                            plant(Entities.Bamboo)
                        state[k] = 0
                        growth1 = g1_rr
                    level = get_water()
                    if do_row_water:
                        if level < w_goal:
                            if num_items(Items.Water) >= min_tk:
                                if use_item(Items.Water, 1):
                                    level += 0.25
                                    if level > 1.0:
                                        level = 1.0
                    levels.append(level)
                    w_sum += level
                    if level < next_lowest:
                        next_lowest = level
        new_lowest = next_lowest
        w_avg = w_sum / num_crop
        low_cut = new_lowest + 0.08
        n_low = 0
        for lv in levels:
            if lv < low_cut:
                n_low += 1
        p3_end = get_time()


if __name__ == "__main__":
    lb_bamboo()
