from __builtins__ import *
# 完整轮时间：8:04.413（本地原版游戏随机抽样，12 轮）。


def lb_pyramids():
    # 先用两座 5×5 浅层塔快速获得 ~200 Power 开启 2× 全速（约 5.5s，且首座大塔不断电）
    if num_items(Items.Power) < 150:
        pyramid_fast_unlock_power(150)

    # 30×30 世界消除 32×32 下 W=31 溢出回退，同时规避 29×29 下 TryPlaceRandomly 的 size2==size 缺陷，完整解锁 29×29（3364 Power）
    set_world_size(30)
    Dirt = Grounds.Dirt
    Sand = Grounds.Sand
    Limestone = Grounds.Limestone
    Sunflower = Entities.Sunflower
    Power = Items.Power
    E = East
    W = West
    N = North
    S = South

    w_min = 21
    clear_every_towers = 20
    towers = 0
    since_clear = 0
    need_clear = True
    chunk_top = 0
    ring_cache = {}

    while num_items(Power) < 150000:
        # 主机探沙，15 台竖井机在跳过一层时接续下钻。
        hit = False
        shaft = None
        ready = 0
        while not hit:
            if need_clear or chunk_top <= -2400:
                if shaft != None:
                    wait_for(shaft)
                    shaft = None
                clear()
                chunk_top = 0
                since_clear = 0
                px = 14
                py = 14
                for _ in range(14):
                    move(E)
                for _ in range(14):
                    move(N)
                need_clear = False
            elif shaft == None:
                pyramid_shaft_dig(get_pos_z() - chunk_top)
            else:
                while get_pos_z() > chunk_top:
                    if get_time() > ready + 0.05:
                        dig()
            # 地图中央露沙后定位塔，遇到岩层则只试探一块。
            for d_i in range(2):
                g = get_ground_type()
                if g == Sand:
                    hit = True
                    break
                if g == Limestone:
                    break
                if d_i == 1:
                    if g == Dirt:
                        dig()
                        g2 = get_ground_type()
                        if g2 == Sand:
                            hit = True
                        elif g2 == Dirt:
                            dig()
                            if get_ground_type() == Sand:
                                hit = True
                    break
                dig()
            if not hit:
                chunk_top -= 16
                if shaft == None:
                    if chunk_top > -2400:
                        n = get_pos_z() - chunk_top
                        ready = get_time() + 0.36
                        shaft = spawn_drone(pyramid_shaft_crew, 0, 15, n - 1, chunk_top)
                        dig()
                else:
                    while get_time() < ready:
                        pass
                    ready = get_time() + 0.185
                    spawn_drone(pyramid_shaft_signal)
        if shaft != None:
            wait_for(shaft)

        z_center = get_pos_z()
        chunk_bot = chunk_top - 15

        apex_ring = None
        apex_tasks = None
        if z_center == chunk_top and px == 14 and py == 14:
            h_probe = spawn_drone(pyramid_apex_probe, chunk_bot)
            if h_probe != None:
                apex_tasks = pyramid_cached_ring_tasks(ring_cache, 0, 28, 0, 28, 15)
                apex_ring = wait_for(h_probe)

        if apex_ring != None:
            x0 = 0
            x1 = 28
            y0 = 0
            y1 = 28
            width = 29
            floor = chunk_bot
        else:
            h_e = spawn_drone(pyramid_ray_probe, px, py, z_center, 1, 0, E, chunk_bot)
            h_w = spawn_drone(pyramid_ray_probe, px, py, z_center, -1, 0, W, chunk_bot)
            h_n = spawn_drone(pyramid_ray_probe, px, py, z_center, 0, 1, N, chunk_bot)
            h_s = spawn_drone(pyramid_ray_probe, px, py, z_center, 0, -1, S, chunk_bot)
            res_e = wait_for(h_e)
            res_w = wait_for(h_w)
            res_n = wait_for(h_n)
            res_s = wait_for(h_s)

            x1 = res_e[0]
            x0 = res_w[0]
            y1 = res_n[0]
            y0 = res_s[0]
            width = x1 - x0 + 1
            height_y = y1 - y0 + 1
            ok_bounds = (width == height_y and width >= w_min and width % 2 == 1)
            floor = chunk_bot
            if ok_bounds:
                d_c = min(px - x0, x1 - px, py - y0, y1 - py)
                floor = z_center - 1 - d_c
                if floor < chunk_bot or floor > chunk_top - 3:
                    ok_bounds = False
            if ok_bounds:
                for rx, ry, rz in [res_e[1], res_w[1], res_n[1], res_s[1]]:
                    if rx >= 0:
                        if rz != floor + 1 + min(rx - x0, x1 - rx, ry - y0, y1 - ry):
                            ok_bounds = False
            if not ok_bounds:
                chunk_top -= 16
                continue

        H = width // 2 + 1
        cx = (x0 + x1) // 2
        cy = (y0 + y1) // 2

        if apex_ring != None:
            tasks = []
            for task in apex_tasks:
                tasks.append(task)
            tasks[4] = tasks[len(tasks) - 1]
            tasks.pop()
        else:
            tasks = pyramid_cached_ring_tasks(ring_cache, x0, x1, y0, y1, H)
        eroded_all = pyramid_dispatch_rings(tasks, floor)
        if apex_ring != None:
            for cell in apex_ring:
                eroded_all.append(cell)

        # 汇总已清到塔底的缺柱，计算塌方锥。
        seen = {}
        true_eroded = []
        for ex, ey in eroded_all:
            if ex >= x0 and ex <= x1 and ey >= y0 and ey <= y1:
                k = ex * 32 + ey
                if k not in seen:
                    seen[k] = True
                    true_eroded.append((ex, ey))

        pyramid_move_30(cx, cy)
        if get_entity_type() != Sunflower:
            tz_c = floor + H
            while get_pos_z() > tz_c and get_ground_type() != Sand:
                dig()
            if get_ground_type() != Sand:
                pyramid_floor_sand(floor)
                k_c = cx * 32 + cy
                if k_c not in seen:
                    seen[k_c] = True
                    true_eroded.append((cx, cy))

        if get_entity_type() != Sunflower:
            n_er = len(true_eroded)
            if n_er > 0:
                cone_plans = pyramid_plan_cones(true_eroded, 0, n_er, x0, x1, y0, y1, H)
                layer_delta = []
                for _ in range(H + 1):
                    layer_delta.append(0)
                total_needed = 0
                apex_missing_top = False
                non_empty = []
                ne_weights = []
                total_cols = 0
                for cols, weight, delta, apex in cone_plans:
                    if len(cols) > 0:
                        non_empty.append(cols)
                        ne_weights.append(weight)
                        total_cols += len(cols)
                        total_needed += weight
                        for L in range(2, H):
                            layer_delta[L] += delta[L]
                    if apex:
                        apex_missing_top = True

                extra_req = total_needed + 2
                if apex_missing_top:
                    extra_req += 1
                if num_items(Items.Block) < extra_req:
                    pyramid_mine_extra_blocks(x0, x1, y0, y1, floor, extra_req)
                    pyramid_move_30(cx, cy)

                active_layers = []
                thresholds = []
                rem_block = num_items(Items.Block)
                c = 0
                for L in range(2, H):
                    c += layer_delta[L]
                    if c > 0:
                        rem_block -= c
                        active_layers.append(L)
                        thresholds.append(rem_block)

                if len(active_layers) > 0 and total_cols > 0:
                    worker_jobs = []
                    n_cones = len(non_empty)
                    budget = 31
                    if total_cols <= budget:
                        for cols in non_empty:
                            for px, py, hc, ht, sp in cols:
                                worker_jobs.append([(px, py, hc, ht)])
                    else:
                        alloc = []
                        used = 0
                        for ci in range(n_cones):
                            w = (ne_weights[ci] * budget) // total_needed
                            if w < 1:
                                w = 1
                            if w > len(non_empty[ci]):
                                w = len(non_empty[ci])
                            alloc.append(w)
                            used += w
                        while used < budget:
                            best_c = -1
                            best_ratio = 0.0
                            for ci in range(n_cones):
                                if alloc[ci] < len(non_empty[ci]):
                                    rv = ne_weights[ci] / alloc[ci]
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
                            for ci in range(n_cones):
                                if alloc[ci] > best_w:
                                    best_w = alloc[ci]
                                    best_c = ci
                            if best_c < 0:
                                break
                            alloc[best_c] -= 1
                            used -= 1
                        for ci in range(n_cones):
                            cols = non_empty[ci]
                            nw = alloc[ci]
                            nc = len(cols)
                            if nw >= nc:
                                for px, py, hc, ht, sp in cols:
                                    worker_jobs.append([(px, py, hc, ht)])
                            else:
                                packed = pyramid_pack_jobs(cols, nw)
                                for job in packed:
                                    worker_jobs.append(job)

                    deadline = get_time() + 60
                    h_rep = spawn_drone(pyramid_dispatch_repair, worker_jobs, floor, active_layers, thresholds, deadline)
                    if h_rep == None:
                        pyramid_dispatch_repair(worker_jobs, floor, active_layers, thresholds, deadline)
                    else:
                        wait_for(h_rep)
                pyramid_move_30(cx, cy)
                if apex_missing_top and get_entity_type() != Sunflower:
                    place(Sand)

        if get_entity_type() != Sunflower:
            gap_count = pyramid_finish_gaps(x0, x1, y0, y1, floor, H)
            pyramid_move_30(cx, cy)
            if get_entity_type() != Sunflower:
                quick_print("pyramids_retry", towers, width, floor)
                need_clear = True
                continue
            quick_print("pyramids_finish_gaps", towers + 1, gap_count)
        harvest()
        towers += 1
        since_clear += 1
        if since_clear >= clear_every_towers:
            need_clear = True
        else:
            chunk_top -= 16
            px = min(15, max(14, cx))
            py = min(15, max(14, cy))
            pyramid_move_30(px, py)

    quick_print("pyramids_done", True, towers, get_time(), num_items(Power))


