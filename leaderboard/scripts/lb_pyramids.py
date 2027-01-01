from __builtins__ import *
# 完整轮时间：3:32.074（2027-01-01 v25，Rust 1–8 均值，独立 2101–2120 全胜，均省 1.112 秒）
# 生成自：leaderboard/research/lb_pyramids/pyramids_gen.py + leaderboard/research/lb_pyramids/lb_pyramids.template.py
# 生成配置：leaderboard/research/lb_pyramids/lb_pyramids.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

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
    if i == 6:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 1, 11, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 1, 12, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 1, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 2, 11, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 2, 12, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 2, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 3, 11, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 3, 12, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 3, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 4, 11, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 4, 12, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 4, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 5, 11, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 5, 12, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 5, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 6, 11, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 6, 12, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 6, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 7, 11, floor)
        while get_pos_z() > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 7, 12, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 7, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 8, 11, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 8, 12, floor)
        while get_pos_z(North) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 8, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 9, 11, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 9, 12, floor)
        while get_pos_z(North) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 9, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 10, 11, floor)
        while get_pos_z() > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 10, 12, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 10, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 11, 11, floor)
        while get_pos_z() > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 11, 12, floor)
        while get_pos_z(North) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 11, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 12, 11, floor)
        while get_pos_z() > floor + 13:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 12, 12, floor)
        while get_pos_z(North) > floor + 13:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 12, 13, floor)
        move(East)
        while get_pos_z(South) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 13, 11, floor)
        while get_pos_z() > floor + 13:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 13, 12, floor)
        while get_pos_z(North) > floor + 14:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 13, 13, floor)
        return found
    if i == 7:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 25, 11, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 25, 12, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 25, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 24, 11, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 24, 12, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 24, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 23, 11, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 23, 12, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 23, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 22, 11, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 22, 12, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 22, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 21, 11, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 21, 12, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 21, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 20, 11, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 20, 12, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 20, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 19, 11, floor)
        while get_pos_z() > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 19, 12, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 19, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 18, 11, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 18, 12, floor)
        while get_pos_z(North) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 18, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 17, 11, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 17, 12, floor)
        while get_pos_z(North) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 17, 13, floor)
        move(West)
        while get_pos_z(South) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 16, 11, floor)
        while get_pos_z() > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 16, 12, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 16, 13, floor)
        return found
    if i == 8:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 1, 14, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 1, 15, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 1, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 2, 14, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 2, 15, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 2, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 3, 14, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 3, 15, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 3, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 4, 14, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 4, 15, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 4, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 5, 14, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 5, 15, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 5, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 6, 14, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 6, 15, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 6, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 7, 14, floor)
        while get_pos_z() > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 7, 15, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 7, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 8, 14, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 8, 15, floor)
        while get_pos_z(North) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 8, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 9, 14, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 9, 15, floor)
        while get_pos_z(North) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 9, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 10, 14, floor)
        while get_pos_z() > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 10, 15, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 10, 16, floor)
        move(East)
        while get_pos_z(South) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 11, 14, floor)
        while get_pos_z() > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 11, 15, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 11, 16, floor)
        return found
    if i == 9:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 25, 14, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 25, 15, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 25, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 24, 14, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 24, 15, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 24, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 23, 14, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 23, 15, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 23, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 22, 14, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 22, 15, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 22, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 21, 14, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 21, 15, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 21, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 20, 14, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 20, 15, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 20, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 19, 14, floor)
        while get_pos_z() > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 19, 15, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 19, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 18, 14, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 18, 15, floor)
        while get_pos_z(North) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 18, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 17, 14, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 17, 15, floor)
        while get_pos_z(North) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 17, 16, floor)
        move(West)
        while get_pos_z(South) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 16, 14, floor)
        while get_pos_z() > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 16, 15, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 16, 16, floor)
        return found
    if i == 4:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 1, 8, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 1, 9, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 1, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 2, 8, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 2, 9, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 2, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 3, 8, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 3, 9, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 3, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 4, 8, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 4, 9, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 4, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 5, 8, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 5, 9, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 5, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 6, 8, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 6, 9, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 6, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 7, 8, floor)
        while get_pos_z() > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 7, 9, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 7, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 8, 8, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 8, 9, floor)
        while get_pos_z(North) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 8, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 9, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 9, 9, floor)
        while get_pos_z(North) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 9, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 10, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 10, 9, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 10, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 11, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 11, 9, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 11, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 12, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 12, 9, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 12, 10, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 13, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 13, 9, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 13, 10, floor)
        return found
    if i == 5:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 25, 8, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 25, 9, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 25, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 24, 8, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 24, 9, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 24, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 23, 8, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 23, 9, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 23, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 22, 8, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 22, 9, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 22, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 21, 8, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 21, 9, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 21, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 20, 8, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 20, 9, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 20, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 19, 8, floor)
        while get_pos_z() > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 19, 9, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 19, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 18, 8, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 18, 9, floor)
        while get_pos_z(North) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 18, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 17, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 17, 9, floor)
        while get_pos_z(North) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 17, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 16, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 16, 9, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 16, 10, floor)
        move(West)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 15, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 15, 9, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 15, 10, floor)
        move(North)
        move(North)
        move(North)
        while get_pos_z(South) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 15, 11, floor)
        while get_pos_z() > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 15, 12, floor)
        while get_pos_z(North) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 15, 13, floor)
        return found
    if i == 10:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 1, 17, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 1, 18, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 1, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 2, 17, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 2, 18, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 2, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 3, 17, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 3, 18, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 3, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 4, 17, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 4, 18, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 4, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 5, 17, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 5, 18, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 5, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 6, 17, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 6, 18, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 6, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 7, 17, floor)
        while get_pos_z() > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 7, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 7, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 8, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 8, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 8, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 9, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 9, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 9, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 10, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 10, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 10, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 11, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 11, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 11, 19, floor)
        move(East)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 12, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 12, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 12, 19, floor)
        move(South)
        move(South)
        move(South)
        while get_pos_z(South) > floor + 13:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 12, 14, floor)
        while get_pos_z() > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 12, 15, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 12, 16, floor)
        return found
    if i == 11:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 25, 17, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 25, 18, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 25, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 24, 17, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 24, 18, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 24, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 23, 17, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 23, 18, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 23, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 22, 17, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 22, 18, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 22, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 21, 17, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 21, 18, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 21, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 20, 17, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 20, 18, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 20, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 19, 17, floor)
        while get_pos_z() > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 19, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 19, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 18, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 18, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 18, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 17, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 17, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 17, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 16, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 16, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 16, 19, floor)
        move(West)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 15, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 15, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 15, 19, floor)
        move(South)
        move(South)
        move(South)
        while get_pos_z(South) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 15, 14, floor)
        while get_pos_z() > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 15, 15, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 15, 16, floor)
        return found
    if i == 2:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 1, 5, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 1, 6, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 1, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 2, 5, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 2, 6, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 2, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 3, 5, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 3, 6, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 3, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 4, 5, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 4, 6, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 4, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 5, 5, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 5, 6, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 5, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 6, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 6, 6, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 6, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 7, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 7, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 7, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 8, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 8, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 8, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 9, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 9, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 9, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 10, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 10, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 10, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 11, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 11, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 11, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 12, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 12, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 12, 7, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 13, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 13, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 13, 7, floor)
        return found
    if i == 3:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 25, 5, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 25, 6, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 25, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 24, 5, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 24, 6, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 24, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 23, 5, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 23, 6, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 23, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 22, 5, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 22, 6, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 22, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 21, 5, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 21, 6, floor)
        while get_pos_z(North) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 21, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 20, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 20, 6, floor)
        while get_pos_z(North) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 20, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 19, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 19, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 19, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 18, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 18, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 18, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 17, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 17, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 17, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 16, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 16, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 16, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 15, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 15, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 15, 7, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 14, 5, floor)
        while get_pos_z() > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 14, 6, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 14, 7, floor)
        move(North)
        move(North)
        move(North)
        while get_pos_z(South) > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 14, 8, floor)
        while get_pos_z() > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 14, 9, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 14, 10, floor)
        move(North)
        move(North)
        move(North)
        while get_pos_z(South) > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 14, 11, floor)
        while get_pos_z() > floor + 13:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 14, 12, floor)
        while get_pos_z(North) > floor + 13:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 14, 13, floor)
        return found
    if i == 12:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 1, 20, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 1, 21, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 1, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 2, 20, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 2, 21, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 2, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 3, 20, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 3, 21, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 3, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 4, 20, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 4, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 4, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 5, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 5, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 5, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 6, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 6, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 6, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 7, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 7, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 7, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 8, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 8, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 8, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 9, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 9, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 9, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 10, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 10, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 10, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 11, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 11, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 11, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 12, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 12, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 12, 22, floor)
        move(East)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 13, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 13, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 13, 22, floor)
        move(South)
        move(South)
        move(South)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 13, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 13, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 13, 19, floor)
        move(South)
        move(South)
        move(South)
        while get_pos_z(South) > floor + 13:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 13, 14, floor)
        while get_pos_z() > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 13, 15, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 13, 16, floor)
        return found
    if i == 13:
        while get_pos_z(South) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 25, 20, floor)
        while get_pos_z() > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 25, 21, floor)
        while get_pos_z(North) > floor + 2:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 25, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 24, 20, floor)
        while get_pos_z() > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 24, 21, floor)
        while get_pos_z(North) > floor + 3:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 24, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 23, 20, floor)
        while get_pos_z() > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 23, 21, floor)
        while get_pos_z(North) > floor + 4:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 23, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 22, 20, floor)
        while get_pos_z() > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 22, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 22, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 21, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 21, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 21, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 20, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 20, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 20, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 19, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 19, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 19, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 18, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 18, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 18, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 17, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 17, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 17, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 16, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 16, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 16, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 15, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 15, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 15, 22, floor)
        move(West)
        while get_pos_z(South) > floor + 7:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 14, 20, floor)
        while get_pos_z() > floor + 6:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 14, 21, floor)
        while get_pos_z(North) > floor + 5:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 14, 22, floor)
        move(South)
        move(South)
        move(South)
        while get_pos_z(South) > floor + 10:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 14, 17, floor)
        while get_pos_z() > floor + 9:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 14, 18, floor)
        while get_pos_z(North) > floor + 8:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 14, 19, floor)
        move(South)
        move(South)
        move(South)
        while get_pos_z(South) > floor + 13:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(South) != sand:
            report_hole(found, 14, 14, floor)
        while get_pos_z() > floor + 12:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type() != sand:
            report_hole(found, 14, 15, floor)
        while get_pos_z(North) > floor + 11:
            if get_world_size() != 27 or get_time() > deadline:
                return [(-3, y, 0)]
        if get_ground_type(North) != sand:
            report_hole(found, 14, 16, floor)
        return found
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


PYR_XY = {"东": (1, 1, 56), "丝": (1, 2, 57), "丞": (1, 3, 58), "丟": (1, 4, 59), "丠": (1, 5, 60), "両": (1, 6, 61), "丢": (1, 7, 62), "丣": (1, 8, 63), "两": (1, 9, 64), "严": (1, 10, 65), "並": (1, 11, 66), "丧": (1, 12, 67), "丨": (1, 13, 68), "丩": (1, 14, 69), "个": (1, 15, 70), "丫": (1, 16, 71), "丬": (1, 17, 72), "中": (1, 18, 73), "丮": (1, 19, 74), "丯": (1, 20, 75), "丰": (1, 21, 76), "丱": (1, 22, 77), "串": (1, 23, 78), "丳": (1, 24, 79), "临": (1, 25, 80), "丷": (2, 1, 111), "丸": (2, 2, 112), "丹": (2, 3, 113), "为": (2, 4, 114), "主": (2, 5, 115), "丼": (2, 6, 116), "丽": (2, 7, 117), "举": (2, 8, 118), "丿": (2, 9, 119), "乀": (2, 10, 120), "乁": (2, 11, 121), "乂": (2, 12, 122), "乃": (2, 13, 123), "乄": (2, 14, 124), "久": (2, 15, 125), "乆": (2, 16, 126), "乇": (2, 17, 127), "么": (2, 18, 128), "义": (2, 19, 129), "乊": (2, 20, 130), "之": (2, 21, 131), "乌": (2, 22, 132), "乍": (2, 23, 133), "乎": (2, 24, 134), "乏": (2, 25, 135), "乒": (3, 1, 166), "乓": (3, 2, 167), "乔": (3, 3, 168), "乕": (3, 4, 169), "乖": (3, 5, 170), "乗": (3, 6, 171), "乘": (3, 7, 172), "乙": (3, 8, 173), "乚": (3, 9, 174), "乛": (3, 10, 175), "乜": (3, 11, 176), "九": (3, 12, 177), "乞": (3, 13, 178), "也": (3, 14, 179), "习": (3, 15, 180), "乡": (3, 16, 181), "乢": (3, 17, 182), "乣": (3, 18, 183), "乤": (3, 19, 184), "乥": (3, 20, 185), "书": (3, 21, 186), "乧": (3, 22, 187), "乨": (3, 23, 188), "乩": (3, 24, 189), "乪": (3, 25, 190), "乭": (4, 1, 221), "乮": (4, 2, 222), "乯": (4, 3, 223), "买": (4, 4, 224), "乱": (4, 5, 225), "乲": (4, 6, 226), "乳": (4, 7, 227), "乴": (4, 8, 228), "乵": (4, 9, 229), "乶": (4, 10, 230), "乷": (4, 11, 231), "乸": (4, 12, 232), "乹": (4, 13, 233), "乺": (4, 14, 234), "乻": (4, 15, 235), "乼": (4, 16, 236), "乽": (4, 17, 237), "乾": (4, 18, 238), "乿": (4, 19, 239), "亀": (4, 20, 240), "亁": (4, 21, 241), "亂": (4, 22, 242), "亃": (4, 23, 243), "亄": (4, 24, 244), "亅": (4, 25, 245), "予": (5, 1, 276), "争": (5, 2, 277), "亊": (5, 3, 278), "事": (5, 4, 279), "二": (5, 5, 280), "亍": (5, 6, 281), "于": (5, 7, 282), "亏": (5, 8, 283), "亐": (5, 9, 284), "云": (5, 10, 285), "互": (5, 11, 286), "亓": (5, 12, 287), "五": (5, 13, 288), "井": (5, 14, 289), "亖": (5, 15, 290), "亗": (5, 16, 291), "亘": (5, 17, 292), "亙": (5, 18, 293), "亚": (5, 19, 294), "些": (5, 20, 295), "亜": (5, 21, 296), "亝": (5, 22, 297), "亞": (5, 23, 298), "亟": (5, 24, 299), "亠": (5, 25, 300), "亣": (6, 1, 331), "交": (6, 2, 332), "亥": (6, 3, 333), "亦": (6, 4, 334), "产": (6, 5, 335), "亨": (6, 6, 336), "亩": (6, 7, 337), "亪": (6, 8, 338), "享": (6, 9, 339), "京": (6, 10, 340), "亭": (6, 11, 341), "亮": (6, 12, 342), "亯": (6, 13, 343), "亰": (6, 14, 344), "亱": (6, 15, 345), "亲": (6, 16, 346), "亳": (6, 17, 347), "亴": (6, 18, 348), "亵": (6, 19, 349), "亶": (6, 20, 350), "亷": (6, 21, 351), "亸": (6, 22, 352), "亹": (6, 23, 353), "人": (6, 24, 354), "亻": (6, 25, 355), "亾": (7, 1, 386), "亿": (7, 2, 387), "什": (7, 3, 388), "仁": (7, 4, 389), "仂": (7, 5, 390), "仃": (7, 6, 391), "仄": (7, 7, 392), "仅": (7, 8, 393), "仆": (7, 9, 394), "仇": (7, 10, 395), "仈": (7, 11, 396), "仉": (7, 12, 397), "今": (7, 13, 398), "介": (7, 14, 399), "仌": (7, 15, 400), "仍": (7, 16, 401), "从": (7, 17, 402), "仏": (7, 18, 403), "仐": (7, 19, 404), "仑": (7, 20, 405), "仒": (7, 21, 406), "仓": (7, 22, 407), "仔": (7, 23, 408), "仕": (7, 24, 409), "他": (7, 25, 410), "仙": (8, 1, 441), "仚": (8, 2, 442), "仛": (8, 3, 443), "仜": (8, 4, 444), "仝": (8, 5, 445), "仞": (8, 6, 446), "仟": (8, 7, 447), "仠": (8, 8, 448), "仡": (8, 9, 449), "仢": (8, 10, 450), "代": (8, 11, 451), "令": (8, 12, 452), "以": (8, 13, 453), "仦": (8, 14, 454), "仧": (8, 15, 455), "仨": (8, 16, 456), "仩": (8, 17, 457), "仪": (8, 18, 458), "仫": (8, 19, 459), "们": (8, 20, 460), "仭": (8, 21, 461), "仮": (8, 22, 462), "仯": (8, 23, 463), "仰": (8, 24, 464), "仱": (8, 25, 465), "仴": (9, 1, 496), "仵": (9, 2, 497), "件": (9, 3, 498), "价": (9, 4, 499), "仸": (9, 5, 500), "仹": (9, 6, 501), "仺": (9, 7, 502), "任": (9, 8, 503), "仼": (9, 9, 504), "份": (9, 10, 505), "仾": (9, 11, 506), "仿": (9, 12, 507), "伀": (9, 13, 508), "企": (9, 14, 509), "伂": (9, 15, 510), "伃": (9, 16, 511), "伄": (9, 17, 512), "伅": (9, 18, 513), "伆": (9, 19, 514), "伇": (9, 20, 515), "伈": (9, 21, 516), "伉": (9, 22, 517), "伊": (9, 23, 518), "伋": (9, 24, 519), "伌": (9, 25, 520), "伏": (10, 1, 551), "伐": (10, 2, 552), "休": (10, 3, 553), "伒": (10, 4, 554), "伓": (10, 5, 555), "伔": (10, 6, 556), "伕": (10, 7, 557), "伖": (10, 8, 558), "众": (10, 9, 559), "优": (10, 10, 560), "伙": (10, 11, 561), "会": (10, 12, 562), "伛": (10, 13, 563), "伜": (10, 14, 564), "伝": (10, 15, 565), "伞": (10, 16, 566), "伟": (10, 17, 567), "传": (10, 18, 568), "伡": (10, 19, 569), "伢": (10, 20, 570), "伣": (10, 21, 571), "伤": (10, 22, 572), "伥": (10, 23, 573), "伦": (10, 24, 574), "伧": (10, 25, 575), "伪": (11, 1, 606), "伫": (11, 2, 607), "伬": (11, 3, 608), "伭": (11, 4, 609), "伮": (11, 5, 610), "伯": (11, 6, 611), "估": (11, 7, 612), "伱": (11, 8, 613), "伲": (11, 9, 614), "伳": (11, 10, 615), "伴": (11, 11, 616), "伵": (11, 12, 617), "伶": (11, 13, 618), "伷": (11, 14, 619), "伸": (11, 15, 620), "伹": (11, 16, 621), "伺": (11, 17, 622), "伻": (11, 18, 623), "似": (11, 19, 624), "伽": (11, 20, 625), "伾": (11, 21, 626), "伿": (11, 22, 627), "佀": (11, 23, 628), "佁": (11, 24, 629), "佂": (11, 25, 630), "佅": (12, 1, 661), "但": (12, 2, 662), "佇": (12, 3, 663), "佈": (12, 4, 664), "佉": (12, 5, 665), "佊": (12, 6, 666), "佋": (12, 7, 667), "佌": (12, 8, 668), "位": (12, 9, 669), "低": (12, 10, 670), "住": (12, 11, 671), "佐": (12, 12, 672), "佑": (12, 13, 673), "佒": (12, 14, 674), "体": (12, 15, 675), "佔": (12, 16, 676), "何": (12, 17, 677), "佖": (12, 18, 678), "佗": (12, 19, 679), "佘": (12, 20, 680), "余": (12, 21, 681), "佚": (12, 22, 682), "佛": (12, 23, 683), "作": (12, 24, 684), "佝": (12, 25, 685), "你": (13, 1, 716), "佡": (13, 2, 717), "佢": (13, 3, 718), "佣": (13, 4, 719), "佤": (13, 5, 720), "佥": (13, 6, 721), "佦": (13, 7, 722), "佧": (13, 8, 723), "佨": (13, 9, 724), "佩": (13, 10, 725), "佪": (13, 11, 726), "佫": (13, 12, 727), "佬": (13, 13, 728), "佭": (13, 14, 729), "佮": (13, 15, 730), "佯": (13, 16, 731), "佰": (13, 17, 732), "佱": (13, 18, 733), "佲": (13, 19, 734), "佳": (13, 20, 735), "佴": (13, 21, 736), "併": (13, 22, 737), "佶": (13, 23, 738), "佷": (13, 24, 739), "佸": (13, 25, 740), "佻": (14, 1, 771), "佼": (14, 2, 772), "佽": (14, 3, 773), "佾": (14, 4, 774), "使": (14, 5, 775), "侀": (14, 6, 776), "侁": (14, 7, 777), "侂": (14, 8, 778), "侃": (14, 9, 779), "侄": (14, 10, 780), "侅": (14, 11, 781), "來": (14, 12, 782), "侇": (14, 13, 783), "侈": (14, 14, 784), "侉": (14, 15, 785), "侊": (14, 16, 786), "例": (14, 17, 787), "侌": (14, 18, 788), "侍": (14, 19, 789), "侎": (14, 20, 790), "侏": (14, 21, 791), "侐": (14, 22, 792), "侑": (14, 23, 793), "侒": (14, 24, 794), "侓": (14, 25, 795), "侖": (15, 1, 826), "侗": (15, 2, 827), "侘": (15, 3, 828), "侙": (15, 4, 829), "侚": (15, 5, 830), "供": (15, 6, 831), "侜": (15, 7, 832), "依": (15, 8, 833), "侞": (15, 9, 834), "侟": (15, 10, 835), "侠": (15, 11, 836), "価": (15, 12, 837), "侢": (15, 13, 838), "侣": (15, 14, 839), "侤": (15, 15, 840), "侥": (15, 16, 841), "侦": (15, 17, 842), "侧": (15, 18, 843), "侨": (15, 19, 844), "侩": (15, 20, 845), "侪": (15, 21, 846), "侫": (15, 22, 847), "侬": (15, 23, 848), "侭": (15, 24, 849), "侮": (15, 25, 850), "侱": (16, 1, 881), "侲": (16, 2, 882), "侳": (16, 3, 883), "侴": (16, 4, 884), "侵": (16, 5, 885), "侶": (16, 6, 886), "侷": (16, 7, 887), "侸": (16, 8, 888), "侹": (16, 9, 889), "侺": (16, 10, 890), "侻": (16, 11, 891), "侼": (16, 12, 892), "侽": (16, 13, 893), "侾": (16, 14, 894), "便": (16, 15, 895), "俀": (16, 16, 896), "俁": (16, 17, 897), "係": (16, 18, 898), "促": (16, 19, 899), "俄": (16, 20, 900), "俅": (16, 21, 901), "俆": (16, 22, 902), "俇": (16, 23, 903), "俈": (16, 24, 904), "俉": (16, 25, 905), "俌": (17, 1, 936), "俍": (17, 2, 937), "俎": (17, 3, 938), "俏": (17, 4, 939), "俐": (17, 5, 940), "俑": (17, 6, 941), "俒": (17, 7, 942), "俓": (17, 8, 943), "俔": (17, 9, 944), "俕": (17, 10, 945), "俖": (17, 11, 946), "俗": (17, 12, 947), "俘": (17, 13, 948), "俙": (17, 14, 949), "俚": (17, 15, 950), "俛": (17, 16, 951), "俜": (17, 17, 952), "保": (17, 18, 953), "俞": (17, 19, 954), "俟": (17, 20, 955), "俠": (17, 21, 956), "信": (17, 22, 957), "俢": (17, 23, 958), "俣": (17, 24, 959), "俤": (17, 25, 960), "俧": (18, 1, 991), "俨": (18, 2, 992), "俩": (18, 3, 993), "俪": (18, 4, 994), "俫": (18, 5, 995), "俬": (18, 6, 996), "俭": (18, 7, 997), "修": (18, 8, 998), "俯": (18, 9, 999), "俰": (18, 10, 1000), "俱": (18, 11, 1001), "俲": (18, 12, 1002), "俳": (18, 13, 1003), "俴": (18, 14, 1004), "俵": (18, 15, 1005), "俶": (18, 16, 1006), "俷": (18, 17, 1007), "俸": (18, 18, 1008), "俹": (18, 19, 1009), "俺": (18, 20, 1010), "俻": (18, 21, 1011), "俼": (18, 22, 1012), "俽": (18, 23, 1013), "俾": (18, 24, 1014), "俿": (18, 25, 1015), "倂": (19, 1, 1046), "倃": (19, 2, 1047), "倄": (19, 3, 1048), "倅": (19, 4, 1049), "倆": (19, 5, 1050), "倇": (19, 6, 1051), "倈": (19, 7, 1052), "倉": (19, 8, 1053), "倊": (19, 9, 1054), "個": (19, 10, 1055), "倌": (19, 11, 1056), "倍": (19, 12, 1057), "倎": (19, 13, 1058), "倏": (19, 14, 1059), "倐": (19, 15, 1060), "們": (19, 16, 1061), "倒": (19, 17, 1062), "倓": (19, 18, 1063), "倔": (19, 19, 1064), "倕": (19, 20, 1065), "倖": (19, 21, 1066), "倗": (19, 22, 1067), "倘": (19, 23, 1068), "候": (19, 24, 1069), "倚": (19, 25, 1070), "倝": (20, 1, 1101), "倞": (20, 2, 1102), "借": (20, 3, 1103), "倠": (20, 4, 1104), "倡": (20, 5, 1105), "倢": (20, 6, 1106), "倣": (20, 7, 1107), "値": (20, 8, 1108), "倥": (20, 9, 1109), "倦": (20, 10, 1110), "倧": (20, 11, 1111), "倨": (20, 12, 1112), "倩": (20, 13, 1113), "倪": (20, 14, 1114), "倫": (20, 15, 1115), "倬": (20, 16, 1116), "倭": (20, 17, 1117), "倮": (20, 18, 1118), "倯": (20, 19, 1119), "倰": (20, 20, 1120), "倱": (20, 21, 1121), "倲": (20, 22, 1122), "倳": (20, 23, 1123), "倴": (20, 24, 1124), "倵": (20, 25, 1125), "倸": (21, 1, 1156), "倹": (21, 2, 1157), "债": (21, 3, 1158), "倻": (21, 4, 1159), "值": (21, 5, 1160), "倽": (21, 6, 1161), "倾": (21, 7, 1162), "倿": (21, 8, 1163), "偀": (21, 9, 1164), "偁": (21, 10, 1165), "偂": (21, 11, 1166), "偃": (21, 12, 1167), "偄": (21, 13, 1168), "偅": (21, 14, 1169), "偆": (21, 15, 1170), "假": (21, 16, 1171), "偈": (21, 17, 1172), "偉": (21, 18, 1173), "偊": (21, 19, 1174), "偋": (21, 20, 1175), "偌": (21, 21, 1176), "偍": (21, 22, 1177), "偎": (21, 23, 1178), "偏": (21, 24, 1179), "偐": (21, 25, 1180), "偓": (22, 1, 1211), "偔": (22, 2, 1212), "偕": (22, 3, 1213), "偖": (22, 4, 1214), "偗": (22, 5, 1215), "偘": (22, 6, 1216), "偙": (22, 7, 1217), "做": (22, 8, 1218), "偛": (22, 9, 1219), "停": (22, 10, 1220), "偝": (22, 11, 1221), "偞": (22, 12, 1222), "偟": (22, 13, 1223), "偠": (22, 14, 1224), "偡": (22, 15, 1225), "偢": (22, 16, 1226), "偣": (22, 17, 1227), "偤": (22, 18, 1228), "健": (22, 19, 1229), "偦": (22, 20, 1230), "偧": (22, 21, 1231), "偨": (22, 22, 1232), "偩": (22, 23, 1233), "偪": (22, 24, 1234), "偫": (22, 25, 1235), "偮": (23, 1, 1266), "偯": (23, 2, 1267), "偰": (23, 3, 1268), "偱": (23, 4, 1269), "偲": (23, 5, 1270), "偳": (23, 6, 1271), "側": (23, 7, 1272), "偵": (23, 8, 1273), "偶": (23, 9, 1274), "偷": (23, 10, 1275), "偸": (23, 11, 1276), "偹": (23, 12, 1277), "偺": (23, 13, 1278), "偻": (23, 14, 1279), "偼": (23, 15, 1280), "偽": (23, 16, 1281), "偾": (23, 17, 1282), "偿": (23, 18, 1283), "傀": (23, 19, 1284), "傁": (23, 20, 1285), "傂": (23, 21, 1286), "傃": (23, 22, 1287), "傄": (23, 23, 1288), "傅": (23, 24, 1289), "傆": (23, 25, 1290), "傉": (24, 1, 1321), "傊": (24, 2, 1322), "傋": (24, 3, 1323), "傌": (24, 4, 1324), "傍": (24, 5, 1325), "傎": (24, 6, 1326), "傏": (24, 7, 1327), "傐": (24, 8, 1328), "傑": (24, 9, 1329), "傒": (24, 10, 1330), "傓": (24, 11, 1331), "傔": (24, 12, 1332), "傕": (24, 13, 1333), "傖": (24, 14, 1334), "傗": (24, 15, 1335), "傘": (24, 16, 1336), "備": (24, 17, 1337), "傚": (24, 18, 1338), "傛": (24, 19, 1339), "傜": (24, 20, 1340), "傝": (24, 21, 1341), "傞": (24, 22, 1342), "傟": (24, 23, 1343), "傠": (24, 24, 1344), "傡": (24, 25, 1345), "傤": (25, 1, 1376), "傥": (25, 2, 1377), "傦": (25, 3, 1378), "傧": (25, 4, 1379), "储": (25, 5, 1380), "傩": (25, 6, 1381), "傪": (25, 7, 1382), "傫": (25, 8, 1383), "催": (25, 9, 1384), "傭": (25, 10, 1385), "傮": (25, 11, 1386), "傯": (25, 12, 1387), "傰": (25, 13, 1388), "傱": (25, 14, 1389), "傲": (25, 15, 1390), "傳": (25, 16, 1391), "傴": (25, 17, 1392), "債": (25, 18, 1393), "傶": (25, 19, 1394), "傷": (25, 20, 1395), "傸": (25, 21, 1396), "傹": (25, 22, 1397), "傺": (25, 23, 1398), "傻": (25, 24, 1399), "傼": (25, 25, 1400)}

