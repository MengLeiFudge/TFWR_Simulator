from __builtins__ import *
# 完整轮时间：原版 C# 随机模拟 2:43.291（2026-12-22，60/60 轮，SD 11.185s；固定 48 种子配对均省 3.353s，38/48 更快）；Rust 随机模拟 2:43.171（60/60 轮，SD 9.705s；独立留出 60 种子配对均省 4.722s，52/60 更快）；本版尚无完整实机成绩。

def lb_bamboo_single():
    clear()
    good = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    good_ids = []
    x = 0
    for y in range(8):
        if y % 2:
            dx_s = -1
            mv = West
        else:
            dx_s = 1
            mv = East
        row_b = y * 8
        for step in range(8):
            gid = row_b + x
            till()
            plant(Entities.Bamboo)
            m = measure()
            while m != 5:
                if m == 2:
                    break
                harvest()
                plant(Entities.Bamboo)
                m = measure()
            if m == 5:
                good[gid] = True
                good_ids.append(gid)
                if y:
                    use_item(Items.Water, 4)
                else:
                    w_avail = num_items(Items.Water) // 1
                    if w_avail >= 4:
                        use_item(Items.Water, 4)
                    elif w_avail > 0:
                        use_item(Items.Water, w_avail)
            if step < 7:
                move(mv)
                x += dx_s
        if y < 7:
            move(North)

    t_probe = get_time()
    num_all = len(good_ids)
    NB = ((1, 7, 8, 56), (2, 0, 9, 57), (3, 1, 10, 58), (4, 2, 11, 59), (5, 3, 12, 60), (6, 4, 13, 61), (7, 5, 14, 62), (0, 6, 15, 63), (9, 15, 16, 0), (10, 8, 17, 1), (11, 9, 18, 2), (12, 10, 19, 3), (13, 11, 20, 4), (14, 12, 21, 5), (15, 13, 22, 6), (8, 14, 23, 7), (17, 23, 24, 8), (18, 16, 25, 9), (19, 17, 26, 10), (20, 18, 27, 11), (21, 19, 28, 12), (22, 20, 29, 13), (23, 21, 30, 14), (16, 22, 31, 15), (25, 31, 32, 16), (26, 24, 33, 17), (27, 25, 34, 18), (28, 26, 35, 19), (29, 27, 36, 20), (30, 28, 37, 21), (31, 29, 38, 22), (24, 30, 39, 23), (33, 39, 40, 24), (34, 32, 41, 25), (35, 33, 42, 26), (36, 34, 43, 27), (37, 35, 44, 28), (38, 36, 45, 29), (39, 37, 46, 30), (32, 38, 47, 31), (41, 47, 48, 32), (42, 40, 49, 33), (43, 41, 50, 34), (44, 42, 51, 35), (45, 43, 52, 36), (46, 44, 53, 37), (47, 45, 54, 38), (40, 46, 55, 39), (49, 55, 56, 40), (50, 48, 57, 41), (51, 49, 58, 42), (52, 50, 59, 43), (53, 51, 60, 44), (54, 52, 61, 45), (55, 53, 62, 46), (48, 54, 63, 47), (57, 63, 0, 48), (58, 56, 1, 49), (59, 57, 2, 50), (60, 58, 3, 51), (61, 59, 4, 52), (62, 60, 5, 53), (63, 61, 6, 54), (56, 62, 7, 55))
    px_tbl = (0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7)
    py_tbl = (0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7)
    D = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
    deg0 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    s0 = good_ids[0]
    best_dg = 9
    s1 = s0
    best_dg2 = 9
    for gid in good_ids:
        D[gid] = _DR_F[gid]()
        ne, nw, nn, ns = NB[gid]
        dg = good[ne] + good[nw] + good[nn] + good[ns]
        deg0[gid] = dg
        if dg < best_dg:
            best_dg2 = best_dg
            s1 = s0
            best_dg = dg
            s0 = gid
        elif dg < best_dg2:
            best_dg2 = dg
            s1 = gid
    starts = (s0, good_ids[num_all // 3], good_ids[(num_all * 2) // 3])
    n_starts = 3
    tour = []
    L = 9999
    for si in range(n_starts):
        if si == 1:
            if L <= num_all + 2:
                break
        if si == 2:
            if L <= num_all + 4:
                break
        if si >= 3:
            if L <= num_all + 6:
                break
        start_id = starts[si]
        rem = good[:]
        deg = deg0[:]
        tr = [start_id]
        rem[start_id] = False
        ne, nw, nn, ns = NB[start_id]
        deg[ne] -= 1
        deg[nw] -= 1
        deg[nn] -= 1
        deg[ns] -= 1
        cur = start_id
        cur_L = 0
        for _ in range(num_all - 1):
            best = -1
            best_dg = 9
            ne, nw, nn, ns = NB[cur]
            if rem[ne]:
                dg = deg[ne]
                if dg < best_dg:
                    best_dg = dg
                    best = ne
            if rem[nw]:
                dg = deg[nw]
                if dg < best_dg:
                    best_dg = dg
                    best = nw
            if rem[nn]:
                dg = deg[nn]
                if dg < best_dg:
                    best_dg = dg
                    best = nn
            if rem[ns]:
                dg = deg[ns]
                if dg < best_dg:
                    best_dg = dg
                    best = ns
            if best >= 0:
                cur_L += 1
            else:
                d_cur = D[cur]
                best_d = 99
                for gid in good_ids:
                    if rem[gid]:
                        d = d_cur[gid]
                        if d < best_d:
                            best_d = d
                            best = gid
                            if d == 2:
                                break
                cur_L += best_d
            tr.append(best)
            rem[best] = False
            be, bw, bn, bs = NB[best]
            deg[be] -= 1
            deg[bw] -= 1
            deg[bn] -= 1
            deg[bs] -= 1
            cur = best
        cur_L += D[cur][start_id]
        if cur_L < L:
            L = cur_L
            tour = tr

    m = len(tour)
    ed = []
    for i in range(m - 1):
        ed.append(D[tour[i]][tour[i + 1]])
    ed.append(D[tour[m - 1]][tour[0]])

    m1 = m - 1
    for _ in range(8):
        if L <= m:
            break
        improved = False
        for i in range(m):
            dab = ed[i]
            if dab <= 1:
                continue
            a = tour[i]
            ni = i + 1
            if ni == m:
                ni = 0
            b = tour[ni]
            da = D[a]
            db = D[b]
            lim1 = dab + 1
            j_end = m
            if not i:
                j_end = m1
            for j in range(i + 2, j_end):
                d_ce = ed[j]
                c = tour[j]
                dac = da[c]
                if dac >= dab + d_ce:
                    continue
                nj = j + 1
                if nj == m:
                    nj = 0
                dbe = db[tour[nj]]
                gain = dab + d_ce - (dac + dbe)
                if gain > 0:
                    lo = i + 1
                    hi = j
                    while lo < hi:
                        tmp = tour[lo]
                        tour[lo] = tour[hi]
                        tour[hi] = tmp
                        lo += 1
                        hi -= 1
                    elo = i + 1
                    ehi = j - 1
                    while elo < ehi:
                        tmp = ed[elo]
                        ed[elo] = ed[ehi]
                        ed[ehi] = tmp
                        elo += 1
                        ehi -= 1
                    ed[i] = dac
                    ed[j] = dbe
                    L -= gain
                    improved = True
                    break
            if improved:
                break
            j_lo = 0
            if i == m1:
                j_lo = 1
            for j in range(j_lo, i - 1):
                if ed[j] > 1:
                    continue
                c = tour[j]
                dac = da[c]
                if dac >= lim1:
                    continue
                dbe = db[tour[j + 1]]
                gain = lim1 - (dac + dbe)
                if gain > 0:
                    lo = j + 1
                    hi = i
                    while lo < hi:
                        tmp = tour[lo]
                        tour[lo] = tour[hi]
                        tour[hi] = tmp
                        lo += 1
                        hi -= 1
                    elo = j + 1
                    ehi = i - 1
                    while elo < ehi:
                        tmp = ed[elo]
                        ed[elo] = ed[ehi]
                        ed[ehi] = tmp
                        elo += 1
                        ehi -= 1
                    ed[j] = D[tour[j]][tour[j + 1]]
                    ed[i] = D[tour[i]][tour[ni]]
                    L -= gain
                    improved = True
                    break
            if improved:
                break
        if not improved:
            break

    for _ in range(4):
        if L <= m:
            break
        improved = False
        im1 = m - 1
        for i in range(m):
            d_av = ed[im1]
            d_vb = ed[i]
            if d_av + d_vb > 2:
                ip1 = i + 1
                if ip1 == m:
                    ip1 = 0
                a = tour[im1]
                v = tour[i]
                b = tour[ip1]
                rem_gain = d_av + d_vb - D[a][b]
                if rem_gain >= 2:
                    dv = D[v]
                    j_end2 = m
                    if not i:
                        j_end2 = m - 1
                    for j in range(i + 1, j_end2):
                        c = tour[j]
                        dvc = dv[c]
                        if dvc >= rem_gain:
                            continue
                        jp1 = j + 1
                        if jp1 == m:
                            jp1 = 0
                        add_cost = dvc + dv[tour[jp1]] - ed[j]
                        if add_cost < rem_gain:
                            tour.pop(i)
                            tour.insert(j, v)
                            ed = []
                            for k in range(m - 1):
                                ed.append(D[tour[k]][tour[k + 1]])
                            ed.append(D[tour[m - 1]][tour[0]])
                            L -= (rem_gain - add_cost)
                            improved = True
                            break
                    if improved:
                        break
                    for j in range(0, i - 1):
                        c = tour[j]
                        dvc = dv[c]
                        if dvc >= rem_gain:
                            continue
                        add_cost = dvc + dv[tour[j + 1]] - ed[j]
                        if add_cost < rem_gain:
                            tour.pop(i)
                            tour.insert(j + 1, v)
                            ed = []
                            for k in range(m - 1):
                                ed.append(D[tour[k]][tour[k + 1]])
                            ed.append(D[tour[m - 1]][tour[0]])
                            L -= (rem_gain - add_cost)
                            improved = True
                            break
                    if improved:
                        break
            im1 = i
        if not improved:
            break
    for _ in range(6):
        if L <= 32 or m <= 22:
            break
        best_g = 0
        best_i = -1
        best_k = 1
        im1 = m - 1
        for i in range(m):
            d12 = ed[im1] + ed[i]
            if d12 > 2:
                ip1 = i + 1
                if ip1 == m:
                    ip1 = 0
                g1 = d12 - D[tour[im1]][tour[ip1]]
                if g1 > best_g:
                    best_g = g1
                    best_i = i
            im1 = i
        if best_g < 2:
            if m > 23:
                if L >= 36:
                    im1 = m - 1
                    for i in range(m):
                        ip1 = i + 1
                        if ip1 == m:
                            ip1 = 0
                        d123 = ed[im1] + ed[i] + ed[ip1]
                        if d123 > 4:
                            ip2 = ip1 + 1
                            if ip2 == m:
                                ip2 = 0
                            g2 = d123 - D[tour[im1]][tour[ip2]]
                            if g2 > best_g:
                                best_g = g2
                                best_i = i
                                best_k = 2
                        im1 = i

        if best_k == 1 and best_g < 2:
            break
        if best_k == 2 and best_g < 4:
            break
        if best_k == 3 and best_g < 6:
            break
        L_new = L - best_g
        if L_new < 32:
            break
        m_new = m - best_k
        p_old = L * 0.032922 + 0.033
        if p_old < 1.11:
            p_old = 1.11
        p_new = L_new * 0.032922 + 0.033
        if p_new < 1.11:
            p_new = 1.11
        if ((L_new * 0.032922 + 0.033) + 2 * p_new) / m_new < ((L * 0.032922 + 0.033) + 2 * p_old) / m:
            if best_k == 1:
                tour.pop(best_i)
            else:
                nt = []
                se = best_i + best_k
                if se <= m:
                    for x_i in range(m):
                        if x_i < best_i or x_i >= se:
                            nt.append(tour[x_i])
                else:
                    we = se - m
                    for x_i in range(we, best_i):
                        nt.append(tour[x_i])
                tour = nt
            m = m_new
            L = L_new
            ed = []
            for k in range(m - 1):
                ed.append(D[tour[k]][tour[k + 1]])
            ed.append(D[tour[m - 1]][tour[0]])

        else:
            break

    kept = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    for gid in tour:
        kept[gid] = True

    raw_steps = []
    raw_ids = []
    vis_cnt = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    px = px_tbl[tour[0]]
    py = py_tbl[tour[0]]
    for i in range(m):
        ni = i + 1
        if ni == m:
            ni = 0
        nxt_id = tour[ni]
        tx = px_tbl[nxt_id]
        ty = py_tbl[nxt_id]
        dx = (tx - px) % 8
        if dx <= 4:
            sx = dx
            xdir = East
            xstep = 1
        else:
            sx = 8 - dx
            xdir = West
            xstep = 7
        dy = (ty - py) % 8
        if dy <= 4:
            sy = dy
            ydir = North
            ystep = 1
        else:
            sy = 8 - dy
            ydir = South
            ystep = 7
        do_xy = True
        if sx:
            if sy:
                if sx == 1 and sy == 1:
                    c1 = py * 8 + ((px + xstep) % 8)
                    c2 = ((py + ystep) % 8) * 8 + px
                    s1c = 0
                    if good[c1]:
                        if not kept[c1]:
                            s1c = 100
                    elif vis_cnt[c1] or kept[c1]:
                        s1c = -15
                    s2c = 0
                    if good[c2]:
                        if not kept[c2]:
                            s2c = 100
                    elif vis_cnt[c2] or kept[c2]:
                        s2c = -15
                    if s2c > s1c:
                        do_xy = False
                else:
                    sc_xy = 0
                    cx = px
                    cy = py
                    for _ in range(sx):
                        cx = (cx + xstep) % 8
                        cid = cy * 8 + cx
                        if good[cid]:
                            if not kept[cid]:
                                sc_xy += 100
                        elif vis_cnt[cid] or kept[cid]:
                            sc_xy -= 15
                    for _ in range(sy - 1):
                        cy = (cy + ystep) % 8
                        cid = cy * 8 + cx
                        if good[cid]:
                            if not kept[cid]:
                                sc_xy += 100
                        elif vis_cnt[cid] or kept[cid]:
                            sc_xy -= 15
                    sc_yx = 0
                    cx = px
                    cy = py
                    for _ in range(sy):
                        cy = (cy + ystep) % 8
                        cid = cy * 8 + cx
                        if good[cid]:
                            if not kept[cid]:
                                sc_yx += 100
                        elif vis_cnt[cid] or kept[cid]:
                            sc_yx -= 15
                    for _ in range(sx - 1):
                        cx = (cx + xstep) % 8
                        cid = cy * 8 + cx
                        if good[cid]:
                            if not kept[cid]:
                                sc_yx += 100
                        elif vis_cnt[cid] or kept[cid]:
                            sc_yx -= 15
                    if sc_yx > sc_xy:
                        do_xy = False
        if do_xy:
            for _ in range(sx):
                px = (px + xstep) % 8
                cid = py * 8 + px
                if good[cid]:
                    kept[cid] = True
                vis_cnt[cid] += 1
                raw_steps.append(xdir)
                raw_ids.append(cid)
            for _ in range(sy):
                py = (py + ystep) % 8
                cid = py * 8 + px
                if good[cid]:
                    kept[cid] = True
                vis_cnt[cid] += 1
                raw_steps.append(ydir)
                raw_ids.append(cid)
        else:
            for _ in range(sy):
                py = (py + ystep) % 8
                cid = py * 8 + px
                if good[cid]:
                    kept[cid] = True
                vis_cnt[cid] += 1
                raw_steps.append(ydir)
                raw_ids.append(cid)
            for _ in range(sx):
                px = (px + xstep) % 8
                cid = py * 8 + px
                if good[cid]:
                    kept[cid] = True
                vis_cnt[cid] += 1
                raw_steps.append(xdir)
                raw_ids.append(cid)

    total_steps = len(raw_steps)
    d56 = _DR_F[56]()
    well_idx = -1
    best_wsc = -9999
    for s in range(total_steps):
        rid = raw_ids[s]
        if not kept[rid]:
            wsc = -d56[rid]
            if vis_cnt[rid] > 1:
                wsc += 50
            if wsc > best_wsc:
                best_wsc = wsc
                well_idx = s
    if well_idx == -1:
        best_wsc = -9999
        for s in range(total_steps):
            rid = raw_ids[s]
            wsc = -d56[rid]
            if wsc > best_wsc:
                best_wsc = wsc
                well_idx = s
        kept[raw_ids[well_idx]] = False

    well_id = raw_ids[well_idx]
    steps = []
    step_isp = []
    step_idx = []
    step_p3 = []
    seen = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    p_idx = 0
    aux_cnt = 0
    for k in range(total_steps):
        s = (well_idx + 1 + k) % total_steps
        d_s = raw_steps[s]
        steps.append(d_s)
        rid = raw_ids[s]
        off_s = k * 0.032922
        if kept[rid] and not seen[rid]:
            seen[rid] = True
            step_isp.append((d_s, True))
            step_idx.append((d_s, p_idx))
            step_p3.append((d_s, p_idx, False, off_s))
            p_idx += 1
        else:
            step_isp.append((d_s, False))
            step_idx.append((d_s, -1))
            if rid != well_id and not seen[rid]:
                seen[rid] = True
                aux_cnt += 1
                step_p3.append((d_s, -1, True, off_s))
            else:
                step_p3.append((d_s, -1, False, off_s))

    num_good = p_idx
    move_to(px_tbl[well_id], py_tbl[well_id])
    harvest()

    goal = 25000000
    state = []
    for _ in range(num_good):
        state.append(0)
    unverified = num_good
    locked_h0 = aux_cnt * 3200
    locked_growth3 = 4

    pass_dur = (total_steps + 1) * 0.032922
    w_need = (5 / (pass_dur - 0.032) - 1) / (4 * 0.97)
    w_cap = 0.85
    if total_steps <= 32:
        w_cap = 0.88
    elif total_steps <= 34:
        w_cap = 0.86
    if w_need > w_cap:
        w_need = w_cap
    if w_need < 0.65:
        w_need = 0.65

    new_lowest = 0.85
    w_avg_const = (1.0 + w_need) * 0.5
    p3_end = t_probe
    rr_target_p1 = 0.0
    step_dur = total_steps * 0.032922
    aux_h0 = aux_cnt * 3200
    g_h2 = num_good * 512
    g_h3 = num_good * 1152
    g_h4 = num_good * 2048
    g_h5 = num_good * 3200
    g_h6 = num_good * 4608
    g_h7 = num_good * 6272
    g_h8 = num_good * 8192
    g_h9 = num_good * 10368
    g_h10 = num_good * 12800
    g_h11 = num_good * 15488
    g_h12 = num_good * 18432
    g_h13 = num_good * 21632
    g_h14 = num_good * 25088
    wstop_hi = goal - num_good * 40000
    wstop_lo = goal - num_good * 60000
    chk_thr = goal - num_good * 32000

    for cycle in range(512):
        if not unverified:
            rem_b = goal - num_items(Items.Bamboo)
            if rem_b <= g_h6 - 5000:
                need_s = 4
                if rem_b <= g_h2 - 2000:
                    need_s = 0
                elif rem_b <= g_h3 - 4000:
                    need_s = 1
                elif rem_b <= g_h4 - 5000:
                    need_s = 2
                elif rem_b <= g_h5 - 5000:
                    need_s = 3
                if need_s > 0:
                    w1e = new_lowest * 0.95
                    target = p3_end + need_s / (1 + 4 * w1e) + 0.03 - step_dur
                    while get_time() < target:
                        continue
                hover(0)
                for d in steps:
                    move(d)
                    if num_items(Items.Bamboo) >= goal:
                        clear()
                        return
                for d, ix in step_idx:
                    move(d)
                    if ix >= 0:
                        plant(Entities.Bamboo)
                unverified = 0
                locked_h0 = 0
                rr_target_p1 = get_time() + 1.15
                p3_end = get_time()
                continue
        w1 = new_lowest * 0.985
        target = p3_end + 4 / (1 + 4 * w1) + 0.015 - step_dur
        if rr_target_p1 > target:
            target = rr_target_p1
        if not cycle:
            t0 = t_probe + 5 / (1 + 4 * 0.95) + 0.015 - step_dur
            if t0 > target:
                target = t0
        while get_time() < target:
            continue
        p1_start = get_time()
        hover(5)
        if not unverified:
            for d in steps:
                move(d)
        else:
            allow_reroll = num_items(Items.Bamboo) < 20500000
            for d, idx in step_idx:
                move(d)
                if idx >= 0:
                    if not state[idx]:
                        nf = measure()
                        if nf == 10:
                            state[idx] = 3
                        elif nf != 5:
                            if allow_reroll:
                                state[idx] = 1
                            else:
                                state[idx] = 2
                                unverified -= 1

        if not unverified:
            rem_b = goal - num_items(Items.Bamboo)
            if rem_b <= g_h11 - 8000:
                need_s = 5
                if rem_b <= g_h7 - 6000:
                    need_s = 1
                elif rem_b <= g_h8 - 8000:
                    need_s = 2
                elif rem_b <= g_h9 - 8000:
                    need_s = 3
                elif rem_b <= g_h10 - 10000:
                    need_s = 4
                w2e = new_lowest * 0.945
                target = p1_start + need_s / (1 + 4 * w2e) + 0.042
                while get_time() < target:
                    continue
                hover(0)
                for d in steps:
                    move(d)
                    if num_items(Items.Bamboo) >= goal:
                        clear()
                        return
                for d, ix in step_idx:
                    move(d)
                    if ix >= 0:
                        plant(Entities.Bamboo)
                unverified = 0
                locked_h0 = 0
                rr_target_p1 = get_time() + 1.15
                p3_end = get_time()
                continue

        if cycle:
            w2 = new_lowest * 0.955
            target = p1_start + 5 / (1 + 4 * w2) + 0.036
            while get_time() < target:
                continue
            p2_start = get_time()
            hover(10)
            if not unverified:
                for d in steps:
                    move(d)
                growth3 = locked_growth3
            else:
                growth3 = locked_growth3
                for d, idx in step_idx:
                    move(d)
                    if idx >= 0:
                        if state[idx] == 3:
                            nf = measure()
                            if nf != 10:
                                g = nf - 10
                                if g > 5:
                                    g = 5
                                if g > locked_growth3:
                                    locked_growth3 = g
                                    growth3 = g
                                h = nf + 1
                                locked_h0 += h * h * 128
                                state[idx] = 2
                                unverified -= 1

            cur_b = num_items(Items.Bamboo)
            if cur_b + locked_h0 >= goal + 6000:
                rem_b = goal - cur_b
                need_s = growth3
                if not unverified:
                    if rem_b <= g_h12 - 10000:
                        need_s = 1
                    elif rem_b <= g_h13 - 10000:
                        need_s = 2
                    elif rem_b <= g_h14 - 12000:
                        need_s = 3
                w3e = (w_avg_const * 0.4 + new_lowest * 0.6) * 0.955
                target = p2_start + need_s / (1 + 4 * w3e) + 0.025
                while get_time() < target:
                    continue
                hover(0)
                for d in steps:
                    move(d)
                    if num_items(Items.Bamboo) >= goal:
                        clear()
                        return
                for d, ix in step_idx:
                    move(d)
                    if ix >= 0:
                        plant(Entities.Bamboo)
                unverified = 0
                locked_h0 = 0
                rr_target_p1 = get_time() + 1.15
                p3_end = get_time()
                continue
            w3 = (w_avg_const * 0.6 + new_lowest * 0.4) * 0.98
            target = p2_start + growth3 / (1 + 4 * w3) + 0.015
            while get_time() < target:
                continue
        else:
            cur_b = num_items(Items.Bamboo)

        hover(1)
        rr_target_p1 = 0.0
        new_lowest = 1.0
        check_done = cur_b >= chk_thr
        w_cur = w_need
        if cur_b + locked_h0 >= wstop_hi:
            w_cur = 0.0
        elif cur_b >= wstop_lo:
            w_cur = w_need - 0.06
        if not unverified and not check_done and cycle:
            if w_cur > 0.0:
                for d, isp in step_isp:
                    move(d)
                    if isp:
                        level = get_water()
                        if level < w_cur:
                            use_item(Items.Water, 4)
                        elif level < new_lowest:
                            new_lowest = level
            else:
                for d, isp in step_isp:
                    move(d)
                    if isp:
                        level = get_water()
                        if level < new_lowest:
                            new_lowest = level
        else:
            for d, idx, naux, off_s in step_p3:
                move(d)
                if idx >= 0:
                    if check_done:
                        if num_items(Items.Bamboo) >= goal:
                            clear()
                            return
                    if state[idx] == 1:
                        harvest()
                        plant(Entities.Bamboo)
                        while measure() != 5:
                            harvest()
                            plant(Entities.Bamboo)
                        state[idx] = 0
                        level = get_water()
                        if level < w_cur:
                            use_item(Items.Water, 4)
                            level = 1.0
                        elif level < new_lowest:
                            new_lowest = level
                        rt = get_time() + 5 / (1 + 4 * (level * 0.985)) + 0.015 - off_s
                        if rt > rr_target_p1:
                            rr_target_p1 = rt
                    else:
                        level = get_water()
                        if level < w_cur:
                            use_item(Items.Water, 4)
                        elif level < new_lowest:
                            new_lowest = level
                elif not cycle:
                    if naux:
                        harvest()
                        plant(Entities.Bamboo)
                        while measure() != 4:
                            harvest()
                            plant(Entities.Bamboo)
        p3_end = get_time()


def move_to(tx, ty):
    cx = get_pos_x()
    cy = get_pos_y()
    dx = (tx - cx) % 8
    if dx <= 4:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(8 - dx):
            move(West)
    dy = (ty - cy) % 8
    if dy <= 4:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(8 - dy):
            move(South)


def _dr_0():
    return (0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2)

def _dr_1():
    return (1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3)

def _dr_2():
    return (2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4)

def _dr_3():
    return (3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5)

def _dr_4():
    return (4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4)

def _dr_5():
    return (3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3)

def _dr_6():
    return (2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2)

def _dr_7():
    return (1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1)

def _dr_8():
    return (1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3)

def _dr_9():
    return (2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4)

def _dr_10():
    return (3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5)

def _dr_11():
    return (4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6)

def _dr_12():
    return (5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5)

def _dr_13():
    return (4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4)

def _dr_14():
    return (3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3)

def _dr_15():
    return (2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2)

def _dr_16():
    return (2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4)

def _dr_17():
    return (3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5)

def _dr_18():
    return (4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6)

def _dr_19():
    return (5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7)

def _dr_20():
    return (6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6)

def _dr_21():
    return (5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5)

def _dr_22():
    return (4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4)

def _dr_23():
    return (3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3)

def _dr_24():
    return (3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5)

def _dr_25():
    return (4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6)

def _dr_26():
    return (5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7)

def _dr_27():
    return (6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8)

def _dr_28():
    return (7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7)

def _dr_29():
    return (6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6)

def _dr_30():
    return (5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5)

def _dr_31():
    return (4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4)

def _dr_32():
    return (4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4)

def _dr_33():
    return (5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5)

def _dr_34():
    return (6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6)

def _dr_35():
    return (7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7)

def _dr_36():
    return (8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6)

def _dr_37():
    return (7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5)

def _dr_38():
    return (6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4)

def _dr_39():
    return (5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3)

def _dr_40():
    return (3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3)

def _dr_41():
    return (4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4)

def _dr_42():
    return (5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5)

def _dr_43():
    return (6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6)

def _dr_44():
    return (7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5)

def _dr_45():
    return (6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4)

def _dr_46():
    return (5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3)

def _dr_47():
    return (4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2)

def _dr_48():
    return (2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2)

def _dr_49():
    return (3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3)

def _dr_50():
    return (4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4)

def _dr_51():
    return (5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5)

def _dr_52():
    return (6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4)

def _dr_53():
    return (5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3)

def _dr_54():
    return (4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2)

def _dr_55():
    return (3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1)

def _dr_56():
    return (1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1)

def _dr_57():
    return (2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2)

def _dr_58():
    return (3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3)

def _dr_59():
    return (4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4)

def _dr_60():
    return (5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3)

def _dr_61():
    return (4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2)

def _dr_62():
    return (3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1)

def _dr_63():
    return (2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0)

_DR_F = (_dr_0, _dr_1, _dr_2, _dr_3, _dr_4, _dr_5, _dr_6, _dr_7, _dr_8, _dr_9, _dr_10, _dr_11, _dr_12, _dr_13, _dr_14, _dr_15, _dr_16, _dr_17, _dr_18, _dr_19, _dr_20, _dr_21, _dr_22, _dr_23, _dr_24, _dr_25, _dr_26, _dr_27, _dr_28, _dr_29, _dr_30, _dr_31, _dr_32, _dr_33, _dr_34, _dr_35, _dr_36, _dr_37, _dr_38, _dr_39, _dr_40, _dr_41, _dr_42, _dr_43, _dr_44, _dr_45, _dr_46, _dr_47, _dr_48, _dr_49, _dr_50, _dr_51, _dr_52, _dr_53, _dr_54, _dr_55, _dr_56, _dr_57, _dr_58, _dr_59, _dr_60, _dr_61, _dr_62, _dr_63)


if __name__ == "__main__":
    lb_bamboo_single()