def pyramid_apex_probe(chunk_bot):
    # (14,14) 在 chunk 顶部露沙时就是塔尖。只有 W=29 能覆盖 (28,14)。
    for _ in range(14):
        move(East)
    z = get_pos_z()
    if z > chunk_bot + 31:
        return None
    target = chunk_bot + 1
    while z > target:
        g = get_ground_type()
        if g == Grounds.Sand or g == Grounds.Limestone:
            return None
        dig()
        z = get_pos_z()
    if z == target and get_ground_type() == Grounds.Sand:
        return pyramid_run_ring_task([(28, 14, 1, North, 13, West, 2, 26)], chunk_bot)
    return None


def pyramid_pack_jobs(cols, workers):
    jobs = []
    index = 0
    per_worker = len(cols) // workers
    extra = len(cols) % workers
    for wi in range(workers):
        size = per_worker
        if wi < extra:
            size += 1
        bucket = []
        end = index + size
        while index < end:
            x, y, bottom, top, span = cols[index]
            bucket.append((x, y, bottom, top))
            index += 1
        jobs.append(bucket)
    return jobs


def pyramid_shaft_dig(n):
    if n <= 0:
        return
    if n == 1:
        dig()
        return
    m = n // 2
    h = spawn_drone(pyramid_shaft_dig, n - m)
    pyramid_shaft_dig(m)
    if h == None:
        pyramid_shaft_dig(n - m)
    else:
        wait_for(h)


