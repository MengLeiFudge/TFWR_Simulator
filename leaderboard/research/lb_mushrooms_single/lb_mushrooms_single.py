from __builtins__ import *
# 完整轮时间：4:12.802（2026-12-27 末场局部揭层 1/2 带与逐带精确扩展，Rust 默认随机 30/30 轮均值 252.802s，SD 6.049s，零警告；相对前版固定 1–20 对 250.409→250.022s / -0.387s，留出 101–120 对 250.920→250.329s / -0.591s，两组 95% CI 均严格 < 0；C# seed 1 249.454→248.818s / -0.636s）。

def lb_mushrooms_single():
    routes = MOVE_ROUTE
    dist_m1 = DIST_M1
    db_fn = DB
    r1bf_fn = R1BF
    stk_fn = STK
    r1stk_fn = R1STK
    q_tup = Q_TUP
    pk_init = ((((((((None, 0), 0), 0), 0), 0), 0), 0), 0)

    for batch in range(512):
        cur_mush = num_items(Items.Mushroom)
        if cur_mush >= 30000:
            return
        rem_matches = (30000 - cur_mush + 15) // 16

        clear()
        d_rock = 0
        aborted = False
        while get_ground_type() != Grounds.Mushroom:
            if d_rock >= 10:
                aborted = True
                break
            if not dig():
                return
            d_rock += 1
        if aborted:
            continue

        h = 0
        while get_ground_type() == Grounds.Mushroom:
            dig()
            h += 1
        if h < 5:
            continue

        ready = []
        stage = 3
        if h == 5:
            dig()
            if rem_matches >= 102:
                init_z_h5()
                uncover_field()
                init_ready(ready)
                field_quota = 102
                cur = 7
            elif rem_matches <= 24:
                bottom_z = get_pos_z() - 1
                init_z_b1_h5()
                uncover_b1()
                init_ready_b1(ready)
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 52:
                bottom_z = get_pos_z() - 1
                init_z_b2_h5()
                uncover_b12()
                init_ready_b2(ready)
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z_h5()
                uncover_field()
                init_ready(ready)
                field_quota = rem_matches
                cur = 7
        else:
            if rem_matches >= 134:
                init_z_h6()
                uncover_field()
                init_ready(ready)
                field_quota = 134
                cur = 7
            elif rem_matches <= 32:
                bottom_z = get_pos_z()
                init_z_b1_h6()
                uncover_b1()
                init_ready_b1(ready)
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 68:
                bottom_z = get_pos_z()
                init_z_b2_h6()
                uncover_b12()
                init_ready_b2(ready)
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z_h6()
                uncover_field()
                init_ready(ready)
                field_quota = rem_matches
                cur = 7

        idle = 0
        scan_cur = 1
        q = q_tup[field_quota]

        while q:
            # --- 1 & 2. 单次 0t 静态内联执行：直推 / 反推 / 过桥 / 汇合 ---
            nxt = db_fn[cur](ready)
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue

            # --- 3. 零 buf 原地倒扫 8-Peek（0t 元组计数器 pk + 0t 验证器 vfn） ---
            be = None
            if ready:
                drow = dist_m1[cur]
                bda = 9
                pk = pk_init
                bi = -1
                i = len(ready)
                n = i
                while i:
                    i -= 1
                    e = ready[i]
                    a1, fd, vfn, dcf, daf, _ = e
                    if vfn():
                        da = drow[a1]
                        if da < bda:
                            be = e
                            bi = i
                            ba1 = a1
                            bfd = fd
                            bdcf = dcf
                            bdaf = daf
                            bda = da
                            if not da:
                                break
                        pk, _ = pk
                        if not pk:
                            break
                        continue
                    n -= 1
                    last = ready.pop()
                    if i < n:
                        ready[i] = last
                        if bi == n:
                            bi = i

            if be:
                if bda >= 2:
                    r1 = r1bf_fn[cur]()
                    if r1:
                        nxt = exec_r1bf(r1, ready)
                        if nxt:
                            cur = nxt
                            q, _ = q
                            idle = 0
                            continue
                    if not idle:
                        se = stk_fn[cur]()
                        if se:
                            _, sd, _, sdcf, _, siaf = se
                            push(sd)
                            oc = sdcf()
                            siaf(oc, ready)
                            idle = 1
                            continue
                n -= 1
                last = ready.pop()
                if bi < n:
                    ready[bi] = last
                routes[cur][ba1]()
                cur = ba1
                push(bfd)
                bdcf()
                bdaf(bfd, ready)
                q, _ = q
                idle = 0
                continue

            # --- 4. 全场栈空后 0t 静态 Ring-1 过桥/汇合 ---
            r1 = r1bf_fn[cur]()
            if r1:
                nxt = exec_r1bf(r1, ready)
                if nxt:
                    cur = nxt
                    q, _ = q
                    idle = 0
                    continue

            # --- 5. 全场无就绪边与邻桥/邻汇：原地 -> 0t 静态 Ring-1 -> 轮扫 scan_cur ---
            if idle >= 6:
                if stage == 1:
                    routes[cur][59]()
                    expand_b2(bottom_z, h, ready)
                    cur = 12
                    stage = 2
                    vis = VIS_B2
                    acts = ACT_B2
                    idle = 0
                    continue
                if stage == 2:
                    routes[cur][13]()
                    expand_b3(bottom_z, h, ready)
                    cur = 7
                    stage = 3
                    idle = 0
                    continue
                break
            se = stk_fn[cur]()
            if se:
                _, sd, _, sdcf, _, siaf = se
                push(sd)
                oc = sdcf()
                siaf(oc, ready)
                idle += 1
                continue

            if stage == 3:
                se = r1stk_fn[cur]()
                if not se:
                    tries = 64
                    while tries:
                        tries -= 1
                        a1 = scan_cur
                        scan_cur = (scan_cur % 64) + 1
                        se = stk_fn[a1]()
                        if se:
                            break
            else:
                se = find_stk_partial(cur, vis, acts)
            if not se:
                if stage == 1:
                    routes[cur][59]()
                    expand_b2(bottom_z, h, ready)
                    cur = 12
                    stage = 2
                    vis = VIS_B2
                    acts = ACT_B2
                    idle = 0
                    continue
                if stage == 2:
                    routes[cur][13]()
                    expand_b3(bottom_z, h, ready)
                    cur = 7
                    stage = 3
                    idle = 0
                    continue
                break
            sa1, sd, _, sdcf, _, siaf = se
            routes[cur][sa1]()
            cur = sa1
            push(sd)
            oc = sdcf()
            siaf(oc, ready)
            idle += 1


#@mushroom_tables


if __name__ == "__main__":
    lb_mushrooms_single()
