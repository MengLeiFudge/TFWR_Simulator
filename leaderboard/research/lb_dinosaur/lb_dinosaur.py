from __builtins__ import *
# 完整轮时间：见单榜文档。


def lb_dinosaur():
    set_world_size(32)
    clear()
    helper = spawn_drone(half_tables)
    unpackers = UNPACKERS_SPAWN
    fallbacks = UNPACKERS_FALLBACKS
    change_hat(Hats.Dinosaur_Hat)
    pol0 = policy_early()
    n = North.move
    e = East.move
    s = South.move
    w = West.move
    pairs = {'0': (n, 32, e, 1), '1': (n, 32, w, -1), '2': (e, 1, n, 32), '3': (e, 1, s, -32), '4': (s, -32, e, 1), '5': (s, -32, w, -1), '6': (w, -1, n, 32), '7': (w, -1, s, -32), '8': (at_apple, 0, at_apple, 0)}
    c = 0
    eaten = 1
    ax, ay = measure()
    ac = ax + 32 * ay
    row = pol0[ac]

    while True:
        fn, ds, fb, da = pairs[row[c]]
        if fn():
            c += ds
            fn, ds, fb, da = pairs[row[c]]
            if fn():
                c += ds
                fn, ds, fb, da = pairs[row[c]]
                if fn():
                    c += ds
                    fn, ds, fb, da = pairs[row[c]]
                    if fn():
                        c += ds
                        continue
        if da:
            if fb():
                c += da
            else:
                change_hat(Hats.Brown_Hat)
                return
        else:
            eaten += 1
            ax, ay = measure()
            ac = ax + 32 * ay
            if eaten == SPLIT1_APPLES:
                break
            row = pol0[ac]

    fast_pol1 = []
    idx = 0
    for h in unpackers:
        if h == None:
            chunk = fallbacks[idx]()
        else:
            chunk = wait_for(h)
        for r in chunk:
            fast_pol1.append(r)
        idx += 1

    row = fast_pol1[ac]
    while True:
        fn, nc, fb, ac2 = row[c]
        if fn():
            c = nc
            fn, nc, fb, ac2 = row[c]
            if fn():
                c = nc
                fn, nc, fb, ac2 = row[c]
                if fn():
                    c = nc
                    fn, nc, fb, ac2 = row[c]
                    if fn():
                        c = nc
                        fn, nc, fb, ac2 = row[c]
                        if fn():
                            c = nc
                            fn, nc, fb, ac2 = row[c]
                            if fn():
                                c = nc
                                fn, nc, fb, ac2 = row[c]
                                if fn():
                                    c = nc
                                    fn, nc, fb, ac2 = row[c]
                                    if fn():
                                        c = nc
                                        continue
        if ac2 > -100:
            if fb():
                c = ac2
            else:
                change_hat(Hats.Brown_Hat)
                return
        else:
            eaten += 1
            ax, ay = measure()
            ac = ax + 32 * ay
            if eaten == SWITCH_APPLES:
                break
            row = fast_pol1[ac]

    if helper == None:
        tables = half_tables()
    else:
        tables = wait_for(helper)
    follows, walks, positions, best, b_walks, b_pos, b_best, b_dist, numbers, run_codes, entry_map, cyc_pos, end_pos = tables
    c, ac, eaten, start_s, start_ph, start_idx = join_zipper(c, ac, eaten, follows, entry_map)
    if ac >= 0 and eaten < 1023:
        walk_zipper(c, ac, eaten, start_s, start_ph, start_idx, walks, positions, best, b_walks, b_pos, b_best, b_dist, numbers, run_codes, cyc_pos, end_pos)
    change_hat(Hats.Brown_Hat)


def at_apple():
    return 0


def unpack_chunk(rows):
    n = North.move
    e = East.move
    s = South.move
    w = West.move
    p = {'0': (n, 32, e, 1), '1': (n, 32, w, -1), '2': (e, 1, n, 32), '3': (e, 1, s, -32), '4': (s, -32, e, 1), '5': (s, -32, w, -1), '6': (w, -1, n, 32), '7': (w, -1, s, -32), '8': (at_apple, 0, at_apple, -10000)}
    out = []
    for row in rows:
        arr = []
        c = 0
        for ch in row:
            fn, ds, fb, da = p[ch]
            arr.append((fn, c + ds, fb, c + da))
            c += 1
        out.append(arr)
    return out