def pyramid_shaft_signal():
    # 留出充足时间，让上轮刚结束的工人读到这次下钻信号。
    until = get_time() + 0.015
    while get_time() < until:
        pass
    return True


def pyramid_shaft_crew(lo, hi, first, top):
    if hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(pyramid_shaft_crew, mid, hi, first, top)
        pyramid_shaft_crew(lo, mid, first, top)
        wait_for(h)
        return
    if lo < first:
        dig()
    Sand = Grounds.Sand
    while True:
        while get_pos_z() > top:
            pass
        if top <= -2400:
            return
        while num_drones() < 17:
            z = get_pos_z()
            if z <= top - 16:
                top -= 16
                if top <= -2400:
                    return
            if z >= top - 3 and get_ground_type() == Sand:
                return
        # 第 17 机退出前读取同一深度。每个槽只挖自己分到的一块。
        z = get_pos_z()
        top = -16 * ((-z) // 16 + 1)
        n = z - top
        while num_drones() >= 17:
            pass
        if lo < n and get_pos_z() > top:
            dig()
        if lo == 0 and n == 16 and get_pos_z() > top:
            dig()


def pyramid_floor_sand(floor):
    while get_pos_z() > floor:
        dig()
    if get_pos_z() == floor:
        place(Grounds.Sand)


def pyramid_plan_cones(eroded, lo, hi, x0, x1, y0, y1, H):
    if hi - lo == 1:
        return [pyramid_plan_cone(eroded, lo, x0, x1, y0, y1, H)]
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_plan_cones, eroded, mid, hi, x0, x1, y0, y1, H)
    left = pyramid_plan_cones(eroded, lo, mid, x0, x1, y0, y1, H)
    if h == None:
        right = pyramid_plan_cones(eroded, mid, hi, x0, x1, y0, y1, H)
    else:
        right = wait_for(h)
    for result in right:
        left.append(result)
    return left