def pyramid_layers(k):
    if k < 364:
        if k < 196:
            if k < 112:
                if k < 69:
                    if k < 47:
                        if k < 37:
                            if k < 32:
                                if k < 30:
                                    if k < 29:
                                        return ("", "", "东", "")
                                    return ("", "", "丝", "丸")
                                if k < 31:
                                    return ("", "", "丞", "丹")
                                return ("", "", "丟", "为")
                            if k < 34:
                                if k < 33:
                                    return ("", "", "丠", "主")
                                return ("", "", "両", "丼")
                            if k < 35:
                                return ("", "", "丢", "丽")
                            if k < 36:
                                return ("", "", "丣", "举")
                            return ("", "", "两", "丿")
                        if k < 42:
                            if k < 39:
                                if k < 38:
                                    return ("", "", "严", "乀")
                                return ("", "", "並", "乁")
                            if k < 40:
                                return ("", "", "丧", "乂")
                            if k < 41:
                                return ("", "", "丨", "乃")
                            return ("", "", "丩", "乄")
                        if k < 44:
                            if k < 43:
                                return ("", "", "个", "久")
                            return ("", "", "丫", "乆")
                        if k < 45:
                            return ("", "", "丬", "乇")
                        if k < 46:
                            return ("", "", "中", "么")
                        return ("", "", "丮", "义")
                    if k < 59:
                        if k < 52:
                            if k < 49:
                                if k < 48:
                                    return ("", "", "丯", "乊")
                                return ("", "", "丰", "之")
                            if k < 50:
                                return ("", "", "丱", "乌")
                            if k < 51:
                                return ("", "", "串", "乍")
                            return ("", "", "丳", "乎")
                        if k < 56:
                            if k < 55:
                                return ("", "", "临", "")
                            return ("", "", "丷", "丸")
                        if k < 57:
                            return ("", "", "丸", "丸丹乓", "", "")
                        if k < 58:
                            return ("", "", "丹", "丸乔丹为", "乔", "")
                        return ("", "", "为", "丹乕为主", "乕", "买")
                    if k < 64:
                        if k < 61:
                            if k < 60:
                                return ("", "", "主", "为乖主丼", "乖", "乱")
                            return ("", "", "丼", "主丼乗丽", "乗", "乲")
                        if k < 62:
                            return ("", "", "丽", "丼丽乘举", "乘", "乳")
                        if k < 63:
                            return ("", "", "举", "丽举乙丿", "乙", "乴")
                        return ("", "", "丿", "举丿乚乀", "乚", "乵")
                    if k < 66:
                        if k < 65:
                            return ("", "", "乀", "丿乀乛乁", "乛", "乶")
                        return ("", "", "乁", "乀乁乜乂", "乜", "乷")
                    if k < 67:
                        return ("", "", "乂", "乁乂九乃", "九", "乸")
                    if k < 68:
                        return ("", "", "乃", "乂乃乞乄", "乞", "乹")
                    return ("", "", "乄", "乃乄也久", "也", "乺")
                if k < 90:
                    if k < 78:
                        if k < 73:
                            if k < 71:
                                if k < 70:
                                    return ("", "", "久", "乄久习乆", "习", "乻")
                                return ("", "", "乆", "久乆乡乇", "乡", "乼")
                            if k < 72:
                                return ("", "", "乇", "乆乇乢么", "乢", "乽")
                            return ("", "", "么", "乇么乣义", "乣", "乾")
                        if k < 75:
                            if k < 74:
                                return ("", "", "义", "么义乤乊", "乤", "乿")
                            return ("", "", "乊", "义乊乥之", "乥", "亀")
                        if k < 76:
                            return ("", "", "之", "乊之书乌", "书", "亁")
                        if k < 77:
                            return ("", "", "乌", "之乌乧乍", "乧", "亂")
                        return ("", "", "乍", "乌乍乨乎", "乨", "")
                    if k < 85:
                        if k < 82:
                            if k < 79:
                                return ("", "", "乎", "乍乎乩", "", "")
                            return ("", "", "乏", "乎")
                        if k < 83:
                            return ("", "", "乒", "乓")
                        if k < 84:
                            return ("", "", "乓", "丸乔乓乮", "乔", "")
                        return ("", "", "乔", "丹乕乔乓乯", "乕乔乯", "买", "", "")
                    if k < 87:
                        if k < 86:
                            return ("", "", "乕", "乔买乕为乖", "乔买乕乖", "事买乱", "", "")
                        return ("", "", "乖", "乕乱乖主乗", "乕乱乖乗", "买二乱乲", "二", "")
                    if k < 88:
                        return ("", "", "乗", "乖丼乗乲乘", "乖乗乲乘", "乱乲亍乳", "亍", "亨")
                    if k < 89:
                        return ("", "", "乘", "乗丽乘乳乙", "乗乘乳乙", "乲乳于乴", "于", "亩")
                    return ("", "", "乙", "乘举乙乴乚", "乘乙乴乚", "乳乴亏乵", "亏", "亪")
                if k < 100:
                    if k < 95:
                        if k < 92:
                            if k < 91:
                                return ("", "", "乚", "乙乵乚丿乛", "乙乵乚乛", "乴亐乵乶", "亐", "享")
                            return ("", "", "乛", "乚乶乛乀乜", "乚乶乛乜", "乵云乶乷", "云", "京")
                        if k < 93:
                            return ("", "", "乜", "乛乷乜乁九", "乛乷乜九", "乶互乷乸", "互", "亭")
                        if k < 94:
                            return ("", "", "九", "乜乸九乂乞", "乜乸九乞", "乷亓乸乹", "亓", "亮")
                        return ("", "", "乞", "九乹乞乃也", "九乹乞也", "乸五乹乺", "五", "亯")
                    if k < 97:
                        if k < 96:
                            return ("", "", "也", "乞乺也乄习", "乞乺也习", "乹井乺乻", "井", "亰")
                        return ("", "", "习", "也乻习久乡", "也乻习乡", "乺亖乻乼", "亖", "亱")
                    if k < 98:
                        return ("", "", "乡", "习乼乡乆乢", "习乼乡乢", "乻亗乼乽", "亗", "亲")
                    if k < 99:
                        return ("", "", "乢", "乡乽乢乇乣", "乡乽乢乣", "乼亘乽乾", "亘", "亳")
                    return ("", "", "乣", "乢乾乣么乤", "乢乾乣乤", "乽亙乾乿", "亙", "亴")
                if k < 105:
                    if k < 102:
                        if k < 101:
                            return ("", "", "乤", "乣乿乤义乥", "乣乿乤乥", "乾亚乿亀", "亚", "亵")
                        return ("", "", "乥", "乤亀乥乊书", "乤亀乥书", "乿些亀亁", "些", "亶")
                    if k < 103:
                        return ("", "", "书", "乥亁书之乧", "乥亁书乧", "亀亜亁亂", "亜", "")
                    if k < 104:
                        return ("", "", "乧", "书亂乧乌乨", "书亂乧乨", "亁亝亂", "", "")
                    return ("", "", "乨", "乍乩乨乧亃", "乨乧亃", "亂", "", "")
                if k < 109:
                    if k < 106:
                        return ("", "", "乩", "乎乩乨亄", "乨", "")
                    return ("", "", "乪", "乩")
                if k < 110:
                    return ("", "", "乭", "乮")
                if k < 111:
                    return ("", "", "乮", "乓乯乮争", "乯", "买")
                return ("", "", "乯", "乔买乯乮亊", "乔买乯亊", "乱买事", "", "")
            if k < 153:
                if k < 131:
                    if k < 121:
                        if k < 116:
                            if k < 114:
                                if k < 113:
                                    return ("", "", "买", "乕乱买乯事", "乕乱买乯事", "乲乱买事二亦", "二", "", "", "")
                                return ("", "", "乱", "买二乱乖乲", "买二乱乖乲", "买事产二乱乲亍乳", "产二亍", "亨", "", "")
                            if k < 115:
                                return ("", "", "乲", "乱乗乲亍乳", "乱乗乲亍乳", "买二乱乲亍亨于乳乴", "二亍亨于", "亨仃亩", "", "")
                            return ("", "", "乳", "乲乘乳于乴", "乲乘乳于乴", "乱亍乲乳于亩亏乴乵", "亍于亩亏", "亨亩仄亪", "仄", "")
                        if k < 118:
                            if k < 117:
                                return ("", "", "乴", "乳乙乴亏乵", "乳乙乴亏乵", "乲于乳乴亏亪亐乵乶", "于亏亪亐", "亩亪仅享", "仅", "仠")
                            return ("", "", "乵", "乴亐乵乚乶", "乴亐乵乚乶", "乳乴亏享亐乵乶云乷", "亏享亐云", "亪仆享京", "仆", "仡")
                        if k < 119:
                            return ("", "", "乶", "乵云乶乛乷", "乵云乶乛乷", "乴乵亐京云乶乷互乸", "亐京云互", "享仇京亭", "仇", "仢")
                        if k < 120:
                            return ("", "", "乷", "乶互乷乜乸", "乶互乷乜乸", "乵乶云亭互乷乸亓乹", "云亭互亓", "京仈亭亮", "仈", "代")
                        return ("", "", "乸", "乷九乸亓乹", "乷九乸亓乹", "乶互乷乸亓亮五乹乺", "互亓亮五", "亭亮仉亯", "仉", "令")
                    if k < 126:
                        if k < 123:
                            if k < 122:
                                return ("", "", "乹", "乸乞乹五乺", "乸乞乹五乺", "乷亓乸乹五亯井乺乻", "亓五亯井", "亮亯今亰", "今", "以")
                            return ("", "", "乺", "乹也乺井乻", "乹也乺井乻", "乸五乹乺井亰亖乻乼", "五井亰亖", "亯亰介亱", "介", "仦")
                        if k < 124:
                            return ("", "", "乻", "乺习乻亖乼", "乺习乻亖乼", "乹井乺乻亖亱亗乼乽", "井亖亱亗", "亰亱仌亲", "仌", "仧")
                        if k < 125:
                            return ("", "", "乼", "乻乡乼亗乽", "乻乡乼亗乽", "乺亖乻乼亗亲亘乽乾", "亖亗亲亘", "亱亲仍亳", "仍", "仨")
                        return ("", "", "乽", "乼乢乽亘乾", "乼乢乽亘乾", "乻亗乼乽亘亳亙乾乿", "亗亘亳亙", "亲亳从亴", "从", "仩")
                    if k < 128:
                        if k < 127:
                            return ("", "", "乾", "乽乣乾亙乿", "乽乣乾亙乿", "乼亘乽乾亙亴亚乿亀", "亘亙亴亚", "亳亴仏亵", "仏", "仪")
                        return ("", "", "乿", "乾乤乿亚亀", "乾乤乿亚亀", "乽亙乾乿亚亵些亀亁", "亙亚亵些", "亴亵仐亶", "仐", "")
                    if k < 129:
                        return ("", "", "亀", "乿乥亀些亁", "乿乥亀些亁", "乾亚乿亀些亶亜亁亂", "亚些亶亜", "亵亶仑", "", "")
                    if k < 130:
                        return ("", "", "亁", "亀书亁亜亂", "亀书亁亜亂", "乿些亀亁亜亷亝亂", "些亜亷", "亶", "", "")
                    return ("", "", "亂", "乧亃亂亁亝", "乧亃亂亁亝", "亂亁亀亜亝亸", "亜", "", "", "")
                if k < 143:
                    if k < 138:
                        if k < 133:
                            if k < 132:
                                return ("", "", "亃", "乨亄亃亂亞", "乨亃亂亞", "亂亁亝", "", "")
                            return ("", "", "亄", "乩亄亃亟", "亃", "亂")
                        if k < 136:
                            return ("", "", "亅", "亄")
                        if k < 137:
                            return ("", "", "予", "争")
                        return ("", "", "争", "乮亊争交", "亊", "事")
                    if k < 140:
                        if k < 139:
                            return ("", "", "亊", "乯事亊争亥", "乯事亊亥", "买二事亦", "二", "")
                        return ("", "", "事", "买二事亊亦", "买二事亊亦", "买乱亍二事亦产仁", "亍二产", "亨", "", "")
                    if k < 141:
                        return ("", "", "二", "乱亍二事产", "乱亍二事产", "买乱乲于亍二事亦产亨仂", "于亍二产亨仂", "亨亩仃", "", "", "", "")
                    if k < 142:
                        return ("", "", "亍", "二乲亍亨于", "二乲亍亨于", "事产二乱乲亍亨仃亩于乳亏", "产二亍亨仃亩于亏", "亨仃仞仄亩亪", "仄", "", "", "")
                    return ("", "", "于", "亍乳于亩亏", "亍乳于亩亏", "二亨亍乲乳于亩仄亪亏乴亐", "二亨亍于亩仄亪亏亐", "仃亨亩仄仟仅亪享", "仄仟仅", "仠", "", "")
                if k < 148:
                    if k < 145:
                        if k < 144:
                            return ("", "", "亏", "于乴亏亪亐", "于乴亏亪亐", "亍亩于乳乴亏亪仅享亐乵云", "亍亩于亏亪仅享亐云", "亨仄亩亪仅仠仆享京", "仄仅仠仆", "仠任仡", "", "")
                        return ("", "", "亐", "亏享亐乵云", "亏享亐乵云", "于乴亏亪仆享亐乵乶云京互", "于亏亪仆享亐云京互", "亩亪仅仡仆享京仇亭", "仅仡仆仇", "仠仼仡仢", "仼", "")
                    if k < 146:
                        return ("", "", "云", "亐京云乶互", "亐京云乶互", "亏乵亐享仇京云乶乷互亭亓", "亏亐享仇京云互亭亓", "亪享仆仢仇京亭仈亮", "仆仢仇仈", "仡份仢代", "份", "优")
                    if k < 147:
                        return ("", "", "互", "云亭互乷亓", "云亭互乷亓", "亐乶云京仈亭互乷乸亓亮五", "亐云京仈亭互亓亮五", "享京仇代仈亭亮仉亯", "仇代仈仉", "仢仾代令", "仾", "伙")
                    return ("", "", "亓", "互乸亓亮五", "互乸亓亮五", "云亭互乷乸亓亮仉亯五乹井", "云亭互亓亮仉亯五井", "京仈亭亮仉令今亯亰", "仈仉令今", "代令仿以", "仿", "会")
                if k < 150:
                    if k < 149:
                        return ("", "", "五", "亓乹五亯井", "亓乹五亯井", "互亮亓乸乹五亯今亰井乺亖", "互亮亓五亯今亰井亖", "亭仉亮亯今以介亰亱", "仉今以介", "令以伀仦", "伀", "伛")
                    return ("", "", "井", "五乺井亰亖", "五乺井亰亖", "亓亯五乹乺井亰介亱亖乻亗", "亓亯五井亰介亱亖亗", "亮今亯亰介仦仌亱亲", "今介仦仌", "以仦企仧", "企", "伜")
                if k < 151:
                    return ("", "", "亖", "井亱亖乻亗", "井亱亖乻亗", "五乺井亰仌亱亖乻乼亗亲亘", "五井亰仌亱亖亗亲亘", "亯亰介仧仌亱亲仍亳", "介仧仌仍", "仦伂仧仨", "伂", "伝")
                if k < 152:
                    return ("", "", "亗", "亖亲亗乼亘", "亖亲亗乼亘", "井乻亖亱仍亲亗乼乽亘亳亙", "井亖亱仍亲亗亘亳亙", "亰亱仌仨仍亲亳从亴", "仌仨仍从", "仧伃仨仩", "伃", "伞")
                return ("", "", "亘", "亗亳亘乽亙", "亗亳亘乽亙", "亖乼亗亲从亳亘乽乾亙亴亚", "亖亗亲从亳亘亙亴亚", "亱亲仍仩从亳亴仏亵", "仍仩从仏", "仨伄仩仪", "伄", "")
            if k < 174:
                if k < 164:
                    if k < 157:
                        if k < 155:
                            if k < 154:
                                return ("", "", "亙", "亘亴亙乾亚", "亘亴亙乾亚", "亗乽亘亳仏亴亙乾乿亚亵些", "亗亘亳仏亴亙亚亵些", "亲亳从仪仏亴亵仐亶", "从仪仏仐", "仩伅仪", "", "")
                            return ("", "", "亚", "亙亵亚乿些", "亙亵亚乿些", "亘乾亙亴仐亵亚乿亀些亶亜", "亘亙亴仐亵亚些亶亜", "亳亴仏仫仐亵亶仑", "仏仫仐", "仪", "", "")
                        if k < 156:
                            return ("", "", "些", "亚亶些亀亜", "亚亶些亀亜", "亙乿亚亵仑亶些亀亁亜亷亝", "亙亚亵仑亶些亜亷", "亴亵仐们仑亶", "仐", "", "", "")
                        return ("", "", "亜", "亁亝亜些亷", "亁亝亜些亷", "亀亁亂亝亜些亚亶亷亸仒", "亜些亚亶亷仒", "亵亶仑", "", "", "", "")
                    if k < 159:
                        if k < 158:
                            return ("", "", "亝", "亂亞亝亜亸", "亂亞亝亜亸", "亁亂亝亜些亷亸仓", "亜些亷", "亶", "", "")
                        return ("", "", "亞", "亃亟亞亝亹", "亃亞亝亹", "亂亝亜亸", "亜", "")
                    if k < 160:
                        return ("", "", "亟", "亄亟亞人", "亞", "亝")
                    if k < 163:
                        return ("", "", "亠", "亟")
                    return ("", "", "亣", "交")
                if k < 169:
                    if k < 166:
                        if k < 165:
                            return ("", "", "交", "争交亥亿", "亥", "亦")
                        return ("", "", "亥", "亊交亥亦什", "亊亥亦什", "事亦产仁", "产", "亨")
                    if k < 167:
                        return ("", "", "亦", "事亥亦产仁", "事亥亦产仁", "买二事亦产亨仂仁仜", "二产亨仂", "亨亩仃", "", "")
                    if k < 168:
                        return ("", "", "产", "二亦产亨仂", "二亦产亨仂", "乱亍二事亦产亨亩仃仂仁仝", "亍二产亨亩仃仂仝", "亨亩亪仄仃仞", "仄", "", "", "")
                    return ("", "", "亨", "亍产亨亩仃", "亍产亨亩仃", "乲于亍二亦产亨亩亪仄仃仂仞", "于亍二产亨亩亪仄仃仂仞", "亨亩亪享仅仄仃仞仟仹", "仅仄仟", "仠", "", "", "", "")
                if k < 171:
                    if k < 170:
                        return ("", "", "亩", "亨于亩仄亪", "亨于亩仄亪", "产仃亨亍乳于亩仄仟仅亪亏享", "产仃亨亍于亩仄仟仅亪亏享", "仞仃亨亩仄仟仺仠仅亪享仆京", "仄仟仺仠仅仆", "任仠仡", "", "", "", "")
                    return ("", "", "亪", "亩亏亪仅享", "亩亏亪仅享", "亨仄亩于乴亏亪仅仠仆享亐京", "亨仄亩于亏亪仅仠仆享亐京", "亨仃仟仄亩亪仅仠任仡仆享京仇亭", "仟仄仅仠任仡仆仇", "仠任伖仼仡仢", "仼", "", "", "")
                if k < 172:
                    return ("", "", "享", "亪仆享亐京", "亪仆享亐京", "亩亏亪仅仡仆享亐乵云京仇亭", "亩亏亪仅仡仆享亐云京仇亭", "亨仄亩亪仅仠仼仡仆享京仇仢仈亭亮", "仄仅仠仼仡仆仇仢仈", "仠任众仼仡仢份代", "众仼份", "优", "", "")
                if k < 173:
                    return ("", "", "京", "享仇京云亭", "享仇京云亭", "亪亐享仆仢仇京云乶互亭仈亮", "亪亐享仆仢仇京云互亭仈亮", "亩仅亪享仆仡份仢仇京亭仈代仉亮亯", "仅仆仡份仢仇仈代仉", "仠仡仼优份仢代仾令", "仼优份仾", "伳优伙", "", "")
                return ("", "", "亭", "京仈亭互亮", "京仈亭互亮", "享云京仇代仈亭互乷亓亮仉亯", "享云京仇代仈亭互亓亮仉亯", "亪仆享京仇仢仾代仈亭亮仉令今亯亰", "仆仇仢仾代仈仉令今", "仡仢份伙仾代令仿以", "份伙仾仿", "优伴伙会", "伴", "")
            if k < 184:
                if k < 179:
                    if k < 176:
                        if k < 175:
                            return ("", "", "亮", "亭亓亮仉亯", "亭亓亮仉亯", "京仈亭互乸亓亮仉令今亯五亰", "京仈亭互亓亮仉令今亯五亰", "享京仇代仈亭亮仉令仿以今亯亰介亱", "仇代仈仉令仿以今介", "仢仾代令仿会伀以仦", "仾仿会伀", "伙会伵伛", "伵", "佐")
                        return ("", "", "亯", "亮五亯今亰", "亮五亯今亰", "亭仉亮亓乹五亯今以介亰井亱", "亭仉亮亓五亯今以介亰井亱", "京亭仈令仉亮亯今以伀仦介亰亱仌亲", "仈令仉今以伀仦介仌", "代仿令以伀伛企仦仧", "仿伀伛企", "会伛伶伜", "伶", "佑")
                    if k < 177:
                        return ("", "", "亰", "亯井亰介亱", "亯井亰介亱", "亮今亯五乺井亰介仦仌亱亖亲", "亮今亯五井亰介仦仌亱亖亲", "亭亮仉以今亯亰介仦企仧仌亱亲仍亳", "仉以今介仦企仧仌仍", "令伀以仦企伜伂仧仨", "伀企伜伂", "伛伜伷伝", "伷", "佒")
                    if k < 178:
                        return ("", "", "亱", "亰仌亱亖亲", "亰仌亱亖亲", "亯井亰介仧仌亱亖乻亗亲仍亳", "亯井亰介仧仌亱亖亗亲仍亳", "亮今亯亰介仦伂仧仌亱亲仍仨从亳亴", "今介仦伂仧仌仍仨从", "以仦企伝伂仧仨伃仩", "企伝伂伃", "伜伸伝伞", "伸", "")
                    return ("", "", "亲", "亱仍亲亗亳", "亱仍亲亗亳", "亰亖亱仌仨仍亲亗乼亘亳从亴", "亰亖亱仌仨仍亲亗亘亳从亴", "亯介亰亱仌仧伃仨仍亲亳从仩仏亴亵", "介仌仧伃仨仍从仩仏", "仦仧伂伞伃仨仩伄仪", "伂伞伃伄", "伝伹伞", "", "")
                if k < 181:
                    if k < 180:
                        return ("", "", "亳", "亲从亳亘亴", "亲从亳亘亴", "亱亗亲仍仩从亳亘乽亙亴仏亵", "亱亗亲仍仩从亳亘亙亴仏亵", "亰仌亱亲仍仨伄仩从亳亴仏仪仐亵亶", "仌仍仨伄仩从仏仪仐", "仧仨伃伟伄仩仪伅", "伃伟伄", "伞", "", "")
                    return ("", "", "亴", "亳亙亴仏亵", "亳亙亴仏亵", "亲从亳亘乾亙亴仏仪仐亵亚亶", "亲从亳亘亙亴仏仪仐亵亚亶", "亱亲仍仩从亳亴仏仪伅仫仐亵亶仑", "仍仩从仏仪伅仫仐", "仨伄仩仪伅传", "伄", "", "", "")
                if k < 182:
                    return ("", "", "亵", "亴亚亵仐亶", "亴亚亵仐亶", "亳仏亴亙乿亚亵仐仫仑亶些亷", "亳仏亴亙亚亵仐仫仑亶些亷", "亲亳从仪仏亴亵仐仫伆们仑亶", "从仪仏仐仫伆", "仩伅仪", "", "", "", "")
                if k < 183:
                    return ("", "", "亶", "些亵亶亷仑", "些亵亶亷仑", "亀亜些亚亴亵亶亷亸仒仑仐们", "亜些亚亴亵亶亷仒仑仐们", "亳亴亵亶仑仐仏仫们伇", "仐仏仫", "仪", "", "", "", "")
                return ("", "", "亷", "亜亶亷亸仒", "亜亶亷亸仒", "亁亝亜些亵亶亷亸仓仒仑仭", "亜些亵亶亷仒仑仭", "亴亵亶仑仐们", "仐", "", "", "")
            if k < 191:
                if k < 186:
                    if k < 185:
                        return ("", "", "亸", "亝亷亸亹仓", "亝亷亸亹仓", "亂亝亜亶亷亸仓仒仮", "亜亶亷仒", "亵亶仑", "", "")
                    return ("", "", "亹", "亞亸亹人仔", "亞亸亹仔", "亝亷亸仓", "亷", "亶")
                if k < 187:
                    return ("", "", "人", "亟亹人仕", "亹", "亸")
                if k < 190:
                    return ("", "", "亻", "人")
                return ("", "", "亾", "亿")
            if k < 193:
                if k < 192:
                    return ("", "", "亿", "交亿什仚", "什", "仁")
                return ("", "", "什", "亥亿什仁仛", "亥什仁仛", "亦仁仂仜", "仂", "仃")
            if k < 194:
                return ("", "", "仁", "亦什仁仂仜", "亦什仁仂仜", "事产亦仁仂仃仝仜价", "产仂仃仝", "亨仃仄仞", "仄", "")
            if k < 195:
                return ("", "", "仂", "产仁仂仃仝", "产仁仂仃仝", "二亨产亦仁仂仃仄仞仝仜仸", "二亨产仂仃仄仞仝仸", "亩亨仃仄仅仟仞仹", "仄仅仟", "仠", "", "")
            return ("", "", "仃", "亨仂仃仄仞", "亨仂仃仄仞", "亍亩亨产仁仂仃仄仅仟仞仝仹", "亍亩亨产仂仃仄仅仟仞仝仹", "亪亩亨仃仄仅仆仠仟仞仹仺伔", "仄仅仆仠仟仺", "仡仠任", "", "", "", "")
        if k < 280:
            if k < 237:
                if k < 217:
                    if k < 205:
                        if k < 200:
                            if k < 198:
                                if k < 197:
                                    return ("", "", "仄", "亩仃仄仅仟", "亩仃仄仅仟", "于亪亩亨仂仃仄仅仆仠仟仞仺", "于亪亩亨仂仃仄仅仆仠仟仞仺", "享亪亩亨仃仄仅仆仇仡仠仟仞仹仺任伕", "仄仅仆仇仡仠仟仺任伕", "仢仡仠任仼伖", "仼", "", "", "")
                                return ("", "", "仅", "仄亪仅仠仆", "仄亪仅仠仆", "仃仟仄亩亏亪仅仠任仡仆享仇", "仃仟仄亩亏亪仅仠任仡仆享仇", "亨仃仞仺仟仄亩亪仅仠任伖仼仡仆享京仇仢仈", "仺仟仄仅仠任伖仼仡仆仇仢仈", "仠任伖伱众仼仡仢份代", "众仼份", "优", "", "")
                            if k < 199:
                                return ("", "", "仆", "仅仡仆享仇", "仅仡仆享仇", "仄亪仅仠仼仡仆享亐京仇仢仈", "仄亪仅仠仼仡仆享亐京仇仢仈", "仃仟仄亩亪仅仠任众仼仡仆享京仇仢份代仈亭仉", "仟仄仅仠任众仼仡仆仇仢份代仈仉", "仠任伖伲众仼仡仢份优仾代令", "伲众仼份优仾", "优伳伙", "", "")
                            return ("", "", "仇", "仆仢仇京仈", "仆仢仇京仈", "仅享仆仡份仢仇京云亭仈代仉", "仅享仆仡份仢仇京云亭仈代仉", "仄仠仅亪享仆仡仼优份仢仇京亭仈代仾令仉亮今", "仄仠仅仆仡仼优份仢仇仈代仾令仉今", "任仠仡仼众伳优份仢代仾伙仿令以", "仼众伳优份仾伙仿", "低伳优伙伴会", "伴", "")
                        if k < 202:
                            if k < 201:
                                return ("", "", "仈", "仇代仈亭仉", "仇代仈亭仉", "仆京仇仢仾代仈亭互亮仉令今", "仆京仇仢仾代仈亭互亮仉令今", "仅仡仆享京仇仢份伙仾代仈亭亮仉令仿以今亯介", "仅仡仆仇仢份伙仾代仈仉令仿以今介", "仠仼仡仢份优伴伙仾代令仿会伀以仦", "仼份优伴伙仾仿会伀", "优伳住伴伙会伵伛", "住伴伵", "佐")
                            return ("", "", "仉", "仈亮仉令今", "仈亮仉令今", "仇代仈亭亓亮仉令仿以今亯介", "仇代仈亭亓亮仉令仿以今亯介", "仆京仇仢仾代仈亭亮仉令仿会伀以今亯亰介仦仌", "仆仇仢仾代仈仉令仿会伀以今介仦仌", "仡仢份伙仾代令仿会伵伛伀以仦企仧", "份伙仾仿会伵伛伀企", "优伴伙会伵佐伶伛伜", "伴伵佐伶", "佐佫佑")
                        if k < 203:
                            return ("", "", "今", "仉亯今以介", "仉亯今以介", "仈令仉亮五亯今以伀仦介亰仌", "仈令仉亮五亯今以伀仦介亰仌", "仇亭仈代仿令仉亮亯今以伀伛企仦介亰亱仌仧仍", "仇仈代仿令仉今以伀伛企仦介仌仧仍", "仢代仾会仿令以伀伛伶伜企仦仧伂仨", "仾会仿伀伛伶伜企伂", "伙伵会伛伶佑伷伜伝", "伵伶佑伷", "佐佑佬佒")
                        if k < 204:
                            return ("", "", "介", "今亰介仦仌", "今亰介仦仌", "仉以今亯井亰介仦企仧仌亱仍", "仉以今亯井亰介仦企仧仌亱仍", "仈亮仉令伀以今亯亰介仦企伜伂仧仌亱亲仍仨从", "仈仉令伀以今介仦企伜伂仧仌仍仨从", "代令仿伛伀以仦企伜伷伝伂仧仨伃仩", "仿伛伀企伜伷伝伂伃", "会伶伛伜伷佒伸伝伞", "伶伷佒伸", "佑佒佭")
                        return ("", "", "仌", "介仧仌亱仍", "介仧仌亱仍", "今亰介仦伂仧仌亱亖亲仍仨从", "今亰介仦伂仧仌亱亖亲仍仨从", "仉以今亯亰介仦企伝伂仧仌亱亲仍仨伃仩从亳仏", "仉以今介仦企伝伂仧仌仍仨伃仩从仏", "令伀以仦企伜伸伝伂仧仨伃伞伄仩仪", "伀企伜伸伝伂伃伞伄", "伛伜伷体伸伝伞伹", "伷体伸", "佒")
                    if k < 210:
                        if k < 207:
                            if k < 206:
                                return ("", "", "仍", "仌仨仍亲从", "仌仨仍亲从", "介亱仌仧伃仨仍亲亗亳从仩仏", "介亱仌仧伃仨仍亲亗亳从仩仏", "今仦介亰亱仌仧伂伞伃仨仍亲亳从仩伄仪仏亴仐", "今仦介仌仧伂伞伃仨仍从仩伄仪仏仐", "以企仦仧伂伝伹伞伃仨仩伄伟伅仪", "企伂伝伹伞伃伄伟", "伜伝伸佔伹伞", "伸", "")
                            return ("", "", "从", "仍仩从亳仏", "仍仩从亳仏", "仌亲仍仨伄仩从亳亘亴仏仪仐", "仌亲仍仨伄仩从亳亘亴仏仪仐", "介仧仌亱亲仍仨伃伟伄仩从亳亴仏仪伅仫仐亵仑", "介仧仌仍仨伃伟伄仩从仏仪伅仫仐", "仦伂仧仨伃伞伺伟伄仩仪伅传", "伂伃伞伺伟伄", "伝伞伹", "", "")
                        if k < 208:
                            return ("", "", "仏", "从亴仏仪仐", "从亴仏仪仐", "仍仩从亳亙亴仏仪伅仫仐亵仑", "仍仩从亳亙亴仏仪伅仫仐亵仑", "仌亲仍仨伄仩从亳亴仏仪伅传伆仫仐亵亶仑们", "仌仍仨伄仩从仏仪伅传伆仫仐", "仧仨伃伟伄仩仪伅传伻", "伃伟伄", "伞", "", "")
                        if k < 209:
                            return ("", "", "仐", "亵仏仐仑仫", "亵仏仐仑仫", "亚亶亵亴从仏仐仑仒们仫仪伆", "亚亶亵亴从仏仐仑仒们仫仪伆", "亶亵亴亳仍从仏仐仑们仫仪仩伅伆伇伡", "仍从仏仐仫仪仩伅伆伡", "仪仩仨伄伅传", "伄", "", "", "")
                        return ("", "", "仑", "亶仐仑仒们", "亶仐仑仒们", "些亷亶亵仏仐仑仒仓仭们仫伇", "些亷亶亵仏仐仑仒仭们仫伇", "亶亵亴从仏仐仑们仫仪伆伇伢", "从仏仐仫仪伆", "仪仩伅", "", "", "", "")
                    if k < 212:
                        if k < 211:
                            return ("", "", "仒", "亷仑仒仓仭", "亷仑仒仓仭", "亜亸亷亶仐仑仒仓仮仭们伈", "亜亷亶仐仑仒仭们伈", "亶亵仏仐仑们仫伇", "仏仐仫", "仪", "", "")
                        return ("", "", "仓", "亸仒仓仔仮", "亸仒仓仔仮", "亝亸亷仑仒仓仮仭伉", "亷仑仒仭", "亶仐仑们", "仐", "")
                    if k < 213:
                        return ("", "", "仔", "亹仓仔仕仯", "亹仓仔仯", "亸仒仓仮", "仒", "仑")
                    if k < 214:
                        return ("", "", "仕", "人仔仕仰", "仔", "仓")
                    return ("", "", "他", "仕")
                if k < 227:
                    if k < 222:
                        if k < 219:
                            if k < 218:
                                return ("", "", "仙", "仚")
                            return ("", "", "仚", "亿仚仛仵", "仛", "仜")
                        if k < 220:
                            return ("", "", "仛", "什仚仛仜件", "什仛仜件", "仁仜仝价", "仝", "仞")
                        if k < 221:
                            return ("", "", "仜", "仁仛仜仝价", "仁仛仜仝价", "亦仂仁仜仝仞仸价伒", "仂仝仞仸", "仃仞仟仹", "仟", "仠")
                        return ("", "", "仝", "仂仜仝仞仸", "仂仜仝仞仸", "产仃仂仁仜仝仞仟仹仸价伓", "产仃仂仝仞仟仹仸伓", "亨仄仃仞仟仠仺仹伔", "仄仟仠仺", "仠仡任", "", "")
                    if k < 224:
                        if k < 223:
                            return ("", "", "仞", "仃仝仞仟仹", "仃仝仞仟仹", "亨仄仃仂仜仝仞仟仠仺仹仸伔", "亨仄仃仂仝仞仟仠仺仹仸伔", "亨亩仅仄仃仞仟仠仡任仺仹伔伕伯", "仅仄仟仠仡任仺伕", "仠仡仢仼任伖", "仼", "", "", "")
                        return ("", "", "仟", "仄仞仟仠仺", "仄仞仟仠仺", "亩仅仄仃仝仞仟仠仡任仺仹伕", "亩仅仄仃仝仞仟仠仡任仺仹伕", "亨亩亪仆仅仄仃仞仟仠仡仢仼任仺仹伔伕伖估", "仆仅仄仟仠仡仢仼任仺伕伖估", "仠仡仢代份仼任伖众伱", "份仼众", "优", "", "")
                    if k < 225:
                        return ("", "", "仠", "仅仟仠仡任", "仅仟仠仡任", "亪仆仅仄仞仟仠仡仢仼任仺伖", "亪仆仅仄仞仟仠仡仢仼任仺伖", "亩亪享仇仆仅仄仃仞仟仠仡仢代份仼任仺仹伕伖众伱", "仇仆仅仄仟仠仡仢代份仼任仺伕伖众伱", "仠仡仢代令仾份仼任伖众优伲伱佌", "仾份仼众优伲", "优伙伳", "", "")
                    if k < 226:
                        return ("", "", "仡", "仠仼仡仆仢", "仠仼仡仆仢", "仟仅仠任众仼仡仆享仇仢份代", "仟仅仠任众仼仡仆享仇仢份代", "仞仺仟仄亪仅仠任伖伲众仼仡仆享京仇仢份优仾代仈令", "仺仟仄仅仠任伖伲众仼仡仆仇仢份优仾代仈令", "仠任伖伱位伲众仼仡仢份优伳伙仾代令仿以", "位伲众仼份优伳伙仾仿", "优伳低伴伙会", "伴", "")
                    return ("", "", "仢", "仡份仢仇代", "仡份仢仇代", "仠仆仡仼优份仢仇京仈代仾令", "仠仆仡仼优份仢仇京仈代仾令", "仟任仠仅享仆仡仼众伳优份仢仇京亭仈代仾伙仿令仉以", "仟任仠仅仆仡仼众伳优份仢仇仈代仾伙仿令仉以", "伖任仠仡仼众伲低伳优份仢代仾伙伴会仿令以伀仦", "仼众伲低伳优份仾伙伴会仿伀", "佩低伳优伙伴住伵会伛", "伴住伵", "佐")
                if k < 232:
                    if k < 229:
                        if k < 228:
                            return ("", "", "代", "仢仾代仈令", "仢仾代仈令", "仡仇仢份伙仾代仈亭仉令仿以", "仡仇仢份伙仾代仈亭仉令仿以", "仠仼仡仆京仇仢份优伴伙仾代仈亭亮仉令仿会伀以今仦", "仠仼仡仆仇仢份优伴伙仾代仈仉令仿会伀以今仦", "仠任众仼仡仢份优伳住伴伙仾代令仿会伵伛伀以仦企仧", "众仼份优伳住伴伙仾仿会伵伛伀企", "优伳低佪住伴伙会伵佐伶伛伜", "佪住伴伵佐伶", "佐佫佑")
                        return ("", "", "令", "代仉令仿以", "代仉令仿以", "仢仾代仈亮仉令仿会伀以今仦", "仢仾代仈亮仉令仿会伀以今仦", "仡仇仢份伙仾代仈亭亮仉令仿会伵伛伀以今亯介仦企仧", "仡仇仢份伙仾代仈仉令仿会伵伛伀以今介仦企仧", "仠仼仡仢份优伴伙仾代令仿会伵佐伶伛伀以仦企伜伂仧仨", "仼份优伴伙仾仿会伵佐伶伛伀企伜伂", "优伳住伴伙会伵佐佫佑伶伛伜伷伝", "住伴伵佐佫佑伶伷", "佐佫來佬佑佒")
                    if k < 230:
                        return ("", "", "以", "令今以伀仦", "令今以伀仦", "代仿令仉亯今以伀伛企仦介仧", "代仿令仉亯今以伀伛企仦介仧", "仢仈代仾会仿令仉亮亯今以伀伛伶伜企仦介亰仌仧伂仨", "仢仈代仾会仿令仉今以伀伛伶伜企仦介仌仧伂仨", "仡份仢代仾伙伵会仿令以伀伛伶佑伷伜企仦仧伂伝伃仨仩", "份仾伙伵会仿伀伛伶佑伷伜企伂伝伃", "优伙伴佐伵会伛伶佑佬佒伷伜伝伸伞", "伴佐伵伶佑佬佒伷伸", "佫佐佑佬侇佭佒")
                    if k < 231:
                        return ("", "", "仦", "以介仦企仧", "以介仦企仧", "令伀以今亰介仦企伜伂仧仌仨", "令伀以今亰介仦企伜伂仧仌仨", "代仉令仿伛伀以今亯亰介仦企伜伷伝伂仧仌亱仍仨伃仩", "代仉令仿伛伀以今介仦企伜伷伝伂仧仌仍仨伃仩", "仢仾代令仿会伶伛伀以仦企伜伷佒伸伝伂仧仨伃伞伄仩仪", "仾仿会伶伛伀企伜伷佒伸伝伂伃伞伄", "伙会伵佑伶伛伜伷佒佭体伸伝伞伹", "伵佑伶伷佒佭体伸", "佐佬佑佒佭侈")
                    return ("", "", "仧", "仦伂仧仌仨", "仦伂仧仌仨", "以介仦企伝伂仧仌亱仍仨伃仩", "以介仦企伝伂仧仌亱仍仨伃仩", "令伀以今亰介仦企伜伸伝伂仧仌亱亲仍仨伃伞伄仩从仪", "令伀以今介仦企伜伸伝伂仧仌仍仨伃伞伄仩从仪", "代令仿伛伀以仦企伜伷体伸伝伂仧仨伃伞伹伟伄仩仪伅", "仿伛伀企伜伷体伸伝伂伃伞伹伟伄", "会伶伛伜伷佒佮体伸伝伞伹佔", "伶伷佒佮体伸", "佑佒佭")
                if k < 234:
                    if k < 233:
                        return ("", "", "仨", "仧伃仨仍仩", "仧伃仨仍仩", "仦仌仧伂伞伃仨仍亲从仩伄仪", "仦仌仧伂伞伃仨仍亲从仩伄仪", "以企仦介亱仌仧伂伝伹伞伃仨仍亲亳从仩伄伟伅仪仏仫", "以企仦介仌仧伂伝伹伞伃仨仍从仩伄伟伅仪仏仫", "令以伀伜企仦仧伂伝伸佔伹伞伃仨仩伄伟伺传伅仪", "伀伜企伂伝伸佔伹伞伃伄伟伺", "伛伷伜伝伸体佯佔伹伞", "伷伸体", "佒")
                    return ("", "", "仩", "仨伄仩从仪", "仨伄仩从仪", "仧仍仨伃伟伄仩从亳仏仪伅仫", "仧仍仨伃伟伄仩从亳仏仪伅仫", "仦伂仧仌亲仍仨伃伞伺伟伄仩从亳亴仏仪伅传伆仫仐们", "仦伂仧仌仍仨伃伞伺伟伄仩从仏仪伅传伆仫仐", "以仦企伝伂仧仨伃伞伹何伺伟伄仩仪伅传伻", "企伝伂伃伞伹何伺伟伄", "伜伸伝伞伹佔", "伸", "")
                if k < 235:
                    return ("", "", "仪", "仏仩仪仫伅", "仏仩仪仫伅", "亴仐仏从仨仩仪仫们伆伅伄传", "亴仐仏从仨仩仪仫们伆伅伄传", "亳亴亵仑仐仏从仍仧仨仩仪仫们伇伆伅伄伃伟传伡伻", "仐仏从仍仧仨仩仪仫伆伅伄伃伟传伡伻", "仦仧仨仩仪伅伄伃伂伞伟传伻伺佖", "伄伃伂伞伟伺", "伝伞伹", "", "")
                if k < 236:
                    return ("", "", "仫", "仐仪仫们伆", "仐仪仫们伆", "亵仑仐仏仩仪仫们仭伇伆伅伡", "亵仑仐仏仩仪仫们仭伇伆伅伡", "亴亵亶仑仐仏从仨仩仪仫们伇伆伅伄传伡伢似", "仐仏从仨仩仪仫伆伅伄传伡似", "仧仨仩仪伅伄伃伟传伻", "伄伃伟", "伞", "", "")
                return ("", "", "们", "仑仫们仭伇", "仑仫们仭伇", "亶仒仑仐仪仫们仭仮伈伇伆伢", "亶仒仑仐仪仫们仭伈伇伆伢", "亵亶仑仐仏仩仪仫们伇伆伅伡伢伽", "仐仏仩仪仫伆伅伡", "仨仩仪伅伄传", "伄", "", "", "")
            if k < 258:
                if k < 248:
                    if k < 241:
                        if k < 239:
                            if k < 238:
                                return ("", "", "仭", "仒们仭仮伈", "仒们仭仮伈", "亷仓仒仑仫们仭仮伉伈伇伣", "亷仒仑仫们仭伈伇伣", "亶仑仐仪仫们伇伆伢", "仐仪仫伆", "仩仪伅", "", "")
                            return ("", "", "仮", "仓仭仮仯伉", "仓仭仮仯伉", "亸仓仒们仭仮伉伈伤", "仒们仭伈", "仑仫们伇", "仫", "仪")
                        if k < 240:
                            return ("", "", "仯", "仔仮仯仰伊", "仔仮仯伊", "仓仭仮伉", "仭", "们")
                        return ("", "", "仰", "仕仯仰伋", "仯", "仮")
                    if k < 245:
                        if k < 244:
                            return ("", "", "仱", "仰")
                        return ("", "", "仴", "仵")
                    if k < 246:
                        return ("", "", "仵", "仚仵件伐", "件", "价")
                    if k < 247:
                        return ("", "", "件", "仛价件仵休", "仛价件休", "仜仸价伒", "仸", "仹")
                    return ("", "", "价", "仜仸价件伒", "仜仸价件伒", "仁仜仝仹仸价伒伓伭", "仝仹仸伓", "仞仺仹伔", "仺", "任")
                if k < 253:
                    if k < 250:
                        if k < 249:
                            return ("", "", "仸", "仝仹仸价伓", "仝仹仸价伓", "仂仜仝仞仺仹仸价伒伓伔伮", "仂仝仞仺仹仸伓伔伮", "仃仞仟任仺仹伔伕伯", "仟任仺伕", "仠仼任伖", "仼", "")
                        return ("", "", "仹", "仞仺仹仸伔", "仞仺仹仸伔", "仃仝仞仟任仺仹仸价伓伔伕伯", "仃仝仞仟任仺仹仸伓伔伕伯", "亨仄仃仞仟仠仼任仺仹伔伕伖估伯佊", "仄仟仠仼任仺伕伖估", "仠仡份仼任伖众伱", "份仼众", "优", "", "")
                    if k < 251:
                        return ("", "", "仺", "仟任仺仹伕", "仟任仺仹伕", "仄仞仟仠仼任仺仹仸伔伕伖估", "仄仞仟仠仼任仺仹仸伔伕伖估", "亩仅仄仃仞仟仠仡份仼任仺仹伔伕伖众伱估伯佋", "仅仄仟仠仡份仼任仺伕伖众伱估佋", "仠仡仢仾份仼任伖众优伲伱佌", "仾份仼众优伲", "优伙伳", "", "")
                    if k < 252:
                        return ("", "", "任", "仠仼任仺伖", "仠仼任仺伖", "仅仟仠仡份仼任仺仹伕伖众伱", "仅仟仠仡份仼任仺仹伕伖众伱", "亪仆仅仄仞仟仠仡仢仾份仼任仺仹伔伕伖众优伲伱估佌", "仆仅仄仟仠仡仢仾份仼任仺伕伖众优伲伱估佌", "仠仡仢代仿仾份仼任伖众优伙伳伲伱佌位佧", "仿仾份仼众优伙伳伲位", "优伙会伴伳低", "伴", "")
                    return ("", "", "仼", "仡份仼任众", "仡份仼任众", "仆仠仡仢仾份仼任仺伖众优伲", "仆仠仡仢仾份仼任仺伖众优伲", "享仇仆仅仟仠仡仢代仿仾份仼任仺仹伕伖众优伙伳伲伱位", "仇仆仅仟仠仡仢代仿仾份仼任仺伕伖众优伙伳伲伱位", "仠仡仢代令伀仿仾份仼任伖众优伙会伴伳伲伱佌位低佨", "伀仿仾份仼众优伙会伴伳伲位低佨", "优伙会伛伵伴伳低住佩", "伵伴住", "佐")
                if k < 255:
                    if k < 254:
                        return ("", "", "份", "仼优份仢仾", "仼优份仢仾", "任仡仼众伳优份仢仇代仾伙仿", "任仡仼众伳优份仢仇代仾伙仿", "仺伖任仠仆仡仼众伲低伳优份仢仇京仈代仾伙伴会仿令伀", "仺伖任仠仆仡仼众伲低伳优份仢仇仈代仾伙伴会仿令伀", "伱伖任仠仡仼众伲位佩低伳优份仢代仾伙伴住伵会仿令以伀伛企", "仼众伲位佩低伳优份仾伙伴住伵会仿伀伛企", "侄佩低伳优伙伴住佪佐伵会伛伶伜", "伴住佪佐伵伶", "佫佐佑")
                    return ("", "", "仾", "份伙仾代仿", "份伙仾代仿", "仼仢份优伴伙仾代仈令仿会伀", "仼仢份优伴伙仾代仈令仿会伀", "任众仼仡仇仢份优伳住伴伙仾代仈亭仉令仿会伵伛伀以企", "任众仼仡仇仢份优伳住伴伙仾代仈仉令仿会伵伛伀以企", "仠任伖伲众仼仡仢份优伳低佪住伴伙仾代令仿会伵佐伶伛伀以仦企伜伂", "伲众仼份优伳低佪住伴伙仾仿会伵佐伶伛伀企伜伂", "优伳低佩侅佪住伴伙会伵佐佫佑伶伛伜伷伝", "侅佪住伴伵佐佫佑伶伷", "佐佫來佬佑佒")
                if k < 256:
                    return ("", "", "仿", "仾令仿会伀", "仾令仿会伀", "份伙仾代仉令仿会伵伛伀以企", "份伙仾代仉令仿会伵伛伀以企", "仼仢份优伴伙仾代仈亮仉令仿会伵佐伶伛伀以今仦企伜伂", "仼仢份优伴伙仾代仈仉令仿会伵佐伶伛伀以今仦企伜伂", "任众仼仡仢份优伳住伴伙仾代令仿会伵佐佫佑伶伛伀以仦企伜伷伝伂仧伃", "众仼份优伳住伴伙仾仿会伵佐佫佑伶伛伀企伜伷伝伂伃", "优伳低佪住伴伙会伵佐佫來佬佑伶伛伜伷佒伸伝伞", "佪住伴伵佐佫來佬佑伶伷佒伸", "佐佫來侇佬佑佒佭")
                if k < 257:
                    return ("", "", "伀", "仿以伀伛企", "仿以伀伛企", "仾会仿令今以伀伛伶伜企仦伂", "仾会仿令今以伀伛伶伜企仦伂", "份代仾伙伵会仿令仉亯今以伀伛伶佑伷伜企仦介仧伂伝伃", "份代仾伙伵会仿令仉今以伀伛伶佑伷伜企仦介仧伂伝伃", "仼优份仢代仾伙伴佐伵会仿令以伀伛伶佑佬佒伷伜企仦仧伂伝伸伞伃仨伄", "仼优份仾伙伴佐伵会仿伀伛伶佑佬佒伷伜企伂伝伸伞伃伄", "伳优伙伴住佫佐伵会伛伶佑佬侇佭佒伷伜伝伸体伹伞", "伴住佫佐伵伶佑佬侇佭佒伷伸体", "來佫佐佑佬侇侈佭佒")
                return ("", "", "企", "伀仦企伜伂", "伀仦企伜伂", "仿伛伀以介仦企伜伷伝伂仧伃", "仿伛伀以介仦企伜伷伝伂仧伃", "仾令仿会伶伛伀以今亰介仦企伜伷佒伸伝伂仧仌仨伃伞伄", "仾令仿会伶伛伀以今介仦企伜伷佒伸伝伂仧仌仨伃伞伄", "份伙仾代令仿会伵佑伶伛伀以仦企伜伷佒佭体伸伝伂仧仨伃伞伹伟伄仩伅", "份伙仾仿会伵佑伶伛伀企伜伷佒佭体伸伝伂伃伞伹伟伄", "优伴伙会伵佐佬佑伶伛伜伷佒佭侈佮体伸伝伞伹佔", "伴伵佐佬佑伶伷佒佭侈佮体伸", "佐佫侇佬佑佒佭侈")
            if k < 268:
                if k < 263:
                    if k < 260:
                        if k < 259:
                            return ("", "", "伂", "企伝伂仧伃", "企伝伂仧伃", "伀仦企伜伸伝伂仧仌仨伃伞伄", "伀仦企伜伸伝伂仧仌仨伃伞伄", "仿伛伀以介仦企伜伷体伸伝伂仧仌亱仍仨伃伞伹伟伄仩伅", "仿伛伀以介仦企伜伷体伸伝伂仧仌仍仨伃伞伹伟伄仩伅", "仾令仿会伶伛伀以仦企伜伷佒佮体伸伝伂仧仨伃伞伹佔伺伟伄仩仪伅传", "仾仿会伶伛伀企伜伷佒佮体伸伝伂伃伞伹佔伺伟伄", "伙会伵佑伶伛伜伷佒佭侉佮体伸伝伞伹佔佯", "伵佑伶伷佒佭侉佮体伸", "佐佬佑佒佭侈")
                        return ("", "", "伃", "伂伞伃仨伄", "伂伞伃仨伄", "企仧伂伝伹伞伃仨仍仩伄伟伅", "企仧伂伝伹伞伃仨仍仩伄伟伅", "伀伜企仦仌仧伂伝伸佔伹伞伃仨仍亲从仩伄伟伺传伅仪伆", "伀伜企仦仌仧伂伝伸佔伹伞伃仨仍从仩伄伟伺传伅仪伆", "仿以伀伛伷伜企仦仧伂伝伸体佯佔伹伞伃仨仩伄伟伺何伻传伅仪", "仿伀伛伷伜企伂伝伸体佯佔伹伞伃伄伟伺何", "会伛伶佒伷伜伝伸体佮侊佯佔伹伞", "伶佒伷伸体佮", "佑佭佒")
                    if k < 261:
                        return ("", "", "伄", "仩伅伄伃伟", "仩伅伄伃伟", "从仨仩仪伆伅伄伃伂伞伟传伺", "从仨仩仪伆伅伄伃伂伞伟传伺", "亳仏从仍仧仨仩仪仫伇伆伅伄伃伂企伝伞伟传伡伻伺伹何", "仏从仍仧仨仩仪仫伆伅伄伃伂企伝伞伟传伡伻伺伹何", "仦仧仨仩仪伅伄伃伂企伀伜伝伞伟传伻伺伹伸佔何佖佰", "伄伃伂企伀伜伝伞伟伺伹伸佔何佰", "伛伜伝伞伹伸伷体佔佯", "伸伷体", "佒")
                    if k < 262:
                        return ("", "", "伅", "仪伆伅伄传", "仪伆伅伄传", "仏仩仪仫伇伆伅伄伃伟传伡伻", "仏仩仪仫伇伆伅伄伃伟传伡伻", "亴仐仏从仨仩仪仫们伇伆伅伄伃伂伞伟传伡伢似伻伺佖", "仐仏从仨仩仪仫伆伅伄伃伂伞伟传伡似伻伺佖", "仧仨仩仪伅伄伃伂企伝伞伟传伻伺伹何佖佱", "伄伃伂企伝伞伟伺伹何", "伜伝伞伹伸佔", "伸", "")
                    return ("", "", "伆", "仫伇伆伅伡", "仫伇伆伅伡", "仐仪仫们伈伇伆伅伄传伡伢似", "仐仪仫们伈伇伆伅伄传伡伢似", "亵仑仐仏仩仪仫们伇伆伅伄伃伟传伡伢伽似伻佗", "仐仏仩仪仫伆伅伄伃伟传伡似伻佗", "仨仩仪伅伄伃伂伞伟传伻伺佖", "伄伃伂伞伟伺", "伝伞伹", "", "")
                if k < 265:
                    if k < 264:
                        return ("", "", "伇", "们伈伇伆伢", "们伈伇伆伢", "仑仫们仭伉伈伇伆伅伡伢伣伽", "仑仫们仭伈伇伆伅伡伢伣伽", "亶仑仐仪仫们伇伆伅伄传伡伢伽似佘", "仐仪仫伆伅伄传伡似", "仩仪伅伄伃伟传伻", "伄伃伟", "伞", "", "")
                    return ("", "", "伈", "仭伉伈伇伣", "仭伉伈伇伣", "仒们仭仮伉伈伇伆伢伣伤伾", "仒们仭伈伇伆伢伣伾", "仑仫们伇伆伅伡伢伽", "仫伆伅伡", "仪伅伄传", "伄", "")
                if k < 266:
                    return ("", "", "伉", "仮伊伉伈伤", "仮伊伉伈伤", "仓仭仮伉伈伇伣伤伿", "仭伈伇伣", "们伇伆伢", "伆", "伅")
                if k < 267:
                    return ("", "", "伊", "仯伋伊伉伥", "仯伊伉伥", "仮伉伈伤", "伈", "伇")
                return ("", "", "伋", "仰伊伋伦", "伊", "伉")
            if k < 275:
                if k < 272:
                    if k < 271:
                        return ("", "", "伌", "伋")
                    return ("", "", "伏", "伐")
                if k < 273:
                    return ("", "", "伐", "仵伐休伫", "休", "伒")
                if k < 274:
                    return ("", "", "休", "件伒休伐伬", "件伒休伬", "价伓伒伭", "伓", "伔")
                return ("", "", "伒", "价伓伒休伭", "价伓伒休伭", "仜价仸伔伓伒伭伮佈", "仸伔伓伮", "仹伕伔伯", "伕", "伖")
            if k < 277:
                if k < 276:
                    return ("", "", "伓", "仸伔伓伒伮", "仸伔伓伒伮", "仝价仸仹伕伔伓伒伭伮伯佉", "仝仸仹伕伔伓伮伯佉", "仞仹仺伖伕伔伯估佊", "仺伖伕估", "任众伖伱", "众", "优")
                return ("", "", "伔", "仹伕伔伓伯", "仹伕伔伓伯", "仞仸仹仺伖伕伔伓伒伮伯估佊", "仞仸仹仺伖伕伔伓伮伯估佊", "仃仟仞仹仺任众伖伕伔伯估伱佋佊佥", "仟仺任众伖伕估伱佋", "仠任仼优众伖伱伲佌", "仼优众伲", "伙优伳", "", "")
            if k < 278:
                return ("", "", "伕", "仺伖伕伔估", "仺伖伕伔估", "仟仹仺任众伖伕伔伓伯估伱佋", "仟仹仺任众伖伕伔伓伯估伱佋", "仄仠仟仞仹仺任仼优众伖伕伔伯估伱伲佌佋佊佦", "仄仠仟仺任仼优众伖伕估伱伲佌佋佦", "仡仠任仼份伙优众伖伱伲伳位佌佧", "仼份伙优众伲伳位", "会伙优伳伴低", "伴", "")
            if k < 279:
                return ("", "", "伖", "任众伖伕伱", "任众伖伕伱", "仠仺任仼优众伖伕伔估伱伲佌", "仠仺任仼优众伖伕伔估伱伲佌", "仅仡仠仟仹仺任仼份伙优众伖伕伔伯估伱伲伳位佌佋佧", "仅仡仠仟仺任仼份伙优众伖伕估伱伲伳位佌佋佧", "仢仡仠任仼份仾会伙优众伖伱伲伳伴低位佌佧佨侂", "仼份仾会伙优众伲伳伴低位佨", "伛会伙优伳伴伵住低佩", "伴伵住", "佐")
            return ("", "", "众", "仼优众伖伲", "仼优众伖伲", "仡任仼份伙优众伖伕伱伲伳位", "仡任仼份伙优众伖伕伱伲伳位", "仆仢仡仠仺任仼份仾会伙优众伖伕伔估伱伲伳伴低位佌佨", "仆仢仡仠仺任仼份仾会伙优众伖伕估伱伲伳伴低位佌佨", "代仢仡仠任仼份仾仿伛会伙优众伖伱伲伳伴伵住低位佌佧佨佩侃", "仼份仾仿伛会伙优众伲伳伴伵住低位佨佩侃", "伜伛会伙优伳伴伵伶佐住低佩佪侄", "伴伵伶佐住佪", "佑佐佫")
        if k < 321:
            if k < 301:
                if k < 289:
                    if k < 284:
                        if k < 282:
                            if k < 281:
                                return ("", "", "优", "份伙优众伳", "份伙优众伳", "仢仼份仾会伙优众伖伲伳伴低", "仢仼份仾会伙优众伖伲伳伴低", "仇代仢仡任仼份仾仿伛会伙优众伖伕伱伲伳伴伵住低位佩", "仇代仢仡任仼份仾仿伛会伙优众伖伕伱伲伳伴伵住低位佩", "令代仢仡仠任仼份仾仿伀伜伛会伙优众伖伱伲伳伴伵伶佐住低位佌佨佩佪侄", "仼份仾仿伀伜伛会伙优众伲伳伴伵伶佐住低位佨佩佪侄", "伝伜伛会伙优伳伴伵伶伷佑佐住低佩佪佫侅侄侟", "伴伵伶伷佑佐住佪佫侅", "佒佑佐佫佬來")
                            return ("", "", "伙", "优伴伙仾会", "优伴伙仾会", "众份优伳住伴伙仾代仿会伵伛", "众份优伳住伴伙仾代仿会伵伛", "伖伲众仼仢份优伳低佪住伴伙仾代仈令仿会伵佐伶伛伀伜", "伖伲众仼仢份优伳低佪住伴伙仾代仈令仿会伵佐伶伛伀伜", "任伖伱位伲众仼仡仢份优伳低佩侅佪住伴伙仾代令仿会伵佐佫佑伶伛伀以企伜伷伝", "位伲众仼份优伳低佩侅佪住伴伙仾仿会伵佐佫佑伶伛伀企伜伷伝", "优伳低佩侄侠侅佪住伴伙会伵佐佫來佬佑伶伛伜伷佒伸伝伞", "侠侅佪住伴伵佐佫來佬佑伶伷佒伸", "佐佫來侇佬佑佒佭")
                        if k < 283:
                            return ("", "", "会", "伙仿会伵伛", "伙仿会伵伛", "优伴伙仾令仿会伵佐伶伛伀伜", "优伴伙仾令仿会伵佐伶伛伀伜", "众份优伳住伴伙仾代仉令仿会伵佐佫佑伶伛伀以企伜伷伝", "众份优伳住伴伙仾代仉令仿会伵佐佫佑伶伛伀以企伜伷伝", "伖伲众仼仢份优伳低佪住伴伙仾代令仿会伵佐佫來佬佑伶伛伀以仦企伜伷佒伸伝伂伞", "伲众仼份优伳低佪住伴伙仾仿会伵佐佫來佬佑伶伛伀企伜伷佒伸伝伂伞", "优伳低佩侅佪住伴伙会伵佐佫來価侇佬佑伶伛伜伷佒佭体伸伝伞伹", "侅佪住伴伵佐佫來価侇佬佑伶伷佒佭体伸", "佐佫來侇佬佑佒佭侈")
                        return ("", "", "伛", "会伀伛伶伜", "会伀伛伶伜", "伙伵会仿以伀伛伶佑伷伜企伝", "伙伵会仿以伀伛伶佑伷伜企伝", "优仾伙伴佐伵会仿令今以伀伛伶佑佬佒伷伜企仦伂伝伸伞", "优仾伙伴佐伵会仿令今以伀伛伶佑佬佒伷伜企仦伂伝伸伞", "众伳优份代仾伙伴住佫佐伵会仿令以伀伛伶佑佬侇佭佒伷伜企仦仧伂伝伸体伹伞伃伟", "众伳优份仾伙伴住佫佐伵会仿伀伛伶佑佬侇佭佒伷伜企伂伝伸体伹伞伃伟", "低伳优伙伴住佪來佫佐伵会伛伶佑佬侇侢侈佭佒伷伜伝伸体佮佔伹伞", "伴住佪來佫佐伵伶佑佬侇侢侈佭佒伷伸体佮", "來佫佐佑佬侇侈佭佒")
                    if k < 286:
                        if k < 285:
                            return ("", "", "伜", "伛企伜伷伝", "伛企伜伷伝", "会伶伛伀仦企伜伷佒伸伝伂伞", "会伶伛伀仦企伜伷佒伸伝伂伞", "伙仿会伵佑伶伛伀以介仦企伜伷佒佭体伸伝伂仧伃伞伹伟", "伙仿会伵佑伶伛伀以介仦企伜伷佒佭体伸伝伂仧伃伞伹伟", "优伴伙仾令仿会伵佐佬佑伶伛伀以仦企伜伷佒佭侈佮体伸伝伂仧仨伃伞伹佔伺伟伄传", "优伴伙仾仿会伵佐佬佑伶伛伀企伜伷佒佭侈佮体伸伝伂伃伞伹佔伺伟伄", "优伳住伴伙会伵佐佫侇佬佑伶伛伜伷佒佭侈侣侉佮体伸伝伞伹佔佯", "住伴伵佐佫侇佬佑伶伷佒佭侈侣侉佮体伸", "佐佫來侇佬佑佒佭侈")
                        return ("", "", "伝", "伜伸伝伂伞", "伜伸伝伂伞", "伛企伜伷体伸伝伂仧伃伞伹伟", "伛企伜伷体伸伝伂仧伃伞伹伟", "会伶伛伀仦企伜伷佒佮体伸伝伂仧仌仨伃伞伹佔伺伟伄传", "会伶伛伀仦企伜伷佒佮体伸伝伂仧仌仨伃伞伹佔伺伟伄传", "伙仿会伵佑伶伛伀以仦企伜伷佒佭侉佮体伸伝伂仧仨伃伞伹佔佯何伺伟伄仩伅传伻", "伙仿会伵佑伶伛伀企伜伷佒佭侉佮体伸伝伂伃伞伹佔佯何伺伟伄", "优伴伙会伵佐佬佑伶伛伜伷佒佭侈侤侉佮体伸伝伞伹佔佯侊", "伴伵佐佬佑伶伷佒佭侈侤侉佮体伸", "佐佫侇佬佑佒佭侈")
                    if k < 287:
                        return ("", "", "伞", "伃伟伞伝伹", "伃伟伞伝伹", "仨伂伃伄传伟伞伝伜伸伹伺佔", "仨伂伃伄传伟伞伝伜伸伹伺佔", "仍仩仨仧企伂伃伄伅伡传伟伞伝伜伛伷伸伹伺伻何佔体佯", "仍仩仨仧企伂伃伄伅伡传伟伞伝伜伛伷伸伹伺伻何佔体佯", "仪仩仨仧仦伀企伂伃伄伅传伟伞伝伜伛会伶伷伸伹伺伻佖何佔体佒佮佯佰侊", "伀企伂伃伄伟伞伝伜伛会伶伷伸伹伺何佔体佒佮佯佰侊", "伞伝伜伛会伙伵伶伷伸伹佔体佒佑佭佮佯侊侉侥", "伵伶伷伸体佒佑佭佮侉", "佒佑佐佬佭侈")
                    if k < 288:
                        return ("", "", "伟", "伄传伟伞伺", "伄传伟伞伺", "仩伃伄伅伡传伟伞伝伹伺伻何", "仩伃伄伅伡传伟伞伝伹伺伻何", "从仪仩仨伂伃伄伅伆伢伡传伟伞伝伜伸伹伺伻似佖何佔佰", "从仪仩仨伂伃伄伅伆伡传伟伞伝伜伸伹伺伻似佖何佔佰", "仪仩仨仧企伂伃伄伅传伟伞伝伜伛伷伸伹伺伻佖何佔体佯佰佱例", "企伂伃伄伟伞伝伜伛伷伸伹伺何佔体佯佰例", "伞伝伜伛会伶伷伸伹佔体佒佮佯侊", "伶伷伸体佒佮", "佒佑佭")
                    return ("", "", "传", "伅伡传伟伻", "伅伡传伟伻", "仪伄伅伆伢伡传伟伞伺伻似佖", "仪伄伅伆伢伡传伟伞伺伻似佖", "仏仫仪仩伃伄伅伆伇伢伡传伟伞伝伹伺伻似伽佗佖何佱", "仏仫仪仩伃伄伅伆伡传伟伞伝伹伺伻似佗佖何佱", "仪仩仨伂伃伄伅传伟伞伝伜伸伹伺伻佖何佔佰佱侌", "伂伃伄伟伞伝伜伸伹伺何佔佰", "伞伝伜伛伷伸伹佔体佯", "伷伸体", "佒")
                if k < 294:
                    if k < 291:
                        if k < 290:
                            return ("", "", "伡", "伆伢伡传似", "伆伢伡传似", "仫伅伆伇伣伢伡传伟伻似伽佗", "仫伅伆伇伣伢伡传伟伻似伽佗", "仐们仫仪伄伅伆伇伢伡传伟伞伺伻似伽佘佗佖佲", "仐仫仪伄伅伆伡传伟伞伺伻似佗佖佲", "仪仩伃伄伅传伟伞伝伹伺伻佖何佱", "伃伄伟伞伝伹伺何", "伞伝伜伸伹佔", "伸", "")
                        return ("", "", "伢", "伇伣伢伡伽", "伇伣伢伡伽", "们伆伇伈伤伣伢伡传似伽伾佘", "们伆伇伈伣伢伡传似伽伾佘", "仑们仫伅伆伇伢伡传伟伻似伽佘佗佳", "仫伅伆伡传伟伻似佗", "仪伄伅传伟伞伺伻佖", "伄伟伞伺", "伞伝伹", "", "")
                    if k < 292:
                        return ("", "", "伣", "伈伤伣伢伾", "伈伤伣伢伾", "仭伇伈伉伤伣伢伡伽伾伿余", "仭伇伈伣伢伡伽伾余", "们伆伇伢伡传似伽佘", "伆伡传似", "伅传伟伻", "伟", "伞")
                    if k < 293:
                        return ("", "", "伤", "伉伥伤伣伿", "伉伥伤伣伿", "仮伈伉伤伣伢伾伿佚", "伈伣伢伾", "伇伢伡伽", "伡", "传")
                    return ("", "", "伥", "伊伦伥伤佀", "伊伥伤佀", "伉伤伣伿", "伣", "伢")
                if k < 298:
                    if k < 295:
                        return ("", "", "伦", "伋伥伦佁", "伥", "伤")
                    return ("", "", "伧", "伦")
                if k < 299:
                    return ("", "", "伪", "伫")
                if k < 300:
                    return ("", "", "伫", "伐伫伬但", "伬", "伭")
                return ("", "", "伬", "休伭伬伫佇", "休伭伬佇", "伒伮伭佈", "伮", "伯")
            if k < 311:
                if k < 306:
                    if k < 303:
                        if k < 302:
                            return ("", "", "伭", "伒伮伭伬佈", "伒伮伭伬佈", "价伒伓伯伮伭佈佉佣", "伓伯伮佉", "伔估伯佊", "估", "伱")
                        return ("", "", "伮", "伓伯伮伭佉", "伓伯伮伭佉", "仸伒伓伔估伯伮伭佈佉佊佤", "仸伓伔估伯伮佉佊佤", "仹伔伕伱估伯佊佋佥", "伕伱估佋", "伖伲伱佌", "伲", "伳")
                    if k < 304:
                        return ("", "", "伯", "伔估伯伮佊", "伔估伯伮佊", "仹伓伔伕伱估伯伮伭佉佊佋佥", "仹伓伔伕伱估伯伮佉佊佋佥", "仞仺仹伔伕伖伲伱估伯佊佋佌佦佥侀", "仺伕伖伲伱估佋佌佦", "任伖众伳伲伱佌位佧", "众伳伲位", "优伴伳低", "伴", "")
                    if k < 305:
                        return ("", "", "估", "伕伱估伯佋", "伕伱估伯佋", "仺伔伕伖伲伱估伯伮佊佋佌佦", "仺伔伕伖伲伱估伯伮佊佋佌佦", "仟任仺仹伔伕伖众伳伲伱估伯佊佋佌位佧佦佥侁", "仟任仺伕伖众伳伲伱估佋佌位佧佦侁", "仠仼任伖众优伴伳伲伱佌位低佨佧侂", "仼众优伴伳伲位低佨", "优伙伵伴伳低住佩", "伵伴住", "佐")
                    return ("", "", "伱", "伖伲伱估佌", "伖伲伱估佌", "任伕伖众伳伲伱估伯佋佌位佧", "任伕伖众伳伲伱估伯佋佌位佧", "仠仼任仺伔伕伖众优伴伳伲伱估伯佊佋佌位低佨佧佦侂", "仠仼任仺伕伖众优伴伳伲伱估佋佌位低佨佧佦侂", "仠仡份仼任伖众优伙伵伴伳伲伱佌位低住佩佨佧侂侃依", "份仼众优伙伵伴伳伲位低住佩佨侃", "优伙会伶伵伴伳低住佐佪佩侄", "伶伵伴住佐佪", "佐佑佫")
                if k < 308:
                    if k < 307:
                        return ("", "", "伲", "众伳伲伱位", "众伳伲伱位", "仼伖众优伴伳伲伱估佌位低佨", "仼伖众优伴伳伲伱估佌位低佨", "仡份仼任伕伖众优伙伵伴伳伲伱估伯佋佌位低住佩佨佧侃", "仡份仼任伕伖众优伙伵伴伳伲伱估佋佌位低住佩佨佧侃", "仠仡仢仾份仼任伖众优伙会伶伵伴伳伲伱佌位低住佐佪佩佨佧侂侃侄侞", "仾份仼众优伙会伶伵伴伳伲位低住佐佪佩佨侃侄侞", "优伙会伛伷伶伵伴伳低住佐佑佫佪佩侄侅侟", "伷伶伵伴住佐佑佫佪侅", "佐佑佒佬佫來")
                    return ("", "", "伳", "优伴伳伲低", "优伴伳伲低", "份众优伙伵伴伳伲伱位低住佩", "份众优伙伵伴伳伲伱位低住佩", "仢仾份仼伖众优伙会伶伵伴伳伲伱估佌位低住佐佪佩佨侄", "仢仾份仼伖众优伙会伶伵伴伳伲伱估佌位低住佐佪佩佨侄", "仡仢代仿仾份仼任伖众优伙会伛伷伶伵伴伳伲伱佌位低住佐佑佫佪佩佨佧侃侄侅侟", "仿仾份仼众优伙会伛伷伶伵伴伳伲位低住佐佑佫佪佩佨侃侄侅侟", "优伙会伛伜伸伷伶伵伴伳低住佐佑佒佬佫佪佩侄侅來侠侟侺", "伸伷伶伵伴住佐佑佒佬佫佪侅來侠", "佐佑佒佭佬佫來侇")
                if k < 309:
                    return ("", "", "伴", "伙伵伴伳住", "伙伵伴伳住", "仾优伙会伶伵伴伳伲低住佐佪", "仾优伙会伶伵伴伳伲低住佐佪", "代仿仾份众优伙会伛伷伶伵伴伳伲伱位低住佐佑佫佪佩侅", "代仿仾份众优伙会伛伷伶伵伴伳伲伱位低住佐佑佫佪佩侅", "仢代令伀仿仾份仼伖众优伙会伛伜伸伷伶伵伴伳伲伱佌位低住佐佑佒佬佫佪佩佨侄侅來侠", "伀仿仾份仼众优伙会伛伜伸伷伶伵伴伳伲位低住佐佑佒佬佫佪佩佨侄侅來侠", "优伙会伛伜伝伹伸伷伶伵伴伳低住佐佑佒体佭佬佫佪佩侄侅來侇価侠侟侻", "伸伷伶伵伴住佐佑佒体佭佬佫佪侅來侇価侠", "佐佑佒佭佬佫來侇侈")
                if k < 310:
                    return ("", "", "伵", "伴会伵佐伶", "伴会伵佐伶", "伳住伴伙仿会伵佐佫佑伶伛伷", "伳住伴伙仿会伵佐佫佑伶伛伷", "伲优伳低佪住伴伙仾令仿会伵佐佫來佬佑伶伛伀伜伷佒伸", "伲优伳低佪住伴伙仾令仿会伵佐佫來佬佑伶伛伀伜伷佒伸", "伱位伲众份优伳低佩侅佪住伴伙仾代令仿会伵佐佫來価侇佬佑伶伛伀以企伜伷佒佭体伸伝伹", "位伲众份优伳低佩侅佪住伴伙仾仿会伵佐佫來価侇佬佑伶伛伀企伜伷佒佭体伸伝伹", "优伳低佩侄侠侅佪住伴伙会伵佐佫來価侼侢侇佬佑伶伛伜伷佒佭侈佮体伸伝伞伹佔", "侠侅佪住伴伵佐佫來価侢侇佬佑伶伷佒佭侈佮体伸", "佐佫來侇佬佑佒佭侈")
                return ("", "", "伶", "伵伛伶佑伷", "伵伛伶佑伷", "伴佐伵会伀伛伶佑佬佒伷伜伸", "伴佐伵会伀伛伶佑佬佒伷伜伸", "伳伙伴住佫佐伵会仿以伀伛伶佑佬侇佭佒伷伜企伝伸体伹", "伳伙伴住佫佐伵会仿以伀伛伶佑佬侇佭佒伷伜企伝伸体伹", "伲低伳优仾伙伴住佪來佫佐伵会仿令以伀伛伶佑佬侇侢侈佭佒伷伜企仦伂伝伸体佮佔伹伞伺", "伲低伳优仾伙伴住佪來佫佐伵会仿伀伛伶佑佬侇侢侈佭佒伷伜企伂伝伸体佮佔伹伞伺", "佩低伳优伙伴住佪侅価來佫佐伵会伛伶佑佬侇侢侽侣侈佭佒伷伜伝伸体佮侉佯佔伹伞", "伴住佪侅価來佫佐伵伶佑佬侇侢侣侈佭佒伷伸体佮侉", "來佫佐佑佬侇侈佭佒")
            if k < 316:
                if k < 313:
                    if k < 312:
                        return ("", "", "伷", "伶伜伷佒伸", "伶伜伷佒伸", "伵佑伶伛企伜伷佒佭体伸伝伹", "伵佑伶伛企伜伷佒佭体伸伝伹", "伴会伵佐佬佑伶伛伀仦企伜伷佒佭侈佮体伸伝伂伞伹佔伺", "伴会伵佐佬佑伶伛伀仦企伜伷佒佭侈佮体伸伝伂伞伹佔伺", "伳住伴伙仿会伵佐佫侇佬佑伶伛伀以仦企伜伷佒佭侈侣侉佮体伸伝伂仧伃伞伹佔佯何伺伟伻", "伳住伴伙仿会伵佐佫侇佬佑伶伛伀企伜伷佒佭侈侣侉佮体伸伝伂伃伞伹佔佯何伺伟", "优伳低佪住伴伙会伵佐佫來侢侇佬佑伶伛伜伷佒佭侈侣侾侤侉佮体伸伝伞伹佔佯侊", "佪住伴伵佐佫來侢侇佬佑伶伷佒佭侈侣侤侉佮体伸", "佐佫來侇佬佑佒佭侈")
                    return ("", "", "伸", "伝伹伸伷体", "伝伹伸伷体", "伂伜伝伞伺伹伸伷伶佒体佔佮", "伂伜伝伞伺伹伸伷伶佒体佔佮", "仧伃伂企伛伜伝伞伟伻伺伹伸伷伶伵佑佒体佔何佯佮佭侉", "仧伃伂企伛伜伝伞伟伻伺伹伸伷伶伵佑佒体佔何佯佮佭侉", "仦仧仨伄伃伂企伀会伛伜伝伞伟传伻伺伹伸伷伶伵伴佐佑佒体佔何佖佰佯佮佭佬侈侉侊侤", "伄伃伂企伀会伛伜伝伞伟伺伹伸伷伶伵伴佐佑佒体佔何佰佯佮佭佬侈侉侊侤", "伙会伛伜伝伞伹伸伷伶伵伴伳住佐佑佒体佔佯佮佭佬佫侇侈侉侊侥侤侣便", "伸伷伶伵伴住佐佑佒体佮佭佬佫侇侈侉侤侣", "佐佑佒佭佬佫來侇侈")
                if k < 314:
                    return ("", "", "伹", "伞伺伹伸佔", "伞伺伹伸佔", "伃伝伞伟伻伺伹伸伷体佔何佯", "伃伝伞伟伻伺伹伸伷体佔何佯", "仨伄伃伂伜伝伞伟传似伻伺伹伸伷伶佒体佔何佖佰佯佮侊", "仨伄伃伂伜伝伞伟传似伻伺伹伸伷伶佒体佔何佖佰佯佮侊", "仧仨仩伅伄伃伂企伛伜伝伞伟传伻伺伹伸伷伶伵佑佒体佔何佖佱佰佯佮佭侉侊例侥", "伄伃伂企伛伜伝伞伟伺伹伸伷伶伵佑佒体佔何佰佯佮佭侉侊例侥", "会伛伜伝伞伹伸伷伶伵伴佐佑佒体佔佯佮佭佬侈侉侊侥侤俀", "伸伷伶伵伴佐佑佒体佮佭佬侈侉侤", "佐佑佒佭佬佫侇侈")
                if k < 315:
                    return ("", "", "伺", "伟伻伺伹何", "伟伻伺伹何", "伄伞伟传似伻伺伹伸佔何佖佰", "伄伞伟传似伻伺伹伸佔何佖佰", "仩伅伄伃伝伞伟传伡伽似伻伺伹伸伷体佔何佖佗佱佰佯例", "仩伅伄伃伝伞伟传伡似伻伺伹伸伷体佔何佖佗佱佰佯例", "仨仩仪伅伄伃伂伜伝伞伟传伻伺伹伸伷伶佒体佔何佖佱佰佯佮侊例侌侦", "伄伃伂伜伝伞伟伺伹伸伷伶佒体佔何佰佯佮侊例侦", "伛伜伝伞伹伸伷伶伵佑佒体佔佯佮佭侉侊侥", "伸伷伶伵佑佒体佮佭侉", "佐佑佒佭佬侈")
                return ("", "", "伻", "传似伻伺佖", "传似伻伺佖", "伅伟传伡伽似伻伺伹何佖佗佱", "伅伟传伡伽似伻伺伹何佖佗佱", "仪伆伅伄伞伟传伡伢伽似伻伺伹伸佔何佖佗佘佲佱佰侌", "仪伆伅伄伞伟传伡似伻伺伹伸佔何佖佗佲佱佰侌", "仩仪伅伄伃伝伞伟传伻伺伹伸伷体佔何佖佱佰佯例侌侧", "伄伃伝伞伟伺伹伸伷体佔何佰佯例", "伜伝伞伹伸伷伶佒体佔佯佮侊", "伸伷伶佒体佮", "佑佒佭")
            if k < 318:
                if k < 317:
                    return ("", "", "似", "伡伽似伻佗", "伡伽似伻佗", "伆传伡伢伾伽似伻伺佖佗佘佲", "伆传伡伢伾伽似伻伺佖佗佘佲", "仫伇伆伅伟传伡伢伽似伻伺伹何佖佗佘佳佲佱侍", "仫伆伅伟传伡似伻伺伹何佖佗佲佱侍", "仪伅伄伞伟传伻伺伹伸佔何佖佱佰侌", "伄伞伟伺伹伸佔何佰", "伝伞伹伸伷体佔佯", "伸伷体", "佒")
                return ("", "", "伽", "伢伾伽似佘", "伢伾伽似佘", "伇伡伢伣伿伾伽似伻佗佘余佳", "伇伡伢伣伾伽似伻佗佘余佳", "们伇伆传伡伢伽似伻伺佖佗佘佳佲侎", "伆传伡似伻伺佖佗佲", "伅伟传伻伺伹何佖佱", "伟伺伹何", "伞伹伸佔", "伸", "")
            if k < 319:
                return ("", "", "伾", "伣伿伾伽余", "伣伿伾伽余", "伈伢伣伤伿伾伽似佘余佚佴", "伈伢伣伾伽似佘余佴", "伇伡伢伽似伻佗佘佳", "伡似伻佗", "传伻伺佖", "伺", "伹")
            if k < 320:
                return ("", "", "伿", "伤佀伿伾佚", "伤佀伿伾佚", "伉伣伤伿伾伽余佚併", "伣伾伽余", "伢伽似佘", "似", "伻")
            return ("", "", "佀", "伥佁佀伿佛", "伥佀伿佛", "伤伿伾佚", "伾", "伽")
        if k < 342:
            if k < 332:
                if k < 327:
                    if k < 325:
                        if k < 322:
                            return ("", "", "佁", "伦佀佁作", "佀", "伿")
                        return ("", "", "佂", "佁")
                    if k < 326:
                        return ("", "", "佅", "但")
                    return ("", "", "但", "伫但佇佡", "佇", "佈")
                if k < 329:
                    if k < 328:
                        return ("", "", "佇", "伬佈佇但佢", "伬佈佇佢", "伭佉佈佣", "佉", "佊")
                    return ("", "", "佈", "伭佇佈佉佣", "伭佇佈佉佣", "伒伮伭佈佉佊佤佣佾", "伮佉佊佤", "伯佊佋佥", "佋", "佌")
                if k < 330:
                    return ("", "", "佉", "伮佈佉佊佤", "伮佈佉佊佤", "伓伯伮伭佈佉佊佋佥佤佣使", "伓伯伮佉佊佋佥佤使", "伔估伯佊佋佌佦佥侀", "估佋佌佦", "伱佌位佧", "位", "低")
                if k < 331:
                    return ("", "", "佊", "伯佉佊佋佥", "伯佉佊佋佥", "伔估伯伮佈佉佊佋佌佦佥佤侀", "伔估伯伮佉佊佋佌佦佥佤侀", "仹伔伕伱估伯佊佋佌位佧佦佥侀侁供", "伕伱估佋佌位佧佦侁", "伖伲伱佌位低佨佧侂", "伲位低佨", "伳低住佩", "住", "佐")
                return ("", "", "佋", "估佊佋佌佦", "估佊佋佌佦", "伕伱估伯佉佊佋佌位佧佦佥侁", "伕伱估伯佉佊佋佌位佧佦佥侁", "仺伔伕伖伲伱估伯佊佋佌位低佨佧佦佥侀侁侂侜", "仺伕伖伲伱估佋佌位低佨佧佦侁侂侜", "任伖众伳伲伱佌位低住佩佨佧侂侃依", "众伳伲位低住佩佨侃", "优伴伳低住佐佪佩侄", "伴住佐佪", "佐佑佫")
            if k < 337:
                if k < 334:
                    if k < 333:
                        return ("", "", "佌", "伱佋佌位佧", "伱佋佌位佧", "伖伲伱估佊佋佌位低佨佧佦侂", "伖伲伱估佊佋佌位低佨佧佦侂", "任伕伖众伳伲伱估伯佊佋佌位低住佩佨佧佦佥侁侂侃依", "任伕伖众伳伲伱估佋佌位低住佩佨佧佦侁侂侃依", "仠仼任伖众优伴伳伲伱佌位低住佐佪佩佨佧侂侃侄侞依侸", "仼众优伴伳伲位低住佐佪佩佨侃侄侞", "优伙伵伴伳低住佐佑佫佪佩侄侅侟", "伵伴住佐佑佫佪侅", "佐佑佒佬佫來")
                    return ("", "", "位", "伲佌位低佨", "伲佌位低佨", "众伳伲伱佋佌位低住佩佨佧侃", "众伳伲伱佋佌位低住佩佨佧侃", "仼伖众优伴伳伲伱估佊佋佌位低住佐佪佩佨佧佦侂侃侄侞", "仼伖众优伴伳伲伱估佋佌位低住佐佪佩佨佧佦侂侃侄侞", "仡份仼任伖众优伙伵伴伳伲伱佌位低住佐佑佫佪佩佨佧侂侃侄侅侟侞依侹", "份仼众优伙伵伴伳伲位低住佐佑佫佪佩佨侃侄侅侟侞侹", "优伙会伶伵伴伳低住佐佑佒佬佫佪佩侄侅來侠侟侺", "伶伵伴住佐佑佒佬佫佪侅來侠", "佐佑佒佭佬佫來侇")
                if k < 335:
                    return ("", "", "低", "伳位低住佩", "伳位低住佩", "优伴伳伲佌位低住佐佪佩佨侄", "优伴伳伲佌位低住佐佪佩佨侄", "份众优伙伵伴伳伲伱佋佌位低住佐佑佫佪佩佨佧侃侄侅侟", "份众优伙伵伴伳伲伱佋佌位低住佐佑佫佪佩佨佧侃侄侅侟", "仢仾份仼伖众优伙会伶伵伴伳伲伱佌位低住佐佑佒佬佫佪佩佨佧侂侃侄侅來侠侟侞侺", "仾份仼众优伙会伶伵伴伳伲位低住佐佑佒佬佫佪佩佨侃侄侅來侠侟侞侺", "优伙会伛伷伶伵伴伳低住佐佑佒体佭佬佫佪佩侄侅來侇価侠侟侺侻", "伷伶伵伴住佐佑佒体佭佬佫佪侅來侇価侠", "佐佑佒佭佬佫來侇侈")
                if k < 336:
                    return ("", "", "住", "伴低住佐佪", "伴低住佐佪", "伙伵伴伳位低住佐佑佫佪佩侅", "伙伵伴伳位低住佐佑佫佪佩侅", "仾优伙会伶伵伴伳伲佌位低住佐佑佒佬佫佪佩佨侄侅來侠", "仾优伙会伶伵伴伳伲佌位低住佐佑佒佬佫佪佩佨侄侅來侠", "代仿仾份众优伙会伛伷伶伵伴伳伲伱佌位低住佐佑佒体佭佬佫佪佩佨佧侃侄侅來侇価侠侟侻", "仿仾份众优伙会伛伷伶伵伴伳伲位低住佐佑佒体佭佬佫佪佩佨侃侄侅來侇価侠侟侻", "优伙会伛伜伸伷伶伵伴伳低住佐佑佒体佔佮佭佬佫佪佩侄侅來侇侈侢価侠侟侺侻侼", "伸伷伶伵伴住佐佑佒体佮佭佬佫佪侅來侇侈侢価侠", "佐佑佒佭佬佫來侇侈")
                return ("", "", "佐", "伵住佐佑佫", "伵住佐佑佫", "会伶伵伴低住佐佑佒佬佫佪來", "会伶伵伴低住佐佑佒佬佫佪來", "仿伙会伛伷伶伵伴伳位低住佐佑佒体佭佬佫佪佩侅來侇価", "仿伙会伛伷伶伵伴伳位低住佐佑佒体佭佬佫佪佩侅來侇価", "令伀仿仾优伙会伛伜伸伷伶伵伴伳伲佌位低住佐佑佒体佔佮佭佬佫佪佩佨侄侅來侇侈侢価侠侼", "伀仿仾优伙会伛伜伸伷伶伵伴伳伲位低住佐佑佒体佔佮佭佬佫佪佩佨侄侅來侇侈侢価侠侼", "优伙会伛伜伝伹伸伷伶伵伴伳低住佐佑佒体佔佯佮佭佬佫佪佩侄侅來侇侈侉侣侢価侠侟侻侼侽", "伸伷伶伵伴住佐佑佒体佮佭佬佫佪侅來侇侈侉侣侢価侠", "佐佑佒佭佬佫來侇侈")
            if k < 339:
                if k < 338:
                    return ("", "", "佑", "佐伶佑佬佒", "佐伶佑佬佒", "住佫佐伵伛伶佑佬侇佭佒伷体", "住佫佐伵伛伶佑佬侇佭佒伷体", "低伴住佪來佫佐伵会伀伛伶佑佬侇侢侈佭佒伷伜伸体佮佔", "低伴住佪來佫佐伵会伀伛伶佑佬侇侢侈佭佒伷伜伸体佮佔", "位佩低伳伙伴住佪侅価來佫佐伵会仿以伀伛伶佑佬侇侢侽侣侈佭佒伷伜企伝伸体佮侉佯佔伹何", "位佩低伳伙伴住佪侅価來佫佐伵会仿伀伛伶佑佬侇侢侽侣侈佭佒伷伜企伝伸体佮侉佯佔伹何", "侄佩低伳优伙伴住佪侅侠侼価來佫佐伵会伛伶佑佬侇侢侽侾侣侈佭佒伷伜伝伸体佮侉侤侊佯佔伹伞", "伴住佪侅侠価來佫佐伵伶佑佬侇侢侣侈佭佒伷伸体佮侉侤", "來佫佐佑佬侇侈佭佒")
                return ("", "", "佒", "伷佑佒体佭", "伷佑佒体佭", "伜伸伷伶佐佑佒体佔佮佭佬侈", "伜伸伷伶佐佑佒体佔佮佭佬侈", "企伛伜伝伹伸伷伶伵住佐佑佒体佔何佯佮佭佬佫侇侈侉侣", "企伛伜伝伹伸伷伶伵住佐佑佒体佔何佯佮佭佬佫侇侈侉侣", "仦伂企伀会伛伜伝伞伺伹伸伷伶伵伴低住佐佑佒体佔何佖佰佯佮佭佬佫佪來侇侈侉侊侤侣侢侾", "伂企伀会伛伜伝伞伺伹伸伷伶伵伴低住佐佑佒体佔何佰佯佮佭佬佫佪來侇侈侉侊侤侣侢侾", "伙会伛伜伝伞伹伸伷伶伵伴伳低住佐佑佒体佔佯佮佭佬佫佪佩侅來侇侈侉侊侥侤侣侢価侽侾便", "伸伷伶伵伴住佐佑佒体佮佭佬佫佪侅來侇侈侉侤侣侢価", "佐佑佒佭佬佫來侇侈")
            if k < 340:
                return ("", "", "体", "伸佒体佔佮", "伸佒体佔佮", "伝伹伸伷佑佒体佔何佯佮佭侉", "伝伹伸伷佑佒体佔何佯佮佭侉", "伂伜伝伞伺伹伸伷伶佐佑佒体佔何佖佰佯佮佭佬侈侉侊侤", "伂伜伝伞伺伹伸伷伶佐佑佒体佔何佖佰佯佮佭佬侈侉侊侤", "仧伃伂企伛伜伝伞伟伻伺伹伸伷伶伵住佐佑佒体佔何佖佱佰佯佮佭佬佫侇侈侉侊例侥侤侣便", "伃伂企伛伜伝伞伟伺伹伸伷伶伵住佐佑佒体佔何佰佯佮佭佬佫侇侈侉侊例侥侤侣便", "会伛伜伝伞伹伸伷伶伵伴低住佐佑佒体佔佯佮佭佬佫佪來侇侈侉侊侥侤侣侢侾便俀", "伸伷伶伵伴住佐佑佒体佮佭佬佫佪來侇侈侉侤侣侢", "佐佑佒佭佬佫來侇侈")
            if k < 341:
                return ("", "", "佔", "伹体佔何佯", "伹体佔何佯", "伞伺伹伸佒体佔何佖佰佯佮侊", "伞伺伹伸佒体佔何佖佰佯佮侊", "伃伝伞伟伻伺伹伸伷佑佒体佔何佖佗佱佰佯佮佭侉侊例侥", "伃伝伞伟伻伺伹伸伷佑佒体佔何佖佗佱佰佯佮佭侉侊例侥", "仨伄伃伂伜伝伞伟传伻伺伹伸伷伶佐佑佒体佔何佖佱佰佯佮佭佬侈侉侊例侌侦侥侤俀", "伄伃伂伜伝伞伟伺伹伸伷伶佐佑佒体佔何佰佯佮佭佬侈侉侊例侦侥侤俀", "伛伜伝伞伹伸伷伶伵住佐佑佒体佔佯佮佭佬佫侇侈侉侊侥侤侣便俀", "伸伷伶伵住佐佑佒体佮佭佬佫侇侈侉侤侣", "佐佑佒佭佬佫來侇侈")
            return ("", "", "何", "伺佔何佖佰", "伺佔何佖佰", "伟伻伺伹体佔何佖佗佱佰佯例", "伟伻伺伹体佔何佖佗佱佰佯例", "伄伞伟传似伻伺伹伸佒体佔何佖佗佘佲佱佰佯佮侊例侌侦", "伄伞伟传似伻伺伹伸佒体佔何佖佗佲佱佰佯佮侊例侌侦", "仩伅伄伃伝伞伟传伻伺伹伸伷佑佒体佔何佖佱佰佯佮佭侉侊例侌侧侦侥俁", "伄伃伝伞伟伺伹伸伷佑佒体佔何佰佯佮佭侉侊例侦侥俁", "伜伝伞伹伸伷伶佐佑佒体佔佯佮佭佬侈侉侊侥侤俀", "伸伷伶佐佑佒体佮佭佬侈侉侤", "佐佑佒佭佬佫侇侈")
        if k < 354:
            if k < 347:
                if k < 344:
                    if k < 343:
                        return ("", "", "佖", "伻何佖佗佱", "伻何佖佗佱", "传似伻伺佔何佖佗佘佲佱佰侌", "传似伻伺佔何佖佗佘佲佱佰侌", "伅伟传伡伽似伻伺伹体佔何佖佗佘佳佲佱佰佯例侌侍侧", "伅伟传伡似伻伺伹体佔何佖佗佲佱佰佯例侌侍侧", "仪伅伄伞伟传伻伺伹伸佒体佔何佖佱佰佯佮侊例侌侧侦係", "伄伞伟伺伹伸佒体佔何佰佯佮侊例侦", "伝伞伹伸伷佑佒体佔佯佮佭侉侊侥", "伸伷佑佒体佮佭侉", "佐佑佒佭佬侈")
                    return ("", "", "佗", "似佖佗佘佲", "似佖佗佘佲", "伡伽似伻何佖佗佘余佳佲佱侍", "伡伽似伻何佖佗佘余佳佲佱侍", "伆传伡伢伽似伻伺佔何佖佗佘佳佲佱佰侌侍侎侨", "伆传伡似伻伺佔何佖佗佲佱佰侌侍侨", "伅伟传伻伺伹体佔何佖佱佰佯例侌侧", "伟伺伹体佔何佰佯例", "伞伹伸佒体佔佯佮侊", "伸佒体佮", "佑佒佭")
                if k < 345:
                    return ("", "", "佘", "伽佗佘余佳", "伽佗佘余佳", "伢伾伽似佖佗佘余佚佴佳佲侎", "伢伾伽似佖佗佘余佴佳佲侎", "伇伡伢伽似伻何佖佗佘佳佲佱侍侎侩", "伡似伻何佖佗佲佱侍", "传伻伺佔何佖佱佰侌", "伺佔何佰", "伹体佔佯", "体", "佒")
                if k < 346:
                    return ("", "", "余", "伾佘余佚佴", "伾佘余佚佴", "伣伿伾伽佗佘余佚併佴佳侏", "伣伾伽佗佘余佴佳侏", "伢伽似佖佗佘佳佲侎", "似佖佗佲", "伻何佖佱", "何", "佔")
                return ("", "", "佚", "伿余佚佛併", "伿余佚佛併", "伤伿伾佘余佚併佴侐", "伾佘余佴", "伽佗佘佳", "佗", "佖")
            if k < 349:
                if k < 348:
                    return ("", "", "佛", "佀作佛佚佶", "佀佛佚佶", "伿佚余併", "余", "佘")
                return ("", "", "作", "佁佛作佷", "佛", "佚")
            if k < 352:
                return ("", "", "佝", "作")
            if k < 353:
                return ("", "", "你", "佡")
            return ("", "", "佡", "但佡佢佼", "佢", "佣")
        if k < 359:
            if k < 356:
                if k < 355:
                    return ("", "", "佢", "佇佣佢佡佽", "佇佣佢佽", "佈佤佣佾", "佤", "佥")
                return ("", "", "佣", "佈佢佣佤佾", "佈佢佣佤佾", "伭佉佈佣佤佥使佾侙", "佉佤佥使", "佊佥佦侀", "佦", "佧")
            if k < 357:
                return ("", "", "佤", "佉佣佤佥使", "佉佣佤佥使", "伮佊佉佈佣佤佥佦侀使佾侚", "伮佊佉佤佥佦侀使侚", "伯佋佊佥佦佧侁侀供", "佋佦佧侁", "佌佧佨侂", "佨", "佩")
            if k < 358:
                return ("", "", "佥", "佊佤佥佦侀", "佊佤佥佦侀", "伯佋佊佉佣佤佥佦佧侁侀使供", "伯佋佊佉佤佥佦佧侁侀使供", "伔伯估佌佋佊佥佦佧佨侂侁侀供侜侶", "估佌佋佦佧佨侂侁侜", "伱位佌佧佨佩侃侂依", "位佨佩侃", "低佩佪侄", "佪", "佫")
            return ("", "", "佦", "佋佥佦佧侁", "佋佥佦佧侁", "估佌佋佊佤佥佦佧佨侂侁侀侜", "估佌佋佊佤佥佦佧佨侂侁侀侜", "伕伯估伱位佌佋佊佥佦佧佨佩侃侂侁侀供侜依侷", "伕估伱位佌佋佦佧佨佩侃侂侁侜依侷", "伖伱伲低位佌佧佨佩佪侄侃侂依侞侸", "伲低位佨佩佪侄侃侞", "伳住低佩佪佫侅侄侟", "住佪佫侅", "佐佫佬來")
        if k < 361:
            if k < 360:
                return ("", "", "佧", "佌佦佧佨侂", "佌佦佧佨侂", "伱位佌佋佥佦佧佨佩侃侂侁依", "伱位佌佋佥佦佧佨佩侃侂侁依", "伖估伱伲低位佌佋佊佥佦佧佨佩佪侄侃侂侁侀侜依侞侸", "伖估伱伲低位佌佋佦佧佨佩佪侄侃侂侁侜依侞侸", "任众伖伱伲伳住低位佌佧佨佩佪佫侅侄侃侂依侞侟侹侸俓", "众伲伳住低位佨佩佪佫侅侄侃侞侟侹", "优伳伴佐住低佩佪佫佬來侅侄侟侠侺", "伴佐住佪佫佬來侅侠", "佑佐佫佬佭侇來")
            return ("", "", "佨", "位佧佨佩侃", "位佧佨佩侃", "伲低位佌佦佧佨佩佪侄侃侂侞", "伲低位佌佦佧佨佩佪侄侃侂侞", "众伱伲伳住低位佌佋佥佦佧佨佩佪佫侅侄侃侂侁依侞侟侹", "众伱伲伳住低位佌佋佦佧佨佩佪佫侅侄侃侂侁依侞侟侹", "仼优众伖伱伲伳伴佐住低位佌佧佨佩佪佫佬來侅侄侃侂依侞侟侠侺侹侸俔", "仼优众伲伳伴佐住低位佨佩佪佫佬來侅侄侃侞侟侠侺侹俔", "伙优伳伴伵佑佐住低佩佪佫佬佭侇來侅侄侟侠価侻侺", "伴伵佑佐住佪佫佬佭侇來侅侠価", "佒佑佐佫佬佭侈侇來")
        if k < 362:
            return ("", "", "佩", "低佨佩佪侄", "低佨佩佪侄", "伳住低位佧佨佩佪佫侅侄侃侟", "伳住低位佧佨佩佪佫侅侄侃侟", "优伲伳伴佐住低位佌佦佧佨佩佪佫佬來侅侄侃侂侞侟侠侺", "优伲伳伴佐住低位佌佦佧佨佩佪佫佬來侅侄侃侂侞侟侠侺", "份伙优众伱伲伳伴伵佑佐住低位佌佧佨佩佪佫佬佭侇來侅侄侃侂依侞侟侠価侻侺侹俕", "份伙优众伲伳伴伵佑佐住低位佨佩佪佫佬佭侇來侅侄侃侞侟侠価侻侺侹俕", "会伙优伳伴伵伶佒佑佐住低佩佪佫佬佭佮侈侇來侅侄侟侠価侢侼侻侺", "伴伵伶佒佑佐住佪佫佬佭佮侈侇來侅侠価侢", "佒佑佐佫佬佭侈侇來")
        if k < 363:
            return ("", "", "佪", "住佩佪佫侅", "住佩佪佫侅", "伴佐住低佨佩佪佫佬來侅侄侠", "伴佐住低佨佩佪佫佬來侅侄侠", "伙伳伴伵佑佐住低位佧佨佩佪佫佬佭侇來侅侄侃侟侠価侻", "伙伳伴伵佑佐住低位佧佨佩佪佫佬佭侇來侅侄侃侟侠価侻", "仾会伙优伲伳伴伵伶佒佑佐住低位佌佧佨佩佪佫佬佭佮侈侇來侅侄侃侂侞侟侠価侢侼侻侺俖", "仾会伙优伲伳伴伵伶佒佑佐住低位佨佩佪佫佬佭佮侈侇來侅侄侃侞侟侠価侢侼侻侺俖", "伛会伙优伳伴伵伶伷体佒佑佐住低佩佪佫佬佭佮佯侉侈侇來侅侄侟侠価侢侣侽侼侻侺", "伴伵伶伷体佒佑佐住佪佫佬佭佮侉侈侇來侅侠価侢侣", "佒佑佐佫佬佭侈侇來")
        return ("", "", "佫", "佐佪佫佬來", "佐佪佫佬來", "伵佑佐住佩佪佫佬佭侇來侅価", "伵佑佐住佩佪佫佬佭侇來侅価", "会伴伵伶佒佑佐住低佨佩佪佫佬佭佮侈侇來侅侄侠価侢侼", "会伴伵伶佒佑佐住低佨佩佪佫佬佭佮侈侇來侅侄侠価侢侼", "仿伛会伙伳伴伵伶伷体佒佑佐住低位佧佨佩佪佫佬佭佮佯侉侈侇來侅侄侃侟侠価侢侣侽侼侻俗", "仿伛会伙伳伴伵伶伷体佒佑佐住低位佨佩佪佫佬佭佮佯侉侈侇來侅侄侃侟侠価侢侣侽侼侻俗", "伜伛会伙优伳伴伵伶伷伸佔体佒佑佐住低佩佪佫佬佭佮佯侊侉侈侇來侅侄侟侠価侢侣侤侾侽侼侻侺", "伴伵伶伷伸体佒佑佐住佪佫佬佭佮侉侈侇來侅侠価侢侣侤", "佒佑佐佫佬佭侈侇來")
    if k < 532:
        if k < 448:
            if k < 407:
                if k < 385:
                    if k < 373:
                        if k < 368:
                            if k < 366:
                                if k < 365:
                                    return ("", "", "佬", "佑佫佬佭侇", "佑佫佬佭侇", "伶佒佑佐佪佫佬佭佮侈侇來侢", "伶佒佑佐佪佫佬佭佮侈侇來侢", "伛伵伶伷体佒佑佐住佩佪佫佬佭佮佯侉侈侇來侅価侢侣侽", "伛伵伶伷体佒佑佐住佩佪佫佬佭佮佯侉侈侇來侅価侢侣侽", "伀伜伛会伴伵伶伷伸佔体佒佑佐住低佨佩佪佫佬佭佮佯佰侊侉侈侇來侅侄侠価侢侣侤侾侽侼俘", "伀伜伛会伴伵伶伷伸佔体佒佑佐住低佨佩佪佫佬佭佮佯佰侊侉侈侇來侅侄侠価侢侣侤侾侽侼俘", "伝伜伛会伙伳伴伵伶伷伸伹佔体佒佑佐住低佩佪佫佬佭佮佯侊侉侈侇來侅侄侟侠価侢侣侤侥便侾侽侼侻", "伴伵伶伷伸体佒佑佐住佪佫佬佭佮侉侈侇來侅侠価侢侣侤", "佒佑佐佫佬佭侈侇來")
                                return ("", "", "佭", "佒佬佭佮侈", "佒佬佭佮侈", "伷体佒佑佫佬佭佮佯侉侈侇侣", "伷体佒佑佫佬佭佮佯侉侈侇侣", "伜伶伷伸佔体佒佑佐佪佫佬佭佮佯佰侊侉侈侇來侢侣侤侾", "伜伶伷伸佔体佒佑佐佪佫佬佭佮佯佰侊侉侈侇來侢侣侤侾", "企伝伜伛伵伶伷伸伹何佔体佒佑佐住佩佪佫佬佭佮佯佰佱例侊侉侈侇來侅価侢侣侤侥便侾侽俙", "企伝伜伛伵伶伷伸伹何佔体佒佑佐住佩佪佫佬佭佮佯佰例侊侉侈侇來侅価侢侣侤侥便侾侽俙", "伞伝伜伛会伴伵伶伷伸伹佔体佒佑佐住低佩佪佫佬佭佮佯侊侉侈侇來侅侄侠価侢侣侤侥俀便侾侽侼", "伴伵伶伷伸体佒佑佐住佪佫佬佭佮侉侈侇來侅侠価侢侣侤", "佒佑佐佫佬佭侈侇來")
                            if k < 367:
                                return ("", "", "佮", "体佭佮佯侉", "体佭佮佯侉", "伸佔体佒佬佭佮佯佰侊侉侈侤", "伸佔体佒佬佭佮佯佰侊侉侈侤", "伝伷伸伹何佔体佒佑佫佬佭佮佯佰佱例侊侉侈侇侣侤侥便", "伝伷伸伹何佔体佒佑佫佬佭佮佯佰佱例侊侉侈侇侣侤侥便", "伂伞伝伜伶伷伸伹伺佖何佔体佒佑佐佪佫佬佭佮佯佰佱侌例侊侉侈侇來侢侣侤侥侦俀便侾俚", "伂伞伝伜伶伷伸伹伺何佔体佒佑佐佪佫佬佭佮佯佰例侊侉侈侇來侢侣侤侥侦俀便侾俚", "伞伝伜伛伵伶伷伸伹佔体佒佑佐住佩佪佫佬佭佮佯侊侉侈侇來侅価侢侣侤侥俀便侾侽", "伵伶伷伸体佒佑佐住佪佫佬佭佮侉侈侇來侅価侢侣侤", "佒佑佐佫佬佭侈侇來")
                            return ("", "", "佯", "佔佮佯佰侊", "佔佮佯佰侊", "伹何佔体佭佮佯佰佱例侊侉侥", "伹何佔体佭佮佯佰佱例侊侉侥", "伞伸伹伺佖何佔体佒佬佭佮佯佰佱佲侌例侊侉侈侤侥侦俀", "伞伸伹伺佖何佔体佒佬佭佮佯佰佱佲侌例侊侉侈侤侥侦俀", "伃伟伞伝伷伸伹伺伻佖何佔体佒佑佫佬佭佮佯佰佱侌例侊侉侈侇侣侤侥侦侧俁俀便俛", "伃伟伞伝伷伸伹伺何佔体佒佑佫佬佭佮佯佰例侊侉侈侇侣侤侥侦俁俀便俛", "伞伝伜伶伷伸伹佔体佒佑佐佪佫佬佭佮佯侊侉侈侇來侢侣侤侥俀便侾", "伶伷伸体佒佑佐佪佫佬佭佮侉侈侇來侢侣侤", "佒佑佐佫佬佭侈侇來")
                        if k < 370:
                            if k < 369:
                                return ("", "", "佰", "何佯佰佱例", "何佯佰佱例", "伺佖何佔佮佯佰佱佲侌例侊侦", "伺佖何佔佮佯佰佱佲侌例侊侦", "伟伹伺伻佗佖何佔体佭佮佯佰佱佲佳侍侌例侊侉侥侦侧俁", "伟伹伺伻佗佖何佔体佭佮佯佰佱佲侍侌例侊侉侥侦侧俁", "伄传伟伞伸伹伺伻佖何佔体佒佬佭佮佯佰佱侌例侊侉侈侤侥侦侧係俁俀俜", "伄伟伞伸伹伺何佔体佒佬佭佮佯佰例侊侉侈侤侥侦俁俀俜", "伞伝伷伸伹佔体佒佑佫佬佭佮佯侊侉侈侇侣侤侥俀便", "伷伸体佒佑佫佬佭佮侉侈侇侣侤", "佒佑佐佫佬佭侈侇來")
                            return ("", "", "佱", "佖佰佱佲侌", "佖佰佱佲侌", "伻佗佖何佯佰佱佲佳侍侌例侧", "伻佗佖何佯佰佱佲佳侍侌例侧", "传伺伻似佘佗佖何佔佮佯佰佱佲佳侎侍侌例侊侦侧侨係", "传伺伻似佗佖何佔佮佯佰佱佲侍侌例侊侦侧侨係", "伅传伟伹伺伻佖何佔体佭佮佯佰佱侌例侊侉侥侦侧係俁保", "伟伹伺何佔体佭佮佯佰例侊侉侥侦俁", "伞伸伹佔体佒佬佭佮佯侊侉侈侤侥俀", "伸体佒佬佭佮侉侈侤", "佒佑佫佬佭侈侇")
                        if k < 371:
                            return ("", "", "佲", "佗佱佲佳侍", "佗佱佲佳侍", "似佘佗佖佰佱佲佳佴侎侍侌侨", "似佘佗佖佰佱佲佳佴侎侍侌侨", "伡伻似伽佘佗佖何佯佰佱佲佳侎侍侌例侧侨侩促", "伡伻似佗佖何佯佰佱佲侍侌例侧侨促", "传伺伻佖何佔佮佯佰佱侌例侊侦侧係", "伺何佔佮佯佰例侊侦", "伹佔体佭佮佯侊侉侥", "体佭佮侉", "佒佬佭侈")
                        if k < 372:
                            return ("", "", "佳", "佘佲佳佴侎", "佘佲佳佴侎", "伽余佘佗佱佲佳佴併侏侎侍侩", "伽余佘佗佱佲佳佴侏侎侍侩", "伢似伽佘佗佖佰佱佲佳侎侍侌侨侩俄", "似佗佖佰佱佲侍侌侨", "伻佖何佯佰佱侌例侧", "何佯佰例", "佔佮佯侊", "佮", "佭")
                        return ("", "", "佴", "余佳佴併侏", "余佳佴併侏", "伾佚余佘佲佳佴併侐侏侎侪", "伾余佘佲佳佴侏侎侪", "伽佘佗佱佲佳侎侍侩", "佗佱佲侍", "佖佰佱侌", "佰", "佯")
                    if k < 380:
                        if k < 375:
                            if k < 374:
                                return ("", "", "併", "佚佴併佶侐", "佚佴併佶侐", "伿佚余佳佴併侐侏侫", "余佳佴侏", "佘佲佳侎", "佲", "佱")
                            return ("", "", "佶", "佛佷佶併侑", "佛佶併侑", "佚併佴侐", "佴", "佳")
                        if k < 376:
                            return ("", "", "佷", "作佶佷侒", "佶", "併")
                        if k < 379:
                            return ("", "", "佸", "佷")
                        return ("", "", "佻", "佼")
                    if k < 382:
                        if k < 381:
                            return ("", "", "佼", "佡佼佽侗", "佽", "佾")
                        return ("", "", "佽", "佢佾佽佼侘", "佢佾佽侘", "佣使佾侙", "使", "侀")
                    if k < 383:
                        return ("", "", "佾", "佣佽佾使侙", "佣佽佾使侙", "佈佤佣佾使侀侚侙侴", "佤使侀侚", "佥侀侁供", "侁", "侂")
                    if k < 384:
                        return ("", "", "使", "佤佾使侀侚", "佤佾使侀侚", "佉佥佤佣佾使侀侁供侚侙侵", "佉佥佤使侀侁供侚侵", "佊佦佥侀侁侂侜供侶", "佦侁侂侜", "佧侂侃依", "侃", "侄")
                    return ("", "", "侀", "佥使侀侁供", "佥使侀侁供", "佊佦佥佤佾使侀侁侂侜供侚侶", "佊佦佥佤使侀侁侂侜供侚侶", "伯佊佋佧佦佥侀侁侂侃依侜供侶侷俑", "佋佧佦侁侂侃依侜侷", "佌佨佧侂侃侄侞依侸", "佨侃侄侞", "佩侄侅侟", "侅", "來")
                if k < 395:
                    if k < 390:
                        if k < 387:
                            if k < 386:
                                return ("", "", "侁", "佦侀侁侂侜", "佦侀侁侂侜", "佋佧佦佥使侀侁侂侃依侜供侷", "佋佧佦佥使侀侁侂侃依侜供侷", "估佊佋佌佨佧佦佥侀侁侂侃侄侞依侜供侶侷侸俒", "估佋佌佨佧佦侁侂侃侄侞依侜侷侸俒", "伱佌位佩佨佧侂侃侄侅侟侞依侸侹俓", "位佩佨侃侄侅侟侞侹", "低佪佩侄侅來侠侟侺", "佪侅來侠", "佫來侇")
                            return ("", "", "侂", "佧侁侂侃依", "佧侁侂侃依", "佌佨佧佦侀侁侂侃侄侞依侜侸", "佌佨佧佦侀侁侂侃侄侞依侜侸", "伱佋佌位佩佨佧佦佥侀侁侂侃侄侅侟侞依侜供侷侸侹俓", "伱佋佌位佩佨佧佦侁侂侃侄侅侟侞依侜侷侸侹俓", "伖伲伱佌位低佪佩佨佧侂侃侄侅來侠侟侞依侸侹侺俔俓修", "伲位低佪佩佨侃侄侅來侠侟侞侹侺俔", "伳低住佫佪佩侄侅來侇価侠侟侺侻", "住佫佪侅來侇価侠", "佐佬佫來侇侈")
                        if k < 388:
                            return ("", "", "侃", "佨侂侃侄侞", "佨侂侃侄侞", "位佩佨佧侁侂侃侄侅侟侞依侹", "位佩佨佧侁侂侃侄侅侟侞依侹", "伲佌位低佪佩佨佧佦侀侁侂侃侄侅來侠侟侞依侜侸侹侺俔", "伲佌位低佪佩佨佧佦侁侂侃侄侅來侠侟侞依侜侸侹侺俔", "众伳伲伱佌位低住佫佪佩佨佧侂侃侄侅來侇価侠侟侞依侸侹侺侻俕俔俓俯", "众伳伲位低住佫佪佩佨侃侄侅來侇価侠侟侞侹侺侻俕俔", "优伴伳低住佐佬佫佪佩侄侅來侇侈侢価侠侟侺侻侼", "伴住佐佬佫佪侅來侇侈侢価侠", "佐佑佭佬佫來侇侈")
                        if k < 389:
                            return ("", "", "侄", "佩侃侄侅侟", "佩侃侄侅侟", "低佪佩佨侂侃侄侅來侠侟侞侺", "低佪佩佨侂侃侄侅來侠侟侞侺", "伳位低住佫佪佩佨佧侁侂侃侄侅來侇価侠侟侞依侹侺侻俕", "伳位低住佫佪佩佨佧侁侂侃侄侅來侇価侠侟侞依侹侺侻俕", "优伴伳伲佌位低住佐佬佫佪佩佨佧侂侃侄侅來侇侈侢価侠侟侞依侸侹侺侻侼俖俕俔俰", "优伴伳伲位低住佐佬佫佪佩佨侃侄侅來侇侈侢価侠侟侞侹侺侻侼俖俕俔", "优伙伵伴伳低住佐佑佭佬佫佪佩侄侅來侇侈侉侣侢価侠侟侺侻侼侽", "伵伴住佐佑佭佬佫佪侅來侇侈侉侣侢価侠", "佐佑佒佭佬佫來侇侈")
                        return ("", "", "侅", "佪侄侅來侠", "佪侄侅來侠", "住佫佪佩侃侄侅來侇価侠侟侻", "住佫佪佩侃侄侅來侇価侠侟侻", "伴低住佐佬佫佪佩佨侂侃侄侅來侇侈侢価侠侟侞侺侻侼俖", "伴低住佐佬佫佪佩佨侂侃侄侅來侇侈侢価侠侟侞侺侻侼俖", "伙伵伴伳位低住佐佑佭佬佫佪佩佨佧侂侃侄侅來侇侈侉侣侢価侠侟侞依侹侺侻侼侽俗俖俕俱", "伙伵伴伳位低住佐佑佭佬佫佪佩佨侃侄侅來侇侈侉侣侢価侠侟侞侹侺侻侼侽俗俖俕", "优伙会伶伵伴伳低住佐佑佒佮佭佬佫佪佩侄侅來侇侈侉侊侤侣侢価侠侟侺侻侼侽侾", "伶伵伴住佐佑佒佮佭佬佫佪侅來侇侈侉侤侣侢価侠", "佐佑佒佭佬佫來侇侈")
                    if k < 392:
                        if k < 391:
                            return ("", "", "來", "佫侅來侇価", "佫侅來侇価", "佐佬佫佪侄侅來侇侈侢価侠侼", "佐佬佫佪侄侅來侇侈侢価侠侼", "伵住佐佑佭佬佫佪佩侃侄侅來侇侈侉侣侢価侠侟侻侼侽俗", "伵住佐佑佭佬佫佪佩侃侄侅來侇侈侉侣侢価侠侟侻侼侽俗", "会伶伵伴低住佐佑佒佮佭佬佫佪佩佨侂侃侄侅來侇侈侉侊侤侣侢価侠侟侞侺侻侼侽侾俘俗俖俲", "会伶伵伴低住佐佑佒佮佭佬佫佪佩佨侃侄侅來侇侈侉侊侤侣侢価侠侟侞侺侻侼侽侾俘俗俖", "伙会伛伷伶伵伴伳低住佐佑佒体佯佮佭佬佫佪佩侄侅來侇侈侉侊侥侤侣侢価侠侟侺侻侼侽侾便", "伷伶伵伴住佐佑佒体佮佭佬佫佪侅來侇侈侉侤侣侢価侠", "佐佑佒佭佬佫來侇侈")
                        return ("", "", "侇", "來佬侇侢侈", "來佬侇侢侈", "侅価來佫佑佬侇侢侽侣侈佭侉", "侅価來佫佑佬侇侢侽侣侈佭侉", "侄佪侅侠侼価來佫佐伶佑佬侇侢侽俘侾侣侈佭佒佮侉侤侊", "侄佪侅侠侼価來佫佐伶佑佬侇侢侽俘侾侣侈佭佒佮侉侤侊", "侃侟侄佩住佪侅侠侻俗侼価來佫佐伵伛伶佑佬侇侢侽俘俳俙侾侣侈佭佒伷体佮侉侤便侥侊佯例", "侃侟侄佩住佪侅侠侻俗侼価來佫佐伵伛伶佑佬侇侢侽俘俙侾侣侈佭佒伷体佮侉侤便侥侊佯例", "侺侟侄佩低伴住佪侅侠侻侼価來佫佐伵会伛伶佑佬侇侢侽侾侣侈佭佒伷伜伸体佮侉侤便俀侥侊佯佔", "伴住佪侅侠価來佫佐伵伶佑佬侇侢侣侈佭佒伷伸体佮侉侤", "來佫佐佑佬侇侈佭佒")
                    if k < 393:
                        return ("", "", "侈", "佭侇侈侉侣", "佭侇侈侉侣", "佒佮佭佬來侇侈侉侊侤侣侢侾", "佒佮佭佬來侇侈侉侊侤侣侢侾", "伷佑佒体佯佮佭佬佫侅來侇侈侉侊例侥侤侣侢価侽侾便俙", "伷佑佒体佯佮佭佬佫侅來侇侈侉侊例侥侤侣侢価侽侾便俙", "伜伸伷伶佐佑佒体佔佰佯佮佭佬佫佪侄侅來侇侈侉侊例侌侦侥侤侣侢価侠侼侽侾便俀俚俙俘俴", "伜伸伷伶佐佑佒体佔佰佯佮佭佬佫佪侄侅來侇侈侉侊例侦侥侤侣侢価侠侼侽侾便俀俚俙俘", "伛伜伝伹伸伷伶伵住佐佑佒体佔佯佮佭佬佫佪佩侄侅來侇侈侉侊侥侤侣侢価侠侟侻侼侽侾便俀", "伸伷伶伵住佐佑佒体佮佭佬佫佪侅來侇侈侉侤侣侢価侠", "佐佑佒佭佬佫來侇侈")
                    if k < 394:
                        return ("", "", "侉", "佮侈侉侊侤", "佮侈侉侊侤", "体佯佮佭侇侈侉侊例侥侤侣便", "体佯佮佭侇侈侉侊例侥侤侣便", "伸佒体佔佰佯佮佭佬來侇侈侉侊例侌侦侥侤侣侢侾便俀俚", "伸佒体佔佰佯佮佭佬來侇侈侉侊例侌侦侥侤侣侢侾便俀俚", "伝伹伸伷佑佒体佔何佱佰佯佮佭佬佫侅來侇侈侉侊例侌侧侦侥侤侣侢価侽侾便俀俁俛俚俙俵", "伝伹伸伷佑佒体佔何佰佯佮佭佬佫侅來侇侈侉侊例侦侥侤侣侢価侽侾便俀俁俛俚俙", "伜伝伞伹伸伷伶佐佑佒体佔佯佮佭佬佫佪侄侅來侇侈侉侊侥侤侣侢価侠侼侽侾便俀", "伸伷伶佐佑佒体佮佭佬佫佪侅來侇侈侉侤侣侢価侠", "佐佑佒佭佬佫來侇侈")
                    return ("", "", "侊", "佯侉侊例侥", "佯侉侊例侥", "佔佰佯佮侈侉侊例侌侦侥侤俀", "佔佰佯佮侈侉侊例侌侦侥侤俀", "伹体佔何佱佰佯佮佭侇侈侉侊例侌侍侧侦侥侤侣便俀俁俛", "伹体佔何佱佰佯佮佭侇侈侉侊例侌侍侧侦侥侤侣便俀俁俛", "伞伺伹伸佒体佔何佖佱佰佯佮佭佬來侇侈侉侊例侌侧侦侥侤侣侢侾便俀俁係俜俛俚俶", "伞伺伹伸佒体佔何佰佯佮佭佬來侇侈侉侊例侦侥侤侣侢侾便俀俁俜俛俚", "伝伞伹伸伷佑佒体佔佯佮佭佬佫侅來侇侈侉侊侥侤侣侢価侽侾便俀", "伸伷佑佒体佮佭佬佫侅來侇侈侉侤侣侢価", "佐佑佒佭佬佫來侇侈")
                if k < 400:
                    if k < 397:
                        if k < 396:
                            return ("", "", "例", "佰侊例侌侦", "佰侊例侌侦", "何佱佰佯侉侊例侌侍侧侦侥俁", "何佱佰佯侉侊例侌侍侧侦侥俁", "伺佔何佖佲佱佰佯佮侈侉侊例侌侍侎侨侧侦侥侤俀俁係俜", "伺佔何佖佲佱佰佯佮侈侉侊例侌侍侨侧侦侥侤俀俁係俜", "伟伻伺伹体佔何佖佱佰佯佮佭侇侈侉侊例侌侧侦侥侤侣便俀俁係保俜俛俷", "伟伺伹体佔何佰佯佮佭侇侈侉侊例侦侥侤侣便俀俁俜俛", "伞伹伸佒体佔佯佮佭佬來侇侈侉侊侥侤侣侢侾便俀", "伸佒体佮佭佬來侇侈侉侤侣侢", "佑佒佭佬佫來侇侈")
                        return ("", "", "侌", "佱例侌侍侧", "佱例侌侍侧", "佖佲佱佰侊例侌侍侎侨侧侦係", "佖佲佱佰侊例侌侍侎侨侧侦係", "伻何佖佗佳佲佱佰佯侉侊例侌侍侎侩侨侧侦侥俁係促保", "伻何佖佗佲佱佰佯侉侊例侌侍侨侧侦侥俁係促保", "传伻伺佔何佖佱佰佯佮侈侉侊例侌侧侦侥侤俀俁係保俜俸", "伺佔何佰佯佮侈侉侊例侦侥侤俀俁俜", "伹体佔佯佮佭侇侈侉侊侥侤侣便俀", "体佮佭侇侈侉侤侣", "佒佭佬來侇侈")
                    if k < 398:
                        return ("", "", "侍", "佲侌侍侎侨", "佲侌侍侎侨", "佗佳佲佱例侌侍侎侏侩侨侧促", "佗佳佲佱例侌侍侎侏侩侨侧促", "似佖佗佘佳佲佱佰侊例侌侍侎侩侨侧侦係促俄俞", "似佖佗佲佱佰侊例侌侍侨侧侦係促俞", "伻何佖佱佰佯侉侊例侌侧侦侥俁係保", "何佰佯侉侊例侦侥俁", "佔佯佮侈侉侊侥侤俀", "佮侈侉侤", "佭侇侈")
                    if k < 399:
                        return ("", "", "侎", "佳侍侎侏侩", "佳侍侎侏侩", "佘佴佳佲侌侍侎侏侐侪侩侨俄", "佘佴佳佲侌侍侎侏侪侩侨俄", "伽佗佘佳佲佱例侌侍侎侩侨侧促俄俟", "佗佲佱例侌侍侨侧促", "佖佱佰侊例侌侧侦係", "佰侊例侦", "佯侉侊侥", "侉", "侈")
                    return ("", "", "侏", "佴侎侏侐侪", "佴侎侏侐侪", "余併佴佳侍侎侏侐侫侪侩俅", "余佴佳侍侎侏侪侩俅", "佘佳佲侌侍侎侩侨俄", "佲侌侍侨", "佱例侌侧", "例", "侊")
                if k < 402:
                    if k < 401:
                        return ("", "", "侐", "併侏侐侑侫", "併侏侐侑侫", "佚併佴侎侏侐侫侪俆", "佴侎侏侪", "佳侍侎侩", "侍", "侌")
                    return ("", "", "侑", "佶侒侑侐侬", "佶侑侐侬", "併侐侏侫", "侏", "侎")
                if k < 403:
                    return ("", "", "侒", "佷侑侒侭", "侑", "侐")
                if k < 406:
                    return ("", "", "侓", "侒")
                return ("", "", "侖", "侗")
            if k < 426:
                if k < 416:
                    if k < 411:
                        if k < 409:
                            if k < 408:
                                return ("", "", "侗", "佼侗侘侲", "侘", "侙")
                            return ("", "", "侘", "佽侙侘侗侳", "佽侙侘侳", "佾侚侙侴", "侚", "供")
                        if k < 410:
                            return ("", "", "侙", "佾侘侙侚侴", "佾侘侙侚侴", "佣使佾侙侚供侵侴俏", "使侚供侵", "侀供侜侶", "侜", "依")
                        return ("", "", "侚", "使供侚侙侵", "使供侚侙侵", "佤佾使侀侜供侚侙侴侵侶俐", "佤使侀侜供侚侵侶俐", "佥侀侁依侜供侶侷俑", "侁依侜侷", "侂侞依侸", "侞", "侟")
                    if k < 413:
                        if k < 412:
                            return ("", "", "供", "侀侜供侚侶", "侀侜供侚侶", "佥使侀侁依侜供侚侙侵侶侷俑", "佥使侀侁依侜供侚侵侶侷俑", "佊佦佥侀侁侂侞依侜供侶侷侸俒俑俬", "佦侁侂侞依侜侷侸俒", "佧侂侃侟侞依侸侹俓", "侃侟侞侹", "侄侠侟侺", "侠", "")
                        return ("", "", "侜", "侁依侜供侷", "侁依侜供侷", "佦侀侁侂侞依侜供侚侶侷侸俒", "佦侀侁侂侞依侜供侚侶侷侸俒", "佋佧佦佥侀侁侂侃侟侞依侜供侶侷侸侹俓俒俑俭", "佋佧佦侁侂侃侟侞依侜侷侸侹俓俒俭", "佌佨佧侂侃侄侠侟侞依侸侹侺俔俓修", "佨侃侄侠侟侞侹侺俔", "佩侄侅価侠侟侺侻", "侅価侠", "來")
                    if k < 414:
                        return ("", "", "依", "侂侞依侜侸", "侂侞依侜侸", "佧侁侂侃侟侞依侜供侷侸侹俓", "佧侁侂侃侟侞依侜供侷侸侹俓", "佌佨佧佦侀侁侂侃侄侠侟侞依侜供侶侷侸侹侺俔俓俒修", "佌佨佧佦侁侂侃侄侠侟侞依侜侷侸侹侺俔俓俒修", "伱佌位佩佨佧侂侃侄侅価侠侟侞依侸侹侺侻俕俔俓修俯", "位佩佨侃侄侅価侠侟侞侹侺侻俕俔", "低佪佩侄侅來侢価侠侟侺侻侼", "佪侅來侢価侠", "佫來侇")
                    if k < 415:
                        return ("", "", "侞", "侃侟侞依侹", "侃侟侞依侹", "佨侂侃侄侠侟侞依侜侸侹侺俔", "佨侂侃侄侠侟侞依侜侸侹侺俔", "位佩佨佧侁侂侃侄侅価侠侟侞依侜供侷侸侹侺侻俕俔俓俯", "位佩佨佧侁侂侃侄侅価侠侟侞依侜侷侸侹侺侻俕俔俓俯", "伲佌位低佪佩佨佧侂侃侄侅來侢価侠侟侞依侸侹侺侻侼俖俕俔俓修俯俰", "伲位低佪佩佨侃侄侅來侢価侠侟侞侹侺侻侼俖俕俔", "伳低住佫佪佩侄侅來侇侣侢価侠侟侺侻侼侽", "住佫佪侅來侇侣侢価侠", "佐佬佫來侇侈")
                    return ("", "", "侟", "侄侠侟侞侺", "侄侠侟侞侺", "佩侃侄侅価侠侟侞依侹侺侻俕", "佩侃侄侅価侠侟侞依侹侺侻俕", "低佪佩佨侂侃侄侅來侢価侠侟侞依侜侸侹侺侻侼俖俕俔俰", "低佪佩佨侂侃侄侅來侢価侠侟侞依侜侸侹侺侻侼俖俕俔俰", "伳位低住佫佪佩佨佧侂侃侄侅來侇侣侢価侠侟侞依侸侹侺侻侼侽俗俖俕俔俓俯俰俱", "伳位低住佫佪佩佨侃侄侅來侇侣侢価侠侟侞侹侺侻侼侽俗俖俕俔", "优伴伳低住佐佬佫佪佩侄侅來侇侈侤侣侢価侠侟侺侻侼侽侾", "伴住佐佬佫佪侅來侇侈侤侣侢価侠", "佐佑佭佬佫來侇侈")
                if k < 421:
                    if k < 418:
                        if k < 417:
                            return ("", "", "侠", "侅価侠侟侻", "侅価侠侟侻", "佪侄侅來侢価侠侟侞侺侻侼俖", "佪侄侅來侢価侠侟侞侺侻侼俖", "住佫佪佩侃侄侅來侇侣侢価侠侟侞依侹侺侻侼侽俗俖俕俱", "住佫佪佩侃侄侅來侇侣侢価侠侟侞依侹侺侻侼侽俗俖俕俱", "伴低住佐佬佫佪佩佨侂侃侄侅來侇侈侤侣侢価侠侟侞依侸侹侺侻侼侽侾俘俗俖俕俔俰俱俲", "伴低住佐佬佫佪佩佨侃侄侅來侇侈侤侣侢価侠侟侞侹侺侻侼侽侾俘俗俖俕俔", "伙伵伴伳低住佐佑佭佬佫佪佩侄侅來侇侈侉侥侤侣侢価侠侟侺侻侼侽侾便", "伵伴住佐佑佭佬佫佪侅來侇侈侉侤侣侢価侠", "佐佑佒佭佬佫來侇侈")
                        return ("", "", "価", "侠來価侼侢", "侠來価侼侢", "侟侻侠侅佫來価侼俗侽侢侇侣", "侟侻侠侅佫來価侼俗侽侢侇侣", "侞侄侟侺俖侻侠侅佪佐佫來価侼俗俲俘侽侢侇佬侈侣侾侤", "侞侄侟侺俖侻侠侅佪佐佫來価侼俗俲俘侽侢侇佬侈侣侾侤", "依侹侞侃佩侄侟侺俕俱俖侻侠侅佪住伵佐佫來価侼俗俲俳俘侽侢侇佬佑佭侈侣侾俙便侤侉侥", "侹侞侃佩侄侟侺俕俖侻侠侅佪住伵佐佫來価侼俗俘侽侢侇佬佑佭侈侣侾俙便侤侉侥", "低佩侄侟侺侻侠侅佪住伴会伵佐佫來価侼侽侢侇佬佑伶佒佭侈侣侾便侤侉佮侊侥俀", "侠侅佪住伴伵佐佫來価侢侇佬佑伶佒佭侈侣侤侉佮", "佐佫來侇佬佑佒佭侈")
                    if k < 419:
                        return ("", "", "侢", "価侇侢侽侣", "価侇侢侽侣", "侠侼価來佬侇侢侽俘侾侣侈侤", "侠侼価來佬侇侢侽俘侾侣侈侤", "侟侅侠侻俗侼価來佫佑佬侇侢侽俘俳俙侾侣侈佭侉侤便侥", "侟侅侠侻俗侼価來佫佑佬侇侢侽俘俳俙侾侣侈佭侉侤便侥", "侞侺侟侄佪侅侠侻俖俲俗侼価來佫佐伶佑佬侇侢侽俘俳俴俙侾侣侈佭佒佮侉侤便俚俀侥侊侦", "侞侺侟侄佪侅侠侻俖俗侼価來佫佐伶佑佬侇侢侽俘俙侾侣侈佭佒佮侉侤便俚俀侥侊侦", "侺侟侄佩住佪侅侠侻侼価來佫佐伵伛伶佑佬侇侢侽侾侣侈佭佒伷体佮侉侤便俀侥侊佯", "住佪侅侠価來佫佐伵伶佑佬侇侢侣侈佭佒伷体佮侉侤", "來佫佐佑佬侇侈佭佒")
                    if k < 420:
                        return ("", "", "侣", "侢侈侣侾侤", "侢侈侣侾侤", "価侽侢侇佭侈侣侾俙便侤侉侥", "価侽侢侇佭侈侣侾俙便侤侉侥", "侠來価侼俘侽侢侇佬佒佭侈侣侾俙俴俚便侤侉佮侊侥俀侦", "侠來価侼俘侽侢侇佬佒佭侈侣侾俙俴俚便侤侉佮侊侥俀侦", "侟侻侠侅佫來価侼俗俳俘侽侢侇佬佑伷佒佭侈侣侾俙俴俵俚便侤侉佮体佯侊侥俀俛俁侦例侧", "侟侻侠侅佫來価侼俗俘侽侢侇佬佑伷佒佭侈侣侾俙俚便侤侉佮体佯侊侥俀俛俁侦例", "侄侟侺侻侠侅佪佐佫來価侼侽侢侇佬佑伶伜伷佒佭侈侣侾便侤侉佮体伸佔佯侊侥俀", "侠侅佪佐佫來価侢侇佬佑伶伷佒佭侈侣侤侉佮体伸", "佐佫來侇佬佑佒佭侈")
                    return ("", "", "侤", "侉侥侤侣便", "侉侥侤侣便", "佮侈侉侊侦侥侤侣侢侾便俀俚", "佮侈侉侊侦侥侤侣侢侾便俀俚", "体佯佮佭侇侈侉侊例侧侦侥侤侣侢価侽侾便俀俁俛俚俙俵", "体佯佮佭侇侈侉侊例侧侦侥侤侣侢価侽侾便俀俁俛俚俙俵", "伸佒体佔佰佯佮佭佬來侇侈侉侊例侌侧侦侥侤侣侢価侠侼侽侾便俀俁係俜俛俚俙俘俴俵俶", "伸佒体佔佰佯佮佭佬來侇侈侉侊例侦侥侤侣侢価侠侼侽侾便俀俁俜俛俚俙俘", "伝伹伸伷佑佒体佔佯佮佭佬佫侅來侇侈侉侊侥侤侣侢価侠侟侻侼侽侾便俀", "伸伷佑佒体佮佭佬佫侅來侇侈侉侤侣侢価侠", "佐佑佒佭佬佫來侇侈")
                if k < 423:
                    if k < 422:
                        return ("", "", "侥", "侊侦侥侤俀", "侊侦侥侤俀", "佯侉侊例侧侦侥侤侣便俀俁俛", "佯侉侊例侧侦侥侤侣便俀俁俛", "佔佰佯佮侈侉侊例侌侨侧侦侥侤侣侢侾便俀俁係俜俛俚俶", "佔佰佯佮侈侉侊例侌侨侧侦侥侤侣侢侾便俀俁係俜俛俚俶", "伹体佔何佱佰佯佮佭侇侈侉侊例侌侧侦侥侤侣侢価侽侾便俀俁係保俜俛俚俙俵俶俷", "伹体佔何佰佯佮佭侇侈侉侊例侦侥侤侣侢価侽侾便俀俁俜俛俚俙", "伞伹伸佒体佔佯佮佭佬來侇侈侉侊侥侤侣侢価侠侼侽侾便俀", "伸佒体佮佭佬來侇侈侉侤侣侢価侠", "佑佒佭佬佫來侇侈")
                    return ("", "", "侦", "例侧侦侥俁", "例侧侦侥俁", "佰侊例侌侨侧侦侥侤俀俁係俜", "佰侊例侌侨侧侦侥侤俀俁係俜", "何佱佰佯侉侊例侌侍侩侨侧侦侥侤侣便俀俁係促保俜俛俷", "何佱佰佯侉侊例侌侍侨侧侦侥侤侣便俀俁係促保俜俛俷", "伺佔何佖佱佰佯佮侈侉侊例侌侧侦侥侤侣侢侾便俀俁係保俜俛俚俶俷俸", "伺佔何佰佯佮侈侉侊例侦侥侤侣侢侾便俀俁俜俛俚", "伹体佔佯佮佭侇侈侉侊侥侤侣侢価侽侾便俀", "体佮佭侇侈侉侤侣侢価", "佒佭佬來侇侈")
                if k < 424:
                    return ("", "", "侧", "侌侨侧侦係", "侌侨侧侦係", "佱例侌侍侩侨侧侦侥俁係促保", "佱例侌侍侩侨侧侦侥俁係促保", "佖佲佱佰侊例侌侍侎侩侨侧侦侥侤俀俁係促俄俞保俜俸", "佖佲佱佰侊例侌侍侨侧侦侥侤俀俁係促俞保俜俸", "伻何佖佱佰佯侉侊例侌侧侦侥侤侣便俀俁係保俜俛俷俸", "何佰佯侉侊例侦侥侤侣便俀俁俜俛", "佔佯佮侈侉侊侥侤侣侢侾便俀", "佮侈侉侤侣侢", "佭侇侈")
                if k < 425:
                    return ("", "", "侨", "侍侩侨侧促", "侍侩侨侧促", "佲侌侍侎侪侩侨侧侦係促俄俞", "佲侌侍侎侪侩侨侧侦係促俄俞", "佗佳佲佱例侌侍侎侩侨侧侦侥俁係促俄俟俞保俹", "佗佲佱例侌侍侨侧侦侥俁係促俞保俹", "佖佱佰侊例侌侧侦侥侤俀俁係保俜俸", "佰侊例侦侥侤俀俁俜", "佯侉侊侥侤侣便俀", "侉侤侣", "侈")
                return ("", "", "侩", "侎侪侩侨俄", "侎侪侩侨俄", "佳侍侎侏侫侪侩侨侧促俄俅俟", "佳侍侎侏侪侩侨侧促俄俅俟", "佘佳佲侌侍侎侩侨侧侦係促俄俟俞俺", "佲侌侍侨侧侦係促俞", "佱例侌侧侦侥俁係保", "例侦侥俁", "侊侥侤俀", "侤", "")
            if k < 438:
                if k < 433:
                    if k < 428:
                        if k < 427:
                            return ("", "", "侪", "侏侫侪侩俅", "侏侫侪侩俅", "佴侎侏侐侫侪侩侨俄俅俆俠", "佴侎侏侪侩侨俄俅俠", "佳侍侎侩侨侧促俄俟", "侍侨侧促", "侌侧侦係", "侦", "侥")
                        return ("", "", "侫", "侐侪侫侬俆", "侐侪侫侬俆", "併侐侏侩侪侫俆俅信", "侏侩侪俅", "侎侨侩俄", "侨", "侧")
                    if k < 429:
                        return ("", "", "侬", "侑侭侬侫俇", "侑侬侫俇", "侐侫侪俆", "侪", "侩")
                    if k < 430:
                        return ("", "", "侭", "侒侬侭俈", "侬", "侫")
                    return ("", "", "侮", "侭")
                if k < 435:
                    if k < 434:
                        return ("", "", "侱", "侲")
                    return ("", "", "侲", "侗侲侳俍", "侳", "侴")
                if k < 436:
                    return ("", "", "侳", "侘侴侳侲俎", "侘侴侳俎", "侙侵侴俏", "侵", "侶")
                if k < 437:
                    return ("", "", "侴", "侙侳侴侵俏", "侙侳侴侵俏", "佾侚侙侴侵侶俐俏俪", "侚侵侶俐", "供侶侷俑", "侷", "侸")
                return ("", "", "侵", "侚侶侵侴俐", "侚侶侵侴俐", "使侙侚供侷侶侵侴俏俐俑俫", "使侚供侷侶侵俐俑俫", "侀供侜侸侷侶俑俒俬", "侜侸侷俒", "依侹侸俓", "侹", "侺")
            if k < 443:
                if k < 440:
                    if k < 439:
                        return ("", "", "侶", "供侷侶侵俑", "供侷侶侵俑", "侀侚供侜侸侷侶侵侴俐俑俒俬", "侀侚供侜侸侷侶侵俐俑俒俬", "佥侁侀供侜依侹侸侷侶俑俒俓俭俬倇", "侁侜依侹侸侷俒俓俭", "侂依侞侺侹侸俓俔修", "侞侺侹俔", "侟侻侺", "", "")
                    return ("", "", "侷", "侜侸侷侶俒", "侜侸侷侶俒", "侁供侜依侹侸侷侶侵俑俒俓俭", "侁供侜依侹侸侷侶侵俑俒俓俭", "佦侂侁侀供侜依侞侺侹侸侷侶俑俒俓俔修俭俬倈", "佦侂侁侜依侞侺侹侸侷俒俓俔修俭倈", "佧侃侂依侞侟侻侺侹侸俓俔俕俯修", "侃侞侟侻侺侹俔俕", "侄侟侠侼侻侺", "侠", "")
                if k < 441:
                    return ("", "", "侸", "依侹侸侷俓", "依侹侸侷俓", "侂侜依侞侺侹侸侷侶俒俓俔修", "侂侜依侞侺侹侸侷侶俒俓俔修", "佧侃侂侁供侜依侞侟侻侺侹侸侷侶俑俒俓俔俕俯修俭倉", "佧侃侂侁侜依侞侟侻侺侹侸侷俒俓俔俕俯修俭倉", "佌佧佨侄侃侂依侞侟侠侼侻侺侹侸俓俔俕俖俰俯修", "佨侄侃侞侟侠侼侻侺侹俔俕俖", "佩侅侄侟侠価侽侼侻侺", "侅侠価", "來")
                if k < 442:
                    return ("", "", "侹", "侞侺侹侸俔", "侞侺侹侸俔", "侃依侞侟侻侺侹侸侷俓俔俕俯", "侃依侞侟侻侺侹侸侷俓俔俕俯", "佨侄侃侂侜依侞侟侠侼侻侺侹侸侷侶俒俓俔俕俖俰俯修倊", "佨侄侃侂侜依侞侟侠侼侻侺侹侸侷俒俓俔俕俖俰俯修倊", "位佧佨佩侅侄侃侂依侞侟侠価侽侼侻侺侹侸俓俔俕俖俗俱俰俯修", "位佨佩侅侄侃侞侟侠価侽侼侻侺侹俔俕俖俗", "低佩佪來侅侄侟侠価侢侾侽侼侻侺", "佪來侅侠価侢", "佫侇來")
                return ("", "", "侺", "侟侻侺侹俕", "侟侻侺侹俕", "侄侞侟侠侼侻侺侹侸俔俕俖俰", "侄侞侟侠侼侻侺侹侸俔俕俖俰", "佩侅侄侃依侞侟侠価侽侼侻侺侹侸侷俓俔俕俖俗俱俰俯個", "佩侅侄侃依侞侟侠価侽侼侻侺侹侸侷俓俔俕俖俗俱俰俯個", "低佨佩佪來侅侄侃侂依侞侟侠価侢侾侽侼侻侺侹侸俓俔俕俖俗俘俲俱俰俯修", "低佨佩佪來侅侄侃侞侟侠価侢侾侽侼侻侺侹俔俕俖俗俘", "伳住低佩佪佫侇來侅侄侟侠価侢侣便侾侽侼侻侺", "住佪佫侇來侅侠価侢侣", "佐佫佬侈侇來")
            if k < 445:
                if k < 444:
                    return ("", "", "侻", "侺俖侻侠侼", "侺俖侻侠侼", "侹侟侺俕俱俖侻侠侅価侼俗侽", "侹侟侺俕俱俖侻侠侅価侼俗侽", "侸俔侹侞侄侟侺俕俰倌俱俖侻侠侅佪來価侼俗俲俘侽侢侾", "侸俔侹侞侄侟侺俕俰倌俱俖侻侠侅佪來価侼俗俲俘侽侢侾", "依侸俓俯俔侹侞侃佩侄侟侺俕俰俱俖侻侠侅佪住佫來価侼俗俲俳俘侽侢侇侣侾俙便", "俔侹侞侃佩侄侟侺俕俖侻侠侅佪住佫來価侼俗俘侽侢侇侣侾俙便", "低佩侄侟侺侻侠侅佪住伴佐佫來価侼侽侢侇佬侈侣侾便侤俀", "侠侅佪住伴佐佫來価侢侇佬侈侣侤", "佐佫來侇佬佑佭侈")
                return ("", "", "侼", "侻価侼俗侽", "侻価侼俗侽", "侺俖侻侠來価侼俗俲俘侽侢侾", "侺俖侻侠來価侼俗俲俘侽侢侾", "侹侟侺俕俱俖侻侠侅佫來価侼俗俲倍俳俘侽侢侇侣侾俙便", "侹侟侺俕俱俖侻侠侅佫來価侼俗俲倍俳俘侽侢侇侣侾俙便", "侸俔侹侞侄侟侺俕俰俱俖侻侠侅佪佐佫來価侼俗俲俳俘侽侢侇佬侈侣侾俙俴俚便侤俀", "俔侹侞侄侟侺俕俖侻侠侅佪佐佫來価侼俗俘侽侢侇佬侈侣侾俙俚便侤俀", "佩侄侟侺侻侠侅佪住伵佐佫來価侼侽侢侇佬佑佭侈侣侾便侤侉侥俀", "侠侅佪住伵佐佫來価侢侇佬佑佭侈侣侤侉", "佐佫來侇佬佑佒佭侈")
            if k < 446:
                return ("", "", "侽", "侼侢侽俘侾", "侼侢侽俘侾", "侻俗侼価侇侢侽俘俳俙侾侣便", "侻俗侼価侇侢侽俘俳俙侾侣便", "侺侠侻俖俲俗侼価來佬侇侢侽俘俳倎俴俙侾侣侈侤便俚俀", "侺侠侻俖俲俗侼価來佬侇侢侽俘俳倎俴俙侾侣侈侤便俚俀", "侹俕侺侟侅侠侻俖俱俲俗侼価來佫佑佬侇侢侽俘俳俴俙侾侣侈佭侉侤便俚俵俛俀侥俁", "侹俕侺侟侅侠侻俖俗侼価來佫佑佬侇侢侽俘俙侾侣侈佭侉侤便俚俛俀侥俁", "侺侟侄佪侅侠侻侼価來佫佐伶佑佬侇侢侽侾侣侈佭佒佮侉侤便俀侥侊", "佪侅侠価來佫佐伶佑佬侇侢侣侈佭佒佮侉侤", "來佫佐佑佬侇侈佭佒")
            if k < 447:
                return ("", "", "侾", "侽侣侾俙便", "侽侣侾俙便", "侼俘侽侢侈侣侾俙俴俚便侤俀", "侼俘侽侢侈侣侾俙俴俚便侤俀", "侻価侼俗俳俘侽侢侇佭侈侣侾俙俴倏俵俚便侤侉侥俀俛俁", "侻価侼俗俳俘侽侢侇佭侈侣侾俙俴倏俵俚便侤侉侥俀俛俁", "侺俖侻侠來価侼俗俲俳俘侽侢侇佬佒佭侈侣侾俙俴俵俚便侤侉佮侊侥俀俛俶俜俁侦係", "侺俖侻侠來価侼俗俘侽侢侇佬佒佭侈侣侾俙俚便侤侉佮侊侥俀俛俜俁侦", "侟侺侻侠侅佫來価侼侽侢侇佬佑伷佒佭侈侣侾便侤侉佮体佯侊侥俀", "侠侅佫來価侢侇佬佑伷佒佭侈侣侤侉佮体", "佐佫來侇佬佑佒佭侈")
            return ("", "", "便", "侾俚便侤俀", "侾俚便侤俀", "侽侣侾俙俵俚便侤侉侥俀俛俁", "侽侣侾俙俵俚便侤侉侥俀俛俁", "侼俘侽侢侈侣侾俙俴倐俵俚便侤侉佮侊侥俀俛俶俜俁侦係", "侼俘侽侢侈侣侾俙俴倐俵俚便侤侉佮侊侥俀俛俶俜俁侦係", "侻価侼俗俳俘侽侢侇佭侈侣侾俙俴俵俚便侤侉佮体佯侊侥俀俛俶俷俜俁侦例侧係保", "侻価侼俗俘侽侢侇佭侈侣侾俙俚便侤侉佮体佯侊侥俀俛俜俁侦例", "侺侻侠來価侼侽侢侇佬佒佭侈侣侾便侤侉佮体伸佔佯侊侥俀", "侠來価侢侇佬佒佭侈侣侤侉佮体伸", "佫來侇佬佑佒佭侈")
        if k < 491:
            if k < 469:
                if k < 457:
                    if k < 452:
                        if k < 450:
                            if k < 449:
                                return ("", "", "俀", "侥俁俀便俛", "侥俁俀便俛", "侊侤侥侦係俁俀便侾俚俛俜俶", "侊侤侥侦係俁俀便侾俚俛俜俶", "佯例侊侉侣侤侥侦侧促係俁俀便侾侽俙俚俛俜保俷俶俵們", "佯例侊侉侣侤侥侦侧促係俁俀便侾侽俙俚俛俜保俷俶俵們", "佔佮佯佰侌例侊侉侈侢侣侤侥侦侧係俁俀便侾侽侼俘俙俚俛俜保俸俷俶俵俴", "佔佮佯佰例侊侉侈侢侣侤侥侦俁俀便侾侽侼俘俙俚俛俜", "伹佔体佭佮佯侊侉侈侇価侢侣侤侥俀便侾侽侼侻", "体佭佮侉侈侇価侢侣侤", "佒佬佭侈侇來")
                            return ("", "", "俁", "侦係俁俀俜", "侦係俁俀俜", "例侥侦侧促係俁俀便俛俜保俷", "例侥侦侧促係俁俀便俛俜保俷", "佰侌例侊侤侥侦侧侨俄促係俁俀便侾俚俛俜保俞俸俷俶倒", "佰侌例侊侤侥侦侧侨促係俁俀便侾俚俛俜保俞俸俷俶倒", "何佯佰佱侌例侊侉侣侤侥侦侧係俁俀便侾侽俙俚俛俜保俸俷俶俵", "何佯佰例侊侉侣侤侥侦俁俀便侾侽俙俚俛俜", "佔佮佯侊侉侈侢侣侤侥俀便侾侽侼", "佮侉侈侢侣侤", "佭侈侇")
                        if k < 451:
                            return ("", "", "係", "侧促係俁保", "侧促係俁保", "侌侦侧侨俄促係俁俀俜保俞俸", "侌侦侧侨俄促係俁俀俜保俞俸", "佱侍侌例侥侦侧侨侩俄促係俁俀便俛俜保俞俟俹俸俷倓", "佱侍侌例侥侦侧侨促係俁俀便俛俜保俞俹俸俷倓", "佖佰佱侌例侊侤侥侦侧係俁俀便侾俚俛俜保俸俷俶", "佰例侊侤侥侦俁俀便侾俚俛俜", "佯侊侉侣侤侥俀便侾侽", "侉侣侤", "侈")
                        return ("", "", "促", "侨俄促係俞", "侨俄促係俞", "侍侧侨侩俅俄促係俁保俞俟俹", "侍侧侨侩俅俄促係俁保俞俟俹", "佲侎侍侌侦侧侨侩俄促係俁俀俜保俞俟俺俹俸倔", "佲侍侌侦侧侨促係俁俀俜保俞俹俸倔", "佱侌例侥侦侧係俁俀便俛俜保俸俷", "例侥侦俁俀便俛俜", "侊侤侥俀便侾", "侤", "")
                    if k < 454:
                        if k < 453:
                            return ("", "", "俄", "侩俅俄促俟", "侩俅俄促俟", "侎侨侩侪俆俅俄促係俞俟俠俺", "侎侨侩侪俅俄促係俞俟俠俺", "佳侎侍侧侨侩俄促係俁保俞俟俺俹倕", "侍侧侨促係俁保俞俹", "侌侦侧係俁俀俜保俸", "侦俁俀俜", "侥俀便", "", "")
                        return ("", "", "俅", "侪俆俅俄俠", "侪俆俅俄俠", "侏侩侪侫俆俅俄促俟俠信俻", "侏侩侪俅俄促俟俠俻", "侎侨侩俄促係俞俟俺", "侨促係俞", "侧係俁保", "俁", "俀")
                    if k < 455:
                        return ("", "", "俆", "侫俅俆俇信", "侫俅俆俇信", "侐侫侪俄俅俆信俠俼", "侪俄俅俠", "侩促俄俟", "促", "係")
                    if k < 456:
                        return ("", "", "俇", "侬俈俇俆俢", "侬俇俆俢", "侫俆俅信", "俅", "俄")
                    return ("", "", "俈", "侭俇俈俣", "俇", "俆")
                if k < 464:
                    if k < 461:
                        if k < 460:
                            return ("", "", "俉", "俈")
                        return ("", "", "俌", "俍")
                    if k < 462:
                        return ("", "", "俍", "侲俍俎俨", "俎", "俏")
                    if k < 463:
                        return ("", "", "俎", "侳俏俎俍俩", "侳俏俎俩", "侴俐俏俪", "俐", "俑")
                    return ("", "", "俏", "侴俎俏俐俪", "侴俎俏俐俪", "侙侵侴俏俐俑俫俪倅", "侵俐俑俫", "侶俑俒俬", "俒", "俓")
                if k < 466:
                    if k < 465:
                        return ("", "", "俐", "侵俑俐俏俫", "侵俑俐俏俫", "侚侴侵侶俒俑俐俏俪俫俬倆", "侚侵侶俒俑俐俫俬倆", "供侶侷俓俒俑俬俭倇", "侷俓俒俭", "侸俔俓修", "俔", "")
                    return ("", "", "俑", "侶俒俑俐俬", "侶俒俑俐俬", "供侵侶侷俓俒俑俐俏俫俬俭倇", "供侵侶侷俓俒俑俐俫俬俭倇", "侀侜供侶侷侸俔俓俒俑俬俭修倈倇倢", "侜侷侸俔俓俒俭修倈", "依侸侹俕俔俓修俯", "侹俕俔", "侺", "", "")
                if k < 467:
                    return ("", "", "俒", "侷俓俒俑俭", "侷俓俒俑俭", "侜侶侷侸俔俓俒俑俐俬俭修倈", "侜侶侷侸俔俓俒俑俐俬俭修倈", "侁依侜供侶侷侸侹俕俔俓俒俑俬俭修俯倉倈倇倣", "侁依侜侷侸侹俕俔俓俒俭修俯倉倈", "侂侞依侸侹侺俖俕俔俓修俯俰", "侞侹侺俖俕俔", "侟侺侻", "", "")
                if k < 468:
                    return ("", "", "俓", "侸俔俓俒修", "侸俔俓俒修", "依侷侸侹俕俔俓俒俑俭修俯倉", "依侷侸侹俕俔俓俒俑俭修俯倉", "侂侞依侜侶侷侸侹侺俖俕俔俓俒俑俬俭修俯俰倊倉倈値", "侂侞依侜侷侸侹侺俖俕俔俓俒俭修俯俰倊倉倈", "佧侂侃侟侞依侸侹侺侻俗俖俕俔俓修俯俰俱", "侃侟侞侹侺侻俗俖俕俔", "侄侠侟侺侻侼", "侠", "")
                return ("", "", "俔", "侹俕俔俓俯", "侹俕俔俓俯", "侞侸侹侺俖俕俔俓俒修俯俰倊", "侞侸侹侺俖俕俔俓俒修俯俰倊", "侃侟侞依侷侸侹侺侻俗俖俕俔俓俒俑俭修俯俰俱個倊倉倥", "侃侟侞依侷侸侹侺侻俗俖俕俔俓俒俭修俯俰俱個倊倉", "佨侂侃侄侠侟侞依侸侹侺侻侼俘俗俖俕俔俓修俯俰俱俲", "佨侃侄侠侟侞侹侺侻侼俘俗俖俕俔", "佩侄侅価侠侟侺侻侼侽", "侅価侠", "來")
            if k < 479:
                if k < 474:
                    if k < 471:
                        if k < 470:
                            return ("", "", "俕", "俔俰俕侺俖", "俔俰俕侺俖", "俓侹俔俯個俰俕侺侟侻俖俱俗", "俓侹俔俯個俰俕侺侟侻俖俱俗", "俒修俓侸侞侹俔俯倊倦個俰俕侺侟侄侠侻俖俱倌俲俗侼俘", "俒修俓侸侞侹俔俯倊個俰俕侺侟侄侠侻俖俱倌俲俗侼俘", "修俓侸依侃侞侹俔俯俰俕侺侟侄佩侅侠侻俖俱俲俗侼価侽俘俳俙", "侃侞侹俔俕侺侟侄佩侅侠侻俖俗侼価侽俘俙", "侺侟侄佩低佪侅侠侻侼価來侢侽侾", "佪侅侠価來侢", "來佫侇")
                        return ("", "", "俖", "俕俱俖侻俗", "俕俱俖侻俗", "俔侺俕俰倌俱俖侻侠侼俗俲俘", "俔侺俕俰倌俱俖侻侠侼俗俲俘", "俓俯俔侹侟侺俕俰個倧倌俱俖侻侠侅価侼俗俲倍俳俘侽俙", "俓俯俔侹侟侺俕俰個倌俱俖侻侠侅価侼俗俲倍俳俘侽俙", "侸俓修俯俔侹侞侄侟侺俕俰俱俖侻侠侅佪來価侼俗俲俳俘侽侢侾俙俴俚", "俔侹侞侄侟侺俕俖侻侠侅佪來価侼俗俘侽侢侾俙俚", "佩侄侟侺侻侠侅佪住佫來価侼侽侢侇侣侾便", "侠侅佪住佫來価侢侇侣", "佐佫來侇佬侈")
                    if k < 472:
                        return ("", "", "俗", "俖侼俗俲俘", "俖侼俗俲俘", "俕俱俖侻価侼俗俲倍俳俘侽俙", "俕俱俖侻価侼俗俲倍俳俘侽俙", "俔侺俕俰倌俱俖侻侠來価侼俗俲倍倨倎俳俘侽侢侾俙俴俚", "俔侺俕俰倌俱俖侻侠來価侼俗俲倍倎俳俘侽侢侾俙俴俚", "俓俯俔侹侟侺俕俰俱俖侻侠侅佫來価侼俗俲俳俘侽侢侇侣侾俙俴俵俚便俛", "俔侹侟侺俕俖侻侠侅佫來価侼俗俘侽侢侇侣侾俙俚便俛", "侄侟侺侻侠侅佪佐佫來価侼侽侢侇佬侈侣侾便侤俀", "侠侅佪佐佫來価侢侇佬侈侣侤", "佐佫來侇佬佑佭侈")
                    if k < 473:
                        return ("", "", "俘", "俗侽俘俳俙", "俗侽俘俳俙", "俖俲俗侼侢侽俘俳倎俴俙侾俚", "俖俲俗侼侢侽俘俳倎俴俙侾俚", "俕侻俖俱倍俲俗侼価侇侢侽俘俳倎倩倏俴俙侾侣便俚俵俛", "俕侻俖俱倍俲俗侼価侇侢侽俘俳倎倏俴俙侾侣便俚俵俛", "俔俰俕侺侠侻俖俱俲俗侼価來佬侇侢侽俘俳俴俙侾侣侈侤便俚俵俶俛俀俜", "俔俕侺侠侻俖俗侼価來佬侇侢侽俘俙侾侣侈侤便俚俛俀俜", "侺侟侅侠侻侼価來佫佑佬侇侢侽侾侣侈佭侉侤便俀侥", "侅侠価來佫佑佬侇侢侣侈佭侉侤", "來佫佐佑佬侇侈佭佒")
                    return ("", "", "俙", "俘侾俙俴俚", "俘侾俙俴俚", "俗俳俘侽侣侾俙俴倏俵俚便俛", "俗俳俘侽侣侾俙俴倏俵俚便俛", "俖侼俗俲倎俳俘侽侢侈侣侾俙俴倏倪倐俵俚便侤俀俛俶俜", "俖侼俗俲倎俳俘侽侢侈侣侾俙俴倏倐俵俚便侤俀俛俶俜", "俕俱俖侻価侼俗俲俳俘侽侢侇佭侈侣侾俙俴俵俚便侤侉侥俀俛俶俷俜俁保", "俕俖侻価侼俗俘侽侢侇佭侈侣侾俙俚便侤侉侥俀俛俜俁", "侺侻侠來価侼侽侢侇佬佒佭侈侣侾便侤侉佮侊侥俀", "侠來価侢侇佬佒佭侈侣侤侉佮", "佫來侇佬佑佒佭侈")
                if k < 476:
                    if k < 475:
                        return ("", "", "俚", "俙俵俚便俛", "俙俵俚便俛", "俘侾俙俴倐俵俚便侤俀俛俶俜", "俘侾俙俴倐俵俚便侤俀俛俶俜", "俗俳俘侽侣侾俙俴倏倫倐俵俚便侤侉侥俀俛俶們俷俜俁保", "俗俳俘侽侣侾俙俴倏倐俵俚便侤侉侥俀俛俶們俷俜俁保", "俖侼俗俲俳俘侽侢侈侣侾俙俴俵俚便侤侉佮侊侥俀俛俶俷俜俁侦係保俸", "俖侼俗俘侽侢侈侣侾俙俚便侤侉佮侊侥俀俛俜俁侦", "侻価侼侽侢侇佭侈侣侾便侤侉佮体佯侊侥俀", "価侢侇佭侈侣侤侉佮体", "來侇佬佒佭侈")
                    return ("", "", "俛", "俚俶俛俀俜", "俚俶俛俀俜", "俙便俚俵們俶俛俀侥俁俜俷保", "俙便俚俵們俶俛俀侥俁俜俷保", "俘俴俙侾侤便俚俵倐倬們俶俛俀侥侊侦俁俜俷倒俸保係俞", "俘俴俙侾侤便俚俵倐們俶俛俀侥侊侦俁俜俷倒俸保係俞", "俗侽俘俳俴俙侾侣侉侤便俚俵俶俛俀侥侊佯例侦俁俜俷俸保係侧", "俗侽俘俙侾侣侉侤便俚俛俀侥侊佯例侦俁俜", "侼侢侽侾侣侈佮侉侤便俀侥侊佯佔", "侢侣侈佮侉侤", "侇侈佭")
                if k < 477:
                    return ("", "", "俜", "俁保俜俛俷", "俁保俜俛俷", "侦俀俁係俞保俜俛俚俶俷俸倒", "侦俀俁係俞保俜俛俚俶俷俸倒", "例侧侦侥便俀俁係促俟俞保俜俛俚俙俵俶俷俸俹倓倒們倭", "例侧侦侥便俀俁係促俞保俜俛俚俙俵俶俷俸俹倓倒們", "佰侊例侌侧侦侥侤侾便俀俁係保俜俛俚俙俘俴俵俶俷俸", "佰侊例侦侥侤侾便俀俁俜俛俚俙俘", "佯侉侊侥侤侣侽侾便俀", "侉侤侣", "侈")
                if k < 478:
                    return ("", "", "保", "係俞保俜俸", "係俞保俜俸", "侧俁係促俟俞保俜俛俷俸俹倓", "侧俁係促俟俞保俜俛俷俸俹倓", "侌侨侧侦俀俁係促俄俟俞保俜俛俚俶俷俸俹俺倔倓倒倮", "侌侨侧侦俀俁係促俞保俜俛俚俶俷俸俹倔倓倒", "佱例侌侧侦侥便俀俁係保俜俛俚俙俵俶俷俸", "例侦侥便俀俁俜俛俚俙", "侊侥侤侾便俀", "侤", "")
                return ("", "", "俞", "促俟俞保俹", "促俟俞保俹", "侨係促俄俠俟俞保俜俸俹俺倔", "侨係促俄俠俟俞保俜俸俹俺倔", "侍侩侨侧俁係促俄俟俞保俜俛俷俸俹俺倕倔倓倯", "侍侨侧俁係促俞保俜俛俷俸俹倔倓", "侌侧侦俀俁係保俜俛俚俶俷俸", "侦俀俁俜俛俚", "侥便俀", "", "")
            if k < 484:
                if k < 481:
                    if k < 480:
                        return ("", "", "俟", "俄俠俟俞俺", "俄俠俟俞俺", "侩促俄俅信俠俟俞保俹俺俻倕", "侩促俄俅俠俟俞保俹俺俻倕", "侎侩侨係促俄俟俞保俜俸俹俺倕倔倰", "侨係促俞保俜俸俹倔", "侧俁係保俜俛俷俸", "俁俜俛", "俀", "", "")
                    return ("", "", "俠", "俅信俠俟俻", "俅信俠俟俻", "侪俄俅俆信俠俟俞俺俻俼倖", "侪俄俅俠俟俞俺俻倖", "侩促俄俟俞保俹俺倕", "促俞保俹", "係保俜俸", "俜", "")
                if k < 482:
                    return ("", "", "信", "俆俠信俢俼", "俆俠信俢俼", "侫俆俅俟俠信俼俻倗", "俅俟俠俻", "俄俞俟俺", "俞", "保")
                if k < 483:
                    return ("", "", "俢", "俇俣俢信俽", "俇俢信俽", "俆信俠俼", "俠", "俟")
                return ("", "", "俣", "俈俢俣俾", "俢", "信")
            if k < 488:
                if k < 487:
                    return ("", "", "俤", "俣")
                return ("", "", "俧", "俨")
            if k < 489:
                return ("", "", "俨", "俍俨俩倃", "俩", "俪")
            if k < 490:
                return ("", "", "俩", "俎俪俩俨倄", "俎俪俩倄", "俏俫俪倅", "俫", "俬")
            return ("", "", "俪", "俏俩俪俫倅", "俏俩俪俫倅", "侴俐俏俪俫俬倆倅倠", "俐俫俬倆", "俑俬俭倇", "俭", "修")
        if k < 510:
            if k < 500:
                if k < 495:
                    if k < 493:
                        if k < 492:
                            return ("", "", "俫", "俐俬俫俪倆", "俐俬俫俪倆", "侵俏俐俑俭俬俫俪倅倆倇倡", "侵俐俑俭俬俫倆倇倡", "侶俑俒修俭俬倇倈倢", "俒修俭倈", "俓俯修", "", "")
                        return ("", "", "俬", "俑俫俬俭倇", "俑俫俬俭倇", "侶俒俑俐俪俫俬俭修倈倇倆倢", "侶俒俑俐俫俬俭修倈倇倆倢", "供侶侷俓俒俑俬俭修俯倉倈倇倢倣", "侷俓俒俭修俯倉倈", "侸俔俓修俯俰", "俔", "", "", "")
                    if k < 494:
                        return ("", "", "俭", "俒俬俭修倈", "俒俬俭修倈", "侷俓俒俑俫俬俭修俯倉倈倇倣", "侷俓俒俑俫俬俭修俯倉倈倇倣", "侜侶侷侸俔俓俒俑俬俭修俯俰倊倉倈倇倢倣値", "侜侷侸俔俓俒俭修俯俰倊倉倈", "依侸侹俕俔俓修俯俰俱", "侹俕俔", "侺", "", "")
                    return ("", "", "修", "俓俭修俯倉", "俓俭修俯倉", "侸俔俓俒俬俭修俯俰倊倉倈値", "侸俔俓俒俬俭修俯俰倊倉倈値", "依侷侸侹俕俔俓俒俑俬俭修俯俰俱個倊倉倈倇倣値倥", "依侷侸侹俕俔俓俒俭修俯俰俱個倊倉倈", "侂侞依侸侹侺俖俕俔俓修俯俰俱俲", "侞侹侺俖俕俔", "侟侺侻", "", "")
                if k < 497:
                    if k < 496:
                        return ("", "", "俯", "修倊俯俔俰", "修倊俯俔俰", "俭俓修倉倥倊俯俔侹俕俰個俱", "俭俓修倉倥倊俯俔侹俕俰個俱", "俬倈俭俒侸俓修倉値倥倊俯俔侹侞侺俕俰個倦倌俱俖俲", "倈俭俒侸俓修倉倊俯俔侹侞侺俕俰個倌俱俖俲", "依侸俓修俯俔侹侞侃侟侺俕俰俱俖侻俗俲俳", "俔侹侞侃侟侺俕俖侻俗", "侄侟侺侻侠侼", "侠", "")
                    return ("", "", "俰", "俯個俰俕俱", "俯個俰俕俱", "修俔俯倊倦個俰俕侺俖俱倌俲", "修俔俯倊倦個俰俕侺俖俱倌俲", "俭倉修俓侹俔俯倊倥倦個俰俕侺侟侻俖俱倌倧倍俲俗俳", "俭倉修俓侹俔俯倊個俰俕侺侟侻俖俱倌倍俲俗俳", "修俓侸侞侹俔俯俰俕侺侟侄侠侻俖俱俲俗侼俘俳俴", "侞侹俔俕侺侟侄侠侻俖俗侼俘", "侺侟侄佩侅侠侻侼価侽", "侅侠価", "來")
                if k < 498:
                    return ("", "", "俱", "俰倌俱俖俲", "俰倌俱俖俲", "俯俕俰個倧倌俱俖侻俗俲倍俳", "俯俕俰個倧倌俱俖侻俗俲倍俳", "修倊俯俔侺俕俰個倦倧倌俱俖侻侠侼俗俲倍倨倎俳俘俴", "修倊俯俔侺俕俰個倌俱俖侻侠侼俗俲倍倎俳俘俴", "俓修俯俔侹侟侺俕俰俱俖侻侠侅価侼俗俲俳俘侽俙俴俵", "俔侹侟侺俕俖侻侠侅価侼俗俘侽俙", "侄侟侺侻侠侅佪來価侼侽侢侾", "侠侅佪來価侢", "佫來侇")
                if k < 499:
                    return ("", "", "俲", "俱俗俲倍俳", "俱俗俲倍俳", "俰倌俱俖侼俗俲倍倨倎俳俘俴", "俰倌俱俖侼俗俲倍倨倎俳俘俴", "俯俕俰個倧倌俱俖侻価侼俗俲倍倨倩倎俳俘侽俙俴倏俵", "俯俕俰個倌俱俖侻価侼俗俲倍倎俳俘侽俙俴倏俵", "修俯俔侺俕俰俱俖侻侠來価侼俗俲俳俘侽侢侾俙俴俵俚俶", "俔侺俕俖侻侠來価侼俗俘侽侢侾俙俚", "侟侺侻侠侅佫來価侼侽侢侇侣侾便", "侠侅佫來価侢侇侣", "佐佫來侇佬侈")
                return ("", "", "俳", "俲俘俳倎俴", "俲俘俳倎俴", "俱倍俲俗侽俘俳倎倩倏俴俙俵", "俱倍俲俗侽俘俳倎倩倏俴俙俵", "俰俖俱倌倨倍俲俗侼侢侽俘俳倎倩倪倏俴俙侾俚俵倐俶", "俰俖俱倌倍俲俗侼侢侽俘俳倎倏俴俙侾俚俵倐俶", "俯俰俕侻俖俱俲俗侼価侇侢侽俘俳俴俙侾侣便俚俵俶俛俷", "俕侻俖俗侼価侇侢侽俘俙侾侣便俚俛", "侺侠侻侼価來佬侇侢侽侾侣侈侤便俀", "侠価來佬侇侢侣侈侤", "來佫佑佬侇侈佭")
            if k < 505:
                if k < 502:
                    if k < 501:
                        return ("", "", "俴", "俳俙俴倏俵", "俳俙俴倏俵", "俲倎俳俘侾俙俴倏倪倐俵俚俶", "俲倎俳俘侾俙俴倏倪倐俵俚俶", "俱俗俲倍倩倎俳俘侽侣侾俙俴倏倪倫倐俵俚便俛俶們俷", "俱俗俲倍倎俳俘侽侣侾俙俴倏倐俵俚便俛俶們俷", "俰俱俖侼俗俲俳俘侽侢侈侣侾俙俴俵俚便侤俀俛俶俷俜俸", "俖侼俗俘侽侢侈侣侾俙俚便侤俀俛俜", "侻価侼侽侢侇佭侈侣侾便侤侉侥俀", "価侢侇佭侈侣侤侉", "來侇佬佒佭侈")
                    return ("", "", "俵", "俴倐俵俚俶", "俴倐俵俚俶", "俳俙俴倏倫倐俵俚便俛俶們俷", "俳俙俴倏倫倐俵俚便俛俶們俷", "俲倎俳俘侾俙俴倏倪倫倐俵俚便侤俀俛俶們倬倒俷俜俸", "俲倎俳俘侾俙俴倏倐俵俚便侤俀俛俶們倒俷俜俸", "俱俗俲俳俘侽侣侾俙俴俵俚便侤侉侥俀俛俶俷俜俁保俸", "俗俘侽侣侾俙俚便侤侉侥俀俛俜俁", "侼侽侢侈侣侾便侤侉佮侊侥俀", "侢侈侣侤侉佮", "侇佭侈")
                if k < 503:
                    return ("", "", "俶", "俵們俶俛俷", "俵們俶俛俷", "俴俚俵倐倬們俶俛俀俜俷倒俸", "俴俚俵倐倬們俶俛俀俜俷倒俸", "俳倏俴俙便俚俵倐倫倬們俶俛俀侥俁俜俷倒倭倓俸保俹", "俳倏俴俙便俚俵倐們俶俛俀侥俁俜俷倒倓俸保俹", "俲俘俳俴俙侾侤便俚俵俶俛俀侥侊侦俁俜俷俸保係", "俘俙侾侤便俚俛俀侥侊侦俁俜", "侽侾侣侉侤便俀侥侊佯", "侣侉侤", "侈")
                if k < 504:
                    return ("", "", "俷", "俶倒俷俜俸", "俶倒俷俜俸", "俵俛俶們倭倒俷俜俁保俸倓俹", "俵俛俶們倭倒俷俜俁保俸倓俹", "俴倐俵俚俀俛俶們倬倭倒俷俜俁侦係保俸倓倮倔俹俞俺", "俴倐俵俚俀俛俶們倒俷俜俁侦係保俸倓倔俹俞", "俳俙俴俵俚便侥俀俛俶俷俜俁侦例侧係保俸", "俙俚便侥俀俛俜俁侦例", "侾便侤侊侥俀", "侤", "")
                return ("", "", "俸", "保俷俸俹倓", "保俷俸俹倓", "係俞保俜俶俷俸俹俺倔倓倒倮", "係俞保俜俶俷俸俹俺倔倓倒倮", "侧俁係促俟俞保俜俛俵俶俷俸俹俺倕倔倓倒們倭倮倯", "侧俁係促俞保俜俛俵俶俷俸俹倔倓倒們", "侌侧侦俀俁係保俜俛俚俴俵俶俷俸", "侦俀俁俜俛俚", "侥便俀", "", "")
            if k < 507:
                if k < 506:
                    return ("", "", "俹", "俞俸俹俺倔", "俞俸俹俺倔", "促俟俞保俷俸俹俺俻倕倔倓倯", "促俟俞保俷俸俹俺俻倕倔倓倯", "侨係促俄俟俞保俜俶俷俸俹俺倕倔倓倒倮倯倰", "侨係促俞保俜俶俷俸俹倔倓倒", "侧俁係保俜俛俵俶俷俸", "俁俜俛", "俀", "", "")
                return ("", "", "俺", "俟俹俺俻倕", "俟俹俺俻倕", "俄俠俟俞俸俹俺俻俼倖倕倔倰", "俄俠俟俞俸俹俺俻倖倕倔倰", "侩促俄俟俞保俷俸俹俺倕倔倓倯倰", "促俞保俷俸俹倔倓", "係保俜俶俷俸", "俜", "", "", "")
            if k < 508:
                return ("", "", "俻", "俠俼俻俺倖", "俠俼俻俺倖", "俅俟俠信俼俻俺俹倕倖倗倱", "俅俟俠俻俺俹倕倖倱", "俄俞俟俺俹俸倔倕倰", "俞俹俸倔", "保俸俷", "", "")
            if k < 509:
                return ("", "", "俼", "信俻俼俽倗", "信俻俼俽倗", "俆信俠俺俻俼倗倖倲", "俠俺俻倖", "俟俹俺倕", "俹", "俸")
            return ("", "", "俽", "俢俾俽俼倘", "俢俽俼倘", "信俼俻倗", "俻", "俺")
        if k < 522:
            if k < 517:
                if k < 514:
                    if k < 511:
                        return ("", "", "俾", "俣俽俾候", "俽", "俼")
                    return ("", "", "俿", "俾")
                if k < 515:
                    return ("", "", "倂", "倃")
                if k < 516:
                    return ("", "", "倃", "俨倃倄倞", "倄", "倅")
                return ("", "", "倄", "俩倅倄倃借", "俩倅倄借", "俪倆倅倠", "倆", "倇")
            if k < 519:
                if k < 518:
                    return ("", "", "倅", "俪倄倅倆倠", "俪倄倅倆倠", "俏俫俪倅倆倇倡倠倻", "俫倆倇倡", "俬倇倈倢", "倈", "")
                return ("", "", "倆", "俫倇倆倅倡", "俫倇倆倅倡", "俐俪俫俬倈倇倆倅倠倡倢值", "俐俫俬倈倇倆倡倢值", "俑俬俭倉倈倇倢倣", "俭倉倈", "修", "", "")
            if k < 520:
                return ("", "", "倇", "俬倆倇倈倢", "俬倆倇倈倢", "俑俭俬俫倅倆倇倈倉倣倢倡倽", "俑俭俬俫倆倇倈倉倣倢倡倽", "侶俑俒修俭俬倇倈倉倊値倣倢", "俒修俭倈倉倊", "俓俯修", "", "", "", "")
            if k < 521:
                return ("", "", "倈", "俭倇倈倉倣", "俭倇倈倉倣", "俒修俭俬倆倇倈倉倊値倣倢倾", "俒修俭俬倆倇倈倉倊値倣倢倾", "侷俑俒俓俯修俭俬倇倈倉倊個倥値倣倢", "侷俒俓俯修俭倈倉倊個", "侸俓俔俰俯修", "俔", "", "", "")
            return ("", "", "倉", "倈修倉値倊", "倈修倉値倊", "倇倣倈俭俓修倉値倿倥倊俯個", "倇倣倈俭俓修倉値倿倥倊俯個", "俬倇倢倣倈俭俒侸俓修倉値倥倊俯俔俰個倦倌", "倈俭俒侸俓修倉倊俯俔俰個倌", "依侸俓修俯俔侹俕俰俱", "俔侹俕", "侺", "", "")
        if k < 527:
            if k < 524:
                if k < 523:
                    return ("", "", "倊", "倉倥倊俯個", "倉倥倊俯個", "倈修倉値偀倥倊俯俔俰個倦倌", "倈修倉値偀倥倊俯俔俰個倦倌", "倇倣倈俭俓修倉値倥倊俯俔侹俕俰個倦倧倌俱倍", "倈俭俓修倉倊俯俔侹俕俰個倌俱倍", "侸俓修俯俔侹侞侺俕俰俱俖俲", "俔侹侞侺俕俖", "侟侺侻", "", "")
                return ("", "", "個", "倊倦個俰倌", "倊倦個俰倌", "倉俯倊倥偁倦個俰俕俱倌倧倍", "倉俯倊倥偁倦個俰俕俱倌倧倍", "倈値倉修俔俯倊倥倦個俰俕侺俖俱倌倧倨倍俲倎", "倈倉修俔俯倊個俰俕侺俖俱倌倍俲倎", "修俓侹俔俯俰俕侺侟侻俖俱俲俗俳", "侹俔俕侺侟侻俖俗", "侺侟侄侠侻侼", "侠", "")
            if k < 525:
                return ("", "", "倌", "個倧倌俱倍", "個倧倌俱倍", "倊俰個倦偂倧倌俱俖俲倍倨倎", "倊俰個倦偂倧倌俱俖俲倍倨倎", "倉倥倊俯俕俰個倦倧倌俱俖侻俗俲倍倨倩倎俳倏", "倉倊俯俕俰個倌俱俖侻俗俲倍倎俳倏", "修俯俔侺俕俰俱俖侻侠侼俗俲俳俘俴", "俔侺俕俖侻侠侼俗俘", "侟侺侻侠侅価侼侽", "侠侅価", "來")
            if k < 526:
                return ("", "", "倍", "倌俲倍倨倎", "倌俲倍倨倎", "個倧倌俱俗俲倍倨偃倩倎俳倏", "個倧倌俱俗俲倍倨偃倩倎俳倏", "倊俰個倦倧倌俱俖侼俗俲倍倨倩倎俳俘俴倏倪倐", "倊俰個倌俱俖侼俗俲倍倎俳俘俴倏倐", "俯俕俰俱俖侻価侼俗俲俳俘侽俙俴俵", "俕俖侻価侼俗俘侽俙", "侺侻侠來価侼侽侢侾", "侠來価侢", "佫來侇")
            return ("", "", "倎", "倍俳倎倩倏", "倍俳倎倩倏", "倌倨倍俲俘俳倎倩偄倪倏俴倐", "倌倨倍俲俘俳倎倩偄倪倏俴倐", "個俱倌倧倨倍俲俗侽俘俳倎倩倪倏俴俙俵倐倫們", "個俱倌倍俲俗侽俘俳倎倏俴俙俵倐們", "俰俖俱俲俗侼侢侽俘俳俴俙侾俚俵俶", "俖俗侼侢侽俘俙侾俚", "侻侼価侇侢侽侾侣便", "価侇侢侣", "來佬侇侈")
        if k < 529:
            if k < 528:
                return ("", "", "倏", "倎俴倏倪倐", "倎俴倏倪倐", "倍倩倎俳俙俴倏倪偅倫倐俵們", "倍倩倎俳俙俴倏倪偅倫倐俵們", "倌俲倍倨倩倎俳俘侾俙俴倏倪倫倐俵俚俶們倬倒", "倌俲倍倎俳俘侾俙俴倏倐俵俚俶們倒", "俱俗俲俳俘侽侣侾俙俴俵俚便俛俶俷", "俗俘侽侣侾俙俚便俛", "侼侽侢侈侣侾便侤俀", "侢侈侣侤", "侇佭侈")
            return ("", "", "倐", "倏倫倐俵們", "倏倫倐俵們", "倎俴倏倪偆倫倐俵俚俶們倬倒", "倎俴倏倪偆倫倐俵俚俶們倬倒", "倍倩倎俳俙俴倏倪倫倐俵俚便俛俶們倬倭倒俷倓", "倍倎俳俙俴倏倐俵俚便俛俶們倒俷倓", "俲俳俘侾俙俴俵俚便侤俀俛俶俷俜俸", "俘侾俙俚便侤俀俛俜", "侽侣侾便侤侉侥俀", "侣侤侉", "侈")
        if k < 530:
            return ("", "", "們", "倐倬們俶倒", "倐倬們俶倒", "倏俵倐倫假倬們俶俛俷倒倭倓", "倏俵倐倫假倬們俶俛俷倒倭倓", "倎倪倏俴俚俵倐倫倬們俶俛俀俜俷倒倭倮倓俸倔", "倎倏俴俚俵倐們俶俛俀俜俷倒倓俸倔", "俳俴俙便俚俵俶俛俀侥俁俜俷俸保", "俙便俚俛俀侥俁俜", "侾侤便俀侥侊", "侤", "")
        if k < 531:
            return ("", "", "倒", "們倭倒俷倓", "們倭倒俷倓", "倐俶們倬偈倭倒俷俜俸倓倮倔", "倐俶們倬偈倭倒俷俜俸倓倮倔", "倏倫倐俵俛俶們倬倭倒俷俜俁保俸倓倮倯倔俹倕", "倏倐俵俛俶們倒俷俜俁保俸倓倔俹", "俴俵俚俀俛俶俷俜俁侦係保俸", "俚俀俛俜俁侦", "便侥俀", "", "")
        return ("", "", "倓", "倒俸倓倮倔", "倒俸倓倮倔", "們倭倒俷保俸倓倮偉倯倔俹倕", "們倭倒俷保俸倓倮偉倯倔俹倕", "倐俶們倬倭倒俷俜係保俸倓倮倯倔俹俞俺倕倰", "倐俶們倒俷俜係保俸倓倔俹俞", "俵俛俶俷俜俁侧係保俸", "俛俜俁", "俀", "", "")
    if k < 616:
        if k < 575:
            if k < 553:
                if k < 543:
                    if k < 536:
                        if k < 534:
                            if k < 533:
                                return ("", "", "倔", "俹倓倔倕倯", "俹倓倔倕倯", "俞俺俹俸倒倓倔倕倖倰倯倮偊", "俞俺俹俸倒倓倔倕倖倰倯倮偊", "促保俞俟俺俹俸俷們倒倓倔倕倰倯倮倭", "促保俞俹俸俷們倒倓倔", "係俜保俸俷俶", "俜", "", "", "")
                            return ("", "", "倕", "俺倔倕倖倰", "俺倔倕倖倰", "俟俻俺俹倓倔倕倖倗倱倰倯偋", "俟俻俺俹倓倔倕倖倱倰倯偋", "俄俞俟俺俹俸倒倓倔倕倰倯倮", "俞俹俸倒倓倔", "保俸俷", "", "", "", "")
                        if k < 535:
                            return ("", "", "倖", "俻倗倖倕倱", "俻倗倖倕倱", "俠俺俻俼倗倖倕倔倰倱倲偌", "俠俺俻倖倕倔倰倱偌", "俟俹俺倕倔倓倯倰", "俹倔倓", "俸", "", "")
                        return ("", "", "倗", "俼倖倗倘倲", "俼倖倗倘倲", "信俼俻倕倖倗倲倱偍", "俻倕倖倱", "俺倔倕倰", "倔", "")
                    if k < 538:
                        if k < 537:
                            return ("", "", "倘", "俽候倘倗倳", "俽倘倗倳", "俼倗倖倲", "倖", "倕")
                        return ("", "", "候", "俾倘候倴", "倘", "倗")
                    if k < 541:
                        return ("", "", "倚", "候")
                    if k < 542:
                        return ("", "", "倝", "倞")
                    return ("", "", "倞", "倃倞借倹", "借", "倠")
                if k < 548:
                    if k < 545:
                        if k < 544:
                            return ("", "", "借", "倄倠借倞债", "倄倠借债", "倅倡倠倻", "倡", "倢")
                        return ("", "", "倠", "倅借倠倡倻", "倅借倠倡倻", "俪倆倅倠倡倢值倻偖", "倆倡倢值", "倇倢倣", "", "")
                    if k < 546:
                        return ("", "", "倡", "倆倢倡倠值", "倆倢倡倠值", "俫倅倆倇倣倢倡倠倻值倽偗", "俫倆倇倣倢倡值倽", "俬倇倈値倣倢", "倈", "", "", "")
                    if k < 547:
                        return ("", "", "倢", "倇倡倢倣倽", "倇倡倢倣倽", "俬倈倇倆倠倡倢倣値倾倽值偘", "俬倈倇倆倡倢倣値倾倽值", "俑俬俭倉倈倇倢倣値倥", "俭倉倈", "修", "", "", "", "")
                    return ("", "", "倣", "倢倈倣倾値", "倢倈倣倾値", "倡倽倢倇俭倈倣倾偙倿値倉倥", "倡倽倢倇俭倈倣倾倿値倉倥", "倢倇俬俒俭倈倣値倉修倊倥倦", "俒俭倈倉修倊", "修俓俯", "", "", "", "")
                if k < 550:
                    if k < 549:
                        return ("", "", "値", "倣倉値倿倥", "倣倉値倿倥", "倢倾倣倈修倉値倿做偀倥倊倦", "倢倾倣倈修倉値倿偀倥倊倦", "倇倢倣倈俭俓修倉値倥倊俯個倦倧", "倈俭俓修倉倊俯個", "侸俓修俯俔俰", "俔", "", "", "")
                    return ("", "", "倥", "値偀倥倊倦", "値偀倥倊倦", "倣倉値倿偛偀倥倊俯個倦偁倧", "倣倉値倿偀倥倊俯個倦偁倧", "倢倣倈修倉値倥倊俯俔俰個倦倧倌倨", "倈修倉倊俯俔俰個倌", "俓修俯俔侹俕俰俱", "俔侹俕", "侺", "", "")
                if k < 551:
                    return ("", "", "倦", "倥偁倦個倧", "倥偁倦個倧", "値倊倥偀停偁倦個俰倌倧偂倨", "値倊倥偀偁倦個俰倌倧偂倨", "倣値倉俯倊倥倦個俰俕俱倌倧倨倍倩", "倉俯倊個俰俕俱倌倍", "修俔俯俰俕侺俖俱俲", "俔俕侺俖", "侺侟侻", "", "")
                if k < 552:
                    return ("", "", "倧", "倦偂倧倌倨", "倦偂倧倌倨", "倥個倦偁偝偂倧倌俱倍倨偃倩", "倥個倦偁偂倧倌俱倍倨偃倩", "値倥倊俰個倦倧倌俱俖俲倍倨倩倎倪", "倊俰個倌俱俖俲倍倎", "俯俕俰俱俖侻俗俲俳", "俕俖侻俗", "侺侻侠侼", "侠", "")
                return ("", "", "倨", "倧倍倨偃倩", "倧倍倨偃倩", "倦偂倧倌俲倍倨偃偞偄倩倎倪", "倦偂倧倌俲倍倨偃偄倩倎倪", "倥個倦倧倌俱俗俲倍倨倩倎俳倏倪倫", "個倌俱俗俲倍倎俳倏", "俰俱俖侼俗俲俳俘俴", "俖侼俗俘", "侻価侼侽", "価", "來")
            if k < 563:
                if k < 558:
                    if k < 555:
                        if k < 554:
                            return ("", "", "倩", "倨倎倩偄倪", "倨倎倩偄倪", "倧偃倨倍俳倎倩偄偟偅倪倏倫", "倧偃倨倍俳倎倩偄偅倪倏倫", "倦倌倧倨倍俲俘俳倎倩倪倏俴倐倫倬", "倌倍俲俘俳倎倏俴倐", "俱俲俗侽俘俳俴俙俵", "俗侽俘俙", "侼侢侽侾", "侢", "侇")
                        return ("", "", "倪", "倩倏倪偅倫", "倩倏倪偅倫", "倨偄倩倎俴倏倪偅偠偆倫倐倬", "倨偄倩倎俴倏倪偅偆倫倐倬", "倧倍倨倩倎俳俙俴倏倪倫倐俵們倬倭", "倍倎俳俙俴倏倐俵們", "俲俳俘侾俙俴俵俚俶", "俘侾俙俚", "侽侣侾便", "侣", "侈")
                    if k < 556:
                        return ("", "", "倫", "倪偆倫倐倬", "倪偆倫倐倬", "倩倏倪偅偡偆倫倐俵們倬假倭", "倩倏倪偅偆倫倐俵們倬假倭", "倨倩倎俴倏倪倫倐俵俚俶們倬倭倒倮", "倎俴倏倐俵俚俶們倒", "俳俙俴俵俚便俛俶俷", "俙俚便俛", "侾便侤俀", "侤", "")
                    if k < 557:
                        return ("", "", "倬", "倫假倬們倭", "倫假倬們倭", "倪倐倫偆偢假倬們俶倒倭偈倮", "倪倐倫偆假倬們俶倒倭偈倮", "倩倪倏俵倐倫倬們俶俛俷倒倭倮倓倯", "倏俵倐們俶俛俷倒倓", "俴俚俵俶俛俀俜俷俸", "俚俛俀俜", "便俀侥", "", "")
                    return ("", "", "倭", "倬偈倭倒倮", "倬偈倭倒倮", "倫們倬假偣偈倭倒俷倓倮偉倯", "倫們倬假偈倭倒俷倓倮偉倯", "倪倫倐俶們倬倭倒俷俜俸倓倮倯倔倰", "倐俶們倒俷俜俸倓倔", "俵俛俶俷俜俁保俸", "俛俜俁", "俀", "", "")
                if k < 560:
                    if k < 559:
                        return ("", "", "倮", "倭倓倮偉倯", "倭倓倮偉倯", "倬偈倭倒俸倓倮偉偤偊倯倔倰", "倬偈倭倒俸倓倮偉偊倯倔倰", "倫們倬倭倒俷保俸倓倮倯倔俹倕倰", "們倒俷保俸倓倔俹", "俶俷俜係保俸", "俜", "", "", "")
                    return ("", "", "倯", "倮倔倯偊倰", "倮倔倯偊倰", "倭偉倮倓俹倔倯偊健偋倰倕倱", "倭偉倮倓俹倔倯偊偋倰倕倱", "倬倒倭倮倓俸俞俹倔倯倰倕俺", "倒倓俸俞俹倔", "俷俸保", "", "", "", "")
                if k < 561:
                    return ("", "", "倰", "倕倯倰倱偋", "倕倯倰倱偋", "俺倖倕倔倮倯倰倱倲偌偋偊偦", "俺倖倕倔倮倯倰倱偌偋偊", "俟俹俺倕倔倓倭倮倯倰", "俹倔倓", "俸", "", "", "", "")
                if k < 562:
                    return ("", "", "倱", "倖倲倱倰偌", "倖倲倱倰偌", "俻倕倖倗倲倱倰倯偋偌偍偧", "俻倕倖倱倰倯偋偌", "俺倔倕倰倯倮", "倔", "", "", "")
                return ("", "", "倲", "倗倱倲倳偍", "倗倱倲倳偍", "俼倗倖倰倱倲偍偌偨", "倖倰倱偌", "倕倯倰", "", "")
            if k < 570:
                if k < 565:
                    if k < 564:
                        return ("", "", "倳", "倘倴倳倲偎", "倘倳倲偎", "倗倲倱偍", "倱", "倰")
                    return ("", "", "倴", "候倳倴偏", "倳", "倲")
                if k < 568:
                    return ("", "", "倵", "倴")
                if k < 569:
                    return ("", "", "倸", "倹")
                return ("", "", "倹", "倞倹债偔", "债", "倻")
            if k < 572:
                if k < 571:
                    return ("", "", "债", "借倻债倹偕", "借倻债偕", "倠值倻偖", "值", "")
                return ("", "", "倻", "倠债倻值偖", "倠债倻值偖", "倅倡倠倻值倽偗偖", "倡值倽", "倢", "", "")
            if k < 573:
                return ("", "", "值", "倡倽值倻偗", "倡倽值倻偗", "倆倠倡倢倾倽值倻偖偗偘", "倆倡倢倾倽值", "倇倢倣", "", "", "", "")
            if k < 574:
                return ("", "", "倽", "值倢倽偘倾", "值倢倽偘倾", "倻偗值倡倇倢倽偘偙倾倣倿", "值倡倇倢倽倾倣倿", "俬倇倢倣倈値", "倈", "", "", "")
            return ("", "", "倾", "倽倣倾偙倿", "倽倣倾偙倿", "值偘倽倢倈倣倾偙做倿値偀", "值倽倢倈倣倾倿値偀", "倢倇俭倈倣値倉倥", "俭倈倉", "修", "", "")
        if k < 596:
            if k < 584:
                if k < 579:
                    if k < 577:
                        if k < 576:
                            return ("", "", "倿", "倾値倿做偀", "倾値倿做偀", "倽偙倾倣倉値倿做偛偀倥偁", "倽倾倣倉値倿偀倥偁", "倢倣倈修倉値倥倊倦", "倈修倉倊", "俓修俯", "", "")
                        return ("", "", "偀", "倿偛偀倥偁", "倿偛偀倥偁", "倾値倿做偛偀倥倊倦偁停偂", "倾値倿偀倥倊倦偁偂", "倣倉値倥倊俯個倦倧", "倉倊俯個", "修俯俔俰", "俔", "")
                    if k < 578:
                        return ("", "", "偁", "偀停偁倦偂", "偀停偁倦偂", "倿倥偀偛停偁倦個倧偂偝偃", "倿倥偀偁倦個倧偂偃", "値倊倥倦個俰倌倧倨", "倊個俰倌", "俯俰俕俱", "俕", "侺")
                    return ("", "", "偂", "偁偝偂倧偃", "偁偝偂倧偃", "偀倦偁停偝偂倧倌倨偃偞偄", "偀倦偁偂倧倌倨偃偄", "倥個倦倧倌俱倍倨倩", "個倌俱倍", "俰俱俖俲", "俖", "侻")
                if k < 581:
                    if k < 580:
                        return ("", "", "偃", "偂倨偃偞偄", "偂倨偃偞偄", "偁偝偂倧倍倨偃偞偟偄倩偅", "偁偂倧倍倨偃偄倩偅", "倦倧倌俲倍倨倩倎倪", "倌俲倍倎", "俱俗俲俳", "俗", "侼")
                    return ("", "", "偄", "偃倩偄偟偅", "偃倩偄偟偅", "偂偞偃倨倎倩偄偟偠偅倪偆", "偂偃倨倎倩偄偅倪偆", "倧倨倍俳倎倩倪倏倫", "倍俳倎倏", "俲俘俳俴", "俘", "侽")
                if k < 582:
                    return ("", "", "偅", "偄倪偅偠偆", "偄倪偅偠偆", "偃偟偄倩倏倪偅偠偡偆倫假", "偃偄倩倏倪偅偆倫假", "倨倩倎俴倏倪倫倐倬", "倎俴倏倐", "俳俙俴俵", "俙", "侾")
                if k < 583:
                    return ("", "", "偆", "偅偡偆倫假", "偅偡偆倫假", "偄倪偅偠偡偆倫倐倬假偢偈", "偄倪偅偆倫倐倬假偈", "倩倏倪倫倐俵們倬倭", "倏倐俵們", "俴俵俚俶", "俚", "便")
                return ("", "", "假", "偆偢假倬偈", "偆偢假倬偈", "偅倫偆偡偢假倬們倭偈偣偉", "偅倫偆假倬們倭偈偉", "倪倐倫倬們俶倒倭倮", "倐們俶倒", "俵俶俛俷", "俛", "俀")
            if k < 589:
                if k < 586:
                    if k < 585:
                        return ("", "", "偈", "假偣偈倭偉", "假偣偈倭偉", "偆倬假偢偣偈倭倒倮偉偤偊", "偆倬假偈倭倒倮偉偊", "倫們倬倭倒俷倓倮倯", "們倒俷倓", "俶俷俜俸", "俜", "")
                    return ("", "", "偉", "偈偤偉倮偊", "偈偤偉倮偊", "假倭偈偣偤偉倮倓倯偊健偋", "假倭偈偉倮倓倯偊偋", "倬倒倭倮倓俸倔倯倰", "倒倓俸倔", "俷俸保", "", "")
                if k < 587:
                    return ("", "", "偊", "偉健偊倯偋", "偉健偊倯偋", "偈倮偉偤健偊倯倔倰偋偦偌", "偈倮偉偊倯倔倰偋偌", "倭倓倮倯倔俹倕倰", "倓倔俹", "俸", "", "")
                if k < 588:
                    return ("", "", "偋", "偊偦偋倰偌", "偊偦偋倰偌", "偉倯偊健偦偋倰倕倱偌偧偍", "偉倯偊偋倰倕倱偌", "倮倔倯倰倕俺", "倔", "", "", "")
                return ("", "", "偌", "倱偍偌偋偧", "倱偍偌偋偧", "倖倰倱倲偍偌偋偊偦偧偨", "倖倰倱偌偋偊", "倕倯倰", "", "", "", "")
            if k < 591:
                if k < 590:
                    return ("", "", "偍", "倲偌偍偎偨", "倲偌偍偎偨", "倗倲倱偋偌偍偨偧", "倱偋偌", "倰", "", "")
                return ("", "", "偎", "倳偏偎偍偩", "倳偎偍偩", "倲偍偌偨", "偌", "")
            if k < 592:
                return ("", "", "偏", "倴偎偏偪", "偎", "偍")
            if k < 595:
                return ("", "", "偐", "偏")
            return ("", "", "偓", "偔")
        if k < 606:
            if k < 601:
                if k < 598:
                    if k < 597:
                        return ("", "", "偔", "倹偔偕偯", "偕", "偖")
                    return ("", "", "偕", "债偖偕偔偰", "债偖偕偰", "倻偗偖", "", "")
                if k < 599:
                    return ("", "", "偖", "倻偕偖偗偱", "倻偕偖偗偱", "倠值倻偖偗偘", "值", "", "", "")
                if k < 600:
                    return ("", "", "偗", "偖偲偗值偘", "偖偲偗值偘", "倻偖偗值倡倽偘偙", "值倡倽", "倢", "", "")
                return ("", "", "偘", "偗倽偘偳偙", "偗倽偘偳偙", "偖偗值倢倽偘偙倾做", "值倢倽倾", "倇倢倣", "", "")
            if k < 603:
                if k < 602:
                    return ("", "", "偙", "偘倾偙側做", "偘倾偙側做", "偗偘倽倣倾偙做倿偛", "倽倣倾倿", "倢倈倣値", "倈", "")
                return ("", "", "做", "偙倿做偵偛", "偙倿做偵偛", "偘偙倾値倿做偛偀停", "倾値倿偀", "倣倉値倥", "倉", "修")
            if k < 604:
                return ("", "", "偛", "做偶偛偀停", "做偶偛偀停", "偙倿做偛偀倥偁停偝", "倿偀倥偁", "値倥倊倦", "倊", "俯")
            if k < 605:
                return ("", "", "停", "偛偷停偁偝", "偛偷停偁偝", "做偀偛停偁倦偂偝偞", "偀偁倦偂", "倥倦個倧", "個", "俰")
            return ("", "", "偝", "停偸偝偂偞", "停偸偝偂偞", "偛偁停偝偂倧偃偞偟", "偁偂倧偃", "倦倧倌倨", "倌", "俱")
        if k < 611:
            if k < 608:
                if k < 607:
                    return ("", "", "偞", "偝偃偞偹偟", "偝偃偞偹偟", "停偝偂倨偃偞偟偄偠", "偂倨偃偄", "倧倍倨倩", "倍", "俲")
                return ("", "", "偟", "偞偄偟偺偠", "偞偄偟偺偠", "偝偞偃倩偄偟偠偅偡", "偃倩偄偅", "倨倎倩倪", "倎", "俳")
            if k < 609:
                return ("", "", "偠", "偟偅偠偻偡", "偟偅偠偻偡", "偞偟偄倪偅偠偡偆偢", "偄倪偅偆", "倩倏倪倫", "倏", "俴")
            if k < 610:
                return ("", "", "偡", "偠偆偡偼偢", "偠偆偡偼偢", "偟偠偅倫偆偡偢假偣", "偅倫偆假", "倪倐倫倬", "倐", "俵")
            return ("", "", "偢", "偡假偢偽偣", "偡假偢偽偣", "偠偡偆倬假偢偣偈偤", "偆倬假偈", "倫們倬倭", "們", "俶")
        if k < 613:
            if k < 612:
                return ("", "", "偣", "偢偈偣偾偤", "偢偈偣偾偤", "偡偢假倭偈偣偤偉健", "假倭偈偉", "倬倒倭倮", "倒", "俷")
            return ("", "", "偤", "偣偉偤偿健", "偣偉偤偿健", "偢偣偈倮偉偤健偊偦", "偈倮偉偊", "倭倓倮倯", "倓", "俸")
        if k < 614:
            return ("", "", "健", "偤偊健傀偦", "偤偊健傀偦", "偣偤偉倯偊健偦偋偧", "偉倯偊偋", "倮倔倯倰", "倔", "")
        if k < 615:
            return ("", "", "偦", "健偋偦傁偧", "健偋偦傁偧", "偤健偊倰偋偦偧偌偨", "偊倰偋偌", "倯倕倰", "", "")
        return ("", "", "偧", "偦偌偧傂偨", "偦偌偧傂偨", "健偦偋倱偌偧偨偍", "偋倱偌", "倰", "", "")
    if k < 659:
        if k < 637:
            if k < 627:
                if k < 622:
                    if k < 618:
                        if k < 617:
                            return ("", "", "偨", "偍偧偨偩傃", "偍偧偨偩傃", "倲偍偌偦偧偨", "偌", "", "", "")
                        return ("", "", "偩", "偎偪偩偨傄", "偎偩偨傄", "偍偨偧", "", "")
                    if k < 619:
                        return ("", "", "偪", "偏偩偪傅", "偩", "偨")
                    return ("", "", "偫", "偪")
                if k < 624:
                    if k < 623:
                        return ("", "", "偮", "偯")
                    return ("", "", "偯", "偔偯偰傊", "偰", "")
                if k < 625:
                    return ("", "", "偰", "偕偱偰偯傋", "偕偱偰", "偖", "", "")
                if k < 626:
                    return ("", "", "偱", "偰傌偱偖偲", "偰偱偖偲", "偖倻偗", "", "")
                return ("", "", "偲", "偱傍偲偗偳", "偱偲偗偳", "偖偗值偘", "值", "")
            if k < 632:
                if k < 629:
                    if k < 628:
                        return ("", "", "偳", "偲偘偳傎側", "偲偘偳側", "偗倽偘偙", "倽", "倢")
                    return ("", "", "側", "偳偙側傏偵", "偳偙側偵", "偘倾偙做", "倾", "倣")
                if k < 630:
                    return ("", "", "偵", "側做偵傐偶", "側做偵偶", "偙倿做偛", "倿", "値")
                if k < 631:
                    return ("", "", "偶", "偵傑偶偛偷", "偵偶偛偷", "做偛偀停", "偀", "倥")
                return ("", "", "偷", "偶傒偷停偸", "偶偷停偸", "偛停偁偝", "偁", "倦")
            if k < 634:
                if k < 633:
                    return ("", "", "偸", "偷傓偸偝偹", "偷偸偝偹", "停偝偂偞", "偂", "倧")
                return ("", "", "偹", "偸傔偹偞偺", "偸偹偞偺", "偝偞偃偟", "偃", "倨")
            if k < 635:
                return ("", "", "偺", "偹傕偺偟偻", "偹偺偟偻", "偞偟偄偠", "偄", "倩")
            if k < 636:
                return ("", "", "偻", "偺傖偻偠偼", "偺偻偠偼", "偟偠偅偡", "偅", "倪")
            return ("", "", "偼", "偻傗偼偡偽", "偻偼偡偽", "偠偡偆偢", "偆", "倫")
        if k < 649:
            if k < 642:
                if k < 639:
                    if k < 638:
                        return ("", "", "偽", "偼傘偽偢偾", "偼偽偢偾", "偡偢假偣", "假", "倬")
                    return ("", "", "偾", "偽備偾偣偿", "偽偾偣偿", "偢偣偈偤", "偈", "倭")
                if k < 640:
                    return ("", "", "偿", "偾傚偿偤傀", "偾偿偤傀", "偣偤偉健", "偉", "倮")
                if k < 641:
                    return ("", "", "傀", "偿傛傀健傁", "偿傀健傁", "偤健偊偦", "偊", "倯")
                return ("", "", "傁", "傀傜傁偦傂", "傀傁偦傂", "健偦偋偧", "偋", "倰")
            if k < 644:
                if k < 643:
                    return ("", "", "傂", "傁傝傂偧傃", "傁傂偧傃", "偦偧偌偨", "偌", "")
                return ("", "", "傃", "傂傞傃偨傄", "傂傃偨傄", "偧偨偍", "", "")
            if k < 645:
                return ("", "", "傄", "偩傅傄傃傟", "偩傄傃", "偨", "", "")
            if k < 646:
                return ("", "", "傅", "偪傄傅傠", "傄", "")
            return ("", "", "傆", "傅")
        if k < 654:
            if k < 651:
                if k < 650:
                    return ("", "", "傉", "傊")
                return ("", "", "傊", "偯傊傋", "", "")
            if k < 652:
                return ("", "", "傋", "傊傋偰傌", "偰", "")
            if k < 653:
                return ("", "", "傌", "傋傌偱傍", "偱", "偖")
            return ("", "", "傍", "傌傍偲傎", "偲", "偗")
        if k < 656:
            if k < 655:
                return ("", "", "傎", "傍偳傎傏", "偳", "偘")
            return ("", "", "傏", "傎側傏傐", "側", "偙")
        if k < 657:
            return ("", "", "傐", "傏偵傐傑", "偵", "做")
        if k < 658:
            return ("", "", "傑", "傐偶傑傒", "偶", "偛")
        return ("", "", "傒", "傑偷傒傓", "偷", "停")
    if k < 681:
        if k < 669:
            if k < 664:
                if k < 661:
                    if k < 660:
                        return ("", "", "傓", "傒偸傓傔", "偸", "偝")
                    return ("", "", "傔", "傓偹傔傕", "偹", "偞")
                if k < 662:
                    return ("", "", "傕", "傔偺傕傖", "偺", "偟")
                if k < 663:
                    return ("", "", "傖", "傕偻傖傗", "偻", "偠")
                return ("", "", "傗", "傖偼傗傘", "偼", "偡")
            if k < 666:
                if k < 665:
                    return ("", "", "傘", "傗偽傘備", "偽", "偢")
                return ("", "", "備", "傘偾備傚", "偾", "偣")
            if k < 667:
                return ("", "", "傚", "備偿傚傛", "偿", "偤")
            if k < 668:
                return ("", "", "傛", "傚傀傛傜", "傀", "健")
            return ("", "", "傜", "傛傁傜傝", "傁", "偦")
        if k < 676:
            if k < 671:
                if k < 670:
                    return ("", "", "傝", "傜傂傝傞", "傂", "偧")
                return ("", "", "傞", "傝傃傞傟", "傃", "偨")
            if k < 672:
                return ("", "", "傟", "傞傄傟傠", "傄", "")
            if k < 673:
                return ("", "", "傠", "傅傟傠", "", "")
            return ("", "", "傡", "傠")
        if k < 678:
            if k < 677:
                return ("", "", "傤", "")
            return ("", "", "傥", "傊")
        if k < 679:
            return ("", "", "傦", "傋")
        if k < 680:
            return ("", "", "傧", "傌")
        return ("", "", "储", "傍")
    if k < 691:
        if k < 686:
            if k < 683:
                if k < 682:
                    return ("", "", "傩", "傎")
                return ("", "", "傪", "傏")
            if k < 684:
                return ("", "", "傫", "傐")
            if k < 685:
                return ("", "", "催", "傑")
            return ("", "", "傭", "傒")
        if k < 688:
            if k < 687:
                return ("", "", "傮", "傓")
            return ("", "", "傯", "傔")
        if k < 689:
            return ("", "", "傰", "傕")
        if k < 690:
            return ("", "", "傱", "傖")
        return ("", "", "傲", "傗")
    if k < 696:
        if k < 693:
            if k < 692:
                return ("", "", "傳", "傘")
            return ("", "", "傴", "備")
        if k < 694:
            return ("", "", "債", "傚")
        if k < 695:
            return ("", "", "傶", "傛")
        return ("", "", "傷", "傜")
    if k < 698:
        if k < 697:
            return ("", "", "傸", "傝")
        return ("", "", "傹", "傞")
    if k < 699:
        return ("", "", "傺", "傟")
    if k < 700:
        return ("", "", "傻", "傠")
    return ("", "", "傼", "")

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
    packed = cur_x * 55 + cur_y

    if wi < dig_n:
        if cur_x != ex or cur_y != ey:
            packed = mc_go(ex * 55 + ey, packed)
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
            x, y, dest = PYR_XY[row[j]]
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
            ac.append((x,y,dest))
        ce = len(ac)
        if not ce:
            continue
        cs = 0
        if first:
            first = False
            fx, fy, first_pos = ac[0]
            for tx, ty, target in ac:
                if not ((tx+ty)%2):
                    fx = tx
                    fy = ty
                    first_pos = target
                    break
            fh_cur = L - 1
            if packed != first_pos:
                packed = mc_go(first_pos, packed)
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
            px, py, dest = ac[cs]
            if packed != dest:
                packed = mc_go(dest, packed)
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
            ax0, ay0, pos0 = ac[cs]
            ax1, ay1, pos1 = ac[ce - 1]
            if mc_dist(pos1, packed) < mc_dist(pos0, packed):
                w_rng = range(ce - 1, cs - 1, -1)
                b_rng = range(cs, ce)
            else:
                w_rng = range(cs, ce)
                b_rng = range(ce - 1, cs - 1, -1)
            for j in w_rng:
                px, py, dest = ac[j]
                if (px + py) % 2:
                    continue
                if packed != dest:
                    packed = mc_go(dest, packed)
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
                px, py, dest = ac[j]
                if not ((px + py) % 2):
                    continue
                if packed != dest:
                    packed = mc_go(dest, packed)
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
    mc_go(tx * 55 + ty, cx * 55 + cy)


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


