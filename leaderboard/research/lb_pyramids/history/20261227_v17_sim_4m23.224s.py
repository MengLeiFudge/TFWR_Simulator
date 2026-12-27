from __builtins__ import *
# 完整轮时间：4:23.224（2026-12-27 v17 非对称射线 Stop_Block 续传与早落标 + 补柱单表白黑合一统一切片与轻量化规划，Rust 默认随机 30/30 轮均值 263.224s，SD 9.422s，零警告；固定 1–20 对 268.601→260.664s / -7.937s 20/20 全胜，留出 101–120 对 272.054→264.199s / -7.855s 20/20 全胜；C# seed 1 270.108→263.423s，净电 152,529.62）。
# v17: asymmetric ray role=0 Stop_Block relay + r_end+1 early stop + unified single-list layers[L] serpentine repair slicing (zero W/B mismatch bounce, 2x upper-layer parallelism) + hoisted col_top/row_top planner; retains v16 harvest-on-completion & v15 31-drone rays.
# + O(M) zero-sort outermost-first Phase 3 fast-path & weighted [2, 2, 4, 8] binomial dispatch + lean Phase 3 scan loop + Host O(1) ray_raw parse & conditional apex depth-sync
# + Calibrated O(1) cone weight table + cone-priority P4 ordering + lean max_cL A2 planner + first_col early-break / step-off / 4-equality black-cell req + single-read z_after repair loop + safe rock-zone tight domino shaft spin.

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
        best_ok_r = [0, 0, 0, 0]
        end_cs = [px, px, py, py]
        last_oks = [(px, py, z_center), (px, py, z_center), (px, py, z_center), (px, py, z_center)]
        r0_hs = [None, None, None, None]
        for it in ray_raw:
            did = it[0]
            if did < 4:
                rr = it[1]
                lok, rh = it[3]
                if rr > best_rs[did]:
                    best_rs[did] = rr
                    end_cs[did] = it[2]
                if lok[0] >= 0 and rr > best_ok_r[did]:
                    best_ok_r[did] = rr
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
        if p3_rem >= 12:
            for p3_ch in [2, 2, 4]:
                hp = spawn_drone(pyramid_dispatch_phase3, phase3_jobs, p3_pos, p3_pos + p3_ch, cx, cy, floor, H, r0_deadline)
                if hp != None:
                    p3_hs.append((True, hp))
                else:
                    p3_hs.append((False, pyramid_dispatch_phase3(phase3_jobs, p3_pos, p3_pos + p3_ch, cx, cy, floor, H, r0_deadline)))
                p3_pos += p3_ch
                p3_rem -= p3_ch
        for p3_ch in [16, 8, 4, 2, 1]:
            while p3_rem >= p3_ch:
                hp = spawn_drone(pyramid_dispatch_phase3, phase3_jobs, p3_pos, p3_pos + p3_ch, cx, cy, floor, H, r0_deadline)
                if hp != None:
                    p3_hs.append((True, hp))
                else:
                    p3_hs.append((False, pyramid_dispatch_phase3(phase3_jobs, p3_pos, p3_pos + p3_ch, cx, cy, floor, H, r0_deadline)))
                p3_pos += p3_ch
                p3_rem -= p3_ch
        host_moved = (px != cx or py != cy)
        if host_moved:
            pyramid_move_from_to_30(px, py, cx, cy)
        apex_er_dug = 0
        if get_entity_type() != Sunflower:
            tz_c = floor + H
            while get_pos_z() > tz_c:
                dig()
            if get_ground_type() != Sand:
                hd_c = spawn_drone(pyramid_onsite_dig, cx, cy, floor)
                if hd_c != None:
                    apex_er_dug = 1
        host_er = []
        if host_spec != None:
            host_moved = True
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
        dug_map = {}
        true_eroded = []
        for ex, ey, dg in eroded_all:
            if ex >= x0 and ex <= x1 and ey >= y0 and ey <= y1:
                k = ex * 32 + ey
                if k not in seen:
                    seen[k] = True
                    dug_map[k] = dg
                    true_eroded.append((ex, ey))
                elif dg:
                    dug_map[k] = 1

        if apex_er_dug:
            k_c = cx * 32 + cy
            if k_c not in seen:
                seen[k_c] = True
                dug_map[k_c] = 1
                true_eroded.append((cx, cy))
            else:
                dug_map[k_c] = 1
        elif get_entity_type() != Sunflower:
            if get_ground_type() != Sand:
                k_c = cx * 32 + cy
                if k_c not in seen:
                    seen[k_c] = True
                    dug_map[k_c] = 0
                    true_eroded.append((cx, cy))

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

                # Ensure ample Block reserve before repair (only triggers on Tower 0!).
                extra_req = total_blk_w + 160
                if num_items(Items.Block) < extra_req:
                    mine_tgt = extra_req + 120
                    if width <= 27 and mine_tgt < 850:
                        mine_tgt = 850
                    while num_drones() > 1:
                        continue
                    pyramid_mine_extra_blocks(x0, x1, y0, y1, floor, mine_tgt)
                    pyramid_move_30(cx, cy)
                    if width == 29 and num_items(Items.Block) < (total_blk_w * 2) // 3:
                        chunk_top -= 16
                        px = min(15, max(14, cx))
                        py = min(15, max(14, cy))
                        pyramid_move_30(px, py)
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
                    if get_pos_x() != cx or get_pos_y() != cy:
                        pyramid_move_30(cx, cy)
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
        while num_drones() > 1:
            continue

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
        if w and my_d < chk_d and my_d < max_d:
            cur_z = get_pos_z()
            if -cur_z >= chk_d - 12:
                my_z = -my_d
                while cur_z > my_z:
                    cur_z = get_pos_z()
                if cur_z == my_z:
                    dig()
                    my_d += 32
                    continue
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
    chunk_bot = hit_chunk_top - 15
    e_short = (px >= 15)
    e_cnt = 7
    w_cnt = 8
    if not e_short:
        e_cnt = 8
        w_cnt = 7
    idx = w - 1
    if idx < e_cnt:
        dir_id = 0
        dx = 1
        dy = 0
        direction = East
        back = West
        cnt = e_cnt
        local = idx
    elif idx < e_cnt + w_cnt:
        dir_id = 1
        dx = -1
        dy = 0
        direction = West
        back = East
        cnt = w_cnt
        local = idx - e_cnt
    elif idx < e_cnt + w_cnt + 8:
        dir_id = 2
        dx = 0
        dy = 1
        direction = North
        back = South
        cnt = 8
        local = idx - e_cnt - w_cnt
    else:
        dir_id = 3
        dx = 0
        dy = -1
        direction = South
        back = North
        cnt = 8
        local = idx - e_cnt - w_cnt - 8

    if cnt == 8:
        if local < 5:
            role = 0
            slot = local
            stride = 5
        else:
            role = 1
            slot = local - 5
            stride = 3
    else:
        if local < 4:
            role = 0
            slot = local
            stride = 4
        else:
            role = 1
            slot = local - 4
            stride = 3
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
        eroded.append((cur_x + in_dx, cur_y + in_dy, 0))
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
                eroded.append((cur_x, cur_y, 1))
            else:
                break
        elif g == Limestone and get_pos_z() == floor:
            place(Sand)
            eroded.append((cur_x, cur_y, 1))
        else:
            break
        gi = get_ground_type(in_dir)
        if gi == Block_Blue or (get_pos_z(in_dir) <= r1_tz and gi != Sand):
            eroded.append((cur_x + in_dx, cur_y + in_dy, 0))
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
        saw_stop = False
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
                    if get_pos_z(back) <= chunk_top + 26:
                        stop_now = True
                        saw_stop = True
                        break
                if get_time() > until:
                    stop_now = True
                    break
        if stop_now:
            if (role == 1 or saw_stop) and r < max_r and get_pos_z() <= safe_z and get_ground_type() != Stop_Block:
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
                if r < max_r and get_pos_z() < chunk_top and g != Stop_Block:
                    place(Stop_Block)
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
                    if r < max_r and cz <= safe_z and g2 != Stop_Block:
                        place(Stop_Block)
                    if r >= 6 and z_prev <= chunk_top - 3:
                        r0_handles = pyramid_spawn_ray_r0(x - dx, y - dy, dx, dy, z_prev, back, back)
                    break
            else:
                if r < max_r and get_pos_z() <= safe_z and g != Stop_Block:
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
        if stride >= 4:
            move(direction)
            if stride == 5:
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
    active_r0 = []
    rh0 = ray_r0_list[0]
    rh1 = ray_r0_list[1]
    rh2 = ray_r0_list[2]
    rh3 = ray_r0_list[3]
    all8 = (rh0 != None and rh1 != None and rh2 != None and rh3 != None and rh0[0] != None and rh0[2] != None and rh1[0] != None and rh1[2] != None and rh2[0] != None and rh2[2] != None and rh3[0] != None and rh3[2] != None)
    jobs = []
    if all8:
        active_r0.append(rh0[0])
        active_r0.append(rh0[2])
        active_r0.append(rh1[0])
        active_r0.append(rh1[2])
        active_r0.append(rh2[0])
        active_r0.append(rh2[2])
        active_r0.append(rh3[0])
        active_r0.append(rh3[2])
        ix0 = x0 + 2
        ix1 = x1 - 2
        iy0 = y0 + 2
        iy1 = y1 - 2
    else:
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
        edge_covered = [False, False, False, False, False, False, False, False]
        for ri in range(4):
            rh = ray_r0_list[ri]
            if rh != None:
                if rh[0] != None:
                    active_r0.append(rh[0])
                    edge_covered[2 * ri] = True
                if rh[2] != None:
                    active_r0.append(rh[2])
                    edge_covered[2 * ri + 1] = True
        for ei in range(8):
            if not edge_covered[ei]:
                sx, sy, d, back, dx, dy, steps, check_start = edges[ei]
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

    split_y = py
    if split_y < iy0 + 1:
        split_y = iy0 + 1
    if split_y > iy1:
        split_y = iy1

    # Fast path when all 8 r0 covered: O(M) outermost-first + longer-half-first (zero O(M^2) sort!)
    if all8:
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
        n_long = (iy1 - split_y >= split_y - iy0)
        lo_o = 0
        hi_o = len(strips) - 1
        while lo_o <= hi_o:
            stx, hw, he = strips[lo_o]
            if n_long:
                jobs.append((0, None, (stx, hw, he, split_y, iy1, 1)))
            else:
                jobs.append((0, None, (stx, hw, he, split_y - 1, iy0, -1)))
            if hi_o > lo_o:
                stx2, hw2, he2 = strips[hi_o]
                if n_long:
                    jobs.append((0, None, (stx2, hw2, he2, split_y, iy1, 1)))
                else:
                    jobs.append((0, None, (stx2, hw2, he2, split_y - 1, iy0, -1)))
                if n_long:
                    jobs.append((0, None, (stx, hw, he, split_y - 1, iy0, -1)))
                    jobs.append((0, None, (stx2, hw2, he2, split_y - 1, iy0, -1)))
                else:
                    jobs.append((0, None, (stx, hw, he, split_y, iy1, 1)))
                    jobs.append((0, None, (stx2, hw2, he2, split_y, iy1, 1)))
            else:
                if n_long:
                    jobs.append((0, None, (stx, hw, he, split_y - 1, iy0, -1)))
                else:
                    jobs.append((0, None, (stx, hw, he, split_y, iy1, 1)))
            lo_o += 1
            hi_o -= 1
        return jobs, None, active_r0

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
                eroded.append((sx, sy, 1))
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
                eroded.append((cur_x, cur_y, 1))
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
    tz_c_flat = top_z - dx_c
    tz_w_flat = top_z - dx_w
    tz_e_flat = top_z - dx_e

    y = y_start
    while True:
        dy = y - cy
        if dy < 0:
            dy = -dy
        tz = tz_c_flat
        if dy > dx_c:
            tz = top_z - dy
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
            if stx == cx and y == cy:
                eroded.append((stx, y, 0))
            else:
                hd = spawn_drone(pyramid_onsite_dig, stx, y, floor)
                if hd != None:
                    eroded.append((stx, y, 1))
                else:
                    eroded.append((stx, y, 0))

        if has_w:
            tz_w = tz_w_flat
            if dy > dx_w:
                tz_w = top_z - dy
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
                        if stx - 1 == cx and y == cy:
                            eroded.append((stx - 1, y, 0))
                        else:
                            hd = spawn_drone(pyramid_onsite_dig, stx - 1, y, floor)
                            if hd != None:
                                eroded.append((stx - 1, y, 1))
                            else:
                                eroded.append((stx - 1, y, 0))
                    move(E)
                elif get_ground_type(W) != Sand:
                    if stx - 1 == cx and y == cy:
                        eroded.append((stx - 1, y, 0))
                    else:
                        hd = spawn_drone(pyramid_onsite_dig, stx - 1, y, floor)
                        if hd != None:
                            eroded.append((stx - 1, y, 1))
                        else:
                            eroded.append((stx - 1, y, 0))
            elif get_ground_type(W) != Sand:
                if stx - 1 == cx and y == cy:
                    eroded.append((stx - 1, y, 0))
                else:
                    hd = spawn_drone(pyramid_onsite_dig, stx - 1, y, floor)
                    if hd != None:
                        eroded.append((stx - 1, y, 1))
                    else:
                        eroded.append((stx - 1, y, 0))

        if has_e:
            tz_e = tz_e_flat
            if dy > dx_e:
                tz_e = top_z - dy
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
                        if stx + 1 == cx and y == cy:
                            eroded.append((stx + 1, y, 0))
                        else:
                            hd = spawn_drone(pyramid_onsite_dig, stx + 1, y, floor)
                            if hd != None:
                                eroded.append((stx + 1, y, 1))
                            else:
                                eroded.append((stx + 1, y, 0))
                    move(W)
                elif get_ground_type(E) != Sand:
                    if stx + 1 == cx and y == cy:
                        eroded.append((stx + 1, y, 0))
                    else:
                        hd = spawn_drone(pyramid_onsite_dig, stx + 1, y, floor)
                        if hd != None:
                            eroded.append((stx + 1, y, 1))
                        else:
                            eroded.append((stx + 1, y, 0))
            elif get_ground_type(E) != Sand:
                if stx + 1 == cx and y == cy:
                    eroded.append((stx + 1, y, 0))
                else:
                    hd = spawn_drone(pyramid_onsite_dig, stx + 1, y, floor)
                    if hd != None:
                        eroded.append((stx + 1, y, 1))
                    else:
                        eroded.append((stx + 1, y, 0))

        if y == y_end:
            break
        move(step_dir)
        y += y_step
    return eroded


def pyramid_onsite_dig(ex, ey, floor):
    cur_x = get_pos_x()
    cur_y = get_pos_y()
    if cur_x != ex or cur_y != ey:
        pyramid_move_from_to_30(cur_x, cur_y, ex, ey)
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
        pyramid_move_from_to_30(cur_x, cur_y, fx, fy)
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
                        pyramid_move_from_to_30(cur_x, cur_y, px, py)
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
                            pyramid_move_from_to_30(cur_x, cur_y, px, py)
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
