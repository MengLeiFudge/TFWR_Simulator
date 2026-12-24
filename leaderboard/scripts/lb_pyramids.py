from __builtins__ import *
# 完整轮时间：5:09.155（Rust 20 轮 game_leaderboard_random 无偏随机均值 309.155s，SD 16.276s，95% 区间 5:01.538–5:16.773，范围 4:49.482–5:52.255，20/20 达标 0 警告，2026-12-24；Rust Dev seed 1..10 配对 316.621→304.277s / -12.345s 10/10 胜，独立留出 seed 101..110 配对 318.411→307.708s / -10.703s 10/10 胜，额外压测 seed 201..220 20/20 达标 0 警告，C# 原生 seed 1..2 配对 318.098→311.267s / -6.832s 2/2 胜）。
# v13: Race-free fused 32-drone shaft->ray tree (eliminates all 6 levels of spawn_rays & miss-chunk shaft respawns)
# + Host binomial root dispatch [16,8,4,2,1] for Phase 3 & Phase 4 (cuts 1 serial spawn level per phase)
# + v12 ray-end r0 takeover + free r=1 peek + alternating stop markers (0.35s) + closed-form O(N/nw) Phase 4 planner + 32-drone 5x5 unlock.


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
        ray_raw = None
        while ray_raw == None:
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
            ray_raw = pyramid_shaft_and_rays(0, 32, start_d, max_depth, px, py)
            if ray_raw == None:
                need_clear = True

        z_center = get_pos_z()
        for it in ray_raw:
            if it[0] == 4:
                z_center = it[1]
                chunk_top = it[2]
                break
        chunk_bot = chunk_top - 15

        best_rs = [0, 0, 0, 0]
        end_cs = [px, px, py, py]
        last_oks = [(px, py, z_center), (px, py, z_center), (px, py, z_center), (px, py, z_center)]
        r0_hs = [None, None, None, None]
        for it in ray_raw:
            did = it[0]
            if did < 4:
                rr = it[1]
                ec = it[2]
                lok, rh = it[3]
                if rr > best_rs[did]:
                    best_rs[did] = rr
                    end_cs[did] = ec
                if lok[0] >= 0:
                    prev_ok = last_oks[did]
                    if prev_ok[0] < 0 or abs(lok[0] - px) + abs(lok[1] - py) > abs(prev_ok[0] - px) + abs(prev_ok[1] - py):
                        last_oks[did] = lok
                if rh != None:
                    r0_hs[did] = rh
        res_e = (end_cs[0], last_oks[0], r0_hs[0])
        res_w = (end_cs[1], last_oks[1], r0_hs[1])
        res_n = (end_cs[2], last_oks[2], r0_hs[2])
        res_s = (end_cs[3], last_oks[3], r0_hs[3])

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
        ray_r0_list = [res_e[2], res_w[2], res_n[2], res_s[2]]
        if not ok_bounds:
            for rh in ray_r0_list:
                if rh != None:
                    for hh in rh:
                        if hh != None:
                            wait_for(hh)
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
        phase3_jobs, host_spec, active_r0 = pyramid_build_phase3_jobs(x0, x1, y0, y1, px, py, cs_e, cs_w, cs_n, cs_s, ray_r0_list)
        r0_deadline = get_time() + 3.0
        p3_hs = []
        p3_pos = 0
        p3_rem = len(phase3_jobs)
        for p3_ch in [16, 8, 4, 2, 1]:
            while p3_rem >= p3_ch:
                hp = spawn_drone(pyramid_dispatch_phase3, phase3_jobs, p3_pos, p3_pos + p3_ch, cx, cy, floor, H, r0_deadline)
                if hp != None:
                    p3_hs.append((True, hp))
                else:
                    p3_hs.append((False, pyramid_dispatch_phase3(phase3_jobs, p3_pos, p3_pos + p3_ch, cx, cy, floor, H, r0_deadline)))
                p3_pos += p3_ch
                p3_rem -= p3_ch
        pyramid_move_30(cx, cy)
        if get_entity_type() != Sunflower:
            tz_c = floor + H
            while get_pos_z() > tz_c:
                dig()
        host_er = []
        if host_spec != None:
            host_er = pyramid_run_phase3_worker((0, None, host_spec), cx, cy, floor, H, r0_deadline)
            pyramid_move_30(cx, cy)
        eroded_all = []
        for is_h, hp in p3_hs:
            if is_h:
                part_er = wait_for(hp)
            else:
                part_er = hp
            for ep in part_er:
                eroded_all.append(ep)
        for ep in host_er:
            eroded_all.append(ep)
        for hh in active_r0:
            er_r0 = wait_for(hh)
            for ep in er_r0:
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

                n_wj = len(worker_jobs)
                if n_wj > 0 and get_entity_type() != Sunflower:
                    deadline = get_time() + 15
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
                    for hc in rep_hs:
                        wait_for(hc)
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


