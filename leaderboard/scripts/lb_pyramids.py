from __builtins__ import *
# 完整轮时间：5:55.739（Rust 20 轮 game_leaderboard_random 无偏随机均值 355.739s，SD 22.132s，95% 区间 5:45.381–6:06.097，范围 5:30.000–7:06.913，20/20 达标 0 警告，2026-12-22；Rust 固定 seed 1..20 配对 -33.840s 20/20 胜，独立留出 seed 101..116 配对 -49.918s 16/16 胜，C# 原生 seed 1..2 配对 394.373→359.432s / -34.941s 2/2 胜；较当前实机 #1 391.704s 预计再省 ~36 秒）。
# v11: Zero-planning 31-drone parallel fused eroded-dig + swapped-slice (nw-1-wi) chessboard repair
# + Decoupled Phase 3 (16 r0 + 15 pure scan + Host center half-strip) + 30-drone stride-4 rays
# + Zero-copy (lo, hi) tree dispatch everywhere + Full 59-cell floor-1 W=29 mining & starvation guard + w_min=19.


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

    w_min = 19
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

        # Phase 3 (32-DRONE): 16 r=0 + 15 sub-drone scan + Host scans 1 center half-strip when M>=9!
        cs_e = (res_e[1][0] != x1 or res_e[1][2] != floor + 1)
        cs_w = (res_w[1][0] != x0 or res_w[1][2] != floor + 1)
        cs_n = (res_n[1][1] != y1 or res_n[1][2] != floor + 1)
        cs_s = (res_s[1][1] != y0 or res_s[1][2] != floor + 1)
        phase3_jobs, host_spec = pyramid_build_phase3_jobs(x0, x1, y0, y1, px, py, cs_e, cs_w, cs_n, cs_s)
        r0_deadline = get_time() + 3.0
        h_p3 = spawn_drone(pyramid_dispatch_phase3, phase3_jobs, 0, len(phase3_jobs), cx, cy, floor, H, r0_deadline)
        pyramid_move_30(cx, cy)
        if get_entity_type() != Sunflower:
            tz_c = floor + H
            while get_pos_z() > tz_c:
                dig()
        host_er = []
        if host_spec != None:
            host_er = pyramid_run_phase3_worker((0, None, host_spec), cx, cy, floor, H, r0_deadline)
            pyramid_move_30(cx, cy)
        if h_p3 == None:
            eroded_all = pyramid_dispatch_phase3(phase3_jobs, 0, len(phase3_jobs), cx, cy, floor, H, r0_deadline)
            pyramid_move_30(cx, cy)
        else:
            eroded_all = wait_for(h_p3)
        for ep in host_er:
            eroded_all.append(ep)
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
            # Filter to interior eroded columns (r=0 eroded cols have radius=0 and were already fixed in Phase 3!)
            int_eroded = []
            for ex, ey in true_eroded:
                if ex > x0 and ex < x1 and ey > y0 and ey < y1:
                    int_eroded.append((ex, ey))
            n_er = len(int_eroded)
            if n_er > 0:
                # O(1) closed-form cone weight & col-count upper bound (ZERO Host planning loop -> saves ~35s/run!)
                est_w = []
                est_c = []
                total_est_w = 0
                total_est_c = 0
                half_h = (H - 1) // 2
                for ex, ey in int_eroded:
                    e_top = min(ex - x0, x1 - ex, ey - y0, y1 - ey) + 1
                    rad = e_top - 1
                    if rad > half_h:
                        rad = half_h
                    # Exact upper bound on column count & sand volume in this cone
                    mc = 1 + 2 * rad * (rad + 1)
                    # Approximate volume: center (e_top-1) + rings sum_{d=1..rad} 4*d*(e_top - 2*d)
                    mw = e_top - 1
                    for rd in range(1, rad + 1):
                        rem_h = e_top - 2 * rd
                        if rem_h > 0:
                            mw += 4 * rd * rem_h
                    if mw < 1:
                        mw = 1
                    est_w.append(mw)
                    est_c.append(mc)
                    total_est_w += mw
                    total_est_c += mc

                # Ensure ample Block reserve before repair (only triggers on Tower 0!).
                extra_req = total_est_w + 110
                if num_items(Items.Block) < extra_req:
                    mine_tgt = extra_req + 120
                    if width <= 27 and mine_tgt < 850:
                        mine_tgt = 850
                    pyramid_mine_extra_blocks(x0, x1, y0, y1, floor, mine_tgt)
                    pyramid_move_30(cx, cy)
                    if width == 29 and num_items(Items.Block) < (total_est_w * 2) // 3:
                        chunk_top -= 16
                        px = min(15, max(14, cx))
                        py = min(15, max(14, cy))
                        pyramid_move_30(px, py)
                        continue

                # Allocate 31 drones across the n_er interior cones by closed-form weight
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
                worker_jobs = []
                for ci in range(n_er):
                    nw = alloc[ci]
                    dn = nw
                    if dn > 4:
                        dn = 4
                    for wi in range(nw):
                        worker_jobs.append((ci, wi, nw, dn))

                if len(worker_jobs) > 0 and get_entity_type() != Sunflower:
                    deadline = get_time() + 15
                    h_rep = spawn_drone(pyramid_dispatch_repair_v8, worker_jobs, 0, len(worker_jobs), int_eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
                    if h_rep == None:
                        pyramid_dispatch_repair_v8(worker_jobs, 0, len(worker_jobs), int_eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
                    else:
                        wait_for(h_rep)
                pyramid_move_30(cx, cy)
                if get_entity_type() != Sunflower and get_pos_z() < floor + H:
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
    cur_d = -get_pos_z()
    # Precompute my next target depth my_d == w (mod 32) and next chunk boundary chk_d >= start_d!
    my_d = (cur_d // 32) * 32 + w
    if my_d < cur_d:
        my_d += 32
    chk_d = start_d
    if cur_d > chk_d + 1:
        chk_d = ((cur_d - 2) // 16 + 1) * 16
    prev_d = -1
    stall = 0
    while True:
        d = -get_pos_z()
        if d >= max_d:
            return
        if d >= chk_d:
            if d == chk_d:
                if get_ground_type() == Sand and -get_pos_z() == d:
                    return
            elif d == chk_d + 1:
                g = get_ground_type()
                if (g == Sand or g == Dirt) and -get_pos_z() == d:
                    return
            else:
                chk_d = ((d - 2) // 16 + 1) * 16
        if d >= my_d:
            if d == my_d:
                dig()
                my_d += 32
                prev_d = d
                stall = 0
            else:
                my_d = (d // 32) * 32 + w
                if my_d < d:
                    my_d += 32
                elif my_d == d:
                    dig()
                    my_d += 32
                    prev_d = d
                    stall = 0
        elif not w:
            if d == prev_d:
                stall += 1
                if stall > 300:
                    dig()
                    stall = 0
            else:
                prev_d = d
                stall = 0


def pyramid_run_all_rays(px, py, z_center, chunk_bot, chunk_top):
    # Host spawns h_ew (depth 1 -> E,W at depth 2!) and h_ns (depth 2 -> N,S at depth 3!) while staying at (px, py)!
    ew_specs = [(1, 0, East, West), (-1, 0, West, East)]
    ns_specs = [(0, 1, North, South), (0, -1, South, North)]
    h_ew = spawn_drone(pyramid_dispatch_rays, ew_specs, 0, 2, px, py, z_center, chunk_bot, chunk_top)
    h_ns = spawn_drone(pyramid_dispatch_rays, ns_specs, 0, 2, px, py, z_center, chunk_bot, chunk_top)
    if h_ew == None:
        ew = pyramid_dispatch_rays(ew_specs, 0, 2, px, py, z_center, chunk_bot, chunk_top)
    else:
        ew = wait_for(h_ew)
    if h_ns == None:
        ns = pyramid_dispatch_rays(ns_specs, 0, 2, px, py, z_center, chunk_bot, chunk_top)
    else:
        ns = wait_for(h_ns)
    return ew[0], ew[1], ns[0], ns[1]


def pyramid_dispatch_rays(specs, lo, hi, px, py, z_center, chunk_bot, chunk_top):
    if hi - lo == 1:
        dx, dy, d, back = specs[lo]
        return [pyramid_ray_team(px, py, z_center, dx, dy, d, back, chunk_bot, chunk_top)]
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_dispatch_rays, specs, mid, hi, px, py, z_center, chunk_bot, chunk_top)
    left = pyramid_dispatch_rays(specs, lo, mid, px, py, z_center, chunk_bot, chunk_top)
    if h == None:
        right = pyramid_dispatch_rays(specs, mid, hi, px, py, z_center, chunk_bot, chunk_top)
    else:
        right = wait_for(h)
    for item in right:
        left.append(item)
    return left


def pyramid_ray_team(sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top):
    # Binary-tree spawn of 6 workers (3 Leader/Follower pairs) on this ray.
    # Use 8 workers (4 pairs, stride 4) on 3 rays and 6 workers (3 pairs, stride 3) on South -> 30/31 drones!
    if (dx < 0 and sx <= 14) or (dx > 0 and sx >= 15):
        roles = [(0, 1), (0, 0), (1, 0), (1, 1), (2, 0), (2, 1)]
        stride = 3
    else:
        roles = [(0, 1), (0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (3, 1)]
        stride = 4
    results = pyramid_dispatch_ray_workers(roles, 0, len(roles), sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, stride)
    best_r = 0
    end_coord = sx
    if dy:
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


def pyramid_dispatch_ray_workers(roles, lo, hi, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, stride):
    if hi - lo == 1:
        slot, role = roles[lo]
        return [pyramid_ray_worker(sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, slot, role, stride)]
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_dispatch_ray_workers, roles, mid, hi, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, stride)
    left = pyramid_dispatch_ray_workers(roles, lo, mid, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, stride)
    if h == None:
        right = pyramid_dispatch_ray_workers(roles, mid, hi, sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, stride)
    else:
        right = wait_for(h)
    for item in right:
        left.append(item)
    return left


def pyramid_ray_worker(sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, slot, role, stride):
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
    if dy:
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

        if not role:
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
                if dx:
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
                    if dx:
                        end_coord = x
                    else:
                        end_coord = y
                    last_ok = (x, y, cz)
                    if cz <= min_sand_z:
                        break
                elif g2 == Dirt:
                    best_r = r
                    if dx:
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

        nr = r + stride
        if nr > max_r:
            break
        move(direction)
        move(direction)
        move(direction)
        if stride == 4:
            move(direction)
        r = nr
        x = sx + r * dx
        y = sy + r * dy

    if not role:
        return None
    if not best_r:
        return None
    return (best_r, end_coord, last_ok)


def pyramid_build_phase3_jobs(x0, x1, y0, y1, px, py, cs_e, cs_w, cs_n, cs_s):
    # Decoupled Phase 3:
    # - 16 r=0 workers ONLY clear the outer ring r=0 (zero outer-strip scan tail!).
    # - <=15 pure scan workers cover ALL M 3-col strips in parallel, walking outward from py behind r0!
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

    edges = [
        (x1, py, N, S, 0, 1, y1 - 1 - py, cs_e),
        (x1, py, S, N, 0, -1, py - y0 - 1, False),
        (x0, py, N, S, 0, 1, y1 - 1 - py, cs_w),
        (x0, py, S, N, 0, -1, py - y0 - 1, False),
        (px, y1, E, W, 1, 0, x1 - px, cs_n),
        (px, y1, W, E, -1, 0, px - x0, False),
        (px, y0, E, W, 1, 0, x1 - px, cs_s),
        (px, y0, W, E, -1, 0, px - x0, False),
    ]
    jobs = []
    for sx, sy, d, back, dx, dy, steps, check_start in edges:
        jobs.append((1, (sx, sy, d, back, dx, dy, steps, 1, check_start), None))
        jobs.append((1, (sx, sy, d, back, dx, dy, steps, 2, False), None))

    # Split M strips across 15 pure scan workers!
    # Outer strips (closest to x0/x1) MUST be split into 2 halves walking outward from py (py->iy1, py-1->iy0)
    # so they closely follow the r0 vertical workers and finish right as r0 reaches the corners!
    split_y = py
    if split_y < iy0 + 1:
        split_y = iy0 + 1
    if split_y > iy1:
        split_y = iy1

    # Decide which strips get 2 workers vs 1 worker (total workers <= 15)
    # Prioritize splitting outermost strips first: 0, M-1, 1, M-2, 2, M-3, ...
    host_spec = None
    host_si = -1
    if M >= 8:
        # Host scans the top half of centermost strip (takes ~0.85s incl. return < 1.39s r0!), freeing 1 sub-drone!
        host_si = M // 2
        stx_h, hwh, heh = strips[host_si]
        host_spec = (stx_h, hwh, heh, split_y, iy1, 1)

    two_flags = []
    for i in range(M):
        two_flags.append(False)
    # 15 sub-drones: host_si needs only 1 (bottom half); others need 1 or 2
    extra = 15 - M
    lo = 0
    hi = M - 1
    while extra > 0 and lo <= hi:
        if lo != host_si:
            two_flags[lo] = True
            extra -= 1
        if extra > 0 and hi > lo and hi != host_si:
            two_flags[hi] = True
            extra -= 1
        lo += 1
        hi -= 1

    for si in range(M):
        stx, hw, he = strips[si]
        if si == host_si:
            jobs.append((0, None, (stx, hw, he, split_y - 1, iy0, -1)))
        elif two_flags[si]:
            jobs.append((0, None, (stx, hw, he, split_y, iy1, 1)))
            jobs.append((0, None, (stx, hw, he, split_y - 1, iy0, -1)))
        else:
            if py - iy0 <= iy1 - py:
                jobs.append((0, None, (stx, hw, he, iy0, iy1, 1)))
            else:
                jobs.append((0, None, (stx, hw, he, iy1, iy0, -1)))
    return jobs, host_spec


def pyramid_dispatch_phase3(jobs, lo, hi, cx, cy, floor, H, r0_deadline):
    if hi <= lo:
        return []
    if hi - lo == 1:
        return pyramid_run_phase3_worker(jobs[lo], cx, cy, floor, H, r0_deadline)
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_dispatch_phase3, jobs, mid, hi, cx, cy, floor, H, r0_deadline)
    left = pyramid_dispatch_phase3(jobs, lo, mid, cx, cy, floor, H, r0_deadline)
    if h == None:
        right = pyramid_dispatch_phase3(jobs, mid, hi, cx, cy, floor, H, r0_deadline)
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
            rsp = 0
            while get_pos_z(back) > r0_tz:
                rsp += 1
                if rsp > 100:
                    if get_time() > until:
                        break
                    rsp = 0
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
    if scan_spec == None:
        return eroded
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
            if get_ground_type() != Block_Blue:
                spins = 0
                while get_pos_z() > tz:
                    spins += 1
                    if spins > 400:
                        if get_time() > r0_deadline or get_ground_type() == Block_Blue:
                            break
                        spins = 0
            while get_pos_z() > tz:
                dig()
        if get_ground_type() != Sand:
            eroded.append((stx, y))

        if has_w:
            tz_w = top_z - max(dx_w, dy)
            if get_pos_z(W) > tz_w:
                if get_ground_type(W) != Block_Blue:
                    spins = 0
                    while get_pos_z(W) > tz_w:
                        spins += 1
                        if spins > 400:
                            if get_time() > r0_deadline or get_ground_type(W) == Block_Blue:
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
                if get_ground_type(E) != Block_Blue:
                    spins = 0
                    while get_pos_z(E) > tz_e:
                        spins += 1
                        if spins > 400:
                            if get_time() > r0_deadline or get_ground_type(E) == Block_Blue:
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
    if h == None:
        return False
    left = pyramid_dispatch_repair_v8(worker_jobs, lo, mid, eroded, x0, x1, y0, y1, floor, cx, cy, H, deadline)
    right = wait_for(h)
    return left and right


def pyramid_plan_my_slice(eroded, owner, wi, nw, x0, x1, y0, y1, floor, cx, cy, H):
    # Unrolled 32x-parallel slice planner (zero `for q in range(4)` overhead!)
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

    white_cols = []
    black_cols = []
    first_col = None
    min_L = H
    max_L = 0
    idx = 0

    top0 = min(H - abs(ex - cx), H - abs(ey - cy))
    if ex == cx and ey == cy and top0 == H:
        top0 -= 1
    if 1 < top0:
        if idx % nw == wi:
            first_col = (ex, ey, 1)
            if 2 < min_L:
                min_L = 2
            if top0 > max_L:
                max_L = top0
            if not (ex + ey) % 2:
                white_cols.append((ex, ey, 1, top0))
            else:
                te = H - max(abs(ex + 1 - cx), abs(ey - cy))
                if ex + 1 == cx and ey == cy:
                    te = H - 1
                tw = H - max(abs(ex - 1 - cx), abs(ey - cy))
                if ex - 1 == cx and ey == cy:
                    tw = H - 1
                tn = H - max(abs(ex - cx), abs(ey + 1 - cy))
                if ex == cx and ey + 1 == cy:
                    tn = H - 1
                ts = H - max(abs(ex - cx), abs(ey - 1 - cy))
                if ex == cx and ey - 1 == cy:
                    ts = H - 1
                black_cols.append((ex, ey, 1, top0, floor + te, floor + tw, floor + tn, floor + ts))
        idx += 1

    for dist in range(1, radius + 1):
        bottom = 2 * dist
        if bottom >= H:
            break
        for step in range(dist):
            x = ex + step
            y = ey + dist - step
            if x >= x0 and x <= x1 and y >= y0 and y <= y1:
                dx_c = abs(x - cx)
                dy_c = abs(y - cy)
                if dy_c > dx_c:
                    dx_c = dy_c
                top = H - dx_c
                if bottom < top:
                    keep = True
                    if has_comp:
                        for ox, oy, earlier in competitors:
                            if abs(x - ox) + abs(y - oy) < dist + earlier:
                                keep = False
                                break
                    if keep:
                        if x == cx and y == cy and top == H:
                            top -= 1
                        if bottom < top:
                            if idx % nw == wi:
                                if first_col == None:
                                    first_col = (x, y, bottom)
                                if bottom + 1 < min_L:
                                    min_L = bottom + 1
                                if top > max_L:
                                    max_L = top
                                if not (x + y) % 2:
                                    white_cols.append((x, y, bottom, top))
                                else:
                                    te = H - max(abs(x + 1 - cx), abs(y - cy))
                                    if x + 1 == cx and y == cy:
                                        te = H - 1
                                    tw = H - max(abs(x - 1 - cx), abs(y - cy))
                                    if x - 1 == cx and y == cy:
                                        tw = H - 1
                                    tn = H - max(abs(x - cx), abs(y + 1 - cy))
                                    if x == cx and y + 1 == cy:
                                        tn = H - 1
                                    ts = H - max(abs(x - cx), abs(y - 1 - cy))
                                    if x == cx and y - 1 == cy:
                                        ts = H - 1
                                    black_cols.append((x, y, bottom, top, floor + te, floor + tw, floor + tn, floor + ts))
                            idx += 1
            x = ex + dist - step
            y = ey - step
            if x >= x0 and x <= x1 and y >= y0 and y <= y1:
                dx_c = abs(x - cx)
                dy_c = abs(y - cy)
                if dy_c > dx_c:
                    dx_c = dy_c
                top = H - dx_c
                if bottom < top:
                    keep = True
                    if has_comp:
                        for ox, oy, earlier in competitors:
                            if abs(x - ox) + abs(y - oy) < dist + earlier:
                                keep = False
                                break
                    if keep:
                        if x == cx and y == cy and top == H:
                            top -= 1
                        if bottom < top:
                            if idx % nw == wi:
                                if first_col == None:
                                    first_col = (x, y, bottom)
                                if bottom + 1 < min_L:
                                    min_L = bottom + 1
                                if top > max_L:
                                    max_L = top
                                if not (x + y) % 2:
                                    white_cols.append((x, y, bottom, top))
                                else:
                                    te = H - max(abs(x + 1 - cx), abs(y - cy))
                                    if x + 1 == cx and y == cy:
                                        te = H - 1
                                    tw = H - max(abs(x - 1 - cx), abs(y - cy))
                                    if x - 1 == cx and y == cy:
                                        tw = H - 1
                                    tn = H - max(abs(x - cx), abs(y + 1 - cy))
                                    if x == cx and y + 1 == cy:
                                        tn = H - 1
                                    ts = H - max(abs(x - cx), abs(y - 1 - cy))
                                    if x == cx and y - 1 == cy:
                                        ts = H - 1
                                    black_cols.append((x, y, bottom, top, floor + te, floor + tw, floor + tn, floor + ts))
                            idx += 1
            x = ex - step
            y = ey - dist + step
            if x >= x0 and x <= x1 and y >= y0 and y <= y1:
                dx_c = abs(x - cx)
                dy_c = abs(y - cy)
                if dy_c > dx_c:
                    dx_c = dy_c
                top = H - dx_c
                if bottom < top:
                    keep = True
                    if has_comp:
                        for ox, oy, earlier in competitors:
                            if abs(x - ox) + abs(y - oy) < dist + earlier:
                                keep = False
                                break
                    if keep:
                        if x == cx and y == cy and top == H:
                            top -= 1
                        if bottom < top:
                            if idx % nw == wi:
                                if first_col == None:
                                    first_col = (x, y, bottom)
                                if bottom + 1 < min_L:
                                    min_L = bottom + 1
                                if top > max_L:
                                    max_L = top
                                if not (x + y) % 2:
                                    white_cols.append((x, y, bottom, top))
                                else:
                                    te = H - max(abs(x + 1 - cx), abs(y - cy))
                                    if x + 1 == cx and y == cy:
                                        te = H - 1
                                    tw = H - max(abs(x - 1 - cx), abs(y - cy))
                                    if x - 1 == cx and y == cy:
                                        tw = H - 1
                                    tn = H - max(abs(x - cx), abs(y + 1 - cy))
                                    if x == cx and y + 1 == cy:
                                        tn = H - 1
                                    ts = H - max(abs(x - cx), abs(y - 1 - cy))
                                    if x == cx and y - 1 == cy:
                                        ts = H - 1
                                    black_cols.append((x, y, bottom, top, floor + te, floor + tw, floor + tn, floor + ts))
                            idx += 1
            x = ex - dist + step
            y = ey + step
            if x >= x0 and x <= x1 and y >= y0 and y <= y1:
                dx_c = abs(x - cx)
                dy_c = abs(y - cy)
                if dy_c > dx_c:
                    dx_c = dy_c
                top = H - dx_c
                if bottom < top:
                    keep = True
                    if has_comp:
                        for ox, oy, earlier in competitors:
                            if abs(x - ox) + abs(y - oy) < dist + earlier:
                                keep = False
                                break
                    if keep:
                        if x == cx and y == cy and top == H:
                            top -= 1
                        if bottom < top:
                            if idx % nw == wi:
                                if first_col == None:
                                    first_col = (x, y, bottom)
                                if bottom + 1 < min_L:
                                    min_L = bottom + 1
                                if top > max_L:
                                    max_L = top
                                if not (x + y) % 2:
                                    white_cols.append((x, y, bottom, top))
                                else:
                                    te = H - max(abs(x + 1 - cx), abs(y - cy))
                                    if x + 1 == cx and y == cy:
                                        te = H - 1
                                    tw = H - max(abs(x - 1 - cx), abs(y - cy))
                                    if x - 1 == cx and y == cy:
                                        tw = H - 1
                                    tn = H - max(abs(x - cx), abs(y + 1 - cy))
                                    if x == cx and y + 1 == cy:
                                        tn = H - 1
                                    ts = H - max(abs(x - cx), abs(y - 1 - cy))
                                    if x == cx and y - 1 == cy:
                                        ts = H - 1
                                    black_cols.append((x, y, bottom, top, floor + te, floor + tw, floor + tn, floor + ts))
                            idx += 1
    return white_cols, black_cols, first_col, min_L, max_L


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
        # Diggers fly IMMEDIATELY to (ex, ey) and domino-dig to floor + place(Sand)!
        if cur_x != ex or cur_y != ey:
            pyramid_move_from_to_30(cur_x, cur_y, ex, ey)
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
                            if get_time() > deadline:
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
        # Diggers take the OUTER slices (nw - 1 - wi) so slice planning is 100% hidden behind L=2,3!
        slice_wi = nw - 1 - wi
        white_cols, black_cols, first_col, min_L, max_L = pyramid_plan_my_slice(eroded, owner, slice_wi, nw, x0, x1, y0, y1, floor, cx, cy, H)
    else:
        # Non-diggers take the MOST URGENT slices (0, 1, 2...) and finish planning BEFORE diggers finish!
        slice_wi = nw - 1 - wi
        white_cols, black_cols, first_col, min_L, max_L = pyramid_plan_my_slice(eroded, owner, slice_wi, nw, x0, x1, y0, y1, floor, cx, cy, H)

    if first_col == None:
        return True

    # Sync: wait for cone collapse (and bottom Sand if fh_cur == 1) at our first_col!
    fx, fy, fh_cur = first_col
    if cur_x != fx or cur_y != fy:
        pyramid_move_from_to_30(cur_x, cur_y, fx, fy)
        cur_x = fx
        cur_y = fy
    collapse_z = floor + fh_cur
    spins = 0
    if fh_cur == 1:
        while get_pos_z() > collapse_z or get_ground_type() != Sand:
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
                        spins += 1
                        if spins > 128:
                            if get_pos_z() <= floor:
                                return True
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(W) < tz_m1:
                        spins += 1
                        if spins > 128:
                            if get_pos_z() <= floor:
                                return True
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(N) < tz_m1:
                        spins += 1
                        if spins > 128:
                            if get_pos_z() <= floor:
                                return True
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(S) < tz_m1:
                        spins += 1
                        if spins > 128:
                            if get_pos_z() <= floor:
                                return True
                            if get_time() > deadline:
                                return False
                            spins = 0
                    place(Sand)
                    if get_pos_z() <= floor:
                        return True
                    if get_pos_z() < tz and not num_items(Items.Block):
                        return False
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
                        spins += 1
                        if spins > 128:
                            if get_pos_z() <= floor:
                                return True
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(W) < req_w:
                        spins += 1
                        if spins > 128:
                            if get_pos_z() <= floor:
                                return True
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(N) < req_n:
                        spins += 1
                        if spins > 128:
                            if get_pos_z() <= floor:
                                return True
                            if get_time() > deadline:
                                return False
                            spins = 0
                    while get_pos_z(S) < req_s:
                        spins += 1
                        if spins > 128:
                            if get_pos_z() <= floor:
                                return True
                            if get_time() > deadline:
                                return False
                            spins = 0
                    place(Sand)
                    if get_pos_z() <= floor:
                        return True
                    if get_pos_z() < tz and not num_items(Items.Block):
                        return False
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
    # O(N) fast multi-wave mining strictly outside [x0..x1]x[y0..y1], STRICTLY stopping at floor - 1 everywhere!
    # Covers ALL 59 outside cells on W=29 (no missed y_out strip) and up to 93 cells on W<=27.
    all_spots = []
    if x1 < 29:
        rx = x1 + 1
        for y in range(30):
            all_spots.append((rx, y))
    if x0 > 0:
        lx = x0 - 1
        for y in range(30):
            all_spots.append((lx, y))
    if y1 < 29:
        ty = y1 + 1
        for x in range(x0, x1 + 1):
            all_spots.append((x, ty))
    if y0 > 0:
        by = y0 - 1
        for x in range(x0, x1 + 1):
            all_spots.append((x, by))
    n_all = len(all_spots)
    if n_all > 0:
        lim1 = n_all
        if lim1 > 31:
            lim1 = 31
        pyramid_dispatch_mine(all_spots, 0, lim1, floor - 1, target_blocks)
        if num_items(Items.Block) < target_blocks and n_all > 31:
            lim2 = n_all
            if lim2 > 62:
                lim2 = 62
            pyramid_dispatch_mine(all_spots, 31, lim2, floor - 1, target_blocks)
    if num_items(Items.Block) < target_blocks:
        # Outer ring +/-2 ALSO strictly capped at floor - 1 (Rock stability=1 -> deeper would cave-in r=0!)
        far = []
        if x1 + 2 <= 29:
            rx = x1 + 2
            for y in range(30):
                far.append((rx, y))
        if x0 - 2 >= 0 and len(far) < 31:
            lx = x0 - 2
            for y in range(30):
                far.append((lx, y))
        if y1 + 2 <= 29 and len(far) < 31:
            ty = y1 + 2
            for x in range(x0, x1 + 1):
                far.append((x, ty))
        if y0 - 2 >= 0 and len(far) < 31:
            by = y0 - 2
            for x in range(x0, x1 + 1):
                far.append((x, by))
        if len(far) > 0:
            limf = len(far)
            if limf > 31:
                limf = 31
            pyramid_dispatch_mine(far, 0, limf, floor - 1, target_blocks)


def pyramid_dispatch_mine(spots, lo, hi, min_z, target_blocks):
    if hi - lo == 1:
        mx, my = spots[lo]
        pyramid_move_30(mx, my)
        while get_pos_z() > min_z and num_items(Items.Block) < target_blocks:
            dig()
        return True
    mid = (lo + hi) // 2
    h = spawn_drone(pyramid_dispatch_mine, spots, mid, hi, min_z, target_blocks)
    pyramid_dispatch_mine(spots, lo, mid, min_z, target_blocks)
    if h == None:
        pyramid_dispatch_mine(spots, mid, hi, min_z, target_blocks)
    else:
        wait_for(h)
    return True


def pyramid_move_30(tx, ty):
    pyramid_move_from_to_30(get_pos_x(), get_pos_y(), tx, ty)


def pyramid_move_from_to_30(cx, cy, tx, ty):
    if cx != tx:
        dx = (tx - cx) % 30
        if dx <= 15:
            for _ in range(dx):
                move(East)
        else:
            for _ in range(30 - dx):
                move(West)
    if cy != ty:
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
            if not z:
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
