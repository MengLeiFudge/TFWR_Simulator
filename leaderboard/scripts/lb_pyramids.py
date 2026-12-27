from __builtins__ import *
# 完整轮时间：4:01.912（2026-12-28 v19，Rust 随机 60 轮均值，SD 11.443 秒，固定与留出 40/40 胜，分别省 6.331、7.136 秒）

def lb_pyramids():
    Sand = Grounds.Sand
    Power = Items.Power
    Sunflower = Entities.Sunflower
    E = East
    W = West
    x0 = 0
    x1 = 26
    y0 = 0
    y1 = 26
    H = 14
    cx = 13
    cy = 13
    while num_items(Power) < 150000:
        if num_items(Power) < 160:
            pyramid_fast_unlock_power(250)
        while num_drones() > 1:
            continue
        set_world_size(26)
        t0 = get_time()
        result, floor = select_and_expose(0, 32, t0 + 0.19)
        if get_world_size() == 26:
            continue
        if len(result) < 3 or len(result) > 6:
            continue
        true_eroded = []
        dug_map = {}
        ok = True
        for x, y, dug in result:
            if x < 0:
                ok = False
            else:
                true_eroded.append((x, y))
                dug_map[x * 32 + y] = dug
        if not ok:
            continue
        host_moved = False
        if get_entity_type() != Sunflower:
            # Filter to interior eroded columns (r=0 eroded cols have radius=0 and were already fixed in Phase 3!)
            int_eroded = []
            for ex, ey in true_eroded:
                if ex > x0 and ex < x1 and ey > y0 and ey < y1:
                    int_eroded.append((ex, ey))
            n_er = len(int_eroded)
            if n_er > 0:
                # O(1) lookup-table calibrated cone weight
                w_tbl = [1, 1, 3, 7, 16, 30, 48, 76, 102, 130, 160, 195, 230, 265, 300, 335]
                aw_tbl = [1, 1, 1, 6, 16, 30, 48, 76, 102, 130, 160, 195, 230, 265, 300, 335]
                est_w = []
                est_c = []
                total_est_w = 0
                total_est_c = 0
                total_blk_w = 0
                half_h = (H - 1) // 2
                for ex, ey in int_eroded:
                    e_top = min(ex - x0, x1 - ex, ey - y0, y1 - ey) + 1
                    rad = e_top - 1
                    if rad > half_h:
                        rad = half_h
                    if e_top == 2:
                        mc = 1
                    else:
                        mc = 1 + 2 * rad * (rad + 1)
                    bw = w_tbl[e_top]
                    mw = aw_tbl[e_top]
                    if not dug_map[ex * 32 + ey] and e_top >= 3:
                        mw += e_top * 4
                    est_w.append(mw)
                    est_c.append(mc)
                    total_est_w += mw
                    total_est_c += mc
                    total_blk_w += bw

                if num_items(Items.Block) < total_blk_w + 256:
                    continue
                # Allocate 31 drones across the n_er interior cones by closed-form weight
                budget = 32 - num_drones()
                if budget < n_er:
                    while num_drones() > 1:
                        continue
                    budget = 31
                alloc = []
                if total_est_c <= budget:
                    for ci in range(n_er):
                        alloc.append(est_c[ci])
                else:
                    used = 0
                    for ci in range(n_er):
                        w = (est_w[ci] * budget) // total_est_w
                        if w < 1:
                            w = 1
                        if w > est_c[ci]:
                            w = est_c[ci]
                        alloc.append(w)
                        used += w
                    while used < budget:
                        best_c = -1
                        best_ratio = 0.0
                        for ci in range(n_er):
                            if alloc[ci] < est_c[ci]:
                                rv = est_w[ci] / alloc[ci]
                                if rv > best_ratio:
                                    best_ratio = rv
                                    best_c = ci
                        if best_c < 0:
                            break
                        alloc[best_c] += 1
                        used += 1
                    while used > budget:
                        best_c = -1
                        best_w = 1
                        for ci in range(n_er):
                            if alloc[ci] > best_w:
                                best_w = alloc[ci]
                                best_c = ci
                        if best_c < 0:
                            break
                        alloc[best_c] -= 1
                        used -= 1

                # Build lightweight descriptor jobs: (owner_ci, wi, nw, dig_n) — ZERO column lists serialized!
                # Order cones by est_w descending so heaviest cone gets shallowest spawn depth!
                c_ord = []
                for ci in range(n_er):
                    c_ord.append(ci)
                for i in range(1, n_er):
                    v = c_ord[i]
                    kv = est_w[v]
                    j = i - 1
                    while j >= 0 and est_w[c_ord[j]] < kv:
                        c_ord[j + 1] = c_ord[j]
                        j -= 1
                    c_ord[j + 1] = v
                worker_jobs = []
                for ci in c_ord:
                    nw = alloc[ci]
                    ex_i, ey_i = int_eroded[ci]
                    if dug_map[ex_i * 32 + ey_i]:
                        dn = 0
                    else:
                        dn = nw
                        if dn > 4:
                            dn = 4
                    for wi in range(nw):
                        worker_jobs.append((ci, wi, nw, dn))

                n_wj = len(worker_jobs)
                if n_wj > 0 and get_entity_type() != Sunflower:
                    deadline = get_time() + 4
                    rep_hs = []
                    pos = 0
                    rem_sz = n_wj
                    for chunk in [16, 8, 4, 2, 1]:
                        while rem_sz >= chunk:
                            hc = spawn_drone(pyramid_dispatch_repair_v8, worker_jobs, pos, pos + chunk, int_eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
                            if hc != None:
                                rep_hs.append(hc)
                            else:
                                pyramid_dispatch_repair_v8(worker_jobs, pos, pos + chunk, int_eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
                            pos += chunk
                            rem_sz -= chunk
                    if get_pos_x() != cx or get_pos_y() != cy:
                        pyramid_move_27(cx, cy)
                        host_moved = True
                    # Overlap the existing depth sync with repairs below the apex.
                    if not host_moved and get_pos_z() < floor + H and get_entity_type() != Sunflower:
                        move(E)
                        move(W)
                        host_moved = True
                    # Place or dig can complete the pyramid before workers return.
                    while num_drones() > 1:
                        if get_entity_type() == Sunflower:
                            break
                if get_entity_type() != Sunflower and get_pos_z() < floor + H:
                    if not host_moved:
                        move(E)
                        move(W)
                    place(Sand)

        if get_entity_type() == Sunflower:
            harvest()


def select_and_expose(lo, hi, start):
    if hi - lo == 1:
        select_maps(lo, start)
        floor = get_pos_z() - 1
        deadline = get_time() + 2.3
        jobs = [22, 4, 8, 12, 5, 9, 13, 6, 10, 14, 7, 11, 15, 0, 1, 2, 3, 16, 17, 18, 19, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31]
        job = jobs[lo]
        if job < 16:
            return (edge(job, floor, deadline), floor)
        found = scan(job - 16, floor, deadline)
        if lo == 0 and get_world_size() == 27:
            move(North)
        return (found, floor)
    mid = (lo + hi) // 2
    handle = spawn_drone(select_and_expose, mid, hi, start)
    found, floor = select_and_expose(lo, mid, start)
    more, other_floor = wait_for(handle)
    if floor != other_floor:
        return ([(-6, lo, 0)], floor)
    for p in more:
        found.append(p)
    return (found, floor)


def report_hole(found, x, y, floor):
    dug = 0
    if num_drones() < 32:
        if spawn_drone(pyramid_onsite_dig, x, y, floor) != None:
            dug = 1
    found.append((x, y, dug))


def edge(i, floor, deadline):
    corner = i // 4
    slot = i % 4
    x = 26 * (corner % 2)
    y = 26 * (corner // 2)
    pyramid_move_27(x, y)
    base = floor + 1
    sand = Grounds.Sand
    found = []
    if corner:
        depth_slot = slot + 4
        while True:
            z = get_pos_z()
            if z <= base:
                break
            if get_world_size() != 27 or get_time() > deadline:
                return [(-1, corner, 0)]
            if -z % 8 == depth_slot:
                dig()
        if get_ground_type() != sand:
            if slot == 0:
                if get_ground_type() == Grounds.Dirt:
                    dig()
                if get_pos_z() == floor and get_ground_type() == Grounds.Limestone:
                    place(sand)
                    found.append((x, y, 1))
                else:
                    set_world_size(26)
                    return [(-2, corner, 0)]
            while get_ground_type() != sand:
                if get_world_size() != 27 or get_time() > deadline:
                    return [(-2, corner, 0)]
    horizontal = slot % 2 == 0
    if horizontal:
        d = East
        back = West
        n = 13
        if x:
            d = West
            back = East
            n = 12
        inner = North
        yy = 1
        if y:
            inner = South
            yy = 25
    else:
        d = North
        back = South
        n = 13
        if y:
            d = South
            back = North
            n = 12
    if slot < 2:
        move(d)
        n -= 1
    while n > 0:
        move(d)
        while get_pos_z(back) > base:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-5, corner, 0)]
        while get_pos_z() > base:
            if get_world_size() != 27:
                return []
            dig()
        if get_ground_type() != sand:
            found.append((get_pos_x(), get_pos_y(), 1))
            pyramid_floor_sand(floor)
        if horizontal and get_ground_type(inner) != sand:
            report_hole(found, get_pos_x(), yy, floor)
        n -= 2
        if n > 0:
            move(d)
    return found


def scan(i, floor, deadline):
    y = 3 + (i // 2) * 3
    x = 1
    step = 1
    d = East
    end = 13
    if i % 2:
        x = 25
        step = -1
        d = West
        end = 14
    if i % 2 or i >= 8:
        corner_x = 26 * (i % 2)
        corner_y = 26 * (i // 8)
        depth_slot = (i // 2) % 4
        base = floor + 1
        pyramid_move_27(corner_x, corner_y)
        while True:
            z = get_pos_z()
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
            if z <= base:
                break
            if -z % 8 == depth_slot:
                dig()
        pyramid_move_from_to_27(corner_x, corner_y, x, y)
    else:
        pyramid_move_27(x, y)
    found = []
    sand = Grounds.Sand
    top = floor + 14
    lanes = [(y-1, South, abs(y-14)), (y, None, abs(y-13)), (y+1, North, abs(y-12))]
    while True:
        dx = abs(x - 13)
        for yy, direction, dy in lanes:
            target = top - max(dx, dy)
            while get_pos_z(direction) > target:
                if get_world_size() != 27 or get_time() > deadline:
                    return [(-3, y, 0)]
            if get_ground_type(direction) != sand:
                report_hole(found, x, yy, floor)
        if x == end:
            return found
        move(d)
        x += step


def select_maps(first, start):
    sand = Grounds.Sand
    dirt = Grounds.Dirt
    period = 0.05
    if first == 0:
        while True:
            while get_time() < start:
                continue
            set_world_size(27)
            start += period
            while get_time() < start - 0.005:
                continue
            if get_world_size() == 27:
                return
    if first == 1:
        start += 0.013
        while True:
            while get_time() < start:
                continue
            if get_ground_type() == sand and get_pos_z() <= -13:
                return
            set_world_size(26)
            start += period
    if first == 2:
        start += 0.009
        while True:
            while get_time() < start:
                continue
            if get_pos_z() == -13 and get_ground_type() == dirt:
                dig()
            start += period
            while get_time() < start - 0.02:
                continue
            if get_world_size() == 27:
                return
    if first < 6:
        start += (first - 3) * 0.0015 + 0.004
    else:
        if first >= 19:
            while get_time() < start + 0.045:
                continue
            if get_world_size() == 27:
                return
            start += period
        start += 0.0018
    while True:
        while get_time() < start:
            continue
        if get_time() < start + 0.001:
            if first >= 6 or get_pos_z() > -13:
                dig()
        if first >= 6:
            start += period
        start += period
        while get_time() < start - 0.012:
            continue
        if get_world_size() == 27:
            return


def pyramid_onsite_dig(ex, ey, floor):
    cur_x = get_pos_x()
    cur_y = get_pos_y()
    if cur_x != ex or cur_y != ey:
        pyramid_move_from_to_27(cur_x, cur_y, ex, ey)
    Sand = Grounds.Sand
    while get_pos_z() > floor and get_ground_type() != Sand:
        dig()
    if get_pos_z() == floor and get_ground_type() != Sand:
        place(Sand)
    if get_pos_z() == floor + 1:
        f1 = floor + 1
        if get_pos_z(East) >= f1 and get_pos_z(West) >= f1 and get_pos_z(North) >= f1 and get_pos_z(South) >= f1:
            if get_ground_type(East) == Sand and get_ground_type(West) == Sand and get_ground_type(North) == Sand and get_ground_type(South) == Sand:
                place(Sand)
    return True


def pyramid_floor_sand(floor):
    while get_pos_z() > floor:
        dig()
    if get_pos_z() == floor:
        place(Grounds.Sand)


def pyramid_dispatch_repair_v8(worker_jobs, lo, hi, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline):
    if hi - lo == 1:
        return pyramid_run_repair_v8(worker_jobs[lo], eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_dispatch_repair_v8, worker_jobs, mid, hi, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    left = pyramid_dispatch_repair_v8(worker_jobs, lo, mid, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    if h == None:
        right = pyramid_dispatch_repair_v8(worker_jobs, mid, hi, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    else:
        right = wait_for(h)
    return left and right


def pyramid_plan_cone_a2(eroded, owner, x0, x1, y0, y1, floor, cx, cy, H):
    ex, ey = eroded[owner]
    e_top = min(ex - x0, x1 - ex, ey - y0, y1 - ey) + 1
    half_h = (H - 1) // 2
    radius = min(e_top - 1, half_h)
    hm1 = H - 1
    max_cL = min(e_top + e_top - 1, hm1)

    layers = []
    for _ in range(max_cL + 1):
        layers.append([])

    competitors = []
    safe_d = radius + 1
    n_er = len(eroded)
    for i in range(n_er):
        if i != owner:
            ox, oy = eroded[i]
            gap = abs(ox - ex) + abs(oy - ey)
            o_top = min(ox - x0, x1 - ox, oy - y0, y1 - oy) + 1
            other_r = min(o_top - 1, half_h)
            if gap <= radius + other_r:
                earlier = 0
                if i < owner:
                    earlier = 1
                competitors.append((ox, oy, earlier))
                sd = (gap - earlier) // 2
                if sd < safe_d:
                    safe_d = sd
    has_comp = len(competitors) > 0

    if abs(cy - ey) >= abs(cx - ex):
        dx_lo = max(-radius, x0 + 1 - ex)
        dx_hi = min(radius, x1 - 1 - ex)
        serp = 0
        for dx in range(dx_lo, dx_hi + 1):
            x = ex + dx
            adx = abs(dx)
            dx_c = abs(x - cx)
            max_top_col = H - dx_c
            if adx and adx + adx >= max_top_col:
                continue
            rem = min(radius - adx, (max_top_col - 1) // 2 - adx)
            if rem < 0:
                continue
            y_lo = max(ey - rem, y0 + 1)
            y_hi = min(ey + rem, y1 - 1)
            if not serp:
                ys = range(y_lo, y_hi + 1)
            else:
                ys = range(y_hi, y_lo - 1, -1)
            serp = 1 - serp
            col_top = max_top_col
            if col_top > hm1:
                col_top = hm1
            if not has_comp:
                for y in ys:
                    ay = abs(y - cy)
                    if ay > dx_c:
                        top = H - ay
                    else:
                        top = col_top
                    dist = adx + abs(y - ey)
                    if dist:
                        bottom = dist + dist
                    else:
                        bottom = 1
                    if bottom < top:
                        cell = (x, y)
                        for L in range(bottom + 1, top + 1):
                            layers[L].append(cell)
            else:
                for y in ys:
                    ay = abs(y - cy)
                    if ay > dx_c:
                        top = H - ay
                    else:
                        top = col_top
                    dist = adx + abs(y - ey)
                    if dist:
                        bottom = dist + dist
                    else:
                        bottom = 1
                    if bottom < top:
                        if dist > safe_d:
                            keep = True
                            for ox, oy, earlier in competitors:
                                if abs(x - ox) + abs(y - oy) < dist + earlier:
                                    keep = False
                                    break
                            if not keep:
                                continue
                        cell = (x, y)
                        for L in range(bottom + 1, top + 1):
                            layers[L].append(cell)
    else:
        dy_lo = max(-radius, y0 + 1 - ey)
        dy_hi = min(radius, y1 - 1 - ey)
        serp = 0
        for dy in range(dy_lo, dy_hi + 1):
            y = ey + dy
            ady = abs(dy)
            dy_c = abs(y - cy)
            max_top_row = H - dy_c
            if ady and ady + ady >= max_top_row:
                continue
            rem = min(radius - ady, (max_top_row - 1) // 2 - ady)
            if rem < 0:
                continue
            x_lo = max(ex - rem, x0 + 1)
            x_hi = min(ex + rem, x1 - 1)
            if not serp:
                xs = range(x_lo, x_hi + 1)
            else:
                xs = range(x_hi, x_lo - 1, -1)
            serp = 1 - serp
            row_top = max_top_row
            if row_top > hm1:
                row_top = hm1
            if not has_comp:
                for x in xs:
                    ax = abs(x - cx)
                    if ax > dy_c:
                        top = H - ax
                    else:
                        top = row_top
                    dist = ady + abs(x - ex)
                    if dist:
                        bottom = dist + dist
                    else:
                        bottom = 1
                    if bottom < top:
                        cell = (x, y)
                        for L in range(bottom + 1, top + 1):
                            layers[L].append(cell)
            else:
                for x in xs:
                    ax = abs(x - cx)
                    if ax > dy_c:
                        top = H - ax
                    else:
                        top = row_top
                    dist = ady + abs(x - ex)
                    if dist:
                        bottom = dist + dist
                    else:
                        bottom = 1
                    if bottom < top:
                        if dist > safe_d:
                            keep = True
                            for ox, oy, earlier in competitors:
                                if abs(x - ox) + abs(y - oy) < dist + earlier:
                                    keep = False
                                    break
                            if not keep:
                                continue
                        cell = (x, y)
                        for L in range(bottom + 1, top + 1):
                            layers[L].append(cell)
    return layers

def pyramid_run_repair_v8(job, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline):
    owner, wi, nw, dig_n = job
    Sand = Grounds.Sand
    E = East
    W = West
    N = North
    S = South

    ex, ey = eroded[owner]
    cur_x = get_pos_x()
    cur_y = get_pos_y()

    if wi < dig_n:
        if cur_x != ex or cur_y != ey:
            pyramid_move_from_to_27(cur_x, cur_y, ex, ey)
            cur_x = ex
            cur_y = ey
        if get_ground_type() != Sand:
            floor_d = -floor
            if dig_n <= 1 or get_pos_z() <= floor + 2:
                if not wi:
                    while get_pos_z() > floor:
                        dig()
                    if get_pos_z() == floor and get_ground_type() != Sand:
                        place(Sand)
                else:
                    spins = 0
                    while get_ground_type() != Sand:
                        if get_pos_z() <= floor - 1:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline or not num_items(Items.Block):
                                return False
                            spins = 0
            else:
                safe_d = floor_d - 2
                prev_d = -1
                stall = 0
                while True:
                    d = -get_pos_z()
                    if d >= safe_d or get_ground_type() == Sand:
                        break
                    if d % dig_n == wi:
                        dig()
                        prev_d = d
                        stall = 0
                    elif not wi:
                        if d == prev_d:
                            stall += 1
                            if stall > 250:
                                dig()
                                stall = 0
                        else:
                            prev_d = d
                            stall = 0
                if not wi:
                    while get_pos_z() > floor and get_ground_type() != Sand:
                        dig()
                    if get_pos_z() == floor and get_ground_type() != Sand:
                        place(Sand)

    if dig_n > 0 and dig_n < nw:
        half_d = dig_n // 2
        if wi < half_d:
            swi = wi
        elif wi < dig_n:
            swi = nw - 1 - (wi - half_d)
        else:
            swi = half_d + (wi - dig_n)
    else:
        swi = wi

    layers = pyramid_plan_cone_a2(eroded, owner, x0, x1, y0, y1, floor, cx, cy, H)

    half_nw = nw // 2
    first_col = None
    n_wl = len(layers)
    min_L = n_wl
    max_L = n_wl - 1
    off_cur = half_nw % nw
    for L in range(2, n_wl):
        ac = layers[L]
        n_ac = len(ac)
        if n_ac:
            cs = (swi * n_ac + off_cur) // nw
            ce = ((swi + 1) * n_ac + off_cur) // nw
            if cs < ce:
                min_L = L
                fx0, fy0 = ac[cs]
                for j in range(cs, ce):
                    tx0, ty0 = ac[j]
                    if not ((tx0 + ty0) % 2):
                        fx0 = tx0
                        fy0 = ty0
                        break
                first_col = (fx0, fy0, L - 1)
                break
        off_cur += 5
        if off_cur >= nw:
            off_cur = off_cur % nw

    if first_col == None:
        return True

    fx, fy, fh_cur = first_col
    if cur_x != fx or cur_y != fy:
        pyramid_move_from_to_27(cur_x, cur_y, fx, fy)
        cur_x = fx
        cur_y = fy
    collapse_z = floor + fh_cur
    spins = 0
    if fx == ex and fy == ey:
        while get_ground_type() != Sand:
            spins += 1
            if spins > 200:
                if get_time() > deadline:
                    return False
                spins = 0
    else:
        while get_pos_z() > collapse_z:
            spins += 1
            if spins > 200:
                if get_time() > deadline:
                    return False
                spins = 0

    off = off_cur
    for L in range(min_L, max_L + 1):
        ac = layers[L]
        n_ac = len(ac)
        if n_ac:
            cs = (swi * n_ac + off) // nw
            ce = ((swi + 1) * n_ac + off) // nw
            if cs < ce:
                tz = floor + L
                tz_m1 = tz - 1
                cnt_c = ce - cs
                if cnt_c == 1:
                    px, py = ac[cs]
                    if cur_x != px or cur_y != py:
                        pyramid_move_from_to_27(cur_x, cur_y, px, py)
                        cur_x = px
                        cur_y = py
                    if not ((px + py) % 2):
                        spins = 0
                        while get_pos_z() < tz:
                            if get_pos_z() <= floor:
                                return True
                            while get_pos_z(E) < tz_m1:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(W) < tz_m1:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(N) < tz_m1:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(S) < tz_m1:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            place(Sand)
                            za = get_pos_z()
                            if za >= tz:
                                break
                            if za <= floor:
                                return True
                            if not num_items(Items.Block):
                                return False
                            spins += 1
                            if spins > 2000:
                                if get_time() > deadline or not num_items(Items.Block):
                                    return False
                                spins = 0
                    else:
                        hl = H - L
                        req_e = tz
                        if px == cx + hl:
                            req_e = tz_m1
                        req_w = tz
                        if px == cx - hl:
                            req_w = tz_m1
                        req_n = tz
                        if py == cy + hl:
                            req_n = tz_m1
                        req_s = tz
                        if py == cy - hl:
                            req_s = tz_m1
                        spins = 0
                        while get_pos_z() < tz:
                            if get_pos_z() <= floor:
                                return True
                            while get_pos_z(E) < req_e:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(W) < req_w:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(N) < req_n:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(S) < req_s:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            place(Sand)
                            za = get_pos_z()
                            if za >= tz:
                                break
                            if za <= floor:
                                return True
                            if not num_items(Items.Block):
                                return False
                            spins += 1
                            if spins > 2000:
                                if get_time() > deadline or not num_items(Items.Block):
                                    return False
                                spins = 0
                else:
                    ax0, ay0 = ac[cs]
                    ax1, ay1 = ac[ce - 1]
                    if abs(ax1 - cur_x) + abs(ay1 - cur_y) < abs(ax0 - cur_x) + abs(ay0 - cur_y):
                        w_rng = range(ce - 1, cs - 1, -1)
                        b_rng = range(cs, ce)
                    else:
                        w_rng = range(cs, ce)
                        b_rng = range(ce - 1, cs - 1, -1)
                    for j in w_rng:
                        px, py = ac[j]
                        if (px + py) % 2:
                            continue
                        if cur_x != px or cur_y != py:
                            pyramid_move_from_to_27(cur_x, cur_y, px, py)
                            cur_x = px
                            cur_y = py
                        spins = 0
                        while get_pos_z() < tz:
                            if get_pos_z() <= floor:
                                return True
                            while get_pos_z(E) < tz_m1:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(W) < tz_m1:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(N) < tz_m1:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(S) < tz_m1:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            place(Sand)
                            za = get_pos_z()
                            if za >= tz:
                                break
                            if za <= floor:
                                return True
                            if not num_items(Items.Block):
                                return False
                            spins += 1
                            if spins > 2000:
                                if get_time() > deadline or not num_items(Items.Block):
                                    return False
                                spins = 0
                    hl = H - L
                    bx_hi = cx + hl
                    bx_lo = cx - hl
                    by_hi = cy + hl
                    by_lo = cy - hl
                    for j in b_rng:
                        px, py = ac[j]
                        if not ((px + py) % 2):
                            continue
                        if cur_x != px or cur_y != py:
                            pyramid_move_from_to_27(cur_x, cur_y, px, py)
                            cur_x = px
                            cur_y = py
                        req_e = tz
                        if px == bx_hi:
                            req_e = tz_m1
                        req_w = tz
                        if px == bx_lo:
                            req_w = tz_m1
                        req_n = tz
                        if py == by_hi:
                            req_n = tz_m1
                        req_s = tz
                        if py == by_lo:
                            req_s = tz_m1
                        spins = 0
                        while get_pos_z() < tz:
                            if get_pos_z() <= floor:
                                return True
                            while get_pos_z(E) < req_e:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(W) < req_w:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(N) < req_n:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            while get_pos_z(S) < req_s:
                                spins += 1
                                if spins > 128:
                                    if get_pos_z() <= floor:
                                        return True
                                    if get_time() > deadline or not num_items(Items.Block):
                                        return False
                                    spins = 0
                            place(Sand)
                            za = get_pos_z()
                            if za >= tz:
                                break
                            if za <= floor:
                                return True
                            if not num_items(Items.Block):
                                return False
                            spins += 1
                            if spins > 2000:
                                if get_time() > deadline or not num_items(Items.Block):
                                    return False
                                spins = 0
        off += 5
        if off >= nw:
            off = off % nw
    return True


def pyramid_move_27(tx, ty):
    pyramid_move_from_to_27(get_pos_x(), get_pos_y(), tx, ty)


def pyramid_move_from_to_27(cx, cy, tx, ty):
    if cx != tx:
        dx = (tx - cx) % 27
        if dx <= 13:
            for _ in range(dx):
                move(East)
        else:
            for _ in range(27 - dx):
                move(West)
    if cy != ty:
        dy = (ty - cy) % 27
        if dy <= 13:
            for _ in range(dy):
                move(North)
        else:
            for _ in range(27 - dy):
                move(South)


def pyramid_u5_r0_worker(tx, ty):
    pyramid_move_5(tx, ty)
    Sand = Grounds.Sand
    while get_pos_z() > -2:
        dig()
    if get_ground_type() != Sand:
        if get_pos_z() > -3:
            dig()
        if get_pos_z() == -3 and get_ground_type() == Grounds.Limestone:
            place(Sand)
    return True


def pyramid_u5_r0_tree(cells, lo, hi):
    if hi - lo == 1:
        tx, ty = cells[lo]
        return pyramid_u5_r0_worker(tx, ty)
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_u5_r0_tree, cells, mid, hi)
    pyramid_u5_r0_tree(cells, lo, mid)
    if h != None:
        wait_for(h)
    return True


def pyramid_fast_unlock_power(target_power):
    set_world_size(5)
    Dirt = Grounds.Dirt
    Sand = Grounds.Sand
    Limestone = Grounds.Limestone
    Sunflower = Entities.Sunflower
    E = East
    N = North
    r0_cells = [
        (0, 0), (1, 0), (2, 0), (3, 0), (4, 0),
        (4, 1), (4, 2), (4, 3), (4, 4),
        (3, 4), (2, 4), (1, 4), (0, 4),
        (0, 3), (0, 2), (0, 1),
    ]
    mid_cells = [(1, 1), (2, 1), (3, 1), (3, 2), (3, 3), (2, 3), (1, 3), (1, 2)]
    while num_items(Items.Power) < target_power:
        clear()
        while get_ground_type() != Dirt and get_ground_type(E) != Dirt and get_ground_type(N) != Dirt:
            clear()
        h_r0 = spawn_drone(pyramid_u5_r0_tree, r0_cells, 0, 16)
        pyramid_move_5(2, 2)
        if h_r0 != None:
            wait_for(h_r0)
        if get_entity_type() == Sunflower:
            harvest()
            continue
        need_l2 = []
        for mx, my in mid_cells:
            pyramid_move_5(mx, my)
            if get_pos_z() == -3:
                break
            while get_pos_z() > -1:
                dig()
            if get_ground_type() != Sand:
                while get_pos_z() > -3:
                    dig()
                place(Sand)
                need_l2.append((mx, my))
        pyramid_move_5(2, 2)
        if get_entity_type() != Sunflower:
            if get_ground_type() != Sand and get_ground_type() != Limestone:
                while get_ground_type() != Limestone:
                    dig()
                place(Sand)
            elif get_pos_z() == -3:
                place(Sand)
            if get_pos_z() < -1:
                place(Sand)
            for mx, my in need_l2:
                pyramid_move_5(mx, my)
                if get_pos_z() < -1:
                    place(Sand)
            pyramid_move_5(2, 2)
            while get_entity_type() != Sunflower and get_pos_z() < 0:
                place(Sand)
        harvest()


def pyramid_move_5(tx, ty):
    dx = (tx - get_pos_x()) % 5
    if dx == 1:
        move(East)
    elif dx == 2:
        move(East)
        move(East)
    elif dx == 3:
        move(West)
        move(West)
    elif dx == 4:
        move(West)
    dy = (ty - get_pos_y()) % 5
    if dy == 1:
        move(North)
    elif dy == 2:
        move(North)
        move(North)
    elif dy == 3:
        move(South)
        move(South)
    elif dy == 4:
        move(South)


if __name__ == "__main__":
    lb_pyramids()
