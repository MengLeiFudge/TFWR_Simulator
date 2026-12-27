from __builtins__ import *
# 完整轮时间：2:15.932（2026-12-28 v18 Rust 随机 30 轮均值，固定与留出 38/40 胜，C# 种子 1 净电 100056.405）。


def lb_sunflowers():
    clear()
    sunflower_launch(0, 32, get_time())


def sunflower_launch(lo, hi, began):
    while hi - lo > 1:
        mid = (lo + hi) // 2
        spawn_drone(sunflower_launch, mid, hi, began)
        hi = mid
    sunflower_worker(lo, began)


def sunflower_worker(owner, began):
    x0 = 4 * (owner % 8)
    y0 = 8 * (owner // 8)
    sunflower_move(x0, y0)
    current = 0
    boot_b = [[], []]
    boot_v = [0, 0, 0, 0]
    for i in range(4):
        if i:
            move(SUN_FWD[i - 1])
        current = i
        till()
        plant(Entities.Sunflower)
        v = measure()
        if v >= 14:
            boot_b[v - 14].append(i)
            pool = max(0, num_items(Items.Water) - 16) // 1
            amt = min(2, pool)
            if amt:
                use_item(Items.Water, amt)
        else:
            boot_v[i] = v
    for i in range(4, 16):
        move(SUN_FWD[i - 1])
        current = i
        till()
    t_boot = began + 4.20
    for r in range(1, -1, -1):
        pts = boot_b[r]
        if pts:
            current = sunflower_local(pts[0], current)
            sunflower_wait(t_boot)
            for p in pts:
                current = sunflower_local(p, current)
                harvest()
        t_boot += 0.25
    current = sunflower_local(0, current)
    sunflower_wait(t_boot)
    began = t_boot
    d_mat = SUN_DISTS
    growth_tbl = [3.05, 2.90, 2.35, 1.85, 1.35, 0.94, 0.72, 0.60, 0.52, 0.46, 0.42, 0.39, 0.37, 0.35]
    for cycle in range(128):
        k_tiles = 32
        rd = 0.54
        wc = 2800
        extra = 0.0
        if not cycle:
            sowing = 4.60
            growth = growth_tbl[0]
            extra = 0.20
        else:
            if cycle >= 4 and cycle < 13:
                sowing = 3.33
                rd = 0.53
            else:
                sowing = 3.45
            if cycle < 14:
                growth = growth_tbl[cycle]
            else:
                growth = 0.35
        if cycle >= 10:
            frac = began % 0.2
            if frac < 0.03 or frac > 0.17:
                began = (began // 0.2 + 1) * 0.2 + 0.05
                sunflower_wait(began)
            rem_p = 100010 - num_items(Items.Power)
            if rem_p < 5200:
                if rem_p < 1800:
                    k_tiles = 12
                    sowing = 1.35
                    rd = 0.40
                    wc = 1900
                elif rem_p < 2900:
                    k_tiles = 16
                    sowing = 1.80
                    rd = 0.44
                    wc = 2160
                elif rem_p < 4100:
                    k_tiles = 20
                    sowing = 2.25
                    rd = 0.47
                    wc = 2360
                else:
                    k_tiles = 24
                    sowing = 2.65
                    rd = 0.50
                    wc = 2560

        maturity = 1.40 + 1.55 * 0.78 ** cycle
        sow_end = began + sowing
        harvest_start = sow_end + growth
        borrow = growth - 0.40
        if borrow < 0.0:
            borrow = 0.0
        elif borrow > 1.20:
            borrow = 1.20
        eff_cut_end = sow_end + borrow

        phases = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        t_acc = harvest_start
        for rank in range(8, -1, -1):
            phases[rank] = t_acc
            t_acc += rd
            if rank == 8:
                t_acc += extra

        buckets = [[], [], [], [], [], [], [], [], []]
        work = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        first = 0
        stride = 1
        steps = SUN_FWD
        if current >= k_tiles // 2:
            first = k_tiles - 1
            stride = -1
            steps = SUN_BWD
            if k_tiles < 32:
                steps = SUN_BWD[32 - k_tiles:]
        last_row = d_mat[first + (k_tiles - 1) * stride]
        current = sunflower_local(first, current)
        cutoff = eff_cut_end - (k_tiles - 1) * 0.078
        if cycle >= 5 and cycle <= 13:
            # Leave 0.47s from rank 7 opening before the first new plant can change the maximum.
            sunflower_wait(began + 0.03)
        for offset in range(k_tiles):
            index = first + offset * stride
            if offset:
                move(steps[offset - 1])
            current = index
            if not cycle and index >= 16:
                till()
            row_idx = d_mat[index]
            if not cycle and index < 4 and boot_v[index] and get_entity_type() != None:
                value = boot_v[index]
            else:
                if get_entity_type() != None:
                    harvest()
                plant(Entities.Sunflower)
                value = measure()
            phase = harvest_start
            best_pos = 0
            best_added = 215
            while True:
                rank = value - 7
                phase = phases[rank]
                if phase - get_time() < maturity:
                    invalid = True
                    best_pos = -1
                else:
                    pts = buckets[rank]
                    n_pts = len(pts)
                    if not n_pts:
                        best_pos = 0
                        best_added = 215
                    elif n_pts == 1:
                        best_pos = 1
                        best_added = row_idx[pts[0]] * 200 + 215
                    else:
                        best_pos = n_pts
                        best_d = row_idx[pts[n_pts - 1]]
                        d0 = row_idx[pts[0]]
                        if d0 < best_d:
                            best_d = d0
                            best_pos = 0
                        for j in range(n_pts - 1):
                            pj = pts[j]
                            pn = pts[j + 1]
                            cand_d = row_idx[pj] + row_idx[pn] - d_mat[pj][pn]
                            if cand_d < best_d:
                                best_d = cand_d
                                best_pos = j + 1
                        best_added = best_d * 200 + 215
                    invalid = n_pts >= 9 or (n_pts and work[rank] + best_added > wc)
                if not invalid:
                    break
                if get_time() >= cutoff:
                    lim = harvest_start - 0.055
                    b15 = buckets[8]
                    if b15:
                        d15 = last_row[b15[0]]
                        d15b = last_row[b15[-1]]
                        if d15b < d15:
                            d15 = d15b
                        b15_lim = harvest_start + rd + extra - 0.06 - d15 * 0.033 - work[8] * 0.000165
                        if b15_lim < lim:
                            lim = b15_lim
                    if get_time() < lim:
                        harvest()
                        value = 0
                    elif best_pos < 0:
                        pts = buckets[rank]
                        best_pos = len(pts)
                        if best_pos:
                            best_added = row_idx[pts[best_pos - 1]] * 200 + 215
                        else:
                            best_added = 215
                    break
                harvest()
                plant(Entities.Sunflower)
                value = measure()
            if value >= 7:
                rank = value - 7
                buckets[rank].insert(best_pos, index)
                work[rank] += best_added
                left = phase - get_time()
                if left < 7.0:
                    w = get_water()
                    wanted = 7.0 / max(left, 0.05) - 1 - 4 * w
                    if wanted > 0.01:
                        amt = wanted // 1
                        if amt < wanted:
                            amt += 1
                        cap_w = (1 - w) * 4
                        max_w = cap_w // 1
                        if max_w < cap_w:
                            max_w += 1
                        amt = min(4, amt, max_w, max(0, num_items(Items.Water) - 24) // 1)
                        if amt:
                            use_item(Items.Water, amt)
            cutoff += 0.078

        dp_rev = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        dp_p0 = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        dp_p1 = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        prev_e0 = current
        prev_e1 = current
        c0 = 0
        c1 = 0
        prev_r = -1
        for rank in range(8, -1, -1):
            pts = buckets[rank]
            if pts:
                s0 = pts[0]
                s1 = pts[-1]
                if prev_r < 0:
                    c0 = d_mat[current][s0]
                    c1 = d_mat[current][s1]
                else:
                    d00 = c0 + d_mat[prev_e0][s0]
                    d10 = c1 + d_mat[prev_e1][s0]
                    if d00 <= d10:
                        nc0 = d00
                        dp_p0[rank] = 0
                    else:
                        nc0 = d10
                        dp_p0[rank] = 1
                    d01 = c0 + d_mat[prev_e0][s1]
                    d11 = c1 + d_mat[prev_e1][s1]
                    if d01 <= d11:
                        nc1 = d01
                        dp_p1[rank] = 0
                    else:
                        nc1 = d11
                        dp_p1[rank] = 1
                    c0 = nc0
                    c1 = nc1
                prev_e0 = s1
                prev_e1 = s0
                prev_r = rank
        if prev_r >= 0:
            st = 0
            if c1 + min(d_mat[prev_e1][0], d_mat[prev_e1][31]) < c0 + min(d_mat[prev_e0][0], d_mat[prev_e0][31]):
                st = 1
            for rank in range(0, 9):
                if buckets[rank]:
                    dp_rev[rank] = st
                    if st:
                        st = dp_p1[rank]
                    else:
                        st = dp_p0[rank]
        stage_end = harvest_start
        finish = cycle >= 10 and num_items(Items.Power) >= 91000
        fert_thr = (owner + cycle * 7) % 32
        for rank in range(8, -1, -1):
            duration = rd
            if rank == 8:
                duration += extra
            stage_end += duration
            positions = buckets[rank]
            if positions:
                if dp_rev[rank]:
                    positions = positions[::-1]
                current = sunflower_local(positions[0], current)
                sunflower_wait(stage_end - duration)
                for position in positions:
                    current = sunflower_local(position, current)
                    if not can_harvest():
                        if rank:
                            nxt = rank - 1
                            while nxt >= 0 and not buckets[nxt]:
                                nxt -= 1
                            if nxt >= 0:
                                target = buckets[nxt][-dp_rev[nxt]]
                                deadline = stage_end - 0.048 - d_mat[positions[-1]][target] * 0.034
                                j = len(positions) - 1
                                while positions[j] != position:
                                    deadline -= 0.040 + d_mat[positions[j]][positions[j - 1]] * 0.034
                                    j -= 1
                                wait_end = deadline
                                if num_items(Items.Fertilizer) > fert_thr:
                                    wait_end -= 0.034
                                while get_time() < wait_end and not can_harvest():
                                    pass
                                if not can_harvest() and num_items(Items.Fertilizer) > fert_thr and get_time() < deadline - 0.032:
                                    use_item(Items.Fertilizer)
                            elif num_items(Items.Fertilizer) > fert_thr and get_time() < stage_end - 0.06:
                                use_item(Items.Fertilizer)
                        elif num_items(Items.Fertilizer) > fert_thr and get_time() < stage_end - 0.06:
                            use_item(Items.Fertilizer)
                    harvest()
                    if finish and num_items(Items.Power) >= 100010:
                        clear()
                        return
        if current >= 16:
            current = sunflower_local(31, current)
        else:
            current = sunflower_local(0, current)
        began = stage_end
        if cycle >= 4 and cycle < 13:
            began -= 0.09
            # From C10 the workers must read remaining power at the same wave boundary.
            if cycle >= 9:
                sunflower_wait(began)
        else:
            sunflower_wait(began)


def _m0():
    pass


def _e1():
    move(East)


def _e2():
    move(East)
    move(East)


def _e3():
    move(East)
    move(East)
    move(East)


def _w1():
    move(West)


def _w2():
    move(West)
    move(West)


def _w3():
    move(West)
    move(West)
    move(West)


def _n1():
    move(North)


def _n2():
    move(North)
    move(North)


def _n3():
    move(North)
    move(North)
    move(North)


def _n4():
    move(North)
    move(North)
    move(North)
    move(North)


def _n5():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def _n6():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def _n7():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def _s1():
    move(South)


def _s2():
    move(South)
    move(South)


def _s3():
    move(South)
    move(South)
    move(South)


def _s4():
    move(South)
    move(South)
    move(South)
    move(South)


def _s5():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def _s6():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def _s7():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


SUN_MX = [_w3, _w2, _w1, _m0, _e1, _e2, _e3]
SUN_MY = [_s7, _s6, _s5, _s4, _s3, _s2, _s1, _m0, _n1, _n2, _n3, _n4, _n5, _n6, _n7]


def sunflower_local(target, current):
    dx = SUN_XS[target] - SUN_XS[current]
    if dx:
        SUN_MX[dx + 3]()
    dy = SUN_YS[target] - SUN_YS[current]
    if dy:
        SUN_MY[dy + 7]()
    return target


def sunflower_move(x, y):
    for target, current, positive, negative in [(x, get_pos_x(), East, West), (y, get_pos_y(), North, South)]:
        count = (target - current) % 32
        direction = positive
        if count > 16:
            count = 32 - count
            direction = negative
        for _ in range(count):
            move(direction)


def sunflower_wait(target):
    while get_time() + 1 < target:
        do_a_flip()
    while get_time() < target:
        _ = None


SUN_XS = [0, 1, 2, 3, 3, 2, 1, 0, 0, 1, 2, 3, 3, 2, 1, 0, 0, 1, 2, 3, 3, 2, 1, 0, 0, 1, 2, 3, 3, 2, 1, 0]
SUN_YS = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7]
SUN_FWD = [East, East, East, North, West, West, West, North, East, East, East, North, West, West, West, North, East, East, East, North, West, West, West, North, East, East, East, North, West, West, West]
SUN_BWD = [East, East, East, South, West, West, West, South, East, East, East, South, West, West, West, South, East, East, East, South, West, West, West, South, East, East, East, South, West, West, West]
SUN_DISTS = ((0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 7, 8, 9, 10, 9, 8, 7), (1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6, 7, 6, 7, 8, 9, 8, 7, 8), (2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 6, 5, 6, 7, 8, 7, 6, 7, 8, 7, 8, 9), (3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 6, 7, 8, 9, 8, 7, 6, 7, 8, 9, 10), (4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 7, 8, 9), (3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6, 7, 6, 7, 8), (2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 6, 5, 6, 7, 8, 7, 6, 7), (1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 6, 7, 8, 9, 8, 7, 6), (2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5), (3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6), (4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 6, 5, 6, 7), (5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 6, 7, 8), (6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7), (5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 5, 4, 5, 6), (4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5), (3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4), (4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3), (5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4), (6, 5, 4, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5), (7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6), (8, 7, 6, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5), (7, 6, 5, 6, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4), (6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3), (5, 6, 7, 8, 7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2), (6, 7, 8, 9, 8, 7, 6, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1), (7, 6, 7, 8, 7, 6, 5, 6, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2), (8, 7, 6, 7, 6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3), (9, 8, 7, 6, 5, 6, 7, 8, 7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4), (10, 9, 8, 7, 6, 7, 8, 9, 8, 7, 6, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3), (9, 8, 7, 8, 7, 6, 7, 8, 7, 6, 5, 6, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2), (8, 7, 8, 9, 8, 7, 6, 7, 6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1), (7, 8, 9, 10, 9, 8, 7, 6, 5, 6, 7, 8, 7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0))


if __name__ == "__main__":
    lb_sunflowers()
