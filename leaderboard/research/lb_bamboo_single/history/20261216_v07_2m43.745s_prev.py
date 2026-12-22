from __builtins__ import *
# 完整轮时间：原版游戏随机模拟 2:47.553（2026-12-16，100/100 轮，SD 10.413s，SE 1.041s；固定 48 种子配对均省 1.730s，47/48 更快）；本版尚无完整实机成绩。


def lb_bamboo_single():
    clear()
    status = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]
    good = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    aux_ready = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]

    # 蛇形扫全图筛选 bambooNoise 高噪声格（measure == 5 -> 首花 6），并做贝叶斯弱格早停。
    good_ids = []
    probed = 0
    for y in range(8):
        for step in range(8):
            x = get_pos_x()
            gid = y * 8 + x
            n0 = 0
            n1 = 0
            if x > 0:
                st = status[gid - 1]
                if st == 0:
                    n0 += 1
                elif st == 1:
                    n1 += 1
            if x < 7:
                st = status[gid + 1]
                if st == 0:
                    n0 += 1
                elif st == 1:
                    n1 += 1
            d0 = 0
            if y > 0:
                st = status[gid - 8]
                if st == 0:
                    n0 += 1
                elif st == 1:
                    n1 += 1
                if x > 0 and status[gid - 9] == 0:
                    d0 += 1
                if x < 7 and status[gid - 7] == 0:
                    d0 += 1

            if get_ground_type() != Grounds.Soil:
                till()
            plant(Entities.Bamboo)
            m = measure()
            if n1 == 0 and n0 >= 2 and d0 >= 1 and len(good_ids) * 2 >= probed - 4:
                if m != 5 and m != 2:
                    harvest()
                    plant(Entities.Bamboo)
                    m = measure()
            else:
                while m != 5 and m != 2:
                    harvest()
                    plant(Entities.Bamboo)
                    m = measure()
            probed += 1
            if m == 5:
                good[gid] = True
                status[gid] = 1
                good_ids.append(gid)
                w_avail = num_items(Items.Water) // 1
                if w_avail >= 4:
                    use_item(Items.Water, 4)
                elif w_avail > 0:
                    use_item(Items.Water, w_avail)
            else:
                status[gid] = 0
                if m == 4:
                    aux_ready[gid] = True
            if step < 7:
                if y % 2 == 0:
                    move(East)
                else:
                    move(West)
        if y < 7:
            move(North)

    t_probe = get_time()
    num_all = len(good_ids)

    nb_e = [1, 2, 3, 4, 5, 6, 7, 0, 9, 10, 11, 12, 13, 14, 15, 8, 17, 18, 19, 20, 21, 22, 23, 16, 25, 26, 27, 28, 29, 30, 31, 24, 33, 34, 35, 36, 37, 38, 39, 32, 41, 42, 43, 44, 45, 46, 47, 40, 49, 50, 51, 52, 53, 54, 55, 48, 57, 58, 59, 60, 61, 62, 63, 56]
    nb_w = [7, 0, 1, 2, 3, 4, 5, 6, 15, 8, 9, 10, 11, 12, 13, 14, 23, 16, 17, 18, 19, 20, 21, 22, 31, 24, 25, 26, 27, 28, 29, 30, 39, 32, 33, 34, 35, 36, 37, 38, 47, 40, 41, 42, 43, 44, 45, 46, 55, 48, 49, 50, 51, 52, 53, 54, 63, 56, 57, 58, 59, 60, 61, 62]
    nb_n = [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7]
    nb_s = [56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55]
    px_tbl = [0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7]
    py_tbl = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7]
    D = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
    for gid in good_ids:
        D[gid] = _DR_F[gid]()

    s0 = good_ids[0]
    best_dg = 9
    for gid in good_ids:
        dg = good[nb_e[gid]] + good[nb_w[gid]] + good[nb_n[gid]] + good[nb_s[gid]]
        if dg < best_dg:
            best_dg = dg
            s0 = gid
    starts = [s0, good_ids[num_all // 3], good_ids[(num_all * 2) // 3]]

    tour = []
    L = 9999
    for si in range(3):
        if si == 1 and L <= num_all + 2:
            break
        if si == 2 and L <= num_all + 4:
            break
        start_id = starts[si]
        rem = good[:]
        tr = [start_id]
        rem[start_id] = False
        cur = start_id
        for _ in range(num_all - 1):
            best = -1
            best_dg = 9
            nb = nb_e[cur]
            if rem[nb]:
                dg = rem[nb_e[nb]] + rem[nb_w[nb]] + rem[nb_n[nb]] + rem[nb_s[nb]]
                if dg < best_dg:
                    best_dg = dg
                    best = nb
            nb = nb_w[cur]
            if rem[nb]:
                dg = rem[nb_e[nb]] + rem[nb_w[nb]] + rem[nb_n[nb]] + rem[nb_s[nb]]
                if dg < best_dg:
                    best_dg = dg
                    best = nb
            nb = nb_n[cur]
            if rem[nb]:
                dg = rem[nb_e[nb]] + rem[nb_w[nb]] + rem[nb_n[nb]] + rem[nb_s[nb]]
                if dg < best_dg:
                    best_dg = dg
                    best = nb
            nb = nb_s[cur]
            if rem[nb]:
                dg = rem[nb_e[nb]] + rem[nb_w[nb]] + rem[nb_n[nb]] + rem[nb_s[nb]]
                if dg < best_dg:
                    best_dg = dg
                    best = nb
            if best == -1:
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
            tr.append(best)
            rem[best] = False
            cur = best
        cur_L = 0
        for i in range(num_all):
            a = tr[i]
            b = tr[(i + 1) % num_all]
            cur_L += D[a][b]
        if cur_L < L:
            L = cur_L
            tour = tr

    m = len(tour)
    ed = []
    for i in range(m - 1):
        ed.append(D[tour[i]][tour[i + 1]])
    ed.append(D[tour[m - 1]][tour[0]])

    for _ in range(4):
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
            pi = i - 1
            if pi < 0:
                pi = m - 1
            lim = dab + 2
            for j in range(m):
                if j == i or j == ni or j == pi:
                    continue
                c = tour[j]
                dac = da[c]
                if dac >= lim:
                    continue
                nj = j + 1
                if nj == m:
                    nj = 0
                e = tour[nj]
                gain = dab + ed[j] - (dac + db[e])
                if gain > 0:
                    if i < j:
                        lo = i + 1
                        hi = j
                    else:
                        lo = j + 1
                        hi = i
                    while lo < hi:
                        tmp = tour[lo]
                        tour[lo] = tour[hi]
                        tour[hi] = tmp
                        lo += 1
                        hi -= 1
                    ed = []
                    for k in range(m - 1):
                        ed.append(D[tour[k]][tour[k + 1]])
                    ed.append(D[tour[m - 1]][tour[0]])
                    L -= gain
                    improved = True
                    break
            if improved:
                break
        if not improved:
            break

    for _ in range(3):
        if L <= m:
            break
        improved = False
        for i in range(m):
            im1 = i - 1
            if im1 < 0:
                im1 = m - 1
            d_av = ed[im1]
            d_vb = ed[i]
            if d_av + d_vb <= 2:
                continue
            ip1 = i + 1
            if ip1 == m:
                ip1 = 0
            a = tour[im1]
            v = tour[i]
            b = tour[ip1]
            rem_gain = d_av + d_vb - D[a][b]
            if rem_gain < 2:
                continue
            dv = D[v]
            for j in range(m):
                if j == i or j == im1:
                    continue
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
                    ins = j + 1
                    if i < j:
                        ins = j
                    tour.insert(ins, v)
                    ed = []
                    for k in range(m - 1):
                        ed.append(D[tour[k]][tour[k + 1]])
                    ed.append(D[tour[m - 1]][tour[0]])
                    L -= (rem_gain - add_cost)
                    improved = True
                    break
            if improved:
                break
        if not improved:
            break

    for _ in range(6):
        if L <= 32 or m <= 27:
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
        if best_g < 2 and m > 28 and L >= 36:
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
                i2 = (best_i + 1) % m
                if i2 > best_i:
                    tour.pop(i2)
                    tour.pop(best_i)
                else:
                    tour.pop(best_i)
                    tour.pop(i2)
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
    px = px_tbl[tour[0]]
    py = py_tbl[tour[0]]
    for i in range(m):
        ni = i + 1
        if ni == m:
            ni = 0
        tx = px_tbl[tour[ni]]
        ty = py_tbl[tour[ni]]
        dx = (tx - px) % 8
        if dx <= 4:
            for _ in range(dx):
                px = (px + 1) % 8
                raw_steps.append(East)
                raw_ids.append(py * 8 + px)
        else:
            for _ in range(8 - dx):
                px = (px - 1) % 8
                raw_steps.append(West)
                raw_ids.append(py * 8 + px)
        dy = (ty - py) % 8
        if dy <= 4:
            for _ in range(dy):
                py = (py + 1) % 8
                raw_steps.append(North)
                raw_ids.append(py * 8 + px)
        else:
            for _ in range(8 - dy):
                py = (py - 1) % 8
                raw_steps.append(South)
                raw_ids.append(py * 8 + px)

    total_steps = len(raw_steps)
    well_idx = -1
    for s in range(total_steps):
        if not kept[raw_ids[s]]:
            well_idx = s
            break
    if well_idx == -1:
        well_idx = total_steps - 1
        kept[raw_ids[well_idx]] = False

    well_id = raw_ids[well_idx]
    steps = []
    is_plant = []
    need_aux = []
    seen = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    p_idx = 0
    aux_cnt = 0
    for k in range(total_steps):
        s = (well_idx + 1 + k) % total_steps
        steps.append(raw_steps[s])
        rid = raw_ids[s]
        if kept[rid] and not seen[rid]:
            seen[rid] = True
            is_plant.append(p_idx)
            need_aux.append(False)
            p_idx += 1
        else:
            is_plant.append(-1)
            if rid != well_id and not seen[rid]:
                seen[rid] = True
                aux_cnt += 1
                need_aux.append(not aux_ready[rid])
            else:
                need_aux.append(False)

    num_good = p_idx
    step_isp = []
    for s in range(total_steps):
        step_isp.append((steps[s], is_plant[s] >= 0))
    move_to(px_tbl[well_id], py_tbl[well_id])
    harvest()

    # 主循环：5 -> 10 -> 1 保桩批量切收，首轮跳过 10 趟快速重筛二花，终盘 hover(0) 连根收官。
    goal = 25000000
    state = []
    for _ in range(num_good):
        state.append(0)
    unverified = num_good
    locked_h0 = aux_cnt * 3200
    locked_growth3 = 4

    pass_dur = (total_steps + 1) * 0.032922
    w_need = (5 / (pass_dur - 0.032) - 1) / (4 * 0.97)
    if w_need > 0.85:
        w_need = 0.85
    if w_need < 0.65:
        w_need = 0.65

    new_lowest = 0.85
    w_avg = 0.92
    p3_end = t_probe
    growth1 = 5

    for cycle in range(512):
        w1 = new_lowest * 0.985
        target = p3_end + growth1 / (1 + 4 * w1) + 0.015 - (total_steps * 0.032922)
        while get_time() < target:
            pass
        p1_start = get_time()
        hover(5)
        if unverified == 0:
            for d in steps:
                move(d)
        else:
            allow_reroll = num_items(Items.Bamboo) < 20500000
            for s in range(total_steps):
                move(steps[s])
                idx = is_plant[s]
                if idx >= 0 and state[idx] == 0:
                    nf = measure()
                    if nf == 10:
                        state[idx] = 3
                    elif nf != 5:
                        if allow_reroll:
                            state[idx] = 1
                        else:
                            state[idx] = 2
                            unverified -= 1

        if cycle > 0:
            w2 = new_lowest * 0.975
            target = p1_start + 5 / (1 + 4 * w2) + 0.032
            while get_time() < target:
                pass
            p2_start = get_time()
            hover(10)
            if unverified == 0:
                for d in steps:
                    move(d)
                growth3 = locked_growth3
            else:
                growth3 = locked_growth3
                for s in range(total_steps):
                    move(steps[s])
                    idx = is_plant[s]
                    if idx >= 0 and state[idx] == 3:
                        nf = measure()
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

            w3 = (w_avg * 0.60 + new_lowest * 0.40) * 0.98
            target = p2_start + growth3 / (1 + 4 * w3) + 0.015
            while get_time() < target:
                pass

        cur_b = num_items(Items.Bamboo)
        if cur_b + locked_h0 >= goal:
            hover(0)
            for d in steps:
                move(d)
                if num_items(Items.Bamboo) >= goal:
                    clear()
                    return
            for s in range(total_steps):
                move(steps[s])
                if is_plant[s] >= 0:
                    plant(Entities.Bamboo)
            unverified = 0
            locked_h0 = 0
            growth1 = 5
            p3_end = get_time()
            continue

        hover(1)
        growth1 = 4
        new_lowest = 1.0
        w_sum = 0.0
        check_done = cur_b >= goal - num_good * 32000
        w_cur = w_need
        if cur_b + locked_h0 >= goal - num_good * 28000:
            w_cur = 0.0
        elif cur_b >= goal - num_good * 60000:
            w_cur = w_need - 0.06
        if unverified == 0 and not check_done and cycle > 0:
            for d, isp in step_isp:
                move(d)
                if isp:
                    level = get_water()
                    if level < w_cur:
                        amt = 2
                        if level >= 0.75:
                            amt = 1
                        use_item(Items.Water, amt)
                        level += amt * 0.25
                        if level > 1.0:
                            level = 1.0
                    w_sum += level
                    if level < new_lowest:
                        new_lowest = level
        else:
            for s in range(total_steps):
                move(steps[s])
                idx = is_plant[s]
                if idx >= 0:
                    if check_done and num_items(Items.Bamboo) >= goal:
                        clear()
                        return
                    if state[idx] == 1:
                        harvest()
                        plant(Entities.Bamboo)
                        while measure() != 5:
                            harvest()
                            plant(Entities.Bamboo)
                        state[idx] = 0
                        growth1 = 5
                    level = get_water()
                    if level < w_cur:
                        amt = 2
                        if level >= 0.75:
                            amt = 1
                        use_item(Items.Water, amt)
                        level += amt * 0.25
                        if level > 1.0:
                            level = 1.0
                    w_sum += level
                    if level < new_lowest:
                        new_lowest = level
                elif cycle == 0 and need_aux[s]:
                    harvest()
                    plant(Entities.Bamboo)
                    while measure() != 4:
                        harvest()
                        plant(Entities.Bamboo)
        w_avg = w_sum / num_good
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
    return [0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2]

def _dr_1():
    return [1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3]

def _dr_2():
    return [2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4]

def _dr_3():
    return [3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5]

def _dr_4():
    return [4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4]

def _dr_5():
    return [3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3]

def _dr_6():
    return [2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2]

def _dr_7():
    return [1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1]

def _dr_8():
    return [1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3]

def _dr_9():
    return [2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4]

def _dr_10():
    return [3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5]

def _dr_11():
    return [4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6]

def _dr_12():
    return [5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5]

def _dr_13():
    return [4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4]

def _dr_14():
    return [3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3]

def _dr_15():
    return [2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2]

def _dr_16():
    return [2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4]

def _dr_17():
    return [3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5]

def _dr_18():
    return [4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6]

def _dr_19():
    return [5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7]

def _dr_20():
    return [6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6]

def _dr_21():
    return [5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5]

def _dr_22():
    return [4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4]

def _dr_23():
    return [3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3]

def _dr_24():
    return [3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5]

def _dr_25():
    return [4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6]

def _dr_26():
    return [5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7]

def _dr_27():
    return [6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8]

def _dr_28():
    return [7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7]

def _dr_29():
    return [6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6]

def _dr_30():
    return [5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5]

def _dr_31():
    return [4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4]

def _dr_32():
    return [4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4]

def _dr_33():
    return [5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5]

def _dr_34():
    return [6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6]

def _dr_35():
    return [7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7]

def _dr_36():
    return [8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6]

def _dr_37():
    return [7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5]

def _dr_38():
    return [6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4]

def _dr_39():
    return [5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3]

def _dr_40():
    return [3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3]

def _dr_41():
    return [4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4]

def _dr_42():
    return [5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5]

def _dr_43():
    return [6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6]

def _dr_44():
    return [7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5]

def _dr_45():
    return [6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4]

def _dr_46():
    return [5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3]

def _dr_47():
    return [4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2]

def _dr_48():
    return [2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2]

def _dr_49():
    return [3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3]

def _dr_50():
    return [4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4]

def _dr_51():
    return [5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5]

def _dr_52():
    return [6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4]

def _dr_53():
    return [5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3]

def _dr_54():
    return [4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2]

def _dr_55():
    return [3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1]

def _dr_56():
    return [1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1]

def _dr_57():
    return [2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2]

def _dr_58():
    return [3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3]

def _dr_59():
    return [4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4]

def _dr_60():
    return [5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3]

def _dr_61():
    return [4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2]

def _dr_62():
    return [3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1]

def _dr_63():
    return [2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0]

_DR_F = (_dr_0, _dr_1, _dr_2, _dr_3, _dr_4, _dr_5, _dr_6, _dr_7, _dr_8, _dr_9, _dr_10, _dr_11, _dr_12, _dr_13, _dr_14, _dr_15, _dr_16, _dr_17, _dr_18, _dr_19, _dr_20, _dr_21, _dr_22, _dr_23, _dr_24, _dr_25, _dr_26, _dr_27, _dr_28, _dr_29, _dr_30, _dr_31, _dr_32, _dr_33, _dr_34, _dr_35, _dr_36, _dr_37, _dr_38, _dr_39, _dr_40, _dr_41, _dr_42, _dr_43, _dr_44, _dr_45, _dr_46, _dr_47, _dr_48, _dr_49, _dr_50, _dr_51, _dr_52, _dr_53, _dr_54, _dr_55, _dr_56, _dr_57, _dr_58, _dr_59, _dr_60, _dr_61, _dr_62, _dr_63)

if __name__ == "__main__":
    lb_bamboo_single()
