from __builtins__ import *
# 完整轮时间：4:10.037（2026-12-17 原版 C# 游戏随机 40/40 轮均值 250.037s，SD 5.469s，SE 0.865s，95% CI [248.288, 251.786]s，0 警告；固定 seed 1–24 配对 20/24 胜，均省 3.558s）。
# 生成自：.codex/tmp/subagent_wave5/mush_single/gen_ms_single_v4.py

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
                # 借鉴多机世界 #1：dist>=3 (bda>=2) 时先不弹 be，优先静态 Ring-1 截胡再博弈蓄色！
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


#@mushroom_tables


if __name__ == "__main__":
    lb_mushrooms_single()