# ====================================================================
# Movement utilities | World size: 27
# ====================================================================

# mc_go | nextgen | packed | 3-7 ticks
def mc_go(destination, current=get_pos_x() * 55 + get_pos_y()):
    for direction in mc_world27_direction_policy[destination - current]:
        move(direction)
    return destination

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
mc_n5 = (mc_n,mc_n,mc_n,mc_n,mc_n)
mc_n6 = (mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_n7 = (mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_n8 = (mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_n9 = (mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_n10 = (mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_n11 = (mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_n12 = (mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_n13 = (mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_s13 = (mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s12 = (mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s11 = (mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s10 = (mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s9 = (mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s8 = (mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s7 = (mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s6 = (mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s5 = (mc_s,mc_s,mc_s,mc_s,mc_s)
mc_s4 = (mc_s,mc_s,mc_s,mc_s)
mc_s3 = (mc_s,mc_s,mc_s)
mc_s2 = (mc_s,mc_s)
mc_s1 = (mc_s,)
mc_e1n1 = (mc_e,mc_n)
mc_e1n2 = (mc_e,mc_n,mc_n)
mc_e1n3 = (mc_e,mc_n,mc_n,mc_n)
mc_e1n4 = (mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e1n5 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1n6 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1n7 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1n8 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1n9 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1n10 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1n11 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1n12 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1n13 = (mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e1s13 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s12 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s11 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s10 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s9 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s8 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s7 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s6 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s5 = (mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e1s4 = (mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e1s3 = (mc_e,mc_s,mc_s,mc_s)
mc_e1s2 = (mc_e,mc_s,mc_s)
mc_e1s1 = (mc_e,mc_s)
mc_e2n1 = (mc_e,mc_e,mc_n)
mc_e2n2 = (mc_e,mc_e,mc_n,mc_n)
mc_e2n3 = (mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e2n4 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e2n5 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2n6 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2n7 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2n8 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2n9 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2n10 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2n11 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2n12 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2n13 = (mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e2s13 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s12 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s11 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s10 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s9 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s8 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s7 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s6 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s5 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e2s4 = (mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e2s3 = (mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e2s2 = (mc_e,mc_e,mc_s,mc_s)
mc_e2s1 = (mc_e,mc_e,mc_s)
mc_e3n1 = (mc_e,mc_e,mc_e,mc_n)
mc_e3n2 = (mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e3n3 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e3n4 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e3n5 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3n6 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3n7 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3n8 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3n9 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3n10 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3n11 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3n12 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3n13 = (mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e3s13 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s12 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s11 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s10 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s9 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s8 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s7 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s6 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s5 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e3s4 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e3s3 = (mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e3s2 = (mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e3s1 = (mc_e,mc_e,mc_e,mc_s)
mc_e4n1 = (mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e4n2 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e4n3 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e4n4 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e4n5 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4n6 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4n7 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4n8 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4n9 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4n10 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4n11 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4n12 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4n13 = (mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e4s13 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s12 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s11 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s10 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s9 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s8 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s7 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s6 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s5 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e4s4 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e4s3 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e4s2 = (mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e4s1 = (mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e5n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e5n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e5n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e5n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e5n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e5s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e5s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e5s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e5s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e5s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e6n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e6n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e6n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e6n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e6n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e6s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e6s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e6s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e6s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e6s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e7n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e7n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e7n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e7n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e7n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e7s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e7s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e7s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e7s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e7s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e8n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e8n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e8n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e8n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e8n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e8s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e8s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e8s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e8s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e8s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e9n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e9n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e9n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e9n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e9n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e9s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e9s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e9s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e9s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e9s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e10n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e10n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e10n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e10n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e10n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e10s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e10s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e10s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e10s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e10s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e11n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e11n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e11n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e11n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e11n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e11s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e11s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e11s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e11s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e11s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e12n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e12n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e12n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e12n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e12n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e12s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e12s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e12s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e12s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e12s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_e13n1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n)
mc_e13n2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n)
mc_e13n3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n)
mc_e13n4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n)
mc_e13n5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13n6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13n7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13n8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13n9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13n10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13n11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13n12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13n13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_e13s13 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s12 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s11 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s10 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s9 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s8 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s7 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s6 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s5 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_e13s4 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s,mc_s)
mc_e13s3 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s,mc_s)
mc_e13s2 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s,mc_s)
mc_e13s1 = (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_s)
mc_w13n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w13n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w13n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w13n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w13n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w13s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w13s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w13s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w13s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w13s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w12n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w12n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w12n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w12n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w12n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w12s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w12s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w12s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w12s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w12s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w11n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w11n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w11n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w11n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w11n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w11s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w11s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w11s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w11s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w11s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w10n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w10n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w10n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w10n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w10n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w10s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w10s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w10s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w10s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w10s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w9n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w9n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w9n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w9n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w9n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w9s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w9s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w9s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w9s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w9s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w8n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w8n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w8n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w8n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w8n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w8s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w8s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w8s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w8s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w8s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w7n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w7n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w7n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w7n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w7n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w7s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w7s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w7s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w7s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w7s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w6n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w6n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w6n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w6n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w6n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w6s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w6s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w6s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w6s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w6s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w5n1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w5n2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w5n3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w5n4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w5n5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5n6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5n7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5n8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5n9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5n10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5n11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5n12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5n13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w5s13 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s12 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s11 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s10 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s9 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s8 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s7 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s6 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s5 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w5s4 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w5s3 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w5s2 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w5s1 = (mc_w,mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w4n1 = (mc_w,mc_w,mc_w,mc_w,mc_n)
mc_w4n2 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w4n3 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w4n4 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w4n5 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4n6 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4n7 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4n8 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4n9 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4n10 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4n11 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4n12 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4n13 = (mc_w,mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w4s13 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s12 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s11 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s10 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s9 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s8 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s7 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s6 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s5 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w4s4 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w4s3 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w4s2 = (mc_w,mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w4s1 = (mc_w,mc_w,mc_w,mc_w,mc_s)
mc_w3n1 = (mc_w,mc_w,mc_w,mc_n)
mc_w3n2 = (mc_w,mc_w,mc_w,mc_n,mc_n)
mc_w3n3 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w3n4 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w3n5 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3n6 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3n7 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3n8 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3n9 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3n10 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3n11 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3n12 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3n13 = (mc_w,mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w3s13 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s12 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s11 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s10 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s9 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s8 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s7 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s6 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s5 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w3s4 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w3s3 = (mc_w,mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w3s2 = (mc_w,mc_w,mc_w,mc_s,mc_s)
mc_w3s1 = (mc_w,mc_w,mc_w,mc_s)
mc_w2n1 = (mc_w,mc_w,mc_n)
mc_w2n2 = (mc_w,mc_w,mc_n,mc_n)
mc_w2n3 = (mc_w,mc_w,mc_n,mc_n,mc_n)
mc_w2n4 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w2n5 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2n6 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2n7 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2n8 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2n9 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2n10 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2n11 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2n12 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2n13 = (mc_w,mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w2s13 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s12 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s11 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s10 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s9 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s8 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s7 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s6 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s5 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w2s4 = (mc_w,mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w2s3 = (mc_w,mc_w,mc_s,mc_s,mc_s)
mc_w2s2 = (mc_w,mc_w,mc_s,mc_s)
mc_w2s1 = (mc_w,mc_w,mc_s)
mc_w1n1 = (mc_w,mc_n)
mc_w1n2 = (mc_w,mc_n,mc_n)
mc_w1n3 = (mc_w,mc_n,mc_n,mc_n)
mc_w1n4 = (mc_w,mc_n,mc_n,mc_n,mc_n)
mc_w1n5 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1n6 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1n7 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1n8 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1n9 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1n10 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1n11 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1n12 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1n13 = (mc_w,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n,mc_n)
mc_w1s13 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s12 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s11 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s10 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s9 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s8 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s7 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s6 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s5 = (mc_w,mc_s,mc_s,mc_s,mc_s,mc_s)
mc_w1s4 = (mc_w,mc_s,mc_s,mc_s,mc_s)
mc_w1s3 = (mc_w,mc_s,mc_s,mc_s)
mc_w1s2 = (mc_w,mc_s,mc_s)
mc_w1s1 = (mc_w,mc_s)
mc_world27_direction_policy = (
    mc_stay,mc_n1,mc_n2,mc_n3,mc_n4,mc_n5,mc_n6,mc_n7,mc_n8,mc_n9,mc_n10,mc_n11,mc_n12,mc_n13,mc_s13,mc_s12,mc_s11,mc_s10,mc_s9,mc_s8,mc_s7,mc_s6,mc_s5,mc_s4,mc_s3,mc_s2,mc_s1,mc__,mc__,mc_e1n1,mc_e1n2,mc_e1n3,mc_e1n4,mc_e1n5,mc_e1n6,mc_e1n7,mc_e1n8,mc_e1n9,mc_e1n10,mc_e1n11,mc_e1n12,mc_e1n13,mc_e1s13,mc_e1s12,mc_e1s11,mc_e1s10,mc_e1s9,mc_e1s8,mc_e1s7,mc_e1s6,mc_e1s5,mc_e1s4,mc_e1s3,mc_e1s2,mc_e1s1,
    (mc_e,),mc_e1n1,mc_e1n2,mc_e1n3,mc_e1n4,mc_e1n5,mc_e1n6,mc_e1n7,mc_e1n8,mc_e1n9,mc_e1n10,mc_e1n11,mc_e1n12,mc_e1n13,mc_e1s13,mc_e1s12,mc_e1s11,mc_e1s10,mc_e1s9,mc_e1s8,mc_e1s7,mc_e1s6,mc_e1s5,mc_e1s4,mc_e1s3,mc_e1s2,mc_e1s1,mc__,mc__,mc_e2n1,mc_e2n2,mc_e2n3,mc_e2n4,mc_e2n5,mc_e2n6,mc_e2n7,mc_e2n8,mc_e2n9,mc_e2n10,mc_e2n11,mc_e2n12,mc_e2n13,mc_e2s13,mc_e2s12,mc_e2s11,mc_e2s10,mc_e2s9,mc_e2s8,mc_e2s7,mc_e2s6,mc_e2s5,mc_e2s4,mc_e2s3,mc_e2s2,mc_e2s1,
    (mc_e,mc_e),mc_e2n1,mc_e2n2,mc_e2n3,mc_e2n4,mc_e2n5,mc_e2n6,mc_e2n7,mc_e2n8,mc_e2n9,mc_e2n10,mc_e2n11,mc_e2n12,mc_e2n13,mc_e2s13,mc_e2s12,mc_e2s11,mc_e2s10,mc_e2s9,mc_e2s8,mc_e2s7,mc_e2s6,mc_e2s5,mc_e2s4,mc_e2s3,mc_e2s2,mc_e2s1,mc__,mc__,mc_e3n1,mc_e3n2,mc_e3n3,mc_e3n4,mc_e3n5,mc_e3n6,mc_e3n7,mc_e3n8,mc_e3n9,mc_e3n10,mc_e3n11,mc_e3n12,mc_e3n13,mc_e3s13,mc_e3s12,mc_e3s11,mc_e3s10,mc_e3s9,mc_e3s8,mc_e3s7,mc_e3s6,mc_e3s5,mc_e3s4,mc_e3s3,mc_e3s2,mc_e3s1,
    (mc_e,mc_e,mc_e),mc_e3n1,mc_e3n2,mc_e3n3,mc_e3n4,mc_e3n5,mc_e3n6,mc_e3n7,mc_e3n8,mc_e3n9,mc_e3n10,mc_e3n11,mc_e3n12,mc_e3n13,mc_e3s13,mc_e3s12,mc_e3s11,mc_e3s10,mc_e3s9,mc_e3s8,mc_e3s7,mc_e3s6,mc_e3s5,mc_e3s4,mc_e3s3,mc_e3s2,mc_e3s1,mc__,mc__,mc_e4n1,mc_e4n2,mc_e4n3,mc_e4n4,mc_e4n5,mc_e4n6,mc_e4n7,mc_e4n8,mc_e4n9,mc_e4n10,mc_e4n11,mc_e4n12,mc_e4n13,mc_e4s13,mc_e4s12,mc_e4s11,mc_e4s10,mc_e4s9,mc_e4s8,mc_e4s7,mc_e4s6,mc_e4s5,mc_e4s4,mc_e4s3,mc_e4s2,mc_e4s1,
    (mc_e,mc_e,mc_e,mc_e),mc_e4n1,mc_e4n2,mc_e4n3,mc_e4n4,mc_e4n5,mc_e4n6,mc_e4n7,mc_e4n8,mc_e4n9,mc_e4n10,mc_e4n11,mc_e4n12,mc_e4n13,mc_e4s13,mc_e4s12,mc_e4s11,mc_e4s10,mc_e4s9,mc_e4s8,mc_e4s7,mc_e4s6,mc_e4s5,mc_e4s4,mc_e4s3,mc_e4s2,mc_e4s1,mc__,mc__,mc_e5n1,mc_e5n2,mc_e5n3,mc_e5n4,mc_e5n5,mc_e5n6,mc_e5n7,mc_e5n8,mc_e5n9,mc_e5n10,mc_e5n11,mc_e5n12,mc_e5n13,mc_e5s13,mc_e5s12,mc_e5s11,mc_e5s10,mc_e5s9,mc_e5s8,mc_e5s7,mc_e5s6,mc_e5s5,mc_e5s4,mc_e5s3,mc_e5s2,mc_e5s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e),mc_e5n1,mc_e5n2,mc_e5n3,mc_e5n4,mc_e5n5,mc_e5n6,mc_e5n7,mc_e5n8,mc_e5n9,mc_e5n10,mc_e5n11,mc_e5n12,mc_e5n13,mc_e5s13,mc_e5s12,mc_e5s11,mc_e5s10,mc_e5s9,mc_e5s8,mc_e5s7,mc_e5s6,mc_e5s5,mc_e5s4,mc_e5s3,mc_e5s2,mc_e5s1,mc__,mc__,mc_e6n1,mc_e6n2,mc_e6n3,mc_e6n4,mc_e6n5,mc_e6n6,mc_e6n7,mc_e6n8,mc_e6n9,mc_e6n10,mc_e6n11,mc_e6n12,mc_e6n13,mc_e6s13,mc_e6s12,mc_e6s11,mc_e6s10,mc_e6s9,mc_e6s8,mc_e6s7,mc_e6s6,mc_e6s5,mc_e6s4,mc_e6s3,mc_e6s2,mc_e6s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e),mc_e6n1,mc_e6n2,mc_e6n3,mc_e6n4,mc_e6n5,mc_e6n6,mc_e6n7,mc_e6n8,mc_e6n9,mc_e6n10,mc_e6n11,mc_e6n12,mc_e6n13,mc_e6s13,mc_e6s12,mc_e6s11,mc_e6s10,mc_e6s9,mc_e6s8,mc_e6s7,mc_e6s6,mc_e6s5,mc_e6s4,mc_e6s3,mc_e6s2,mc_e6s1,mc__,mc__,mc_e7n1,mc_e7n2,mc_e7n3,mc_e7n4,mc_e7n5,mc_e7n6,mc_e7n7,mc_e7n8,mc_e7n9,mc_e7n10,mc_e7n11,mc_e7n12,mc_e7n13,mc_e7s13,mc_e7s12,mc_e7s11,mc_e7s10,mc_e7s9,mc_e7s8,mc_e7s7,mc_e7s6,mc_e7s5,mc_e7s4,mc_e7s3,mc_e7s2,mc_e7s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e),mc_e7n1,mc_e7n2,mc_e7n3,mc_e7n4,mc_e7n5,mc_e7n6,mc_e7n7,mc_e7n8,mc_e7n9,mc_e7n10,mc_e7n11,mc_e7n12,mc_e7n13,mc_e7s13,mc_e7s12,mc_e7s11,mc_e7s10,mc_e7s9,mc_e7s8,mc_e7s7,mc_e7s6,mc_e7s5,mc_e7s4,mc_e7s3,mc_e7s2,mc_e7s1,mc__,mc__,mc_e8n1,mc_e8n2,mc_e8n3,mc_e8n4,mc_e8n5,mc_e8n6,mc_e8n7,mc_e8n8,mc_e8n9,mc_e8n10,mc_e8n11,mc_e8n12,mc_e8n13,mc_e8s13,mc_e8s12,mc_e8s11,mc_e8s10,mc_e8s9,mc_e8s8,mc_e8s7,mc_e8s6,mc_e8s5,mc_e8s4,mc_e8s3,mc_e8s2,mc_e8s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e),mc_e8n1,mc_e8n2,mc_e8n3,mc_e8n4,mc_e8n5,mc_e8n6,mc_e8n7,mc_e8n8,mc_e8n9,mc_e8n10,mc_e8n11,mc_e8n12,mc_e8n13,mc_e8s13,mc_e8s12,mc_e8s11,mc_e8s10,mc_e8s9,mc_e8s8,mc_e8s7,mc_e8s6,mc_e8s5,mc_e8s4,mc_e8s3,mc_e8s2,mc_e8s1,mc__,mc__,mc_e9n1,mc_e9n2,mc_e9n3,mc_e9n4,mc_e9n5,mc_e9n6,mc_e9n7,mc_e9n8,mc_e9n9,mc_e9n10,mc_e9n11,mc_e9n12,mc_e9n13,mc_e9s13,mc_e9s12,mc_e9s11,mc_e9s10,mc_e9s9,mc_e9s8,mc_e9s7,mc_e9s6,mc_e9s5,mc_e9s4,mc_e9s3,mc_e9s2,mc_e9s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e),mc_e9n1,mc_e9n2,mc_e9n3,mc_e9n4,mc_e9n5,mc_e9n6,mc_e9n7,mc_e9n8,mc_e9n9,mc_e9n10,mc_e9n11,mc_e9n12,mc_e9n13,mc_e9s13,mc_e9s12,mc_e9s11,mc_e9s10,mc_e9s9,mc_e9s8,mc_e9s7,mc_e9s6,mc_e9s5,mc_e9s4,mc_e9s3,mc_e9s2,mc_e9s1,mc__,mc__,mc_e10n1,mc_e10n2,mc_e10n3,mc_e10n4,mc_e10n5,mc_e10n6,mc_e10n7,mc_e10n8,mc_e10n9,mc_e10n10,mc_e10n11,mc_e10n12,mc_e10n13,mc_e10s13,mc_e10s12,mc_e10s11,mc_e10s10,mc_e10s9,mc_e10s8,mc_e10s7,mc_e10s6,mc_e10s5,mc_e10s4,mc_e10s3,mc_e10s2,mc_e10s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e),mc_e10n1,mc_e10n2,mc_e10n3,mc_e10n4,mc_e10n5,mc_e10n6,mc_e10n7,mc_e10n8,mc_e10n9,mc_e10n10,mc_e10n11,mc_e10n12,mc_e10n13,mc_e10s13,mc_e10s12,mc_e10s11,mc_e10s10,mc_e10s9,mc_e10s8,mc_e10s7,mc_e10s6,mc_e10s5,mc_e10s4,mc_e10s3,mc_e10s2,mc_e10s1,mc__,mc__,mc_e11n1,mc_e11n2,mc_e11n3,mc_e11n4,mc_e11n5,mc_e11n6,mc_e11n7,mc_e11n8,mc_e11n9,mc_e11n10,mc_e11n11,mc_e11n12,mc_e11n13,mc_e11s13,mc_e11s12,mc_e11s11,mc_e11s10,mc_e11s9,mc_e11s8,mc_e11s7,mc_e11s6,mc_e11s5,mc_e11s4,mc_e11s3,mc_e11s2,mc_e11s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e),mc_e11n1,mc_e11n2,mc_e11n3,mc_e11n4,mc_e11n5,mc_e11n6,mc_e11n7,mc_e11n8,mc_e11n9,mc_e11n10,mc_e11n11,mc_e11n12,mc_e11n13,mc_e11s13,mc_e11s12,mc_e11s11,mc_e11s10,mc_e11s9,mc_e11s8,mc_e11s7,mc_e11s6,mc_e11s5,mc_e11s4,mc_e11s3,mc_e11s2,mc_e11s1,mc__,mc__,mc_e12n1,mc_e12n2,mc_e12n3,mc_e12n4,mc_e12n5,mc_e12n6,mc_e12n7,mc_e12n8,mc_e12n9,mc_e12n10,mc_e12n11,mc_e12n12,mc_e12n13,mc_e12s13,mc_e12s12,mc_e12s11,mc_e12s10,mc_e12s9,mc_e12s8,mc_e12s7,mc_e12s6,mc_e12s5,mc_e12s4,mc_e12s3,mc_e12s2,mc_e12s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e),mc_e12n1,mc_e12n2,mc_e12n3,mc_e12n4,mc_e12n5,mc_e12n6,mc_e12n7,mc_e12n8,mc_e12n9,mc_e12n10,mc_e12n11,mc_e12n12,mc_e12n13,mc_e12s13,mc_e12s12,mc_e12s11,mc_e12s10,mc_e12s9,mc_e12s8,mc_e12s7,mc_e12s6,mc_e12s5,mc_e12s4,mc_e12s3,mc_e12s2,mc_e12s1,mc__,mc__,mc_e13n1,mc_e13n2,mc_e13n3,mc_e13n4,mc_e13n5,mc_e13n6,mc_e13n7,mc_e13n8,mc_e13n9,mc_e13n10,mc_e13n11,mc_e13n12,mc_e13n13,mc_e13s13,mc_e13s12,mc_e13s11,mc_e13s10,mc_e13s9,mc_e13s8,mc_e13s7,mc_e13s6,mc_e13s5,mc_e13s4,mc_e13s3,mc_e13s2,mc_e13s1,
    (mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e,mc_e),mc_e13n1,mc_e13n2,mc_e13n3,mc_e13n4,mc_e13n5,mc_e13n6,mc_e13n7,mc_e13n8,mc_e13n9,mc_e13n10,mc_e13n11,mc_e13n12,mc_e13n13,mc_e13s13,mc_e13s12,mc_e13s11,mc_e13s10,mc_e13s9,mc_e13s8,mc_e13s7,mc_e13s6,mc_e13s5,mc_e13s4,mc_e13s3,mc_e13s2,mc_e13s1,mc__,mc__,mc_w13n1,mc_w13n2,mc_w13n3,mc_w13n4,mc_w13n5,mc_w13n6,mc_w13n7,mc_w13n8,mc_w13n9,mc_w13n10,mc_w13n11,mc_w13n12,mc_w13n13,mc_w13s13,mc_w13s12,mc_w13s11,mc_w13s10,mc_w13s9,mc_w13s8,mc_w13s7,mc_w13s6,mc_w13s5,mc_w13s4,mc_w13s3,mc_w13s2,mc_w13s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w),mc_w13n1,mc_w13n2,mc_w13n3,mc_w13n4,mc_w13n5,mc_w13n6,mc_w13n7,mc_w13n8,mc_w13n9,mc_w13n10,mc_w13n11,mc_w13n12,mc_w13n13,mc_w13s13,mc_w13s12,mc_w13s11,mc_w13s10,mc_w13s9,mc_w13s8,mc_w13s7,mc_w13s6,mc_w13s5,mc_w13s4,mc_w13s3,mc_w13s2,mc_w13s1,mc__,mc__,mc_w12n1,mc_w12n2,mc_w12n3,mc_w12n4,mc_w12n5,mc_w12n6,mc_w12n7,mc_w12n8,mc_w12n9,mc_w12n10,mc_w12n11,mc_w12n12,mc_w12n13,mc_w12s13,mc_w12s12,mc_w12s11,mc_w12s10,mc_w12s9,mc_w12s8,mc_w12s7,mc_w12s6,mc_w12s5,mc_w12s4,mc_w12s3,mc_w12s2,mc_w12s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w),mc_w12n1,mc_w12n2,mc_w12n3,mc_w12n4,mc_w12n5,mc_w12n6,mc_w12n7,mc_w12n8,mc_w12n9,mc_w12n10,mc_w12n11,mc_w12n12,mc_w12n13,mc_w12s13,mc_w12s12,mc_w12s11,mc_w12s10,mc_w12s9,mc_w12s8,mc_w12s7,mc_w12s6,mc_w12s5,mc_w12s4,mc_w12s3,mc_w12s2,mc_w12s1,mc__,mc__,mc_w11n1,mc_w11n2,mc_w11n3,mc_w11n4,mc_w11n5,mc_w11n6,mc_w11n7,mc_w11n8,mc_w11n9,mc_w11n10,mc_w11n11,mc_w11n12,mc_w11n13,mc_w11s13,mc_w11s12,mc_w11s11,mc_w11s10,mc_w11s9,mc_w11s8,mc_w11s7,mc_w11s6,mc_w11s5,mc_w11s4,mc_w11s3,mc_w11s2,mc_w11s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w),mc_w11n1,mc_w11n2,mc_w11n3,mc_w11n4,mc_w11n5,mc_w11n6,mc_w11n7,mc_w11n8,mc_w11n9,mc_w11n10,mc_w11n11,mc_w11n12,mc_w11n13,mc_w11s13,mc_w11s12,mc_w11s11,mc_w11s10,mc_w11s9,mc_w11s8,mc_w11s7,mc_w11s6,mc_w11s5,mc_w11s4,mc_w11s3,mc_w11s2,mc_w11s1,mc__,mc__,mc_w10n1,mc_w10n2,mc_w10n3,mc_w10n4,mc_w10n5,mc_w10n6,mc_w10n7,mc_w10n8,mc_w10n9,mc_w10n10,mc_w10n11,mc_w10n12,mc_w10n13,mc_w10s13,mc_w10s12,mc_w10s11,mc_w10s10,mc_w10s9,mc_w10s8,mc_w10s7,mc_w10s6,mc_w10s5,mc_w10s4,mc_w10s3,mc_w10s2,mc_w10s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w),mc_w10n1,mc_w10n2,mc_w10n3,mc_w10n4,mc_w10n5,mc_w10n6,mc_w10n7,mc_w10n8,mc_w10n9,mc_w10n10,mc_w10n11,mc_w10n12,mc_w10n13,mc_w10s13,mc_w10s12,mc_w10s11,mc_w10s10,mc_w10s9,mc_w10s8,mc_w10s7,mc_w10s6,mc_w10s5,mc_w10s4,mc_w10s3,mc_w10s2,mc_w10s1,mc__,mc__,mc_w9n1,mc_w9n2,mc_w9n3,mc_w9n4,mc_w9n5,mc_w9n6,mc_w9n7,mc_w9n8,mc_w9n9,mc_w9n10,mc_w9n11,mc_w9n12,mc_w9n13,mc_w9s13,mc_w9s12,mc_w9s11,mc_w9s10,mc_w9s9,mc_w9s8,mc_w9s7,mc_w9s6,mc_w9s5,mc_w9s4,mc_w9s3,mc_w9s2,mc_w9s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w),mc_w9n1,mc_w9n2,mc_w9n3,mc_w9n4,mc_w9n5,mc_w9n6,mc_w9n7,mc_w9n8,mc_w9n9,mc_w9n10,mc_w9n11,mc_w9n12,mc_w9n13,mc_w9s13,mc_w9s12,mc_w9s11,mc_w9s10,mc_w9s9,mc_w9s8,mc_w9s7,mc_w9s6,mc_w9s5,mc_w9s4,mc_w9s3,mc_w9s2,mc_w9s1,mc__,mc__,mc_w8n1,mc_w8n2,mc_w8n3,mc_w8n4,mc_w8n5,mc_w8n6,mc_w8n7,mc_w8n8,mc_w8n9,mc_w8n10,mc_w8n11,mc_w8n12,mc_w8n13,mc_w8s13,mc_w8s12,mc_w8s11,mc_w8s10,mc_w8s9,mc_w8s8,mc_w8s7,mc_w8s6,mc_w8s5,mc_w8s4,mc_w8s3,mc_w8s2,mc_w8s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w),mc_w8n1,mc_w8n2,mc_w8n3,mc_w8n4,mc_w8n5,mc_w8n6,mc_w8n7,mc_w8n8,mc_w8n9,mc_w8n10,mc_w8n11,mc_w8n12,mc_w8n13,mc_w8s13,mc_w8s12,mc_w8s11,mc_w8s10,mc_w8s9,mc_w8s8,mc_w8s7,mc_w8s6,mc_w8s5,mc_w8s4,mc_w8s3,mc_w8s2,mc_w8s1,mc__,mc__,mc_w7n1,mc_w7n2,mc_w7n3,mc_w7n4,mc_w7n5,mc_w7n6,mc_w7n7,mc_w7n8,mc_w7n9,mc_w7n10,mc_w7n11,mc_w7n12,mc_w7n13,mc_w7s13,mc_w7s12,mc_w7s11,mc_w7s10,mc_w7s9,mc_w7s8,mc_w7s7,mc_w7s6,mc_w7s5,mc_w7s4,mc_w7s3,mc_w7s2,mc_w7s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w,mc_w),mc_w7n1,mc_w7n2,mc_w7n3,mc_w7n4,mc_w7n5,mc_w7n6,mc_w7n7,mc_w7n8,mc_w7n9,mc_w7n10,mc_w7n11,mc_w7n12,mc_w7n13,mc_w7s13,mc_w7s12,mc_w7s11,mc_w7s10,mc_w7s9,mc_w7s8,mc_w7s7,mc_w7s6,mc_w7s5,mc_w7s4,mc_w7s3,mc_w7s2,mc_w7s1,mc__,mc__,mc_w6n1,mc_w6n2,mc_w6n3,mc_w6n4,mc_w6n5,mc_w6n6,mc_w6n7,mc_w6n8,mc_w6n9,mc_w6n10,mc_w6n11,mc_w6n12,mc_w6n13,mc_w6s13,mc_w6s12,mc_w6s11,mc_w6s10,mc_w6s9,mc_w6s8,mc_w6s7,mc_w6s6,mc_w6s5,mc_w6s4,mc_w6s3,mc_w6s2,mc_w6s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w,mc_w),mc_w6n1,mc_w6n2,mc_w6n3,mc_w6n4,mc_w6n5,mc_w6n6,mc_w6n7,mc_w6n8,mc_w6n9,mc_w6n10,mc_w6n11,mc_w6n12,mc_w6n13,mc_w6s13,mc_w6s12,mc_w6s11,mc_w6s10,mc_w6s9,mc_w6s8,mc_w6s7,mc_w6s6,mc_w6s5,mc_w6s4,mc_w6s3,mc_w6s2,mc_w6s1,mc__,mc__,mc_w5n1,mc_w5n2,mc_w5n3,mc_w5n4,mc_w5n5,mc_w5n6,mc_w5n7,mc_w5n8,mc_w5n9,mc_w5n10,mc_w5n11,mc_w5n12,mc_w5n13,mc_w5s13,mc_w5s12,mc_w5s11,mc_w5s10,mc_w5s9,mc_w5s8,mc_w5s7,mc_w5s6,mc_w5s5,mc_w5s4,mc_w5s3,mc_w5s2,mc_w5s1,
    (mc_w,mc_w,mc_w,mc_w,mc_w),mc_w5n1,mc_w5n2,mc_w5n3,mc_w5n4,mc_w5n5,mc_w5n6,mc_w5n7,mc_w5n8,mc_w5n9,mc_w5n10,mc_w5n11,mc_w5n12,mc_w5n13,mc_w5s13,mc_w5s12,mc_w5s11,mc_w5s10,mc_w5s9,mc_w5s8,mc_w5s7,mc_w5s6,mc_w5s5,mc_w5s4,mc_w5s3,mc_w5s2,mc_w5s1,mc__,mc__,mc_w4n1,mc_w4n2,mc_w4n3,mc_w4n4,mc_w4n5,mc_w4n6,mc_w4n7,mc_w4n8,mc_w4n9,mc_w4n10,mc_w4n11,mc_w4n12,mc_w4n13,mc_w4s13,mc_w4s12,mc_w4s11,mc_w4s10,mc_w4s9,mc_w4s8,mc_w4s7,mc_w4s6,mc_w4s5,mc_w4s4,mc_w4s3,mc_w4s2,mc_w4s1,
    (mc_w,mc_w,mc_w,mc_w),mc_w4n1,mc_w4n2,mc_w4n3,mc_w4n4,mc_w4n5,mc_w4n6,mc_w4n7,mc_w4n8,mc_w4n9,mc_w4n10,mc_w4n11,mc_w4n12,mc_w4n13,mc_w4s13,mc_w4s12,mc_w4s11,mc_w4s10,mc_w4s9,mc_w4s8,mc_w4s7,mc_w4s6,mc_w4s5,mc_w4s4,mc_w4s3,mc_w4s2,mc_w4s1,mc__,mc__,mc_w3n1,mc_w3n2,mc_w3n3,mc_w3n4,mc_w3n5,mc_w3n6,mc_w3n7,mc_w3n8,mc_w3n9,mc_w3n10,mc_w3n11,mc_w3n12,mc_w3n13,mc_w3s13,mc_w3s12,mc_w3s11,mc_w3s10,mc_w3s9,mc_w3s8,mc_w3s7,mc_w3s6,mc_w3s5,mc_w3s4,mc_w3s3,mc_w3s2,mc_w3s1,
    (mc_w,mc_w,mc_w),mc_w3n1,mc_w3n2,mc_w3n3,mc_w3n4,mc_w3n5,mc_w3n6,mc_w3n7,mc_w3n8,mc_w3n9,mc_w3n10,mc_w3n11,mc_w3n12,mc_w3n13,mc_w3s13,mc_w3s12,mc_w3s11,mc_w3s10,mc_w3s9,mc_w3s8,mc_w3s7,mc_w3s6,mc_w3s5,mc_w3s4,mc_w3s3,mc_w3s2,mc_w3s1,mc__,mc__,mc_w2n1,mc_w2n2,mc_w2n3,mc_w2n4,mc_w2n5,mc_w2n6,mc_w2n7,mc_w2n8,mc_w2n9,mc_w2n10,mc_w2n11,mc_w2n12,mc_w2n13,mc_w2s13,mc_w2s12,mc_w2s11,mc_w2s10,mc_w2s9,mc_w2s8,mc_w2s7,mc_w2s6,mc_w2s5,mc_w2s4,mc_w2s3,mc_w2s2,mc_w2s1,
    (mc_w,mc_w),mc_w2n1,mc_w2n2,mc_w2n3,mc_w2n4,mc_w2n5,mc_w2n6,mc_w2n7,mc_w2n8,mc_w2n9,mc_w2n10,mc_w2n11,mc_w2n12,mc_w2n13,mc_w2s13,mc_w2s12,mc_w2s11,mc_w2s10,mc_w2s9,mc_w2s8,mc_w2s7,mc_w2s6,mc_w2s5,mc_w2s4,mc_w2s3,mc_w2s2,mc_w2s1,mc__,mc__,mc_w1n1,mc_w1n2,mc_w1n3,mc_w1n4,mc_w1n5,mc_w1n6,mc_w1n7,mc_w1n8,mc_w1n9,mc_w1n10,mc_w1n11,mc_w1n12,mc_w1n13,mc_w1s13,mc_w1s12,mc_w1s11,mc_w1s10,mc_w1s9,mc_w1s8,mc_w1s7,mc_w1s6,mc_w1s5,mc_w1s4,mc_w1s3,mc_w1s2,mc_w1s1,
    (mc_w,),mc_w1n1,mc_w1n2,mc_w1n3,mc_w1n4,mc_w1n5,mc_w1n6,mc_w1n7,mc_w1n8,mc_w1n9,mc_w1n10,mc_w1n11,mc_w1n12,mc_w1n13,mc_w1s13,mc_w1s12,mc_w1s11,mc_w1s10,mc_w1s9,mc_w1s8,mc_w1s7,mc_w1s6,mc_w1s5,mc_w1s4,mc_w1s3,mc_w1s2,mc_w1s1,mc__,mc__,mc_n1,mc_n2,mc_n3,mc_n4,mc_n5,mc_n6,mc_n7,mc_n8,mc_n9,mc_n10,mc_n11,mc_n12,mc_n13,mc_s13,mc_s12,mc_s11,mc_s10,mc_s9,mc_s8,mc_s7,mc_s6,mc_s5,mc_s4,mc_s3,mc_s2,mc_s1,
)

# ====================================================================
# Movement utilities | World size: 27
# ====================================================================

# mc_dist | nextgen | packed | 2-6 ticks
def mc_dist(destination, current=get_pos_x() * 55 + get_pos_y()):
    return world27_distance_policy[destination - current]

_ = None
world27_distance_policy = (
    0,1,2,3,4,5,6,7,8,9,10,11,12,13,13,12,11,10,9,8,7,6,5,4,3,2,1,_,_,2,3,4,5,6,7,8,9,10,11,12,13,14,14,13,12,11,10,9,8,7,6,5,4,3,2,
    1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,13,12,11,10,9,8,7,6,5,4,3,2,_,_,3,4,5,6,7,8,9,10,11,12,13,14,15,15,14,13,12,11,10,9,8,7,6,5,4,3,
    2,3,4,5,6,7,8,9,10,11,12,13,14,15,15,14,13,12,11,10,9,8,7,6,5,4,3,_,_,4,5,6,7,8,9,10,11,12,13,14,15,16,16,15,14,13,12,11,10,9,8,7,6,5,4,
    3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,15,14,13,12,11,10,9,8,7,6,5,4,_,_,5,6,7,8,9,10,11,12,13,14,15,16,17,17,16,15,14,13,12,11,10,9,8,7,6,5,
    4,5,6,7,8,9,10,11,12,13,14,15,16,17,17,16,15,14,13,12,11,10,9,8,7,6,5,_,_,6,7,8,9,10,11,12,13,14,15,16,17,18,18,17,16,15,14,13,12,11,10,9,8,7,6,
    5,6,7,8,9,10,11,12,13,14,15,16,17,18,18,17,16,15,14,13,12,11,10,9,8,7,6,_,_,7,8,9,10,11,12,13,14,15,16,17,18,19,19,18,17,16,15,14,13,12,11,10,9,8,7,
    6,7,8,9,10,11,12,13,14,15,16,17,18,19,19,18,17,16,15,14,13,12,11,10,9,8,7,_,_,8,9,10,11,12,13,14,15,16,17,18,19,20,20,19,18,17,16,15,14,13,12,11,10,9,8,
    7,8,9,10,11,12,13,14,15,16,17,18,19,20,20,19,18,17,16,15,14,13,12,11,10,9,8,_,_,9,10,11,12,13,14,15,16,17,18,19,20,21,21,20,19,18,17,16,15,14,13,12,11,10,9,
    8,9,10,11,12,13,14,15,16,17,18,19,20,21,21,20,19,18,17,16,15,14,13,12,11,10,9,_,_,10,11,12,13,14,15,16,17,18,19,20,21,22,22,21,20,19,18,17,16,15,14,13,12,11,10,
    9,10,11,12,13,14,15,16,17,18,19,20,21,22,22,21,20,19,18,17,16,15,14,13,12,11,10,_,_,11,12,13,14,15,16,17,18,19,20,21,22,23,23,22,21,20,19,18,17,16,15,14,13,12,11,
    10,11,12,13,14,15,16,17,18,19,20,21,22,23,23,22,21,20,19,18,17,16,15,14,13,12,11,_,_,12,13,14,15,16,17,18,19,20,21,22,23,24,24,23,22,21,20,19,18,17,16,15,14,13,12,
    11,12,13,14,15,16,17,18,19,20,21,22,23,24,24,23,22,21,20,19,18,17,16,15,14,13,12,_,_,13,14,15,16,17,18,19,20,21,22,23,24,25,25,24,23,22,21,20,19,18,17,16,15,14,13,
    12,13,14,15,16,17,18,19,20,21,22,23,24,25,25,24,23,22,21,20,19,18,17,16,15,14,13,_,_,14,15,16,17,18,19,20,21,22,23,24,25,26,26,25,24,23,22,21,20,19,18,17,16,15,14,
    13,14,15,16,17,18,19,20,21,22,23,24,25,26,26,25,24,23,22,21,20,19,18,17,16,15,14,_,_,14,15,16,17,18,19,20,21,22,23,24,25,26,26,25,24,23,22,21,20,19,18,17,16,15,14,
    13,14,15,16,17,18,19,20,21,22,23,24,25,26,26,25,24,23,22,21,20,19,18,17,16,15,14,_,_,13,14,15,16,17,18,19,20,21,22,23,24,25,25,24,23,22,21,20,19,18,17,16,15,14,13,
    12,13,14,15,16,17,18,19,20,21,22,23,24,25,25,24,23,22,21,20,19,18,17,16,15,14,13,_,_,12,13,14,15,16,17,18,19,20,21,22,23,24,24,23,22,21,20,19,18,17,16,15,14,13,12,
    11,12,13,14,15,16,17,18,19,20,21,22,23,24,24,23,22,21,20,19,18,17,16,15,14,13,12,_,_,11,12,13,14,15,16,17,18,19,20,21,22,23,23,22,21,20,19,18,17,16,15,14,13,12,11,
    10,11,12,13,14,15,16,17,18,19,20,21,22,23,23,22,21,20,19,18,17,16,15,14,13,12,11,_,_,10,11,12,13,14,15,16,17,18,19,20,21,22,22,21,20,19,18,17,16,15,14,13,12,11,10,
    9,10,11,12,13,14,15,16,17,18,19,20,21,22,22,21,20,19,18,17,16,15,14,13,12,11,10,_,_,9,10,11,12,13,14,15,16,17,18,19,20,21,21,20,19,18,17,16,15,14,13,12,11,10,9,
    8,9,10,11,12,13,14,15,16,17,18,19,20,21,21,20,19,18,17,16,15,14,13,12,11,10,9,_,_,8,9,10,11,12,13,14,15,16,17,18,19,20,20,19,18,17,16,15,14,13,12,11,10,9,8,
    7,8,9,10,11,12,13,14,15,16,17,18,19,20,20,19,18,17,16,15,14,13,12,11,10,9,8,_,_,7,8,9,10,11,12,13,14,15,16,17,18,19,19,18,17,16,15,14,13,12,11,10,9,8,7,
    6,7,8,9,10,11,12,13,14,15,16,17,18,19,19,18,17,16,15,14,13,12,11,10,9,8,7,_,_,6,7,8,9,10,11,12,13,14,15,16,17,18,18,17,16,15,14,13,12,11,10,9,8,7,6,
    5,6,7,8,9,10,11,12,13,14,15,16,17,18,18,17,16,15,14,13,12,11,10,9,8,7,6,_,_,5,6,7,8,9,10,11,12,13,14,15,16,17,17,16,15,14,13,12,11,10,9,8,7,6,5,
    4,5,6,7,8,9,10,11,12,13,14,15,16,17,17,16,15,14,13,12,11,10,9,8,7,6,5,_,_,4,5,6,7,8,9,10,11,12,13,14,15,16,16,15,14,13,12,11,10,9,8,7,6,5,4,
    3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,15,14,13,12,11,10,9,8,7,6,5,4,_,_,3,4,5,6,7,8,9,10,11,12,13,14,15,15,14,13,12,11,10,9,8,7,6,5,4,3,
    2,3,4,5,6,7,8,9,10,11,12,13,14,15,15,14,13,12,11,10,9,8,7,6,5,4,3,_,_,2,3,4,5,6,7,8,9,10,11,12,13,14,14,13,12,11,10,9,8,7,6,5,4,3,2,
    1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,13,12,11,10,9,8,7,6,5,4,3,2,_,_,1,2,3,4,5,6,7,8,9,10,11,12,13,13,12,11,10,9,8,7,6,5,4,3,2,1,
)

if __name__ == "__main__":
    lb_pyramids()