def join_zipper(c, ac, eaten, follows, entry_map):
    unwound = 0
    while True:
        if unwound >= eaten + 2 and c in entry_map:
            start_s, start_ph, start_idx = entry_map[c]
            return c, ac, eaten, start_s, start_ph, start_idx
        if c == ac:
            eaten += 1
            if eaten == 1023:
                fn, _, fb, _ = follows[c]
                if not fn():
                    fb()
                return c, ac, eaten, 1, 0, 0
            ax, ay = measure()
            ac = ax + 32 * ay
        fn, nc, fb, ac2 = follows[c]
        if fn():
            c = nc
            unwound += 1
        elif fb():
            c = ac2
            unwound = 0
        else:
            return c, -1, eaten, 1, 0, 0


def check_down_split(dsz, dsel, dre, lint, cutoff, dt):
    p = 0
    while p <= dt:
        h2 = dsz[p] // 2
        if p + h2 > dt:
            if h2 > 1:
                j = p
                end_j = p + h2
                while j < end_j:
                    if lint[j] > cutoff:
                        return False
                    j += 1
                j = p
                while j < end_j:
                    dsz[j] = 2
                    dsel[j] = 0
                    dre[j] = None
                    j += 1
            return True
        p += h2
    return True


def walk_zipper(c, ac, eaten, start_s, start_ph, start_idx, walks, positions, best, b_walks, b_pos, b_best, b_dist, numbers, codes, cyc_pos, end_pos):
    runs = [run_00, run_01, run_02, run_03, run_04, run_05, run_06, run_07, run_08, run_09, run_10, run_11, run_12, run_13, run_14, run_15, run_16, run_17, run_18, run_19, run_20, run_21, run_22, run_23, run_24, run_25, run_26, run_27, run_28, run_29, run_30, run_31, run_32]
    ax = ac % 32
    ay = ac // 32
    cur_step = 10000
    h_pos = cyc_pos[c]
    last_int = [[], []]
    for si in range(2):
        ep = end_pos[si]
        li = last_int[si]
        for di in range(15):
            db = (h_pos - ep[di]) % 1024
            if db == 0:
                db = 1024
            li.append(cur_step - db)
    K = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
    pending = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
    down_sizes = [[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]]
    down_sel = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
    down_re = [[None, None, None, None, None, None, None, None, None, None, None, None, None, None, None], [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]]
    nonzero_k = [0, 0]
    debt = 0
    first_iter = True

    while eaten < 1023:
        s = 1
        if first_iter:
            s = start_s
        while s >= 0:
            x0 = 16 * s
            x1 = x0 + 15
            Ks = K[s]
            pends = pending[s]
            lint = last_int[s]
            dsz = down_sizes[s]
            dsel = down_sel[s]
            dre = down_re[s]

            skip_up = first_iter and start_ph == 1
            if not skip_up:
                t = 0
                if first_iter and start_ph == 0:
                    t = start_idx
                first_iter = False
                if t == 0 and nonzero_k[s] == 0 and (ax <= x0 or ax > x1 or ay == 0 or ay == 31):
                    run_30(North)
                    if ay != 31:
                        run_15(West)
                        move(South)
                    else:
                        ax, ay, eaten = walk_west(x1, x0, 31, ax, ay, eaten, runs)
                        if eaten == 1023:
                            return
                        ax, ay, eaten = walk_south(31, 30, x0, ax, ay, eaten, runs)
                        if eaten == 1023:
                            return
                    cur_step += 46
                else:
                    dt_u = 14 - t
                    while t < 15:
                        if nonzero_k[s] == 0:
                            if ax <= x0 or ax > x1 or ay < 2 * t + 1 or ay == 31:
                                rem_steps = 2 * (15 - t)
                                runs[rem_steps](North)
                                cur_step += rem_steps
                                break
                            t_ap = (ay - 1) // 2
                            if t_ap > t:
                                jmp = 2 * (t_ap - t)
                                runs[jmp](North)
                                cur_step += jmp
                                t = t_ap
                                dt_u = 14 - t
                        y0 = 2 * t + 1
                        y1 = y0 + 1
                        old_k = Ks[dt_u]
                        if old_k == 0 and (ay < y0 or ay > y1 or ax <= x0 or ax > x1):
                            run_02(North)
                            cur_step += 2
                            t += 1
                            dt_u -= 1
                            continue
                        if ax == x1 and ay == y0 and eaten < 1022:
                            eaten += 1
                            ax, ay = measure()
                        want_k = 0
                        if (ay == y0 or ay == y1) and ax > x0 and ax <= x1:
                            ck = x1 - ax
                            if ck <= UP_MAX_K:
                                want_k = ck
                        new_k = old_k
                        if want_k != old_k:
                            cutoff_u = cur_step - eaten - 2
                            if lint[dt_u] <= cutoff_u:
                                if want_k > old_k:
                                    if check_down_split(dsz, dsel, dre, lint, cutoff_u, dt_u):
                                        new_k = want_k
                                else:
                                    delta = 2 * (old_k - want_k)
                                    if debt + delta <= 1017 - eaten:
                                        if check_down_split(dsz, dsel, dre, lint, cutoff_u, dt_u):
                                            new_k = want_k

                        if new_k == 0:
                            ax, ay, eaten = walk_north(y0, y0 + 2, x1, ax, ay, eaten, runs)
                            if eaten == 1023:
                                return
                            cur_step += 2
                            if old_k > 0:
                                delta = 2 * old_k
                                debt += delta
                                pends[dt_u] = delta
                                Ks[dt_u] = 0
                                nonzero_k[s] -= 1
                        else:
                            cur_x = x1
                            while True:
                                target_x = x1 - new_k
                                if cur_x > target_x:
                                    ax, ay, eaten = walk_west(cur_x, target_x, y0, ax, ay, eaten, runs)
                                    if eaten == 1023:
                                        return
                                    cur_x = target_x
                                if ax == cur_x and ay == y0 and eaten < 1022:
                                    eaten += 1
                                    ax, ay = measure()
                                if new_k < UP_MAX_K and (ay == y0 or ay == y1) and ax > x0 and ax < cur_x:
                                    ext_k = x1 - ax
                                    cutoff_u = cur_step - eaten - 2
                                    if ext_k <= UP_MAX_K and lint[dt_u] <= cutoff_u:
                                        if check_down_split(dsz, dsel, dre, lint, cutoff_u, dt_u):
                                            new_k = ext_k
                                            continue
                                break
                            ax, ay, eaten = walk_north(y0, y1, cur_x, ax, ay, eaten, runs)
                            if eaten == 1023:
                                return
                            ax, ay, eaten = walk_east(cur_x, x1, y1, ax, ay, eaten, runs)
                            if eaten == 1023:
                                return
                            ax, ay, eaten = walk_north(y1, y1 + 1, x1, ax, ay, eaten, runs)
                            if eaten == 1023:
                                return
                            cur_step += 2 * new_k + 2
                            lint[dt_u] = cur_step
                            if old_k == 0:
                                nonzero_k[s] += 1
                            delta = 2 * (old_k - new_k)
                            debt += delta
                            pends[dt_u] = delta
                            Ks[dt_u] = new_k
                        t += 1
                        dt_u -= 1

                    if ay != 31:
                        run_15(West)
                        move(South)
                    else:
                        ax, ay, eaten = walk_west(x1, x0, 31, ax, ay, eaten, runs)
                        if eaten == 1023:
                            return
                        ax, ay, eaten = walk_south(31, 30, x0, ax, ay, eaten, runs)
                        if eaten == 1023:
                            return
                    cur_step += 16

            dt = 0
            if first_iter and start_ph == 1:
                dt = start_idx
            first_iter = False
            while dt < 15:
                k_val = Ks[dt]
                y_hi = 30 - 2 * dt
                if k_val > 0:
                    x_end = x1 - 1 - k_val
                    if x_end > x0:
                        ax, ay, eaten = walk_east(x0, x_end, y_hi, ax, ay, eaten, runs)
                        if eaten == 1023:
                            return
                    ax, ay, eaten = walk_south(y_hi, y_hi - 1, x_end, ax, ay, eaten, runs)
                    if eaten == 1023:
                        return
                    if x_end > x0:
                        ax, ay, eaten = walk_west(x_end, x0, y_hi - 1, ax, ay, eaten, runs)
                        if eaten == 1023:
                            return
                    if dt < 14:
                        ax, ay, eaten = walk_south(y_hi - 1, y_hi - 2, x0, ax, ay, eaten, runs)
                    elif s == 1:
                        ax, ay, eaten = walk_west(16, 15, 1, ax, ay, eaten, runs)
                    else:
                        ax, ay, eaten = walk_south(1, 0, 0, ax, ay, eaten, runs)
                    if eaten == 1023:
                        return
                    cur_step += 2 * (15 - k_val)
                    lint[dt] = cur_step
                    if pends[dt]:
                        debt -= pends[dt]
                        pends[dt] = 0
                    dsz[dt] = 2
                    dsel[dt] = 0
                    dre[dt] = None
                    dt += 1
                else:
                    if ax < x0 or ax >= x1 or ay > y_hi or ay == 0:
                        if nonzero_k[s] == 0 and debt == 0:
                            while dt < 14 and dsz[dt] == 2 and dsel[dt] == 0 and dre[dt] == None:
                                run_14(East)
                                move(South)
                                run_14(West)
                                move(South)
                                cur_step += 30
                                lint[dt] = cur_step
                                dt += 1
                            if dt == 14 and dsz[14] == 2 and dsel[14] == 0 and dre[14] == None:
                                run_14(East)
                                move(South)
                                run_14(West)
                                if s == 1:
                                    move(West)
                                else:
                                    move(South)
                                cur_step += 30
                                lint[14] = cur_step
                                dt = 15
                                break
                            if dt >= 15:
                                break
                            y_hi = 30 - 2 * dt
                        prior_h = dsz[dt]
                        if prior_h == 2 and dsel[dt] == 0 and dre[dt] == None:
                            run_14(East)
                            move(South)
                            run_14(West)
                            if dt == 14 and s == 1:
                                move(West)
                            else:
                                move(South)
                            cur_step += 30
                            lint[dt] = cur_step
                            if pends[dt]:
                                debt -= pends[dt]
                                pends[dt] = 0
                            dt += 1
                            continue
                        cutoff = cur_step - eaten - 2
                        h_half = prior_h // 2
                        if h_half == 1:
                            prior_empty = lint[dt] <= cutoff
                        else:
                            prior_empty = True
                            off = 0
                            while off < h_half:
                                if lint[dt + off] > cutoff:
                                    prior_empty = False
                                    break
                                off += 1
                        if prior_empty:
                            if h_half == 1:
                                dsel[dt] = 0
                                dre[dt] = None
                            else:
                                off = 0
                                while off < h_half:
                                    dsz[dt + off] = 2
                                    dsel[dt + off] = 0
                                    dre[dt + off] = None
                                    off += 1
                            run_14(East)
                            move(South)
                            run_14(West)
                            if dt == 14 and s == 1:
                                move(West)
                            else:
                                move(South)
                            cur_step += 30
                            lint[dt] = cur_step
                            if pends[dt]:
                                debt -= pends[dt]
                                pends[dt] = 0
                            dt += 1
                            continue
                        re_saved = dre[dt]
                        if re_saved != None:
                            rtype, r, lx_r, c_col, mc_r, bc_r, cw = re_saved
                            ri = r // 2 - 1
                            if rtype == 1:
                                ax, ay, eaten = walk_re_c1_full(x0, y_hi, r, lx_r, c_col, b_walks[ri][mc_r][bc_r], b_pos[ri][mc_r][bc_r], cw, ax, ay, eaten, codes, numbers, runs)
                            else:
                                ax, ay, eaten = walk_re_c2_full(x0, y_hi, r, lx_r, b_walks[ri][mc_r][bc_r], b_pos[ri][mc_r][bc_r], cw, ax, ay, eaten, codes, numbers, runs)
                        else:
                            closing = 0
                            if dt + h_half == 15 and s == 1:
                                closing = 1
                            ax, ay, eaten = walk_band(walks[h_half - 1][dsel[dt]][closing], positions[h_half - 1][dsel[dt]], x0, y_hi, prior_h, ax, ay, eaten, codes, numbers, runs)
                        if eaten == 1023:
                            return
                        cur_step += 15 * prior_h
                        if h_half == 1:
                            lint[dt] = cur_step
                            if pends[dt]:
                                debt -= pends[dt]
                                pends[dt] = 0
                        else:
                            off = 0
                            while off < h_half:
                                lint[dt + off] = cur_step
                                if pends[dt + off]:
                                    debt -= pends[dt + off]
                                    pends[dt + off] = 0
                                off += 1
                        dt += h_half
                        continue

                    prior_h = dsz[dt]
                    cutoff = cur_step - eaten - 2
                    h_half = prior_h // 2
                    if h_half == 1:
                        prior_empty = lint[dt] <= cutoff
                    else:
                        prior_empty = True
                        off = 0
                        while off < h_half:
                            if lint[dt + off] > cutoff:
                                prior_empty = False
                                break
                            off += 1
                    did_re = False
                    if prior_empty:
                        tx = ax
                        ty = ay
                        standing_ap = False
                        if tx == x0 and ty == y_hi and eaten < 1022:
                            standing_ap = True
                            tx, ty = measure()
                        ly_ap = y_hi - ty
                        lx_ap = tx - x0
                        max_rem = 15 - dt
                        in_rem = lx_ap >= 0 and lx_ap < 15 and ly_ap >= 0 and ly_ap < 2 * max_rem
                        wanted = 2
                        c2_type = 0
                        max_free_h = 2 * ((1024 - eaten) // 30)
                        if in_rem:
                            if ly_ap % 2 == 1 and lx_ap == 0 and ly_ap + 3 <= 2 * max_rem and ly_ap + 3 <= max_free_h:
                                wanted = ly_ap + 3
                                c2_type = 1
                            elif ly_ap % 2 == 1 and ly_ap >= 3 and lx_ap % 2 == 1 and lx_ap <= 13 and ly_ap + 3 <= 2 * max_rem and ly_ap + 3 <= max_free_h:
                                wanted = ly_ap + 3
                                c2_type = 2
                            else:
                                w_std = 2 * (ly_ap // 2 + 1)
                                if w_std <= max_free_h:
                                    wanted = w_std
                        ok_span = True
                        span = prior_h
                        sp_half = h_half
                        if wanted > prior_h:
                            while span < wanted and dt + span // 2 < 15:
                                span += dsz[dt + span // 2]
                            sp_half = span // 2
                            if dt + sp_half > 15 or span > max_free_h:
                                ok_span = False
                            elif nonzero_k[s] == 0:
                                m = h_half
                                while m < sp_half:
                                    if lint[dt + m] > cutoff:
                                        ok_span = False
                                        break
                                    m += 1
                            else:
                                m = h_half
                                while m < sp_half:
                                    if Ks[dt + m] != 0 or lint[dt + m] > cutoff:
                                        ok_span = False
                                        break
                                    m += 1
                            if not ok_span and c2_type != 0:
                                c2_type = 0
                                wanted = 2 * (ly_ap // 2 + 1)
                                span = prior_h
                                while span < wanted and dt + span // 2 < 15:
                                    span += dsz[dt + span // 2]
                                sp_half = span // 2
                                ok_span = (dt + sp_half <= 15 and span <= max_free_h)
                                if ok_span:
                                    if nonzero_k[s] == 0:
                                        m = h_half
                                        while m < sp_half:
                                            if lint[dt + m] > cutoff:
                                                ok_span = False
                                                break
                                            m += 1
                                    else:
                                        m = h_half
                                        while m < sp_half:
                                            if Ks[dt + m] != 0 or lint[dt + m] > cutoff:
                                                ok_span = False
                                                break
                                            m += 1
                            if not ok_span:
                                c2_type = 0
                                wanted = 2
                                span = prior_h
                                sp_half = h_half
                                ok_span = True
                        if ok_span:
                            if sp_half == 1:
                                dsz[dt] = wanted
                                dsel[dt] = 0
                                dre[dt] = None
                            else:
                                off = 0
                                while off < sp_half:
                                    dsz[dt + off] = 2
                                    dsel[dt + off] = 0
                                    dre[dt + off] = None
                                    off += 1
                                dsz[dt] = wanted
                            if in_rem and ly_ap < wanted:
                                close_west = (dt + wanted // 2 == 15 and s == 1)
                                if ly_ap % 2 == 0 and ly_ap >= 2 and lx_ap <= 13:
                                    did_re = True
                                    r = ly_ap
                                    ri = r // 2 - 1
                                    if standing_ap:
                                        eaten += 1
                                        ax = tx
                                        ay = ty
                                    runs[r](South)
                                    if lx_ap > 0:
                                        runs[lx_ap](East)
                                    eaten += 1
                                    ax, ay = measure()
                                    min_mc = 0
                                    if lx_ap > 1:
                                        min_mc = lx_ap // 2
                                    best_mc = min_mc
                                    best_bc = 0
                                    l2x = ax - x0
                                    l2y = y_hi - ay
                                    if l2x >= 1 and l2x < 15 and l2y >= 0 and l2y < r:
                                        btile = (l2x - 1) + 14 * l2y
                                        best_sc = 9999
                                        bb_r = b_best[ri]
                                        bd_r = b_dist[ri]
                                        mc = min_mc
                                        while mc < 7:
                                            sc = (2 * mc + 1 - lx_ap) + 1 + numbers[bd_r[mc][btile]]
                                            if sc < best_sc:
                                                best_sc = sc
                                                best_mc = mc
                                                best_bc = numbers[bb_r[mc][btile]]
                                            mc += 1
                                    c_col = 2 * best_mc + 1
                                    dre[dt] = (1, r, lx_ap, c_col, best_mc, best_bc, close_west)
                                    ax, ay, eaten = walk_re_c1_p2(x0, y_hi, r, lx_ap, c_col, b_walks[ri][best_mc][best_bc], b_pos[ri][best_mc][best_bc], close_west, ax, ay, eaten, codes, numbers, runs)
                                elif c2_type == 1:
                                    did_re = True
                                    r2 = ly_ap + 1
                                    ri = r2 // 2 - 1
                                    if standing_ap:
                                        eaten += 1
                                        ax = tx
                                        ay = ty
                                    runs[ly_ap](South)
                                    eaten += 1
                                    ax, ay = measure()
                                    best_mc = 0
                                    best_bc = 0
                                    l2x = ax - x0
                                    l2y = y_hi - ay
                                    if l2x >= 1 and l2x < 15 and l2y >= 0 and l2y < r2:
                                        btile = (l2x - 1) + 14 * l2y
                                        best_sc = 9999
                                        bb_r = b_best[ri]
                                        bd_r = b_dist[ri]
                                        mc = 0
                                        while mc < 7:
                                            sc = (2 * mc + 1) + 1 + numbers[bd_r[mc][btile]]
                                            if sc < best_sc:
                                                best_sc = sc
                                                best_mc = mc
                                                best_bc = numbers[bb_r[mc][btile]]
                                            mc += 1
                                    c_col = 2 * best_mc + 1
                                    dre[dt] = (1, r2, 0, c_col, best_mc, best_bc, close_west)
                                    ax, ay, eaten = walk_south(y_hi - ly_ap, y_hi - r2, x0, ax, ay, eaten, runs)
                                    if eaten == 1023:
                                        return
                                    ax, ay, eaten = walk_re_c1_p2(x0, y_hi, r2, 0, c_col, b_walks[ri][best_mc][best_bc], b_pos[ri][best_mc][best_bc], close_west, ax, ay, eaten, codes, numbers, runs)
                                elif c2_type == 2:
                                    did_re = True
                                    r2 = ly_ap + 1
                                    ri = r2 // 2 - 1
                                    mc = (lx_ap - 1) // 2
                                    if standing_ap:
                                        eaten += 1
                                        ax = tx
                                        ay = ty
                                    runs[r2](South)
                                    runs[lx_ap](East)
                                    move(North)
                                    eaten += 1
                                    ax, ay = measure()
                                    best_bc = 0
                                    l2x = ax - x0
                                    l2y = y_hi - ay
                                    if l2x >= 1 and l2x < 15 and l2y >= 0 and l2y < r2:
                                        btile = (l2x - 1) + 14 * l2y
                                        best_bc = numbers[b_best[ri][mc][btile]]
                                    dre[dt] = (2, r2, lx_ap, lx_ap, mc, best_bc, close_west)
                                    ax, ay, eaten = walk_re_c2_p2(x0, y_hi, r2, lx_ap, b_walks[ri][mc][best_bc], b_pos[ri][mc][best_bc], close_west, ax, ay, eaten, codes, numbers, runs)
                                else:
                                    dsel[dt] = numbers[best[wanted // 2 - 1][(lx_ap + 1) + 16 * ly_ap]]

                    height = dsz[dt]
                    h_half = height // 2
                    if not did_re:
                        re_saved = dre[dt]
                        if re_saved != None:
                            rtype, r, lx_r, c_col, mc_r, bc_r, cw = re_saved
                            ri = r // 2 - 1
                            if rtype == 1:
                                ax, ay, eaten = walk_re_c1_full(x0, y_hi, r, lx_r, c_col, b_walks[ri][mc_r][bc_r], b_pos[ri][mc_r][bc_r], cw, ax, ay, eaten, codes, numbers, runs)
                            else:
                                ax, ay, eaten = walk_re_c2_full(x0, y_hi, r, lx_r, b_walks[ri][mc_r][bc_r], b_pos[ri][mc_r][bc_r], cw, ax, ay, eaten, codes, numbers, runs)
                        else:
                            closing = 0
                            if dt + h_half == 15 and s == 1:
                                closing = 1
                            ax, ay, eaten = walk_band(walks[h_half - 1][dsel[dt]][closing], positions[h_half - 1][dsel[dt]], x0, y_hi, height, ax, ay, eaten, codes, numbers, runs)
                    if eaten == 1023:
                        return
                    cur_step += 15 * height
                    if h_half == 1:
                        lint[dt] = cur_step
                        if pends[dt]:
                            debt -= pends[dt]
                            pends[dt] = 0
                    else:
                        off = 0
                        while off < h_half:
                            lint[dt + off] = cur_step
                            if pends[dt + off]:
                                debt -= pends[dt + off]
                                pends[dt + off] = 0
                            off += 1
                    dt += h_half

            if s == 0:
                if ay != 0:
                    run_31(East)
                    move(North)
                else:
                    ax, ay, eaten = walk_east(0, 31, 0, ax, ay, eaten, runs)
                    if eaten == 1023:
                        return
                    ax, ay, eaten = walk_north(0, 1, 31, ax, ay, eaten, runs)
                    if eaten == 1023:
                        return
                cur_step += 32
            s -= 1


def bot_offset(x0, y_hi, r, ax, ay, bpos, numbers):
    lx = ax - x0
    ly = y_hi - ay
    if lx >= 1 and lx < 15 and ly >= 0 and ly < r:
        return numbers[bpos[(lx - 1) + 14 * ly]]
    return 14 * r


def walk_bot_band(bwalk, bpos, x0, y_hi, r, ax, ay, eaten, codes, numbers, runs):
    end = 14 * r
    stop = bot_offset(x0, y_hi, r, ax, ay, bpos, numbers)
    if stop == end:
        for code in bwalk:
            runner, direction, steps = codes[code]
            runner(direction)
        return ax, ay, eaten
    at = 0
    for code in bwalk:
        runner, direction, steps = codes[code]
        edge = at + steps
        if edge <= stop:
            runner(direction)
        else:
            while stop < edge:
                runs[stop - at](direction)
                at = stop
                eaten += 1
                if eaten == 1023:
                    move(direction)
                    return ax, ay, eaten
                ax, ay = measure()
                stop = bot_offset(x0, y_hi, r, ax, ay, bpos, numbers)
                if stop <= at:
                    stop = end
            runs[edge - at](direction)
        at = edge
    return ax, ay, eaten


def walk_re_tail(x0, y_hi, r, c_col, close_west, ax, ay, eaten, runs):
    yr = y_hi - r
    if c_col + 1 < 14:
        ax, ay, eaten = walk_east(x0 + c_col + 1, x0 + 14, yr, ax, ay, eaten, runs)
        if eaten == 1023:
            return ax, ay, eaten
    ax, ay, eaten = walk_south(yr, yr - 1, x0 + 14, ax, ay, eaten, runs)
    if eaten == 1023:
        return ax, ay, eaten
    ax, ay, eaten = walk_west(x0 + 14, x0, yr - 1, ax, ay, eaten, runs)
    if eaten == 1023:
        return ax, ay, eaten
    if close_west:
        ax, ay, eaten = walk_west(x0, x0 - 1, yr - 1, ax, ay, eaten, runs)
    else:
        ax, ay, eaten = walk_south(yr - 1, yr - 2, x0, ax, ay, eaten, runs)
    return ax, ay, eaten


def walk_re_c1_p2(x0, y_hi, r, lx, c_col, bwalk, bpos, close_west, ax, ay, eaten, codes, numbers, runs):
    yr = y_hi - r
    if c_col > lx:
        ax, ay, eaten = walk_east(x0 + lx, x0 + c_col, yr, ax, ay, eaten, runs)
        if eaten == 1023:
            return ax, ay, eaten
    ax, ay, eaten = walk_north(yr, yr + 1, x0 + c_col, ax, ay, eaten, runs)
    if eaten == 1023:
        return ax, ay, eaten
    ax, ay, eaten = walk_bot_band(bwalk, bpos, x0, y_hi, r, ax, ay, eaten, codes, numbers, runs)
    if eaten == 1023:
        return ax, ay, eaten
    return walk_re_tail(x0, y_hi, r, c_col, close_west, ax, ay, eaten, runs)


def walk_re_c2_p2(x0, y_hi, r2, lx, bwalk, bpos, close_west, ax, ay, eaten, codes, numbers, runs):
    ax, ay, eaten = walk_bot_band(bwalk, bpos, x0, y_hi, r2, ax, ay, eaten, codes, numbers, runs)
    if eaten == 1023:
        return ax, ay, eaten
    return walk_re_tail(x0, y_hi, r2, lx, close_west, ax, ay, eaten, runs)


def walk_re_c1_full(x0, y_hi, r, lx, c_col, bwalk, bpos, close_west, ax, ay, eaten, codes, numbers, runs):
    ax, ay, eaten = walk_south(y_hi, y_hi - r, x0, ax, ay, eaten, runs)
    if eaten == 1023:
        return ax, ay, eaten
    if lx > 0:
        ax, ay, eaten = walk_east(x0, x0 + lx, y_hi - r, ax, ay, eaten, runs)
        if eaten == 1023:
            return ax, ay, eaten
    return walk_re_c1_p2(x0, y_hi, r, lx, c_col, bwalk, bpos, close_west, ax, ay, eaten, codes, numbers, runs)


def walk_re_c2_full(x0, y_hi, r2, lx, bwalk, bpos, close_west, ax, ay, eaten, codes, numbers, runs):
    yr = y_hi - r2
    ax, ay, eaten = walk_south(y_hi, yr, x0, ax, ay, eaten, runs)
    if eaten == 1023:
        return ax, ay, eaten
    ax, ay, eaten = walk_east(x0, x0 + lx, yr, ax, ay, eaten, runs)
    if eaten == 1023:
        return ax, ay, eaten
    ax, ay, eaten = walk_north(yr, yr + 1, x0 + lx, ax, ay, eaten, runs)
    if eaten == 1023:
        return ax, ay, eaten
    return walk_re_c2_p2(x0, y_hi, r2, lx, bwalk, bpos, close_west, ax, ay, eaten, codes, numbers, runs)


def apple_offset(x0, y_hi, height, ax, ay, positions, numbers):
    lx = ax - x0
    ly = y_hi - ay
    if lx >= 0 and lx < 15 and ly >= 0 and ly < height:
        return numbers[positions[(lx + 1) + 16 * ly]]
    return height * 15


def walk_band(walk, positions, x0, y_hi, height, ax, ay, eaten, codes, numbers, runs):
    end = height * 15
    stop = apple_offset(x0, y_hi, height, ax, ay, positions, numbers)
    if stop == end:
        for code in walk:
            runner, direction, steps = codes[code]
            runner(direction)
        return ax, ay, eaten
    at = 0
    for code in walk:
        runner, direction, steps = codes[code]
        edge = at + steps
        if edge <= stop:
            runner(direction)
        else:
            while stop < edge:
                runs[stop - at](direction)
                at = stop
                eaten += 1
                if eaten == 1023:
                    move(direction)
                    return ax, ay, eaten
                ax, ay = measure()
                stop = apple_offset(x0, y_hi, height, ax, ay, positions, numbers)
                if stop <= at:
                    stop = end
            runs[edge - at](direction)
        at = edge
    return ax, ay, eaten


def run_00(direction):
    return 0


#@straight_runs


#@bridge_runs


def half_tables():
    #@band_tables
    return follows, walks, positions, best, b_walks, b_pos, b_best, b_dist, numbers, run_codes, entry_map, cyc_pos, end_pos


def policy_early():
    #@policy_early


#@policy_mid_chunks


if __name__ == "__main__":
    lb_dinosaur()
