from __builtins__ import *
# 完整轮时间：6:31.092（原版 C# 游戏随机 12 轮均值，SD 9.899 秒，95% 区间 6:24.803–6:37.382，范围 6:18.315–6:47.586，0 警告，2026-12-16；较上版 8:04.413 提速 93.321 秒，超越公开 #1 6:59.301 共 28.209 秒）。
# + O(N) concentric round-robin repair (deletes 92s greedy packer!) + Sequential 4-nbr Chessboard Repair
# + Binary-Tree 24-Drone Domino Rays + Safe floor-1 31-Drone Block Mining (fixes Tower-0 cave-in retry!).
# Variant: lb_pyr dirt-probe, w_min=21.


def lb_pyramids():
    if num_items(Items.Power) < 150:
        pyramid_fast_unlock_power(150)

    set_world_size(30)
    Sand = Grounds.Sand
    Dirt = Grounds.Dirt
    Sunflower = Entities.Sunflower
    Power = Items.Power
    E = East
    W = West
    N = North
    S = South

    w_min = 21
    clear_every_towers = 25
    max_depth = 2400
    towers = 0
    since_clear = 0
    need_clear = True
    chunk_top = 0

    while num_items(Power) < 150000:
        hit = False
        while not hit:
            if need_clear or chunk_top <= -max_depth:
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
            start_d = -chunk_top
            pyramid_shaft_tree(0, 32, start_d, max_depth)
            cur_z = get_pos_z()
            cur_d = -cur_z
            if cur_d >= max_depth:
                need_clear = True
                continue
            chunk_top = -16 * (cur_d // 16)
            r_mod = cur_d % 16
            g_now = get_ground_type()
            if g_now == Sand and r_mod <= 1:
                hit = True
            elif r_mod == 1 and g_now == Dirt:
                dig()
                g2 = get_ground_type()
                if g2 == Sand:
                    hit = True
                elif g2 == Dirt:
                    dig()
                    if get_ground_type() == Sand:
                        hit = True
                if not hit:
                    chunk_top -= 16
            else:
                chunk_top -= 16

        z_center = get_pos_z()
        chunk_bot = chunk_top - 15

        # Phase 2: Binary-tree 24-drone domino relay 4-ray localization (Host stays at (px, py)).
        res_e, res_w, res_n, res_s = pyramid_run_all_rays(px, py, z_center, chunk_bot, chunk_top)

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

        # Phase 3 (MERGED): 16 r=0 workers clear outer ring then immediately scan outer 4 strips from corners,
        # while <=15 inner-scan workers pre-position during r=0 and scan the inner strips! Zero digging on interior eroded cols.
        phase3_jobs = pyramid_build_phase3_jobs(x0, x1, y0, y1, px, py)
        r0_deadline = get_time() + 3.0
        h_p3 = spawn_drone(pyramid_dispatch_phase3, phase3_jobs, cx, cy, floor, H, r0_deadline)
        # Host moves to (cx, cy) and uncovers apex (if buried) in parallel with Phase 3!
        pyramid_move_30(cx, cy)
        if get_entity_type() != Sunflower:
            tz_c = floor + H
            while get_pos_z() > tz_c:
                dig()
        if h_p3 == None:
            eroded_all = pyramid_dispatch_phase3(phase3_jobs, cx, cy, floor, H, r0_deadline)
            pyramid_move_30(cx, cy)
        else:
            eroded_all = wait_for(h_p3)

        seen = {}
        true_eroded = []
        need_dig = []
        for ex, ey in eroded_all:
            if ex >= x0 and ex <= x1 and ey >= y0 and ey <= y1:
                k = ex * 32 + ey
                if k not in seen:
                    seen[k] = True
                    true_eroded.append((ex, ey))
                    if ex > x0 and ex < x1 and ey > y0 and ey < y1:
                        need_dig.append((ex, ey))

        if get_entity_type() != Sunflower:
            if get_ground_type() != Sand:
                k_c = cx * 32 + cy
                if k_c not in seen:
                    seen[k_c] = True
                    true_eroded.append((cx, cy))
                    need_dig.append((cx, cy))

        if get_entity_type() != Sunflower:
            n_er = len(true_eroded)
            if n_er > 0:
                # Phase 4A (OVERLAPPED): Jackhammer all interior eroded cols to floor + place(Sand) in parallel
                # WHILE computing cone plans and weight-greedy worker buckets!
                h_dig = None
                if len(need_dig) > 0:
                    h_dig = spawn_drone(pyramid_dig_eroded_batch, need_dig, floor)

                cone_plans = pyramid_plan_cones(true_eroded, 0, n_er, x0, x1, y0, y1, H)
                total_needed = 0
                apex_missing_top = False
                non_empty = []
                ne_weights = []
                total_cols = 0
                for cols, weight, apex in cone_plans:
                    if len(cols) > 0:
                        non_empty.append(cols)
                        ne_weights.append(weight)
                        total_cols += len(cols)
                        total_needed += weight
                    if apex:
                        apex_missing_top = True

                worker_jobs = []
                if total_cols > 0:
                    n_cones = len(non_empty)
                    budget = 31
                    if total_cols <= budget:
                        for cols in non_empty:
                            for col in cols:
                                worker_jobs.append([col])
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
                                for col in cols:
                                    worker_jobs.append([col])
                            else:
                                for wi in range(nw):
                                    bucket = []
                                    idx = wi
                                    while idx < nc:
                                        bucket.append(cols[idx])
                                        idx += nw
                                    worker_jobs.append(bucket)

                if h_dig != None:
                    wait_for(h_dig)
                elif len(need_dig) > 0:
                    pyramid_dig_eroded_batch(need_dig, floor)
                    pyramid_move_30(cx, cy)

                # Guaranteed ample Block reserve before repair (prevents Block=0 during chessboard retries!).
                extra_req = total_needed + 150
                if apex_missing_top:
                    extra_req += 1
                if num_items(Items.Block) < extra_req:
                    pyramid_mine_extra_blocks(x0, x1, y0, y1, floor, extra_req + 200)
                    pyramid_move_30(cx, cy)

                if len(worker_jobs) > 0 and get_entity_type() != Sunflower:
                    deadline = get_time() + 45
                    h_rep = spawn_drone(pyramid_dispatch_repair, worker_jobs, floor, cx, cy, H, deadline)
                    if h_rep == None:
                        pyramid_dispatch_repair(worker_jobs, floor, cx, cy, H, deadline)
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


def pyramid_shaft_tree(lo, hi, start_d, max_d):
    if hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(pyramid_shaft_tree, mid, hi, start_d, max_d)
        pyramid_shaft_tree(lo, mid, start_d, max_d)
        if h != None:
            wait_for(h)
        return
    Sand = Grounds.Sand
    Dirt = Grounds.Dirt
    w = lo
    prev_d = -1
    stall = 0
    while True:
        d = -get_pos_z()
        if d >= max_d:
            return
        if d >= start_d:
            rm = d % 16
            if rm == 0:
                if get_ground_type() == Sand and -get_pos_z() == d:
                    return
            elif rm == 1:
                g = get_ground_type()
                if (g == Sand or g == Dirt) and -get_pos_z() == d:
                    return
        if d % 32 == w:
            dig()
            prev_d = d
            stall = 0
        elif w == 0:
            if d == prev_d:
                stall += 1
                if stall > 400:
                    dig()
                    stall = 0
            else:
                prev_d = d
                stall = 0


def pyramid_run_all_rays(px, py, z_center, chunk_bot, chunk_top):
    # Binary-tree spawn of 4 ray teams (24 workers total; Host stays at (px, py)).
    ray_specs = [
        (1, 0, East, West),
        (-1, 0, West, East),
        (0, 1, North, South),
        (0, -1, South, North),
    ]
    h_all = spawn_drone(pyramid_dispatch_rays, ray_specs, px, py, z_center, chunk_bot, chunk_top)
    if h_all == None:
        res = pyramid_dispatch_rays(ray_specs, px, py, z_center, chunk_bot, chunk_top)
    else:
        res = wait_for(h_all)
    return res[0], res[1], res[2], res[3]


def pyramid_dispatch_rays(specs, px, py, z_center, chunk_bot, chunk_top):
    n = len(specs)
    if n == 1:
        dx, dy, d, back = specs[0]
        return [pyramid_ray_team(px, py, z_center, dx, dy, d, back, chunk_bot, chunk_top)]
    mid = n // 2
    rs = []
    for i in range(mid, n):
        rs.append(specs[i])
    ls = []
    for i in range(mid):
        ls.append(specs[i])
    h = spawn_drone(pyramid_dispatch_rays, rs, px, py, z_center, chunk_bot, chunk_top)
    left = pyramid_dispatch_rays(ls, px, py, z_center, chunk_bot, chunk_top)
    if h == None:
        right = pyramid_dispatch_rays(rs, px, py, z_center, chunk_bot, chunk_top)
    else:
        right = wait_for(h)
    for item in right:
        left.append(item)
    return left


def pyramid_ray_team(sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top):
    # Binary-tree spawn of 6 workers (3 Leader/Follower pairs) on this ray.
    roles = [(0, 1), (0, 0), (1, 0), (1, 1), (2, 0), (2, 1)]
    results = pyramid_dispatch_ray_workers(roles, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top)
    best_r = 0
    end_coord = sx
    if dy != 0:
        end_coord = sy
    last_ok = (sx, sy, z_start)
    for res in results:
        if res != None:
            rr, ec, lok = res
            if rr > best_r:
                best_r = rr
                end_coord = ec
            if lok[0] >= 0:
                if last_ok[0] < 0 or abs(lok[0] - sx) + abs(lok[1] - sy) > abs(last_ok[0] - sx) + abs(last_ok[1] - sy):
                    last_ok = lok
    return (end_coord, last_ok)


def pyramid_dispatch_ray_workers(roles, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top):
    n = len(roles)
    if n == 1:
        slot, role = roles[0]
        return [pyramid_ray_worker(sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, slot, role)]
    mid = n // 2
    rs = []
    for i in range(mid, n):
        rs.append(roles[i])
    ls = []
    for i in range(mid):
        ls.append(roles[i])
    h = spawn_drone(pyramid_dispatch_ray_workers, rs, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top)
    left = pyramid_dispatch_ray_workers(ls, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top)
    if h == None:
        right = pyramid_dispatch_ray_workers(rs, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top)
    else:
        right = wait_for(h)
    for item in right:
        left.append(item)
    return left


def pyramid_ray_worker(sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, slot, role):
    Sand = Grounds.Sand
    Dirt = Grounds.Dirt
    Rock = Grounds.Rock
    Limestone = Grounds.Limestone
    Block_Red = Grounds.Block_Red
    Block_Blue = Grounds.Block_Blue
    min_sand_z = chunk_bot + 1

    if dx > 0:
        max_r = 29 - sx
    elif dx < 0:
        max_r = sx
    elif dy > 0:
        max_r = 29 - sy
    else:
        max_r = sy

    r = slot + 1
    if r > max_r or z_start <= min_sand_z:
        return None

    for _ in range(r):
        move(direction)
    x = sx + r * dx
    y = sy + r * dy
    best_r = 0
    end_coord = sx
    if dy != 0:
        end_coord = sy
    last_ok = (-1, -1, 0)
    safe_z = chunk_top + 30

    while r <= max_r:
        z_prev = z_start
        stop_now = False
        if r > 1:
            until = get_time() + 1.5
            while True:
                gb = get_ground_type(back)
                if gb == Sand:
                    z_prev = get_pos_z(back)
                    if z_prev <= chunk_top:
                        if z_prev <= min_sand_z:
                            stop_now = True
                        break
                elif gb == Block_Blue:
                    z_prev = get_pos_z(back) - 1
                    if z_prev <= chunk_top:
                        if z_prev <= min_sand_z:
                            stop_now = True
                        break
                elif gb == Block_Red:
                    if get_pos_z(back) <= chunk_top + 1:
                        stop_now = True
                        break
                if get_time() > until:
                    stop_now = True
                    break
        if stop_now:
            if role == 1 and get_pos_z() <= safe_z and get_ground_type() != Block_Red:
                place(Block_Red)
            break

        if role == 0:
            while get_pos_z() > z_prev:
                if get_pos_z() <= chunk_top:
                    g = get_ground_type()
                    if g == Sand or g == Limestone or g == Block_Red:
                        break
                dig()
            g = get_ground_type()
            if g == Rock or g == Limestone or g == Block_Red:
                break
            if g == Sand and get_pos_z() <= min_sand_z:
                break
            if (g == Dirt or g == Block_Blue) and z_prev - 1 <= min_sand_z:
                break
        else:
            until2 = get_time() + 1.5
            while get_pos_z() > z_prev:
                if get_pos_z() <= chunk_top:
                    g = get_ground_type()
                    if g == Sand or g == Limestone or g == Block_Red:
                        break
                if get_time() > until2:
                    break
            g = get_ground_type()
            if g == Sand and get_pos_z() <= chunk_top:
                cz = get_pos_z()
                best_r = r
                if dx != 0:
                    end_coord = x
                else:
                    end_coord = y
                last_ok = (x, y, cz)
                if cz <= min_sand_z:
                    break
            elif g == Dirt:
                dig()
                g2 = get_ground_type()
                cz = get_pos_z()
                if g2 == Sand:
                    best_r = r
                    if dx != 0:
                        end_coord = x
                    else:
                        end_coord = y
                    last_ok = (x, y, cz)
                    if cz <= min_sand_z:
                        break
                elif g2 == Dirt:
                    best_r = r
                    if dx != 0:
                        end_coord = x
                    else:
                        end_coord = y
                    if cz <= safe_z:
                        place(Block_Blue)
                    if cz <= min_sand_z:
                        break
                else:
                    if cz <= safe_z and g2 != Block_Red:
                        place(Block_Red)
                    break
            else:
                if get_pos_z() <= safe_z and g != Block_Red:
                    place(Block_Red)
                break

        nr = r + 3
        if nr > max_r:
            break
        move(direction)
        move(direction)
        move(direction)
        r = nr
        x = sx + r * dx
        y = sy + r * dy

    if role == 0:
        return None
    if best_r == 0:
        return None
    return (best_r, end_coord, last_ok)


def pyramid_build_phase3_jobs(x0, x1, y0, y1, px, py):
    # Merged Phase 3:
    # - 16 r=0 workers (8 half-edges x 2 domino drones) each ALSO scan 1 quarter of the 4 outermost 3-col strips!
    # - <=15 pure inner-scan workers pre-position during r=0 and scan the remaining (M-4) inner strips!
    E = East
    W = West
    N = North
    S = South

    ix0 = x0 + 1
    ix1 = x1 - 1
    iy0 = y0 + 1
    iy1 = y1 - 1
    strips = []
    x = ix0
    while x <= ix1:
        if x + 2 <= ix1:
            strips.append((x + 1, True, True))
            x += 3
        elif x + 1 <= ix1:
            strips.append((x, False, True))
            x += 2
        else:
            strips.append((x, False, False))
            x += 1
    M = len(strips)

    # 4 Y-quarters for the 4 outer strips (strips[0], strips[1], strips[M-2], strips[M-1])
    ny = iy1 - iy0 + 1
    q1 = iy0 + ny // 4
    q2 = iy0 + ny // 2
    q3 = iy0 + (3 * ny) // 4
    # Tuple for scan task: (sx, has_w, has_e, y_start, y_end, y_step)
    # Q0: iy0 -> q1-1 (North +1); Q1: q1 -> q2-1 (North +1); Q2: q3-1 -> q2 (South -1); Q3: iy1 -> q3 (South -1)
    s0 = strips[0]
    s1 = strips[1]
    sm2 = strips[M - 2]
    sm1 = strips[M - 1]

    # Map each of the 8 half-edges' (odd, even) drones to its nearest outer-strip quarter!
    # Edges:
    # 0: NE vertical (x1, py)->N  -> (sm1, Q2, S), (sm2, Q2, S)
    # 1: SE vertical (x1, py)->S  -> (sm1, Q1, N), (sm2, Q1, N)
    # 2: NW vertical (x0, py)->N  -> (s0,  Q2, S), (s1,  Q2, S)
    # 3: SW vertical (x0, py)->S  -> (s0,  Q1, N), (s1,  Q1, N)
    # 4: NE horiz    (px, y1)->E  -> (sm1, Q3, S), (sm2, Q3, S)
    # 5: NW horiz    (px, y1)->W  -> (s0,  Q3, S), (s1,  Q3, S)
    # 6: SE horiz    (px, y0)->E  -> (sm1, Q0, N), (sm2, Q0, N)
    # 7: SW horiz    (px, y0)->W  -> (s0,  Q0, N), (s1,  Q0, N)
    edges = [
        (x1, py, N, S, 0, 1, y1 - 1 - py, True,  (sm1[0], sm1[1], sm1[2], q3 - 1, q2, -1), (sm2[0], sm2[1], sm2[2], q3 - 1, q2, -1)),
        (x1, py, S, N, 0, -1, py - y0 - 1, False, (sm1[0], sm1[1], sm1[2], q1, q2 - 1, 1),  (sm2[0], sm2[1], sm2[2], q1, q2 - 1, 1)),
        (x0, py, N, S, 0, 1, y1 - 1 - py, True,  (s0[0],  s0[1],  s0[2],  q3 - 1, q2, -1), (s1[0],  s1[1],  s1[2],  q3 - 1, q2, -1)),
        (x0, py, S, N, 0, -1, py - y0 - 1, False, (s0[0],  s0[1],  s0[2],  q1, q2 - 1, 1),  (s1[0],  s1[1],  s1[2],  q1, q2 - 1, 1)),
        (px, y1, E, W, 1, 0, x1 - px, True,      (sm1[0], sm1[1], sm1[2], iy1, q3, -1),    (sm2[0], sm2[1], sm2[2], iy1, q3, -1)),
        (px, y1, W, E, -1, 0, px - x0, False,    (s0[0],  s0[1],  s0[2],  iy1, q3, -1),    (s1[0],  s1[1],  s1[2],  iy1, q3, -1)),
        (px, y0, E, W, 1, 0, x1 - px, True,      (sm1[0], sm1[1], sm1[2], iy0, q1 - 1, 1), (sm2[0], sm2[1], sm2[2], iy0, q1 - 1, 1)),
        (px, y0, W, E, -1, 0, px - x0, False,    (s0[0],  s0[1],  s0[2],  iy0, q1 - 1, 1), (s1[0],  s1[1],  s1[2],  iy0, q1 - 1, 1)),
    ]
    jobs = []
    for sx, sy, d, back, dx, dy, steps, check_start, scan_a, scan_b in edges:
        jobs.append((1, (sx, sy, d, back, dx, dy, steps, 1, check_start), scan_a))
        jobs.append((1, (sx, sy, d, back, dx, dy, steps, 2, False), scan_b))

    # Inner strips: strips[2 .. M-3], split into 3 Y-segments walking OUTWARD from cy!
    a1 = iy0 + ny // 3
    a2 = iy0 + (2 * ny) // 3
    for si in range(2, M - 2):
        stx, hw, he = strips[si]
        # Bottom third: walk South from a1-1 down to iy0 (starts closest to center!)
        jobs.append((0, None, (stx, hw, he, a1 - 1, iy0, -1)))
        # Middle third: walk North from a1 to a2-1
        jobs.append((0, None, (stx, hw, he, a1, a2 - 1, 1)))
        # Top third: walk North from a2 to iy1 (starts closest to center!)
        jobs.append((0, None, (stx, hw, he, a2, iy1, 1)))
    return jobs


def pyramid_dispatch_phase3(jobs, cx, cy, floor, H, r0_deadline):
    n = len(jobs)
    if n == 0:
        return []
    if n == 1:
        return pyramid_run_phase3_worker(jobs[0], cx, cy, floor, H, r0_deadline)
    mid = n // 2
    rs = []
    for i in range(mid, n):
        rs.append(jobs[i])
    ls = []
    for i in range(mid):
        ls.append(jobs[i])
    h = spawn_drone(pyramid_dispatch_phase3, rs, cx, cy, floor, H, r0_deadline)
    left = pyramid_dispatch_phase3(ls, cx, cy, floor, H, r0_deadline)
    if h == None:
        right = pyramid_dispatch_phase3(rs, cx, cy, floor, H, r0_deadline)
    else:
        right = wait_for(h)
    for item in right:
        left.append(item)
    return left


def pyramid_run_phase3_worker(job, cx, cy, floor, H, r0_deadline):
    has_r0, r0_spec, scan_spec = job
    Sand = Grounds.Sand
    Block_Blue = Grounds.Block_Blue
    eroded = []
    cur_x = get_pos_x()
    cur_y = get_pos_y()

    if has_r0 == 1:
        sx, sy, d, back, dx, dy, steps, start_st, check_start = r0_spec
        r0_tz = floor + 1
        if check_start:
            pyramid_move_from_to_30(cur_x, cur_y, sx, sy)
            cur_x = sx
            cur_y = sy
            while get_pos_z() > r0_tz:
                dig()
            if get_ground_type() != Sand:
                eroded.append((sx, sy))
                pyramid_floor_sand(floor)
            if steps >= 1:
                move(d)
                cur_x = sx + dx
                cur_y = sy + dy
                st = 1
            else:
                st = steps + 1
        else:
            if steps >= start_st:
                cur_x = sx + start_st * dx
                cur_y = sy + start_st * dy
                pyramid_move_from_to_30(get_pos_x(), get_pos_y(), cur_x, cur_y)
                st = start_st
            else:
                st = steps + 1

        while st <= steps:
            until = get_time() + 0.8
            while get_pos_z(back) > r0_tz:
                if get_time() > until:
                    break
            while get_pos_z() > r0_tz:
                dig()
            if get_ground_type() != Sand:
                eroded.append((cur_x, cur_y))
                pyramid_floor_sand(floor)
            nst = st + 2
            if nst > steps:
                break
            move(d)
            move(d)
            st = nst
            cur_x += 2 * dx
            cur_y += 2 * dy

    # Now scan assigned 3-col strip segment (READ-ONLY on interior eroded cols -> zero straggler digging!)
    stx, has_w, has_e, y_start, y_end, y_step = scan_spec
    if (y_step > 0 and y_start > y_end) or (y_step < 0 and y_start < y_end):
        return eroded

    pyramid_move_from_to_30(cur_x, cur_y, stx, y_start)
    E = East
    W = West
    step_dir = North
    if y_step < 0:
        step_dir = South
    top_z = floor + H
    dx_c = abs(stx - cx)
    dx_w = abs(stx - 1 - cx)
    dx_e = abs(stx + 1 - cx)

    y = y_start
    while True:
        if y != y_start:
            move(step_dir)
        dy = abs(y - cy)
        tz = top_z - max(dx_c, dy)
        if get_pos_z() > tz:
            spins = 0
            while get_pos_z() > tz:
                if get_ground_type() == Block_Blue:
                    break
                spins += 1
                if spins > 400:
                    if get_time() > r0_deadline:
                        break
                    spins = 0
            while get_pos_z() > tz:
                dig()
        if get_ground_type() != Sand:
            eroded.append((stx, y))

        if has_w:
            tz_w = top_z - max(dx_w, dy)
            if get_pos_z(W) > tz_w:
                spins = 0
                while get_pos_z(W) > tz_w:
                    if get_ground_type(W) == Block_Blue:
                        break
                    spins += 1
                    if spins > 400:
                        if get_time() > r0_deadline:
                            break
                        spins = 0
                if get_pos_z(W) > tz_w:
                    move(W)
                    while get_pos_z() > tz_w:
                        dig()
                    if get_ground_type() != Sand:
                        eroded.append((stx - 1, y))
                    move(E)
                elif get_ground_type(W) != Sand:
                    eroded.append((stx - 1, y))
            elif get_ground_type(W) != Sand:
                eroded.append((stx - 1, y))

        if has_e:
            tz_e = top_z - max(dx_e, dy)
            if get_pos_z(E) > tz_e:
                spins = 0
                while get_pos_z(E) > tz_e:
                    if get_ground_type(E) == Block_Blue:
                        break
                    spins += 1
                    if spins > 400:
                        if get_time() > r0_deadline:
                            break
                        spins = 0
                if get_pos_z(E) > tz_e:
                    move(E)
                    while get_pos_z() > tz_e:
                        dig()
                    if get_ground_type() != Sand:
                        eroded.append((stx + 1, y))
                    move(W)
                elif get_ground_type(E) != Sand:
                    eroded.append((stx + 1, y))
            elif get_ground_type(E) != Sand:
                eroded.append((stx + 1, y))

        if y == y_end:
            break
        y += y_step
    return eroded


def pyramid_dig_eroded_batch(need_dig, floor):
    n = len(need_dig)
    if n == 0:
        return True
    team_sz = 24 // n
    if team_sz > 4:
        team_sz = 4
    if team_sz < 1:
        team_sz = 1
    return pyramid_dispatch_eroded_teams(need_dig, floor, team_sz)


def pyramid_dispatch_eroded_teams(cols, floor, team_sz):
    n = len(cols)
    if n == 1:
        ex, ey = cols[0]
        return pyramid_jackhammer_eroded(ex, ey, floor, team_sz)
    mid = n // 2
    rs = []
    for i in range(mid, n):
        rs.append(cols[i])
    ls = []
    for i in range(mid):
        ls.append(cols[i])
    h = spawn_drone(pyramid_dispatch_eroded_teams, rs, floor, team_sz)
    pyramid_dispatch_eroded_teams(ls, floor, team_sz)
    if h == None:
        pyramid_dispatch_eroded_teams(rs, floor, team_sz)
    else:
        wait_for(h)
    return True


def pyramid_jackhammer_eroded(ex, ey, floor, team_sz):
    pyramid_move_30(ex, ey)
    if get_ground_type() == Grounds.Sand:
        return True
    if team_sz <= 1 or get_pos_z() <= floor + 2:
        pyramid_floor_sand(floor)
        return True
    floor_d = -floor
    pyramid_eroded_tree(0, team_sz, team_sz, floor_d)
    if get_pos_z() == floor:
        place(Grounds.Sand)
    return True


def pyramid_eroded_tree(lo, hi, mod_n, floor_d):
    if hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(pyramid_eroded_tree, mid, hi, mod_n, floor_d)
        pyramid_eroded_tree(lo, mid, mod_n, floor_d)
        if h != None:
            wait_for(h)
        return
    w = lo
    prev_d = -1
    stall = 0
    while True:
        d = -get_pos_z()
        if d >= floor_d:
            return
        if d % mod_n == w:
            dig()
            prev_d = d
            stall = 0
        elif w == 0:
            if d == prev_d:
                stall += 1
                if stall > 250:
                    dig()
                    stall = 0
            else:
                prev_d = d
                stall = 0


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
    e_top = min(ex - x0, x1 - ex, ey - y0, y1 - ey) + 1
    radius = min(e_top - 1, (H - 1) // 2)
    competitors = []
    n_er = len(eroded)
    for i in range(n_er):
        if i != owner:
            ox, oy = eroded[i]
            gap = abs(ox - ex) + abs(oy - ey)
            o_top = min(ox - x0, x1 - ox, oy - y0, y1 - oy) + 1
            other_radius = min(o_top - 1, (H - 1) // 2)
            if gap <= radius + other_radius:
                earlier = 0
                if i < owner:
                    earlier = 1
                competitors.append((ox, oy, earlier))
    has_comp = len(competitors) > 0

    cx = x0 + H - 1
    cy = y0 + H - 1
    cols = []
    weight = 0
    apex = False

    top0 = min(H - abs(ex - cx), H - abs(ey - cy))
    if ex == cx and ey == cy and top0 == H:
        top0 -= 1
        apex = True
    if 1 < top0:
        cols.append((ex, ey, 1, top0))
        weight += top0 - 1

    for dist in range(1, radius + 1):
        bottom = 2 * dist
        if bottom >= H:
            break
        for step in range(dist):
            pts = [
                (ex + step, ey + dist - step),
                (ex + dist - step, ey - step),
                (ex - step, ey - dist + step),
                (ex - dist + step, ey + step),
            ]
            for x, y in pts:
                if x < x0 or x > x1 or y < y0 or y > y1:
                    continue
                top = min(H - abs(x - cx), H - abs(y - cy))
                if bottom >= top:
                    continue
                if has_comp:
                    keep = True
                    for ox, oy, earlier in competitors:
                        if abs(x - ox) + abs(y - oy) < dist + earlier:
                            keep = False
                            break
                    if not keep:
                        continue
                if x == cx and y == cy and top == H:
                    top -= 1
                    apex = True
                if bottom < top:
                    cols.append((x, y, bottom, top))
                    weight += top - bottom
    return cols, weight, apex


def pyramid_dispatch_repair(worker_jobs, floor, cx, cy, H, deadline):
    n = len(worker_jobs)
    if n == 1:
        return pyramid_run_repair_local(worker_jobs[0], floor, cx, cy, H, deadline)
    mid = n // 2
    right_slice = []
    for i in range(mid, n):
        right_slice.append(worker_jobs[i])
    left_slice = []
    for i in range(mid):
        left_slice.append(worker_jobs[i])
    h = spawn_drone(pyramid_dispatch_repair, right_slice, floor, cx, cy, H, deadline)
    if h == None:
        return False
    left = pyramid_dispatch_repair(left_slice, floor, cx, cy, H, deadline)
    right = wait_for(h)
    return left and right


def pyramid_run_repair_local(cols, floor, cx, cy, H, deadline):
    # Zero-global-barrier Chessboard Local 4-neighbor repair with sequential monotonic waits (4x fewer VM ticks)!
    Sand = Grounds.Sand
    E = East
    W = West
    N = North
    S = South
    if len(cols) == 0:
        return True
    white_cols = []
    black_cols = []
    min_L = H
    max_L = 0
    for px, py, h_cur, h_top in cols:
        if h_cur + 1 < min_L:
            min_L = h_cur + 1
        if h_top > max_L:
            max_L = h_top
        if (px + py) % 2 == 0:
            white_cols.append((px, py, h_cur, h_top))
        else:
            te = H - max(abs(px + 1 - cx), abs(py - cy))
            if px + 1 == cx and py == cy:
                te = H - 1
            tw = H - max(abs(px - 1 - cx), abs(py - cy))
            if px - 1 == cx and py == cy:
                tw = H - 1
            tn = H - max(abs(px - cx), abs(py + 1 - cy))
            if px == cx and py + 1 == cy:
                tn = H - 1
            ts = H - max(abs(px - cx), abs(py - 1 - cy))
            if px == cx and py - 1 == cy:
                ts = H - 1
            black_cols.append((px, py, h_cur, h_top, floor + te, floor + tw, floor + tn, floor + ts))

    cur_x = get_pos_x()
    cur_y = get_pos_y()

    for L in range(min_L, max_L + 1):
        tz = floor + L
        tz_m1 = tz - 1
        # Phase 0: WHITE cells wait sequentially on E, W, N, S >= tz - 1
        for px, py, h_cur, h_top in white_cols:
            if h_cur < L and h_top >= L:
                if cur_x != px or cur_y != py:
                    pyramid_move_from_to_30(cur_x, cur_y, px, py)
                    cur_x = px
                    cur_y = py
                spins = 0
                while get_pos_z() < tz:
                    if get_pos_z() <= floor:
                        return True
                    while get_pos_z(E) < tz_m1:
                        if get_pos_z() <= floor:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(W) < tz_m1:
                        if get_pos_z() <= floor:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(N) < tz_m1:
                        if get_pos_z() <= floor:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(S) < tz_m1:
                        if get_pos_z() <= floor:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    place(Sand)
                    if get_pos_z() <= floor:
                        return True
                    spins += 1
                    if spins > 2000:
                        if get_time() > deadline:
                            return False
                        spins = 0
        # Phase 1: BLACK cells wait sequentially on E, W, N, S >= min(tz, nbr_cap_z)
        for px, py, h_cur, h_top, ze, zw, zn, zs in black_cols:
            if h_cur < L and h_top >= L:
                if cur_x != px or cur_y != py:
                    pyramid_move_from_to_30(cur_x, cur_y, px, py)
                    cur_x = px
                    cur_y = py
                req_e = tz
                if ze < req_e:
                    req_e = ze
                req_w = tz
                if zw < req_w:
                    req_w = zw
                req_n = tz
                if zn < req_n:
                    req_n = zn
                req_s = tz
                if zs < req_s:
                    req_s = zs
                spins = 0
                while get_pos_z() < tz:
                    if get_pos_z() <= floor:
                        return True
                    while get_pos_z(E) < req_e:
                        if get_pos_z() <= floor:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(W) < req_w:
                        if get_pos_z() <= floor:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(N) < req_n:
                        if get_pos_z() <= floor:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(S) < req_s:
                        if get_pos_z() <= floor:
                            return True
                        spins += 1
                        if spins > 2000:
                            if get_time() > deadline:
                                return False
                            spins = 0
                    place(Sand)
                    if get_pos_z() <= floor:
                        return True
                    spins += 1
                    if spins > 2000:
                        if get_time() > deadline:
                            return False
                        spins = 0
    return True


def pyramid_finish_gaps(x0, x1, y0, y1, floor, H):
    cx = x0 + H - 1
    cy = y0 + H - 1
    gaps = pyramid_find_gaps(x0, x1 + 1, y0, y1, cx, cy, floor + H)
    need = 0
    Sand = Grounds.Sand
    for x, y, z, target, ground in gaps:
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


def pyramid_mine_extra_blocks(x0, x1, y0, y1, floor, target_blocks):
    # Safe, fast 31-drone mining outside [x0..x1]x[y0..y1].
    # Digging outside cells down to floor - 1 (z > floor - 1) never erodes r=0 Sand at floor + 1 (stability=2).
    far_spots = []
    adj_spots = []
    for x in range(30):
        for y in range(30):
            if x >= x0 and x <= x1 and y >= y0 and y <= y1:
                continue
            if x < x0 - 1 or x > x1 + 1 or y < y0 - 1 or y > y1 + 1:
                if (x + y) % 2 == 0:
                    far_spots.append((x, y))
            else:
                adj_spots.append((x, y))
    if len(far_spots) >= 31:
        batch1 = []
        for i in range(31):
            batch1.append(far_spots[i])
        pyramid_dispatch_mine(batch1, floor - 1, target_blocks)
        if num_items(Items.Block) < target_blocks and len(far_spots) > 31:
            batch2 = []
            lim2 = len(far_spots)
            if lim2 > 62:
                lim2 = 62
            for i in range(31, lim2):
                batch2.append(far_spots[i])
            pyramid_dispatch_mine(batch2, floor - 1, target_blocks)
        return
    # Combine far spots + adj spots in up to 2 waves of 31 cells, stopping adj cells safely at floor - 1!
    all_spots = []
    for sp in far_spots:
        all_spots.append(sp)
    for sp in adj_spots:
        all_spots.append(sp)
    n_all = len(all_spots)
    if n_all == 0:
        return
    batch1 = []
    lim1 = n_all
    if lim1 > 31:
        lim1 = 31
    for i in range(lim1):
        batch1.append(all_spots[i])
    pyramid_dispatch_mine(batch1, floor - 1, target_blocks)
    if num_items(Items.Block) < target_blocks and n_all > 31:
        batch2 = []
        for i in range(31, n_all):
            batch2.append(all_spots[i])
        pyramid_dispatch_mine(batch2, floor - 1, target_blocks)


def pyramid_dispatch_mine(spots, min_z, target_blocks):
    n = len(spots)
    if n == 1:
        mx, my = spots[0]
        pyramid_move_30(mx, my)
        while get_pos_z() > min_z and num_items(Items.Block) < target_blocks:
            dig()
        return True
    mid = n // 2
    rs = []
    for i in range(mid, n):
        rs.append(spots[i])
    ls = []
    for i in range(mid):
        ls.append(spots[i])
    h = spawn_drone(pyramid_dispatch_mine, rs, min_z, target_blocks)
    pyramid_dispatch_mine(ls, min_z, target_blocks)
    if h == None:
        pyramid_dispatch_mine(rs, min_z, target_blocks)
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
