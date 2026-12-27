from __builtins__ import *
# 完整轮时间：4:12.802（2026-12-27 末场局部揭层 1/2 带与逐带精确扩展，Rust 默认随机 30/30 轮均值 252.802s，SD 6.049s，零警告；相对前版固定 1–20 对 250.409→250.022s / -0.387s，留出 101–120 对 250.920→250.329s / -0.591s，两组 95% CI 均严格 < 0；C# seed 1 249.454→248.818s / -0.636s）。
# 生成自：leaderboard/research/lb_mushrooms_single/mushroom_single_gen.py + leaderboard/research/lb_mushrooms_single/lb_mushrooms_single.py
# 生成配置：leaderboard/research/lb_mushrooms_single/lb_mushrooms_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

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


c0 = -2

c1 = -1

c2 = -1

c3 = -1

c4 = -1

c5 = -1

c6 = -1

c7 = -1

c8 = -1

c9 = -1

c10 = -1

c11 = -1

c12 = -1

c13 = -1

c14 = -1

c15 = -1

c16 = -1

c17 = -1

c18 = -1

c19 = -1

c20 = -1

c21 = -1

c22 = -1

c23 = -1

c24 = -1

c25 = -1

c26 = -1

c27 = -1

c28 = -1

c29 = -1

c30 = -1

c31 = -1

c32 = -1

c33 = -1

c34 = -1

c35 = -1

c36 = -1

c37 = -1

c38 = -1

c39 = -1

c40 = -1

c41 = -1

c42 = -1

c43 = -1

c44 = -1

c45 = -1

c46 = -1

c47 = -1

c48 = -1

c49 = -1

c50 = -1

c51 = -1

c52 = -1

c53 = -1

c54 = -1

c55 = -1

c56 = -1

c57 = -1

c58 = -1

c59 = -1

c60 = -1

c61 = -1

c62 = -1

c63 = -1

z0 = 0

z1 = 0

z2 = 0

z3 = 0

z4 = 0

z5 = 0

z6 = 0

z7 = 0

z8 = 0

z9 = 0

z10 = 0

z11 = 0

z12 = 0

z13 = 0

z14 = 0

z15 = 0

z16 = 0

z17 = 0

z18 = 0

z19 = 0

z20 = 0

z21 = 0

z22 = 0

z23 = 0

z24 = 0

z25 = 0

z26 = 0

z27 = 0

z28 = 0

z29 = 0

z30 = 0

z31 = 0

z32 = 0

z33 = 0

z34 = 0

z35 = 0

z36 = 0

z37 = 0

z38 = 0

z39 = 0

z40 = 0

z41 = 0

z42 = 0

z43 = 0

z44 = 0

z45 = 0

z46 = 0

z47 = 0

z48 = 0

z49 = 0

z50 = 0

z51 = 0

z52 = 0

z53 = 0

z54 = 0

z55 = 0

z56 = 0

z57 = 0

z58 = 0

z59 = 0

z60 = 0

z61 = 0

z62 = 0

z63 = 0

def init_z_h5():
    global c0
    global z0
    global z1
    global z2
    global z3
    global z4
    global z5
    global z6
    global z7
    global z8
    global z9
    global z10
    global z11
    global z12
    global z13
    global z14
    global z15
    global z16
    global z17
    global z18
    global z19
    global z20
    global z21
    global z22
    global z23
    global z24
    global z25
    global z26
    global z27
    global z28
    global z29
    global z30
    global z31
    global z32
    global z33
    global z34
    global z35
    global z36
    global z37
    global z38
    global z39
    global z40
    global z41
    global z42
    global z43
    global z44
    global z45
    global z46
    global z47
    global z48
    global z49
    global z50
    global z51
    global z52
    global z53
    global z54
    global z55
    global z56
    global z57
    global z58
    global z59
    global z60
    global z61
    global z62
    global z63
    c0 = -2
    z0 = -1
    z1 = 2
    z2 = 5
    z3 = 5
    z4 = 5
    z5 = 5
    z6 = 4
    z7 = 5
    z8 = 2
    z9 = 4
    z10 = 5
    z11 = 4
    z12 = 4
    z13 = 4
    z14 = 4
    z15 = 5
    z16 = 5
    z17 = 4
    z18 = 5
    z19 = 4
    z20 = 5
    z21 = 5
    z22 = 4
    z23 = 5
    z24 = 5
    z25 = 4
    z26 = 5
    z27 = 4
    z28 = 5
    z29 = 5
    z30 = 4
    z31 = 5
    z32 = 5
    z33 = 4
    z34 = 5
    z35 = 4
    z36 = 5
    z37 = 5
    z38 = 4
    z39 = 5
    z40 = 5
    z41 = 4
    z42 = 5
    z43 = 4
    z44 = 5
    z45 = 5
    z46 = 4
    z47 = 5
    z48 = 5
    z49 = 4
    z50 = 5
    z51 = 4
    z52 = 5
    z53 = 5
    z54 = 4
    z55 = 5
    z56 = 5
    z57 = 4
    z58 = 4
    z59 = 4
    z60 = 5
    z61 = 5
    z62 = 4
    z63 = 5

def init_z_h6():
    global c0
    global z0
    global z1
    global z2
    global z3
    global z4
    global z5
    global z6
    global z7
    global z8
    global z9
    global z10
    global z11
    global z12
    global z13
    global z14
    global z15
    global z16
    global z17
    global z18
    global z19
    global z20
    global z21
    global z22
    global z23
    global z24
    global z25
    global z26
    global z27
    global z28
    global z29
    global z30
    global z31
    global z32
    global z33
    global z34
    global z35
    global z36
    global z37
    global z38
    global z39
    global z40
    global z41
    global z42
    global z43
    global z44
    global z45
    global z46
    global z47
    global z48
    global z49
    global z50
    global z51
    global z52
    global z53
    global z54
    global z55
    global z56
    global z57
    global z58
    global z59
    global z60
    global z61
    global z62
    global z63
    c0 = -2
    z0 = 0
    z1 = 3
    z2 = 6
    z3 = 6
    z4 = 6
    z5 = 6
    z6 = 5
    z7 = 6
    z8 = 3
    z9 = 5
    z10 = 6
    z11 = 5
    z12 = 5
    z13 = 5
    z14 = 5
    z15 = 6
    z16 = 6
    z17 = 5
    z18 = 6
    z19 = 5
    z20 = 6
    z21 = 6
    z22 = 5
    z23 = 6
    z24 = 6
    z25 = 5
    z26 = 6
    z27 = 5
    z28 = 6
    z29 = 6
    z30 = 5
    z31 = 6
    z32 = 6
    z33 = 5
    z34 = 6
    z35 = 5
    z36 = 6
    z37 = 6
    z38 = 5
    z39 = 6
    z40 = 6
    z41 = 5
    z42 = 6
    z43 = 5
    z44 = 6
    z45 = 6
    z46 = 5
    z47 = 6
    z48 = 6
    z49 = 5
    z50 = 6
    z51 = 5
    z52 = 6
    z53 = 6
    z54 = 5
    z55 = 6
    z56 = 6
    z57 = 5
    z58 = 5
    z59 = 5
    z60 = 6
    z61 = 6
    z62 = 5
    z63 = 6

def init_z_b1_h5():
    global c0
    global c3
    global c4
    global c5
    global c6
    global c7
    global c11
    global c12
    global c13
    global c14
    global c15
    global c19
    global c20
    global c21
    global c22
    global c23
    global c27
    global c28
    global c29
    global c30
    global c31
    global c35
    global c36
    global c37
    global c38
    global c39
    global c43
    global c44
    global c45
    global c46
    global c47
    global c51
    global c52
    global c53
    global c54
    global c55
    global c58
    global c59
    global c60
    global c61
    global c62
    global c63
    global z0
    global z1
    global z2
    global z3
    global z4
    global z5
    global z6
    global z7
    global z8
    global z9
    global z10
    global z11
    global z12
    global z13
    global z14
    global z15
    global z16
    global z17
    global z18
    global z19
    global z20
    global z21
    global z22
    global z23
    global z24
    global z25
    global z26
    global z27
    global z28
    global z29
    global z30
    global z31
    global z32
    global z33
    global z34
    global z35
    global z36
    global z37
    global z38
    global z39
    global z40
    global z41
    global z42
    global z43
    global z44
    global z45
    global z46
    global z47
    global z48
    global z49
    global z50
    global z51
    global z52
    global z53
    global z54
    global z55
    global z56
    global z57
    global z58
    global z59
    global z60
    global z61
    global z62
    global z63
    c0 = -2
    c3 = -13
    c4 = -14
    c5 = -15
    c6 = -16
    c7 = -17
    c11 = -21
    c12 = -22
    c13 = -23
    c14 = -24
    c15 = -25
    c19 = -29
    c20 = -30
    c21 = -31
    c22 = -32
    c23 = -33
    c27 = -37
    c28 = -38
    c29 = -39
    c30 = -40
    c31 = -41
    c35 = -45
    c36 = -46
    c37 = -47
    c38 = -48
    c39 = -49
    c43 = -53
    c44 = -54
    c45 = -55
    c46 = -56
    c47 = -57
    c51 = -61
    c52 = -62
    c53 = -63
    c54 = -64
    c55 = -65
    c58 = -68
    c59 = -69
    c60 = -70
    c61 = -71
    c62 = -72
    c63 = -73
    z0 = -1
    z1 = 2
    z2 = 5
    z3 = 99
    z4 = 99
    z5 = 99
    z6 = 99
    z7 = 99
    z8 = 2
    z9 = 4
    z10 = 5
    z11 = 99
    z12 = 99
    z13 = 99
    z14 = 99
    z15 = 99
    z16 = 5
    z17 = 4
    z18 = 5
    z19 = 99
    z20 = 99
    z21 = 99
    z22 = 99
    z23 = 99
    z24 = 5
    z25 = 4
    z26 = 5
    z27 = 99
    z28 = 99
    z29 = 99
    z30 = 99
    z31 = 99
    z32 = 5
    z33 = 4
    z34 = 5
    z35 = 99
    z36 = 99
    z37 = 99
    z38 = 99
    z39 = 99
    z40 = 5
    z41 = 4
    z42 = 5
    z43 = 99
    z44 = 99
    z45 = 99
    z46 = 99
    z47 = 99
    z48 = 5
    z49 = 4
    z50 = 5
    z51 = 99
    z52 = 99
    z53 = 99
    z54 = 99
    z55 = 99
    z56 = 5
    z57 = 4
    z58 = 99
    z59 = 99
    z60 = 99
    z61 = 99
    z62 = 99
    z63 = 99

def init_z_b1_h6():
    global c0
    global c3
    global c4
    global c5
    global c6
    global c7
    global c11
    global c12
    global c13
    global c14
    global c15
    global c19
    global c20
    global c21
    global c22
    global c23
    global c27
    global c28
    global c29
    global c30
    global c31
    global c35
    global c36
    global c37
    global c38
    global c39
    global c43
    global c44
    global c45
    global c46
    global c47
    global c51
    global c52
    global c53
    global c54
    global c55
    global c58
    global c59
    global c60
    global c61
    global c62
    global c63
    global z0
    global z1
    global z2
    global z3
    global z4
    global z5
    global z6
    global z7
    global z8
    global z9
    global z10
    global z11
    global z12
    global z13
    global z14
    global z15
    global z16
    global z17
    global z18
    global z19
    global z20
    global z21
    global z22
    global z23
    global z24
    global z25
    global z26
    global z27
    global z28
    global z29
    global z30
    global z31
    global z32
    global z33
    global z34
    global z35
    global z36
    global z37
    global z38
    global z39
    global z40
    global z41
    global z42
    global z43
    global z44
    global z45
    global z46
    global z47
    global z48
    global z49
    global z50
    global z51
    global z52
    global z53
    global z54
    global z55
    global z56
    global z57
    global z58
    global z59
    global z60
    global z61
    global z62
    global z63
    c0 = -2
    c3 = -13
    c4 = -14
    c5 = -15
    c6 = -16
    c7 = -17
    c11 = -21
    c12 = -22
    c13 = -23
    c14 = -24
    c15 = -25
    c19 = -29
    c20 = -30
    c21 = -31
    c22 = -32
    c23 = -33
    c27 = -37
    c28 = -38
    c29 = -39
    c30 = -40
    c31 = -41
    c35 = -45
    c36 = -46
    c37 = -47
    c38 = -48
    c39 = -49
    c43 = -53
    c44 = -54
    c45 = -55
    c46 = -56
    c47 = -57
    c51 = -61
    c52 = -62
    c53 = -63
    c54 = -64
    c55 = -65
    c58 = -68
    c59 = -69
    c60 = -70
    c61 = -71
    c62 = -72
    c63 = -73
    z0 = 0
    z1 = 3
    z2 = 6
    z3 = 99
    z4 = 99
    z5 = 99
    z6 = 99
    z7 = 99
    z8 = 3
    z9 = 5
    z10 = 6
    z11 = 99
    z12 = 99
    z13 = 99
    z14 = 99
    z15 = 99
    z16 = 6
    z17 = 5
    z18 = 6
    z19 = 99
    z20 = 99
    z21 = 99
    z22 = 99
    z23 = 99
    z24 = 6
    z25 = 5
    z26 = 6
    z27 = 99
    z28 = 99
    z29 = 99
    z30 = 99
    z31 = 99
    z32 = 6
    z33 = 5
    z34 = 6
    z35 = 99
    z36 = 99
    z37 = 99
    z38 = 99
    z39 = 99
    z40 = 6
    z41 = 5
    z42 = 6
    z43 = 99
    z44 = 99
    z45 = 99
    z46 = 99
    z47 = 99
    z48 = 6
    z49 = 5
    z50 = 6
    z51 = 99
    z52 = 99
    z53 = 99
    z54 = 99
    z55 = 99
    z56 = 6
    z57 = 5
    z58 = 99
    z59 = 99
    z60 = 99
    z61 = 99
    z62 = 99
    z63 = 99

def init_z_b2_h5():
    global c0
    global c4
    global c5
    global c6
    global c7
    global c12
    global c13
    global c14
    global c15
    global c21
    global c22
    global c23
    global c29
    global c30
    global c31
    global c37
    global c38
    global c39
    global c45
    global c46
    global c47
    global c53
    global c54
    global c55
    global c61
    global c62
    global c63
    global z0
    global z1
    global z2
    global z3
    global z4
    global z5
    global z6
    global z7
    global z8
    global z9
    global z10
    global z11
    global z12
    global z13
    global z14
    global z15
    global z16
    global z17
    global z18
    global z19
    global z20
    global z21
    global z22
    global z23
    global z24
    global z25
    global z26
    global z27
    global z28
    global z29
    global z30
    global z31
    global z32
    global z33
    global z34
    global z35
    global z36
    global z37
    global z38
    global z39
    global z40
    global z41
    global z42
    global z43
    global z44
    global z45
    global z46
    global z47
    global z48
    global z49
    global z50
    global z51
    global z52
    global z53
    global z54
    global z55
    global z56
    global z57
    global z58
    global z59
    global z60
    global z61
    global z62
    global z63
    c0 = -2
    c4 = -14
    c5 = -15
    c6 = -16
    c7 = -17
    c12 = -22
    c13 = -23
    c14 = -24
    c15 = -25
    c21 = -31
    c22 = -32
    c23 = -33
    c29 = -39
    c30 = -40
    c31 = -41
    c37 = -47
    c38 = -48
    c39 = -49
    c45 = -55
    c46 = -56
    c47 = -57
    c53 = -63
    c54 = -64
    c55 = -65
    c61 = -71
    c62 = -72
    c63 = -73
    z0 = -1
    z1 = 2
    z2 = 5
    z3 = 5
    z4 = 99
    z5 = 99
    z6 = 99
    z7 = 99
    z8 = 2
    z9 = 4
    z10 = 5
    z11 = 4
    z12 = 99
    z13 = 99
    z14 = 99
    z15 = 99
    z16 = 5
    z17 = 4
    z18 = 5
    z19 = 4
    z20 = 5
    z21 = 99
    z22 = 99
    z23 = 99
    z24 = 5
    z25 = 4
    z26 = 5
    z27 = 4
    z28 = 5
    z29 = 99
    z30 = 99
    z31 = 99
    z32 = 5
    z33 = 4
    z34 = 5
    z35 = 4
    z36 = 5
    z37 = 99
    z38 = 99
    z39 = 99
    z40 = 5
    z41 = 4
    z42 = 5
    z43 = 4
    z44 = 5
    z45 = 99
    z46 = 99
    z47 = 99
    z48 = 5
    z49 = 4
    z50 = 5
    z51 = 4
    z52 = 5
    z53 = 99
    z54 = 99
    z55 = 99
    z56 = 5
    z57 = 4
    z58 = 4
    z59 = 4
    z60 = 5
    z61 = 99
    z62 = 99
    z63 = 99

def init_z_b2_h6():
    global c0
    global c4
    global c5
    global c6
    global c7
    global c12
    global c13
    global c14
    global c15
    global c21
    global c22
    global c23
    global c29
    global c30
    global c31
    global c37
    global c38
    global c39
    global c45
    global c46
    global c47
    global c53
    global c54
    global c55
    global c61
    global c62
    global c63
    global z0
    global z1
    global z2
    global z3
    global z4
    global z5
    global z6
    global z7
    global z8
    global z9
    global z10
    global z11
    global z12
    global z13
    global z14
    global z15
    global z16
    global z17
    global z18
    global z19
    global z20
    global z21
    global z22
    global z23
    global z24
    global z25
    global z26
    global z27
    global z28
    global z29
    global z30
    global z31
    global z32
    global z33
    global z34
    global z35
    global z36
    global z37
    global z38
    global z39
    global z40
    global z41
    global z42
    global z43
    global z44
    global z45
    global z46
    global z47
    global z48
    global z49
    global z50
    global z51
    global z52
    global z53
    global z54
    global z55
    global z56
    global z57
    global z58
    global z59
    global z60
    global z61
    global z62
    global z63
    c0 = -2
    c4 = -14
    c5 = -15
    c6 = -16
    c7 = -17
    c12 = -22
    c13 = -23
    c14 = -24
    c15 = -25
    c21 = -31
    c22 = -32
    c23 = -33
    c29 = -39
    c30 = -40
    c31 = -41
    c37 = -47
    c38 = -48
    c39 = -49
    c45 = -55
    c46 = -56
    c47 = -57
    c53 = -63
    c54 = -64
    c55 = -65
    c61 = -71
    c62 = -72
    c63 = -73
    z0 = 0
    z1 = 3
    z2 = 6
    z3 = 6
    z4 = 99
    z5 = 99
    z6 = 99
    z7 = 99
    z8 = 3
    z9 = 5
    z10 = 6
    z11 = 5
    z12 = 99
    z13 = 99
    z14 = 99
    z15 = 99
    z16 = 6
    z17 = 5
    z18 = 6
    z19 = 5
    z20 = 6
    z21 = 99
    z22 = 99
    z23 = 99
    z24 = 6
    z25 = 5
    z26 = 6
    z27 = 5
    z28 = 6
    z29 = 99
    z30 = 99
    z31 = 99
    z32 = 6
    z33 = 5
    z34 = 6
    z35 = 5
    z36 = 6
    z37 = 99
    z38 = 99
    z39 = 99
    z40 = 6
    z41 = 5
    z42 = 6
    z43 = 5
    z44 = 6
    z45 = 99
    z46 = 99
    z47 = 99
    z48 = 6
    z49 = 5
    z50 = 6
    z51 = 5
    z52 = 6
    z53 = 99
    z54 = 99
    z55 = 99
    z56 = 6
    z57 = 5
    z58 = 5
    z59 = 5
    z60 = 6
    z61 = 99
    z62 = 99
    z63 = 99

VIS_B1 = (0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0)

VIS_B2 = (0, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0)

ACT_B1 = (2, 3, 9, 10, 11, 17, 18, 19, 25, 26, 27, 33, 34, 35, 41, 42, 43, 49, 50, 51, 57, 58)

ACT_B2 = (2, 3, 4, 9, 10, 11, 12, 17, 18, 19, 20, 21, 25, 26, 27, 28, 29, 33, 34, 35, 36, 37, 41, 42, 43, 44, 45, 49, 50, 51, 52, 53, 57, 58, 59, 60, 61)

ADJ1 = (None, (9, 2, 57, 8), (10, 3, 58, 1), (11, 4, 59, 2), (12, 5, 60, 3), (13, 6, 61, 4), (14, 7, 62, 5), (15, 8, 63, 6), (16, 1, 64, 7), (17, 10, 1, 16), (18, 11, 2, 9), (19, 12, 3, 10), (20, 13, 4, 11), (21, 14, 5, 12), (22, 15, 6, 13), (23, 16, 7, 14), (24, 9, 8, 15), (25, 18, 9, 24), (26, 19, 10, 17), (27, 20, 11, 18), (28, 21, 12, 19), (29, 22, 13, 20), (30, 23, 14, 21), (31, 24, 15, 22), (32, 17, 16, 23), (33, 26, 17, 32), (34, 27, 18, 25), (35, 28, 19, 26), (36, 29, 20, 27), (37, 30, 21, 28), (38, 31, 22, 29), (39, 32, 23, 30), (40, 25, 24, 31), (41, 34, 25, 40), (42, 35, 26, 33), (43, 36, 27, 34), (44, 37, 28, 35), (45, 38, 29, 36), (46, 39, 30, 37), (47, 40, 31, 38), (48, 33, 32, 39), (49, 42, 33, 48), (50, 43, 34, 41), (51, 44, 35, 42), (52, 45, 36, 43), (53, 46, 37, 44), (54, 47, 38, 45), (55, 48, 39, 46), (56, 41, 40, 47), (57, 50, 41, 56), (58, 51, 42, 49), (59, 52, 43, 50), (60, 53, 44, 51), (61, 54, 45, 52), (62, 55, 46, 53), (63, 56, 47, 54), (64, 49, 48, 55), (1, 58, 49, 64), (2, 59, 50, 57), (3, 60, 51, 58), (4, 61, 52, 59), (5, 62, 53, 60), (6, 63, 54, 61), (7, 64, 55, 62), (8, 57, 56, 63))

Q_0 = None

Q_1 = (Q_0, 0)

Q_2 = (Q_1, 0)

Q_3 = (Q_2, 0)

Q_4 = (Q_3, 0)

Q_5 = (Q_4, 0)

Q_6 = (Q_5, 0)

Q_7 = (Q_6, 0)

Q_8 = (Q_7, 0)

Q_9 = (Q_8, 0)

Q_10 = (Q_9, 0)

Q_11 = (Q_10, 0)

Q_12 = (Q_11, 0)

Q_13 = (Q_12, 0)

Q_14 = (Q_13, 0)

Q_15 = (Q_14, 0)

Q_16 = (Q_15, 0)

Q_17 = (Q_16, 0)

Q_18 = (Q_17, 0)

Q_19 = (Q_18, 0)

Q_20 = (Q_19, 0)

Q_21 = (Q_20, 0)

Q_22 = (Q_21, 0)

Q_23 = (Q_22, 0)

Q_24 = (Q_23, 0)

Q_25 = (Q_24, 0)

Q_26 = (Q_25, 0)

Q_27 = (Q_26, 0)

Q_28 = (Q_27, 0)

Q_29 = (Q_28, 0)

Q_30 = (Q_29, 0)

Q_31 = (Q_30, 0)

Q_32 = (Q_31, 0)

Q_33 = (Q_32, 0)

Q_34 = (Q_33, 0)

Q_35 = (Q_34, 0)

Q_36 = (Q_35, 0)

Q_37 = (Q_36, 0)

Q_38 = (Q_37, 0)

Q_39 = (Q_38, 0)

Q_40 = (Q_39, 0)

Q_41 = (Q_40, 0)

Q_42 = (Q_41, 0)

Q_43 = (Q_42, 0)

Q_44 = (Q_43, 0)

Q_45 = (Q_44, 0)

Q_46 = (Q_45, 0)

Q_47 = (Q_46, 0)

Q_48 = (Q_47, 0)

Q_49 = (Q_48, 0)

Q_50 = (Q_49, 0)

Q_51 = (Q_50, 0)

Q_52 = (Q_51, 0)

Q_53 = (Q_52, 0)

Q_54 = (Q_53, 0)

Q_55 = (Q_54, 0)

Q_56 = (Q_55, 0)

Q_57 = (Q_56, 0)

Q_58 = (Q_57, 0)

Q_59 = (Q_58, 0)

Q_60 = (Q_59, 0)

Q_61 = (Q_60, 0)

Q_62 = (Q_61, 0)

Q_63 = (Q_62, 0)

Q_64 = (Q_63, 0)

Q_65 = (Q_64, 0)

Q_66 = (Q_65, 0)

Q_67 = (Q_66, 0)

Q_68 = (Q_67, 0)

Q_69 = (Q_68, 0)

Q_70 = (Q_69, 0)

Q_71 = (Q_70, 0)

Q_72 = (Q_71, 0)

Q_73 = (Q_72, 0)

Q_74 = (Q_73, 0)

Q_75 = (Q_74, 0)

Q_76 = (Q_75, 0)

Q_77 = (Q_76, 0)

Q_78 = (Q_77, 0)

Q_79 = (Q_78, 0)

Q_80 = (Q_79, 0)

Q_81 = (Q_80, 0)

Q_82 = (Q_81, 0)

Q_83 = (Q_82, 0)

Q_84 = (Q_83, 0)

Q_85 = (Q_84, 0)

Q_86 = (Q_85, 0)

Q_87 = (Q_86, 0)

Q_88 = (Q_87, 0)

Q_89 = (Q_88, 0)

Q_90 = (Q_89, 0)

Q_91 = (Q_90, 0)

Q_92 = (Q_91, 0)

Q_93 = (Q_92, 0)

Q_94 = (Q_93, 0)

Q_95 = (Q_94, 0)

Q_96 = (Q_95, 0)

Q_97 = (Q_96, 0)

Q_98 = (Q_97, 0)

Q_99 = (Q_98, 0)

Q_100 = (Q_99, 0)

Q_101 = (Q_100, 0)

Q_102 = (Q_101, 0)

Q_103 = (Q_102, 0)

Q_104 = (Q_103, 0)

Q_105 = (Q_104, 0)

Q_106 = (Q_105, 0)

Q_107 = (Q_106, 0)

Q_108 = (Q_107, 0)

Q_109 = (Q_108, 0)

Q_110 = (Q_109, 0)

Q_111 = (Q_110, 0)

Q_112 = (Q_111, 0)

Q_113 = (Q_112, 0)

Q_114 = (Q_113, 0)

Q_115 = (Q_114, 0)

Q_116 = (Q_115, 0)

Q_117 = (Q_116, 0)

Q_118 = (Q_117, 0)

Q_119 = (Q_118, 0)

Q_120 = (Q_119, 0)

Q_121 = (Q_120, 0)

Q_122 = (Q_121, 0)

Q_123 = (Q_122, 0)

Q_124 = (Q_123, 0)

Q_125 = (Q_124, 0)

Q_126 = (Q_125, 0)

Q_127 = (Q_126, 0)

Q_128 = (Q_127, 0)

Q_129 = (Q_128, 0)

Q_130 = (Q_129, 0)

Q_131 = (Q_130, 0)

Q_132 = (Q_131, 0)

Q_133 = (Q_132, 0)

Q_134 = (Q_133, 0)

Q_TUP = (Q_0, Q_1, Q_2, Q_3, Q_4, Q_5, Q_6, Q_7, Q_8, Q_9, Q_10, Q_11, Q_12, Q_13, Q_14, Q_15, Q_16, Q_17, Q_18, Q_19, Q_20, Q_21, Q_22, Q_23, Q_24, Q_25, Q_26, Q_27, Q_28, Q_29, Q_30, Q_31, Q_32, Q_33, Q_34, Q_35, Q_36, Q_37, Q_38, Q_39, Q_40, Q_41, Q_42, Q_43, Q_44, Q_45, Q_46, Q_47, Q_48, Q_49, Q_50, Q_51, Q_52, Q_53, Q_54, Q_55, Q_56, Q_57, Q_58, Q_59, Q_60, Q_61, Q_62, Q_63, Q_64, Q_65, Q_66, Q_67, Q_68, Q_69, Q_70, Q_71, Q_72, Q_73, Q_74, Q_75, Q_76, Q_77, Q_78, Q_79, Q_80, Q_81, Q_82, Q_83, Q_84, Q_85, Q_86, Q_87, Q_88, Q_89, Q_90, Q_91, Q_92, Q_93, Q_94, Q_95, Q_96, Q_97, Q_98, Q_99, Q_100, Q_101, Q_102, Q_103, Q_104, Q_105, Q_106, Q_107, Q_108, Q_109, Q_110, Q_111, Q_112, Q_113, Q_114, Q_115, Q_116, Q_117, Q_118, Q_119, Q_120, Q_121, Q_122, Q_123, Q_124, Q_125, Q_126, Q_127, Q_128, Q_129, Q_130, Q_131, Q_132, Q_133, Q_134)

def rt_0_0():
    return

def rt_0_1():
    move(North)

def rt_0_2():
    move(North)
    move(North)

def rt_0_3():
    move(North)
    move(North)
    move(North)

def rt_0_4():
    move(North)
    move(North)
    move(North)
    move(North)

def rt_0_5():
    move(South)
    move(South)
    move(South)

def rt_0_6():
    move(South)
    move(South)

def rt_0_7():
    move(South)

def rt_1_0():
    move(East)

def rt_1_1():
    move(East)
    move(North)

def rt_1_2():
    move(East)
    move(North)
    move(North)

def rt_1_3():
    move(East)
    move(North)
    move(North)
    move(North)

def rt_1_4():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def rt_1_5():
    move(East)
    move(South)
    move(South)
    move(South)

def rt_1_6():
    move(East)
    move(South)
    move(South)

def rt_1_7():
    move(East)
    move(South)

def rt_2_0():
    move(East)
    move(East)

def rt_2_1():
    move(East)
    move(East)
    move(North)

def rt_2_2():
    move(East)
    move(East)
    move(North)
    move(North)

def rt_2_3():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)

def rt_2_4():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def rt_2_5():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)

def rt_2_6():
    move(East)
    move(East)
    move(South)
    move(South)

def rt_2_7():
    move(East)
    move(East)
    move(South)

def rt_3_0():
    move(East)
    move(East)
    move(East)

def rt_3_1():
    move(East)
    move(East)
    move(East)
    move(North)

def rt_3_2():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)

def rt_3_3():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)

def rt_3_4():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def rt_3_5():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)

def rt_3_6():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)

def rt_3_7():
    move(East)
    move(East)
    move(East)
    move(South)

def rt_4_0():
    move(East)
    move(East)
    move(East)
    move(East)

def rt_4_1():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)

def rt_4_2():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)

def rt_4_3():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)

def rt_4_4():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def rt_4_5():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)

def rt_4_6():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)

def rt_4_7():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)

def rt_5_0():
    move(West)
    move(West)
    move(West)

def rt_5_1():
    move(West)
    move(West)
    move(West)
    move(North)

def rt_5_2():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)

def rt_5_3():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)

def rt_5_4():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)

def rt_5_5():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)

def rt_5_6():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)

def rt_5_7():
    move(West)
    move(West)
    move(West)
    move(South)

def rt_6_0():
    move(West)
    move(West)

def rt_6_1():
    move(West)
    move(West)
    move(North)

def rt_6_2():
    move(West)
    move(West)
    move(North)
    move(North)

def rt_6_3():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)

def rt_6_4():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)

def rt_6_5():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)

def rt_6_6():
    move(West)
    move(West)
    move(South)
    move(South)

def rt_6_7():
    move(West)
    move(West)
    move(South)

def rt_7_0():
    move(West)

def rt_7_1():
    move(West)
    move(North)

def rt_7_2():
    move(West)
    move(North)
    move(North)

def rt_7_3():
    move(West)
    move(North)
    move(North)
    move(North)

def rt_7_4():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)

def rt_7_5():
    move(West)
    move(South)
    move(South)
    move(South)

def rt_7_6():
    move(West)
    move(South)
    move(South)

def rt_7_7():
    move(West)
    move(South)

MOVE_ROUTE = (
    None,
    (None, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7),
    (None, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7),
    (None, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7),
    (None, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7),
    (None, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7),
    (None, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7),
    (None, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7),
    (None, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7),
    (None, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6),
    (None, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6),
    (None, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6),
    (None, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6),
    (None, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6),
    (None, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6),
    (None, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6),
    (None, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6),
    (None, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5),
    (None, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5),
    (None, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5),
    (None, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5),
    (None, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5),
    (None, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5),
    (None, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5),
    (None, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5),
    (None, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4),
    (None, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4),
    (None, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4),
    (None, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4),
    (None, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4),
    (None, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4),
    (None, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4),
    (None, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4),
    (None, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3),
    (None, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3),
    (None, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3),
    (None, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3),
    (None, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3),
    (None, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3),
    (None, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3),
    (None, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3),
    (None, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2),
    (None, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2),
    (None, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2),
    (None, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2),
    (None, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2),
    (None, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2),
    (None, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2),
    (None, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2),
    (None, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1),
    (None, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1),
    (None, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1),
    (None, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1),
    (None, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1),
    (None, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1),
    (None, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1),
    (None, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1),
    (None, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0),
    (None, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0),
    (None, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0),
    (None, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0, rt_4_0),
    (None, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_1, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_2, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_3, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_4, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_5, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_6, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_7, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0, rt_3_0),
    (None, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_1, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_2, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_3, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_4, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_5, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_6, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_7, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0, rt_2_0),
    (None, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_1, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_2, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_3, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_4, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_5, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_6, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_7, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0, rt_1_0),
    (None, rt_1_1, rt_2_1, rt_3_1, rt_4_1, rt_5_1, rt_6_1, rt_7_1, rt_0_1, rt_1_2, rt_2_2, rt_3_2, rt_4_2, rt_5_2, rt_6_2, rt_7_2, rt_0_2, rt_1_3, rt_2_3, rt_3_3, rt_4_3, rt_5_3, rt_6_3, rt_7_3, rt_0_3, rt_1_4, rt_2_4, rt_3_4, rt_4_4, rt_5_4, rt_6_4, rt_7_4, rt_0_4, rt_1_5, rt_2_5, rt_3_5, rt_4_5, rt_5_5, rt_6_5, rt_7_5, rt_0_5, rt_1_6, rt_2_6, rt_3_6, rt_4_6, rt_5_6, rt_6_6, rt_7_6, rt_0_6, rt_1_7, rt_2_7, rt_3_7, rt_4_7, rt_5_7, rt_6_7, rt_7_7, rt_0_7, rt_1_0, rt_2_0, rt_3_0, rt_4_0, rt_5_0, rt_6_0, rt_7_0, rt_0_0),
)

DIST_M1 = (
    None,
    (0, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1),
    (0, 0, 0, 0, 1, 2, 3, 2, 1, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2),
    (0, 1, 0, 0, 0, 1, 2, 3, 2, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3),
    (0, 2, 1, 0, 0, 0, 1, 2, 3, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4),
    (0, 3, 2, 1, 0, 0, 0, 1, 2, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3),
    (0, 2, 3, 2, 1, 0, 0, 0, 1, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2),
    (0, 1, 2, 3, 2, 1, 0, 0, 0, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1),
    (0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0),
    (0, 0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2),
    (0, 1, 0, 1, 2, 3, 4, 3, 2, 0, 0, 0, 1, 2, 3, 2, 1, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3),
    (0, 2, 1, 0, 1, 2, 3, 4, 3, 1, 0, 0, 0, 1, 2, 3, 2, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4),
    (0, 3, 2, 1, 0, 1, 2, 3, 4, 2, 1, 0, 0, 0, 1, 2, 3, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5),
    (0, 4, 3, 2, 1, 0, 1, 2, 3, 3, 2, 1, 0, 0, 0, 1, 2, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4),
    (0, 3, 4, 3, 2, 1, 0, 1, 2, 2, 3, 2, 1, 0, 0, 0, 1, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3),
    (0, 2, 3, 4, 3, 2, 1, 0, 1, 1, 2, 3, 2, 1, 0, 0, 0, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2),
    (0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1),
    (0, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3),
    (0, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 0, 0, 0, 1, 2, 3, 2, 1, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4),
    (0, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 1, 0, 0, 0, 1, 2, 3, 2, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5),
    (0, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 2, 1, 0, 0, 0, 1, 2, 3, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6),
    (0, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 3, 2, 1, 0, 0, 0, 1, 2, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5),
    (0, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 2, 3, 2, 1, 0, 0, 0, 1, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4),
    (0, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 1, 2, 3, 2, 1, 0, 0, 0, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3),
    (0, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2),
    (0, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4),
    (0, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 0, 0, 0, 1, 2, 3, 2, 1, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5),
    (0, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 1, 0, 0, 0, 1, 2, 3, 2, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6),
    (0, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 2, 1, 0, 0, 0, 1, 2, 3, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7),
    (0, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 3, 2, 1, 0, 0, 0, 1, 2, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6),
    (0, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 2, 3, 2, 1, 0, 0, 0, 1, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5),
    (0, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 1, 2, 3, 2, 1, 0, 0, 0, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4),
    (0, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3),
    (0, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3),
    (0, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 0, 0, 0, 1, 2, 3, 2, 1, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4),
    (0, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 1, 0, 0, 0, 1, 2, 3, 2, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5),
    (0, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 2, 1, 0, 0, 0, 1, 2, 3, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6),
    (0, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 3, 2, 1, 0, 0, 0, 1, 2, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5),
    (0, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 2, 3, 2, 1, 0, 0, 0, 1, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4),
    (0, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 1, 2, 3, 2, 1, 0, 0, 0, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3),
    (0, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2),
    (0, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2),
    (0, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 0, 0, 0, 1, 2, 3, 2, 1, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3),
    (0, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 1, 0, 0, 0, 1, 2, 3, 2, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4),
    (0, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 2, 1, 0, 0, 0, 1, 2, 3, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5),
    (0, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 3, 2, 1, 0, 0, 0, 1, 2, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4),
    (0, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 2, 3, 2, 1, 0, 0, 0, 1, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3),
    (0, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 1, 2, 3, 2, 1, 0, 0, 0, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2),
    (0, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1),
    (0, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1),
    (0, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 0, 0, 0, 1, 2, 3, 2, 1, 1, 0, 1, 2, 3, 4, 3, 2),
    (0, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 1, 0, 0, 0, 1, 2, 3, 2, 2, 1, 0, 1, 2, 3, 4, 3),
    (0, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 2, 1, 0, 0, 0, 1, 2, 3, 3, 2, 1, 0, 1, 2, 3, 4),
    (0, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 3, 2, 1, 0, 0, 0, 1, 2, 4, 3, 2, 1, 0, 1, 2, 3),
    (0, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 2, 3, 2, 1, 0, 0, 0, 1, 3, 4, 3, 2, 1, 0, 1, 2),
    (0, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 1, 2, 3, 2, 1, 0, 0, 0, 2, 3, 4, 3, 2, 1, 0, 1),
    (0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0, 1, 2, 3, 4, 3, 2, 1, 0),
    (0, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0),
    (0, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 0, 0, 0, 1, 2, 3, 2, 1),
    (0, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 1, 0, 0, 0, 1, 2, 3, 2),
    (0, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 2, 1, 0, 0, 0, 1, 2, 3),
    (0, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 3, 2, 1, 0, 0, 0, 1, 2),
    (0, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 2, 3, 2, 1, 0, 0, 0, 1),
    (0, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 1, 2, 3, 2, 1, 0, 0, 0),
    (0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1, 0, 0),
)

N0 = (8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7)
N1 = (1, 2, 3, 4, 5, 6, 7, 0, 9, 10, 11, 12, 13, 14, 15, 8, 17, 18, 19, 20, 21, 22, 23, 16, 25, 26, 27, 28, 29, 30, 31, 24, 33, 34, 35, 36, 37, 38, 39, 32, 41, 42, 43, 44, 45, 46, 47, 40, 49, 50, 51, 52, 53, 54, 55, 48, 57, 58, 59, 60, 61, 62, 63, 56)
N2 = (56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55)
N3 = (7, 0, 1, 2, 3, 4, 5, 6, 15, 8, 9, 10, 11, 12, 13, 14, 23, 16, 17, 18, 19, 20, 21, 22, 31, 24, 25, 26, 27, 28, 29, 30, 39, 32, 33, 34, 35, 36, 37, 38, 47, 40, 41, 42, 43, 44, 45, 46, 55, 48, 49, 50, 51, 52, 53, 54, 63, 56, 57, 58, 59, 60, 61, 62)
def v_0():
    if c0 == c8:
        return z0 > z8
    return False
def v_1():
    if c0 == c1:
        return z0 > z1
    return False
def v_2():
    if c0 == c56:
        return z0 > z56
    return False
def v_3():
    if c0 == c7:
        return z0 > z7
    return False
def v_4():
    if c1 == c9:
        return z1 > z9
    return False
def v_5():
    if c1 == c2:
        return z1 > z2
    return False
def v_6():
    if c1 == c57:
        return z1 > z57
    return False
def v_7():
    if c1 == c0:
        return z1 > z0
    return False
def v_8():
    if c2 == c10:
        return z2 > z10
    return False
def v_9():
    if c2 == c3:
        return z2 > z3
    return False
def v_10():
    if c2 == c58:
        return z2 > z58
    return False
def v_11():
    if c2 == c1:
        return z2 > z1
    return False
def v_12():
    if c3 == c11:
        return z3 > z11
    return False
def v_13():
    if c3 == c4:
        return z3 > z4
    return False
def v_14():
    if c3 == c59:
        return z3 > z59
    return False
def v_15():
    if c3 == c2:
        return z3 > z2
    return False
def v_16():
    if c4 == c12:
        return z4 > z12
    return False
def v_17():
    if c4 == c5:
        return z4 > z5
    return False
def v_18():
    if c4 == c60:
        return z4 > z60
    return False
def v_19():
    if c4 == c3:
        return z4 > z3
    return False
def v_20():
    if c5 == c13:
        return z5 > z13
    return False
def v_21():
    if c5 == c6:
        return z5 > z6
    return False
def v_22():
    if c5 == c61:
        return z5 > z61
    return False
def v_23():
    if c5 == c4:
        return z5 > z4
    return False
def v_24():
    if c6 == c14:
        return z6 > z14
    return False
def v_25():
    if c6 == c7:
        return z6 > z7
    return False
def v_26():
    if c6 == c62:
        return z6 > z62
    return False
def v_27():
    if c6 == c5:
        return z6 > z5
    return False
def v_28():
    if c7 == c15:
        return z7 > z15
    return False
def v_29():
    if c7 == c0:
        return z7 > z0
    return False
def v_30():
    if c7 == c63:
        return z7 > z63
    return False
def v_31():
    if c7 == c6:
        return z7 > z6
    return False
def v_32():
    if c8 == c16:
        return z8 > z16
    return False
def v_33():
    if c8 == c9:
        return z8 > z9
    return False
def v_34():
    if c8 == c0:
        return z8 > z0
    return False
def v_35():
    if c8 == c15:
        return z8 > z15
    return False
def v_36():
    if c9 == c17:
        return z9 > z17
    return False
def v_37():
    if c9 == c10:
        return z9 > z10
    return False
def v_38():
    if c9 == c1:
        return z9 > z1
    return False
def v_39():
    if c9 == c8:
        return z9 > z8
    return False
def v_40():
    if c10 == c18:
        return z10 > z18
    return False
def v_41():
    if c10 == c11:
        return z10 > z11
    return False
def v_42():
    if c10 == c2:
        return z10 > z2
    return False
def v_43():
    if c10 == c9:
        return z10 > z9
    return False
def v_44():
    if c11 == c19:
        return z11 > z19
    return False
def v_45():
    if c11 == c12:
        return z11 > z12
    return False
def v_46():
    if c11 == c3:
        return z11 > z3
    return False
def v_47():
    if c11 == c10:
        return z11 > z10
    return False
def v_48():
    if c12 == c20:
        return z12 > z20
    return False
def v_49():
    if c12 == c13:
        return z12 > z13
    return False
def v_50():
    if c12 == c4:
        return z12 > z4
    return False
def v_51():
    if c12 == c11:
        return z12 > z11
    return False
def v_52():
    if c13 == c21:
        return z13 > z21
    return False
def v_53():
    if c13 == c14:
        return z13 > z14
    return False
def v_54():
    if c13 == c5:
        return z13 > z5
    return False
def v_55():
    if c13 == c12:
        return z13 > z12
    return False
def v_56():
    if c14 == c22:
        return z14 > z22
    return False
def v_57():
    if c14 == c15:
        return z14 > z15
    return False
def v_58():
    if c14 == c6:
        return z14 > z6
    return False
def v_59():
    if c14 == c13:
        return z14 > z13
    return False
def v_60():
    if c15 == c23:
        return z15 > z23
    return False
def v_61():
    if c15 == c8:
        return z15 > z8
    return False
def v_62():
    if c15 == c7:
        return z15 > z7
    return False
def v_63():
    if c15 == c14:
        return z15 > z14
    return False
def v_64():
    if c16 == c24:
        return z16 > z24
    return False
def v_65():
    if c16 == c17:
        return z16 > z17
    return False
def v_66():
    if c16 == c8:
        return z16 > z8
    return False
def v_67():
    if c16 == c23:
        return z16 > z23
    return False
def v_68():
    if c17 == c25:
        return z17 > z25
    return False
def v_69():
    if c17 == c18:
        return z17 > z18
    return False
def v_70():
    if c17 == c9:
        return z17 > z9
    return False
def v_71():
    if c17 == c16:
        return z17 > z16
    return False
def v_72():
    if c18 == c26:
        return z18 > z26
    return False
def v_73():
    if c18 == c19:
        return z18 > z19
    return False
def v_74():
    if c18 == c10:
        return z18 > z10
    return False
def v_75():
    if c18 == c17:
        return z18 > z17
    return False
def v_76():
    if c19 == c27:
        return z19 > z27
    return False
def v_77():
    if c19 == c20:
        return z19 > z20
    return False
def v_78():
    if c19 == c11:
        return z19 > z11
    return False
def v_79():
    if c19 == c18:
        return z19 > z18
    return False
def v_80():
    if c20 == c28:
        return z20 > z28
    return False
def v_81():
    if c20 == c21:
        return z20 > z21
    return False
def v_82():
    if c20 == c12:
        return z20 > z12
    return False
def v_83():
    if c20 == c19:
        return z20 > z19
    return False
def v_84():
    if c21 == c29:
        return z21 > z29
    return False
def v_85():
    if c21 == c22:
        return z21 > z22
    return False
def v_86():
    if c21 == c13:
        return z21 > z13
    return False
def v_87():
    if c21 == c20:
        return z21 > z20
    return False
def v_88():
    if c22 == c30:
        return z22 > z30
    return False
def v_89():
    if c22 == c23:
        return z22 > z23
    return False
def v_90():
    if c22 == c14:
        return z22 > z14
    return False
def v_91():
    if c22 == c21:
        return z22 > z21
    return False
def v_92():
    if c23 == c31:
        return z23 > z31
    return False
def v_93():
    if c23 == c16:
        return z23 > z16
    return False
def v_94():
    if c23 == c15:
        return z23 > z15
    return False
def v_95():
    if c23 == c22:
        return z23 > z22
    return False
def v_96():
    if c24 == c32:
        return z24 > z32
    return False
def v_97():
    if c24 == c25:
        return z24 > z25
    return False
def v_98():
    if c24 == c16:
        return z24 > z16
    return False
def v_99():
    if c24 == c31:
        return z24 > z31
    return False
def v_100():
    if c25 == c33:
        return z25 > z33
    return False
def v_101():
    if c25 == c26:
        return z25 > z26
    return False
def v_102():
    if c25 == c17:
        return z25 > z17
    return False
def v_103():
    if c25 == c24:
        return z25 > z24
    return False
def v_104():
    if c26 == c34:
        return z26 > z34
    return False
def v_105():
    if c26 == c27:
        return z26 > z27
    return False
def v_106():
    if c26 == c18:
        return z26 > z18
    return False
def v_107():
    if c26 == c25:
        return z26 > z25
    return False
def v_108():
    if c27 == c35:
        return z27 > z35
    return False
def v_109():
    if c27 == c28:
        return z27 > z28
    return False
def v_110():
    if c27 == c19:
        return z27 > z19
    return False
def v_111():
    if c27 == c26:
        return z27 > z26
    return False
def v_112():
    if c28 == c36:
        return z28 > z36
    return False
def v_113():
    if c28 == c29:
        return z28 > z29
    return False
def v_114():
    if c28 == c20:
        return z28 > z20
    return False
def v_115():
    if c28 == c27:
        return z28 > z27
    return False
def v_116():
    if c29 == c37:
        return z29 > z37
    return False
def v_117():
    if c29 == c30:
        return z29 > z30
    return False
def v_118():
    if c29 == c21:
        return z29 > z21
    return False
def v_119():
    if c29 == c28:
        return z29 > z28
    return False
def v_120():
    if c30 == c38:
        return z30 > z38
    return False
def v_121():
    if c30 == c31:
        return z30 > z31
    return False
def v_122():
    if c30 == c22:
        return z30 > z22
    return False
def v_123():
    if c30 == c29:
        return z30 > z29
    return False
def v_124():
    if c31 == c39:
        return z31 > z39
    return False
def v_125():
    if c31 == c24:
        return z31 > z24
    return False
def v_126():
    if c31 == c23:
        return z31 > z23
    return False
def v_127():
    if c31 == c30:
        return z31 > z30
    return False
def v_128():
    if c32 == c40:
        return z32 > z40
    return False
def v_129():
    if c32 == c33:
        return z32 > z33
    return False
def v_130():
    if c32 == c24:
        return z32 > z24
    return False
def v_131():
    if c32 == c39:
        return z32 > z39
    return False
def v_132():
    if c33 == c41:
        return z33 > z41
    return False
def v_133():
    if c33 == c34:
        return z33 > z34
    return False
def v_134():
    if c33 == c25:
        return z33 > z25
    return False
def v_135():
    if c33 == c32:
        return z33 > z32
    return False
def v_136():
    if c34 == c42:
        return z34 > z42
    return False
def v_137():
    if c34 == c35:
        return z34 > z35
    return False
def v_138():
    if c34 == c26:
        return z34 > z26
    return False
def v_139():
    if c34 == c33:
        return z34 > z33
    return False
def v_140():
    if c35 == c43:
        return z35 > z43
    return False
def v_141():
    if c35 == c36:
        return z35 > z36
    return False
def v_142():
    if c35 == c27:
        return z35 > z27
    return False
def v_143():
    if c35 == c34:
        return z35 > z34
    return False
def v_144():
    if c36 == c44:
        return z36 > z44
    return False
def v_145():
    if c36 == c37:
        return z36 > z37
    return False
def v_146():
    if c36 == c28:
        return z36 > z28
    return False
def v_147():
    if c36 == c35:
        return z36 > z35
    return False
def v_148():
    if c37 == c45:
        return z37 > z45
    return False
def v_149():
    if c37 == c38:
        return z37 > z38
    return False
def v_150():
    if c37 == c29:
        return z37 > z29
    return False
def v_151():
    if c37 == c36:
        return z37 > z36
    return False
def v_152():
    if c38 == c46:
        return z38 > z46
    return False
def v_153():
    if c38 == c39:
        return z38 > z39
    return False
def v_154():
    if c38 == c30:
        return z38 > z30
    return False
def v_155():
    if c38 == c37:
        return z38 > z37
    return False
def v_156():
    if c39 == c47:
        return z39 > z47
    return False
def v_157():
    if c39 == c32:
        return z39 > z32
    return False
def v_158():
    if c39 == c31:
        return z39 > z31
    return False
def v_159():
    if c39 == c38:
        return z39 > z38
    return False
def v_160():
    if c40 == c48:
        return z40 > z48
    return False
def v_161():
    if c40 == c41:
        return z40 > z41
    return False
def v_162():
    if c40 == c32:
        return z40 > z32
    return False
def v_163():
    if c40 == c47:
        return z40 > z47
    return False
def v_164():
    if c41 == c49:
        return z41 > z49
    return False
def v_165():
    if c41 == c42:
        return z41 > z42
    return False
def v_166():
    if c41 == c33:
        return z41 > z33
    return False
def v_167():
    if c41 == c40:
        return z41 > z40
    return False
def v_168():
    if c42 == c50:
        return z42 > z50
    return False
def v_169():
    if c42 == c43:
        return z42 > z43
    return False
def v_170():
    if c42 == c34:
        return z42 > z34
    return False
def v_171():
    if c42 == c41:
        return z42 > z41
    return False
def v_172():
    if c43 == c51:
        return z43 > z51
    return False
def v_173():
    if c43 == c44:
        return z43 > z44
    return False
def v_174():
    if c43 == c35:
        return z43 > z35
    return False
def v_175():
    if c43 == c42:
        return z43 > z42
    return False
def v_176():
    if c44 == c52:
        return z44 > z52
    return False
def v_177():
    if c44 == c45:
        return z44 > z45
    return False
def v_178():
    if c44 == c36:
        return z44 > z36
    return False
def v_179():
    if c44 == c43:
        return z44 > z43
    return False
def v_180():
    if c45 == c53:
        return z45 > z53
    return False
def v_181():
    if c45 == c46:
        return z45 > z46
    return False
def v_182():
    if c45 == c37:
        return z45 > z37
    return False
def v_183():
    if c45 == c44:
        return z45 > z44
    return False
def v_184():
    if c46 == c54:
        return z46 > z54
    return False
def v_185():
    if c46 == c47:
        return z46 > z47
    return False
def v_186():
    if c46 == c38:
        return z46 > z38
    return False
def v_187():
    if c46 == c45:
        return z46 > z45
    return False
def v_188():
    if c47 == c55:
        return z47 > z55
    return False
def v_189():
    if c47 == c40:
        return z47 > z40
    return False
def v_190():
    if c47 == c39:
        return z47 > z39
    return False
def v_191():
    if c47 == c46:
        return z47 > z46
    return False
def v_192():
    if c48 == c56:
        return z48 > z56
    return False
def v_193():
    if c48 == c49:
        return z48 > z49
    return False
def v_194():
    if c48 == c40:
        return z48 > z40
    return False
def v_195():
    if c48 == c55:
        return z48 > z55
    return False
def v_196():
    if c49 == c57:
        return z49 > z57
    return False
def v_197():
    if c49 == c50:
        return z49 > z50
    return False
def v_198():
    if c49 == c41:
        return z49 > z41
    return False
def v_199():
    if c49 == c48:
        return z49 > z48
    return False
def v_200():
    if c50 == c58:
        return z50 > z58
    return False
def v_201():
    if c50 == c51:
        return z50 > z51
    return False
def v_202():
    if c50 == c42:
        return z50 > z42
    return False
def v_203():
    if c50 == c49:
        return z50 > z49
    return False
def v_204():
    if c51 == c59:
        return z51 > z59
    return False
def v_205():
    if c51 == c52:
        return z51 > z52
    return False
def v_206():
    if c51 == c43:
        return z51 > z43
    return False
def v_207():
    if c51 == c50:
        return z51 > z50
    return False
def v_208():
    if c52 == c60:
        return z52 > z60
    return False
def v_209():
    if c52 == c53:
        return z52 > z53
    return False
def v_210():
    if c52 == c44:
        return z52 > z44
    return False
def v_211():
    if c52 == c51:
        return z52 > z51
    return False
def v_212():
    if c53 == c61:
        return z53 > z61
    return False
def v_213():
    if c53 == c54:
        return z53 > z54
    return False
def v_214():
    if c53 == c45:
        return z53 > z45
    return False
def v_215():
    if c53 == c52:
        return z53 > z52
    return False
def v_216():
    if c54 == c62:
        return z54 > z62
    return False
def v_217():
    if c54 == c55:
        return z54 > z55
    return False
def v_218():
    if c54 == c46:
        return z54 > z46
    return False
def v_219():
    if c54 == c53:
        return z54 > z53
    return False
def v_220():
    if c55 == c63:
        return z55 > z63
    return False
def v_221():
    if c55 == c48:
        return z55 > z48
    return False
def v_222():
    if c55 == c47:
        return z55 > z47
    return False
def v_223():
    if c55 == c54:
        return z55 > z54
    return False
def v_224():
    if c56 == c0:
        return z56 > z0
    return False
def v_225():
    if c56 == c57:
        return z56 > z57
    return False
def v_226():
    if c56 == c48:
        return z56 > z48
    return False
def v_227():
    if c56 == c63:
        return z56 > z63
    return False
def v_228():
    if c57 == c1:
        return z57 > z1
    return False
def v_229():
    if c57 == c58:
        return z57 > z58
    return False
def v_230():
    if c57 == c49:
        return z57 > z49
    return False
def v_231():
    if c57 == c56:
        return z57 > z56
    return False
def v_232():
    if c58 == c2:
        return z58 > z2
    return False
def v_233():
    if c58 == c59:
        return z58 > z59
    return False
def v_234():
    if c58 == c50:
        return z58 > z50
    return False
def v_235():
    if c58 == c57:
        return z58 > z57
    return False
def v_236():
    if c59 == c3:
        return z59 > z3
    return False
def v_237():
    if c59 == c60:
        return z59 > z60
    return False
def v_238():
    if c59 == c51:
        return z59 > z51
    return False
def v_239():
    if c59 == c58:
        return z59 > z58
    return False
def v_240():
    if c60 == c4:
        return z60 > z4
    return False
def v_241():
    if c60 == c61:
        return z60 > z61
    return False
def v_242():
    if c60 == c52:
        return z60 > z52
    return False
def v_243():
    if c60 == c59:
        return z60 > z59
    return False
def v_244():
    if c61 == c5:
        return z61 > z5
    return False
def v_245():
    if c61 == c62:
        return z61 > z62
    return False
def v_246():
    if c61 == c53:
        return z61 > z53
    return False
def v_247():
    if c61 == c60:
        return z61 > z60
    return False
def v_248():
    if c62 == c6:
        return z62 > z6
    return False
def v_249():
    if c62 == c63:
        return z62 > z63
    return False
def v_250():
    if c62 == c54:
        return z62 > z54
    return False
def v_251():
    if c62 == c61:
        return z62 > z61
    return False
def v_252():
    if c63 == c7:
        return z63 > z7
    return False
def v_253():
    if c63 == c56:
        return z63 > z56
    return False
def v_254():
    if c63 == c55:
        return z63 > z55
    return False
def v_255():
    if c63 == c62:
        return z63 > z62
    return False
def ae_0(ready):
    if c8 == c0:
        if z0 > z8:
            ready.append(E_0)
        elif z8 > z0:
            ready.append(E_34)
    if c1 == c0:
        if z0 > z1:
            ready.append(E_1)
        elif z1 > z0:
            ready.append(E_7)
    if c56 == c0:
        if z0 > z56:
            ready.append(E_2)
        elif z56 > z0:
            ready.append(E_224)
    if c7 == c0:
        if z0 > z7:
            ready.append(E_3)
        elif z7 > z0:
            ready.append(E_29)
def dae_0(d, ready):
    global c0
    global z0
    z0 -= 1
    if z0:
        c0 = measure(d)
        ae_0(ready)
    else:
        c0 = -1
def dcur_0():
    global c0
    global z0
    oc = c0
    z0 -= 1
    if z0:
        c0 = measure()
    else:
        c0 = -1
    return oc
def dcur_ae_0(ready):
    global c0
    global z0
    z0 -= 1
    if z0:
        c0 = measure()
        ae_0(ready)
    else:
        c0 = -1
def inc_ae_0(col, ready):
    global c0
    global z0
    z0 += 1
    c0 = col
    ae_0(ready)
def gc_0():
    return c0
def ae_1(ready):
    if c9 == c1:
        if z1 > z9:
            ready.append(E_4)
        elif z9 > z1:
            ready.append(E_38)
    if c2 == c1:
        if z1 > z2:
            ready.append(E_5)
        elif z2 > z1:
            ready.append(E_11)
    if c57 == c1:
        if z1 > z57:
            ready.append(E_6)
        elif z57 > z1:
            ready.append(E_228)
    if c0 == c1:
        if z1 > z0:
            ready.append(E_7)
        elif z0 > z1:
            ready.append(E_1)
def dae_1(d, ready):
    global c1
    global z1
    z1 -= 1
    if z1:
        c1 = measure(d)
        ae_1(ready)
    else:
        c1 = -1
def dcur_1():
    global c1
    global z1
    oc = c1
    z1 -= 1
    if z1:
        c1 = measure()
    else:
        c1 = -1
    return oc
def dcur_ae_1(ready):
    global c1
    global z1
    z1 -= 1
    if z1:
        c1 = measure()
        ae_1(ready)
    else:
        c1 = -1
def inc_ae_1(col, ready):
    global c1
    global z1
    z1 += 1
    c1 = col
    ae_1(ready)
def gc_1():
    return c1
def ae_2(ready):
    if c10 == c2:
        if z2 > z10:
            ready.append(E_8)
        elif z10 > z2:
            ready.append(E_42)
    if c3 == c2:
        if z2 > z3:
            ready.append(E_9)
        elif z3 > z2:
            ready.append(E_15)
    if c58 == c2:
        if z2 > z58:
            ready.append(E_10)
        elif z58 > z2:
            ready.append(E_232)
    if c1 == c2:
        if z2 > z1:
            ready.append(E_11)
        elif z1 > z2:
            ready.append(E_5)
def dae_2(d, ready):
    global c2
    global z2
    z2 -= 1
    if z2:
        c2 = measure(d)
        ae_2(ready)
    else:
        c2 = -1
def dcur_2():
    global c2
    global z2
    oc = c2
    z2 -= 1
    if z2:
        c2 = measure()
    else:
        c2 = -1
    return oc
def dcur_ae_2(ready):
    global c2
    global z2
    z2 -= 1
    if z2:
        c2 = measure()
        ae_2(ready)
    else:
        c2 = -1
def inc_ae_2(col, ready):
    global c2
    global z2
    z2 += 1
    c2 = col
    ae_2(ready)
def gc_2():
    return c2
def ae_3(ready):
    if c11 == c3:
        if z3 > z11:
            ready.append(E_12)
        elif z11 > z3:
            ready.append(E_46)
    if c4 == c3:
        if z3 > z4:
            ready.append(E_13)
        elif z4 > z3:
            ready.append(E_19)
    if c59 == c3:
        if z3 > z59:
            ready.append(E_14)
        elif z59 > z3:
            ready.append(E_236)
    if c2 == c3:
        if z3 > z2:
            ready.append(E_15)
        elif z2 > z3:
            ready.append(E_9)
def dae_3(d, ready):
    global c3
    global z3
    z3 -= 1
    if z3:
        c3 = measure(d)
        ae_3(ready)
    else:
        c3 = -1
def dcur_3():
    global c3
    global z3
    oc = c3
    z3 -= 1
    if z3:
        c3 = measure()
    else:
        c3 = -1
    return oc
def dcur_ae_3(ready):
    global c3
    global z3
    z3 -= 1
    if z3:
        c3 = measure()
        ae_3(ready)
    else:
        c3 = -1
def inc_ae_3(col, ready):
    global c3
    global z3
    z3 += 1
    c3 = col
    ae_3(ready)
def gc_3():
    return c3
def ae_4(ready):
    if c12 == c4:
        if z4 > z12:
            ready.append(E_16)
        elif z12 > z4:
            ready.append(E_50)
    if c5 == c4:
        if z4 > z5:
            ready.append(E_17)
        elif z5 > z4:
            ready.append(E_23)
    if c60 == c4:
        if z4 > z60:
            ready.append(E_18)
        elif z60 > z4:
            ready.append(E_240)
    if c3 == c4:
        if z4 > z3:
            ready.append(E_19)
        elif z3 > z4:
            ready.append(E_13)
def dae_4(d, ready):
    global c4
    global z4
    z4 -= 1
    if z4:
        c4 = measure(d)
        ae_4(ready)
    else:
        c4 = -1
def dcur_4():
    global c4
    global z4
    oc = c4
    z4 -= 1
    if z4:
        c4 = measure()
    else:
        c4 = -1
    return oc
def dcur_ae_4(ready):
    global c4
    global z4
    z4 -= 1
    if z4:
        c4 = measure()
        ae_4(ready)
    else:
        c4 = -1
def inc_ae_4(col, ready):
    global c4
    global z4
    z4 += 1
    c4 = col
    ae_4(ready)
def gc_4():
    return c4
def ae_5(ready):
    if c13 == c5:
        if z5 > z13:
            ready.append(E_20)
        elif z13 > z5:
            ready.append(E_54)
    if c6 == c5:
        if z5 > z6:
            ready.append(E_21)
        elif z6 > z5:
            ready.append(E_27)
    if c61 == c5:
        if z5 > z61:
            ready.append(E_22)
        elif z61 > z5:
            ready.append(E_244)
    if c4 == c5:
        if z5 > z4:
            ready.append(E_23)
        elif z4 > z5:
            ready.append(E_17)
def dae_5(d, ready):
    global c5
    global z5
    z5 -= 1
    if z5:
        c5 = measure(d)
        ae_5(ready)
    else:
        c5 = -1
def dcur_5():
    global c5
    global z5
    oc = c5
    z5 -= 1
    if z5:
        c5 = measure()
    else:
        c5 = -1
    return oc
def dcur_ae_5(ready):
    global c5
    global z5
    z5 -= 1
    if z5:
        c5 = measure()
        ae_5(ready)
    else:
        c5 = -1
def inc_ae_5(col, ready):
    global c5
    global z5
    z5 += 1
    c5 = col
    ae_5(ready)
def gc_5():
    return c5
def ae_6(ready):
    if c14 == c6:
        if z6 > z14:
            ready.append(E_24)
        elif z14 > z6:
            ready.append(E_58)
    if c7 == c6:
        if z6 > z7:
            ready.append(E_25)
        elif z7 > z6:
            ready.append(E_31)
    if c62 == c6:
        if z6 > z62:
            ready.append(E_26)
        elif z62 > z6:
            ready.append(E_248)
    if c5 == c6:
        if z6 > z5:
            ready.append(E_27)
        elif z5 > z6:
            ready.append(E_21)
def dae_6(d, ready):
    global c6
    global z6
    z6 -= 1
    if z6:
        c6 = measure(d)
        ae_6(ready)
    else:
        c6 = -1
def dcur_6():
    global c6
    global z6
    oc = c6
    z6 -= 1
    if z6:
        c6 = measure()
    else:
        c6 = -1
    return oc
def dcur_ae_6(ready):
    global c6
    global z6
    z6 -= 1
    if z6:
        c6 = measure()
        ae_6(ready)
    else:
        c6 = -1
def inc_ae_6(col, ready):
    global c6
    global z6
    z6 += 1
    c6 = col
    ae_6(ready)
def gc_6():
    return c6
def ae_7(ready):
    if c15 == c7:
        if z7 > z15:
            ready.append(E_28)
        elif z15 > z7:
            ready.append(E_62)
    if c0 == c7:
        if z7 > z0:
            ready.append(E_29)
        elif z0 > z7:
            ready.append(E_3)
    if c63 == c7:
        if z7 > z63:
            ready.append(E_30)
        elif z63 > z7:
            ready.append(E_252)
    if c6 == c7:
        if z7 > z6:
            ready.append(E_31)
        elif z6 > z7:
            ready.append(E_25)
def dae_7(d, ready):
    global c7
    global z7
    z7 -= 1
    if z7:
        c7 = measure(d)
        ae_7(ready)
    else:
        c7 = -1
def dcur_7():
    global c7
    global z7
    oc = c7
    z7 -= 1
    if z7:
        c7 = measure()
    else:
        c7 = -1
    return oc
def dcur_ae_7(ready):
    global c7
    global z7
    z7 -= 1
    if z7:
        c7 = measure()
        ae_7(ready)
    else:
        c7 = -1
def inc_ae_7(col, ready):
    global c7
    global z7
    z7 += 1
    c7 = col
    ae_7(ready)
def gc_7():
    return c7
def ae_8(ready):
    if c16 == c8:
        if z8 > z16:
            ready.append(E_32)
        elif z16 > z8:
            ready.append(E_66)
    if c9 == c8:
        if z8 > z9:
            ready.append(E_33)
        elif z9 > z8:
            ready.append(E_39)
    if c0 == c8:
        if z8 > z0:
            ready.append(E_34)
        elif z0 > z8:
            ready.append(E_0)
    if c15 == c8:
        if z8 > z15:
            ready.append(E_35)
        elif z15 > z8:
            ready.append(E_61)
def dae_8(d, ready):
    global c8
    global z8
    z8 -= 1
    if z8:
        c8 = measure(d)
        ae_8(ready)
    else:
        c8 = -1
def dcur_8():
    global c8
    global z8
    oc = c8
    z8 -= 1
    if z8:
        c8 = measure()
    else:
        c8 = -1
    return oc
def dcur_ae_8(ready):
    global c8
    global z8
    z8 -= 1
    if z8:
        c8 = measure()
        ae_8(ready)
    else:
        c8 = -1
def inc_ae_8(col, ready):
    global c8
    global z8
    z8 += 1
    c8 = col
    ae_8(ready)
def gc_8():
    return c8
def ae_9(ready):
    if c17 == c9:
        if z9 > z17:
            ready.append(E_36)
        elif z17 > z9:
            ready.append(E_70)
    if c10 == c9:
        if z9 > z10:
            ready.append(E_37)
        elif z10 > z9:
            ready.append(E_43)
    if c1 == c9:
        if z9 > z1:
            ready.append(E_38)
        elif z1 > z9:
            ready.append(E_4)
    if c8 == c9:
        if z9 > z8:
            ready.append(E_39)
        elif z8 > z9:
            ready.append(E_33)
def dae_9(d, ready):
    global c9
    global z9
    z9 -= 1
    if z9:
        c9 = measure(d)
        ae_9(ready)
    else:
        c9 = -1
def dcur_9():
    global c9
    global z9
    oc = c9
    z9 -= 1
    if z9:
        c9 = measure()
    else:
        c9 = -1
    return oc
def dcur_ae_9(ready):
    global c9
    global z9
    z9 -= 1
    if z9:
        c9 = measure()
        ae_9(ready)
    else:
        c9 = -1
def inc_ae_9(col, ready):
    global c9
    global z9
    z9 += 1
    c9 = col
    ae_9(ready)
def gc_9():
    return c9
def ae_10(ready):
    if c18 == c10:
        if z10 > z18:
            ready.append(E_40)
        elif z18 > z10:
            ready.append(E_74)
    if c11 == c10:
        if z10 > z11:
            ready.append(E_41)
        elif z11 > z10:
            ready.append(E_47)
    if c2 == c10:
        if z10 > z2:
            ready.append(E_42)
        elif z2 > z10:
            ready.append(E_8)
    if c9 == c10:
        if z10 > z9:
            ready.append(E_43)
        elif z9 > z10:
            ready.append(E_37)
def dae_10(d, ready):
    global c10
    global z10
    z10 -= 1
    if z10:
        c10 = measure(d)
        ae_10(ready)
    else:
        c10 = -1
def dcur_10():
    global c10
    global z10
    oc = c10
    z10 -= 1
    if z10:
        c10 = measure()
    else:
        c10 = -1
    return oc
def dcur_ae_10(ready):
    global c10
    global z10
    z10 -= 1
    if z10:
        c10 = measure()
        ae_10(ready)
    else:
        c10 = -1
def inc_ae_10(col, ready):
    global c10
    global z10
    z10 += 1
    c10 = col
    ae_10(ready)
def gc_10():
    return c10
def ae_11(ready):
    if c19 == c11:
        if z11 > z19:
            ready.append(E_44)
        elif z19 > z11:
            ready.append(E_78)
    if c12 == c11:
        if z11 > z12:
            ready.append(E_45)
        elif z12 > z11:
            ready.append(E_51)
    if c3 == c11:
        if z11 > z3:
            ready.append(E_46)
        elif z3 > z11:
            ready.append(E_12)
    if c10 == c11:
        if z11 > z10:
            ready.append(E_47)
        elif z10 > z11:
            ready.append(E_41)
def dae_11(d, ready):
    global c11
    global z11
    z11 -= 1
    if z11:
        c11 = measure(d)
        ae_11(ready)
    else:
        c11 = -1
def dcur_11():
    global c11
    global z11
    oc = c11
    z11 -= 1
    if z11:
        c11 = measure()
    else:
        c11 = -1
    return oc
def dcur_ae_11(ready):
    global c11
    global z11
    z11 -= 1
    if z11:
        c11 = measure()
        ae_11(ready)
    else:
        c11 = -1
def inc_ae_11(col, ready):
    global c11
    global z11
    z11 += 1
    c11 = col
    ae_11(ready)
def gc_11():
    return c11
def ae_12(ready):
    if c20 == c12:
        if z12 > z20:
            ready.append(E_48)
        elif z20 > z12:
            ready.append(E_82)
    if c13 == c12:
        if z12 > z13:
            ready.append(E_49)
        elif z13 > z12:
            ready.append(E_55)
    if c4 == c12:
        if z12 > z4:
            ready.append(E_50)
        elif z4 > z12:
            ready.append(E_16)
    if c11 == c12:
        if z12 > z11:
            ready.append(E_51)
        elif z11 > z12:
            ready.append(E_45)
def dae_12(d, ready):
    global c12
    global z12
    z12 -= 1
    if z12:
        c12 = measure(d)
        ae_12(ready)
    else:
        c12 = -1
def dcur_12():
    global c12
    global z12
    oc = c12
    z12 -= 1
    if z12:
        c12 = measure()
    else:
        c12 = -1
    return oc
def dcur_ae_12(ready):
    global c12
    global z12
    z12 -= 1
    if z12:
        c12 = measure()
        ae_12(ready)
    else:
        c12 = -1
def inc_ae_12(col, ready):
    global c12
    global z12
    z12 += 1
    c12 = col
    ae_12(ready)
def gc_12():
    return c12
def ae_13(ready):
    if c21 == c13:
        if z13 > z21:
            ready.append(E_52)
        elif z21 > z13:
            ready.append(E_86)
    if c14 == c13:
        if z13 > z14:
            ready.append(E_53)
        elif z14 > z13:
            ready.append(E_59)
    if c5 == c13:
        if z13 > z5:
            ready.append(E_54)
        elif z5 > z13:
            ready.append(E_20)
    if c12 == c13:
        if z13 > z12:
            ready.append(E_55)
        elif z12 > z13:
            ready.append(E_49)
def dae_13(d, ready):
    global c13
    global z13
    z13 -= 1
    if z13:
        c13 = measure(d)
        ae_13(ready)
    else:
        c13 = -1
def dcur_13():
    global c13
    global z13
    oc = c13
    z13 -= 1
    if z13:
        c13 = measure()
    else:
        c13 = -1
    return oc
def dcur_ae_13(ready):
    global c13
    global z13
    z13 -= 1
    if z13:
        c13 = measure()
        ae_13(ready)
    else:
        c13 = -1
def inc_ae_13(col, ready):
    global c13
    global z13
    z13 += 1
    c13 = col
    ae_13(ready)
def gc_13():
    return c13
def ae_14(ready):
    if c22 == c14:
        if z14 > z22:
            ready.append(E_56)
        elif z22 > z14:
            ready.append(E_90)
    if c15 == c14:
        if z14 > z15:
            ready.append(E_57)
        elif z15 > z14:
            ready.append(E_63)
    if c6 == c14:
        if z14 > z6:
            ready.append(E_58)
        elif z6 > z14:
            ready.append(E_24)
    if c13 == c14:
        if z14 > z13:
            ready.append(E_59)
        elif z13 > z14:
            ready.append(E_53)
def dae_14(d, ready):
    global c14
    global z14
    z14 -= 1
    if z14:
        c14 = measure(d)
        ae_14(ready)
    else:
        c14 = -1
def dcur_14():
    global c14
    global z14
    oc = c14
    z14 -= 1
    if z14:
        c14 = measure()
    else:
        c14 = -1
    return oc
def dcur_ae_14(ready):
    global c14
    global z14
    z14 -= 1
    if z14:
        c14 = measure()
        ae_14(ready)
    else:
        c14 = -1
def inc_ae_14(col, ready):
    global c14
    global z14
    z14 += 1
    c14 = col
    ae_14(ready)
def gc_14():
    return c14
def ae_15(ready):
    if c23 == c15:
        if z15 > z23:
            ready.append(E_60)
        elif z23 > z15:
            ready.append(E_94)
    if c8 == c15:
        if z15 > z8:
            ready.append(E_61)
        elif z8 > z15:
            ready.append(E_35)
    if c7 == c15:
        if z15 > z7:
            ready.append(E_62)
        elif z7 > z15:
            ready.append(E_28)
    if c14 == c15:
        if z15 > z14:
            ready.append(E_63)
        elif z14 > z15:
            ready.append(E_57)
def dae_15(d, ready):
    global c15
    global z15
    z15 -= 1
    if z15:
        c15 = measure(d)
        ae_15(ready)
    else:
        c15 = -1
def dcur_15():
    global c15
    global z15
    oc = c15
    z15 -= 1
    if z15:
        c15 = measure()
    else:
        c15 = -1
    return oc
def dcur_ae_15(ready):
    global c15
    global z15
    z15 -= 1
    if z15:
        c15 = measure()
        ae_15(ready)
    else:
        c15 = -1
def inc_ae_15(col, ready):
    global c15
    global z15
    z15 += 1
    c15 = col
    ae_15(ready)
def gc_15():
    return c15
def ae_16(ready):
    if c24 == c16:
        if z16 > z24:
            ready.append(E_64)
        elif z24 > z16:
            ready.append(E_98)
    if c17 == c16:
        if z16 > z17:
            ready.append(E_65)
        elif z17 > z16:
            ready.append(E_71)
    if c8 == c16:
        if z16 > z8:
            ready.append(E_66)
        elif z8 > z16:
            ready.append(E_32)
    if c23 == c16:
        if z16 > z23:
            ready.append(E_67)
        elif z23 > z16:
            ready.append(E_93)
def dae_16(d, ready):
    global c16
    global z16
    z16 -= 1
    if z16:
        c16 = measure(d)
        ae_16(ready)
    else:
        c16 = -1
def dcur_16():
    global c16
    global z16
    oc = c16
    z16 -= 1
    if z16:
        c16 = measure()
    else:
        c16 = -1
    return oc
def dcur_ae_16(ready):
    global c16
    global z16
    z16 -= 1
    if z16:
        c16 = measure()
        ae_16(ready)
    else:
        c16 = -1
def inc_ae_16(col, ready):
    global c16
    global z16
    z16 += 1
    c16 = col
    ae_16(ready)
def gc_16():
    return c16
def ae_17(ready):
    if c25 == c17:
        if z17 > z25:
            ready.append(E_68)
        elif z25 > z17:
            ready.append(E_102)
    if c18 == c17:
        if z17 > z18:
            ready.append(E_69)
        elif z18 > z17:
            ready.append(E_75)
    if c9 == c17:
        if z17 > z9:
            ready.append(E_70)
        elif z9 > z17:
            ready.append(E_36)
    if c16 == c17:
        if z17 > z16:
            ready.append(E_71)
        elif z16 > z17:
            ready.append(E_65)
def dae_17(d, ready):
    global c17
    global z17
    z17 -= 1
    if z17:
        c17 = measure(d)
        ae_17(ready)
    else:
        c17 = -1
def dcur_17():
    global c17
    global z17
    oc = c17
    z17 -= 1
    if z17:
        c17 = measure()
    else:
        c17 = -1
    return oc
def dcur_ae_17(ready):
    global c17
    global z17
    z17 -= 1
    if z17:
        c17 = measure()
        ae_17(ready)
    else:
        c17 = -1
def inc_ae_17(col, ready):
    global c17
    global z17
    z17 += 1
    c17 = col
    ae_17(ready)
def gc_17():
    return c17
def ae_18(ready):
    if c26 == c18:
        if z18 > z26:
            ready.append(E_72)
        elif z26 > z18:
            ready.append(E_106)
    if c19 == c18:
        if z18 > z19:
            ready.append(E_73)
        elif z19 > z18:
            ready.append(E_79)
    if c10 == c18:
        if z18 > z10:
            ready.append(E_74)
        elif z10 > z18:
            ready.append(E_40)
    if c17 == c18:
        if z18 > z17:
            ready.append(E_75)
        elif z17 > z18:
            ready.append(E_69)
def dae_18(d, ready):
    global c18
    global z18
    z18 -= 1
    if z18:
        c18 = measure(d)
        ae_18(ready)
    else:
        c18 = -1
def dcur_18():
    global c18
    global z18
    oc = c18
    z18 -= 1
    if z18:
        c18 = measure()
    else:
        c18 = -1
    return oc
def dcur_ae_18(ready):
    global c18
    global z18
    z18 -= 1
    if z18:
        c18 = measure()
        ae_18(ready)
    else:
        c18 = -1
def inc_ae_18(col, ready):
    global c18
    global z18
    z18 += 1
    c18 = col
    ae_18(ready)
def gc_18():
    return c18
def ae_19(ready):
    if c27 == c19:
        if z19 > z27:
            ready.append(E_76)
        elif z27 > z19:
            ready.append(E_110)
    if c20 == c19:
        if z19 > z20:
            ready.append(E_77)
        elif z20 > z19:
            ready.append(E_83)
    if c11 == c19:
        if z19 > z11:
            ready.append(E_78)
        elif z11 > z19:
            ready.append(E_44)
    if c18 == c19:
        if z19 > z18:
            ready.append(E_79)
        elif z18 > z19:
            ready.append(E_73)
def dae_19(d, ready):
    global c19
    global z19
    z19 -= 1
    if z19:
        c19 = measure(d)
        ae_19(ready)
    else:
        c19 = -1
def dcur_19():
    global c19
    global z19
    oc = c19
    z19 -= 1
    if z19:
        c19 = measure()
    else:
        c19 = -1
    return oc
def dcur_ae_19(ready):
    global c19
    global z19
    z19 -= 1
    if z19:
        c19 = measure()
        ae_19(ready)
    else:
        c19 = -1
def inc_ae_19(col, ready):
    global c19
    global z19
    z19 += 1
    c19 = col
    ae_19(ready)
def gc_19():
    return c19
def ae_20(ready):
    if c28 == c20:
        if z20 > z28:
            ready.append(E_80)
        elif z28 > z20:
            ready.append(E_114)
    if c21 == c20:
        if z20 > z21:
            ready.append(E_81)
        elif z21 > z20:
            ready.append(E_87)
    if c12 == c20:
        if z20 > z12:
            ready.append(E_82)
        elif z12 > z20:
            ready.append(E_48)
    if c19 == c20:
        if z20 > z19:
            ready.append(E_83)
        elif z19 > z20:
            ready.append(E_77)
def dae_20(d, ready):
    global c20
    global z20
    z20 -= 1
    if z20:
        c20 = measure(d)
        ae_20(ready)
    else:
        c20 = -1
def dcur_20():
    global c20
    global z20
    oc = c20
    z20 -= 1
    if z20:
        c20 = measure()
    else:
        c20 = -1
    return oc
def dcur_ae_20(ready):
    global c20
    global z20
    z20 -= 1
    if z20:
        c20 = measure()
        ae_20(ready)
    else:
        c20 = -1
def inc_ae_20(col, ready):
    global c20
    global z20
    z20 += 1
    c20 = col
    ae_20(ready)
def gc_20():
    return c20
def ae_21(ready):
    if c29 == c21:
        if z21 > z29:
            ready.append(E_84)
        elif z29 > z21:
            ready.append(E_118)
    if c22 == c21:
        if z21 > z22:
            ready.append(E_85)
        elif z22 > z21:
            ready.append(E_91)
    if c13 == c21:
        if z21 > z13:
            ready.append(E_86)
        elif z13 > z21:
            ready.append(E_52)
    if c20 == c21:
        if z21 > z20:
            ready.append(E_87)
        elif z20 > z21:
            ready.append(E_81)
def dae_21(d, ready):
    global c21
    global z21
    z21 -= 1
    if z21:
        c21 = measure(d)
        ae_21(ready)
    else:
        c21 = -1
def dcur_21():
    global c21
    global z21
    oc = c21
    z21 -= 1
    if z21:
        c21 = measure()
    else:
        c21 = -1
    return oc
def dcur_ae_21(ready):
    global c21
    global z21
    z21 -= 1
    if z21:
        c21 = measure()
        ae_21(ready)
    else:
        c21 = -1
def inc_ae_21(col, ready):
    global c21
    global z21
    z21 += 1
    c21 = col
    ae_21(ready)
def gc_21():
    return c21
def ae_22(ready):
    if c30 == c22:
        if z22 > z30:
            ready.append(E_88)
        elif z30 > z22:
            ready.append(E_122)
    if c23 == c22:
        if z22 > z23:
            ready.append(E_89)
        elif z23 > z22:
            ready.append(E_95)
    if c14 == c22:
        if z22 > z14:
            ready.append(E_90)
        elif z14 > z22:
            ready.append(E_56)
    if c21 == c22:
        if z22 > z21:
            ready.append(E_91)
        elif z21 > z22:
            ready.append(E_85)
def dae_22(d, ready):
    global c22
    global z22
    z22 -= 1
    if z22:
        c22 = measure(d)
        ae_22(ready)
    else:
        c22 = -1
def dcur_22():
    global c22
    global z22
    oc = c22
    z22 -= 1
    if z22:
        c22 = measure()
    else:
        c22 = -1
    return oc
def dcur_ae_22(ready):
    global c22
    global z22
    z22 -= 1
    if z22:
        c22 = measure()
        ae_22(ready)
    else:
        c22 = -1
def inc_ae_22(col, ready):
    global c22
    global z22
    z22 += 1
    c22 = col
    ae_22(ready)
def gc_22():
    return c22
def ae_23(ready):
    if c31 == c23:
        if z23 > z31:
            ready.append(E_92)
        elif z31 > z23:
            ready.append(E_126)
    if c16 == c23:
        if z23 > z16:
            ready.append(E_93)
        elif z16 > z23:
            ready.append(E_67)
    if c15 == c23:
        if z23 > z15:
            ready.append(E_94)
        elif z15 > z23:
            ready.append(E_60)
    if c22 == c23:
        if z23 > z22:
            ready.append(E_95)
        elif z22 > z23:
            ready.append(E_89)
def dae_23(d, ready):
    global c23
    global z23
    z23 -= 1
    if z23:
        c23 = measure(d)
        ae_23(ready)
    else:
        c23 = -1
def dcur_23():
    global c23
    global z23
    oc = c23
    z23 -= 1
    if z23:
        c23 = measure()
    else:
        c23 = -1
    return oc
def dcur_ae_23(ready):
    global c23
    global z23
    z23 -= 1
    if z23:
        c23 = measure()
        ae_23(ready)
    else:
        c23 = -1
def inc_ae_23(col, ready):
    global c23
    global z23
    z23 += 1
    c23 = col
    ae_23(ready)
def gc_23():
    return c23
def ae_24(ready):
    if c32 == c24:
        if z24 > z32:
            ready.append(E_96)
        elif z32 > z24:
            ready.append(E_130)
    if c25 == c24:
        if z24 > z25:
            ready.append(E_97)
        elif z25 > z24:
            ready.append(E_103)
    if c16 == c24:
        if z24 > z16:
            ready.append(E_98)
        elif z16 > z24:
            ready.append(E_64)
    if c31 == c24:
        if z24 > z31:
            ready.append(E_99)
        elif z31 > z24:
            ready.append(E_125)
def dae_24(d, ready):
    global c24
    global z24
    z24 -= 1
    if z24:
        c24 = measure(d)
        ae_24(ready)
    else:
        c24 = -1
def dcur_24():
    global c24
    global z24
    oc = c24
    z24 -= 1
    if z24:
        c24 = measure()
    else:
        c24 = -1
    return oc
def dcur_ae_24(ready):
    global c24
    global z24
    z24 -= 1
    if z24:
        c24 = measure()
        ae_24(ready)
    else:
        c24 = -1
def inc_ae_24(col, ready):
    global c24
    global z24
    z24 += 1
    c24 = col
    ae_24(ready)
def gc_24():
    return c24
def ae_25(ready):
    if c33 == c25:
        if z25 > z33:
            ready.append(E_100)
        elif z33 > z25:
            ready.append(E_134)
    if c26 == c25:
        if z25 > z26:
            ready.append(E_101)
        elif z26 > z25:
            ready.append(E_107)
    if c17 == c25:
        if z25 > z17:
            ready.append(E_102)
        elif z17 > z25:
            ready.append(E_68)
    if c24 == c25:
        if z25 > z24:
            ready.append(E_103)
        elif z24 > z25:
            ready.append(E_97)
def dae_25(d, ready):
    global c25
    global z25
    z25 -= 1
    if z25:
        c25 = measure(d)
        ae_25(ready)
    else:
        c25 = -1
def dcur_25():
    global c25
    global z25
    oc = c25
    z25 -= 1
    if z25:
        c25 = measure()
    else:
        c25 = -1
    return oc
def dcur_ae_25(ready):
    global c25
    global z25
    z25 -= 1
    if z25:
        c25 = measure()
        ae_25(ready)
    else:
        c25 = -1
def inc_ae_25(col, ready):
    global c25
    global z25
    z25 += 1
    c25 = col
    ae_25(ready)
def gc_25():
    return c25
def ae_26(ready):
    if c34 == c26:
        if z26 > z34:
            ready.append(E_104)
        elif z34 > z26:
            ready.append(E_138)
    if c27 == c26:
        if z26 > z27:
            ready.append(E_105)
        elif z27 > z26:
            ready.append(E_111)
    if c18 == c26:
        if z26 > z18:
            ready.append(E_106)
        elif z18 > z26:
            ready.append(E_72)
    if c25 == c26:
        if z26 > z25:
            ready.append(E_107)
        elif z25 > z26:
            ready.append(E_101)
def dae_26(d, ready):
    global c26
    global z26
    z26 -= 1
    if z26:
        c26 = measure(d)
        ae_26(ready)
    else:
        c26 = -1
def dcur_26():
    global c26
    global z26
    oc = c26
    z26 -= 1
    if z26:
        c26 = measure()
    else:
        c26 = -1
    return oc
def dcur_ae_26(ready):
    global c26
    global z26
    z26 -= 1
    if z26:
        c26 = measure()
        ae_26(ready)
    else:
        c26 = -1
def inc_ae_26(col, ready):
    global c26
    global z26
    z26 += 1
    c26 = col
    ae_26(ready)
def gc_26():
    return c26
def ae_27(ready):
    if c35 == c27:
        if z27 > z35:
            ready.append(E_108)
        elif z35 > z27:
            ready.append(E_142)
    if c28 == c27:
        if z27 > z28:
            ready.append(E_109)
        elif z28 > z27:
            ready.append(E_115)
    if c19 == c27:
        if z27 > z19:
            ready.append(E_110)
        elif z19 > z27:
            ready.append(E_76)
    if c26 == c27:
        if z27 > z26:
            ready.append(E_111)
        elif z26 > z27:
            ready.append(E_105)
def dae_27(d, ready):
    global c27
    global z27
    z27 -= 1
    if z27:
        c27 = measure(d)
        ae_27(ready)
    else:
        c27 = -1
def dcur_27():
    global c27
    global z27
    oc = c27
    z27 -= 1
    if z27:
        c27 = measure()
    else:
        c27 = -1
    return oc
def dcur_ae_27(ready):
    global c27
    global z27
    z27 -= 1
    if z27:
        c27 = measure()
        ae_27(ready)
    else:
        c27 = -1
def inc_ae_27(col, ready):
    global c27
    global z27
    z27 += 1
    c27 = col
    ae_27(ready)
def gc_27():
    return c27
def ae_28(ready):
    if c36 == c28:
        if z28 > z36:
            ready.append(E_112)
        elif z36 > z28:
            ready.append(E_146)
    if c29 == c28:
        if z28 > z29:
            ready.append(E_113)
        elif z29 > z28:
            ready.append(E_119)
    if c20 == c28:
        if z28 > z20:
            ready.append(E_114)
        elif z20 > z28:
            ready.append(E_80)
    if c27 == c28:
        if z28 > z27:
            ready.append(E_115)
        elif z27 > z28:
            ready.append(E_109)
def dae_28(d, ready):
    global c28
    global z28
    z28 -= 1
    if z28:
        c28 = measure(d)
        ae_28(ready)
    else:
        c28 = -1
def dcur_28():
    global c28
    global z28
    oc = c28
    z28 -= 1
    if z28:
        c28 = measure()
    else:
        c28 = -1
    return oc
def dcur_ae_28(ready):
    global c28
    global z28
    z28 -= 1
    if z28:
        c28 = measure()
        ae_28(ready)
    else:
        c28 = -1
def inc_ae_28(col, ready):
    global c28
    global z28
    z28 += 1
    c28 = col
    ae_28(ready)
def gc_28():
    return c28
def ae_29(ready):
    if c37 == c29:
        if z29 > z37:
            ready.append(E_116)
        elif z37 > z29:
            ready.append(E_150)
    if c30 == c29:
        if z29 > z30:
            ready.append(E_117)
        elif z30 > z29:
            ready.append(E_123)
    if c21 == c29:
        if z29 > z21:
            ready.append(E_118)
        elif z21 > z29:
            ready.append(E_84)
    if c28 == c29:
        if z29 > z28:
            ready.append(E_119)
        elif z28 > z29:
            ready.append(E_113)
def dae_29(d, ready):
    global c29
    global z29
    z29 -= 1
    if z29:
        c29 = measure(d)
        ae_29(ready)
    else:
        c29 = -1
def dcur_29():
    global c29
    global z29
    oc = c29
    z29 -= 1
    if z29:
        c29 = measure()
    else:
        c29 = -1
    return oc
def dcur_ae_29(ready):
    global c29
    global z29
    z29 -= 1
    if z29:
        c29 = measure()
        ae_29(ready)
    else:
        c29 = -1
def inc_ae_29(col, ready):
    global c29
    global z29
    z29 += 1
    c29 = col
    ae_29(ready)
def gc_29():
    return c29
def ae_30(ready):
    if c38 == c30:
        if z30 > z38:
            ready.append(E_120)
        elif z38 > z30:
            ready.append(E_154)
    if c31 == c30:
        if z30 > z31:
            ready.append(E_121)
        elif z31 > z30:
            ready.append(E_127)
    if c22 == c30:
        if z30 > z22:
            ready.append(E_122)
        elif z22 > z30:
            ready.append(E_88)
    if c29 == c30:
        if z30 > z29:
            ready.append(E_123)
        elif z29 > z30:
            ready.append(E_117)
def dae_30(d, ready):
    global c30
    global z30
    z30 -= 1
    if z30:
        c30 = measure(d)
        ae_30(ready)
    else:
        c30 = -1
def dcur_30():
    global c30
    global z30
    oc = c30
    z30 -= 1
    if z30:
        c30 = measure()
    else:
        c30 = -1
    return oc
def dcur_ae_30(ready):
    global c30
    global z30
    z30 -= 1
    if z30:
        c30 = measure()
        ae_30(ready)
    else:
        c30 = -1
def inc_ae_30(col, ready):
    global c30
    global z30
    z30 += 1
    c30 = col
    ae_30(ready)
def gc_30():
    return c30
def ae_31(ready):
    if c39 == c31:
        if z31 > z39:
            ready.append(E_124)
        elif z39 > z31:
            ready.append(E_158)
    if c24 == c31:
        if z31 > z24:
            ready.append(E_125)
        elif z24 > z31:
            ready.append(E_99)
    if c23 == c31:
        if z31 > z23:
            ready.append(E_126)
        elif z23 > z31:
            ready.append(E_92)
    if c30 == c31:
        if z31 > z30:
            ready.append(E_127)
        elif z30 > z31:
            ready.append(E_121)
def dae_31(d, ready):
    global c31
    global z31
    z31 -= 1
    if z31:
        c31 = measure(d)
        ae_31(ready)
    else:
        c31 = -1
def dcur_31():
    global c31
    global z31
    oc = c31
    z31 -= 1
    if z31:
        c31 = measure()
    else:
        c31 = -1
    return oc
def dcur_ae_31(ready):
    global c31
    global z31
    z31 -= 1
    if z31:
        c31 = measure()
        ae_31(ready)
    else:
        c31 = -1
def inc_ae_31(col, ready):
    global c31
    global z31
    z31 += 1
    c31 = col
    ae_31(ready)
def gc_31():
    return c31
def ae_32(ready):
    if c40 == c32:
        if z32 > z40:
            ready.append(E_128)
        elif z40 > z32:
            ready.append(E_162)
    if c33 == c32:
        if z32 > z33:
            ready.append(E_129)
        elif z33 > z32:
            ready.append(E_135)
    if c24 == c32:
        if z32 > z24:
            ready.append(E_130)
        elif z24 > z32:
            ready.append(E_96)
    if c39 == c32:
        if z32 > z39:
            ready.append(E_131)
        elif z39 > z32:
            ready.append(E_157)
def dae_32(d, ready):
    global c32
    global z32
    z32 -= 1
    if z32:
        c32 = measure(d)
        ae_32(ready)
    else:
        c32 = -1
def dcur_32():
    global c32
    global z32
    oc = c32
    z32 -= 1
    if z32:
        c32 = measure()
    else:
        c32 = -1
    return oc
def dcur_ae_32(ready):
    global c32
    global z32
    z32 -= 1
    if z32:
        c32 = measure()
        ae_32(ready)
    else:
        c32 = -1
def inc_ae_32(col, ready):
    global c32
    global z32
    z32 += 1
    c32 = col
    ae_32(ready)
def gc_32():
    return c32
def ae_33(ready):
    if c41 == c33:
        if z33 > z41:
            ready.append(E_132)
        elif z41 > z33:
            ready.append(E_166)
    if c34 == c33:
        if z33 > z34:
            ready.append(E_133)
        elif z34 > z33:
            ready.append(E_139)
    if c25 == c33:
        if z33 > z25:
            ready.append(E_134)
        elif z25 > z33:
            ready.append(E_100)
    if c32 == c33:
        if z33 > z32:
            ready.append(E_135)
        elif z32 > z33:
            ready.append(E_129)
def dae_33(d, ready):
    global c33
    global z33
    z33 -= 1
    if z33:
        c33 = measure(d)
        ae_33(ready)
    else:
        c33 = -1
def dcur_33():
    global c33
    global z33
    oc = c33
    z33 -= 1
    if z33:
        c33 = measure()
    else:
        c33 = -1
    return oc
def dcur_ae_33(ready):
    global c33
    global z33
    z33 -= 1
    if z33:
        c33 = measure()
        ae_33(ready)
    else:
        c33 = -1
def inc_ae_33(col, ready):
    global c33
    global z33
    z33 += 1
    c33 = col
    ae_33(ready)
def gc_33():
    return c33
def ae_34(ready):
    if c42 == c34:
        if z34 > z42:
            ready.append(E_136)
        elif z42 > z34:
            ready.append(E_170)
    if c35 == c34:
        if z34 > z35:
            ready.append(E_137)
        elif z35 > z34:
            ready.append(E_143)
    if c26 == c34:
        if z34 > z26:
            ready.append(E_138)
        elif z26 > z34:
            ready.append(E_104)
    if c33 == c34:
        if z34 > z33:
            ready.append(E_139)
        elif z33 > z34:
            ready.append(E_133)
def dae_34(d, ready):
    global c34
    global z34
    z34 -= 1
    if z34:
        c34 = measure(d)
        ae_34(ready)
    else:
        c34 = -1
def dcur_34():
    global c34
    global z34
    oc = c34
    z34 -= 1
    if z34:
        c34 = measure()
    else:
        c34 = -1
    return oc
def dcur_ae_34(ready):
    global c34
    global z34
    z34 -= 1
    if z34:
        c34 = measure()
        ae_34(ready)
    else:
        c34 = -1
def inc_ae_34(col, ready):
    global c34
    global z34
    z34 += 1
    c34 = col
    ae_34(ready)
def gc_34():
    return c34
def ae_35(ready):
    if c43 == c35:
        if z35 > z43:
            ready.append(E_140)
        elif z43 > z35:
            ready.append(E_174)
    if c36 == c35:
        if z35 > z36:
            ready.append(E_141)
        elif z36 > z35:
            ready.append(E_147)
    if c27 == c35:
        if z35 > z27:
            ready.append(E_142)
        elif z27 > z35:
            ready.append(E_108)
    if c34 == c35:
        if z35 > z34:
            ready.append(E_143)
        elif z34 > z35:
            ready.append(E_137)
def dae_35(d, ready):
    global c35
    global z35
    z35 -= 1
    if z35:
        c35 = measure(d)
        ae_35(ready)
    else:
        c35 = -1
def dcur_35():
    global c35
    global z35
    oc = c35
    z35 -= 1
    if z35:
        c35 = measure()
    else:
        c35 = -1
    return oc
def dcur_ae_35(ready):
    global c35
    global z35
    z35 -= 1
    if z35:
        c35 = measure()
        ae_35(ready)
    else:
        c35 = -1
def inc_ae_35(col, ready):
    global c35
    global z35
    z35 += 1
    c35 = col
    ae_35(ready)
def gc_35():
    return c35
def ae_36(ready):
    if c44 == c36:
        if z36 > z44:
            ready.append(E_144)
        elif z44 > z36:
            ready.append(E_178)
    if c37 == c36:
        if z36 > z37:
            ready.append(E_145)
        elif z37 > z36:
            ready.append(E_151)
    if c28 == c36:
        if z36 > z28:
            ready.append(E_146)
        elif z28 > z36:
            ready.append(E_112)
    if c35 == c36:
        if z36 > z35:
            ready.append(E_147)
        elif z35 > z36:
            ready.append(E_141)
def dae_36(d, ready):
    global c36
    global z36
    z36 -= 1
    if z36:
        c36 = measure(d)
        ae_36(ready)
    else:
        c36 = -1
def dcur_36():
    global c36
    global z36
    oc = c36
    z36 -= 1
    if z36:
        c36 = measure()
    else:
        c36 = -1
    return oc
def dcur_ae_36(ready):
    global c36
    global z36
    z36 -= 1
    if z36:
        c36 = measure()
        ae_36(ready)
    else:
        c36 = -1
def inc_ae_36(col, ready):
    global c36
    global z36
    z36 += 1
    c36 = col
    ae_36(ready)
def gc_36():
    return c36
def ae_37(ready):
    if c45 == c37:
        if z37 > z45:
            ready.append(E_148)
        elif z45 > z37:
            ready.append(E_182)
    if c38 == c37:
        if z37 > z38:
            ready.append(E_149)
        elif z38 > z37:
            ready.append(E_155)
    if c29 == c37:
        if z37 > z29:
            ready.append(E_150)
        elif z29 > z37:
            ready.append(E_116)
    if c36 == c37:
        if z37 > z36:
            ready.append(E_151)
        elif z36 > z37:
            ready.append(E_145)
def dae_37(d, ready):
    global c37
    global z37
    z37 -= 1
    if z37:
        c37 = measure(d)
        ae_37(ready)
    else:
        c37 = -1
def dcur_37():
    global c37
    global z37
    oc = c37
    z37 -= 1
    if z37:
        c37 = measure()
    else:
        c37 = -1
    return oc
def dcur_ae_37(ready):
    global c37
    global z37
    z37 -= 1
    if z37:
        c37 = measure()
        ae_37(ready)
    else:
        c37 = -1
def inc_ae_37(col, ready):
    global c37
    global z37
    z37 += 1
    c37 = col
    ae_37(ready)
def gc_37():
    return c37
def ae_38(ready):
    if c46 == c38:
        if z38 > z46:
            ready.append(E_152)
        elif z46 > z38:
            ready.append(E_186)
    if c39 == c38:
        if z38 > z39:
            ready.append(E_153)
        elif z39 > z38:
            ready.append(E_159)
    if c30 == c38:
        if z38 > z30:
            ready.append(E_154)
        elif z30 > z38:
            ready.append(E_120)
    if c37 == c38:
        if z38 > z37:
            ready.append(E_155)
        elif z37 > z38:
            ready.append(E_149)
def dae_38(d, ready):
    global c38
    global z38
    z38 -= 1
    if z38:
        c38 = measure(d)
        ae_38(ready)
    else:
        c38 = -1
def dcur_38():
    global c38
    global z38
    oc = c38
    z38 -= 1
    if z38:
        c38 = measure()
    else:
        c38 = -1
    return oc
def dcur_ae_38(ready):
    global c38
    global z38
    z38 -= 1
    if z38:
        c38 = measure()
        ae_38(ready)
    else:
        c38 = -1
def inc_ae_38(col, ready):
    global c38
    global z38
    z38 += 1
    c38 = col
    ae_38(ready)
def gc_38():
    return c38
def ae_39(ready):
    if c47 == c39:
        if z39 > z47:
            ready.append(E_156)
        elif z47 > z39:
            ready.append(E_190)
    if c32 == c39:
        if z39 > z32:
            ready.append(E_157)
        elif z32 > z39:
            ready.append(E_131)
    if c31 == c39:
        if z39 > z31:
            ready.append(E_158)
        elif z31 > z39:
            ready.append(E_124)
    if c38 == c39:
        if z39 > z38:
            ready.append(E_159)
        elif z38 > z39:
            ready.append(E_153)
def dae_39(d, ready):
    global c39
    global z39
    z39 -= 1
    if z39:
        c39 = measure(d)
        ae_39(ready)
    else:
        c39 = -1
def dcur_39():
    global c39
    global z39
    oc = c39
    z39 -= 1
    if z39:
        c39 = measure()
    else:
        c39 = -1
    return oc
def dcur_ae_39(ready):
    global c39
    global z39
    z39 -= 1
    if z39:
        c39 = measure()
        ae_39(ready)
    else:
        c39 = -1
def inc_ae_39(col, ready):
    global c39
    global z39
    z39 += 1
    c39 = col
    ae_39(ready)
def gc_39():
    return c39
def ae_40(ready):
    if c48 == c40:
        if z40 > z48:
            ready.append(E_160)
        elif z48 > z40:
            ready.append(E_194)
    if c41 == c40:
        if z40 > z41:
            ready.append(E_161)
        elif z41 > z40:
            ready.append(E_167)
    if c32 == c40:
        if z40 > z32:
            ready.append(E_162)
        elif z32 > z40:
            ready.append(E_128)
    if c47 == c40:
        if z40 > z47:
            ready.append(E_163)
        elif z47 > z40:
            ready.append(E_189)
def dae_40(d, ready):
    global c40
    global z40
    z40 -= 1
    if z40:
        c40 = measure(d)
        ae_40(ready)
    else:
        c40 = -1
def dcur_40():
    global c40
    global z40
    oc = c40
    z40 -= 1
    if z40:
        c40 = measure()
    else:
        c40 = -1
    return oc
def dcur_ae_40(ready):
    global c40
    global z40
    z40 -= 1
    if z40:
        c40 = measure()
        ae_40(ready)
    else:
        c40 = -1
def inc_ae_40(col, ready):
    global c40
    global z40
    z40 += 1
    c40 = col
    ae_40(ready)
def gc_40():
    return c40
def ae_41(ready):
    if c49 == c41:
        if z41 > z49:
            ready.append(E_164)
        elif z49 > z41:
            ready.append(E_198)
    if c42 == c41:
        if z41 > z42:
            ready.append(E_165)
        elif z42 > z41:
            ready.append(E_171)
    if c33 == c41:
        if z41 > z33:
            ready.append(E_166)
        elif z33 > z41:
            ready.append(E_132)
    if c40 == c41:
        if z41 > z40:
            ready.append(E_167)
        elif z40 > z41:
            ready.append(E_161)
def dae_41(d, ready):
    global c41
    global z41
    z41 -= 1
    if z41:
        c41 = measure(d)
        ae_41(ready)
    else:
        c41 = -1
def dcur_41():
    global c41
    global z41
    oc = c41
    z41 -= 1
    if z41:
        c41 = measure()
    else:
        c41 = -1
    return oc
def dcur_ae_41(ready):
    global c41
    global z41
    z41 -= 1
    if z41:
        c41 = measure()
        ae_41(ready)
    else:
        c41 = -1
def inc_ae_41(col, ready):
    global c41
    global z41
    z41 += 1
    c41 = col
    ae_41(ready)
def gc_41():
    return c41
def ae_42(ready):
    if c50 == c42:
        if z42 > z50:
            ready.append(E_168)
        elif z50 > z42:
            ready.append(E_202)
    if c43 == c42:
        if z42 > z43:
            ready.append(E_169)
        elif z43 > z42:
            ready.append(E_175)
    if c34 == c42:
        if z42 > z34:
            ready.append(E_170)
        elif z34 > z42:
            ready.append(E_136)
    if c41 == c42:
        if z42 > z41:
            ready.append(E_171)
        elif z41 > z42:
            ready.append(E_165)
def dae_42(d, ready):
    global c42
    global z42
    z42 -= 1
    if z42:
        c42 = measure(d)
        ae_42(ready)
    else:
        c42 = -1
def dcur_42():
    global c42
    global z42
    oc = c42
    z42 -= 1
    if z42:
        c42 = measure()
    else:
        c42 = -1
    return oc
def dcur_ae_42(ready):
    global c42
    global z42
    z42 -= 1
    if z42:
        c42 = measure()
        ae_42(ready)
    else:
        c42 = -1
def inc_ae_42(col, ready):
    global c42
    global z42
    z42 += 1
    c42 = col
    ae_42(ready)
def gc_42():
    return c42
def ae_43(ready):
    if c51 == c43:
        if z43 > z51:
            ready.append(E_172)
        elif z51 > z43:
            ready.append(E_206)
    if c44 == c43:
        if z43 > z44:
            ready.append(E_173)
        elif z44 > z43:
            ready.append(E_179)
    if c35 == c43:
        if z43 > z35:
            ready.append(E_174)
        elif z35 > z43:
            ready.append(E_140)
    if c42 == c43:
        if z43 > z42:
            ready.append(E_175)
        elif z42 > z43:
            ready.append(E_169)
def dae_43(d, ready):
    global c43
    global z43
    z43 -= 1
    if z43:
        c43 = measure(d)
        ae_43(ready)
    else:
        c43 = -1
def dcur_43():
    global c43
    global z43
    oc = c43
    z43 -= 1
    if z43:
        c43 = measure()
    else:
        c43 = -1
    return oc
def dcur_ae_43(ready):
    global c43
    global z43
    z43 -= 1
    if z43:
        c43 = measure()
        ae_43(ready)
    else:
        c43 = -1
def inc_ae_43(col, ready):
    global c43
    global z43
    z43 += 1
    c43 = col
    ae_43(ready)
def gc_43():
    return c43
def ae_44(ready):
    if c52 == c44:
        if z44 > z52:
            ready.append(E_176)
        elif z52 > z44:
            ready.append(E_210)
    if c45 == c44:
        if z44 > z45:
            ready.append(E_177)
        elif z45 > z44:
            ready.append(E_183)
    if c36 == c44:
        if z44 > z36:
            ready.append(E_178)
        elif z36 > z44:
            ready.append(E_144)
    if c43 == c44:
        if z44 > z43:
            ready.append(E_179)
        elif z43 > z44:
            ready.append(E_173)
def dae_44(d, ready):
    global c44
    global z44
    z44 -= 1
    if z44:
        c44 = measure(d)
        ae_44(ready)
    else:
        c44 = -1
def dcur_44():
    global c44
    global z44
    oc = c44
    z44 -= 1
    if z44:
        c44 = measure()
    else:
        c44 = -1
    return oc
def dcur_ae_44(ready):
    global c44
    global z44
    z44 -= 1
    if z44:
        c44 = measure()
        ae_44(ready)
    else:
        c44 = -1
def inc_ae_44(col, ready):
    global c44
    global z44
    z44 += 1
    c44 = col
    ae_44(ready)
def gc_44():
    return c44
def ae_45(ready):
    if c53 == c45:
        if z45 > z53:
            ready.append(E_180)
        elif z53 > z45:
            ready.append(E_214)
    if c46 == c45:
        if z45 > z46:
            ready.append(E_181)
        elif z46 > z45:
            ready.append(E_187)
    if c37 == c45:
        if z45 > z37:
            ready.append(E_182)
        elif z37 > z45:
            ready.append(E_148)
    if c44 == c45:
        if z45 > z44:
            ready.append(E_183)
        elif z44 > z45:
            ready.append(E_177)
def dae_45(d, ready):
    global c45
    global z45
    z45 -= 1
    if z45:
        c45 = measure(d)
        ae_45(ready)
    else:
        c45 = -1
def dcur_45():
    global c45
    global z45
    oc = c45
    z45 -= 1
    if z45:
        c45 = measure()
    else:
        c45 = -1
    return oc
def dcur_ae_45(ready):
    global c45
    global z45
    z45 -= 1
    if z45:
        c45 = measure()
        ae_45(ready)
    else:
        c45 = -1
def inc_ae_45(col, ready):
    global c45
    global z45
    z45 += 1
    c45 = col
    ae_45(ready)
def gc_45():
    return c45
def ae_46(ready):
    if c54 == c46:
        if z46 > z54:
            ready.append(E_184)
        elif z54 > z46:
            ready.append(E_218)
    if c47 == c46:
        if z46 > z47:
            ready.append(E_185)
        elif z47 > z46:
            ready.append(E_191)
    if c38 == c46:
        if z46 > z38:
            ready.append(E_186)
        elif z38 > z46:
            ready.append(E_152)
    if c45 == c46:
        if z46 > z45:
            ready.append(E_187)
        elif z45 > z46:
            ready.append(E_181)
def dae_46(d, ready):
    global c46
    global z46
    z46 -= 1
    if z46:
        c46 = measure(d)
        ae_46(ready)
    else:
        c46 = -1
def dcur_46():
    global c46
    global z46
    oc = c46
    z46 -= 1
    if z46:
        c46 = measure()
    else:
        c46 = -1
    return oc
def dcur_ae_46(ready):
    global c46
    global z46
    z46 -= 1
    if z46:
        c46 = measure()
        ae_46(ready)
    else:
        c46 = -1
def inc_ae_46(col, ready):
    global c46
    global z46
    z46 += 1
    c46 = col
    ae_46(ready)
def gc_46():
    return c46
def ae_47(ready):
    if c55 == c47:
        if z47 > z55:
            ready.append(E_188)
        elif z55 > z47:
            ready.append(E_222)
    if c40 == c47:
        if z47 > z40:
            ready.append(E_189)
        elif z40 > z47:
            ready.append(E_163)
    if c39 == c47:
        if z47 > z39:
            ready.append(E_190)
        elif z39 > z47:
            ready.append(E_156)
    if c46 == c47:
        if z47 > z46:
            ready.append(E_191)
        elif z46 > z47:
            ready.append(E_185)
def dae_47(d, ready):
    global c47
    global z47
    z47 -= 1
    if z47:
        c47 = measure(d)
        ae_47(ready)
    else:
        c47 = -1
def dcur_47():
    global c47
    global z47
    oc = c47
    z47 -= 1
    if z47:
        c47 = measure()
    else:
        c47 = -1
    return oc
def dcur_ae_47(ready):
    global c47
    global z47
    z47 -= 1
    if z47:
        c47 = measure()
        ae_47(ready)
    else:
        c47 = -1
def inc_ae_47(col, ready):
    global c47
    global z47
    z47 += 1
    c47 = col
    ae_47(ready)
def gc_47():
    return c47
def ae_48(ready):
    if c56 == c48:
        if z48 > z56:
            ready.append(E_192)
        elif z56 > z48:
            ready.append(E_226)
    if c49 == c48:
        if z48 > z49:
            ready.append(E_193)
        elif z49 > z48:
            ready.append(E_199)
    if c40 == c48:
        if z48 > z40:
            ready.append(E_194)
        elif z40 > z48:
            ready.append(E_160)
    if c55 == c48:
        if z48 > z55:
            ready.append(E_195)
        elif z55 > z48:
            ready.append(E_221)
def dae_48(d, ready):
    global c48
    global z48
    z48 -= 1
    if z48:
        c48 = measure(d)
        ae_48(ready)
    else:
        c48 = -1
def dcur_48():
    global c48
    global z48
    oc = c48
    z48 -= 1
    if z48:
        c48 = measure()
    else:
        c48 = -1
    return oc
def dcur_ae_48(ready):
    global c48
    global z48
    z48 -= 1
    if z48:
        c48 = measure()
        ae_48(ready)
    else:
        c48 = -1
def inc_ae_48(col, ready):
    global c48
    global z48
    z48 += 1
    c48 = col
    ae_48(ready)
def gc_48():
    return c48
def ae_49(ready):
    if c57 == c49:
        if z49 > z57:
            ready.append(E_196)
        elif z57 > z49:
            ready.append(E_230)
    if c50 == c49:
        if z49 > z50:
            ready.append(E_197)
        elif z50 > z49:
            ready.append(E_203)
    if c41 == c49:
        if z49 > z41:
            ready.append(E_198)
        elif z41 > z49:
            ready.append(E_164)
    if c48 == c49:
        if z49 > z48:
            ready.append(E_199)
        elif z48 > z49:
            ready.append(E_193)
def dae_49(d, ready):
    global c49
    global z49
    z49 -= 1
    if z49:
        c49 = measure(d)
        ae_49(ready)
    else:
        c49 = -1
def dcur_49():
    global c49
    global z49
    oc = c49
    z49 -= 1
    if z49:
        c49 = measure()
    else:
        c49 = -1
    return oc
def dcur_ae_49(ready):
    global c49
    global z49
    z49 -= 1
    if z49:
        c49 = measure()
        ae_49(ready)
    else:
        c49 = -1
def inc_ae_49(col, ready):
    global c49
    global z49
    z49 += 1
    c49 = col
    ae_49(ready)
def gc_49():
    return c49
def ae_50(ready):
    if c58 == c50:
        if z50 > z58:
            ready.append(E_200)
        elif z58 > z50:
            ready.append(E_234)
    if c51 == c50:
        if z50 > z51:
            ready.append(E_201)
        elif z51 > z50:
            ready.append(E_207)
    if c42 == c50:
        if z50 > z42:
            ready.append(E_202)
        elif z42 > z50:
            ready.append(E_168)
    if c49 == c50:
        if z50 > z49:
            ready.append(E_203)
        elif z49 > z50:
            ready.append(E_197)
def dae_50(d, ready):
    global c50
    global z50
    z50 -= 1
    if z50:
        c50 = measure(d)
        ae_50(ready)
    else:
        c50 = -1
def dcur_50():
    global c50
    global z50
    oc = c50
    z50 -= 1
    if z50:
        c50 = measure()
    else:
        c50 = -1
    return oc
def dcur_ae_50(ready):
    global c50
    global z50
    z50 -= 1
    if z50:
        c50 = measure()
        ae_50(ready)
    else:
        c50 = -1
def inc_ae_50(col, ready):
    global c50
    global z50
    z50 += 1
    c50 = col
    ae_50(ready)
def gc_50():
    return c50
def ae_51(ready):
    if c59 == c51:
        if z51 > z59:
            ready.append(E_204)
        elif z59 > z51:
            ready.append(E_238)
    if c52 == c51:
        if z51 > z52:
            ready.append(E_205)
        elif z52 > z51:
            ready.append(E_211)
    if c43 == c51:
        if z51 > z43:
            ready.append(E_206)
        elif z43 > z51:
            ready.append(E_172)
    if c50 == c51:
        if z51 > z50:
            ready.append(E_207)
        elif z50 > z51:
            ready.append(E_201)
def dae_51(d, ready):
    global c51
    global z51
    z51 -= 1
    if z51:
        c51 = measure(d)
        ae_51(ready)
    else:
        c51 = -1
def dcur_51():
    global c51
    global z51
    oc = c51
    z51 -= 1
    if z51:
        c51 = measure()
    else:
        c51 = -1
    return oc
def dcur_ae_51(ready):
    global c51
    global z51
    z51 -= 1
    if z51:
        c51 = measure()
        ae_51(ready)
    else:
        c51 = -1
def inc_ae_51(col, ready):
    global c51
    global z51
    z51 += 1
    c51 = col
    ae_51(ready)
def gc_51():
    return c51
def ae_52(ready):
    if c60 == c52:
        if z52 > z60:
            ready.append(E_208)
        elif z60 > z52:
            ready.append(E_242)
    if c53 == c52:
        if z52 > z53:
            ready.append(E_209)
        elif z53 > z52:
            ready.append(E_215)
    if c44 == c52:
        if z52 > z44:
            ready.append(E_210)
        elif z44 > z52:
            ready.append(E_176)
    if c51 == c52:
        if z52 > z51:
            ready.append(E_211)
        elif z51 > z52:
            ready.append(E_205)
def dae_52(d, ready):
    global c52
    global z52
    z52 -= 1
    if z52:
        c52 = measure(d)
        ae_52(ready)
    else:
        c52 = -1
def dcur_52():
    global c52
    global z52
    oc = c52
    z52 -= 1
    if z52:
        c52 = measure()
    else:
        c52 = -1
    return oc
def dcur_ae_52(ready):
    global c52
    global z52
    z52 -= 1
    if z52:
        c52 = measure()
        ae_52(ready)
    else:
        c52 = -1
def inc_ae_52(col, ready):
    global c52
    global z52
    z52 += 1
    c52 = col
    ae_52(ready)
def gc_52():
    return c52
def ae_53(ready):
    if c61 == c53:
        if z53 > z61:
            ready.append(E_212)
        elif z61 > z53:
            ready.append(E_246)
    if c54 == c53:
        if z53 > z54:
            ready.append(E_213)
        elif z54 > z53:
            ready.append(E_219)
    if c45 == c53:
        if z53 > z45:
            ready.append(E_214)
        elif z45 > z53:
            ready.append(E_180)
    if c52 == c53:
        if z53 > z52:
            ready.append(E_215)
        elif z52 > z53:
            ready.append(E_209)
def dae_53(d, ready):
    global c53
    global z53
    z53 -= 1
    if z53:
        c53 = measure(d)
        ae_53(ready)
    else:
        c53 = -1
def dcur_53():
    global c53
    global z53
    oc = c53
    z53 -= 1
    if z53:
        c53 = measure()
    else:
        c53 = -1
    return oc
def dcur_ae_53(ready):
    global c53
    global z53
    z53 -= 1
    if z53:
        c53 = measure()
        ae_53(ready)
    else:
        c53 = -1
def inc_ae_53(col, ready):
    global c53
    global z53
    z53 += 1
    c53 = col
    ae_53(ready)
def gc_53():
    return c53
def ae_54(ready):
    if c62 == c54:
        if z54 > z62:
            ready.append(E_216)
        elif z62 > z54:
            ready.append(E_250)
    if c55 == c54:
        if z54 > z55:
            ready.append(E_217)
        elif z55 > z54:
            ready.append(E_223)
    if c46 == c54:
        if z54 > z46:
            ready.append(E_218)
        elif z46 > z54:
            ready.append(E_184)
    if c53 == c54:
        if z54 > z53:
            ready.append(E_219)
        elif z53 > z54:
            ready.append(E_213)
def dae_54(d, ready):
    global c54
    global z54
    z54 -= 1
    if z54:
        c54 = measure(d)
        ae_54(ready)
    else:
        c54 = -1
def dcur_54():
    global c54
    global z54
    oc = c54
    z54 -= 1
    if z54:
        c54 = measure()
    else:
        c54 = -1
    return oc
def dcur_ae_54(ready):
    global c54
    global z54
    z54 -= 1
    if z54:
        c54 = measure()
        ae_54(ready)
    else:
        c54 = -1
def inc_ae_54(col, ready):
    global c54
    global z54
    z54 += 1
    c54 = col
    ae_54(ready)
def gc_54():
    return c54
def ae_55(ready):
    if c63 == c55:
        if z55 > z63:
            ready.append(E_220)
        elif z63 > z55:
            ready.append(E_254)
    if c48 == c55:
        if z55 > z48:
            ready.append(E_221)
        elif z48 > z55:
            ready.append(E_195)
    if c47 == c55:
        if z55 > z47:
            ready.append(E_222)
        elif z47 > z55:
            ready.append(E_188)
    if c54 == c55:
        if z55 > z54:
            ready.append(E_223)
        elif z54 > z55:
            ready.append(E_217)
def dae_55(d, ready):
    global c55
    global z55
    z55 -= 1
    if z55:
        c55 = measure(d)
        ae_55(ready)
    else:
        c55 = -1
def dcur_55():
    global c55
    global z55
    oc = c55
    z55 -= 1
    if z55:
        c55 = measure()
    else:
        c55 = -1
    return oc
def dcur_ae_55(ready):
    global c55
    global z55
    z55 -= 1
    if z55:
        c55 = measure()
        ae_55(ready)
    else:
        c55 = -1
def inc_ae_55(col, ready):
    global c55
    global z55
    z55 += 1
    c55 = col
    ae_55(ready)
def gc_55():
    return c55
def ae_56(ready):
    if c0 == c56:
        if z56 > z0:
            ready.append(E_224)
        elif z0 > z56:
            ready.append(E_2)
    if c57 == c56:
        if z56 > z57:
            ready.append(E_225)
        elif z57 > z56:
            ready.append(E_231)
    if c48 == c56:
        if z56 > z48:
            ready.append(E_226)
        elif z48 > z56:
            ready.append(E_192)
    if c63 == c56:
        if z56 > z63:
            ready.append(E_227)
        elif z63 > z56:
            ready.append(E_253)
def dae_56(d, ready):
    global c56
    global z56
    z56 -= 1
    if z56:
        c56 = measure(d)
        ae_56(ready)
    else:
        c56 = -1
def dcur_56():
    global c56
    global z56
    oc = c56
    z56 -= 1
    if z56:
        c56 = measure()
    else:
        c56 = -1
    return oc
def dcur_ae_56(ready):
    global c56
    global z56
    z56 -= 1
    if z56:
        c56 = measure()
        ae_56(ready)
    else:
        c56 = -1
def inc_ae_56(col, ready):
    global c56
    global z56
    z56 += 1
    c56 = col
    ae_56(ready)
def gc_56():
    return c56
def ae_57(ready):
    if c1 == c57:
        if z57 > z1:
            ready.append(E_228)
        elif z1 > z57:
            ready.append(E_6)
    if c58 == c57:
        if z57 > z58:
            ready.append(E_229)
        elif z58 > z57:
            ready.append(E_235)
    if c49 == c57:
        if z57 > z49:
            ready.append(E_230)
        elif z49 > z57:
            ready.append(E_196)
    if c56 == c57:
        if z57 > z56:
            ready.append(E_231)
        elif z56 > z57:
            ready.append(E_225)
def dae_57(d, ready):
    global c57
    global z57
    z57 -= 1
    if z57:
        c57 = measure(d)
        ae_57(ready)
    else:
        c57 = -1
def dcur_57():
    global c57
    global z57
    oc = c57
    z57 -= 1
    if z57:
        c57 = measure()
    else:
        c57 = -1
    return oc
def dcur_ae_57(ready):
    global c57
    global z57
    z57 -= 1
    if z57:
        c57 = measure()
        ae_57(ready)
    else:
        c57 = -1
def inc_ae_57(col, ready):
    global c57
    global z57
    z57 += 1
    c57 = col
    ae_57(ready)
def gc_57():
    return c57
def ae_58(ready):
    if c2 == c58:
        if z58 > z2:
            ready.append(E_232)
        elif z2 > z58:
            ready.append(E_10)
    if c59 == c58:
        if z58 > z59:
            ready.append(E_233)
        elif z59 > z58:
            ready.append(E_239)
    if c50 == c58:
        if z58 > z50:
            ready.append(E_234)
        elif z50 > z58:
            ready.append(E_200)
    if c57 == c58:
        if z58 > z57:
            ready.append(E_235)
        elif z57 > z58:
            ready.append(E_229)
def dae_58(d, ready):
    global c58
    global z58
    z58 -= 1
    if z58:
        c58 = measure(d)
        ae_58(ready)
    else:
        c58 = -1
def dcur_58():
    global c58
    global z58
    oc = c58
    z58 -= 1
    if z58:
        c58 = measure()
    else:
        c58 = -1
    return oc
def dcur_ae_58(ready):
    global c58
    global z58
    z58 -= 1
    if z58:
        c58 = measure()
        ae_58(ready)
    else:
        c58 = -1
def inc_ae_58(col, ready):
    global c58
    global z58
    z58 += 1
    c58 = col
    ae_58(ready)
def gc_58():
    return c58
def ae_59(ready):
    if c3 == c59:
        if z59 > z3:
            ready.append(E_236)
        elif z3 > z59:
            ready.append(E_14)
    if c60 == c59:
        if z59 > z60:
            ready.append(E_237)
        elif z60 > z59:
            ready.append(E_243)
    if c51 == c59:
        if z59 > z51:
            ready.append(E_238)
        elif z51 > z59:
            ready.append(E_204)
    if c58 == c59:
        if z59 > z58:
            ready.append(E_239)
        elif z58 > z59:
            ready.append(E_233)
def dae_59(d, ready):
    global c59
    global z59
    z59 -= 1
    if z59:
        c59 = measure(d)
        ae_59(ready)
    else:
        c59 = -1
def dcur_59():
    global c59
    global z59
    oc = c59
    z59 -= 1
    if z59:
        c59 = measure()
    else:
        c59 = -1
    return oc
def dcur_ae_59(ready):
    global c59
    global z59
    z59 -= 1
    if z59:
        c59 = measure()
        ae_59(ready)
    else:
        c59 = -1
def inc_ae_59(col, ready):
    global c59
    global z59
    z59 += 1
    c59 = col
    ae_59(ready)
def gc_59():
    return c59
def ae_60(ready):
    if c4 == c60:
        if z60 > z4:
            ready.append(E_240)
        elif z4 > z60:
            ready.append(E_18)
    if c61 == c60:
        if z60 > z61:
            ready.append(E_241)
        elif z61 > z60:
            ready.append(E_247)
    if c52 == c60:
        if z60 > z52:
            ready.append(E_242)
        elif z52 > z60:
            ready.append(E_208)
    if c59 == c60:
        if z60 > z59:
            ready.append(E_243)
        elif z59 > z60:
            ready.append(E_237)
def dae_60(d, ready):
    global c60
    global z60
    z60 -= 1
    if z60:
        c60 = measure(d)
        ae_60(ready)
    else:
        c60 = -1
def dcur_60():
    global c60
    global z60
    oc = c60
    z60 -= 1
    if z60:
        c60 = measure()
    else:
        c60 = -1
    return oc
def dcur_ae_60(ready):
    global c60
    global z60
    z60 -= 1
    if z60:
        c60 = measure()
        ae_60(ready)
    else:
        c60 = -1
def inc_ae_60(col, ready):
    global c60
    global z60
    z60 += 1
    c60 = col
    ae_60(ready)
def gc_60():
    return c60
def ae_61(ready):
    if c5 == c61:
        if z61 > z5:
            ready.append(E_244)
        elif z5 > z61:
            ready.append(E_22)
    if c62 == c61:
        if z61 > z62:
            ready.append(E_245)
        elif z62 > z61:
            ready.append(E_251)
    if c53 == c61:
        if z61 > z53:
            ready.append(E_246)
        elif z53 > z61:
            ready.append(E_212)
    if c60 == c61:
        if z61 > z60:
            ready.append(E_247)
        elif z60 > z61:
            ready.append(E_241)
def dae_61(d, ready):
    global c61
    global z61
    z61 -= 1
    if z61:
        c61 = measure(d)
        ae_61(ready)
    else:
        c61 = -1
def dcur_61():
    global c61
    global z61
    oc = c61
    z61 -= 1
    if z61:
        c61 = measure()
    else:
        c61 = -1
    return oc
def dcur_ae_61(ready):
    global c61
    global z61
    z61 -= 1
    if z61:
        c61 = measure()
        ae_61(ready)
    else:
        c61 = -1
def inc_ae_61(col, ready):
    global c61
    global z61
    z61 += 1
    c61 = col
    ae_61(ready)
def gc_61():
    return c61
def ae_62(ready):
    if c6 == c62:
        if z62 > z6:
            ready.append(E_248)
        elif z6 > z62:
            ready.append(E_26)
    if c63 == c62:
        if z62 > z63:
            ready.append(E_249)
        elif z63 > z62:
            ready.append(E_255)
    if c54 == c62:
        if z62 > z54:
            ready.append(E_250)
        elif z54 > z62:
            ready.append(E_216)
    if c61 == c62:
        if z62 > z61:
            ready.append(E_251)
        elif z61 > z62:
            ready.append(E_245)
def dae_62(d, ready):
    global c62
    global z62
    z62 -= 1
    if z62:
        c62 = measure(d)
        ae_62(ready)
    else:
        c62 = -1
def dcur_62():
    global c62
    global z62
    oc = c62
    z62 -= 1
    if z62:
        c62 = measure()
    else:
        c62 = -1
    return oc
def dcur_ae_62(ready):
    global c62
    global z62
    z62 -= 1
    if z62:
        c62 = measure()
        ae_62(ready)
    else:
        c62 = -1
def inc_ae_62(col, ready):
    global c62
    global z62
    z62 += 1
    c62 = col
    ae_62(ready)
def gc_62():
    return c62
def ae_63(ready):
    if c7 == c63:
        if z63 > z7:
            ready.append(E_252)
        elif z7 > z63:
            ready.append(E_30)
    if c56 == c63:
        if z63 > z56:
            ready.append(E_253)
        elif z56 > z63:
            ready.append(E_227)
    if c55 == c63:
        if z63 > z55:
            ready.append(E_254)
        elif z55 > z63:
            ready.append(E_220)
    if c62 == c63:
        if z63 > z62:
            ready.append(E_255)
        elif z62 > z63:
            ready.append(E_249)
def dae_63(d, ready):
    global c63
    global z63
    z63 -= 1
    if z63:
        c63 = measure(d)
        ae_63(ready)
    else:
        c63 = -1
def dcur_63():
    global c63
    global z63
    oc = c63
    z63 -= 1
    if z63:
        c63 = measure()
    else:
        c63 = -1
    return oc
def dcur_ae_63(ready):
    global c63
    global z63
    z63 -= 1
    if z63:
        c63 = measure()
        ae_63(ready)
    else:
        c63 = -1
def inc_ae_63(col, ready):
    global c63
    global z63
    z63 += 1
    c63 = col
    ae_63(ready)
def gc_63():
    return c63
DAE = (dae_0, dae_1, dae_2, dae_3, dae_4, dae_5, dae_6, dae_7, dae_8, dae_9, dae_10, dae_11, dae_12, dae_13, dae_14, dae_15, dae_16, dae_17, dae_18, dae_19, dae_20, dae_21, dae_22, dae_23, dae_24, dae_25, dae_26, dae_27, dae_28, dae_29, dae_30, dae_31, dae_32, dae_33, dae_34, dae_35, dae_36, dae_37, dae_38, dae_39, dae_40, dae_41, dae_42, dae_43, dae_44, dae_45, dae_46, dae_47, dae_48, dae_49, dae_50, dae_51, dae_52, dae_53, dae_54, dae_55, dae_56, dae_57, dae_58, dae_59, dae_60, dae_61, dae_62, dae_63)
DCUR = (dcur_0, dcur_1, dcur_2, dcur_3, dcur_4, dcur_5, dcur_6, dcur_7, dcur_8, dcur_9, dcur_10, dcur_11, dcur_12, dcur_13, dcur_14, dcur_15, dcur_16, dcur_17, dcur_18, dcur_19, dcur_20, dcur_21, dcur_22, dcur_23, dcur_24, dcur_25, dcur_26, dcur_27, dcur_28, dcur_29, dcur_30, dcur_31, dcur_32, dcur_33, dcur_34, dcur_35, dcur_36, dcur_37, dcur_38, dcur_39, dcur_40, dcur_41, dcur_42, dcur_43, dcur_44, dcur_45, dcur_46, dcur_47, dcur_48, dcur_49, dcur_50, dcur_51, dcur_52, dcur_53, dcur_54, dcur_55, dcur_56, dcur_57, dcur_58, dcur_59, dcur_60, dcur_61, dcur_62, dcur_63)
DCUR_AE = (dcur_ae_0, dcur_ae_1, dcur_ae_2, dcur_ae_3, dcur_ae_4, dcur_ae_5, dcur_ae_6, dcur_ae_7, dcur_ae_8, dcur_ae_9, dcur_ae_10, dcur_ae_11, dcur_ae_12, dcur_ae_13, dcur_ae_14, dcur_ae_15, dcur_ae_16, dcur_ae_17, dcur_ae_18, dcur_ae_19, dcur_ae_20, dcur_ae_21, dcur_ae_22, dcur_ae_23, dcur_ae_24, dcur_ae_25, dcur_ae_26, dcur_ae_27, dcur_ae_28, dcur_ae_29, dcur_ae_30, dcur_ae_31, dcur_ae_32, dcur_ae_33, dcur_ae_34, dcur_ae_35, dcur_ae_36, dcur_ae_37, dcur_ae_38, dcur_ae_39, dcur_ae_40, dcur_ae_41, dcur_ae_42, dcur_ae_43, dcur_ae_44, dcur_ae_45, dcur_ae_46, dcur_ae_47, dcur_ae_48, dcur_ae_49, dcur_ae_50, dcur_ae_51, dcur_ae_52, dcur_ae_53, dcur_ae_54, dcur_ae_55, dcur_ae_56, dcur_ae_57, dcur_ae_58, dcur_ae_59, dcur_ae_60, dcur_ae_61, dcur_ae_62, dcur_ae_63)
GC = (gc_0, gc_1, gc_2, gc_3, gc_4, gc_5, gc_6, gc_7, gc_8, gc_9, gc_10, gc_11, gc_12, gc_13, gc_14, gc_15, gc_16, gc_17, gc_18, gc_19, gc_20, gc_21, gc_22, gc_23, gc_24, gc_25, gc_26, gc_27, gc_28, gc_29, gc_30, gc_31, gc_32, gc_33, gc_34, gc_35, gc_36, gc_37, gc_38, gc_39, gc_40, gc_41, gc_42, gc_43, gc_44, gc_45, gc_46, gc_47, gc_48, gc_49, gc_50, gc_51, gc_52, gc_53, gc_54, gc_55, gc_56, gc_57, gc_58, gc_59, gc_60, gc_61, gc_62, gc_63)
E_0 = (1, North, v_0, dcur_0, dae_8, inc_ae_8)
R_0 = (North, South, dcur_8, 9)
E_1 = (1, East, v_1, dcur_0, dae_1, inc_ae_1)
R_1 = (East, West, dcur_1, 2)
E_2 = (1, South, v_2, dcur_0, dae_56, inc_ae_56)
R_2 = (South, North, dcur_56, 57)
E_3 = (1, West, v_3, dcur_0, dae_7, inc_ae_7)
R_3 = (West, East, dcur_7, 8)
E_4 = (2, North, v_4, dcur_1, dae_9, inc_ae_9)
R_4 = (North, South, dcur_9, 10)
E_5 = (2, East, v_5, dcur_1, dae_2, inc_ae_2)
R_5 = (East, West, dcur_2, 3)
E_6 = (2, South, v_6, dcur_1, dae_57, inc_ae_57)
R_6 = (South, North, dcur_57, 58)
E_7 = (2, West, v_7, dcur_1, dae_0, inc_ae_0)
R_7 = (West, East, dcur_0, 1)
E_8 = (3, North, v_8, dcur_2, dae_10, inc_ae_10)
R_8 = (North, South, dcur_10, 11)
E_9 = (3, East, v_9, dcur_2, dae_3, inc_ae_3)
R_9 = (East, West, dcur_3, 4)
E_10 = (3, South, v_10, dcur_2, dae_58, inc_ae_58)
R_10 = (South, North, dcur_58, 59)
E_11 = (3, West, v_11, dcur_2, dae_1, inc_ae_1)
R_11 = (West, East, dcur_1, 2)
E_12 = (4, North, v_12, dcur_3, dae_11, inc_ae_11)
R_12 = (North, South, dcur_11, 12)
E_13 = (4, East, v_13, dcur_3, dae_4, inc_ae_4)
R_13 = (East, West, dcur_4, 5)
E_14 = (4, South, v_14, dcur_3, dae_59, inc_ae_59)
R_14 = (South, North, dcur_59, 60)
E_15 = (4, West, v_15, dcur_3, dae_2, inc_ae_2)
R_15 = (West, East, dcur_2, 3)
E_16 = (5, North, v_16, dcur_4, dae_12, inc_ae_12)
R_16 = (North, South, dcur_12, 13)
E_17 = (5, East, v_17, dcur_4, dae_5, inc_ae_5)
R_17 = (East, West, dcur_5, 6)
E_18 = (5, South, v_18, dcur_4, dae_60, inc_ae_60)
R_18 = (South, North, dcur_60, 61)
E_19 = (5, West, v_19, dcur_4, dae_3, inc_ae_3)
R_19 = (West, East, dcur_3, 4)
E_20 = (6, North, v_20, dcur_5, dae_13, inc_ae_13)
R_20 = (North, South, dcur_13, 14)
E_21 = (6, East, v_21, dcur_5, dae_6, inc_ae_6)
R_21 = (East, West, dcur_6, 7)
E_22 = (6, South, v_22, dcur_5, dae_61, inc_ae_61)
R_22 = (South, North, dcur_61, 62)
E_23 = (6, West, v_23, dcur_5, dae_4, inc_ae_4)
R_23 = (West, East, dcur_4, 5)
E_24 = (7, North, v_24, dcur_6, dae_14, inc_ae_14)
R_24 = (North, South, dcur_14, 15)
E_25 = (7, East, v_25, dcur_6, dae_7, inc_ae_7)
R_25 = (East, West, dcur_7, 8)
E_26 = (7, South, v_26, dcur_6, dae_62, inc_ae_62)
R_26 = (South, North, dcur_62, 63)
E_27 = (7, West, v_27, dcur_6, dae_5, inc_ae_5)
R_27 = (West, East, dcur_5, 6)
E_28 = (8, North, v_28, dcur_7, dae_15, inc_ae_15)
R_28 = (North, South, dcur_15, 16)
E_29 = (8, East, v_29, dcur_7, dae_0, inc_ae_0)
R_29 = (East, West, dcur_0, 1)
E_30 = (8, South, v_30, dcur_7, dae_63, inc_ae_63)
R_30 = (South, North, dcur_63, 64)
E_31 = (8, West, v_31, dcur_7, dae_6, inc_ae_6)
R_31 = (West, East, dcur_6, 7)
E_32 = (9, North, v_32, dcur_8, dae_16, inc_ae_16)
R_32 = (North, South, dcur_16, 17)
E_33 = (9, East, v_33, dcur_8, dae_9, inc_ae_9)
R_33 = (East, West, dcur_9, 10)
E_34 = (9, South, v_34, dcur_8, dae_0, inc_ae_0)
R_34 = (South, North, dcur_0, 1)
E_35 = (9, West, v_35, dcur_8, dae_15, inc_ae_15)
R_35 = (West, East, dcur_15, 16)
E_36 = (10, North, v_36, dcur_9, dae_17, inc_ae_17)
R_36 = (North, South, dcur_17, 18)
E_37 = (10, East, v_37, dcur_9, dae_10, inc_ae_10)
R_37 = (East, West, dcur_10, 11)
E_38 = (10, South, v_38, dcur_9, dae_1, inc_ae_1)
R_38 = (South, North, dcur_1, 2)
E_39 = (10, West, v_39, dcur_9, dae_8, inc_ae_8)
R_39 = (West, East, dcur_8, 9)
E_40 = (11, North, v_40, dcur_10, dae_18, inc_ae_18)
R_40 = (North, South, dcur_18, 19)
E_41 = (11, East, v_41, dcur_10, dae_11, inc_ae_11)
R_41 = (East, West, dcur_11, 12)
E_42 = (11, South, v_42, dcur_10, dae_2, inc_ae_2)
R_42 = (South, North, dcur_2, 3)
E_43 = (11, West, v_43, dcur_10, dae_9, inc_ae_9)
R_43 = (West, East, dcur_9, 10)
E_44 = (12, North, v_44, dcur_11, dae_19, inc_ae_19)
R_44 = (North, South, dcur_19, 20)
E_45 = (12, East, v_45, dcur_11, dae_12, inc_ae_12)
R_45 = (East, West, dcur_12, 13)
E_46 = (12, South, v_46, dcur_11, dae_3, inc_ae_3)
R_46 = (South, North, dcur_3, 4)
E_47 = (12, West, v_47, dcur_11, dae_10, inc_ae_10)
R_47 = (West, East, dcur_10, 11)
E_48 = (13, North, v_48, dcur_12, dae_20, inc_ae_20)
R_48 = (North, South, dcur_20, 21)
E_49 = (13, East, v_49, dcur_12, dae_13, inc_ae_13)
R_49 = (East, West, dcur_13, 14)
E_50 = (13, South, v_50, dcur_12, dae_4, inc_ae_4)
R_50 = (South, North, dcur_4, 5)
E_51 = (13, West, v_51, dcur_12, dae_11, inc_ae_11)
R_51 = (West, East, dcur_11, 12)
E_52 = (14, North, v_52, dcur_13, dae_21, inc_ae_21)
R_52 = (North, South, dcur_21, 22)
E_53 = (14, East, v_53, dcur_13, dae_14, inc_ae_14)
R_53 = (East, West, dcur_14, 15)
E_54 = (14, South, v_54, dcur_13, dae_5, inc_ae_5)
R_54 = (South, North, dcur_5, 6)
E_55 = (14, West, v_55, dcur_13, dae_12, inc_ae_12)
R_55 = (West, East, dcur_12, 13)
E_56 = (15, North, v_56, dcur_14, dae_22, inc_ae_22)
R_56 = (North, South, dcur_22, 23)
E_57 = (15, East, v_57, dcur_14, dae_15, inc_ae_15)
R_57 = (East, West, dcur_15, 16)
E_58 = (15, South, v_58, dcur_14, dae_6, inc_ae_6)
R_58 = (South, North, dcur_6, 7)
E_59 = (15, West, v_59, dcur_14, dae_13, inc_ae_13)
R_59 = (West, East, dcur_13, 14)
E_60 = (16, North, v_60, dcur_15, dae_23, inc_ae_23)
R_60 = (North, South, dcur_23, 24)
E_61 = (16, East, v_61, dcur_15, dae_8, inc_ae_8)
R_61 = (East, West, dcur_8, 9)
E_62 = (16, South, v_62, dcur_15, dae_7, inc_ae_7)
R_62 = (South, North, dcur_7, 8)
E_63 = (16, West, v_63, dcur_15, dae_14, inc_ae_14)
R_63 = (West, East, dcur_14, 15)
E_64 = (17, North, v_64, dcur_16, dae_24, inc_ae_24)
R_64 = (North, South, dcur_24, 25)
E_65 = (17, East, v_65, dcur_16, dae_17, inc_ae_17)
R_65 = (East, West, dcur_17, 18)
E_66 = (17, South, v_66, dcur_16, dae_8, inc_ae_8)
R_66 = (South, North, dcur_8, 9)
E_67 = (17, West, v_67, dcur_16, dae_23, inc_ae_23)
R_67 = (West, East, dcur_23, 24)
E_68 = (18, North, v_68, dcur_17, dae_25, inc_ae_25)
R_68 = (North, South, dcur_25, 26)
E_69 = (18, East, v_69, dcur_17, dae_18, inc_ae_18)
R_69 = (East, West, dcur_18, 19)
E_70 = (18, South, v_70, dcur_17, dae_9, inc_ae_9)
R_70 = (South, North, dcur_9, 10)
E_71 = (18, West, v_71, dcur_17, dae_16, inc_ae_16)
R_71 = (West, East, dcur_16, 17)
E_72 = (19, North, v_72, dcur_18, dae_26, inc_ae_26)
R_72 = (North, South, dcur_26, 27)
E_73 = (19, East, v_73, dcur_18, dae_19, inc_ae_19)
R_73 = (East, West, dcur_19, 20)
E_74 = (19, South, v_74, dcur_18, dae_10, inc_ae_10)
R_74 = (South, North, dcur_10, 11)
E_75 = (19, West, v_75, dcur_18, dae_17, inc_ae_17)
R_75 = (West, East, dcur_17, 18)
E_76 = (20, North, v_76, dcur_19, dae_27, inc_ae_27)
R_76 = (North, South, dcur_27, 28)
E_77 = (20, East, v_77, dcur_19, dae_20, inc_ae_20)
R_77 = (East, West, dcur_20, 21)
E_78 = (20, South, v_78, dcur_19, dae_11, inc_ae_11)
R_78 = (South, North, dcur_11, 12)
E_79 = (20, West, v_79, dcur_19, dae_18, inc_ae_18)
R_79 = (West, East, dcur_18, 19)
E_80 = (21, North, v_80, dcur_20, dae_28, inc_ae_28)
R_80 = (North, South, dcur_28, 29)
E_81 = (21, East, v_81, dcur_20, dae_21, inc_ae_21)
R_81 = (East, West, dcur_21, 22)
E_82 = (21, South, v_82, dcur_20, dae_12, inc_ae_12)
R_82 = (South, North, dcur_12, 13)
E_83 = (21, West, v_83, dcur_20, dae_19, inc_ae_19)
R_83 = (West, East, dcur_19, 20)
E_84 = (22, North, v_84, dcur_21, dae_29, inc_ae_29)
R_84 = (North, South, dcur_29, 30)
E_85 = (22, East, v_85, dcur_21, dae_22, inc_ae_22)
R_85 = (East, West, dcur_22, 23)
E_86 = (22, South, v_86, dcur_21, dae_13, inc_ae_13)
R_86 = (South, North, dcur_13, 14)
E_87 = (22, West, v_87, dcur_21, dae_20, inc_ae_20)
R_87 = (West, East, dcur_20, 21)
E_88 = (23, North, v_88, dcur_22, dae_30, inc_ae_30)
R_88 = (North, South, dcur_30, 31)
E_89 = (23, East, v_89, dcur_22, dae_23, inc_ae_23)
R_89 = (East, West, dcur_23, 24)
E_90 = (23, South, v_90, dcur_22, dae_14, inc_ae_14)
R_90 = (South, North, dcur_14, 15)
E_91 = (23, West, v_91, dcur_22, dae_21, inc_ae_21)
R_91 = (West, East, dcur_21, 22)
E_92 = (24, North, v_92, dcur_23, dae_31, inc_ae_31)
R_92 = (North, South, dcur_31, 32)
E_93 = (24, East, v_93, dcur_23, dae_16, inc_ae_16)
R_93 = (East, West, dcur_16, 17)
E_94 = (24, South, v_94, dcur_23, dae_15, inc_ae_15)
R_94 = (South, North, dcur_15, 16)
E_95 = (24, West, v_95, dcur_23, dae_22, inc_ae_22)
R_95 = (West, East, dcur_22, 23)
E_96 = (25, North, v_96, dcur_24, dae_32, inc_ae_32)
R_96 = (North, South, dcur_32, 33)
E_97 = (25, East, v_97, dcur_24, dae_25, inc_ae_25)
R_97 = (East, West, dcur_25, 26)
E_98 = (25, South, v_98, dcur_24, dae_16, inc_ae_16)
R_98 = (South, North, dcur_16, 17)
E_99 = (25, West, v_99, dcur_24, dae_31, inc_ae_31)
R_99 = (West, East, dcur_31, 32)
E_100 = (26, North, v_100, dcur_25, dae_33, inc_ae_33)
R_100 = (North, South, dcur_33, 34)
E_101 = (26, East, v_101, dcur_25, dae_26, inc_ae_26)
R_101 = (East, West, dcur_26, 27)
E_102 = (26, South, v_102, dcur_25, dae_17, inc_ae_17)
R_102 = (South, North, dcur_17, 18)
E_103 = (26, West, v_103, dcur_25, dae_24, inc_ae_24)
R_103 = (West, East, dcur_24, 25)
E_104 = (27, North, v_104, dcur_26, dae_34, inc_ae_34)
R_104 = (North, South, dcur_34, 35)
E_105 = (27, East, v_105, dcur_26, dae_27, inc_ae_27)
R_105 = (East, West, dcur_27, 28)
E_106 = (27, South, v_106, dcur_26, dae_18, inc_ae_18)
R_106 = (South, North, dcur_18, 19)
E_107 = (27, West, v_107, dcur_26, dae_25, inc_ae_25)
R_107 = (West, East, dcur_25, 26)
E_108 = (28, North, v_108, dcur_27, dae_35, inc_ae_35)
R_108 = (North, South, dcur_35, 36)
E_109 = (28, East, v_109, dcur_27, dae_28, inc_ae_28)
R_109 = (East, West, dcur_28, 29)
E_110 = (28, South, v_110, dcur_27, dae_19, inc_ae_19)
R_110 = (South, North, dcur_19, 20)
E_111 = (28, West, v_111, dcur_27, dae_26, inc_ae_26)
R_111 = (West, East, dcur_26, 27)
E_112 = (29, North, v_112, dcur_28, dae_36, inc_ae_36)
R_112 = (North, South, dcur_36, 37)
E_113 = (29, East, v_113, dcur_28, dae_29, inc_ae_29)
R_113 = (East, West, dcur_29, 30)
E_114 = (29, South, v_114, dcur_28, dae_20, inc_ae_20)
R_114 = (South, North, dcur_20, 21)
E_115 = (29, West, v_115, dcur_28, dae_27, inc_ae_27)
R_115 = (West, East, dcur_27, 28)
E_116 = (30, North, v_116, dcur_29, dae_37, inc_ae_37)
R_116 = (North, South, dcur_37, 38)
E_117 = (30, East, v_117, dcur_29, dae_30, inc_ae_30)
R_117 = (East, West, dcur_30, 31)
E_118 = (30, South, v_118, dcur_29, dae_21, inc_ae_21)
R_118 = (South, North, dcur_21, 22)
E_119 = (30, West, v_119, dcur_29, dae_28, inc_ae_28)
R_119 = (West, East, dcur_28, 29)
E_120 = (31, North, v_120, dcur_30, dae_38, inc_ae_38)
R_120 = (North, South, dcur_38, 39)
E_121 = (31, East, v_121, dcur_30, dae_31, inc_ae_31)
R_121 = (East, West, dcur_31, 32)
E_122 = (31, South, v_122, dcur_30, dae_22, inc_ae_22)
R_122 = (South, North, dcur_22, 23)
E_123 = (31, West, v_123, dcur_30, dae_29, inc_ae_29)
R_123 = (West, East, dcur_29, 30)
E_124 = (32, North, v_124, dcur_31, dae_39, inc_ae_39)
R_124 = (North, South, dcur_39, 40)
E_125 = (32, East, v_125, dcur_31, dae_24, inc_ae_24)
R_125 = (East, West, dcur_24, 25)
E_126 = (32, South, v_126, dcur_31, dae_23, inc_ae_23)
R_126 = (South, North, dcur_23, 24)
E_127 = (32, West, v_127, dcur_31, dae_30, inc_ae_30)
R_127 = (West, East, dcur_30, 31)
E_128 = (33, North, v_128, dcur_32, dae_40, inc_ae_40)
R_128 = (North, South, dcur_40, 41)
E_129 = (33, East, v_129, dcur_32, dae_33, inc_ae_33)
R_129 = (East, West, dcur_33, 34)
E_130 = (33, South, v_130, dcur_32, dae_24, inc_ae_24)
R_130 = (South, North, dcur_24, 25)
E_131 = (33, West, v_131, dcur_32, dae_39, inc_ae_39)
R_131 = (West, East, dcur_39, 40)
E_132 = (34, North, v_132, dcur_33, dae_41, inc_ae_41)
R_132 = (North, South, dcur_41, 42)
E_133 = (34, East, v_133, dcur_33, dae_34, inc_ae_34)
R_133 = (East, West, dcur_34, 35)
E_134 = (34, South, v_134, dcur_33, dae_25, inc_ae_25)
R_134 = (South, North, dcur_25, 26)
E_135 = (34, West, v_135, dcur_33, dae_32, inc_ae_32)
R_135 = (West, East, dcur_32, 33)
E_136 = (35, North, v_136, dcur_34, dae_42, inc_ae_42)
R_136 = (North, South, dcur_42, 43)
E_137 = (35, East, v_137, dcur_34, dae_35, inc_ae_35)
R_137 = (East, West, dcur_35, 36)
E_138 = (35, South, v_138, dcur_34, dae_26, inc_ae_26)
R_138 = (South, North, dcur_26, 27)
E_139 = (35, West, v_139, dcur_34, dae_33, inc_ae_33)
R_139 = (West, East, dcur_33, 34)
E_140 = (36, North, v_140, dcur_35, dae_43, inc_ae_43)
R_140 = (North, South, dcur_43, 44)
E_141 = (36, East, v_141, dcur_35, dae_36, inc_ae_36)
R_141 = (East, West, dcur_36, 37)
E_142 = (36, South, v_142, dcur_35, dae_27, inc_ae_27)
R_142 = (South, North, dcur_27, 28)
E_143 = (36, West, v_143, dcur_35, dae_34, inc_ae_34)
R_143 = (West, East, dcur_34, 35)
E_144 = (37, North, v_144, dcur_36, dae_44, inc_ae_44)
R_144 = (North, South, dcur_44, 45)
E_145 = (37, East, v_145, dcur_36, dae_37, inc_ae_37)
R_145 = (East, West, dcur_37, 38)
E_146 = (37, South, v_146, dcur_36, dae_28, inc_ae_28)
R_146 = (South, North, dcur_28, 29)
E_147 = (37, West, v_147, dcur_36, dae_35, inc_ae_35)
R_147 = (West, East, dcur_35, 36)
E_148 = (38, North, v_148, dcur_37, dae_45, inc_ae_45)
R_148 = (North, South, dcur_45, 46)
E_149 = (38, East, v_149, dcur_37, dae_38, inc_ae_38)
R_149 = (East, West, dcur_38, 39)
E_150 = (38, South, v_150, dcur_37, dae_29, inc_ae_29)
R_150 = (South, North, dcur_29, 30)
E_151 = (38, West, v_151, dcur_37, dae_36, inc_ae_36)
R_151 = (West, East, dcur_36, 37)
E_152 = (39, North, v_152, dcur_38, dae_46, inc_ae_46)
R_152 = (North, South, dcur_46, 47)
E_153 = (39, East, v_153, dcur_38, dae_39, inc_ae_39)
R_153 = (East, West, dcur_39, 40)
E_154 = (39, South, v_154, dcur_38, dae_30, inc_ae_30)
R_154 = (South, North, dcur_30, 31)
E_155 = (39, West, v_155, dcur_38, dae_37, inc_ae_37)
R_155 = (West, East, dcur_37, 38)
E_156 = (40, North, v_156, dcur_39, dae_47, inc_ae_47)
R_156 = (North, South, dcur_47, 48)
E_157 = (40, East, v_157, dcur_39, dae_32, inc_ae_32)
R_157 = (East, West, dcur_32, 33)
E_158 = (40, South, v_158, dcur_39, dae_31, inc_ae_31)
R_158 = (South, North, dcur_31, 32)
E_159 = (40, West, v_159, dcur_39, dae_38, inc_ae_38)
R_159 = (West, East, dcur_38, 39)
E_160 = (41, North, v_160, dcur_40, dae_48, inc_ae_48)
R_160 = (North, South, dcur_48, 49)
E_161 = (41, East, v_161, dcur_40, dae_41, inc_ae_41)
R_161 = (East, West, dcur_41, 42)
E_162 = (41, South, v_162, dcur_40, dae_32, inc_ae_32)
R_162 = (South, North, dcur_32, 33)
E_163 = (41, West, v_163, dcur_40, dae_47, inc_ae_47)
R_163 = (West, East, dcur_47, 48)
E_164 = (42, North, v_164, dcur_41, dae_49, inc_ae_49)
R_164 = (North, South, dcur_49, 50)
E_165 = (42, East, v_165, dcur_41, dae_42, inc_ae_42)
R_165 = (East, West, dcur_42, 43)
E_166 = (42, South, v_166, dcur_41, dae_33, inc_ae_33)
R_166 = (South, North, dcur_33, 34)
E_167 = (42, West, v_167, dcur_41, dae_40, inc_ae_40)
R_167 = (West, East, dcur_40, 41)
E_168 = (43, North, v_168, dcur_42, dae_50, inc_ae_50)
R_168 = (North, South, dcur_50, 51)
E_169 = (43, East, v_169, dcur_42, dae_43, inc_ae_43)
R_169 = (East, West, dcur_43, 44)
E_170 = (43, South, v_170, dcur_42, dae_34, inc_ae_34)
R_170 = (South, North, dcur_34, 35)
E_171 = (43, West, v_171, dcur_42, dae_41, inc_ae_41)
R_171 = (West, East, dcur_41, 42)
E_172 = (44, North, v_172, dcur_43, dae_51, inc_ae_51)
R_172 = (North, South, dcur_51, 52)
E_173 = (44, East, v_173, dcur_43, dae_44, inc_ae_44)
R_173 = (East, West, dcur_44, 45)
E_174 = (44, South, v_174, dcur_43, dae_35, inc_ae_35)
R_174 = (South, North, dcur_35, 36)
E_175 = (44, West, v_175, dcur_43, dae_42, inc_ae_42)
R_175 = (West, East, dcur_42, 43)
E_176 = (45, North, v_176, dcur_44, dae_52, inc_ae_52)
R_176 = (North, South, dcur_52, 53)
E_177 = (45, East, v_177, dcur_44, dae_45, inc_ae_45)
R_177 = (East, West, dcur_45, 46)
E_178 = (45, South, v_178, dcur_44, dae_36, inc_ae_36)
R_178 = (South, North, dcur_36, 37)
E_179 = (45, West, v_179, dcur_44, dae_43, inc_ae_43)
R_179 = (West, East, dcur_43, 44)
E_180 = (46, North, v_180, dcur_45, dae_53, inc_ae_53)
R_180 = (North, South, dcur_53, 54)
E_181 = (46, East, v_181, dcur_45, dae_46, inc_ae_46)
R_181 = (East, West, dcur_46, 47)
E_182 = (46, South, v_182, dcur_45, dae_37, inc_ae_37)
R_182 = (South, North, dcur_37, 38)
E_183 = (46, West, v_183, dcur_45, dae_44, inc_ae_44)
R_183 = (West, East, dcur_44, 45)
E_184 = (47, North, v_184, dcur_46, dae_54, inc_ae_54)
R_184 = (North, South, dcur_54, 55)
E_185 = (47, East, v_185, dcur_46, dae_47, inc_ae_47)
R_185 = (East, West, dcur_47, 48)
E_186 = (47, South, v_186, dcur_46, dae_38, inc_ae_38)
R_186 = (South, North, dcur_38, 39)
E_187 = (47, West, v_187, dcur_46, dae_45, inc_ae_45)
R_187 = (West, East, dcur_45, 46)
E_188 = (48, North, v_188, dcur_47, dae_55, inc_ae_55)
R_188 = (North, South, dcur_55, 56)
E_189 = (48, East, v_189, dcur_47, dae_40, inc_ae_40)
R_189 = (East, West, dcur_40, 41)
E_190 = (48, South, v_190, dcur_47, dae_39, inc_ae_39)
R_190 = (South, North, dcur_39, 40)
E_191 = (48, West, v_191, dcur_47, dae_46, inc_ae_46)
R_191 = (West, East, dcur_46, 47)
E_192 = (49, North, v_192, dcur_48, dae_56, inc_ae_56)
R_192 = (North, South, dcur_56, 57)
E_193 = (49, East, v_193, dcur_48, dae_49, inc_ae_49)
R_193 = (East, West, dcur_49, 50)
E_194 = (49, South, v_194, dcur_48, dae_40, inc_ae_40)
R_194 = (South, North, dcur_40, 41)
E_195 = (49, West, v_195, dcur_48, dae_55, inc_ae_55)
R_195 = (West, East, dcur_55, 56)
E_196 = (50, North, v_196, dcur_49, dae_57, inc_ae_57)
R_196 = (North, South, dcur_57, 58)
E_197 = (50, East, v_197, dcur_49, dae_50, inc_ae_50)
R_197 = (East, West, dcur_50, 51)
E_198 = (50, South, v_198, dcur_49, dae_41, inc_ae_41)
R_198 = (South, North, dcur_41, 42)
E_199 = (50, West, v_199, dcur_49, dae_48, inc_ae_48)
R_199 = (West, East, dcur_48, 49)
E_200 = (51, North, v_200, dcur_50, dae_58, inc_ae_58)
R_200 = (North, South, dcur_58, 59)
E_201 = (51, East, v_201, dcur_50, dae_51, inc_ae_51)
R_201 = (East, West, dcur_51, 52)
E_202 = (51, South, v_202, dcur_50, dae_42, inc_ae_42)
R_202 = (South, North, dcur_42, 43)
E_203 = (51, West, v_203, dcur_50, dae_49, inc_ae_49)
R_203 = (West, East, dcur_49, 50)
E_204 = (52, North, v_204, dcur_51, dae_59, inc_ae_59)
R_204 = (North, South, dcur_59, 60)
E_205 = (52, East, v_205, dcur_51, dae_52, inc_ae_52)
R_205 = (East, West, dcur_52, 53)
E_206 = (52, South, v_206, dcur_51, dae_43, inc_ae_43)
R_206 = (South, North, dcur_43, 44)
E_207 = (52, West, v_207, dcur_51, dae_50, inc_ae_50)
R_207 = (West, East, dcur_50, 51)
E_208 = (53, North, v_208, dcur_52, dae_60, inc_ae_60)
R_208 = (North, South, dcur_60, 61)
E_209 = (53, East, v_209, dcur_52, dae_53, inc_ae_53)
R_209 = (East, West, dcur_53, 54)
E_210 = (53, South, v_210, dcur_52, dae_44, inc_ae_44)
R_210 = (South, North, dcur_44, 45)
E_211 = (53, West, v_211, dcur_52, dae_51, inc_ae_51)
R_211 = (West, East, dcur_51, 52)
E_212 = (54, North, v_212, dcur_53, dae_61, inc_ae_61)
R_212 = (North, South, dcur_61, 62)
E_213 = (54, East, v_213, dcur_53, dae_54, inc_ae_54)
R_213 = (East, West, dcur_54, 55)
E_214 = (54, South, v_214, dcur_53, dae_45, inc_ae_45)
R_214 = (South, North, dcur_45, 46)
E_215 = (54, West, v_215, dcur_53, dae_52, inc_ae_52)
R_215 = (West, East, dcur_52, 53)
E_216 = (55, North, v_216, dcur_54, dae_62, inc_ae_62)
R_216 = (North, South, dcur_62, 63)
E_217 = (55, East, v_217, dcur_54, dae_55, inc_ae_55)
R_217 = (East, West, dcur_55, 56)
E_218 = (55, South, v_218, dcur_54, dae_46, inc_ae_46)
R_218 = (South, North, dcur_46, 47)
E_219 = (55, West, v_219, dcur_54, dae_53, inc_ae_53)
R_219 = (West, East, dcur_53, 54)
E_220 = (56, North, v_220, dcur_55, dae_63, inc_ae_63)
R_220 = (North, South, dcur_63, 64)
E_221 = (56, East, v_221, dcur_55, dae_48, inc_ae_48)
R_221 = (East, West, dcur_48, 49)
E_222 = (56, South, v_222, dcur_55, dae_47, inc_ae_47)
R_222 = (South, North, dcur_47, 48)
E_223 = (56, West, v_223, dcur_55, dae_54, inc_ae_54)
R_223 = (West, East, dcur_54, 55)
E_224 = (57, North, v_224, dcur_56, dae_0, inc_ae_0)
R_224 = (North, South, dcur_0, 1)
E_225 = (57, East, v_225, dcur_56, dae_57, inc_ae_57)
R_225 = (East, West, dcur_57, 58)
E_226 = (57, South, v_226, dcur_56, dae_48, inc_ae_48)
R_226 = (South, North, dcur_48, 49)
E_227 = (57, West, v_227, dcur_56, dae_63, inc_ae_63)
R_227 = (West, East, dcur_63, 64)
E_228 = (58, North, v_228, dcur_57, dae_1, inc_ae_1)
R_228 = (North, South, dcur_1, 2)
E_229 = (58, East, v_229, dcur_57, dae_58, inc_ae_58)
R_229 = (East, West, dcur_58, 59)
E_230 = (58, South, v_230, dcur_57, dae_49, inc_ae_49)
R_230 = (South, North, dcur_49, 50)
E_231 = (58, West, v_231, dcur_57, dae_56, inc_ae_56)
R_231 = (West, East, dcur_56, 57)
E_232 = (59, North, v_232, dcur_58, dae_2, inc_ae_2)
R_232 = (North, South, dcur_2, 3)
E_233 = (59, East, v_233, dcur_58, dae_59, inc_ae_59)
R_233 = (East, West, dcur_59, 60)
E_234 = (59, South, v_234, dcur_58, dae_50, inc_ae_50)
R_234 = (South, North, dcur_50, 51)
E_235 = (59, West, v_235, dcur_58, dae_57, inc_ae_57)
R_235 = (West, East, dcur_57, 58)
E_236 = (60, North, v_236, dcur_59, dae_3, inc_ae_3)
R_236 = (North, South, dcur_3, 4)
E_237 = (60, East, v_237, dcur_59, dae_60, inc_ae_60)
R_237 = (East, West, dcur_60, 61)
E_238 = (60, South, v_238, dcur_59, dae_51, inc_ae_51)
R_238 = (South, North, dcur_51, 52)
E_239 = (60, West, v_239, dcur_59, dae_58, inc_ae_58)
R_239 = (West, East, dcur_58, 59)
E_240 = (61, North, v_240, dcur_60, dae_4, inc_ae_4)
R_240 = (North, South, dcur_4, 5)
E_241 = (61, East, v_241, dcur_60, dae_61, inc_ae_61)
R_241 = (East, West, dcur_61, 62)
E_242 = (61, South, v_242, dcur_60, dae_52, inc_ae_52)
R_242 = (South, North, dcur_52, 53)
E_243 = (61, West, v_243, dcur_60, dae_59, inc_ae_59)
R_243 = (West, East, dcur_59, 60)
E_244 = (62, North, v_244, dcur_61, dae_5, inc_ae_5)
R_244 = (North, South, dcur_5, 6)
E_245 = (62, East, v_245, dcur_61, dae_62, inc_ae_62)
R_245 = (East, West, dcur_62, 63)
E_246 = (62, South, v_246, dcur_61, dae_53, inc_ae_53)
R_246 = (South, North, dcur_53, 54)
E_247 = (62, West, v_247, dcur_61, dae_60, inc_ae_60)
R_247 = (West, East, dcur_60, 61)
E_248 = (63, North, v_248, dcur_62, dae_6, inc_ae_6)
R_248 = (North, South, dcur_6, 7)
E_249 = (63, East, v_249, dcur_62, dae_63, inc_ae_63)
R_249 = (East, West, dcur_63, 64)
E_250 = (63, South, v_250, dcur_62, dae_54, inc_ae_54)
R_250 = (South, North, dcur_54, 55)
E_251 = (63, West, v_251, dcur_62, dae_61, inc_ae_61)
R_251 = (West, East, dcur_61, 62)
E_252 = (64, North, v_252, dcur_63, dae_7, inc_ae_7)
R_252 = (North, South, dcur_7, 8)
E_253 = (64, East, v_253, dcur_63, dae_56, inc_ae_56)
R_253 = (East, West, dcur_56, 57)
E_254 = (64, South, v_254, dcur_63, dae_55, inc_ae_55)
R_254 = (South, North, dcur_55, 56)
E_255 = (64, West, v_255, dcur_63, dae_62, inc_ae_62)
R_255 = (West, East, dcur_62, 63)
B_0 = (2, N0, N0, North, North, None)
B_16 = (3, N0, N0, North, South, rt_0_2)
B_1 = (2, N0, N1, North, East, None)
B_17 = (3, N0, N1, North, West, rt_1_1)
B_2 = (2, N0, N2, North, South, None)
B_18 = (3, N0, N2, North, North, rt_0_0)
B_3 = (2, N0, N3, North, West, None)
B_19 = (3, N0, N3, North, East, rt_7_1)
B_4 = (2, N1, N0, East, North, None)
B_20 = (3, N1, N0, East, South, rt_1_1)
B_5 = (2, N1, N1, East, East, None)
B_21 = (3, N1, N1, East, West, rt_2_0)
B_6 = (2, N1, N2, East, South, None)
B_22 = (3, N1, N2, East, North, rt_1_7)
B_7 = (2, N1, N3, East, West, None)
B_23 = (3, N1, N3, East, East, rt_0_0)
B_8 = (2, N2, N0, South, North, None)
B_24 = (3, N2, N0, South, South, rt_0_0)
B_9 = (2, N2, N1, South, East, None)
B_25 = (3, N2, N1, South, West, rt_1_7)
B_10 = (2, N2, N2, South, South, None)
B_26 = (3, N2, N2, South, North, rt_0_6)
B_11 = (2, N2, N3, South, West, None)
B_27 = (3, N2, N3, South, East, rt_7_7)
B_12 = (2, N3, N0, West, North, None)
B_28 = (3, N3, N0, West, South, rt_7_1)
B_13 = (2, N3, N1, West, East, None)
B_29 = (3, N3, N1, West, West, rt_0_0)
B_14 = (2, N3, N2, West, South, None)
B_30 = (3, N3, N2, West, North, rt_7_7)
B_15 = (2, N3, N3, West, West, None)
B_31 = (3, N3, N3, West, East, rt_6_0)

def uncover_field():
    global c1
    global c2
    global c3
    global c4
    global c5
    global c6
    global c7
    global c8
    global c9
    global c10
    global c11
    global c12
    global c13
    global c14
    global c15
    global c16
    global c17
    global c18
    global c19
    global c20
    global c21
    global c22
    global c23
    global c24
    global c25
    global c26
    global c27
    global c28
    global c29
    global c30
    global c31
    global c32
    global c33
    global c34
    global c35
    global c36
    global c37
    global c38
    global c39
    global c40
    global c41
    global c42
    global c43
    global c44
    global c45
    global c46
    global c47
    global c48
    global c49
    global c50
    global c51
    global c52
    global c53
    global c54
    global c55
    global c56
    global c57
    global c58
    global c59
    global c60
    global c61
    global c62
    global c63
    c8 = measure(North)
    move(East)
    c1 = measure()
    c2 = measure(East)
    move(North)
    dig()
    c9 = measure()
    c10 = measure(East)
    move(North)
    dig()
    c17 = measure()
    c18 = measure(East)
    c16 = measure(West)
    move(North)
    dig()
    c25 = measure()
    c26 = measure(East)
    c24 = measure(West)
    move(North)
    dig()
    c33 = measure()
    c34 = measure(East)
    c32 = measure(West)
    move(North)
    dig()
    c41 = measure()
    c42 = measure(East)
    c40 = measure(West)
    move(North)
    dig()
    c49 = measure()
    c50 = measure(East)
    c48 = measure(West)
    move(North)
    dig()
    c57 = measure()
    c56 = measure(West)
    move(East)
    dig()
    c58 = measure()
    move(East)
    dig()
    c59 = measure()
    c60 = measure(East)
    move(South)
    dig()
    c51 = measure()
    c52 = measure(East)
    move(South)
    dig()
    c43 = measure()
    c44 = measure(East)
    move(South)
    dig()
    c35 = measure()
    c36 = measure(East)
    move(South)
    dig()
    c27 = measure()
    c28 = measure(East)
    move(South)
    dig()
    c19 = measure()
    c20 = measure(East)
    move(South)
    dig()
    c11 = measure()
    c3 = measure(South)
    move(East)
    dig()
    c12 = measure()
    c4 = measure(South)
    move(East)
    dig()
    c13 = measure()
    c21 = measure(North)
    c5 = measure(South)
    move(East)
    dig()
    c14 = measure()
    c15 = measure(East)
    move(North)
    dig()
    c22 = measure()
    c23 = measure(East)
    move(North)
    dig()
    c30 = measure()
    c31 = measure(East)
    c29 = measure(West)
    move(North)
    dig()
    c38 = measure()
    c39 = measure(East)
    c37 = measure(West)
    move(North)
    dig()
    c46 = measure()
    c47 = measure(East)
    c45 = measure(West)
    move(North)
    dig()
    c54 = measure()
    c55 = measure(East)
    c53 = measure(West)
    move(North)
    dig()
    c62 = measure()
    c63 = measure(East)
    c61 = measure(West)
    move(North)
    dig()
    c6 = measure()
    c7 = measure(East)

def uncover_b1():
    global c1
    global c2
    global c8
    global c9
    global c10
    global c16
    global c17
    global c18
    global c24
    global c25
    global c26
    global c32
    global c33
    global c34
    global c40
    global c41
    global c42
    global c48
    global c49
    global c50
    global c56
    global c57
    c8 = measure(North)
    move(East)
    c1 = measure()
    c2 = measure(East)
    move(North)
    dig()
    c9 = measure()
    c10 = measure(East)
    move(North)
    dig()
    c17 = measure()
    c18 = measure(East)
    c16 = measure(West)
    move(North)
    dig()
    c25 = measure()
    c26 = measure(East)
    c24 = measure(West)
    move(North)
    dig()
    c33 = measure()
    c34 = measure(East)
    c32 = measure(West)
    move(North)
    dig()
    c41 = measure()
    c42 = measure(East)
    c40 = measure(West)
    move(North)
    dig()
    c49 = measure()
    c50 = measure(East)
    c48 = measure(West)
    move(North)
    dig()
    c57 = measure()
    c56 = measure(West)

def uncover_b12():
    global c1
    global c2
    global c3
    global c8
    global c9
    global c10
    global c11
    global c16
    global c17
    global c18
    global c19
    global c20
    global c24
    global c25
    global c26
    global c27
    global c28
    global c32
    global c33
    global c34
    global c35
    global c36
    global c40
    global c41
    global c42
    global c43
    global c44
    global c48
    global c49
    global c50
    global c51
    global c52
    global c56
    global c57
    global c58
    global c59
    global c60
    c8 = measure(North)
    move(East)
    c1 = measure()
    c2 = measure(East)
    move(North)
    dig()
    c9 = measure()
    c10 = measure(East)
    move(North)
    dig()
    c17 = measure()
    c18 = measure(East)
    c16 = measure(West)
    move(North)
    dig()
    c25 = measure()
    c26 = measure(East)
    c24 = measure(West)
    move(North)
    dig()
    c33 = measure()
    c34 = measure(East)
    c32 = measure(West)
    move(North)
    dig()
    c41 = measure()
    c42 = measure(East)
    c40 = measure(West)
    move(North)
    dig()
    c49 = measure()
    c50 = measure(East)
    c48 = measure(West)
    move(North)
    dig()
    c57 = measure()
    c56 = measure(West)
    move(East)
    dig()
    c58 = measure()
    move(East)
    dig()
    c59 = measure()
    c60 = measure(East)
    move(South)
    dig()
    c51 = measure()
    c52 = measure(East)
    move(South)
    dig()
    c43 = measure()
    c44 = measure(East)
    move(South)
    dig()
    c35 = measure()
    c36 = measure(East)
    move(South)
    dig()
    c27 = measure()
    c28 = measure(East)
    move(South)
    dig()
    c19 = measure()
    c20 = measure(East)
    move(South)
    dig()
    c11 = measure()
    c3 = measure(South)

def expand_b2(bottom_z, h, ready):
    global c3
    global z3
    global c11
    global z11
    global c19
    global z19
    global c20
    global z20
    global c27
    global z27
    global c28
    global z28
    global c35
    global z35
    global c36
    global z36
    global c43
    global z43
    global c44
    global z44
    global c51
    global z51
    global c52
    global z52
    global c58
    global z58
    global c59
    global z59
    global c60
    global z60
    dig()
    z58 = bottom_z - get_pos_z()
    c58 = measure()
    move(East)
    dig()
    z59 = bottom_z - get_pos_z()
    c59 = measure()
    c60 = measure(East)
    z60 = h
    move(South)
    dig()
    z51 = bottom_z - get_pos_z()
    c51 = measure()
    c52 = measure(East)
    z52 = h
    move(South)
    dig()
    z43 = bottom_z - get_pos_z()
    c43 = measure()
    c44 = measure(East)
    z44 = h
    move(South)
    dig()
    z35 = bottom_z - get_pos_z()
    c35 = measure()
    c36 = measure(East)
    z36 = h
    move(South)
    dig()
    z27 = bottom_z - get_pos_z()
    c27 = measure()
    c28 = measure(East)
    z28 = h
    move(South)
    dig()
    z19 = bottom_z - get_pos_z()
    c19 = measure()
    c20 = measure(East)
    z20 = h
    move(South)
    dig()
    z11 = bottom_z - get_pos_z()
    c11 = measure()
    c3 = measure(South)
    z3 = h
    if z2 + 3 < z3:
        z3 = z2 + 3
    ae_3(ready)
    ae_11(ready)
    ae_19(ready)
    ae_20(ready)
    ae_27(ready)
    ae_28(ready)
    ae_35(ready)
    ae_36(ready)
    ae_43(ready)
    ae_44(ready)
    ae_51(ready)
    ae_52(ready)
    ae_58(ready)
    ae_59(ready)
    ae_60(ready)

def expand_b3(bottom_z, h, ready):
    global c4
    global z4
    global c5
    global z5
    global c6
    global z6
    global c7
    global z7
    global c12
    global z12
    global c13
    global z13
    global c14
    global z14
    global c15
    global z15
    global c21
    global z21
    global c22
    global z22
    global c23
    global z23
    global c29
    global z29
    global c30
    global z30
    global c31
    global z31
    global c37
    global z37
    global c38
    global z38
    global c39
    global z39
    global c45
    global z45
    global c46
    global z46
    global c47
    global z47
    global c53
    global z53
    global c54
    global z54
    global c55
    global z55
    global c61
    global z61
    global c62
    global z62
    global c63
    global z63
    dig()
    z12 = bottom_z - get_pos_z()
    c12 = measure()
    c4 = measure(South)
    z4 = h
    if z3 + 3 < z4:
        z4 = z3 + 3
    move(East)
    dig()
    z13 = bottom_z - get_pos_z()
    c13 = measure()
    c21 = measure(North)
    z21 = h
    if z20 + 3 < z21:
        z21 = z20 + 3
    c5 = measure(South)
    z5 = h
    move(East)
    dig()
    z14 = bottom_z - get_pos_z()
    c14 = measure()
    c15 = measure(East)
    z15 = h
    move(North)
    dig()
    z22 = bottom_z - get_pos_z()
    c22 = measure()
    c23 = measure(East)
    z23 = h
    move(North)
    dig()
    z30 = bottom_z - get_pos_z()
    c30 = measure()
    c31 = measure(East)
    z31 = h
    c29 = measure(West)
    z29 = h
    if z28 + 3 < z29:
        z29 = z28 + 3
    move(North)
    dig()
    z38 = bottom_z - get_pos_z()
    c38 = measure()
    c39 = measure(East)
    z39 = h
    c37 = measure(West)
    z37 = h
    if z36 + 3 < z37:
        z37 = z36 + 3
    move(North)
    dig()
    z46 = bottom_z - get_pos_z()
    c46 = measure()
    c47 = measure(East)
    z47 = h
    c45 = measure(West)
    z45 = h
    if z44 + 3 < z45:
        z45 = z44 + 3
    move(North)
    dig()
    z54 = bottom_z - get_pos_z()
    c54 = measure()
    c55 = measure(East)
    z55 = h
    c53 = measure(West)
    z53 = h
    if z52 + 3 < z53:
        z53 = z52 + 3
    move(North)
    dig()
    z62 = bottom_z - get_pos_z()
    c62 = measure()
    c63 = measure(East)
    z63 = h
    c61 = measure(West)
    z61 = h
    if z60 + 3 < z61:
        z61 = z60 + 3
    move(North)
    dig()
    z6 = bottom_z - get_pos_z()
    c6 = measure()
    c7 = measure(East)
    z7 = h
    ae_4(ready)
    ae_5(ready)
    ae_6(ready)
    ae_7(ready)
    ae_12(ready)
    ae_13(ready)
    ae_14(ready)
    ae_15(ready)
    ae_21(ready)
    ae_22(ready)
    ae_23(ready)
    ae_29(ready)
    ae_30(ready)
    ae_31(ready)
    ae_37(ready)
    ae_38(ready)
    ae_39(ready)
    ae_45(ready)
    ae_46(ready)
    ae_47(ready)
    ae_53(ready)
    ae_54(ready)
    ae_55(ready)
    ae_61(ready)
    ae_62(ready)
    ae_63(ready)

def init_ready(ready):
    if c9 == c1:
        ready.append(E_38)
    if c2 == c1:
        ready.append(E_11)
    if c3 == c11:
        ready.append(E_12)
    if c4 == c12:
        ready.append(E_16)
    if c5 == c13:
        ready.append(E_20)
    if c5 == c6:
        ready.append(E_21)
    if c7 == c6:
        ready.append(E_31)
    if c16 == c8:
        ready.append(E_66)
    if c9 == c8:
        ready.append(E_39)
    if c10 == c9:
        ready.append(E_43)
    if c10 == c11:
        ready.append(E_41)
    if c20 == c12:
        ready.append(E_82)
    if c21 == c13:
        ready.append(E_86)
    if c15 == c14:
        ready.append(E_63)
    if c15 == c8:
        ready.append(E_61)
    if c16 == c17:
        ready.append(E_65)
    if c18 == c17:
        ready.append(E_75)
    if c18 == c19:
        ready.append(E_73)
    if c20 == c19:
        ready.append(E_83)
    if c21 == c22:
        ready.append(E_85)
    if c23 == c22:
        ready.append(E_95)
    if c24 == c25:
        ready.append(E_97)
    if c26 == c25:
        ready.append(E_107)
    if c26 == c27:
        ready.append(E_105)
    if c28 == c27:
        ready.append(E_115)
    if c29 == c30:
        ready.append(E_117)
    if c31 == c30:
        ready.append(E_127)
    if c32 == c33:
        ready.append(E_129)
    if c34 == c33:
        ready.append(E_139)
    if c34 == c35:
        ready.append(E_137)
    if c36 == c35:
        ready.append(E_147)
    if c37 == c38:
        ready.append(E_149)
    if c39 == c38:
        ready.append(E_159)
    if c40 == c41:
        ready.append(E_161)
    if c42 == c41:
        ready.append(E_171)
    if c42 == c43:
        ready.append(E_169)
    if c44 == c43:
        ready.append(E_179)
    if c45 == c46:
        ready.append(E_181)
    if c47 == c46:
        ready.append(E_191)
    if c48 == c49:
        ready.append(E_193)
    if c50 == c49:
        ready.append(E_203)
    if c50 == c58:
        ready.append(E_200)
    if c50 == c51:
        ready.append(E_201)
    if c52 == c51:
        ready.append(E_211)
    if c53 == c54:
        ready.append(E_213)
    if c55 == c54:
        ready.append(E_223)
    if c56 == c57:
        ready.append(E_225)
    if c57 == c1:
        ready.append(E_228)
    if c2 == c58:
        ready.append(E_10)
    if c3 == c59:
        ready.append(E_14)
    if c60 == c59:
        ready.append(E_243)
    if c61 == c62:
        ready.append(E_245)
    if c63 == c62:
        ready.append(E_255)

def init_ready_b1(ready):
    if c9 == c1:
        ready.append(E_38)
    if c2 == c1:
        ready.append(E_11)
    if c16 == c8:
        ready.append(E_66)
    if c9 == c8:
        ready.append(E_39)
    if c10 == c9:
        ready.append(E_43)
    if c16 == c17:
        ready.append(E_65)
    if c18 == c17:
        ready.append(E_75)
    if c24 == c25:
        ready.append(E_97)
    if c26 == c25:
        ready.append(E_107)
    if c32 == c33:
        ready.append(E_129)
    if c34 == c33:
        ready.append(E_139)
    if c40 == c41:
        ready.append(E_161)
    if c42 == c41:
        ready.append(E_171)
    if c48 == c49:
        ready.append(E_193)
    if c50 == c49:
        ready.append(E_203)
    if c56 == c57:
        ready.append(E_225)
    if c57 == c1:
        ready.append(E_228)

def init_ready_b2(ready):
    if c9 == c1:
        ready.append(E_38)
    if c2 == c1:
        ready.append(E_11)
    if c3 == c11:
        ready.append(E_12)
    if c16 == c8:
        ready.append(E_66)
    if c9 == c8:
        ready.append(E_39)
    if c10 == c9:
        ready.append(E_43)
    if c10 == c11:
        ready.append(E_41)
    if c16 == c17:
        ready.append(E_65)
    if c18 == c17:
        ready.append(E_75)
    if c18 == c19:
        ready.append(E_73)
    if c20 == c19:
        ready.append(E_83)
    if c24 == c25:
        ready.append(E_97)
    if c26 == c25:
        ready.append(E_107)
    if c26 == c27:
        ready.append(E_105)
    if c28 == c27:
        ready.append(E_115)
    if c32 == c33:
        ready.append(E_129)
    if c34 == c33:
        ready.append(E_139)
    if c34 == c35:
        ready.append(E_137)
    if c36 == c35:
        ready.append(E_147)
    if c40 == c41:
        ready.append(E_161)
    if c42 == c41:
        ready.append(E_171)
    if c42 == c43:
        ready.append(E_169)
    if c44 == c43:
        ready.append(E_179)
    if c48 == c49:
        ready.append(E_193)
    if c50 == c49:
        ready.append(E_203)
    if c50 == c58:
        ready.append(E_200)
    if c50 == c51:
        ready.append(E_201)
    if c52 == c51:
        ready.append(E_211)
    if c56 == c57:
        ready.append(E_225)
    if c57 == c1:
        ready.append(E_228)
    if c2 == c58:
        ready.append(E_10)
    if c3 == c59:
        ready.append(E_14)
    if c60 == c59:
        ready.append(E_243)

def bf_0():
    fus = None
    if c9 == c0:
        if z8 < z0:
            if z9 <= z8:
                return B_1
            if not fus:
                if z9 >= z8 + 2:
                    fus = B_17
        if z1 < z0:
            if z9 <= z1:
                return B_4
            if not fus:
                if z9 >= z1 + 2:
                    fus = B_20
    if c15 == c0:
        if z8 < z0:
            if z15 <= z8:
                return B_3
            if not fus:
                if z15 >= z8 + 2:
                    fus = B_19
        if z7 < z0:
            if z15 <= z7:
                return B_12
            if not fus:
                if z15 >= z7 + 2:
                    fus = B_28
    if c57 == c0:
        if z1 < z0:
            if z57 <= z1:
                return B_6
            if not fus:
                if z57 >= z1 + 2:
                    fus = B_22
        if z56 < z0:
            if z57 <= z56:
                return B_9
            if not fus:
                if z57 >= z56 + 2:
                    fus = B_25
    if c63 == c0:
        if z56 < z0:
            if z63 <= z56:
                return B_11
            if not fus:
                if z63 >= z56 + 2:
                    fus = B_27
        if z7 < z0:
            if z63 <= z7:
                return B_14
            if not fus:
                if z63 >= z7 + 2:
                    fus = B_30
    if c16 == c0:
        if z8 < z0:
            if z16 <= z8:
                return B_0
            if not fus:
                if z16 >= z8 + 2:
                    fus = B_16
    if c2 == c0:
        if z1 < z0:
            if z2 <= z1:
                return B_5
            if not fus:
                if z2 >= z1 + 2:
                    fus = B_21
    if c48 == c0:
        if z56 < z0:
            if z48 <= z56:
                return B_10
            if not fus:
                if z48 >= z56 + 2:
                    fus = B_26
    if c6 == c0:
        if z7 < z0:
            if z6 <= z7:
                return B_15
            if not fus:
                if z6 >= z7 + 2:
                    fus = B_31
    return fus

def bf_1():
    fus = None
    if c10 == c1:
        if z9 < z1:
            if z10 <= z9:
                return B_1
            if not fus:
                if z10 >= z9 + 2:
                    fus = B_17
        if z2 < z1:
            if z10 <= z2:
                return B_4
            if not fus:
                if z10 >= z2 + 2:
                    fus = B_20
    if c8 == c1:
        if z9 < z1:
            if z8 <= z9:
                return B_3
            if not fus:
                if z8 >= z9 + 2:
                    fus = B_19
        if z0 < z1:
            if z8 <= z0:
                return B_12
            if not fus:
                if z8 >= z0 + 2:
                    fus = B_28
    if c58 == c1:
        if z2 < z1:
            if z58 <= z2:
                return B_6
            if not fus:
                if z58 >= z2 + 2:
                    fus = B_22
        if z57 < z1:
            if z58 <= z57:
                return B_9
            if not fus:
                if z58 >= z57 + 2:
                    fus = B_25
    if c56 == c1:
        if z57 < z1:
            if z56 <= z57:
                return B_11
            if not fus:
                if z56 >= z57 + 2:
                    fus = B_27
        if z0 < z1:
            if z56 <= z0:
                return B_14
            if not fus:
                if z56 >= z0 + 2:
                    fus = B_30
    if c17 == c1:
        if z9 < z1:
            if z17 <= z9:
                return B_0
            if not fus:
                if z17 >= z9 + 2:
                    fus = B_16
    if c3 == c1:
        if z2 < z1:
            if z3 <= z2:
                return B_5
            if not fus:
                if z3 >= z2 + 2:
                    fus = B_21
    if c49 == c1:
        if z57 < z1:
            if z49 <= z57:
                return B_10
            if not fus:
                if z49 >= z57 + 2:
                    fus = B_26
    if c7 == c1:
        if z0 < z1:
            if z7 <= z0:
                return B_15
            if not fus:
                if z7 >= z0 + 2:
                    fus = B_31
    return fus

def bf_2():
    fus = None
    if c11 == c2:
        if z10 < z2:
            if z11 <= z10:
                return B_1
            if not fus:
                if z11 >= z10 + 2:
                    fus = B_17
        if z3 < z2:
            if z11 <= z3:
                return B_4
            if not fus:
                if z11 >= z3 + 2:
                    fus = B_20
    if c9 == c2:
        if z10 < z2:
            if z9 <= z10:
                return B_3
            if not fus:
                if z9 >= z10 + 2:
                    fus = B_19
        if z1 < z2:
            if z9 <= z1:
                return B_12
            if not fus:
                if z9 >= z1 + 2:
                    fus = B_28
    if c59 == c2:
        if z3 < z2:
            if z59 <= z3:
                return B_6
            if not fus:
                if z59 >= z3 + 2:
                    fus = B_22
        if z58 < z2:
            if z59 <= z58:
                return B_9
            if not fus:
                if z59 >= z58 + 2:
                    fus = B_25
    if c57 == c2:
        if z58 < z2:
            if z57 <= z58:
                return B_11
            if not fus:
                if z57 >= z58 + 2:
                    fus = B_27
        if z1 < z2:
            if z57 <= z1:
                return B_14
            if not fus:
                if z57 >= z1 + 2:
                    fus = B_30
    if c18 == c2:
        if z10 < z2:
            if z18 <= z10:
                return B_0
            if not fus:
                if z18 >= z10 + 2:
                    fus = B_16
    if c4 == c2:
        if z3 < z2:
            if z4 <= z3:
                return B_5
            if not fus:
                if z4 >= z3 + 2:
                    fus = B_21
    if c50 == c2:
        if z58 < z2:
            if z50 <= z58:
                return B_10
            if not fus:
                if z50 >= z58 + 2:
                    fus = B_26
    if c0 == c2:
        if z1 < z2:
            if z0 <= z1:
                return B_15
            if not fus:
                if z0 >= z1 + 2:
                    fus = B_31
    return fus

def bf_3():
    fus = None
    if c12 == c3:
        if z11 < z3:
            if z12 <= z11:
                return B_1
            if not fus:
                if z12 >= z11 + 2:
                    fus = B_17
        if z4 < z3:
            if z12 <= z4:
                return B_4
            if not fus:
                if z12 >= z4 + 2:
                    fus = B_20
    if c10 == c3:
        if z11 < z3:
            if z10 <= z11:
                return B_3
            if not fus:
                if z10 >= z11 + 2:
                    fus = B_19
        if z2 < z3:
            if z10 <= z2:
                return B_12
            if not fus:
                if z10 >= z2 + 2:
                    fus = B_28
    if c60 == c3:
        if z4 < z3:
            if z60 <= z4:
                return B_6
            if not fus:
                if z60 >= z4 + 2:
                    fus = B_22
        if z59 < z3:
            if z60 <= z59:
                return B_9
            if not fus:
                if z60 >= z59 + 2:
                    fus = B_25
    if c58 == c3:
        if z59 < z3:
            if z58 <= z59:
                return B_11
            if not fus:
                if z58 >= z59 + 2:
                    fus = B_27
        if z2 < z3:
            if z58 <= z2:
                return B_14
            if not fus:
                if z58 >= z2 + 2:
                    fus = B_30
    if c19 == c3:
        if z11 < z3:
            if z19 <= z11:
                return B_0
            if not fus:
                if z19 >= z11 + 2:
                    fus = B_16
    if c5 == c3:
        if z4 < z3:
            if z5 <= z4:
                return B_5
            if not fus:
                if z5 >= z4 + 2:
                    fus = B_21
    if c51 == c3:
        if z59 < z3:
            if z51 <= z59:
                return B_10
            if not fus:
                if z51 >= z59 + 2:
                    fus = B_26
    if c1 == c3:
        if z2 < z3:
            if z1 <= z2:
                return B_15
            if not fus:
                if z1 >= z2 + 2:
                    fus = B_31
    return fus

def bf_4():
    fus = None
    if c13 == c4:
        if z12 < z4:
            if z13 <= z12:
                return B_1
            if not fus:
                if z13 >= z12 + 2:
                    fus = B_17
        if z5 < z4:
            if z13 <= z5:
                return B_4
            if not fus:
                if z13 >= z5 + 2:
                    fus = B_20
    if c11 == c4:
        if z12 < z4:
            if z11 <= z12:
                return B_3
            if not fus:
                if z11 >= z12 + 2:
                    fus = B_19
        if z3 < z4:
            if z11 <= z3:
                return B_12
            if not fus:
                if z11 >= z3 + 2:
                    fus = B_28
    if c61 == c4:
        if z5 < z4:
            if z61 <= z5:
                return B_6
            if not fus:
                if z61 >= z5 + 2:
                    fus = B_22
        if z60 < z4:
            if z61 <= z60:
                return B_9
            if not fus:
                if z61 >= z60 + 2:
                    fus = B_25
    if c59 == c4:
        if z60 < z4:
            if z59 <= z60:
                return B_11
            if not fus:
                if z59 >= z60 + 2:
                    fus = B_27
        if z3 < z4:
            if z59 <= z3:
                return B_14
            if not fus:
                if z59 >= z3 + 2:
                    fus = B_30
    if c20 == c4:
        if z12 < z4:
            if z20 <= z12:
                return B_0
            if not fus:
                if z20 >= z12 + 2:
                    fus = B_16
    if c6 == c4:
        if z5 < z4:
            if z6 <= z5:
                return B_5
            if not fus:
                if z6 >= z5 + 2:
                    fus = B_21
    if c52 == c4:
        if z60 < z4:
            if z52 <= z60:
                return B_10
            if not fus:
                if z52 >= z60 + 2:
                    fus = B_26
    if c2 == c4:
        if z3 < z4:
            if z2 <= z3:
                return B_15
            if not fus:
                if z2 >= z3 + 2:
                    fus = B_31
    return fus

def bf_5():
    fus = None
    if c14 == c5:
        if z13 < z5:
            if z14 <= z13:
                return B_1
            if not fus:
                if z14 >= z13 + 2:
                    fus = B_17
        if z6 < z5:
            if z14 <= z6:
                return B_4
            if not fus:
                if z14 >= z6 + 2:
                    fus = B_20
    if c12 == c5:
        if z13 < z5:
            if z12 <= z13:
                return B_3
            if not fus:
                if z12 >= z13 + 2:
                    fus = B_19
        if z4 < z5:
            if z12 <= z4:
                return B_12
            if not fus:
                if z12 >= z4 + 2:
                    fus = B_28
    if c62 == c5:
        if z6 < z5:
            if z62 <= z6:
                return B_6
            if not fus:
                if z62 >= z6 + 2:
                    fus = B_22
        if z61 < z5:
            if z62 <= z61:
                return B_9
            if not fus:
                if z62 >= z61 + 2:
                    fus = B_25
    if c60 == c5:
        if z61 < z5:
            if z60 <= z61:
                return B_11
            if not fus:
                if z60 >= z61 + 2:
                    fus = B_27
        if z4 < z5:
            if z60 <= z4:
                return B_14
            if not fus:
                if z60 >= z4 + 2:
                    fus = B_30
    if c21 == c5:
        if z13 < z5:
            if z21 <= z13:
                return B_0
            if not fus:
                if z21 >= z13 + 2:
                    fus = B_16
    if c7 == c5:
        if z6 < z5:
            if z7 <= z6:
                return B_5
            if not fus:
                if z7 >= z6 + 2:
                    fus = B_21
    if c53 == c5:
        if z61 < z5:
            if z53 <= z61:
                return B_10
            if not fus:
                if z53 >= z61 + 2:
                    fus = B_26
    if c3 == c5:
        if z4 < z5:
            if z3 <= z4:
                return B_15
            if not fus:
                if z3 >= z4 + 2:
                    fus = B_31
    return fus

def bf_6():
    fus = None
    if c15 == c6:
        if z14 < z6:
            if z15 <= z14:
                return B_1
            if not fus:
                if z15 >= z14 + 2:
                    fus = B_17
        if z7 < z6:
            if z15 <= z7:
                return B_4
            if not fus:
                if z15 >= z7 + 2:
                    fus = B_20
    if c13 == c6:
        if z14 < z6:
            if z13 <= z14:
                return B_3
            if not fus:
                if z13 >= z14 + 2:
                    fus = B_19
        if z5 < z6:
            if z13 <= z5:
                return B_12
            if not fus:
                if z13 >= z5 + 2:
                    fus = B_28
    if c63 == c6:
        if z7 < z6:
            if z63 <= z7:
                return B_6
            if not fus:
                if z63 >= z7 + 2:
                    fus = B_22
        if z62 < z6:
            if z63 <= z62:
                return B_9
            if not fus:
                if z63 >= z62 + 2:
                    fus = B_25
    if c61 == c6:
        if z62 < z6:
            if z61 <= z62:
                return B_11
            if not fus:
                if z61 >= z62 + 2:
                    fus = B_27
        if z5 < z6:
            if z61 <= z5:
                return B_14
            if not fus:
                if z61 >= z5 + 2:
                    fus = B_30
    if c22 == c6:
        if z14 < z6:
            if z22 <= z14:
                return B_0
            if not fus:
                if z22 >= z14 + 2:
                    fus = B_16
    if c0 == c6:
        if z7 < z6:
            if z0 <= z7:
                return B_5
            if not fus:
                if z0 >= z7 + 2:
                    fus = B_21
    if c54 == c6:
        if z62 < z6:
            if z54 <= z62:
                return B_10
            if not fus:
                if z54 >= z62 + 2:
                    fus = B_26
    if c4 == c6:
        if z5 < z6:
            if z4 <= z5:
                return B_15
            if not fus:
                if z4 >= z5 + 2:
                    fus = B_31
    return fus

def bf_7():
    fus = None
    if c8 == c7:
        if z15 < z7:
            if z8 <= z15:
                return B_1
            if not fus:
                if z8 >= z15 + 2:
                    fus = B_17
        if z0 < z7:
            if z8 <= z0:
                return B_4
            if not fus:
                if z8 >= z0 + 2:
                    fus = B_20
    if c14 == c7:
        if z15 < z7:
            if z14 <= z15:
                return B_3
            if not fus:
                if z14 >= z15 + 2:
                    fus = B_19
        if z6 < z7:
            if z14 <= z6:
                return B_12
            if not fus:
                if z14 >= z6 + 2:
                    fus = B_28
    if c56 == c7:
        if z0 < z7:
            if z56 <= z0:
                return B_6
            if not fus:
                if z56 >= z0 + 2:
                    fus = B_22
        if z63 < z7:
            if z56 <= z63:
                return B_9
            if not fus:
                if z56 >= z63 + 2:
                    fus = B_25
    if c62 == c7:
        if z63 < z7:
            if z62 <= z63:
                return B_11
            if not fus:
                if z62 >= z63 + 2:
                    fus = B_27
        if z6 < z7:
            if z62 <= z6:
                return B_14
            if not fus:
                if z62 >= z6 + 2:
                    fus = B_30
    if c23 == c7:
        if z15 < z7:
            if z23 <= z15:
                return B_0
            if not fus:
                if z23 >= z15 + 2:
                    fus = B_16
    if c1 == c7:
        if z0 < z7:
            if z1 <= z0:
                return B_5
            if not fus:
                if z1 >= z0 + 2:
                    fus = B_21
    if c55 == c7:
        if z63 < z7:
            if z55 <= z63:
                return B_10
            if not fus:
                if z55 >= z63 + 2:
                    fus = B_26
    if c5 == c7:
        if z6 < z7:
            if z5 <= z6:
                return B_15
            if not fus:
                if z5 >= z6 + 2:
                    fus = B_31
    return fus

def bf_8():
    fus = None
    if c17 == c8:
        if z16 < z8:
            if z17 <= z16:
                return B_1
            if not fus:
                if z17 >= z16 + 2:
                    fus = B_17
        if z9 < z8:
            if z17 <= z9:
                return B_4
            if not fus:
                if z17 >= z9 + 2:
                    fus = B_20
    if c23 == c8:
        if z16 < z8:
            if z23 <= z16:
                return B_3
            if not fus:
                if z23 >= z16 + 2:
                    fus = B_19
        if z15 < z8:
            if z23 <= z15:
                return B_12
            if not fus:
                if z23 >= z15 + 2:
                    fus = B_28
    if c1 == c8:
        if z9 < z8:
            if z1 <= z9:
                return B_6
            if not fus:
                if z1 >= z9 + 2:
                    fus = B_22
        if z0 < z8:
            if z1 <= z0:
                return B_9
            if not fus:
                if z1 >= z0 + 2:
                    fus = B_25
    if c7 == c8:
        if z0 < z8:
            if z7 <= z0:
                return B_11
            if not fus:
                if z7 >= z0 + 2:
                    fus = B_27
        if z15 < z8:
            if z7 <= z15:
                return B_14
            if not fus:
                if z7 >= z15 + 2:
                    fus = B_30
    if c24 == c8:
        if z16 < z8:
            if z24 <= z16:
                return B_0
            if not fus:
                if z24 >= z16 + 2:
                    fus = B_16
    if c10 == c8:
        if z9 < z8:
            if z10 <= z9:
                return B_5
            if not fus:
                if z10 >= z9 + 2:
                    fus = B_21
    if c56 == c8:
        if z0 < z8:
            if z56 <= z0:
                return B_10
            if not fus:
                if z56 >= z0 + 2:
                    fus = B_26
    if c14 == c8:
        if z15 < z8:
            if z14 <= z15:
                return B_15
            if not fus:
                if z14 >= z15 + 2:
                    fus = B_31
    return fus

def bf_9():
    fus = None
    if c18 == c9:
        if z17 < z9:
            if z18 <= z17:
                return B_1
            if not fus:
                if z18 >= z17 + 2:
                    fus = B_17
        if z10 < z9:
            if z18 <= z10:
                return B_4
            if not fus:
                if z18 >= z10 + 2:
                    fus = B_20
    if c16 == c9:
        if z17 < z9:
            if z16 <= z17:
                return B_3
            if not fus:
                if z16 >= z17 + 2:
                    fus = B_19
        if z8 < z9:
            if z16 <= z8:
                return B_12
            if not fus:
                if z16 >= z8 + 2:
                    fus = B_28
    if c2 == c9:
        if z10 < z9:
            if z2 <= z10:
                return B_6
            if not fus:
                if z2 >= z10 + 2:
                    fus = B_22
        if z1 < z9:
            if z2 <= z1:
                return B_9
            if not fus:
                if z2 >= z1 + 2:
                    fus = B_25
    if c0 == c9:
        if z1 < z9:
            if z0 <= z1:
                return B_11
            if not fus:
                if z0 >= z1 + 2:
                    fus = B_27
        if z8 < z9:
            if z0 <= z8:
                return B_14
            if not fus:
                if z0 >= z8 + 2:
                    fus = B_30
    if c25 == c9:
        if z17 < z9:
            if z25 <= z17:
                return B_0
            if not fus:
                if z25 >= z17 + 2:
                    fus = B_16
    if c11 == c9:
        if z10 < z9:
            if z11 <= z10:
                return B_5
            if not fus:
                if z11 >= z10 + 2:
                    fus = B_21
    if c57 == c9:
        if z1 < z9:
            if z57 <= z1:
                return B_10
            if not fus:
                if z57 >= z1 + 2:
                    fus = B_26
    if c15 == c9:
        if z8 < z9:
            if z15 <= z8:
                return B_15
            if not fus:
                if z15 >= z8 + 2:
                    fus = B_31
    return fus

def bf_10():
    fus = None
    if c19 == c10:
        if z18 < z10:
            if z19 <= z18:
                return B_1
            if not fus:
                if z19 >= z18 + 2:
                    fus = B_17
        if z11 < z10:
            if z19 <= z11:
                return B_4
            if not fus:
                if z19 >= z11 + 2:
                    fus = B_20
    if c17 == c10:
        if z18 < z10:
            if z17 <= z18:
                return B_3
            if not fus:
                if z17 >= z18 + 2:
                    fus = B_19
        if z9 < z10:
            if z17 <= z9:
                return B_12
            if not fus:
                if z17 >= z9 + 2:
                    fus = B_28
    if c3 == c10:
        if z11 < z10:
            if z3 <= z11:
                return B_6
            if not fus:
                if z3 >= z11 + 2:
                    fus = B_22
        if z2 < z10:
            if z3 <= z2:
                return B_9
            if not fus:
                if z3 >= z2 + 2:
                    fus = B_25
    if c1 == c10:
        if z2 < z10:
            if z1 <= z2:
                return B_11
            if not fus:
                if z1 >= z2 + 2:
                    fus = B_27
        if z9 < z10:
            if z1 <= z9:
                return B_14
            if not fus:
                if z1 >= z9 + 2:
                    fus = B_30
    if c26 == c10:
        if z18 < z10:
            if z26 <= z18:
                return B_0
            if not fus:
                if z26 >= z18 + 2:
                    fus = B_16
    if c12 == c10:
        if z11 < z10:
            if z12 <= z11:
                return B_5
            if not fus:
                if z12 >= z11 + 2:
                    fus = B_21
    if c58 == c10:
        if z2 < z10:
            if z58 <= z2:
                return B_10
            if not fus:
                if z58 >= z2 + 2:
                    fus = B_26
    if c8 == c10:
        if z9 < z10:
            if z8 <= z9:
                return B_15
            if not fus:
                if z8 >= z9 + 2:
                    fus = B_31
    return fus

def bf_11():
    fus = None
    if c20 == c11:
        if z19 < z11:
            if z20 <= z19:
                return B_1
            if not fus:
                if z20 >= z19 + 2:
                    fus = B_17
        if z12 < z11:
            if z20 <= z12:
                return B_4
            if not fus:
                if z20 >= z12 + 2:
                    fus = B_20
    if c18 == c11:
        if z19 < z11:
            if z18 <= z19:
                return B_3
            if not fus:
                if z18 >= z19 + 2:
                    fus = B_19
        if z10 < z11:
            if z18 <= z10:
                return B_12
            if not fus:
                if z18 >= z10 + 2:
                    fus = B_28
    if c4 == c11:
        if z12 < z11:
            if z4 <= z12:
                return B_6
            if not fus:
                if z4 >= z12 + 2:
                    fus = B_22
        if z3 < z11:
            if z4 <= z3:
                return B_9
            if not fus:
                if z4 >= z3 + 2:
                    fus = B_25
    if c2 == c11:
        if z3 < z11:
            if z2 <= z3:
                return B_11
            if not fus:
                if z2 >= z3 + 2:
                    fus = B_27
        if z10 < z11:
            if z2 <= z10:
                return B_14
            if not fus:
                if z2 >= z10 + 2:
                    fus = B_30
    if c27 == c11:
        if z19 < z11:
            if z27 <= z19:
                return B_0
            if not fus:
                if z27 >= z19 + 2:
                    fus = B_16
    if c13 == c11:
        if z12 < z11:
            if z13 <= z12:
                return B_5
            if not fus:
                if z13 >= z12 + 2:
                    fus = B_21
    if c59 == c11:
        if z3 < z11:
            if z59 <= z3:
                return B_10
            if not fus:
                if z59 >= z3 + 2:
                    fus = B_26
    if c9 == c11:
        if z10 < z11:
            if z9 <= z10:
                return B_15
            if not fus:
                if z9 >= z10 + 2:
                    fus = B_31
    return fus

def bf_12():
    fus = None
    if c21 == c12:
        if z20 < z12:
            if z21 <= z20:
                return B_1
            if not fus:
                if z21 >= z20 + 2:
                    fus = B_17
        if z13 < z12:
            if z21 <= z13:
                return B_4
            if not fus:
                if z21 >= z13 + 2:
                    fus = B_20
    if c19 == c12:
        if z20 < z12:
            if z19 <= z20:
                return B_3
            if not fus:
                if z19 >= z20 + 2:
                    fus = B_19
        if z11 < z12:
            if z19 <= z11:
                return B_12
            if not fus:
                if z19 >= z11 + 2:
                    fus = B_28
    if c5 == c12:
        if z13 < z12:
            if z5 <= z13:
                return B_6
            if not fus:
                if z5 >= z13 + 2:
                    fus = B_22
        if z4 < z12:
            if z5 <= z4:
                return B_9
            if not fus:
                if z5 >= z4 + 2:
                    fus = B_25
    if c3 == c12:
        if z4 < z12:
            if z3 <= z4:
                return B_11
            if not fus:
                if z3 >= z4 + 2:
                    fus = B_27
        if z11 < z12:
            if z3 <= z11:
                return B_14
            if not fus:
                if z3 >= z11 + 2:
                    fus = B_30
    if c28 == c12:
        if z20 < z12:
            if z28 <= z20:
                return B_0
            if not fus:
                if z28 >= z20 + 2:
                    fus = B_16
    if c14 == c12:
        if z13 < z12:
            if z14 <= z13:
                return B_5
            if not fus:
                if z14 >= z13 + 2:
                    fus = B_21
    if c60 == c12:
        if z4 < z12:
            if z60 <= z4:
                return B_10
            if not fus:
                if z60 >= z4 + 2:
                    fus = B_26
    if c10 == c12:
        if z11 < z12:
            if z10 <= z11:
                return B_15
            if not fus:
                if z10 >= z11 + 2:
                    fus = B_31
    return fus

def bf_13():
    fus = None
    if c22 == c13:
        if z21 < z13:
            if z22 <= z21:
                return B_1
            if not fus:
                if z22 >= z21 + 2:
                    fus = B_17
        if z14 < z13:
            if z22 <= z14:
                return B_4
            if not fus:
                if z22 >= z14 + 2:
                    fus = B_20
    if c20 == c13:
        if z21 < z13:
            if z20 <= z21:
                return B_3
            if not fus:
                if z20 >= z21 + 2:
                    fus = B_19
        if z12 < z13:
            if z20 <= z12:
                return B_12
            if not fus:
                if z20 >= z12 + 2:
                    fus = B_28
    if c6 == c13:
        if z14 < z13:
            if z6 <= z14:
                return B_6
            if not fus:
                if z6 >= z14 + 2:
                    fus = B_22
        if z5 < z13:
            if z6 <= z5:
                return B_9
            if not fus:
                if z6 >= z5 + 2:
                    fus = B_25
    if c4 == c13:
        if z5 < z13:
            if z4 <= z5:
                return B_11
            if not fus:
                if z4 >= z5 + 2:
                    fus = B_27
        if z12 < z13:
            if z4 <= z12:
                return B_14
            if not fus:
                if z4 >= z12 + 2:
                    fus = B_30
    if c29 == c13:
        if z21 < z13:
            if z29 <= z21:
                return B_0
            if not fus:
                if z29 >= z21 + 2:
                    fus = B_16
    if c15 == c13:
        if z14 < z13:
            if z15 <= z14:
                return B_5
            if not fus:
                if z15 >= z14 + 2:
                    fus = B_21
    if c61 == c13:
        if z5 < z13:
            if z61 <= z5:
                return B_10
            if not fus:
                if z61 >= z5 + 2:
                    fus = B_26
    if c11 == c13:
        if z12 < z13:
            if z11 <= z12:
                return B_15
            if not fus:
                if z11 >= z12 + 2:
                    fus = B_31
    return fus

def bf_14():
    fus = None
    if c23 == c14:
        if z22 < z14:
            if z23 <= z22:
                return B_1
            if not fus:
                if z23 >= z22 + 2:
                    fus = B_17
        if z15 < z14:
            if z23 <= z15:
                return B_4
            if not fus:
                if z23 >= z15 + 2:
                    fus = B_20
    if c21 == c14:
        if z22 < z14:
            if z21 <= z22:
                return B_3
            if not fus:
                if z21 >= z22 + 2:
                    fus = B_19
        if z13 < z14:
            if z21 <= z13:
                return B_12
            if not fus:
                if z21 >= z13 + 2:
                    fus = B_28
    if c7 == c14:
        if z15 < z14:
            if z7 <= z15:
                return B_6
            if not fus:
                if z7 >= z15 + 2:
                    fus = B_22
        if z6 < z14:
            if z7 <= z6:
                return B_9
            if not fus:
                if z7 >= z6 + 2:
                    fus = B_25
    if c5 == c14:
        if z6 < z14:
            if z5 <= z6:
                return B_11
            if not fus:
                if z5 >= z6 + 2:
                    fus = B_27
        if z13 < z14:
            if z5 <= z13:
                return B_14
            if not fus:
                if z5 >= z13 + 2:
                    fus = B_30
    if c30 == c14:
        if z22 < z14:
            if z30 <= z22:
                return B_0
            if not fus:
                if z30 >= z22 + 2:
                    fus = B_16
    if c8 == c14:
        if z15 < z14:
            if z8 <= z15:
                return B_5
            if not fus:
                if z8 >= z15 + 2:
                    fus = B_21
    if c62 == c14:
        if z6 < z14:
            if z62 <= z6:
                return B_10
            if not fus:
                if z62 >= z6 + 2:
                    fus = B_26
    if c12 == c14:
        if z13 < z14:
            if z12 <= z13:
                return B_15
            if not fus:
                if z12 >= z13 + 2:
                    fus = B_31
    return fus

def bf_15():
    fus = None
    if c16 == c15:
        if z23 < z15:
            if z16 <= z23:
                return B_1
            if not fus:
                if z16 >= z23 + 2:
                    fus = B_17
        if z8 < z15:
            if z16 <= z8:
                return B_4
            if not fus:
                if z16 >= z8 + 2:
                    fus = B_20
    if c22 == c15:
        if z23 < z15:
            if z22 <= z23:
                return B_3
            if not fus:
                if z22 >= z23 + 2:
                    fus = B_19
        if z14 < z15:
            if z22 <= z14:
                return B_12
            if not fus:
                if z22 >= z14 + 2:
                    fus = B_28
    if c0 == c15:
        if z8 < z15:
            if z0 <= z8:
                return B_6
            if not fus:
                if z0 >= z8 + 2:
                    fus = B_22
        if z7 < z15:
            if z0 <= z7:
                return B_9
            if not fus:
                if z0 >= z7 + 2:
                    fus = B_25
    if c6 == c15:
        if z7 < z15:
            if z6 <= z7:
                return B_11
            if not fus:
                if z6 >= z7 + 2:
                    fus = B_27
        if z14 < z15:
            if z6 <= z14:
                return B_14
            if not fus:
                if z6 >= z14 + 2:
                    fus = B_30
    if c31 == c15:
        if z23 < z15:
            if z31 <= z23:
                return B_0
            if not fus:
                if z31 >= z23 + 2:
                    fus = B_16
    if c9 == c15:
        if z8 < z15:
            if z9 <= z8:
                return B_5
            if not fus:
                if z9 >= z8 + 2:
                    fus = B_21
    if c63 == c15:
        if z7 < z15:
            if z63 <= z7:
                return B_10
            if not fus:
                if z63 >= z7 + 2:
                    fus = B_26
    if c13 == c15:
        if z14 < z15:
            if z13 <= z14:
                return B_15
            if not fus:
                if z13 >= z14 + 2:
                    fus = B_31
    return fus

def bf_16():
    fus = None
    if c25 == c16:
        if z24 < z16:
            if z25 <= z24:
                return B_1
            if not fus:
                if z25 >= z24 + 2:
                    fus = B_17
        if z17 < z16:
            if z25 <= z17:
                return B_4
            if not fus:
                if z25 >= z17 + 2:
                    fus = B_20
    if c31 == c16:
        if z24 < z16:
            if z31 <= z24:
                return B_3
            if not fus:
                if z31 >= z24 + 2:
                    fus = B_19
        if z23 < z16:
            if z31 <= z23:
                return B_12
            if not fus:
                if z31 >= z23 + 2:
                    fus = B_28
    if c9 == c16:
        if z17 < z16:
            if z9 <= z17:
                return B_6
            if not fus:
                if z9 >= z17 + 2:
                    fus = B_22
        if z8 < z16:
            if z9 <= z8:
                return B_9
            if not fus:
                if z9 >= z8 + 2:
                    fus = B_25
    if c15 == c16:
        if z8 < z16:
            if z15 <= z8:
                return B_11
            if not fus:
                if z15 >= z8 + 2:
                    fus = B_27
        if z23 < z16:
            if z15 <= z23:
                return B_14
            if not fus:
                if z15 >= z23 + 2:
                    fus = B_30
    if c32 == c16:
        if z24 < z16:
            if z32 <= z24:
                return B_0
            if not fus:
                if z32 >= z24 + 2:
                    fus = B_16
    if c18 == c16:
        if z17 < z16:
            if z18 <= z17:
                return B_5
            if not fus:
                if z18 >= z17 + 2:
                    fus = B_21
    if c0 == c16:
        if z8 < z16:
            if z0 <= z8:
                return B_10
            if not fus:
                if z0 >= z8 + 2:
                    fus = B_26
    if c22 == c16:
        if z23 < z16:
            if z22 <= z23:
                return B_15
            if not fus:
                if z22 >= z23 + 2:
                    fus = B_31
    return fus

def bf_17():
    fus = None
    if c26 == c17:
        if z25 < z17:
            if z26 <= z25:
                return B_1
            if not fus:
                if z26 >= z25 + 2:
                    fus = B_17
        if z18 < z17:
            if z26 <= z18:
                return B_4
            if not fus:
                if z26 >= z18 + 2:
                    fus = B_20
    if c24 == c17:
        if z25 < z17:
            if z24 <= z25:
                return B_3
            if not fus:
                if z24 >= z25 + 2:
                    fus = B_19
        if z16 < z17:
            if z24 <= z16:
                return B_12
            if not fus:
                if z24 >= z16 + 2:
                    fus = B_28
    if c10 == c17:
        if z18 < z17:
            if z10 <= z18:
                return B_6
            if not fus:
                if z10 >= z18 + 2:
                    fus = B_22
        if z9 < z17:
            if z10 <= z9:
                return B_9
            if not fus:
                if z10 >= z9 + 2:
                    fus = B_25
    if c8 == c17:
        if z9 < z17:
            if z8 <= z9:
                return B_11
            if not fus:
                if z8 >= z9 + 2:
                    fus = B_27
        if z16 < z17:
            if z8 <= z16:
                return B_14
            if not fus:
                if z8 >= z16 + 2:
                    fus = B_30
    if c33 == c17:
        if z25 < z17:
            if z33 <= z25:
                return B_0
            if not fus:
                if z33 >= z25 + 2:
                    fus = B_16
    if c19 == c17:
        if z18 < z17:
            if z19 <= z18:
                return B_5
            if not fus:
                if z19 >= z18 + 2:
                    fus = B_21
    if c1 == c17:
        if z9 < z17:
            if z1 <= z9:
                return B_10
            if not fus:
                if z1 >= z9 + 2:
                    fus = B_26
    if c23 == c17:
        if z16 < z17:
            if z23 <= z16:
                return B_15
            if not fus:
                if z23 >= z16 + 2:
                    fus = B_31
    return fus

def bf_18():
    fus = None
    if c27 == c18:
        if z26 < z18:
            if z27 <= z26:
                return B_1
            if not fus:
                if z27 >= z26 + 2:
                    fus = B_17
        if z19 < z18:
            if z27 <= z19:
                return B_4
            if not fus:
                if z27 >= z19 + 2:
                    fus = B_20
    if c25 == c18:
        if z26 < z18:
            if z25 <= z26:
                return B_3
            if not fus:
                if z25 >= z26 + 2:
                    fus = B_19
        if z17 < z18:
            if z25 <= z17:
                return B_12
            if not fus:
                if z25 >= z17 + 2:
                    fus = B_28
    if c11 == c18:
        if z19 < z18:
            if z11 <= z19:
                return B_6
            if not fus:
                if z11 >= z19 + 2:
                    fus = B_22
        if z10 < z18:
            if z11 <= z10:
                return B_9
            if not fus:
                if z11 >= z10 + 2:
                    fus = B_25
    if c9 == c18:
        if z10 < z18:
            if z9 <= z10:
                return B_11
            if not fus:
                if z9 >= z10 + 2:
                    fus = B_27
        if z17 < z18:
            if z9 <= z17:
                return B_14
            if not fus:
                if z9 >= z17 + 2:
                    fus = B_30
    if c34 == c18:
        if z26 < z18:
            if z34 <= z26:
                return B_0
            if not fus:
                if z34 >= z26 + 2:
                    fus = B_16
    if c20 == c18:
        if z19 < z18:
            if z20 <= z19:
                return B_5
            if not fus:
                if z20 >= z19 + 2:
                    fus = B_21
    if c2 == c18:
        if z10 < z18:
            if z2 <= z10:
                return B_10
            if not fus:
                if z2 >= z10 + 2:
                    fus = B_26
    if c16 == c18:
        if z17 < z18:
            if z16 <= z17:
                return B_15
            if not fus:
                if z16 >= z17 + 2:
                    fus = B_31
    return fus

def bf_19():
    fus = None
    if c28 == c19:
        if z27 < z19:
            if z28 <= z27:
                return B_1
            if not fus:
                if z28 >= z27 + 2:
                    fus = B_17
        if z20 < z19:
            if z28 <= z20:
                return B_4
            if not fus:
                if z28 >= z20 + 2:
                    fus = B_20
    if c26 == c19:
        if z27 < z19:
            if z26 <= z27:
                return B_3
            if not fus:
                if z26 >= z27 + 2:
                    fus = B_19
        if z18 < z19:
            if z26 <= z18:
                return B_12
            if not fus:
                if z26 >= z18 + 2:
                    fus = B_28
    if c12 == c19:
        if z20 < z19:
            if z12 <= z20:
                return B_6
            if not fus:
                if z12 >= z20 + 2:
                    fus = B_22
        if z11 < z19:
            if z12 <= z11:
                return B_9
            if not fus:
                if z12 >= z11 + 2:
                    fus = B_25
    if c10 == c19:
        if z11 < z19:
            if z10 <= z11:
                return B_11
            if not fus:
                if z10 >= z11 + 2:
                    fus = B_27
        if z18 < z19:
            if z10 <= z18:
                return B_14
            if not fus:
                if z10 >= z18 + 2:
                    fus = B_30
    if c35 == c19:
        if z27 < z19:
            if z35 <= z27:
                return B_0
            if not fus:
                if z35 >= z27 + 2:
                    fus = B_16
    if c21 == c19:
        if z20 < z19:
            if z21 <= z20:
                return B_5
            if not fus:
                if z21 >= z20 + 2:
                    fus = B_21
    if c3 == c19:
        if z11 < z19:
            if z3 <= z11:
                return B_10
            if not fus:
                if z3 >= z11 + 2:
                    fus = B_26
    if c17 == c19:
        if z18 < z19:
            if z17 <= z18:
                return B_15
            if not fus:
                if z17 >= z18 + 2:
                    fus = B_31
    return fus

def bf_20():
    fus = None
    if c29 == c20:
        if z28 < z20:
            if z29 <= z28:
                return B_1
            if not fus:
                if z29 >= z28 + 2:
                    fus = B_17
        if z21 < z20:
            if z29 <= z21:
                return B_4
            if not fus:
                if z29 >= z21 + 2:
                    fus = B_20
    if c27 == c20:
        if z28 < z20:
            if z27 <= z28:
                return B_3
            if not fus:
                if z27 >= z28 + 2:
                    fus = B_19
        if z19 < z20:
            if z27 <= z19:
                return B_12
            if not fus:
                if z27 >= z19 + 2:
                    fus = B_28
    if c13 == c20:
        if z21 < z20:
            if z13 <= z21:
                return B_6
            if not fus:
                if z13 >= z21 + 2:
                    fus = B_22
        if z12 < z20:
            if z13 <= z12:
                return B_9
            if not fus:
                if z13 >= z12 + 2:
                    fus = B_25
    if c11 == c20:
        if z12 < z20:
            if z11 <= z12:
                return B_11
            if not fus:
                if z11 >= z12 + 2:
                    fus = B_27
        if z19 < z20:
            if z11 <= z19:
                return B_14
            if not fus:
                if z11 >= z19 + 2:
                    fus = B_30
    if c36 == c20:
        if z28 < z20:
            if z36 <= z28:
                return B_0
            if not fus:
                if z36 >= z28 + 2:
                    fus = B_16
    if c22 == c20:
        if z21 < z20:
            if z22 <= z21:
                return B_5
            if not fus:
                if z22 >= z21 + 2:
                    fus = B_21
    if c4 == c20:
        if z12 < z20:
            if z4 <= z12:
                return B_10
            if not fus:
                if z4 >= z12 + 2:
                    fus = B_26
    if c18 == c20:
        if z19 < z20:
            if z18 <= z19:
                return B_15
            if not fus:
                if z18 >= z19 + 2:
                    fus = B_31
    return fus

def bf_21():
    fus = None
    if c30 == c21:
        if z29 < z21:
            if z30 <= z29:
                return B_1
            if not fus:
                if z30 >= z29 + 2:
                    fus = B_17
        if z22 < z21:
            if z30 <= z22:
                return B_4
            if not fus:
                if z30 >= z22 + 2:
                    fus = B_20
    if c28 == c21:
        if z29 < z21:
            if z28 <= z29:
                return B_3
            if not fus:
                if z28 >= z29 + 2:
                    fus = B_19
        if z20 < z21:
            if z28 <= z20:
                return B_12
            if not fus:
                if z28 >= z20 + 2:
                    fus = B_28
    if c14 == c21:
        if z22 < z21:
            if z14 <= z22:
                return B_6
            if not fus:
                if z14 >= z22 + 2:
                    fus = B_22
        if z13 < z21:
            if z14 <= z13:
                return B_9
            if not fus:
                if z14 >= z13 + 2:
                    fus = B_25
    if c12 == c21:
        if z13 < z21:
            if z12 <= z13:
                return B_11
            if not fus:
                if z12 >= z13 + 2:
                    fus = B_27
        if z20 < z21:
            if z12 <= z20:
                return B_14
            if not fus:
                if z12 >= z20 + 2:
                    fus = B_30
    if c37 == c21:
        if z29 < z21:
            if z37 <= z29:
                return B_0
            if not fus:
                if z37 >= z29 + 2:
                    fus = B_16
    if c23 == c21:
        if z22 < z21:
            if z23 <= z22:
                return B_5
            if not fus:
                if z23 >= z22 + 2:
                    fus = B_21
    if c5 == c21:
        if z13 < z21:
            if z5 <= z13:
                return B_10
            if not fus:
                if z5 >= z13 + 2:
                    fus = B_26
    if c19 == c21:
        if z20 < z21:
            if z19 <= z20:
                return B_15
            if not fus:
                if z19 >= z20 + 2:
                    fus = B_31
    return fus

def bf_22():
    fus = None
    if c31 == c22:
        if z30 < z22:
            if z31 <= z30:
                return B_1
            if not fus:
                if z31 >= z30 + 2:
                    fus = B_17
        if z23 < z22:
            if z31 <= z23:
                return B_4
            if not fus:
                if z31 >= z23 + 2:
                    fus = B_20
    if c29 == c22:
        if z30 < z22:
            if z29 <= z30:
                return B_3
            if not fus:
                if z29 >= z30 + 2:
                    fus = B_19
        if z21 < z22:
            if z29 <= z21:
                return B_12
            if not fus:
                if z29 >= z21 + 2:
                    fus = B_28
    if c15 == c22:
        if z23 < z22:
            if z15 <= z23:
                return B_6
            if not fus:
                if z15 >= z23 + 2:
                    fus = B_22
        if z14 < z22:
            if z15 <= z14:
                return B_9
            if not fus:
                if z15 >= z14 + 2:
                    fus = B_25
    if c13 == c22:
        if z14 < z22:
            if z13 <= z14:
                return B_11
            if not fus:
                if z13 >= z14 + 2:
                    fus = B_27
        if z21 < z22:
            if z13 <= z21:
                return B_14
            if not fus:
                if z13 >= z21 + 2:
                    fus = B_30
    if c38 == c22:
        if z30 < z22:
            if z38 <= z30:
                return B_0
            if not fus:
                if z38 >= z30 + 2:
                    fus = B_16
    if c16 == c22:
        if z23 < z22:
            if z16 <= z23:
                return B_5
            if not fus:
                if z16 >= z23 + 2:
                    fus = B_21
    if c6 == c22:
        if z14 < z22:
            if z6 <= z14:
                return B_10
            if not fus:
                if z6 >= z14 + 2:
                    fus = B_26
    if c20 == c22:
        if z21 < z22:
            if z20 <= z21:
                return B_15
            if not fus:
                if z20 >= z21 + 2:
                    fus = B_31
    return fus

def bf_23():
    fus = None
    if c24 == c23:
        if z31 < z23:
            if z24 <= z31:
                return B_1
            if not fus:
                if z24 >= z31 + 2:
                    fus = B_17
        if z16 < z23:
            if z24 <= z16:
                return B_4
            if not fus:
                if z24 >= z16 + 2:
                    fus = B_20
    if c30 == c23:
        if z31 < z23:
            if z30 <= z31:
                return B_3
            if not fus:
                if z30 >= z31 + 2:
                    fus = B_19
        if z22 < z23:
            if z30 <= z22:
                return B_12
            if not fus:
                if z30 >= z22 + 2:
                    fus = B_28
    if c8 == c23:
        if z16 < z23:
            if z8 <= z16:
                return B_6
            if not fus:
                if z8 >= z16 + 2:
                    fus = B_22
        if z15 < z23:
            if z8 <= z15:
                return B_9
            if not fus:
                if z8 >= z15 + 2:
                    fus = B_25
    if c14 == c23:
        if z15 < z23:
            if z14 <= z15:
                return B_11
            if not fus:
                if z14 >= z15 + 2:
                    fus = B_27
        if z22 < z23:
            if z14 <= z22:
                return B_14
            if not fus:
                if z14 >= z22 + 2:
                    fus = B_30
    if c39 == c23:
        if z31 < z23:
            if z39 <= z31:
                return B_0
            if not fus:
                if z39 >= z31 + 2:
                    fus = B_16
    if c17 == c23:
        if z16 < z23:
            if z17 <= z16:
                return B_5
            if not fus:
                if z17 >= z16 + 2:
                    fus = B_21
    if c7 == c23:
        if z15 < z23:
            if z7 <= z15:
                return B_10
            if not fus:
                if z7 >= z15 + 2:
                    fus = B_26
    if c21 == c23:
        if z22 < z23:
            if z21 <= z22:
                return B_15
            if not fus:
                if z21 >= z22 + 2:
                    fus = B_31
    return fus

def bf_24():
    fus = None
    if c33 == c24:
        if z32 < z24:
            if z33 <= z32:
                return B_1
            if not fus:
                if z33 >= z32 + 2:
                    fus = B_17
        if z25 < z24:
            if z33 <= z25:
                return B_4
            if not fus:
                if z33 >= z25 + 2:
                    fus = B_20
    if c39 == c24:
        if z32 < z24:
            if z39 <= z32:
                return B_3
            if not fus:
                if z39 >= z32 + 2:
                    fus = B_19
        if z31 < z24:
            if z39 <= z31:
                return B_12
            if not fus:
                if z39 >= z31 + 2:
                    fus = B_28
    if c17 == c24:
        if z25 < z24:
            if z17 <= z25:
                return B_6
            if not fus:
                if z17 >= z25 + 2:
                    fus = B_22
        if z16 < z24:
            if z17 <= z16:
                return B_9
            if not fus:
                if z17 >= z16 + 2:
                    fus = B_25
    if c23 == c24:
        if z16 < z24:
            if z23 <= z16:
                return B_11
            if not fus:
                if z23 >= z16 + 2:
                    fus = B_27
        if z31 < z24:
            if z23 <= z31:
                return B_14
            if not fus:
                if z23 >= z31 + 2:
                    fus = B_30
    if c40 == c24:
        if z32 < z24:
            if z40 <= z32:
                return B_0
            if not fus:
                if z40 >= z32 + 2:
                    fus = B_16
    if c26 == c24:
        if z25 < z24:
            if z26 <= z25:
                return B_5
            if not fus:
                if z26 >= z25 + 2:
                    fus = B_21
    if c8 == c24:
        if z16 < z24:
            if z8 <= z16:
                return B_10
            if not fus:
                if z8 >= z16 + 2:
                    fus = B_26
    if c30 == c24:
        if z31 < z24:
            if z30 <= z31:
                return B_15
            if not fus:
                if z30 >= z31 + 2:
                    fus = B_31
    return fus

def bf_25():
    fus = None
    if c34 == c25:
        if z33 < z25:
            if z34 <= z33:
                return B_1
            if not fus:
                if z34 >= z33 + 2:
                    fus = B_17
        if z26 < z25:
            if z34 <= z26:
                return B_4
            if not fus:
                if z34 >= z26 + 2:
                    fus = B_20
    if c32 == c25:
        if z33 < z25:
            if z32 <= z33:
                return B_3
            if not fus:
                if z32 >= z33 + 2:
                    fus = B_19
        if z24 < z25:
            if z32 <= z24:
                return B_12
            if not fus:
                if z32 >= z24 + 2:
                    fus = B_28
    if c18 == c25:
        if z26 < z25:
            if z18 <= z26:
                return B_6
            if not fus:
                if z18 >= z26 + 2:
                    fus = B_22
        if z17 < z25:
            if z18 <= z17:
                return B_9
            if not fus:
                if z18 >= z17 + 2:
                    fus = B_25
    if c16 == c25:
        if z17 < z25:
            if z16 <= z17:
                return B_11
            if not fus:
                if z16 >= z17 + 2:
                    fus = B_27
        if z24 < z25:
            if z16 <= z24:
                return B_14
            if not fus:
                if z16 >= z24 + 2:
                    fus = B_30
    if c41 == c25:
        if z33 < z25:
            if z41 <= z33:
                return B_0
            if not fus:
                if z41 >= z33 + 2:
                    fus = B_16
    if c27 == c25:
        if z26 < z25:
            if z27 <= z26:
                return B_5
            if not fus:
                if z27 >= z26 + 2:
                    fus = B_21
    if c9 == c25:
        if z17 < z25:
            if z9 <= z17:
                return B_10
            if not fus:
                if z9 >= z17 + 2:
                    fus = B_26
    if c31 == c25:
        if z24 < z25:
            if z31 <= z24:
                return B_15
            if not fus:
                if z31 >= z24 + 2:
                    fus = B_31
    return fus

def bf_26():
    fus = None
    if c35 == c26:
        if z34 < z26:
            if z35 <= z34:
                return B_1
            if not fus:
                if z35 >= z34 + 2:
                    fus = B_17
        if z27 < z26:
            if z35 <= z27:
                return B_4
            if not fus:
                if z35 >= z27 + 2:
                    fus = B_20
    if c33 == c26:
        if z34 < z26:
            if z33 <= z34:
                return B_3
            if not fus:
                if z33 >= z34 + 2:
                    fus = B_19
        if z25 < z26:
            if z33 <= z25:
                return B_12
            if not fus:
                if z33 >= z25 + 2:
                    fus = B_28
    if c19 == c26:
        if z27 < z26:
            if z19 <= z27:
                return B_6
            if not fus:
                if z19 >= z27 + 2:
                    fus = B_22
        if z18 < z26:
            if z19 <= z18:
                return B_9
            if not fus:
                if z19 >= z18 + 2:
                    fus = B_25
    if c17 == c26:
        if z18 < z26:
            if z17 <= z18:
                return B_11
            if not fus:
                if z17 >= z18 + 2:
                    fus = B_27
        if z25 < z26:
            if z17 <= z25:
                return B_14
            if not fus:
                if z17 >= z25 + 2:
                    fus = B_30
    if c42 == c26:
        if z34 < z26:
            if z42 <= z34:
                return B_0
            if not fus:
                if z42 >= z34 + 2:
                    fus = B_16
    if c28 == c26:
        if z27 < z26:
            if z28 <= z27:
                return B_5
            if not fus:
                if z28 >= z27 + 2:
                    fus = B_21
    if c10 == c26:
        if z18 < z26:
            if z10 <= z18:
                return B_10
            if not fus:
                if z10 >= z18 + 2:
                    fus = B_26
    if c24 == c26:
        if z25 < z26:
            if z24 <= z25:
                return B_15
            if not fus:
                if z24 >= z25 + 2:
                    fus = B_31
    return fus

def bf_27():
    fus = None
    if c36 == c27:
        if z35 < z27:
            if z36 <= z35:
                return B_1
            if not fus:
                if z36 >= z35 + 2:
                    fus = B_17
        if z28 < z27:
            if z36 <= z28:
                return B_4
            if not fus:
                if z36 >= z28 + 2:
                    fus = B_20
    if c34 == c27:
        if z35 < z27:
            if z34 <= z35:
                return B_3
            if not fus:
                if z34 >= z35 + 2:
                    fus = B_19
        if z26 < z27:
            if z34 <= z26:
                return B_12
            if not fus:
                if z34 >= z26 + 2:
                    fus = B_28
    if c20 == c27:
        if z28 < z27:
            if z20 <= z28:
                return B_6
            if not fus:
                if z20 >= z28 + 2:
                    fus = B_22
        if z19 < z27:
            if z20 <= z19:
                return B_9
            if not fus:
                if z20 >= z19 + 2:
                    fus = B_25
    if c18 == c27:
        if z19 < z27:
            if z18 <= z19:
                return B_11
            if not fus:
                if z18 >= z19 + 2:
                    fus = B_27
        if z26 < z27:
            if z18 <= z26:
                return B_14
            if not fus:
                if z18 >= z26 + 2:
                    fus = B_30
    if c43 == c27:
        if z35 < z27:
            if z43 <= z35:
                return B_0
            if not fus:
                if z43 >= z35 + 2:
                    fus = B_16
    if c29 == c27:
        if z28 < z27:
            if z29 <= z28:
                return B_5
            if not fus:
                if z29 >= z28 + 2:
                    fus = B_21
    if c11 == c27:
        if z19 < z27:
            if z11 <= z19:
                return B_10
            if not fus:
                if z11 >= z19 + 2:
                    fus = B_26
    if c25 == c27:
        if z26 < z27:
            if z25 <= z26:
                return B_15
            if not fus:
                if z25 >= z26 + 2:
                    fus = B_31
    return fus

def bf_28():
    fus = None
    if c37 == c28:
        if z36 < z28:
            if z37 <= z36:
                return B_1
            if not fus:
                if z37 >= z36 + 2:
                    fus = B_17
        if z29 < z28:
            if z37 <= z29:
                return B_4
            if not fus:
                if z37 >= z29 + 2:
                    fus = B_20
    if c35 == c28:
        if z36 < z28:
            if z35 <= z36:
                return B_3
            if not fus:
                if z35 >= z36 + 2:
                    fus = B_19
        if z27 < z28:
            if z35 <= z27:
                return B_12
            if not fus:
                if z35 >= z27 + 2:
                    fus = B_28
    if c21 == c28:
        if z29 < z28:
            if z21 <= z29:
                return B_6
            if not fus:
                if z21 >= z29 + 2:
                    fus = B_22
        if z20 < z28:
            if z21 <= z20:
                return B_9
            if not fus:
                if z21 >= z20 + 2:
                    fus = B_25
    if c19 == c28:
        if z20 < z28:
            if z19 <= z20:
                return B_11
            if not fus:
                if z19 >= z20 + 2:
                    fus = B_27
        if z27 < z28:
            if z19 <= z27:
                return B_14
            if not fus:
                if z19 >= z27 + 2:
                    fus = B_30
    if c44 == c28:
        if z36 < z28:
            if z44 <= z36:
                return B_0
            if not fus:
                if z44 >= z36 + 2:
                    fus = B_16
    if c30 == c28:
        if z29 < z28:
            if z30 <= z29:
                return B_5
            if not fus:
                if z30 >= z29 + 2:
                    fus = B_21
    if c12 == c28:
        if z20 < z28:
            if z12 <= z20:
                return B_10
            if not fus:
                if z12 >= z20 + 2:
                    fus = B_26
    if c26 == c28:
        if z27 < z28:
            if z26 <= z27:
                return B_15
            if not fus:
                if z26 >= z27 + 2:
                    fus = B_31
    return fus

def bf_29():
    fus = None
    if c38 == c29:
        if z37 < z29:
            if z38 <= z37:
                return B_1
            if not fus:
                if z38 >= z37 + 2:
                    fus = B_17
        if z30 < z29:
            if z38 <= z30:
                return B_4
            if not fus:
                if z38 >= z30 + 2:
                    fus = B_20
    if c36 == c29:
        if z37 < z29:
            if z36 <= z37:
                return B_3
            if not fus:
                if z36 >= z37 + 2:
                    fus = B_19
        if z28 < z29:
            if z36 <= z28:
                return B_12
            if not fus:
                if z36 >= z28 + 2:
                    fus = B_28
    if c22 == c29:
        if z30 < z29:
            if z22 <= z30:
                return B_6
            if not fus:
                if z22 >= z30 + 2:
                    fus = B_22
        if z21 < z29:
            if z22 <= z21:
                return B_9
            if not fus:
                if z22 >= z21 + 2:
                    fus = B_25
    if c20 == c29:
        if z21 < z29:
            if z20 <= z21:
                return B_11
            if not fus:
                if z20 >= z21 + 2:
                    fus = B_27
        if z28 < z29:
            if z20 <= z28:
                return B_14
            if not fus:
                if z20 >= z28 + 2:
                    fus = B_30
    if c45 == c29:
        if z37 < z29:
            if z45 <= z37:
                return B_0
            if not fus:
                if z45 >= z37 + 2:
                    fus = B_16
    if c31 == c29:
        if z30 < z29:
            if z31 <= z30:
                return B_5
            if not fus:
                if z31 >= z30 + 2:
                    fus = B_21
    if c13 == c29:
        if z21 < z29:
            if z13 <= z21:
                return B_10
            if not fus:
                if z13 >= z21 + 2:
                    fus = B_26
    if c27 == c29:
        if z28 < z29:
            if z27 <= z28:
                return B_15
            if not fus:
                if z27 >= z28 + 2:
                    fus = B_31
    return fus

def bf_30():
    fus = None
    if c39 == c30:
        if z38 < z30:
            if z39 <= z38:
                return B_1
            if not fus:
                if z39 >= z38 + 2:
                    fus = B_17
        if z31 < z30:
            if z39 <= z31:
                return B_4
            if not fus:
                if z39 >= z31 + 2:
                    fus = B_20
    if c37 == c30:
        if z38 < z30:
            if z37 <= z38:
                return B_3
            if not fus:
                if z37 >= z38 + 2:
                    fus = B_19
        if z29 < z30:
            if z37 <= z29:
                return B_12
            if not fus:
                if z37 >= z29 + 2:
                    fus = B_28
    if c23 == c30:
        if z31 < z30:
            if z23 <= z31:
                return B_6
            if not fus:
                if z23 >= z31 + 2:
                    fus = B_22
        if z22 < z30:
            if z23 <= z22:
                return B_9
            if not fus:
                if z23 >= z22 + 2:
                    fus = B_25
    if c21 == c30:
        if z22 < z30:
            if z21 <= z22:
                return B_11
            if not fus:
                if z21 >= z22 + 2:
                    fus = B_27
        if z29 < z30:
            if z21 <= z29:
                return B_14
            if not fus:
                if z21 >= z29 + 2:
                    fus = B_30
    if c46 == c30:
        if z38 < z30:
            if z46 <= z38:
                return B_0
            if not fus:
                if z46 >= z38 + 2:
                    fus = B_16
    if c24 == c30:
        if z31 < z30:
            if z24 <= z31:
                return B_5
            if not fus:
                if z24 >= z31 + 2:
                    fus = B_21
    if c14 == c30:
        if z22 < z30:
            if z14 <= z22:
                return B_10
            if not fus:
                if z14 >= z22 + 2:
                    fus = B_26
    if c28 == c30:
        if z29 < z30:
            if z28 <= z29:
                return B_15
            if not fus:
                if z28 >= z29 + 2:
                    fus = B_31
    return fus

def bf_31():
    fus = None
    if c32 == c31:
        if z39 < z31:
            if z32 <= z39:
                return B_1
            if not fus:
                if z32 >= z39 + 2:
                    fus = B_17
        if z24 < z31:
            if z32 <= z24:
                return B_4
            if not fus:
                if z32 >= z24 + 2:
                    fus = B_20
    if c38 == c31:
        if z39 < z31:
            if z38 <= z39:
                return B_3
            if not fus:
                if z38 >= z39 + 2:
                    fus = B_19
        if z30 < z31:
            if z38 <= z30:
                return B_12
            if not fus:
                if z38 >= z30 + 2:
                    fus = B_28
    if c16 == c31:
        if z24 < z31:
            if z16 <= z24:
                return B_6
            if not fus:
                if z16 >= z24 + 2:
                    fus = B_22
        if z23 < z31:
            if z16 <= z23:
                return B_9
            if not fus:
                if z16 >= z23 + 2:
                    fus = B_25
    if c22 == c31:
        if z23 < z31:
            if z22 <= z23:
                return B_11
            if not fus:
                if z22 >= z23 + 2:
                    fus = B_27
        if z30 < z31:
            if z22 <= z30:
                return B_14
            if not fus:
                if z22 >= z30 + 2:
                    fus = B_30
    if c47 == c31:
        if z39 < z31:
            if z47 <= z39:
                return B_0
            if not fus:
                if z47 >= z39 + 2:
                    fus = B_16
    if c25 == c31:
        if z24 < z31:
            if z25 <= z24:
                return B_5
            if not fus:
                if z25 >= z24 + 2:
                    fus = B_21
    if c15 == c31:
        if z23 < z31:
            if z15 <= z23:
                return B_10
            if not fus:
                if z15 >= z23 + 2:
                    fus = B_26
    if c29 == c31:
        if z30 < z31:
            if z29 <= z30:
                return B_15
            if not fus:
                if z29 >= z30 + 2:
                    fus = B_31
    return fus

def bf_32():
    fus = None
    if c41 == c32:
        if z40 < z32:
            if z41 <= z40:
                return B_1
            if not fus:
                if z41 >= z40 + 2:
                    fus = B_17
        if z33 < z32:
            if z41 <= z33:
                return B_4
            if not fus:
                if z41 >= z33 + 2:
                    fus = B_20
    if c47 == c32:
        if z40 < z32:
            if z47 <= z40:
                return B_3
            if not fus:
                if z47 >= z40 + 2:
                    fus = B_19
        if z39 < z32:
            if z47 <= z39:
                return B_12
            if not fus:
                if z47 >= z39 + 2:
                    fus = B_28
    if c25 == c32:
        if z33 < z32:
            if z25 <= z33:
                return B_6
            if not fus:
                if z25 >= z33 + 2:
                    fus = B_22
        if z24 < z32:
            if z25 <= z24:
                return B_9
            if not fus:
                if z25 >= z24 + 2:
                    fus = B_25
    if c31 == c32:
        if z24 < z32:
            if z31 <= z24:
                return B_11
            if not fus:
                if z31 >= z24 + 2:
                    fus = B_27
        if z39 < z32:
            if z31 <= z39:
                return B_14
            if not fus:
                if z31 >= z39 + 2:
                    fus = B_30
    if c48 == c32:
        if z40 < z32:
            if z48 <= z40:
                return B_0
            if not fus:
                if z48 >= z40 + 2:
                    fus = B_16
    if c34 == c32:
        if z33 < z32:
            if z34 <= z33:
                return B_5
            if not fus:
                if z34 >= z33 + 2:
                    fus = B_21
    if c16 == c32:
        if z24 < z32:
            if z16 <= z24:
                return B_10
            if not fus:
                if z16 >= z24 + 2:
                    fus = B_26
    if c38 == c32:
        if z39 < z32:
            if z38 <= z39:
                return B_15
            if not fus:
                if z38 >= z39 + 2:
                    fus = B_31
    return fus

def bf_33():
    fus = None
    if c42 == c33:
        if z41 < z33:
            if z42 <= z41:
                return B_1
            if not fus:
                if z42 >= z41 + 2:
                    fus = B_17
        if z34 < z33:
            if z42 <= z34:
                return B_4
            if not fus:
                if z42 >= z34 + 2:
                    fus = B_20
    if c40 == c33:
        if z41 < z33:
            if z40 <= z41:
                return B_3
            if not fus:
                if z40 >= z41 + 2:
                    fus = B_19
        if z32 < z33:
            if z40 <= z32:
                return B_12
            if not fus:
                if z40 >= z32 + 2:
                    fus = B_28
    if c26 == c33:
        if z34 < z33:
            if z26 <= z34:
                return B_6
            if not fus:
                if z26 >= z34 + 2:
                    fus = B_22
        if z25 < z33:
            if z26 <= z25:
                return B_9
            if not fus:
                if z26 >= z25 + 2:
                    fus = B_25
    if c24 == c33:
        if z25 < z33:
            if z24 <= z25:
                return B_11
            if not fus:
                if z24 >= z25 + 2:
                    fus = B_27
        if z32 < z33:
            if z24 <= z32:
                return B_14
            if not fus:
                if z24 >= z32 + 2:
                    fus = B_30
    if c49 == c33:
        if z41 < z33:
            if z49 <= z41:
                return B_0
            if not fus:
                if z49 >= z41 + 2:
                    fus = B_16
    if c35 == c33:
        if z34 < z33:
            if z35 <= z34:
                return B_5
            if not fus:
                if z35 >= z34 + 2:
                    fus = B_21
    if c17 == c33:
        if z25 < z33:
            if z17 <= z25:
                return B_10
            if not fus:
                if z17 >= z25 + 2:
                    fus = B_26
    if c39 == c33:
        if z32 < z33:
            if z39 <= z32:
                return B_15
            if not fus:
                if z39 >= z32 + 2:
                    fus = B_31
    return fus

def bf_34():
    fus = None
    if c43 == c34:
        if z42 < z34:
            if z43 <= z42:
                return B_1
            if not fus:
                if z43 >= z42 + 2:
                    fus = B_17
        if z35 < z34:
            if z43 <= z35:
                return B_4
            if not fus:
                if z43 >= z35 + 2:
                    fus = B_20
    if c41 == c34:
        if z42 < z34:
            if z41 <= z42:
                return B_3
            if not fus:
                if z41 >= z42 + 2:
                    fus = B_19
        if z33 < z34:
            if z41 <= z33:
                return B_12
            if not fus:
                if z41 >= z33 + 2:
                    fus = B_28
    if c27 == c34:
        if z35 < z34:
            if z27 <= z35:
                return B_6
            if not fus:
                if z27 >= z35 + 2:
                    fus = B_22
        if z26 < z34:
            if z27 <= z26:
                return B_9
            if not fus:
                if z27 >= z26 + 2:
                    fus = B_25
    if c25 == c34:
        if z26 < z34:
            if z25 <= z26:
                return B_11
            if not fus:
                if z25 >= z26 + 2:
                    fus = B_27
        if z33 < z34:
            if z25 <= z33:
                return B_14
            if not fus:
                if z25 >= z33 + 2:
                    fus = B_30
    if c50 == c34:
        if z42 < z34:
            if z50 <= z42:
                return B_0
            if not fus:
                if z50 >= z42 + 2:
                    fus = B_16
    if c36 == c34:
        if z35 < z34:
            if z36 <= z35:
                return B_5
            if not fus:
                if z36 >= z35 + 2:
                    fus = B_21
    if c18 == c34:
        if z26 < z34:
            if z18 <= z26:
                return B_10
            if not fus:
                if z18 >= z26 + 2:
                    fus = B_26
    if c32 == c34:
        if z33 < z34:
            if z32 <= z33:
                return B_15
            if not fus:
                if z32 >= z33 + 2:
                    fus = B_31
    return fus

def bf_35():
    fus = None
    if c44 == c35:
        if z43 < z35:
            if z44 <= z43:
                return B_1
            if not fus:
                if z44 >= z43 + 2:
                    fus = B_17
        if z36 < z35:
            if z44 <= z36:
                return B_4
            if not fus:
                if z44 >= z36 + 2:
                    fus = B_20
    if c42 == c35:
        if z43 < z35:
            if z42 <= z43:
                return B_3
            if not fus:
                if z42 >= z43 + 2:
                    fus = B_19
        if z34 < z35:
            if z42 <= z34:
                return B_12
            if not fus:
                if z42 >= z34 + 2:
                    fus = B_28
    if c28 == c35:
        if z36 < z35:
            if z28 <= z36:
                return B_6
            if not fus:
                if z28 >= z36 + 2:
                    fus = B_22
        if z27 < z35:
            if z28 <= z27:
                return B_9
            if not fus:
                if z28 >= z27 + 2:
                    fus = B_25
    if c26 == c35:
        if z27 < z35:
            if z26 <= z27:
                return B_11
            if not fus:
                if z26 >= z27 + 2:
                    fus = B_27
        if z34 < z35:
            if z26 <= z34:
                return B_14
            if not fus:
                if z26 >= z34 + 2:
                    fus = B_30
    if c51 == c35:
        if z43 < z35:
            if z51 <= z43:
                return B_0
            if not fus:
                if z51 >= z43 + 2:
                    fus = B_16
    if c37 == c35:
        if z36 < z35:
            if z37 <= z36:
                return B_5
            if not fus:
                if z37 >= z36 + 2:
                    fus = B_21
    if c19 == c35:
        if z27 < z35:
            if z19 <= z27:
                return B_10
            if not fus:
                if z19 >= z27 + 2:
                    fus = B_26
    if c33 == c35:
        if z34 < z35:
            if z33 <= z34:
                return B_15
            if not fus:
                if z33 >= z34 + 2:
                    fus = B_31
    return fus

def bf_36():
    fus = None
    if c45 == c36:
        if z44 < z36:
            if z45 <= z44:
                return B_1
            if not fus:
                if z45 >= z44 + 2:
                    fus = B_17
        if z37 < z36:
            if z45 <= z37:
                return B_4
            if not fus:
                if z45 >= z37 + 2:
                    fus = B_20
    if c43 == c36:
        if z44 < z36:
            if z43 <= z44:
                return B_3
            if not fus:
                if z43 >= z44 + 2:
                    fus = B_19
        if z35 < z36:
            if z43 <= z35:
                return B_12
            if not fus:
                if z43 >= z35 + 2:
                    fus = B_28
    if c29 == c36:
        if z37 < z36:
            if z29 <= z37:
                return B_6
            if not fus:
                if z29 >= z37 + 2:
                    fus = B_22
        if z28 < z36:
            if z29 <= z28:
                return B_9
            if not fus:
                if z29 >= z28 + 2:
                    fus = B_25
    if c27 == c36:
        if z28 < z36:
            if z27 <= z28:
                return B_11
            if not fus:
                if z27 >= z28 + 2:
                    fus = B_27
        if z35 < z36:
            if z27 <= z35:
                return B_14
            if not fus:
                if z27 >= z35 + 2:
                    fus = B_30
    if c52 == c36:
        if z44 < z36:
            if z52 <= z44:
                return B_0
            if not fus:
                if z52 >= z44 + 2:
                    fus = B_16
    if c38 == c36:
        if z37 < z36:
            if z38 <= z37:
                return B_5
            if not fus:
                if z38 >= z37 + 2:
                    fus = B_21
    if c20 == c36:
        if z28 < z36:
            if z20 <= z28:
                return B_10
            if not fus:
                if z20 >= z28 + 2:
                    fus = B_26
    if c34 == c36:
        if z35 < z36:
            if z34 <= z35:
                return B_15
            if not fus:
                if z34 >= z35 + 2:
                    fus = B_31
    return fus

def bf_37():
    fus = None
    if c46 == c37:
        if z45 < z37:
            if z46 <= z45:
                return B_1
            if not fus:
                if z46 >= z45 + 2:
                    fus = B_17
        if z38 < z37:
            if z46 <= z38:
                return B_4
            if not fus:
                if z46 >= z38 + 2:
                    fus = B_20
    if c44 == c37:
        if z45 < z37:
            if z44 <= z45:
                return B_3
            if not fus:
                if z44 >= z45 + 2:
                    fus = B_19
        if z36 < z37:
            if z44 <= z36:
                return B_12
            if not fus:
                if z44 >= z36 + 2:
                    fus = B_28
    if c30 == c37:
        if z38 < z37:
            if z30 <= z38:
                return B_6
            if not fus:
                if z30 >= z38 + 2:
                    fus = B_22
        if z29 < z37:
            if z30 <= z29:
                return B_9
            if not fus:
                if z30 >= z29 + 2:
                    fus = B_25
    if c28 == c37:
        if z29 < z37:
            if z28 <= z29:
                return B_11
            if not fus:
                if z28 >= z29 + 2:
                    fus = B_27
        if z36 < z37:
            if z28 <= z36:
                return B_14
            if not fus:
                if z28 >= z36 + 2:
                    fus = B_30
    if c53 == c37:
        if z45 < z37:
            if z53 <= z45:
                return B_0
            if not fus:
                if z53 >= z45 + 2:
                    fus = B_16
    if c39 == c37:
        if z38 < z37:
            if z39 <= z38:
                return B_5
            if not fus:
                if z39 >= z38 + 2:
                    fus = B_21
    if c21 == c37:
        if z29 < z37:
            if z21 <= z29:
                return B_10
            if not fus:
                if z21 >= z29 + 2:
                    fus = B_26
    if c35 == c37:
        if z36 < z37:
            if z35 <= z36:
                return B_15
            if not fus:
                if z35 >= z36 + 2:
                    fus = B_31
    return fus

def bf_38():
    fus = None
    if c47 == c38:
        if z46 < z38:
            if z47 <= z46:
                return B_1
            if not fus:
                if z47 >= z46 + 2:
                    fus = B_17
        if z39 < z38:
            if z47 <= z39:
                return B_4
            if not fus:
                if z47 >= z39 + 2:
                    fus = B_20
    if c45 == c38:
        if z46 < z38:
            if z45 <= z46:
                return B_3
            if not fus:
                if z45 >= z46 + 2:
                    fus = B_19
        if z37 < z38:
            if z45 <= z37:
                return B_12
            if not fus:
                if z45 >= z37 + 2:
                    fus = B_28
    if c31 == c38:
        if z39 < z38:
            if z31 <= z39:
                return B_6
            if not fus:
                if z31 >= z39 + 2:
                    fus = B_22
        if z30 < z38:
            if z31 <= z30:
                return B_9
            if not fus:
                if z31 >= z30 + 2:
                    fus = B_25
    if c29 == c38:
        if z30 < z38:
            if z29 <= z30:
                return B_11
            if not fus:
                if z29 >= z30 + 2:
                    fus = B_27
        if z37 < z38:
            if z29 <= z37:
                return B_14
            if not fus:
                if z29 >= z37 + 2:
                    fus = B_30
    if c54 == c38:
        if z46 < z38:
            if z54 <= z46:
                return B_0
            if not fus:
                if z54 >= z46 + 2:
                    fus = B_16
    if c32 == c38:
        if z39 < z38:
            if z32 <= z39:
                return B_5
            if not fus:
                if z32 >= z39 + 2:
                    fus = B_21
    if c22 == c38:
        if z30 < z38:
            if z22 <= z30:
                return B_10
            if not fus:
                if z22 >= z30 + 2:
                    fus = B_26
    if c36 == c38:
        if z37 < z38:
            if z36 <= z37:
                return B_15
            if not fus:
                if z36 >= z37 + 2:
                    fus = B_31
    return fus

def bf_39():
    fus = None
    if c40 == c39:
        if z47 < z39:
            if z40 <= z47:
                return B_1
            if not fus:
                if z40 >= z47 + 2:
                    fus = B_17
        if z32 < z39:
            if z40 <= z32:
                return B_4
            if not fus:
                if z40 >= z32 + 2:
                    fus = B_20
    if c46 == c39:
        if z47 < z39:
            if z46 <= z47:
                return B_3
            if not fus:
                if z46 >= z47 + 2:
                    fus = B_19
        if z38 < z39:
            if z46 <= z38:
                return B_12
            if not fus:
                if z46 >= z38 + 2:
                    fus = B_28
    if c24 == c39:
        if z32 < z39:
            if z24 <= z32:
                return B_6
            if not fus:
                if z24 >= z32 + 2:
                    fus = B_22
        if z31 < z39:
            if z24 <= z31:
                return B_9
            if not fus:
                if z24 >= z31 + 2:
                    fus = B_25
    if c30 == c39:
        if z31 < z39:
            if z30 <= z31:
                return B_11
            if not fus:
                if z30 >= z31 + 2:
                    fus = B_27
        if z38 < z39:
            if z30 <= z38:
                return B_14
            if not fus:
                if z30 >= z38 + 2:
                    fus = B_30
    if c55 == c39:
        if z47 < z39:
            if z55 <= z47:
                return B_0
            if not fus:
                if z55 >= z47 + 2:
                    fus = B_16
    if c33 == c39:
        if z32 < z39:
            if z33 <= z32:
                return B_5
            if not fus:
                if z33 >= z32 + 2:
                    fus = B_21
    if c23 == c39:
        if z31 < z39:
            if z23 <= z31:
                return B_10
            if not fus:
                if z23 >= z31 + 2:
                    fus = B_26
    if c37 == c39:
        if z38 < z39:
            if z37 <= z38:
                return B_15
            if not fus:
                if z37 >= z38 + 2:
                    fus = B_31
    return fus

def bf_40():
    fus = None
    if c49 == c40:
        if z48 < z40:
            if z49 <= z48:
                return B_1
            if not fus:
                if z49 >= z48 + 2:
                    fus = B_17
        if z41 < z40:
            if z49 <= z41:
                return B_4
            if not fus:
                if z49 >= z41 + 2:
                    fus = B_20
    if c55 == c40:
        if z48 < z40:
            if z55 <= z48:
                return B_3
            if not fus:
                if z55 >= z48 + 2:
                    fus = B_19
        if z47 < z40:
            if z55 <= z47:
                return B_12
            if not fus:
                if z55 >= z47 + 2:
                    fus = B_28
    if c33 == c40:
        if z41 < z40:
            if z33 <= z41:
                return B_6
            if not fus:
                if z33 >= z41 + 2:
                    fus = B_22
        if z32 < z40:
            if z33 <= z32:
                return B_9
            if not fus:
                if z33 >= z32 + 2:
                    fus = B_25
    if c39 == c40:
        if z32 < z40:
            if z39 <= z32:
                return B_11
            if not fus:
                if z39 >= z32 + 2:
                    fus = B_27
        if z47 < z40:
            if z39 <= z47:
                return B_14
            if not fus:
                if z39 >= z47 + 2:
                    fus = B_30
    if c56 == c40:
        if z48 < z40:
            if z56 <= z48:
                return B_0
            if not fus:
                if z56 >= z48 + 2:
                    fus = B_16
    if c42 == c40:
        if z41 < z40:
            if z42 <= z41:
                return B_5
            if not fus:
                if z42 >= z41 + 2:
                    fus = B_21
    if c24 == c40:
        if z32 < z40:
            if z24 <= z32:
                return B_10
            if not fus:
                if z24 >= z32 + 2:
                    fus = B_26
    if c46 == c40:
        if z47 < z40:
            if z46 <= z47:
                return B_15
            if not fus:
                if z46 >= z47 + 2:
                    fus = B_31
    return fus

def bf_41():
    fus = None
    if c50 == c41:
        if z49 < z41:
            if z50 <= z49:
                return B_1
            if not fus:
                if z50 >= z49 + 2:
                    fus = B_17
        if z42 < z41:
            if z50 <= z42:
                return B_4
            if not fus:
                if z50 >= z42 + 2:
                    fus = B_20
    if c48 == c41:
        if z49 < z41:
            if z48 <= z49:
                return B_3
            if not fus:
                if z48 >= z49 + 2:
                    fus = B_19
        if z40 < z41:
            if z48 <= z40:
                return B_12
            if not fus:
                if z48 >= z40 + 2:
                    fus = B_28
    if c34 == c41:
        if z42 < z41:
            if z34 <= z42:
                return B_6
            if not fus:
                if z34 >= z42 + 2:
                    fus = B_22
        if z33 < z41:
            if z34 <= z33:
                return B_9
            if not fus:
                if z34 >= z33 + 2:
                    fus = B_25
    if c32 == c41:
        if z33 < z41:
            if z32 <= z33:
                return B_11
            if not fus:
                if z32 >= z33 + 2:
                    fus = B_27
        if z40 < z41:
            if z32 <= z40:
                return B_14
            if not fus:
                if z32 >= z40 + 2:
                    fus = B_30
    if c57 == c41:
        if z49 < z41:
            if z57 <= z49:
                return B_0
            if not fus:
                if z57 >= z49 + 2:
                    fus = B_16
    if c43 == c41:
        if z42 < z41:
            if z43 <= z42:
                return B_5
            if not fus:
                if z43 >= z42 + 2:
                    fus = B_21
    if c25 == c41:
        if z33 < z41:
            if z25 <= z33:
                return B_10
            if not fus:
                if z25 >= z33 + 2:
                    fus = B_26
    if c47 == c41:
        if z40 < z41:
            if z47 <= z40:
                return B_15
            if not fus:
                if z47 >= z40 + 2:
                    fus = B_31
    return fus

def bf_42():
    fus = None
    if c51 == c42:
        if z50 < z42:
            if z51 <= z50:
                return B_1
            if not fus:
                if z51 >= z50 + 2:
                    fus = B_17
        if z43 < z42:
            if z51 <= z43:
                return B_4
            if not fus:
                if z51 >= z43 + 2:
                    fus = B_20
    if c49 == c42:
        if z50 < z42:
            if z49 <= z50:
                return B_3
            if not fus:
                if z49 >= z50 + 2:
                    fus = B_19
        if z41 < z42:
            if z49 <= z41:
                return B_12
            if not fus:
                if z49 >= z41 + 2:
                    fus = B_28
    if c35 == c42:
        if z43 < z42:
            if z35 <= z43:
                return B_6
            if not fus:
                if z35 >= z43 + 2:
                    fus = B_22
        if z34 < z42:
            if z35 <= z34:
                return B_9
            if not fus:
                if z35 >= z34 + 2:
                    fus = B_25
    if c33 == c42:
        if z34 < z42:
            if z33 <= z34:
                return B_11
            if not fus:
                if z33 >= z34 + 2:
                    fus = B_27
        if z41 < z42:
            if z33 <= z41:
                return B_14
            if not fus:
                if z33 >= z41 + 2:
                    fus = B_30
    if c58 == c42:
        if z50 < z42:
            if z58 <= z50:
                return B_0
            if not fus:
                if z58 >= z50 + 2:
                    fus = B_16
    if c44 == c42:
        if z43 < z42:
            if z44 <= z43:
                return B_5
            if not fus:
                if z44 >= z43 + 2:
                    fus = B_21
    if c26 == c42:
        if z34 < z42:
            if z26 <= z34:
                return B_10
            if not fus:
                if z26 >= z34 + 2:
                    fus = B_26
    if c40 == c42:
        if z41 < z42:
            if z40 <= z41:
                return B_15
            if not fus:
                if z40 >= z41 + 2:
                    fus = B_31
    return fus

def bf_43():
    fus = None
    if c52 == c43:
        if z51 < z43:
            if z52 <= z51:
                return B_1
            if not fus:
                if z52 >= z51 + 2:
                    fus = B_17
        if z44 < z43:
            if z52 <= z44:
                return B_4
            if not fus:
                if z52 >= z44 + 2:
                    fus = B_20
    if c50 == c43:
        if z51 < z43:
            if z50 <= z51:
                return B_3
            if not fus:
                if z50 >= z51 + 2:
                    fus = B_19
        if z42 < z43:
            if z50 <= z42:
                return B_12
            if not fus:
                if z50 >= z42 + 2:
                    fus = B_28
    if c36 == c43:
        if z44 < z43:
            if z36 <= z44:
                return B_6
            if not fus:
                if z36 >= z44 + 2:
                    fus = B_22
        if z35 < z43:
            if z36 <= z35:
                return B_9
            if not fus:
                if z36 >= z35 + 2:
                    fus = B_25
    if c34 == c43:
        if z35 < z43:
            if z34 <= z35:
                return B_11
            if not fus:
                if z34 >= z35 + 2:
                    fus = B_27
        if z42 < z43:
            if z34 <= z42:
                return B_14
            if not fus:
                if z34 >= z42 + 2:
                    fus = B_30
    if c59 == c43:
        if z51 < z43:
            if z59 <= z51:
                return B_0
            if not fus:
                if z59 >= z51 + 2:
                    fus = B_16
    if c45 == c43:
        if z44 < z43:
            if z45 <= z44:
                return B_5
            if not fus:
                if z45 >= z44 + 2:
                    fus = B_21
    if c27 == c43:
        if z35 < z43:
            if z27 <= z35:
                return B_10
            if not fus:
                if z27 >= z35 + 2:
                    fus = B_26
    if c41 == c43:
        if z42 < z43:
            if z41 <= z42:
                return B_15
            if not fus:
                if z41 >= z42 + 2:
                    fus = B_31
    return fus

def bf_44():
    fus = None
    if c53 == c44:
        if z52 < z44:
            if z53 <= z52:
                return B_1
            if not fus:
                if z53 >= z52 + 2:
                    fus = B_17
        if z45 < z44:
            if z53 <= z45:
                return B_4
            if not fus:
                if z53 >= z45 + 2:
                    fus = B_20
    if c51 == c44:
        if z52 < z44:
            if z51 <= z52:
                return B_3
            if not fus:
                if z51 >= z52 + 2:
                    fus = B_19
        if z43 < z44:
            if z51 <= z43:
                return B_12
            if not fus:
                if z51 >= z43 + 2:
                    fus = B_28
    if c37 == c44:
        if z45 < z44:
            if z37 <= z45:
                return B_6
            if not fus:
                if z37 >= z45 + 2:
                    fus = B_22
        if z36 < z44:
            if z37 <= z36:
                return B_9
            if not fus:
                if z37 >= z36 + 2:
                    fus = B_25
    if c35 == c44:
        if z36 < z44:
            if z35 <= z36:
                return B_11
            if not fus:
                if z35 >= z36 + 2:
                    fus = B_27
        if z43 < z44:
            if z35 <= z43:
                return B_14
            if not fus:
                if z35 >= z43 + 2:
                    fus = B_30
    if c60 == c44:
        if z52 < z44:
            if z60 <= z52:
                return B_0
            if not fus:
                if z60 >= z52 + 2:
                    fus = B_16
    if c46 == c44:
        if z45 < z44:
            if z46 <= z45:
                return B_5
            if not fus:
                if z46 >= z45 + 2:
                    fus = B_21
    if c28 == c44:
        if z36 < z44:
            if z28 <= z36:
                return B_10
            if not fus:
                if z28 >= z36 + 2:
                    fus = B_26
    if c42 == c44:
        if z43 < z44:
            if z42 <= z43:
                return B_15
            if not fus:
                if z42 >= z43 + 2:
                    fus = B_31
    return fus

def bf_45():
    fus = None
    if c54 == c45:
        if z53 < z45:
            if z54 <= z53:
                return B_1
            if not fus:
                if z54 >= z53 + 2:
                    fus = B_17
        if z46 < z45:
            if z54 <= z46:
                return B_4
            if not fus:
                if z54 >= z46 + 2:
                    fus = B_20
    if c52 == c45:
        if z53 < z45:
            if z52 <= z53:
                return B_3
            if not fus:
                if z52 >= z53 + 2:
                    fus = B_19
        if z44 < z45:
            if z52 <= z44:
                return B_12
            if not fus:
                if z52 >= z44 + 2:
                    fus = B_28
    if c38 == c45:
        if z46 < z45:
            if z38 <= z46:
                return B_6
            if not fus:
                if z38 >= z46 + 2:
                    fus = B_22
        if z37 < z45:
            if z38 <= z37:
                return B_9
            if not fus:
                if z38 >= z37 + 2:
                    fus = B_25
    if c36 == c45:
        if z37 < z45:
            if z36 <= z37:
                return B_11
            if not fus:
                if z36 >= z37 + 2:
                    fus = B_27
        if z44 < z45:
            if z36 <= z44:
                return B_14
            if not fus:
                if z36 >= z44 + 2:
                    fus = B_30
    if c61 == c45:
        if z53 < z45:
            if z61 <= z53:
                return B_0
            if not fus:
                if z61 >= z53 + 2:
                    fus = B_16
    if c47 == c45:
        if z46 < z45:
            if z47 <= z46:
                return B_5
            if not fus:
                if z47 >= z46 + 2:
                    fus = B_21
    if c29 == c45:
        if z37 < z45:
            if z29 <= z37:
                return B_10
            if not fus:
                if z29 >= z37 + 2:
                    fus = B_26
    if c43 == c45:
        if z44 < z45:
            if z43 <= z44:
                return B_15
            if not fus:
                if z43 >= z44 + 2:
                    fus = B_31
    return fus

def bf_46():
    fus = None
    if c55 == c46:
        if z54 < z46:
            if z55 <= z54:
                return B_1
            if not fus:
                if z55 >= z54 + 2:
                    fus = B_17
        if z47 < z46:
            if z55 <= z47:
                return B_4
            if not fus:
                if z55 >= z47 + 2:
                    fus = B_20
    if c53 == c46:
        if z54 < z46:
            if z53 <= z54:
                return B_3
            if not fus:
                if z53 >= z54 + 2:
                    fus = B_19
        if z45 < z46:
            if z53 <= z45:
                return B_12
            if not fus:
                if z53 >= z45 + 2:
                    fus = B_28
    if c39 == c46:
        if z47 < z46:
            if z39 <= z47:
                return B_6
            if not fus:
                if z39 >= z47 + 2:
                    fus = B_22
        if z38 < z46:
            if z39 <= z38:
                return B_9
            if not fus:
                if z39 >= z38 + 2:
                    fus = B_25
    if c37 == c46:
        if z38 < z46:
            if z37 <= z38:
                return B_11
            if not fus:
                if z37 >= z38 + 2:
                    fus = B_27
        if z45 < z46:
            if z37 <= z45:
                return B_14
            if not fus:
                if z37 >= z45 + 2:
                    fus = B_30
    if c62 == c46:
        if z54 < z46:
            if z62 <= z54:
                return B_0
            if not fus:
                if z62 >= z54 + 2:
                    fus = B_16
    if c40 == c46:
        if z47 < z46:
            if z40 <= z47:
                return B_5
            if not fus:
                if z40 >= z47 + 2:
                    fus = B_21
    if c30 == c46:
        if z38 < z46:
            if z30 <= z38:
                return B_10
            if not fus:
                if z30 >= z38 + 2:
                    fus = B_26
    if c44 == c46:
        if z45 < z46:
            if z44 <= z45:
                return B_15
            if not fus:
                if z44 >= z45 + 2:
                    fus = B_31
    return fus

def bf_47():
    fus = None
    if c48 == c47:
        if z55 < z47:
            if z48 <= z55:
                return B_1
            if not fus:
                if z48 >= z55 + 2:
                    fus = B_17
        if z40 < z47:
            if z48 <= z40:
                return B_4
            if not fus:
                if z48 >= z40 + 2:
                    fus = B_20
    if c54 == c47:
        if z55 < z47:
            if z54 <= z55:
                return B_3
            if not fus:
                if z54 >= z55 + 2:
                    fus = B_19
        if z46 < z47:
            if z54 <= z46:
                return B_12
            if not fus:
                if z54 >= z46 + 2:
                    fus = B_28
    if c32 == c47:
        if z40 < z47:
            if z32 <= z40:
                return B_6
            if not fus:
                if z32 >= z40 + 2:
                    fus = B_22
        if z39 < z47:
            if z32 <= z39:
                return B_9
            if not fus:
                if z32 >= z39 + 2:
                    fus = B_25
    if c38 == c47:
        if z39 < z47:
            if z38 <= z39:
                return B_11
            if not fus:
                if z38 >= z39 + 2:
                    fus = B_27
        if z46 < z47:
            if z38 <= z46:
                return B_14
            if not fus:
                if z38 >= z46 + 2:
                    fus = B_30
    if c63 == c47:
        if z55 < z47:
            if z63 <= z55:
                return B_0
            if not fus:
                if z63 >= z55 + 2:
                    fus = B_16
    if c41 == c47:
        if z40 < z47:
            if z41 <= z40:
                return B_5
            if not fus:
                if z41 >= z40 + 2:
                    fus = B_21
    if c31 == c47:
        if z39 < z47:
            if z31 <= z39:
                return B_10
            if not fus:
                if z31 >= z39 + 2:
                    fus = B_26
    if c45 == c47:
        if z46 < z47:
            if z45 <= z46:
                return B_15
            if not fus:
                if z45 >= z46 + 2:
                    fus = B_31
    return fus

def bf_48():
    fus = None
    if c57 == c48:
        if z56 < z48:
            if z57 <= z56:
                return B_1
            if not fus:
                if z57 >= z56 + 2:
                    fus = B_17
        if z49 < z48:
            if z57 <= z49:
                return B_4
            if not fus:
                if z57 >= z49 + 2:
                    fus = B_20
    if c63 == c48:
        if z56 < z48:
            if z63 <= z56:
                return B_3
            if not fus:
                if z63 >= z56 + 2:
                    fus = B_19
        if z55 < z48:
            if z63 <= z55:
                return B_12
            if not fus:
                if z63 >= z55 + 2:
                    fus = B_28
    if c41 == c48:
        if z49 < z48:
            if z41 <= z49:
                return B_6
            if not fus:
                if z41 >= z49 + 2:
                    fus = B_22
        if z40 < z48:
            if z41 <= z40:
                return B_9
            if not fus:
                if z41 >= z40 + 2:
                    fus = B_25
    if c47 == c48:
        if z40 < z48:
            if z47 <= z40:
                return B_11
            if not fus:
                if z47 >= z40 + 2:
                    fus = B_27
        if z55 < z48:
            if z47 <= z55:
                return B_14
            if not fus:
                if z47 >= z55 + 2:
                    fus = B_30
    if c0 == c48:
        if z56 < z48:
            if z0 <= z56:
                return B_0
            if not fus:
                if z0 >= z56 + 2:
                    fus = B_16
    if c50 == c48:
        if z49 < z48:
            if z50 <= z49:
                return B_5
            if not fus:
                if z50 >= z49 + 2:
                    fus = B_21
    if c32 == c48:
        if z40 < z48:
            if z32 <= z40:
                return B_10
            if not fus:
                if z32 >= z40 + 2:
                    fus = B_26
    if c54 == c48:
        if z55 < z48:
            if z54 <= z55:
                return B_15
            if not fus:
                if z54 >= z55 + 2:
                    fus = B_31
    return fus

def bf_49():
    fus = None
    if c58 == c49:
        if z57 < z49:
            if z58 <= z57:
                return B_1
            if not fus:
                if z58 >= z57 + 2:
                    fus = B_17
        if z50 < z49:
            if z58 <= z50:
                return B_4
            if not fus:
                if z58 >= z50 + 2:
                    fus = B_20
    if c56 == c49:
        if z57 < z49:
            if z56 <= z57:
                return B_3
            if not fus:
                if z56 >= z57 + 2:
                    fus = B_19
        if z48 < z49:
            if z56 <= z48:
                return B_12
            if not fus:
                if z56 >= z48 + 2:
                    fus = B_28
    if c42 == c49:
        if z50 < z49:
            if z42 <= z50:
                return B_6
            if not fus:
                if z42 >= z50 + 2:
                    fus = B_22
        if z41 < z49:
            if z42 <= z41:
                return B_9
            if not fus:
                if z42 >= z41 + 2:
                    fus = B_25
    if c40 == c49:
        if z41 < z49:
            if z40 <= z41:
                return B_11
            if not fus:
                if z40 >= z41 + 2:
                    fus = B_27
        if z48 < z49:
            if z40 <= z48:
                return B_14
            if not fus:
                if z40 >= z48 + 2:
                    fus = B_30
    if c1 == c49:
        if z57 < z49:
            if z1 <= z57:
                return B_0
            if not fus:
                if z1 >= z57 + 2:
                    fus = B_16
    if c51 == c49:
        if z50 < z49:
            if z51 <= z50:
                return B_5
            if not fus:
                if z51 >= z50 + 2:
                    fus = B_21
    if c33 == c49:
        if z41 < z49:
            if z33 <= z41:
                return B_10
            if not fus:
                if z33 >= z41 + 2:
                    fus = B_26
    if c55 == c49:
        if z48 < z49:
            if z55 <= z48:
                return B_15
            if not fus:
                if z55 >= z48 + 2:
                    fus = B_31
    return fus

def bf_50():
    fus = None
    if c59 == c50:
        if z58 < z50:
            if z59 <= z58:
                return B_1
            if not fus:
                if z59 >= z58 + 2:
                    fus = B_17
        if z51 < z50:
            if z59 <= z51:
                return B_4
            if not fus:
                if z59 >= z51 + 2:
                    fus = B_20
    if c57 == c50:
        if z58 < z50:
            if z57 <= z58:
                return B_3
            if not fus:
                if z57 >= z58 + 2:
                    fus = B_19
        if z49 < z50:
            if z57 <= z49:
                return B_12
            if not fus:
                if z57 >= z49 + 2:
                    fus = B_28
    if c43 == c50:
        if z51 < z50:
            if z43 <= z51:
                return B_6
            if not fus:
                if z43 >= z51 + 2:
                    fus = B_22
        if z42 < z50:
            if z43 <= z42:
                return B_9
            if not fus:
                if z43 >= z42 + 2:
                    fus = B_25
    if c41 == c50:
        if z42 < z50:
            if z41 <= z42:
                return B_11
            if not fus:
                if z41 >= z42 + 2:
                    fus = B_27
        if z49 < z50:
            if z41 <= z49:
                return B_14
            if not fus:
                if z41 >= z49 + 2:
                    fus = B_30
    if c2 == c50:
        if z58 < z50:
            if z2 <= z58:
                return B_0
            if not fus:
                if z2 >= z58 + 2:
                    fus = B_16
    if c52 == c50:
        if z51 < z50:
            if z52 <= z51:
                return B_5
            if not fus:
                if z52 >= z51 + 2:
                    fus = B_21
    if c34 == c50:
        if z42 < z50:
            if z34 <= z42:
                return B_10
            if not fus:
                if z34 >= z42 + 2:
                    fus = B_26
    if c48 == c50:
        if z49 < z50:
            if z48 <= z49:
                return B_15
            if not fus:
                if z48 >= z49 + 2:
                    fus = B_31
    return fus

def bf_51():
    fus = None
    if c60 == c51:
        if z59 < z51:
            if z60 <= z59:
                return B_1
            if not fus:
                if z60 >= z59 + 2:
                    fus = B_17
        if z52 < z51:
            if z60 <= z52:
                return B_4
            if not fus:
                if z60 >= z52 + 2:
                    fus = B_20
    if c58 == c51:
        if z59 < z51:
            if z58 <= z59:
                return B_3
            if not fus:
                if z58 >= z59 + 2:
                    fus = B_19
        if z50 < z51:
            if z58 <= z50:
                return B_12
            if not fus:
                if z58 >= z50 + 2:
                    fus = B_28
    if c44 == c51:
        if z52 < z51:
            if z44 <= z52:
                return B_6
            if not fus:
                if z44 >= z52 + 2:
                    fus = B_22
        if z43 < z51:
            if z44 <= z43:
                return B_9
            if not fus:
                if z44 >= z43 + 2:
                    fus = B_25
    if c42 == c51:
        if z43 < z51:
            if z42 <= z43:
                return B_11
            if not fus:
                if z42 >= z43 + 2:
                    fus = B_27
        if z50 < z51:
            if z42 <= z50:
                return B_14
            if not fus:
                if z42 >= z50 + 2:
                    fus = B_30
    if c3 == c51:
        if z59 < z51:
            if z3 <= z59:
                return B_0
            if not fus:
                if z3 >= z59 + 2:
                    fus = B_16
    if c53 == c51:
        if z52 < z51:
            if z53 <= z52:
                return B_5
            if not fus:
                if z53 >= z52 + 2:
                    fus = B_21
    if c35 == c51:
        if z43 < z51:
            if z35 <= z43:
                return B_10
            if not fus:
                if z35 >= z43 + 2:
                    fus = B_26
    if c49 == c51:
        if z50 < z51:
            if z49 <= z50:
                return B_15
            if not fus:
                if z49 >= z50 + 2:
                    fus = B_31
    return fus

def bf_52():
    fus = None
    if c61 == c52:
        if z60 < z52:
            if z61 <= z60:
                return B_1
            if not fus:
                if z61 >= z60 + 2:
                    fus = B_17
        if z53 < z52:
            if z61 <= z53:
                return B_4
            if not fus:
                if z61 >= z53 + 2:
                    fus = B_20
    if c59 == c52:
        if z60 < z52:
            if z59 <= z60:
                return B_3
            if not fus:
                if z59 >= z60 + 2:
                    fus = B_19
        if z51 < z52:
            if z59 <= z51:
                return B_12
            if not fus:
                if z59 >= z51 + 2:
                    fus = B_28
    if c45 == c52:
        if z53 < z52:
            if z45 <= z53:
                return B_6
            if not fus:
                if z45 >= z53 + 2:
                    fus = B_22
        if z44 < z52:
            if z45 <= z44:
                return B_9
            if not fus:
                if z45 >= z44 + 2:
                    fus = B_25
    if c43 == c52:
        if z44 < z52:
            if z43 <= z44:
                return B_11
            if not fus:
                if z43 >= z44 + 2:
                    fus = B_27
        if z51 < z52:
            if z43 <= z51:
                return B_14
            if not fus:
                if z43 >= z51 + 2:
                    fus = B_30
    if c4 == c52:
        if z60 < z52:
            if z4 <= z60:
                return B_0
            if not fus:
                if z4 >= z60 + 2:
                    fus = B_16
    if c54 == c52:
        if z53 < z52:
            if z54 <= z53:
                return B_5
            if not fus:
                if z54 >= z53 + 2:
                    fus = B_21
    if c36 == c52:
        if z44 < z52:
            if z36 <= z44:
                return B_10
            if not fus:
                if z36 >= z44 + 2:
                    fus = B_26
    if c50 == c52:
        if z51 < z52:
            if z50 <= z51:
                return B_15
            if not fus:
                if z50 >= z51 + 2:
                    fus = B_31
    return fus

def bf_53():
    fus = None
    if c62 == c53:
        if z61 < z53:
            if z62 <= z61:
                return B_1
            if not fus:
                if z62 >= z61 + 2:
                    fus = B_17
        if z54 < z53:
            if z62 <= z54:
                return B_4
            if not fus:
                if z62 >= z54 + 2:
                    fus = B_20
    if c60 == c53:
        if z61 < z53:
            if z60 <= z61:
                return B_3
            if not fus:
                if z60 >= z61 + 2:
                    fus = B_19
        if z52 < z53:
            if z60 <= z52:
                return B_12
            if not fus:
                if z60 >= z52 + 2:
                    fus = B_28
    if c46 == c53:
        if z54 < z53:
            if z46 <= z54:
                return B_6
            if not fus:
                if z46 >= z54 + 2:
                    fus = B_22
        if z45 < z53:
            if z46 <= z45:
                return B_9
            if not fus:
                if z46 >= z45 + 2:
                    fus = B_25
    if c44 == c53:
        if z45 < z53:
            if z44 <= z45:
                return B_11
            if not fus:
                if z44 >= z45 + 2:
                    fus = B_27
        if z52 < z53:
            if z44 <= z52:
                return B_14
            if not fus:
                if z44 >= z52 + 2:
                    fus = B_30
    if c5 == c53:
        if z61 < z53:
            if z5 <= z61:
                return B_0
            if not fus:
                if z5 >= z61 + 2:
                    fus = B_16
    if c55 == c53:
        if z54 < z53:
            if z55 <= z54:
                return B_5
            if not fus:
                if z55 >= z54 + 2:
                    fus = B_21
    if c37 == c53:
        if z45 < z53:
            if z37 <= z45:
                return B_10
            if not fus:
                if z37 >= z45 + 2:
                    fus = B_26
    if c51 == c53:
        if z52 < z53:
            if z51 <= z52:
                return B_15
            if not fus:
                if z51 >= z52 + 2:
                    fus = B_31
    return fus

def bf_54():
    fus = None
    if c63 == c54:
        if z62 < z54:
            if z63 <= z62:
                return B_1
            if not fus:
                if z63 >= z62 + 2:
                    fus = B_17
        if z55 < z54:
            if z63 <= z55:
                return B_4
            if not fus:
                if z63 >= z55 + 2:
                    fus = B_20
    if c61 == c54:
        if z62 < z54:
            if z61 <= z62:
                return B_3
            if not fus:
                if z61 >= z62 + 2:
                    fus = B_19
        if z53 < z54:
            if z61 <= z53:
                return B_12
            if not fus:
                if z61 >= z53 + 2:
                    fus = B_28
    if c47 == c54:
        if z55 < z54:
            if z47 <= z55:
                return B_6
            if not fus:
                if z47 >= z55 + 2:
                    fus = B_22
        if z46 < z54:
            if z47 <= z46:
                return B_9
            if not fus:
                if z47 >= z46 + 2:
                    fus = B_25
    if c45 == c54:
        if z46 < z54:
            if z45 <= z46:
                return B_11
            if not fus:
                if z45 >= z46 + 2:
                    fus = B_27
        if z53 < z54:
            if z45 <= z53:
                return B_14
            if not fus:
                if z45 >= z53 + 2:
                    fus = B_30
    if c6 == c54:
        if z62 < z54:
            if z6 <= z62:
                return B_0
            if not fus:
                if z6 >= z62 + 2:
                    fus = B_16
    if c48 == c54:
        if z55 < z54:
            if z48 <= z55:
                return B_5
            if not fus:
                if z48 >= z55 + 2:
                    fus = B_21
    if c38 == c54:
        if z46 < z54:
            if z38 <= z46:
                return B_10
            if not fus:
                if z38 >= z46 + 2:
                    fus = B_26
    if c52 == c54:
        if z53 < z54:
            if z52 <= z53:
                return B_15
            if not fus:
                if z52 >= z53 + 2:
                    fus = B_31
    return fus

def bf_55():
    fus = None
    if c56 == c55:
        if z63 < z55:
            if z56 <= z63:
                return B_1
            if not fus:
                if z56 >= z63 + 2:
                    fus = B_17
        if z48 < z55:
            if z56 <= z48:
                return B_4
            if not fus:
                if z56 >= z48 + 2:
                    fus = B_20
    if c62 == c55:
        if z63 < z55:
            if z62 <= z63:
                return B_3
            if not fus:
                if z62 >= z63 + 2:
                    fus = B_19
        if z54 < z55:
            if z62 <= z54:
                return B_12
            if not fus:
                if z62 >= z54 + 2:
                    fus = B_28
    if c40 == c55:
        if z48 < z55:
            if z40 <= z48:
                return B_6
            if not fus:
                if z40 >= z48 + 2:
                    fus = B_22
        if z47 < z55:
            if z40 <= z47:
                return B_9
            if not fus:
                if z40 >= z47 + 2:
                    fus = B_25
    if c46 == c55:
        if z47 < z55:
            if z46 <= z47:
                return B_11
            if not fus:
                if z46 >= z47 + 2:
                    fus = B_27
        if z54 < z55:
            if z46 <= z54:
                return B_14
            if not fus:
                if z46 >= z54 + 2:
                    fus = B_30
    if c7 == c55:
        if z63 < z55:
            if z7 <= z63:
                return B_0
            if not fus:
                if z7 >= z63 + 2:
                    fus = B_16
    if c49 == c55:
        if z48 < z55:
            if z49 <= z48:
                return B_5
            if not fus:
                if z49 >= z48 + 2:
                    fus = B_21
    if c39 == c55:
        if z47 < z55:
            if z39 <= z47:
                return B_10
            if not fus:
                if z39 >= z47 + 2:
                    fus = B_26
    if c53 == c55:
        if z54 < z55:
            if z53 <= z54:
                return B_15
            if not fus:
                if z53 >= z54 + 2:
                    fus = B_31
    return fus

def bf_56():
    fus = None
    if c1 == c56:
        if z0 < z56:
            if z1 <= z0:
                return B_1
            if not fus:
                if z1 >= z0 + 2:
                    fus = B_17
        if z57 < z56:
            if z1 <= z57:
                return B_4
            if not fus:
                if z1 >= z57 + 2:
                    fus = B_20
    if c7 == c56:
        if z0 < z56:
            if z7 <= z0:
                return B_3
            if not fus:
                if z7 >= z0 + 2:
                    fus = B_19
        if z63 < z56:
            if z7 <= z63:
                return B_12
            if not fus:
                if z7 >= z63 + 2:
                    fus = B_28
    if c49 == c56:
        if z57 < z56:
            if z49 <= z57:
                return B_6
            if not fus:
                if z49 >= z57 + 2:
                    fus = B_22
        if z48 < z56:
            if z49 <= z48:
                return B_9
            if not fus:
                if z49 >= z48 + 2:
                    fus = B_25
    if c55 == c56:
        if z48 < z56:
            if z55 <= z48:
                return B_11
            if not fus:
                if z55 >= z48 + 2:
                    fus = B_27
        if z63 < z56:
            if z55 <= z63:
                return B_14
            if not fus:
                if z55 >= z63 + 2:
                    fus = B_30
    if c8 == c56:
        if z0 < z56:
            if z8 <= z0:
                return B_0
            if not fus:
                if z8 >= z0 + 2:
                    fus = B_16
    if c58 == c56:
        if z57 < z56:
            if z58 <= z57:
                return B_5
            if not fus:
                if z58 >= z57 + 2:
                    fus = B_21
    if c40 == c56:
        if z48 < z56:
            if z40 <= z48:
                return B_10
            if not fus:
                if z40 >= z48 + 2:
                    fus = B_26
    if c62 == c56:
        if z63 < z56:
            if z62 <= z63:
                return B_15
            if not fus:
                if z62 >= z63 + 2:
                    fus = B_31
    return fus

def bf_57():
    fus = None
    if c2 == c57:
        if z1 < z57:
            if z2 <= z1:
                return B_1
            if not fus:
                if z2 >= z1 + 2:
                    fus = B_17
        if z58 < z57:
            if z2 <= z58:
                return B_4
            if not fus:
                if z2 >= z58 + 2:
                    fus = B_20
    if c0 == c57:
        if z1 < z57:
            if z0 <= z1:
                return B_3
            if not fus:
                if z0 >= z1 + 2:
                    fus = B_19
        if z56 < z57:
            if z0 <= z56:
                return B_12
            if not fus:
                if z0 >= z56 + 2:
                    fus = B_28
    if c50 == c57:
        if z58 < z57:
            if z50 <= z58:
                return B_6
            if not fus:
                if z50 >= z58 + 2:
                    fus = B_22
        if z49 < z57:
            if z50 <= z49:
                return B_9
            if not fus:
                if z50 >= z49 + 2:
                    fus = B_25
    if c48 == c57:
        if z49 < z57:
            if z48 <= z49:
                return B_11
            if not fus:
                if z48 >= z49 + 2:
                    fus = B_27
        if z56 < z57:
            if z48 <= z56:
                return B_14
            if not fus:
                if z48 >= z56 + 2:
                    fus = B_30
    if c9 == c57:
        if z1 < z57:
            if z9 <= z1:
                return B_0
            if not fus:
                if z9 >= z1 + 2:
                    fus = B_16
    if c59 == c57:
        if z58 < z57:
            if z59 <= z58:
                return B_5
            if not fus:
                if z59 >= z58 + 2:
                    fus = B_21
    if c41 == c57:
        if z49 < z57:
            if z41 <= z49:
                return B_10
            if not fus:
                if z41 >= z49 + 2:
                    fus = B_26
    if c63 == c57:
        if z56 < z57:
            if z63 <= z56:
                return B_15
            if not fus:
                if z63 >= z56 + 2:
                    fus = B_31
    return fus

def bf_58():
    fus = None
    if c3 == c58:
        if z2 < z58:
            if z3 <= z2:
                return B_1
            if not fus:
                if z3 >= z2 + 2:
                    fus = B_17
        if z59 < z58:
            if z3 <= z59:
                return B_4
            if not fus:
                if z3 >= z59 + 2:
                    fus = B_20
    if c1 == c58:
        if z2 < z58:
            if z1 <= z2:
                return B_3
            if not fus:
                if z1 >= z2 + 2:
                    fus = B_19
        if z57 < z58:
            if z1 <= z57:
                return B_12
            if not fus:
                if z1 >= z57 + 2:
                    fus = B_28
    if c51 == c58:
        if z59 < z58:
            if z51 <= z59:
                return B_6
            if not fus:
                if z51 >= z59 + 2:
                    fus = B_22
        if z50 < z58:
            if z51 <= z50:
                return B_9
            if not fus:
                if z51 >= z50 + 2:
                    fus = B_25
    if c49 == c58:
        if z50 < z58:
            if z49 <= z50:
                return B_11
            if not fus:
                if z49 >= z50 + 2:
                    fus = B_27
        if z57 < z58:
            if z49 <= z57:
                return B_14
            if not fus:
                if z49 >= z57 + 2:
                    fus = B_30
    if c10 == c58:
        if z2 < z58:
            if z10 <= z2:
                return B_0
            if not fus:
                if z10 >= z2 + 2:
                    fus = B_16
    if c60 == c58:
        if z59 < z58:
            if z60 <= z59:
                return B_5
            if not fus:
                if z60 >= z59 + 2:
                    fus = B_21
    if c42 == c58:
        if z50 < z58:
            if z42 <= z50:
                return B_10
            if not fus:
                if z42 >= z50 + 2:
                    fus = B_26
    if c56 == c58:
        if z57 < z58:
            if z56 <= z57:
                return B_15
            if not fus:
                if z56 >= z57 + 2:
                    fus = B_31
    return fus

def bf_59():
    fus = None
    if c4 == c59:
        if z3 < z59:
            if z4 <= z3:
                return B_1
            if not fus:
                if z4 >= z3 + 2:
                    fus = B_17
        if z60 < z59:
            if z4 <= z60:
                return B_4
            if not fus:
                if z4 >= z60 + 2:
                    fus = B_20
    if c2 == c59:
        if z3 < z59:
            if z2 <= z3:
                return B_3
            if not fus:
                if z2 >= z3 + 2:
                    fus = B_19
        if z58 < z59:
            if z2 <= z58:
                return B_12
            if not fus:
                if z2 >= z58 + 2:
                    fus = B_28
    if c52 == c59:
        if z60 < z59:
            if z52 <= z60:
                return B_6
            if not fus:
                if z52 >= z60 + 2:
                    fus = B_22
        if z51 < z59:
            if z52 <= z51:
                return B_9
            if not fus:
                if z52 >= z51 + 2:
                    fus = B_25
    if c50 == c59:
        if z51 < z59:
            if z50 <= z51:
                return B_11
            if not fus:
                if z50 >= z51 + 2:
                    fus = B_27
        if z58 < z59:
            if z50 <= z58:
                return B_14
            if not fus:
                if z50 >= z58 + 2:
                    fus = B_30
    if c11 == c59:
        if z3 < z59:
            if z11 <= z3:
                return B_0
            if not fus:
                if z11 >= z3 + 2:
                    fus = B_16
    if c61 == c59:
        if z60 < z59:
            if z61 <= z60:
                return B_5
            if not fus:
                if z61 >= z60 + 2:
                    fus = B_21
    if c43 == c59:
        if z51 < z59:
            if z43 <= z51:
                return B_10
            if not fus:
                if z43 >= z51 + 2:
                    fus = B_26
    if c57 == c59:
        if z58 < z59:
            if z57 <= z58:
                return B_15
            if not fus:
                if z57 >= z58 + 2:
                    fus = B_31
    return fus

def bf_60():
    fus = None
    if c5 == c60:
        if z4 < z60:
            if z5 <= z4:
                return B_1
            if not fus:
                if z5 >= z4 + 2:
                    fus = B_17
        if z61 < z60:
            if z5 <= z61:
                return B_4
            if not fus:
                if z5 >= z61 + 2:
                    fus = B_20
    if c3 == c60:
        if z4 < z60:
            if z3 <= z4:
                return B_3
            if not fus:
                if z3 >= z4 + 2:
                    fus = B_19
        if z59 < z60:
            if z3 <= z59:
                return B_12
            if not fus:
                if z3 >= z59 + 2:
                    fus = B_28
    if c53 == c60:
        if z61 < z60:
            if z53 <= z61:
                return B_6
            if not fus:
                if z53 >= z61 + 2:
                    fus = B_22
        if z52 < z60:
            if z53 <= z52:
                return B_9
            if not fus:
                if z53 >= z52 + 2:
                    fus = B_25
    if c51 == c60:
        if z52 < z60:
            if z51 <= z52:
                return B_11
            if not fus:
                if z51 >= z52 + 2:
                    fus = B_27
        if z59 < z60:
            if z51 <= z59:
                return B_14
            if not fus:
                if z51 >= z59 + 2:
                    fus = B_30
    if c12 == c60:
        if z4 < z60:
            if z12 <= z4:
                return B_0
            if not fus:
                if z12 >= z4 + 2:
                    fus = B_16
    if c62 == c60:
        if z61 < z60:
            if z62 <= z61:
                return B_5
            if not fus:
                if z62 >= z61 + 2:
                    fus = B_21
    if c44 == c60:
        if z52 < z60:
            if z44 <= z52:
                return B_10
            if not fus:
                if z44 >= z52 + 2:
                    fus = B_26
    if c58 == c60:
        if z59 < z60:
            if z58 <= z59:
                return B_15
            if not fus:
                if z58 >= z59 + 2:
                    fus = B_31
    return fus

def bf_61():
    fus = None
    if c6 == c61:
        if z5 < z61:
            if z6 <= z5:
                return B_1
            if not fus:
                if z6 >= z5 + 2:
                    fus = B_17
        if z62 < z61:
            if z6 <= z62:
                return B_4
            if not fus:
                if z6 >= z62 + 2:
                    fus = B_20
    if c4 == c61:
        if z5 < z61:
            if z4 <= z5:
                return B_3
            if not fus:
                if z4 >= z5 + 2:
                    fus = B_19
        if z60 < z61:
            if z4 <= z60:
                return B_12
            if not fus:
                if z4 >= z60 + 2:
                    fus = B_28
    if c54 == c61:
        if z62 < z61:
            if z54 <= z62:
                return B_6
            if not fus:
                if z54 >= z62 + 2:
                    fus = B_22
        if z53 < z61:
            if z54 <= z53:
                return B_9
            if not fus:
                if z54 >= z53 + 2:
                    fus = B_25
    if c52 == c61:
        if z53 < z61:
            if z52 <= z53:
                return B_11
            if not fus:
                if z52 >= z53 + 2:
                    fus = B_27
        if z60 < z61:
            if z52 <= z60:
                return B_14
            if not fus:
                if z52 >= z60 + 2:
                    fus = B_30
    if c13 == c61:
        if z5 < z61:
            if z13 <= z5:
                return B_0
            if not fus:
                if z13 >= z5 + 2:
                    fus = B_16
    if c63 == c61:
        if z62 < z61:
            if z63 <= z62:
                return B_5
            if not fus:
                if z63 >= z62 + 2:
                    fus = B_21
    if c45 == c61:
        if z53 < z61:
            if z45 <= z53:
                return B_10
            if not fus:
                if z45 >= z53 + 2:
                    fus = B_26
    if c59 == c61:
        if z60 < z61:
            if z59 <= z60:
                return B_15
            if not fus:
                if z59 >= z60 + 2:
                    fus = B_31
    return fus

def bf_62():
    fus = None
    if c7 == c62:
        if z6 < z62:
            if z7 <= z6:
                return B_1
            if not fus:
                if z7 >= z6 + 2:
                    fus = B_17
        if z63 < z62:
            if z7 <= z63:
                return B_4
            if not fus:
                if z7 >= z63 + 2:
                    fus = B_20
    if c5 == c62:
        if z6 < z62:
            if z5 <= z6:
                return B_3
            if not fus:
                if z5 >= z6 + 2:
                    fus = B_19
        if z61 < z62:
            if z5 <= z61:
                return B_12
            if not fus:
                if z5 >= z61 + 2:
                    fus = B_28
    if c55 == c62:
        if z63 < z62:
            if z55 <= z63:
                return B_6
            if not fus:
                if z55 >= z63 + 2:
                    fus = B_22
        if z54 < z62:
            if z55 <= z54:
                return B_9
            if not fus:
                if z55 >= z54 + 2:
                    fus = B_25
    if c53 == c62:
        if z54 < z62:
            if z53 <= z54:
                return B_11
            if not fus:
                if z53 >= z54 + 2:
                    fus = B_27
        if z61 < z62:
            if z53 <= z61:
                return B_14
            if not fus:
                if z53 >= z61 + 2:
                    fus = B_30
    if c14 == c62:
        if z6 < z62:
            if z14 <= z6:
                return B_0
            if not fus:
                if z14 >= z6 + 2:
                    fus = B_16
    if c56 == c62:
        if z63 < z62:
            if z56 <= z63:
                return B_5
            if not fus:
                if z56 >= z63 + 2:
                    fus = B_21
    if c46 == c62:
        if z54 < z62:
            if z46 <= z54:
                return B_10
            if not fus:
                if z46 >= z54 + 2:
                    fus = B_26
    if c60 == c62:
        if z61 < z62:
            if z60 <= z61:
                return B_15
            if not fus:
                if z60 >= z61 + 2:
                    fus = B_31
    return fus

def bf_63():
    fus = None
    if c0 == c63:
        if z7 < z63:
            if z0 <= z7:
                return B_1
            if not fus:
                if z0 >= z7 + 2:
                    fus = B_17
        if z56 < z63:
            if z0 <= z56:
                return B_4
            if not fus:
                if z0 >= z56 + 2:
                    fus = B_20
    if c6 == c63:
        if z7 < z63:
            if z6 <= z7:
                return B_3
            if not fus:
                if z6 >= z7 + 2:
                    fus = B_19
        if z62 < z63:
            if z6 <= z62:
                return B_12
            if not fus:
                if z6 >= z62 + 2:
                    fus = B_28
    if c48 == c63:
        if z56 < z63:
            if z48 <= z56:
                return B_6
            if not fus:
                if z48 >= z56 + 2:
                    fus = B_22
        if z55 < z63:
            if z48 <= z55:
                return B_9
            if not fus:
                if z48 >= z55 + 2:
                    fus = B_25
    if c54 == c63:
        if z55 < z63:
            if z54 <= z55:
                return B_11
            if not fus:
                if z54 >= z55 + 2:
                    fus = B_27
        if z62 < z63:
            if z54 <= z62:
                return B_14
            if not fus:
                if z54 >= z62 + 2:
                    fus = B_30
    if c15 == c63:
        if z7 < z63:
            if z15 <= z7:
                return B_0
            if not fus:
                if z15 >= z7 + 2:
                    fus = B_16
    if c57 == c63:
        if z56 < z63:
            if z57 <= z56:
                return B_5
            if not fus:
                if z57 >= z56 + 2:
                    fus = B_21
    if c47 == c63:
        if z55 < z63:
            if z47 <= z55:
                return B_10
            if not fus:
                if z47 >= z55 + 2:
                    fus = B_26
    if c61 == c63:
        if z62 < z63:
            if z61 <= z62:
                return B_15
            if not fus:
                if z61 >= z62 + 2:
                    fus = B_31
    return fus

def exec_bf(a, r, dcaef, ready):
    kind, n1a, n2a, d1_dir, d2_dir, rtf = r
    bm = n1a[a]
    bw = n2a[bm]
    push(d1_dir)
    dcaef(ready)
    if kind == 2:
        move(d1_dir)
        push(d2_dir)
        DAE[bw](d2_dir, ready)
        return bm + 1
    rtf()
    push(d2_dir)
    DCUR[bw]()
    return bw + 1

def exec_r1bf(r1, ready):
    r1u, r1md, r1b = r1
    kind, n1a, n2a, d1_dir, d2_dir, rtf = r1b
    bm = n1a[r1u]
    if GC[bm]() != GC[r1u]():
        move(r1md)
        bw = n2a[bm]
        push(d1_dir)
        DCUR_AE[r1u](ready)
        if kind == 2:
            move(d1_dir)
            push(d2_dir)
            DAE[bw](d2_dir, ready)
            return bm + 1
        rtf()
        push(d2_dir)
        DCUR[bw]()
        return bw + 1
    if kind == 2:
        move(r1md)
        push(d1_dir)
        DCUR[r1u]()
        DAE[bm](d1_dir, ready)
        return r1u + 1
    return 0

def db_0(ready):
    rev = None
    if c8 == c0:
        if z8 < z0:
            push(North)
            dcur_0()
            dae_8(North, ready)
            return 1
        if not rev:
            if z8 > z0:
                rev = R_0
    if c1 == c0:
        if z1 < z0:
            push(East)
            dcur_0()
            dae_1(East, ready)
            return 1
        if not rev:
            if z1 > z0:
                rev = R_1
    if c56 == c0:
        if z56 < z0:
            push(South)
            dcur_0()
            dae_56(South, ready)
            return 1
        if not rev:
            if z56 > z0:
                rev = R_2
    if c7 == c0:
        if z7 < z0:
            push(West)
            dcur_0()
            dae_7(West, ready)
            return 1
        if not rev:
            if z7 > z0:
                rev = R_3
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_0(rbd, ready)
        return b1
    if z0 > 1:
        r = bf_0()
        if r:
            return exec_bf(0, r, dcur_ae_0, ready)
    return 0

def db_1(ready):
    rev = None
    if c9 == c1:
        if z9 < z1:
            push(North)
            dcur_1()
            dae_9(North, ready)
            return 2
        if not rev:
            if z9 > z1:
                rev = R_4
    if c2 == c1:
        if z2 < z1:
            push(East)
            dcur_1()
            dae_2(East, ready)
            return 2
        if not rev:
            if z2 > z1:
                rev = R_5
    if c57 == c1:
        if z57 < z1:
            push(South)
            dcur_1()
            dae_57(South, ready)
            return 2
        if not rev:
            if z57 > z1:
                rev = R_6
    if c0 == c1:
        if z0 < z1:
            push(West)
            dcur_1()
            dae_0(West, ready)
            return 2
        if not rev:
            if z0 > z1:
                rev = R_7
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_1(rbd, ready)
        return b1
    if z1 > 1:
        r = bf_1()
        if r:
            return exec_bf(1, r, dcur_ae_1, ready)
    return 0

def db_2(ready):
    rev = None
    if c10 == c2:
        if z10 < z2:
            push(North)
            dcur_2()
            dae_10(North, ready)
            return 3
        if not rev:
            if z10 > z2:
                rev = R_8
    if c3 == c2:
        if z3 < z2:
            push(East)
            dcur_2()
            dae_3(East, ready)
            return 3
        if not rev:
            if z3 > z2:
                rev = R_9
    if c58 == c2:
        if z58 < z2:
            push(South)
            dcur_2()
            dae_58(South, ready)
            return 3
        if not rev:
            if z58 > z2:
                rev = R_10
    if c1 == c2:
        if z1 < z2:
            push(West)
            dcur_2()
            dae_1(West, ready)
            return 3
        if not rev:
            if z1 > z2:
                rev = R_11
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_2(rbd, ready)
        return b1
    if z2 > 1:
        r = bf_2()
        if r:
            return exec_bf(2, r, dcur_ae_2, ready)
    return 0

def db_3(ready):
    rev = None
    if c11 == c3:
        if z11 < z3:
            push(North)
            dcur_3()
            dae_11(North, ready)
            return 4
        if not rev:
            if z11 > z3:
                rev = R_12
    if c4 == c3:
        if z4 < z3:
            push(East)
            dcur_3()
            dae_4(East, ready)
            return 4
        if not rev:
            if z4 > z3:
                rev = R_13
    if c59 == c3:
        if z59 < z3:
            push(South)
            dcur_3()
            dae_59(South, ready)
            return 4
        if not rev:
            if z59 > z3:
                rev = R_14
    if c2 == c3:
        if z2 < z3:
            push(West)
            dcur_3()
            dae_2(West, ready)
            return 4
        if not rev:
            if z2 > z3:
                rev = R_15
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_3(rbd, ready)
        return b1
    if z3 > 1:
        r = bf_3()
        if r:
            return exec_bf(3, r, dcur_ae_3, ready)
    return 0

def db_4(ready):
    rev = None
    if c12 == c4:
        if z12 < z4:
            push(North)
            dcur_4()
            dae_12(North, ready)
            return 5
        if not rev:
            if z12 > z4:
                rev = R_16
    if c5 == c4:
        if z5 < z4:
            push(East)
            dcur_4()
            dae_5(East, ready)
            return 5
        if not rev:
            if z5 > z4:
                rev = R_17
    if c60 == c4:
        if z60 < z4:
            push(South)
            dcur_4()
            dae_60(South, ready)
            return 5
        if not rev:
            if z60 > z4:
                rev = R_18
    if c3 == c4:
        if z3 < z4:
            push(West)
            dcur_4()
            dae_3(West, ready)
            return 5
        if not rev:
            if z3 > z4:
                rev = R_19
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_4(rbd, ready)
        return b1
    if z4 > 1:
        r = bf_4()
        if r:
            return exec_bf(4, r, dcur_ae_4, ready)
    return 0

def db_5(ready):
    rev = None
    if c13 == c5:
        if z13 < z5:
            push(North)
            dcur_5()
            dae_13(North, ready)
            return 6
        if not rev:
            if z13 > z5:
                rev = R_20
    if c6 == c5:
        if z6 < z5:
            push(East)
            dcur_5()
            dae_6(East, ready)
            return 6
        if not rev:
            if z6 > z5:
                rev = R_21
    if c61 == c5:
        if z61 < z5:
            push(South)
            dcur_5()
            dae_61(South, ready)
            return 6
        if not rev:
            if z61 > z5:
                rev = R_22
    if c4 == c5:
        if z4 < z5:
            push(West)
            dcur_5()
            dae_4(West, ready)
            return 6
        if not rev:
            if z4 > z5:
                rev = R_23
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_5(rbd, ready)
        return b1
    if z5 > 1:
        r = bf_5()
        if r:
            return exec_bf(5, r, dcur_ae_5, ready)
    return 0

def db_6(ready):
    rev = None
    if c14 == c6:
        if z14 < z6:
            push(North)
            dcur_6()
            dae_14(North, ready)
            return 7
        if not rev:
            if z14 > z6:
                rev = R_24
    if c7 == c6:
        if z7 < z6:
            push(East)
            dcur_6()
            dae_7(East, ready)
            return 7
        if not rev:
            if z7 > z6:
                rev = R_25
    if c62 == c6:
        if z62 < z6:
            push(South)
            dcur_6()
            dae_62(South, ready)
            return 7
        if not rev:
            if z62 > z6:
                rev = R_26
    if c5 == c6:
        if z5 < z6:
            push(West)
            dcur_6()
            dae_5(West, ready)
            return 7
        if not rev:
            if z5 > z6:
                rev = R_27
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_6(rbd, ready)
        return b1
    if z6 > 1:
        r = bf_6()
        if r:
            return exec_bf(6, r, dcur_ae_6, ready)
    return 0

def db_7(ready):
    rev = None
    if c15 == c7:
        if z15 < z7:
            push(North)
            dcur_7()
            dae_15(North, ready)
            return 8
        if not rev:
            if z15 > z7:
                rev = R_28
    if c0 == c7:
        if z0 < z7:
            push(East)
            dcur_7()
            dae_0(East, ready)
            return 8
        if not rev:
            if z0 > z7:
                rev = R_29
    if c63 == c7:
        if z63 < z7:
            push(South)
            dcur_7()
            dae_63(South, ready)
            return 8
        if not rev:
            if z63 > z7:
                rev = R_30
    if c6 == c7:
        if z6 < z7:
            push(West)
            dcur_7()
            dae_6(West, ready)
            return 8
        if not rev:
            if z6 > z7:
                rev = R_31
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_7(rbd, ready)
        return b1
    if z7 > 1:
        r = bf_7()
        if r:
            return exec_bf(7, r, dcur_ae_7, ready)
    return 0

def db_8(ready):
    rev = None
    if c16 == c8:
        if z16 < z8:
            push(North)
            dcur_8()
            dae_16(North, ready)
            return 9
        if not rev:
            if z16 > z8:
                rev = R_32
    if c9 == c8:
        if z9 < z8:
            push(East)
            dcur_8()
            dae_9(East, ready)
            return 9
        if not rev:
            if z9 > z8:
                rev = R_33
    if c0 == c8:
        if z0 < z8:
            push(South)
            dcur_8()
            dae_0(South, ready)
            return 9
        if not rev:
            if z0 > z8:
                rev = R_34
    if c15 == c8:
        if z15 < z8:
            push(West)
            dcur_8()
            dae_15(West, ready)
            return 9
        if not rev:
            if z15 > z8:
                rev = R_35
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_8(rbd, ready)
        return b1
    if z8 > 1:
        r = bf_8()
        if r:
            return exec_bf(8, r, dcur_ae_8, ready)
    return 0

def db_9(ready):
    rev = None
    if c17 == c9:
        if z17 < z9:
            push(North)
            dcur_9()
            dae_17(North, ready)
            return 10
        if not rev:
            if z17 > z9:
                rev = R_36
    if c10 == c9:
        if z10 < z9:
            push(East)
            dcur_9()
            dae_10(East, ready)
            return 10
        if not rev:
            if z10 > z9:
                rev = R_37
    if c1 == c9:
        if z1 < z9:
            push(South)
            dcur_9()
            dae_1(South, ready)
            return 10
        if not rev:
            if z1 > z9:
                rev = R_38
    if c8 == c9:
        if z8 < z9:
            push(West)
            dcur_9()
            dae_8(West, ready)
            return 10
        if not rev:
            if z8 > z9:
                rev = R_39
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_9(rbd, ready)
        return b1
    if z9 > 1:
        r = bf_9()
        if r:
            return exec_bf(9, r, dcur_ae_9, ready)
    return 0

def db_10(ready):
    rev = None
    if c18 == c10:
        if z18 < z10:
            push(North)
            dcur_10()
            dae_18(North, ready)
            return 11
        if not rev:
            if z18 > z10:
                rev = R_40
    if c11 == c10:
        if z11 < z10:
            push(East)
            dcur_10()
            dae_11(East, ready)
            return 11
        if not rev:
            if z11 > z10:
                rev = R_41
    if c2 == c10:
        if z2 < z10:
            push(South)
            dcur_10()
            dae_2(South, ready)
            return 11
        if not rev:
            if z2 > z10:
                rev = R_42
    if c9 == c10:
        if z9 < z10:
            push(West)
            dcur_10()
            dae_9(West, ready)
            return 11
        if not rev:
            if z9 > z10:
                rev = R_43
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_10(rbd, ready)
        return b1
    if z10 > 1:
        r = bf_10()
        if r:
            return exec_bf(10, r, dcur_ae_10, ready)
    return 0

def db_11(ready):
    rev = None
    if c19 == c11:
        if z19 < z11:
            push(North)
            dcur_11()
            dae_19(North, ready)
            return 12
        if not rev:
            if z19 > z11:
                rev = R_44
    if c12 == c11:
        if z12 < z11:
            push(East)
            dcur_11()
            dae_12(East, ready)
            return 12
        if not rev:
            if z12 > z11:
                rev = R_45
    if c3 == c11:
        if z3 < z11:
            push(South)
            dcur_11()
            dae_3(South, ready)
            return 12
        if not rev:
            if z3 > z11:
                rev = R_46
    if c10 == c11:
        if z10 < z11:
            push(West)
            dcur_11()
            dae_10(West, ready)
            return 12
        if not rev:
            if z10 > z11:
                rev = R_47
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_11(rbd, ready)
        return b1
    if z11 > 1:
        r = bf_11()
        if r:
            return exec_bf(11, r, dcur_ae_11, ready)
    return 0

def db_12(ready):
    rev = None
    if c20 == c12:
        if z20 < z12:
            push(North)
            dcur_12()
            dae_20(North, ready)
            return 13
        if not rev:
            if z20 > z12:
                rev = R_48
    if c13 == c12:
        if z13 < z12:
            push(East)
            dcur_12()
            dae_13(East, ready)
            return 13
        if not rev:
            if z13 > z12:
                rev = R_49
    if c4 == c12:
        if z4 < z12:
            push(South)
            dcur_12()
            dae_4(South, ready)
            return 13
        if not rev:
            if z4 > z12:
                rev = R_50
    if c11 == c12:
        if z11 < z12:
            push(West)
            dcur_12()
            dae_11(West, ready)
            return 13
        if not rev:
            if z11 > z12:
                rev = R_51
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_12(rbd, ready)
        return b1
    if z12 > 1:
        r = bf_12()
        if r:
            return exec_bf(12, r, dcur_ae_12, ready)
    return 0

def db_13(ready):
    rev = None
    if c21 == c13:
        if z21 < z13:
            push(North)
            dcur_13()
            dae_21(North, ready)
            return 14
        if not rev:
            if z21 > z13:
                rev = R_52
    if c14 == c13:
        if z14 < z13:
            push(East)
            dcur_13()
            dae_14(East, ready)
            return 14
        if not rev:
            if z14 > z13:
                rev = R_53
    if c5 == c13:
        if z5 < z13:
            push(South)
            dcur_13()
            dae_5(South, ready)
            return 14
        if not rev:
            if z5 > z13:
                rev = R_54
    if c12 == c13:
        if z12 < z13:
            push(West)
            dcur_13()
            dae_12(West, ready)
            return 14
        if not rev:
            if z12 > z13:
                rev = R_55
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_13(rbd, ready)
        return b1
    if z13 > 1:
        r = bf_13()
        if r:
            return exec_bf(13, r, dcur_ae_13, ready)
    return 0

def db_14(ready):
    rev = None
    if c22 == c14:
        if z22 < z14:
            push(North)
            dcur_14()
            dae_22(North, ready)
            return 15
        if not rev:
            if z22 > z14:
                rev = R_56
    if c15 == c14:
        if z15 < z14:
            push(East)
            dcur_14()
            dae_15(East, ready)
            return 15
        if not rev:
            if z15 > z14:
                rev = R_57
    if c6 == c14:
        if z6 < z14:
            push(South)
            dcur_14()
            dae_6(South, ready)
            return 15
        if not rev:
            if z6 > z14:
                rev = R_58
    if c13 == c14:
        if z13 < z14:
            push(West)
            dcur_14()
            dae_13(West, ready)
            return 15
        if not rev:
            if z13 > z14:
                rev = R_59
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_14(rbd, ready)
        return b1
    if z14 > 1:
        r = bf_14()
        if r:
            return exec_bf(14, r, dcur_ae_14, ready)
    return 0

def db_15(ready):
    rev = None
    if c23 == c15:
        if z23 < z15:
            push(North)
            dcur_15()
            dae_23(North, ready)
            return 16
        if not rev:
            if z23 > z15:
                rev = R_60
    if c8 == c15:
        if z8 < z15:
            push(East)
            dcur_15()
            dae_8(East, ready)
            return 16
        if not rev:
            if z8 > z15:
                rev = R_61
    if c7 == c15:
        if z7 < z15:
            push(South)
            dcur_15()
            dae_7(South, ready)
            return 16
        if not rev:
            if z7 > z15:
                rev = R_62
    if c14 == c15:
        if z14 < z15:
            push(West)
            dcur_15()
            dae_14(West, ready)
            return 16
        if not rev:
            if z14 > z15:
                rev = R_63
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_15(rbd, ready)
        return b1
    if z15 > 1:
        r = bf_15()
        if r:
            return exec_bf(15, r, dcur_ae_15, ready)
    return 0

def db_16(ready):
    rev = None
    if c24 == c16:
        if z24 < z16:
            push(North)
            dcur_16()
            dae_24(North, ready)
            return 17
        if not rev:
            if z24 > z16:
                rev = R_64
    if c17 == c16:
        if z17 < z16:
            push(East)
            dcur_16()
            dae_17(East, ready)
            return 17
        if not rev:
            if z17 > z16:
                rev = R_65
    if c8 == c16:
        if z8 < z16:
            push(South)
            dcur_16()
            dae_8(South, ready)
            return 17
        if not rev:
            if z8 > z16:
                rev = R_66
    if c23 == c16:
        if z23 < z16:
            push(West)
            dcur_16()
            dae_23(West, ready)
            return 17
        if not rev:
            if z23 > z16:
                rev = R_67
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_16(rbd, ready)
        return b1
    if z16 > 1:
        r = bf_16()
        if r:
            return exec_bf(16, r, dcur_ae_16, ready)
    return 0

def db_17(ready):
    rev = None
    if c25 == c17:
        if z25 < z17:
            push(North)
            dcur_17()
            dae_25(North, ready)
            return 18
        if not rev:
            if z25 > z17:
                rev = R_68
    if c18 == c17:
        if z18 < z17:
            push(East)
            dcur_17()
            dae_18(East, ready)
            return 18
        if not rev:
            if z18 > z17:
                rev = R_69
    if c9 == c17:
        if z9 < z17:
            push(South)
            dcur_17()
            dae_9(South, ready)
            return 18
        if not rev:
            if z9 > z17:
                rev = R_70
    if c16 == c17:
        if z16 < z17:
            push(West)
            dcur_17()
            dae_16(West, ready)
            return 18
        if not rev:
            if z16 > z17:
                rev = R_71
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_17(rbd, ready)
        return b1
    if z17 > 1:
        r = bf_17()
        if r:
            return exec_bf(17, r, dcur_ae_17, ready)
    return 0

def db_18(ready):
    rev = None
    if c26 == c18:
        if z26 < z18:
            push(North)
            dcur_18()
            dae_26(North, ready)
            return 19
        if not rev:
            if z26 > z18:
                rev = R_72
    if c19 == c18:
        if z19 < z18:
            push(East)
            dcur_18()
            dae_19(East, ready)
            return 19
        if not rev:
            if z19 > z18:
                rev = R_73
    if c10 == c18:
        if z10 < z18:
            push(South)
            dcur_18()
            dae_10(South, ready)
            return 19
        if not rev:
            if z10 > z18:
                rev = R_74
    if c17 == c18:
        if z17 < z18:
            push(West)
            dcur_18()
            dae_17(West, ready)
            return 19
        if not rev:
            if z17 > z18:
                rev = R_75
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_18(rbd, ready)
        return b1
    if z18 > 1:
        r = bf_18()
        if r:
            return exec_bf(18, r, dcur_ae_18, ready)
    return 0

def db_19(ready):
    rev = None
    if c27 == c19:
        if z27 < z19:
            push(North)
            dcur_19()
            dae_27(North, ready)
            return 20
        if not rev:
            if z27 > z19:
                rev = R_76
    if c20 == c19:
        if z20 < z19:
            push(East)
            dcur_19()
            dae_20(East, ready)
            return 20
        if not rev:
            if z20 > z19:
                rev = R_77
    if c11 == c19:
        if z11 < z19:
            push(South)
            dcur_19()
            dae_11(South, ready)
            return 20
        if not rev:
            if z11 > z19:
                rev = R_78
    if c18 == c19:
        if z18 < z19:
            push(West)
            dcur_19()
            dae_18(West, ready)
            return 20
        if not rev:
            if z18 > z19:
                rev = R_79
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_19(rbd, ready)
        return b1
    if z19 > 1:
        r = bf_19()
        if r:
            return exec_bf(19, r, dcur_ae_19, ready)
    return 0

def db_20(ready):
    rev = None
    if c28 == c20:
        if z28 < z20:
            push(North)
            dcur_20()
            dae_28(North, ready)
            return 21
        if not rev:
            if z28 > z20:
                rev = R_80
    if c21 == c20:
        if z21 < z20:
            push(East)
            dcur_20()
            dae_21(East, ready)
            return 21
        if not rev:
            if z21 > z20:
                rev = R_81
    if c12 == c20:
        if z12 < z20:
            push(South)
            dcur_20()
            dae_12(South, ready)
            return 21
        if not rev:
            if z12 > z20:
                rev = R_82
    if c19 == c20:
        if z19 < z20:
            push(West)
            dcur_20()
            dae_19(West, ready)
            return 21
        if not rev:
            if z19 > z20:
                rev = R_83
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_20(rbd, ready)
        return b1
    if z20 > 1:
        r = bf_20()
        if r:
            return exec_bf(20, r, dcur_ae_20, ready)
    return 0

def db_21(ready):
    rev = None
    if c29 == c21:
        if z29 < z21:
            push(North)
            dcur_21()
            dae_29(North, ready)
            return 22
        if not rev:
            if z29 > z21:
                rev = R_84
    if c22 == c21:
        if z22 < z21:
            push(East)
            dcur_21()
            dae_22(East, ready)
            return 22
        if not rev:
            if z22 > z21:
                rev = R_85
    if c13 == c21:
        if z13 < z21:
            push(South)
            dcur_21()
            dae_13(South, ready)
            return 22
        if not rev:
            if z13 > z21:
                rev = R_86
    if c20 == c21:
        if z20 < z21:
            push(West)
            dcur_21()
            dae_20(West, ready)
            return 22
        if not rev:
            if z20 > z21:
                rev = R_87
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_21(rbd, ready)
        return b1
    if z21 > 1:
        r = bf_21()
        if r:
            return exec_bf(21, r, dcur_ae_21, ready)
    return 0

def db_22(ready):
    rev = None
    if c30 == c22:
        if z30 < z22:
            push(North)
            dcur_22()
            dae_30(North, ready)
            return 23
        if not rev:
            if z30 > z22:
                rev = R_88
    if c23 == c22:
        if z23 < z22:
            push(East)
            dcur_22()
            dae_23(East, ready)
            return 23
        if not rev:
            if z23 > z22:
                rev = R_89
    if c14 == c22:
        if z14 < z22:
            push(South)
            dcur_22()
            dae_14(South, ready)
            return 23
        if not rev:
            if z14 > z22:
                rev = R_90
    if c21 == c22:
        if z21 < z22:
            push(West)
            dcur_22()
            dae_21(West, ready)
            return 23
        if not rev:
            if z21 > z22:
                rev = R_91
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_22(rbd, ready)
        return b1
    if z22 > 1:
        r = bf_22()
        if r:
            return exec_bf(22, r, dcur_ae_22, ready)
    return 0

def db_23(ready):
    rev = None
    if c31 == c23:
        if z31 < z23:
            push(North)
            dcur_23()
            dae_31(North, ready)
            return 24
        if not rev:
            if z31 > z23:
                rev = R_92
    if c16 == c23:
        if z16 < z23:
            push(East)
            dcur_23()
            dae_16(East, ready)
            return 24
        if not rev:
            if z16 > z23:
                rev = R_93
    if c15 == c23:
        if z15 < z23:
            push(South)
            dcur_23()
            dae_15(South, ready)
            return 24
        if not rev:
            if z15 > z23:
                rev = R_94
    if c22 == c23:
        if z22 < z23:
            push(West)
            dcur_23()
            dae_22(West, ready)
            return 24
        if not rev:
            if z22 > z23:
                rev = R_95
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_23(rbd, ready)
        return b1
    if z23 > 1:
        r = bf_23()
        if r:
            return exec_bf(23, r, dcur_ae_23, ready)
    return 0

def db_24(ready):
    rev = None
    if c32 == c24:
        if z32 < z24:
            push(North)
            dcur_24()
            dae_32(North, ready)
            return 25
        if not rev:
            if z32 > z24:
                rev = R_96
    if c25 == c24:
        if z25 < z24:
            push(East)
            dcur_24()
            dae_25(East, ready)
            return 25
        if not rev:
            if z25 > z24:
                rev = R_97
    if c16 == c24:
        if z16 < z24:
            push(South)
            dcur_24()
            dae_16(South, ready)
            return 25
        if not rev:
            if z16 > z24:
                rev = R_98
    if c31 == c24:
        if z31 < z24:
            push(West)
            dcur_24()
            dae_31(West, ready)
            return 25
        if not rev:
            if z31 > z24:
                rev = R_99
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_24(rbd, ready)
        return b1
    if z24 > 1:
        r = bf_24()
        if r:
            return exec_bf(24, r, dcur_ae_24, ready)
    return 0

def db_25(ready):
    rev = None
    if c33 == c25:
        if z33 < z25:
            push(North)
            dcur_25()
            dae_33(North, ready)
            return 26
        if not rev:
            if z33 > z25:
                rev = R_100
    if c26 == c25:
        if z26 < z25:
            push(East)
            dcur_25()
            dae_26(East, ready)
            return 26
        if not rev:
            if z26 > z25:
                rev = R_101
    if c17 == c25:
        if z17 < z25:
            push(South)
            dcur_25()
            dae_17(South, ready)
            return 26
        if not rev:
            if z17 > z25:
                rev = R_102
    if c24 == c25:
        if z24 < z25:
            push(West)
            dcur_25()
            dae_24(West, ready)
            return 26
        if not rev:
            if z24 > z25:
                rev = R_103
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_25(rbd, ready)
        return b1
    if z25 > 1:
        r = bf_25()
        if r:
            return exec_bf(25, r, dcur_ae_25, ready)
    return 0

def db_26(ready):
    rev = None
    if c34 == c26:
        if z34 < z26:
            push(North)
            dcur_26()
            dae_34(North, ready)
            return 27
        if not rev:
            if z34 > z26:
                rev = R_104
    if c27 == c26:
        if z27 < z26:
            push(East)
            dcur_26()
            dae_27(East, ready)
            return 27
        if not rev:
            if z27 > z26:
                rev = R_105
    if c18 == c26:
        if z18 < z26:
            push(South)
            dcur_26()
            dae_18(South, ready)
            return 27
        if not rev:
            if z18 > z26:
                rev = R_106
    if c25 == c26:
        if z25 < z26:
            push(West)
            dcur_26()
            dae_25(West, ready)
            return 27
        if not rev:
            if z25 > z26:
                rev = R_107
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_26(rbd, ready)
        return b1
    if z26 > 1:
        r = bf_26()
        if r:
            return exec_bf(26, r, dcur_ae_26, ready)
    return 0

def db_27(ready):
    rev = None
    if c35 == c27:
        if z35 < z27:
            push(North)
            dcur_27()
            dae_35(North, ready)
            return 28
        if not rev:
            if z35 > z27:
                rev = R_108
    if c28 == c27:
        if z28 < z27:
            push(East)
            dcur_27()
            dae_28(East, ready)
            return 28
        if not rev:
            if z28 > z27:
                rev = R_109
    if c19 == c27:
        if z19 < z27:
            push(South)
            dcur_27()
            dae_19(South, ready)
            return 28
        if not rev:
            if z19 > z27:
                rev = R_110
    if c26 == c27:
        if z26 < z27:
            push(West)
            dcur_27()
            dae_26(West, ready)
            return 28
        if not rev:
            if z26 > z27:
                rev = R_111
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_27(rbd, ready)
        return b1
    if z27 > 1:
        r = bf_27()
        if r:
            return exec_bf(27, r, dcur_ae_27, ready)
    return 0

def db_28(ready):
    rev = None
    if c36 == c28:
        if z36 < z28:
            push(North)
            dcur_28()
            dae_36(North, ready)
            return 29
        if not rev:
            if z36 > z28:
                rev = R_112
    if c29 == c28:
        if z29 < z28:
            push(East)
            dcur_28()
            dae_29(East, ready)
            return 29
        if not rev:
            if z29 > z28:
                rev = R_113
    if c20 == c28:
        if z20 < z28:
            push(South)
            dcur_28()
            dae_20(South, ready)
            return 29
        if not rev:
            if z20 > z28:
                rev = R_114
    if c27 == c28:
        if z27 < z28:
            push(West)
            dcur_28()
            dae_27(West, ready)
            return 29
        if not rev:
            if z27 > z28:
                rev = R_115
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_28(rbd, ready)
        return b1
    if z28 > 1:
        r = bf_28()
        if r:
            return exec_bf(28, r, dcur_ae_28, ready)
    return 0

def db_29(ready):
    rev = None
    if c37 == c29:
        if z37 < z29:
            push(North)
            dcur_29()
            dae_37(North, ready)
            return 30
        if not rev:
            if z37 > z29:
                rev = R_116
    if c30 == c29:
        if z30 < z29:
            push(East)
            dcur_29()
            dae_30(East, ready)
            return 30
        if not rev:
            if z30 > z29:
                rev = R_117
    if c21 == c29:
        if z21 < z29:
            push(South)
            dcur_29()
            dae_21(South, ready)
            return 30
        if not rev:
            if z21 > z29:
                rev = R_118
    if c28 == c29:
        if z28 < z29:
            push(West)
            dcur_29()
            dae_28(West, ready)
            return 30
        if not rev:
            if z28 > z29:
                rev = R_119
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_29(rbd, ready)
        return b1
    if z29 > 1:
        r = bf_29()
        if r:
            return exec_bf(29, r, dcur_ae_29, ready)
    return 0

def db_30(ready):
    rev = None
    if c38 == c30:
        if z38 < z30:
            push(North)
            dcur_30()
            dae_38(North, ready)
            return 31
        if not rev:
            if z38 > z30:
                rev = R_120
    if c31 == c30:
        if z31 < z30:
            push(East)
            dcur_30()
            dae_31(East, ready)
            return 31
        if not rev:
            if z31 > z30:
                rev = R_121
    if c22 == c30:
        if z22 < z30:
            push(South)
            dcur_30()
            dae_22(South, ready)
            return 31
        if not rev:
            if z22 > z30:
                rev = R_122
    if c29 == c30:
        if z29 < z30:
            push(West)
            dcur_30()
            dae_29(West, ready)
            return 31
        if not rev:
            if z29 > z30:
                rev = R_123
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_30(rbd, ready)
        return b1
    if z30 > 1:
        r = bf_30()
        if r:
            return exec_bf(30, r, dcur_ae_30, ready)
    return 0

def db_31(ready):
    rev = None
    if c39 == c31:
        if z39 < z31:
            push(North)
            dcur_31()
            dae_39(North, ready)
            return 32
        if not rev:
            if z39 > z31:
                rev = R_124
    if c24 == c31:
        if z24 < z31:
            push(East)
            dcur_31()
            dae_24(East, ready)
            return 32
        if not rev:
            if z24 > z31:
                rev = R_125
    if c23 == c31:
        if z23 < z31:
            push(South)
            dcur_31()
            dae_23(South, ready)
            return 32
        if not rev:
            if z23 > z31:
                rev = R_126
    if c30 == c31:
        if z30 < z31:
            push(West)
            dcur_31()
            dae_30(West, ready)
            return 32
        if not rev:
            if z30 > z31:
                rev = R_127
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_31(rbd, ready)
        return b1
    if z31 > 1:
        r = bf_31()
        if r:
            return exec_bf(31, r, dcur_ae_31, ready)
    return 0

def db_32(ready):
    rev = None
    if c40 == c32:
        if z40 < z32:
            push(North)
            dcur_32()
            dae_40(North, ready)
            return 33
        if not rev:
            if z40 > z32:
                rev = R_128
    if c33 == c32:
        if z33 < z32:
            push(East)
            dcur_32()
            dae_33(East, ready)
            return 33
        if not rev:
            if z33 > z32:
                rev = R_129
    if c24 == c32:
        if z24 < z32:
            push(South)
            dcur_32()
            dae_24(South, ready)
            return 33
        if not rev:
            if z24 > z32:
                rev = R_130
    if c39 == c32:
        if z39 < z32:
            push(West)
            dcur_32()
            dae_39(West, ready)
            return 33
        if not rev:
            if z39 > z32:
                rev = R_131
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_32(rbd, ready)
        return b1
    if z32 > 1:
        r = bf_32()
        if r:
            return exec_bf(32, r, dcur_ae_32, ready)
    return 0

def db_33(ready):
    rev = None
    if c41 == c33:
        if z41 < z33:
            push(North)
            dcur_33()
            dae_41(North, ready)
            return 34
        if not rev:
            if z41 > z33:
                rev = R_132
    if c34 == c33:
        if z34 < z33:
            push(East)
            dcur_33()
            dae_34(East, ready)
            return 34
        if not rev:
            if z34 > z33:
                rev = R_133
    if c25 == c33:
        if z25 < z33:
            push(South)
            dcur_33()
            dae_25(South, ready)
            return 34
        if not rev:
            if z25 > z33:
                rev = R_134
    if c32 == c33:
        if z32 < z33:
            push(West)
            dcur_33()
            dae_32(West, ready)
            return 34
        if not rev:
            if z32 > z33:
                rev = R_135
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_33(rbd, ready)
        return b1
    if z33 > 1:
        r = bf_33()
        if r:
            return exec_bf(33, r, dcur_ae_33, ready)
    return 0

def db_34(ready):
    rev = None
    if c42 == c34:
        if z42 < z34:
            push(North)
            dcur_34()
            dae_42(North, ready)
            return 35
        if not rev:
            if z42 > z34:
                rev = R_136
    if c35 == c34:
        if z35 < z34:
            push(East)
            dcur_34()
            dae_35(East, ready)
            return 35
        if not rev:
            if z35 > z34:
                rev = R_137
    if c26 == c34:
        if z26 < z34:
            push(South)
            dcur_34()
            dae_26(South, ready)
            return 35
        if not rev:
            if z26 > z34:
                rev = R_138
    if c33 == c34:
        if z33 < z34:
            push(West)
            dcur_34()
            dae_33(West, ready)
            return 35
        if not rev:
            if z33 > z34:
                rev = R_139
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_34(rbd, ready)
        return b1
    if z34 > 1:
        r = bf_34()
        if r:
            return exec_bf(34, r, dcur_ae_34, ready)
    return 0

def db_35(ready):
    rev = None
    if c43 == c35:
        if z43 < z35:
            push(North)
            dcur_35()
            dae_43(North, ready)
            return 36
        if not rev:
            if z43 > z35:
                rev = R_140
    if c36 == c35:
        if z36 < z35:
            push(East)
            dcur_35()
            dae_36(East, ready)
            return 36
        if not rev:
            if z36 > z35:
                rev = R_141
    if c27 == c35:
        if z27 < z35:
            push(South)
            dcur_35()
            dae_27(South, ready)
            return 36
        if not rev:
            if z27 > z35:
                rev = R_142
    if c34 == c35:
        if z34 < z35:
            push(West)
            dcur_35()
            dae_34(West, ready)
            return 36
        if not rev:
            if z34 > z35:
                rev = R_143
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_35(rbd, ready)
        return b1
    if z35 > 1:
        r = bf_35()
        if r:
            return exec_bf(35, r, dcur_ae_35, ready)
    return 0

def db_36(ready):
    rev = None
    if c44 == c36:
        if z44 < z36:
            push(North)
            dcur_36()
            dae_44(North, ready)
            return 37
        if not rev:
            if z44 > z36:
                rev = R_144
    if c37 == c36:
        if z37 < z36:
            push(East)
            dcur_36()
            dae_37(East, ready)
            return 37
        if not rev:
            if z37 > z36:
                rev = R_145
    if c28 == c36:
        if z28 < z36:
            push(South)
            dcur_36()
            dae_28(South, ready)
            return 37
        if not rev:
            if z28 > z36:
                rev = R_146
    if c35 == c36:
        if z35 < z36:
            push(West)
            dcur_36()
            dae_35(West, ready)
            return 37
        if not rev:
            if z35 > z36:
                rev = R_147
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_36(rbd, ready)
        return b1
    if z36 > 1:
        r = bf_36()
        if r:
            return exec_bf(36, r, dcur_ae_36, ready)
    return 0

def db_37(ready):
    rev = None
    if c45 == c37:
        if z45 < z37:
            push(North)
            dcur_37()
            dae_45(North, ready)
            return 38
        if not rev:
            if z45 > z37:
                rev = R_148
    if c38 == c37:
        if z38 < z37:
            push(East)
            dcur_37()
            dae_38(East, ready)
            return 38
        if not rev:
            if z38 > z37:
                rev = R_149
    if c29 == c37:
        if z29 < z37:
            push(South)
            dcur_37()
            dae_29(South, ready)
            return 38
        if not rev:
            if z29 > z37:
                rev = R_150
    if c36 == c37:
        if z36 < z37:
            push(West)
            dcur_37()
            dae_36(West, ready)
            return 38
        if not rev:
            if z36 > z37:
                rev = R_151
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_37(rbd, ready)
        return b1
    if z37 > 1:
        r = bf_37()
        if r:
            return exec_bf(37, r, dcur_ae_37, ready)
    return 0

def db_38(ready):
    rev = None
    if c46 == c38:
        if z46 < z38:
            push(North)
            dcur_38()
            dae_46(North, ready)
            return 39
        if not rev:
            if z46 > z38:
                rev = R_152
    if c39 == c38:
        if z39 < z38:
            push(East)
            dcur_38()
            dae_39(East, ready)
            return 39
        if not rev:
            if z39 > z38:
                rev = R_153
    if c30 == c38:
        if z30 < z38:
            push(South)
            dcur_38()
            dae_30(South, ready)
            return 39
        if not rev:
            if z30 > z38:
                rev = R_154
    if c37 == c38:
        if z37 < z38:
            push(West)
            dcur_38()
            dae_37(West, ready)
            return 39
        if not rev:
            if z37 > z38:
                rev = R_155
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_38(rbd, ready)
        return b1
    if z38 > 1:
        r = bf_38()
        if r:
            return exec_bf(38, r, dcur_ae_38, ready)
    return 0

def db_39(ready):
    rev = None
    if c47 == c39:
        if z47 < z39:
            push(North)
            dcur_39()
            dae_47(North, ready)
            return 40
        if not rev:
            if z47 > z39:
                rev = R_156
    if c32 == c39:
        if z32 < z39:
            push(East)
            dcur_39()
            dae_32(East, ready)
            return 40
        if not rev:
            if z32 > z39:
                rev = R_157
    if c31 == c39:
        if z31 < z39:
            push(South)
            dcur_39()
            dae_31(South, ready)
            return 40
        if not rev:
            if z31 > z39:
                rev = R_158
    if c38 == c39:
        if z38 < z39:
            push(West)
            dcur_39()
            dae_38(West, ready)
            return 40
        if not rev:
            if z38 > z39:
                rev = R_159
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_39(rbd, ready)
        return b1
    if z39 > 1:
        r = bf_39()
        if r:
            return exec_bf(39, r, dcur_ae_39, ready)
    return 0

def db_40(ready):
    rev = None
    if c48 == c40:
        if z48 < z40:
            push(North)
            dcur_40()
            dae_48(North, ready)
            return 41
        if not rev:
            if z48 > z40:
                rev = R_160
    if c41 == c40:
        if z41 < z40:
            push(East)
            dcur_40()
            dae_41(East, ready)
            return 41
        if not rev:
            if z41 > z40:
                rev = R_161
    if c32 == c40:
        if z32 < z40:
            push(South)
            dcur_40()
            dae_32(South, ready)
            return 41
        if not rev:
            if z32 > z40:
                rev = R_162
    if c47 == c40:
        if z47 < z40:
            push(West)
            dcur_40()
            dae_47(West, ready)
            return 41
        if not rev:
            if z47 > z40:
                rev = R_163
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_40(rbd, ready)
        return b1
    if z40 > 1:
        r = bf_40()
        if r:
            return exec_bf(40, r, dcur_ae_40, ready)
    return 0

def db_41(ready):
    rev = None
    if c49 == c41:
        if z49 < z41:
            push(North)
            dcur_41()
            dae_49(North, ready)
            return 42
        if not rev:
            if z49 > z41:
                rev = R_164
    if c42 == c41:
        if z42 < z41:
            push(East)
            dcur_41()
            dae_42(East, ready)
            return 42
        if not rev:
            if z42 > z41:
                rev = R_165
    if c33 == c41:
        if z33 < z41:
            push(South)
            dcur_41()
            dae_33(South, ready)
            return 42
        if not rev:
            if z33 > z41:
                rev = R_166
    if c40 == c41:
        if z40 < z41:
            push(West)
            dcur_41()
            dae_40(West, ready)
            return 42
        if not rev:
            if z40 > z41:
                rev = R_167
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_41(rbd, ready)
        return b1
    if z41 > 1:
        r = bf_41()
        if r:
            return exec_bf(41, r, dcur_ae_41, ready)
    return 0

def db_42(ready):
    rev = None
    if c50 == c42:
        if z50 < z42:
            push(North)
            dcur_42()
            dae_50(North, ready)
            return 43
        if not rev:
            if z50 > z42:
                rev = R_168
    if c43 == c42:
        if z43 < z42:
            push(East)
            dcur_42()
            dae_43(East, ready)
            return 43
        if not rev:
            if z43 > z42:
                rev = R_169
    if c34 == c42:
        if z34 < z42:
            push(South)
            dcur_42()
            dae_34(South, ready)
            return 43
        if not rev:
            if z34 > z42:
                rev = R_170
    if c41 == c42:
        if z41 < z42:
            push(West)
            dcur_42()
            dae_41(West, ready)
            return 43
        if not rev:
            if z41 > z42:
                rev = R_171
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_42(rbd, ready)
        return b1
    if z42 > 1:
        r = bf_42()
        if r:
            return exec_bf(42, r, dcur_ae_42, ready)
    return 0

def db_43(ready):
    rev = None
    if c51 == c43:
        if z51 < z43:
            push(North)
            dcur_43()
            dae_51(North, ready)
            return 44
        if not rev:
            if z51 > z43:
                rev = R_172
    if c44 == c43:
        if z44 < z43:
            push(East)
            dcur_43()
            dae_44(East, ready)
            return 44
        if not rev:
            if z44 > z43:
                rev = R_173
    if c35 == c43:
        if z35 < z43:
            push(South)
            dcur_43()
            dae_35(South, ready)
            return 44
        if not rev:
            if z35 > z43:
                rev = R_174
    if c42 == c43:
        if z42 < z43:
            push(West)
            dcur_43()
            dae_42(West, ready)
            return 44
        if not rev:
            if z42 > z43:
                rev = R_175
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_43(rbd, ready)
        return b1
    if z43 > 1:
        r = bf_43()
        if r:
            return exec_bf(43, r, dcur_ae_43, ready)
    return 0

def db_44(ready):
    rev = None
    if c52 == c44:
        if z52 < z44:
            push(North)
            dcur_44()
            dae_52(North, ready)
            return 45
        if not rev:
            if z52 > z44:
                rev = R_176
    if c45 == c44:
        if z45 < z44:
            push(East)
            dcur_44()
            dae_45(East, ready)
            return 45
        if not rev:
            if z45 > z44:
                rev = R_177
    if c36 == c44:
        if z36 < z44:
            push(South)
            dcur_44()
            dae_36(South, ready)
            return 45
        if not rev:
            if z36 > z44:
                rev = R_178
    if c43 == c44:
        if z43 < z44:
            push(West)
            dcur_44()
            dae_43(West, ready)
            return 45
        if not rev:
            if z43 > z44:
                rev = R_179
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_44(rbd, ready)
        return b1
    if z44 > 1:
        r = bf_44()
        if r:
            return exec_bf(44, r, dcur_ae_44, ready)
    return 0

def db_45(ready):
    rev = None
    if c53 == c45:
        if z53 < z45:
            push(North)
            dcur_45()
            dae_53(North, ready)
            return 46
        if not rev:
            if z53 > z45:
                rev = R_180
    if c46 == c45:
        if z46 < z45:
            push(East)
            dcur_45()
            dae_46(East, ready)
            return 46
        if not rev:
            if z46 > z45:
                rev = R_181
    if c37 == c45:
        if z37 < z45:
            push(South)
            dcur_45()
            dae_37(South, ready)
            return 46
        if not rev:
            if z37 > z45:
                rev = R_182
    if c44 == c45:
        if z44 < z45:
            push(West)
            dcur_45()
            dae_44(West, ready)
            return 46
        if not rev:
            if z44 > z45:
                rev = R_183
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_45(rbd, ready)
        return b1
    if z45 > 1:
        r = bf_45()
        if r:
            return exec_bf(45, r, dcur_ae_45, ready)
    return 0

def db_46(ready):
    rev = None
    if c54 == c46:
        if z54 < z46:
            push(North)
            dcur_46()
            dae_54(North, ready)
            return 47
        if not rev:
            if z54 > z46:
                rev = R_184
    if c47 == c46:
        if z47 < z46:
            push(East)
            dcur_46()
            dae_47(East, ready)
            return 47
        if not rev:
            if z47 > z46:
                rev = R_185
    if c38 == c46:
        if z38 < z46:
            push(South)
            dcur_46()
            dae_38(South, ready)
            return 47
        if not rev:
            if z38 > z46:
                rev = R_186
    if c45 == c46:
        if z45 < z46:
            push(West)
            dcur_46()
            dae_45(West, ready)
            return 47
        if not rev:
            if z45 > z46:
                rev = R_187
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_46(rbd, ready)
        return b1
    if z46 > 1:
        r = bf_46()
        if r:
            return exec_bf(46, r, dcur_ae_46, ready)
    return 0

def db_47(ready):
    rev = None
    if c55 == c47:
        if z55 < z47:
            push(North)
            dcur_47()
            dae_55(North, ready)
            return 48
        if not rev:
            if z55 > z47:
                rev = R_188
    if c40 == c47:
        if z40 < z47:
            push(East)
            dcur_47()
            dae_40(East, ready)
            return 48
        if not rev:
            if z40 > z47:
                rev = R_189
    if c39 == c47:
        if z39 < z47:
            push(South)
            dcur_47()
            dae_39(South, ready)
            return 48
        if not rev:
            if z39 > z47:
                rev = R_190
    if c46 == c47:
        if z46 < z47:
            push(West)
            dcur_47()
            dae_46(West, ready)
            return 48
        if not rev:
            if z46 > z47:
                rev = R_191
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_47(rbd, ready)
        return b1
    if z47 > 1:
        r = bf_47()
        if r:
            return exec_bf(47, r, dcur_ae_47, ready)
    return 0

def db_48(ready):
    rev = None
    if c56 == c48:
        if z56 < z48:
            push(North)
            dcur_48()
            dae_56(North, ready)
            return 49
        if not rev:
            if z56 > z48:
                rev = R_192
    if c49 == c48:
        if z49 < z48:
            push(East)
            dcur_48()
            dae_49(East, ready)
            return 49
        if not rev:
            if z49 > z48:
                rev = R_193
    if c40 == c48:
        if z40 < z48:
            push(South)
            dcur_48()
            dae_40(South, ready)
            return 49
        if not rev:
            if z40 > z48:
                rev = R_194
    if c55 == c48:
        if z55 < z48:
            push(West)
            dcur_48()
            dae_55(West, ready)
            return 49
        if not rev:
            if z55 > z48:
                rev = R_195
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_48(rbd, ready)
        return b1
    if z48 > 1:
        r = bf_48()
        if r:
            return exec_bf(48, r, dcur_ae_48, ready)
    return 0

def db_49(ready):
    rev = None
    if c57 == c49:
        if z57 < z49:
            push(North)
            dcur_49()
            dae_57(North, ready)
            return 50
        if not rev:
            if z57 > z49:
                rev = R_196
    if c50 == c49:
        if z50 < z49:
            push(East)
            dcur_49()
            dae_50(East, ready)
            return 50
        if not rev:
            if z50 > z49:
                rev = R_197
    if c41 == c49:
        if z41 < z49:
            push(South)
            dcur_49()
            dae_41(South, ready)
            return 50
        if not rev:
            if z41 > z49:
                rev = R_198
    if c48 == c49:
        if z48 < z49:
            push(West)
            dcur_49()
            dae_48(West, ready)
            return 50
        if not rev:
            if z48 > z49:
                rev = R_199
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_49(rbd, ready)
        return b1
    if z49 > 1:
        r = bf_49()
        if r:
            return exec_bf(49, r, dcur_ae_49, ready)
    return 0

def db_50(ready):
    rev = None
    if c58 == c50:
        if z58 < z50:
            push(North)
            dcur_50()
            dae_58(North, ready)
            return 51
        if not rev:
            if z58 > z50:
                rev = R_200
    if c51 == c50:
        if z51 < z50:
            push(East)
            dcur_50()
            dae_51(East, ready)
            return 51
        if not rev:
            if z51 > z50:
                rev = R_201
    if c42 == c50:
        if z42 < z50:
            push(South)
            dcur_50()
            dae_42(South, ready)
            return 51
        if not rev:
            if z42 > z50:
                rev = R_202
    if c49 == c50:
        if z49 < z50:
            push(West)
            dcur_50()
            dae_49(West, ready)
            return 51
        if not rev:
            if z49 > z50:
                rev = R_203
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_50(rbd, ready)
        return b1
    if z50 > 1:
        r = bf_50()
        if r:
            return exec_bf(50, r, dcur_ae_50, ready)
    return 0

def db_51(ready):
    rev = None
    if c59 == c51:
        if z59 < z51:
            push(North)
            dcur_51()
            dae_59(North, ready)
            return 52
        if not rev:
            if z59 > z51:
                rev = R_204
    if c52 == c51:
        if z52 < z51:
            push(East)
            dcur_51()
            dae_52(East, ready)
            return 52
        if not rev:
            if z52 > z51:
                rev = R_205
    if c43 == c51:
        if z43 < z51:
            push(South)
            dcur_51()
            dae_43(South, ready)
            return 52
        if not rev:
            if z43 > z51:
                rev = R_206
    if c50 == c51:
        if z50 < z51:
            push(West)
            dcur_51()
            dae_50(West, ready)
            return 52
        if not rev:
            if z50 > z51:
                rev = R_207
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_51(rbd, ready)
        return b1
    if z51 > 1:
        r = bf_51()
        if r:
            return exec_bf(51, r, dcur_ae_51, ready)
    return 0

def db_52(ready):
    rev = None
    if c60 == c52:
        if z60 < z52:
            push(North)
            dcur_52()
            dae_60(North, ready)
            return 53
        if not rev:
            if z60 > z52:
                rev = R_208
    if c53 == c52:
        if z53 < z52:
            push(East)
            dcur_52()
            dae_53(East, ready)
            return 53
        if not rev:
            if z53 > z52:
                rev = R_209
    if c44 == c52:
        if z44 < z52:
            push(South)
            dcur_52()
            dae_44(South, ready)
            return 53
        if not rev:
            if z44 > z52:
                rev = R_210
    if c51 == c52:
        if z51 < z52:
            push(West)
            dcur_52()
            dae_51(West, ready)
            return 53
        if not rev:
            if z51 > z52:
                rev = R_211
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_52(rbd, ready)
        return b1
    if z52 > 1:
        r = bf_52()
        if r:
            return exec_bf(52, r, dcur_ae_52, ready)
    return 0

def db_53(ready):
    rev = None
    if c61 == c53:
        if z61 < z53:
            push(North)
            dcur_53()
            dae_61(North, ready)
            return 54
        if not rev:
            if z61 > z53:
                rev = R_212
    if c54 == c53:
        if z54 < z53:
            push(East)
            dcur_53()
            dae_54(East, ready)
            return 54
        if not rev:
            if z54 > z53:
                rev = R_213
    if c45 == c53:
        if z45 < z53:
            push(South)
            dcur_53()
            dae_45(South, ready)
            return 54
        if not rev:
            if z45 > z53:
                rev = R_214
    if c52 == c53:
        if z52 < z53:
            push(West)
            dcur_53()
            dae_52(West, ready)
            return 54
        if not rev:
            if z52 > z53:
                rev = R_215
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_53(rbd, ready)
        return b1
    if z53 > 1:
        r = bf_53()
        if r:
            return exec_bf(53, r, dcur_ae_53, ready)
    return 0

def db_54(ready):
    rev = None
    if c62 == c54:
        if z62 < z54:
            push(North)
            dcur_54()
            dae_62(North, ready)
            return 55
        if not rev:
            if z62 > z54:
                rev = R_216
    if c55 == c54:
        if z55 < z54:
            push(East)
            dcur_54()
            dae_55(East, ready)
            return 55
        if not rev:
            if z55 > z54:
                rev = R_217
    if c46 == c54:
        if z46 < z54:
            push(South)
            dcur_54()
            dae_46(South, ready)
            return 55
        if not rev:
            if z46 > z54:
                rev = R_218
    if c53 == c54:
        if z53 < z54:
            push(West)
            dcur_54()
            dae_53(West, ready)
            return 55
        if not rev:
            if z53 > z54:
                rev = R_219
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_54(rbd, ready)
        return b1
    if z54 > 1:
        r = bf_54()
        if r:
            return exec_bf(54, r, dcur_ae_54, ready)
    return 0

def db_55(ready):
    rev = None
    if c63 == c55:
        if z63 < z55:
            push(North)
            dcur_55()
            dae_63(North, ready)
            return 56
        if not rev:
            if z63 > z55:
                rev = R_220
    if c48 == c55:
        if z48 < z55:
            push(East)
            dcur_55()
            dae_48(East, ready)
            return 56
        if not rev:
            if z48 > z55:
                rev = R_221
    if c47 == c55:
        if z47 < z55:
            push(South)
            dcur_55()
            dae_47(South, ready)
            return 56
        if not rev:
            if z47 > z55:
                rev = R_222
    if c54 == c55:
        if z54 < z55:
            push(West)
            dcur_55()
            dae_54(West, ready)
            return 56
        if not rev:
            if z54 > z55:
                rev = R_223
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_55(rbd, ready)
        return b1
    if z55 > 1:
        r = bf_55()
        if r:
            return exec_bf(55, r, dcur_ae_55, ready)
    return 0

def db_56(ready):
    rev = None
    if c0 == c56:
        if z0 < z56:
            push(North)
            dcur_56()
            dae_0(North, ready)
            return 57
        if not rev:
            if z0 > z56:
                rev = R_224
    if c57 == c56:
        if z57 < z56:
            push(East)
            dcur_56()
            dae_57(East, ready)
            return 57
        if not rev:
            if z57 > z56:
                rev = R_225
    if c48 == c56:
        if z48 < z56:
            push(South)
            dcur_56()
            dae_48(South, ready)
            return 57
        if not rev:
            if z48 > z56:
                rev = R_226
    if c63 == c56:
        if z63 < z56:
            push(West)
            dcur_56()
            dae_63(West, ready)
            return 57
        if not rev:
            if z63 > z56:
                rev = R_227
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_56(rbd, ready)
        return b1
    if z56 > 1:
        r = bf_56()
        if r:
            return exec_bf(56, r, dcur_ae_56, ready)
    return 0

def db_57(ready):
    rev = None
    if c1 == c57:
        if z1 < z57:
            push(North)
            dcur_57()
            dae_1(North, ready)
            return 58
        if not rev:
            if z1 > z57:
                rev = R_228
    if c58 == c57:
        if z58 < z57:
            push(East)
            dcur_57()
            dae_58(East, ready)
            return 58
        if not rev:
            if z58 > z57:
                rev = R_229
    if c49 == c57:
        if z49 < z57:
            push(South)
            dcur_57()
            dae_49(South, ready)
            return 58
        if not rev:
            if z49 > z57:
                rev = R_230
    if c56 == c57:
        if z56 < z57:
            push(West)
            dcur_57()
            dae_56(West, ready)
            return 58
        if not rev:
            if z56 > z57:
                rev = R_231
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_57(rbd, ready)
        return b1
    if z57 > 1:
        r = bf_57()
        if r:
            return exec_bf(57, r, dcur_ae_57, ready)
    return 0

def db_58(ready):
    rev = None
    if c2 == c58:
        if z2 < z58:
            push(North)
            dcur_58()
            dae_2(North, ready)
            return 59
        if not rev:
            if z2 > z58:
                rev = R_232
    if c59 == c58:
        if z59 < z58:
            push(East)
            dcur_58()
            dae_59(East, ready)
            return 59
        if not rev:
            if z59 > z58:
                rev = R_233
    if c50 == c58:
        if z50 < z58:
            push(South)
            dcur_58()
            dae_50(South, ready)
            return 59
        if not rev:
            if z50 > z58:
                rev = R_234
    if c57 == c58:
        if z57 < z58:
            push(West)
            dcur_58()
            dae_57(West, ready)
            return 59
        if not rev:
            if z57 > z58:
                rev = R_235
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_58(rbd, ready)
        return b1
    if z58 > 1:
        r = bf_58()
        if r:
            return exec_bf(58, r, dcur_ae_58, ready)
    return 0

def db_59(ready):
    rev = None
    if c3 == c59:
        if z3 < z59:
            push(North)
            dcur_59()
            dae_3(North, ready)
            return 60
        if not rev:
            if z3 > z59:
                rev = R_236
    if c60 == c59:
        if z60 < z59:
            push(East)
            dcur_59()
            dae_60(East, ready)
            return 60
        if not rev:
            if z60 > z59:
                rev = R_237
    if c51 == c59:
        if z51 < z59:
            push(South)
            dcur_59()
            dae_51(South, ready)
            return 60
        if not rev:
            if z51 > z59:
                rev = R_238
    if c58 == c59:
        if z58 < z59:
            push(West)
            dcur_59()
            dae_58(West, ready)
            return 60
        if not rev:
            if z58 > z59:
                rev = R_239
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_59(rbd, ready)
        return b1
    if z59 > 1:
        r = bf_59()
        if r:
            return exec_bf(59, r, dcur_ae_59, ready)
    return 0

def db_60(ready):
    rev = None
    if c4 == c60:
        if z4 < z60:
            push(North)
            dcur_60()
            dae_4(North, ready)
            return 61
        if not rev:
            if z4 > z60:
                rev = R_240
    if c61 == c60:
        if z61 < z60:
            push(East)
            dcur_60()
            dae_61(East, ready)
            return 61
        if not rev:
            if z61 > z60:
                rev = R_241
    if c52 == c60:
        if z52 < z60:
            push(South)
            dcur_60()
            dae_52(South, ready)
            return 61
        if not rev:
            if z52 > z60:
                rev = R_242
    if c59 == c60:
        if z59 < z60:
            push(West)
            dcur_60()
            dae_59(West, ready)
            return 61
        if not rev:
            if z59 > z60:
                rev = R_243
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_60(rbd, ready)
        return b1
    if z60 > 1:
        r = bf_60()
        if r:
            return exec_bf(60, r, dcur_ae_60, ready)
    return 0

def db_61(ready):
    rev = None
    if c5 == c61:
        if z5 < z61:
            push(North)
            dcur_61()
            dae_5(North, ready)
            return 62
        if not rev:
            if z5 > z61:
                rev = R_244
    if c62 == c61:
        if z62 < z61:
            push(East)
            dcur_61()
            dae_62(East, ready)
            return 62
        if not rev:
            if z62 > z61:
                rev = R_245
    if c53 == c61:
        if z53 < z61:
            push(South)
            dcur_61()
            dae_53(South, ready)
            return 62
        if not rev:
            if z53 > z61:
                rev = R_246
    if c60 == c61:
        if z60 < z61:
            push(West)
            dcur_61()
            dae_60(West, ready)
            return 62
        if not rev:
            if z60 > z61:
                rev = R_247
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_61(rbd, ready)
        return b1
    if z61 > 1:
        r = bf_61()
        if r:
            return exec_bf(61, r, dcur_ae_61, ready)
    return 0

def db_62(ready):
    rev = None
    if c6 == c62:
        if z6 < z62:
            push(North)
            dcur_62()
            dae_6(North, ready)
            return 63
        if not rev:
            if z6 > z62:
                rev = R_248
    if c63 == c62:
        if z63 < z62:
            push(East)
            dcur_62()
            dae_63(East, ready)
            return 63
        if not rev:
            if z63 > z62:
                rev = R_249
    if c54 == c62:
        if z54 < z62:
            push(South)
            dcur_62()
            dae_54(South, ready)
            return 63
        if not rev:
            if z54 > z62:
                rev = R_250
    if c61 == c62:
        if z61 < z62:
            push(West)
            dcur_62()
            dae_61(West, ready)
            return 63
        if not rev:
            if z61 > z62:
                rev = R_251
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_62(rbd, ready)
        return b1
    if z62 > 1:
        r = bf_62()
        if r:
            return exec_bf(62, r, dcur_ae_62, ready)
    return 0

def db_63(ready):
    rev = None
    if c7 == c63:
        if z7 < z63:
            push(North)
            dcur_63()
            dae_7(North, ready)
            return 64
        if not rev:
            if z7 > z63:
                rev = R_252
    if c56 == c63:
        if z56 < z63:
            push(East)
            dcur_63()
            dae_56(East, ready)
            return 64
        if not rev:
            if z56 > z63:
                rev = R_253
    if c55 == c63:
        if z55 < z63:
            push(South)
            dcur_63()
            dae_55(South, ready)
            return 64
        if not rev:
            if z55 > z63:
                rev = R_254
    if c62 == c63:
        if z62 < z63:
            push(West)
            dcur_63()
            dae_62(West, ready)
            return 64
        if not rev:
            if z62 > z63:
                rev = R_255
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_63(rbd, ready)
        return b1
    if z63 > 1:
        r = bf_63()
        if r:
            return exec_bf(63, r, dcur_ae_63, ready)
    return 0

def r1bf_0():
    rf = None
    if z8 > 1:
        r = bf_8()
        if r:
            if r[0] == 2:
                return (8, North, r)
            if not rf:
                rf = (8, North, r)
    if z1 > 1:
        r = bf_1()
        if r:
            if r[0] == 2:
                return (1, East, r)
            if not rf:
                rf = (1, East, r)
    if z56 > 1:
        r = bf_56()
        if r:
            if r[0] == 2:
                return (56, South, r)
            if not rf:
                rf = (56, South, r)
    if z7 > 1:
        r = bf_7()
        if r:
            if r[0] == 2:
                return (7, West, r)
            if not rf:
                rf = (7, West, r)
    return rf

def r1bf_1():
    rf = None
    if z9 > 1:
        r = bf_9()
        if r:
            if r[0] == 2:
                return (9, North, r)
            if not rf:
                rf = (9, North, r)
    if z2 > 1:
        r = bf_2()
        if r:
            if r[0] == 2:
                return (2, East, r)
            if not rf:
                rf = (2, East, r)
    if z57 > 1:
        r = bf_57()
        if r:
            if r[0] == 2:
                return (57, South, r)
            if not rf:
                rf = (57, South, r)
    if z0 > 1:
        r = bf_0()
        if r:
            if r[0] == 2:
                return (0, West, r)
            if not rf:
                rf = (0, West, r)
    return rf

def r1bf_2():
    rf = None
    if z10 > 1:
        r = bf_10()
        if r:
            if r[0] == 2:
                return (10, North, r)
            if not rf:
                rf = (10, North, r)
    if z3 > 1:
        r = bf_3()
        if r:
            if r[0] == 2:
                return (3, East, r)
            if not rf:
                rf = (3, East, r)
    if z58 > 1:
        r = bf_58()
        if r:
            if r[0] == 2:
                return (58, South, r)
            if not rf:
                rf = (58, South, r)
    if z1 > 1:
        r = bf_1()
        if r:
            if r[0] == 2:
                return (1, West, r)
            if not rf:
                rf = (1, West, r)
    return rf

def r1bf_3():
    rf = None
    if z11 > 1:
        r = bf_11()
        if r:
            if r[0] == 2:
                return (11, North, r)
            if not rf:
                rf = (11, North, r)
    if z4 > 1:
        r = bf_4()
        if r:
            if r[0] == 2:
                return (4, East, r)
            if not rf:
                rf = (4, East, r)
    if z59 > 1:
        r = bf_59()
        if r:
            if r[0] == 2:
                return (59, South, r)
            if not rf:
                rf = (59, South, r)
    if z2 > 1:
        r = bf_2()
        if r:
            if r[0] == 2:
                return (2, West, r)
            if not rf:
                rf = (2, West, r)
    return rf

def r1bf_4():
    rf = None
    if z12 > 1:
        r = bf_12()
        if r:
            if r[0] == 2:
                return (12, North, r)
            if not rf:
                rf = (12, North, r)
    if z5 > 1:
        r = bf_5()
        if r:
            if r[0] == 2:
                return (5, East, r)
            if not rf:
                rf = (5, East, r)
    if z60 > 1:
        r = bf_60()
        if r:
            if r[0] == 2:
                return (60, South, r)
            if not rf:
                rf = (60, South, r)
    if z3 > 1:
        r = bf_3()
        if r:
            if r[0] == 2:
                return (3, West, r)
            if not rf:
                rf = (3, West, r)
    return rf

def r1bf_5():
    rf = None
    if z13 > 1:
        r = bf_13()
        if r:
            if r[0] == 2:
                return (13, North, r)
            if not rf:
                rf = (13, North, r)
    if z6 > 1:
        r = bf_6()
        if r:
            if r[0] == 2:
                return (6, East, r)
            if not rf:
                rf = (6, East, r)
    if z61 > 1:
        r = bf_61()
        if r:
            if r[0] == 2:
                return (61, South, r)
            if not rf:
                rf = (61, South, r)
    if z4 > 1:
        r = bf_4()
        if r:
            if r[0] == 2:
                return (4, West, r)
            if not rf:
                rf = (4, West, r)
    return rf

def r1bf_6():
    rf = None
    if z14 > 1:
        r = bf_14()
        if r:
            if r[0] == 2:
                return (14, North, r)
            if not rf:
                rf = (14, North, r)
    if z7 > 1:
        r = bf_7()
        if r:
            if r[0] == 2:
                return (7, East, r)
            if not rf:
                rf = (7, East, r)
    if z62 > 1:
        r = bf_62()
        if r:
            if r[0] == 2:
                return (62, South, r)
            if not rf:
                rf = (62, South, r)
    if z5 > 1:
        r = bf_5()
        if r:
            if r[0] == 2:
                return (5, West, r)
            if not rf:
                rf = (5, West, r)
    return rf

def r1bf_7():
    rf = None
    if z15 > 1:
        r = bf_15()
        if r:
            if r[0] == 2:
                return (15, North, r)
            if not rf:
                rf = (15, North, r)
    if z0 > 1:
        r = bf_0()
        if r:
            if r[0] == 2:
                return (0, East, r)
            if not rf:
                rf = (0, East, r)
    if z63 > 1:
        r = bf_63()
        if r:
            if r[0] == 2:
                return (63, South, r)
            if not rf:
                rf = (63, South, r)
    if z6 > 1:
        r = bf_6()
        if r:
            if r[0] == 2:
                return (6, West, r)
            if not rf:
                rf = (6, West, r)
    return rf

def r1bf_8():
    rf = None
    if z16 > 1:
        r = bf_16()
        if r:
            if r[0] == 2:
                return (16, North, r)
            if not rf:
                rf = (16, North, r)
    if z9 > 1:
        r = bf_9()
        if r:
            if r[0] == 2:
                return (9, East, r)
            if not rf:
                rf = (9, East, r)
    if z0 > 1:
        r = bf_0()
        if r:
            if r[0] == 2:
                return (0, South, r)
            if not rf:
                rf = (0, South, r)
    if z15 > 1:
        r = bf_15()
        if r:
            if r[0] == 2:
                return (15, West, r)
            if not rf:
                rf = (15, West, r)
    return rf

def r1bf_9():
    rf = None
    if z17 > 1:
        r = bf_17()
        if r:
            if r[0] == 2:
                return (17, North, r)
            if not rf:
                rf = (17, North, r)
    if z10 > 1:
        r = bf_10()
        if r:
            if r[0] == 2:
                return (10, East, r)
            if not rf:
                rf = (10, East, r)
    if z1 > 1:
        r = bf_1()
        if r:
            if r[0] == 2:
                return (1, South, r)
            if not rf:
                rf = (1, South, r)
    if z8 > 1:
        r = bf_8()
        if r:
            if r[0] == 2:
                return (8, West, r)
            if not rf:
                rf = (8, West, r)
    return rf

def r1bf_10():
    rf = None
    if z18 > 1:
        r = bf_18()
        if r:
            if r[0] == 2:
                return (18, North, r)
            if not rf:
                rf = (18, North, r)
    if z11 > 1:
        r = bf_11()
        if r:
            if r[0] == 2:
                return (11, East, r)
            if not rf:
                rf = (11, East, r)
    if z2 > 1:
        r = bf_2()
        if r:
            if r[0] == 2:
                return (2, South, r)
            if not rf:
                rf = (2, South, r)
    if z9 > 1:
        r = bf_9()
        if r:
            if r[0] == 2:
                return (9, West, r)
            if not rf:
                rf = (9, West, r)
    return rf

def r1bf_11():
    rf = None
    if z19 > 1:
        r = bf_19()
        if r:
            if r[0] == 2:
                return (19, North, r)
            if not rf:
                rf = (19, North, r)
    if z12 > 1:
        r = bf_12()
        if r:
            if r[0] == 2:
                return (12, East, r)
            if not rf:
                rf = (12, East, r)
    if z3 > 1:
        r = bf_3()
        if r:
            if r[0] == 2:
                return (3, South, r)
            if not rf:
                rf = (3, South, r)
    if z10 > 1:
        r = bf_10()
        if r:
            if r[0] == 2:
                return (10, West, r)
            if not rf:
                rf = (10, West, r)
    return rf

def r1bf_12():
    rf = None
    if z20 > 1:
        r = bf_20()
        if r:
            if r[0] == 2:
                return (20, North, r)
            if not rf:
                rf = (20, North, r)
    if z13 > 1:
        r = bf_13()
        if r:
            if r[0] == 2:
                return (13, East, r)
            if not rf:
                rf = (13, East, r)
    if z4 > 1:
        r = bf_4()
        if r:
            if r[0] == 2:
                return (4, South, r)
            if not rf:
                rf = (4, South, r)
    if z11 > 1:
        r = bf_11()
        if r:
            if r[0] == 2:
                return (11, West, r)
            if not rf:
                rf = (11, West, r)
    return rf

def r1bf_13():
    rf = None
    if z21 > 1:
        r = bf_21()
        if r:
            if r[0] == 2:
                return (21, North, r)
            if not rf:
                rf = (21, North, r)
    if z14 > 1:
        r = bf_14()
        if r:
            if r[0] == 2:
                return (14, East, r)
            if not rf:
                rf = (14, East, r)
    if z5 > 1:
        r = bf_5()
        if r:
            if r[0] == 2:
                return (5, South, r)
            if not rf:
                rf = (5, South, r)
    if z12 > 1:
        r = bf_12()
        if r:
            if r[0] == 2:
                return (12, West, r)
            if not rf:
                rf = (12, West, r)
    return rf

def r1bf_14():
    rf = None
    if z22 > 1:
        r = bf_22()
        if r:
            if r[0] == 2:
                return (22, North, r)
            if not rf:
                rf = (22, North, r)
    if z15 > 1:
        r = bf_15()
        if r:
            if r[0] == 2:
                return (15, East, r)
            if not rf:
                rf = (15, East, r)
    if z6 > 1:
        r = bf_6()
        if r:
            if r[0] == 2:
                return (6, South, r)
            if not rf:
                rf = (6, South, r)
    if z13 > 1:
        r = bf_13()
        if r:
            if r[0] == 2:
                return (13, West, r)
            if not rf:
                rf = (13, West, r)
    return rf

def r1bf_15():
    rf = None
    if z23 > 1:
        r = bf_23()
        if r:
            if r[0] == 2:
                return (23, North, r)
            if not rf:
                rf = (23, North, r)
    if z8 > 1:
        r = bf_8()
        if r:
            if r[0] == 2:
                return (8, East, r)
            if not rf:
                rf = (8, East, r)
    if z7 > 1:
        r = bf_7()
        if r:
            if r[0] == 2:
                return (7, South, r)
            if not rf:
                rf = (7, South, r)
    if z14 > 1:
        r = bf_14()
        if r:
            if r[0] == 2:
                return (14, West, r)
            if not rf:
                rf = (14, West, r)
    return rf

def r1bf_16():
    rf = None
    if z24 > 1:
        r = bf_24()
        if r:
            if r[0] == 2:
                return (24, North, r)
            if not rf:
                rf = (24, North, r)
    if z17 > 1:
        r = bf_17()
        if r:
            if r[0] == 2:
                return (17, East, r)
            if not rf:
                rf = (17, East, r)
    if z8 > 1:
        r = bf_8()
        if r:
            if r[0] == 2:
                return (8, South, r)
            if not rf:
                rf = (8, South, r)
    if z23 > 1:
        r = bf_23()
        if r:
            if r[0] == 2:
                return (23, West, r)
            if not rf:
                rf = (23, West, r)
    return rf

def r1bf_17():
    rf = None
    if z25 > 1:
        r = bf_25()
        if r:
            if r[0] == 2:
                return (25, North, r)
            if not rf:
                rf = (25, North, r)
    if z18 > 1:
        r = bf_18()
        if r:
            if r[0] == 2:
                return (18, East, r)
            if not rf:
                rf = (18, East, r)
    if z9 > 1:
        r = bf_9()
        if r:
            if r[0] == 2:
                return (9, South, r)
            if not rf:
                rf = (9, South, r)
    if z16 > 1:
        r = bf_16()
        if r:
            if r[0] == 2:
                return (16, West, r)
            if not rf:
                rf = (16, West, r)
    return rf

def r1bf_18():
    rf = None
    if z26 > 1:
        r = bf_26()
        if r:
            if r[0] == 2:
                return (26, North, r)
            if not rf:
                rf = (26, North, r)
    if z19 > 1:
        r = bf_19()
        if r:
            if r[0] == 2:
                return (19, East, r)
            if not rf:
                rf = (19, East, r)
    if z10 > 1:
        r = bf_10()
        if r:
            if r[0] == 2:
                return (10, South, r)
            if not rf:
                rf = (10, South, r)
    if z17 > 1:
        r = bf_17()
        if r:
            if r[0] == 2:
                return (17, West, r)
            if not rf:
                rf = (17, West, r)
    return rf

def r1bf_19():
    rf = None
    if z27 > 1:
        r = bf_27()
        if r:
            if r[0] == 2:
                return (27, North, r)
            if not rf:
                rf = (27, North, r)
    if z20 > 1:
        r = bf_20()
        if r:
            if r[0] == 2:
                return (20, East, r)
            if not rf:
                rf = (20, East, r)
    if z11 > 1:
        r = bf_11()
        if r:
            if r[0] == 2:
                return (11, South, r)
            if not rf:
                rf = (11, South, r)
    if z18 > 1:
        r = bf_18()
        if r:
            if r[0] == 2:
                return (18, West, r)
            if not rf:
                rf = (18, West, r)
    return rf

def r1bf_20():
    rf = None
    if z28 > 1:
        r = bf_28()
        if r:
            if r[0] == 2:
                return (28, North, r)
            if not rf:
                rf = (28, North, r)
    if z21 > 1:
        r = bf_21()
        if r:
            if r[0] == 2:
                return (21, East, r)
            if not rf:
                rf = (21, East, r)
    if z12 > 1:
        r = bf_12()
        if r:
            if r[0] == 2:
                return (12, South, r)
            if not rf:
                rf = (12, South, r)
    if z19 > 1:
        r = bf_19()
        if r:
            if r[0] == 2:
                return (19, West, r)
            if not rf:
                rf = (19, West, r)
    return rf

def r1bf_21():
    rf = None
    if z29 > 1:
        r = bf_29()
        if r:
            if r[0] == 2:
                return (29, North, r)
            if not rf:
                rf = (29, North, r)
    if z22 > 1:
        r = bf_22()
        if r:
            if r[0] == 2:
                return (22, East, r)
            if not rf:
                rf = (22, East, r)
    if z13 > 1:
        r = bf_13()
        if r:
            if r[0] == 2:
                return (13, South, r)
            if not rf:
                rf = (13, South, r)
    if z20 > 1:
        r = bf_20()
        if r:
            if r[0] == 2:
                return (20, West, r)
            if not rf:
                rf = (20, West, r)
    return rf

def r1bf_22():
    rf = None
    if z30 > 1:
        r = bf_30()
        if r:
            if r[0] == 2:
                return (30, North, r)
            if not rf:
                rf = (30, North, r)
    if z23 > 1:
        r = bf_23()
        if r:
            if r[0] == 2:
                return (23, East, r)
            if not rf:
                rf = (23, East, r)
    if z14 > 1:
        r = bf_14()
        if r:
            if r[0] == 2:
                return (14, South, r)
            if not rf:
                rf = (14, South, r)
    if z21 > 1:
        r = bf_21()
        if r:
            if r[0] == 2:
                return (21, West, r)
            if not rf:
                rf = (21, West, r)
    return rf

def r1bf_23():
    rf = None
    if z31 > 1:
        r = bf_31()
        if r:
            if r[0] == 2:
                return (31, North, r)
            if not rf:
                rf = (31, North, r)
    if z16 > 1:
        r = bf_16()
        if r:
            if r[0] == 2:
                return (16, East, r)
            if not rf:
                rf = (16, East, r)
    if z15 > 1:
        r = bf_15()
        if r:
            if r[0] == 2:
                return (15, South, r)
            if not rf:
                rf = (15, South, r)
    if z22 > 1:
        r = bf_22()
        if r:
            if r[0] == 2:
                return (22, West, r)
            if not rf:
                rf = (22, West, r)
    return rf

def r1bf_24():
    rf = None
    if z32 > 1:
        r = bf_32()
        if r:
            if r[0] == 2:
                return (32, North, r)
            if not rf:
                rf = (32, North, r)
    if z25 > 1:
        r = bf_25()
        if r:
            if r[0] == 2:
                return (25, East, r)
            if not rf:
                rf = (25, East, r)
    if z16 > 1:
        r = bf_16()
        if r:
            if r[0] == 2:
                return (16, South, r)
            if not rf:
                rf = (16, South, r)
    if z31 > 1:
        r = bf_31()
        if r:
            if r[0] == 2:
                return (31, West, r)
            if not rf:
                rf = (31, West, r)
    return rf

def r1bf_25():
    rf = None
    if z33 > 1:
        r = bf_33()
        if r:
            if r[0] == 2:
                return (33, North, r)
            if not rf:
                rf = (33, North, r)
    if z26 > 1:
        r = bf_26()
        if r:
            if r[0] == 2:
                return (26, East, r)
            if not rf:
                rf = (26, East, r)
    if z17 > 1:
        r = bf_17()
        if r:
            if r[0] == 2:
                return (17, South, r)
            if not rf:
                rf = (17, South, r)
    if z24 > 1:
        r = bf_24()
        if r:
            if r[0] == 2:
                return (24, West, r)
            if not rf:
                rf = (24, West, r)
    return rf

def r1bf_26():
    rf = None
    if z34 > 1:
        r = bf_34()
        if r:
            if r[0] == 2:
                return (34, North, r)
            if not rf:
                rf = (34, North, r)
    if z27 > 1:
        r = bf_27()
        if r:
            if r[0] == 2:
                return (27, East, r)
            if not rf:
                rf = (27, East, r)
    if z18 > 1:
        r = bf_18()
        if r:
            if r[0] == 2:
                return (18, South, r)
            if not rf:
                rf = (18, South, r)
    if z25 > 1:
        r = bf_25()
        if r:
            if r[0] == 2:
                return (25, West, r)
            if not rf:
                rf = (25, West, r)
    return rf

def r1bf_27():
    rf = None
    if z35 > 1:
        r = bf_35()
        if r:
            if r[0] == 2:
                return (35, North, r)
            if not rf:
                rf = (35, North, r)
    if z28 > 1:
        r = bf_28()
        if r:
            if r[0] == 2:
                return (28, East, r)
            if not rf:
                rf = (28, East, r)
    if z19 > 1:
        r = bf_19()
        if r:
            if r[0] == 2:
                return (19, South, r)
            if not rf:
                rf = (19, South, r)
    if z26 > 1:
        r = bf_26()
        if r:
            if r[0] == 2:
                return (26, West, r)
            if not rf:
                rf = (26, West, r)
    return rf

def r1bf_28():
    rf = None
    if z36 > 1:
        r = bf_36()
        if r:
            if r[0] == 2:
                return (36, North, r)
            if not rf:
                rf = (36, North, r)
    if z29 > 1:
        r = bf_29()
        if r:
            if r[0] == 2:
                return (29, East, r)
            if not rf:
                rf = (29, East, r)
    if z20 > 1:
        r = bf_20()
        if r:
            if r[0] == 2:
                return (20, South, r)
            if not rf:
                rf = (20, South, r)
    if z27 > 1:
        r = bf_27()
        if r:
            if r[0] == 2:
                return (27, West, r)
            if not rf:
                rf = (27, West, r)
    return rf

def r1bf_29():
    rf = None
    if z37 > 1:
        r = bf_37()
        if r:
            if r[0] == 2:
                return (37, North, r)
            if not rf:
                rf = (37, North, r)
    if z30 > 1:
        r = bf_30()
        if r:
            if r[0] == 2:
                return (30, East, r)
            if not rf:
                rf = (30, East, r)
    if z21 > 1:
        r = bf_21()
        if r:
            if r[0] == 2:
                return (21, South, r)
            if not rf:
                rf = (21, South, r)
    if z28 > 1:
        r = bf_28()
        if r:
            if r[0] == 2:
                return (28, West, r)
            if not rf:
                rf = (28, West, r)
    return rf

def r1bf_30():
    rf = None
    if z38 > 1:
        r = bf_38()
        if r:
            if r[0] == 2:
                return (38, North, r)
            if not rf:
                rf = (38, North, r)
    if z31 > 1:
        r = bf_31()
        if r:
            if r[0] == 2:
                return (31, East, r)
            if not rf:
                rf = (31, East, r)
    if z22 > 1:
        r = bf_22()
        if r:
            if r[0] == 2:
                return (22, South, r)
            if not rf:
                rf = (22, South, r)
    if z29 > 1:
        r = bf_29()
        if r:
            if r[0] == 2:
                return (29, West, r)
            if not rf:
                rf = (29, West, r)
    return rf

def r1bf_31():
    rf = None
    if z39 > 1:
        r = bf_39()
        if r:
            if r[0] == 2:
                return (39, North, r)
            if not rf:
                rf = (39, North, r)
    if z24 > 1:
        r = bf_24()
        if r:
            if r[0] == 2:
                return (24, East, r)
            if not rf:
                rf = (24, East, r)
    if z23 > 1:
        r = bf_23()
        if r:
            if r[0] == 2:
                return (23, South, r)
            if not rf:
                rf = (23, South, r)
    if z30 > 1:
        r = bf_30()
        if r:
            if r[0] == 2:
                return (30, West, r)
            if not rf:
                rf = (30, West, r)
    return rf

def r1bf_32():
    rf = None
    if z40 > 1:
        r = bf_40()
        if r:
            if r[0] == 2:
                return (40, North, r)
            if not rf:
                rf = (40, North, r)
    if z33 > 1:
        r = bf_33()
        if r:
            if r[0] == 2:
                return (33, East, r)
            if not rf:
                rf = (33, East, r)
    if z24 > 1:
        r = bf_24()
        if r:
            if r[0] == 2:
                return (24, South, r)
            if not rf:
                rf = (24, South, r)
    if z39 > 1:
        r = bf_39()
        if r:
            if r[0] == 2:
                return (39, West, r)
            if not rf:
                rf = (39, West, r)
    return rf

def r1bf_33():
    rf = None
    if z41 > 1:
        r = bf_41()
        if r:
            if r[0] == 2:
                return (41, North, r)
            if not rf:
                rf = (41, North, r)
    if z34 > 1:
        r = bf_34()
        if r:
            if r[0] == 2:
                return (34, East, r)
            if not rf:
                rf = (34, East, r)
    if z25 > 1:
        r = bf_25()
        if r:
            if r[0] == 2:
                return (25, South, r)
            if not rf:
                rf = (25, South, r)
    if z32 > 1:
        r = bf_32()
        if r:
            if r[0] == 2:
                return (32, West, r)
            if not rf:
                rf = (32, West, r)
    return rf

def r1bf_34():
    rf = None
    if z42 > 1:
        r = bf_42()
        if r:
            if r[0] == 2:
                return (42, North, r)
            if not rf:
                rf = (42, North, r)
    if z35 > 1:
        r = bf_35()
        if r:
            if r[0] == 2:
                return (35, East, r)
            if not rf:
                rf = (35, East, r)
    if z26 > 1:
        r = bf_26()
        if r:
            if r[0] == 2:
                return (26, South, r)
            if not rf:
                rf = (26, South, r)
    if z33 > 1:
        r = bf_33()
        if r:
            if r[0] == 2:
                return (33, West, r)
            if not rf:
                rf = (33, West, r)
    return rf

def r1bf_35():
    rf = None
    if z43 > 1:
        r = bf_43()
        if r:
            if r[0] == 2:
                return (43, North, r)
            if not rf:
                rf = (43, North, r)
    if z36 > 1:
        r = bf_36()
        if r:
            if r[0] == 2:
                return (36, East, r)
            if not rf:
                rf = (36, East, r)
    if z27 > 1:
        r = bf_27()
        if r:
            if r[0] == 2:
                return (27, South, r)
            if not rf:
                rf = (27, South, r)
    if z34 > 1:
        r = bf_34()
        if r:
            if r[0] == 2:
                return (34, West, r)
            if not rf:
                rf = (34, West, r)
    return rf

def r1bf_36():
    rf = None
    if z44 > 1:
        r = bf_44()
        if r:
            if r[0] == 2:
                return (44, North, r)
            if not rf:
                rf = (44, North, r)
    if z37 > 1:
        r = bf_37()
        if r:
            if r[0] == 2:
                return (37, East, r)
            if not rf:
                rf = (37, East, r)
    if z28 > 1:
        r = bf_28()
        if r:
            if r[0] == 2:
                return (28, South, r)
            if not rf:
                rf = (28, South, r)
    if z35 > 1:
        r = bf_35()
        if r:
            if r[0] == 2:
                return (35, West, r)
            if not rf:
                rf = (35, West, r)
    return rf

def r1bf_37():
    rf = None
    if z45 > 1:
        r = bf_45()
        if r:
            if r[0] == 2:
                return (45, North, r)
            if not rf:
                rf = (45, North, r)
    if z38 > 1:
        r = bf_38()
        if r:
            if r[0] == 2:
                return (38, East, r)
            if not rf:
                rf = (38, East, r)
    if z29 > 1:
        r = bf_29()
        if r:
            if r[0] == 2:
                return (29, South, r)
            if not rf:
                rf = (29, South, r)
    if z36 > 1:
        r = bf_36()
        if r:
            if r[0] == 2:
                return (36, West, r)
            if not rf:
                rf = (36, West, r)
    return rf

def r1bf_38():
    rf = None
    if z46 > 1:
        r = bf_46()
        if r:
            if r[0] == 2:
                return (46, North, r)
            if not rf:
                rf = (46, North, r)
    if z39 > 1:
        r = bf_39()
        if r:
            if r[0] == 2:
                return (39, East, r)
            if not rf:
                rf = (39, East, r)
    if z30 > 1:
        r = bf_30()
        if r:
            if r[0] == 2:
                return (30, South, r)
            if not rf:
                rf = (30, South, r)
    if z37 > 1:
        r = bf_37()
        if r:
            if r[0] == 2:
                return (37, West, r)
            if not rf:
                rf = (37, West, r)
    return rf

def r1bf_39():
    rf = None
    if z47 > 1:
        r = bf_47()
        if r:
            if r[0] == 2:
                return (47, North, r)
            if not rf:
                rf = (47, North, r)
    if z32 > 1:
        r = bf_32()
        if r:
            if r[0] == 2:
                return (32, East, r)
            if not rf:
                rf = (32, East, r)
    if z31 > 1:
        r = bf_31()
        if r:
            if r[0] == 2:
                return (31, South, r)
            if not rf:
                rf = (31, South, r)
    if z38 > 1:
        r = bf_38()
        if r:
            if r[0] == 2:
                return (38, West, r)
            if not rf:
                rf = (38, West, r)
    return rf

def r1bf_40():
    rf = None
    if z48 > 1:
        r = bf_48()
        if r:
            if r[0] == 2:
                return (48, North, r)
            if not rf:
                rf = (48, North, r)
    if z41 > 1:
        r = bf_41()
        if r:
            if r[0] == 2:
                return (41, East, r)
            if not rf:
                rf = (41, East, r)
    if z32 > 1:
        r = bf_32()
        if r:
            if r[0] == 2:
                return (32, South, r)
            if not rf:
                rf = (32, South, r)
    if z47 > 1:
        r = bf_47()
        if r:
            if r[0] == 2:
                return (47, West, r)
            if not rf:
                rf = (47, West, r)
    return rf

def r1bf_41():
    rf = None
    if z49 > 1:
        r = bf_49()
        if r:
            if r[0] == 2:
                return (49, North, r)
            if not rf:
                rf = (49, North, r)
    if z42 > 1:
        r = bf_42()
        if r:
            if r[0] == 2:
                return (42, East, r)
            if not rf:
                rf = (42, East, r)
    if z33 > 1:
        r = bf_33()
        if r:
            if r[0] == 2:
                return (33, South, r)
            if not rf:
                rf = (33, South, r)
    if z40 > 1:
        r = bf_40()
        if r:
            if r[0] == 2:
                return (40, West, r)
            if not rf:
                rf = (40, West, r)
    return rf

def r1bf_42():
    rf = None
    if z50 > 1:
        r = bf_50()
        if r:
            if r[0] == 2:
                return (50, North, r)
            if not rf:
                rf = (50, North, r)
    if z43 > 1:
        r = bf_43()
        if r:
            if r[0] == 2:
                return (43, East, r)
            if not rf:
                rf = (43, East, r)
    if z34 > 1:
        r = bf_34()
        if r:
            if r[0] == 2:
                return (34, South, r)
            if not rf:
                rf = (34, South, r)
    if z41 > 1:
        r = bf_41()
        if r:
            if r[0] == 2:
                return (41, West, r)
            if not rf:
                rf = (41, West, r)
    return rf

def r1bf_43():
    rf = None
    if z51 > 1:
        r = bf_51()
        if r:
            if r[0] == 2:
                return (51, North, r)
            if not rf:
                rf = (51, North, r)
    if z44 > 1:
        r = bf_44()
        if r:
            if r[0] == 2:
                return (44, East, r)
            if not rf:
                rf = (44, East, r)
    if z35 > 1:
        r = bf_35()
        if r:
            if r[0] == 2:
                return (35, South, r)
            if not rf:
                rf = (35, South, r)
    if z42 > 1:
        r = bf_42()
        if r:
            if r[0] == 2:
                return (42, West, r)
            if not rf:
                rf = (42, West, r)
    return rf

def r1bf_44():
    rf = None
    if z52 > 1:
        r = bf_52()
        if r:
            if r[0] == 2:
                return (52, North, r)
            if not rf:
                rf = (52, North, r)
    if z45 > 1:
        r = bf_45()
        if r:
            if r[0] == 2:
                return (45, East, r)
            if not rf:
                rf = (45, East, r)
    if z36 > 1:
        r = bf_36()
        if r:
            if r[0] == 2:
                return (36, South, r)
            if not rf:
                rf = (36, South, r)
    if z43 > 1:
        r = bf_43()
        if r:
            if r[0] == 2:
                return (43, West, r)
            if not rf:
                rf = (43, West, r)
    return rf

def r1bf_45():
    rf = None
    if z53 > 1:
        r = bf_53()
        if r:
            if r[0] == 2:
                return (53, North, r)
            if not rf:
                rf = (53, North, r)
    if z46 > 1:
        r = bf_46()
        if r:
            if r[0] == 2:
                return (46, East, r)
            if not rf:
                rf = (46, East, r)
    if z37 > 1:
        r = bf_37()
        if r:
            if r[0] == 2:
                return (37, South, r)
            if not rf:
                rf = (37, South, r)
    if z44 > 1:
        r = bf_44()
        if r:
            if r[0] == 2:
                return (44, West, r)
            if not rf:
                rf = (44, West, r)
    return rf

def r1bf_46():
    rf = None
    if z54 > 1:
        r = bf_54()
        if r:
            if r[0] == 2:
                return (54, North, r)
            if not rf:
                rf = (54, North, r)
    if z47 > 1:
        r = bf_47()
        if r:
            if r[0] == 2:
                return (47, East, r)
            if not rf:
                rf = (47, East, r)
    if z38 > 1:
        r = bf_38()
        if r:
            if r[0] == 2:
                return (38, South, r)
            if not rf:
                rf = (38, South, r)
    if z45 > 1:
        r = bf_45()
        if r:
            if r[0] == 2:
                return (45, West, r)
            if not rf:
                rf = (45, West, r)
    return rf

def r1bf_47():
    rf = None
    if z55 > 1:
        r = bf_55()
        if r:
            if r[0] == 2:
                return (55, North, r)
            if not rf:
                rf = (55, North, r)
    if z40 > 1:
        r = bf_40()
        if r:
            if r[0] == 2:
                return (40, East, r)
            if not rf:
                rf = (40, East, r)
    if z39 > 1:
        r = bf_39()
        if r:
            if r[0] == 2:
                return (39, South, r)
            if not rf:
                rf = (39, South, r)
    if z46 > 1:
        r = bf_46()
        if r:
            if r[0] == 2:
                return (46, West, r)
            if not rf:
                rf = (46, West, r)
    return rf

def r1bf_48():
    rf = None
    if z56 > 1:
        r = bf_56()
        if r:
            if r[0] == 2:
                return (56, North, r)
            if not rf:
                rf = (56, North, r)
    if z49 > 1:
        r = bf_49()
        if r:
            if r[0] == 2:
                return (49, East, r)
            if not rf:
                rf = (49, East, r)
    if z40 > 1:
        r = bf_40()
        if r:
            if r[0] == 2:
                return (40, South, r)
            if not rf:
                rf = (40, South, r)
    if z55 > 1:
        r = bf_55()
        if r:
            if r[0] == 2:
                return (55, West, r)
            if not rf:
                rf = (55, West, r)
    return rf

def r1bf_49():
    rf = None
    if z57 > 1:
        r = bf_57()
        if r:
            if r[0] == 2:
                return (57, North, r)
            if not rf:
                rf = (57, North, r)
    if z50 > 1:
        r = bf_50()
        if r:
            if r[0] == 2:
                return (50, East, r)
            if not rf:
                rf = (50, East, r)
    if z41 > 1:
        r = bf_41()
        if r:
            if r[0] == 2:
                return (41, South, r)
            if not rf:
                rf = (41, South, r)
    if z48 > 1:
        r = bf_48()
        if r:
            if r[0] == 2:
                return (48, West, r)
            if not rf:
                rf = (48, West, r)
    return rf

def r1bf_50():
    rf = None
    if z58 > 1:
        r = bf_58()
        if r:
            if r[0] == 2:
                return (58, North, r)
            if not rf:
                rf = (58, North, r)
    if z51 > 1:
        r = bf_51()
        if r:
            if r[0] == 2:
                return (51, East, r)
            if not rf:
                rf = (51, East, r)
    if z42 > 1:
        r = bf_42()
        if r:
            if r[0] == 2:
                return (42, South, r)
            if not rf:
                rf = (42, South, r)
    if z49 > 1:
        r = bf_49()
        if r:
            if r[0] == 2:
                return (49, West, r)
            if not rf:
                rf = (49, West, r)
    return rf

def r1bf_51():
    rf = None
    if z59 > 1:
        r = bf_59()
        if r:
            if r[0] == 2:
                return (59, North, r)
            if not rf:
                rf = (59, North, r)
    if z52 > 1:
        r = bf_52()
        if r:
            if r[0] == 2:
                return (52, East, r)
            if not rf:
                rf = (52, East, r)
    if z43 > 1:
        r = bf_43()
        if r:
            if r[0] == 2:
                return (43, South, r)
            if not rf:
                rf = (43, South, r)
    if z50 > 1:
        r = bf_50()
        if r:
            if r[0] == 2:
                return (50, West, r)
            if not rf:
                rf = (50, West, r)
    return rf

def r1bf_52():
    rf = None
    if z60 > 1:
        r = bf_60()
        if r:
            if r[0] == 2:
                return (60, North, r)
            if not rf:
                rf = (60, North, r)
    if z53 > 1:
        r = bf_53()
        if r:
            if r[0] == 2:
                return (53, East, r)
            if not rf:
                rf = (53, East, r)
    if z44 > 1:
        r = bf_44()
        if r:
            if r[0] == 2:
                return (44, South, r)
            if not rf:
                rf = (44, South, r)
    if z51 > 1:
        r = bf_51()
        if r:
            if r[0] == 2:
                return (51, West, r)
            if not rf:
                rf = (51, West, r)
    return rf

def r1bf_53():
    rf = None
    if z61 > 1:
        r = bf_61()
        if r:
            if r[0] == 2:
                return (61, North, r)
            if not rf:
                rf = (61, North, r)
    if z54 > 1:
        r = bf_54()
        if r:
            if r[0] == 2:
                return (54, East, r)
            if not rf:
                rf = (54, East, r)
    if z45 > 1:
        r = bf_45()
        if r:
            if r[0] == 2:
                return (45, South, r)
            if not rf:
                rf = (45, South, r)
    if z52 > 1:
        r = bf_52()
        if r:
            if r[0] == 2:
                return (52, West, r)
            if not rf:
                rf = (52, West, r)
    return rf

def r1bf_54():
    rf = None
    if z62 > 1:
        r = bf_62()
        if r:
            if r[0] == 2:
                return (62, North, r)
            if not rf:
                rf = (62, North, r)
    if z55 > 1:
        r = bf_55()
        if r:
            if r[0] == 2:
                return (55, East, r)
            if not rf:
                rf = (55, East, r)
    if z46 > 1:
        r = bf_46()
        if r:
            if r[0] == 2:
                return (46, South, r)
            if not rf:
                rf = (46, South, r)
    if z53 > 1:
        r = bf_53()
        if r:
            if r[0] == 2:
                return (53, West, r)
            if not rf:
                rf = (53, West, r)
    return rf

def r1bf_55():
    rf = None
    if z63 > 1:
        r = bf_63()
        if r:
            if r[0] == 2:
                return (63, North, r)
            if not rf:
                rf = (63, North, r)
    if z48 > 1:
        r = bf_48()
        if r:
            if r[0] == 2:
                return (48, East, r)
            if not rf:
                rf = (48, East, r)
    if z47 > 1:
        r = bf_47()
        if r:
            if r[0] == 2:
                return (47, South, r)
            if not rf:
                rf = (47, South, r)
    if z54 > 1:
        r = bf_54()
        if r:
            if r[0] == 2:
                return (54, West, r)
            if not rf:
                rf = (54, West, r)
    return rf

def r1bf_56():
    rf = None
    if z0 > 1:
        r = bf_0()
        if r:
            if r[0] == 2:
                return (0, North, r)
            if not rf:
                rf = (0, North, r)
    if z57 > 1:
        r = bf_57()
        if r:
            if r[0] == 2:
                return (57, East, r)
            if not rf:
                rf = (57, East, r)
    if z48 > 1:
        r = bf_48()
        if r:
            if r[0] == 2:
                return (48, South, r)
            if not rf:
                rf = (48, South, r)
    if z63 > 1:
        r = bf_63()
        if r:
            if r[0] == 2:
                return (63, West, r)
            if not rf:
                rf = (63, West, r)
    return rf

def r1bf_57():
    rf = None
    if z1 > 1:
        r = bf_1()
        if r:
            if r[0] == 2:
                return (1, North, r)
            if not rf:
                rf = (1, North, r)
    if z58 > 1:
        r = bf_58()
        if r:
            if r[0] == 2:
                return (58, East, r)
            if not rf:
                rf = (58, East, r)
    if z49 > 1:
        r = bf_49()
        if r:
            if r[0] == 2:
                return (49, South, r)
            if not rf:
                rf = (49, South, r)
    if z56 > 1:
        r = bf_56()
        if r:
            if r[0] == 2:
                return (56, West, r)
            if not rf:
                rf = (56, West, r)
    return rf

def r1bf_58():
    rf = None
    if z2 > 1:
        r = bf_2()
        if r:
            if r[0] == 2:
                return (2, North, r)
            if not rf:
                rf = (2, North, r)
    if z59 > 1:
        r = bf_59()
        if r:
            if r[0] == 2:
                return (59, East, r)
            if not rf:
                rf = (59, East, r)
    if z50 > 1:
        r = bf_50()
        if r:
            if r[0] == 2:
                return (50, South, r)
            if not rf:
                rf = (50, South, r)
    if z57 > 1:
        r = bf_57()
        if r:
            if r[0] == 2:
                return (57, West, r)
            if not rf:
                rf = (57, West, r)
    return rf

def r1bf_59():
    rf = None
    if z3 > 1:
        r = bf_3()
        if r:
            if r[0] == 2:
                return (3, North, r)
            if not rf:
                rf = (3, North, r)
    if z60 > 1:
        r = bf_60()
        if r:
            if r[0] == 2:
                return (60, East, r)
            if not rf:
                rf = (60, East, r)
    if z51 > 1:
        r = bf_51()
        if r:
            if r[0] == 2:
                return (51, South, r)
            if not rf:
                rf = (51, South, r)
    if z58 > 1:
        r = bf_58()
        if r:
            if r[0] == 2:
                return (58, West, r)
            if not rf:
                rf = (58, West, r)
    return rf

def r1bf_60():
    rf = None
    if z4 > 1:
        r = bf_4()
        if r:
            if r[0] == 2:
                return (4, North, r)
            if not rf:
                rf = (4, North, r)
    if z61 > 1:
        r = bf_61()
        if r:
            if r[0] == 2:
                return (61, East, r)
            if not rf:
                rf = (61, East, r)
    if z52 > 1:
        r = bf_52()
        if r:
            if r[0] == 2:
                return (52, South, r)
            if not rf:
                rf = (52, South, r)
    if z59 > 1:
        r = bf_59()
        if r:
            if r[0] == 2:
                return (59, West, r)
            if not rf:
                rf = (59, West, r)
    return rf

def r1bf_61():
    rf = None
    if z5 > 1:
        r = bf_5()
        if r:
            if r[0] == 2:
                return (5, North, r)
            if not rf:
                rf = (5, North, r)
    if z62 > 1:
        r = bf_62()
        if r:
            if r[0] == 2:
                return (62, East, r)
            if not rf:
                rf = (62, East, r)
    if z53 > 1:
        r = bf_53()
        if r:
            if r[0] == 2:
                return (53, South, r)
            if not rf:
                rf = (53, South, r)
    if z60 > 1:
        r = bf_60()
        if r:
            if r[0] == 2:
                return (60, West, r)
            if not rf:
                rf = (60, West, r)
    return rf

def r1bf_62():
    rf = None
    if z6 > 1:
        r = bf_6()
        if r:
            if r[0] == 2:
                return (6, North, r)
            if not rf:
                rf = (6, North, r)
    if z63 > 1:
        r = bf_63()
        if r:
            if r[0] == 2:
                return (63, East, r)
            if not rf:
                rf = (63, East, r)
    if z54 > 1:
        r = bf_54()
        if r:
            if r[0] == 2:
                return (54, South, r)
            if not rf:
                rf = (54, South, r)
    if z61 > 1:
        r = bf_61()
        if r:
            if r[0] == 2:
                return (61, West, r)
            if not rf:
                rf = (61, West, r)
    return rf

def r1bf_63():
    rf = None
    if z7 > 1:
        r = bf_7()
        if r:
            if r[0] == 2:
                return (7, North, r)
            if not rf:
                rf = (7, North, r)
    if z56 > 1:
        r = bf_56()
        if r:
            if r[0] == 2:
                return (56, East, r)
            if not rf:
                rf = (56, East, r)
    if z55 > 1:
        r = bf_55()
        if r:
            if r[0] == 2:
                return (55, South, r)
            if not rf:
                rf = (55, South, r)
    if z62 > 1:
        r = bf_62()
        if r:
            if r[0] == 2:
                return (62, West, r)
            if not rf:
                rf = (62, West, r)
    return rf

DB = (None, db_0, db_1, db_2, db_3, db_4, db_5, db_6, db_7, db_8, db_9, db_10, db_11, db_12, db_13, db_14, db_15, db_16, db_17, db_18, db_19, db_20, db_21, db_22, db_23, db_24, db_25, db_26, db_27, db_28, db_29, db_30, db_31, db_32, db_33, db_34, db_35, db_36, db_37, db_38, db_39, db_40, db_41, db_42, db_43, db_44, db_45, db_46, db_47, db_48, db_49, db_50, db_51, db_52, db_53, db_54, db_55, db_56, db_57, db_58, db_59, db_60, db_61, db_62, db_63)

R1BF = (None, r1bf_0, r1bf_1, r1bf_2, r1bf_3, r1bf_4, r1bf_5, r1bf_6, r1bf_7, r1bf_8, r1bf_9, r1bf_10, r1bf_11, r1bf_12, r1bf_13, r1bf_14, r1bf_15, r1bf_16, r1bf_17, r1bf_18, r1bf_19, r1bf_20, r1bf_21, r1bf_22, r1bf_23, r1bf_24, r1bf_25, r1bf_26, r1bf_27, r1bf_28, r1bf_29, r1bf_30, r1bf_31, r1bf_32, r1bf_33, r1bf_34, r1bf_35, r1bf_36, r1bf_37, r1bf_38, r1bf_39, r1bf_40, r1bf_41, r1bf_42, r1bf_43, r1bf_44, r1bf_45, r1bf_46, r1bf_47, r1bf_48, r1bf_49, r1bf_50, r1bf_51, r1bf_52, r1bf_53, r1bf_54, r1bf_55, r1bf_56, r1bf_57, r1bf_58, r1bf_59, r1bf_60, r1bf_61, r1bf_62, r1bf_63)

def stk_0():
    if z0 < 2:
        return None
    bz = z0
    be = None
    if z8 < bz:
        bz = z8
        be = E_0
    if z1 < bz:
        bz = z1
        be = E_1
    if z56 < bz:
        bz = z56
        be = E_2
    if z7 < bz:
        bz = z7
        be = E_3
    return be

def stk_1():
    if z1 < 2:
        return None
    bz = z1
    be = None
    if z9 < bz:
        bz = z9
        be = E_4
    if z2 < bz:
        bz = z2
        be = E_5
    if z57 < bz:
        bz = z57
        be = E_6
    if z0 < bz:
        if z0 >= 0:
            bz = z0
            be = E_7
    return be

def stk_2():
    if z2 < 2:
        return None
    bz = z2
    be = None
    if z10 < bz:
        bz = z10
        be = E_8
    if z3 < bz:
        bz = z3
        be = E_9
    if z58 < bz:
        bz = z58
        be = E_10
    if z1 < bz:
        bz = z1
        be = E_11
    return be

def stk_3():
    if z3 < 2:
        return None
    bz = z3
    be = None
    if z11 < bz:
        bz = z11
        be = E_12
    if z4 < bz:
        bz = z4
        be = E_13
    if z59 < bz:
        bz = z59
        be = E_14
    if z2 < bz:
        bz = z2
        be = E_15
    return be

def stk_4():
    if z4 < 2:
        return None
    bz = z4
    be = None
    if z12 < bz:
        bz = z12
        be = E_16
    if z5 < bz:
        bz = z5
        be = E_17
    if z60 < bz:
        bz = z60
        be = E_18
    if z3 < bz:
        bz = z3
        be = E_19
    return be

def stk_5():
    if z5 < 2:
        return None
    bz = z5
    be = None
    if z13 < bz:
        bz = z13
        be = E_20
    if z6 < bz:
        bz = z6
        be = E_21
    if z61 < bz:
        bz = z61
        be = E_22
    if z4 < bz:
        bz = z4
        be = E_23
    return be

def stk_6():
    if z6 < 2:
        return None
    bz = z6
    be = None
    if z14 < bz:
        bz = z14
        be = E_24
    if z7 < bz:
        bz = z7
        be = E_25
    if z62 < bz:
        bz = z62
        be = E_26
    if z5 < bz:
        bz = z5
        be = E_27
    return be

def stk_7():
    if z7 < 2:
        return None
    bz = z7
    be = None
    if z15 < bz:
        bz = z15
        be = E_28
    if z0 < bz:
        if z0 >= 0:
            bz = z0
            be = E_29
    if z63 < bz:
        bz = z63
        be = E_30
    if z6 < bz:
        bz = z6
        be = E_31
    return be

def stk_8():
    if z8 < 2:
        return None
    bz = z8
    be = None
    if z16 < bz:
        bz = z16
        be = E_32
    if z9 < bz:
        bz = z9
        be = E_33
    if z0 < bz:
        if z0 >= 0:
            bz = z0
            be = E_34
    if z15 < bz:
        bz = z15
        be = E_35
    return be

def stk_9():
    if z9 < 2:
        return None
    bz = z9
    be = None
    if z17 < bz:
        bz = z17
        be = E_36
    if z10 < bz:
        bz = z10
        be = E_37
    if z1 < bz:
        bz = z1
        be = E_38
    if z8 < bz:
        bz = z8
        be = E_39
    return be

def stk_10():
    if z10 < 2:
        return None
    bz = z10
    be = None
    if z18 < bz:
        bz = z18
        be = E_40
    if z11 < bz:
        bz = z11
        be = E_41
    if z2 < bz:
        bz = z2
        be = E_42
    if z9 < bz:
        bz = z9
        be = E_43
    return be

def stk_11():
    if z11 < 2:
        return None
    bz = z11
    be = None
    if z19 < bz:
        bz = z19
        be = E_44
    if z12 < bz:
        bz = z12
        be = E_45
    if z3 < bz:
        bz = z3
        be = E_46
    if z10 < bz:
        bz = z10
        be = E_47
    return be

def stk_12():
    if z12 < 2:
        return None
    bz = z12
    be = None
    if z20 < bz:
        bz = z20
        be = E_48
    if z13 < bz:
        bz = z13
        be = E_49
    if z4 < bz:
        bz = z4
        be = E_50
    if z11 < bz:
        bz = z11
        be = E_51
    return be

def stk_13():
    if z13 < 2:
        return None
    bz = z13
    be = None
    if z21 < bz:
        bz = z21
        be = E_52
    if z14 < bz:
        bz = z14
        be = E_53
    if z5 < bz:
        bz = z5
        be = E_54
    if z12 < bz:
        bz = z12
        be = E_55
    return be

def stk_14():
    if z14 < 2:
        return None
    bz = z14
    be = None
    if z22 < bz:
        bz = z22
        be = E_56
    if z15 < bz:
        bz = z15
        be = E_57
    if z6 < bz:
        bz = z6
        be = E_58
    if z13 < bz:
        bz = z13
        be = E_59
    return be

def stk_15():
    if z15 < 2:
        return None
    bz = z15
    be = None
    if z23 < bz:
        bz = z23
        be = E_60
    if z8 < bz:
        bz = z8
        be = E_61
    if z7 < bz:
        bz = z7
        be = E_62
    if z14 < bz:
        bz = z14
        be = E_63
    return be

def stk_16():
    if z16 < 2:
        return None
    bz = z16
    be = None
    if z24 < bz:
        bz = z24
        be = E_64
    if z17 < bz:
        bz = z17
        be = E_65
    if z8 < bz:
        bz = z8
        be = E_66
    if z23 < bz:
        bz = z23
        be = E_67
    return be

def stk_17():
    if z17 < 2:
        return None
    bz = z17
    be = None
    if z25 < bz:
        bz = z25
        be = E_68
    if z18 < bz:
        bz = z18
        be = E_69
    if z9 < bz:
        bz = z9
        be = E_70
    if z16 < bz:
        bz = z16
        be = E_71
    return be

def stk_18():
    if z18 < 2:
        return None
    bz = z18
    be = None
    if z26 < bz:
        bz = z26
        be = E_72
    if z19 < bz:
        bz = z19
        be = E_73
    if z10 < bz:
        bz = z10
        be = E_74
    if z17 < bz:
        bz = z17
        be = E_75
    return be

def stk_19():
    if z19 < 2:
        return None
    bz = z19
    be = None
    if z27 < bz:
        bz = z27
        be = E_76
    if z20 < bz:
        bz = z20
        be = E_77
    if z11 < bz:
        bz = z11
        be = E_78
    if z18 < bz:
        bz = z18
        be = E_79
    return be

def stk_20():
    if z20 < 2:
        return None
    bz = z20
    be = None
    if z28 < bz:
        bz = z28
        be = E_80
    if z21 < bz:
        bz = z21
        be = E_81
    if z12 < bz:
        bz = z12
        be = E_82
    if z19 < bz:
        bz = z19
        be = E_83
    return be

def stk_21():
    if z21 < 2:
        return None
    bz = z21
    be = None
    if z29 < bz:
        bz = z29
        be = E_84
    if z22 < bz:
        bz = z22
        be = E_85
    if z13 < bz:
        bz = z13
        be = E_86
    if z20 < bz:
        bz = z20
        be = E_87
    return be

def stk_22():
    if z22 < 2:
        return None
    bz = z22
    be = None
    if z30 < bz:
        bz = z30
        be = E_88
    if z23 < bz:
        bz = z23
        be = E_89
    if z14 < bz:
        bz = z14
        be = E_90
    if z21 < bz:
        bz = z21
        be = E_91
    return be

def stk_23():
    if z23 < 2:
        return None
    bz = z23
    be = None
    if z31 < bz:
        bz = z31
        be = E_92
    if z16 < bz:
        bz = z16
        be = E_93
    if z15 < bz:
        bz = z15
        be = E_94
    if z22 < bz:
        bz = z22
        be = E_95
    return be

def stk_24():
    if z24 < 2:
        return None
    bz = z24
    be = None
    if z32 < bz:
        bz = z32
        be = E_96
    if z25 < bz:
        bz = z25
        be = E_97
    if z16 < bz:
        bz = z16
        be = E_98
    if z31 < bz:
        bz = z31
        be = E_99
    return be

def stk_25():
    if z25 < 2:
        return None
    bz = z25
    be = None
    if z33 < bz:
        bz = z33
        be = E_100
    if z26 < bz:
        bz = z26
        be = E_101
    if z17 < bz:
        bz = z17
        be = E_102
    if z24 < bz:
        bz = z24
        be = E_103
    return be

def stk_26():
    if z26 < 2:
        return None
    bz = z26
    be = None
    if z34 < bz:
        bz = z34
        be = E_104
    if z27 < bz:
        bz = z27
        be = E_105
    if z18 < bz:
        bz = z18
        be = E_106
    if z25 < bz:
        bz = z25
        be = E_107
    return be

def stk_27():
    if z27 < 2:
        return None
    bz = z27
    be = None
    if z35 < bz:
        bz = z35
        be = E_108
    if z28 < bz:
        bz = z28
        be = E_109
    if z19 < bz:
        bz = z19
        be = E_110
    if z26 < bz:
        bz = z26
        be = E_111
    return be

def stk_28():
    if z28 < 2:
        return None
    bz = z28
    be = None
    if z36 < bz:
        bz = z36
        be = E_112
    if z29 < bz:
        bz = z29
        be = E_113
    if z20 < bz:
        bz = z20
        be = E_114
    if z27 < bz:
        bz = z27
        be = E_115
    return be

def stk_29():
    if z29 < 2:
        return None
    bz = z29
    be = None
    if z37 < bz:
        bz = z37
        be = E_116
    if z30 < bz:
        bz = z30
        be = E_117
    if z21 < bz:
        bz = z21
        be = E_118
    if z28 < bz:
        bz = z28
        be = E_119
    return be

def stk_30():
    if z30 < 2:
        return None
    bz = z30
    be = None
    if z38 < bz:
        bz = z38
        be = E_120
    if z31 < bz:
        bz = z31
        be = E_121
    if z22 < bz:
        bz = z22
        be = E_122
    if z29 < bz:
        bz = z29
        be = E_123
    return be

def stk_31():
    if z31 < 2:
        return None
    bz = z31
    be = None
    if z39 < bz:
        bz = z39
        be = E_124
    if z24 < bz:
        bz = z24
        be = E_125
    if z23 < bz:
        bz = z23
        be = E_126
    if z30 < bz:
        bz = z30
        be = E_127
    return be

def stk_32():
    if z32 < 2:
        return None
    bz = z32
    be = None
    if z40 < bz:
        bz = z40
        be = E_128
    if z33 < bz:
        bz = z33
        be = E_129
    if z24 < bz:
        bz = z24
        be = E_130
    if z39 < bz:
        bz = z39
        be = E_131
    return be

def stk_33():
    if z33 < 2:
        return None
    bz = z33
    be = None
    if z41 < bz:
        bz = z41
        be = E_132
    if z34 < bz:
        bz = z34
        be = E_133
    if z25 < bz:
        bz = z25
        be = E_134
    if z32 < bz:
        bz = z32
        be = E_135
    return be

def stk_34():
    if z34 < 2:
        return None
    bz = z34
    be = None
    if z42 < bz:
        bz = z42
        be = E_136
    if z35 < bz:
        bz = z35
        be = E_137
    if z26 < bz:
        bz = z26
        be = E_138
    if z33 < bz:
        bz = z33
        be = E_139
    return be

def stk_35():
    if z35 < 2:
        return None
    bz = z35
    be = None
    if z43 < bz:
        bz = z43
        be = E_140
    if z36 < bz:
        bz = z36
        be = E_141
    if z27 < bz:
        bz = z27
        be = E_142
    if z34 < bz:
        bz = z34
        be = E_143
    return be

def stk_36():
    if z36 < 2:
        return None
    bz = z36
    be = None
    if z44 < bz:
        bz = z44
        be = E_144
    if z37 < bz:
        bz = z37
        be = E_145
    if z28 < bz:
        bz = z28
        be = E_146
    if z35 < bz:
        bz = z35
        be = E_147
    return be

def stk_37():
    if z37 < 2:
        return None
    bz = z37
    be = None
    if z45 < bz:
        bz = z45
        be = E_148
    if z38 < bz:
        bz = z38
        be = E_149
    if z29 < bz:
        bz = z29
        be = E_150
    if z36 < bz:
        bz = z36
        be = E_151
    return be

def stk_38():
    if z38 < 2:
        return None
    bz = z38
    be = None
    if z46 < bz:
        bz = z46
        be = E_152
    if z39 < bz:
        bz = z39
        be = E_153
    if z30 < bz:
        bz = z30
        be = E_154
    if z37 < bz:
        bz = z37
        be = E_155
    return be

def stk_39():
    if z39 < 2:
        return None
    bz = z39
    be = None
    if z47 < bz:
        bz = z47
        be = E_156
    if z32 < bz:
        bz = z32
        be = E_157
    if z31 < bz:
        bz = z31
        be = E_158
    if z38 < bz:
        bz = z38
        be = E_159
    return be

def stk_40():
    if z40 < 2:
        return None
    bz = z40
    be = None
    if z48 < bz:
        bz = z48
        be = E_160
    if z41 < bz:
        bz = z41
        be = E_161
    if z32 < bz:
        bz = z32
        be = E_162
    if z47 < bz:
        bz = z47
        be = E_163
    return be

def stk_41():
    if z41 < 2:
        return None
    bz = z41
    be = None
    if z49 < bz:
        bz = z49
        be = E_164
    if z42 < bz:
        bz = z42
        be = E_165
    if z33 < bz:
        bz = z33
        be = E_166
    if z40 < bz:
        bz = z40
        be = E_167
    return be

def stk_42():
    if z42 < 2:
        return None
    bz = z42
    be = None
    if z50 < bz:
        bz = z50
        be = E_168
    if z43 < bz:
        bz = z43
        be = E_169
    if z34 < bz:
        bz = z34
        be = E_170
    if z41 < bz:
        bz = z41
        be = E_171
    return be

def stk_43():
    if z43 < 2:
        return None
    bz = z43
    be = None
    if z51 < bz:
        bz = z51
        be = E_172
    if z44 < bz:
        bz = z44
        be = E_173
    if z35 < bz:
        bz = z35
        be = E_174
    if z42 < bz:
        bz = z42
        be = E_175
    return be

def stk_44():
    if z44 < 2:
        return None
    bz = z44
    be = None
    if z52 < bz:
        bz = z52
        be = E_176
    if z45 < bz:
        bz = z45
        be = E_177
    if z36 < bz:
        bz = z36
        be = E_178
    if z43 < bz:
        bz = z43
        be = E_179
    return be

def stk_45():
    if z45 < 2:
        return None
    bz = z45
    be = None
    if z53 < bz:
        bz = z53
        be = E_180
    if z46 < bz:
        bz = z46
        be = E_181
    if z37 < bz:
        bz = z37
        be = E_182
    if z44 < bz:
        bz = z44
        be = E_183
    return be

def stk_46():
    if z46 < 2:
        return None
    bz = z46
    be = None
    if z54 < bz:
        bz = z54
        be = E_184
    if z47 < bz:
        bz = z47
        be = E_185
    if z38 < bz:
        bz = z38
        be = E_186
    if z45 < bz:
        bz = z45
        be = E_187
    return be

def stk_47():
    if z47 < 2:
        return None
    bz = z47
    be = None
    if z55 < bz:
        bz = z55
        be = E_188
    if z40 < bz:
        bz = z40
        be = E_189
    if z39 < bz:
        bz = z39
        be = E_190
    if z46 < bz:
        bz = z46
        be = E_191
    return be

def stk_48():
    if z48 < 2:
        return None
    bz = z48
    be = None
    if z56 < bz:
        bz = z56
        be = E_192
    if z49 < bz:
        bz = z49
        be = E_193
    if z40 < bz:
        bz = z40
        be = E_194
    if z55 < bz:
        bz = z55
        be = E_195
    return be

def stk_49():
    if z49 < 2:
        return None
    bz = z49
    be = None
    if z57 < bz:
        bz = z57
        be = E_196
    if z50 < bz:
        bz = z50
        be = E_197
    if z41 < bz:
        bz = z41
        be = E_198
    if z48 < bz:
        bz = z48
        be = E_199
    return be

def stk_50():
    if z50 < 2:
        return None
    bz = z50
    be = None
    if z58 < bz:
        bz = z58
        be = E_200
    if z51 < bz:
        bz = z51
        be = E_201
    if z42 < bz:
        bz = z42
        be = E_202
    if z49 < bz:
        bz = z49
        be = E_203
    return be

def stk_51():
    if z51 < 2:
        return None
    bz = z51
    be = None
    if z59 < bz:
        bz = z59
        be = E_204
    if z52 < bz:
        bz = z52
        be = E_205
    if z43 < bz:
        bz = z43
        be = E_206
    if z50 < bz:
        bz = z50
        be = E_207
    return be

def stk_52():
    if z52 < 2:
        return None
    bz = z52
    be = None
    if z60 < bz:
        bz = z60
        be = E_208
    if z53 < bz:
        bz = z53
        be = E_209
    if z44 < bz:
        bz = z44
        be = E_210
    if z51 < bz:
        bz = z51
        be = E_211
    return be

def stk_53():
    if z53 < 2:
        return None
    bz = z53
    be = None
    if z61 < bz:
        bz = z61
        be = E_212
    if z54 < bz:
        bz = z54
        be = E_213
    if z45 < bz:
        bz = z45
        be = E_214
    if z52 < bz:
        bz = z52
        be = E_215
    return be

def stk_54():
    if z54 < 2:
        return None
    bz = z54
    be = None
    if z62 < bz:
        bz = z62
        be = E_216
    if z55 < bz:
        bz = z55
        be = E_217
    if z46 < bz:
        bz = z46
        be = E_218
    if z53 < bz:
        bz = z53
        be = E_219
    return be

def stk_55():
    if z55 < 2:
        return None
    bz = z55
    be = None
    if z63 < bz:
        bz = z63
        be = E_220
    if z48 < bz:
        bz = z48
        be = E_221
    if z47 < bz:
        bz = z47
        be = E_222
    if z54 < bz:
        bz = z54
        be = E_223
    return be

def stk_56():
    if z56 < 2:
        return None
    bz = z56
    be = None
    if z0 < bz:
        if z0 >= 0:
            bz = z0
            be = E_224
    if z57 < bz:
        bz = z57
        be = E_225
    if z48 < bz:
        bz = z48
        be = E_226
    if z63 < bz:
        bz = z63
        be = E_227
    return be

def stk_57():
    if z57 < 2:
        return None
    bz = z57
    be = None
    if z1 < bz:
        bz = z1
        be = E_228
    if z58 < bz:
        bz = z58
        be = E_229
    if z49 < bz:
        bz = z49
        be = E_230
    if z56 < bz:
        bz = z56
        be = E_231
    return be

def stk_58():
    if z58 < 2:
        return None
    bz = z58
    be = None
    if z2 < bz:
        bz = z2
        be = E_232
    if z59 < bz:
        bz = z59
        be = E_233
    if z50 < bz:
        bz = z50
        be = E_234
    if z57 < bz:
        bz = z57
        be = E_235
    return be

def stk_59():
    if z59 < 2:
        return None
    bz = z59
    be = None
    if z3 < bz:
        bz = z3
        be = E_236
    if z60 < bz:
        bz = z60
        be = E_237
    if z51 < bz:
        bz = z51
        be = E_238
    if z58 < bz:
        bz = z58
        be = E_239
    return be

def stk_60():
    if z60 < 2:
        return None
    bz = z60
    be = None
    if z4 < bz:
        bz = z4
        be = E_240
    if z61 < bz:
        bz = z61
        be = E_241
    if z52 < bz:
        bz = z52
        be = E_242
    if z59 < bz:
        bz = z59
        be = E_243
    return be

def stk_61():
    if z61 < 2:
        return None
    bz = z61
    be = None
    if z5 < bz:
        bz = z5
        be = E_244
    if z62 < bz:
        bz = z62
        be = E_245
    if z53 < bz:
        bz = z53
        be = E_246
    if z60 < bz:
        bz = z60
        be = E_247
    return be

def stk_62():
    if z62 < 2:
        return None
    bz = z62
    be = None
    if z6 < bz:
        bz = z6
        be = E_248
    if z63 < bz:
        bz = z63
        be = E_249
    if z54 < bz:
        bz = z54
        be = E_250
    if z61 < bz:
        bz = z61
        be = E_251
    return be

def stk_63():
    if z63 < 2:
        return None
    bz = z63
    be = None
    if z7 < bz:
        bz = z7
        be = E_252
    if z56 < bz:
        bz = z56
        be = E_253
    if z55 < bz:
        bz = z55
        be = E_254
    if z62 < bz:
        bz = z62
        be = E_255
    return be

def r1stk_0():
    r = stk_8()
    if r:
        return r
    r = stk_1()
    if r:
        return r
    r = stk_56()
    if r:
        return r
    r = stk_7()
    if r:
        return r
    return None

def r1stk_1():
    r = stk_9()
    if r:
        return r
    r = stk_2()
    if r:
        return r
    r = stk_57()
    if r:
        return r
    r = stk_0()
    if r:
        return r
    return None

def r1stk_2():
    r = stk_10()
    if r:
        return r
    r = stk_3()
    if r:
        return r
    r = stk_58()
    if r:
        return r
    r = stk_1()
    if r:
        return r
    return None

def r1stk_3():
    r = stk_11()
    if r:
        return r
    r = stk_4()
    if r:
        return r
    r = stk_59()
    if r:
        return r
    r = stk_2()
    if r:
        return r
    return None

def r1stk_4():
    r = stk_12()
    if r:
        return r
    r = stk_5()
    if r:
        return r
    r = stk_60()
    if r:
        return r
    r = stk_3()
    if r:
        return r
    return None

def r1stk_5():
    r = stk_13()
    if r:
        return r
    r = stk_6()
    if r:
        return r
    r = stk_61()
    if r:
        return r
    r = stk_4()
    if r:
        return r
    return None

def r1stk_6():
    r = stk_14()
    if r:
        return r
    r = stk_7()
    if r:
        return r
    r = stk_62()
    if r:
        return r
    r = stk_5()
    if r:
        return r
    return None

def r1stk_7():
    r = stk_15()
    if r:
        return r
    r = stk_0()
    if r:
        return r
    r = stk_63()
    if r:
        return r
    r = stk_6()
    if r:
        return r
    return None

def r1stk_8():
    r = stk_16()
    if r:
        return r
    r = stk_9()
    if r:
        return r
    r = stk_0()
    if r:
        return r
    r = stk_15()
    if r:
        return r
    return None

def r1stk_9():
    r = stk_17()
    if r:
        return r
    r = stk_10()
    if r:
        return r
    r = stk_1()
    if r:
        return r
    r = stk_8()
    if r:
        return r
    return None

def r1stk_10():
    r = stk_18()
    if r:
        return r
    r = stk_11()
    if r:
        return r
    r = stk_2()
    if r:
        return r
    r = stk_9()
    if r:
        return r
    return None

def r1stk_11():
    r = stk_19()
    if r:
        return r
    r = stk_12()
    if r:
        return r
    r = stk_3()
    if r:
        return r
    r = stk_10()
    if r:
        return r
    return None

def r1stk_12():
    r = stk_20()
    if r:
        return r
    r = stk_13()
    if r:
        return r
    r = stk_4()
    if r:
        return r
    r = stk_11()
    if r:
        return r
    return None

def r1stk_13():
    r = stk_21()
    if r:
        return r
    r = stk_14()
    if r:
        return r
    r = stk_5()
    if r:
        return r
    r = stk_12()
    if r:
        return r
    return None

def r1stk_14():
    r = stk_22()
    if r:
        return r
    r = stk_15()
    if r:
        return r
    r = stk_6()
    if r:
        return r
    r = stk_13()
    if r:
        return r
    return None

def r1stk_15():
    r = stk_23()
    if r:
        return r
    r = stk_8()
    if r:
        return r
    r = stk_7()
    if r:
        return r
    r = stk_14()
    if r:
        return r
    return None

def r1stk_16():
    r = stk_24()
    if r:
        return r
    r = stk_17()
    if r:
        return r
    r = stk_8()
    if r:
        return r
    r = stk_23()
    if r:
        return r
    return None

def r1stk_17():
    r = stk_25()
    if r:
        return r
    r = stk_18()
    if r:
        return r
    r = stk_9()
    if r:
        return r
    r = stk_16()
    if r:
        return r
    return None

def r1stk_18():
    r = stk_26()
    if r:
        return r
    r = stk_19()
    if r:
        return r
    r = stk_10()
    if r:
        return r
    r = stk_17()
    if r:
        return r
    return None

def r1stk_19():
    r = stk_27()
    if r:
        return r
    r = stk_20()
    if r:
        return r
    r = stk_11()
    if r:
        return r
    r = stk_18()
    if r:
        return r
    return None

def r1stk_20():
    r = stk_28()
    if r:
        return r
    r = stk_21()
    if r:
        return r
    r = stk_12()
    if r:
        return r
    r = stk_19()
    if r:
        return r
    return None

def r1stk_21():
    r = stk_29()
    if r:
        return r
    r = stk_22()
    if r:
        return r
    r = stk_13()
    if r:
        return r
    r = stk_20()
    if r:
        return r
    return None

def r1stk_22():
    r = stk_30()
    if r:
        return r
    r = stk_23()
    if r:
        return r
    r = stk_14()
    if r:
        return r
    r = stk_21()
    if r:
        return r
    return None

def r1stk_23():
    r = stk_31()
    if r:
        return r
    r = stk_16()
    if r:
        return r
    r = stk_15()
    if r:
        return r
    r = stk_22()
    if r:
        return r
    return None

def r1stk_24():
    r = stk_32()
    if r:
        return r
    r = stk_25()
    if r:
        return r
    r = stk_16()
    if r:
        return r
    r = stk_31()
    if r:
        return r
    return None

def r1stk_25():
    r = stk_33()
    if r:
        return r
    r = stk_26()
    if r:
        return r
    r = stk_17()
    if r:
        return r
    r = stk_24()
    if r:
        return r
    return None

def r1stk_26():
    r = stk_34()
    if r:
        return r
    r = stk_27()
    if r:
        return r
    r = stk_18()
    if r:
        return r
    r = stk_25()
    if r:
        return r
    return None

def r1stk_27():
    r = stk_35()
    if r:
        return r
    r = stk_28()
    if r:
        return r
    r = stk_19()
    if r:
        return r
    r = stk_26()
    if r:
        return r
    return None

def r1stk_28():
    r = stk_36()
    if r:
        return r
    r = stk_29()
    if r:
        return r
    r = stk_20()
    if r:
        return r
    r = stk_27()
    if r:
        return r
    return None

def r1stk_29():
    r = stk_37()
    if r:
        return r
    r = stk_30()
    if r:
        return r
    r = stk_21()
    if r:
        return r
    r = stk_28()
    if r:
        return r
    return None

def r1stk_30():
    r = stk_38()
    if r:
        return r
    r = stk_31()
    if r:
        return r
    r = stk_22()
    if r:
        return r
    r = stk_29()
    if r:
        return r
    return None

def r1stk_31():
    r = stk_39()
    if r:
        return r
    r = stk_24()
    if r:
        return r
    r = stk_23()
    if r:
        return r
    r = stk_30()
    if r:
        return r
    return None

def r1stk_32():
    r = stk_40()
    if r:
        return r
    r = stk_33()
    if r:
        return r
    r = stk_24()
    if r:
        return r
    r = stk_39()
    if r:
        return r
    return None

def r1stk_33():
    r = stk_41()
    if r:
        return r
    r = stk_34()
    if r:
        return r
    r = stk_25()
    if r:
        return r
    r = stk_32()
    if r:
        return r
    return None

def r1stk_34():
    r = stk_42()
    if r:
        return r
    r = stk_35()
    if r:
        return r
    r = stk_26()
    if r:
        return r
    r = stk_33()
    if r:
        return r
    return None

def r1stk_35():
    r = stk_43()
    if r:
        return r
    r = stk_36()
    if r:
        return r
    r = stk_27()
    if r:
        return r
    r = stk_34()
    if r:
        return r
    return None

def r1stk_36():
    r = stk_44()
    if r:
        return r
    r = stk_37()
    if r:
        return r
    r = stk_28()
    if r:
        return r
    r = stk_35()
    if r:
        return r
    return None

def r1stk_37():
    r = stk_45()
    if r:
        return r
    r = stk_38()
    if r:
        return r
    r = stk_29()
    if r:
        return r
    r = stk_36()
    if r:
        return r
    return None

def r1stk_38():
    r = stk_46()
    if r:
        return r
    r = stk_39()
    if r:
        return r
    r = stk_30()
    if r:
        return r
    r = stk_37()
    if r:
        return r
    return None

def r1stk_39():
    r = stk_47()
    if r:
        return r
    r = stk_32()
    if r:
        return r
    r = stk_31()
    if r:
        return r
    r = stk_38()
    if r:
        return r
    return None

def r1stk_40():
    r = stk_48()
    if r:
        return r
    r = stk_41()
    if r:
        return r
    r = stk_32()
    if r:
        return r
    r = stk_47()
    if r:
        return r
    return None

def r1stk_41():
    r = stk_49()
    if r:
        return r
    r = stk_42()
    if r:
        return r
    r = stk_33()
    if r:
        return r
    r = stk_40()
    if r:
        return r
    return None

def r1stk_42():
    r = stk_50()
    if r:
        return r
    r = stk_43()
    if r:
        return r
    r = stk_34()
    if r:
        return r
    r = stk_41()
    if r:
        return r
    return None

def r1stk_43():
    r = stk_51()
    if r:
        return r
    r = stk_44()
    if r:
        return r
    r = stk_35()
    if r:
        return r
    r = stk_42()
    if r:
        return r
    return None

def r1stk_44():
    r = stk_52()
    if r:
        return r
    r = stk_45()
    if r:
        return r
    r = stk_36()
    if r:
        return r
    r = stk_43()
    if r:
        return r
    return None

def r1stk_45():
    r = stk_53()
    if r:
        return r
    r = stk_46()
    if r:
        return r
    r = stk_37()
    if r:
        return r
    r = stk_44()
    if r:
        return r
    return None

def r1stk_46():
    r = stk_54()
    if r:
        return r
    r = stk_47()
    if r:
        return r
    r = stk_38()
    if r:
        return r
    r = stk_45()
    if r:
        return r
    return None

def r1stk_47():
    r = stk_55()
    if r:
        return r
    r = stk_40()
    if r:
        return r
    r = stk_39()
    if r:
        return r
    r = stk_46()
    if r:
        return r
    return None

def r1stk_48():
    r = stk_56()
    if r:
        return r
    r = stk_49()
    if r:
        return r
    r = stk_40()
    if r:
        return r
    r = stk_55()
    if r:
        return r
    return None

def r1stk_49():
    r = stk_57()
    if r:
        return r
    r = stk_50()
    if r:
        return r
    r = stk_41()
    if r:
        return r
    r = stk_48()
    if r:
        return r
    return None

def r1stk_50():
    r = stk_58()
    if r:
        return r
    r = stk_51()
    if r:
        return r
    r = stk_42()
    if r:
        return r
    r = stk_49()
    if r:
        return r
    return None

def r1stk_51():
    r = stk_59()
    if r:
        return r
    r = stk_52()
    if r:
        return r
    r = stk_43()
    if r:
        return r
    r = stk_50()
    if r:
        return r
    return None

def r1stk_52():
    r = stk_60()
    if r:
        return r
    r = stk_53()
    if r:
        return r
    r = stk_44()
    if r:
        return r
    r = stk_51()
    if r:
        return r
    return None

def r1stk_53():
    r = stk_61()
    if r:
        return r
    r = stk_54()
    if r:
        return r
    r = stk_45()
    if r:
        return r
    r = stk_52()
    if r:
        return r
    return None

def r1stk_54():
    r = stk_62()
    if r:
        return r
    r = stk_55()
    if r:
        return r
    r = stk_46()
    if r:
        return r
    r = stk_53()
    if r:
        return r
    return None

def r1stk_55():
    r = stk_63()
    if r:
        return r
    r = stk_48()
    if r:
        return r
    r = stk_47()
    if r:
        return r
    r = stk_54()
    if r:
        return r
    return None

def r1stk_56():
    r = stk_0()
    if r:
        return r
    r = stk_57()
    if r:
        return r
    r = stk_48()
    if r:
        return r
    r = stk_63()
    if r:
        return r
    return None

def r1stk_57():
    r = stk_1()
    if r:
        return r
    r = stk_58()
    if r:
        return r
    r = stk_49()
    if r:
        return r
    r = stk_56()
    if r:
        return r
    return None

def r1stk_58():
    r = stk_2()
    if r:
        return r
    r = stk_59()
    if r:
        return r
    r = stk_50()
    if r:
        return r
    r = stk_57()
    if r:
        return r
    return None

def r1stk_59():
    r = stk_3()
    if r:
        return r
    r = stk_60()
    if r:
        return r
    r = stk_51()
    if r:
        return r
    r = stk_58()
    if r:
        return r
    return None

def r1stk_60():
    r = stk_4()
    if r:
        return r
    r = stk_61()
    if r:
        return r
    r = stk_52()
    if r:
        return r
    r = stk_59()
    if r:
        return r
    return None

def r1stk_61():
    r = stk_5()
    if r:
        return r
    r = stk_62()
    if r:
        return r
    r = stk_53()
    if r:
        return r
    r = stk_60()
    if r:
        return r
    return None

def r1stk_62():
    r = stk_6()
    if r:
        return r
    r = stk_63()
    if r:
        return r
    r = stk_54()
    if r:
        return r
    r = stk_61()
    if r:
        return r
    return None

def r1stk_63():
    r = stk_7()
    if r:
        return r
    r = stk_56()
    if r:
        return r
    r = stk_55()
    if r:
        return r
    r = stk_62()
    if r:
        return r
    return None

def find_stk_partial(cur, vis, acts):
    for nb1 in ADJ1[cur]:
        if vis[nb1]:
            r = STK[nb1]()
            if r:
                return r
    for a1 in acts:
        r = STK[a1]()
        if r:
            return r
    return None

STK = (None, stk_0, stk_1, stk_2, stk_3, stk_4, stk_5, stk_6, stk_7, stk_8, stk_9, stk_10, stk_11, stk_12, stk_13, stk_14, stk_15, stk_16, stk_17, stk_18, stk_19, stk_20, stk_21, stk_22, stk_23, stk_24, stk_25, stk_26, stk_27, stk_28, stk_29, stk_30, stk_31, stk_32, stk_33, stk_34, stk_35, stk_36, stk_37, stk_38, stk_39, stk_40, stk_41, stk_42, stk_43, stk_44, stk_45, stk_46, stk_47, stk_48, stk_49, stk_50, stk_51, stk_52, stk_53, stk_54, stk_55, stk_56, stk_57, stk_58, stk_59, stk_60, stk_61, stk_62, stk_63)

R1STK = (None, r1stk_0, r1stk_1, r1stk_2, r1stk_3, r1stk_4, r1stk_5, r1stk_6, r1stk_7, r1stk_8, r1stk_9, r1stk_10, r1stk_11, r1stk_12, r1stk_13, r1stk_14, r1stk_15, r1stk_16, r1stk_17, r1stk_18, r1stk_19, r1stk_20, r1stk_21, r1stk_22, r1stk_23, r1stk_24, r1stk_25, r1stk_26, r1stk_27, r1stk_28, r1stk_29, r1stk_30, r1stk_31, r1stk_32, r1stk_33, r1stk_34, r1stk_35, r1stk_36, r1stk_37, r1stk_38, r1stk_39, r1stk_40, r1stk_41, r1stk_42, r1stk_43, r1stk_44, r1stk_45, r1stk_46, r1stk_47, r1stk_48, r1stk_49, r1stk_50, r1stk_51, r1stk_52, r1stk_53, r1stk_54, r1stk_55, r1stk_56, r1stk_57, r1stk_58, r1stk_59, r1stk_60, r1stk_61, r1stk_62, r1stk_63)


if __name__ == "__main__":
    lb_mushrooms_single()
