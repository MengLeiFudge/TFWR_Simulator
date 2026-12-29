from __builtins__ import *
# 完整轮时间：4:04.526（2026-12-29 v14 零列表 0t 标量标志 + 8 行汇总 + db 内联 sh1 + 尾场收紧 q=96/128 idle=2，Rust 固定 8 种子配对 248.997→244.526s 7/8 胜均省 -4.472s，C# seed 1 248.818→242.652s 省 -6.166s，零警告）
# 生成自：leaderboard/research/lb_mushrooms_single/mushroom_single_gen.py
# 生成配置：leaderboard/research/lb_mushrooms_single/lb_mushrooms_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

def lb_mushrooms_single():
    db_fn = DB
    sh2_fn = SH2
    sh3_fn = SH3
    stk_fn = STK
    q_tup = Q_TUP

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

        stage = 3
        if h == 5:
            dig()
            if rem_matches >= 96:
                init_z_h5()
                uncover_field()
                init_ready()
                field_quota = 96
                cur = 7
            elif rem_matches <= 24:
                bottom_z = get_pos_z() - 1
                init_z_b1_h5()
                uncover_b1()
                init_ready_b1()
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 52:
                bottom_z = get_pos_z() - 1
                init_z_b2_h5()
                uncover_b12()
                init_ready_b2()
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z_h5()
                uncover_field()
                init_ready()
                field_quota = rem_matches
                cur = 7
        else:
            if rem_matches >= 128:
                init_z_h6()
                uncover_field()
                init_ready()
                field_quota = 128
                cur = 7
            elif rem_matches <= 32:
                bottom_z = get_pos_z() - 1
                init_z_b1_h6()
                uncover_b1()
                init_ready_b1()
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 68:
                bottom_z = get_pos_z() - 1
                init_z_b2_h6()
                uncover_b12()
                init_ready_b2()
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z_h6()
                uncover_field()
                init_ready()
                field_quota = rem_matches
                cur = 7

        idle = 0
        scan_cur = 1
        q = q_tup[field_quota]

        while q:
            nxt = db_fn[cur]()
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue

            nxt = sh2_fn[cur]()
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue

            r1 = r1bf_scan(cur)
            if r1:
                nxt = exec_r1bf(r1)
                if nxt:
                    cur = nxt
                    q, _ = q
                    idle = 0
                    continue

            nxt = sh3_fn[cur]()
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue

            if not idle:
                se = stk_fn[cur]()
                if se:
                    _, sd, sdcf, siaf = se
                    push(sd)
                    oc = sdcf()
                    siaf(oc)
                    idle = 1
                    continue

            nxt = find_any_r(cur)
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue

            if idle >= 2:
                if stage == 1:
                    move_to(cur, 59)
                    expand_b2(bottom_z, h)
                    cur = 12
                    stage = 2
                    vis = VIS_B2
                    acts = ACT_B2
                    idle = 0
                    continue
                if stage == 2:
                    move_to(cur, 13)
                    expand_b3(bottom_z, h)
                    cur = 7
                    stage = 3
                    idle = 0
                    continue
                break
            se = stk_fn[cur]()
            if se:
                _, sd, sdcf, siaf = se
                push(sd)
                oc = sdcf()
                siaf(oc)
                idle += 1
                continue

            if stage == 3:
                se = find_r1stk(cur)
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
                    move_to(cur, 59)
                    expand_b2(bottom_z, h)
                    cur = 12
                    stage = 2
                    vis = VIS_B2
                    acts = ACT_B2
                    idle = 0
                    continue
                if stage == 2:
                    move_to(cur, 13)
                    expand_b3(bottom_z, h)
                    cur = 7
                    stage = 3
                    idle = 0
                    continue
                break
            sa1, sd, sdcf, siaf = se
            move_to(cur, sa1)
            cur = sa1
            push(sd)
            oc = sdcf()
            siaf(oc)
            idle += 1


c0 = -2

c1 = -11

c2 = -12

c3 = -13

c4 = -14

c5 = -15

c6 = -16

c7 = -17

c8 = -18

c9 = -19

c10 = -20

c11 = -21

c12 = -22

c13 = -23

c14 = -24

c15 = -25

c16 = -26

c17 = -27

c18 = -28

c19 = -29

c20 = -30

c21 = -31

c22 = -32

c23 = -33

c24 = -34

c25 = -35

c26 = -36

c27 = -37

c28 = -38

c29 = -39

c30 = -40

c31 = -41

c32 = -42

c33 = -43

c34 = -44

c35 = -45

c36 = -46

c37 = -47

c38 = -48

c39 = -49

c40 = -50

c41 = -51

c42 = -52

c43 = -53

c44 = -54

c45 = -55

c46 = -56

c47 = -57

c48 = -58

c49 = -59

c50 = -60

c51 = -61

c52 = -62

c53 = -63

c54 = -64

c55 = -65

c56 = -66

c57 = -67

c58 = -68

c59 = -69

c60 = -70

c61 = -71

c62 = -72

c63 = -73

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

r1 = False

r2 = False

r3 = False

r4 = False

r5 = False

r6 = False

r7 = False

r8 = False

r9 = False

r10 = False

r11 = False

r12 = False

r13 = False

r14 = False

r15 = False

r16 = False

r17 = False

r18 = False

r19 = False

r20 = False

r21 = False

r22 = False

r23 = False

r24 = False

r25 = False

r26 = False

r27 = False

r28 = False

r29 = False

r30 = False

r31 = False

r32 = False

r33 = False

r34 = False

r35 = False

r36 = False

r37 = False

r38 = False

r39 = False

r40 = False

r41 = False

r42 = False

r43 = False

r44 = False

r45 = False

r46 = False

r47 = False

r48 = False

r49 = False

r50 = False

r51 = False

r52 = False

r53 = False

r54 = False

r55 = False

r56 = False

r57 = False

r58 = False

r59 = False

r60 = False

r61 = False

r62 = False

r63 = False

row0 = False

row1 = False

row2 = False

row3 = False

row4 = False

row5 = False

row6 = False

row7 = False

def clear_r():
    global r1
    global r2
    global r3
    global r4
    global r5
    global r6
    global r7
    global r8
    global r9
    global r10
    global r11
    global r12
    global r13
    global r14
    global r15
    global r16
    global r17
    global r18
    global r19
    global r20
    global r21
    global r22
    global r23
    global r24
    global r25
    global r26
    global r27
    global r28
    global r29
    global r30
    global r31
    global r32
    global r33
    global r34
    global r35
    global r36
    global r37
    global r38
    global r39
    global r40
    global r41
    global r42
    global r43
    global r44
    global r45
    global r46
    global r47
    global r48
    global r49
    global r50
    global r51
    global r52
    global r53
    global r54
    global r55
    global r56
    global r57
    global r58
    global r59
    global r60
    global r61
    global r62
    global r63
    global row0
    global row1
    global row2
    global row3
    global row4
    global row5
    global row6
    global row7
    r1 = False
    r2 = False
    r3 = False
    r4 = False
    r5 = False
    r6 = False
    r7 = False
    r8 = False
    r9 = False
    r10 = False
    r11 = False
    r12 = False
    r13 = False
    r14 = False
    r15 = False
    r16 = False
    r17 = False
    r18 = False
    r19 = False
    r20 = False
    r21 = False
    r22 = False
    r23 = False
    r24 = False
    r25 = False
    r26 = False
    r27 = False
    r28 = False
    r29 = False
    r30 = False
    r31 = False
    r32 = False
    r33 = False
    r34 = False
    r35 = False
    r36 = False
    r37 = False
    r38 = False
    r39 = False
    r40 = False
    r41 = False
    r42 = False
    r43 = False
    r44 = False
    r45 = False
    r46 = False
    r47 = False
    r48 = False
    r49 = False
    r50 = False
    r51 = False
    r52 = False
    r53 = False
    r54 = False
    r55 = False
    r56 = False
    r57 = False
    r58 = False
    r59 = False
    r60 = False
    r61 = False
    r62 = False
    r63 = False
    row0 = False
    row1 = False
    row2 = False
    row3 = False
    row4 = False
    row5 = False
    row6 = False
    row7 = False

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
    clear_r()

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
    clear_r()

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
    clear_r()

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
    clear_r()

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
    clear_r()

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
    clear_r()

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

Q_135 = (Q_134, 0)

Q_136 = (Q_135, 0)

Q_137 = (Q_136, 0)

Q_138 = (Q_137, 0)

Q_139 = (Q_138, 0)

Q_140 = (Q_139, 0)

Q_141 = (Q_140, 0)

Q_142 = (Q_141, 0)

Q_143 = (Q_142, 0)

Q_144 = (Q_143, 0)

Q_TUP = (Q_0, Q_1, Q_2, Q_3, Q_4, Q_5, Q_6, Q_7, Q_8, Q_9, Q_10, Q_11, Q_12, Q_13, Q_14, Q_15, Q_16, Q_17, Q_18, Q_19, Q_20, Q_21, Q_22, Q_23, Q_24, Q_25, Q_26, Q_27, Q_28, Q_29, Q_30, Q_31, Q_32, Q_33, Q_34, Q_35, Q_36, Q_37, Q_38, Q_39, Q_40, Q_41, Q_42, Q_43, Q_44, Q_45, Q_46, Q_47, Q_48, Q_49, Q_50, Q_51, Q_52, Q_53, Q_54, Q_55, Q_56, Q_57, Q_58, Q_59, Q_60, Q_61, Q_62, Q_63, Q_64, Q_65, Q_66, Q_67, Q_68, Q_69, Q_70, Q_71, Q_72, Q_73, Q_74, Q_75, Q_76, Q_77, Q_78, Q_79, Q_80, Q_81, Q_82, Q_83, Q_84, Q_85, Q_86, Q_87, Q_88, Q_89, Q_90, Q_91, Q_92, Q_93, Q_94, Q_95, Q_96, Q_97, Q_98, Q_99, Q_100, Q_101, Q_102, Q_103, Q_104, Q_105, Q_106, Q_107, Q_108, Q_109, Q_110, Q_111, Q_112, Q_113, Q_114, Q_115, Q_116, Q_117, Q_118, Q_119, Q_120, Q_121, Q_122, Q_123, Q_124, Q_125, Q_126, Q_127, Q_128, Q_129, Q_130, Q_131, Q_132, Q_133, Q_134, Q_135, Q_136, Q_137, Q_138, Q_139, Q_140, Q_141, Q_142, Q_143, Q_144)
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

RT8 = (
    (rt_0_0, rt_0_1, rt_0_2, rt_0_3, rt_0_4, rt_0_5, rt_0_6, rt_0_7),
    (rt_1_0, rt_1_1, rt_1_2, rt_1_3, rt_1_4, rt_1_5, rt_1_6, rt_1_7),
    (rt_2_0, rt_2_1, rt_2_2, rt_2_3, rt_2_4, rt_2_5, rt_2_6, rt_2_7),
    (rt_3_0, rt_3_1, rt_3_2, rt_3_3, rt_3_4, rt_3_5, rt_3_6, rt_3_7),
    (rt_4_0, rt_4_1, rt_4_2, rt_4_3, rt_4_4, rt_4_5, rt_4_6, rt_4_7),
    (rt_5_0, rt_5_1, rt_5_2, rt_5_3, rt_5_4, rt_5_5, rt_5_6, rt_5_7),
    (rt_6_0, rt_6_1, rt_6_2, rt_6_3, rt_6_4, rt_6_5, rt_6_6, rt_6_7),
    (rt_7_0, rt_7_1, rt_7_2, rt_7_3, rt_7_4, rt_7_5, rt_7_6, rt_7_7),
)

X1 = (0, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7)

Y1 = (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7)

def move_to(a1, b1):
    RT8[(X1[b1] - X1[a1]) % 8][(Y1[b1] - Y1[a1]) % 8]()
N0 = (8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7)
N1 = (1, 2, 3, 4, 5, 6, 7, 0, 9, 10, 11, 12, 13, 14, 15, 8, 17, 18, 19, 20, 21, 22, 23, 16, 25, 26, 27, 28, 29, 30, 31, 24, 33, 34, 35, 36, 37, 38, 39, 32, 41, 42, 43, 44, 45, 46, 47, 40, 49, 50, 51, 52, 53, 54, 55, 48, 57, 58, 59, 60, 61, 62, 63, 56)
N2 = (56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55)
N3 = (7, 0, 1, 2, 3, 4, 5, 6, 15, 8, 9, 10, 11, 12, 13, 14, 23, 16, 17, 18, 19, 20, 21, 22, 31, 24, 25, 26, 27, 28, 29, 30, 39, 32, 33, 34, 35, 36, 37, 38, 47, 40, 41, 42, 43, 44, 45, 46, 55, 48, 49, 50, 51, 52, 53, 54, 63, 56, 57, 58, 59, 60, 61, 62)
def ur_0():
    global r8
    global r1
    global r56
    global r7
    global row0
    global row1
    global row7
    if c8 == c0:
        if z8 > z0:
            r8 = True
            row1 = True
    if c1 == c0:
        if z1 > z0:
            r1 = True
            row0 = True
    if c56 == c0:
        if z56 > z0:
            r56 = True
            row7 = True
    if c7 == c0:
        if z7 > z0:
            r7 = True
            row0 = True
def dae_0(d):
    global c0
    global z0
    z0 -= 1
    if z0:
        c0 = measure(d)
        ur_0()
    else:
        c0 = -10
def dcur_0():
    global c0
    global z0
    oc = c0
    z0 -= 1
    if z0:
        c0 = measure()
    else:
        c0 = -10
    return oc
def dcur_ur_0():
    global c0
    global z0
    z0 -= 1
    if z0:
        c0 = measure()
        ur_0()
    else:
        c0 = -10
def inc_ur_0(col):
    global c0
    global z0
    z0 += 1
    c0 = col
    ur_0()
def gz_0():
    return z0
def ur_1():
    global r1
    global r9
    global r2
    global r57
    global row0
    global row1
    global row7
    if c9 == c1:
        if z1 > z9:
            r1 = True
            row0 = True
        elif z9 > z1:
            r9 = True
            row1 = True
    if c2 == c1:
        if z1 > z2:
            r1 = True
            row0 = True
        elif z2 > z1:
            r2 = True
            row0 = True
    if c57 == c1:
        if z1 > z57:
            r1 = True
            row0 = True
        elif z57 > z1:
            r57 = True
            row7 = True
    if c0 == c1:
        if z1 > z0:
            r1 = True
            row0 = True
def dae_1(d):
    global c1
    global z1
    z1 -= 1
    if z1:
        c1 = measure(d)
        ur_1()
    else:
        c1 = -11
def dcur_1():
    global c1
    global z1
    oc = c1
    z1 -= 1
    if z1:
        c1 = measure()
    else:
        c1 = -11
    return oc
def dcur_ur_1():
    global c1
    global z1
    z1 -= 1
    if z1:
        c1 = measure()
        ur_1()
    else:
        c1 = -11
def inc_ur_1(col):
    global c1
    global z1
    z1 += 1
    c1 = col
    ur_1()
def gz_1():
    return z1
def exr_1(rt):
    global r1
    r1 = False
    if c9 == c1:
        if z9 < z1:
            rt()
            push(North)
            dcur_1()
            dae_9(North)
            return True
    if c2 == c1:
        if z2 < z1:
            rt()
            push(East)
            dcur_1()
            dae_2(East)
            return True
    if c57 == c1:
        if z57 < z1:
            rt()
            push(South)
            dcur_1()
            dae_57(South)
            return True
    if c0 == c1:
        if z0 < z1:
            rt()
            push(West)
            dcur_1()
            dae_0(West)
            return True
    return False
def ur_2():
    global r2
    global r10
    global r3
    global r58
    global r1
    global row0
    global row1
    global row7
    if c10 == c2:
        if z2 > z10:
            r2 = True
            row0 = True
        elif z10 > z2:
            r10 = True
            row1 = True
    if c3 == c2:
        if z2 > z3:
            r2 = True
            row0 = True
        elif z3 > z2:
            r3 = True
            row0 = True
    if c58 == c2:
        if z2 > z58:
            r2 = True
            row0 = True
        elif z58 > z2:
            r58 = True
            row7 = True
    if c1 == c2:
        if z2 > z1:
            r2 = True
            row0 = True
        elif z1 > z2:
            r1 = True
            row0 = True
def dae_2(d):
    global c2
    global z2
    z2 -= 1
    if z2:
        c2 = measure(d)
        ur_2()
    else:
        c2 = -12
def dcur_2():
    global c2
    global z2
    oc = c2
    z2 -= 1
    if z2:
        c2 = measure()
    else:
        c2 = -12
    return oc
def dcur_ur_2():
    global c2
    global z2
    z2 -= 1
    if z2:
        c2 = measure()
        ur_2()
    else:
        c2 = -12
def inc_ur_2(col):
    global c2
    global z2
    z2 += 1
    c2 = col
    ur_2()
def gz_2():
    return z2
def exr_2(rt):
    global r2
    r2 = False
    if c10 == c2:
        if z10 < z2:
            rt()
            push(North)
            dcur_2()
            dae_10(North)
            return True
    if c3 == c2:
        if z3 < z2:
            rt()
            push(East)
            dcur_2()
            dae_3(East)
            return True
    if c58 == c2:
        if z58 < z2:
            rt()
            push(South)
            dcur_2()
            dae_58(South)
            return True
    if c1 == c2:
        if z1 < z2:
            rt()
            push(West)
            dcur_2()
            dae_1(West)
            return True
    return False
def ur_3():
    global r3
    global r11
    global r4
    global r59
    global r2
    global row0
    global row1
    global row7
    if c11 == c3:
        if z3 > z11:
            r3 = True
            row0 = True
        elif z11 > z3:
            r11 = True
            row1 = True
    if c4 == c3:
        if z3 > z4:
            r3 = True
            row0 = True
        elif z4 > z3:
            r4 = True
            row0 = True
    if c59 == c3:
        if z3 > z59:
            r3 = True
            row0 = True
        elif z59 > z3:
            r59 = True
            row7 = True
    if c2 == c3:
        if z3 > z2:
            r3 = True
            row0 = True
        elif z2 > z3:
            r2 = True
            row0 = True
def dae_3(d):
    global c3
    global z3
    z3 -= 1
    if z3:
        c3 = measure(d)
        ur_3()
    else:
        c3 = -13
def dcur_3():
    global c3
    global z3
    oc = c3
    z3 -= 1
    if z3:
        c3 = measure()
    else:
        c3 = -13
    return oc
def dcur_ur_3():
    global c3
    global z3
    z3 -= 1
    if z3:
        c3 = measure()
        ur_3()
    else:
        c3 = -13
def inc_ur_3(col):
    global c3
    global z3
    z3 += 1
    c3 = col
    ur_3()
def gz_3():
    return z3
def exr_3(rt):
    global r3
    r3 = False
    if c11 == c3:
        if z11 < z3:
            rt()
            push(North)
            dcur_3()
            dae_11(North)
            return True
    if c4 == c3:
        if z4 < z3:
            rt()
            push(East)
            dcur_3()
            dae_4(East)
            return True
    if c59 == c3:
        if z59 < z3:
            rt()
            push(South)
            dcur_3()
            dae_59(South)
            return True
    if c2 == c3:
        if z2 < z3:
            rt()
            push(West)
            dcur_3()
            dae_2(West)
            return True
    return False
def ur_4():
    global r4
    global r12
    global r5
    global r60
    global r3
    global row0
    global row1
    global row7
    if c12 == c4:
        if z4 > z12:
            r4 = True
            row0 = True
        elif z12 > z4:
            r12 = True
            row1 = True
    if c5 == c4:
        if z4 > z5:
            r4 = True
            row0 = True
        elif z5 > z4:
            r5 = True
            row0 = True
    if c60 == c4:
        if z4 > z60:
            r4 = True
            row0 = True
        elif z60 > z4:
            r60 = True
            row7 = True
    if c3 == c4:
        if z4 > z3:
            r4 = True
            row0 = True
        elif z3 > z4:
            r3 = True
            row0 = True
def dae_4(d):
    global c4
    global z4
    z4 -= 1
    if z4:
        c4 = measure(d)
        ur_4()
    else:
        c4 = -14
def dcur_4():
    global c4
    global z4
    oc = c4
    z4 -= 1
    if z4:
        c4 = measure()
    else:
        c4 = -14
    return oc
def dcur_ur_4():
    global c4
    global z4
    z4 -= 1
    if z4:
        c4 = measure()
        ur_4()
    else:
        c4 = -14
def inc_ur_4(col):
    global c4
    global z4
    z4 += 1
    c4 = col
    ur_4()
def gz_4():
    return z4
def exr_4(rt):
    global r4
    r4 = False
    if c12 == c4:
        if z12 < z4:
            rt()
            push(North)
            dcur_4()
            dae_12(North)
            return True
    if c5 == c4:
        if z5 < z4:
            rt()
            push(East)
            dcur_4()
            dae_5(East)
            return True
    if c60 == c4:
        if z60 < z4:
            rt()
            push(South)
            dcur_4()
            dae_60(South)
            return True
    if c3 == c4:
        if z3 < z4:
            rt()
            push(West)
            dcur_4()
            dae_3(West)
            return True
    return False
def ur_5():
    global r5
    global r13
    global r6
    global r61
    global r4
    global row0
    global row1
    global row7
    if c13 == c5:
        if z5 > z13:
            r5 = True
            row0 = True
        elif z13 > z5:
            r13 = True
            row1 = True
    if c6 == c5:
        if z5 > z6:
            r5 = True
            row0 = True
        elif z6 > z5:
            r6 = True
            row0 = True
    if c61 == c5:
        if z5 > z61:
            r5 = True
            row0 = True
        elif z61 > z5:
            r61 = True
            row7 = True
    if c4 == c5:
        if z5 > z4:
            r5 = True
            row0 = True
        elif z4 > z5:
            r4 = True
            row0 = True
def dae_5(d):
    global c5
    global z5
    z5 -= 1
    if z5:
        c5 = measure(d)
        ur_5()
    else:
        c5 = -15
def dcur_5():
    global c5
    global z5
    oc = c5
    z5 -= 1
    if z5:
        c5 = measure()
    else:
        c5 = -15
    return oc
def dcur_ur_5():
    global c5
    global z5
    z5 -= 1
    if z5:
        c5 = measure()
        ur_5()
    else:
        c5 = -15
def inc_ur_5(col):
    global c5
    global z5
    z5 += 1
    c5 = col
    ur_5()
def gz_5():
    return z5
def exr_5(rt):
    global r5
    r5 = False
    if c13 == c5:
        if z13 < z5:
            rt()
            push(North)
            dcur_5()
            dae_13(North)
            return True
    if c6 == c5:
        if z6 < z5:
            rt()
            push(East)
            dcur_5()
            dae_6(East)
            return True
    if c61 == c5:
        if z61 < z5:
            rt()
            push(South)
            dcur_5()
            dae_61(South)
            return True
    if c4 == c5:
        if z4 < z5:
            rt()
            push(West)
            dcur_5()
            dae_4(West)
            return True
    return False
def ur_6():
    global r6
    global r14
    global r7
    global r62
    global r5
    global row0
    global row1
    global row7
    if c14 == c6:
        if z6 > z14:
            r6 = True
            row0 = True
        elif z14 > z6:
            r14 = True
            row1 = True
    if c7 == c6:
        if z6 > z7:
            r6 = True
            row0 = True
        elif z7 > z6:
            r7 = True
            row0 = True
    if c62 == c6:
        if z6 > z62:
            r6 = True
            row0 = True
        elif z62 > z6:
            r62 = True
            row7 = True
    if c5 == c6:
        if z6 > z5:
            r6 = True
            row0 = True
        elif z5 > z6:
            r5 = True
            row0 = True
def dae_6(d):
    global c6
    global z6
    z6 -= 1
    if z6:
        c6 = measure(d)
        ur_6()
    else:
        c6 = -16
def dcur_6():
    global c6
    global z6
    oc = c6
    z6 -= 1
    if z6:
        c6 = measure()
    else:
        c6 = -16
    return oc
def dcur_ur_6():
    global c6
    global z6
    z6 -= 1
    if z6:
        c6 = measure()
        ur_6()
    else:
        c6 = -16
def inc_ur_6(col):
    global c6
    global z6
    z6 += 1
    c6 = col
    ur_6()
def gz_6():
    return z6
def exr_6(rt):
    global r6
    r6 = False
    if c14 == c6:
        if z14 < z6:
            rt()
            push(North)
            dcur_6()
            dae_14(North)
            return True
    if c7 == c6:
        if z7 < z6:
            rt()
            push(East)
            dcur_6()
            dae_7(East)
            return True
    if c62 == c6:
        if z62 < z6:
            rt()
            push(South)
            dcur_6()
            dae_62(South)
            return True
    if c5 == c6:
        if z5 < z6:
            rt()
            push(West)
            dcur_6()
            dae_5(West)
            return True
    return False
def ur_7():
    global r7
    global r15
    global r63
    global r6
    global row0
    global row1
    global row7
    if c15 == c7:
        if z7 > z15:
            r7 = True
            row0 = True
        elif z15 > z7:
            r15 = True
            row1 = True
    if c0 == c7:
        if z7 > z0:
            r7 = True
            row0 = True
    if c63 == c7:
        if z7 > z63:
            r7 = True
            row0 = True
        elif z63 > z7:
            r63 = True
            row7 = True
    if c6 == c7:
        if z7 > z6:
            r7 = True
            row0 = True
        elif z6 > z7:
            r6 = True
            row0 = True
def dae_7(d):
    global c7
    global z7
    z7 -= 1
    if z7:
        c7 = measure(d)
        ur_7()
    else:
        c7 = -17
def dcur_7():
    global c7
    global z7
    oc = c7
    z7 -= 1
    if z7:
        c7 = measure()
    else:
        c7 = -17
    return oc
def dcur_ur_7():
    global c7
    global z7
    z7 -= 1
    if z7:
        c7 = measure()
        ur_7()
    else:
        c7 = -17
def inc_ur_7(col):
    global c7
    global z7
    z7 += 1
    c7 = col
    ur_7()
def gz_7():
    return z7
def exr_7(rt):
    global r7
    r7 = False
    if c15 == c7:
        if z15 < z7:
            rt()
            push(North)
            dcur_7()
            dae_15(North)
            return True
    if c0 == c7:
        if z0 < z7:
            rt()
            push(East)
            dcur_7()
            dae_0(East)
            return True
    if c63 == c7:
        if z63 < z7:
            rt()
            push(South)
            dcur_7()
            dae_63(South)
            return True
    if c6 == c7:
        if z6 < z7:
            rt()
            push(West)
            dcur_7()
            dae_6(West)
            return True
    return False
def ur_8():
    global r8
    global r16
    global r9
    global r15
    global row1
    global row2
    if c16 == c8:
        if z8 > z16:
            r8 = True
            row1 = True
        elif z16 > z8:
            r16 = True
            row2 = True
    if c9 == c8:
        if z8 > z9:
            r8 = True
            row1 = True
        elif z9 > z8:
            r9 = True
            row1 = True
    if c0 == c8:
        if z8 > z0:
            r8 = True
            row1 = True
    if c15 == c8:
        if z8 > z15:
            r8 = True
            row1 = True
        elif z15 > z8:
            r15 = True
            row1 = True
def dae_8(d):
    global c8
    global z8
    z8 -= 1
    if z8:
        c8 = measure(d)
        ur_8()
    else:
        c8 = -18
def dcur_8():
    global c8
    global z8
    oc = c8
    z8 -= 1
    if z8:
        c8 = measure()
    else:
        c8 = -18
    return oc
def dcur_ur_8():
    global c8
    global z8
    z8 -= 1
    if z8:
        c8 = measure()
        ur_8()
    else:
        c8 = -18
def inc_ur_8(col):
    global c8
    global z8
    z8 += 1
    c8 = col
    ur_8()
def gz_8():
    return z8
def exr_8(rt):
    global r8
    r8 = False
    if c16 == c8:
        if z16 < z8:
            rt()
            push(North)
            dcur_8()
            dae_16(North)
            return True
    if c9 == c8:
        if z9 < z8:
            rt()
            push(East)
            dcur_8()
            dae_9(East)
            return True
    if c0 == c8:
        if z0 < z8:
            rt()
            push(South)
            dcur_8()
            dae_0(South)
            return True
    if c15 == c8:
        if z15 < z8:
            rt()
            push(West)
            dcur_8()
            dae_15(West)
            return True
    return False
def ur_9():
    global r9
    global r17
    global r10
    global r1
    global r8
    global row0
    global row1
    global row2
    if c17 == c9:
        if z9 > z17:
            r9 = True
            row1 = True
        elif z17 > z9:
            r17 = True
            row2 = True
    if c10 == c9:
        if z9 > z10:
            r9 = True
            row1 = True
        elif z10 > z9:
            r10 = True
            row1 = True
    if c1 == c9:
        if z9 > z1:
            r9 = True
            row1 = True
        elif z1 > z9:
            r1 = True
            row0 = True
    if c8 == c9:
        if z9 > z8:
            r9 = True
            row1 = True
        elif z8 > z9:
            r8 = True
            row1 = True
def dae_9(d):
    global c9
    global z9
    z9 -= 1
    if z9:
        c9 = measure(d)
        ur_9()
    else:
        c9 = -19
def dcur_9():
    global c9
    global z9
    oc = c9
    z9 -= 1
    if z9:
        c9 = measure()
    else:
        c9 = -19
    return oc
def dcur_ur_9():
    global c9
    global z9
    z9 -= 1
    if z9:
        c9 = measure()
        ur_9()
    else:
        c9 = -19
def inc_ur_9(col):
    global c9
    global z9
    z9 += 1
    c9 = col
    ur_9()
def gz_9():
    return z9
def exr_9(rt):
    global r9
    r9 = False
    if c17 == c9:
        if z17 < z9:
            rt()
            push(North)
            dcur_9()
            dae_17(North)
            return True
    if c10 == c9:
        if z10 < z9:
            rt()
            push(East)
            dcur_9()
            dae_10(East)
            return True
    if c1 == c9:
        if z1 < z9:
            rt()
            push(South)
            dcur_9()
            dae_1(South)
            return True
    if c8 == c9:
        if z8 < z9:
            rt()
            push(West)
            dcur_9()
            dae_8(West)
            return True
    return False
def ur_10():
    global r10
    global r18
    global r11
    global r2
    global r9
    global row0
    global row1
    global row2
    if c18 == c10:
        if z10 > z18:
            r10 = True
            row1 = True
        elif z18 > z10:
            r18 = True
            row2 = True
    if c11 == c10:
        if z10 > z11:
            r10 = True
            row1 = True
        elif z11 > z10:
            r11 = True
            row1 = True
    if c2 == c10:
        if z10 > z2:
            r10 = True
            row1 = True
        elif z2 > z10:
            r2 = True
            row0 = True
    if c9 == c10:
        if z10 > z9:
            r10 = True
            row1 = True
        elif z9 > z10:
            r9 = True
            row1 = True
def dae_10(d):
    global c10
    global z10
    z10 -= 1
    if z10:
        c10 = measure(d)
        ur_10()
    else:
        c10 = -20
def dcur_10():
    global c10
    global z10
    oc = c10
    z10 -= 1
    if z10:
        c10 = measure()
    else:
        c10 = -20
    return oc
def dcur_ur_10():
    global c10
    global z10
    z10 -= 1
    if z10:
        c10 = measure()
        ur_10()
    else:
        c10 = -20
def inc_ur_10(col):
    global c10
    global z10
    z10 += 1
    c10 = col
    ur_10()
def gz_10():
    return z10
def exr_10(rt):
    global r10
    r10 = False
    if c18 == c10:
        if z18 < z10:
            rt()
            push(North)
            dcur_10()
            dae_18(North)
            return True
    if c11 == c10:
        if z11 < z10:
            rt()
            push(East)
            dcur_10()
            dae_11(East)
            return True
    if c2 == c10:
        if z2 < z10:
            rt()
            push(South)
            dcur_10()
            dae_2(South)
            return True
    if c9 == c10:
        if z9 < z10:
            rt()
            push(West)
            dcur_10()
            dae_9(West)
            return True
    return False
def ur_11():
    global r11
    global r19
    global r12
    global r3
    global r10
    global row0
    global row1
    global row2
    if c19 == c11:
        if z11 > z19:
            r11 = True
            row1 = True
        elif z19 > z11:
            r19 = True
            row2 = True
    if c12 == c11:
        if z11 > z12:
            r11 = True
            row1 = True
        elif z12 > z11:
            r12 = True
            row1 = True
    if c3 == c11:
        if z11 > z3:
            r11 = True
            row1 = True
        elif z3 > z11:
            r3 = True
            row0 = True
    if c10 == c11:
        if z11 > z10:
            r11 = True
            row1 = True
        elif z10 > z11:
            r10 = True
            row1 = True
def dae_11(d):
    global c11
    global z11
    z11 -= 1
    if z11:
        c11 = measure(d)
        ur_11()
    else:
        c11 = -21
def dcur_11():
    global c11
    global z11
    oc = c11
    z11 -= 1
    if z11:
        c11 = measure()
    else:
        c11 = -21
    return oc
def dcur_ur_11():
    global c11
    global z11
    z11 -= 1
    if z11:
        c11 = measure()
        ur_11()
    else:
        c11 = -21
def inc_ur_11(col):
    global c11
    global z11
    z11 += 1
    c11 = col
    ur_11()
def gz_11():
    return z11
def exr_11(rt):
    global r11
    r11 = False
    if c19 == c11:
        if z19 < z11:
            rt()
            push(North)
            dcur_11()
            dae_19(North)
            return True
    if c12 == c11:
        if z12 < z11:
            rt()
            push(East)
            dcur_11()
            dae_12(East)
            return True
    if c3 == c11:
        if z3 < z11:
            rt()
            push(South)
            dcur_11()
            dae_3(South)
            return True
    if c10 == c11:
        if z10 < z11:
            rt()
            push(West)
            dcur_11()
            dae_10(West)
            return True
    return False
def ur_12():
    global r12
    global r20
    global r13
    global r4
    global r11
    global row0
    global row1
    global row2
    if c20 == c12:
        if z12 > z20:
            r12 = True
            row1 = True
        elif z20 > z12:
            r20 = True
            row2 = True
    if c13 == c12:
        if z12 > z13:
            r12 = True
            row1 = True
        elif z13 > z12:
            r13 = True
            row1 = True
    if c4 == c12:
        if z12 > z4:
            r12 = True
            row1 = True
        elif z4 > z12:
            r4 = True
            row0 = True
    if c11 == c12:
        if z12 > z11:
            r12 = True
            row1 = True
        elif z11 > z12:
            r11 = True
            row1 = True
def dae_12(d):
    global c12
    global z12
    z12 -= 1
    if z12:
        c12 = measure(d)
        ur_12()
    else:
        c12 = -22
def dcur_12():
    global c12
    global z12
    oc = c12
    z12 -= 1
    if z12:
        c12 = measure()
    else:
        c12 = -22
    return oc
def dcur_ur_12():
    global c12
    global z12
    z12 -= 1
    if z12:
        c12 = measure()
        ur_12()
    else:
        c12 = -22
def inc_ur_12(col):
    global c12
    global z12
    z12 += 1
    c12 = col
    ur_12()
def gz_12():
    return z12
def exr_12(rt):
    global r12
    r12 = False
    if c20 == c12:
        if z20 < z12:
            rt()
            push(North)
            dcur_12()
            dae_20(North)
            return True
    if c13 == c12:
        if z13 < z12:
            rt()
            push(East)
            dcur_12()
            dae_13(East)
            return True
    if c4 == c12:
        if z4 < z12:
            rt()
            push(South)
            dcur_12()
            dae_4(South)
            return True
    if c11 == c12:
        if z11 < z12:
            rt()
            push(West)
            dcur_12()
            dae_11(West)
            return True
    return False
def ur_13():
    global r13
    global r21
    global r14
    global r5
    global r12
    global row0
    global row1
    global row2
    if c21 == c13:
        if z13 > z21:
            r13 = True
            row1 = True
        elif z21 > z13:
            r21 = True
            row2 = True
    if c14 == c13:
        if z13 > z14:
            r13 = True
            row1 = True
        elif z14 > z13:
            r14 = True
            row1 = True
    if c5 == c13:
        if z13 > z5:
            r13 = True
            row1 = True
        elif z5 > z13:
            r5 = True
            row0 = True
    if c12 == c13:
        if z13 > z12:
            r13 = True
            row1 = True
        elif z12 > z13:
            r12 = True
            row1 = True
def dae_13(d):
    global c13
    global z13
    z13 -= 1
    if z13:
        c13 = measure(d)
        ur_13()
    else:
        c13 = -23
def dcur_13():
    global c13
    global z13
    oc = c13
    z13 -= 1
    if z13:
        c13 = measure()
    else:
        c13 = -23
    return oc
def dcur_ur_13():
    global c13
    global z13
    z13 -= 1
    if z13:
        c13 = measure()
        ur_13()
    else:
        c13 = -23
def inc_ur_13(col):
    global c13
    global z13
    z13 += 1
    c13 = col
    ur_13()
def gz_13():
    return z13
def exr_13(rt):
    global r13
    r13 = False
    if c21 == c13:
        if z21 < z13:
            rt()
            push(North)
            dcur_13()
            dae_21(North)
            return True
    if c14 == c13:
        if z14 < z13:
            rt()
            push(East)
            dcur_13()
            dae_14(East)
            return True
    if c5 == c13:
        if z5 < z13:
            rt()
            push(South)
            dcur_13()
            dae_5(South)
            return True
    if c12 == c13:
        if z12 < z13:
            rt()
            push(West)
            dcur_13()
            dae_12(West)
            return True
    return False
def ur_14():
    global r14
    global r22
    global r15
    global r6
    global r13
    global row0
    global row1
    global row2
    if c22 == c14:
        if z14 > z22:
            r14 = True
            row1 = True
        elif z22 > z14:
            r22 = True
            row2 = True
    if c15 == c14:
        if z14 > z15:
            r14 = True
            row1 = True
        elif z15 > z14:
            r15 = True
            row1 = True
    if c6 == c14:
        if z14 > z6:
            r14 = True
            row1 = True
        elif z6 > z14:
            r6 = True
            row0 = True
    if c13 == c14:
        if z14 > z13:
            r14 = True
            row1 = True
        elif z13 > z14:
            r13 = True
            row1 = True
def dae_14(d):
    global c14
    global z14
    z14 -= 1
    if z14:
        c14 = measure(d)
        ur_14()
    else:
        c14 = -24
def dcur_14():
    global c14
    global z14
    oc = c14
    z14 -= 1
    if z14:
        c14 = measure()
    else:
        c14 = -24
    return oc
def dcur_ur_14():
    global c14
    global z14
    z14 -= 1
    if z14:
        c14 = measure()
        ur_14()
    else:
        c14 = -24
def inc_ur_14(col):
    global c14
    global z14
    z14 += 1
    c14 = col
    ur_14()
def gz_14():
    return z14
def exr_14(rt):
    global r14
    r14 = False
    if c22 == c14:
        if z22 < z14:
            rt()
            push(North)
            dcur_14()
            dae_22(North)
            return True
    if c15 == c14:
        if z15 < z14:
            rt()
            push(East)
            dcur_14()
            dae_15(East)
            return True
    if c6 == c14:
        if z6 < z14:
            rt()
            push(South)
            dcur_14()
            dae_6(South)
            return True
    if c13 == c14:
        if z13 < z14:
            rt()
            push(West)
            dcur_14()
            dae_13(West)
            return True
    return False
def ur_15():
    global r15
    global r23
    global r8
    global r7
    global r14
    global row0
    global row1
    global row2
    if c23 == c15:
        if z15 > z23:
            r15 = True
            row1 = True
        elif z23 > z15:
            r23 = True
            row2 = True
    if c8 == c15:
        if z15 > z8:
            r15 = True
            row1 = True
        elif z8 > z15:
            r8 = True
            row1 = True
    if c7 == c15:
        if z15 > z7:
            r15 = True
            row1 = True
        elif z7 > z15:
            r7 = True
            row0 = True
    if c14 == c15:
        if z15 > z14:
            r15 = True
            row1 = True
        elif z14 > z15:
            r14 = True
            row1 = True
def dae_15(d):
    global c15
    global z15
    z15 -= 1
    if z15:
        c15 = measure(d)
        ur_15()
    else:
        c15 = -25
def dcur_15():
    global c15
    global z15
    oc = c15
    z15 -= 1
    if z15:
        c15 = measure()
    else:
        c15 = -25
    return oc
def dcur_ur_15():
    global c15
    global z15
    z15 -= 1
    if z15:
        c15 = measure()
        ur_15()
    else:
        c15 = -25
def inc_ur_15(col):
    global c15
    global z15
    z15 += 1
    c15 = col
    ur_15()
def gz_15():
    return z15
def exr_15(rt):
    global r15
    r15 = False
    if c23 == c15:
        if z23 < z15:
            rt()
            push(North)
            dcur_15()
            dae_23(North)
            return True
    if c8 == c15:
        if z8 < z15:
            rt()
            push(East)
            dcur_15()
            dae_8(East)
            return True
    if c7 == c15:
        if z7 < z15:
            rt()
            push(South)
            dcur_15()
            dae_7(South)
            return True
    if c14 == c15:
        if z14 < z15:
            rt()
            push(West)
            dcur_15()
            dae_14(West)
            return True
    return False
def ur_16():
    global r16
    global r24
    global r17
    global r8
    global r23
    global row1
    global row2
    global row3
    if c24 == c16:
        if z16 > z24:
            r16 = True
            row2 = True
        elif z24 > z16:
            r24 = True
            row3 = True
    if c17 == c16:
        if z16 > z17:
            r16 = True
            row2 = True
        elif z17 > z16:
            r17 = True
            row2 = True
    if c8 == c16:
        if z16 > z8:
            r16 = True
            row2 = True
        elif z8 > z16:
            r8 = True
            row1 = True
    if c23 == c16:
        if z16 > z23:
            r16 = True
            row2 = True
        elif z23 > z16:
            r23 = True
            row2 = True
def dae_16(d):
    global c16
    global z16
    z16 -= 1
    if z16:
        c16 = measure(d)
        ur_16()
    else:
        c16 = -26
def dcur_16():
    global c16
    global z16
    oc = c16
    z16 -= 1
    if z16:
        c16 = measure()
    else:
        c16 = -26
    return oc
def dcur_ur_16():
    global c16
    global z16
    z16 -= 1
    if z16:
        c16 = measure()
        ur_16()
    else:
        c16 = -26
def inc_ur_16(col):
    global c16
    global z16
    z16 += 1
    c16 = col
    ur_16()
def gz_16():
    return z16
def exr_16(rt):
    global r16
    r16 = False
    if c24 == c16:
        if z24 < z16:
            rt()
            push(North)
            dcur_16()
            dae_24(North)
            return True
    if c17 == c16:
        if z17 < z16:
            rt()
            push(East)
            dcur_16()
            dae_17(East)
            return True
    if c8 == c16:
        if z8 < z16:
            rt()
            push(South)
            dcur_16()
            dae_8(South)
            return True
    if c23 == c16:
        if z23 < z16:
            rt()
            push(West)
            dcur_16()
            dae_23(West)
            return True
    return False
def ur_17():
    global r17
    global r25
    global r18
    global r9
    global r16
    global row1
    global row2
    global row3
    if c25 == c17:
        if z17 > z25:
            r17 = True
            row2 = True
        elif z25 > z17:
            r25 = True
            row3 = True
    if c18 == c17:
        if z17 > z18:
            r17 = True
            row2 = True
        elif z18 > z17:
            r18 = True
            row2 = True
    if c9 == c17:
        if z17 > z9:
            r17 = True
            row2 = True
        elif z9 > z17:
            r9 = True
            row1 = True
    if c16 == c17:
        if z17 > z16:
            r17 = True
            row2 = True
        elif z16 > z17:
            r16 = True
            row2 = True
def dae_17(d):
    global c17
    global z17
    z17 -= 1
    if z17:
        c17 = measure(d)
        ur_17()
    else:
        c17 = -27
def dcur_17():
    global c17
    global z17
    oc = c17
    z17 -= 1
    if z17:
        c17 = measure()
    else:
        c17 = -27
    return oc
def dcur_ur_17():
    global c17
    global z17
    z17 -= 1
    if z17:
        c17 = measure()
        ur_17()
    else:
        c17 = -27
def inc_ur_17(col):
    global c17
    global z17
    z17 += 1
    c17 = col
    ur_17()
def gz_17():
    return z17
def exr_17(rt):
    global r17
    r17 = False
    if c25 == c17:
        if z25 < z17:
            rt()
            push(North)
            dcur_17()
            dae_25(North)
            return True
    if c18 == c17:
        if z18 < z17:
            rt()
            push(East)
            dcur_17()
            dae_18(East)
            return True
    if c9 == c17:
        if z9 < z17:
            rt()
            push(South)
            dcur_17()
            dae_9(South)
            return True
    if c16 == c17:
        if z16 < z17:
            rt()
            push(West)
            dcur_17()
            dae_16(West)
            return True
    return False
def ur_18():
    global r18
    global r26
    global r19
    global r10
    global r17
    global row1
    global row2
    global row3
    if c26 == c18:
        if z18 > z26:
            r18 = True
            row2 = True
        elif z26 > z18:
            r26 = True
            row3 = True
    if c19 == c18:
        if z18 > z19:
            r18 = True
            row2 = True
        elif z19 > z18:
            r19 = True
            row2 = True
    if c10 == c18:
        if z18 > z10:
            r18 = True
            row2 = True
        elif z10 > z18:
            r10 = True
            row1 = True
    if c17 == c18:
        if z18 > z17:
            r18 = True
            row2 = True
        elif z17 > z18:
            r17 = True
            row2 = True
def dae_18(d):
    global c18
    global z18
    z18 -= 1
    if z18:
        c18 = measure(d)
        ur_18()
    else:
        c18 = -28
def dcur_18():
    global c18
    global z18
    oc = c18
    z18 -= 1
    if z18:
        c18 = measure()
    else:
        c18 = -28
    return oc
def dcur_ur_18():
    global c18
    global z18
    z18 -= 1
    if z18:
        c18 = measure()
        ur_18()
    else:
        c18 = -28
def inc_ur_18(col):
    global c18
    global z18
    z18 += 1
    c18 = col
    ur_18()
def gz_18():
    return z18
def exr_18(rt):
    global r18
    r18 = False
    if c26 == c18:
        if z26 < z18:
            rt()
            push(North)
            dcur_18()
            dae_26(North)
            return True
    if c19 == c18:
        if z19 < z18:
            rt()
            push(East)
            dcur_18()
            dae_19(East)
            return True
    if c10 == c18:
        if z10 < z18:
            rt()
            push(South)
            dcur_18()
            dae_10(South)
            return True
    if c17 == c18:
        if z17 < z18:
            rt()
            push(West)
            dcur_18()
            dae_17(West)
            return True
    return False
def ur_19():
    global r19
    global r27
    global r20
    global r11
    global r18
    global row1
    global row2
    global row3
    if c27 == c19:
        if z19 > z27:
            r19 = True
            row2 = True
        elif z27 > z19:
            r27 = True
            row3 = True
    if c20 == c19:
        if z19 > z20:
            r19 = True
            row2 = True
        elif z20 > z19:
            r20 = True
            row2 = True
    if c11 == c19:
        if z19 > z11:
            r19 = True
            row2 = True
        elif z11 > z19:
            r11 = True
            row1 = True
    if c18 == c19:
        if z19 > z18:
            r19 = True
            row2 = True
        elif z18 > z19:
            r18 = True
            row2 = True
def dae_19(d):
    global c19
    global z19
    z19 -= 1
    if z19:
        c19 = measure(d)
        ur_19()
    else:
        c19 = -29
def dcur_19():
    global c19
    global z19
    oc = c19
    z19 -= 1
    if z19:
        c19 = measure()
    else:
        c19 = -29
    return oc
def dcur_ur_19():
    global c19
    global z19
    z19 -= 1
    if z19:
        c19 = measure()
        ur_19()
    else:
        c19 = -29
def inc_ur_19(col):
    global c19
    global z19
    z19 += 1
    c19 = col
    ur_19()
def gz_19():
    return z19
def exr_19(rt):
    global r19
    r19 = False
    if c27 == c19:
        if z27 < z19:
            rt()
            push(North)
            dcur_19()
            dae_27(North)
            return True
    if c20 == c19:
        if z20 < z19:
            rt()
            push(East)
            dcur_19()
            dae_20(East)
            return True
    if c11 == c19:
        if z11 < z19:
            rt()
            push(South)
            dcur_19()
            dae_11(South)
            return True
    if c18 == c19:
        if z18 < z19:
            rt()
            push(West)
            dcur_19()
            dae_18(West)
            return True
    return False
def ur_20():
    global r20
    global r28
    global r21
    global r12
    global r19
    global row1
    global row2
    global row3
    if c28 == c20:
        if z20 > z28:
            r20 = True
            row2 = True
        elif z28 > z20:
            r28 = True
            row3 = True
    if c21 == c20:
        if z20 > z21:
            r20 = True
            row2 = True
        elif z21 > z20:
            r21 = True
            row2 = True
    if c12 == c20:
        if z20 > z12:
            r20 = True
            row2 = True
        elif z12 > z20:
            r12 = True
            row1 = True
    if c19 == c20:
        if z20 > z19:
            r20 = True
            row2 = True
        elif z19 > z20:
            r19 = True
            row2 = True
def dae_20(d):
    global c20
    global z20
    z20 -= 1
    if z20:
        c20 = measure(d)
        ur_20()
    else:
        c20 = -30
def dcur_20():
    global c20
    global z20
    oc = c20
    z20 -= 1
    if z20:
        c20 = measure()
    else:
        c20 = -30
    return oc
def dcur_ur_20():
    global c20
    global z20
    z20 -= 1
    if z20:
        c20 = measure()
        ur_20()
    else:
        c20 = -30
def inc_ur_20(col):
    global c20
    global z20
    z20 += 1
    c20 = col
    ur_20()
def gz_20():
    return z20
def exr_20(rt):
    global r20
    r20 = False
    if c28 == c20:
        if z28 < z20:
            rt()
            push(North)
            dcur_20()
            dae_28(North)
            return True
    if c21 == c20:
        if z21 < z20:
            rt()
            push(East)
            dcur_20()
            dae_21(East)
            return True
    if c12 == c20:
        if z12 < z20:
            rt()
            push(South)
            dcur_20()
            dae_12(South)
            return True
    if c19 == c20:
        if z19 < z20:
            rt()
            push(West)
            dcur_20()
            dae_19(West)
            return True
    return False
def ur_21():
    global r21
    global r29
    global r22
    global r13
    global r20
    global row1
    global row2
    global row3
    if c29 == c21:
        if z21 > z29:
            r21 = True
            row2 = True
        elif z29 > z21:
            r29 = True
            row3 = True
    if c22 == c21:
        if z21 > z22:
            r21 = True
            row2 = True
        elif z22 > z21:
            r22 = True
            row2 = True
    if c13 == c21:
        if z21 > z13:
            r21 = True
            row2 = True
        elif z13 > z21:
            r13 = True
            row1 = True
    if c20 == c21:
        if z21 > z20:
            r21 = True
            row2 = True
        elif z20 > z21:
            r20 = True
            row2 = True
def dae_21(d):
    global c21
    global z21
    z21 -= 1
    if z21:
        c21 = measure(d)
        ur_21()
    else:
        c21 = -31
def dcur_21():
    global c21
    global z21
    oc = c21
    z21 -= 1
    if z21:
        c21 = measure()
    else:
        c21 = -31
    return oc
def dcur_ur_21():
    global c21
    global z21
    z21 -= 1
    if z21:
        c21 = measure()
        ur_21()
    else:
        c21 = -31
def inc_ur_21(col):
    global c21
    global z21
    z21 += 1
    c21 = col
    ur_21()
def gz_21():
    return z21
def exr_21(rt):
    global r21
    r21 = False
    if c29 == c21:
        if z29 < z21:
            rt()
            push(North)
            dcur_21()
            dae_29(North)
            return True
    if c22 == c21:
        if z22 < z21:
            rt()
            push(East)
            dcur_21()
            dae_22(East)
            return True
    if c13 == c21:
        if z13 < z21:
            rt()
            push(South)
            dcur_21()
            dae_13(South)
            return True
    if c20 == c21:
        if z20 < z21:
            rt()
            push(West)
            dcur_21()
            dae_20(West)
            return True
    return False
def ur_22():
    global r22
    global r30
    global r23
    global r14
    global r21
    global row1
    global row2
    global row3
    if c30 == c22:
        if z22 > z30:
            r22 = True
            row2 = True
        elif z30 > z22:
            r30 = True
            row3 = True
    if c23 == c22:
        if z22 > z23:
            r22 = True
            row2 = True
        elif z23 > z22:
            r23 = True
            row2 = True
    if c14 == c22:
        if z22 > z14:
            r22 = True
            row2 = True
        elif z14 > z22:
            r14 = True
            row1 = True
    if c21 == c22:
        if z22 > z21:
            r22 = True
            row2 = True
        elif z21 > z22:
            r21 = True
            row2 = True
def dae_22(d):
    global c22
    global z22
    z22 -= 1
    if z22:
        c22 = measure(d)
        ur_22()
    else:
        c22 = -32
def dcur_22():
    global c22
    global z22
    oc = c22
    z22 -= 1
    if z22:
        c22 = measure()
    else:
        c22 = -32
    return oc
def dcur_ur_22():
    global c22
    global z22
    z22 -= 1
    if z22:
        c22 = measure()
        ur_22()
    else:
        c22 = -32
def inc_ur_22(col):
    global c22
    global z22
    z22 += 1
    c22 = col
    ur_22()
def gz_22():
    return z22
def exr_22(rt):
    global r22
    r22 = False
    if c30 == c22:
        if z30 < z22:
            rt()
            push(North)
            dcur_22()
            dae_30(North)
            return True
    if c23 == c22:
        if z23 < z22:
            rt()
            push(East)
            dcur_22()
            dae_23(East)
            return True
    if c14 == c22:
        if z14 < z22:
            rt()
            push(South)
            dcur_22()
            dae_14(South)
            return True
    if c21 == c22:
        if z21 < z22:
            rt()
            push(West)
            dcur_22()
            dae_21(West)
            return True
    return False
def ur_23():
    global r23
    global r31
    global r16
    global r15
    global r22
    global row1
    global row2
    global row3
    if c31 == c23:
        if z23 > z31:
            r23 = True
            row2 = True
        elif z31 > z23:
            r31 = True
            row3 = True
    if c16 == c23:
        if z23 > z16:
            r23 = True
            row2 = True
        elif z16 > z23:
            r16 = True
            row2 = True
    if c15 == c23:
        if z23 > z15:
            r23 = True
            row2 = True
        elif z15 > z23:
            r15 = True
            row1 = True
    if c22 == c23:
        if z23 > z22:
            r23 = True
            row2 = True
        elif z22 > z23:
            r22 = True
            row2 = True
def dae_23(d):
    global c23
    global z23
    z23 -= 1
    if z23:
        c23 = measure(d)
        ur_23()
    else:
        c23 = -33
def dcur_23():
    global c23
    global z23
    oc = c23
    z23 -= 1
    if z23:
        c23 = measure()
    else:
        c23 = -33
    return oc
def dcur_ur_23():
    global c23
    global z23
    z23 -= 1
    if z23:
        c23 = measure()
        ur_23()
    else:
        c23 = -33
def inc_ur_23(col):
    global c23
    global z23
    z23 += 1
    c23 = col
    ur_23()
def gz_23():
    return z23
def exr_23(rt):
    global r23
    r23 = False
    if c31 == c23:
        if z31 < z23:
            rt()
            push(North)
            dcur_23()
            dae_31(North)
            return True
    if c16 == c23:
        if z16 < z23:
            rt()
            push(East)
            dcur_23()
            dae_16(East)
            return True
    if c15 == c23:
        if z15 < z23:
            rt()
            push(South)
            dcur_23()
            dae_15(South)
            return True
    if c22 == c23:
        if z22 < z23:
            rt()
            push(West)
            dcur_23()
            dae_22(West)
            return True
    return False
def ur_24():
    global r24
    global r32
    global r25
    global r16
    global r31
    global row2
    global row3
    global row4
    if c32 == c24:
        if z24 > z32:
            r24 = True
            row3 = True
        elif z32 > z24:
            r32 = True
            row4 = True
    if c25 == c24:
        if z24 > z25:
            r24 = True
            row3 = True
        elif z25 > z24:
            r25 = True
            row3 = True
    if c16 == c24:
        if z24 > z16:
            r24 = True
            row3 = True
        elif z16 > z24:
            r16 = True
            row2 = True
    if c31 == c24:
        if z24 > z31:
            r24 = True
            row3 = True
        elif z31 > z24:
            r31 = True
            row3 = True
def dae_24(d):
    global c24
    global z24
    z24 -= 1
    if z24:
        c24 = measure(d)
        ur_24()
    else:
        c24 = -34
def dcur_24():
    global c24
    global z24
    oc = c24
    z24 -= 1
    if z24:
        c24 = measure()
    else:
        c24 = -34
    return oc
def dcur_ur_24():
    global c24
    global z24
    z24 -= 1
    if z24:
        c24 = measure()
        ur_24()
    else:
        c24 = -34
def inc_ur_24(col):
    global c24
    global z24
    z24 += 1
    c24 = col
    ur_24()
def gz_24():
    return z24
def exr_24(rt):
    global r24
    r24 = False
    if c32 == c24:
        if z32 < z24:
            rt()
            push(North)
            dcur_24()
            dae_32(North)
            return True
    if c25 == c24:
        if z25 < z24:
            rt()
            push(East)
            dcur_24()
            dae_25(East)
            return True
    if c16 == c24:
        if z16 < z24:
            rt()
            push(South)
            dcur_24()
            dae_16(South)
            return True
    if c31 == c24:
        if z31 < z24:
            rt()
            push(West)
            dcur_24()
            dae_31(West)
            return True
    return False
def ur_25():
    global r25
    global r33
    global r26
    global r17
    global r24
    global row2
    global row3
    global row4
    if c33 == c25:
        if z25 > z33:
            r25 = True
            row3 = True
        elif z33 > z25:
            r33 = True
            row4 = True
    if c26 == c25:
        if z25 > z26:
            r25 = True
            row3 = True
        elif z26 > z25:
            r26 = True
            row3 = True
    if c17 == c25:
        if z25 > z17:
            r25 = True
            row3 = True
        elif z17 > z25:
            r17 = True
            row2 = True
    if c24 == c25:
        if z25 > z24:
            r25 = True
            row3 = True
        elif z24 > z25:
            r24 = True
            row3 = True
def dae_25(d):
    global c25
    global z25
    z25 -= 1
    if z25:
        c25 = measure(d)
        ur_25()
    else:
        c25 = -35
def dcur_25():
    global c25
    global z25
    oc = c25
    z25 -= 1
    if z25:
        c25 = measure()
    else:
        c25 = -35
    return oc
def dcur_ur_25():
    global c25
    global z25
    z25 -= 1
    if z25:
        c25 = measure()
        ur_25()
    else:
        c25 = -35
def inc_ur_25(col):
    global c25
    global z25
    z25 += 1
    c25 = col
    ur_25()
def gz_25():
    return z25
def exr_25(rt):
    global r25
    r25 = False
    if c33 == c25:
        if z33 < z25:
            rt()
            push(North)
            dcur_25()
            dae_33(North)
            return True
    if c26 == c25:
        if z26 < z25:
            rt()
            push(East)
            dcur_25()
            dae_26(East)
            return True
    if c17 == c25:
        if z17 < z25:
            rt()
            push(South)
            dcur_25()
            dae_17(South)
            return True
    if c24 == c25:
        if z24 < z25:
            rt()
            push(West)
            dcur_25()
            dae_24(West)
            return True
    return False
def ur_26():
    global r26
    global r34
    global r27
    global r18
    global r25
    global row2
    global row3
    global row4
    if c34 == c26:
        if z26 > z34:
            r26 = True
            row3 = True
        elif z34 > z26:
            r34 = True
            row4 = True
    if c27 == c26:
        if z26 > z27:
            r26 = True
            row3 = True
        elif z27 > z26:
            r27 = True
            row3 = True
    if c18 == c26:
        if z26 > z18:
            r26 = True
            row3 = True
        elif z18 > z26:
            r18 = True
            row2 = True
    if c25 == c26:
        if z26 > z25:
            r26 = True
            row3 = True
        elif z25 > z26:
            r25 = True
            row3 = True
def dae_26(d):
    global c26
    global z26
    z26 -= 1
    if z26:
        c26 = measure(d)
        ur_26()
    else:
        c26 = -36
def dcur_26():
    global c26
    global z26
    oc = c26
    z26 -= 1
    if z26:
        c26 = measure()
    else:
        c26 = -36
    return oc
def dcur_ur_26():
    global c26
    global z26
    z26 -= 1
    if z26:
        c26 = measure()
        ur_26()
    else:
        c26 = -36
def inc_ur_26(col):
    global c26
    global z26
    z26 += 1
    c26 = col
    ur_26()
def gz_26():
    return z26
def exr_26(rt):
    global r26
    r26 = False
    if c34 == c26:
        if z34 < z26:
            rt()
            push(North)
            dcur_26()
            dae_34(North)
            return True
    if c27 == c26:
        if z27 < z26:
            rt()
            push(East)
            dcur_26()
            dae_27(East)
            return True
    if c18 == c26:
        if z18 < z26:
            rt()
            push(South)
            dcur_26()
            dae_18(South)
            return True
    if c25 == c26:
        if z25 < z26:
            rt()
            push(West)
            dcur_26()
            dae_25(West)
            return True
    return False
def ur_27():
    global r27
    global r35
    global r28
    global r19
    global r26
    global row2
    global row3
    global row4
    if c35 == c27:
        if z27 > z35:
            r27 = True
            row3 = True
        elif z35 > z27:
            r35 = True
            row4 = True
    if c28 == c27:
        if z27 > z28:
            r27 = True
            row3 = True
        elif z28 > z27:
            r28 = True
            row3 = True
    if c19 == c27:
        if z27 > z19:
            r27 = True
            row3 = True
        elif z19 > z27:
            r19 = True
            row2 = True
    if c26 == c27:
        if z27 > z26:
            r27 = True
            row3 = True
        elif z26 > z27:
            r26 = True
            row3 = True
def dae_27(d):
    global c27
    global z27
    z27 -= 1
    if z27:
        c27 = measure(d)
        ur_27()
    else:
        c27 = -37
def dcur_27():
    global c27
    global z27
    oc = c27
    z27 -= 1
    if z27:
        c27 = measure()
    else:
        c27 = -37
    return oc
def dcur_ur_27():
    global c27
    global z27
    z27 -= 1
    if z27:
        c27 = measure()
        ur_27()
    else:
        c27 = -37
def inc_ur_27(col):
    global c27
    global z27
    z27 += 1
    c27 = col
    ur_27()
def gz_27():
    return z27
def exr_27(rt):
    global r27
    r27 = False
    if c35 == c27:
        if z35 < z27:
            rt()
            push(North)
            dcur_27()
            dae_35(North)
            return True
    if c28 == c27:
        if z28 < z27:
            rt()
            push(East)
            dcur_27()
            dae_28(East)
            return True
    if c19 == c27:
        if z19 < z27:
            rt()
            push(South)
            dcur_27()
            dae_19(South)
            return True
    if c26 == c27:
        if z26 < z27:
            rt()
            push(West)
            dcur_27()
            dae_26(West)
            return True
    return False
def ur_28():
    global r28
    global r36
    global r29
    global r20
    global r27
    global row2
    global row3
    global row4
    if c36 == c28:
        if z28 > z36:
            r28 = True
            row3 = True
        elif z36 > z28:
            r36 = True
            row4 = True
    if c29 == c28:
        if z28 > z29:
            r28 = True
            row3 = True
        elif z29 > z28:
            r29 = True
            row3 = True
    if c20 == c28:
        if z28 > z20:
            r28 = True
            row3 = True
        elif z20 > z28:
            r20 = True
            row2 = True
    if c27 == c28:
        if z28 > z27:
            r28 = True
            row3 = True
        elif z27 > z28:
            r27 = True
            row3 = True
def dae_28(d):
    global c28
    global z28
    z28 -= 1
    if z28:
        c28 = measure(d)
        ur_28()
    else:
        c28 = -38
def dcur_28():
    global c28
    global z28
    oc = c28
    z28 -= 1
    if z28:
        c28 = measure()
    else:
        c28 = -38
    return oc
def dcur_ur_28():
    global c28
    global z28
    z28 -= 1
    if z28:
        c28 = measure()
        ur_28()
    else:
        c28 = -38
def inc_ur_28(col):
    global c28
    global z28
    z28 += 1
    c28 = col
    ur_28()
def gz_28():
    return z28
def exr_28(rt):
    global r28
    r28 = False
    if c36 == c28:
        if z36 < z28:
            rt()
            push(North)
            dcur_28()
            dae_36(North)
            return True
    if c29 == c28:
        if z29 < z28:
            rt()
            push(East)
            dcur_28()
            dae_29(East)
            return True
    if c20 == c28:
        if z20 < z28:
            rt()
            push(South)
            dcur_28()
            dae_20(South)
            return True
    if c27 == c28:
        if z27 < z28:
            rt()
            push(West)
            dcur_28()
            dae_27(West)
            return True
    return False
def ur_29():
    global r29
    global r37
    global r30
    global r21
    global r28
    global row2
    global row3
    global row4
    if c37 == c29:
        if z29 > z37:
            r29 = True
            row3 = True
        elif z37 > z29:
            r37 = True
            row4 = True
    if c30 == c29:
        if z29 > z30:
            r29 = True
            row3 = True
        elif z30 > z29:
            r30 = True
            row3 = True
    if c21 == c29:
        if z29 > z21:
            r29 = True
            row3 = True
        elif z21 > z29:
            r21 = True
            row2 = True
    if c28 == c29:
        if z29 > z28:
            r29 = True
            row3 = True
        elif z28 > z29:
            r28 = True
            row3 = True
def dae_29(d):
    global c29
    global z29
    z29 -= 1
    if z29:
        c29 = measure(d)
        ur_29()
    else:
        c29 = -39
def dcur_29():
    global c29
    global z29
    oc = c29
    z29 -= 1
    if z29:
        c29 = measure()
    else:
        c29 = -39
    return oc
def dcur_ur_29():
    global c29
    global z29
    z29 -= 1
    if z29:
        c29 = measure()
        ur_29()
    else:
        c29 = -39
def inc_ur_29(col):
    global c29
    global z29
    z29 += 1
    c29 = col
    ur_29()
def gz_29():
    return z29
def exr_29(rt):
    global r29
    r29 = False
    if c37 == c29:
        if z37 < z29:
            rt()
            push(North)
            dcur_29()
            dae_37(North)
            return True
    if c30 == c29:
        if z30 < z29:
            rt()
            push(East)
            dcur_29()
            dae_30(East)
            return True
    if c21 == c29:
        if z21 < z29:
            rt()
            push(South)
            dcur_29()
            dae_21(South)
            return True
    if c28 == c29:
        if z28 < z29:
            rt()
            push(West)
            dcur_29()
            dae_28(West)
            return True
    return False
def ur_30():
    global r30
    global r38
    global r31
    global r22
    global r29
    global row2
    global row3
    global row4
    if c38 == c30:
        if z30 > z38:
            r30 = True
            row3 = True
        elif z38 > z30:
            r38 = True
            row4 = True
    if c31 == c30:
        if z30 > z31:
            r30 = True
            row3 = True
        elif z31 > z30:
            r31 = True
            row3 = True
    if c22 == c30:
        if z30 > z22:
            r30 = True
            row3 = True
        elif z22 > z30:
            r22 = True
            row2 = True
    if c29 == c30:
        if z30 > z29:
            r30 = True
            row3 = True
        elif z29 > z30:
            r29 = True
            row3 = True
def dae_30(d):
    global c30
    global z30
    z30 -= 1
    if z30:
        c30 = measure(d)
        ur_30()
    else:
        c30 = -40
def dcur_30():
    global c30
    global z30
    oc = c30
    z30 -= 1
    if z30:
        c30 = measure()
    else:
        c30 = -40
    return oc
def dcur_ur_30():
    global c30
    global z30
    z30 -= 1
    if z30:
        c30 = measure()
        ur_30()
    else:
        c30 = -40
def inc_ur_30(col):
    global c30
    global z30
    z30 += 1
    c30 = col
    ur_30()
def gz_30():
    return z30
def exr_30(rt):
    global r30
    r30 = False
    if c38 == c30:
        if z38 < z30:
            rt()
            push(North)
            dcur_30()
            dae_38(North)
            return True
    if c31 == c30:
        if z31 < z30:
            rt()
            push(East)
            dcur_30()
            dae_31(East)
            return True
    if c22 == c30:
        if z22 < z30:
            rt()
            push(South)
            dcur_30()
            dae_22(South)
            return True
    if c29 == c30:
        if z29 < z30:
            rt()
            push(West)
            dcur_30()
            dae_29(West)
            return True
    return False
def ur_31():
    global r31
    global r39
    global r24
    global r23
    global r30
    global row2
    global row3
    global row4
    if c39 == c31:
        if z31 > z39:
            r31 = True
            row3 = True
        elif z39 > z31:
            r39 = True
            row4 = True
    if c24 == c31:
        if z31 > z24:
            r31 = True
            row3 = True
        elif z24 > z31:
            r24 = True
            row3 = True
    if c23 == c31:
        if z31 > z23:
            r31 = True
            row3 = True
        elif z23 > z31:
            r23 = True
            row2 = True
    if c30 == c31:
        if z31 > z30:
            r31 = True
            row3 = True
        elif z30 > z31:
            r30 = True
            row3 = True
def dae_31(d):
    global c31
    global z31
    z31 -= 1
    if z31:
        c31 = measure(d)
        ur_31()
    else:
        c31 = -41
def dcur_31():
    global c31
    global z31
    oc = c31
    z31 -= 1
    if z31:
        c31 = measure()
    else:
        c31 = -41
    return oc
def dcur_ur_31():
    global c31
    global z31
    z31 -= 1
    if z31:
        c31 = measure()
        ur_31()
    else:
        c31 = -41
def inc_ur_31(col):
    global c31
    global z31
    z31 += 1
    c31 = col
    ur_31()
def gz_31():
    return z31
def exr_31(rt):
    global r31
    r31 = False
    if c39 == c31:
        if z39 < z31:
            rt()
            push(North)
            dcur_31()
            dae_39(North)
            return True
    if c24 == c31:
        if z24 < z31:
            rt()
            push(East)
            dcur_31()
            dae_24(East)
            return True
    if c23 == c31:
        if z23 < z31:
            rt()
            push(South)
            dcur_31()
            dae_23(South)
            return True
    if c30 == c31:
        if z30 < z31:
            rt()
            push(West)
            dcur_31()
            dae_30(West)
            return True
    return False
def ur_32():
    global r32
    global r40
    global r33
    global r24
    global r39
    global row3
    global row4
    global row5
    if c40 == c32:
        if z32 > z40:
            r32 = True
            row4 = True
        elif z40 > z32:
            r40 = True
            row5 = True
    if c33 == c32:
        if z32 > z33:
            r32 = True
            row4 = True
        elif z33 > z32:
            r33 = True
            row4 = True
    if c24 == c32:
        if z32 > z24:
            r32 = True
            row4 = True
        elif z24 > z32:
            r24 = True
            row3 = True
    if c39 == c32:
        if z32 > z39:
            r32 = True
            row4 = True
        elif z39 > z32:
            r39 = True
            row4 = True
def dae_32(d):
    global c32
    global z32
    z32 -= 1
    if z32:
        c32 = measure(d)
        ur_32()
    else:
        c32 = -42
def dcur_32():
    global c32
    global z32
    oc = c32
    z32 -= 1
    if z32:
        c32 = measure()
    else:
        c32 = -42
    return oc
def dcur_ur_32():
    global c32
    global z32
    z32 -= 1
    if z32:
        c32 = measure()
        ur_32()
    else:
        c32 = -42
def inc_ur_32(col):
    global c32
    global z32
    z32 += 1
    c32 = col
    ur_32()
def gz_32():
    return z32
def exr_32(rt):
    global r32
    r32 = False
    if c40 == c32:
        if z40 < z32:
            rt()
            push(North)
            dcur_32()
            dae_40(North)
            return True
    if c33 == c32:
        if z33 < z32:
            rt()
            push(East)
            dcur_32()
            dae_33(East)
            return True
    if c24 == c32:
        if z24 < z32:
            rt()
            push(South)
            dcur_32()
            dae_24(South)
            return True
    if c39 == c32:
        if z39 < z32:
            rt()
            push(West)
            dcur_32()
            dae_39(West)
            return True
    return False
def ur_33():
    global r33
    global r41
    global r34
    global r25
    global r32
    global row3
    global row4
    global row5
    if c41 == c33:
        if z33 > z41:
            r33 = True
            row4 = True
        elif z41 > z33:
            r41 = True
            row5 = True
    if c34 == c33:
        if z33 > z34:
            r33 = True
            row4 = True
        elif z34 > z33:
            r34 = True
            row4 = True
    if c25 == c33:
        if z33 > z25:
            r33 = True
            row4 = True
        elif z25 > z33:
            r25 = True
            row3 = True
    if c32 == c33:
        if z33 > z32:
            r33 = True
            row4 = True
        elif z32 > z33:
            r32 = True
            row4 = True
def dae_33(d):
    global c33
    global z33
    z33 -= 1
    if z33:
        c33 = measure(d)
        ur_33()
    else:
        c33 = -43
def dcur_33():
    global c33
    global z33
    oc = c33
    z33 -= 1
    if z33:
        c33 = measure()
    else:
        c33 = -43
    return oc
def dcur_ur_33():
    global c33
    global z33
    z33 -= 1
    if z33:
        c33 = measure()
        ur_33()
    else:
        c33 = -43
def inc_ur_33(col):
    global c33
    global z33
    z33 += 1
    c33 = col
    ur_33()
def gz_33():
    return z33
def exr_33(rt):
    global r33
    r33 = False
    if c41 == c33:
        if z41 < z33:
            rt()
            push(North)
            dcur_33()
            dae_41(North)
            return True
    if c34 == c33:
        if z34 < z33:
            rt()
            push(East)
            dcur_33()
            dae_34(East)
            return True
    if c25 == c33:
        if z25 < z33:
            rt()
            push(South)
            dcur_33()
            dae_25(South)
            return True
    if c32 == c33:
        if z32 < z33:
            rt()
            push(West)
            dcur_33()
            dae_32(West)
            return True
    return False
def ur_34():
    global r34
    global r42
    global r35
    global r26
    global r33
    global row3
    global row4
    global row5
    if c42 == c34:
        if z34 > z42:
            r34 = True
            row4 = True
        elif z42 > z34:
            r42 = True
            row5 = True
    if c35 == c34:
        if z34 > z35:
            r34 = True
            row4 = True
        elif z35 > z34:
            r35 = True
            row4 = True
    if c26 == c34:
        if z34 > z26:
            r34 = True
            row4 = True
        elif z26 > z34:
            r26 = True
            row3 = True
    if c33 == c34:
        if z34 > z33:
            r34 = True
            row4 = True
        elif z33 > z34:
            r33 = True
            row4 = True
def dae_34(d):
    global c34
    global z34
    z34 -= 1
    if z34:
        c34 = measure(d)
        ur_34()
    else:
        c34 = -44
def dcur_34():
    global c34
    global z34
    oc = c34
    z34 -= 1
    if z34:
        c34 = measure()
    else:
        c34 = -44
    return oc
def dcur_ur_34():
    global c34
    global z34
    z34 -= 1
    if z34:
        c34 = measure()
        ur_34()
    else:
        c34 = -44
def inc_ur_34(col):
    global c34
    global z34
    z34 += 1
    c34 = col
    ur_34()
def gz_34():
    return z34
def exr_34(rt):
    global r34
    r34 = False
    if c42 == c34:
        if z42 < z34:
            rt()
            push(North)
            dcur_34()
            dae_42(North)
            return True
    if c35 == c34:
        if z35 < z34:
            rt()
            push(East)
            dcur_34()
            dae_35(East)
            return True
    if c26 == c34:
        if z26 < z34:
            rt()
            push(South)
            dcur_34()
            dae_26(South)
            return True
    if c33 == c34:
        if z33 < z34:
            rt()
            push(West)
            dcur_34()
            dae_33(West)
            return True
    return False
def ur_35():
    global r35
    global r43
    global r36
    global r27
    global r34
    global row3
    global row4
    global row5
    if c43 == c35:
        if z35 > z43:
            r35 = True
            row4 = True
        elif z43 > z35:
            r43 = True
            row5 = True
    if c36 == c35:
        if z35 > z36:
            r35 = True
            row4 = True
        elif z36 > z35:
            r36 = True
            row4 = True
    if c27 == c35:
        if z35 > z27:
            r35 = True
            row4 = True
        elif z27 > z35:
            r27 = True
            row3 = True
    if c34 == c35:
        if z35 > z34:
            r35 = True
            row4 = True
        elif z34 > z35:
            r34 = True
            row4 = True
def dae_35(d):
    global c35
    global z35
    z35 -= 1
    if z35:
        c35 = measure(d)
        ur_35()
    else:
        c35 = -45
def dcur_35():
    global c35
    global z35
    oc = c35
    z35 -= 1
    if z35:
        c35 = measure()
    else:
        c35 = -45
    return oc
def dcur_ur_35():
    global c35
    global z35
    z35 -= 1
    if z35:
        c35 = measure()
        ur_35()
    else:
        c35 = -45
def inc_ur_35(col):
    global c35
    global z35
    z35 += 1
    c35 = col
    ur_35()
def gz_35():
    return z35
def exr_35(rt):
    global r35
    r35 = False
    if c43 == c35:
        if z43 < z35:
            rt()
            push(North)
            dcur_35()
            dae_43(North)
            return True
    if c36 == c35:
        if z36 < z35:
            rt()
            push(East)
            dcur_35()
            dae_36(East)
            return True
    if c27 == c35:
        if z27 < z35:
            rt()
            push(South)
            dcur_35()
            dae_27(South)
            return True
    if c34 == c35:
        if z34 < z35:
            rt()
            push(West)
            dcur_35()
            dae_34(West)
            return True
    return False
def ur_36():
    global r36
    global r44
    global r37
    global r28
    global r35
    global row3
    global row4
    global row5
    if c44 == c36:
        if z36 > z44:
            r36 = True
            row4 = True
        elif z44 > z36:
            r44 = True
            row5 = True
    if c37 == c36:
        if z36 > z37:
            r36 = True
            row4 = True
        elif z37 > z36:
            r37 = True
            row4 = True
    if c28 == c36:
        if z36 > z28:
            r36 = True
            row4 = True
        elif z28 > z36:
            r28 = True
            row3 = True
    if c35 == c36:
        if z36 > z35:
            r36 = True
            row4 = True
        elif z35 > z36:
            r35 = True
            row4 = True
def dae_36(d):
    global c36
    global z36
    z36 -= 1
    if z36:
        c36 = measure(d)
        ur_36()
    else:
        c36 = -46
def dcur_36():
    global c36
    global z36
    oc = c36
    z36 -= 1
    if z36:
        c36 = measure()
    else:
        c36 = -46
    return oc
def dcur_ur_36():
    global c36
    global z36
    z36 -= 1
    if z36:
        c36 = measure()
        ur_36()
    else:
        c36 = -46
def inc_ur_36(col):
    global c36
    global z36
    z36 += 1
    c36 = col
    ur_36()
def gz_36():
    return z36
def exr_36(rt):
    global r36
    r36 = False
    if c44 == c36:
        if z44 < z36:
            rt()
            push(North)
            dcur_36()
            dae_44(North)
            return True
    if c37 == c36:
        if z37 < z36:
            rt()
            push(East)
            dcur_36()
            dae_37(East)
            return True
    if c28 == c36:
        if z28 < z36:
            rt()
            push(South)
            dcur_36()
            dae_28(South)
            return True
    if c35 == c36:
        if z35 < z36:
            rt()
            push(West)
            dcur_36()
            dae_35(West)
            return True
    return False
def ur_37():
    global r37
    global r45
    global r38
    global r29
    global r36
    global row3
    global row4
    global row5
    if c45 == c37:
        if z37 > z45:
            r37 = True
            row4 = True
        elif z45 > z37:
            r45 = True
            row5 = True
    if c38 == c37:
        if z37 > z38:
            r37 = True
            row4 = True
        elif z38 > z37:
            r38 = True
            row4 = True
    if c29 == c37:
        if z37 > z29:
            r37 = True
            row4 = True
        elif z29 > z37:
            r29 = True
            row3 = True
    if c36 == c37:
        if z37 > z36:
            r37 = True
            row4 = True
        elif z36 > z37:
            r36 = True
            row4 = True
def dae_37(d):
    global c37
    global z37
    z37 -= 1
    if z37:
        c37 = measure(d)
        ur_37()
    else:
        c37 = -47
def dcur_37():
    global c37
    global z37
    oc = c37
    z37 -= 1
    if z37:
        c37 = measure()
    else:
        c37 = -47
    return oc
def dcur_ur_37():
    global c37
    global z37
    z37 -= 1
    if z37:
        c37 = measure()
        ur_37()
    else:
        c37 = -47
def inc_ur_37(col):
    global c37
    global z37
    z37 += 1
    c37 = col
    ur_37()
def gz_37():
    return z37
def exr_37(rt):
    global r37
    r37 = False
    if c45 == c37:
        if z45 < z37:
            rt()
            push(North)
            dcur_37()
            dae_45(North)
            return True
    if c38 == c37:
        if z38 < z37:
            rt()
            push(East)
            dcur_37()
            dae_38(East)
            return True
    if c29 == c37:
        if z29 < z37:
            rt()
            push(South)
            dcur_37()
            dae_29(South)
            return True
    if c36 == c37:
        if z36 < z37:
            rt()
            push(West)
            dcur_37()
            dae_36(West)
            return True
    return False
def ur_38():
    global r38
    global r46
    global r39
    global r30
    global r37
    global row3
    global row4
    global row5
    if c46 == c38:
        if z38 > z46:
            r38 = True
            row4 = True
        elif z46 > z38:
            r46 = True
            row5 = True
    if c39 == c38:
        if z38 > z39:
            r38 = True
            row4 = True
        elif z39 > z38:
            r39 = True
            row4 = True
    if c30 == c38:
        if z38 > z30:
            r38 = True
            row4 = True
        elif z30 > z38:
            r30 = True
            row3 = True
    if c37 == c38:
        if z38 > z37:
            r38 = True
            row4 = True
        elif z37 > z38:
            r37 = True
            row4 = True
def dae_38(d):
    global c38
    global z38
    z38 -= 1
    if z38:
        c38 = measure(d)
        ur_38()
    else:
        c38 = -48
def dcur_38():
    global c38
    global z38
    oc = c38
    z38 -= 1
    if z38:
        c38 = measure()
    else:
        c38 = -48
    return oc
def dcur_ur_38():
    global c38
    global z38
    z38 -= 1
    if z38:
        c38 = measure()
        ur_38()
    else:
        c38 = -48
def inc_ur_38(col):
    global c38
    global z38
    z38 += 1
    c38 = col
    ur_38()
def gz_38():
    return z38
def exr_38(rt):
    global r38
    r38 = False
    if c46 == c38:
        if z46 < z38:
            rt()
            push(North)
            dcur_38()
            dae_46(North)
            return True
    if c39 == c38:
        if z39 < z38:
            rt()
            push(East)
            dcur_38()
            dae_39(East)
            return True
    if c30 == c38:
        if z30 < z38:
            rt()
            push(South)
            dcur_38()
            dae_30(South)
            return True
    if c37 == c38:
        if z37 < z38:
            rt()
            push(West)
            dcur_38()
            dae_37(West)
            return True
    return False
def ur_39():
    global r39
    global r47
    global r32
    global r31
    global r38
    global row3
    global row4
    global row5
    if c47 == c39:
        if z39 > z47:
            r39 = True
            row4 = True
        elif z47 > z39:
            r47 = True
            row5 = True
    if c32 == c39:
        if z39 > z32:
            r39 = True
            row4 = True
        elif z32 > z39:
            r32 = True
            row4 = True
    if c31 == c39:
        if z39 > z31:
            r39 = True
            row4 = True
        elif z31 > z39:
            r31 = True
            row3 = True
    if c38 == c39:
        if z39 > z38:
            r39 = True
            row4 = True
        elif z38 > z39:
            r38 = True
            row4 = True
def dae_39(d):
    global c39
    global z39
    z39 -= 1
    if z39:
        c39 = measure(d)
        ur_39()
    else:
        c39 = -49
def dcur_39():
    global c39
    global z39
    oc = c39
    z39 -= 1
    if z39:
        c39 = measure()
    else:
        c39 = -49
    return oc
def dcur_ur_39():
    global c39
    global z39
    z39 -= 1
    if z39:
        c39 = measure()
        ur_39()
    else:
        c39 = -49
def inc_ur_39(col):
    global c39
    global z39
    z39 += 1
    c39 = col
    ur_39()
def gz_39():
    return z39
def exr_39(rt):
    global r39
    r39 = False
    if c47 == c39:
        if z47 < z39:
            rt()
            push(North)
            dcur_39()
            dae_47(North)
            return True
    if c32 == c39:
        if z32 < z39:
            rt()
            push(East)
            dcur_39()
            dae_32(East)
            return True
    if c31 == c39:
        if z31 < z39:
            rt()
            push(South)
            dcur_39()
            dae_31(South)
            return True
    if c38 == c39:
        if z38 < z39:
            rt()
            push(West)
            dcur_39()
            dae_38(West)
            return True
    return False
def ur_40():
    global r40
    global r48
    global r41
    global r32
    global r47
    global row4
    global row5
    global row6
    if c48 == c40:
        if z40 > z48:
            r40 = True
            row5 = True
        elif z48 > z40:
            r48 = True
            row6 = True
    if c41 == c40:
        if z40 > z41:
            r40 = True
            row5 = True
        elif z41 > z40:
            r41 = True
            row5 = True
    if c32 == c40:
        if z40 > z32:
            r40 = True
            row5 = True
        elif z32 > z40:
            r32 = True
            row4 = True
    if c47 == c40:
        if z40 > z47:
            r40 = True
            row5 = True
        elif z47 > z40:
            r47 = True
            row5 = True
def dae_40(d):
    global c40
    global z40
    z40 -= 1
    if z40:
        c40 = measure(d)
        ur_40()
    else:
        c40 = -50
def dcur_40():
    global c40
    global z40
    oc = c40
    z40 -= 1
    if z40:
        c40 = measure()
    else:
        c40 = -50
    return oc
def dcur_ur_40():
    global c40
    global z40
    z40 -= 1
    if z40:
        c40 = measure()
        ur_40()
    else:
        c40 = -50
def inc_ur_40(col):
    global c40
    global z40
    z40 += 1
    c40 = col
    ur_40()
def gz_40():
    return z40
def exr_40(rt):
    global r40
    r40 = False
    if c48 == c40:
        if z48 < z40:
            rt()
            push(North)
            dcur_40()
            dae_48(North)
            return True
    if c41 == c40:
        if z41 < z40:
            rt()
            push(East)
            dcur_40()
            dae_41(East)
            return True
    if c32 == c40:
        if z32 < z40:
            rt()
            push(South)
            dcur_40()
            dae_32(South)
            return True
    if c47 == c40:
        if z47 < z40:
            rt()
            push(West)
            dcur_40()
            dae_47(West)
            return True
    return False
def ur_41():
    global r41
    global r49
    global r42
    global r33
    global r40
    global row4
    global row5
    global row6
    if c49 == c41:
        if z41 > z49:
            r41 = True
            row5 = True
        elif z49 > z41:
            r49 = True
            row6 = True
    if c42 == c41:
        if z41 > z42:
            r41 = True
            row5 = True
        elif z42 > z41:
            r42 = True
            row5 = True
    if c33 == c41:
        if z41 > z33:
            r41 = True
            row5 = True
        elif z33 > z41:
            r33 = True
            row4 = True
    if c40 == c41:
        if z41 > z40:
            r41 = True
            row5 = True
        elif z40 > z41:
            r40 = True
            row5 = True
def dae_41(d):
    global c41
    global z41
    z41 -= 1
    if z41:
        c41 = measure(d)
        ur_41()
    else:
        c41 = -51
def dcur_41():
    global c41
    global z41
    oc = c41
    z41 -= 1
    if z41:
        c41 = measure()
    else:
        c41 = -51
    return oc
def dcur_ur_41():
    global c41
    global z41
    z41 -= 1
    if z41:
        c41 = measure()
        ur_41()
    else:
        c41 = -51
def inc_ur_41(col):
    global c41
    global z41
    z41 += 1
    c41 = col
    ur_41()
def gz_41():
    return z41
def exr_41(rt):
    global r41
    r41 = False
    if c49 == c41:
        if z49 < z41:
            rt()
            push(North)
            dcur_41()
            dae_49(North)
            return True
    if c42 == c41:
        if z42 < z41:
            rt()
            push(East)
            dcur_41()
            dae_42(East)
            return True
    if c33 == c41:
        if z33 < z41:
            rt()
            push(South)
            dcur_41()
            dae_33(South)
            return True
    if c40 == c41:
        if z40 < z41:
            rt()
            push(West)
            dcur_41()
            dae_40(West)
            return True
    return False
def ur_42():
    global r42
    global r50
    global r43
    global r34
    global r41
    global row4
    global row5
    global row6
    if c50 == c42:
        if z42 > z50:
            r42 = True
            row5 = True
        elif z50 > z42:
            r50 = True
            row6 = True
    if c43 == c42:
        if z42 > z43:
            r42 = True
            row5 = True
        elif z43 > z42:
            r43 = True
            row5 = True
    if c34 == c42:
        if z42 > z34:
            r42 = True
            row5 = True
        elif z34 > z42:
            r34 = True
            row4 = True
    if c41 == c42:
        if z42 > z41:
            r42 = True
            row5 = True
        elif z41 > z42:
            r41 = True
            row5 = True
def dae_42(d):
    global c42
    global z42
    z42 -= 1
    if z42:
        c42 = measure(d)
        ur_42()
    else:
        c42 = -52
def dcur_42():
    global c42
    global z42
    oc = c42
    z42 -= 1
    if z42:
        c42 = measure()
    else:
        c42 = -52
    return oc
def dcur_ur_42():
    global c42
    global z42
    z42 -= 1
    if z42:
        c42 = measure()
        ur_42()
    else:
        c42 = -52
def inc_ur_42(col):
    global c42
    global z42
    z42 += 1
    c42 = col
    ur_42()
def gz_42():
    return z42
def exr_42(rt):
    global r42
    r42 = False
    if c50 == c42:
        if z50 < z42:
            rt()
            push(North)
            dcur_42()
            dae_50(North)
            return True
    if c43 == c42:
        if z43 < z42:
            rt()
            push(East)
            dcur_42()
            dae_43(East)
            return True
    if c34 == c42:
        if z34 < z42:
            rt()
            push(South)
            dcur_42()
            dae_34(South)
            return True
    if c41 == c42:
        if z41 < z42:
            rt()
            push(West)
            dcur_42()
            dae_41(West)
            return True
    return False
def ur_43():
    global r43
    global r51
    global r44
    global r35
    global r42
    global row4
    global row5
    global row6
    if c51 == c43:
        if z43 > z51:
            r43 = True
            row5 = True
        elif z51 > z43:
            r51 = True
            row6 = True
    if c44 == c43:
        if z43 > z44:
            r43 = True
            row5 = True
        elif z44 > z43:
            r44 = True
            row5 = True
    if c35 == c43:
        if z43 > z35:
            r43 = True
            row5 = True
        elif z35 > z43:
            r35 = True
            row4 = True
    if c42 == c43:
        if z43 > z42:
            r43 = True
            row5 = True
        elif z42 > z43:
            r42 = True
            row5 = True
def dae_43(d):
    global c43
    global z43
    z43 -= 1
    if z43:
        c43 = measure(d)
        ur_43()
    else:
        c43 = -53
def dcur_43():
    global c43
    global z43
    oc = c43
    z43 -= 1
    if z43:
        c43 = measure()
    else:
        c43 = -53
    return oc
def dcur_ur_43():
    global c43
    global z43
    z43 -= 1
    if z43:
        c43 = measure()
        ur_43()
    else:
        c43 = -53
def inc_ur_43(col):
    global c43
    global z43
    z43 += 1
    c43 = col
    ur_43()
def gz_43():
    return z43
def exr_43(rt):
    global r43
    r43 = False
    if c51 == c43:
        if z51 < z43:
            rt()
            push(North)
            dcur_43()
            dae_51(North)
            return True
    if c44 == c43:
        if z44 < z43:
            rt()
            push(East)
            dcur_43()
            dae_44(East)
            return True
    if c35 == c43:
        if z35 < z43:
            rt()
            push(South)
            dcur_43()
            dae_35(South)
            return True
    if c42 == c43:
        if z42 < z43:
            rt()
            push(West)
            dcur_43()
            dae_42(West)
            return True
    return False
def ur_44():
    global r44
    global r52
    global r45
    global r36
    global r43
    global row4
    global row5
    global row6
    if c52 == c44:
        if z44 > z52:
            r44 = True
            row5 = True
        elif z52 > z44:
            r52 = True
            row6 = True
    if c45 == c44:
        if z44 > z45:
            r44 = True
            row5 = True
        elif z45 > z44:
            r45 = True
            row5 = True
    if c36 == c44:
        if z44 > z36:
            r44 = True
            row5 = True
        elif z36 > z44:
            r36 = True
            row4 = True
    if c43 == c44:
        if z44 > z43:
            r44 = True
            row5 = True
        elif z43 > z44:
            r43 = True
            row5 = True
def dae_44(d):
    global c44
    global z44
    z44 -= 1
    if z44:
        c44 = measure(d)
        ur_44()
    else:
        c44 = -54
def dcur_44():
    global c44
    global z44
    oc = c44
    z44 -= 1
    if z44:
        c44 = measure()
    else:
        c44 = -54
    return oc
def dcur_ur_44():
    global c44
    global z44
    z44 -= 1
    if z44:
        c44 = measure()
        ur_44()
    else:
        c44 = -54
def inc_ur_44(col):
    global c44
    global z44
    z44 += 1
    c44 = col
    ur_44()
def gz_44():
    return z44
def exr_44(rt):
    global r44
    r44 = False
    if c52 == c44:
        if z52 < z44:
            rt()
            push(North)
            dcur_44()
            dae_52(North)
            return True
    if c45 == c44:
        if z45 < z44:
            rt()
            push(East)
            dcur_44()
            dae_45(East)
            return True
    if c36 == c44:
        if z36 < z44:
            rt()
            push(South)
            dcur_44()
            dae_36(South)
            return True
    if c43 == c44:
        if z43 < z44:
            rt()
            push(West)
            dcur_44()
            dae_43(West)
            return True
    return False
def ur_45():
    global r45
    global r53
    global r46
    global r37
    global r44
    global row4
    global row5
    global row6
    if c53 == c45:
        if z45 > z53:
            r45 = True
            row5 = True
        elif z53 > z45:
            r53 = True
            row6 = True
    if c46 == c45:
        if z45 > z46:
            r45 = True
            row5 = True
        elif z46 > z45:
            r46 = True
            row5 = True
    if c37 == c45:
        if z45 > z37:
            r45 = True
            row5 = True
        elif z37 > z45:
            r37 = True
            row4 = True
    if c44 == c45:
        if z45 > z44:
            r45 = True
            row5 = True
        elif z44 > z45:
            r44 = True
            row5 = True
def dae_45(d):
    global c45
    global z45
    z45 -= 1
    if z45:
        c45 = measure(d)
        ur_45()
    else:
        c45 = -55
def dcur_45():
    global c45
    global z45
    oc = c45
    z45 -= 1
    if z45:
        c45 = measure()
    else:
        c45 = -55
    return oc
def dcur_ur_45():
    global c45
    global z45
    z45 -= 1
    if z45:
        c45 = measure()
        ur_45()
    else:
        c45 = -55
def inc_ur_45(col):
    global c45
    global z45
    z45 += 1
    c45 = col
    ur_45()
def gz_45():
    return z45
def exr_45(rt):
    global r45
    r45 = False
    if c53 == c45:
        if z53 < z45:
            rt()
            push(North)
            dcur_45()
            dae_53(North)
            return True
    if c46 == c45:
        if z46 < z45:
            rt()
            push(East)
            dcur_45()
            dae_46(East)
            return True
    if c37 == c45:
        if z37 < z45:
            rt()
            push(South)
            dcur_45()
            dae_37(South)
            return True
    if c44 == c45:
        if z44 < z45:
            rt()
            push(West)
            dcur_45()
            dae_44(West)
            return True
    return False
def ur_46():
    global r46
    global r54
    global r47
    global r38
    global r45
    global row4
    global row5
    global row6
    if c54 == c46:
        if z46 > z54:
            r46 = True
            row5 = True
        elif z54 > z46:
            r54 = True
            row6 = True
    if c47 == c46:
        if z46 > z47:
            r46 = True
            row5 = True
        elif z47 > z46:
            r47 = True
            row5 = True
    if c38 == c46:
        if z46 > z38:
            r46 = True
            row5 = True
        elif z38 > z46:
            r38 = True
            row4 = True
    if c45 == c46:
        if z46 > z45:
            r46 = True
            row5 = True
        elif z45 > z46:
            r45 = True
            row5 = True
def dae_46(d):
    global c46
    global z46
    z46 -= 1
    if z46:
        c46 = measure(d)
        ur_46()
    else:
        c46 = -56
def dcur_46():
    global c46
    global z46
    oc = c46
    z46 -= 1
    if z46:
        c46 = measure()
    else:
        c46 = -56
    return oc
def dcur_ur_46():
    global c46
    global z46
    z46 -= 1
    if z46:
        c46 = measure()
        ur_46()
    else:
        c46 = -56
def inc_ur_46(col):
    global c46
    global z46
    z46 += 1
    c46 = col
    ur_46()
def gz_46():
    return z46
def exr_46(rt):
    global r46
    r46 = False
    if c54 == c46:
        if z54 < z46:
            rt()
            push(North)
            dcur_46()
            dae_54(North)
            return True
    if c47 == c46:
        if z47 < z46:
            rt()
            push(East)
            dcur_46()
            dae_47(East)
            return True
    if c38 == c46:
        if z38 < z46:
            rt()
            push(South)
            dcur_46()
            dae_38(South)
            return True
    if c45 == c46:
        if z45 < z46:
            rt()
            push(West)
            dcur_46()
            dae_45(West)
            return True
    return False
def ur_47():
    global r47
    global r55
    global r40
    global r39
    global r46
    global row4
    global row5
    global row6
    if c55 == c47:
        if z47 > z55:
            r47 = True
            row5 = True
        elif z55 > z47:
            r55 = True
            row6 = True
    if c40 == c47:
        if z47 > z40:
            r47 = True
            row5 = True
        elif z40 > z47:
            r40 = True
            row5 = True
    if c39 == c47:
        if z47 > z39:
            r47 = True
            row5 = True
        elif z39 > z47:
            r39 = True
            row4 = True
    if c46 == c47:
        if z47 > z46:
            r47 = True
            row5 = True
        elif z46 > z47:
            r46 = True
            row5 = True
def dae_47(d):
    global c47
    global z47
    z47 -= 1
    if z47:
        c47 = measure(d)
        ur_47()
    else:
        c47 = -57
def dcur_47():
    global c47
    global z47
    oc = c47
    z47 -= 1
    if z47:
        c47 = measure()
    else:
        c47 = -57
    return oc
def dcur_ur_47():
    global c47
    global z47
    z47 -= 1
    if z47:
        c47 = measure()
        ur_47()
    else:
        c47 = -57
def inc_ur_47(col):
    global c47
    global z47
    z47 += 1
    c47 = col
    ur_47()
def gz_47():
    return z47
def exr_47(rt):
    global r47
    r47 = False
    if c55 == c47:
        if z55 < z47:
            rt()
            push(North)
            dcur_47()
            dae_55(North)
            return True
    if c40 == c47:
        if z40 < z47:
            rt()
            push(East)
            dcur_47()
            dae_40(East)
            return True
    if c39 == c47:
        if z39 < z47:
            rt()
            push(South)
            dcur_47()
            dae_39(South)
            return True
    if c46 == c47:
        if z46 < z47:
            rt()
            push(West)
            dcur_47()
            dae_46(West)
            return True
    return False
def ur_48():
    global r48
    global r56
    global r49
    global r40
    global r55
    global row5
    global row6
    global row7
    if c56 == c48:
        if z48 > z56:
            r48 = True
            row6 = True
        elif z56 > z48:
            r56 = True
            row7 = True
    if c49 == c48:
        if z48 > z49:
            r48 = True
            row6 = True
        elif z49 > z48:
            r49 = True
            row6 = True
    if c40 == c48:
        if z48 > z40:
            r48 = True
            row6 = True
        elif z40 > z48:
            r40 = True
            row5 = True
    if c55 == c48:
        if z48 > z55:
            r48 = True
            row6 = True
        elif z55 > z48:
            r55 = True
            row6 = True
def dae_48(d):
    global c48
    global z48
    z48 -= 1
    if z48:
        c48 = measure(d)
        ur_48()
    else:
        c48 = -58
def dcur_48():
    global c48
    global z48
    oc = c48
    z48 -= 1
    if z48:
        c48 = measure()
    else:
        c48 = -58
    return oc
def dcur_ur_48():
    global c48
    global z48
    z48 -= 1
    if z48:
        c48 = measure()
        ur_48()
    else:
        c48 = -58
def inc_ur_48(col):
    global c48
    global z48
    z48 += 1
    c48 = col
    ur_48()
def gz_48():
    return z48
def exr_48(rt):
    global r48
    r48 = False
    if c56 == c48:
        if z56 < z48:
            rt()
            push(North)
            dcur_48()
            dae_56(North)
            return True
    if c49 == c48:
        if z49 < z48:
            rt()
            push(East)
            dcur_48()
            dae_49(East)
            return True
    if c40 == c48:
        if z40 < z48:
            rt()
            push(South)
            dcur_48()
            dae_40(South)
            return True
    if c55 == c48:
        if z55 < z48:
            rt()
            push(West)
            dcur_48()
            dae_55(West)
            return True
    return False
def ur_49():
    global r49
    global r57
    global r50
    global r41
    global r48
    global row5
    global row6
    global row7
    if c57 == c49:
        if z49 > z57:
            r49 = True
            row6 = True
        elif z57 > z49:
            r57 = True
            row7 = True
    if c50 == c49:
        if z49 > z50:
            r49 = True
            row6 = True
        elif z50 > z49:
            r50 = True
            row6 = True
    if c41 == c49:
        if z49 > z41:
            r49 = True
            row6 = True
        elif z41 > z49:
            r41 = True
            row5 = True
    if c48 == c49:
        if z49 > z48:
            r49 = True
            row6 = True
        elif z48 > z49:
            r48 = True
            row6 = True
def dae_49(d):
    global c49
    global z49
    z49 -= 1
    if z49:
        c49 = measure(d)
        ur_49()
    else:
        c49 = -59
def dcur_49():
    global c49
    global z49
    oc = c49
    z49 -= 1
    if z49:
        c49 = measure()
    else:
        c49 = -59
    return oc
def dcur_ur_49():
    global c49
    global z49
    z49 -= 1
    if z49:
        c49 = measure()
        ur_49()
    else:
        c49 = -59
def inc_ur_49(col):
    global c49
    global z49
    z49 += 1
    c49 = col
    ur_49()
def gz_49():
    return z49
def exr_49(rt):
    global r49
    r49 = False
    if c57 == c49:
        if z57 < z49:
            rt()
            push(North)
            dcur_49()
            dae_57(North)
            return True
    if c50 == c49:
        if z50 < z49:
            rt()
            push(East)
            dcur_49()
            dae_50(East)
            return True
    if c41 == c49:
        if z41 < z49:
            rt()
            push(South)
            dcur_49()
            dae_41(South)
            return True
    if c48 == c49:
        if z48 < z49:
            rt()
            push(West)
            dcur_49()
            dae_48(West)
            return True
    return False
def ur_50():
    global r50
    global r58
    global r51
    global r42
    global r49
    global row5
    global row6
    global row7
    if c58 == c50:
        if z50 > z58:
            r50 = True
            row6 = True
        elif z58 > z50:
            r58 = True
            row7 = True
    if c51 == c50:
        if z50 > z51:
            r50 = True
            row6 = True
        elif z51 > z50:
            r51 = True
            row6 = True
    if c42 == c50:
        if z50 > z42:
            r50 = True
            row6 = True
        elif z42 > z50:
            r42 = True
            row5 = True
    if c49 == c50:
        if z50 > z49:
            r50 = True
            row6 = True
        elif z49 > z50:
            r49 = True
            row6 = True
def dae_50(d):
    global c50
    global z50
    z50 -= 1
    if z50:
        c50 = measure(d)
        ur_50()
    else:
        c50 = -60
def dcur_50():
    global c50
    global z50
    oc = c50
    z50 -= 1
    if z50:
        c50 = measure()
    else:
        c50 = -60
    return oc
def dcur_ur_50():
    global c50
    global z50
    z50 -= 1
    if z50:
        c50 = measure()
        ur_50()
    else:
        c50 = -60
def inc_ur_50(col):
    global c50
    global z50
    z50 += 1
    c50 = col
    ur_50()
def gz_50():
    return z50
def exr_50(rt):
    global r50
    r50 = False
    if c58 == c50:
        if z58 < z50:
            rt()
            push(North)
            dcur_50()
            dae_58(North)
            return True
    if c51 == c50:
        if z51 < z50:
            rt()
            push(East)
            dcur_50()
            dae_51(East)
            return True
    if c42 == c50:
        if z42 < z50:
            rt()
            push(South)
            dcur_50()
            dae_42(South)
            return True
    if c49 == c50:
        if z49 < z50:
            rt()
            push(West)
            dcur_50()
            dae_49(West)
            return True
    return False
def ur_51():
    global r51
    global r59
    global r52
    global r43
    global r50
    global row5
    global row6
    global row7
    if c59 == c51:
        if z51 > z59:
            r51 = True
            row6 = True
        elif z59 > z51:
            r59 = True
            row7 = True
    if c52 == c51:
        if z51 > z52:
            r51 = True
            row6 = True
        elif z52 > z51:
            r52 = True
            row6 = True
    if c43 == c51:
        if z51 > z43:
            r51 = True
            row6 = True
        elif z43 > z51:
            r43 = True
            row5 = True
    if c50 == c51:
        if z51 > z50:
            r51 = True
            row6 = True
        elif z50 > z51:
            r50 = True
            row6 = True
def dae_51(d):
    global c51
    global z51
    z51 -= 1
    if z51:
        c51 = measure(d)
        ur_51()
    else:
        c51 = -61
def dcur_51():
    global c51
    global z51
    oc = c51
    z51 -= 1
    if z51:
        c51 = measure()
    else:
        c51 = -61
    return oc
def dcur_ur_51():
    global c51
    global z51
    z51 -= 1
    if z51:
        c51 = measure()
        ur_51()
    else:
        c51 = -61
def inc_ur_51(col):
    global c51
    global z51
    z51 += 1
    c51 = col
    ur_51()
def gz_51():
    return z51
def exr_51(rt):
    global r51
    r51 = False
    if c59 == c51:
        if z59 < z51:
            rt()
            push(North)
            dcur_51()
            dae_59(North)
            return True
    if c52 == c51:
        if z52 < z51:
            rt()
            push(East)
            dcur_51()
            dae_52(East)
            return True
    if c43 == c51:
        if z43 < z51:
            rt()
            push(South)
            dcur_51()
            dae_43(South)
            return True
    if c50 == c51:
        if z50 < z51:
            rt()
            push(West)
            dcur_51()
            dae_50(West)
            return True
    return False
def ur_52():
    global r52
    global r60
    global r53
    global r44
    global r51
    global row5
    global row6
    global row7
    if c60 == c52:
        if z52 > z60:
            r52 = True
            row6 = True
        elif z60 > z52:
            r60 = True
            row7 = True
    if c53 == c52:
        if z52 > z53:
            r52 = True
            row6 = True
        elif z53 > z52:
            r53 = True
            row6 = True
    if c44 == c52:
        if z52 > z44:
            r52 = True
            row6 = True
        elif z44 > z52:
            r44 = True
            row5 = True
    if c51 == c52:
        if z52 > z51:
            r52 = True
            row6 = True
        elif z51 > z52:
            r51 = True
            row6 = True
def dae_52(d):
    global c52
    global z52
    z52 -= 1
    if z52:
        c52 = measure(d)
        ur_52()
    else:
        c52 = -62
def dcur_52():
    global c52
    global z52
    oc = c52
    z52 -= 1
    if z52:
        c52 = measure()
    else:
        c52 = -62
    return oc
def dcur_ur_52():
    global c52
    global z52
    z52 -= 1
    if z52:
        c52 = measure()
        ur_52()
    else:
        c52 = -62
def inc_ur_52(col):
    global c52
    global z52
    z52 += 1
    c52 = col
    ur_52()
def gz_52():
    return z52
def exr_52(rt):
    global r52
    r52 = False
    if c60 == c52:
        if z60 < z52:
            rt()
            push(North)
            dcur_52()
            dae_60(North)
            return True
    if c53 == c52:
        if z53 < z52:
            rt()
            push(East)
            dcur_52()
            dae_53(East)
            return True
    if c44 == c52:
        if z44 < z52:
            rt()
            push(South)
            dcur_52()
            dae_44(South)
            return True
    if c51 == c52:
        if z51 < z52:
            rt()
            push(West)
            dcur_52()
            dae_51(West)
            return True
    return False
def ur_53():
    global r53
    global r61
    global r54
    global r45
    global r52
    global row5
    global row6
    global row7
    if c61 == c53:
        if z53 > z61:
            r53 = True
            row6 = True
        elif z61 > z53:
            r61 = True
            row7 = True
    if c54 == c53:
        if z53 > z54:
            r53 = True
            row6 = True
        elif z54 > z53:
            r54 = True
            row6 = True
    if c45 == c53:
        if z53 > z45:
            r53 = True
            row6 = True
        elif z45 > z53:
            r45 = True
            row5 = True
    if c52 == c53:
        if z53 > z52:
            r53 = True
            row6 = True
        elif z52 > z53:
            r52 = True
            row6 = True
def dae_53(d):
    global c53
    global z53
    z53 -= 1
    if z53:
        c53 = measure(d)
        ur_53()
    else:
        c53 = -63
def dcur_53():
    global c53
    global z53
    oc = c53
    z53 -= 1
    if z53:
        c53 = measure()
    else:
        c53 = -63
    return oc
def dcur_ur_53():
    global c53
    global z53
    z53 -= 1
    if z53:
        c53 = measure()
        ur_53()
    else:
        c53 = -63
def inc_ur_53(col):
    global c53
    global z53
    z53 += 1
    c53 = col
    ur_53()
def gz_53():
    return z53
def exr_53(rt):
    global r53
    r53 = False
    if c61 == c53:
        if z61 < z53:
            rt()
            push(North)
            dcur_53()
            dae_61(North)
            return True
    if c54 == c53:
        if z54 < z53:
            rt()
            push(East)
            dcur_53()
            dae_54(East)
            return True
    if c45 == c53:
        if z45 < z53:
            rt()
            push(South)
            dcur_53()
            dae_45(South)
            return True
    if c52 == c53:
        if z52 < z53:
            rt()
            push(West)
            dcur_53()
            dae_52(West)
            return True
    return False
def ur_54():
    global r54
    global r62
    global r55
    global r46
    global r53
    global row5
    global row6
    global row7
    if c62 == c54:
        if z54 > z62:
            r54 = True
            row6 = True
        elif z62 > z54:
            r62 = True
            row7 = True
    if c55 == c54:
        if z54 > z55:
            r54 = True
            row6 = True
        elif z55 > z54:
            r55 = True
            row6 = True
    if c46 == c54:
        if z54 > z46:
            r54 = True
            row6 = True
        elif z46 > z54:
            r46 = True
            row5 = True
    if c53 == c54:
        if z54 > z53:
            r54 = True
            row6 = True
        elif z53 > z54:
            r53 = True
            row6 = True
def dae_54(d):
    global c54
    global z54
    z54 -= 1
    if z54:
        c54 = measure(d)
        ur_54()
    else:
        c54 = -64
def dcur_54():
    global c54
    global z54
    oc = c54
    z54 -= 1
    if z54:
        c54 = measure()
    else:
        c54 = -64
    return oc
def dcur_ur_54():
    global c54
    global z54
    z54 -= 1
    if z54:
        c54 = measure()
        ur_54()
    else:
        c54 = -64
def inc_ur_54(col):
    global c54
    global z54
    z54 += 1
    c54 = col
    ur_54()
def gz_54():
    return z54
def exr_54(rt):
    global r54
    r54 = False
    if c62 == c54:
        if z62 < z54:
            rt()
            push(North)
            dcur_54()
            dae_62(North)
            return True
    if c55 == c54:
        if z55 < z54:
            rt()
            push(East)
            dcur_54()
            dae_55(East)
            return True
    if c46 == c54:
        if z46 < z54:
            rt()
            push(South)
            dcur_54()
            dae_46(South)
            return True
    if c53 == c54:
        if z53 < z54:
            rt()
            push(West)
            dcur_54()
            dae_53(West)
            return True
    return False
def ur_55():
    global r55
    global r63
    global r48
    global r47
    global r54
    global row5
    global row6
    global row7
    if c63 == c55:
        if z55 > z63:
            r55 = True
            row6 = True
        elif z63 > z55:
            r63 = True
            row7 = True
    if c48 == c55:
        if z55 > z48:
            r55 = True
            row6 = True
        elif z48 > z55:
            r48 = True
            row6 = True
    if c47 == c55:
        if z55 > z47:
            r55 = True
            row6 = True
        elif z47 > z55:
            r47 = True
            row5 = True
    if c54 == c55:
        if z55 > z54:
            r55 = True
            row6 = True
        elif z54 > z55:
            r54 = True
            row6 = True
def dae_55(d):
    global c55
    global z55
    z55 -= 1
    if z55:
        c55 = measure(d)
        ur_55()
    else:
        c55 = -65
def dcur_55():
    global c55
    global z55
    oc = c55
    z55 -= 1
    if z55:
        c55 = measure()
    else:
        c55 = -65
    return oc
def dcur_ur_55():
    global c55
    global z55
    z55 -= 1
    if z55:
        c55 = measure()
        ur_55()
    else:
        c55 = -65
def inc_ur_55(col):
    global c55
    global z55
    z55 += 1
    c55 = col
    ur_55()
def gz_55():
    return z55
def exr_55(rt):
    global r55
    r55 = False
    if c63 == c55:
        if z63 < z55:
            rt()
            push(North)
            dcur_55()
            dae_63(North)
            return True
    if c48 == c55:
        if z48 < z55:
            rt()
            push(East)
            dcur_55()
            dae_48(East)
            return True
    if c47 == c55:
        if z47 < z55:
            rt()
            push(South)
            dcur_55()
            dae_47(South)
            return True
    if c54 == c55:
        if z54 < z55:
            rt()
            push(West)
            dcur_55()
            dae_54(West)
            return True
    return False
def ur_56():
    global r56
    global r57
    global r48
    global r63
    global row6
    global row7
    if c0 == c56:
        if z56 > z0:
            r56 = True
            row7 = True
    if c57 == c56:
        if z56 > z57:
            r56 = True
            row7 = True
        elif z57 > z56:
            r57 = True
            row7 = True
    if c48 == c56:
        if z56 > z48:
            r56 = True
            row7 = True
        elif z48 > z56:
            r48 = True
            row6 = True
    if c63 == c56:
        if z56 > z63:
            r56 = True
            row7 = True
        elif z63 > z56:
            r63 = True
            row7 = True
def dae_56(d):
    global c56
    global z56
    z56 -= 1
    if z56:
        c56 = measure(d)
        ur_56()
    else:
        c56 = -66
def dcur_56():
    global c56
    global z56
    oc = c56
    z56 -= 1
    if z56:
        c56 = measure()
    else:
        c56 = -66
    return oc
def dcur_ur_56():
    global c56
    global z56
    z56 -= 1
    if z56:
        c56 = measure()
        ur_56()
    else:
        c56 = -66
def inc_ur_56(col):
    global c56
    global z56
    z56 += 1
    c56 = col
    ur_56()
def gz_56():
    return z56
def exr_56(rt):
    global r56
    r56 = False
    if c0 == c56:
        if z0 < z56:
            rt()
            push(North)
            dcur_56()
            dae_0(North)
            return True
    if c57 == c56:
        if z57 < z56:
            rt()
            push(East)
            dcur_56()
            dae_57(East)
            return True
    if c48 == c56:
        if z48 < z56:
            rt()
            push(South)
            dcur_56()
            dae_48(South)
            return True
    if c63 == c56:
        if z63 < z56:
            rt()
            push(West)
            dcur_56()
            dae_63(West)
            return True
    return False
def ur_57():
    global r57
    global r1
    global r58
    global r49
    global r56
    global row0
    global row6
    global row7
    if c1 == c57:
        if z57 > z1:
            r57 = True
            row7 = True
        elif z1 > z57:
            r1 = True
            row0 = True
    if c58 == c57:
        if z57 > z58:
            r57 = True
            row7 = True
        elif z58 > z57:
            r58 = True
            row7 = True
    if c49 == c57:
        if z57 > z49:
            r57 = True
            row7 = True
        elif z49 > z57:
            r49 = True
            row6 = True
    if c56 == c57:
        if z57 > z56:
            r57 = True
            row7 = True
        elif z56 > z57:
            r56 = True
            row7 = True
def dae_57(d):
    global c57
    global z57
    z57 -= 1
    if z57:
        c57 = measure(d)
        ur_57()
    else:
        c57 = -67
def dcur_57():
    global c57
    global z57
    oc = c57
    z57 -= 1
    if z57:
        c57 = measure()
    else:
        c57 = -67
    return oc
def dcur_ur_57():
    global c57
    global z57
    z57 -= 1
    if z57:
        c57 = measure()
        ur_57()
    else:
        c57 = -67
def inc_ur_57(col):
    global c57
    global z57
    z57 += 1
    c57 = col
    ur_57()
def gz_57():
    return z57
def exr_57(rt):
    global r57
    r57 = False
    if c1 == c57:
        if z1 < z57:
            rt()
            push(North)
            dcur_57()
            dae_1(North)
            return True
    if c58 == c57:
        if z58 < z57:
            rt()
            push(East)
            dcur_57()
            dae_58(East)
            return True
    if c49 == c57:
        if z49 < z57:
            rt()
            push(South)
            dcur_57()
            dae_49(South)
            return True
    if c56 == c57:
        if z56 < z57:
            rt()
            push(West)
            dcur_57()
            dae_56(West)
            return True
    return False
def ur_58():
    global r58
    global r2
    global r59
    global r50
    global r57
    global row0
    global row6
    global row7
    if c2 == c58:
        if z58 > z2:
            r58 = True
            row7 = True
        elif z2 > z58:
            r2 = True
            row0 = True
    if c59 == c58:
        if z58 > z59:
            r58 = True
            row7 = True
        elif z59 > z58:
            r59 = True
            row7 = True
    if c50 == c58:
        if z58 > z50:
            r58 = True
            row7 = True
        elif z50 > z58:
            r50 = True
            row6 = True
    if c57 == c58:
        if z58 > z57:
            r58 = True
            row7 = True
        elif z57 > z58:
            r57 = True
            row7 = True
def dae_58(d):
    global c58
    global z58
    z58 -= 1
    if z58:
        c58 = measure(d)
        ur_58()
    else:
        c58 = -68
def dcur_58():
    global c58
    global z58
    oc = c58
    z58 -= 1
    if z58:
        c58 = measure()
    else:
        c58 = -68
    return oc
def dcur_ur_58():
    global c58
    global z58
    z58 -= 1
    if z58:
        c58 = measure()
        ur_58()
    else:
        c58 = -68
def inc_ur_58(col):
    global c58
    global z58
    z58 += 1
    c58 = col
    ur_58()
def gz_58():
    return z58
def exr_58(rt):
    global r58
    r58 = False
    if c2 == c58:
        if z2 < z58:
            rt()
            push(North)
            dcur_58()
            dae_2(North)
            return True
    if c59 == c58:
        if z59 < z58:
            rt()
            push(East)
            dcur_58()
            dae_59(East)
            return True
    if c50 == c58:
        if z50 < z58:
            rt()
            push(South)
            dcur_58()
            dae_50(South)
            return True
    if c57 == c58:
        if z57 < z58:
            rt()
            push(West)
            dcur_58()
            dae_57(West)
            return True
    return False
def ur_59():
    global r59
    global r3
    global r60
    global r51
    global r58
    global row0
    global row6
    global row7
    if c3 == c59:
        if z59 > z3:
            r59 = True
            row7 = True
        elif z3 > z59:
            r3 = True
            row0 = True
    if c60 == c59:
        if z59 > z60:
            r59 = True
            row7 = True
        elif z60 > z59:
            r60 = True
            row7 = True
    if c51 == c59:
        if z59 > z51:
            r59 = True
            row7 = True
        elif z51 > z59:
            r51 = True
            row6 = True
    if c58 == c59:
        if z59 > z58:
            r59 = True
            row7 = True
        elif z58 > z59:
            r58 = True
            row7 = True
def dae_59(d):
    global c59
    global z59
    z59 -= 1
    if z59:
        c59 = measure(d)
        ur_59()
    else:
        c59 = -69
def dcur_59():
    global c59
    global z59
    oc = c59
    z59 -= 1
    if z59:
        c59 = measure()
    else:
        c59 = -69
    return oc
def dcur_ur_59():
    global c59
    global z59
    z59 -= 1
    if z59:
        c59 = measure()
        ur_59()
    else:
        c59 = -69
def inc_ur_59(col):
    global c59
    global z59
    z59 += 1
    c59 = col
    ur_59()
def gz_59():
    return z59
def exr_59(rt):
    global r59
    r59 = False
    if c3 == c59:
        if z3 < z59:
            rt()
            push(North)
            dcur_59()
            dae_3(North)
            return True
    if c60 == c59:
        if z60 < z59:
            rt()
            push(East)
            dcur_59()
            dae_60(East)
            return True
    if c51 == c59:
        if z51 < z59:
            rt()
            push(South)
            dcur_59()
            dae_51(South)
            return True
    if c58 == c59:
        if z58 < z59:
            rt()
            push(West)
            dcur_59()
            dae_58(West)
            return True
    return False
def ur_60():
    global r60
    global r4
    global r61
    global r52
    global r59
    global row0
    global row6
    global row7
    if c4 == c60:
        if z60 > z4:
            r60 = True
            row7 = True
        elif z4 > z60:
            r4 = True
            row0 = True
    if c61 == c60:
        if z60 > z61:
            r60 = True
            row7 = True
        elif z61 > z60:
            r61 = True
            row7 = True
    if c52 == c60:
        if z60 > z52:
            r60 = True
            row7 = True
        elif z52 > z60:
            r52 = True
            row6 = True
    if c59 == c60:
        if z60 > z59:
            r60 = True
            row7 = True
        elif z59 > z60:
            r59 = True
            row7 = True
def dae_60(d):
    global c60
    global z60
    z60 -= 1
    if z60:
        c60 = measure(d)
        ur_60()
    else:
        c60 = -70
def dcur_60():
    global c60
    global z60
    oc = c60
    z60 -= 1
    if z60:
        c60 = measure()
    else:
        c60 = -70
    return oc
def dcur_ur_60():
    global c60
    global z60
    z60 -= 1
    if z60:
        c60 = measure()
        ur_60()
    else:
        c60 = -70
def inc_ur_60(col):
    global c60
    global z60
    z60 += 1
    c60 = col
    ur_60()
def gz_60():
    return z60
def exr_60(rt):
    global r60
    r60 = False
    if c4 == c60:
        if z4 < z60:
            rt()
            push(North)
            dcur_60()
            dae_4(North)
            return True
    if c61 == c60:
        if z61 < z60:
            rt()
            push(East)
            dcur_60()
            dae_61(East)
            return True
    if c52 == c60:
        if z52 < z60:
            rt()
            push(South)
            dcur_60()
            dae_52(South)
            return True
    if c59 == c60:
        if z59 < z60:
            rt()
            push(West)
            dcur_60()
            dae_59(West)
            return True
    return False
def ur_61():
    global r61
    global r5
    global r62
    global r53
    global r60
    global row0
    global row6
    global row7
    if c5 == c61:
        if z61 > z5:
            r61 = True
            row7 = True
        elif z5 > z61:
            r5 = True
            row0 = True
    if c62 == c61:
        if z61 > z62:
            r61 = True
            row7 = True
        elif z62 > z61:
            r62 = True
            row7 = True
    if c53 == c61:
        if z61 > z53:
            r61 = True
            row7 = True
        elif z53 > z61:
            r53 = True
            row6 = True
    if c60 == c61:
        if z61 > z60:
            r61 = True
            row7 = True
        elif z60 > z61:
            r60 = True
            row7 = True
def dae_61(d):
    global c61
    global z61
    z61 -= 1
    if z61:
        c61 = measure(d)
        ur_61()
    else:
        c61 = -71
def dcur_61():
    global c61
    global z61
    oc = c61
    z61 -= 1
    if z61:
        c61 = measure()
    else:
        c61 = -71
    return oc
def dcur_ur_61():
    global c61
    global z61
    z61 -= 1
    if z61:
        c61 = measure()
        ur_61()
    else:
        c61 = -71
def inc_ur_61(col):
    global c61
    global z61
    z61 += 1
    c61 = col
    ur_61()
def gz_61():
    return z61
def exr_61(rt):
    global r61
    r61 = False
    if c5 == c61:
        if z5 < z61:
            rt()
            push(North)
            dcur_61()
            dae_5(North)
            return True
    if c62 == c61:
        if z62 < z61:
            rt()
            push(East)
            dcur_61()
            dae_62(East)
            return True
    if c53 == c61:
        if z53 < z61:
            rt()
            push(South)
            dcur_61()
            dae_53(South)
            return True
    if c60 == c61:
        if z60 < z61:
            rt()
            push(West)
            dcur_61()
            dae_60(West)
            return True
    return False
def ur_62():
    global r62
    global r6
    global r63
    global r54
    global r61
    global row0
    global row6
    global row7
    if c6 == c62:
        if z62 > z6:
            r62 = True
            row7 = True
        elif z6 > z62:
            r6 = True
            row0 = True
    if c63 == c62:
        if z62 > z63:
            r62 = True
            row7 = True
        elif z63 > z62:
            r63 = True
            row7 = True
    if c54 == c62:
        if z62 > z54:
            r62 = True
            row7 = True
        elif z54 > z62:
            r54 = True
            row6 = True
    if c61 == c62:
        if z62 > z61:
            r62 = True
            row7 = True
        elif z61 > z62:
            r61 = True
            row7 = True
def dae_62(d):
    global c62
    global z62
    z62 -= 1
    if z62:
        c62 = measure(d)
        ur_62()
    else:
        c62 = -72
def dcur_62():
    global c62
    global z62
    oc = c62
    z62 -= 1
    if z62:
        c62 = measure()
    else:
        c62 = -72
    return oc
def dcur_ur_62():
    global c62
    global z62
    z62 -= 1
    if z62:
        c62 = measure()
        ur_62()
    else:
        c62 = -72
def inc_ur_62(col):
    global c62
    global z62
    z62 += 1
    c62 = col
    ur_62()
def gz_62():
    return z62
def exr_62(rt):
    global r62
    r62 = False
    if c6 == c62:
        if z6 < z62:
            rt()
            push(North)
            dcur_62()
            dae_6(North)
            return True
    if c63 == c62:
        if z63 < z62:
            rt()
            push(East)
            dcur_62()
            dae_63(East)
            return True
    if c54 == c62:
        if z54 < z62:
            rt()
            push(South)
            dcur_62()
            dae_54(South)
            return True
    if c61 == c62:
        if z61 < z62:
            rt()
            push(West)
            dcur_62()
            dae_61(West)
            return True
    return False
def ur_63():
    global r63
    global r7
    global r56
    global r55
    global r62
    global row0
    global row6
    global row7
    if c7 == c63:
        if z63 > z7:
            r63 = True
            row7 = True
        elif z7 > z63:
            r7 = True
            row0 = True
    if c56 == c63:
        if z63 > z56:
            r63 = True
            row7 = True
        elif z56 > z63:
            r56 = True
            row7 = True
    if c55 == c63:
        if z63 > z55:
            r63 = True
            row7 = True
        elif z55 > z63:
            r55 = True
            row6 = True
    if c62 == c63:
        if z63 > z62:
            r63 = True
            row7 = True
        elif z62 > z63:
            r62 = True
            row7 = True
def dae_63(d):
    global c63
    global z63
    z63 -= 1
    if z63:
        c63 = measure(d)
        ur_63()
    else:
        c63 = -73
def dcur_63():
    global c63
    global z63
    oc = c63
    z63 -= 1
    if z63:
        c63 = measure()
    else:
        c63 = -73
    return oc
def dcur_ur_63():
    global c63
    global z63
    z63 -= 1
    if z63:
        c63 = measure()
        ur_63()
    else:
        c63 = -73
def inc_ur_63(col):
    global c63
    global z63
    z63 += 1
    c63 = col
    ur_63()
def gz_63():
    return z63
def exr_63(rt):
    global r63
    r63 = False
    if c7 == c63:
        if z7 < z63:
            rt()
            push(North)
            dcur_63()
            dae_7(North)
            return True
    if c56 == c63:
        if z56 < z63:
            rt()
            push(East)
            dcur_63()
            dae_56(East)
            return True
    if c55 == c63:
        if z55 < z63:
            rt()
            push(South)
            dcur_63()
            dae_55(South)
            return True
    if c62 == c63:
        if z62 < z63:
            rt()
            push(West)
            dcur_63()
            dae_62(West)
            return True
    return False
DAE = (dae_0, dae_1, dae_2, dae_3, dae_4, dae_5, dae_6, dae_7, dae_8, dae_9, dae_10, dae_11, dae_12, dae_13, dae_14, dae_15, dae_16, dae_17, dae_18, dae_19, dae_20, dae_21, dae_22, dae_23, dae_24, dae_25, dae_26, dae_27, dae_28, dae_29, dae_30, dae_31, dae_32, dae_33, dae_34, dae_35, dae_36, dae_37, dae_38, dae_39, dae_40, dae_41, dae_42, dae_43, dae_44, dae_45, dae_46, dae_47, dae_48, dae_49, dae_50, dae_51, dae_52, dae_53, dae_54, dae_55, dae_56, dae_57, dae_58, dae_59, dae_60, dae_61, dae_62, dae_63)
DCUR = (dcur_0, dcur_1, dcur_2, dcur_3, dcur_4, dcur_5, dcur_6, dcur_7, dcur_8, dcur_9, dcur_10, dcur_11, dcur_12, dcur_13, dcur_14, dcur_15, dcur_16, dcur_17, dcur_18, dcur_19, dcur_20, dcur_21, dcur_22, dcur_23, dcur_24, dcur_25, dcur_26, dcur_27, dcur_28, dcur_29, dcur_30, dcur_31, dcur_32, dcur_33, dcur_34, dcur_35, dcur_36, dcur_37, dcur_38, dcur_39, dcur_40, dcur_41, dcur_42, dcur_43, dcur_44, dcur_45, dcur_46, dcur_47, dcur_48, dcur_49, dcur_50, dcur_51, dcur_52, dcur_53, dcur_54, dcur_55, dcur_56, dcur_57, dcur_58, dcur_59, dcur_60, dcur_61, dcur_62, dcur_63)
DCUR_UR = (dcur_ur_0, dcur_ur_1, dcur_ur_2, dcur_ur_3, dcur_ur_4, dcur_ur_5, dcur_ur_6, dcur_ur_7, dcur_ur_8, dcur_ur_9, dcur_ur_10, dcur_ur_11, dcur_ur_12, dcur_ur_13, dcur_ur_14, dcur_ur_15, dcur_ur_16, dcur_ur_17, dcur_ur_18, dcur_ur_19, dcur_ur_20, dcur_ur_21, dcur_ur_22, dcur_ur_23, dcur_ur_24, dcur_ur_25, dcur_ur_26, dcur_ur_27, dcur_ur_28, dcur_ur_29, dcur_ur_30, dcur_ur_31, dcur_ur_32, dcur_ur_33, dcur_ur_34, dcur_ur_35, dcur_ur_36, dcur_ur_37, dcur_ur_38, dcur_ur_39, dcur_ur_40, dcur_ur_41, dcur_ur_42, dcur_ur_43, dcur_ur_44, dcur_ur_45, dcur_ur_46, dcur_ur_47, dcur_ur_48, dcur_ur_49, dcur_ur_50, dcur_ur_51, dcur_ur_52, dcur_ur_53, dcur_ur_54, dcur_ur_55, dcur_ur_56, dcur_ur_57, dcur_ur_58, dcur_ur_59, dcur_ur_60, dcur_ur_61, dcur_ur_62, dcur_ur_63)
S_0 = (1, North, dcur_0, inc_ur_8)
R_0 = (North, South, dcur_8, 9)
S_1 = (1, East, dcur_0, inc_ur_1)
R_1 = (East, West, dcur_1, 2)
S_2 = (1, South, dcur_0, inc_ur_56)
R_2 = (South, North, dcur_56, 57)
S_3 = (1, West, dcur_0, inc_ur_7)
R_3 = (West, East, dcur_7, 8)
S_4 = (2, North, dcur_1, inc_ur_9)
R_4 = (North, South, dcur_9, 10)
S_5 = (2, East, dcur_1, inc_ur_2)
R_5 = (East, West, dcur_2, 3)
S_6 = (2, South, dcur_1, inc_ur_57)
R_6 = (South, North, dcur_57, 58)
S_7 = (2, West, dcur_1, inc_ur_0)
R_7 = (West, East, dcur_0, 1)
S_8 = (3, North, dcur_2, inc_ur_10)
R_8 = (North, South, dcur_10, 11)
S_9 = (3, East, dcur_2, inc_ur_3)
R_9 = (East, West, dcur_3, 4)
S_10 = (3, South, dcur_2, inc_ur_58)
R_10 = (South, North, dcur_58, 59)
S_11 = (3, West, dcur_2, inc_ur_1)
R_11 = (West, East, dcur_1, 2)
S_12 = (4, North, dcur_3, inc_ur_11)
R_12 = (North, South, dcur_11, 12)
S_13 = (4, East, dcur_3, inc_ur_4)
R_13 = (East, West, dcur_4, 5)
S_14 = (4, South, dcur_3, inc_ur_59)
R_14 = (South, North, dcur_59, 60)
S_15 = (4, West, dcur_3, inc_ur_2)
R_15 = (West, East, dcur_2, 3)
S_16 = (5, North, dcur_4, inc_ur_12)
R_16 = (North, South, dcur_12, 13)
S_17 = (5, East, dcur_4, inc_ur_5)
R_17 = (East, West, dcur_5, 6)
S_18 = (5, South, dcur_4, inc_ur_60)
R_18 = (South, North, dcur_60, 61)
S_19 = (5, West, dcur_4, inc_ur_3)
R_19 = (West, East, dcur_3, 4)
S_20 = (6, North, dcur_5, inc_ur_13)
R_20 = (North, South, dcur_13, 14)
S_21 = (6, East, dcur_5, inc_ur_6)
R_21 = (East, West, dcur_6, 7)
S_22 = (6, South, dcur_5, inc_ur_61)
R_22 = (South, North, dcur_61, 62)
S_23 = (6, West, dcur_5, inc_ur_4)
R_23 = (West, East, dcur_4, 5)
S_24 = (7, North, dcur_6, inc_ur_14)
R_24 = (North, South, dcur_14, 15)
S_25 = (7, East, dcur_6, inc_ur_7)
R_25 = (East, West, dcur_7, 8)
S_26 = (7, South, dcur_6, inc_ur_62)
R_26 = (South, North, dcur_62, 63)
S_27 = (7, West, dcur_6, inc_ur_5)
R_27 = (West, East, dcur_5, 6)
S_28 = (8, North, dcur_7, inc_ur_15)
R_28 = (North, South, dcur_15, 16)
S_29 = (8, East, dcur_7, inc_ur_0)
R_29 = (East, West, dcur_0, 1)
S_30 = (8, South, dcur_7, inc_ur_63)
R_30 = (South, North, dcur_63, 64)
S_31 = (8, West, dcur_7, inc_ur_6)
R_31 = (West, East, dcur_6, 7)
S_32 = (9, North, dcur_8, inc_ur_16)
R_32 = (North, South, dcur_16, 17)
S_33 = (9, East, dcur_8, inc_ur_9)
R_33 = (East, West, dcur_9, 10)
S_34 = (9, South, dcur_8, inc_ur_0)
R_34 = (South, North, dcur_0, 1)
S_35 = (9, West, dcur_8, inc_ur_15)
R_35 = (West, East, dcur_15, 16)
S_36 = (10, North, dcur_9, inc_ur_17)
R_36 = (North, South, dcur_17, 18)
S_37 = (10, East, dcur_9, inc_ur_10)
R_37 = (East, West, dcur_10, 11)
S_38 = (10, South, dcur_9, inc_ur_1)
R_38 = (South, North, dcur_1, 2)
S_39 = (10, West, dcur_9, inc_ur_8)
R_39 = (West, East, dcur_8, 9)
S_40 = (11, North, dcur_10, inc_ur_18)
R_40 = (North, South, dcur_18, 19)
S_41 = (11, East, dcur_10, inc_ur_11)
R_41 = (East, West, dcur_11, 12)
S_42 = (11, South, dcur_10, inc_ur_2)
R_42 = (South, North, dcur_2, 3)
S_43 = (11, West, dcur_10, inc_ur_9)
R_43 = (West, East, dcur_9, 10)
S_44 = (12, North, dcur_11, inc_ur_19)
R_44 = (North, South, dcur_19, 20)
S_45 = (12, East, dcur_11, inc_ur_12)
R_45 = (East, West, dcur_12, 13)
S_46 = (12, South, dcur_11, inc_ur_3)
R_46 = (South, North, dcur_3, 4)
S_47 = (12, West, dcur_11, inc_ur_10)
R_47 = (West, East, dcur_10, 11)
S_48 = (13, North, dcur_12, inc_ur_20)
R_48 = (North, South, dcur_20, 21)
S_49 = (13, East, dcur_12, inc_ur_13)
R_49 = (East, West, dcur_13, 14)
S_50 = (13, South, dcur_12, inc_ur_4)
R_50 = (South, North, dcur_4, 5)
S_51 = (13, West, dcur_12, inc_ur_11)
R_51 = (West, East, dcur_11, 12)
S_52 = (14, North, dcur_13, inc_ur_21)
R_52 = (North, South, dcur_21, 22)
S_53 = (14, East, dcur_13, inc_ur_14)
R_53 = (East, West, dcur_14, 15)
S_54 = (14, South, dcur_13, inc_ur_5)
R_54 = (South, North, dcur_5, 6)
S_55 = (14, West, dcur_13, inc_ur_12)
R_55 = (West, East, dcur_12, 13)
S_56 = (15, North, dcur_14, inc_ur_22)
R_56 = (North, South, dcur_22, 23)
S_57 = (15, East, dcur_14, inc_ur_15)
R_57 = (East, West, dcur_15, 16)
S_58 = (15, South, dcur_14, inc_ur_6)
R_58 = (South, North, dcur_6, 7)
S_59 = (15, West, dcur_14, inc_ur_13)
R_59 = (West, East, dcur_13, 14)
S_60 = (16, North, dcur_15, inc_ur_23)
R_60 = (North, South, dcur_23, 24)
S_61 = (16, East, dcur_15, inc_ur_8)
R_61 = (East, West, dcur_8, 9)
S_62 = (16, South, dcur_15, inc_ur_7)
R_62 = (South, North, dcur_7, 8)
S_63 = (16, West, dcur_15, inc_ur_14)
R_63 = (West, East, dcur_14, 15)
S_64 = (17, North, dcur_16, inc_ur_24)
R_64 = (North, South, dcur_24, 25)
S_65 = (17, East, dcur_16, inc_ur_17)
R_65 = (East, West, dcur_17, 18)
S_66 = (17, South, dcur_16, inc_ur_8)
R_66 = (South, North, dcur_8, 9)
S_67 = (17, West, dcur_16, inc_ur_23)
R_67 = (West, East, dcur_23, 24)
S_68 = (18, North, dcur_17, inc_ur_25)
R_68 = (North, South, dcur_25, 26)
S_69 = (18, East, dcur_17, inc_ur_18)
R_69 = (East, West, dcur_18, 19)
S_70 = (18, South, dcur_17, inc_ur_9)
R_70 = (South, North, dcur_9, 10)
S_71 = (18, West, dcur_17, inc_ur_16)
R_71 = (West, East, dcur_16, 17)
S_72 = (19, North, dcur_18, inc_ur_26)
R_72 = (North, South, dcur_26, 27)
S_73 = (19, East, dcur_18, inc_ur_19)
R_73 = (East, West, dcur_19, 20)
S_74 = (19, South, dcur_18, inc_ur_10)
R_74 = (South, North, dcur_10, 11)
S_75 = (19, West, dcur_18, inc_ur_17)
R_75 = (West, East, dcur_17, 18)
S_76 = (20, North, dcur_19, inc_ur_27)
R_76 = (North, South, dcur_27, 28)
S_77 = (20, East, dcur_19, inc_ur_20)
R_77 = (East, West, dcur_20, 21)
S_78 = (20, South, dcur_19, inc_ur_11)
R_78 = (South, North, dcur_11, 12)
S_79 = (20, West, dcur_19, inc_ur_18)
R_79 = (West, East, dcur_18, 19)
S_80 = (21, North, dcur_20, inc_ur_28)
R_80 = (North, South, dcur_28, 29)
S_81 = (21, East, dcur_20, inc_ur_21)
R_81 = (East, West, dcur_21, 22)
S_82 = (21, South, dcur_20, inc_ur_12)
R_82 = (South, North, dcur_12, 13)
S_83 = (21, West, dcur_20, inc_ur_19)
R_83 = (West, East, dcur_19, 20)
S_84 = (22, North, dcur_21, inc_ur_29)
R_84 = (North, South, dcur_29, 30)
S_85 = (22, East, dcur_21, inc_ur_22)
R_85 = (East, West, dcur_22, 23)
S_86 = (22, South, dcur_21, inc_ur_13)
R_86 = (South, North, dcur_13, 14)
S_87 = (22, West, dcur_21, inc_ur_20)
R_87 = (West, East, dcur_20, 21)
S_88 = (23, North, dcur_22, inc_ur_30)
R_88 = (North, South, dcur_30, 31)
S_89 = (23, East, dcur_22, inc_ur_23)
R_89 = (East, West, dcur_23, 24)
S_90 = (23, South, dcur_22, inc_ur_14)
R_90 = (South, North, dcur_14, 15)
S_91 = (23, West, dcur_22, inc_ur_21)
R_91 = (West, East, dcur_21, 22)
S_92 = (24, North, dcur_23, inc_ur_31)
R_92 = (North, South, dcur_31, 32)
S_93 = (24, East, dcur_23, inc_ur_16)
R_93 = (East, West, dcur_16, 17)
S_94 = (24, South, dcur_23, inc_ur_15)
R_94 = (South, North, dcur_15, 16)
S_95 = (24, West, dcur_23, inc_ur_22)
R_95 = (West, East, dcur_22, 23)
S_96 = (25, North, dcur_24, inc_ur_32)
R_96 = (North, South, dcur_32, 33)
S_97 = (25, East, dcur_24, inc_ur_25)
R_97 = (East, West, dcur_25, 26)
S_98 = (25, South, dcur_24, inc_ur_16)
R_98 = (South, North, dcur_16, 17)
S_99 = (25, West, dcur_24, inc_ur_31)
R_99 = (West, East, dcur_31, 32)
S_100 = (26, North, dcur_25, inc_ur_33)
R_100 = (North, South, dcur_33, 34)
S_101 = (26, East, dcur_25, inc_ur_26)
R_101 = (East, West, dcur_26, 27)
S_102 = (26, South, dcur_25, inc_ur_17)
R_102 = (South, North, dcur_17, 18)
S_103 = (26, West, dcur_25, inc_ur_24)
R_103 = (West, East, dcur_24, 25)
S_104 = (27, North, dcur_26, inc_ur_34)
R_104 = (North, South, dcur_34, 35)
S_105 = (27, East, dcur_26, inc_ur_27)
R_105 = (East, West, dcur_27, 28)
S_106 = (27, South, dcur_26, inc_ur_18)
R_106 = (South, North, dcur_18, 19)
S_107 = (27, West, dcur_26, inc_ur_25)
R_107 = (West, East, dcur_25, 26)
S_108 = (28, North, dcur_27, inc_ur_35)
R_108 = (North, South, dcur_35, 36)
S_109 = (28, East, dcur_27, inc_ur_28)
R_109 = (East, West, dcur_28, 29)
S_110 = (28, South, dcur_27, inc_ur_19)
R_110 = (South, North, dcur_19, 20)
S_111 = (28, West, dcur_27, inc_ur_26)
R_111 = (West, East, dcur_26, 27)
S_112 = (29, North, dcur_28, inc_ur_36)
R_112 = (North, South, dcur_36, 37)
S_113 = (29, East, dcur_28, inc_ur_29)
R_113 = (East, West, dcur_29, 30)
S_114 = (29, South, dcur_28, inc_ur_20)
R_114 = (South, North, dcur_20, 21)
S_115 = (29, West, dcur_28, inc_ur_27)
R_115 = (West, East, dcur_27, 28)
S_116 = (30, North, dcur_29, inc_ur_37)
R_116 = (North, South, dcur_37, 38)
S_117 = (30, East, dcur_29, inc_ur_30)
R_117 = (East, West, dcur_30, 31)
S_118 = (30, South, dcur_29, inc_ur_21)
R_118 = (South, North, dcur_21, 22)
S_119 = (30, West, dcur_29, inc_ur_28)
R_119 = (West, East, dcur_28, 29)
S_120 = (31, North, dcur_30, inc_ur_38)
R_120 = (North, South, dcur_38, 39)
S_121 = (31, East, dcur_30, inc_ur_31)
R_121 = (East, West, dcur_31, 32)
S_122 = (31, South, dcur_30, inc_ur_22)
R_122 = (South, North, dcur_22, 23)
S_123 = (31, West, dcur_30, inc_ur_29)
R_123 = (West, East, dcur_29, 30)
S_124 = (32, North, dcur_31, inc_ur_39)
R_124 = (North, South, dcur_39, 40)
S_125 = (32, East, dcur_31, inc_ur_24)
R_125 = (East, West, dcur_24, 25)
S_126 = (32, South, dcur_31, inc_ur_23)
R_126 = (South, North, dcur_23, 24)
S_127 = (32, West, dcur_31, inc_ur_30)
R_127 = (West, East, dcur_30, 31)
S_128 = (33, North, dcur_32, inc_ur_40)
R_128 = (North, South, dcur_40, 41)
S_129 = (33, East, dcur_32, inc_ur_33)
R_129 = (East, West, dcur_33, 34)
S_130 = (33, South, dcur_32, inc_ur_24)
R_130 = (South, North, dcur_24, 25)
S_131 = (33, West, dcur_32, inc_ur_39)
R_131 = (West, East, dcur_39, 40)
S_132 = (34, North, dcur_33, inc_ur_41)
R_132 = (North, South, dcur_41, 42)
S_133 = (34, East, dcur_33, inc_ur_34)
R_133 = (East, West, dcur_34, 35)
S_134 = (34, South, dcur_33, inc_ur_25)
R_134 = (South, North, dcur_25, 26)
S_135 = (34, West, dcur_33, inc_ur_32)
R_135 = (West, East, dcur_32, 33)
S_136 = (35, North, dcur_34, inc_ur_42)
R_136 = (North, South, dcur_42, 43)
S_137 = (35, East, dcur_34, inc_ur_35)
R_137 = (East, West, dcur_35, 36)
S_138 = (35, South, dcur_34, inc_ur_26)
R_138 = (South, North, dcur_26, 27)
S_139 = (35, West, dcur_34, inc_ur_33)
R_139 = (West, East, dcur_33, 34)
S_140 = (36, North, dcur_35, inc_ur_43)
R_140 = (North, South, dcur_43, 44)
S_141 = (36, East, dcur_35, inc_ur_36)
R_141 = (East, West, dcur_36, 37)
S_142 = (36, South, dcur_35, inc_ur_27)
R_142 = (South, North, dcur_27, 28)
S_143 = (36, West, dcur_35, inc_ur_34)
R_143 = (West, East, dcur_34, 35)
S_144 = (37, North, dcur_36, inc_ur_44)
R_144 = (North, South, dcur_44, 45)
S_145 = (37, East, dcur_36, inc_ur_37)
R_145 = (East, West, dcur_37, 38)
S_146 = (37, South, dcur_36, inc_ur_28)
R_146 = (South, North, dcur_28, 29)
S_147 = (37, West, dcur_36, inc_ur_35)
R_147 = (West, East, dcur_35, 36)
S_148 = (38, North, dcur_37, inc_ur_45)
R_148 = (North, South, dcur_45, 46)
S_149 = (38, East, dcur_37, inc_ur_38)
R_149 = (East, West, dcur_38, 39)
S_150 = (38, South, dcur_37, inc_ur_29)
R_150 = (South, North, dcur_29, 30)
S_151 = (38, West, dcur_37, inc_ur_36)
R_151 = (West, East, dcur_36, 37)
S_152 = (39, North, dcur_38, inc_ur_46)
R_152 = (North, South, dcur_46, 47)
S_153 = (39, East, dcur_38, inc_ur_39)
R_153 = (East, West, dcur_39, 40)
S_154 = (39, South, dcur_38, inc_ur_30)
R_154 = (South, North, dcur_30, 31)
S_155 = (39, West, dcur_38, inc_ur_37)
R_155 = (West, East, dcur_37, 38)
S_156 = (40, North, dcur_39, inc_ur_47)
R_156 = (North, South, dcur_47, 48)
S_157 = (40, East, dcur_39, inc_ur_32)
R_157 = (East, West, dcur_32, 33)
S_158 = (40, South, dcur_39, inc_ur_31)
R_158 = (South, North, dcur_31, 32)
S_159 = (40, West, dcur_39, inc_ur_38)
R_159 = (West, East, dcur_38, 39)
S_160 = (41, North, dcur_40, inc_ur_48)
R_160 = (North, South, dcur_48, 49)
S_161 = (41, East, dcur_40, inc_ur_41)
R_161 = (East, West, dcur_41, 42)
S_162 = (41, South, dcur_40, inc_ur_32)
R_162 = (South, North, dcur_32, 33)
S_163 = (41, West, dcur_40, inc_ur_47)
R_163 = (West, East, dcur_47, 48)
S_164 = (42, North, dcur_41, inc_ur_49)
R_164 = (North, South, dcur_49, 50)
S_165 = (42, East, dcur_41, inc_ur_42)
R_165 = (East, West, dcur_42, 43)
S_166 = (42, South, dcur_41, inc_ur_33)
R_166 = (South, North, dcur_33, 34)
S_167 = (42, West, dcur_41, inc_ur_40)
R_167 = (West, East, dcur_40, 41)
S_168 = (43, North, dcur_42, inc_ur_50)
R_168 = (North, South, dcur_50, 51)
S_169 = (43, East, dcur_42, inc_ur_43)
R_169 = (East, West, dcur_43, 44)
S_170 = (43, South, dcur_42, inc_ur_34)
R_170 = (South, North, dcur_34, 35)
S_171 = (43, West, dcur_42, inc_ur_41)
R_171 = (West, East, dcur_41, 42)
S_172 = (44, North, dcur_43, inc_ur_51)
R_172 = (North, South, dcur_51, 52)
S_173 = (44, East, dcur_43, inc_ur_44)
R_173 = (East, West, dcur_44, 45)
S_174 = (44, South, dcur_43, inc_ur_35)
R_174 = (South, North, dcur_35, 36)
S_175 = (44, West, dcur_43, inc_ur_42)
R_175 = (West, East, dcur_42, 43)
S_176 = (45, North, dcur_44, inc_ur_52)
R_176 = (North, South, dcur_52, 53)
S_177 = (45, East, dcur_44, inc_ur_45)
R_177 = (East, West, dcur_45, 46)
S_178 = (45, South, dcur_44, inc_ur_36)
R_178 = (South, North, dcur_36, 37)
S_179 = (45, West, dcur_44, inc_ur_43)
R_179 = (West, East, dcur_43, 44)
S_180 = (46, North, dcur_45, inc_ur_53)
R_180 = (North, South, dcur_53, 54)
S_181 = (46, East, dcur_45, inc_ur_46)
R_181 = (East, West, dcur_46, 47)
S_182 = (46, South, dcur_45, inc_ur_37)
R_182 = (South, North, dcur_37, 38)
S_183 = (46, West, dcur_45, inc_ur_44)
R_183 = (West, East, dcur_44, 45)
S_184 = (47, North, dcur_46, inc_ur_54)
R_184 = (North, South, dcur_54, 55)
S_185 = (47, East, dcur_46, inc_ur_47)
R_185 = (East, West, dcur_47, 48)
S_186 = (47, South, dcur_46, inc_ur_38)
R_186 = (South, North, dcur_38, 39)
S_187 = (47, West, dcur_46, inc_ur_45)
R_187 = (West, East, dcur_45, 46)
S_188 = (48, North, dcur_47, inc_ur_55)
R_188 = (North, South, dcur_55, 56)
S_189 = (48, East, dcur_47, inc_ur_40)
R_189 = (East, West, dcur_40, 41)
S_190 = (48, South, dcur_47, inc_ur_39)
R_190 = (South, North, dcur_39, 40)
S_191 = (48, West, dcur_47, inc_ur_46)
R_191 = (West, East, dcur_46, 47)
S_192 = (49, North, dcur_48, inc_ur_56)
R_192 = (North, South, dcur_56, 57)
S_193 = (49, East, dcur_48, inc_ur_49)
R_193 = (East, West, dcur_49, 50)
S_194 = (49, South, dcur_48, inc_ur_40)
R_194 = (South, North, dcur_40, 41)
S_195 = (49, West, dcur_48, inc_ur_55)
R_195 = (West, East, dcur_55, 56)
S_196 = (50, North, dcur_49, inc_ur_57)
R_196 = (North, South, dcur_57, 58)
S_197 = (50, East, dcur_49, inc_ur_50)
R_197 = (East, West, dcur_50, 51)
S_198 = (50, South, dcur_49, inc_ur_41)
R_198 = (South, North, dcur_41, 42)
S_199 = (50, West, dcur_49, inc_ur_48)
R_199 = (West, East, dcur_48, 49)
S_200 = (51, North, dcur_50, inc_ur_58)
R_200 = (North, South, dcur_58, 59)
S_201 = (51, East, dcur_50, inc_ur_51)
R_201 = (East, West, dcur_51, 52)
S_202 = (51, South, dcur_50, inc_ur_42)
R_202 = (South, North, dcur_42, 43)
S_203 = (51, West, dcur_50, inc_ur_49)
R_203 = (West, East, dcur_49, 50)
S_204 = (52, North, dcur_51, inc_ur_59)
R_204 = (North, South, dcur_59, 60)
S_205 = (52, East, dcur_51, inc_ur_52)
R_205 = (East, West, dcur_52, 53)
S_206 = (52, South, dcur_51, inc_ur_43)
R_206 = (South, North, dcur_43, 44)
S_207 = (52, West, dcur_51, inc_ur_50)
R_207 = (West, East, dcur_50, 51)
S_208 = (53, North, dcur_52, inc_ur_60)
R_208 = (North, South, dcur_60, 61)
S_209 = (53, East, dcur_52, inc_ur_53)
R_209 = (East, West, dcur_53, 54)
S_210 = (53, South, dcur_52, inc_ur_44)
R_210 = (South, North, dcur_44, 45)
S_211 = (53, West, dcur_52, inc_ur_51)
R_211 = (West, East, dcur_51, 52)
S_212 = (54, North, dcur_53, inc_ur_61)
R_212 = (North, South, dcur_61, 62)
S_213 = (54, East, dcur_53, inc_ur_54)
R_213 = (East, West, dcur_54, 55)
S_214 = (54, South, dcur_53, inc_ur_45)
R_214 = (South, North, dcur_45, 46)
S_215 = (54, West, dcur_53, inc_ur_52)
R_215 = (West, East, dcur_52, 53)
S_216 = (55, North, dcur_54, inc_ur_62)
R_216 = (North, South, dcur_62, 63)
S_217 = (55, East, dcur_54, inc_ur_55)
R_217 = (East, West, dcur_55, 56)
S_218 = (55, South, dcur_54, inc_ur_46)
R_218 = (South, North, dcur_46, 47)
S_219 = (55, West, dcur_54, inc_ur_53)
R_219 = (West, East, dcur_53, 54)
S_220 = (56, North, dcur_55, inc_ur_63)
R_220 = (North, South, dcur_63, 64)
S_221 = (56, East, dcur_55, inc_ur_48)
R_221 = (East, West, dcur_48, 49)
S_222 = (56, South, dcur_55, inc_ur_47)
R_222 = (South, North, dcur_47, 48)
S_223 = (56, West, dcur_55, inc_ur_54)
R_223 = (West, East, dcur_54, 55)
S_224 = (57, North, dcur_56, inc_ur_0)
R_224 = (North, South, dcur_0, 1)
S_225 = (57, East, dcur_56, inc_ur_57)
R_225 = (East, West, dcur_57, 58)
S_226 = (57, South, dcur_56, inc_ur_48)
R_226 = (South, North, dcur_48, 49)
S_227 = (57, West, dcur_56, inc_ur_63)
R_227 = (West, East, dcur_63, 64)
S_228 = (58, North, dcur_57, inc_ur_1)
R_228 = (North, South, dcur_1, 2)
S_229 = (58, East, dcur_57, inc_ur_58)
R_229 = (East, West, dcur_58, 59)
S_230 = (58, South, dcur_57, inc_ur_49)
R_230 = (South, North, dcur_49, 50)
S_231 = (58, West, dcur_57, inc_ur_56)
R_231 = (West, East, dcur_56, 57)
S_232 = (59, North, dcur_58, inc_ur_2)
R_232 = (North, South, dcur_2, 3)
S_233 = (59, East, dcur_58, inc_ur_59)
R_233 = (East, West, dcur_59, 60)
S_234 = (59, South, dcur_58, inc_ur_50)
R_234 = (South, North, dcur_50, 51)
S_235 = (59, West, dcur_58, inc_ur_57)
R_235 = (West, East, dcur_57, 58)
S_236 = (60, North, dcur_59, inc_ur_3)
R_236 = (North, South, dcur_3, 4)
S_237 = (60, East, dcur_59, inc_ur_60)
R_237 = (East, West, dcur_60, 61)
S_238 = (60, South, dcur_59, inc_ur_51)
R_238 = (South, North, dcur_51, 52)
S_239 = (60, West, dcur_59, inc_ur_58)
R_239 = (West, East, dcur_58, 59)
S_240 = (61, North, dcur_60, inc_ur_4)
R_240 = (North, South, dcur_4, 5)
S_241 = (61, East, dcur_60, inc_ur_61)
R_241 = (East, West, dcur_61, 62)
S_242 = (61, South, dcur_60, inc_ur_52)
R_242 = (South, North, dcur_52, 53)
S_243 = (61, West, dcur_60, inc_ur_59)
R_243 = (West, East, dcur_59, 60)
S_244 = (62, North, dcur_61, inc_ur_5)
R_244 = (North, South, dcur_5, 6)
S_245 = (62, East, dcur_61, inc_ur_62)
R_245 = (East, West, dcur_62, 63)
S_246 = (62, South, dcur_61, inc_ur_53)
R_246 = (South, North, dcur_53, 54)
S_247 = (62, West, dcur_61, inc_ur_60)
R_247 = (West, East, dcur_60, 61)
S_248 = (63, North, dcur_62, inc_ur_6)
R_248 = (North, South, dcur_6, 7)
S_249 = (63, East, dcur_62, inc_ur_63)
R_249 = (East, West, dcur_63, 64)
S_250 = (63, South, dcur_62, inc_ur_54)
R_250 = (South, North, dcur_54, 55)
S_251 = (63, West, dcur_62, inc_ur_61)
R_251 = (West, East, dcur_61, 62)
S_252 = (64, North, dcur_63, inc_ur_7)
R_252 = (North, South, dcur_7, 8)
S_253 = (64, East, dcur_63, inc_ur_56)
R_253 = (East, West, dcur_56, 57)
S_254 = (64, South, dcur_63, inc_ur_55)
R_254 = (South, North, dcur_55, 56)
S_255 = (64, West, dcur_63, inc_ur_62)
R_255 = (West, East, dcur_62, 63)
B_0 = (N0, N0, North, North, None)
B_16 = (N0, N0, North, South, rt_0_2)
B_1 = (N0, N1, North, East, None)
B_17 = (N0, N1, North, West, rt_1_1)
B_2 = (N0, N2, North, South, None)
B_18 = (N0, N2, North, North, rt_0_0)
B_3 = (N0, N3, North, West, None)
B_19 = (N0, N3, North, East, rt_7_1)
B_4 = (N1, N0, East, North, None)
B_20 = (N1, N0, East, South, rt_1_1)
B_5 = (N1, N1, East, East, None)
B_21 = (N1, N1, East, West, rt_2_0)
B_6 = (N1, N2, East, South, None)
B_22 = (N1, N2, East, North, rt_1_7)
B_7 = (N1, N3, East, West, None)
B_23 = (N1, N3, East, East, rt_0_0)
B_8 = (N2, N0, South, North, None)
B_24 = (N2, N0, South, South, rt_0_0)
B_9 = (N2, N1, South, East, None)
B_25 = (N2, N1, South, West, rt_1_7)
B_10 = (N2, N2, South, South, None)
B_26 = (N2, N2, South, North, rt_0_6)
B_11 = (N2, N3, South, West, None)
B_27 = (N2, N3, South, East, rt_7_7)
B_12 = (N3, N0, West, North, None)
B_28 = (N3, N0, West, South, rt_7_1)
B_13 = (N3, N1, West, East, None)
B_29 = (N3, N1, West, West, rt_0_0)
B_14 = (N3, N2, West, South, None)
B_30 = (N3, N2, West, North, rt_7_7)
B_15 = (N3, N3, West, West, None)
B_31 = (N3, N3, West, East, rt_6_0)
def sh2_0():
    if r2:
        if exr_2(rt_2_0):
            return 3
    if r6:
        if exr_6(rt_6_0):
            return 7
    if r9:
        if exr_9(rt_1_1):
            return 10
    if r15:
        if exr_15(rt_7_1):
            return 16
    if r16:
        if exr_16(rt_0_2):
            return 17
    if r48:
        if exr_48(rt_0_6):
            return 49
    if r57:
        if exr_57(rt_1_7):
            return 58
    if r63:
        if exr_63(rt_7_7):
            return 64
    return 0

def sh2_1():
    if r3:
        if exr_3(rt_2_0):
            return 4
    if r7:
        if exr_7(rt_6_0):
            return 8
    if r8:
        if exr_8(rt_7_1):
            return 9
    if r10:
        if exr_10(rt_1_1):
            return 11
    if r17:
        if exr_17(rt_0_2):
            return 18
    if r49:
        if exr_49(rt_0_6):
            return 50
    if r56:
        if exr_56(rt_7_7):
            return 57
    if r58:
        if exr_58(rt_1_7):
            return 59
    return 0

def sh2_2():
    if r4:
        if exr_4(rt_2_0):
            return 5
    if r9:
        if exr_9(rt_7_1):
            return 10
    if r11:
        if exr_11(rt_1_1):
            return 12
    if r18:
        if exr_18(rt_0_2):
            return 19
    if r50:
        if exr_50(rt_0_6):
            return 51
    if r57:
        if exr_57(rt_7_7):
            return 58
    if r59:
        if exr_59(rt_1_7):
            return 60
    return 0

def sh2_3():
    if r1:
        if exr_1(rt_6_0):
            return 2
    if r5:
        if exr_5(rt_2_0):
            return 6
    if r10:
        if exr_10(rt_7_1):
            return 11
    if r12:
        if exr_12(rt_1_1):
            return 13
    if r19:
        if exr_19(rt_0_2):
            return 20
    if r51:
        if exr_51(rt_0_6):
            return 52
    if r58:
        if exr_58(rt_7_7):
            return 59
    if r60:
        if exr_60(rt_1_7):
            return 61
    return 0

def sh2_4():
    if r2:
        if exr_2(rt_6_0):
            return 3
    if r6:
        if exr_6(rt_2_0):
            return 7
    if r11:
        if exr_11(rt_7_1):
            return 12
    if r13:
        if exr_13(rt_1_1):
            return 14
    if r20:
        if exr_20(rt_0_2):
            return 21
    if r52:
        if exr_52(rt_0_6):
            return 53
    if r59:
        if exr_59(rt_7_7):
            return 60
    if r61:
        if exr_61(rt_1_7):
            return 62
    return 0

def sh2_5():
    if r3:
        if exr_3(rt_6_0):
            return 4
    if r7:
        if exr_7(rt_2_0):
            return 8
    if r12:
        if exr_12(rt_7_1):
            return 13
    if r14:
        if exr_14(rt_1_1):
            return 15
    if r21:
        if exr_21(rt_0_2):
            return 22
    if r53:
        if exr_53(rt_0_6):
            return 54
    if r60:
        if exr_60(rt_7_7):
            return 61
    if r62:
        if exr_62(rt_1_7):
            return 63
    return 0

def sh2_6():
    if r4:
        if exr_4(rt_6_0):
            return 5
    if r13:
        if exr_13(rt_7_1):
            return 14
    if r15:
        if exr_15(rt_1_1):
            return 16
    if r22:
        if exr_22(rt_0_2):
            return 23
    if r54:
        if exr_54(rt_0_6):
            return 55
    if r61:
        if exr_61(rt_7_7):
            return 62
    if r63:
        if exr_63(rt_1_7):
            return 64
    return 0

def sh2_7():
    if r1:
        if exr_1(rt_2_0):
            return 2
    if r5:
        if exr_5(rt_6_0):
            return 6
    if r8:
        if exr_8(rt_1_1):
            return 9
    if r14:
        if exr_14(rt_7_1):
            return 15
    if r23:
        if exr_23(rt_0_2):
            return 24
    if r55:
        if exr_55(rt_0_6):
            return 56
    if r56:
        if exr_56(rt_1_7):
            return 57
    if r62:
        if exr_62(rt_7_7):
            return 63
    return 0

def sh2_8():
    if r1:
        if exr_1(rt_1_7):
            return 2
    if r7:
        if exr_7(rt_7_7):
            return 8
    if r10:
        if exr_10(rt_2_0):
            return 11
    if r14:
        if exr_14(rt_6_0):
            return 15
    if r17:
        if exr_17(rt_1_1):
            return 18
    if r23:
        if exr_23(rt_7_1):
            return 24
    if r24:
        if exr_24(rt_0_2):
            return 25
    if r56:
        if exr_56(rt_0_6):
            return 57
    return 0

def sh2_9():
    if r2:
        if exr_2(rt_1_7):
            return 3
    if r11:
        if exr_11(rt_2_0):
            return 12
    if r15:
        if exr_15(rt_6_0):
            return 16
    if r16:
        if exr_16(rt_7_1):
            return 17
    if r18:
        if exr_18(rt_1_1):
            return 19
    if r25:
        if exr_25(rt_0_2):
            return 26
    if r57:
        if exr_57(rt_0_6):
            return 58
    return 0

def sh2_10():
    if r1:
        if exr_1(rt_7_7):
            return 2
    if r3:
        if exr_3(rt_1_7):
            return 4
    if r8:
        if exr_8(rt_6_0):
            return 9
    if r12:
        if exr_12(rt_2_0):
            return 13
    if r17:
        if exr_17(rt_7_1):
            return 18
    if r19:
        if exr_19(rt_1_1):
            return 20
    if r26:
        if exr_26(rt_0_2):
            return 27
    if r58:
        if exr_58(rt_0_6):
            return 59
    return 0

def sh2_11():
    if r2:
        if exr_2(rt_7_7):
            return 3
    if r4:
        if exr_4(rt_1_7):
            return 5
    if r9:
        if exr_9(rt_6_0):
            return 10
    if r13:
        if exr_13(rt_2_0):
            return 14
    if r18:
        if exr_18(rt_7_1):
            return 19
    if r20:
        if exr_20(rt_1_1):
            return 21
    if r27:
        if exr_27(rt_0_2):
            return 28
    if r59:
        if exr_59(rt_0_6):
            return 60
    return 0

def sh2_12():
    if r3:
        if exr_3(rt_7_7):
            return 4
    if r5:
        if exr_5(rt_1_7):
            return 6
    if r10:
        if exr_10(rt_6_0):
            return 11
    if r14:
        if exr_14(rt_2_0):
            return 15
    if r19:
        if exr_19(rt_7_1):
            return 20
    if r21:
        if exr_21(rt_1_1):
            return 22
    if r28:
        if exr_28(rt_0_2):
            return 29
    if r60:
        if exr_60(rt_0_6):
            return 61
    return 0

def sh2_13():
    if r4:
        if exr_4(rt_7_7):
            return 5
    if r6:
        if exr_6(rt_1_7):
            return 7
    if r11:
        if exr_11(rt_6_0):
            return 12
    if r15:
        if exr_15(rt_2_0):
            return 16
    if r20:
        if exr_20(rt_7_1):
            return 21
    if r22:
        if exr_22(rt_1_1):
            return 23
    if r29:
        if exr_29(rt_0_2):
            return 30
    if r61:
        if exr_61(rt_0_6):
            return 62
    return 0

def sh2_14():
    if r5:
        if exr_5(rt_7_7):
            return 6
    if r7:
        if exr_7(rt_1_7):
            return 8
    if r8:
        if exr_8(rt_2_0):
            return 9
    if r12:
        if exr_12(rt_6_0):
            return 13
    if r21:
        if exr_21(rt_7_1):
            return 22
    if r23:
        if exr_23(rt_1_1):
            return 24
    if r30:
        if exr_30(rt_0_2):
            return 31
    if r62:
        if exr_62(rt_0_6):
            return 63
    return 0

def sh2_15():
    if r6:
        if exr_6(rt_7_7):
            return 7
    if r9:
        if exr_9(rt_2_0):
            return 10
    if r13:
        if exr_13(rt_6_0):
            return 14
    if r16:
        if exr_16(rt_1_1):
            return 17
    if r22:
        if exr_22(rt_7_1):
            return 23
    if r31:
        if exr_31(rt_0_2):
            return 32
    if r63:
        if exr_63(rt_0_6):
            return 64
    return 0

def sh2_16():
    if r9:
        if exr_9(rt_1_7):
            return 10
    if r15:
        if exr_15(rt_7_7):
            return 16
    if r18:
        if exr_18(rt_2_0):
            return 19
    if r22:
        if exr_22(rt_6_0):
            return 23
    if r25:
        if exr_25(rt_1_1):
            return 26
    if r31:
        if exr_31(rt_7_1):
            return 32
    if r32:
        if exr_32(rt_0_2):
            return 33
    return 0

def sh2_17():
    if r1:
        if exr_1(rt_0_6):
            return 2
    if r8:
        if exr_8(rt_7_7):
            return 9
    if r10:
        if exr_10(rt_1_7):
            return 11
    if r19:
        if exr_19(rt_2_0):
            return 20
    if r23:
        if exr_23(rt_6_0):
            return 24
    if r24:
        if exr_24(rt_7_1):
            return 25
    if r26:
        if exr_26(rt_1_1):
            return 27
    if r33:
        if exr_33(rt_0_2):
            return 34
    return 0

def sh2_18():
    if r2:
        if exr_2(rt_0_6):
            return 3
    if r9:
        if exr_9(rt_7_7):
            return 10
    if r11:
        if exr_11(rt_1_7):
            return 12
    if r16:
        if exr_16(rt_6_0):
            return 17
    if r20:
        if exr_20(rt_2_0):
            return 21
    if r25:
        if exr_25(rt_7_1):
            return 26
    if r27:
        if exr_27(rt_1_1):
            return 28
    if r34:
        if exr_34(rt_0_2):
            return 35
    return 0

def sh2_19():
    if r3:
        if exr_3(rt_0_6):
            return 4
    if r10:
        if exr_10(rt_7_7):
            return 11
    if r12:
        if exr_12(rt_1_7):
            return 13
    if r17:
        if exr_17(rt_6_0):
            return 18
    if r21:
        if exr_21(rt_2_0):
            return 22
    if r26:
        if exr_26(rt_7_1):
            return 27
    if r28:
        if exr_28(rt_1_1):
            return 29
    if r35:
        if exr_35(rt_0_2):
            return 36
    return 0

def sh2_20():
    if r4:
        if exr_4(rt_0_6):
            return 5
    if r11:
        if exr_11(rt_7_7):
            return 12
    if r13:
        if exr_13(rt_1_7):
            return 14
    if r18:
        if exr_18(rt_6_0):
            return 19
    if r22:
        if exr_22(rt_2_0):
            return 23
    if r27:
        if exr_27(rt_7_1):
            return 28
    if r29:
        if exr_29(rt_1_1):
            return 30
    if r36:
        if exr_36(rt_0_2):
            return 37
    return 0

def sh2_21():
    if r5:
        if exr_5(rt_0_6):
            return 6
    if r12:
        if exr_12(rt_7_7):
            return 13
    if r14:
        if exr_14(rt_1_7):
            return 15
    if r19:
        if exr_19(rt_6_0):
            return 20
    if r23:
        if exr_23(rt_2_0):
            return 24
    if r28:
        if exr_28(rt_7_1):
            return 29
    if r30:
        if exr_30(rt_1_1):
            return 31
    if r37:
        if exr_37(rt_0_2):
            return 38
    return 0

def sh2_22():
    if r6:
        if exr_6(rt_0_6):
            return 7
    if r13:
        if exr_13(rt_7_7):
            return 14
    if r15:
        if exr_15(rt_1_7):
            return 16
    if r16:
        if exr_16(rt_2_0):
            return 17
    if r20:
        if exr_20(rt_6_0):
            return 21
    if r29:
        if exr_29(rt_7_1):
            return 30
    if r31:
        if exr_31(rt_1_1):
            return 32
    if r38:
        if exr_38(rt_0_2):
            return 39
    return 0

def sh2_23():
    if r7:
        if exr_7(rt_0_6):
            return 8
    if r8:
        if exr_8(rt_1_7):
            return 9
    if r14:
        if exr_14(rt_7_7):
            return 15
    if r17:
        if exr_17(rt_2_0):
            return 18
    if r21:
        if exr_21(rt_6_0):
            return 22
    if r24:
        if exr_24(rt_1_1):
            return 25
    if r30:
        if exr_30(rt_7_1):
            return 31
    if r39:
        if exr_39(rt_0_2):
            return 40
    return 0

def sh2_24():
    if r8:
        if exr_8(rt_0_6):
            return 9
    if r17:
        if exr_17(rt_1_7):
            return 18
    if r23:
        if exr_23(rt_7_7):
            return 24
    if r26:
        if exr_26(rt_2_0):
            return 27
    if r30:
        if exr_30(rt_6_0):
            return 31
    if r33:
        if exr_33(rt_1_1):
            return 34
    if r39:
        if exr_39(rt_7_1):
            return 40
    if r40:
        if exr_40(rt_0_2):
            return 41
    return 0

def sh2_25():
    if r9:
        if exr_9(rt_0_6):
            return 10
    if r16:
        if exr_16(rt_7_7):
            return 17
    if r18:
        if exr_18(rt_1_7):
            return 19
    if r27:
        if exr_27(rt_2_0):
            return 28
    if r31:
        if exr_31(rt_6_0):
            return 32
    if r32:
        if exr_32(rt_7_1):
            return 33
    if r34:
        if exr_34(rt_1_1):
            return 35
    if r41:
        if exr_41(rt_0_2):
            return 42
    return 0

def sh2_26():
    if r10:
        if exr_10(rt_0_6):
            return 11
    if r17:
        if exr_17(rt_7_7):
            return 18
    if r19:
        if exr_19(rt_1_7):
            return 20
    if r24:
        if exr_24(rt_6_0):
            return 25
    if r28:
        if exr_28(rt_2_0):
            return 29
    if r33:
        if exr_33(rt_7_1):
            return 34
    if r35:
        if exr_35(rt_1_1):
            return 36
    if r42:
        if exr_42(rt_0_2):
            return 43
    return 0

def sh2_27():
    if r11:
        if exr_11(rt_0_6):
            return 12
    if r18:
        if exr_18(rt_7_7):
            return 19
    if r20:
        if exr_20(rt_1_7):
            return 21
    if r25:
        if exr_25(rt_6_0):
            return 26
    if r29:
        if exr_29(rt_2_0):
            return 30
    if r34:
        if exr_34(rt_7_1):
            return 35
    if r36:
        if exr_36(rt_1_1):
            return 37
    if r43:
        if exr_43(rt_0_2):
            return 44
    return 0

def sh2_28():
    if r12:
        if exr_12(rt_0_6):
            return 13
    if r19:
        if exr_19(rt_7_7):
            return 20
    if r21:
        if exr_21(rt_1_7):
            return 22
    if r26:
        if exr_26(rt_6_0):
            return 27
    if r30:
        if exr_30(rt_2_0):
            return 31
    if r35:
        if exr_35(rt_7_1):
            return 36
    if r37:
        if exr_37(rt_1_1):
            return 38
    if r44:
        if exr_44(rt_0_2):
            return 45
    return 0

def sh2_29():
    if r13:
        if exr_13(rt_0_6):
            return 14
    if r20:
        if exr_20(rt_7_7):
            return 21
    if r22:
        if exr_22(rt_1_7):
            return 23
    if r27:
        if exr_27(rt_6_0):
            return 28
    if r31:
        if exr_31(rt_2_0):
            return 32
    if r36:
        if exr_36(rt_7_1):
            return 37
    if r38:
        if exr_38(rt_1_1):
            return 39
    if r45:
        if exr_45(rt_0_2):
            return 46
    return 0

def sh2_30():
    if r14:
        if exr_14(rt_0_6):
            return 15
    if r21:
        if exr_21(rt_7_7):
            return 22
    if r23:
        if exr_23(rt_1_7):
            return 24
    if r24:
        if exr_24(rt_2_0):
            return 25
    if r28:
        if exr_28(rt_6_0):
            return 29
    if r37:
        if exr_37(rt_7_1):
            return 38
    if r39:
        if exr_39(rt_1_1):
            return 40
    if r46:
        if exr_46(rt_0_2):
            return 47
    return 0

def sh2_31():
    if r15:
        if exr_15(rt_0_6):
            return 16
    if r16:
        if exr_16(rt_1_7):
            return 17
    if r22:
        if exr_22(rt_7_7):
            return 23
    if r25:
        if exr_25(rt_2_0):
            return 26
    if r29:
        if exr_29(rt_6_0):
            return 30
    if r32:
        if exr_32(rt_1_1):
            return 33
    if r38:
        if exr_38(rt_7_1):
            return 39
    if r47:
        if exr_47(rt_0_2):
            return 48
    return 0

def sh2_32():
    if r16:
        if exr_16(rt_0_6):
            return 17
    if r25:
        if exr_25(rt_1_7):
            return 26
    if r31:
        if exr_31(rt_7_7):
            return 32
    if r34:
        if exr_34(rt_2_0):
            return 35
    if r38:
        if exr_38(rt_6_0):
            return 39
    if r41:
        if exr_41(rt_1_1):
            return 42
    if r47:
        if exr_47(rt_7_1):
            return 48
    if r48:
        if exr_48(rt_0_2):
            return 49
    return 0

def sh2_33():
    if r17:
        if exr_17(rt_0_6):
            return 18
    if r24:
        if exr_24(rt_7_7):
            return 25
    if r26:
        if exr_26(rt_1_7):
            return 27
    if r35:
        if exr_35(rt_2_0):
            return 36
    if r39:
        if exr_39(rt_6_0):
            return 40
    if r40:
        if exr_40(rt_7_1):
            return 41
    if r42:
        if exr_42(rt_1_1):
            return 43
    if r49:
        if exr_49(rt_0_2):
            return 50
    return 0

def sh2_34():
    if r18:
        if exr_18(rt_0_6):
            return 19
    if r25:
        if exr_25(rt_7_7):
            return 26
    if r27:
        if exr_27(rt_1_7):
            return 28
    if r32:
        if exr_32(rt_6_0):
            return 33
    if r36:
        if exr_36(rt_2_0):
            return 37
    if r41:
        if exr_41(rt_7_1):
            return 42
    if r43:
        if exr_43(rt_1_1):
            return 44
    if r50:
        if exr_50(rt_0_2):
            return 51
    return 0

def sh2_35():
    if r19:
        if exr_19(rt_0_6):
            return 20
    if r26:
        if exr_26(rt_7_7):
            return 27
    if r28:
        if exr_28(rt_1_7):
            return 29
    if r33:
        if exr_33(rt_6_0):
            return 34
    if r37:
        if exr_37(rt_2_0):
            return 38
    if r42:
        if exr_42(rt_7_1):
            return 43
    if r44:
        if exr_44(rt_1_1):
            return 45
    if r51:
        if exr_51(rt_0_2):
            return 52
    return 0

def sh2_36():
    if r20:
        if exr_20(rt_0_6):
            return 21
    if r27:
        if exr_27(rt_7_7):
            return 28
    if r29:
        if exr_29(rt_1_7):
            return 30
    if r34:
        if exr_34(rt_6_0):
            return 35
    if r38:
        if exr_38(rt_2_0):
            return 39
    if r43:
        if exr_43(rt_7_1):
            return 44
    if r45:
        if exr_45(rt_1_1):
            return 46
    if r52:
        if exr_52(rt_0_2):
            return 53
    return 0

def sh2_37():
    if r21:
        if exr_21(rt_0_6):
            return 22
    if r28:
        if exr_28(rt_7_7):
            return 29
    if r30:
        if exr_30(rt_1_7):
            return 31
    if r35:
        if exr_35(rt_6_0):
            return 36
    if r39:
        if exr_39(rt_2_0):
            return 40
    if r44:
        if exr_44(rt_7_1):
            return 45
    if r46:
        if exr_46(rt_1_1):
            return 47
    if r53:
        if exr_53(rt_0_2):
            return 54
    return 0

def sh2_38():
    if r22:
        if exr_22(rt_0_6):
            return 23
    if r29:
        if exr_29(rt_7_7):
            return 30
    if r31:
        if exr_31(rt_1_7):
            return 32
    if r32:
        if exr_32(rt_2_0):
            return 33
    if r36:
        if exr_36(rt_6_0):
            return 37
    if r45:
        if exr_45(rt_7_1):
            return 46
    if r47:
        if exr_47(rt_1_1):
            return 48
    if r54:
        if exr_54(rt_0_2):
            return 55
    return 0

def sh2_39():
    if r23:
        if exr_23(rt_0_6):
            return 24
    if r24:
        if exr_24(rt_1_7):
            return 25
    if r30:
        if exr_30(rt_7_7):
            return 31
    if r33:
        if exr_33(rt_2_0):
            return 34
    if r37:
        if exr_37(rt_6_0):
            return 38
    if r40:
        if exr_40(rt_1_1):
            return 41
    if r46:
        if exr_46(rt_7_1):
            return 47
    if r55:
        if exr_55(rt_0_2):
            return 56
    return 0

def sh2_40():
    if r24:
        if exr_24(rt_0_6):
            return 25
    if r33:
        if exr_33(rt_1_7):
            return 34
    if r39:
        if exr_39(rt_7_7):
            return 40
    if r42:
        if exr_42(rt_2_0):
            return 43
    if r46:
        if exr_46(rt_6_0):
            return 47
    if r49:
        if exr_49(rt_1_1):
            return 50
    if r55:
        if exr_55(rt_7_1):
            return 56
    if r56:
        if exr_56(rt_0_2):
            return 57
    return 0

def sh2_41():
    if r25:
        if exr_25(rt_0_6):
            return 26
    if r32:
        if exr_32(rt_7_7):
            return 33
    if r34:
        if exr_34(rt_1_7):
            return 35
    if r43:
        if exr_43(rt_2_0):
            return 44
    if r47:
        if exr_47(rt_6_0):
            return 48
    if r48:
        if exr_48(rt_7_1):
            return 49
    if r50:
        if exr_50(rt_1_1):
            return 51
    if r57:
        if exr_57(rt_0_2):
            return 58
    return 0

def sh2_42():
    if r26:
        if exr_26(rt_0_6):
            return 27
    if r33:
        if exr_33(rt_7_7):
            return 34
    if r35:
        if exr_35(rt_1_7):
            return 36
    if r40:
        if exr_40(rt_6_0):
            return 41
    if r44:
        if exr_44(rt_2_0):
            return 45
    if r49:
        if exr_49(rt_7_1):
            return 50
    if r51:
        if exr_51(rt_1_1):
            return 52
    if r58:
        if exr_58(rt_0_2):
            return 59
    return 0

def sh2_43():
    if r27:
        if exr_27(rt_0_6):
            return 28
    if r34:
        if exr_34(rt_7_7):
            return 35
    if r36:
        if exr_36(rt_1_7):
            return 37
    if r41:
        if exr_41(rt_6_0):
            return 42
    if r45:
        if exr_45(rt_2_0):
            return 46
    if r50:
        if exr_50(rt_7_1):
            return 51
    if r52:
        if exr_52(rt_1_1):
            return 53
    if r59:
        if exr_59(rt_0_2):
            return 60
    return 0

def sh2_44():
    if r28:
        if exr_28(rt_0_6):
            return 29
    if r35:
        if exr_35(rt_7_7):
            return 36
    if r37:
        if exr_37(rt_1_7):
            return 38
    if r42:
        if exr_42(rt_6_0):
            return 43
    if r46:
        if exr_46(rt_2_0):
            return 47
    if r51:
        if exr_51(rt_7_1):
            return 52
    if r53:
        if exr_53(rt_1_1):
            return 54
    if r60:
        if exr_60(rt_0_2):
            return 61
    return 0

def sh2_45():
    if r29:
        if exr_29(rt_0_6):
            return 30
    if r36:
        if exr_36(rt_7_7):
            return 37
    if r38:
        if exr_38(rt_1_7):
            return 39
    if r43:
        if exr_43(rt_6_0):
            return 44
    if r47:
        if exr_47(rt_2_0):
            return 48
    if r52:
        if exr_52(rt_7_1):
            return 53
    if r54:
        if exr_54(rt_1_1):
            return 55
    if r61:
        if exr_61(rt_0_2):
            return 62
    return 0

def sh2_46():
    if r30:
        if exr_30(rt_0_6):
            return 31
    if r37:
        if exr_37(rt_7_7):
            return 38
    if r39:
        if exr_39(rt_1_7):
            return 40
    if r40:
        if exr_40(rt_2_0):
            return 41
    if r44:
        if exr_44(rt_6_0):
            return 45
    if r53:
        if exr_53(rt_7_1):
            return 54
    if r55:
        if exr_55(rt_1_1):
            return 56
    if r62:
        if exr_62(rt_0_2):
            return 63
    return 0

def sh2_47():
    if r31:
        if exr_31(rt_0_6):
            return 32
    if r32:
        if exr_32(rt_1_7):
            return 33
    if r38:
        if exr_38(rt_7_7):
            return 39
    if r41:
        if exr_41(rt_2_0):
            return 42
    if r45:
        if exr_45(rt_6_0):
            return 46
    if r48:
        if exr_48(rt_1_1):
            return 49
    if r54:
        if exr_54(rt_7_1):
            return 55
    if r63:
        if exr_63(rt_0_2):
            return 64
    return 0

def sh2_48():
    if r32:
        if exr_32(rt_0_6):
            return 33
    if r41:
        if exr_41(rt_1_7):
            return 42
    if r47:
        if exr_47(rt_7_7):
            return 48
    if r50:
        if exr_50(rt_2_0):
            return 51
    if r54:
        if exr_54(rt_6_0):
            return 55
    if r57:
        if exr_57(rt_1_1):
            return 58
    if r63:
        if exr_63(rt_7_1):
            return 64
    return 0

def sh2_49():
    if r1:
        if exr_1(rt_0_2):
            return 2
    if r33:
        if exr_33(rt_0_6):
            return 34
    if r40:
        if exr_40(rt_7_7):
            return 41
    if r42:
        if exr_42(rt_1_7):
            return 43
    if r51:
        if exr_51(rt_2_0):
            return 52
    if r55:
        if exr_55(rt_6_0):
            return 56
    if r56:
        if exr_56(rt_7_1):
            return 57
    if r58:
        if exr_58(rt_1_1):
            return 59
    return 0

def sh2_50():
    if r2:
        if exr_2(rt_0_2):
            return 3
    if r34:
        if exr_34(rt_0_6):
            return 35
    if r41:
        if exr_41(rt_7_7):
            return 42
    if r43:
        if exr_43(rt_1_7):
            return 44
    if r48:
        if exr_48(rt_6_0):
            return 49
    if r52:
        if exr_52(rt_2_0):
            return 53
    if r57:
        if exr_57(rt_7_1):
            return 58
    if r59:
        if exr_59(rt_1_1):
            return 60
    return 0

def sh2_51():
    if r3:
        if exr_3(rt_0_2):
            return 4
    if r35:
        if exr_35(rt_0_6):
            return 36
    if r42:
        if exr_42(rt_7_7):
            return 43
    if r44:
        if exr_44(rt_1_7):
            return 45
    if r49:
        if exr_49(rt_6_0):
            return 50
    if r53:
        if exr_53(rt_2_0):
            return 54
    if r58:
        if exr_58(rt_7_1):
            return 59
    if r60:
        if exr_60(rt_1_1):
            return 61
    return 0

def sh2_52():
    if r4:
        if exr_4(rt_0_2):
            return 5
    if r36:
        if exr_36(rt_0_6):
            return 37
    if r43:
        if exr_43(rt_7_7):
            return 44
    if r45:
        if exr_45(rt_1_7):
            return 46
    if r50:
        if exr_50(rt_6_0):
            return 51
    if r54:
        if exr_54(rt_2_0):
            return 55
    if r59:
        if exr_59(rt_7_1):
            return 60
    if r61:
        if exr_61(rt_1_1):
            return 62
    return 0

def sh2_53():
    if r5:
        if exr_5(rt_0_2):
            return 6
    if r37:
        if exr_37(rt_0_6):
            return 38
    if r44:
        if exr_44(rt_7_7):
            return 45
    if r46:
        if exr_46(rt_1_7):
            return 47
    if r51:
        if exr_51(rt_6_0):
            return 52
    if r55:
        if exr_55(rt_2_0):
            return 56
    if r60:
        if exr_60(rt_7_1):
            return 61
    if r62:
        if exr_62(rt_1_1):
            return 63
    return 0

def sh2_54():
    if r6:
        if exr_6(rt_0_2):
            return 7
    if r38:
        if exr_38(rt_0_6):
            return 39
    if r45:
        if exr_45(rt_7_7):
            return 46
    if r47:
        if exr_47(rt_1_7):
            return 48
    if r48:
        if exr_48(rt_2_0):
            return 49
    if r52:
        if exr_52(rt_6_0):
            return 53
    if r61:
        if exr_61(rt_7_1):
            return 62
    if r63:
        if exr_63(rt_1_1):
            return 64
    return 0

def sh2_55():
    if r7:
        if exr_7(rt_0_2):
            return 8
    if r39:
        if exr_39(rt_0_6):
            return 40
    if r40:
        if exr_40(rt_1_7):
            return 41
    if r46:
        if exr_46(rt_7_7):
            return 47
    if r49:
        if exr_49(rt_2_0):
            return 50
    if r53:
        if exr_53(rt_6_0):
            return 54
    if r56:
        if exr_56(rt_1_1):
            return 57
    if r62:
        if exr_62(rt_7_1):
            return 63
    return 0

def sh2_56():
    if r1:
        if exr_1(rt_1_1):
            return 2
    if r7:
        if exr_7(rt_7_1):
            return 8
    if r8:
        if exr_8(rt_0_2):
            return 9
    if r40:
        if exr_40(rt_0_6):
            return 41
    if r49:
        if exr_49(rt_1_7):
            return 50
    if r55:
        if exr_55(rt_7_7):
            return 56
    if r58:
        if exr_58(rt_2_0):
            return 59
    if r62:
        if exr_62(rt_6_0):
            return 63
    return 0

def sh2_57():
    if r2:
        if exr_2(rt_1_1):
            return 3
    if r9:
        if exr_9(rt_0_2):
            return 10
    if r41:
        if exr_41(rt_0_6):
            return 42
    if r48:
        if exr_48(rt_7_7):
            return 49
    if r50:
        if exr_50(rt_1_7):
            return 51
    if r59:
        if exr_59(rt_2_0):
            return 60
    if r63:
        if exr_63(rt_6_0):
            return 64
    return 0

def sh2_58():
    if r1:
        if exr_1(rt_7_1):
            return 2
    if r3:
        if exr_3(rt_1_1):
            return 4
    if r10:
        if exr_10(rt_0_2):
            return 11
    if r42:
        if exr_42(rt_0_6):
            return 43
    if r49:
        if exr_49(rt_7_7):
            return 50
    if r51:
        if exr_51(rt_1_7):
            return 52
    if r56:
        if exr_56(rt_6_0):
            return 57
    if r60:
        if exr_60(rt_2_0):
            return 61
    return 0

def sh2_59():
    if r2:
        if exr_2(rt_7_1):
            return 3
    if r4:
        if exr_4(rt_1_1):
            return 5
    if r11:
        if exr_11(rt_0_2):
            return 12
    if r43:
        if exr_43(rt_0_6):
            return 44
    if r50:
        if exr_50(rt_7_7):
            return 51
    if r52:
        if exr_52(rt_1_7):
            return 53
    if r57:
        if exr_57(rt_6_0):
            return 58
    if r61:
        if exr_61(rt_2_0):
            return 62
    return 0

def sh2_60():
    if r3:
        if exr_3(rt_7_1):
            return 4
    if r5:
        if exr_5(rt_1_1):
            return 6
    if r12:
        if exr_12(rt_0_2):
            return 13
    if r44:
        if exr_44(rt_0_6):
            return 45
    if r51:
        if exr_51(rt_7_7):
            return 52
    if r53:
        if exr_53(rt_1_7):
            return 54
    if r58:
        if exr_58(rt_6_0):
            return 59
    if r62:
        if exr_62(rt_2_0):
            return 63
    return 0

def sh2_61():
    if r4:
        if exr_4(rt_7_1):
            return 5
    if r6:
        if exr_6(rt_1_1):
            return 7
    if r13:
        if exr_13(rt_0_2):
            return 14
    if r45:
        if exr_45(rt_0_6):
            return 46
    if r52:
        if exr_52(rt_7_7):
            return 53
    if r54:
        if exr_54(rt_1_7):
            return 55
    if r59:
        if exr_59(rt_6_0):
            return 60
    if r63:
        if exr_63(rt_2_0):
            return 64
    return 0

def sh2_62():
    if r5:
        if exr_5(rt_7_1):
            return 6
    if r7:
        if exr_7(rt_1_1):
            return 8
    if r14:
        if exr_14(rt_0_2):
            return 15
    if r46:
        if exr_46(rt_0_6):
            return 47
    if r53:
        if exr_53(rt_7_7):
            return 54
    if r55:
        if exr_55(rt_1_7):
            return 56
    if r56:
        if exr_56(rt_2_0):
            return 57
    if r60:
        if exr_60(rt_6_0):
            return 61
    return 0

def sh2_63():
    if r6:
        if exr_6(rt_7_1):
            return 7
    if r15:
        if exr_15(rt_0_2):
            return 16
    if r47:
        if exr_47(rt_0_6):
            return 48
    if r48:
        if exr_48(rt_1_7):
            return 49
    if r54:
        if exr_54(rt_7_7):
            return 55
    if r57:
        if exr_57(rt_2_0):
            return 58
    if r61:
        if exr_61(rt_6_0):
            return 62
    return 0

SH2 = (None, sh2_0, sh2_1, sh2_2, sh2_3, sh2_4, sh2_5, sh2_6, sh2_7, sh2_8, sh2_9, sh2_10, sh2_11, sh2_12, sh2_13, sh2_14, sh2_15, sh2_16, sh2_17, sh2_18, sh2_19, sh2_20, sh2_21, sh2_22, sh2_23, sh2_24, sh2_25, sh2_26, sh2_27, sh2_28, sh2_29, sh2_30, sh2_31, sh2_32, sh2_33, sh2_34, sh2_35, sh2_36, sh2_37, sh2_38, sh2_39, sh2_40, sh2_41, sh2_42, sh2_43, sh2_44, sh2_45, sh2_46, sh2_47, sh2_48, sh2_49, sh2_50, sh2_51, sh2_52, sh2_53, sh2_54, sh2_55, sh2_56, sh2_57, sh2_58, sh2_59, sh2_60, sh2_61, sh2_62, sh2_63)

def sh3_0():
    if r3:
        if exr_3(rt_3_0):
            return 4
    if r5:
        if exr_5(rt_5_0):
            return 6
    if r10:
        if exr_10(rt_2_1):
            return 11
    if r14:
        if exr_14(rt_6_1):
            return 15
    if r17:
        if exr_17(rt_1_2):
            return 18
    if r23:
        if exr_23(rt_7_2):
            return 24
    if r24:
        if exr_24(rt_0_3):
            return 25
    if r40:
        if exr_40(rt_0_5):
            return 41
    if r49:
        if exr_49(rt_1_6):
            return 50
    if r55:
        if exr_55(rt_7_6):
            return 56
    if r58:
        if exr_58(rt_2_7):
            return 59
    if r62:
        if exr_62(rt_6_7):
            return 63
    return 0

def sh3_1():
    if r4:
        if exr_4(rt_3_0):
            return 5
    if r6:
        if exr_6(rt_5_0):
            return 7
    if r11:
        if exr_11(rt_2_1):
            return 12
    if r15:
        if exr_15(rt_6_1):
            return 16
    if r16:
        if exr_16(rt_7_2):
            return 17
    if r18:
        if exr_18(rt_1_2):
            return 19
    if r25:
        if exr_25(rt_0_3):
            return 26
    if r41:
        if exr_41(rt_0_5):
            return 42
    if r48:
        if exr_48(rt_7_6):
            return 49
    if r50:
        if exr_50(rt_1_6):
            return 51
    if r59:
        if exr_59(rt_2_7):
            return 60
    if r63:
        if exr_63(rt_6_7):
            return 64
    return 0

def sh3_2():
    if r5:
        if exr_5(rt_3_0):
            return 6
    if r7:
        if exr_7(rt_5_0):
            return 8
    if r8:
        if exr_8(rt_6_1):
            return 9
    if r12:
        if exr_12(rt_2_1):
            return 13
    if r17:
        if exr_17(rt_7_2):
            return 18
    if r19:
        if exr_19(rt_1_2):
            return 20
    if r26:
        if exr_26(rt_0_3):
            return 27
    if r42:
        if exr_42(rt_0_5):
            return 43
    if r49:
        if exr_49(rt_7_6):
            return 50
    if r51:
        if exr_51(rt_1_6):
            return 52
    if r56:
        if exr_56(rt_6_7):
            return 57
    if r60:
        if exr_60(rt_2_7):
            return 61
    return 0

def sh3_3():
    if r6:
        if exr_6(rt_3_0):
            return 7
    if r9:
        if exr_9(rt_6_1):
            return 10
    if r13:
        if exr_13(rt_2_1):
            return 14
    if r18:
        if exr_18(rt_7_2):
            return 19
    if r20:
        if exr_20(rt_1_2):
            return 21
    if r27:
        if exr_27(rt_0_3):
            return 28
    if r43:
        if exr_43(rt_0_5):
            return 44
    if r50:
        if exr_50(rt_7_6):
            return 51
    if r52:
        if exr_52(rt_1_6):
            return 53
    if r57:
        if exr_57(rt_6_7):
            return 58
    if r61:
        if exr_61(rt_2_7):
            return 62
    return 0

def sh3_4():
    if r1:
        if exr_1(rt_5_0):
            return 2
    if r7:
        if exr_7(rt_3_0):
            return 8
    if r10:
        if exr_10(rt_6_1):
            return 11
    if r14:
        if exr_14(rt_2_1):
            return 15
    if r19:
        if exr_19(rt_7_2):
            return 20
    if r21:
        if exr_21(rt_1_2):
            return 22
    if r28:
        if exr_28(rt_0_3):
            return 29
    if r44:
        if exr_44(rt_0_5):
            return 45
    if r51:
        if exr_51(rt_7_6):
            return 52
    if r53:
        if exr_53(rt_1_6):
            return 54
    if r58:
        if exr_58(rt_6_7):
            return 59
    if r62:
        if exr_62(rt_2_7):
            return 63
    return 0

def sh3_5():
    if r2:
        if exr_2(rt_5_0):
            return 3
    if r11:
        if exr_11(rt_6_1):
            return 12
    if r15:
        if exr_15(rt_2_1):
            return 16
    if r20:
        if exr_20(rt_7_2):
            return 21
    if r22:
        if exr_22(rt_1_2):
            return 23
    if r29:
        if exr_29(rt_0_3):
            return 30
    if r45:
        if exr_45(rt_0_5):
            return 46
    if r52:
        if exr_52(rt_7_6):
            return 53
    if r54:
        if exr_54(rt_1_6):
            return 55
    if r59:
        if exr_59(rt_6_7):
            return 60
    if r63:
        if exr_63(rt_2_7):
            return 64
    return 0

def sh3_6():
    if r1:
        if exr_1(rt_3_0):
            return 2
    if r3:
        if exr_3(rt_5_0):
            return 4
    if r8:
        if exr_8(rt_2_1):
            return 9
    if r12:
        if exr_12(rt_6_1):
            return 13
    if r21:
        if exr_21(rt_7_2):
            return 22
    if r23:
        if exr_23(rt_1_2):
            return 24
    if r30:
        if exr_30(rt_0_3):
            return 31
    if r46:
        if exr_46(rt_0_5):
            return 47
    if r53:
        if exr_53(rt_7_6):
            return 54
    if r55:
        if exr_55(rt_1_6):
            return 56
    if r56:
        if exr_56(rt_2_7):
            return 57
    if r60:
        if exr_60(rt_6_7):
            return 61
    return 0

def sh3_7():
    if r2:
        if exr_2(rt_3_0):
            return 3
    if r4:
        if exr_4(rt_5_0):
            return 5
    if r9:
        if exr_9(rt_2_1):
            return 10
    if r13:
        if exr_13(rt_6_1):
            return 14
    if r16:
        if exr_16(rt_1_2):
            return 17
    if r22:
        if exr_22(rt_7_2):
            return 23
    if r31:
        if exr_31(rt_0_3):
            return 32
    if r47:
        if exr_47(rt_0_5):
            return 48
    if r48:
        if exr_48(rt_1_6):
            return 49
    if r54:
        if exr_54(rt_7_6):
            return 55
    if r57:
        if exr_57(rt_2_7):
            return 58
    if r61:
        if exr_61(rt_6_7):
            return 62
    return 0

def sh3_8():
    if r2:
        if exr_2(rt_2_7):
            return 3
    if r6:
        if exr_6(rt_6_7):
            return 7
    if r11:
        if exr_11(rt_3_0):
            return 12
    if r13:
        if exr_13(rt_5_0):
            return 14
    if r18:
        if exr_18(rt_2_1):
            return 19
    if r22:
        if exr_22(rt_6_1):
            return 23
    if r25:
        if exr_25(rt_1_2):
            return 26
    if r31:
        if exr_31(rt_7_2):
            return 32
    if r32:
        if exr_32(rt_0_3):
            return 33
    if r48:
        if exr_48(rt_0_5):
            return 49
    if r57:
        if exr_57(rt_1_6):
            return 58
    if r63:
        if exr_63(rt_7_6):
            return 64
    return 0

def sh3_9():
    if r3:
        if exr_3(rt_2_7):
            return 4
    if r7:
        if exr_7(rt_6_7):
            return 8
    if r12:
        if exr_12(rt_3_0):
            return 13
    if r14:
        if exr_14(rt_5_0):
            return 15
    if r19:
        if exr_19(rt_2_1):
            return 20
    if r23:
        if exr_23(rt_6_1):
            return 24
    if r24:
        if exr_24(rt_7_2):
            return 25
    if r26:
        if exr_26(rt_1_2):
            return 27
    if r33:
        if exr_33(rt_0_3):
            return 34
    if r49:
        if exr_49(rt_0_5):
            return 50
    if r56:
        if exr_56(rt_7_6):
            return 57
    if r58:
        if exr_58(rt_1_6):
            return 59
    return 0

def sh3_10():
    if r4:
        if exr_4(rt_2_7):
            return 5
    if r13:
        if exr_13(rt_3_0):
            return 14
    if r15:
        if exr_15(rt_5_0):
            return 16
    if r16:
        if exr_16(rt_6_1):
            return 17
    if r20:
        if exr_20(rt_2_1):
            return 21
    if r25:
        if exr_25(rt_7_2):
            return 26
    if r27:
        if exr_27(rt_1_2):
            return 28
    if r34:
        if exr_34(rt_0_3):
            return 35
    if r50:
        if exr_50(rt_0_5):
            return 51
    if r57:
        if exr_57(rt_7_6):
            return 58
    if r59:
        if exr_59(rt_1_6):
            return 60
    return 0

def sh3_11():
    if r1:
        if exr_1(rt_6_7):
            return 2
    if r5:
        if exr_5(rt_2_7):
            return 6
    if r8:
        if exr_8(rt_5_0):
            return 9
    if r14:
        if exr_14(rt_3_0):
            return 15
    if r17:
        if exr_17(rt_6_1):
            return 18
    if r21:
        if exr_21(rt_2_1):
            return 22
    if r26:
        if exr_26(rt_7_2):
            return 27
    if r28:
        if exr_28(rt_1_2):
            return 29
    if r35:
        if exr_35(rt_0_3):
            return 36
    if r51:
        if exr_51(rt_0_5):
            return 52
    if r58:
        if exr_58(rt_7_6):
            return 59
    if r60:
        if exr_60(rt_1_6):
            return 61
    return 0

def sh3_12():
    if r2:
        if exr_2(rt_6_7):
            return 3
    if r6:
        if exr_6(rt_2_7):
            return 7
    if r9:
        if exr_9(rt_5_0):
            return 10
    if r15:
        if exr_15(rt_3_0):
            return 16
    if r18:
        if exr_18(rt_6_1):
            return 19
    if r22:
        if exr_22(rt_2_1):
            return 23
    if r27:
        if exr_27(rt_7_2):
            return 28
    if r29:
        if exr_29(rt_1_2):
            return 30
    if r36:
        if exr_36(rt_0_3):
            return 37
    if r52:
        if exr_52(rt_0_5):
            return 53
    if r59:
        if exr_59(rt_7_6):
            return 60
    if r61:
        if exr_61(rt_1_6):
            return 62
    return 0

def sh3_13():
    if r3:
        if exr_3(rt_6_7):
            return 4
    if r7:
        if exr_7(rt_2_7):
            return 8
    if r8:
        if exr_8(rt_3_0):
            return 9
    if r10:
        if exr_10(rt_5_0):
            return 11
    if r19:
        if exr_19(rt_6_1):
            return 20
    if r23:
        if exr_23(rt_2_1):
            return 24
    if r28:
        if exr_28(rt_7_2):
            return 29
    if r30:
        if exr_30(rt_1_2):
            return 31
    if r37:
        if exr_37(rt_0_3):
            return 38
    if r53:
        if exr_53(rt_0_5):
            return 54
    if r60:
        if exr_60(rt_7_6):
            return 61
    if r62:
        if exr_62(rt_1_6):
            return 63
    return 0

def sh3_14():
    if r4:
        if exr_4(rt_6_7):
            return 5
    if r9:
        if exr_9(rt_3_0):
            return 10
    if r11:
        if exr_11(rt_5_0):
            return 12
    if r16:
        if exr_16(rt_2_1):
            return 17
    if r20:
        if exr_20(rt_6_1):
            return 21
    if r29:
        if exr_29(rt_7_2):
            return 30
    if r31:
        if exr_31(rt_1_2):
            return 32
    if r38:
        if exr_38(rt_0_3):
            return 39
    if r54:
        if exr_54(rt_0_5):
            return 55
    if r61:
        if exr_61(rt_7_6):
            return 62
    if r63:
        if exr_63(rt_1_6):
            return 64
    return 0

def sh3_15():
    if r1:
        if exr_1(rt_2_7):
            return 2
    if r5:
        if exr_5(rt_6_7):
            return 6
    if r10:
        if exr_10(rt_3_0):
            return 11
    if r12:
        if exr_12(rt_5_0):
            return 13
    if r17:
        if exr_17(rt_2_1):
            return 18
    if r21:
        if exr_21(rt_6_1):
            return 22
    if r24:
        if exr_24(rt_1_2):
            return 25
    if r30:
        if exr_30(rt_7_2):
            return 31
    if r39:
        if exr_39(rt_0_3):
            return 40
    if r55:
        if exr_55(rt_0_5):
            return 56
    if r56:
        if exr_56(rt_1_6):
            return 57
    if r62:
        if exr_62(rt_7_6):
            return 63
    return 0

def sh3_16():
    if r1:
        if exr_1(rt_1_6):
            return 2
    if r7:
        if exr_7(rt_7_6):
            return 8
    if r10:
        if exr_10(rt_2_7):
            return 11
    if r14:
        if exr_14(rt_6_7):
            return 15
    if r19:
        if exr_19(rt_3_0):
            return 20
    if r21:
        if exr_21(rt_5_0):
            return 22
    if r26:
        if exr_26(rt_2_1):
            return 27
    if r30:
        if exr_30(rt_6_1):
            return 31
    if r33:
        if exr_33(rt_1_2):
            return 34
    if r39:
        if exr_39(rt_7_2):
            return 40
    if r40:
        if exr_40(rt_0_3):
            return 41
    if r56:
        if exr_56(rt_0_5):
            return 57
    return 0

def sh3_17():
    if r2:
        if exr_2(rt_1_6):
            return 3
    if r11:
        if exr_11(rt_2_7):
            return 12
    if r15:
        if exr_15(rt_6_7):
            return 16
    if r20:
        if exr_20(rt_3_0):
            return 21
    if r22:
        if exr_22(rt_5_0):
            return 23
    if r27:
        if exr_27(rt_2_1):
            return 28
    if r31:
        if exr_31(rt_6_1):
            return 32
    if r32:
        if exr_32(rt_7_2):
            return 33
    if r34:
        if exr_34(rt_1_2):
            return 35
    if r41:
        if exr_41(rt_0_3):
            return 42
    if r57:
        if exr_57(rt_0_5):
            return 58
    return 0

def sh3_18():
    if r1:
        if exr_1(rt_7_6):
            return 2
    if r3:
        if exr_3(rt_1_6):
            return 4
    if r8:
        if exr_8(rt_6_7):
            return 9
    if r12:
        if exr_12(rt_2_7):
            return 13
    if r21:
        if exr_21(rt_3_0):
            return 22
    if r23:
        if exr_23(rt_5_0):
            return 24
    if r24:
        if exr_24(rt_6_1):
            return 25
    if r28:
        if exr_28(rt_2_1):
            return 29
    if r33:
        if exr_33(rt_7_2):
            return 34
    if r35:
        if exr_35(rt_1_2):
            return 36
    if r42:
        if exr_42(rt_0_3):
            return 43
    if r58:
        if exr_58(rt_0_5):
            return 59
    return 0

def sh3_19():
    if r2:
        if exr_2(rt_7_6):
            return 3
    if r4:
        if exr_4(rt_1_6):
            return 5
    if r9:
        if exr_9(rt_6_7):
            return 10
    if r13:
        if exr_13(rt_2_7):
            return 14
    if r16:
        if exr_16(rt_5_0):
            return 17
    if r22:
        if exr_22(rt_3_0):
            return 23
    if r25:
        if exr_25(rt_6_1):
            return 26
    if r29:
        if exr_29(rt_2_1):
            return 30
    if r34:
        if exr_34(rt_7_2):
            return 35
    if r36:
        if exr_36(rt_1_2):
            return 37
    if r43:
        if exr_43(rt_0_3):
            return 44
    if r59:
        if exr_59(rt_0_5):
            return 60
    return 0

def sh3_20():
    if r3:
        if exr_3(rt_7_6):
            return 4
    if r5:
        if exr_5(rt_1_6):
            return 6
    if r10:
        if exr_10(rt_6_7):
            return 11
    if r14:
        if exr_14(rt_2_7):
            return 15
    if r17:
        if exr_17(rt_5_0):
            return 18
    if r23:
        if exr_23(rt_3_0):
            return 24
    if r26:
        if exr_26(rt_6_1):
            return 27
    if r30:
        if exr_30(rt_2_1):
            return 31
    if r35:
        if exr_35(rt_7_2):
            return 36
    if r37:
        if exr_37(rt_1_2):
            return 38
    if r44:
        if exr_44(rt_0_3):
            return 45
    if r60:
        if exr_60(rt_0_5):
            return 61
    return 0

def sh3_21():
    if r4:
        if exr_4(rt_7_6):
            return 5
    if r6:
        if exr_6(rt_1_6):
            return 7
    if r11:
        if exr_11(rt_6_7):
            return 12
    if r15:
        if exr_15(rt_2_7):
            return 16
    if r16:
        if exr_16(rt_3_0):
            return 17
    if r18:
        if exr_18(rt_5_0):
            return 19
    if r27:
        if exr_27(rt_6_1):
            return 28
    if r31:
        if exr_31(rt_2_1):
            return 32
    if r36:
        if exr_36(rt_7_2):
            return 37
    if r38:
        if exr_38(rt_1_2):
            return 39
    if r45:
        if exr_45(rt_0_3):
            return 46
    if r61:
        if exr_61(rt_0_5):
            return 62
    return 0

def sh3_22():
    if r5:
        if exr_5(rt_7_6):
            return 6
    if r7:
        if exr_7(rt_1_6):
            return 8
    if r8:
        if exr_8(rt_2_7):
            return 9
    if r12:
        if exr_12(rt_6_7):
            return 13
    if r17:
        if exr_17(rt_3_0):
            return 18
    if r19:
        if exr_19(rt_5_0):
            return 20
    if r24:
        if exr_24(rt_2_1):
            return 25
    if r28:
        if exr_28(rt_6_1):
            return 29
    if r37:
        if exr_37(rt_7_2):
            return 38
    if r39:
        if exr_39(rt_1_2):
            return 40
    if r46:
        if exr_46(rt_0_3):
            return 47
    if r62:
        if exr_62(rt_0_5):
            return 63
    return 0

def sh3_23():
    if r6:
        if exr_6(rt_7_6):
            return 7
    if r9:
        if exr_9(rt_2_7):
            return 10
    if r13:
        if exr_13(rt_6_7):
            return 14
    if r18:
        if exr_18(rt_3_0):
            return 19
    if r20:
        if exr_20(rt_5_0):
            return 21
    if r25:
        if exr_25(rt_2_1):
            return 26
    if r29:
        if exr_29(rt_6_1):
            return 30
    if r32:
        if exr_32(rt_1_2):
            return 33
    if r38:
        if exr_38(rt_7_2):
            return 39
    if r47:
        if exr_47(rt_0_3):
            return 48
    if r63:
        if exr_63(rt_0_5):
            return 64
    return 0

def sh3_24():
    if r9:
        if exr_9(rt_1_6):
            return 10
    if r15:
        if exr_15(rt_7_6):
            return 16
    if r18:
        if exr_18(rt_2_7):
            return 19
    if r22:
        if exr_22(rt_6_7):
            return 23
    if r27:
        if exr_27(rt_3_0):
            return 28
    if r29:
        if exr_29(rt_5_0):
            return 30
    if r34:
        if exr_34(rt_2_1):
            return 35
    if r38:
        if exr_38(rt_6_1):
            return 39
    if r41:
        if exr_41(rt_1_2):
            return 42
    if r47:
        if exr_47(rt_7_2):
            return 48
    if r48:
        if exr_48(rt_0_3):
            return 49
    return 0

def sh3_25():
    if r1:
        if exr_1(rt_0_5):
            return 2
    if r8:
        if exr_8(rt_7_6):
            return 9
    if r10:
        if exr_10(rt_1_6):
            return 11
    if r19:
        if exr_19(rt_2_7):
            return 20
    if r23:
        if exr_23(rt_6_7):
            return 24
    if r28:
        if exr_28(rt_3_0):
            return 29
    if r30:
        if exr_30(rt_5_0):
            return 31
    if r35:
        if exr_35(rt_2_1):
            return 36
    if r39:
        if exr_39(rt_6_1):
            return 40
    if r40:
        if exr_40(rt_7_2):
            return 41
    if r42:
        if exr_42(rt_1_2):
            return 43
    if r49:
        if exr_49(rt_0_3):
            return 50
    return 0

def sh3_26():
    if r2:
        if exr_2(rt_0_5):
            return 3
    if r9:
        if exr_9(rt_7_6):
            return 10
    if r11:
        if exr_11(rt_1_6):
            return 12
    if r16:
        if exr_16(rt_6_7):
            return 17
    if r20:
        if exr_20(rt_2_7):
            return 21
    if r29:
        if exr_29(rt_3_0):
            return 30
    if r31:
        if exr_31(rt_5_0):
            return 32
    if r32:
        if exr_32(rt_6_1):
            return 33
    if r36:
        if exr_36(rt_2_1):
            return 37
    if r41:
        if exr_41(rt_7_2):
            return 42
    if r43:
        if exr_43(rt_1_2):
            return 44
    if r50:
        if exr_50(rt_0_3):
            return 51
    return 0

def sh3_27():
    if r3:
        if exr_3(rt_0_5):
            return 4
    if r10:
        if exr_10(rt_7_6):
            return 11
    if r12:
        if exr_12(rt_1_6):
            return 13
    if r17:
        if exr_17(rt_6_7):
            return 18
    if r21:
        if exr_21(rt_2_7):
            return 22
    if r24:
        if exr_24(rt_5_0):
            return 25
    if r30:
        if exr_30(rt_3_0):
            return 31
    if r33:
        if exr_33(rt_6_1):
            return 34
    if r37:
        if exr_37(rt_2_1):
            return 38
    if r42:
        if exr_42(rt_7_2):
            return 43
    if r44:
        if exr_44(rt_1_2):
            return 45
    if r51:
        if exr_51(rt_0_3):
            return 52
    return 0

def sh3_28():
    if r4:
        if exr_4(rt_0_5):
            return 5
    if r11:
        if exr_11(rt_7_6):
            return 12
    if r13:
        if exr_13(rt_1_6):
            return 14
    if r18:
        if exr_18(rt_6_7):
            return 19
    if r22:
        if exr_22(rt_2_7):
            return 23
    if r25:
        if exr_25(rt_5_0):
            return 26
    if r31:
        if exr_31(rt_3_0):
            return 32
    if r34:
        if exr_34(rt_6_1):
            return 35
    if r38:
        if exr_38(rt_2_1):
            return 39
    if r43:
        if exr_43(rt_7_2):
            return 44
    if r45:
        if exr_45(rt_1_2):
            return 46
    if r52:
        if exr_52(rt_0_3):
            return 53
    return 0

def sh3_29():
    if r5:
        if exr_5(rt_0_5):
            return 6
    if r12:
        if exr_12(rt_7_6):
            return 13
    if r14:
        if exr_14(rt_1_6):
            return 15
    if r19:
        if exr_19(rt_6_7):
            return 20
    if r23:
        if exr_23(rt_2_7):
            return 24
    if r24:
        if exr_24(rt_3_0):
            return 25
    if r26:
        if exr_26(rt_5_0):
            return 27
    if r35:
        if exr_35(rt_6_1):
            return 36
    if r39:
        if exr_39(rt_2_1):
            return 40
    if r44:
        if exr_44(rt_7_2):
            return 45
    if r46:
        if exr_46(rt_1_2):
            return 47
    if r53:
        if exr_53(rt_0_3):
            return 54
    return 0

def sh3_30():
    if r6:
        if exr_6(rt_0_5):
            return 7
    if r13:
        if exr_13(rt_7_6):
            return 14
    if r15:
        if exr_15(rt_1_6):
            return 16
    if r16:
        if exr_16(rt_2_7):
            return 17
    if r20:
        if exr_20(rt_6_7):
            return 21
    if r25:
        if exr_25(rt_3_0):
            return 26
    if r27:
        if exr_27(rt_5_0):
            return 28
    if r32:
        if exr_32(rt_2_1):
            return 33
    if r36:
        if exr_36(rt_6_1):
            return 37
    if r45:
        if exr_45(rt_7_2):
            return 46
    if r47:
        if exr_47(rt_1_2):
            return 48
    if r54:
        if exr_54(rt_0_3):
            return 55
    return 0

def sh3_31():
    if r7:
        if exr_7(rt_0_5):
            return 8
    if r8:
        if exr_8(rt_1_6):
            return 9
    if r14:
        if exr_14(rt_7_6):
            return 15
    if r17:
        if exr_17(rt_2_7):
            return 18
    if r21:
        if exr_21(rt_6_7):
            return 22
    if r26:
        if exr_26(rt_3_0):
            return 27
    if r28:
        if exr_28(rt_5_0):
            return 29
    if r33:
        if exr_33(rt_2_1):
            return 34
    if r37:
        if exr_37(rt_6_1):
            return 38
    if r40:
        if exr_40(rt_1_2):
            return 41
    if r46:
        if exr_46(rt_7_2):
            return 47
    if r55:
        if exr_55(rt_0_3):
            return 56
    return 0

def sh3_32():
    if r8:
        if exr_8(rt_0_5):
            return 9
    if r17:
        if exr_17(rt_1_6):
            return 18
    if r23:
        if exr_23(rt_7_6):
            return 24
    if r26:
        if exr_26(rt_2_7):
            return 27
    if r30:
        if exr_30(rt_6_7):
            return 31
    if r35:
        if exr_35(rt_3_0):
            return 36
    if r37:
        if exr_37(rt_5_0):
            return 38
    if r42:
        if exr_42(rt_2_1):
            return 43
    if r46:
        if exr_46(rt_6_1):
            return 47
    if r49:
        if exr_49(rt_1_2):
            return 50
    if r55:
        if exr_55(rt_7_2):
            return 56
    if r56:
        if exr_56(rt_0_3):
            return 57
    return 0

def sh3_33():
    if r9:
        if exr_9(rt_0_5):
            return 10
    if r16:
        if exr_16(rt_7_6):
            return 17
    if r18:
        if exr_18(rt_1_6):
            return 19
    if r27:
        if exr_27(rt_2_7):
            return 28
    if r31:
        if exr_31(rt_6_7):
            return 32
    if r36:
        if exr_36(rt_3_0):
            return 37
    if r38:
        if exr_38(rt_5_0):
            return 39
    if r43:
        if exr_43(rt_2_1):
            return 44
    if r47:
        if exr_47(rt_6_1):
            return 48
    if r48:
        if exr_48(rt_7_2):
            return 49
    if r50:
        if exr_50(rt_1_2):
            return 51
    if r57:
        if exr_57(rt_0_3):
            return 58
    return 0

def sh3_34():
    if r10:
        if exr_10(rt_0_5):
            return 11
    if r17:
        if exr_17(rt_7_6):
            return 18
    if r19:
        if exr_19(rt_1_6):
            return 20
    if r24:
        if exr_24(rt_6_7):
            return 25
    if r28:
        if exr_28(rt_2_7):
            return 29
    if r37:
        if exr_37(rt_3_0):
            return 38
    if r39:
        if exr_39(rt_5_0):
            return 40
    if r40:
        if exr_40(rt_6_1):
            return 41
    if r44:
        if exr_44(rt_2_1):
            return 45
    if r49:
        if exr_49(rt_7_2):
            return 50
    if r51:
        if exr_51(rt_1_2):
            return 52
    if r58:
        if exr_58(rt_0_3):
            return 59
    return 0

def sh3_35():
    if r11:
        if exr_11(rt_0_5):
            return 12
    if r18:
        if exr_18(rt_7_6):
            return 19
    if r20:
        if exr_20(rt_1_6):
            return 21
    if r25:
        if exr_25(rt_6_7):
            return 26
    if r29:
        if exr_29(rt_2_7):
            return 30
    if r32:
        if exr_32(rt_5_0):
            return 33
    if r38:
        if exr_38(rt_3_0):
            return 39
    if r41:
        if exr_41(rt_6_1):
            return 42
    if r45:
        if exr_45(rt_2_1):
            return 46
    if r50:
        if exr_50(rt_7_2):
            return 51
    if r52:
        if exr_52(rt_1_2):
            return 53
    if r59:
        if exr_59(rt_0_3):
            return 60
    return 0

def sh3_36():
    if r12:
        if exr_12(rt_0_5):
            return 13
    if r19:
        if exr_19(rt_7_6):
            return 20
    if r21:
        if exr_21(rt_1_6):
            return 22
    if r26:
        if exr_26(rt_6_7):
            return 27
    if r30:
        if exr_30(rt_2_7):
            return 31
    if r33:
        if exr_33(rt_5_0):
            return 34
    if r39:
        if exr_39(rt_3_0):
            return 40
    if r42:
        if exr_42(rt_6_1):
            return 43
    if r46:
        if exr_46(rt_2_1):
            return 47
    if r51:
        if exr_51(rt_7_2):
            return 52
    if r53:
        if exr_53(rt_1_2):
            return 54
    if r60:
        if exr_60(rt_0_3):
            return 61
    return 0

def sh3_37():
    if r13:
        if exr_13(rt_0_5):
            return 14
    if r20:
        if exr_20(rt_7_6):
            return 21
    if r22:
        if exr_22(rt_1_6):
            return 23
    if r27:
        if exr_27(rt_6_7):
            return 28
    if r31:
        if exr_31(rt_2_7):
            return 32
    if r32:
        if exr_32(rt_3_0):
            return 33
    if r34:
        if exr_34(rt_5_0):
            return 35
    if r43:
        if exr_43(rt_6_1):
            return 44
    if r47:
        if exr_47(rt_2_1):
            return 48
    if r52:
        if exr_52(rt_7_2):
            return 53
    if r54:
        if exr_54(rt_1_2):
            return 55
    if r61:
        if exr_61(rt_0_3):
            return 62
    return 0

def sh3_38():
    if r14:
        if exr_14(rt_0_5):
            return 15
    if r21:
        if exr_21(rt_7_6):
            return 22
    if r23:
        if exr_23(rt_1_6):
            return 24
    if r24:
        if exr_24(rt_2_7):
            return 25
    if r28:
        if exr_28(rt_6_7):
            return 29
    if r33:
        if exr_33(rt_3_0):
            return 34
    if r35:
        if exr_35(rt_5_0):
            return 36
    if r40:
        if exr_40(rt_2_1):
            return 41
    if r44:
        if exr_44(rt_6_1):
            return 45
    if r53:
        if exr_53(rt_7_2):
            return 54
    if r55:
        if exr_55(rt_1_2):
            return 56
    if r62:
        if exr_62(rt_0_3):
            return 63
    return 0

def sh3_39():
    if r15:
        if exr_15(rt_0_5):
            return 16
    if r16:
        if exr_16(rt_1_6):
            return 17
    if r22:
        if exr_22(rt_7_6):
            return 23
    if r25:
        if exr_25(rt_2_7):
            return 26
    if r29:
        if exr_29(rt_6_7):
            return 30
    if r34:
        if exr_34(rt_3_0):
            return 35
    if r36:
        if exr_36(rt_5_0):
            return 37
    if r41:
        if exr_41(rt_2_1):
            return 42
    if r45:
        if exr_45(rt_6_1):
            return 46
    if r48:
        if exr_48(rt_1_2):
            return 49
    if r54:
        if exr_54(rt_7_2):
            return 55
    if r63:
        if exr_63(rt_0_3):
            return 64
    return 0

def sh3_40():
    if r16:
        if exr_16(rt_0_5):
            return 17
    if r25:
        if exr_25(rt_1_6):
            return 26
    if r31:
        if exr_31(rt_7_6):
            return 32
    if r34:
        if exr_34(rt_2_7):
            return 35
    if r38:
        if exr_38(rt_6_7):
            return 39
    if r43:
        if exr_43(rt_3_0):
            return 44
    if r45:
        if exr_45(rt_5_0):
            return 46
    if r50:
        if exr_50(rt_2_1):
            return 51
    if r54:
        if exr_54(rt_6_1):
            return 55
    if r57:
        if exr_57(rt_1_2):
            return 58
    if r63:
        if exr_63(rt_7_2):
            return 64
    return 0

def sh3_41():
    if r1:
        if exr_1(rt_0_3):
            return 2
    if r17:
        if exr_17(rt_0_5):
            return 18
    if r24:
        if exr_24(rt_7_6):
            return 25
    if r26:
        if exr_26(rt_1_6):
            return 27
    if r35:
        if exr_35(rt_2_7):
            return 36
    if r39:
        if exr_39(rt_6_7):
            return 40
    if r44:
        if exr_44(rt_3_0):
            return 45
    if r46:
        if exr_46(rt_5_0):
            return 47
    if r51:
        if exr_51(rt_2_1):
            return 52
    if r55:
        if exr_55(rt_6_1):
            return 56
    if r56:
        if exr_56(rt_7_2):
            return 57
    if r58:
        if exr_58(rt_1_2):
            return 59
    return 0

def sh3_42():
    if r2:
        if exr_2(rt_0_3):
            return 3
    if r18:
        if exr_18(rt_0_5):
            return 19
    if r25:
        if exr_25(rt_7_6):
            return 26
    if r27:
        if exr_27(rt_1_6):
            return 28
    if r32:
        if exr_32(rt_6_7):
            return 33
    if r36:
        if exr_36(rt_2_7):
            return 37
    if r45:
        if exr_45(rt_3_0):
            return 46
    if r47:
        if exr_47(rt_5_0):
            return 48
    if r48:
        if exr_48(rt_6_1):
            return 49
    if r52:
        if exr_52(rt_2_1):
            return 53
    if r57:
        if exr_57(rt_7_2):
            return 58
    if r59:
        if exr_59(rt_1_2):
            return 60
    return 0

def sh3_43():
    if r3:
        if exr_3(rt_0_3):
            return 4
    if r19:
        if exr_19(rt_0_5):
            return 20
    if r26:
        if exr_26(rt_7_6):
            return 27
    if r28:
        if exr_28(rt_1_6):
            return 29
    if r33:
        if exr_33(rt_6_7):
            return 34
    if r37:
        if exr_37(rt_2_7):
            return 38
    if r40:
        if exr_40(rt_5_0):
            return 41
    if r46:
        if exr_46(rt_3_0):
            return 47
    if r49:
        if exr_49(rt_6_1):
            return 50
    if r53:
        if exr_53(rt_2_1):
            return 54
    if r58:
        if exr_58(rt_7_2):
            return 59
    if r60:
        if exr_60(rt_1_2):
            return 61
    return 0

def sh3_44():
    if r4:
        if exr_4(rt_0_3):
            return 5
    if r20:
        if exr_20(rt_0_5):
            return 21
    if r27:
        if exr_27(rt_7_6):
            return 28
    if r29:
        if exr_29(rt_1_6):
            return 30
    if r34:
        if exr_34(rt_6_7):
            return 35
    if r38:
        if exr_38(rt_2_7):
            return 39
    if r41:
        if exr_41(rt_5_0):
            return 42
    if r47:
        if exr_47(rt_3_0):
            return 48
    if r50:
        if exr_50(rt_6_1):
            return 51
    if r54:
        if exr_54(rt_2_1):
            return 55
    if r59:
        if exr_59(rt_7_2):
            return 60
    if r61:
        if exr_61(rt_1_2):
            return 62
    return 0

def sh3_45():
    if r5:
        if exr_5(rt_0_3):
            return 6
    if r21:
        if exr_21(rt_0_5):
            return 22
    if r28:
        if exr_28(rt_7_6):
            return 29
    if r30:
        if exr_30(rt_1_6):
            return 31
    if r35:
        if exr_35(rt_6_7):
            return 36
    if r39:
        if exr_39(rt_2_7):
            return 40
    if r40:
        if exr_40(rt_3_0):
            return 41
    if r42:
        if exr_42(rt_5_0):
            return 43
    if r51:
        if exr_51(rt_6_1):
            return 52
    if r55:
        if exr_55(rt_2_1):
            return 56
    if r60:
        if exr_60(rt_7_2):
            return 61
    if r62:
        if exr_62(rt_1_2):
            return 63
    return 0

def sh3_46():
    if r6:
        if exr_6(rt_0_3):
            return 7
    if r22:
        if exr_22(rt_0_5):
            return 23
    if r29:
        if exr_29(rt_7_6):
            return 30
    if r31:
        if exr_31(rt_1_6):
            return 32
    if r32:
        if exr_32(rt_2_7):
            return 33
    if r36:
        if exr_36(rt_6_7):
            return 37
    if r41:
        if exr_41(rt_3_0):
            return 42
    if r43:
        if exr_43(rt_5_0):
            return 44
    if r48:
        if exr_48(rt_2_1):
            return 49
    if r52:
        if exr_52(rt_6_1):
            return 53
    if r61:
        if exr_61(rt_7_2):
            return 62
    if r63:
        if exr_63(rt_1_2):
            return 64
    return 0

def sh3_47():
    if r7:
        if exr_7(rt_0_3):
            return 8
    if r23:
        if exr_23(rt_0_5):
            return 24
    if r24:
        if exr_24(rt_1_6):
            return 25
    if r30:
        if exr_30(rt_7_6):
            return 31
    if r33:
        if exr_33(rt_2_7):
            return 34
    if r37:
        if exr_37(rt_6_7):
            return 38
    if r42:
        if exr_42(rt_3_0):
            return 43
    if r44:
        if exr_44(rt_5_0):
            return 45
    if r49:
        if exr_49(rt_2_1):
            return 50
    if r53:
        if exr_53(rt_6_1):
            return 54
    if r56:
        if exr_56(rt_1_2):
            return 57
    if r62:
        if exr_62(rt_7_2):
            return 63
    return 0

def sh3_48():
    if r1:
        if exr_1(rt_1_2):
            return 2
    if r7:
        if exr_7(rt_7_2):
            return 8
    if r8:
        if exr_8(rt_0_3):
            return 9
    if r24:
        if exr_24(rt_0_5):
            return 25
    if r33:
        if exr_33(rt_1_6):
            return 34
    if r39:
        if exr_39(rt_7_6):
            return 40
    if r42:
        if exr_42(rt_2_7):
            return 43
    if r46:
        if exr_46(rt_6_7):
            return 47
    if r51:
        if exr_51(rt_3_0):
            return 52
    if r53:
        if exr_53(rt_5_0):
            return 54
    if r58:
        if exr_58(rt_2_1):
            return 59
    if r62:
        if exr_62(rt_6_1):
            return 63
    return 0

def sh3_49():
    if r2:
        if exr_2(rt_1_2):
            return 3
    if r9:
        if exr_9(rt_0_3):
            return 10
    if r25:
        if exr_25(rt_0_5):
            return 26
    if r32:
        if exr_32(rt_7_6):
            return 33
    if r34:
        if exr_34(rt_1_6):
            return 35
    if r43:
        if exr_43(rt_2_7):
            return 44
    if r47:
        if exr_47(rt_6_7):
            return 48
    if r52:
        if exr_52(rt_3_0):
            return 53
    if r54:
        if exr_54(rt_5_0):
            return 55
    if r59:
        if exr_59(rt_2_1):
            return 60
    if r63:
        if exr_63(rt_6_1):
            return 64
    return 0

def sh3_50():
    if r1:
        if exr_1(rt_7_2):
            return 2
    if r3:
        if exr_3(rt_1_2):
            return 4
    if r10:
        if exr_10(rt_0_3):
            return 11
    if r26:
        if exr_26(rt_0_5):
            return 27
    if r33:
        if exr_33(rt_7_6):
            return 34
    if r35:
        if exr_35(rt_1_6):
            return 36
    if r40:
        if exr_40(rt_6_7):
            return 41
    if r44:
        if exr_44(rt_2_7):
            return 45
    if r53:
        if exr_53(rt_3_0):
            return 54
    if r55:
        if exr_55(rt_5_0):
            return 56
    if r56:
        if exr_56(rt_6_1):
            return 57
    if r60:
        if exr_60(rt_2_1):
            return 61
    return 0

def sh3_51():
    if r2:
        if exr_2(rt_7_2):
            return 3
    if r4:
        if exr_4(rt_1_2):
            return 5
    if r11:
        if exr_11(rt_0_3):
            return 12
    if r27:
        if exr_27(rt_0_5):
            return 28
    if r34:
        if exr_34(rt_7_6):
            return 35
    if r36:
        if exr_36(rt_1_6):
            return 37
    if r41:
        if exr_41(rt_6_7):
            return 42
    if r45:
        if exr_45(rt_2_7):
            return 46
    if r48:
        if exr_48(rt_5_0):
            return 49
    if r54:
        if exr_54(rt_3_0):
            return 55
    if r57:
        if exr_57(rt_6_1):
            return 58
    if r61:
        if exr_61(rt_2_1):
            return 62
    return 0

def sh3_52():
    if r3:
        if exr_3(rt_7_2):
            return 4
    if r5:
        if exr_5(rt_1_2):
            return 6
    if r12:
        if exr_12(rt_0_3):
            return 13
    if r28:
        if exr_28(rt_0_5):
            return 29
    if r35:
        if exr_35(rt_7_6):
            return 36
    if r37:
        if exr_37(rt_1_6):
            return 38
    if r42:
        if exr_42(rt_6_7):
            return 43
    if r46:
        if exr_46(rt_2_7):
            return 47
    if r49:
        if exr_49(rt_5_0):
            return 50
    if r55:
        if exr_55(rt_3_0):
            return 56
    if r58:
        if exr_58(rt_6_1):
            return 59
    if r62:
        if exr_62(rt_2_1):
            return 63
    return 0

def sh3_53():
    if r4:
        if exr_4(rt_7_2):
            return 5
    if r6:
        if exr_6(rt_1_2):
            return 7
    if r13:
        if exr_13(rt_0_3):
            return 14
    if r29:
        if exr_29(rt_0_5):
            return 30
    if r36:
        if exr_36(rt_7_6):
            return 37
    if r38:
        if exr_38(rt_1_6):
            return 39
    if r43:
        if exr_43(rt_6_7):
            return 44
    if r47:
        if exr_47(rt_2_7):
            return 48
    if r48:
        if exr_48(rt_3_0):
            return 49
    if r50:
        if exr_50(rt_5_0):
            return 51
    if r59:
        if exr_59(rt_6_1):
            return 60
    if r63:
        if exr_63(rt_2_1):
            return 64
    return 0

def sh3_54():
    if r5:
        if exr_5(rt_7_2):
            return 6
    if r7:
        if exr_7(rt_1_2):
            return 8
    if r14:
        if exr_14(rt_0_3):
            return 15
    if r30:
        if exr_30(rt_0_5):
            return 31
    if r37:
        if exr_37(rt_7_6):
            return 38
    if r39:
        if exr_39(rt_1_6):
            return 40
    if r40:
        if exr_40(rt_2_7):
            return 41
    if r44:
        if exr_44(rt_6_7):
            return 45
    if r49:
        if exr_49(rt_3_0):
            return 50
    if r51:
        if exr_51(rt_5_0):
            return 52
    if r56:
        if exr_56(rt_2_1):
            return 57
    if r60:
        if exr_60(rt_6_1):
            return 61
    return 0

def sh3_55():
    if r6:
        if exr_6(rt_7_2):
            return 7
    if r15:
        if exr_15(rt_0_3):
            return 16
    if r31:
        if exr_31(rt_0_5):
            return 32
    if r32:
        if exr_32(rt_1_6):
            return 33
    if r38:
        if exr_38(rt_7_6):
            return 39
    if r41:
        if exr_41(rt_2_7):
            return 42
    if r45:
        if exr_45(rt_6_7):
            return 46
    if r50:
        if exr_50(rt_3_0):
            return 51
    if r52:
        if exr_52(rt_5_0):
            return 53
    if r57:
        if exr_57(rt_2_1):
            return 58
    if r61:
        if exr_61(rt_6_1):
            return 62
    return 0

def sh3_56():
    if r2:
        if exr_2(rt_2_1):
            return 3
    if r6:
        if exr_6(rt_6_1):
            return 7
    if r9:
        if exr_9(rt_1_2):
            return 10
    if r15:
        if exr_15(rt_7_2):
            return 16
    if r16:
        if exr_16(rt_0_3):
            return 17
    if r32:
        if exr_32(rt_0_5):
            return 33
    if r41:
        if exr_41(rt_1_6):
            return 42
    if r47:
        if exr_47(rt_7_6):
            return 48
    if r50:
        if exr_50(rt_2_7):
            return 51
    if r54:
        if exr_54(rt_6_7):
            return 55
    if r59:
        if exr_59(rt_3_0):
            return 60
    if r61:
        if exr_61(rt_5_0):
            return 62
    return 0

def sh3_57():
    if r3:
        if exr_3(rt_2_1):
            return 4
    if r7:
        if exr_7(rt_6_1):
            return 8
    if r8:
        if exr_8(rt_7_2):
            return 9
    if r10:
        if exr_10(rt_1_2):
            return 11
    if r17:
        if exr_17(rt_0_3):
            return 18
    if r33:
        if exr_33(rt_0_5):
            return 34
    if r40:
        if exr_40(rt_7_6):
            return 41
    if r42:
        if exr_42(rt_1_6):
            return 43
    if r51:
        if exr_51(rt_2_7):
            return 52
    if r55:
        if exr_55(rt_6_7):
            return 56
    if r60:
        if exr_60(rt_3_0):
            return 61
    if r62:
        if exr_62(rt_5_0):
            return 63
    return 0

def sh3_58():
    if r4:
        if exr_4(rt_2_1):
            return 5
    if r9:
        if exr_9(rt_7_2):
            return 10
    if r11:
        if exr_11(rt_1_2):
            return 12
    if r18:
        if exr_18(rt_0_3):
            return 19
    if r34:
        if exr_34(rt_0_5):
            return 35
    if r41:
        if exr_41(rt_7_6):
            return 42
    if r43:
        if exr_43(rt_1_6):
            return 44
    if r48:
        if exr_48(rt_6_7):
            return 49
    if r52:
        if exr_52(rt_2_7):
            return 53
    if r61:
        if exr_61(rt_3_0):
            return 62
    if r63:
        if exr_63(rt_5_0):
            return 64
    return 0

def sh3_59():
    if r1:
        if exr_1(rt_6_1):
            return 2
    if r5:
        if exr_5(rt_2_1):
            return 6
    if r10:
        if exr_10(rt_7_2):
            return 11
    if r12:
        if exr_12(rt_1_2):
            return 13
    if r19:
        if exr_19(rt_0_3):
            return 20
    if r35:
        if exr_35(rt_0_5):
            return 36
    if r42:
        if exr_42(rt_7_6):
            return 43
    if r44:
        if exr_44(rt_1_6):
            return 45
    if r49:
        if exr_49(rt_6_7):
            return 50
    if r53:
        if exr_53(rt_2_7):
            return 54
    if r56:
        if exr_56(rt_5_0):
            return 57
    if r62:
        if exr_62(rt_3_0):
            return 63
    return 0

def sh3_60():
    if r2:
        if exr_2(rt_6_1):
            return 3
    if r6:
        if exr_6(rt_2_1):
            return 7
    if r11:
        if exr_11(rt_7_2):
            return 12
    if r13:
        if exr_13(rt_1_2):
            return 14
    if r20:
        if exr_20(rt_0_3):
            return 21
    if r36:
        if exr_36(rt_0_5):
            return 37
    if r43:
        if exr_43(rt_7_6):
            return 44
    if r45:
        if exr_45(rt_1_6):
            return 46
    if r50:
        if exr_50(rt_6_7):
            return 51
    if r54:
        if exr_54(rt_2_7):
            return 55
    if r57:
        if exr_57(rt_5_0):
            return 58
    if r63:
        if exr_63(rt_3_0):
            return 64
    return 0

def sh3_61():
    if r3:
        if exr_3(rt_6_1):
            return 4
    if r7:
        if exr_7(rt_2_1):
            return 8
    if r12:
        if exr_12(rt_7_2):
            return 13
    if r14:
        if exr_14(rt_1_2):
            return 15
    if r21:
        if exr_21(rt_0_3):
            return 22
    if r37:
        if exr_37(rt_0_5):
            return 38
    if r44:
        if exr_44(rt_7_6):
            return 45
    if r46:
        if exr_46(rt_1_6):
            return 47
    if r51:
        if exr_51(rt_6_7):
            return 52
    if r55:
        if exr_55(rt_2_7):
            return 56
    if r56:
        if exr_56(rt_3_0):
            return 57
    if r58:
        if exr_58(rt_5_0):
            return 59
    return 0

def sh3_62():
    if r4:
        if exr_4(rt_6_1):
            return 5
    if r13:
        if exr_13(rt_7_2):
            return 14
    if r15:
        if exr_15(rt_1_2):
            return 16
    if r22:
        if exr_22(rt_0_3):
            return 23
    if r38:
        if exr_38(rt_0_5):
            return 39
    if r45:
        if exr_45(rt_7_6):
            return 46
    if r47:
        if exr_47(rt_1_6):
            return 48
    if r48:
        if exr_48(rt_2_7):
            return 49
    if r52:
        if exr_52(rt_6_7):
            return 53
    if r57:
        if exr_57(rt_3_0):
            return 58
    if r59:
        if exr_59(rt_5_0):
            return 60
    return 0

def sh3_63():
    if r1:
        if exr_1(rt_2_1):
            return 2
    if r5:
        if exr_5(rt_6_1):
            return 6
    if r8:
        if exr_8(rt_1_2):
            return 9
    if r14:
        if exr_14(rt_7_2):
            return 15
    if r23:
        if exr_23(rt_0_3):
            return 24
    if r39:
        if exr_39(rt_0_5):
            return 40
    if r40:
        if exr_40(rt_1_6):
            return 41
    if r46:
        if exr_46(rt_7_6):
            return 47
    if r49:
        if exr_49(rt_2_7):
            return 50
    if r53:
        if exr_53(rt_6_7):
            return 54
    if r58:
        if exr_58(rt_3_0):
            return 59
    if r60:
        if exr_60(rt_5_0):
            return 61
    return 0

SH3 = (None, sh3_0, sh3_1, sh3_2, sh3_3, sh3_4, sh3_5, sh3_6, sh3_7, sh3_8, sh3_9, sh3_10, sh3_11, sh3_12, sh3_13, sh3_14, sh3_15, sh3_16, sh3_17, sh3_18, sh3_19, sh3_20, sh3_21, sh3_22, sh3_23, sh3_24, sh3_25, sh3_26, sh3_27, sh3_28, sh3_29, sh3_30, sh3_31, sh3_32, sh3_33, sh3_34, sh3_35, sh3_36, sh3_37, sh3_38, sh3_39, sh3_40, sh3_41, sh3_42, sh3_43, sh3_44, sh3_45, sh3_46, sh3_47, sh3_48, sh3_49, sh3_50, sh3_51, sh3_52, sh3_53, sh3_54, sh3_55, sh3_56, sh3_57, sh3_58, sh3_59, sh3_60, sh3_61, sh3_62, sh3_63)

def find_any_r(cur):
    global row0
    global row1
    global row2
    global row3
    global row4
    global row5
    global row6
    global row7
    cx = X1[cur]
    cy = Y1[cur]
    if row0:
        if r1:
            if exr_1(RT8[(1 - cx) % 8][(0 - cy) % 8]):
                return 2
        if r2:
            if exr_2(RT8[(2 - cx) % 8][(0 - cy) % 8]):
                return 3
        if r3:
            if exr_3(RT8[(3 - cx) % 8][(0 - cy) % 8]):
                return 4
        if r4:
            if exr_4(RT8[(4 - cx) % 8][(0 - cy) % 8]):
                return 5
        if r5:
            if exr_5(RT8[(5 - cx) % 8][(0 - cy) % 8]):
                return 6
        if r6:
            if exr_6(RT8[(6 - cx) % 8][(0 - cy) % 8]):
                return 7
        if r7:
            if exr_7(RT8[(7 - cx) % 8][(0 - cy) % 8]):
                return 8
        row0 = False
    if row1:
        if r8:
            if exr_8(RT8[(0 - cx) % 8][(1 - cy) % 8]):
                return 9
        if r9:
            if exr_9(RT8[(1 - cx) % 8][(1 - cy) % 8]):
                return 10
        if r10:
            if exr_10(RT8[(2 - cx) % 8][(1 - cy) % 8]):
                return 11
        if r11:
            if exr_11(RT8[(3 - cx) % 8][(1 - cy) % 8]):
                return 12
        if r12:
            if exr_12(RT8[(4 - cx) % 8][(1 - cy) % 8]):
                return 13
        if r13:
            if exr_13(RT8[(5 - cx) % 8][(1 - cy) % 8]):
                return 14
        if r14:
            if exr_14(RT8[(6 - cx) % 8][(1 - cy) % 8]):
                return 15
        if r15:
            if exr_15(RT8[(7 - cx) % 8][(1 - cy) % 8]):
                return 16
        row1 = False
    if row2:
        if r16:
            if exr_16(RT8[(0 - cx) % 8][(2 - cy) % 8]):
                return 17
        if r17:
            if exr_17(RT8[(1 - cx) % 8][(2 - cy) % 8]):
                return 18
        if r18:
            if exr_18(RT8[(2 - cx) % 8][(2 - cy) % 8]):
                return 19
        if r19:
            if exr_19(RT8[(3 - cx) % 8][(2 - cy) % 8]):
                return 20
        if r20:
            if exr_20(RT8[(4 - cx) % 8][(2 - cy) % 8]):
                return 21
        if r21:
            if exr_21(RT8[(5 - cx) % 8][(2 - cy) % 8]):
                return 22
        if r22:
            if exr_22(RT8[(6 - cx) % 8][(2 - cy) % 8]):
                return 23
        if r23:
            if exr_23(RT8[(7 - cx) % 8][(2 - cy) % 8]):
                return 24
        row2 = False
    if row3:
        if r24:
            if exr_24(RT8[(0 - cx) % 8][(3 - cy) % 8]):
                return 25
        if r25:
            if exr_25(RT8[(1 - cx) % 8][(3 - cy) % 8]):
                return 26
        if r26:
            if exr_26(RT8[(2 - cx) % 8][(3 - cy) % 8]):
                return 27
        if r27:
            if exr_27(RT8[(3 - cx) % 8][(3 - cy) % 8]):
                return 28
        if r28:
            if exr_28(RT8[(4 - cx) % 8][(3 - cy) % 8]):
                return 29
        if r29:
            if exr_29(RT8[(5 - cx) % 8][(3 - cy) % 8]):
                return 30
        if r30:
            if exr_30(RT8[(6 - cx) % 8][(3 - cy) % 8]):
                return 31
        if r31:
            if exr_31(RT8[(7 - cx) % 8][(3 - cy) % 8]):
                return 32
        row3 = False
    if row4:
        if r32:
            if exr_32(RT8[(0 - cx) % 8][(4 - cy) % 8]):
                return 33
        if r33:
            if exr_33(RT8[(1 - cx) % 8][(4 - cy) % 8]):
                return 34
        if r34:
            if exr_34(RT8[(2 - cx) % 8][(4 - cy) % 8]):
                return 35
        if r35:
            if exr_35(RT8[(3 - cx) % 8][(4 - cy) % 8]):
                return 36
        if r36:
            if exr_36(RT8[(4 - cx) % 8][(4 - cy) % 8]):
                return 37
        if r37:
            if exr_37(RT8[(5 - cx) % 8][(4 - cy) % 8]):
                return 38
        if r38:
            if exr_38(RT8[(6 - cx) % 8][(4 - cy) % 8]):
                return 39
        if r39:
            if exr_39(RT8[(7 - cx) % 8][(4 - cy) % 8]):
                return 40
        row4 = False
    if row5:
        if r40:
            if exr_40(RT8[(0 - cx) % 8][(5 - cy) % 8]):
                return 41
        if r41:
            if exr_41(RT8[(1 - cx) % 8][(5 - cy) % 8]):
                return 42
        if r42:
            if exr_42(RT8[(2 - cx) % 8][(5 - cy) % 8]):
                return 43
        if r43:
            if exr_43(RT8[(3 - cx) % 8][(5 - cy) % 8]):
                return 44
        if r44:
            if exr_44(RT8[(4 - cx) % 8][(5 - cy) % 8]):
                return 45
        if r45:
            if exr_45(RT8[(5 - cx) % 8][(5 - cy) % 8]):
                return 46
        if r46:
            if exr_46(RT8[(6 - cx) % 8][(5 - cy) % 8]):
                return 47
        if r47:
            if exr_47(RT8[(7 - cx) % 8][(5 - cy) % 8]):
                return 48
        row5 = False
    if row6:
        if r48:
            if exr_48(RT8[(0 - cx) % 8][(6 - cy) % 8]):
                return 49
        if r49:
            if exr_49(RT8[(1 - cx) % 8][(6 - cy) % 8]):
                return 50
        if r50:
            if exr_50(RT8[(2 - cx) % 8][(6 - cy) % 8]):
                return 51
        if r51:
            if exr_51(RT8[(3 - cx) % 8][(6 - cy) % 8]):
                return 52
        if r52:
            if exr_52(RT8[(4 - cx) % 8][(6 - cy) % 8]):
                return 53
        if r53:
            if exr_53(RT8[(5 - cx) % 8][(6 - cy) % 8]):
                return 54
        if r54:
            if exr_54(RT8[(6 - cx) % 8][(6 - cy) % 8]):
                return 55
        if r55:
            if exr_55(RT8[(7 - cx) % 8][(6 - cy) % 8]):
                return 56
        row6 = False
    if row7:
        if r56:
            if exr_56(RT8[(0 - cx) % 8][(7 - cy) % 8]):
                return 57
        if r57:
            if exr_57(RT8[(1 - cx) % 8][(7 - cy) % 8]):
                return 58
        if r58:
            if exr_58(RT8[(2 - cx) % 8][(7 - cy) % 8]):
                return 59
        if r59:
            if exr_59(RT8[(3 - cx) % 8][(7 - cy) % 8]):
                return 60
        if r60:
            if exr_60(RT8[(4 - cx) % 8][(7 - cy) % 8]):
                return 61
        if r61:
            if exr_61(RT8[(5 - cx) % 8][(7 - cy) % 8]):
                return 62
        if r62:
            if exr_62(RT8[(6 - cx) % 8][(7 - cy) % 8]):
                return 63
        if r63:
            if exr_63(RT8[(7 - cx) % 8][(7 - cy) % 8]):
                return 64
        row7 = False
    return 0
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

def expand_b2(bottom_z, h):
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
    ur_3()
    ur_11()
    ur_19()
    ur_20()
    ur_27()
    ur_28()
    ur_35()
    ur_36()
    ur_43()
    ur_44()
    ur_51()
    ur_52()
    ur_58()
    ur_59()
    ur_60()

def expand_b3(bottom_z, h):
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
    ur_4()
    ur_5()
    ur_6()
    ur_7()
    ur_12()
    ur_13()
    ur_14()
    ur_15()
    ur_21()
    ur_22()
    ur_23()
    ur_29()
    ur_30()
    ur_31()
    ur_37()
    ur_38()
    ur_39()
    ur_45()
    ur_46()
    ur_47()
    ur_53()
    ur_54()
    ur_55()
    ur_61()
    ur_62()
    ur_63()
def init_ready():
    global r2
    global r3
    global r4
    global r5
    global r7
    global r9
    global r10
    global r15
    global r16
    global r18
    global r20
    global r21
    global r23
    global r24
    global r26
    global r28
    global r29
    global r31
    global r32
    global r34
    global r36
    global r37
    global r39
    global r40
    global r42
    global r44
    global r45
    global r47
    global r48
    global r50
    global r52
    global r53
    global r55
    global r56
    global r57
    global r60
    global r61
    global r63
    global row0
    global row1
    global row2
    global row3
    global row4
    global row5
    global row6
    global row7
    if c9 == c1:
        r9 = True
        row1 = True
    if c2 == c1:
        r2 = True
        row0 = True
    if c3 == c11:
        r3 = True
        row0 = True
    if c4 == c12:
        r4 = True
        row0 = True
    if c5 == c13:
        r5 = True
        row0 = True
    if c5 == c6:
        r5 = True
        row0 = True
    if c7 == c6:
        r7 = True
        row0 = True
    if c16 == c8:
        r16 = True
        row2 = True
    if c9 == c8:
        r9 = True
        row1 = True
    if c10 == c9:
        r10 = True
        row1 = True
    if c10 == c11:
        r10 = True
        row1 = True
    if c20 == c12:
        r20 = True
        row2 = True
    if c21 == c13:
        r21 = True
        row2 = True
    if c15 == c14:
        r15 = True
        row1 = True
    if c15 == c8:
        r15 = True
        row1 = True
    if c16 == c17:
        r16 = True
        row2 = True
    if c18 == c17:
        r18 = True
        row2 = True
    if c18 == c19:
        r18 = True
        row2 = True
    if c20 == c19:
        r20 = True
        row2 = True
    if c21 == c22:
        r21 = True
        row2 = True
    if c23 == c22:
        r23 = True
        row2 = True
    if c24 == c25:
        r24 = True
        row3 = True
    if c26 == c25:
        r26 = True
        row3 = True
    if c26 == c27:
        r26 = True
        row3 = True
    if c28 == c27:
        r28 = True
        row3 = True
    if c29 == c30:
        r29 = True
        row3 = True
    if c31 == c30:
        r31 = True
        row3 = True
    if c32 == c33:
        r32 = True
        row4 = True
    if c34 == c33:
        r34 = True
        row4 = True
    if c34 == c35:
        r34 = True
        row4 = True
    if c36 == c35:
        r36 = True
        row4 = True
    if c37 == c38:
        r37 = True
        row4 = True
    if c39 == c38:
        r39 = True
        row4 = True
    if c40 == c41:
        r40 = True
        row5 = True
    if c42 == c41:
        r42 = True
        row5 = True
    if c42 == c43:
        r42 = True
        row5 = True
    if c44 == c43:
        r44 = True
        row5 = True
    if c45 == c46:
        r45 = True
        row5 = True
    if c47 == c46:
        r47 = True
        row5 = True
    if c48 == c49:
        r48 = True
        row6 = True
    if c50 == c49:
        r50 = True
        row6 = True
    if c50 == c58:
        r50 = True
        row6 = True
    if c50 == c51:
        r50 = True
        row6 = True
    if c52 == c51:
        r52 = True
        row6 = True
    if c53 == c54:
        r53 = True
        row6 = True
    if c55 == c54:
        r55 = True
        row6 = True
    if c56 == c57:
        r56 = True
        row7 = True
    if c57 == c1:
        r57 = True
        row7 = True
    if c2 == c58:
        r2 = True
        row0 = True
    if c3 == c59:
        r3 = True
        row0 = True
    if c60 == c59:
        r60 = True
        row7 = True
    if c61 == c62:
        r61 = True
        row7 = True
    if c63 == c62:
        r63 = True
        row7 = True

def init_ready_b1():
    global r2
    global r9
    global r10
    global r16
    global r18
    global r24
    global r26
    global r32
    global r34
    global r40
    global r42
    global r48
    global r50
    global r56
    global r57
    global row0
    global row1
    global row2
    global row3
    global row4
    global row5
    global row6
    global row7
    if c9 == c1:
        r9 = True
        row1 = True
    if c2 == c1:
        r2 = True
        row0 = True
    if c16 == c8:
        r16 = True
        row2 = True
    if c9 == c8:
        r9 = True
        row1 = True
    if c10 == c9:
        r10 = True
        row1 = True
    if c16 == c17:
        r16 = True
        row2 = True
    if c18 == c17:
        r18 = True
        row2 = True
    if c24 == c25:
        r24 = True
        row3 = True
    if c26 == c25:
        r26 = True
        row3 = True
    if c32 == c33:
        r32 = True
        row4 = True
    if c34 == c33:
        r34 = True
        row4 = True
    if c40 == c41:
        r40 = True
        row5 = True
    if c42 == c41:
        r42 = True
        row5 = True
    if c48 == c49:
        r48 = True
        row6 = True
    if c50 == c49:
        r50 = True
        row6 = True
    if c56 == c57:
        r56 = True
        row7 = True
    if c57 == c1:
        r57 = True
        row7 = True

def init_ready_b2():
    global r2
    global r3
    global r9
    global r10
    global r16
    global r18
    global r20
    global r24
    global r26
    global r28
    global r32
    global r34
    global r36
    global r40
    global r42
    global r44
    global r48
    global r50
    global r52
    global r56
    global r57
    global r60
    global row0
    global row1
    global row2
    global row3
    global row4
    global row5
    global row6
    global row7
    if c9 == c1:
        r9 = True
        row1 = True
    if c2 == c1:
        r2 = True
        row0 = True
    if c3 == c11:
        r3 = True
        row0 = True
    if c16 == c8:
        r16 = True
        row2 = True
    if c9 == c8:
        r9 = True
        row1 = True
    if c10 == c9:
        r10 = True
        row1 = True
    if c10 == c11:
        r10 = True
        row1 = True
    if c16 == c17:
        r16 = True
        row2 = True
    if c18 == c17:
        r18 = True
        row2 = True
    if c18 == c19:
        r18 = True
        row2 = True
    if c20 == c19:
        r20 = True
        row2 = True
    if c24 == c25:
        r24 = True
        row3 = True
    if c26 == c25:
        r26 = True
        row3 = True
    if c26 == c27:
        r26 = True
        row3 = True
    if c28 == c27:
        r28 = True
        row3 = True
    if c32 == c33:
        r32 = True
        row4 = True
    if c34 == c33:
        r34 = True
        row4 = True
    if c34 == c35:
        r34 = True
        row4 = True
    if c36 == c35:
        r36 = True
        row4 = True
    if c40 == c41:
        r40 = True
        row5 = True
    if c42 == c41:
        r42 = True
        row5 = True
    if c42 == c43:
        r42 = True
        row5 = True
    if c44 == c43:
        r44 = True
        row5 = True
    if c48 == c49:
        r48 = True
        row6 = True
    if c50 == c49:
        r50 = True
        row6 = True
    if c50 == c58:
        r50 = True
        row6 = True
    if c50 == c51:
        r50 = True
        row6 = True
    if c52 == c51:
        r52 = True
        row6 = True
    if c56 == c57:
        r56 = True
        row7 = True
    if c57 == c1:
        r57 = True
        row7 = True
    if c2 == c58:
        r2 = True
        row0 = True
    if c3 == c59:
        r3 = True
        row0 = True
    if c60 == c59:
        r60 = True
        row7 = True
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

def exec_bf(a, r, dcaef):
    n1a, n2a, d1_dir, d2_dir, rtf = r
    bm = n1a[a]
    bw = n2a[bm]
    push(d1_dir)
    dcaef()
    if rtf:
        rtf()
        push(d2_dir)
        DCUR[bw]()
        return bw + 1
    move(d1_dir)
    push(d2_dir)
    DAE[bw](d2_dir)
    return bm + 1

def exec_r1bf(r1):
    r1u, r1md, r1b = r1
    n1a, n2a, d1_dir, d2_dir, rtf = r1b
    bm = n1a[r1u]
    move(r1md)
    bw = n2a[bm]
    push(d1_dir)
    DCUR_UR[r1u]()
    if rtf:
        rtf()
        push(d2_dir)
        DCUR[bw]()
        return bw + 1
    move(d1_dir)
    push(d2_dir)
    DAE[bw](d2_dir)
    return bm + 1

def db_0():
    rev = None
    if c8 == c0:
        if z8 < z0:
            push(North)
            dcur_0()
            dae_8(North)
            return 1
        if not rev:
            if z8 > z0:
                rev = R_0
    if c1 == c0:
        if z1 < z0:
            push(East)
            dcur_0()
            dae_1(East)
            return 1
        if not rev:
            if z1 > z0:
                rev = R_1
    if c56 == c0:
        if z56 < z0:
            push(South)
            dcur_0()
            dae_56(South)
            return 1
        if not rev:
            if z56 > z0:
                rev = R_2
    if c7 == c0:
        if z7 < z0:
            push(West)
            dcur_0()
            dae_7(West)
            return 1
        if not rev:
            if z7 > z0:
                rev = R_3
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_0(rbd)
        return b1
    if r8:
        if exr_8(rt_0_1):
            return 9
    if r1:
        if exr_1(rt_1_0):
            return 2
    if r56:
        if exr_56(rt_0_7):
            return 57
    if r7:
        if exr_7(rt_7_0):
            return 8
    if z0 > 1:
        r = bf_0()
        if r:
            return exec_bf(0, r, dcur_ur_0)
    return 0

def db_1():
    global r1
    rev = None
    if c9 == c1:
        if z9 < z1:
            push(North)
            dcur_1()
            dae_9(North)
            return 2
        if not rev:
            if z9 > z1:
                rev = R_4
    if c2 == c1:
        if z2 < z1:
            push(East)
            dcur_1()
            dae_2(East)
            return 2
        if not rev:
            if z2 > z1:
                rev = R_5
    if c57 == c1:
        if z57 < z1:
            push(South)
            dcur_1()
            dae_57(South)
            return 2
        if not rev:
            if z57 > z1:
                rev = R_6
    if c0 == c1:
        if z0 < z1:
            push(West)
            dcur_1()
            dae_0(West)
            return 2
        if not rev:
            if z0 > z1:
                rev = R_7
    r1 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_1(rbd)
        return b1
    if r9:
        if exr_9(rt_0_1):
            return 10
    if r2:
        if exr_2(rt_1_0):
            return 3
    if r57:
        if exr_57(rt_0_7):
            return 58
    if z1 > 1:
        r = bf_1()
        if r:
            return exec_bf(1, r, dcur_ur_1)
    return 0

def db_2():
    global r2
    rev = None
    if c10 == c2:
        if z10 < z2:
            push(North)
            dcur_2()
            dae_10(North)
            return 3
        if not rev:
            if z10 > z2:
                rev = R_8
    if c3 == c2:
        if z3 < z2:
            push(East)
            dcur_2()
            dae_3(East)
            return 3
        if not rev:
            if z3 > z2:
                rev = R_9
    if c58 == c2:
        if z58 < z2:
            push(South)
            dcur_2()
            dae_58(South)
            return 3
        if not rev:
            if z58 > z2:
                rev = R_10
    if c1 == c2:
        if z1 < z2:
            push(West)
            dcur_2()
            dae_1(West)
            return 3
        if not rev:
            if z1 > z2:
                rev = R_11
    r2 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_2(rbd)
        return b1
    if r10:
        if exr_10(rt_0_1):
            return 11
    if r3:
        if exr_3(rt_1_0):
            return 4
    if r58:
        if exr_58(rt_0_7):
            return 59
    if r1:
        if exr_1(rt_7_0):
            return 2
    if z2 > 1:
        r = bf_2()
        if r:
            return exec_bf(2, r, dcur_ur_2)
    return 0

def db_3():
    global r3
    rev = None
    if c11 == c3:
        if z11 < z3:
            push(North)
            dcur_3()
            dae_11(North)
            return 4
        if not rev:
            if z11 > z3:
                rev = R_12
    if c4 == c3:
        if z4 < z3:
            push(East)
            dcur_3()
            dae_4(East)
            return 4
        if not rev:
            if z4 > z3:
                rev = R_13
    if c59 == c3:
        if z59 < z3:
            push(South)
            dcur_3()
            dae_59(South)
            return 4
        if not rev:
            if z59 > z3:
                rev = R_14
    if c2 == c3:
        if z2 < z3:
            push(West)
            dcur_3()
            dae_2(West)
            return 4
        if not rev:
            if z2 > z3:
                rev = R_15
    r3 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_3(rbd)
        return b1
    if r11:
        if exr_11(rt_0_1):
            return 12
    if r4:
        if exr_4(rt_1_0):
            return 5
    if r59:
        if exr_59(rt_0_7):
            return 60
    if r2:
        if exr_2(rt_7_0):
            return 3
    if z3 > 1:
        r = bf_3()
        if r:
            return exec_bf(3, r, dcur_ur_3)
    return 0

def db_4():
    global r4
    rev = None
    if c12 == c4:
        if z12 < z4:
            push(North)
            dcur_4()
            dae_12(North)
            return 5
        if not rev:
            if z12 > z4:
                rev = R_16
    if c5 == c4:
        if z5 < z4:
            push(East)
            dcur_4()
            dae_5(East)
            return 5
        if not rev:
            if z5 > z4:
                rev = R_17
    if c60 == c4:
        if z60 < z4:
            push(South)
            dcur_4()
            dae_60(South)
            return 5
        if not rev:
            if z60 > z4:
                rev = R_18
    if c3 == c4:
        if z3 < z4:
            push(West)
            dcur_4()
            dae_3(West)
            return 5
        if not rev:
            if z3 > z4:
                rev = R_19
    r4 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_4(rbd)
        return b1
    if r12:
        if exr_12(rt_0_1):
            return 13
    if r5:
        if exr_5(rt_1_0):
            return 6
    if r60:
        if exr_60(rt_0_7):
            return 61
    if r3:
        if exr_3(rt_7_0):
            return 4
    if z4 > 1:
        r = bf_4()
        if r:
            return exec_bf(4, r, dcur_ur_4)
    return 0

def db_5():
    global r5
    rev = None
    if c13 == c5:
        if z13 < z5:
            push(North)
            dcur_5()
            dae_13(North)
            return 6
        if not rev:
            if z13 > z5:
                rev = R_20
    if c6 == c5:
        if z6 < z5:
            push(East)
            dcur_5()
            dae_6(East)
            return 6
        if not rev:
            if z6 > z5:
                rev = R_21
    if c61 == c5:
        if z61 < z5:
            push(South)
            dcur_5()
            dae_61(South)
            return 6
        if not rev:
            if z61 > z5:
                rev = R_22
    if c4 == c5:
        if z4 < z5:
            push(West)
            dcur_5()
            dae_4(West)
            return 6
        if not rev:
            if z4 > z5:
                rev = R_23
    r5 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_5(rbd)
        return b1
    if r13:
        if exr_13(rt_0_1):
            return 14
    if r6:
        if exr_6(rt_1_0):
            return 7
    if r61:
        if exr_61(rt_0_7):
            return 62
    if r4:
        if exr_4(rt_7_0):
            return 5
    if z5 > 1:
        r = bf_5()
        if r:
            return exec_bf(5, r, dcur_ur_5)
    return 0

def db_6():
    global r6
    rev = None
    if c14 == c6:
        if z14 < z6:
            push(North)
            dcur_6()
            dae_14(North)
            return 7
        if not rev:
            if z14 > z6:
                rev = R_24
    if c7 == c6:
        if z7 < z6:
            push(East)
            dcur_6()
            dae_7(East)
            return 7
        if not rev:
            if z7 > z6:
                rev = R_25
    if c62 == c6:
        if z62 < z6:
            push(South)
            dcur_6()
            dae_62(South)
            return 7
        if not rev:
            if z62 > z6:
                rev = R_26
    if c5 == c6:
        if z5 < z6:
            push(West)
            dcur_6()
            dae_5(West)
            return 7
        if not rev:
            if z5 > z6:
                rev = R_27
    r6 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_6(rbd)
        return b1
    if r14:
        if exr_14(rt_0_1):
            return 15
    if r7:
        if exr_7(rt_1_0):
            return 8
    if r62:
        if exr_62(rt_0_7):
            return 63
    if r5:
        if exr_5(rt_7_0):
            return 6
    if z6 > 1:
        r = bf_6()
        if r:
            return exec_bf(6, r, dcur_ur_6)
    return 0

def db_7():
    global r7
    rev = None
    if c15 == c7:
        if z15 < z7:
            push(North)
            dcur_7()
            dae_15(North)
            return 8
        if not rev:
            if z15 > z7:
                rev = R_28
    if c0 == c7:
        if z0 < z7:
            push(East)
            dcur_7()
            dae_0(East)
            return 8
        if not rev:
            if z0 > z7:
                rev = R_29
    if c63 == c7:
        if z63 < z7:
            push(South)
            dcur_7()
            dae_63(South)
            return 8
        if not rev:
            if z63 > z7:
                rev = R_30
    if c6 == c7:
        if z6 < z7:
            push(West)
            dcur_7()
            dae_6(West)
            return 8
        if not rev:
            if z6 > z7:
                rev = R_31
    r7 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_7(rbd)
        return b1
    if r15:
        if exr_15(rt_0_1):
            return 16
    if r63:
        if exr_63(rt_0_7):
            return 64
    if r6:
        if exr_6(rt_7_0):
            return 7
    if z7 > 1:
        r = bf_7()
        if r:
            return exec_bf(7, r, dcur_ur_7)
    return 0

def db_8():
    global r8
    rev = None
    if c16 == c8:
        if z16 < z8:
            push(North)
            dcur_8()
            dae_16(North)
            return 9
        if not rev:
            if z16 > z8:
                rev = R_32
    if c9 == c8:
        if z9 < z8:
            push(East)
            dcur_8()
            dae_9(East)
            return 9
        if not rev:
            if z9 > z8:
                rev = R_33
    if c0 == c8:
        if z0 < z8:
            push(South)
            dcur_8()
            dae_0(South)
            return 9
        if not rev:
            if z0 > z8:
                rev = R_34
    if c15 == c8:
        if z15 < z8:
            push(West)
            dcur_8()
            dae_15(West)
            return 9
        if not rev:
            if z15 > z8:
                rev = R_35
    r8 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_8(rbd)
        return b1
    if r16:
        if exr_16(rt_0_1):
            return 17
    if r9:
        if exr_9(rt_1_0):
            return 10
    if r15:
        if exr_15(rt_7_0):
            return 16
    if z8 > 1:
        r = bf_8()
        if r:
            return exec_bf(8, r, dcur_ur_8)
    return 0

def db_9():
    global r9
    rev = None
    if c17 == c9:
        if z17 < z9:
            push(North)
            dcur_9()
            dae_17(North)
            return 10
        if not rev:
            if z17 > z9:
                rev = R_36
    if c10 == c9:
        if z10 < z9:
            push(East)
            dcur_9()
            dae_10(East)
            return 10
        if not rev:
            if z10 > z9:
                rev = R_37
    if c1 == c9:
        if z1 < z9:
            push(South)
            dcur_9()
            dae_1(South)
            return 10
        if not rev:
            if z1 > z9:
                rev = R_38
    if c8 == c9:
        if z8 < z9:
            push(West)
            dcur_9()
            dae_8(West)
            return 10
        if not rev:
            if z8 > z9:
                rev = R_39
    r9 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_9(rbd)
        return b1
    if r17:
        if exr_17(rt_0_1):
            return 18
    if r10:
        if exr_10(rt_1_0):
            return 11
    if r1:
        if exr_1(rt_0_7):
            return 2
    if r8:
        if exr_8(rt_7_0):
            return 9
    if z9 > 1:
        r = bf_9()
        if r:
            return exec_bf(9, r, dcur_ur_9)
    return 0

def db_10():
    global r10
    rev = None
    if c18 == c10:
        if z18 < z10:
            push(North)
            dcur_10()
            dae_18(North)
            return 11
        if not rev:
            if z18 > z10:
                rev = R_40
    if c11 == c10:
        if z11 < z10:
            push(East)
            dcur_10()
            dae_11(East)
            return 11
        if not rev:
            if z11 > z10:
                rev = R_41
    if c2 == c10:
        if z2 < z10:
            push(South)
            dcur_10()
            dae_2(South)
            return 11
        if not rev:
            if z2 > z10:
                rev = R_42
    if c9 == c10:
        if z9 < z10:
            push(West)
            dcur_10()
            dae_9(West)
            return 11
        if not rev:
            if z9 > z10:
                rev = R_43
    r10 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_10(rbd)
        return b1
    if r18:
        if exr_18(rt_0_1):
            return 19
    if r11:
        if exr_11(rt_1_0):
            return 12
    if r2:
        if exr_2(rt_0_7):
            return 3
    if r9:
        if exr_9(rt_7_0):
            return 10
    if z10 > 1:
        r = bf_10()
        if r:
            return exec_bf(10, r, dcur_ur_10)
    return 0

def db_11():
    global r11
    rev = None
    if c19 == c11:
        if z19 < z11:
            push(North)
            dcur_11()
            dae_19(North)
            return 12
        if not rev:
            if z19 > z11:
                rev = R_44
    if c12 == c11:
        if z12 < z11:
            push(East)
            dcur_11()
            dae_12(East)
            return 12
        if not rev:
            if z12 > z11:
                rev = R_45
    if c3 == c11:
        if z3 < z11:
            push(South)
            dcur_11()
            dae_3(South)
            return 12
        if not rev:
            if z3 > z11:
                rev = R_46
    if c10 == c11:
        if z10 < z11:
            push(West)
            dcur_11()
            dae_10(West)
            return 12
        if not rev:
            if z10 > z11:
                rev = R_47
    r11 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_11(rbd)
        return b1
    if r19:
        if exr_19(rt_0_1):
            return 20
    if r12:
        if exr_12(rt_1_0):
            return 13
    if r3:
        if exr_3(rt_0_7):
            return 4
    if r10:
        if exr_10(rt_7_0):
            return 11
    if z11 > 1:
        r = bf_11()
        if r:
            return exec_bf(11, r, dcur_ur_11)
    return 0

def db_12():
    global r12
    rev = None
    if c20 == c12:
        if z20 < z12:
            push(North)
            dcur_12()
            dae_20(North)
            return 13
        if not rev:
            if z20 > z12:
                rev = R_48
    if c13 == c12:
        if z13 < z12:
            push(East)
            dcur_12()
            dae_13(East)
            return 13
        if not rev:
            if z13 > z12:
                rev = R_49
    if c4 == c12:
        if z4 < z12:
            push(South)
            dcur_12()
            dae_4(South)
            return 13
        if not rev:
            if z4 > z12:
                rev = R_50
    if c11 == c12:
        if z11 < z12:
            push(West)
            dcur_12()
            dae_11(West)
            return 13
        if not rev:
            if z11 > z12:
                rev = R_51
    r12 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_12(rbd)
        return b1
    if r20:
        if exr_20(rt_0_1):
            return 21
    if r13:
        if exr_13(rt_1_0):
            return 14
    if r4:
        if exr_4(rt_0_7):
            return 5
    if r11:
        if exr_11(rt_7_0):
            return 12
    if z12 > 1:
        r = bf_12()
        if r:
            return exec_bf(12, r, dcur_ur_12)
    return 0

def db_13():
    global r13
    rev = None
    if c21 == c13:
        if z21 < z13:
            push(North)
            dcur_13()
            dae_21(North)
            return 14
        if not rev:
            if z21 > z13:
                rev = R_52
    if c14 == c13:
        if z14 < z13:
            push(East)
            dcur_13()
            dae_14(East)
            return 14
        if not rev:
            if z14 > z13:
                rev = R_53
    if c5 == c13:
        if z5 < z13:
            push(South)
            dcur_13()
            dae_5(South)
            return 14
        if not rev:
            if z5 > z13:
                rev = R_54
    if c12 == c13:
        if z12 < z13:
            push(West)
            dcur_13()
            dae_12(West)
            return 14
        if not rev:
            if z12 > z13:
                rev = R_55
    r13 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_13(rbd)
        return b1
    if r21:
        if exr_21(rt_0_1):
            return 22
    if r14:
        if exr_14(rt_1_0):
            return 15
    if r5:
        if exr_5(rt_0_7):
            return 6
    if r12:
        if exr_12(rt_7_0):
            return 13
    if z13 > 1:
        r = bf_13()
        if r:
            return exec_bf(13, r, dcur_ur_13)
    return 0

def db_14():
    global r14
    rev = None
    if c22 == c14:
        if z22 < z14:
            push(North)
            dcur_14()
            dae_22(North)
            return 15
        if not rev:
            if z22 > z14:
                rev = R_56
    if c15 == c14:
        if z15 < z14:
            push(East)
            dcur_14()
            dae_15(East)
            return 15
        if not rev:
            if z15 > z14:
                rev = R_57
    if c6 == c14:
        if z6 < z14:
            push(South)
            dcur_14()
            dae_6(South)
            return 15
        if not rev:
            if z6 > z14:
                rev = R_58
    if c13 == c14:
        if z13 < z14:
            push(West)
            dcur_14()
            dae_13(West)
            return 15
        if not rev:
            if z13 > z14:
                rev = R_59
    r14 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_14(rbd)
        return b1
    if r22:
        if exr_22(rt_0_1):
            return 23
    if r15:
        if exr_15(rt_1_0):
            return 16
    if r6:
        if exr_6(rt_0_7):
            return 7
    if r13:
        if exr_13(rt_7_0):
            return 14
    if z14 > 1:
        r = bf_14()
        if r:
            return exec_bf(14, r, dcur_ur_14)
    return 0

def db_15():
    global r15
    rev = None
    if c23 == c15:
        if z23 < z15:
            push(North)
            dcur_15()
            dae_23(North)
            return 16
        if not rev:
            if z23 > z15:
                rev = R_60
    if c8 == c15:
        if z8 < z15:
            push(East)
            dcur_15()
            dae_8(East)
            return 16
        if not rev:
            if z8 > z15:
                rev = R_61
    if c7 == c15:
        if z7 < z15:
            push(South)
            dcur_15()
            dae_7(South)
            return 16
        if not rev:
            if z7 > z15:
                rev = R_62
    if c14 == c15:
        if z14 < z15:
            push(West)
            dcur_15()
            dae_14(West)
            return 16
        if not rev:
            if z14 > z15:
                rev = R_63
    r15 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_15(rbd)
        return b1
    if r23:
        if exr_23(rt_0_1):
            return 24
    if r8:
        if exr_8(rt_1_0):
            return 9
    if r7:
        if exr_7(rt_0_7):
            return 8
    if r14:
        if exr_14(rt_7_0):
            return 15
    if z15 > 1:
        r = bf_15()
        if r:
            return exec_bf(15, r, dcur_ur_15)
    return 0

def db_16():
    global r16
    rev = None
    if c24 == c16:
        if z24 < z16:
            push(North)
            dcur_16()
            dae_24(North)
            return 17
        if not rev:
            if z24 > z16:
                rev = R_64
    if c17 == c16:
        if z17 < z16:
            push(East)
            dcur_16()
            dae_17(East)
            return 17
        if not rev:
            if z17 > z16:
                rev = R_65
    if c8 == c16:
        if z8 < z16:
            push(South)
            dcur_16()
            dae_8(South)
            return 17
        if not rev:
            if z8 > z16:
                rev = R_66
    if c23 == c16:
        if z23 < z16:
            push(West)
            dcur_16()
            dae_23(West)
            return 17
        if not rev:
            if z23 > z16:
                rev = R_67
    r16 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_16(rbd)
        return b1
    if r24:
        if exr_24(rt_0_1):
            return 25
    if r17:
        if exr_17(rt_1_0):
            return 18
    if r8:
        if exr_8(rt_0_7):
            return 9
    if r23:
        if exr_23(rt_7_0):
            return 24
    if z16 > 1:
        r = bf_16()
        if r:
            return exec_bf(16, r, dcur_ur_16)
    return 0

def db_17():
    global r17
    rev = None
    if c25 == c17:
        if z25 < z17:
            push(North)
            dcur_17()
            dae_25(North)
            return 18
        if not rev:
            if z25 > z17:
                rev = R_68
    if c18 == c17:
        if z18 < z17:
            push(East)
            dcur_17()
            dae_18(East)
            return 18
        if not rev:
            if z18 > z17:
                rev = R_69
    if c9 == c17:
        if z9 < z17:
            push(South)
            dcur_17()
            dae_9(South)
            return 18
        if not rev:
            if z9 > z17:
                rev = R_70
    if c16 == c17:
        if z16 < z17:
            push(West)
            dcur_17()
            dae_16(West)
            return 18
        if not rev:
            if z16 > z17:
                rev = R_71
    r17 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_17(rbd)
        return b1
    if r25:
        if exr_25(rt_0_1):
            return 26
    if r18:
        if exr_18(rt_1_0):
            return 19
    if r9:
        if exr_9(rt_0_7):
            return 10
    if r16:
        if exr_16(rt_7_0):
            return 17
    if z17 > 1:
        r = bf_17()
        if r:
            return exec_bf(17, r, dcur_ur_17)
    return 0

def db_18():
    global r18
    rev = None
    if c26 == c18:
        if z26 < z18:
            push(North)
            dcur_18()
            dae_26(North)
            return 19
        if not rev:
            if z26 > z18:
                rev = R_72
    if c19 == c18:
        if z19 < z18:
            push(East)
            dcur_18()
            dae_19(East)
            return 19
        if not rev:
            if z19 > z18:
                rev = R_73
    if c10 == c18:
        if z10 < z18:
            push(South)
            dcur_18()
            dae_10(South)
            return 19
        if not rev:
            if z10 > z18:
                rev = R_74
    if c17 == c18:
        if z17 < z18:
            push(West)
            dcur_18()
            dae_17(West)
            return 19
        if not rev:
            if z17 > z18:
                rev = R_75
    r18 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_18(rbd)
        return b1
    if r26:
        if exr_26(rt_0_1):
            return 27
    if r19:
        if exr_19(rt_1_0):
            return 20
    if r10:
        if exr_10(rt_0_7):
            return 11
    if r17:
        if exr_17(rt_7_0):
            return 18
    if z18 > 1:
        r = bf_18()
        if r:
            return exec_bf(18, r, dcur_ur_18)
    return 0

def db_19():
    global r19
    rev = None
    if c27 == c19:
        if z27 < z19:
            push(North)
            dcur_19()
            dae_27(North)
            return 20
        if not rev:
            if z27 > z19:
                rev = R_76
    if c20 == c19:
        if z20 < z19:
            push(East)
            dcur_19()
            dae_20(East)
            return 20
        if not rev:
            if z20 > z19:
                rev = R_77
    if c11 == c19:
        if z11 < z19:
            push(South)
            dcur_19()
            dae_11(South)
            return 20
        if not rev:
            if z11 > z19:
                rev = R_78
    if c18 == c19:
        if z18 < z19:
            push(West)
            dcur_19()
            dae_18(West)
            return 20
        if not rev:
            if z18 > z19:
                rev = R_79
    r19 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_19(rbd)
        return b1
    if r27:
        if exr_27(rt_0_1):
            return 28
    if r20:
        if exr_20(rt_1_0):
            return 21
    if r11:
        if exr_11(rt_0_7):
            return 12
    if r18:
        if exr_18(rt_7_0):
            return 19
    if z19 > 1:
        r = bf_19()
        if r:
            return exec_bf(19, r, dcur_ur_19)
    return 0

def db_20():
    global r20
    rev = None
    if c28 == c20:
        if z28 < z20:
            push(North)
            dcur_20()
            dae_28(North)
            return 21
        if not rev:
            if z28 > z20:
                rev = R_80
    if c21 == c20:
        if z21 < z20:
            push(East)
            dcur_20()
            dae_21(East)
            return 21
        if not rev:
            if z21 > z20:
                rev = R_81
    if c12 == c20:
        if z12 < z20:
            push(South)
            dcur_20()
            dae_12(South)
            return 21
        if not rev:
            if z12 > z20:
                rev = R_82
    if c19 == c20:
        if z19 < z20:
            push(West)
            dcur_20()
            dae_19(West)
            return 21
        if not rev:
            if z19 > z20:
                rev = R_83
    r20 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_20(rbd)
        return b1
    if r28:
        if exr_28(rt_0_1):
            return 29
    if r21:
        if exr_21(rt_1_0):
            return 22
    if r12:
        if exr_12(rt_0_7):
            return 13
    if r19:
        if exr_19(rt_7_0):
            return 20
    if z20 > 1:
        r = bf_20()
        if r:
            return exec_bf(20, r, dcur_ur_20)
    return 0

def db_21():
    global r21
    rev = None
    if c29 == c21:
        if z29 < z21:
            push(North)
            dcur_21()
            dae_29(North)
            return 22
        if not rev:
            if z29 > z21:
                rev = R_84
    if c22 == c21:
        if z22 < z21:
            push(East)
            dcur_21()
            dae_22(East)
            return 22
        if not rev:
            if z22 > z21:
                rev = R_85
    if c13 == c21:
        if z13 < z21:
            push(South)
            dcur_21()
            dae_13(South)
            return 22
        if not rev:
            if z13 > z21:
                rev = R_86
    if c20 == c21:
        if z20 < z21:
            push(West)
            dcur_21()
            dae_20(West)
            return 22
        if not rev:
            if z20 > z21:
                rev = R_87
    r21 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_21(rbd)
        return b1
    if r29:
        if exr_29(rt_0_1):
            return 30
    if r22:
        if exr_22(rt_1_0):
            return 23
    if r13:
        if exr_13(rt_0_7):
            return 14
    if r20:
        if exr_20(rt_7_0):
            return 21
    if z21 > 1:
        r = bf_21()
        if r:
            return exec_bf(21, r, dcur_ur_21)
    return 0

def db_22():
    global r22
    rev = None
    if c30 == c22:
        if z30 < z22:
            push(North)
            dcur_22()
            dae_30(North)
            return 23
        if not rev:
            if z30 > z22:
                rev = R_88
    if c23 == c22:
        if z23 < z22:
            push(East)
            dcur_22()
            dae_23(East)
            return 23
        if not rev:
            if z23 > z22:
                rev = R_89
    if c14 == c22:
        if z14 < z22:
            push(South)
            dcur_22()
            dae_14(South)
            return 23
        if not rev:
            if z14 > z22:
                rev = R_90
    if c21 == c22:
        if z21 < z22:
            push(West)
            dcur_22()
            dae_21(West)
            return 23
        if not rev:
            if z21 > z22:
                rev = R_91
    r22 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_22(rbd)
        return b1
    if r30:
        if exr_30(rt_0_1):
            return 31
    if r23:
        if exr_23(rt_1_0):
            return 24
    if r14:
        if exr_14(rt_0_7):
            return 15
    if r21:
        if exr_21(rt_7_0):
            return 22
    if z22 > 1:
        r = bf_22()
        if r:
            return exec_bf(22, r, dcur_ur_22)
    return 0

def db_23():
    global r23
    rev = None
    if c31 == c23:
        if z31 < z23:
            push(North)
            dcur_23()
            dae_31(North)
            return 24
        if not rev:
            if z31 > z23:
                rev = R_92
    if c16 == c23:
        if z16 < z23:
            push(East)
            dcur_23()
            dae_16(East)
            return 24
        if not rev:
            if z16 > z23:
                rev = R_93
    if c15 == c23:
        if z15 < z23:
            push(South)
            dcur_23()
            dae_15(South)
            return 24
        if not rev:
            if z15 > z23:
                rev = R_94
    if c22 == c23:
        if z22 < z23:
            push(West)
            dcur_23()
            dae_22(West)
            return 24
        if not rev:
            if z22 > z23:
                rev = R_95
    r23 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_23(rbd)
        return b1
    if r31:
        if exr_31(rt_0_1):
            return 32
    if r16:
        if exr_16(rt_1_0):
            return 17
    if r15:
        if exr_15(rt_0_7):
            return 16
    if r22:
        if exr_22(rt_7_0):
            return 23
    if z23 > 1:
        r = bf_23()
        if r:
            return exec_bf(23, r, dcur_ur_23)
    return 0

def db_24():
    global r24
    rev = None
    if c32 == c24:
        if z32 < z24:
            push(North)
            dcur_24()
            dae_32(North)
            return 25
        if not rev:
            if z32 > z24:
                rev = R_96
    if c25 == c24:
        if z25 < z24:
            push(East)
            dcur_24()
            dae_25(East)
            return 25
        if not rev:
            if z25 > z24:
                rev = R_97
    if c16 == c24:
        if z16 < z24:
            push(South)
            dcur_24()
            dae_16(South)
            return 25
        if not rev:
            if z16 > z24:
                rev = R_98
    if c31 == c24:
        if z31 < z24:
            push(West)
            dcur_24()
            dae_31(West)
            return 25
        if not rev:
            if z31 > z24:
                rev = R_99
    r24 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_24(rbd)
        return b1
    if r32:
        if exr_32(rt_0_1):
            return 33
    if r25:
        if exr_25(rt_1_0):
            return 26
    if r16:
        if exr_16(rt_0_7):
            return 17
    if r31:
        if exr_31(rt_7_0):
            return 32
    if z24 > 1:
        r = bf_24()
        if r:
            return exec_bf(24, r, dcur_ur_24)
    return 0

def db_25():
    global r25
    rev = None
    if c33 == c25:
        if z33 < z25:
            push(North)
            dcur_25()
            dae_33(North)
            return 26
        if not rev:
            if z33 > z25:
                rev = R_100
    if c26 == c25:
        if z26 < z25:
            push(East)
            dcur_25()
            dae_26(East)
            return 26
        if not rev:
            if z26 > z25:
                rev = R_101
    if c17 == c25:
        if z17 < z25:
            push(South)
            dcur_25()
            dae_17(South)
            return 26
        if not rev:
            if z17 > z25:
                rev = R_102
    if c24 == c25:
        if z24 < z25:
            push(West)
            dcur_25()
            dae_24(West)
            return 26
        if not rev:
            if z24 > z25:
                rev = R_103
    r25 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_25(rbd)
        return b1
    if r33:
        if exr_33(rt_0_1):
            return 34
    if r26:
        if exr_26(rt_1_0):
            return 27
    if r17:
        if exr_17(rt_0_7):
            return 18
    if r24:
        if exr_24(rt_7_0):
            return 25
    if z25 > 1:
        r = bf_25()
        if r:
            return exec_bf(25, r, dcur_ur_25)
    return 0

def db_26():
    global r26
    rev = None
    if c34 == c26:
        if z34 < z26:
            push(North)
            dcur_26()
            dae_34(North)
            return 27
        if not rev:
            if z34 > z26:
                rev = R_104
    if c27 == c26:
        if z27 < z26:
            push(East)
            dcur_26()
            dae_27(East)
            return 27
        if not rev:
            if z27 > z26:
                rev = R_105
    if c18 == c26:
        if z18 < z26:
            push(South)
            dcur_26()
            dae_18(South)
            return 27
        if not rev:
            if z18 > z26:
                rev = R_106
    if c25 == c26:
        if z25 < z26:
            push(West)
            dcur_26()
            dae_25(West)
            return 27
        if not rev:
            if z25 > z26:
                rev = R_107
    r26 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_26(rbd)
        return b1
    if r34:
        if exr_34(rt_0_1):
            return 35
    if r27:
        if exr_27(rt_1_0):
            return 28
    if r18:
        if exr_18(rt_0_7):
            return 19
    if r25:
        if exr_25(rt_7_0):
            return 26
    if z26 > 1:
        r = bf_26()
        if r:
            return exec_bf(26, r, dcur_ur_26)
    return 0

def db_27():
    global r27
    rev = None
    if c35 == c27:
        if z35 < z27:
            push(North)
            dcur_27()
            dae_35(North)
            return 28
        if not rev:
            if z35 > z27:
                rev = R_108
    if c28 == c27:
        if z28 < z27:
            push(East)
            dcur_27()
            dae_28(East)
            return 28
        if not rev:
            if z28 > z27:
                rev = R_109
    if c19 == c27:
        if z19 < z27:
            push(South)
            dcur_27()
            dae_19(South)
            return 28
        if not rev:
            if z19 > z27:
                rev = R_110
    if c26 == c27:
        if z26 < z27:
            push(West)
            dcur_27()
            dae_26(West)
            return 28
        if not rev:
            if z26 > z27:
                rev = R_111
    r27 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_27(rbd)
        return b1
    if r35:
        if exr_35(rt_0_1):
            return 36
    if r28:
        if exr_28(rt_1_0):
            return 29
    if r19:
        if exr_19(rt_0_7):
            return 20
    if r26:
        if exr_26(rt_7_0):
            return 27
    if z27 > 1:
        r = bf_27()
        if r:
            return exec_bf(27, r, dcur_ur_27)
    return 0

def db_28():
    global r28
    rev = None
    if c36 == c28:
        if z36 < z28:
            push(North)
            dcur_28()
            dae_36(North)
            return 29
        if not rev:
            if z36 > z28:
                rev = R_112
    if c29 == c28:
        if z29 < z28:
            push(East)
            dcur_28()
            dae_29(East)
            return 29
        if not rev:
            if z29 > z28:
                rev = R_113
    if c20 == c28:
        if z20 < z28:
            push(South)
            dcur_28()
            dae_20(South)
            return 29
        if not rev:
            if z20 > z28:
                rev = R_114
    if c27 == c28:
        if z27 < z28:
            push(West)
            dcur_28()
            dae_27(West)
            return 29
        if not rev:
            if z27 > z28:
                rev = R_115
    r28 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_28(rbd)
        return b1
    if r36:
        if exr_36(rt_0_1):
            return 37
    if r29:
        if exr_29(rt_1_0):
            return 30
    if r20:
        if exr_20(rt_0_7):
            return 21
    if r27:
        if exr_27(rt_7_0):
            return 28
    if z28 > 1:
        r = bf_28()
        if r:
            return exec_bf(28, r, dcur_ur_28)
    return 0

def db_29():
    global r29
    rev = None
    if c37 == c29:
        if z37 < z29:
            push(North)
            dcur_29()
            dae_37(North)
            return 30
        if not rev:
            if z37 > z29:
                rev = R_116
    if c30 == c29:
        if z30 < z29:
            push(East)
            dcur_29()
            dae_30(East)
            return 30
        if not rev:
            if z30 > z29:
                rev = R_117
    if c21 == c29:
        if z21 < z29:
            push(South)
            dcur_29()
            dae_21(South)
            return 30
        if not rev:
            if z21 > z29:
                rev = R_118
    if c28 == c29:
        if z28 < z29:
            push(West)
            dcur_29()
            dae_28(West)
            return 30
        if not rev:
            if z28 > z29:
                rev = R_119
    r29 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_29(rbd)
        return b1
    if r37:
        if exr_37(rt_0_1):
            return 38
    if r30:
        if exr_30(rt_1_0):
            return 31
    if r21:
        if exr_21(rt_0_7):
            return 22
    if r28:
        if exr_28(rt_7_0):
            return 29
    if z29 > 1:
        r = bf_29()
        if r:
            return exec_bf(29, r, dcur_ur_29)
    return 0

def db_30():
    global r30
    rev = None
    if c38 == c30:
        if z38 < z30:
            push(North)
            dcur_30()
            dae_38(North)
            return 31
        if not rev:
            if z38 > z30:
                rev = R_120
    if c31 == c30:
        if z31 < z30:
            push(East)
            dcur_30()
            dae_31(East)
            return 31
        if not rev:
            if z31 > z30:
                rev = R_121
    if c22 == c30:
        if z22 < z30:
            push(South)
            dcur_30()
            dae_22(South)
            return 31
        if not rev:
            if z22 > z30:
                rev = R_122
    if c29 == c30:
        if z29 < z30:
            push(West)
            dcur_30()
            dae_29(West)
            return 31
        if not rev:
            if z29 > z30:
                rev = R_123
    r30 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_30(rbd)
        return b1
    if r38:
        if exr_38(rt_0_1):
            return 39
    if r31:
        if exr_31(rt_1_0):
            return 32
    if r22:
        if exr_22(rt_0_7):
            return 23
    if r29:
        if exr_29(rt_7_0):
            return 30
    if z30 > 1:
        r = bf_30()
        if r:
            return exec_bf(30, r, dcur_ur_30)
    return 0

def db_31():
    global r31
    rev = None
    if c39 == c31:
        if z39 < z31:
            push(North)
            dcur_31()
            dae_39(North)
            return 32
        if not rev:
            if z39 > z31:
                rev = R_124
    if c24 == c31:
        if z24 < z31:
            push(East)
            dcur_31()
            dae_24(East)
            return 32
        if not rev:
            if z24 > z31:
                rev = R_125
    if c23 == c31:
        if z23 < z31:
            push(South)
            dcur_31()
            dae_23(South)
            return 32
        if not rev:
            if z23 > z31:
                rev = R_126
    if c30 == c31:
        if z30 < z31:
            push(West)
            dcur_31()
            dae_30(West)
            return 32
        if not rev:
            if z30 > z31:
                rev = R_127
    r31 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_31(rbd)
        return b1
    if r39:
        if exr_39(rt_0_1):
            return 40
    if r24:
        if exr_24(rt_1_0):
            return 25
    if r23:
        if exr_23(rt_0_7):
            return 24
    if r30:
        if exr_30(rt_7_0):
            return 31
    if z31 > 1:
        r = bf_31()
        if r:
            return exec_bf(31, r, dcur_ur_31)
    return 0

def db_32():
    global r32
    rev = None
    if c40 == c32:
        if z40 < z32:
            push(North)
            dcur_32()
            dae_40(North)
            return 33
        if not rev:
            if z40 > z32:
                rev = R_128
    if c33 == c32:
        if z33 < z32:
            push(East)
            dcur_32()
            dae_33(East)
            return 33
        if not rev:
            if z33 > z32:
                rev = R_129
    if c24 == c32:
        if z24 < z32:
            push(South)
            dcur_32()
            dae_24(South)
            return 33
        if not rev:
            if z24 > z32:
                rev = R_130
    if c39 == c32:
        if z39 < z32:
            push(West)
            dcur_32()
            dae_39(West)
            return 33
        if not rev:
            if z39 > z32:
                rev = R_131
    r32 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_32(rbd)
        return b1
    if r40:
        if exr_40(rt_0_1):
            return 41
    if r33:
        if exr_33(rt_1_0):
            return 34
    if r24:
        if exr_24(rt_0_7):
            return 25
    if r39:
        if exr_39(rt_7_0):
            return 40
    if z32 > 1:
        r = bf_32()
        if r:
            return exec_bf(32, r, dcur_ur_32)
    return 0

def db_33():
    global r33
    rev = None
    if c41 == c33:
        if z41 < z33:
            push(North)
            dcur_33()
            dae_41(North)
            return 34
        if not rev:
            if z41 > z33:
                rev = R_132
    if c34 == c33:
        if z34 < z33:
            push(East)
            dcur_33()
            dae_34(East)
            return 34
        if not rev:
            if z34 > z33:
                rev = R_133
    if c25 == c33:
        if z25 < z33:
            push(South)
            dcur_33()
            dae_25(South)
            return 34
        if not rev:
            if z25 > z33:
                rev = R_134
    if c32 == c33:
        if z32 < z33:
            push(West)
            dcur_33()
            dae_32(West)
            return 34
        if not rev:
            if z32 > z33:
                rev = R_135
    r33 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_33(rbd)
        return b1
    if r41:
        if exr_41(rt_0_1):
            return 42
    if r34:
        if exr_34(rt_1_0):
            return 35
    if r25:
        if exr_25(rt_0_7):
            return 26
    if r32:
        if exr_32(rt_7_0):
            return 33
    if z33 > 1:
        r = bf_33()
        if r:
            return exec_bf(33, r, dcur_ur_33)
    return 0

def db_34():
    global r34
    rev = None
    if c42 == c34:
        if z42 < z34:
            push(North)
            dcur_34()
            dae_42(North)
            return 35
        if not rev:
            if z42 > z34:
                rev = R_136
    if c35 == c34:
        if z35 < z34:
            push(East)
            dcur_34()
            dae_35(East)
            return 35
        if not rev:
            if z35 > z34:
                rev = R_137
    if c26 == c34:
        if z26 < z34:
            push(South)
            dcur_34()
            dae_26(South)
            return 35
        if not rev:
            if z26 > z34:
                rev = R_138
    if c33 == c34:
        if z33 < z34:
            push(West)
            dcur_34()
            dae_33(West)
            return 35
        if not rev:
            if z33 > z34:
                rev = R_139
    r34 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_34(rbd)
        return b1
    if r42:
        if exr_42(rt_0_1):
            return 43
    if r35:
        if exr_35(rt_1_0):
            return 36
    if r26:
        if exr_26(rt_0_7):
            return 27
    if r33:
        if exr_33(rt_7_0):
            return 34
    if z34 > 1:
        r = bf_34()
        if r:
            return exec_bf(34, r, dcur_ur_34)
    return 0

def db_35():
    global r35
    rev = None
    if c43 == c35:
        if z43 < z35:
            push(North)
            dcur_35()
            dae_43(North)
            return 36
        if not rev:
            if z43 > z35:
                rev = R_140
    if c36 == c35:
        if z36 < z35:
            push(East)
            dcur_35()
            dae_36(East)
            return 36
        if not rev:
            if z36 > z35:
                rev = R_141
    if c27 == c35:
        if z27 < z35:
            push(South)
            dcur_35()
            dae_27(South)
            return 36
        if not rev:
            if z27 > z35:
                rev = R_142
    if c34 == c35:
        if z34 < z35:
            push(West)
            dcur_35()
            dae_34(West)
            return 36
        if not rev:
            if z34 > z35:
                rev = R_143
    r35 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_35(rbd)
        return b1
    if r43:
        if exr_43(rt_0_1):
            return 44
    if r36:
        if exr_36(rt_1_0):
            return 37
    if r27:
        if exr_27(rt_0_7):
            return 28
    if r34:
        if exr_34(rt_7_0):
            return 35
    if z35 > 1:
        r = bf_35()
        if r:
            return exec_bf(35, r, dcur_ur_35)
    return 0

def db_36():
    global r36
    rev = None
    if c44 == c36:
        if z44 < z36:
            push(North)
            dcur_36()
            dae_44(North)
            return 37
        if not rev:
            if z44 > z36:
                rev = R_144
    if c37 == c36:
        if z37 < z36:
            push(East)
            dcur_36()
            dae_37(East)
            return 37
        if not rev:
            if z37 > z36:
                rev = R_145
    if c28 == c36:
        if z28 < z36:
            push(South)
            dcur_36()
            dae_28(South)
            return 37
        if not rev:
            if z28 > z36:
                rev = R_146
    if c35 == c36:
        if z35 < z36:
            push(West)
            dcur_36()
            dae_35(West)
            return 37
        if not rev:
            if z35 > z36:
                rev = R_147
    r36 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_36(rbd)
        return b1
    if r44:
        if exr_44(rt_0_1):
            return 45
    if r37:
        if exr_37(rt_1_0):
            return 38
    if r28:
        if exr_28(rt_0_7):
            return 29
    if r35:
        if exr_35(rt_7_0):
            return 36
    if z36 > 1:
        r = bf_36()
        if r:
            return exec_bf(36, r, dcur_ur_36)
    return 0

def db_37():
    global r37
    rev = None
    if c45 == c37:
        if z45 < z37:
            push(North)
            dcur_37()
            dae_45(North)
            return 38
        if not rev:
            if z45 > z37:
                rev = R_148
    if c38 == c37:
        if z38 < z37:
            push(East)
            dcur_37()
            dae_38(East)
            return 38
        if not rev:
            if z38 > z37:
                rev = R_149
    if c29 == c37:
        if z29 < z37:
            push(South)
            dcur_37()
            dae_29(South)
            return 38
        if not rev:
            if z29 > z37:
                rev = R_150
    if c36 == c37:
        if z36 < z37:
            push(West)
            dcur_37()
            dae_36(West)
            return 38
        if not rev:
            if z36 > z37:
                rev = R_151
    r37 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_37(rbd)
        return b1
    if r45:
        if exr_45(rt_0_1):
            return 46
    if r38:
        if exr_38(rt_1_0):
            return 39
    if r29:
        if exr_29(rt_0_7):
            return 30
    if r36:
        if exr_36(rt_7_0):
            return 37
    if z37 > 1:
        r = bf_37()
        if r:
            return exec_bf(37, r, dcur_ur_37)
    return 0

def db_38():
    global r38
    rev = None
    if c46 == c38:
        if z46 < z38:
            push(North)
            dcur_38()
            dae_46(North)
            return 39
        if not rev:
            if z46 > z38:
                rev = R_152
    if c39 == c38:
        if z39 < z38:
            push(East)
            dcur_38()
            dae_39(East)
            return 39
        if not rev:
            if z39 > z38:
                rev = R_153
    if c30 == c38:
        if z30 < z38:
            push(South)
            dcur_38()
            dae_30(South)
            return 39
        if not rev:
            if z30 > z38:
                rev = R_154
    if c37 == c38:
        if z37 < z38:
            push(West)
            dcur_38()
            dae_37(West)
            return 39
        if not rev:
            if z37 > z38:
                rev = R_155
    r38 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_38(rbd)
        return b1
    if r46:
        if exr_46(rt_0_1):
            return 47
    if r39:
        if exr_39(rt_1_0):
            return 40
    if r30:
        if exr_30(rt_0_7):
            return 31
    if r37:
        if exr_37(rt_7_0):
            return 38
    if z38 > 1:
        r = bf_38()
        if r:
            return exec_bf(38, r, dcur_ur_38)
    return 0

def db_39():
    global r39
    rev = None
    if c47 == c39:
        if z47 < z39:
            push(North)
            dcur_39()
            dae_47(North)
            return 40
        if not rev:
            if z47 > z39:
                rev = R_156
    if c32 == c39:
        if z32 < z39:
            push(East)
            dcur_39()
            dae_32(East)
            return 40
        if not rev:
            if z32 > z39:
                rev = R_157
    if c31 == c39:
        if z31 < z39:
            push(South)
            dcur_39()
            dae_31(South)
            return 40
        if not rev:
            if z31 > z39:
                rev = R_158
    if c38 == c39:
        if z38 < z39:
            push(West)
            dcur_39()
            dae_38(West)
            return 40
        if not rev:
            if z38 > z39:
                rev = R_159
    r39 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_39(rbd)
        return b1
    if r47:
        if exr_47(rt_0_1):
            return 48
    if r32:
        if exr_32(rt_1_0):
            return 33
    if r31:
        if exr_31(rt_0_7):
            return 32
    if r38:
        if exr_38(rt_7_0):
            return 39
    if z39 > 1:
        r = bf_39()
        if r:
            return exec_bf(39, r, dcur_ur_39)
    return 0

def db_40():
    global r40
    rev = None
    if c48 == c40:
        if z48 < z40:
            push(North)
            dcur_40()
            dae_48(North)
            return 41
        if not rev:
            if z48 > z40:
                rev = R_160
    if c41 == c40:
        if z41 < z40:
            push(East)
            dcur_40()
            dae_41(East)
            return 41
        if not rev:
            if z41 > z40:
                rev = R_161
    if c32 == c40:
        if z32 < z40:
            push(South)
            dcur_40()
            dae_32(South)
            return 41
        if not rev:
            if z32 > z40:
                rev = R_162
    if c47 == c40:
        if z47 < z40:
            push(West)
            dcur_40()
            dae_47(West)
            return 41
        if not rev:
            if z47 > z40:
                rev = R_163
    r40 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_40(rbd)
        return b1
    if r48:
        if exr_48(rt_0_1):
            return 49
    if r41:
        if exr_41(rt_1_0):
            return 42
    if r32:
        if exr_32(rt_0_7):
            return 33
    if r47:
        if exr_47(rt_7_0):
            return 48
    if z40 > 1:
        r = bf_40()
        if r:
            return exec_bf(40, r, dcur_ur_40)
    return 0

def db_41():
    global r41
    rev = None
    if c49 == c41:
        if z49 < z41:
            push(North)
            dcur_41()
            dae_49(North)
            return 42
        if not rev:
            if z49 > z41:
                rev = R_164
    if c42 == c41:
        if z42 < z41:
            push(East)
            dcur_41()
            dae_42(East)
            return 42
        if not rev:
            if z42 > z41:
                rev = R_165
    if c33 == c41:
        if z33 < z41:
            push(South)
            dcur_41()
            dae_33(South)
            return 42
        if not rev:
            if z33 > z41:
                rev = R_166
    if c40 == c41:
        if z40 < z41:
            push(West)
            dcur_41()
            dae_40(West)
            return 42
        if not rev:
            if z40 > z41:
                rev = R_167
    r41 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_41(rbd)
        return b1
    if r49:
        if exr_49(rt_0_1):
            return 50
    if r42:
        if exr_42(rt_1_0):
            return 43
    if r33:
        if exr_33(rt_0_7):
            return 34
    if r40:
        if exr_40(rt_7_0):
            return 41
    if z41 > 1:
        r = bf_41()
        if r:
            return exec_bf(41, r, dcur_ur_41)
    return 0

def db_42():
    global r42
    rev = None
    if c50 == c42:
        if z50 < z42:
            push(North)
            dcur_42()
            dae_50(North)
            return 43
        if not rev:
            if z50 > z42:
                rev = R_168
    if c43 == c42:
        if z43 < z42:
            push(East)
            dcur_42()
            dae_43(East)
            return 43
        if not rev:
            if z43 > z42:
                rev = R_169
    if c34 == c42:
        if z34 < z42:
            push(South)
            dcur_42()
            dae_34(South)
            return 43
        if not rev:
            if z34 > z42:
                rev = R_170
    if c41 == c42:
        if z41 < z42:
            push(West)
            dcur_42()
            dae_41(West)
            return 43
        if not rev:
            if z41 > z42:
                rev = R_171
    r42 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_42(rbd)
        return b1
    if r50:
        if exr_50(rt_0_1):
            return 51
    if r43:
        if exr_43(rt_1_0):
            return 44
    if r34:
        if exr_34(rt_0_7):
            return 35
    if r41:
        if exr_41(rt_7_0):
            return 42
    if z42 > 1:
        r = bf_42()
        if r:
            return exec_bf(42, r, dcur_ur_42)
    return 0

def db_43():
    global r43
    rev = None
    if c51 == c43:
        if z51 < z43:
            push(North)
            dcur_43()
            dae_51(North)
            return 44
        if not rev:
            if z51 > z43:
                rev = R_172
    if c44 == c43:
        if z44 < z43:
            push(East)
            dcur_43()
            dae_44(East)
            return 44
        if not rev:
            if z44 > z43:
                rev = R_173
    if c35 == c43:
        if z35 < z43:
            push(South)
            dcur_43()
            dae_35(South)
            return 44
        if not rev:
            if z35 > z43:
                rev = R_174
    if c42 == c43:
        if z42 < z43:
            push(West)
            dcur_43()
            dae_42(West)
            return 44
        if not rev:
            if z42 > z43:
                rev = R_175
    r43 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_43(rbd)
        return b1
    if r51:
        if exr_51(rt_0_1):
            return 52
    if r44:
        if exr_44(rt_1_0):
            return 45
    if r35:
        if exr_35(rt_0_7):
            return 36
    if r42:
        if exr_42(rt_7_0):
            return 43
    if z43 > 1:
        r = bf_43()
        if r:
            return exec_bf(43, r, dcur_ur_43)
    return 0

def db_44():
    global r44
    rev = None
    if c52 == c44:
        if z52 < z44:
            push(North)
            dcur_44()
            dae_52(North)
            return 45
        if not rev:
            if z52 > z44:
                rev = R_176
    if c45 == c44:
        if z45 < z44:
            push(East)
            dcur_44()
            dae_45(East)
            return 45
        if not rev:
            if z45 > z44:
                rev = R_177
    if c36 == c44:
        if z36 < z44:
            push(South)
            dcur_44()
            dae_36(South)
            return 45
        if not rev:
            if z36 > z44:
                rev = R_178
    if c43 == c44:
        if z43 < z44:
            push(West)
            dcur_44()
            dae_43(West)
            return 45
        if not rev:
            if z43 > z44:
                rev = R_179
    r44 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_44(rbd)
        return b1
    if r52:
        if exr_52(rt_0_1):
            return 53
    if r45:
        if exr_45(rt_1_0):
            return 46
    if r36:
        if exr_36(rt_0_7):
            return 37
    if r43:
        if exr_43(rt_7_0):
            return 44
    if z44 > 1:
        r = bf_44()
        if r:
            return exec_bf(44, r, dcur_ur_44)
    return 0

def db_45():
    global r45
    rev = None
    if c53 == c45:
        if z53 < z45:
            push(North)
            dcur_45()
            dae_53(North)
            return 46
        if not rev:
            if z53 > z45:
                rev = R_180
    if c46 == c45:
        if z46 < z45:
            push(East)
            dcur_45()
            dae_46(East)
            return 46
        if not rev:
            if z46 > z45:
                rev = R_181
    if c37 == c45:
        if z37 < z45:
            push(South)
            dcur_45()
            dae_37(South)
            return 46
        if not rev:
            if z37 > z45:
                rev = R_182
    if c44 == c45:
        if z44 < z45:
            push(West)
            dcur_45()
            dae_44(West)
            return 46
        if not rev:
            if z44 > z45:
                rev = R_183
    r45 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_45(rbd)
        return b1
    if r53:
        if exr_53(rt_0_1):
            return 54
    if r46:
        if exr_46(rt_1_0):
            return 47
    if r37:
        if exr_37(rt_0_7):
            return 38
    if r44:
        if exr_44(rt_7_0):
            return 45
    if z45 > 1:
        r = bf_45()
        if r:
            return exec_bf(45, r, dcur_ur_45)
    return 0

def db_46():
    global r46
    rev = None
    if c54 == c46:
        if z54 < z46:
            push(North)
            dcur_46()
            dae_54(North)
            return 47
        if not rev:
            if z54 > z46:
                rev = R_184
    if c47 == c46:
        if z47 < z46:
            push(East)
            dcur_46()
            dae_47(East)
            return 47
        if not rev:
            if z47 > z46:
                rev = R_185
    if c38 == c46:
        if z38 < z46:
            push(South)
            dcur_46()
            dae_38(South)
            return 47
        if not rev:
            if z38 > z46:
                rev = R_186
    if c45 == c46:
        if z45 < z46:
            push(West)
            dcur_46()
            dae_45(West)
            return 47
        if not rev:
            if z45 > z46:
                rev = R_187
    r46 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_46(rbd)
        return b1
    if r54:
        if exr_54(rt_0_1):
            return 55
    if r47:
        if exr_47(rt_1_0):
            return 48
    if r38:
        if exr_38(rt_0_7):
            return 39
    if r45:
        if exr_45(rt_7_0):
            return 46
    if z46 > 1:
        r = bf_46()
        if r:
            return exec_bf(46, r, dcur_ur_46)
    return 0

def db_47():
    global r47
    rev = None
    if c55 == c47:
        if z55 < z47:
            push(North)
            dcur_47()
            dae_55(North)
            return 48
        if not rev:
            if z55 > z47:
                rev = R_188
    if c40 == c47:
        if z40 < z47:
            push(East)
            dcur_47()
            dae_40(East)
            return 48
        if not rev:
            if z40 > z47:
                rev = R_189
    if c39 == c47:
        if z39 < z47:
            push(South)
            dcur_47()
            dae_39(South)
            return 48
        if not rev:
            if z39 > z47:
                rev = R_190
    if c46 == c47:
        if z46 < z47:
            push(West)
            dcur_47()
            dae_46(West)
            return 48
        if not rev:
            if z46 > z47:
                rev = R_191
    r47 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_47(rbd)
        return b1
    if r55:
        if exr_55(rt_0_1):
            return 56
    if r40:
        if exr_40(rt_1_0):
            return 41
    if r39:
        if exr_39(rt_0_7):
            return 40
    if r46:
        if exr_46(rt_7_0):
            return 47
    if z47 > 1:
        r = bf_47()
        if r:
            return exec_bf(47, r, dcur_ur_47)
    return 0

def db_48():
    global r48
    rev = None
    if c56 == c48:
        if z56 < z48:
            push(North)
            dcur_48()
            dae_56(North)
            return 49
        if not rev:
            if z56 > z48:
                rev = R_192
    if c49 == c48:
        if z49 < z48:
            push(East)
            dcur_48()
            dae_49(East)
            return 49
        if not rev:
            if z49 > z48:
                rev = R_193
    if c40 == c48:
        if z40 < z48:
            push(South)
            dcur_48()
            dae_40(South)
            return 49
        if not rev:
            if z40 > z48:
                rev = R_194
    if c55 == c48:
        if z55 < z48:
            push(West)
            dcur_48()
            dae_55(West)
            return 49
        if not rev:
            if z55 > z48:
                rev = R_195
    r48 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_48(rbd)
        return b1
    if r56:
        if exr_56(rt_0_1):
            return 57
    if r49:
        if exr_49(rt_1_0):
            return 50
    if r40:
        if exr_40(rt_0_7):
            return 41
    if r55:
        if exr_55(rt_7_0):
            return 56
    if z48 > 1:
        r = bf_48()
        if r:
            return exec_bf(48, r, dcur_ur_48)
    return 0

def db_49():
    global r49
    rev = None
    if c57 == c49:
        if z57 < z49:
            push(North)
            dcur_49()
            dae_57(North)
            return 50
        if not rev:
            if z57 > z49:
                rev = R_196
    if c50 == c49:
        if z50 < z49:
            push(East)
            dcur_49()
            dae_50(East)
            return 50
        if not rev:
            if z50 > z49:
                rev = R_197
    if c41 == c49:
        if z41 < z49:
            push(South)
            dcur_49()
            dae_41(South)
            return 50
        if not rev:
            if z41 > z49:
                rev = R_198
    if c48 == c49:
        if z48 < z49:
            push(West)
            dcur_49()
            dae_48(West)
            return 50
        if not rev:
            if z48 > z49:
                rev = R_199
    r49 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_49(rbd)
        return b1
    if r57:
        if exr_57(rt_0_1):
            return 58
    if r50:
        if exr_50(rt_1_0):
            return 51
    if r41:
        if exr_41(rt_0_7):
            return 42
    if r48:
        if exr_48(rt_7_0):
            return 49
    if z49 > 1:
        r = bf_49()
        if r:
            return exec_bf(49, r, dcur_ur_49)
    return 0

def db_50():
    global r50
    rev = None
    if c58 == c50:
        if z58 < z50:
            push(North)
            dcur_50()
            dae_58(North)
            return 51
        if not rev:
            if z58 > z50:
                rev = R_200
    if c51 == c50:
        if z51 < z50:
            push(East)
            dcur_50()
            dae_51(East)
            return 51
        if not rev:
            if z51 > z50:
                rev = R_201
    if c42 == c50:
        if z42 < z50:
            push(South)
            dcur_50()
            dae_42(South)
            return 51
        if not rev:
            if z42 > z50:
                rev = R_202
    if c49 == c50:
        if z49 < z50:
            push(West)
            dcur_50()
            dae_49(West)
            return 51
        if not rev:
            if z49 > z50:
                rev = R_203
    r50 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_50(rbd)
        return b1
    if r58:
        if exr_58(rt_0_1):
            return 59
    if r51:
        if exr_51(rt_1_0):
            return 52
    if r42:
        if exr_42(rt_0_7):
            return 43
    if r49:
        if exr_49(rt_7_0):
            return 50
    if z50 > 1:
        r = bf_50()
        if r:
            return exec_bf(50, r, dcur_ur_50)
    return 0

def db_51():
    global r51
    rev = None
    if c59 == c51:
        if z59 < z51:
            push(North)
            dcur_51()
            dae_59(North)
            return 52
        if not rev:
            if z59 > z51:
                rev = R_204
    if c52 == c51:
        if z52 < z51:
            push(East)
            dcur_51()
            dae_52(East)
            return 52
        if not rev:
            if z52 > z51:
                rev = R_205
    if c43 == c51:
        if z43 < z51:
            push(South)
            dcur_51()
            dae_43(South)
            return 52
        if not rev:
            if z43 > z51:
                rev = R_206
    if c50 == c51:
        if z50 < z51:
            push(West)
            dcur_51()
            dae_50(West)
            return 52
        if not rev:
            if z50 > z51:
                rev = R_207
    r51 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_51(rbd)
        return b1
    if r59:
        if exr_59(rt_0_1):
            return 60
    if r52:
        if exr_52(rt_1_0):
            return 53
    if r43:
        if exr_43(rt_0_7):
            return 44
    if r50:
        if exr_50(rt_7_0):
            return 51
    if z51 > 1:
        r = bf_51()
        if r:
            return exec_bf(51, r, dcur_ur_51)
    return 0

def db_52():
    global r52
    rev = None
    if c60 == c52:
        if z60 < z52:
            push(North)
            dcur_52()
            dae_60(North)
            return 53
        if not rev:
            if z60 > z52:
                rev = R_208
    if c53 == c52:
        if z53 < z52:
            push(East)
            dcur_52()
            dae_53(East)
            return 53
        if not rev:
            if z53 > z52:
                rev = R_209
    if c44 == c52:
        if z44 < z52:
            push(South)
            dcur_52()
            dae_44(South)
            return 53
        if not rev:
            if z44 > z52:
                rev = R_210
    if c51 == c52:
        if z51 < z52:
            push(West)
            dcur_52()
            dae_51(West)
            return 53
        if not rev:
            if z51 > z52:
                rev = R_211
    r52 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_52(rbd)
        return b1
    if r60:
        if exr_60(rt_0_1):
            return 61
    if r53:
        if exr_53(rt_1_0):
            return 54
    if r44:
        if exr_44(rt_0_7):
            return 45
    if r51:
        if exr_51(rt_7_0):
            return 52
    if z52 > 1:
        r = bf_52()
        if r:
            return exec_bf(52, r, dcur_ur_52)
    return 0

def db_53():
    global r53
    rev = None
    if c61 == c53:
        if z61 < z53:
            push(North)
            dcur_53()
            dae_61(North)
            return 54
        if not rev:
            if z61 > z53:
                rev = R_212
    if c54 == c53:
        if z54 < z53:
            push(East)
            dcur_53()
            dae_54(East)
            return 54
        if not rev:
            if z54 > z53:
                rev = R_213
    if c45 == c53:
        if z45 < z53:
            push(South)
            dcur_53()
            dae_45(South)
            return 54
        if not rev:
            if z45 > z53:
                rev = R_214
    if c52 == c53:
        if z52 < z53:
            push(West)
            dcur_53()
            dae_52(West)
            return 54
        if not rev:
            if z52 > z53:
                rev = R_215
    r53 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_53(rbd)
        return b1
    if r61:
        if exr_61(rt_0_1):
            return 62
    if r54:
        if exr_54(rt_1_0):
            return 55
    if r45:
        if exr_45(rt_0_7):
            return 46
    if r52:
        if exr_52(rt_7_0):
            return 53
    if z53 > 1:
        r = bf_53()
        if r:
            return exec_bf(53, r, dcur_ur_53)
    return 0

def db_54():
    global r54
    rev = None
    if c62 == c54:
        if z62 < z54:
            push(North)
            dcur_54()
            dae_62(North)
            return 55
        if not rev:
            if z62 > z54:
                rev = R_216
    if c55 == c54:
        if z55 < z54:
            push(East)
            dcur_54()
            dae_55(East)
            return 55
        if not rev:
            if z55 > z54:
                rev = R_217
    if c46 == c54:
        if z46 < z54:
            push(South)
            dcur_54()
            dae_46(South)
            return 55
        if not rev:
            if z46 > z54:
                rev = R_218
    if c53 == c54:
        if z53 < z54:
            push(West)
            dcur_54()
            dae_53(West)
            return 55
        if not rev:
            if z53 > z54:
                rev = R_219
    r54 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_54(rbd)
        return b1
    if r62:
        if exr_62(rt_0_1):
            return 63
    if r55:
        if exr_55(rt_1_0):
            return 56
    if r46:
        if exr_46(rt_0_7):
            return 47
    if r53:
        if exr_53(rt_7_0):
            return 54
    if z54 > 1:
        r = bf_54()
        if r:
            return exec_bf(54, r, dcur_ur_54)
    return 0

def db_55():
    global r55
    rev = None
    if c63 == c55:
        if z63 < z55:
            push(North)
            dcur_55()
            dae_63(North)
            return 56
        if not rev:
            if z63 > z55:
                rev = R_220
    if c48 == c55:
        if z48 < z55:
            push(East)
            dcur_55()
            dae_48(East)
            return 56
        if not rev:
            if z48 > z55:
                rev = R_221
    if c47 == c55:
        if z47 < z55:
            push(South)
            dcur_55()
            dae_47(South)
            return 56
        if not rev:
            if z47 > z55:
                rev = R_222
    if c54 == c55:
        if z54 < z55:
            push(West)
            dcur_55()
            dae_54(West)
            return 56
        if not rev:
            if z54 > z55:
                rev = R_223
    r55 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_55(rbd)
        return b1
    if r63:
        if exr_63(rt_0_1):
            return 64
    if r48:
        if exr_48(rt_1_0):
            return 49
    if r47:
        if exr_47(rt_0_7):
            return 48
    if r54:
        if exr_54(rt_7_0):
            return 55
    if z55 > 1:
        r = bf_55()
        if r:
            return exec_bf(55, r, dcur_ur_55)
    return 0

def db_56():
    global r56
    rev = None
    if c0 == c56:
        if z0 < z56:
            push(North)
            dcur_56()
            dae_0(North)
            return 57
        if not rev:
            if z0 > z56:
                rev = R_224
    if c57 == c56:
        if z57 < z56:
            push(East)
            dcur_56()
            dae_57(East)
            return 57
        if not rev:
            if z57 > z56:
                rev = R_225
    if c48 == c56:
        if z48 < z56:
            push(South)
            dcur_56()
            dae_48(South)
            return 57
        if not rev:
            if z48 > z56:
                rev = R_226
    if c63 == c56:
        if z63 < z56:
            push(West)
            dcur_56()
            dae_63(West)
            return 57
        if not rev:
            if z63 > z56:
                rev = R_227
    r56 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_56(rbd)
        return b1
    if r57:
        if exr_57(rt_1_0):
            return 58
    if r48:
        if exr_48(rt_0_7):
            return 49
    if r63:
        if exr_63(rt_7_0):
            return 64
    if z56 > 1:
        r = bf_56()
        if r:
            return exec_bf(56, r, dcur_ur_56)
    return 0

def db_57():
    global r57
    rev = None
    if c1 == c57:
        if z1 < z57:
            push(North)
            dcur_57()
            dae_1(North)
            return 58
        if not rev:
            if z1 > z57:
                rev = R_228
    if c58 == c57:
        if z58 < z57:
            push(East)
            dcur_57()
            dae_58(East)
            return 58
        if not rev:
            if z58 > z57:
                rev = R_229
    if c49 == c57:
        if z49 < z57:
            push(South)
            dcur_57()
            dae_49(South)
            return 58
        if not rev:
            if z49 > z57:
                rev = R_230
    if c56 == c57:
        if z56 < z57:
            push(West)
            dcur_57()
            dae_56(West)
            return 58
        if not rev:
            if z56 > z57:
                rev = R_231
    r57 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_57(rbd)
        return b1
    if r1:
        if exr_1(rt_0_1):
            return 2
    if r58:
        if exr_58(rt_1_0):
            return 59
    if r49:
        if exr_49(rt_0_7):
            return 50
    if r56:
        if exr_56(rt_7_0):
            return 57
    if z57 > 1:
        r = bf_57()
        if r:
            return exec_bf(57, r, dcur_ur_57)
    return 0

def db_58():
    global r58
    rev = None
    if c2 == c58:
        if z2 < z58:
            push(North)
            dcur_58()
            dae_2(North)
            return 59
        if not rev:
            if z2 > z58:
                rev = R_232
    if c59 == c58:
        if z59 < z58:
            push(East)
            dcur_58()
            dae_59(East)
            return 59
        if not rev:
            if z59 > z58:
                rev = R_233
    if c50 == c58:
        if z50 < z58:
            push(South)
            dcur_58()
            dae_50(South)
            return 59
        if not rev:
            if z50 > z58:
                rev = R_234
    if c57 == c58:
        if z57 < z58:
            push(West)
            dcur_58()
            dae_57(West)
            return 59
        if not rev:
            if z57 > z58:
                rev = R_235
    r58 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_58(rbd)
        return b1
    if r2:
        if exr_2(rt_0_1):
            return 3
    if r59:
        if exr_59(rt_1_0):
            return 60
    if r50:
        if exr_50(rt_0_7):
            return 51
    if r57:
        if exr_57(rt_7_0):
            return 58
    if z58 > 1:
        r = bf_58()
        if r:
            return exec_bf(58, r, dcur_ur_58)
    return 0

def db_59():
    global r59
    rev = None
    if c3 == c59:
        if z3 < z59:
            push(North)
            dcur_59()
            dae_3(North)
            return 60
        if not rev:
            if z3 > z59:
                rev = R_236
    if c60 == c59:
        if z60 < z59:
            push(East)
            dcur_59()
            dae_60(East)
            return 60
        if not rev:
            if z60 > z59:
                rev = R_237
    if c51 == c59:
        if z51 < z59:
            push(South)
            dcur_59()
            dae_51(South)
            return 60
        if not rev:
            if z51 > z59:
                rev = R_238
    if c58 == c59:
        if z58 < z59:
            push(West)
            dcur_59()
            dae_58(West)
            return 60
        if not rev:
            if z58 > z59:
                rev = R_239
    r59 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_59(rbd)
        return b1
    if r3:
        if exr_3(rt_0_1):
            return 4
    if r60:
        if exr_60(rt_1_0):
            return 61
    if r51:
        if exr_51(rt_0_7):
            return 52
    if r58:
        if exr_58(rt_7_0):
            return 59
    if z59 > 1:
        r = bf_59()
        if r:
            return exec_bf(59, r, dcur_ur_59)
    return 0

def db_60():
    global r60
    rev = None
    if c4 == c60:
        if z4 < z60:
            push(North)
            dcur_60()
            dae_4(North)
            return 61
        if not rev:
            if z4 > z60:
                rev = R_240
    if c61 == c60:
        if z61 < z60:
            push(East)
            dcur_60()
            dae_61(East)
            return 61
        if not rev:
            if z61 > z60:
                rev = R_241
    if c52 == c60:
        if z52 < z60:
            push(South)
            dcur_60()
            dae_52(South)
            return 61
        if not rev:
            if z52 > z60:
                rev = R_242
    if c59 == c60:
        if z59 < z60:
            push(West)
            dcur_60()
            dae_59(West)
            return 61
        if not rev:
            if z59 > z60:
                rev = R_243
    r60 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_60(rbd)
        return b1
    if r4:
        if exr_4(rt_0_1):
            return 5
    if r61:
        if exr_61(rt_1_0):
            return 62
    if r52:
        if exr_52(rt_0_7):
            return 53
    if r59:
        if exr_59(rt_7_0):
            return 60
    if z60 > 1:
        r = bf_60()
        if r:
            return exec_bf(60, r, dcur_ur_60)
    return 0

def db_61():
    global r61
    rev = None
    if c5 == c61:
        if z5 < z61:
            push(North)
            dcur_61()
            dae_5(North)
            return 62
        if not rev:
            if z5 > z61:
                rev = R_244
    if c62 == c61:
        if z62 < z61:
            push(East)
            dcur_61()
            dae_62(East)
            return 62
        if not rev:
            if z62 > z61:
                rev = R_245
    if c53 == c61:
        if z53 < z61:
            push(South)
            dcur_61()
            dae_53(South)
            return 62
        if not rev:
            if z53 > z61:
                rev = R_246
    if c60 == c61:
        if z60 < z61:
            push(West)
            dcur_61()
            dae_60(West)
            return 62
        if not rev:
            if z60 > z61:
                rev = R_247
    r61 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_61(rbd)
        return b1
    if r5:
        if exr_5(rt_0_1):
            return 6
    if r62:
        if exr_62(rt_1_0):
            return 63
    if r53:
        if exr_53(rt_0_7):
            return 54
    if r60:
        if exr_60(rt_7_0):
            return 61
    if z61 > 1:
        r = bf_61()
        if r:
            return exec_bf(61, r, dcur_ur_61)
    return 0

def db_62():
    global r62
    rev = None
    if c6 == c62:
        if z6 < z62:
            push(North)
            dcur_62()
            dae_6(North)
            return 63
        if not rev:
            if z6 > z62:
                rev = R_248
    if c63 == c62:
        if z63 < z62:
            push(East)
            dcur_62()
            dae_63(East)
            return 63
        if not rev:
            if z63 > z62:
                rev = R_249
    if c54 == c62:
        if z54 < z62:
            push(South)
            dcur_62()
            dae_54(South)
            return 63
        if not rev:
            if z54 > z62:
                rev = R_250
    if c61 == c62:
        if z61 < z62:
            push(West)
            dcur_62()
            dae_61(West)
            return 63
        if not rev:
            if z61 > z62:
                rev = R_251
    r62 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_62(rbd)
        return b1
    if r6:
        if exr_6(rt_0_1):
            return 7
    if r63:
        if exr_63(rt_1_0):
            return 64
    if r54:
        if exr_54(rt_0_7):
            return 55
    if r61:
        if exr_61(rt_7_0):
            return 62
    if z62 > 1:
        r = bf_62()
        if r:
            return exec_bf(62, r, dcur_ur_62)
    return 0

def db_63():
    global r63
    rev = None
    if c7 == c63:
        if z7 < z63:
            push(North)
            dcur_63()
            dae_7(North)
            return 64
        if not rev:
            if z7 > z63:
                rev = R_252
    if c56 == c63:
        if z56 < z63:
            push(East)
            dcur_63()
            dae_56(East)
            return 64
        if not rev:
            if z56 > z63:
                rev = R_253
    if c55 == c63:
        if z55 < z63:
            push(South)
            dcur_63()
            dae_55(South)
            return 64
        if not rev:
            if z55 > z63:
                rev = R_254
    if c62 == c63:
        if z62 < z63:
            push(West)
            dcur_63()
            dae_62(West)
            return 64
        if not rev:
            if z62 > z63:
                rev = R_255
    r63 = False
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        push(rbd)
        dcb()
        dae_63(rbd)
        return b1
    if r7:
        if exr_7(rt_0_1):
            return 8
    if r56:
        if exr_56(rt_1_0):
            return 57
    if r55:
        if exr_55(rt_0_7):
            return 56
    if r62:
        if exr_62(rt_7_0):
            return 63
    if z63 > 1:
        r = bf_63()
        if r:
            return exec_bf(63, r, dcur_ur_63)
    return 0

ADJ_BF = (None, ((8, North, gz_8, bf_8), (1, East, gz_1, bf_1), (56, South, gz_56, bf_56), (7, West, gz_7, bf_7)), ((9, North, gz_9, bf_9), (2, East, gz_2, bf_2), (57, South, gz_57, bf_57), (0, West, gz_0, bf_0)), ((10, North, gz_10, bf_10), (3, East, gz_3, bf_3), (58, South, gz_58, bf_58), (1, West, gz_1, bf_1)), ((11, North, gz_11, bf_11), (4, East, gz_4, bf_4), (59, South, gz_59, bf_59), (2, West, gz_2, bf_2)), ((12, North, gz_12, bf_12), (5, East, gz_5, bf_5), (60, South, gz_60, bf_60), (3, West, gz_3, bf_3)), ((13, North, gz_13, bf_13), (6, East, gz_6, bf_6), (61, South, gz_61, bf_61), (4, West, gz_4, bf_4)), ((14, North, gz_14, bf_14), (7, East, gz_7, bf_7), (62, South, gz_62, bf_62), (5, West, gz_5, bf_5)), ((15, North, gz_15, bf_15), (0, East, gz_0, bf_0), (63, South, gz_63, bf_63), (6, West, gz_6, bf_6)), ((16, North, gz_16, bf_16), (9, East, gz_9, bf_9), (0, South, gz_0, bf_0), (15, West, gz_15, bf_15)), ((17, North, gz_17, bf_17), (10, East, gz_10, bf_10), (1, South, gz_1, bf_1), (8, West, gz_8, bf_8)), ((18, North, gz_18, bf_18), (11, East, gz_11, bf_11), (2, South, gz_2, bf_2), (9, West, gz_9, bf_9)), ((19, North, gz_19, bf_19), (12, East, gz_12, bf_12), (3, South, gz_3, bf_3), (10, West, gz_10, bf_10)), ((20, North, gz_20, bf_20), (13, East, gz_13, bf_13), (4, South, gz_4, bf_4), (11, West, gz_11, bf_11)), ((21, North, gz_21, bf_21), (14, East, gz_14, bf_14), (5, South, gz_5, bf_5), (12, West, gz_12, bf_12)), ((22, North, gz_22, bf_22), (15, East, gz_15, bf_15), (6, South, gz_6, bf_6), (13, West, gz_13, bf_13)), ((23, North, gz_23, bf_23), (8, East, gz_8, bf_8), (7, South, gz_7, bf_7), (14, West, gz_14, bf_14)), ((24, North, gz_24, bf_24), (17, East, gz_17, bf_17), (8, South, gz_8, bf_8), (23, West, gz_23, bf_23)), ((25, North, gz_25, bf_25), (18, East, gz_18, bf_18), (9, South, gz_9, bf_9), (16, West, gz_16, bf_16)), ((26, North, gz_26, bf_26), (19, East, gz_19, bf_19), (10, South, gz_10, bf_10), (17, West, gz_17, bf_17)), ((27, North, gz_27, bf_27), (20, East, gz_20, bf_20), (11, South, gz_11, bf_11), (18, West, gz_18, bf_18)), ((28, North, gz_28, bf_28), (21, East, gz_21, bf_21), (12, South, gz_12, bf_12), (19, West, gz_19, bf_19)), ((29, North, gz_29, bf_29), (22, East, gz_22, bf_22), (13, South, gz_13, bf_13), (20, West, gz_20, bf_20)), ((30, North, gz_30, bf_30), (23, East, gz_23, bf_23), (14, South, gz_14, bf_14), (21, West, gz_21, bf_21)), ((31, North, gz_31, bf_31), (16, East, gz_16, bf_16), (15, South, gz_15, bf_15), (22, West, gz_22, bf_22)), ((32, North, gz_32, bf_32), (25, East, gz_25, bf_25), (16, South, gz_16, bf_16), (31, West, gz_31, bf_31)), ((33, North, gz_33, bf_33), (26, East, gz_26, bf_26), (17, South, gz_17, bf_17), (24, West, gz_24, bf_24)), ((34, North, gz_34, bf_34), (27, East, gz_27, bf_27), (18, South, gz_18, bf_18), (25, West, gz_25, bf_25)), ((35, North, gz_35, bf_35), (28, East, gz_28, bf_28), (19, South, gz_19, bf_19), (26, West, gz_26, bf_26)), ((36, North, gz_36, bf_36), (29, East, gz_29, bf_29), (20, South, gz_20, bf_20), (27, West, gz_27, bf_27)), ((37, North, gz_37, bf_37), (30, East, gz_30, bf_30), (21, South, gz_21, bf_21), (28, West, gz_28, bf_28)), ((38, North, gz_38, bf_38), (31, East, gz_31, bf_31), (22, South, gz_22, bf_22), (29, West, gz_29, bf_29)), ((39, North, gz_39, bf_39), (24, East, gz_24, bf_24), (23, South, gz_23, bf_23), (30, West, gz_30, bf_30)), ((40, North, gz_40, bf_40), (33, East, gz_33, bf_33), (24, South, gz_24, bf_24), (39, West, gz_39, bf_39)), ((41, North, gz_41, bf_41), (34, East, gz_34, bf_34), (25, South, gz_25, bf_25), (32, West, gz_32, bf_32)), ((42, North, gz_42, bf_42), (35, East, gz_35, bf_35), (26, South, gz_26, bf_26), (33, West, gz_33, bf_33)), ((43, North, gz_43, bf_43), (36, East, gz_36, bf_36), (27, South, gz_27, bf_27), (34, West, gz_34, bf_34)), ((44, North, gz_44, bf_44), (37, East, gz_37, bf_37), (28, South, gz_28, bf_28), (35, West, gz_35, bf_35)), ((45, North, gz_45, bf_45), (38, East, gz_38, bf_38), (29, South, gz_29, bf_29), (36, West, gz_36, bf_36)), ((46, North, gz_46, bf_46), (39, East, gz_39, bf_39), (30, South, gz_30, bf_30), (37, West, gz_37, bf_37)), ((47, North, gz_47, bf_47), (32, East, gz_32, bf_32), (31, South, gz_31, bf_31), (38, West, gz_38, bf_38)), ((48, North, gz_48, bf_48), (41, East, gz_41, bf_41), (32, South, gz_32, bf_32), (47, West, gz_47, bf_47)), ((49, North, gz_49, bf_49), (42, East, gz_42, bf_42), (33, South, gz_33, bf_33), (40, West, gz_40, bf_40)), ((50, North, gz_50, bf_50), (43, East, gz_43, bf_43), (34, South, gz_34, bf_34), (41, West, gz_41, bf_41)), ((51, North, gz_51, bf_51), (44, East, gz_44, bf_44), (35, South, gz_35, bf_35), (42, West, gz_42, bf_42)), ((52, North, gz_52, bf_52), (45, East, gz_45, bf_45), (36, South, gz_36, bf_36), (43, West, gz_43, bf_43)), ((53, North, gz_53, bf_53), (46, East, gz_46, bf_46), (37, South, gz_37, bf_37), (44, West, gz_44, bf_44)), ((54, North, gz_54, bf_54), (47, East, gz_47, bf_47), (38, South, gz_38, bf_38), (45, West, gz_45, bf_45)), ((55, North, gz_55, bf_55), (40, East, gz_40, bf_40), (39, South, gz_39, bf_39), (46, West, gz_46, bf_46)), ((56, North, gz_56, bf_56), (49, East, gz_49, bf_49), (40, South, gz_40, bf_40), (55, West, gz_55, bf_55)), ((57, North, gz_57, bf_57), (50, East, gz_50, bf_50), (41, South, gz_41, bf_41), (48, West, gz_48, bf_48)), ((58, North, gz_58, bf_58), (51, East, gz_51, bf_51), (42, South, gz_42, bf_42), (49, West, gz_49, bf_49)), ((59, North, gz_59, bf_59), (52, East, gz_52, bf_52), (43, South, gz_43, bf_43), (50, West, gz_50, bf_50)), ((60, North, gz_60, bf_60), (53, East, gz_53, bf_53), (44, South, gz_44, bf_44), (51, West, gz_51, bf_51)), ((61, North, gz_61, bf_61), (54, East, gz_54, bf_54), (45, South, gz_45, bf_45), (52, West, gz_52, bf_52)), ((62, North, gz_62, bf_62), (55, East, gz_55, bf_55), (46, South, gz_46, bf_46), (53, West, gz_53, bf_53)), ((63, North, gz_63, bf_63), (48, East, gz_48, bf_48), (47, South, gz_47, bf_47), (54, West, gz_54, bf_54)), ((0, North, gz_0, bf_0), (57, East, gz_57, bf_57), (48, South, gz_48, bf_48), (63, West, gz_63, bf_63)), ((1, North, gz_1, bf_1), (58, East, gz_58, bf_58), (49, South, gz_49, bf_49), (56, West, gz_56, bf_56)), ((2, North, gz_2, bf_2), (59, East, gz_59, bf_59), (50, South, gz_50, bf_50), (57, West, gz_57, bf_57)), ((3, North, gz_3, bf_3), (60, East, gz_60, bf_60), (51, South, gz_51, bf_51), (58, West, gz_58, bf_58)), ((4, North, gz_4, bf_4), (61, East, gz_61, bf_61), (52, South, gz_52, bf_52), (59, West, gz_59, bf_59)), ((5, North, gz_5, bf_5), (62, East, gz_62, bf_62), (53, South, gz_53, bf_53), (60, West, gz_60, bf_60)), ((6, North, gz_6, bf_6), (63, East, gz_63, bf_63), (54, South, gz_54, bf_54), (61, West, gz_61, bf_61)), ((7, North, gz_7, bf_7), (56, East, gz_56, bf_56), (55, South, gz_55, bf_55), (62, West, gz_62, bf_62)))

def r1bf_scan(cur):
    rf = None
    for nb, dname, gzf, bfn in ADJ_BF[cur]:
        if gzf() > 1:
            r = bfn()
            if r:
                if not r[4]:
                    return (nb, dname, r)
                if not rf:
                    rf = (nb, dname, r)
    return rf

DB = (None, db_0, db_1, db_2, db_3, db_4, db_5, db_6, db_7, db_8, db_9, db_10, db_11, db_12, db_13, db_14, db_15, db_16, db_17, db_18, db_19, db_20, db_21, db_22, db_23, db_24, db_25, db_26, db_27, db_28, db_29, db_30, db_31, db_32, db_33, db_34, db_35, db_36, db_37, db_38, db_39, db_40, db_41, db_42, db_43, db_44, db_45, db_46, db_47, db_48, db_49, db_50, db_51, db_52, db_53, db_54, db_55, db_56, db_57, db_58, db_59, db_60, db_61, db_62, db_63)
def stk_0():
    if z0 < 2:
        return None
    bz = z0
    be = None
    if z8 < bz:
        bz = z8
        be = S_0
    if z1 < bz:
        bz = z1
        be = S_1
    if z56 < bz:
        bz = z56
        be = S_2
    if z7 < bz:
        bz = z7
        be = S_3
    return be

def stk_1():
    if z1 < 2:
        return None
    bz = z1
    be = None
    if z9 < bz:
        bz = z9
        be = S_4
    if z2 < bz:
        bz = z2
        be = S_5
    if z57 < bz:
        bz = z57
        be = S_6
    if z0 < bz:
        if z0 >= 0:
            bz = z0
            be = S_7
    return be

def stk_2():
    if z2 < 2:
        return None
    bz = z2
    be = None
    if z10 < bz:
        bz = z10
        be = S_8
    if z3 < bz:
        bz = z3
        be = S_9
    if z58 < bz:
        bz = z58
        be = S_10
    if z1 < bz:
        bz = z1
        be = S_11
    return be

def stk_3():
    if z3 < 2:
        return None
    bz = z3
    be = None
    if z11 < bz:
        bz = z11
        be = S_12
    if z4 < bz:
        bz = z4
        be = S_13
    if z59 < bz:
        bz = z59
        be = S_14
    if z2 < bz:
        bz = z2
        be = S_15
    return be

def stk_4():
    if z4 < 2:
        return None
    bz = z4
    be = None
    if z12 < bz:
        bz = z12
        be = S_16
    if z5 < bz:
        bz = z5
        be = S_17
    if z60 < bz:
        bz = z60
        be = S_18
    if z3 < bz:
        bz = z3
        be = S_19
    return be

def stk_5():
    if z5 < 2:
        return None
    bz = z5
    be = None
    if z13 < bz:
        bz = z13
        be = S_20
    if z6 < bz:
        bz = z6
        be = S_21
    if z61 < bz:
        bz = z61
        be = S_22
    if z4 < bz:
        bz = z4
        be = S_23
    return be

def stk_6():
    if z6 < 2:
        return None
    bz = z6
    be = None
    if z14 < bz:
        bz = z14
        be = S_24
    if z7 < bz:
        bz = z7
        be = S_25
    if z62 < bz:
        bz = z62
        be = S_26
    if z5 < bz:
        bz = z5
        be = S_27
    return be

def stk_7():
    if z7 < 2:
        return None
    bz = z7
    be = None
    if z15 < bz:
        bz = z15
        be = S_28
    if z0 < bz:
        if z0 >= 0:
            bz = z0
            be = S_29
    if z63 < bz:
        bz = z63
        be = S_30
    if z6 < bz:
        bz = z6
        be = S_31
    return be

def stk_8():
    if z8 < 2:
        return None
    bz = z8
    be = None
    if z16 < bz:
        bz = z16
        be = S_32
    if z9 < bz:
        bz = z9
        be = S_33
    if z0 < bz:
        if z0 >= 0:
            bz = z0
            be = S_34
    if z15 < bz:
        bz = z15
        be = S_35
    return be

def stk_9():
    if z9 < 2:
        return None
    bz = z9
    be = None
    if z17 < bz:
        bz = z17
        be = S_36
    if z10 < bz:
        bz = z10
        be = S_37
    if z1 < bz:
        bz = z1
        be = S_38
    if z8 < bz:
        bz = z8
        be = S_39
    return be

def stk_10():
    if z10 < 2:
        return None
    bz = z10
    be = None
    if z18 < bz:
        bz = z18
        be = S_40
    if z11 < bz:
        bz = z11
        be = S_41
    if z2 < bz:
        bz = z2
        be = S_42
    if z9 < bz:
        bz = z9
        be = S_43
    return be

def stk_11():
    if z11 < 2:
        return None
    bz = z11
    be = None
    if z19 < bz:
        bz = z19
        be = S_44
    if z12 < bz:
        bz = z12
        be = S_45
    if z3 < bz:
        bz = z3
        be = S_46
    if z10 < bz:
        bz = z10
        be = S_47
    return be

def stk_12():
    if z12 < 2:
        return None
    bz = z12
    be = None
    if z20 < bz:
        bz = z20
        be = S_48
    if z13 < bz:
        bz = z13
        be = S_49
    if z4 < bz:
        bz = z4
        be = S_50
    if z11 < bz:
        bz = z11
        be = S_51
    return be

def stk_13():
    if z13 < 2:
        return None
    bz = z13
    be = None
    if z21 < bz:
        bz = z21
        be = S_52
    if z14 < bz:
        bz = z14
        be = S_53
    if z5 < bz:
        bz = z5
        be = S_54
    if z12 < bz:
        bz = z12
        be = S_55
    return be

def stk_14():
    if z14 < 2:
        return None
    bz = z14
    be = None
    if z22 < bz:
        bz = z22
        be = S_56
    if z15 < bz:
        bz = z15
        be = S_57
    if z6 < bz:
        bz = z6
        be = S_58
    if z13 < bz:
        bz = z13
        be = S_59
    return be

def stk_15():
    if z15 < 2:
        return None
    bz = z15
    be = None
    if z23 < bz:
        bz = z23
        be = S_60
    if z8 < bz:
        bz = z8
        be = S_61
    if z7 < bz:
        bz = z7
        be = S_62
    if z14 < bz:
        bz = z14
        be = S_63
    return be

def stk_16():
    if z16 < 2:
        return None
    bz = z16
    be = None
    if z24 < bz:
        bz = z24
        be = S_64
    if z17 < bz:
        bz = z17
        be = S_65
    if z8 < bz:
        bz = z8
        be = S_66
    if z23 < bz:
        bz = z23
        be = S_67
    return be

def stk_17():
    if z17 < 2:
        return None
    bz = z17
    be = None
    if z25 < bz:
        bz = z25
        be = S_68
    if z18 < bz:
        bz = z18
        be = S_69
    if z9 < bz:
        bz = z9
        be = S_70
    if z16 < bz:
        bz = z16
        be = S_71
    return be

def stk_18():
    if z18 < 2:
        return None
    bz = z18
    be = None
    if z26 < bz:
        bz = z26
        be = S_72
    if z19 < bz:
        bz = z19
        be = S_73
    if z10 < bz:
        bz = z10
        be = S_74
    if z17 < bz:
        bz = z17
        be = S_75
    return be

def stk_19():
    if z19 < 2:
        return None
    bz = z19
    be = None
    if z27 < bz:
        bz = z27
        be = S_76
    if z20 < bz:
        bz = z20
        be = S_77
    if z11 < bz:
        bz = z11
        be = S_78
    if z18 < bz:
        bz = z18
        be = S_79
    return be

def stk_20():
    if z20 < 2:
        return None
    bz = z20
    be = None
    if z28 < bz:
        bz = z28
        be = S_80
    if z21 < bz:
        bz = z21
        be = S_81
    if z12 < bz:
        bz = z12
        be = S_82
    if z19 < bz:
        bz = z19
        be = S_83
    return be

def stk_21():
    if z21 < 2:
        return None
    bz = z21
    be = None
    if z29 < bz:
        bz = z29
        be = S_84
    if z22 < bz:
        bz = z22
        be = S_85
    if z13 < bz:
        bz = z13
        be = S_86
    if z20 < bz:
        bz = z20
        be = S_87
    return be

def stk_22():
    if z22 < 2:
        return None
    bz = z22
    be = None
    if z30 < bz:
        bz = z30
        be = S_88
    if z23 < bz:
        bz = z23
        be = S_89
    if z14 < bz:
        bz = z14
        be = S_90
    if z21 < bz:
        bz = z21
        be = S_91
    return be

def stk_23():
    if z23 < 2:
        return None
    bz = z23
    be = None
    if z31 < bz:
        bz = z31
        be = S_92
    if z16 < bz:
        bz = z16
        be = S_93
    if z15 < bz:
        bz = z15
        be = S_94
    if z22 < bz:
        bz = z22
        be = S_95
    return be

def stk_24():
    if z24 < 2:
        return None
    bz = z24
    be = None
    if z32 < bz:
        bz = z32
        be = S_96
    if z25 < bz:
        bz = z25
        be = S_97
    if z16 < bz:
        bz = z16
        be = S_98
    if z31 < bz:
        bz = z31
        be = S_99
    return be

def stk_25():
    if z25 < 2:
        return None
    bz = z25
    be = None
    if z33 < bz:
        bz = z33
        be = S_100
    if z26 < bz:
        bz = z26
        be = S_101
    if z17 < bz:
        bz = z17
        be = S_102
    if z24 < bz:
        bz = z24
        be = S_103
    return be

def stk_26():
    if z26 < 2:
        return None
    bz = z26
    be = None
    if z34 < bz:
        bz = z34
        be = S_104
    if z27 < bz:
        bz = z27
        be = S_105
    if z18 < bz:
        bz = z18
        be = S_106
    if z25 < bz:
        bz = z25
        be = S_107
    return be

def stk_27():
    if z27 < 2:
        return None
    bz = z27
    be = None
    if z35 < bz:
        bz = z35
        be = S_108
    if z28 < bz:
        bz = z28
        be = S_109
    if z19 < bz:
        bz = z19
        be = S_110
    if z26 < bz:
        bz = z26
        be = S_111
    return be

def stk_28():
    if z28 < 2:
        return None
    bz = z28
    be = None
    if z36 < bz:
        bz = z36
        be = S_112
    if z29 < bz:
        bz = z29
        be = S_113
    if z20 < bz:
        bz = z20
        be = S_114
    if z27 < bz:
        bz = z27
        be = S_115
    return be

def stk_29():
    if z29 < 2:
        return None
    bz = z29
    be = None
    if z37 < bz:
        bz = z37
        be = S_116
    if z30 < bz:
        bz = z30
        be = S_117
    if z21 < bz:
        bz = z21
        be = S_118
    if z28 < bz:
        bz = z28
        be = S_119
    return be

def stk_30():
    if z30 < 2:
        return None
    bz = z30
    be = None
    if z38 < bz:
        bz = z38
        be = S_120
    if z31 < bz:
        bz = z31
        be = S_121
    if z22 < bz:
        bz = z22
        be = S_122
    if z29 < bz:
        bz = z29
        be = S_123
    return be

def stk_31():
    if z31 < 2:
        return None
    bz = z31
    be = None
    if z39 < bz:
        bz = z39
        be = S_124
    if z24 < bz:
        bz = z24
        be = S_125
    if z23 < bz:
        bz = z23
        be = S_126
    if z30 < bz:
        bz = z30
        be = S_127
    return be

def stk_32():
    if z32 < 2:
        return None
    bz = z32
    be = None
    if z40 < bz:
        bz = z40
        be = S_128
    if z33 < bz:
        bz = z33
        be = S_129
    if z24 < bz:
        bz = z24
        be = S_130
    if z39 < bz:
        bz = z39
        be = S_131
    return be

def stk_33():
    if z33 < 2:
        return None
    bz = z33
    be = None
    if z41 < bz:
        bz = z41
        be = S_132
    if z34 < bz:
        bz = z34
        be = S_133
    if z25 < bz:
        bz = z25
        be = S_134
    if z32 < bz:
        bz = z32
        be = S_135
    return be

def stk_34():
    if z34 < 2:
        return None
    bz = z34
    be = None
    if z42 < bz:
        bz = z42
        be = S_136
    if z35 < bz:
        bz = z35
        be = S_137
    if z26 < bz:
        bz = z26
        be = S_138
    if z33 < bz:
        bz = z33
        be = S_139
    return be

def stk_35():
    if z35 < 2:
        return None
    bz = z35
    be = None
    if z43 < bz:
        bz = z43
        be = S_140
    if z36 < bz:
        bz = z36
        be = S_141
    if z27 < bz:
        bz = z27
        be = S_142
    if z34 < bz:
        bz = z34
        be = S_143
    return be

def stk_36():
    if z36 < 2:
        return None
    bz = z36
    be = None
    if z44 < bz:
        bz = z44
        be = S_144
    if z37 < bz:
        bz = z37
        be = S_145
    if z28 < bz:
        bz = z28
        be = S_146
    if z35 < bz:
        bz = z35
        be = S_147
    return be

def stk_37():
    if z37 < 2:
        return None
    bz = z37
    be = None
    if z45 < bz:
        bz = z45
        be = S_148
    if z38 < bz:
        bz = z38
        be = S_149
    if z29 < bz:
        bz = z29
        be = S_150
    if z36 < bz:
        bz = z36
        be = S_151
    return be

def stk_38():
    if z38 < 2:
        return None
    bz = z38
    be = None
    if z46 < bz:
        bz = z46
        be = S_152
    if z39 < bz:
        bz = z39
        be = S_153
    if z30 < bz:
        bz = z30
        be = S_154
    if z37 < bz:
        bz = z37
        be = S_155
    return be

def stk_39():
    if z39 < 2:
        return None
    bz = z39
    be = None
    if z47 < bz:
        bz = z47
        be = S_156
    if z32 < bz:
        bz = z32
        be = S_157
    if z31 < bz:
        bz = z31
        be = S_158
    if z38 < bz:
        bz = z38
        be = S_159
    return be

def stk_40():
    if z40 < 2:
        return None
    bz = z40
    be = None
    if z48 < bz:
        bz = z48
        be = S_160
    if z41 < bz:
        bz = z41
        be = S_161
    if z32 < bz:
        bz = z32
        be = S_162
    if z47 < bz:
        bz = z47
        be = S_163
    return be

def stk_41():
    if z41 < 2:
        return None
    bz = z41
    be = None
    if z49 < bz:
        bz = z49
        be = S_164
    if z42 < bz:
        bz = z42
        be = S_165
    if z33 < bz:
        bz = z33
        be = S_166
    if z40 < bz:
        bz = z40
        be = S_167
    return be

def stk_42():
    if z42 < 2:
        return None
    bz = z42
    be = None
    if z50 < bz:
        bz = z50
        be = S_168
    if z43 < bz:
        bz = z43
        be = S_169
    if z34 < bz:
        bz = z34
        be = S_170
    if z41 < bz:
        bz = z41
        be = S_171
    return be

def stk_43():
    if z43 < 2:
        return None
    bz = z43
    be = None
    if z51 < bz:
        bz = z51
        be = S_172
    if z44 < bz:
        bz = z44
        be = S_173
    if z35 < bz:
        bz = z35
        be = S_174
    if z42 < bz:
        bz = z42
        be = S_175
    return be

def stk_44():
    if z44 < 2:
        return None
    bz = z44
    be = None
    if z52 < bz:
        bz = z52
        be = S_176
    if z45 < bz:
        bz = z45
        be = S_177
    if z36 < bz:
        bz = z36
        be = S_178
    if z43 < bz:
        bz = z43
        be = S_179
    return be

def stk_45():
    if z45 < 2:
        return None
    bz = z45
    be = None
    if z53 < bz:
        bz = z53
        be = S_180
    if z46 < bz:
        bz = z46
        be = S_181
    if z37 < bz:
        bz = z37
        be = S_182
    if z44 < bz:
        bz = z44
        be = S_183
    return be

def stk_46():
    if z46 < 2:
        return None
    bz = z46
    be = None
    if z54 < bz:
        bz = z54
        be = S_184
    if z47 < bz:
        bz = z47
        be = S_185
    if z38 < bz:
        bz = z38
        be = S_186
    if z45 < bz:
        bz = z45
        be = S_187
    return be

def stk_47():
    if z47 < 2:
        return None
    bz = z47
    be = None
    if z55 < bz:
        bz = z55
        be = S_188
    if z40 < bz:
        bz = z40
        be = S_189
    if z39 < bz:
        bz = z39
        be = S_190
    if z46 < bz:
        bz = z46
        be = S_191
    return be

def stk_48():
    if z48 < 2:
        return None
    bz = z48
    be = None
    if z56 < bz:
        bz = z56
        be = S_192
    if z49 < bz:
        bz = z49
        be = S_193
    if z40 < bz:
        bz = z40
        be = S_194
    if z55 < bz:
        bz = z55
        be = S_195
    return be

def stk_49():
    if z49 < 2:
        return None
    bz = z49
    be = None
    if z57 < bz:
        bz = z57
        be = S_196
    if z50 < bz:
        bz = z50
        be = S_197
    if z41 < bz:
        bz = z41
        be = S_198
    if z48 < bz:
        bz = z48
        be = S_199
    return be

def stk_50():
    if z50 < 2:
        return None
    bz = z50
    be = None
    if z58 < bz:
        bz = z58
        be = S_200
    if z51 < bz:
        bz = z51
        be = S_201
    if z42 < bz:
        bz = z42
        be = S_202
    if z49 < bz:
        bz = z49
        be = S_203
    return be

def stk_51():
    if z51 < 2:
        return None
    bz = z51
    be = None
    if z59 < bz:
        bz = z59
        be = S_204
    if z52 < bz:
        bz = z52
        be = S_205
    if z43 < bz:
        bz = z43
        be = S_206
    if z50 < bz:
        bz = z50
        be = S_207
    return be

def stk_52():
    if z52 < 2:
        return None
    bz = z52
    be = None
    if z60 < bz:
        bz = z60
        be = S_208
    if z53 < bz:
        bz = z53
        be = S_209
    if z44 < bz:
        bz = z44
        be = S_210
    if z51 < bz:
        bz = z51
        be = S_211
    return be

def stk_53():
    if z53 < 2:
        return None
    bz = z53
    be = None
    if z61 < bz:
        bz = z61
        be = S_212
    if z54 < bz:
        bz = z54
        be = S_213
    if z45 < bz:
        bz = z45
        be = S_214
    if z52 < bz:
        bz = z52
        be = S_215
    return be

def stk_54():
    if z54 < 2:
        return None
    bz = z54
    be = None
    if z62 < bz:
        bz = z62
        be = S_216
    if z55 < bz:
        bz = z55
        be = S_217
    if z46 < bz:
        bz = z46
        be = S_218
    if z53 < bz:
        bz = z53
        be = S_219
    return be

def stk_55():
    if z55 < 2:
        return None
    bz = z55
    be = None
    if z63 < bz:
        bz = z63
        be = S_220
    if z48 < bz:
        bz = z48
        be = S_221
    if z47 < bz:
        bz = z47
        be = S_222
    if z54 < bz:
        bz = z54
        be = S_223
    return be

def stk_56():
    if z56 < 2:
        return None
    bz = z56
    be = None
    if z0 < bz:
        if z0 >= 0:
            bz = z0
            be = S_224
    if z57 < bz:
        bz = z57
        be = S_225
    if z48 < bz:
        bz = z48
        be = S_226
    if z63 < bz:
        bz = z63
        be = S_227
    return be

def stk_57():
    if z57 < 2:
        return None
    bz = z57
    be = None
    if z1 < bz:
        bz = z1
        be = S_228
    if z58 < bz:
        bz = z58
        be = S_229
    if z49 < bz:
        bz = z49
        be = S_230
    if z56 < bz:
        bz = z56
        be = S_231
    return be

def stk_58():
    if z58 < 2:
        return None
    bz = z58
    be = None
    if z2 < bz:
        bz = z2
        be = S_232
    if z59 < bz:
        bz = z59
        be = S_233
    if z50 < bz:
        bz = z50
        be = S_234
    if z57 < bz:
        bz = z57
        be = S_235
    return be

def stk_59():
    if z59 < 2:
        return None
    bz = z59
    be = None
    if z3 < bz:
        bz = z3
        be = S_236
    if z60 < bz:
        bz = z60
        be = S_237
    if z51 < bz:
        bz = z51
        be = S_238
    if z58 < bz:
        bz = z58
        be = S_239
    return be

def stk_60():
    if z60 < 2:
        return None
    bz = z60
    be = None
    if z4 < bz:
        bz = z4
        be = S_240
    if z61 < bz:
        bz = z61
        be = S_241
    if z52 < bz:
        bz = z52
        be = S_242
    if z59 < bz:
        bz = z59
        be = S_243
    return be

def stk_61():
    if z61 < 2:
        return None
    bz = z61
    be = None
    if z5 < bz:
        bz = z5
        be = S_244
    if z62 < bz:
        bz = z62
        be = S_245
    if z53 < bz:
        bz = z53
        be = S_246
    if z60 < bz:
        bz = z60
        be = S_247
    return be

def stk_62():
    if z62 < 2:
        return None
    bz = z62
    be = None
    if z6 < bz:
        bz = z6
        be = S_248
    if z63 < bz:
        bz = z63
        be = S_249
    if z54 < bz:
        bz = z54
        be = S_250
    if z61 < bz:
        bz = z61
        be = S_251
    return be

def stk_63():
    if z63 < 2:
        return None
    bz = z63
    be = None
    if z7 < bz:
        bz = z7
        be = S_252
    if z56 < bz:
        bz = z56
        be = S_253
    if z55 < bz:
        bz = z55
        be = S_254
    if z62 < bz:
        bz = z62
        be = S_255
    return be

def find_r1stk(cur):
    for nb1 in ADJ1[cur]:
        r = STK[nb1]()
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


if __name__ == "__main__":
    lb_mushrooms_single()
