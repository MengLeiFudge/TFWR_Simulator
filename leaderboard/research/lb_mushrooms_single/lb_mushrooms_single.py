from __builtins__ import *
# 完整轮时间：4:12.943（原版游戏随机固定抽样 40 轮，普通 95% CI ±1.769 秒）。

def lb_mushrooms_single():
    routes = MOVE_ROUTE
    dist_m1 = DIST_M1
    db_fn = DB
    r1bf_fn = R1BF
    dae_fn = DAE
    dcur_fn = DCUR
    dcur_ae_fn = DCUR_AE
    gc_fn = GC
    stk_fn = STK
    r1stk_fn = R1STK
    rem_matches = 1875

    for batch in range(512):
        if rem_matches <= 0:
            if num_items(Items.Mushroom) >= 30000:
                return
            rem_matches = (30000 - num_items(Items.Mushroom) + 15) // 16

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

        if h == 5:
            dig()
            init_z_h5()
            field_quota = min(rem_matches, 102)
        else:
            init_z_h6()
            field_quota = min(rem_matches, 134)

        uncover_field()

        ready = []
        init_ready(ready)

        # 1-based cur (cell 6 -> 7; 0 reserved for miss!)
        cur = 7
        idle = 0
        scan_cur = 1
        quota = field_quota

        while quota:
            # --- 1 & 2. 单次静态执行：直推 / 反推 / 过桥 / 汇合全部在 db_a(ready) 内 0t 静态完成！ ---
            nxt = db_fn[cur](ready)
            if nxt:
                cur = nxt
                quota -= 1
                idle = 0
                continue

            # --- 3. 零 buf 原地倒扫 10-Peek 就绪栈（0t 验证器 + 预绑 dcur/dae/inc_ae 句柄！） ---
            be = None
            if ready:
                drow = dist_m1[cur]
                bda = 9
                pk = 10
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
                        pk -= 1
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
                n -= 1
                last = ready.pop()
                if bi < n:
                    ready[bi] = last
                if not idle:
                    if bda >= 2:
                        se = stk_fn[cur]()
                        if se:
                            ready.append(be)
                            _, sd, _, sdcf, _, siaf = se
                            push(sd)
                            oc = sdcf()
                            siaf(oc, ready)
                            idle = 1
                            continue
                routes[cur][ba1]()
                cur = ba1
                push(bfd)
                bdcf()
                bdaf(bfd, ready)
                quota -= 1
                idle = 0
                continue

            # --- 4. 全场栈空后 0t 静态 Ring-1 过桥 + 回收 Ring-1 汇合（预绑 rtf） ---
            r1 = r1bf_fn[cur]()
            if r1:
                r1u, r1md, r1b = r1
                kind, n1a, n2a, d1_dir, d2_dir, rtf = r1b
                bm = n1a[r1u]
                if gc_fn[bm]() != gc_fn[r1u]():
                    move(r1md)
                    bw = n2a[bm]
                    push(d1_dir)
                    dcur_ae_fn[r1u](ready)
                    if kind == 2:
                        move(d1_dir)
                        cur = bm + 1
                        push(d2_dir)
                        dae_fn[bw](d2_dir, ready)
                    else:
                        rtf()
                        cur = bw + 1
                        push(d2_dir)
                        dcur_fn[bw]()
                    quota -= 1
                    idle = 0
                    continue
                if kind == 2:
                    move(r1md)
                    cur = r1u + 1
                    push(d1_dir)
                    dcur_fn[r1u]()
                    dae_fn[bm](d1_dir, ready)
                    quota -= 1
                    idle = 0
                    continue

            # --- 5. 全场无就绪边与邻桥/邻汇：原地 -> 0t 静态 Ring-1 -> 轮扫 scan_cur ---
            if idle >= 6:
                break
            se = stk_fn[cur]()
            if se:
                _, sd, _, sdcf, _, siaf = se
                push(sd)
                oc = sdcf()
                siaf(oc, ready)
                idle += 1
                continue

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
            if not se:
                break
            sa1, sd, _, sdcf, _, siaf = se
            routes[cur][sa1]()
            cur = sa1
            push(sd)
            oc = sdcf()
            siaf(oc, ready)
            idle += 1

        rem_matches -= field_quota - quota


#@mushroom_tables


if __name__ == "__main__":
    lb_mushrooms_single()