def pyramid_plan_cone(eroded, owner, x0, x1, y0, y1, H):
    ex, ey = eroded[owner]
    radius = min(ex - x0, x1 - ex, ey - y0, y1 - ey, (H - 1) // 2)
    competitors = []
    for i in range(len(eroded)):
        if i != owner:
            ox, oy = eroded[i]
            gap = abs(ox - ex) + abs(oy - ey)
            other_radius = min(ox - x0, x1 - ox, oy - y0, y1 - oy, (H - 1) // 2)
            if gap <= radius + other_radius:
                earlier = 0
                if i < owner:
                    earlier = 1
                competitors.append((ox, oy, earlier))

    cx = x0 + H - 1
    cy = y0 + H - 1
    cols = []
    weight = 0
    delta = []
    for _ in range(H + 1):
        delta.append(0)
    apex = False
    for x in range(ex - radius, ex + radius + 1):
        dx = abs(x - ex)
        span = radius - dx
        x_height = H - abs(x - cx)
        y_start = ey - span
        y_stop = ey + span + 1
        step = 1
        if x % 2 != 0:
            y_start = ey + span
            y_stop = ey - span - 1
            step = -1
        for y in range(y_start, y_stop, step):
            dist = dx + abs(y - ey)
            bottom = 2 * dist
            top = min(x_height, H - abs(y - cy))
            if bottom >= top:
                continue

            # 最近的缺柱决定剩余沙层。距离相同时沿用发现顺序。
            keep = True
            for ox, oy, earlier in competitors:
                if abs(x - ox) + abs(y - oy) < dist + earlier:
                    keep = False
                    break
            if not keep:
                continue

            if bottom == 0:
                bottom = 1
            if x == cx and y == cy and top == H:
                top -= 1
                apex = True
            if bottom < top:
                blocks = top - bottom
                cols.append((x, y, bottom, top, blocks))
                weight += blocks
                delta[bottom + 1] += 1
                delta[top + 1] -= 1
    return cols, weight, delta, apex


def pyramid_dispatch_repair(worker_jobs, floor, active_layers, thresholds, deadline):
    n = len(worker_jobs)
    if n == 1:
        return pyramid_run_repair(worker_jobs[0], floor, active_layers, thresholds, deadline)
    mid = n // 2
    right_slice = []
    for i in range(mid, n):
        right_slice.append(worker_jobs[i])
    left_slice = []
    for i in range(mid):
        left_slice.append(worker_jobs[i])
    h = spawn_drone(pyramid_dispatch_repair, right_slice, floor, active_layers, thresholds, deadline)
    if h == None:
        return False
    left = pyramid_dispatch_repair(left_slice, floor, active_layers, thresholds, deadline)
    right = wait_for(h)
    return left and right


def pyramid_run_repair(cols, floor, active_layers, thresholds, deadline):
    Sand = Grounds.Sand
    Block = Items.Block
    n_layers = len(active_layers)
    n_cols = len(cols)
    cur_x = get_pos_x()
    cur_y = get_pos_y()
    for li in range(n_layers):
        L = active_layers[li]
        is_last = li + 1 == n_layers
        pending = li > 0
        ci = 0
        step = 1
        if li % 2 == 1:
            ci = n_cols - 1
            step = -1
        for _ in range(n_cols):
            px, py, h_cur, h_top = cols[ci]
            ci += step
            if h_cur < L and h_top >= L:
                if cur_x != px or cur_y != py:
                    pyramid_move_from_to_30(cur_x, cur_y, px, py)
                    cur_x = px
                    cur_y = py
                # 空层无需轮询。入场移动可与前一层余下放置重叠。
                if pending:
                    thresh = thresholds[li - 1]
                    spins = 0
                    while num_items(Block) > thresh:
                        spins += 1
                        if spins > 4000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    pending = False
                if is_last and get_pos_z() == floor:
                    return True
                place(Sand)
    return True


def pyramid_finish_gaps(x0, x1, y0, y1, floor, H):
    cx = x0 + H - 1
    cy = y0 + H - 1
    gaps = pyramid_find_gaps(x0, x1 + 1, y0, y1, cx, cy, floor + H)
    need = 0
    Sand = Grounds.Sand
    for x, y, z, target, ground in gaps:
        # 收尾补稳定沙面的小缺口，或从裸露石灰岩地基起补。
        if z < floor or z >= target:
            return -1
        if ground != Sand and (z != floor or ground != Grounds.Limestone):
            return -1
        need += target - z
    if num_items(Items.Block) < need:
        return -1
    for layer in range(floor + 1, floor + H + 1):
        for x, y, z, target, ground in gaps:
            if z < layer and layer <= target:
                pyramid_move_30(x, y)
                place(Sand)
    return len(gaps)


def pyramid_find_gaps(lo, hi, y0, y1, cx, cy, top):
    gaps = []
    if hi - lo == 1:
        pyramid_move_30(lo, y0)
        for y in range(y0, y1 + 1):
            if y > y0:
                move(North)
            target = top - max(abs(lo - cx), abs(y - cy))
            z = get_pos_z()
            g = get_ground_type()
            if z != target or g != Grounds.Sand:
                gaps.append((lo, y, z, target, g))
        return gaps
    mid = (lo + hi) // 2
    worker = spawn_drone(pyramid_find_gaps, mid, hi, y0, y1, cx, cy, top)
    gaps = pyramid_find_gaps(lo, mid, y0, y1, cx, cy, top)
    if worker == None:
        right = pyramid_find_gaps(mid, hi, y0, y1, cx, cy, top)
    else:
        right = wait_for(worker)
    for gap in right:
        gaps.append(gap)
    return gaps


def pyramid_cached_ring_tasks(cache, x0, x1, y0, y1, H):
    key = (x0, y0, H)
    if key not in cache:
        cache[key] = pyramid_build_octant_tasks(x0, x1, y0, y1, 0, H)
    return cache[key]


def pyramid_build_octant_tasks(x0, x1, y0, y1, floor, H):
    E = East
    W = West
    N = North
    S = South
    outer_tasks = []
    grp_a = []
    grp_b = []
    for _ in range(8):
        grp_a.append([])
        grp_b.append([])
    r = 0
    while r <= H - 2:
        ax = x0 + r
        bx = x1 - r
        ay = y0 + r
        by = y1 - r
        tz = floor + 1 + r
        mx = 14
        if mx < ax:
            mx = ax
        if mx > bx:
            mx = bx
        my = 14
        if my < ay:
            my = ay
        if my > by:
            my = by
        oct_segs = [None, None, None, None, None, None, None, None]
        oct_segs[0] = (mx, ay, tz, E, bx - mx, N, ax + 1, bx - 1)
        if mx > ax:
            oct_segs[1] = (mx - 1, ay, tz, W, mx - 1 - ax, N, ax + 1, bx - 1)
        oct_segs[2] = (mx, by, tz, E, bx - mx, S, ax + 1, bx - 1)
        if mx > ax:
            oct_segs[3] = (mx - 1, by, tz, W, mx - 1 - ax, S, ax + 1, bx - 1)
        if by - ay >= 2:
            my_c = my
            if my_c < ay + 1:
                my_c = ay + 1
            if my_c > by - 1:
                my_c = by - 1
            oct_segs[4] = (bx, my_c, tz, N, by - 1 - my_c, W, ay + 2, by - 2)
            if my_c > ay + 1:
                oct_segs[5] = (bx, my_c - 1, tz, S, my_c - 1 - (ay + 1), W, ay + 2, by - 2)
            oct_segs[6] = (ax, my_c, tz, N, by - 1 - my_c, E, ay + 2, by - 2)
            if my_c > ay + 1:
                oct_segs[7] = (ax, my_c - 1, tz, S, my_c - 1 - (ay + 1), E, ay + 2, by - 2)
        if r <= 2:
            for oi in range(8):
                if oct_segs[oi] != None:
                    outer_tasks.append([oct_segs[oi]])
        elif r == 4 or (r == 8 and H >= 14) or (r == 10 and H < 14):
            for oi in range(8):
                if oct_segs[oi] != None:
                    grp_a[oi].append(oct_segs[oi])
        else:
            for oi in range(8):
                if oct_segs[oi] != None:
                    grp_b[oi].append(oct_segs[oi])
        r += 2
    for oi in range(8):
        if len(grp_a[oi]) > 0:
            outer_tasks.append(grp_a[oi])
        if len(grp_b[oi]) > 0:
            outer_tasks.append(grp_b[oi])
    cx = x0 + H - 1
    cy = y0 + H - 1
    best = 0
    best_cost = 10000
    for i in range(8, len(outer_tasks)):
        segs = outer_tasks[i]
        sx, sy, tz, d, steps, pdir, plo, phi = segs[len(segs) - 1]
        cost = abs(sx - cx) + abs(sy - cy) + steps + 4 * len(segs)
        if cost < best_cost:
            best_cost = cost
            best = i
    outer_tasks[0], outer_tasks[best] = outer_tasks[best], outer_tasks[0]
    return outer_tasks


def pyramid_dispatch_rings(tasks, floor):
    n = len(tasks)
    if n == 1:
        return pyramid_run_ring_task(tasks[0], floor)
    mid = n // 2
    right_slice = []
    for i in range(mid, n):
        right_slice.append(tasks[i])
    left_slice = []
    for i in range(mid):
        left_slice.append(tasks[i])
    h = spawn_drone(pyramid_dispatch_rings, right_slice, floor)
    left = pyramid_dispatch_rings(left_slice, floor)
    if h == None:
        right = pyramid_dispatch_rings(right_slice, floor)
    else:
        right = wait_for(h)
    for item in right:
        left.append(item)
    return left


def pyramid_run_ring_task(segs, floor):
    Sand = Grounds.Sand
    E = East
    W = West
    N = North
    S = South
    eroded = []
    cur_x = get_pos_x()
    cur_y = get_pos_y()
    for sx, sy, tz, d, steps, pdir, plo, phi in segs:
        tz += floor
        if cur_x != sx or cur_y != sy:
            pyramid_move_from_to_30(cur_x, cur_y, sx, sy)
            cur_x = sx
            cur_y = sy
        x = sx
        y = sy
        horiz = (d == E or d == W)
        dx = 0
        dy = 0
        if d == E:
            dx = 1
        elif d == W:
            dx = -1
        elif d == N:
            dy = 1
        else:
            dy = -1
        pdx = 0
        pdy = 0
        opp = S
        if pdir == E:
            pdx = 1
            opp = W
        elif pdir == W:
            pdx = -1
            opp = E
        elif pdir == N:
            pdy = 1
            opp = S
        else:
            pdy = -1
            opp = N
        for st in range(steps + 1):
            if st > 0:
                move(d)
                x += dx
                y += dy
            # 相邻无人机可能刚卸掉这一列的覆土，露沙后保留原沙层。
            while get_pos_z() > tz and get_ground_type() != Sand:
                dig()
            if get_ground_type() != Sand:
                eroded.append((x, y))
                pyramid_floor_sand(floor)
            coord = y
            if horiz:
                coord = x
            if coord >= plo and coord <= phi:
                pz = get_pos_z(pdir)
                if pz > tz + 1:
                    move(pdir)
                    while get_pos_z() > tz + 1 and get_ground_type() != Sand:
                        dig()
                    if get_ground_type() != Sand:
                        eroded.append((x + pdx, y + pdy))
                        pyramid_floor_sand(floor)
                    move(opp)
                elif get_ground_type(pdir) != Sand:
                    eroded.append((x + pdx, y + pdy))
                    move(pdir)
                    pyramid_floor_sand(floor)
                    move(opp)
        cur_x = x
        cur_y = y
    return eroded


def pyramid_ray_probe(sx, sy, z_start, dx, dy, direction, chunk_bot):
    Sand = Grounds.Sand
    Limestone = Grounds.Limestone
    x = sx
    y = sy
    z = z_start
    last_ok = (sx, sy, z_start)
    end_coord = sx
    if dy != 0:
        end_coord = sy
    eroded = []
    min_sand_z = chunk_bot + 1
    h_assist = None
    a = chunk_bot + 15 - z_start
    delayed = a <= 2
    while True:
        if z <= min_sand_z:
            break
        if delayed and abs(x - sx) + abs(y - sy) >= 2 * a:
            delayed = False
            if len(eroded) == 0:
                n = z - min_sand_z
                if dx > 0:
                    n = min(n, 29 - x)
                elif dx < 0:
                    n = min(n, x)
                elif dy > 0:
                    n = min(n, 29 - y)
                else:
                    n = min(n, y)
                if n >= 5:
                    h_assist = spawn_drone(pyramid_ray_assist, direction, z, n)
        nx = x + dx
        ny = y + dy
        if nx < 0 or nx >= 30 or ny < 0 or ny >= 30:
            break
        move(direction)
        x = nx
        y = ny
        target = z - 1
        found_sand = False
        while get_pos_z() > target:
            if get_ground_type() == Sand:
                found_sand = True
                break
            if get_ground_type() == Limestone:
                break
            dig()
        if not found_sand and get_ground_type() == Sand:
            found_sand = True
        if found_sand:
            z = get_pos_z()
            last_ok = (x, y, z)
            if dx != 0:
                end_coord = x
            else:
                end_coord = y
        else:
            if z - 2 < min_sand_z:
                break
            nx2 = x + dx
            ny2 = y + dy
            if nx2 < 0 or nx2 >= 30 or ny2 < 0 or ny2 >= 30:
                break
            move(direction)
            t2 = z - 2
            found2 = False
            while get_pos_z() > t2:
                if get_ground_type() == Sand:
                    found2 = True
                    break
                if get_ground_type() == Limestone:
                    break
                dig()
            if not found2 and get_ground_type() == Sand:
                found2 = True
            if found2:
                eroded.append((x, y))
                x = nx2
                y = ny2
                z = get_pos_z()
                last_ok = (x, y, z)
                if dx != 0:
                    end_coord = x
                else:
                    end_coord = y
            else:
                break
    if h_assist != None:
        wait_for(h_assist)
    return (end_coord, last_ok, eroded)


def pyramid_ray_assist(direction, z, n):
    back = South
    if direction == East:
        back = West
    elif direction == West:
        back = East
    elif direction == South:
        back = North
    Sand = Grounds.Sand
    Limestone = Grounds.Limestone
    for r in range(1, n + 1):
        move(direction)
        target = z - r
        until = get_time() + 0.12
        # 前一格清完后，当前列已吃到相邻开挖的塌方。
        while get_pos_z(back) > target + 1:
            if get_time() > until:
                return
        if get_pos_z() > target + 1:
            g = get_ground_type()
            if g != Sand and g != Limestone:
                dig()


def pyramid_mine_extra_blocks(x0, x1, y0, y1, floor, needed):
    spots = []
    for x in range(30):
        for y in range(30):
            if (x + y) % 2 != 0:
                continue
            if x >= x0 and x <= x1 and y >= y0 and y <= y1:
                continue
            spots.append((x, y))
            if len(spots) >= 16:
                break
        if len(spots) >= 16:
            break
    if len(spots) > 0:
        pyramid_dispatch_mine(spots, floor, needed)
    while num_items(Items.Block) < needed:
        if len(spots) > 0:
            pyramid_dispatch_mine(spots, floor - 16, needed)
        else:
            break


def pyramid_dispatch_mine(spots, min_z, needed):
    n = len(spots)
    if n == 1:
        mx, my = spots[0]
        pyramid_move_30(mx, my)
        while get_pos_z() > min_z and num_items(Items.Block) < needed:
            dig()
        return True
    mid = n // 2
    rs = []
    for i in range(mid, n):
        rs.append(spots[i])
    ls = []
    for i in range(mid):
        ls.append(spots[i])
    h = spawn_drone(pyramid_dispatch_mine, rs, min_z, needed)
    pyramid_dispatch_mine(ls, min_z, needed)
    if h == None:
        pyramid_dispatch_mine(rs, min_z, needed)
    else:
        wait_for(h)
    return True


def pyramid_move_30(tx, ty):
    pyramid_move_from_to_30(get_pos_x(), get_pos_y(), tx, ty)


def pyramid_move_from_to_30(cx, cy, tx, ty):
    dx = (tx - cx) % 30
    if dx <= 15:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(30 - dx):
            move(West)
    dy = (ty - cy) % 30
    if dy <= 15:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(30 - dy):
            move(South)


def pyramid_fast_unlock_power(target_power):
    set_world_size(5)
    Dirt = Grounds.Dirt
    Sand = Grounds.Sand
    Limestone = Grounds.Limestone
    Sunflower = Entities.Sunflower
    E = East
    W = West
    N = North
    S = South
    ring_steps = [
        (E, N, 1, 1), (E, N, 2, 1), (E, N, 3, 1), (E, None, 0, 0),
        (N, None, 0, 0), (N, W, 3, 2), (N, None, 0, 0), (N, None, 0, 0),
        (W, S, 3, 3), (W, S, 2, 3), (W, S, 1, 3), (W, None, 0, 0),
        (S, None, 0, 0), (S, E, 1, 2), (S, None, 0, 0),
    ]
    while num_items(Items.Power) < target_power:
        clear()
        while get_ground_type() != Dirt and get_ground_type(E) != Dirt and get_ground_type(N) != Dirt:
            clear()
        dig()
        dig()
        if get_ground_type() != Sand:
            dig()
            if get_ground_type() != Limestone:
                continue
            place(Sand)
        done = False
        eroded_mid = []
        for mdir, pdir, px, py in ring_steps:
            move(mdir)
            z = get_pos_z()
            if z == -3:
                done = True
                break
            while z > -2:
                dig()
                z = get_pos_z()
                if z == -3:
                    done = True
                    break
            if done:
                break
            if get_ground_type() != Sand:
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    done = True
                    break
            if pdir != None:
                if get_ground_type(pdir) != Sand or get_pos_z(pdir) != -1:
                    eroded_mid.append((px, py))
        if done:
            pyramid_move_5(2, 2)
            harvest()
            continue
        need_layer2 = []
        for mx, my in eroded_mid:
            pyramid_move_5(mx, my)
            z = get_pos_z()
            if z == -3:
                done = True
                break
            if z == 0:
                dig()
                z = get_pos_z()
                if z == -3:
                    done = True
                    break
                if get_ground_type() == Sand:
                    continue
            while get_pos_z() > -3:
                dig()
            place(Sand)
            need_layer2.append((mx, my))
        if not done and len(need_layer2) > 0:
            center_eroded = False
            lx, ly = need_layer2[len(need_layer2) - 1]
            cdir = None
            if lx == 2 and ly == 1:
                cdir = N
            elif lx == 2 and ly == 3:
                cdir = S
            elif lx == 1 and ly == 2:
                cdir = E
            elif lx == 3 and ly == 2:
                cdir = W
            if cdir != None:
                if get_ground_type(cdir) != Sand:
                    center_eroded = True
            else:
                place(Sand)
                z = get_pos_z()
                if z == -3:
                    done = True
                elif z == -1:
                    need_layer2.pop()
                else:
                    center_eroded = True
            if not done:
                if center_eroded:
                    pyramid_move_5(2, 2)
                    while get_ground_type() != Limestone:
                        dig()
                    place(Sand)
                i = len(need_layer2) - 1
                while i >= 0:
                    mx, my = need_layer2[i]
                    pyramid_move_5(mx, my)
                    if get_pos_z() == -3:
                        done = True
                        break
                    place(Sand)
                    if get_pos_z() == -3:
                        done = True
                        break
                    i -= 1
        pyramid_move_5(2, 2)
        if not done and get_entity_type() != Sunflower:
            if get_ground_type() != Sand and get_ground_type() != Limestone:
                while get_ground_type() != Limestone:
                    dig()
            for _ in range(3):
                if get_entity_type() == Sunflower:
                    break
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
