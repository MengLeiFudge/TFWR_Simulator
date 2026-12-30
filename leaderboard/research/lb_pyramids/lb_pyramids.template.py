from __builtins__ import *
# 完整轮时间：3:32.339（2026-12-30 v23，Rust 随机 60 轮均值，SD 8.49 秒，95% CI [210.147, 214.532]s；独立留出 601..640 37/40 胜 −8.663 秒，新留出 1001..1060 212.322 秒，C# 种子 1 218.890 秒 −9.601 秒）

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
    costs = ((1, 1, 1), (3, 1, 1), (7, 6, 13), (16, 16, 25), (30, 30, 41), (48, 48, 61), (76, 76, 85), (102, 102, 85), (130, 130, 85), (160, 160, 85), (195, 195, 85), (230, 230, 85), (265, 265, 85), (300, 300, 85))
    while num_items(Power) < 150000:
        if num_items(Power) < 160:
            pyramid_fast_unlock_power(190)
        while num_drones() > 1:
            continue
        set_world_size(26)
        t0 = get_time()
        result, floor = select_and_expose(0, 32, t0 + 0.172)
        if get_world_size() == 26:
            continue
        if len(result) < 3 or len(result) > 6:
            continue
        host_moved = False
        if get_entity_type() != Sunflower:
            # Keep the original scan order for ties between overlapping cones.
            int_eroded = []
            est_w = []
            est_c = []
            total_est_w = 0
            total_est_c = 0
            total_blk_w = 0
            ok = True
            for hole in result:
                ex, ey, dug = hole
                if ex < 0:
                    ok = False
                    break
                if 0 < ex and ex < 26 and 0 < ey and ey < 26:
                    int_eroded.append(hole)
                    r = min(ex, 26-ex, ey, 26-ey)
                    bw, mw, mc = costs[r]
                    if not dug:
                        if r >= 2:
                            mw += (r + 1) * 4
                    est_w.append(mw)
                    est_c.append(mc)
                    total_est_w += mw
                    total_est_c += mc
                    total_blk_w += bw
            if not ok:
                continue
            n_er = len(int_eroded)
            if n_er:

                if num_items(Items.Block) < total_blk_w + 96:
                    continue
                # Allocate 31 drones across the n_er interior cones by closed-form weight
                budget = 32 - num_drones()
                if budget < n_er:
                    while num_drones() > 1:
                        continue
                    budget = 31
                if total_est_c <= budget:
                    alloc = est_c
                    n_wj = total_est_c
                else:
                    alloc = []
                    n_wj = budget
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

                if n_wj > 0 and get_entity_type() != Sunflower:
                    deadline = get_time() + 4
                    pos = 0
                    rem_sz = n_wj
                    for chunk in [16, 8, 4, 2, 1]:
                        while rem_sz >= chunk:
                            hc = spawn_drone(pyramid_dispatch_repair_v8, alloc, pos, pos + chunk, int_eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
                            if hc == None:
                                pyramid_dispatch_repair_v8(alloc, pos, pos + chunk, int_eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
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
        jobs = [22, 21, 26, 27, 23, 24, 25, 20, 18, 12, 29, 28, 19, 4, 10, 8, 30, 31, 17, 16, 14, 7, 13, 6, 9, 2, 5, 15, 11, 0, 3, 1]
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
    # Central scanners join the vertical edges and finish level with their scan rows.
    if i >= 16:
        corner = i - 16
        slot = 5
    x = 26 * (corner % 2)
    y = 26 * (corner // 2)
    pyramid_move_27(x, y)
    base = floor + 1
    sand = Grounds.Sand
    found = []
    if corner and slot != 5:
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
    if y:
        if slot == 5:
            slot = 1
        elif slot == 1:
            slot = 5
    if slot == 5:
        move(d)
        move(d)
        n -= 2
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
        # The y=24 scans already report the upper inner row.
        if horizontal and not y and get_ground_type(inner) != sand:
            report_hole(found, get_pos_x(), yy, floor)
        n -= 2
        if not horizontal:
            n -= 1
            if n > 0:
                move(d)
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
    # Short scans handle the corner slots while central scanners help expose the edges.
    if i < 6 or i >= 10:
        corner_x = 26 * (i % 2)
        corner_y = 26 * (i // 8)
        depth_slot = (i // 2) % 4
        if i < 2:
            corner_y = 26
        elif i == 2:
            corner_x = 26
            depth_slot = 0
        elif i == 4:
            corner_x = 26
            depth_slot = 3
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
        found = []
    else:
        found = edge(i + 10, floor, deadline)
        if get_world_size() != 27 or get_time() > deadline:
            return [(-3, y, 0)]
        move(d)
    sand = Grounds.Sand
    # PYRAMID_SCANS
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
    period = 0.045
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
        start += 0.009
        while True:
            while get_time() < start:
                continue
            if get_ground_type() == sand and get_pos_z() <= -13:
                return
            set_world_size(26)
            start += period
    if first == 2:
        start += 0.005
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
        start += (first - 3) * 0.0008 + 0.0025
    else:
        if first >= 19:
            while get_time() < start + 0.040:
                continue
            if get_world_size() == 27:
                return
            start += period
        start += 0.0015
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


def pyramid_dispatch_repair_v8(alloc, lo, hi, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline):
    if hi - lo == 1:
        return pyramid_run_repair_v8(alloc, lo, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_dispatch_repair_v8, alloc, mid, hi, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    left = pyramid_dispatch_repair_v8(alloc, lo, mid, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    if h == None:
        right = pyramid_dispatch_repair_v8(alloc, mid, hi, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    else:
        right = wait_for(h)
    return left and right


# PYRAMID_TABLES
def pyramid_run_repair_v8(alloc, wi, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline):
    # A cone owns a contiguous interval of leaf indices.
    for owner in range(len(alloc)):
        nw = alloc[owner]
        if wi < nw:
            break
        wi -= nw
    Sand = Grounds.Sand
    E = East
    W = West
    N = North
    S = South

    ex, ey, dug = eroded[owner]
    dig_n = 0
    if not dug:
        dig_n = min(nw, 4)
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

    layers = pyramid_layers(ex * 27 + ey)
    radius = min(ex, 26-ex, ey, 26-ey, 6)
    competitors = []
    safe_d = radius + 1
    n_er = len(eroded)
    for i in range(n_er):
        if i != owner:
            ox, oy, already_dug = eroded[i]
            gap = abs(ox - ex) + abs(oy - ey)
            o_top = min(ox - x0, x1 - ox, oy - y0, y1 - oy) + 1
            other_r = min(o_top - 1, 6)
            if gap <= radius + other_r:
                earlier = 0
                if i < owner:
                    earlier = 1
                competitors.append((ox, oy, earlier))
                sd = (gap - earlier) // 2
                if sd < safe_d:
                    safe_d = sd
    has_comp = len(competitors) > 0

    first = True
    off = nw // 2
    # Unsupported sand can collapse immediately. Check the deadline on every failed placement.
    for L in range(2, len(layers)):
        row = layers[L]
        size = len(row)
        start = swi * size + off
        cs = start // nw
        ce = (start + size) // nw
        off = (off + 5) % nw
        if cs == ce:
            continue
        ac = []
        for j in range(cs, ce):
            x, y = PYR_XY[row[j]]
            if has_comp and L > safe_d + safe_d + 2:
                dist = abs(x-ex) + abs(y-ey)
                if dist > safe_d:
                    keep = True
                    for ox, oy, earlier in competitors:
                        if abs(x-ox) + abs(y-oy) < dist + earlier:
                            keep = False
                            break
                    if not keep:
                        continue
            ac.append((x,y))
        ce = len(ac)
        if not ce:
            continue
        cs = 0
        if first:
            first = False
            fx, fy = ac[0]
            for tx, ty in ac:
                if not ((tx+ty)%2):
                    fx = tx
                    fy = ty
                    break
            fh_cur = L - 1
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
                    if get_time() > deadline or not num_items(Items.Block):
                        return False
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
                    if get_time() > deadline or not num_items(Items.Block):
                        return False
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
                    if get_time() > deadline or not num_items(Items.Block):
                        return False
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
                    if get_time() > deadline or not num_items(Items.Block):
                        return False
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


def pyramid_u5_r0_fix(tx, ty):
    pyramid_move_5(tx, ty)
    Sand = Grounds.Sand
    if get_pos_z() == -3 and get_ground_type() == Grounds.Limestone:
        place(Sand)
    return True


def pyramid_u5_mid_dig(tx, ty):
    pyramid_move_5(tx, ty)
    Sand = Grounds.Sand
    while get_pos_z() > -1:
        dig()
    if get_ground_type() != Sand:
        while get_pos_z() > -3:
            dig()
        if get_pos_z() == -3 and get_ground_type() == Grounds.Limestone:
            place(Sand)
        return 1
    return 0


def pyramid_u5_mid_fix(tx, ty):
    pyramid_move_5(tx, ty)
    Sand = Grounds.Sand
    if get_pos_z() == -3 and get_ground_type() == Grounds.Limestone:
        place(Sand)
    if get_pos_z() == -2 and get_ground_type() == Sand:
        place(Sand)
    return True


def pyramid_u5_tree_fn(fn, cells, lo, hi):
    if hi - lo == 1:
        tx, ty = cells[lo]
        return fn(tx, ty)
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_u5_tree_fn, fn, cells, mid, hi)
    r1 = pyramid_u5_tree_fn(fn, cells, lo, mid)
    r2 = 0
    if h != None:
        r2 = wait_for(h)
    return r1 + r2


def pyramid_u5_all_dig(cells, lo, hi):
    if hi - lo == 1:
        tx, ty, is_mid = cells[lo]
        if is_mid:
            return pyramid_u5_mid_dig(tx, ty)
        pyramid_u5_r0_worker(tx, ty)
        return 0
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_u5_all_dig, cells, mid, hi)
    r1 = pyramid_u5_all_dig(cells, lo, mid)
    r2 = 0
    if h != None:
        r2 = wait_for(h)
    return r1 + r2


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
    all_cells = [
        (0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0),
        (4, 1, 0), (4, 2, 0), (4, 3, 0), (4, 4, 0),
        (3, 4, 0), (2, 4, 0), (1, 4, 0), (0, 4, 0),
        (0, 3, 0), (0, 2, 0), (0, 1, 0),
        (1, 1, 1), (2, 1, 1), (3, 1, 1), (3, 2, 1),
        (3, 3, 1), (2, 3, 1), (1, 3, 1), (1, 2, 1),
    ]
    while num_items(Items.Power) < target_power:
        clear()
        while get_ground_type() != Dirt and get_ground_type(E) != Dirt and get_ground_type(N) != Dirt:
            clear()
        h_all = spawn_drone(pyramid_u5_all_dig, all_cells, 0, 24)
        pyramid_move_5(2, 2)
        if get_ground_type() != Sand and get_ground_type() != Limestone:
            while get_ground_type() != Limestone and get_pos_z() > -3:
                dig()
            if get_pos_z() == -3 and get_ground_type() == Limestone:
                place(Sand)
        elif get_pos_z() == -3:
            place(Sand)
        m_dug = 0
        if h_all != None:
            m_dug = wait_for(h_all)
        if get_entity_type() == Sunflower:
            harvest()
            continue
        if m_dug:
            h_r0 = spawn_drone(pyramid_u5_tree_fn, pyramid_u5_r0_fix, r0_cells, 0, 16)
            if h_r0 != None:
                wait_for(h_r0)
            if get_entity_type() == Sunflower:
                harvest()
                continue
        if get_pos_z() == -3 and get_ground_type() == Limestone:
            place(Sand)
        if get_pos_z() == -2 and get_ground_type() == Sand:
            place(Sand)
        if get_entity_type() == Sunflower:
            harvest()
            continue
        h_mid = spawn_drone(pyramid_u5_tree_fn, pyramid_u5_mid_fix, mid_cells, 0, 8)
        if h_mid != None:
            wait_for(h_mid)
        if get_entity_type() == Sunflower:
            harvest()
            continue
        for _ in range(3):
            if get_entity_type() == Sunflower or get_pos_z() >= 0:
                break
            place(Sand)
        if get_entity_type() == Sunflower:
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