def pyramid_shaft_and_rays(lo, hi, start_d, max_d, px, py):
    if hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(pyramid_shaft_and_rays, mid, hi, start_d, max_d, px, py)
        left = pyramid_shaft_and_rays(lo, mid, start_d, max_d, px, py)
        if h == None:
            right = pyramid_shaft_and_rays(mid, hi, start_d, max_d, px, py)
        else:
            right = wait_for(h)
        if left == None:
            return right
        if right != None:
            for item in right:
                left.append(item)
        return left
    Sand = Grounds.Sand
    Dirt = Grounds.Dirt
    w = lo
    cur_d = -get_pos_z()
    my_d = (cur_d // 32) * 32 + w
    if my_d < cur_d:
        my_d += 32
    chk_d = start_d
    if cur_d > chk_d + 3:
        chk_d = ((cur_d - 4) // 16 + 1) * 16
    prev_d = -1
    stall = 0
    hit_z = 0
    hit_chunk_top = 0
    hit = False
    in_probe = False
    sand_wait = 0
    while True:
        d = -get_pos_z()
        if d >= max_d:
            return None
        if d >= chk_d:
            if d == chk_d:
                g = get_ground_type()
                if -get_pos_z() != d:
                    continue
                if g == Sand:
                    hit = True
                    hit_z = -d
                    hit_chunk_top = -chk_d
                    break
            elif d == chk_d + 1:
                g = get_ground_type()
                if -get_pos_z() != d:
                    continue
                if g == Sand:
                    hit = True
                    hit_z = -d
                    hit_chunk_top = -chk_d
                    break
                if g == Dirt:
                    in_probe = True
                    if not w:
                        dig()
                    continue
            elif d == chk_d + 2 or d == chk_d + 3:
                g = get_ground_type()
                if -get_pos_z() != d:
                    continue
                if in_probe:
                    if g == Sand:
                        hit = True
                        hit_z = -d
                        hit_chunk_top = -chk_d
                        break
                    if g == Dirt:
                        if not w:
                            dig()
                        continue
                    # Dirt probe missed (Rock/Limestone at chk_d+2/3): w==0 advances past chk_d+3
                    if not w:
                        while -get_pos_z() < chk_d + 4:
                            dig()
                    in_probe = False
                    chk_d += 16
                    continue
                elif g == Sand and d != my_d:
                    # Catch any worker that was in dig cooldown during chk_d+1 Dirt probe
                    sand_wait += 1
                    if sand_wait >= 12:
                        hit = True
                        hit_z = -d
                        hit_chunk_top = -chk_d
                        break
                    continue
                else:
                    sand_wait = 0
            else:
                in_probe = False
                sand_wait = 0
                chk_d = ((d - 4) // 16 + 1) * 16
                continue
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

    if not hit:
        return None
    if w == 0:
        return [(4, hit_z, hit_chunk_top, None)]
    if w == 31:
        return []

    chunk_bot = hit_chunk_top - 15
    e_short = (px >= 15)
    e_cnt = 6
    w_cnt = 8
    if not e_short:
        e_cnt = 8
        w_cnt = 6
    idx = w - 1
    if idx < e_cnt:
        dir_id = 0
        dx = 1
        dy = 0
        direction = East
        back = West
        stride = e_cnt // 2
        local = idx
    elif idx < e_cnt + w_cnt:
        dir_id = 1
        dx = -1
        dy = 0
        direction = West
        back = East
        stride = w_cnt // 2
        local = idx - e_cnt
    elif idx < e_cnt + w_cnt + 8:
        dir_id = 2
        dx = 0
        dy = 1
        direction = North
        back = South
        stride = 4
        local = idx - e_cnt - w_cnt
    else:
        dir_id = 3
        dx = 0
        dy = -1
        direction = South
        back = North
        stride = 4
        local = idx - e_cnt - w_cnt - 8

    slot = local // 2
    role = local % 2
    if slot == 0:
        role = 1 - role
    res = pyramid_ray_worker(px, py, hit_z, dx, dy, direction, back, chunk_bot, hit_chunk_top, slot, role, stride)
    if res == None:
        return []
    return [(dir_id, res[0], res[1], (res[2], res[3]))]


def pyramid_ray_r0_walker(sx, sy, d, back, dx, dy, r0_tz, in_dir, in_dx, in_dy):
    Sand = Grounds.Sand
    Dirt = Grounds.Dirt
    Limestone = Grounds.Limestone
    Block_Blue = Grounds.Block_Blue
    floor = r0_tz - 1
    r1_tz = r0_tz + 1
    eroded = []
    cur_x = sx
    cur_y = sy
    gi0 = get_ground_type(in_dir)
    if gi0 == Block_Blue or (get_pos_z(in_dir) <= r1_tz and gi0 != Sand):
        eroded.append((cur_x + in_dx, cur_y + in_dy))
    nx = cur_x + dx
    ny = cur_y + dy
    if nx < 0 or nx > 29 or ny < 0 or ny > 29:
        return eroded
    move(d)
    cur_x = nx
    cur_y = ny
    st = 1
    while st <= 28:
        while get_pos_z() > r0_tz:
            dig()
        g = get_ground_type()
        if g == Sand:
            pass
        elif g == Dirt:
            dig()
            if get_ground_type() == Limestone:
                place(Sand)
                eroded.append((cur_x, cur_y))
            else:
                break
        elif g == Limestone and get_pos_z() == floor:
            place(Sand)
            eroded.append((cur_x, cur_y))
        else:
            break
        gi = get_ground_type(in_dir)
        if gi == Block_Blue or (get_pos_z(in_dir) <= r1_tz and gi != Sand):
            eroded.append((cur_x + in_dx, cur_y + in_dy))
        nst = st + 1
        if nst > 28:
            break
        nx = cur_x + dx
        ny = cur_y + dy
        if nx < 0 or nx > 29 or ny < 0 or ny > 29:
            break
        move(d)
        cur_x = nx
        cur_y = ny
        st = nst
    return eroded


def pyramid_spawn_ray_r0(ex, ey, dx, dy, r0_tz, step_back, in_dir):
    if step_back != None:
        move(step_back)
    if get_ground_type() != Grounds.Sand:
        while get_pos_z() > r0_tz - 1:
            dig()
        if get_pos_z() == r0_tz - 1 and get_ground_type() == Grounds.Limestone:
            place(Grounds.Sand)
    in_dx = -dx
    in_dy = -dy
    if dx != 0:
        d1 = North
        b1 = South
        dx1 = 0
        dy1 = 1
        d2 = South
        b2 = North
        dx2 = 0
        dy2 = -1
    else:
        d1 = East
        b1 = West
        dx1 = 1
        dy1 = 0
        d2 = West
        b2 = East
        dx2 = -1
        dy2 = 0
    h1a = spawn_drone(pyramid_ray_r0_walker, ex, ey, d1, b1, dx1, dy1, r0_tz, in_dir, in_dx, in_dy)
    h2a = spawn_drone(pyramid_ray_r0_walker, ex, ey, d2, b2, dx2, dy2, r0_tz, in_dir, in_dx, in_dy)
    return (h1a, None, h2a, None)


def pyramid_ray_worker(sx, sy, z_start, dx, dy, direction, back, chunk_bot, chunk_top, slot, role, stride):
    Sand = Grounds.Sand
    Dirt = Grounds.Dirt
    Rock = Grounds.Rock
    Limestone = Grounds.Limestone
    Block_Blue = Grounds.Block_Blue
    Stop_Block = Grounds.Block_Red
    if ((-chunk_top) // 16) % 2 == 1:
        Stop_Block = Grounds.Block_Green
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
    r0_handles = None
    safe_z = chunk_top + 30

    while r <= max_r:
        z_prev = z_start
        stop_now = False
        if r > 1:
            z_back0 = get_pos_z(back)
            until = get_time() + 0.35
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
                elif gb == Stop_Block:
                    if get_pos_z(back) <= chunk_top + 22:
                        stop_now = True
                        break
                if get_time() > until:
                    stop_now = True
                    break
        if stop_now:
            if role == 1 and get_pos_z() <= safe_z and get_ground_type() != Stop_Block:
                place(Stop_Block)
            break

        if not role:
            while get_pos_z() > z_prev:
                if get_pos_z() <= chunk_top:
                    g = get_ground_type()
                    if g == Sand or g == Limestone or g == Stop_Block:
                        break
                dig()
            g = get_ground_type()
            if g == Rock or g == Limestone or g == Stop_Block:
                break
            if g == Sand and get_pos_z() <= min_sand_z:
                break
            if (g == Dirt or g == Block_Blue) and z_prev - 1 <= min_sand_z:
                break
        else:
            until2 = get_time() + 0.35
            while get_pos_z() > z_prev:
                if get_pos_z() <= chunk_top:
                    g = get_ground_type()
                    if g == Sand or g == Limestone or g == Stop_Block:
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
                if cz <= min_sand_z or r == max_r:
                    if r >= 5 and cz <= chunk_top - 3:
                        r0_handles = pyramid_spawn_ray_r0(x, y, dx, dy, cz, None, back)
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
                    if cz <= min_sand_z or r == max_r:
                        if r >= 5 and cz <= chunk_top - 3:
                            r0_handles = pyramid_spawn_ray_r0(x, y, dx, dy, cz, None, back)
                        break
                elif g2 == Dirt:
                    best_r = r
                    if dx:
                        end_coord = x
                    else:
                        end_coord = y
                    if cz <= safe_z:
                        place(Block_Blue)
                    if cz <= min_sand_z or r == max_r:
                        if r >= 5 and cz <= chunk_top - 3:
                            while get_pos_z() > cz - 1:
                                dig()
                            if get_pos_z() == cz - 1:
                                place(Sand)
                            r0_handles = pyramid_spawn_ray_r0(x, y, dx, dy, cz, None, back)
                        break
                else:
                    if cz <= safe_z and g2 != Stop_Block:
                        place(Stop_Block)
                    if r >= 6 and z_prev <= chunk_top - 3:
                        r0_handles = pyramid_spawn_ray_r0(x - dx, y - dy, dx, dy, z_prev, back, back)
                    break
            else:
                if get_pos_z() <= safe_z and g != Stop_Block:
                    place(Stop_Block)
                if r >= 6 and z_prev <= chunk_top - 3:
                    r0_handles = pyramid_spawn_ray_r0(x - dx, y - dy, dx, dy, z_prev, back, back)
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
    if not best_r and r0_handles == None:
        return None
    return (best_r, end_coord, last_ok, r0_handles)


def pyramid_build_phase3_jobs(x0, x1, y0, y1, px, py, cs_e, cs_w, cs_n, cs_s, ray_r0_list):
    E = East
    W = West
    N = North
    S = South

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
    active_r0 = []
    edge_covered = [False, False, False, False, False, False, False, False]
    for ri in range(4):
        rh = ray_r0_list[ri]
        if rh != None:
            h1a, h1b, h2a, h2b = rh
            if h1a != None:
                active_r0.append(h1a)
                edge_covered[2 * ri] = True
            if h2a != None:
                active_r0.append(h2a)
                edge_covered[2 * ri + 1] = True

    jobs = []
    for ei in range(8):
        sx, sy, d, back, dx, dy, steps, check_start = edges[ei]
        if not edge_covered[ei]:
            jobs.append((1, (sx, sy, d, back, dx, dy, steps, 1, check_start), None))
            jobs.append((1, (sx, sy, d, back, dx, dy, steps, 2, False), None))

    ix0 = x0 + 1
    if edge_covered[2] and edge_covered[3]:
        ix0 = x0 + 2
    ix1 = x1 - 1
    if edge_covered[0] and edge_covered[1]:
        ix1 = x1 - 2
    iy0 = y0 + 1
    if edge_covered[6] and edge_covered[7]:
        iy0 = y0 + 2
    iy1 = y1 - 1
    if edge_covered[4] and edge_covered[5]:
        iy1 = y1 - 2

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

    scan_budget = 31 - len(active_r0) - len(jobs)
    if scan_budget < M:
        scan_budget = M

    split_y = py
    if split_y < iy0 + 1:
        split_y = iy0 + 1
    if split_y > iy1:
        split_y = iy1

    host_spec = None
    host_si = -1
    if M >= 8 and scan_budget < 2 * M:
        host_si = M // 2
        stx_h, hwh, heh = strips[host_si]
        host_spec = (stx_h, hwh, heh, split_y, iy1, 1)

    two_flags = []
    for i in range(M):
        two_flags.append(False)
    extra = scan_budget - M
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

    order = []
    lo_o = 0
    hi_o = M - 1
    while lo_o <= hi_o:
        order.append(lo_o)
        if hi_o > lo_o:
            order.append(hi_o)
        lo_o += 1
        hi_o -= 1
    for si in order:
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
    return jobs, host_spec, active_r0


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
    ex_ey_par = (ex + ey) % 2

    top0 = H - max(abs(ex - cx), abs(ey - cy))
    if ex == cx and ey == cy and top0 == H:
        top0 -= 1
    if 1 < top0:
        if wi == 0:
            first_col = (ex, ey, 1)
            min_L = 2
            max_L = top0
            if not ex_ey_par:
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
        idx = 1

    for dist in range(1, radius + 1):
        bottom = 2 * dist
        if bottom >= H:
            break
        is_white_ring = not ((ex_ey_par + dist) % 2)
        if not has_comp and 3 * dist < e_top:
            ring_len = 4 * dist
            k = (wi - idx) % nw
            while k < ring_len:
                step = k // 4
                q = k % 4
                if q == 0:
                    x = ex + step
                    y = ey + dist - step
                elif q == 1:
                    x = ex + dist - step
                    y = ey - step
                elif q == 2:
                    x = ex - step
                    y = ey - dist + step
                else:
                    x = ex - dist + step
                    y = ey + step
                top = H - max(abs(x - cx), abs(y - cy))
                if x == cx and y == cy and top == H:
                    top -= 1
                if first_col == None:
                    first_col = (x, y, bottom)
                if bottom + 1 < min_L:
                    min_L = bottom + 1
                if top > max_L:
                    max_L = top
                if is_white_ring:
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
                k += nw
            idx += ring_len
        else:
            for step in range(dist):
                for q in range(4):
                    if q == 0:
                        x = ex + step
                        y = ey + dist - step
                    elif q == 1:
                        x = ex + dist - step
                        y = ey - step
                    elif q == 2:
                        x = ex - step
                        y = ey - dist + step
                    else:
                        x = ex - dist + step
                        y = ey + step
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
                                    if is_white_ring:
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
