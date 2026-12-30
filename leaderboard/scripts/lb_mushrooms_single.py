from __builtins__ import *
# 完整轮时间：4:03.110（2026-12-30 v15 Rust 固定 1–8 种子均值，8/8 全胜较 v14 省 1.416s；原版 C# seed 1 耗时 241.176s，省 1.476s）。
# 生成自：leaderboard/research/lb_mushrooms_single/mushroom_single_gen.py
# 生成配置：leaderboard/research/lb_mushrooms_single/lb_mushrooms_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

def lb_mushrooms_single():
    global q
    global idle
    global cur
    db_fn = DB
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
                init_z(IZ_H5)
                uncover_field()
                init_ready()
                field_quota = 96
                cur = 7
            elif rem_matches <= 24:
                bottom_z = get_pos_z() - 1
                init_z(IZ_B1_H5)
                uncover_b1()
                init_ready_b1()
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 52:
                bottom_z = get_pos_z() - 1
                init_z(IZ_B2_H5)
                uncover_b12()
                init_ready_b2()
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z(IZ_H5)
                uncover_field()
                init_ready()
                field_quota = rem_matches
                cur = 7
        else:
            if rem_matches >= 128:
                init_z(IZ_H6)
                uncover_field()
                init_ready()
                field_quota = 128
                cur = 7
            elif rem_matches <= 32:
                bottom_z = get_pos_z() - 1
                init_z(IZ_B1_H6)
                uncover_b1()
                init_ready_b1()
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 68:
                bottom_z = get_pos_z() - 1
                init_z(IZ_B2_H6)
                uncover_b12()
                init_ready_b2()
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z(IZ_H6)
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
            if not q:
                break

            if not idle:
                se = stk_at(cur)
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
            se = stk_at(cur)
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
                        se = stk_at(a1)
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


F8 = (False, False, False, False, False, False, False, False)

Z8 = (0, 0, 0, 0, 0, 0, 0, 0)

N8 = (None, None, None, None, None, None, None, None)

M2_8 = (-2, -2, -2, -2, -2, -2, -2, -2)

ZC_0 = (None, -1, 0)

ZC_1 = (ZC_0, 0, 0)

ZC_2 = (ZC_1, 1, 0)

ZC_3 = (ZC_2, 2, 1)

ZC_4 = (ZC_3, 3, 1)

ZC_5 = (ZC_4, 4, 1)

ZC_6 = (ZC_5, 5, 1)

ZC_7 = (ZC_6, 6, 1)

ZC_8 = (ZC_7, 7, 1)

ZC_9 = (ZC_8, 8, 1)

ZC_10 = (ZC_9, 9, 1)

ZC_11 = (ZC_10, 10, 1)

ZC_12 = (ZC_11, 11, 1)

ZC_13 = (ZC_12, 12, 1)

ZC_14 = (ZC_13, 13, 1)

ZC_15 = (ZC_14, 14, 1)

ZC_16 = (ZC_15, 15, 1)

ZC_17 = (ZC_16, 16, 1)

ZC_99 = (None, 98, 0)

Z_CH = (ZC_0, ZC_1, ZC_2, ZC_3, ZC_4, ZC_5, ZC_6, ZC_7, ZC_8, ZC_9, ZC_10, ZC_11, ZC_12, ZC_13, ZC_14, ZC_15, ZC_16, ZC_17)

q, idle, cur = (None, 0, 1)

c0, c1, c2, c3, c4, c5, c6, c7 = M2_8

c8, c9, c10, c11, c12, c13, c14, c15 = M2_8

c16, c17, c18, c19, c20, c21, c22, c23 = M2_8

c24, c25, c26, c27, c28, c29, c30, c31 = M2_8

c32, c33, c34, c35, c36, c37, c38, c39 = M2_8

c40, c41, c42, c43, c44, c45, c46, c47 = M2_8

c48, c49, c50, c51, c52, c53, c54, c55 = M2_8

c56, c57, c58, c59, c60, c61, c62, c63 = M2_8

z0, z1, z2, z3, z4, z5, z6, z7 = Z8

z8, z9, z10, z11, z12, z13, z14, z15 = Z8

z16, z17, z18, z19, z20, z21, z22, z23 = Z8

z24, z25, z26, z27, z28, z29, z30, z31 = Z8

z32, z33, z34, z35, z36, z37, z38, z39 = Z8

z40, z41, z42, z43, z44, z45, z46, z47 = Z8

z48, z49, z50, z51, z52, z53, z54, z55 = Z8

z56, z57, z58, z59, z60, z61, z62, z63 = Z8

zc0, zc1, zc2, zc3, zc4, zc5, zc6, zc7 = N8

zc8, zc9, zc10, zc11, zc12, zc13, zc14, zc15 = N8

zc16, zc17, zc18, zc19, zc20, zc21, zc22, zc23 = N8

zc24, zc25, zc26, zc27, zc28, zc29, zc30, zc31 = N8

zc32, zc33, zc34, zc35, zc36, zc37, zc38, zc39 = N8

zc40, zc41, zc42, zc43, zc44, zc45, zc46, zc47 = N8

zc48, zc49, zc50, zc51, zc52, zc53, zc54, zc55 = N8

zc56, zc57, zc58, zc59, zc60, zc61, zc62, zc63 = N8

g2_0, g2_1, g2_2, g2_3, g2_4, g2_5, g2_6, g2_7 = Z8

g2_8, g2_9, g2_10, g2_11, g2_12, g2_13, g2_14, g2_15 = Z8

g2_16, g2_17, g2_18, g2_19, g2_20, g2_21, g2_22, g2_23 = Z8

g2_24, g2_25, g2_26, g2_27, g2_28, g2_29, g2_30, g2_31 = Z8

g2_32, g2_33, g2_34, g2_35, g2_36, g2_37, g2_38, g2_39 = Z8

g2_40, g2_41, g2_42, g2_43, g2_44, g2_45, g2_46, g2_47 = Z8

g2_48, g2_49, g2_50, g2_51, g2_52, g2_53, g2_54, g2_55 = Z8

g2_56, g2_57, g2_58, g2_59, g2_60, g2_61, g2_62, g2_63 = Z8

r0, r1, r2, r3, r4, r5, r6, r7 = F8

r8, r9, r10, r11, r12, r13, r14, r15 = F8

r16, r17, r18, r19, r20, r21, r22, r23 = F8

r24, r25, r26, r27, r28, r29, r30, r31 = F8

r32, r33, r34, r35, r36, r37, r38, r39 = F8

r40, r41, r42, r43, r44, r45, r46, r47 = F8

r48, r49, r50, r51, r52, r53, r54, r55 = F8

r56, r57, r58, r59, r60, r61, r62, r63 = F8

row0, row1, row2, row3, row4, row5, row6, row7 = F8

T_Z_0 = (-1, 2, 5, 5, 5, 5, 4, 5)

T_ZC_1 = (None, ZC_2, ZC_5, ZC_5, ZC_5, ZC_5, ZC_4, ZC_5)

T_G2_2 = (0, 1, 1, 1, 1, 1, 1, 1)

T_Z_3 = (2, 4, 5, 4, 4, 4, 4, 5)

T_ZC_4 = (ZC_2, ZC_4, ZC_5, ZC_4, ZC_4, ZC_4, ZC_4, ZC_5)

T_G2_5 = (1, 1, 1, 1, 1, 1, 1, 1)

T_Z_6 = (5, 4, 5, 4, 5, 5, 4, 5)

T_ZC_7 = (ZC_5, ZC_4, ZC_5, ZC_4, ZC_5, ZC_5, ZC_4, ZC_5)

T_Z_8 = (5, 4, 4, 4, 5, 5, 4, 5)

T_ZC_9 = (ZC_5, ZC_4, ZC_4, ZC_4, ZC_5, ZC_5, ZC_4, ZC_5)

IZ_H5 = ((T_Z_0, T_Z_3, T_Z_6, T_Z_6, T_Z_6, T_Z_6, T_Z_6, T_Z_8), (T_ZC_1, T_ZC_4, T_ZC_7, T_ZC_7, T_ZC_7, T_ZC_7, T_ZC_7, T_ZC_9), (T_G2_2, T_G2_5, T_G2_5, T_G2_5, T_G2_5, T_G2_5, T_G2_5, T_G2_5))

T_Z_10 = (0, 3, 6, 6, 6, 6, 5, 6)

T_ZC_11 = (ZC_0, ZC_3, ZC_6, ZC_6, ZC_6, ZC_6, ZC_5, ZC_6)

T_Z_12 = (3, 5, 6, 5, 5, 5, 5, 6)

T_ZC_13 = (ZC_3, ZC_5, ZC_6, ZC_5, ZC_5, ZC_5, ZC_5, ZC_6)

T_Z_14 = (6, 5, 6, 5, 6, 6, 5, 6)

T_ZC_15 = (ZC_6, ZC_5, ZC_6, ZC_5, ZC_6, ZC_6, ZC_5, ZC_6)

T_Z_16 = (6, 5, 5, 5, 6, 6, 5, 6)

T_ZC_17 = (ZC_6, ZC_5, ZC_5, ZC_5, ZC_6, ZC_6, ZC_5, ZC_6)

IZ_H6 = ((T_Z_10, T_Z_12, T_Z_14, T_Z_14, T_Z_14, T_Z_14, T_Z_14, T_Z_16), (T_ZC_11, T_ZC_13, T_ZC_15, T_ZC_15, T_ZC_15, T_ZC_15, T_ZC_15, T_ZC_17), (T_G2_2, T_G2_5, T_G2_5, T_G2_5, T_G2_5, T_G2_5, T_G2_5, T_G2_5))

T_Z_18 = (-1, 2, 5, 99, 99, 99, 99, 99)

T_ZC_19 = (None, ZC_2, ZC_5, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99)

T_G2_20 = (0, 1, 1, 0, 0, 0, 0, 0)

T_Z_21 = (2, 4, 5, 99, 99, 99, 99, 99)

T_ZC_22 = (ZC_2, ZC_4, ZC_5, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99)

T_G2_23 = (1, 1, 1, 0, 0, 0, 0, 0)

T_Z_24 = (5, 4, 5, 99, 99, 99, 99, 99)

T_ZC_25 = (ZC_5, ZC_4, ZC_5, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99)

T_Z_26 = (5, 4, 99, 99, 99, 99, 99, 99)

T_ZC_27 = (ZC_5, ZC_4, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99)

T_G2_28 = (1, 1, 0, 0, 0, 0, 0, 0)

IZ_B1_H5 = ((T_Z_18, T_Z_21, T_Z_24, T_Z_24, T_Z_24, T_Z_24, T_Z_24, T_Z_26), (T_ZC_19, T_ZC_22, T_ZC_25, T_ZC_25, T_ZC_25, T_ZC_25, T_ZC_25, T_ZC_27), (T_G2_20, T_G2_23, T_G2_23, T_G2_23, T_G2_23, T_G2_23, T_G2_23, T_G2_28))

T_Z_29 = (0, 3, 6, 99, 99, 99, 99, 99)

T_ZC_30 = (ZC_0, ZC_3, ZC_6, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99)

T_Z_31 = (3, 5, 6, 99, 99, 99, 99, 99)

T_ZC_32 = (ZC_3, ZC_5, ZC_6, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99)

T_Z_33 = (6, 5, 6, 99, 99, 99, 99, 99)

T_ZC_34 = (ZC_6, ZC_5, ZC_6, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99)

T_Z_35 = (6, 5, 99, 99, 99, 99, 99, 99)

T_ZC_36 = (ZC_6, ZC_5, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99, ZC_99)

IZ_B1_H6 = ((T_Z_29, T_Z_31, T_Z_33, T_Z_33, T_Z_33, T_Z_33, T_Z_33, T_Z_35), (T_ZC_30, T_ZC_32, T_ZC_34, T_ZC_34, T_ZC_34, T_ZC_34, T_ZC_34, T_ZC_36), (T_G2_20, T_G2_23, T_G2_23, T_G2_23, T_G2_23, T_G2_23, T_G2_23, T_G2_28))

T_Z_37 = (-1, 2, 5, 5, 99, 99, 99, 99)

T_ZC_38 = (None, ZC_2, ZC_5, ZC_5, ZC_99, ZC_99, ZC_99, ZC_99)

T_G2_39 = (0, 1, 1, 1, 0, 0, 0, 0)

T_Z_40 = (2, 4, 5, 4, 99, 99, 99, 99)

T_ZC_41 = (ZC_2, ZC_4, ZC_5, ZC_4, ZC_99, ZC_99, ZC_99, ZC_99)

T_G2_42 = (1, 1, 1, 1, 0, 0, 0, 0)

T_Z_43 = (5, 4, 5, 4, 5, 99, 99, 99)

T_ZC_44 = (ZC_5, ZC_4, ZC_5, ZC_4, ZC_5, ZC_99, ZC_99, ZC_99)

T_G2_45 = (1, 1, 1, 1, 1, 0, 0, 0)

T_Z_46 = (5, 4, 4, 4, 5, 99, 99, 99)

T_ZC_47 = (ZC_5, ZC_4, ZC_4, ZC_4, ZC_5, ZC_99, ZC_99, ZC_99)

IZ_B2_H5 = ((T_Z_37, T_Z_40, T_Z_43, T_Z_43, T_Z_43, T_Z_43, T_Z_43, T_Z_46), (T_ZC_38, T_ZC_41, T_ZC_44, T_ZC_44, T_ZC_44, T_ZC_44, T_ZC_44, T_ZC_47), (T_G2_39, T_G2_42, T_G2_45, T_G2_45, T_G2_45, T_G2_45, T_G2_45, T_G2_45))

T_Z_48 = (0, 3, 6, 6, 99, 99, 99, 99)

T_ZC_49 = (ZC_0, ZC_3, ZC_6, ZC_6, ZC_99, ZC_99, ZC_99, ZC_99)

T_Z_50 = (3, 5, 6, 5, 99, 99, 99, 99)

T_ZC_51 = (ZC_3, ZC_5, ZC_6, ZC_5, ZC_99, ZC_99, ZC_99, ZC_99)

T_Z_52 = (6, 5, 6, 5, 6, 99, 99, 99)

T_ZC_53 = (ZC_6, ZC_5, ZC_6, ZC_5, ZC_6, ZC_99, ZC_99, ZC_99)

T_Z_54 = (6, 5, 5, 5, 6, 99, 99, 99)

T_ZC_55 = (ZC_6, ZC_5, ZC_5, ZC_5, ZC_6, ZC_99, ZC_99, ZC_99)

IZ_B2_H6 = ((T_Z_48, T_Z_50, T_Z_52, T_Z_52, T_Z_52, T_Z_52, T_Z_52, T_Z_54), (T_ZC_49, T_ZC_51, T_ZC_53, T_ZC_53, T_ZC_53, T_ZC_53, T_ZC_53, T_ZC_55), (T_G2_39, T_G2_42, T_G2_45, T_G2_45, T_G2_45, T_G2_45, T_G2_45, T_G2_45))

def init_z(spec):
    global c0
    global z0
    global r0
    global zc0
    global g2_0
    global c1
    global z1
    global r1
    global zc1
    global g2_1
    global c2
    global z2
    global r2
    global zc2
    global g2_2
    global c3
    global z3
    global r3
    global zc3
    global g2_3
    global c4
    global z4
    global r4
    global zc4
    global g2_4
    global c5
    global z5
    global r5
    global zc5
    global g2_5
    global c6
    global z6
    global r6
    global zc6
    global g2_6
    global c7
    global z7
    global r7
    global zc7
    global g2_7
    global c8
    global z8
    global r8
    global zc8
    global g2_8
    global c9
    global z9
    global r9
    global zc9
    global g2_9
    global c10
    global z10
    global r10
    global zc10
    global g2_10
    global c11
    global z11
    global r11
    global zc11
    global g2_11
    global c12
    global z12
    global r12
    global zc12
    global g2_12
    global c13
    global z13
    global r13
    global zc13
    global g2_13
    global c14
    global z14
    global r14
    global zc14
    global g2_14
    global c15
    global z15
    global r15
    global zc15
    global g2_15
    global c16
    global z16
    global r16
    global zc16
    global g2_16
    global c17
    global z17
    global r17
    global zc17
    global g2_17
    global c18
    global z18
    global r18
    global zc18
    global g2_18
    global c19
    global z19
    global r19
    global zc19
    global g2_19
    global c20
    global z20
    global r20
    global zc20
    global g2_20
    global c21
    global z21
    global r21
    global zc21
    global g2_21
    global c22
    global z22
    global r22
    global zc22
    global g2_22
    global c23
    global z23
    global r23
    global zc23
    global g2_23
    global c24
    global z24
    global r24
    global zc24
    global g2_24
    global c25
    global z25
    global r25
    global zc25
    global g2_25
    global c26
    global z26
    global r26
    global zc26
    global g2_26
    global c27
    global z27
    global r27
    global zc27
    global g2_27
    global c28
    global z28
    global r28
    global zc28
    global g2_28
    global c29
    global z29
    global r29
    global zc29
    global g2_29
    global c30
    global z30
    global r30
    global zc30
    global g2_30
    global c31
    global z31
    global r31
    global zc31
    global g2_31
    global c32
    global z32
    global r32
    global zc32
    global g2_32
    global c33
    global z33
    global r33
    global zc33
    global g2_33
    global c34
    global z34
    global r34
    global zc34
    global g2_34
    global c35
    global z35
    global r35
    global zc35
    global g2_35
    global c36
    global z36
    global r36
    global zc36
    global g2_36
    global c37
    global z37
    global r37
    global zc37
    global g2_37
    global c38
    global z38
    global r38
    global zc38
    global g2_38
    global c39
    global z39
    global r39
    global zc39
    global g2_39
    global c40
    global z40
    global r40
    global zc40
    global g2_40
    global c41
    global z41
    global r41
    global zc41
    global g2_41
    global c42
    global z42
    global r42
    global zc42
    global g2_42
    global c43
    global z43
    global r43
    global zc43
    global g2_43
    global c44
    global z44
    global r44
    global zc44
    global g2_44
    global c45
    global z45
    global r45
    global zc45
    global g2_45
    global c46
    global z46
    global r46
    global zc46
    global g2_46
    global c47
    global z47
    global r47
    global zc47
    global g2_47
    global c48
    global z48
    global r48
    global zc48
    global g2_48
    global c49
    global z49
    global r49
    global zc49
    global g2_49
    global c50
    global z50
    global r50
    global zc50
    global g2_50
    global c51
    global z51
    global r51
    global zc51
    global g2_51
    global c52
    global z52
    global r52
    global zc52
    global g2_52
    global c53
    global z53
    global r53
    global zc53
    global g2_53
    global c54
    global z54
    global r54
    global zc54
    global g2_54
    global c55
    global z55
    global r55
    global zc55
    global g2_55
    global c56
    global z56
    global r56
    global zc56
    global g2_56
    global c57
    global z57
    global r57
    global zc57
    global g2_57
    global c58
    global z58
    global r58
    global zc58
    global g2_58
    global c59
    global z59
    global r59
    global zc59
    global g2_59
    global c60
    global z60
    global r60
    global zc60
    global g2_60
    global c61
    global z61
    global r61
    global zc61
    global g2_61
    global c62
    global z62
    global r62
    global zc62
    global g2_62
    global c63
    global z63
    global r63
    global zc63
    global g2_63
    global row0
    global row1
    global row2
    global row3
    global row4
    global row5
    global row6
    global row7
    zt, zct, g2t = spec
    z0r, z1r, z2r, z3r, z4r, z5r, z6r, z7r = zt
    zc0r, zc1r, zc2r, zc3r, zc4r, zc5r, zc6r, zc7r = zct
    g0r, g1r, g2r, g3r, g4r, g5r, g6r, g7r = g2t
    c0, c1, c2, c3, c4, c5, c6, c7 = M2_8
    z0, z1, z2, z3, z4, z5, z6, z7 = z0r
    r0, r1, r2, r3, r4, r5, r6, r7 = F8
    zc0, zc1, zc2, zc3, zc4, zc5, zc6, zc7 = zc0r
    g2_0, g2_1, g2_2, g2_3, g2_4, g2_5, g2_6, g2_7 = g0r
    c8, c9, c10, c11, c12, c13, c14, c15 = M2_8
    z8, z9, z10, z11, z12, z13, z14, z15 = z1r
    r8, r9, r10, r11, r12, r13, r14, r15 = F8
    zc8, zc9, zc10, zc11, zc12, zc13, zc14, zc15 = zc1r
    g2_8, g2_9, g2_10, g2_11, g2_12, g2_13, g2_14, g2_15 = g1r
    c16, c17, c18, c19, c20, c21, c22, c23 = M2_8
    z16, z17, z18, z19, z20, z21, z22, z23 = z2r
    r16, r17, r18, r19, r20, r21, r22, r23 = F8
    zc16, zc17, zc18, zc19, zc20, zc21, zc22, zc23 = zc2r
    g2_16, g2_17, g2_18, g2_19, g2_20, g2_21, g2_22, g2_23 = g2r
    c24, c25, c26, c27, c28, c29, c30, c31 = M2_8
    z24, z25, z26, z27, z28, z29, z30, z31 = z3r
    r24, r25, r26, r27, r28, r29, r30, r31 = F8
    zc24, zc25, zc26, zc27, zc28, zc29, zc30, zc31 = zc3r
    g2_24, g2_25, g2_26, g2_27, g2_28, g2_29, g2_30, g2_31 = g3r
    c32, c33, c34, c35, c36, c37, c38, c39 = M2_8
    z32, z33, z34, z35, z36, z37, z38, z39 = z4r
    r32, r33, r34, r35, r36, r37, r38, r39 = F8
    zc32, zc33, zc34, zc35, zc36, zc37, zc38, zc39 = zc4r
    g2_32, g2_33, g2_34, g2_35, g2_36, g2_37, g2_38, g2_39 = g4r
    c40, c41, c42, c43, c44, c45, c46, c47 = M2_8
    z40, z41, z42, z43, z44, z45, z46, z47 = z5r
    r40, r41, r42, r43, r44, r45, r46, r47 = F8
    zc40, zc41, zc42, zc43, zc44, zc45, zc46, zc47 = zc5r
    g2_40, g2_41, g2_42, g2_43, g2_44, g2_45, g2_46, g2_47 = g5r
    c48, c49, c50, c51, c52, c53, c54, c55 = M2_8
    z48, z49, z50, z51, z52, z53, z54, z55 = z6r
    r48, r49, r50, r51, r52, r53, r54, r55 = F8
    zc48, zc49, zc50, zc51, zc52, zc53, zc54, zc55 = zc6r
    g2_48, g2_49, g2_50, g2_51, g2_52, g2_53, g2_54, g2_55 = g6r
    c56, c57, c58, c59, c60, c61, c62, c63 = M2_8
    z56, z57, z58, z59, z60, z61, z62, z63 = z7r
    r56, r57, r58, r59, r60, r61, r62, r63 = F8
    zc56, zc57, zc58, zc59, zc60, zc61, zc62, zc63 = zc7r
    g2_56, g2_57, g2_58, g2_59, g2_60, g2_61, g2_62, g2_63 = g7r
    row0, row1, row2, row3, row4, row5, row6, row7 = F8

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
    global zc0
    global z0
    global g2_0
    zc0, z0, g2_0 = zc0
    if z0:
        c0 = measure(d)
        ur_0()
    else:
        c0 = -1
def dcur_0():
    global c0
    global zc0
    global z0
    global g2_0
    oc = c0
    zc0, z0, g2_0 = zc0
    c0 = measure()
    return oc
def inc_ur_0(col):
    global c0
    global zc0
    global z0
    global g2_0
    z0 += 1
    zc0 = Z_CH[z0]
    g2_0 = z0 >= 2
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
    global zc1
    global z1
    global g2_1
    zc1, z1, g2_1 = zc1
    if z1:
        c1 = measure(d)
        ur_1()
    else:
        c1 = -1
def dcur_1():
    global c1
    global zc1
    global z1
    global g2_1
    oc = c1
    zc1, z1, g2_1 = zc1
    c1 = measure()
    return oc
def inc_ur_1(col):
    global c1
    global zc1
    global z1
    global g2_1
    z1 += 1
    zc1 = Z_CH[z1]
    g2_1 = z1 >= 2
    c1 = col
    ur_1()
def gz_1():
    return z1
def gr_1():
    return r1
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
    global zc2
    global z2
    global g2_2
    zc2, z2, g2_2 = zc2
    if z2:
        c2 = measure(d)
        ur_2()
    else:
        c2 = -1
def dcur_2():
    global c2
    global zc2
    global z2
    global g2_2
    oc = c2
    zc2, z2, g2_2 = zc2
    if z2:
        c2 = measure()
    else:
        c2 = -1
    return oc
def inc_ur_2(col):
    global c2
    global zc2
    global z2
    global g2_2
    z2 += 1
    zc2 = Z_CH[z2]
    g2_2 = z2 >= 2
    c2 = col
    ur_2()
def gz_2():
    return z2
def gr_2():
    return r2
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
    global zc3
    global z3
    global g2_3
    zc3, z3, g2_3 = zc3
    if z3:
        c3 = measure(d)
        ur_3()
    else:
        c3 = -1
def dcur_3():
    global c3
    global zc3
    global z3
    global g2_3
    oc = c3
    zc3, z3, g2_3 = zc3
    c3 = measure()
    return oc
def inc_ur_3(col):
    global c3
    global zc3
    global z3
    global g2_3
    z3 += 1
    zc3 = Z_CH[z3]
    g2_3 = z3 >= 2
    c3 = col
    ur_3()
def gz_3():
    return z3
def gr_3():
    return r3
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
    global zc4
    global z4
    global g2_4
    zc4, z4, g2_4 = zc4
    if z4:
        c4 = measure(d)
        ur_4()
    else:
        c4 = -1
def dcur_4():
    global c4
    global zc4
    global z4
    global g2_4
    oc = c4
    zc4, z4, g2_4 = zc4
    c4 = measure()
    return oc
def inc_ur_4(col):
    global c4
    global zc4
    global z4
    global g2_4
    z4 += 1
    zc4 = Z_CH[z4]
    g2_4 = z4 >= 2
    c4 = col
    ur_4()
def gz_4():
    return z4
def gr_4():
    return r4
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
    global zc5
    global z5
    global g2_5
    zc5, z5, g2_5 = zc5
    if z5:
        c5 = measure(d)
        ur_5()
    else:
        c5 = -1
def dcur_5():
    global c5
    global zc5
    global z5
    global g2_5
    oc = c5
    zc5, z5, g2_5 = zc5
    c5 = measure()
    return oc
def inc_ur_5(col):
    global c5
    global zc5
    global z5
    global g2_5
    z5 += 1
    zc5 = Z_CH[z5]
    g2_5 = z5 >= 2
    c5 = col
    ur_5()
def gz_5():
    return z5
def gr_5():
    return r5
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
    global zc6
    global z6
    global g2_6
    zc6, z6, g2_6 = zc6
    if z6:
        c6 = measure(d)
        ur_6()
    else:
        c6 = -1
def dcur_6():
    global c6
    global zc6
    global z6
    global g2_6
    oc = c6
    zc6, z6, g2_6 = zc6
    if z6:
        c6 = measure()
    else:
        c6 = -1
    return oc
def inc_ur_6(col):
    global c6
    global zc6
    global z6
    global g2_6
    z6 += 1
    zc6 = Z_CH[z6]
    g2_6 = z6 >= 2
    c6 = col
    ur_6()
def gz_6():
    return z6
def gr_6():
    return r6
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
    global zc7
    global z7
    global g2_7
    zc7, z7, g2_7 = zc7
    if z7:
        c7 = measure(d)
        ur_7()
    else:
        c7 = -1
def dcur_7():
    global c7
    global zc7
    global z7
    global g2_7
    oc = c7
    zc7, z7, g2_7 = zc7
    c7 = measure()
    return oc
def inc_ur_7(col):
    global c7
    global zc7
    global z7
    global g2_7
    z7 += 1
    zc7 = Z_CH[z7]
    g2_7 = z7 >= 2
    c7 = col
    ur_7()
def gz_7():
    return z7
def gr_7():
    return r7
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
    global zc8
    global z8
    global g2_8
    zc8, z8, g2_8 = zc8
    if z8:
        c8 = measure(d)
        ur_8()
    else:
        c8 = -1
def dcur_8():
    global c8
    global zc8
    global z8
    global g2_8
    oc = c8
    zc8, z8, g2_8 = zc8
    c8 = measure()
    return oc
def inc_ur_8(col):
    global c8
    global zc8
    global z8
    global g2_8
    z8 += 1
    zc8 = Z_CH[z8]
    g2_8 = z8 >= 2
    c8 = col
    ur_8()
def gz_8():
    return z8
def gr_8():
    return r8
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
    global zc9
    global z9
    global g2_9
    zc9, z9, g2_9 = zc9
    if z9:
        c9 = measure(d)
        ur_9()
    else:
        c9 = -1
def dcur_9():
    global c9
    global zc9
    global z9
    global g2_9
    oc = c9
    zc9, z9, g2_9 = zc9
    if z9:
        c9 = measure()
    else:
        c9 = -1
    return oc
def inc_ur_9(col):
    global c9
    global zc9
    global z9
    global g2_9
    z9 += 1
    zc9 = Z_CH[z9]
    g2_9 = z9 >= 2
    c9 = col
    ur_9()
def gz_9():
    return z9
def gr_9():
    return r9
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
    global zc10
    global z10
    global g2_10
    zc10, z10, g2_10 = zc10
    if z10:
        c10 = measure(d)
        ur_10()
    else:
        c10 = -1
def dcur_10():
    global c10
    global zc10
    global z10
    global g2_10
    oc = c10
    zc10, z10, g2_10 = zc10
    c10 = measure()
    return oc
def inc_ur_10(col):
    global c10
    global zc10
    global z10
    global g2_10
    z10 += 1
    zc10 = Z_CH[z10]
    g2_10 = z10 >= 2
    c10 = col
    ur_10()
def gz_10():
    return z10
def gr_10():
    return r10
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
    global zc11
    global z11
    global g2_11
    zc11, z11, g2_11 = zc11
    if z11:
        c11 = measure(d)
        ur_11()
    else:
        c11 = -1
def dcur_11():
    global c11
    global zc11
    global z11
    global g2_11
    oc = c11
    zc11, z11, g2_11 = zc11
    c11 = measure()
    return oc
def inc_ur_11(col):
    global c11
    global zc11
    global z11
    global g2_11
    z11 += 1
    zc11 = Z_CH[z11]
    g2_11 = z11 >= 2
    c11 = col
    ur_11()
def gz_11():
    return z11
def gr_11():
    return r11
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
    global zc12
    global z12
    global g2_12
    zc12, z12, g2_12 = zc12
    if z12:
        c12 = measure(d)
        ur_12()
    else:
        c12 = -1
def dcur_12():
    global c12
    global zc12
    global z12
    global g2_12
    oc = c12
    zc12, z12, g2_12 = zc12
    c12 = measure()
    return oc
def inc_ur_12(col):
    global c12
    global zc12
    global z12
    global g2_12
    z12 += 1
    zc12 = Z_CH[z12]
    g2_12 = z12 >= 2
    c12 = col
    ur_12()
def gz_12():
    return z12
def gr_12():
    return r12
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
    global zc13
    global z13
    global g2_13
    zc13, z13, g2_13 = zc13
    if z13:
        c13 = measure(d)
        ur_13()
    else:
        c13 = -1
def dcur_13():
    global c13
    global zc13
    global z13
    global g2_13
    oc = c13
    zc13, z13, g2_13 = zc13
    c13 = measure()
    return oc
def inc_ur_13(col):
    global c13
    global zc13
    global z13
    global g2_13
    z13 += 1
    zc13 = Z_CH[z13]
    g2_13 = z13 >= 2
    c13 = col
    ur_13()
def gz_13():
    return z13
def gr_13():
    return r13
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
    global zc14
    global z14
    global g2_14
    zc14, z14, g2_14 = zc14
    if z14:
        c14 = measure(d)
        ur_14()
    else:
        c14 = -1
def dcur_14():
    global c14
    global zc14
    global z14
    global g2_14
    oc = c14
    zc14, z14, g2_14 = zc14
    c14 = measure()
    return oc
def inc_ur_14(col):
    global c14
    global zc14
    global z14
    global g2_14
    z14 += 1
    zc14 = Z_CH[z14]
    g2_14 = z14 >= 2
    c14 = col
    ur_14()
def gz_14():
    return z14
def gr_14():
    return r14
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
    global zc15
    global z15
    global g2_15
    zc15, z15, g2_15 = zc15
    if z15:
        c15 = measure(d)
        ur_15()
    else:
        c15 = -1
def dcur_15():
    global c15
    global zc15
    global z15
    global g2_15
    oc = c15
    zc15, z15, g2_15 = zc15
    if z15:
        c15 = measure()
    else:
        c15 = -1
    return oc
def inc_ur_15(col):
    global c15
    global zc15
    global z15
    global g2_15
    z15 += 1
    zc15 = Z_CH[z15]
    g2_15 = z15 >= 2
    c15 = col
    ur_15()
def gz_15():
    return z15
def gr_15():
    return r15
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
    global zc16
    global z16
    global g2_16
    zc16, z16, g2_16 = zc16
    if z16:
        c16 = measure(d)
        ur_16()
    else:
        c16 = -1
def dcur_16():
    global c16
    global zc16
    global z16
    global g2_16
    oc = c16
    zc16, z16, g2_16 = zc16
    if z16:
        c16 = measure()
    else:
        c16 = -1
    return oc
def inc_ur_16(col):
    global c16
    global zc16
    global z16
    global g2_16
    z16 += 1
    zc16 = Z_CH[z16]
    g2_16 = z16 >= 2
    c16 = col
    ur_16()
def gz_16():
    return z16
def gr_16():
    return r16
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
    global zc17
    global z17
    global g2_17
    zc17, z17, g2_17 = zc17
    if z17:
        c17 = measure(d)
        ur_17()
    else:
        c17 = -1
def dcur_17():
    global c17
    global zc17
    global z17
    global g2_17
    oc = c17
    zc17, z17, g2_17 = zc17
    c17 = measure()
    return oc
def inc_ur_17(col):
    global c17
    global zc17
    global z17
    global g2_17
    z17 += 1
    zc17 = Z_CH[z17]
    g2_17 = z17 >= 2
    c17 = col
    ur_17()
def gz_17():
    return z17
def gr_17():
    return r17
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
    global zc18
    global z18
    global g2_18
    zc18, z18, g2_18 = zc18
    if z18:
        c18 = measure(d)
        ur_18()
    else:
        c18 = -1
def dcur_18():
    global c18
    global zc18
    global z18
    global g2_18
    oc = c18
    zc18, z18, g2_18 = zc18
    c18 = measure()
    return oc
def inc_ur_18(col):
    global c18
    global zc18
    global z18
    global g2_18
    z18 += 1
    zc18 = Z_CH[z18]
    g2_18 = z18 >= 2
    c18 = col
    ur_18()
def gz_18():
    return z18
def gr_18():
    return r18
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
    global zc19
    global z19
    global g2_19
    zc19, z19, g2_19 = zc19
    if z19:
        c19 = measure(d)
        ur_19()
    else:
        c19 = -1
def dcur_19():
    global c19
    global zc19
    global z19
    global g2_19
    oc = c19
    zc19, z19, g2_19 = zc19
    c19 = measure()
    return oc
def inc_ur_19(col):
    global c19
    global zc19
    global z19
    global g2_19
    z19 += 1
    zc19 = Z_CH[z19]
    g2_19 = z19 >= 2
    c19 = col
    ur_19()
def gz_19():
    return z19
def gr_19():
    return r19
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
    global zc20
    global z20
    global g2_20
    zc20, z20, g2_20 = zc20
    if z20:
        c20 = measure(d)
        ur_20()
    else:
        c20 = -1
def dcur_20():
    global c20
    global zc20
    global z20
    global g2_20
    oc = c20
    zc20, z20, g2_20 = zc20
    c20 = measure()
    return oc
def inc_ur_20(col):
    global c20
    global zc20
    global z20
    global g2_20
    z20 += 1
    zc20 = Z_CH[z20]
    g2_20 = z20 >= 2
    c20 = col
    ur_20()
def gz_20():
    return z20
def gr_20():
    return r20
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
    global zc21
    global z21
    global g2_21
    zc21, z21, g2_21 = zc21
    if z21:
        c21 = measure(d)
        ur_21()
    else:
        c21 = -1
def dcur_21():
    global c21
    global zc21
    global z21
    global g2_21
    oc = c21
    zc21, z21, g2_21 = zc21
    c21 = measure()
    return oc
def inc_ur_21(col):
    global c21
    global zc21
    global z21
    global g2_21
    z21 += 1
    zc21 = Z_CH[z21]
    g2_21 = z21 >= 2
    c21 = col
    ur_21()
def gz_21():
    return z21
def gr_21():
    return r21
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
    global zc22
    global z22
    global g2_22
    zc22, z22, g2_22 = zc22
    if z22:
        c22 = measure(d)
        ur_22()
    else:
        c22 = -1
def dcur_22():
    global c22
    global zc22
    global z22
    global g2_22
    oc = c22
    zc22, z22, g2_22 = zc22
    c22 = measure()
    return oc
def inc_ur_22(col):
    global c22
    global zc22
    global z22
    global g2_22
    z22 += 1
    zc22 = Z_CH[z22]
    g2_22 = z22 >= 2
    c22 = col
    ur_22()
def gz_22():
    return z22
def gr_22():
    return r22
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
    global zc23
    global z23
    global g2_23
    zc23, z23, g2_23 = zc23
    if z23:
        c23 = measure(d)
        ur_23()
    else:
        c23 = -1
def dcur_23():
    global c23
    global zc23
    global z23
    global g2_23
    oc = c23
    zc23, z23, g2_23 = zc23
    c23 = measure()
    return oc
def inc_ur_23(col):
    global c23
    global zc23
    global z23
    global g2_23
    z23 += 1
    zc23 = Z_CH[z23]
    g2_23 = z23 >= 2
    c23 = col
    ur_23()
def gz_23():
    return z23
def gr_23():
    return r23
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
    global zc24
    global z24
    global g2_24
    zc24, z24, g2_24 = zc24
    if z24:
        c24 = measure(d)
        ur_24()
    else:
        c24 = -1
def dcur_24():
    global c24
    global zc24
    global z24
    global g2_24
    oc = c24
    zc24, z24, g2_24 = zc24
    c24 = measure()
    return oc
def inc_ur_24(col):
    global c24
    global zc24
    global z24
    global g2_24
    z24 += 1
    zc24 = Z_CH[z24]
    g2_24 = z24 >= 2
    c24 = col
    ur_24()
def gz_24():
    return z24
def gr_24():
    return r24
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
    global zc25
    global z25
    global g2_25
    zc25, z25, g2_25 = zc25
    if z25:
        c25 = measure(d)
        ur_25()
    else:
        c25 = -1
def dcur_25():
    global c25
    global zc25
    global z25
    global g2_25
    oc = c25
    zc25, z25, g2_25 = zc25
    c25 = measure()
    return oc
def inc_ur_25(col):
    global c25
    global zc25
    global z25
    global g2_25
    z25 += 1
    zc25 = Z_CH[z25]
    g2_25 = z25 >= 2
    c25 = col
    ur_25()
def gz_25():
    return z25
def gr_25():
    return r25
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
    global zc26
    global z26
    global g2_26
    zc26, z26, g2_26 = zc26
    if z26:
        c26 = measure(d)
        ur_26()
    else:
        c26 = -1
def dcur_26():
    global c26
    global zc26
    global z26
    global g2_26
    oc = c26
    zc26, z26, g2_26 = zc26
    c26 = measure()
    return oc
def inc_ur_26(col):
    global c26
    global zc26
    global z26
    global g2_26
    z26 += 1
    zc26 = Z_CH[z26]
    g2_26 = z26 >= 2
    c26 = col
    ur_26()
def gz_26():
    return z26
def gr_26():
    return r26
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
    global zc27
    global z27
    global g2_27
    zc27, z27, g2_27 = zc27
    if z27:
        c27 = measure(d)
        ur_27()
    else:
        c27 = -1
def dcur_27():
    global c27
    global zc27
    global z27
    global g2_27
    oc = c27
    zc27, z27, g2_27 = zc27
    c27 = measure()
    return oc
def inc_ur_27(col):
    global c27
    global zc27
    global z27
    global g2_27
    z27 += 1
    zc27 = Z_CH[z27]
    g2_27 = z27 >= 2
    c27 = col
    ur_27()
def gz_27():
    return z27
def gr_27():
    return r27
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
    global zc28
    global z28
    global g2_28
    zc28, z28, g2_28 = zc28
    if z28:
        c28 = measure(d)
        ur_28()
    else:
        c28 = -1
def dcur_28():
    global c28
    global zc28
    global z28
    global g2_28
    oc = c28
    zc28, z28, g2_28 = zc28
    c28 = measure()
    return oc
def inc_ur_28(col):
    global c28
    global zc28
    global z28
    global g2_28
    z28 += 1
    zc28 = Z_CH[z28]
    g2_28 = z28 >= 2
    c28 = col
    ur_28()
def gz_28():
    return z28
def gr_28():
    return r28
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
    global zc29
    global z29
    global g2_29
    zc29, z29, g2_29 = zc29
    if z29:
        c29 = measure(d)
        ur_29()
    else:
        c29 = -1
def dcur_29():
    global c29
    global zc29
    global z29
    global g2_29
    oc = c29
    zc29, z29, g2_29 = zc29
    c29 = measure()
    return oc
def inc_ur_29(col):
    global c29
    global zc29
    global z29
    global g2_29
    z29 += 1
    zc29 = Z_CH[z29]
    g2_29 = z29 >= 2
    c29 = col
    ur_29()
def gz_29():
    return z29
def gr_29():
    return r29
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
    global zc30
    global z30
    global g2_30
    zc30, z30, g2_30 = zc30
    if z30:
        c30 = measure(d)
        ur_30()
    else:
        c30 = -1
def dcur_30():
    global c30
    global zc30
    global z30
    global g2_30
    oc = c30
    zc30, z30, g2_30 = zc30
    c30 = measure()
    return oc
def inc_ur_30(col):
    global c30
    global zc30
    global z30
    global g2_30
    z30 += 1
    zc30 = Z_CH[z30]
    g2_30 = z30 >= 2
    c30 = col
    ur_30()
def gz_30():
    return z30
def gr_30():
    return r30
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
    global zc31
    global z31
    global g2_31
    zc31, z31, g2_31 = zc31
    if z31:
        c31 = measure(d)
        ur_31()
    else:
        c31 = -1
def dcur_31():
    global c31
    global zc31
    global z31
    global g2_31
    oc = c31
    zc31, z31, g2_31 = zc31
    c31 = measure()
    return oc
def inc_ur_31(col):
    global c31
    global zc31
    global z31
    global g2_31
    z31 += 1
    zc31 = Z_CH[z31]
    g2_31 = z31 >= 2
    c31 = col
    ur_31()
def gz_31():
    return z31
def gr_31():
    return r31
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
    global zc32
    global z32
    global g2_32
    zc32, z32, g2_32 = zc32
    if z32:
        c32 = measure(d)
        ur_32()
    else:
        c32 = -1
def dcur_32():
    global c32
    global zc32
    global z32
    global g2_32
    oc = c32
    zc32, z32, g2_32 = zc32
    c32 = measure()
    return oc
def inc_ur_32(col):
    global c32
    global zc32
    global z32
    global g2_32
    z32 += 1
    zc32 = Z_CH[z32]
    g2_32 = z32 >= 2
    c32 = col
    ur_32()
def gz_32():
    return z32
def gr_32():
    return r32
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
    global zc33
    global z33
    global g2_33
    zc33, z33, g2_33 = zc33
    if z33:
        c33 = measure(d)
        ur_33()
    else:
        c33 = -1
def dcur_33():
    global c33
    global zc33
    global z33
    global g2_33
    oc = c33
    zc33, z33, g2_33 = zc33
    c33 = measure()
    return oc
def inc_ur_33(col):
    global c33
    global zc33
    global z33
    global g2_33
    z33 += 1
    zc33 = Z_CH[z33]
    g2_33 = z33 >= 2
    c33 = col
    ur_33()
def gz_33():
    return z33
def gr_33():
    return r33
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
    global zc34
    global z34
    global g2_34
    zc34, z34, g2_34 = zc34
    if z34:
        c34 = measure(d)
        ur_34()
    else:
        c34 = -1
def dcur_34():
    global c34
    global zc34
    global z34
    global g2_34
    oc = c34
    zc34, z34, g2_34 = zc34
    c34 = measure()
    return oc
def inc_ur_34(col):
    global c34
    global zc34
    global z34
    global g2_34
    z34 += 1
    zc34 = Z_CH[z34]
    g2_34 = z34 >= 2
    c34 = col
    ur_34()
def gz_34():
    return z34
def gr_34():
    return r34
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
    global zc35
    global z35
    global g2_35
    zc35, z35, g2_35 = zc35
    if z35:
        c35 = measure(d)
        ur_35()
    else:
        c35 = -1
def dcur_35():
    global c35
    global zc35
    global z35
    global g2_35
    oc = c35
    zc35, z35, g2_35 = zc35
    c35 = measure()
    return oc
def inc_ur_35(col):
    global c35
    global zc35
    global z35
    global g2_35
    z35 += 1
    zc35 = Z_CH[z35]
    g2_35 = z35 >= 2
    c35 = col
    ur_35()
def gz_35():
    return z35
def gr_35():
    return r35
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
    global zc36
    global z36
    global g2_36
    zc36, z36, g2_36 = zc36
    if z36:
        c36 = measure(d)
        ur_36()
    else:
        c36 = -1
def dcur_36():
    global c36
    global zc36
    global z36
    global g2_36
    oc = c36
    zc36, z36, g2_36 = zc36
    c36 = measure()
    return oc
def inc_ur_36(col):
    global c36
    global zc36
    global z36
    global g2_36
    z36 += 1
    zc36 = Z_CH[z36]
    g2_36 = z36 >= 2
    c36 = col
    ur_36()
def gz_36():
    return z36
def gr_36():
    return r36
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
    global zc37
    global z37
    global g2_37
    zc37, z37, g2_37 = zc37
    if z37:
        c37 = measure(d)
        ur_37()
    else:
        c37 = -1
def dcur_37():
    global c37
    global zc37
    global z37
    global g2_37
    oc = c37
    zc37, z37, g2_37 = zc37
    c37 = measure()
    return oc
def inc_ur_37(col):
    global c37
    global zc37
    global z37
    global g2_37
    z37 += 1
    zc37 = Z_CH[z37]
    g2_37 = z37 >= 2
    c37 = col
    ur_37()
def gz_37():
    return z37
def gr_37():
    return r37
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
    global zc38
    global z38
    global g2_38
    zc38, z38, g2_38 = zc38
    if z38:
        c38 = measure(d)
        ur_38()
    else:
        c38 = -1
def dcur_38():
    global c38
    global zc38
    global z38
    global g2_38
    oc = c38
    zc38, z38, g2_38 = zc38
    c38 = measure()
    return oc
def inc_ur_38(col):
    global c38
    global zc38
    global z38
    global g2_38
    z38 += 1
    zc38 = Z_CH[z38]
    g2_38 = z38 >= 2
    c38 = col
    ur_38()
def gz_38():
    return z38
def gr_38():
    return r38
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
    global zc39
    global z39
    global g2_39
    zc39, z39, g2_39 = zc39
    if z39:
        c39 = measure(d)
        ur_39()
    else:
        c39 = -1
def dcur_39():
    global c39
    global zc39
    global z39
    global g2_39
    oc = c39
    zc39, z39, g2_39 = zc39
    c39 = measure()
    return oc
def inc_ur_39(col):
    global c39
    global zc39
    global z39
    global g2_39
    z39 += 1
    zc39 = Z_CH[z39]
    g2_39 = z39 >= 2
    c39 = col
    ur_39()
def gz_39():
    return z39
def gr_39():
    return r39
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
    global zc40
    global z40
    global g2_40
    zc40, z40, g2_40 = zc40
    if z40:
        c40 = measure(d)
        ur_40()
    else:
        c40 = -1
def dcur_40():
    global c40
    global zc40
    global z40
    global g2_40
    oc = c40
    zc40, z40, g2_40 = zc40
    c40 = measure()
    return oc
def inc_ur_40(col):
    global c40
    global zc40
    global z40
    global g2_40
    z40 += 1
    zc40 = Z_CH[z40]
    g2_40 = z40 >= 2
    c40 = col
    ur_40()
def gz_40():
    return z40
def gr_40():
    return r40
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
    global zc41
    global z41
    global g2_41
    zc41, z41, g2_41 = zc41
    if z41:
        c41 = measure(d)
        ur_41()
    else:
        c41 = -1
def dcur_41():
    global c41
    global zc41
    global z41
    global g2_41
    oc = c41
    zc41, z41, g2_41 = zc41
    c41 = measure()
    return oc
def inc_ur_41(col):
    global c41
    global zc41
    global z41
    global g2_41
    z41 += 1
    zc41 = Z_CH[z41]
    g2_41 = z41 >= 2
    c41 = col
    ur_41()
def gz_41():
    return z41
def gr_41():
    return r41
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
    global zc42
    global z42
    global g2_42
    zc42, z42, g2_42 = zc42
    if z42:
        c42 = measure(d)
        ur_42()
    else:
        c42 = -1
def dcur_42():
    global c42
    global zc42
    global z42
    global g2_42
    oc = c42
    zc42, z42, g2_42 = zc42
    c42 = measure()
    return oc
def inc_ur_42(col):
    global c42
    global zc42
    global z42
    global g2_42
    z42 += 1
    zc42 = Z_CH[z42]
    g2_42 = z42 >= 2
    c42 = col
    ur_42()
def gz_42():
    return z42
def gr_42():
    return r42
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
    global zc43
    global z43
    global g2_43
    zc43, z43, g2_43 = zc43
    if z43:
        c43 = measure(d)
        ur_43()
    else:
        c43 = -1
def dcur_43():
    global c43
    global zc43
    global z43
    global g2_43
    oc = c43
    zc43, z43, g2_43 = zc43
    c43 = measure()
    return oc
def inc_ur_43(col):
    global c43
    global zc43
    global z43
    global g2_43
    z43 += 1
    zc43 = Z_CH[z43]
    g2_43 = z43 >= 2
    c43 = col
    ur_43()
def gz_43():
    return z43
def gr_43():
    return r43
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
    global zc44
    global z44
    global g2_44
    zc44, z44, g2_44 = zc44
    if z44:
        c44 = measure(d)
        ur_44()
    else:
        c44 = -1
def dcur_44():
    global c44
    global zc44
    global z44
    global g2_44
    oc = c44
    zc44, z44, g2_44 = zc44
    c44 = measure()
    return oc
def inc_ur_44(col):
    global c44
    global zc44
    global z44
    global g2_44
    z44 += 1
    zc44 = Z_CH[z44]
    g2_44 = z44 >= 2
    c44 = col
    ur_44()
def gz_44():
    return z44
def gr_44():
    return r44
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
    global zc45
    global z45
    global g2_45
    zc45, z45, g2_45 = zc45
    if z45:
        c45 = measure(d)
        ur_45()
    else:
        c45 = -1
def dcur_45():
    global c45
    global zc45
    global z45
    global g2_45
    oc = c45
    zc45, z45, g2_45 = zc45
    c45 = measure()
    return oc
def inc_ur_45(col):
    global c45
    global zc45
    global z45
    global g2_45
    z45 += 1
    zc45 = Z_CH[z45]
    g2_45 = z45 >= 2
    c45 = col
    ur_45()
def gz_45():
    return z45
def gr_45():
    return r45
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
    global zc46
    global z46
    global g2_46
    zc46, z46, g2_46 = zc46
    if z46:
        c46 = measure(d)
        ur_46()
    else:
        c46 = -1
def dcur_46():
    global c46
    global zc46
    global z46
    global g2_46
    oc = c46
    zc46, z46, g2_46 = zc46
    c46 = measure()
    return oc
def inc_ur_46(col):
    global c46
    global zc46
    global z46
    global g2_46
    z46 += 1
    zc46 = Z_CH[z46]
    g2_46 = z46 >= 2
    c46 = col
    ur_46()
def gz_46():
    return z46
def gr_46():
    return r46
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
    global zc47
    global z47
    global g2_47
    zc47, z47, g2_47 = zc47
    if z47:
        c47 = measure(d)
        ur_47()
    else:
        c47 = -1
def dcur_47():
    global c47
    global zc47
    global z47
    global g2_47
    oc = c47
    zc47, z47, g2_47 = zc47
    c47 = measure()
    return oc
def inc_ur_47(col):
    global c47
    global zc47
    global z47
    global g2_47
    z47 += 1
    zc47 = Z_CH[z47]
    g2_47 = z47 >= 2
    c47 = col
    ur_47()
def gz_47():
    return z47
def gr_47():
    return r47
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
    global zc48
    global z48
    global g2_48
    zc48, z48, g2_48 = zc48
    if z48:
        c48 = measure(d)
        ur_48()
    else:
        c48 = -1
def dcur_48():
    global c48
    global zc48
    global z48
    global g2_48
    oc = c48
    zc48, z48, g2_48 = zc48
    if z48:
        c48 = measure()
    else:
        c48 = -1
    return oc
def inc_ur_48(col):
    global c48
    global zc48
    global z48
    global g2_48
    z48 += 1
    zc48 = Z_CH[z48]
    g2_48 = z48 >= 2
    c48 = col
    ur_48()
def gz_48():
    return z48
def gr_48():
    return r48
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
    global zc49
    global z49
    global g2_49
    zc49, z49, g2_49 = zc49
    if z49:
        c49 = measure(d)
        ur_49()
    else:
        c49 = -1
def dcur_49():
    global c49
    global zc49
    global z49
    global g2_49
    oc = c49
    zc49, z49, g2_49 = zc49
    c49 = measure()
    return oc
def inc_ur_49(col):
    global c49
    global zc49
    global z49
    global g2_49
    z49 += 1
    zc49 = Z_CH[z49]
    g2_49 = z49 >= 2
    c49 = col
    ur_49()
def gz_49():
    return z49
def gr_49():
    return r49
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
    global zc50
    global z50
    global g2_50
    zc50, z50, g2_50 = zc50
    if z50:
        c50 = measure(d)
        ur_50()
    else:
        c50 = -1
def dcur_50():
    global c50
    global zc50
    global z50
    global g2_50
    oc = c50
    zc50, z50, g2_50 = zc50
    c50 = measure()
    return oc
def inc_ur_50(col):
    global c50
    global zc50
    global z50
    global g2_50
    z50 += 1
    zc50 = Z_CH[z50]
    g2_50 = z50 >= 2
    c50 = col
    ur_50()
def gz_50():
    return z50
def gr_50():
    return r50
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
    global zc51
    global z51
    global g2_51
    zc51, z51, g2_51 = zc51
    if z51:
        c51 = measure(d)
        ur_51()
    else:
        c51 = -1
def dcur_51():
    global c51
    global zc51
    global z51
    global g2_51
    oc = c51
    zc51, z51, g2_51 = zc51
    c51 = measure()
    return oc
def inc_ur_51(col):
    global c51
    global zc51
    global z51
    global g2_51
    z51 += 1
    zc51 = Z_CH[z51]
    g2_51 = z51 >= 2
    c51 = col
    ur_51()
def gz_51():
    return z51
def gr_51():
    return r51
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
    global zc52
    global z52
    global g2_52
    zc52, z52, g2_52 = zc52
    if z52:
        c52 = measure(d)
        ur_52()
    else:
        c52 = -1
def dcur_52():
    global c52
    global zc52
    global z52
    global g2_52
    oc = c52
    zc52, z52, g2_52 = zc52
    c52 = measure()
    return oc
def inc_ur_52(col):
    global c52
    global zc52
    global z52
    global g2_52
    z52 += 1
    zc52 = Z_CH[z52]
    g2_52 = z52 >= 2
    c52 = col
    ur_52()
def gz_52():
    return z52
def gr_52():
    return r52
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
    global zc53
    global z53
    global g2_53
    zc53, z53, g2_53 = zc53
    if z53:
        c53 = measure(d)
        ur_53()
    else:
        c53 = -1
def dcur_53():
    global c53
    global zc53
    global z53
    global g2_53
    oc = c53
    zc53, z53, g2_53 = zc53
    c53 = measure()
    return oc
def inc_ur_53(col):
    global c53
    global zc53
    global z53
    global g2_53
    z53 += 1
    zc53 = Z_CH[z53]
    g2_53 = z53 >= 2
    c53 = col
    ur_53()
def gz_53():
    return z53
def gr_53():
    return r53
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
    global zc54
    global z54
    global g2_54
    zc54, z54, g2_54 = zc54
    if z54:
        c54 = measure(d)
        ur_54()
    else:
        c54 = -1
def dcur_54():
    global c54
    global zc54
    global z54
    global g2_54
    oc = c54
    zc54, z54, g2_54 = zc54
    c54 = measure()
    return oc
def inc_ur_54(col):
    global c54
    global zc54
    global z54
    global g2_54
    z54 += 1
    zc54 = Z_CH[z54]
    g2_54 = z54 >= 2
    c54 = col
    ur_54()
def gz_54():
    return z54
def gr_54():
    return r54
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
    global zc55
    global z55
    global g2_55
    zc55, z55, g2_55 = zc55
    if z55:
        c55 = measure(d)
        ur_55()
    else:
        c55 = -1
def dcur_55():
    global c55
    global zc55
    global z55
    global g2_55
    oc = c55
    zc55, z55, g2_55 = zc55
    c55 = measure()
    return oc
def inc_ur_55(col):
    global c55
    global zc55
    global z55
    global g2_55
    z55 += 1
    zc55 = Z_CH[z55]
    g2_55 = z55 >= 2
    c55 = col
    ur_55()
def gz_55():
    return z55
def gr_55():
    return r55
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
    global zc56
    global z56
    global g2_56
    zc56, z56, g2_56 = zc56
    if z56:
        c56 = measure(d)
        ur_56()
    else:
        c56 = -1
def dcur_56():
    global c56
    global zc56
    global z56
    global g2_56
    oc = c56
    zc56, z56, g2_56 = zc56
    c56 = measure()
    return oc
def inc_ur_56(col):
    global c56
    global zc56
    global z56
    global g2_56
    z56 += 1
    zc56 = Z_CH[z56]
    g2_56 = z56 >= 2
    c56 = col
    ur_56()
def gz_56():
    return z56
def gr_56():
    return r56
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
    global zc57
    global z57
    global g2_57
    zc57, z57, g2_57 = zc57
    if z57:
        c57 = measure(d)
        ur_57()
    else:
        c57 = -1
def dcur_57():
    global c57
    global zc57
    global z57
    global g2_57
    oc = c57
    zc57, z57, g2_57 = zc57
    if z57:
        c57 = measure()
    else:
        c57 = -1
    return oc
def inc_ur_57(col):
    global c57
    global zc57
    global z57
    global g2_57
    z57 += 1
    zc57 = Z_CH[z57]
    g2_57 = z57 >= 2
    c57 = col
    ur_57()
def gz_57():
    return z57
def gr_57():
    return r57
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
    global zc58
    global z58
    global g2_58
    zc58, z58, g2_58 = zc58
    if z58:
        c58 = measure(d)
        ur_58()
    else:
        c58 = -1
def dcur_58():
    global c58
    global zc58
    global z58
    global g2_58
    oc = c58
    zc58, z58, g2_58 = zc58
    c58 = measure()
    return oc
def inc_ur_58(col):
    global c58
    global zc58
    global z58
    global g2_58
    z58 += 1
    zc58 = Z_CH[z58]
    g2_58 = z58 >= 2
    c58 = col
    ur_58()
def gz_58():
    return z58
def gr_58():
    return r58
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
    global zc59
    global z59
    global g2_59
    zc59, z59, g2_59 = zc59
    if z59:
        c59 = measure(d)
        ur_59()
    else:
        c59 = -1
def dcur_59():
    global c59
    global zc59
    global z59
    global g2_59
    oc = c59
    zc59, z59, g2_59 = zc59
    c59 = measure()
    return oc
def inc_ur_59(col):
    global c59
    global zc59
    global z59
    global g2_59
    z59 += 1
    zc59 = Z_CH[z59]
    g2_59 = z59 >= 2
    c59 = col
    ur_59()
def gz_59():
    return z59
def gr_59():
    return r59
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
    global zc60
    global z60
    global g2_60
    zc60, z60, g2_60 = zc60
    if z60:
        c60 = measure(d)
        ur_60()
    else:
        c60 = -1
def dcur_60():
    global c60
    global zc60
    global z60
    global g2_60
    oc = c60
    zc60, z60, g2_60 = zc60
    c60 = measure()
    return oc
def inc_ur_60(col):
    global c60
    global zc60
    global z60
    global g2_60
    z60 += 1
    zc60 = Z_CH[z60]
    g2_60 = z60 >= 2
    c60 = col
    ur_60()
def gz_60():
    return z60
def gr_60():
    return r60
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
    global zc61
    global z61
    global g2_61
    zc61, z61, g2_61 = zc61
    if z61:
        c61 = measure(d)
        ur_61()
    else:
        c61 = -1
def dcur_61():
    global c61
    global zc61
    global z61
    global g2_61
    oc = c61
    zc61, z61, g2_61 = zc61
    c61 = measure()
    return oc
def inc_ur_61(col):
    global c61
    global zc61
    global z61
    global g2_61
    z61 += 1
    zc61 = Z_CH[z61]
    g2_61 = z61 >= 2
    c61 = col
    ur_61()
def gz_61():
    return z61
def gr_61():
    return r61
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
    global zc62
    global z62
    global g2_62
    zc62, z62, g2_62 = zc62
    if z62:
        c62 = measure(d)
        ur_62()
    else:
        c62 = -1
def dcur_62():
    global c62
    global zc62
    global z62
    global g2_62
    oc = c62
    zc62, z62, g2_62 = zc62
    c62 = measure()
    return oc
def inc_ur_62(col):
    global c62
    global zc62
    global z62
    global g2_62
    z62 += 1
    zc62 = Z_CH[z62]
    g2_62 = z62 >= 2
    c62 = col
    ur_62()
def gz_62():
    return z62
def gr_62():
    return r62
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
    global zc63
    global z63
    global g2_63
    zc63, z63, g2_63 = zc63
    if z63:
        c63 = measure(d)
        ur_63()
    else:
        c63 = -1
def dcur_63():
    global c63
    global zc63
    global z63
    global g2_63
    oc = c63
    zc63, z63, g2_63 = zc63
    if z63:
        c63 = measure()
    else:
        c63 = -1
    return oc
def inc_ur_63(col):
    global c63
    global zc63
    global z63
    global g2_63
    z63 += 1
    zc63 = Z_CH[z63]
    g2_63 = z63 >= 2
    c63 = col
    ur_63()
def gz_63():
    return z63
def gr_63():
    return r63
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
UR = (ur_0, ur_1, ur_2, ur_3, ur_4, ur_5, ur_6, ur_7, ur_8, ur_9, ur_10, ur_11, ur_12, ur_13, ur_14, ur_15, ur_16, ur_17, ur_18, ur_19, ur_20, ur_21, ur_22, ur_23, ur_24, ur_25, ur_26, ur_27, ur_28, ur_29, ur_30, ur_31, ur_32, ur_33, ur_34, ur_35, ur_36, ur_37, ur_38, ur_39, ur_40, ur_41, ur_42, ur_43, ur_44, ur_45, ur_46, ur_47, ur_48, ur_49, ur_50, ur_51, ur_52, ur_53, ur_54, ur_55, ur_56, ur_57, ur_58, ur_59, ur_60, ur_61, ur_62, ur_63)
INC_UR = (inc_ur_0, inc_ur_1, inc_ur_2, inc_ur_3, inc_ur_4, inc_ur_5, inc_ur_6, inc_ur_7, inc_ur_8, inc_ur_9, inc_ur_10, inc_ur_11, inc_ur_12, inc_ur_13, inc_ur_14, inc_ur_15, inc_ur_16, inc_ur_17, inc_ur_18, inc_ur_19, inc_ur_20, inc_ur_21, inc_ur_22, inc_ur_23, inc_ur_24, inc_ur_25, inc_ur_26, inc_ur_27, inc_ur_28, inc_ur_29, inc_ur_30, inc_ur_31, inc_ur_32, inc_ur_33, inc_ur_34, inc_ur_35, inc_ur_36, inc_ur_37, inc_ur_38, inc_ur_39, inc_ur_40, inc_ur_41, inc_ur_42, inc_ur_43, inc_ur_44, inc_ur_45, inc_ur_46, inc_ur_47, inc_ur_48, inc_ur_49, inc_ur_50, inc_ur_51, inc_ur_52, inc_ur_53, inc_ur_54, inc_ur_55, inc_ur_56, inc_ur_57, inc_ur_58, inc_ur_59, inc_ur_60, inc_ur_61, inc_ur_62, inc_ur_63)
GZ = (None, gz_0, gz_1, gz_2, gz_3, gz_4, gz_5, gz_6, gz_7, gz_8, gz_9, gz_10, gz_11, gz_12, gz_13, gz_14, gz_15, gz_16, gz_17, gz_18, gz_19, gz_20, gz_21, gz_22, gz_23, gz_24, gz_25, gz_26, gz_27, gz_28, gz_29, gz_30, gz_31, gz_32, gz_33, gz_34, gz_35, gz_36, gz_37, gz_38, gz_39, gz_40, gz_41, gz_42, gz_43, gz_44, gz_45, gz_46, gz_47, gz_48, gz_49, gz_50, gz_51, gz_52, gz_53, gz_54, gz_55, gz_56, gz_57, gz_58, gz_59, gz_60, gz_61, gz_62, gz_63)
DIRS4 = (North, East, South, West)
GR = (None, gr_1, gr_2, gr_3, gr_4, gr_5, gr_6, gr_7, gr_8, gr_9, gr_10, gr_11, gr_12, gr_13, gr_14, gr_15, gr_16, gr_17, gr_18, gr_19, gr_20, gr_21, gr_22, gr_23, gr_24, gr_25, gr_26, gr_27, gr_28, gr_29, gr_30, gr_31, gr_32, gr_33, gr_34, gr_35, gr_36, gr_37, gr_38, gr_39, gr_40, gr_41, gr_42, gr_43, gr_44, gr_45, gr_46, gr_47, gr_48, gr_49, gr_50, gr_51, gr_52, gr_53, gr_54, gr_55, gr_56, gr_57, gr_58, gr_59, gr_60, gr_61, gr_62, gr_63)
EXR = (None, exr_1, exr_2, exr_3, exr_4, exr_5, exr_6, exr_7, exr_8, exr_9, exr_10, exr_11, exr_12, exr_13, exr_14, exr_15, exr_16, exr_17, exr_18, exr_19, exr_20, exr_21, exr_22, exr_23, exr_24, exr_25, exr_26, exr_27, exr_28, exr_29, exr_30, exr_31, exr_32, exr_33, exr_34, exr_35, exr_36, exr_37, exr_38, exr_39, exr_40, exr_41, exr_42, exr_43, exr_44, exr_45, exr_46, exr_47, exr_48, exr_49, exr_50, exr_51, exr_52, exr_53, exr_54, exr_55, exr_56, exr_57, exr_58, exr_59, exr_60, exr_61, exr_62, exr_63)
SH3_TAB = ((3, 5, 10, 14, 17, 23, 24, 40, 49, 55, 58, 62), (4, 6, 11, 15, 16, 18, 25, 41, 48, 50, 59, 63), (5, 7, 8, 12, 17, 19, 26, 42, 49, 51, 56, 60), (6, 9, 13, 18, 20, 27, 43, 50, 52, 57, 61), (1, 7, 10, 14, 19, 21, 28, 44, 51, 53, 58, 62), (2, 11, 15, 20, 22, 29, 45, 52, 54, 59, 63), (1, 3, 8, 12, 21, 23, 30, 46, 53, 55, 56, 60), (2, 4, 9, 13, 16, 22, 31, 47, 48, 54, 57, 61), (2, 6, 11, 13, 18, 22, 25, 31, 32, 48, 57, 63), (3, 7, 12, 14, 19, 23, 24, 26, 33, 49, 56, 58), (4, 13, 15, 16, 20, 25, 27, 34, 50, 57, 59), (1, 5, 8, 14, 17, 21, 26, 28, 35, 51, 58, 60), (2, 6, 9, 15, 18, 22, 27, 29, 36, 52, 59, 61), (3, 7, 8, 10, 19, 23, 28, 30, 37, 53, 60, 62), (4, 9, 11, 16, 20, 29, 31, 38, 54, 61, 63), (1, 5, 10, 12, 17, 21, 24, 30, 39, 55, 56, 62), (1, 7, 10, 14, 19, 21, 26, 30, 33, 39, 40, 56), (2, 11, 15, 20, 22, 27, 31, 32, 34, 41, 57), (1, 3, 8, 12, 21, 23, 24, 28, 33, 35, 42, 58), (2, 4, 9, 13, 16, 22, 25, 29, 34, 36, 43, 59), (3, 5, 10, 14, 17, 23, 26, 30, 35, 37, 44, 60), (4, 6, 11, 15, 16, 18, 27, 31, 36, 38, 45, 61), (5, 7, 8, 12, 17, 19, 24, 28, 37, 39, 46, 62), (6, 9, 13, 18, 20, 25, 29, 32, 38, 47, 63), (9, 15, 18, 22, 27, 29, 34, 38, 41, 47, 48), (1, 8, 10, 19, 23, 28, 30, 35, 39, 40, 42, 49), (2, 9, 11, 16, 20, 29, 31, 32, 36, 41, 43, 50), (3, 10, 12, 17, 21, 24, 30, 33, 37, 42, 44, 51), (4, 11, 13, 18, 22, 25, 31, 34, 38, 43, 45, 52), (5, 12, 14, 19, 23, 24, 26, 35, 39, 44, 46, 53), (6, 13, 15, 16, 20, 25, 27, 32, 36, 45, 47, 54), (7, 8, 14, 17, 21, 26, 28, 33, 37, 40, 46, 55), (8, 17, 23, 26, 30, 35, 37, 42, 46, 49, 55, 56), (9, 16, 18, 27, 31, 36, 38, 43, 47, 48, 50, 57), (10, 17, 19, 24, 28, 37, 39, 40, 44, 49, 51, 58), (11, 18, 20, 25, 29, 32, 38, 41, 45, 50, 52, 59), (12, 19, 21, 26, 30, 33, 39, 42, 46, 51, 53, 60), (13, 20, 22, 27, 31, 32, 34, 43, 47, 52, 54, 61), (14, 21, 23, 24, 28, 33, 35, 40, 44, 53, 55, 62), (15, 16, 22, 25, 29, 34, 36, 41, 45, 48, 54, 63), (16, 25, 31, 34, 38, 43, 45, 50, 54, 57, 63), (1, 17, 24, 26, 35, 39, 44, 46, 51, 55, 56, 58), (2, 18, 25, 27, 32, 36, 45, 47, 48, 52, 57, 59), (3, 19, 26, 28, 33, 37, 40, 46, 49, 53, 58, 60), (4, 20, 27, 29, 34, 38, 41, 47, 50, 54, 59, 61), (5, 21, 28, 30, 35, 39, 40, 42, 51, 55, 60, 62), (6, 22, 29, 31, 32, 36, 41, 43, 48, 52, 61, 63), (7, 23, 24, 30, 33, 37, 42, 44, 49, 53, 56, 62), (1, 7, 8, 24, 33, 39, 42, 46, 51, 53, 58, 62), (2, 9, 25, 32, 34, 43, 47, 52, 54, 59, 63), (1, 3, 10, 26, 33, 35, 40, 44, 53, 55, 56, 60), (2, 4, 11, 27, 34, 36, 41, 45, 48, 54, 57, 61), (3, 5, 12, 28, 35, 37, 42, 46, 49, 55, 58, 62), (4, 6, 13, 29, 36, 38, 43, 47, 48, 50, 59, 63), (5, 7, 14, 30, 37, 39, 40, 44, 49, 51, 56, 60), (6, 15, 31, 32, 38, 41, 45, 50, 52, 57, 61), (2, 6, 9, 15, 16, 32, 41, 47, 50, 54, 59, 61), (3, 7, 8, 10, 17, 33, 40, 42, 51, 55, 60, 62), (4, 9, 11, 18, 34, 41, 43, 48, 52, 61, 63), (1, 5, 10, 12, 19, 35, 42, 44, 49, 53, 56, 62), (2, 6, 11, 13, 20, 36, 43, 45, 50, 54, 57, 63), (3, 7, 12, 14, 21, 37, 44, 46, 51, 55, 56, 58), (4, 13, 15, 22, 38, 45, 47, 48, 52, 57, 59), (1, 5, 8, 14, 23, 39, 40, 46, 49, 53, 58, 60))
def sh3_scan(a):
    ax = X1[a + 1]
    ay = Y1[a + 1]
    for u in SH3_TAB[a]:
        if GR[u]():
            if EXR[u](RT8[(X1[u + 1] - ax) % 8][(Y1[u + 1] - ay) % 8]):
                return u + 1
    return 0
R_0 = (North, South, dcur_8, 9)
R_1 = (East, West, dcur_1, 2)
R_2 = (South, North, dcur_56, 57)
R_3 = (West, East, dcur_7, 8)
R_4 = (North, South, dcur_9, 10)
R_5 = (East, West, dcur_2, 3)
R_6 = (South, North, dcur_57, 58)
R_7 = (West, East, dcur_0, 1)
R_8 = (North, South, dcur_10, 11)
R_9 = (East, West, dcur_3, 4)
R_10 = (South, North, dcur_58, 59)
R_11 = (West, East, dcur_1, 2)
R_12 = (North, South, dcur_11, 12)
R_13 = (East, West, dcur_4, 5)
R_14 = (South, North, dcur_59, 60)
R_15 = (West, East, dcur_2, 3)
R_16 = (North, South, dcur_12, 13)
R_17 = (East, West, dcur_5, 6)
R_18 = (South, North, dcur_60, 61)
R_19 = (West, East, dcur_3, 4)
R_20 = (North, South, dcur_13, 14)
R_21 = (East, West, dcur_6, 7)
R_22 = (South, North, dcur_61, 62)
R_23 = (West, East, dcur_4, 5)
R_24 = (North, South, dcur_14, 15)
R_25 = (East, West, dcur_7, 8)
R_26 = (South, North, dcur_62, 63)
R_27 = (West, East, dcur_5, 6)
R_28 = (North, South, dcur_15, 16)
R_29 = (East, West, dcur_0, 1)
R_30 = (South, North, dcur_63, 64)
R_31 = (West, East, dcur_6, 7)
R_32 = (North, South, dcur_16, 17)
R_33 = (East, West, dcur_9, 10)
R_34 = (South, North, dcur_0, 1)
R_35 = (West, East, dcur_15, 16)
R_36 = (North, South, dcur_17, 18)
R_37 = (East, West, dcur_10, 11)
R_38 = (South, North, dcur_1, 2)
R_39 = (West, East, dcur_8, 9)
R_40 = (North, South, dcur_18, 19)
R_41 = (East, West, dcur_11, 12)
R_42 = (South, North, dcur_2, 3)
R_43 = (West, East, dcur_9, 10)
R_44 = (North, South, dcur_19, 20)
R_45 = (East, West, dcur_12, 13)
R_46 = (South, North, dcur_3, 4)
R_47 = (West, East, dcur_10, 11)
R_48 = (North, South, dcur_20, 21)
R_49 = (East, West, dcur_13, 14)
R_50 = (South, North, dcur_4, 5)
R_51 = (West, East, dcur_11, 12)
R_52 = (North, South, dcur_21, 22)
R_53 = (East, West, dcur_14, 15)
R_54 = (South, North, dcur_5, 6)
R_55 = (West, East, dcur_12, 13)
R_56 = (North, South, dcur_22, 23)
R_57 = (East, West, dcur_15, 16)
R_58 = (South, North, dcur_6, 7)
R_59 = (West, East, dcur_13, 14)
R_60 = (North, South, dcur_23, 24)
R_61 = (East, West, dcur_8, 9)
R_62 = (South, North, dcur_7, 8)
R_63 = (West, East, dcur_14, 15)
R_64 = (North, South, dcur_24, 25)
R_65 = (East, West, dcur_17, 18)
R_66 = (South, North, dcur_8, 9)
R_67 = (West, East, dcur_23, 24)
R_68 = (North, South, dcur_25, 26)
R_69 = (East, West, dcur_18, 19)
R_70 = (South, North, dcur_9, 10)
R_71 = (West, East, dcur_16, 17)
R_72 = (North, South, dcur_26, 27)
R_73 = (East, West, dcur_19, 20)
R_74 = (South, North, dcur_10, 11)
R_75 = (West, East, dcur_17, 18)
R_76 = (North, South, dcur_27, 28)
R_77 = (East, West, dcur_20, 21)
R_78 = (South, North, dcur_11, 12)
R_79 = (West, East, dcur_18, 19)
R_80 = (North, South, dcur_28, 29)
R_81 = (East, West, dcur_21, 22)
R_82 = (South, North, dcur_12, 13)
R_83 = (West, East, dcur_19, 20)
R_84 = (North, South, dcur_29, 30)
R_85 = (East, West, dcur_22, 23)
R_86 = (South, North, dcur_13, 14)
R_87 = (West, East, dcur_20, 21)
R_88 = (North, South, dcur_30, 31)
R_89 = (East, West, dcur_23, 24)
R_90 = (South, North, dcur_14, 15)
R_91 = (West, East, dcur_21, 22)
R_92 = (North, South, dcur_31, 32)
R_93 = (East, West, dcur_16, 17)
R_94 = (South, North, dcur_15, 16)
R_95 = (West, East, dcur_22, 23)
R_96 = (North, South, dcur_32, 33)
R_97 = (East, West, dcur_25, 26)
R_98 = (South, North, dcur_16, 17)
R_99 = (West, East, dcur_31, 32)
R_100 = (North, South, dcur_33, 34)
R_101 = (East, West, dcur_26, 27)
R_102 = (South, North, dcur_17, 18)
R_103 = (West, East, dcur_24, 25)
R_104 = (North, South, dcur_34, 35)
R_105 = (East, West, dcur_27, 28)
R_106 = (South, North, dcur_18, 19)
R_107 = (West, East, dcur_25, 26)
R_108 = (North, South, dcur_35, 36)
R_109 = (East, West, dcur_28, 29)
R_110 = (South, North, dcur_19, 20)
R_111 = (West, East, dcur_26, 27)
R_112 = (North, South, dcur_36, 37)
R_113 = (East, West, dcur_29, 30)
R_114 = (South, North, dcur_20, 21)
R_115 = (West, East, dcur_27, 28)
R_116 = (North, South, dcur_37, 38)
R_117 = (East, West, dcur_30, 31)
R_118 = (South, North, dcur_21, 22)
R_119 = (West, East, dcur_28, 29)
R_120 = (North, South, dcur_38, 39)
R_121 = (East, West, dcur_31, 32)
R_122 = (South, North, dcur_22, 23)
R_123 = (West, East, dcur_29, 30)
R_124 = (North, South, dcur_39, 40)
R_125 = (East, West, dcur_24, 25)
R_126 = (South, North, dcur_23, 24)
R_127 = (West, East, dcur_30, 31)
R_128 = (North, South, dcur_40, 41)
R_129 = (East, West, dcur_33, 34)
R_130 = (South, North, dcur_24, 25)
R_131 = (West, East, dcur_39, 40)
R_132 = (North, South, dcur_41, 42)
R_133 = (East, West, dcur_34, 35)
R_134 = (South, North, dcur_25, 26)
R_135 = (West, East, dcur_32, 33)
R_136 = (North, South, dcur_42, 43)
R_137 = (East, West, dcur_35, 36)
R_138 = (South, North, dcur_26, 27)
R_139 = (West, East, dcur_33, 34)
R_140 = (North, South, dcur_43, 44)
R_141 = (East, West, dcur_36, 37)
R_142 = (South, North, dcur_27, 28)
R_143 = (West, East, dcur_34, 35)
R_144 = (North, South, dcur_44, 45)
R_145 = (East, West, dcur_37, 38)
R_146 = (South, North, dcur_28, 29)
R_147 = (West, East, dcur_35, 36)
R_148 = (North, South, dcur_45, 46)
R_149 = (East, West, dcur_38, 39)
R_150 = (South, North, dcur_29, 30)
R_151 = (West, East, dcur_36, 37)
R_152 = (North, South, dcur_46, 47)
R_153 = (East, West, dcur_39, 40)
R_154 = (South, North, dcur_30, 31)
R_155 = (West, East, dcur_37, 38)
R_156 = (North, South, dcur_47, 48)
R_157 = (East, West, dcur_32, 33)
R_158 = (South, North, dcur_31, 32)
R_159 = (West, East, dcur_38, 39)
R_160 = (North, South, dcur_48, 49)
R_161 = (East, West, dcur_41, 42)
R_162 = (South, North, dcur_32, 33)
R_163 = (West, East, dcur_47, 48)
R_164 = (North, South, dcur_49, 50)
R_165 = (East, West, dcur_42, 43)
R_166 = (South, North, dcur_33, 34)
R_167 = (West, East, dcur_40, 41)
R_168 = (North, South, dcur_50, 51)
R_169 = (East, West, dcur_43, 44)
R_170 = (South, North, dcur_34, 35)
R_171 = (West, East, dcur_41, 42)
R_172 = (North, South, dcur_51, 52)
R_173 = (East, West, dcur_44, 45)
R_174 = (South, North, dcur_35, 36)
R_175 = (West, East, dcur_42, 43)
R_176 = (North, South, dcur_52, 53)
R_177 = (East, West, dcur_45, 46)
R_178 = (South, North, dcur_36, 37)
R_179 = (West, East, dcur_43, 44)
R_180 = (North, South, dcur_53, 54)
R_181 = (East, West, dcur_46, 47)
R_182 = (South, North, dcur_37, 38)
R_183 = (West, East, dcur_44, 45)
R_184 = (North, South, dcur_54, 55)
R_185 = (East, West, dcur_47, 48)
R_186 = (South, North, dcur_38, 39)
R_187 = (West, East, dcur_45, 46)
R_188 = (North, South, dcur_55, 56)
R_189 = (East, West, dcur_40, 41)
R_190 = (South, North, dcur_39, 40)
R_191 = (West, East, dcur_46, 47)
R_192 = (North, South, dcur_56, 57)
R_193 = (East, West, dcur_49, 50)
R_194 = (South, North, dcur_40, 41)
R_195 = (West, East, dcur_55, 56)
R_196 = (North, South, dcur_57, 58)
R_197 = (East, West, dcur_50, 51)
R_198 = (South, North, dcur_41, 42)
R_199 = (West, East, dcur_48, 49)
R_200 = (North, South, dcur_58, 59)
R_201 = (East, West, dcur_51, 52)
R_202 = (South, North, dcur_42, 43)
R_203 = (West, East, dcur_49, 50)
R_204 = (North, South, dcur_59, 60)
R_205 = (East, West, dcur_52, 53)
R_206 = (South, North, dcur_43, 44)
R_207 = (West, East, dcur_50, 51)
R_208 = (North, South, dcur_60, 61)
R_209 = (East, West, dcur_53, 54)
R_210 = (South, North, dcur_44, 45)
R_211 = (West, East, dcur_51, 52)
R_212 = (North, South, dcur_61, 62)
R_213 = (East, West, dcur_54, 55)
R_214 = (South, North, dcur_45, 46)
R_215 = (West, East, dcur_52, 53)
R_216 = (North, South, dcur_62, 63)
R_217 = (East, West, dcur_55, 56)
R_218 = (South, North, dcur_46, 47)
R_219 = (West, East, dcur_53, 54)
R_220 = (North, South, dcur_63, 64)
R_221 = (East, West, dcur_48, 49)
R_222 = (South, North, dcur_47, 48)
R_223 = (West, East, dcur_54, 55)
R_224 = (North, South, dcur_0, 1)
R_225 = (East, West, dcur_57, 58)
R_226 = (South, North, dcur_48, 49)
R_227 = (West, East, dcur_63, 64)
R_228 = (North, South, dcur_1, 2)
R_229 = (East, West, dcur_58, 59)
R_230 = (South, North, dcur_49, 50)
R_231 = (West, East, dcur_56, 57)
R_232 = (North, South, dcur_2, 3)
R_233 = (East, West, dcur_59, 60)
R_234 = (South, North, dcur_50, 51)
R_235 = (West, East, dcur_57, 58)
R_236 = (North, South, dcur_3, 4)
R_237 = (East, West, dcur_60, 61)
R_238 = (South, North, dcur_51, 52)
R_239 = (West, East, dcur_58, 59)
R_240 = (North, South, dcur_4, 5)
R_241 = (East, West, dcur_61, 62)
R_242 = (South, North, dcur_52, 53)
R_243 = (West, East, dcur_59, 60)
R_244 = (North, South, dcur_5, 6)
R_245 = (East, West, dcur_62, 63)
R_246 = (South, North, dcur_53, 54)
R_247 = (West, East, dcur_60, 61)
R_248 = (North, South, dcur_6, 7)
R_249 = (East, West, dcur_63, 64)
R_250 = (South, North, dcur_54, 55)
R_251 = (West, East, dcur_61, 62)
R_252 = (North, South, dcur_7, 8)
R_253 = (East, West, dcur_56, 57)
R_254 = (South, North, dcur_55, 56)
R_255 = (West, East, dcur_62, 63)
B_0 = (0, N0, N0, North, North, None)
B_16 = (1, N0, N0, North, South, rt_0_2)
B_1 = (0, N0, N1, North, East, None)
B_17 = (1, N0, N1, North, West, rt_1_1)
B_2 = (0, N0, N2, North, South, None)
B_18 = (1, N0, N2, North, North, rt_0_0)
B_3 = (0, N0, N3, North, West, None)
B_19 = (1, N0, N3, North, East, rt_7_1)
B_4 = (0, N1, N0, East, North, None)
B_20 = (1, N1, N0, East, South, rt_1_1)
B_5 = (0, N1, N1, East, East, None)
B_21 = (1, N1, N1, East, West, rt_2_0)
B_6 = (0, N1, N2, East, South, None)
B_22 = (1, N1, N2, East, North, rt_1_7)
B_7 = (0, N1, N3, East, West, None)
B_23 = (1, N1, N3, East, East, rt_0_0)
B_8 = (0, N2, N0, South, North, None)
B_24 = (1, N2, N0, South, South, rt_0_0)
B_9 = (0, N2, N1, South, East, None)
B_25 = (1, N2, N1, South, West, rt_1_7)
B_10 = (0, N2, N2, South, South, None)
B_26 = (1, N2, N2, South, North, rt_0_6)
B_11 = (0, N2, N3, South, West, None)
B_27 = (1, N2, N3, South, East, rt_7_7)
B_12 = (0, N3, N0, West, North, None)
B_28 = (1, N3, N0, West, South, rt_7_1)
B_13 = (0, N3, N1, West, East, None)
B_29 = (1, N3, N1, West, West, rt_0_0)
B_14 = (0, N3, N2, West, South, None)
B_30 = (1, N3, N2, West, North, rt_7_7)
B_15 = (0, N3, N3, West, West, None)
B_31 = (1, N3, N3, West, East, rt_6_0)
def sh2_0():
    if True in {r2, r6, r9, r15, r16, r48, r57, r63}:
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
    if True in {r3, r7, r8, r10, r17, r49, r56, r58}:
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
    if True in {r4, r9, r11, r18, r50, r57, r59}:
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
    if True in {r1, r5, r10, r12, r19, r51, r58, r60}:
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
    if True in {r2, r6, r11, r13, r20, r52, r59, r61}:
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
    if True in {r3, r7, r12, r14, r21, r53, r60, r62}:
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
    if True in {r4, r13, r15, r22, r54, r61, r63}:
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
    if True in {r1, r5, r8, r14, r23, r55, r56, r62}:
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
    if True in {r1, r7, r10, r14, r17, r23, r24, r56}:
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
    if True in {r2, r11, r15, r16, r18, r25, r57}:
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
    if True in {r1, r3, r8, r12, r17, r19, r26, r58}:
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
    if True in {r2, r4, r9, r13, r18, r20, r27, r59}:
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
    if True in {r3, r5, r10, r14, r19, r21, r28, r60}:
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
    if True in {r4, r6, r11, r15, r20, r22, r29, r61}:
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
    if True in {r5, r7, r8, r12, r21, r23, r30, r62}:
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
    if True in {r6, r9, r13, r16, r22, r31, r63}:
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
    if True in {r9, r15, r18, r22, r25, r31, r32}:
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
    if True in {r1, r8, r10, r19, r23, r24, r26, r33}:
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
    if True in {r2, r9, r11, r16, r20, r25, r27, r34}:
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
    if True in {r3, r10, r12, r17, r21, r26, r28, r35}:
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
    if True in {r4, r11, r13, r18, r22, r27, r29, r36}:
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
    if True in {r5, r12, r14, r19, r23, r28, r30, r37}:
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
    if True in {r6, r13, r15, r16, r20, r29, r31, r38}:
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
    if True in {r7, r8, r14, r17, r21, r24, r30, r39}:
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
    if True in {r8, r17, r23, r26, r30, r33, r39, r40}:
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
    if True in {r9, r16, r18, r27, r31, r32, r34, r41}:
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
    if True in {r10, r17, r19, r24, r28, r33, r35, r42}:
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
    if True in {r11, r18, r20, r25, r29, r34, r36, r43}:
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
    if True in {r12, r19, r21, r26, r30, r35, r37, r44}:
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
    if True in {r13, r20, r22, r27, r31, r36, r38, r45}:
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
    if True in {r14, r21, r23, r24, r28, r37, r39, r46}:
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
    if True in {r15, r16, r22, r25, r29, r32, r38, r47}:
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
    if True in {r16, r25, r31, r34, r38, r41, r47, r48}:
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
    if True in {r17, r24, r26, r35, r39, r40, r42, r49}:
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
    if True in {r18, r25, r27, r32, r36, r41, r43, r50}:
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
    if True in {r19, r26, r28, r33, r37, r42, r44, r51}:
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
    if True in {r20, r27, r29, r34, r38, r43, r45, r52}:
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
    if True in {r21, r28, r30, r35, r39, r44, r46, r53}:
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
    if True in {r22, r29, r31, r32, r36, r45, r47, r54}:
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
    if True in {r23, r24, r30, r33, r37, r40, r46, r55}:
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
    if True in {r24, r33, r39, r42, r46, r49, r55, r56}:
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
    if True in {r25, r32, r34, r43, r47, r48, r50, r57}:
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
    if True in {r26, r33, r35, r40, r44, r49, r51, r58}:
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
    if True in {r27, r34, r36, r41, r45, r50, r52, r59}:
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
    if True in {r28, r35, r37, r42, r46, r51, r53, r60}:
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
    if True in {r29, r36, r38, r43, r47, r52, r54, r61}:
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
    if True in {r30, r37, r39, r40, r44, r53, r55, r62}:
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
    if True in {r31, r32, r38, r41, r45, r48, r54, r63}:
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
    if True in {r32, r41, r47, r50, r54, r57, r63}:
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
    if True in {r1, r33, r40, r42, r51, r55, r56, r58}:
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
    if True in {r2, r34, r41, r43, r48, r52, r57, r59}:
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
    if True in {r3, r35, r42, r44, r49, r53, r58, r60}:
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
    if True in {r4, r36, r43, r45, r50, r54, r59, r61}:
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
    if True in {r5, r37, r44, r46, r51, r55, r60, r62}:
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
    if True in {r6, r38, r45, r47, r48, r52, r61, r63}:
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
    if True in {r7, r39, r40, r46, r49, r53, r56, r62}:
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
    if True in {r1, r7, r8, r40, r49, r55, r58, r62}:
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
    if True in {r2, r9, r41, r48, r50, r59, r63}:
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
    if True in {r1, r3, r10, r42, r49, r51, r56, r60}:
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
    if True in {r2, r4, r11, r43, r50, r52, r57, r61}:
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
    if True in {r3, r5, r12, r44, r51, r53, r58, r62}:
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
    if True in {r4, r6, r13, r45, r52, r54, r59, r63}:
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
    if True in {r5, r7, r14, r46, r53, r55, r56, r60}:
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
    if True in {r6, r15, r47, r48, r54, r57, r61}:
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

def find_any_r(cur):
    global row0
    global row1
    global row2
    global row3
    global row4
    global row5
    global row6
    global row7
    if True not in {row0, row1, row2, row3, row4, row5, row6, row7}:
        return 0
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
    global zc3
    global g2_3
    global c11
    global z11
    global zc11
    global g2_11
    global c19
    global z19
    global zc19
    global g2_19
    global c20
    global z20
    global zc20
    global g2_20
    global c27
    global z27
    global zc27
    global g2_27
    global c28
    global z28
    global zc28
    global g2_28
    global c35
    global z35
    global zc35
    global g2_35
    global c36
    global z36
    global zc36
    global g2_36
    global c43
    global z43
    global zc43
    global g2_43
    global c44
    global z44
    global zc44
    global g2_44
    global c51
    global z51
    global zc51
    global g2_51
    global c52
    global z52
    global zc52
    global g2_52
    global c58
    global z58
    global zc58
    global g2_58
    global c59
    global z59
    global zc59
    global g2_59
    global c60
    global z60
    global zc60
    global g2_60
    dig()
    z58 = bottom_z - get_pos_z()
    zc58 = Z_CH[z58]
    g2_58 = z58 >= 2
    c58 = measure()
    move(East)
    dig()
    z59 = bottom_z - get_pos_z()
    zc59 = Z_CH[z59]
    g2_59 = z59 >= 2
    c59 = measure()
    c60 = measure(East)
    z60 = h
    zc60 = Z_CH[z60]
    g2_60 = z60 >= 2
    move(South)
    dig()
    z51 = bottom_z - get_pos_z()
    zc51 = Z_CH[z51]
    g2_51 = z51 >= 2
    c51 = measure()
    c52 = measure(East)
    z52 = h
    zc52 = Z_CH[z52]
    g2_52 = z52 >= 2
    move(South)
    dig()
    z43 = bottom_z - get_pos_z()
    zc43 = Z_CH[z43]
    g2_43 = z43 >= 2
    c43 = measure()
    c44 = measure(East)
    z44 = h
    zc44 = Z_CH[z44]
    g2_44 = z44 >= 2
    move(South)
    dig()
    z35 = bottom_z - get_pos_z()
    zc35 = Z_CH[z35]
    g2_35 = z35 >= 2
    c35 = measure()
    c36 = measure(East)
    z36 = h
    zc36 = Z_CH[z36]
    g2_36 = z36 >= 2
    move(South)
    dig()
    z27 = bottom_z - get_pos_z()
    zc27 = Z_CH[z27]
    g2_27 = z27 >= 2
    c27 = measure()
    c28 = measure(East)
    z28 = h
    zc28 = Z_CH[z28]
    g2_28 = z28 >= 2
    move(South)
    dig()
    z19 = bottom_z - get_pos_z()
    zc19 = Z_CH[z19]
    g2_19 = z19 >= 2
    c19 = measure()
    c20 = measure(East)
    z20 = h
    zc20 = Z_CH[z20]
    g2_20 = z20 >= 2
    move(South)
    dig()
    z11 = bottom_z - get_pos_z()
    zc11 = Z_CH[z11]
    g2_11 = z11 >= 2
    c11 = measure()
    c3 = measure(South)
    z3 = h
    if z2 + 3 < z3:
        z3 = z2 + 3
    zc3 = Z_CH[z3]
    g2_3 = z3 >= 2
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
    global zc4
    global g2_4
    global c5
    global z5
    global zc5
    global g2_5
    global c6
    global z6
    global zc6
    global g2_6
    global c7
    global z7
    global zc7
    global g2_7
    global c12
    global z12
    global zc12
    global g2_12
    global c13
    global z13
    global zc13
    global g2_13
    global c14
    global z14
    global zc14
    global g2_14
    global c15
    global z15
    global zc15
    global g2_15
    global c21
    global z21
    global zc21
    global g2_21
    global c22
    global z22
    global zc22
    global g2_22
    global c23
    global z23
    global zc23
    global g2_23
    global c29
    global z29
    global zc29
    global g2_29
    global c30
    global z30
    global zc30
    global g2_30
    global c31
    global z31
    global zc31
    global g2_31
    global c37
    global z37
    global zc37
    global g2_37
    global c38
    global z38
    global zc38
    global g2_38
    global c39
    global z39
    global zc39
    global g2_39
    global c45
    global z45
    global zc45
    global g2_45
    global c46
    global z46
    global zc46
    global g2_46
    global c47
    global z47
    global zc47
    global g2_47
    global c53
    global z53
    global zc53
    global g2_53
    global c54
    global z54
    global zc54
    global g2_54
    global c55
    global z55
    global zc55
    global g2_55
    global c61
    global z61
    global zc61
    global g2_61
    global c62
    global z62
    global zc62
    global g2_62
    global c63
    global z63
    global zc63
    global g2_63
    dig()
    z12 = bottom_z - get_pos_z()
    zc12 = Z_CH[z12]
    g2_12 = z12 >= 2
    c12 = measure()
    c4 = measure(South)
    z4 = h
    if z3 + 3 < z4:
        z4 = z3 + 3
    zc4 = Z_CH[z4]
    g2_4 = z4 >= 2
    move(East)
    dig()
    z13 = bottom_z - get_pos_z()
    zc13 = Z_CH[z13]
    g2_13 = z13 >= 2
    c13 = measure()
    c21 = measure(North)
    z21 = h
    if z20 + 3 < z21:
        z21 = z20 + 3
    zc21 = Z_CH[z21]
    g2_21 = z21 >= 2
    c5 = measure(South)
    z5 = h
    zc5 = Z_CH[z5]
    g2_5 = z5 >= 2
    move(East)
    dig()
    z14 = bottom_z - get_pos_z()
    zc14 = Z_CH[z14]
    g2_14 = z14 >= 2
    c14 = measure()
    c15 = measure(East)
    z15 = h
    zc15 = Z_CH[z15]
    g2_15 = z15 >= 2
    move(North)
    dig()
    z22 = bottom_z - get_pos_z()
    zc22 = Z_CH[z22]
    g2_22 = z22 >= 2
    c22 = measure()
    c23 = measure(East)
    z23 = h
    zc23 = Z_CH[z23]
    g2_23 = z23 >= 2
    move(North)
    dig()
    z30 = bottom_z - get_pos_z()
    zc30 = Z_CH[z30]
    g2_30 = z30 >= 2
    c30 = measure()
    c31 = measure(East)
    z31 = h
    zc31 = Z_CH[z31]
    g2_31 = z31 >= 2
    c29 = measure(West)
    z29 = h
    if z28 + 3 < z29:
        z29 = z28 + 3
    zc29 = Z_CH[z29]
    g2_29 = z29 >= 2
    move(North)
    dig()
    z38 = bottom_z - get_pos_z()
    zc38 = Z_CH[z38]
    g2_38 = z38 >= 2
    c38 = measure()
    c39 = measure(East)
    z39 = h
    zc39 = Z_CH[z39]
    g2_39 = z39 >= 2
    c37 = measure(West)
    z37 = h
    if z36 + 3 < z37:
        z37 = z36 + 3
    zc37 = Z_CH[z37]
    g2_37 = z37 >= 2
    move(North)
    dig()
    z46 = bottom_z - get_pos_z()
    zc46 = Z_CH[z46]
    g2_46 = z46 >= 2
    c46 = measure()
    c47 = measure(East)
    z47 = h
    zc47 = Z_CH[z47]
    g2_47 = z47 >= 2
    c45 = measure(West)
    z45 = h
    if z44 + 3 < z45:
        z45 = z44 + 3
    zc45 = Z_CH[z45]
    g2_45 = z45 >= 2
    move(North)
    dig()
    z54 = bottom_z - get_pos_z()
    zc54 = Z_CH[z54]
    g2_54 = z54 >= 2
    c54 = measure()
    c55 = measure(East)
    z55 = h
    zc55 = Z_CH[z55]
    g2_55 = z55 >= 2
    c53 = measure(West)
    z53 = h
    if z52 + 3 < z53:
        z53 = z52 + 3
    zc53 = Z_CH[z53]
    g2_53 = z53 >= 2
    move(North)
    dig()
    z62 = bottom_z - get_pos_z()
    zc62 = Z_CH[z62]
    g2_62 = z62 >= 2
    c62 = measure()
    c63 = measure(East)
    z63 = h
    zc63 = Z_CH[z63]
    g2_63 = z63 >= 2
    c61 = measure(West)
    z61 = h
    if z60 + 3 < z61:
        z61 = z60 + 3
    zc61 = Z_CH[z61]
    g2_61 = z61 >= 2
    move(North)
    dig()
    z6 = bottom_z - get_pos_z()
    zc6 = Z_CH[z6]
    g2_6 = z6 >= 2
    c6 = measure()
    c7 = measure(East)
    z7 = h
    zc7 = Z_CH[z7]
    g2_7 = z7 >= 2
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

def exec_bf(a, r):
    isf, n1a, n2a, d1_dir, d2_dir, rtf = r
    bm = n1a[a]
    bw = n2a[bm]
    push(d1_dir)
    DCUR[a]()
    UR[a]()
    if isf:
        rtf()
        push(d2_dir)
        DCUR[bw]()
        return bw + 1
    move(d1_dir)
    push(d2_dir)
    DAE[bw](d2_dir)
    return bm + 1

def exec_r1bf_p(r1u, r1md, r1b):
    isf, n1a, n2a, d1_dir, d2_dir, rtf = r1b
    bm = n1a[r1u]
    move(r1md)
    bw = n2a[bm]
    push(d1_dir)
    DCUR[r1u]()
    UR[r1u]()
    if isf:
        rtf()
        push(d2_dir)
        DCUR[bw]()
        return bw + 1
    move(d1_dir)
    push(d2_dir)
    DAE[bw](d2_dir)
    return bm + 1

def exec_r1bf_t(rf):
    r1u, r1md, r1b = rf
    return exec_r1bf_p(r1u, r1md, r1b)

def r1bf_0():
    rf = None
    if g2_8:
        r = bf_8()
        if r:
            if not r[0]:
                return exec_r1bf_p(8, North, r)
            if not rf:
                rf = (8, North, r)
    if g2_1:
        r = bf_1()
        if r:
            if not r[0]:
                return exec_r1bf_p(1, East, r)
            if not rf:
                rf = (1, East, r)
    if g2_56:
        r = bf_56()
        if r:
            if not r[0]:
                return exec_r1bf_p(56, South, r)
            if not rf:
                rf = (56, South, r)
    if g2_7:
        r = bf_7()
        if r:
            if not r[0]:
                return exec_r1bf_p(7, West, r)
            if not rf:
                rf = (7, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_1():
    rf = None
    if g2_9:
        r = bf_9()
        if r:
            if not r[0]:
                return exec_r1bf_p(9, North, r)
            if not rf:
                rf = (9, North, r)
    if g2_2:
        r = bf_2()
        if r:
            if not r[0]:
                return exec_r1bf_p(2, East, r)
            if not rf:
                rf = (2, East, r)
    if g2_57:
        r = bf_57()
        if r:
            if not r[0]:
                return exec_r1bf_p(57, South, r)
            if not rf:
                rf = (57, South, r)
    if g2_0:
        r = bf_0()
        if r:
            if not r[0]:
                return exec_r1bf_p(0, West, r)
            if not rf:
                rf = (0, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_2():
    rf = None
    if g2_10:
        r = bf_10()
        if r:
            if not r[0]:
                return exec_r1bf_p(10, North, r)
            if not rf:
                rf = (10, North, r)
    if g2_3:
        r = bf_3()
        if r:
            if not r[0]:
                return exec_r1bf_p(3, East, r)
            if not rf:
                rf = (3, East, r)
    if g2_58:
        r = bf_58()
        if r:
            if not r[0]:
                return exec_r1bf_p(58, South, r)
            if not rf:
                rf = (58, South, r)
    if g2_1:
        r = bf_1()
        if r:
            if not r[0]:
                return exec_r1bf_p(1, West, r)
            if not rf:
                rf = (1, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_3():
    rf = None
    if g2_11:
        r = bf_11()
        if r:
            if not r[0]:
                return exec_r1bf_p(11, North, r)
            if not rf:
                rf = (11, North, r)
    if g2_4:
        r = bf_4()
        if r:
            if not r[0]:
                return exec_r1bf_p(4, East, r)
            if not rf:
                rf = (4, East, r)
    if g2_59:
        r = bf_59()
        if r:
            if not r[0]:
                return exec_r1bf_p(59, South, r)
            if not rf:
                rf = (59, South, r)
    if g2_2:
        r = bf_2()
        if r:
            if not r[0]:
                return exec_r1bf_p(2, West, r)
            if not rf:
                rf = (2, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_4():
    rf = None
    if g2_12:
        r = bf_12()
        if r:
            if not r[0]:
                return exec_r1bf_p(12, North, r)
            if not rf:
                rf = (12, North, r)
    if g2_5:
        r = bf_5()
        if r:
            if not r[0]:
                return exec_r1bf_p(5, East, r)
            if not rf:
                rf = (5, East, r)
    if g2_60:
        r = bf_60()
        if r:
            if not r[0]:
                return exec_r1bf_p(60, South, r)
            if not rf:
                rf = (60, South, r)
    if g2_3:
        r = bf_3()
        if r:
            if not r[0]:
                return exec_r1bf_p(3, West, r)
            if not rf:
                rf = (3, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_5():
    rf = None
    if g2_13:
        r = bf_13()
        if r:
            if not r[0]:
                return exec_r1bf_p(13, North, r)
            if not rf:
                rf = (13, North, r)
    if g2_6:
        r = bf_6()
        if r:
            if not r[0]:
                return exec_r1bf_p(6, East, r)
            if not rf:
                rf = (6, East, r)
    if g2_61:
        r = bf_61()
        if r:
            if not r[0]:
                return exec_r1bf_p(61, South, r)
            if not rf:
                rf = (61, South, r)
    if g2_4:
        r = bf_4()
        if r:
            if not r[0]:
                return exec_r1bf_p(4, West, r)
            if not rf:
                rf = (4, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_6():
    rf = None
    if g2_14:
        r = bf_14()
        if r:
            if not r[0]:
                return exec_r1bf_p(14, North, r)
            if not rf:
                rf = (14, North, r)
    if g2_7:
        r = bf_7()
        if r:
            if not r[0]:
                return exec_r1bf_p(7, East, r)
            if not rf:
                rf = (7, East, r)
    if g2_62:
        r = bf_62()
        if r:
            if not r[0]:
                return exec_r1bf_p(62, South, r)
            if not rf:
                rf = (62, South, r)
    if g2_5:
        r = bf_5()
        if r:
            if not r[0]:
                return exec_r1bf_p(5, West, r)
            if not rf:
                rf = (5, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_7():
    rf = None
    if g2_15:
        r = bf_15()
        if r:
            if not r[0]:
                return exec_r1bf_p(15, North, r)
            if not rf:
                rf = (15, North, r)
    if g2_0:
        r = bf_0()
        if r:
            if not r[0]:
                return exec_r1bf_p(0, East, r)
            if not rf:
                rf = (0, East, r)
    if g2_63:
        r = bf_63()
        if r:
            if not r[0]:
                return exec_r1bf_p(63, South, r)
            if not rf:
                rf = (63, South, r)
    if g2_6:
        r = bf_6()
        if r:
            if not r[0]:
                return exec_r1bf_p(6, West, r)
            if not rf:
                rf = (6, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_8():
    rf = None
    if g2_16:
        r = bf_16()
        if r:
            if not r[0]:
                return exec_r1bf_p(16, North, r)
            if not rf:
                rf = (16, North, r)
    if g2_9:
        r = bf_9()
        if r:
            if not r[0]:
                return exec_r1bf_p(9, East, r)
            if not rf:
                rf = (9, East, r)
    if g2_0:
        r = bf_0()
        if r:
            if not r[0]:
                return exec_r1bf_p(0, South, r)
            if not rf:
                rf = (0, South, r)
    if g2_15:
        r = bf_15()
        if r:
            if not r[0]:
                return exec_r1bf_p(15, West, r)
            if not rf:
                rf = (15, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_9():
    rf = None
    if g2_17:
        r = bf_17()
        if r:
            if not r[0]:
                return exec_r1bf_p(17, North, r)
            if not rf:
                rf = (17, North, r)
    if g2_10:
        r = bf_10()
        if r:
            if not r[0]:
                return exec_r1bf_p(10, East, r)
            if not rf:
                rf = (10, East, r)
    if g2_1:
        r = bf_1()
        if r:
            if not r[0]:
                return exec_r1bf_p(1, South, r)
            if not rf:
                rf = (1, South, r)
    if g2_8:
        r = bf_8()
        if r:
            if not r[0]:
                return exec_r1bf_p(8, West, r)
            if not rf:
                rf = (8, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_10():
    rf = None
    if g2_18:
        r = bf_18()
        if r:
            if not r[0]:
                return exec_r1bf_p(18, North, r)
            if not rf:
                rf = (18, North, r)
    if g2_11:
        r = bf_11()
        if r:
            if not r[0]:
                return exec_r1bf_p(11, East, r)
            if not rf:
                rf = (11, East, r)
    if g2_2:
        r = bf_2()
        if r:
            if not r[0]:
                return exec_r1bf_p(2, South, r)
            if not rf:
                rf = (2, South, r)
    if g2_9:
        r = bf_9()
        if r:
            if not r[0]:
                return exec_r1bf_p(9, West, r)
            if not rf:
                rf = (9, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_11():
    rf = None
    if g2_19:
        r = bf_19()
        if r:
            if not r[0]:
                return exec_r1bf_p(19, North, r)
            if not rf:
                rf = (19, North, r)
    if g2_12:
        r = bf_12()
        if r:
            if not r[0]:
                return exec_r1bf_p(12, East, r)
            if not rf:
                rf = (12, East, r)
    if g2_3:
        r = bf_3()
        if r:
            if not r[0]:
                return exec_r1bf_p(3, South, r)
            if not rf:
                rf = (3, South, r)
    if g2_10:
        r = bf_10()
        if r:
            if not r[0]:
                return exec_r1bf_p(10, West, r)
            if not rf:
                rf = (10, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_12():
    rf = None
    if g2_20:
        r = bf_20()
        if r:
            if not r[0]:
                return exec_r1bf_p(20, North, r)
            if not rf:
                rf = (20, North, r)
    if g2_13:
        r = bf_13()
        if r:
            if not r[0]:
                return exec_r1bf_p(13, East, r)
            if not rf:
                rf = (13, East, r)
    if g2_4:
        r = bf_4()
        if r:
            if not r[0]:
                return exec_r1bf_p(4, South, r)
            if not rf:
                rf = (4, South, r)
    if g2_11:
        r = bf_11()
        if r:
            if not r[0]:
                return exec_r1bf_p(11, West, r)
            if not rf:
                rf = (11, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_13():
    rf = None
    if g2_21:
        r = bf_21()
        if r:
            if not r[0]:
                return exec_r1bf_p(21, North, r)
            if not rf:
                rf = (21, North, r)
    if g2_14:
        r = bf_14()
        if r:
            if not r[0]:
                return exec_r1bf_p(14, East, r)
            if not rf:
                rf = (14, East, r)
    if g2_5:
        r = bf_5()
        if r:
            if not r[0]:
                return exec_r1bf_p(5, South, r)
            if not rf:
                rf = (5, South, r)
    if g2_12:
        r = bf_12()
        if r:
            if not r[0]:
                return exec_r1bf_p(12, West, r)
            if not rf:
                rf = (12, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_14():
    rf = None
    if g2_22:
        r = bf_22()
        if r:
            if not r[0]:
                return exec_r1bf_p(22, North, r)
            if not rf:
                rf = (22, North, r)
    if g2_15:
        r = bf_15()
        if r:
            if not r[0]:
                return exec_r1bf_p(15, East, r)
            if not rf:
                rf = (15, East, r)
    if g2_6:
        r = bf_6()
        if r:
            if not r[0]:
                return exec_r1bf_p(6, South, r)
            if not rf:
                rf = (6, South, r)
    if g2_13:
        r = bf_13()
        if r:
            if not r[0]:
                return exec_r1bf_p(13, West, r)
            if not rf:
                rf = (13, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_15():
    rf = None
    if g2_23:
        r = bf_23()
        if r:
            if not r[0]:
                return exec_r1bf_p(23, North, r)
            if not rf:
                rf = (23, North, r)
    if g2_8:
        r = bf_8()
        if r:
            if not r[0]:
                return exec_r1bf_p(8, East, r)
            if not rf:
                rf = (8, East, r)
    if g2_7:
        r = bf_7()
        if r:
            if not r[0]:
                return exec_r1bf_p(7, South, r)
            if not rf:
                rf = (7, South, r)
    if g2_14:
        r = bf_14()
        if r:
            if not r[0]:
                return exec_r1bf_p(14, West, r)
            if not rf:
                rf = (14, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_16():
    rf = None
    if g2_24:
        r = bf_24()
        if r:
            if not r[0]:
                return exec_r1bf_p(24, North, r)
            if not rf:
                rf = (24, North, r)
    if g2_17:
        r = bf_17()
        if r:
            if not r[0]:
                return exec_r1bf_p(17, East, r)
            if not rf:
                rf = (17, East, r)
    if g2_8:
        r = bf_8()
        if r:
            if not r[0]:
                return exec_r1bf_p(8, South, r)
            if not rf:
                rf = (8, South, r)
    if g2_23:
        r = bf_23()
        if r:
            if not r[0]:
                return exec_r1bf_p(23, West, r)
            if not rf:
                rf = (23, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_17():
    rf = None
    if g2_25:
        r = bf_25()
        if r:
            if not r[0]:
                return exec_r1bf_p(25, North, r)
            if not rf:
                rf = (25, North, r)
    if g2_18:
        r = bf_18()
        if r:
            if not r[0]:
                return exec_r1bf_p(18, East, r)
            if not rf:
                rf = (18, East, r)
    if g2_9:
        r = bf_9()
        if r:
            if not r[0]:
                return exec_r1bf_p(9, South, r)
            if not rf:
                rf = (9, South, r)
    if g2_16:
        r = bf_16()
        if r:
            if not r[0]:
                return exec_r1bf_p(16, West, r)
            if not rf:
                rf = (16, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_18():
    rf = None
    if g2_26:
        r = bf_26()
        if r:
            if not r[0]:
                return exec_r1bf_p(26, North, r)
            if not rf:
                rf = (26, North, r)
    if g2_19:
        r = bf_19()
        if r:
            if not r[0]:
                return exec_r1bf_p(19, East, r)
            if not rf:
                rf = (19, East, r)
    if g2_10:
        r = bf_10()
        if r:
            if not r[0]:
                return exec_r1bf_p(10, South, r)
            if not rf:
                rf = (10, South, r)
    if g2_17:
        r = bf_17()
        if r:
            if not r[0]:
                return exec_r1bf_p(17, West, r)
            if not rf:
                rf = (17, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_19():
    rf = None
    if g2_27:
        r = bf_27()
        if r:
            if not r[0]:
                return exec_r1bf_p(27, North, r)
            if not rf:
                rf = (27, North, r)
    if g2_20:
        r = bf_20()
        if r:
            if not r[0]:
                return exec_r1bf_p(20, East, r)
            if not rf:
                rf = (20, East, r)
    if g2_11:
        r = bf_11()
        if r:
            if not r[0]:
                return exec_r1bf_p(11, South, r)
            if not rf:
                rf = (11, South, r)
    if g2_18:
        r = bf_18()
        if r:
            if not r[0]:
                return exec_r1bf_p(18, West, r)
            if not rf:
                rf = (18, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_20():
    rf = None
    if g2_28:
        r = bf_28()
        if r:
            if not r[0]:
                return exec_r1bf_p(28, North, r)
            if not rf:
                rf = (28, North, r)
    if g2_21:
        r = bf_21()
        if r:
            if not r[0]:
                return exec_r1bf_p(21, East, r)
            if not rf:
                rf = (21, East, r)
    if g2_12:
        r = bf_12()
        if r:
            if not r[0]:
                return exec_r1bf_p(12, South, r)
            if not rf:
                rf = (12, South, r)
    if g2_19:
        r = bf_19()
        if r:
            if not r[0]:
                return exec_r1bf_p(19, West, r)
            if not rf:
                rf = (19, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_21():
    rf = None
    if g2_29:
        r = bf_29()
        if r:
            if not r[0]:
                return exec_r1bf_p(29, North, r)
            if not rf:
                rf = (29, North, r)
    if g2_22:
        r = bf_22()
        if r:
            if not r[0]:
                return exec_r1bf_p(22, East, r)
            if not rf:
                rf = (22, East, r)
    if g2_13:
        r = bf_13()
        if r:
            if not r[0]:
                return exec_r1bf_p(13, South, r)
            if not rf:
                rf = (13, South, r)
    if g2_20:
        r = bf_20()
        if r:
            if not r[0]:
                return exec_r1bf_p(20, West, r)
            if not rf:
                rf = (20, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_22():
    rf = None
    if g2_30:
        r = bf_30()
        if r:
            if not r[0]:
                return exec_r1bf_p(30, North, r)
            if not rf:
                rf = (30, North, r)
    if g2_23:
        r = bf_23()
        if r:
            if not r[0]:
                return exec_r1bf_p(23, East, r)
            if not rf:
                rf = (23, East, r)
    if g2_14:
        r = bf_14()
        if r:
            if not r[0]:
                return exec_r1bf_p(14, South, r)
            if not rf:
                rf = (14, South, r)
    if g2_21:
        r = bf_21()
        if r:
            if not r[0]:
                return exec_r1bf_p(21, West, r)
            if not rf:
                rf = (21, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_23():
    rf = None
    if g2_31:
        r = bf_31()
        if r:
            if not r[0]:
                return exec_r1bf_p(31, North, r)
            if not rf:
                rf = (31, North, r)
    if g2_16:
        r = bf_16()
        if r:
            if not r[0]:
                return exec_r1bf_p(16, East, r)
            if not rf:
                rf = (16, East, r)
    if g2_15:
        r = bf_15()
        if r:
            if not r[0]:
                return exec_r1bf_p(15, South, r)
            if not rf:
                rf = (15, South, r)
    if g2_22:
        r = bf_22()
        if r:
            if not r[0]:
                return exec_r1bf_p(22, West, r)
            if not rf:
                rf = (22, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_24():
    rf = None
    if g2_32:
        r = bf_32()
        if r:
            if not r[0]:
                return exec_r1bf_p(32, North, r)
            if not rf:
                rf = (32, North, r)
    if g2_25:
        r = bf_25()
        if r:
            if not r[0]:
                return exec_r1bf_p(25, East, r)
            if not rf:
                rf = (25, East, r)
    if g2_16:
        r = bf_16()
        if r:
            if not r[0]:
                return exec_r1bf_p(16, South, r)
            if not rf:
                rf = (16, South, r)
    if g2_31:
        r = bf_31()
        if r:
            if not r[0]:
                return exec_r1bf_p(31, West, r)
            if not rf:
                rf = (31, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_25():
    rf = None
    if g2_33:
        r = bf_33()
        if r:
            if not r[0]:
                return exec_r1bf_p(33, North, r)
            if not rf:
                rf = (33, North, r)
    if g2_26:
        r = bf_26()
        if r:
            if not r[0]:
                return exec_r1bf_p(26, East, r)
            if not rf:
                rf = (26, East, r)
    if g2_17:
        r = bf_17()
        if r:
            if not r[0]:
                return exec_r1bf_p(17, South, r)
            if not rf:
                rf = (17, South, r)
    if g2_24:
        r = bf_24()
        if r:
            if not r[0]:
                return exec_r1bf_p(24, West, r)
            if not rf:
                rf = (24, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_26():
    rf = None
    if g2_34:
        r = bf_34()
        if r:
            if not r[0]:
                return exec_r1bf_p(34, North, r)
            if not rf:
                rf = (34, North, r)
    if g2_27:
        r = bf_27()
        if r:
            if not r[0]:
                return exec_r1bf_p(27, East, r)
            if not rf:
                rf = (27, East, r)
    if g2_18:
        r = bf_18()
        if r:
            if not r[0]:
                return exec_r1bf_p(18, South, r)
            if not rf:
                rf = (18, South, r)
    if g2_25:
        r = bf_25()
        if r:
            if not r[0]:
                return exec_r1bf_p(25, West, r)
            if not rf:
                rf = (25, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_27():
    rf = None
    if g2_35:
        r = bf_35()
        if r:
            if not r[0]:
                return exec_r1bf_p(35, North, r)
            if not rf:
                rf = (35, North, r)
    if g2_28:
        r = bf_28()
        if r:
            if not r[0]:
                return exec_r1bf_p(28, East, r)
            if not rf:
                rf = (28, East, r)
    if g2_19:
        r = bf_19()
        if r:
            if not r[0]:
                return exec_r1bf_p(19, South, r)
            if not rf:
                rf = (19, South, r)
    if g2_26:
        r = bf_26()
        if r:
            if not r[0]:
                return exec_r1bf_p(26, West, r)
            if not rf:
                rf = (26, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_28():
    rf = None
    if g2_36:
        r = bf_36()
        if r:
            if not r[0]:
                return exec_r1bf_p(36, North, r)
            if not rf:
                rf = (36, North, r)
    if g2_29:
        r = bf_29()
        if r:
            if not r[0]:
                return exec_r1bf_p(29, East, r)
            if not rf:
                rf = (29, East, r)
    if g2_20:
        r = bf_20()
        if r:
            if not r[0]:
                return exec_r1bf_p(20, South, r)
            if not rf:
                rf = (20, South, r)
    if g2_27:
        r = bf_27()
        if r:
            if not r[0]:
                return exec_r1bf_p(27, West, r)
            if not rf:
                rf = (27, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_29():
    rf = None
    if g2_37:
        r = bf_37()
        if r:
            if not r[0]:
                return exec_r1bf_p(37, North, r)
            if not rf:
                rf = (37, North, r)
    if g2_30:
        r = bf_30()
        if r:
            if not r[0]:
                return exec_r1bf_p(30, East, r)
            if not rf:
                rf = (30, East, r)
    if g2_21:
        r = bf_21()
        if r:
            if not r[0]:
                return exec_r1bf_p(21, South, r)
            if not rf:
                rf = (21, South, r)
    if g2_28:
        r = bf_28()
        if r:
            if not r[0]:
                return exec_r1bf_p(28, West, r)
            if not rf:
                rf = (28, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_30():
    rf = None
    if g2_38:
        r = bf_38()
        if r:
            if not r[0]:
                return exec_r1bf_p(38, North, r)
            if not rf:
                rf = (38, North, r)
    if g2_31:
        r = bf_31()
        if r:
            if not r[0]:
                return exec_r1bf_p(31, East, r)
            if not rf:
                rf = (31, East, r)
    if g2_22:
        r = bf_22()
        if r:
            if not r[0]:
                return exec_r1bf_p(22, South, r)
            if not rf:
                rf = (22, South, r)
    if g2_29:
        r = bf_29()
        if r:
            if not r[0]:
                return exec_r1bf_p(29, West, r)
            if not rf:
                rf = (29, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_31():
    rf = None
    if g2_39:
        r = bf_39()
        if r:
            if not r[0]:
                return exec_r1bf_p(39, North, r)
            if not rf:
                rf = (39, North, r)
    if g2_24:
        r = bf_24()
        if r:
            if not r[0]:
                return exec_r1bf_p(24, East, r)
            if not rf:
                rf = (24, East, r)
    if g2_23:
        r = bf_23()
        if r:
            if not r[0]:
                return exec_r1bf_p(23, South, r)
            if not rf:
                rf = (23, South, r)
    if g2_30:
        r = bf_30()
        if r:
            if not r[0]:
                return exec_r1bf_p(30, West, r)
            if not rf:
                rf = (30, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_32():
    rf = None
    if g2_40:
        r = bf_40()
        if r:
            if not r[0]:
                return exec_r1bf_p(40, North, r)
            if not rf:
                rf = (40, North, r)
    if g2_33:
        r = bf_33()
        if r:
            if not r[0]:
                return exec_r1bf_p(33, East, r)
            if not rf:
                rf = (33, East, r)
    if g2_24:
        r = bf_24()
        if r:
            if not r[0]:
                return exec_r1bf_p(24, South, r)
            if not rf:
                rf = (24, South, r)
    if g2_39:
        r = bf_39()
        if r:
            if not r[0]:
                return exec_r1bf_p(39, West, r)
            if not rf:
                rf = (39, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_33():
    rf = None
    if g2_41:
        r = bf_41()
        if r:
            if not r[0]:
                return exec_r1bf_p(41, North, r)
            if not rf:
                rf = (41, North, r)
    if g2_34:
        r = bf_34()
        if r:
            if not r[0]:
                return exec_r1bf_p(34, East, r)
            if not rf:
                rf = (34, East, r)
    if g2_25:
        r = bf_25()
        if r:
            if not r[0]:
                return exec_r1bf_p(25, South, r)
            if not rf:
                rf = (25, South, r)
    if g2_32:
        r = bf_32()
        if r:
            if not r[0]:
                return exec_r1bf_p(32, West, r)
            if not rf:
                rf = (32, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_34():
    rf = None
    if g2_42:
        r = bf_42()
        if r:
            if not r[0]:
                return exec_r1bf_p(42, North, r)
            if not rf:
                rf = (42, North, r)
    if g2_35:
        r = bf_35()
        if r:
            if not r[0]:
                return exec_r1bf_p(35, East, r)
            if not rf:
                rf = (35, East, r)
    if g2_26:
        r = bf_26()
        if r:
            if not r[0]:
                return exec_r1bf_p(26, South, r)
            if not rf:
                rf = (26, South, r)
    if g2_33:
        r = bf_33()
        if r:
            if not r[0]:
                return exec_r1bf_p(33, West, r)
            if not rf:
                rf = (33, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_35():
    rf = None
    if g2_43:
        r = bf_43()
        if r:
            if not r[0]:
                return exec_r1bf_p(43, North, r)
            if not rf:
                rf = (43, North, r)
    if g2_36:
        r = bf_36()
        if r:
            if not r[0]:
                return exec_r1bf_p(36, East, r)
            if not rf:
                rf = (36, East, r)
    if g2_27:
        r = bf_27()
        if r:
            if not r[0]:
                return exec_r1bf_p(27, South, r)
            if not rf:
                rf = (27, South, r)
    if g2_34:
        r = bf_34()
        if r:
            if not r[0]:
                return exec_r1bf_p(34, West, r)
            if not rf:
                rf = (34, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_36():
    rf = None
    if g2_44:
        r = bf_44()
        if r:
            if not r[0]:
                return exec_r1bf_p(44, North, r)
            if not rf:
                rf = (44, North, r)
    if g2_37:
        r = bf_37()
        if r:
            if not r[0]:
                return exec_r1bf_p(37, East, r)
            if not rf:
                rf = (37, East, r)
    if g2_28:
        r = bf_28()
        if r:
            if not r[0]:
                return exec_r1bf_p(28, South, r)
            if not rf:
                rf = (28, South, r)
    if g2_35:
        r = bf_35()
        if r:
            if not r[0]:
                return exec_r1bf_p(35, West, r)
            if not rf:
                rf = (35, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_37():
    rf = None
    if g2_45:
        r = bf_45()
        if r:
            if not r[0]:
                return exec_r1bf_p(45, North, r)
            if not rf:
                rf = (45, North, r)
    if g2_38:
        r = bf_38()
        if r:
            if not r[0]:
                return exec_r1bf_p(38, East, r)
            if not rf:
                rf = (38, East, r)
    if g2_29:
        r = bf_29()
        if r:
            if not r[0]:
                return exec_r1bf_p(29, South, r)
            if not rf:
                rf = (29, South, r)
    if g2_36:
        r = bf_36()
        if r:
            if not r[0]:
                return exec_r1bf_p(36, West, r)
            if not rf:
                rf = (36, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_38():
    rf = None
    if g2_46:
        r = bf_46()
        if r:
            if not r[0]:
                return exec_r1bf_p(46, North, r)
            if not rf:
                rf = (46, North, r)
    if g2_39:
        r = bf_39()
        if r:
            if not r[0]:
                return exec_r1bf_p(39, East, r)
            if not rf:
                rf = (39, East, r)
    if g2_30:
        r = bf_30()
        if r:
            if not r[0]:
                return exec_r1bf_p(30, South, r)
            if not rf:
                rf = (30, South, r)
    if g2_37:
        r = bf_37()
        if r:
            if not r[0]:
                return exec_r1bf_p(37, West, r)
            if not rf:
                rf = (37, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_39():
    rf = None
    if g2_47:
        r = bf_47()
        if r:
            if not r[0]:
                return exec_r1bf_p(47, North, r)
            if not rf:
                rf = (47, North, r)
    if g2_32:
        r = bf_32()
        if r:
            if not r[0]:
                return exec_r1bf_p(32, East, r)
            if not rf:
                rf = (32, East, r)
    if g2_31:
        r = bf_31()
        if r:
            if not r[0]:
                return exec_r1bf_p(31, South, r)
            if not rf:
                rf = (31, South, r)
    if g2_38:
        r = bf_38()
        if r:
            if not r[0]:
                return exec_r1bf_p(38, West, r)
            if not rf:
                rf = (38, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_40():
    rf = None
    if g2_48:
        r = bf_48()
        if r:
            if not r[0]:
                return exec_r1bf_p(48, North, r)
            if not rf:
                rf = (48, North, r)
    if g2_41:
        r = bf_41()
        if r:
            if not r[0]:
                return exec_r1bf_p(41, East, r)
            if not rf:
                rf = (41, East, r)
    if g2_32:
        r = bf_32()
        if r:
            if not r[0]:
                return exec_r1bf_p(32, South, r)
            if not rf:
                rf = (32, South, r)
    if g2_47:
        r = bf_47()
        if r:
            if not r[0]:
                return exec_r1bf_p(47, West, r)
            if not rf:
                rf = (47, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_41():
    rf = None
    if g2_49:
        r = bf_49()
        if r:
            if not r[0]:
                return exec_r1bf_p(49, North, r)
            if not rf:
                rf = (49, North, r)
    if g2_42:
        r = bf_42()
        if r:
            if not r[0]:
                return exec_r1bf_p(42, East, r)
            if not rf:
                rf = (42, East, r)
    if g2_33:
        r = bf_33()
        if r:
            if not r[0]:
                return exec_r1bf_p(33, South, r)
            if not rf:
                rf = (33, South, r)
    if g2_40:
        r = bf_40()
        if r:
            if not r[0]:
                return exec_r1bf_p(40, West, r)
            if not rf:
                rf = (40, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_42():
    rf = None
    if g2_50:
        r = bf_50()
        if r:
            if not r[0]:
                return exec_r1bf_p(50, North, r)
            if not rf:
                rf = (50, North, r)
    if g2_43:
        r = bf_43()
        if r:
            if not r[0]:
                return exec_r1bf_p(43, East, r)
            if not rf:
                rf = (43, East, r)
    if g2_34:
        r = bf_34()
        if r:
            if not r[0]:
                return exec_r1bf_p(34, South, r)
            if not rf:
                rf = (34, South, r)
    if g2_41:
        r = bf_41()
        if r:
            if not r[0]:
                return exec_r1bf_p(41, West, r)
            if not rf:
                rf = (41, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_43():
    rf = None
    if g2_51:
        r = bf_51()
        if r:
            if not r[0]:
                return exec_r1bf_p(51, North, r)
            if not rf:
                rf = (51, North, r)
    if g2_44:
        r = bf_44()
        if r:
            if not r[0]:
                return exec_r1bf_p(44, East, r)
            if not rf:
                rf = (44, East, r)
    if g2_35:
        r = bf_35()
        if r:
            if not r[0]:
                return exec_r1bf_p(35, South, r)
            if not rf:
                rf = (35, South, r)
    if g2_42:
        r = bf_42()
        if r:
            if not r[0]:
                return exec_r1bf_p(42, West, r)
            if not rf:
                rf = (42, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_44():
    rf = None
    if g2_52:
        r = bf_52()
        if r:
            if not r[0]:
                return exec_r1bf_p(52, North, r)
            if not rf:
                rf = (52, North, r)
    if g2_45:
        r = bf_45()
        if r:
            if not r[0]:
                return exec_r1bf_p(45, East, r)
            if not rf:
                rf = (45, East, r)
    if g2_36:
        r = bf_36()
        if r:
            if not r[0]:
                return exec_r1bf_p(36, South, r)
            if not rf:
                rf = (36, South, r)
    if g2_43:
        r = bf_43()
        if r:
            if not r[0]:
                return exec_r1bf_p(43, West, r)
            if not rf:
                rf = (43, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_45():
    rf = None
    if g2_53:
        r = bf_53()
        if r:
            if not r[0]:
                return exec_r1bf_p(53, North, r)
            if not rf:
                rf = (53, North, r)
    if g2_46:
        r = bf_46()
        if r:
            if not r[0]:
                return exec_r1bf_p(46, East, r)
            if not rf:
                rf = (46, East, r)
    if g2_37:
        r = bf_37()
        if r:
            if not r[0]:
                return exec_r1bf_p(37, South, r)
            if not rf:
                rf = (37, South, r)
    if g2_44:
        r = bf_44()
        if r:
            if not r[0]:
                return exec_r1bf_p(44, West, r)
            if not rf:
                rf = (44, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_46():
    rf = None
    if g2_54:
        r = bf_54()
        if r:
            if not r[0]:
                return exec_r1bf_p(54, North, r)
            if not rf:
                rf = (54, North, r)
    if g2_47:
        r = bf_47()
        if r:
            if not r[0]:
                return exec_r1bf_p(47, East, r)
            if not rf:
                rf = (47, East, r)
    if g2_38:
        r = bf_38()
        if r:
            if not r[0]:
                return exec_r1bf_p(38, South, r)
            if not rf:
                rf = (38, South, r)
    if g2_45:
        r = bf_45()
        if r:
            if not r[0]:
                return exec_r1bf_p(45, West, r)
            if not rf:
                rf = (45, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_47():
    rf = None
    if g2_55:
        r = bf_55()
        if r:
            if not r[0]:
                return exec_r1bf_p(55, North, r)
            if not rf:
                rf = (55, North, r)
    if g2_40:
        r = bf_40()
        if r:
            if not r[0]:
                return exec_r1bf_p(40, East, r)
            if not rf:
                rf = (40, East, r)
    if g2_39:
        r = bf_39()
        if r:
            if not r[0]:
                return exec_r1bf_p(39, South, r)
            if not rf:
                rf = (39, South, r)
    if g2_46:
        r = bf_46()
        if r:
            if not r[0]:
                return exec_r1bf_p(46, West, r)
            if not rf:
                rf = (46, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_48():
    rf = None
    if g2_56:
        r = bf_56()
        if r:
            if not r[0]:
                return exec_r1bf_p(56, North, r)
            if not rf:
                rf = (56, North, r)
    if g2_49:
        r = bf_49()
        if r:
            if not r[0]:
                return exec_r1bf_p(49, East, r)
            if not rf:
                rf = (49, East, r)
    if g2_40:
        r = bf_40()
        if r:
            if not r[0]:
                return exec_r1bf_p(40, South, r)
            if not rf:
                rf = (40, South, r)
    if g2_55:
        r = bf_55()
        if r:
            if not r[0]:
                return exec_r1bf_p(55, West, r)
            if not rf:
                rf = (55, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_49():
    rf = None
    if g2_57:
        r = bf_57()
        if r:
            if not r[0]:
                return exec_r1bf_p(57, North, r)
            if not rf:
                rf = (57, North, r)
    if g2_50:
        r = bf_50()
        if r:
            if not r[0]:
                return exec_r1bf_p(50, East, r)
            if not rf:
                rf = (50, East, r)
    if g2_41:
        r = bf_41()
        if r:
            if not r[0]:
                return exec_r1bf_p(41, South, r)
            if not rf:
                rf = (41, South, r)
    if g2_48:
        r = bf_48()
        if r:
            if not r[0]:
                return exec_r1bf_p(48, West, r)
            if not rf:
                rf = (48, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_50():
    rf = None
    if g2_58:
        r = bf_58()
        if r:
            if not r[0]:
                return exec_r1bf_p(58, North, r)
            if not rf:
                rf = (58, North, r)
    if g2_51:
        r = bf_51()
        if r:
            if not r[0]:
                return exec_r1bf_p(51, East, r)
            if not rf:
                rf = (51, East, r)
    if g2_42:
        r = bf_42()
        if r:
            if not r[0]:
                return exec_r1bf_p(42, South, r)
            if not rf:
                rf = (42, South, r)
    if g2_49:
        r = bf_49()
        if r:
            if not r[0]:
                return exec_r1bf_p(49, West, r)
            if not rf:
                rf = (49, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_51():
    rf = None
    if g2_59:
        r = bf_59()
        if r:
            if not r[0]:
                return exec_r1bf_p(59, North, r)
            if not rf:
                rf = (59, North, r)
    if g2_52:
        r = bf_52()
        if r:
            if not r[0]:
                return exec_r1bf_p(52, East, r)
            if not rf:
                rf = (52, East, r)
    if g2_43:
        r = bf_43()
        if r:
            if not r[0]:
                return exec_r1bf_p(43, South, r)
            if not rf:
                rf = (43, South, r)
    if g2_50:
        r = bf_50()
        if r:
            if not r[0]:
                return exec_r1bf_p(50, West, r)
            if not rf:
                rf = (50, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_52():
    rf = None
    if g2_60:
        r = bf_60()
        if r:
            if not r[0]:
                return exec_r1bf_p(60, North, r)
            if not rf:
                rf = (60, North, r)
    if g2_53:
        r = bf_53()
        if r:
            if not r[0]:
                return exec_r1bf_p(53, East, r)
            if not rf:
                rf = (53, East, r)
    if g2_44:
        r = bf_44()
        if r:
            if not r[0]:
                return exec_r1bf_p(44, South, r)
            if not rf:
                rf = (44, South, r)
    if g2_51:
        r = bf_51()
        if r:
            if not r[0]:
                return exec_r1bf_p(51, West, r)
            if not rf:
                rf = (51, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_53():
    rf = None
    if g2_61:
        r = bf_61()
        if r:
            if not r[0]:
                return exec_r1bf_p(61, North, r)
            if not rf:
                rf = (61, North, r)
    if g2_54:
        r = bf_54()
        if r:
            if not r[0]:
                return exec_r1bf_p(54, East, r)
            if not rf:
                rf = (54, East, r)
    if g2_45:
        r = bf_45()
        if r:
            if not r[0]:
                return exec_r1bf_p(45, South, r)
            if not rf:
                rf = (45, South, r)
    if g2_52:
        r = bf_52()
        if r:
            if not r[0]:
                return exec_r1bf_p(52, West, r)
            if not rf:
                rf = (52, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_54():
    rf = None
    if g2_62:
        r = bf_62()
        if r:
            if not r[0]:
                return exec_r1bf_p(62, North, r)
            if not rf:
                rf = (62, North, r)
    if g2_55:
        r = bf_55()
        if r:
            if not r[0]:
                return exec_r1bf_p(55, East, r)
            if not rf:
                rf = (55, East, r)
    if g2_46:
        r = bf_46()
        if r:
            if not r[0]:
                return exec_r1bf_p(46, South, r)
            if not rf:
                rf = (46, South, r)
    if g2_53:
        r = bf_53()
        if r:
            if not r[0]:
                return exec_r1bf_p(53, West, r)
            if not rf:
                rf = (53, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_55():
    rf = None
    if g2_63:
        r = bf_63()
        if r:
            if not r[0]:
                return exec_r1bf_p(63, North, r)
            if not rf:
                rf = (63, North, r)
    if g2_48:
        r = bf_48()
        if r:
            if not r[0]:
                return exec_r1bf_p(48, East, r)
            if not rf:
                rf = (48, East, r)
    if g2_47:
        r = bf_47()
        if r:
            if not r[0]:
                return exec_r1bf_p(47, South, r)
            if not rf:
                rf = (47, South, r)
    if g2_54:
        r = bf_54()
        if r:
            if not r[0]:
                return exec_r1bf_p(54, West, r)
            if not rf:
                rf = (54, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_56():
    rf = None
    if g2_0:
        r = bf_0()
        if r:
            if not r[0]:
                return exec_r1bf_p(0, North, r)
            if not rf:
                rf = (0, North, r)
    if g2_57:
        r = bf_57()
        if r:
            if not r[0]:
                return exec_r1bf_p(57, East, r)
            if not rf:
                rf = (57, East, r)
    if g2_48:
        r = bf_48()
        if r:
            if not r[0]:
                return exec_r1bf_p(48, South, r)
            if not rf:
                rf = (48, South, r)
    if g2_63:
        r = bf_63()
        if r:
            if not r[0]:
                return exec_r1bf_p(63, West, r)
            if not rf:
                rf = (63, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_57():
    rf = None
    if g2_1:
        r = bf_1()
        if r:
            if not r[0]:
                return exec_r1bf_p(1, North, r)
            if not rf:
                rf = (1, North, r)
    if g2_58:
        r = bf_58()
        if r:
            if not r[0]:
                return exec_r1bf_p(58, East, r)
            if not rf:
                rf = (58, East, r)
    if g2_49:
        r = bf_49()
        if r:
            if not r[0]:
                return exec_r1bf_p(49, South, r)
            if not rf:
                rf = (49, South, r)
    if g2_56:
        r = bf_56()
        if r:
            if not r[0]:
                return exec_r1bf_p(56, West, r)
            if not rf:
                rf = (56, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_58():
    rf = None
    if g2_2:
        r = bf_2()
        if r:
            if not r[0]:
                return exec_r1bf_p(2, North, r)
            if not rf:
                rf = (2, North, r)
    if g2_59:
        r = bf_59()
        if r:
            if not r[0]:
                return exec_r1bf_p(59, East, r)
            if not rf:
                rf = (59, East, r)
    if g2_50:
        r = bf_50()
        if r:
            if not r[0]:
                return exec_r1bf_p(50, South, r)
            if not rf:
                rf = (50, South, r)
    if g2_57:
        r = bf_57()
        if r:
            if not r[0]:
                return exec_r1bf_p(57, West, r)
            if not rf:
                rf = (57, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_59():
    rf = None
    if g2_3:
        r = bf_3()
        if r:
            if not r[0]:
                return exec_r1bf_p(3, North, r)
            if not rf:
                rf = (3, North, r)
    if g2_60:
        r = bf_60()
        if r:
            if not r[0]:
                return exec_r1bf_p(60, East, r)
            if not rf:
                rf = (60, East, r)
    if g2_51:
        r = bf_51()
        if r:
            if not r[0]:
                return exec_r1bf_p(51, South, r)
            if not rf:
                rf = (51, South, r)
    if g2_58:
        r = bf_58()
        if r:
            if not r[0]:
                return exec_r1bf_p(58, West, r)
            if not rf:
                rf = (58, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_60():
    rf = None
    if g2_4:
        r = bf_4()
        if r:
            if not r[0]:
                return exec_r1bf_p(4, North, r)
            if not rf:
                rf = (4, North, r)
    if g2_61:
        r = bf_61()
        if r:
            if not r[0]:
                return exec_r1bf_p(61, East, r)
            if not rf:
                rf = (61, East, r)
    if g2_52:
        r = bf_52()
        if r:
            if not r[0]:
                return exec_r1bf_p(52, South, r)
            if not rf:
                rf = (52, South, r)
    if g2_59:
        r = bf_59()
        if r:
            if not r[0]:
                return exec_r1bf_p(59, West, r)
            if not rf:
                rf = (59, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_61():
    rf = None
    if g2_5:
        r = bf_5()
        if r:
            if not r[0]:
                return exec_r1bf_p(5, North, r)
            if not rf:
                rf = (5, North, r)
    if g2_62:
        r = bf_62()
        if r:
            if not r[0]:
                return exec_r1bf_p(62, East, r)
            if not rf:
                rf = (62, East, r)
    if g2_53:
        r = bf_53()
        if r:
            if not r[0]:
                return exec_r1bf_p(53, South, r)
            if not rf:
                rf = (53, South, r)
    if g2_60:
        r = bf_60()
        if r:
            if not r[0]:
                return exec_r1bf_p(60, West, r)
            if not rf:
                rf = (60, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_62():
    rf = None
    if g2_6:
        r = bf_6()
        if r:
            if not r[0]:
                return exec_r1bf_p(6, North, r)
            if not rf:
                rf = (6, North, r)
    if g2_63:
        r = bf_63()
        if r:
            if not r[0]:
                return exec_r1bf_p(63, East, r)
            if not rf:
                rf = (63, East, r)
    if g2_54:
        r = bf_54()
        if r:
            if not r[0]:
                return exec_r1bf_p(54, South, r)
            if not rf:
                rf = (54, South, r)
    if g2_61:
        r = bf_61()
        if r:
            if not r[0]:
                return exec_r1bf_p(61, West, r)
            if not rf:
                rf = (61, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def r1bf_63():
    rf = None
    if g2_7:
        r = bf_7()
        if r:
            if not r[0]:
                return exec_r1bf_p(7, North, r)
            if not rf:
                rf = (7, North, r)
    if g2_56:
        r = bf_56()
        if r:
            if not r[0]:
                return exec_r1bf_p(56, East, r)
            if not rf:
                rf = (56, East, r)
    if g2_55:
        r = bf_55()
        if r:
            if not r[0]:
                return exec_r1bf_p(55, South, r)
            if not rf:
                rf = (55, South, r)
    if g2_62:
        r = bf_62()
        if r:
            if not r[0]:
                return exec_r1bf_p(62, West, r)
            if not rf:
                rf = (62, West, r)
    if rf:
        return exec_r1bf_t(rf)
    return 0

def db_0():
    global q
    global idle
    while True:
        rev = None
        if c8 == c0:
            if z8 < z0:
                push(North)
                dcur_0()
                dae_8(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z8 > z0:
                    rev = R_0
        if c1 == c0:
            if z1 < z0:
                push(East)
                dcur_0()
                dae_1(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z1 > z0:
                    rev = R_1
        if c56 == c0:
            if z56 < z0:
                push(South)
                dcur_0()
                dae_56(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z56 > z0:
                    rev = R_2
        if c7 == c0:
            if z7 < z0:
                push(West)
                dcur_0()
                dae_7(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_0:
            r = bf_0()
            if r:
                return exec_bf(0, r)
        nxt = sh2_0()
        if nxt:
            return nxt
        nxt = r1bf_0()
        if nxt:
            return nxt
        if True in {r3, r5, r10, r14, r17, r23, r24, r40, r49, r55, r58, r62}:
            return sh3_scan(0)
        return 0

def db_1():
    global r1
    global q
    global idle
    while True:
        rev = None
        if c9 == c1:
            if z9 < z1:
                push(North)
                dcur_1()
                dae_9(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z9 > z1:
                    rev = R_4
        if c2 == c1:
            if z2 < z1:
                push(East)
                dcur_1()
                dae_2(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z2 > z1:
                    rev = R_5
        if c57 == c1:
            if z57 < z1:
                push(South)
                dcur_1()
                dae_57(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z57 > z1:
                    rev = R_6
        if c0 == c1:
            if z0 < z1:
                push(West)
                dcur_1()
                dae_0(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_1:
            r = bf_1()
            if r:
                return exec_bf(1, r)
        nxt = sh2_1()
        if nxt:
            return nxt
        nxt = r1bf_1()
        if nxt:
            return nxt
        if True in {r4, r6, r11, r15, r16, r18, r25, r41, r48, r50, r59, r63}:
            return sh3_scan(1)
        return 0

def db_2():
    global r2
    global q
    global idle
    while True:
        rev = None
        if c10 == c2:
            if z10 < z2:
                push(North)
                dcur_2()
                dae_10(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z10 > z2:
                    rev = R_8
        if c3 == c2:
            if z3 < z2:
                push(East)
                dcur_2()
                dae_3(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z3 > z2:
                    rev = R_9
        if c58 == c2:
            if z58 < z2:
                push(South)
                dcur_2()
                dae_58(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z58 > z2:
                    rev = R_10
        if c1 == c2:
            if z1 < z2:
                push(West)
                dcur_2()
                dae_1(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_2:
            r = bf_2()
            if r:
                return exec_bf(2, r)
        nxt = sh2_2()
        if nxt:
            return nxt
        nxt = r1bf_2()
        if nxt:
            return nxt
        if True in {r5, r7, r8, r12, r17, r19, r26, r42, r49, r51, r56, r60}:
            return sh3_scan(2)
        return 0

def db_3():
    global r3
    global q
    global idle
    while True:
        rev = None
        if c11 == c3:
            if z11 < z3:
                push(North)
                dcur_3()
                dae_11(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z11 > z3:
                    rev = R_12
        if c4 == c3:
            if z4 < z3:
                push(East)
                dcur_3()
                dae_4(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z4 > z3:
                    rev = R_13
        if c59 == c3:
            if z59 < z3:
                push(South)
                dcur_3()
                dae_59(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z59 > z3:
                    rev = R_14
        if c2 == c3:
            if z2 < z3:
                push(West)
                dcur_3()
                dae_2(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_3:
            r = bf_3()
            if r:
                return exec_bf(3, r)
        nxt = sh2_3()
        if nxt:
            return nxt
        nxt = r1bf_3()
        if nxt:
            return nxt
        if True in {r6, r9, r13, r18, r20, r27, r43, r50, r52, r57, r61}:
            return sh3_scan(3)
        return 0

def db_4():
    global r4
    global q
    global idle
    while True:
        rev = None
        if c12 == c4:
            if z12 < z4:
                push(North)
                dcur_4()
                dae_12(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z12 > z4:
                    rev = R_16
        if c5 == c4:
            if z5 < z4:
                push(East)
                dcur_4()
                dae_5(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z5 > z4:
                    rev = R_17
        if c60 == c4:
            if z60 < z4:
                push(South)
                dcur_4()
                dae_60(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z60 > z4:
                    rev = R_18
        if c3 == c4:
            if z3 < z4:
                push(West)
                dcur_4()
                dae_3(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_4:
            r = bf_4()
            if r:
                return exec_bf(4, r)
        nxt = sh2_4()
        if nxt:
            return nxt
        nxt = r1bf_4()
        if nxt:
            return nxt
        if True in {r1, r7, r10, r14, r19, r21, r28, r44, r51, r53, r58, r62}:
            return sh3_scan(4)
        return 0

def db_5():
    global r5
    global q
    global idle
    while True:
        rev = None
        if c13 == c5:
            if z13 < z5:
                push(North)
                dcur_5()
                dae_13(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z13 > z5:
                    rev = R_20
        if c6 == c5:
            if z6 < z5:
                push(East)
                dcur_5()
                dae_6(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z6 > z5:
                    rev = R_21
        if c61 == c5:
            if z61 < z5:
                push(South)
                dcur_5()
                dae_61(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z61 > z5:
                    rev = R_22
        if c4 == c5:
            if z4 < z5:
                push(West)
                dcur_5()
                dae_4(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_5:
            r = bf_5()
            if r:
                return exec_bf(5, r)
        nxt = sh2_5()
        if nxt:
            return nxt
        nxt = r1bf_5()
        if nxt:
            return nxt
        if True in {r2, r11, r15, r20, r22, r29, r45, r52, r54, r59, r63}:
            return sh3_scan(5)
        return 0

def db_6():
    global r6
    global q
    global idle
    while True:
        rev = None
        if c14 == c6:
            if z14 < z6:
                push(North)
                dcur_6()
                dae_14(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z14 > z6:
                    rev = R_24
        if c7 == c6:
            if z7 < z6:
                push(East)
                dcur_6()
                dae_7(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z7 > z6:
                    rev = R_25
        if c62 == c6:
            if z62 < z6:
                push(South)
                dcur_6()
                dae_62(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z62 > z6:
                    rev = R_26
        if c5 == c6:
            if z5 < z6:
                push(West)
                dcur_6()
                dae_5(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_6:
            r = bf_6()
            if r:
                return exec_bf(6, r)
        nxt = sh2_6()
        if nxt:
            return nxt
        nxt = r1bf_6()
        if nxt:
            return nxt
        if True in {r1, r3, r8, r12, r21, r23, r30, r46, r53, r55, r56, r60}:
            return sh3_scan(6)
        return 0

def db_7():
    global r7
    global q
    global idle
    while True:
        rev = None
        if c15 == c7:
            if z15 < z7:
                push(North)
                dcur_7()
                dae_15(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z15 > z7:
                    rev = R_28
        if c0 == c7:
            if z0 < z7:
                push(East)
                dcur_7()
                dae_0(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z0 > z7:
                    rev = R_29
        if c63 == c7:
            if z63 < z7:
                push(South)
                dcur_7()
                dae_63(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z63 > z7:
                    rev = R_30
        if c6 == c7:
            if z6 < z7:
                push(West)
                dcur_7()
                dae_6(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_7:
            r = bf_7()
            if r:
                return exec_bf(7, r)
        nxt = sh2_7()
        if nxt:
            return nxt
        nxt = r1bf_7()
        if nxt:
            return nxt
        if True in {r2, r4, r9, r13, r16, r22, r31, r47, r48, r54, r57, r61}:
            return sh3_scan(7)
        return 0

def db_8():
    global r8
    global q
    global idle
    while True:
        rev = None
        if c16 == c8:
            if z16 < z8:
                push(North)
                dcur_8()
                dae_16(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z16 > z8:
                    rev = R_32
        if c9 == c8:
            if z9 < z8:
                push(East)
                dcur_8()
                dae_9(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z9 > z8:
                    rev = R_33
        if c0 == c8:
            if z0 < z8:
                push(South)
                dcur_8()
                dae_0(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z0 > z8:
                    rev = R_34
        if c15 == c8:
            if z15 < z8:
                push(West)
                dcur_8()
                dae_15(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_8:
            r = bf_8()
            if r:
                return exec_bf(8, r)
        nxt = sh2_8()
        if nxt:
            return nxt
        nxt = r1bf_8()
        if nxt:
            return nxt
        if True in {r2, r6, r11, r13, r18, r22, r25, r31, r32, r48, r57, r63}:
            return sh3_scan(8)
        return 0

def db_9():
    global r9
    global q
    global idle
    while True:
        rev = None
        if c17 == c9:
            if z17 < z9:
                push(North)
                dcur_9()
                dae_17(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z17 > z9:
                    rev = R_36
        if c10 == c9:
            if z10 < z9:
                push(East)
                dcur_9()
                dae_10(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z10 > z9:
                    rev = R_37
        if c1 == c9:
            if z1 < z9:
                push(South)
                dcur_9()
                dae_1(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z1 > z9:
                    rev = R_38
        if c8 == c9:
            if z8 < z9:
                push(West)
                dcur_9()
                dae_8(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_9:
            r = bf_9()
            if r:
                return exec_bf(9, r)
        nxt = sh2_9()
        if nxt:
            return nxt
        nxt = r1bf_9()
        if nxt:
            return nxt
        if True in {r3, r7, r12, r14, r19, r23, r24, r26, r33, r49, r56, r58}:
            return sh3_scan(9)
        return 0

def db_10():
    global r10
    global q
    global idle
    while True:
        rev = None
        if c18 == c10:
            if z18 < z10:
                push(North)
                dcur_10()
                dae_18(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z18 > z10:
                    rev = R_40
        if c11 == c10:
            if z11 < z10:
                push(East)
                dcur_10()
                dae_11(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z11 > z10:
                    rev = R_41
        if c2 == c10:
            if z2 < z10:
                push(South)
                dcur_10()
                dae_2(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z2 > z10:
                    rev = R_42
        if c9 == c10:
            if z9 < z10:
                push(West)
                dcur_10()
                dae_9(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_10:
            r = bf_10()
            if r:
                return exec_bf(10, r)
        nxt = sh2_10()
        if nxt:
            return nxt
        nxt = r1bf_10()
        if nxt:
            return nxt
        if True in {r4, r13, r15, r16, r20, r25, r27, r34, r50, r57, r59}:
            return sh3_scan(10)
        return 0

def db_11():
    global r11
    global q
    global idle
    while True:
        rev = None
        if c19 == c11:
            if z19 < z11:
                push(North)
                dcur_11()
                dae_19(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z19 > z11:
                    rev = R_44
        if c12 == c11:
            if z12 < z11:
                push(East)
                dcur_11()
                dae_12(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z12 > z11:
                    rev = R_45
        if c3 == c11:
            if z3 < z11:
                push(South)
                dcur_11()
                dae_3(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z3 > z11:
                    rev = R_46
        if c10 == c11:
            if z10 < z11:
                push(West)
                dcur_11()
                dae_10(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_11:
            r = bf_11()
            if r:
                return exec_bf(11, r)
        nxt = sh2_11()
        if nxt:
            return nxt
        nxt = r1bf_11()
        if nxt:
            return nxt
        if True in {r1, r5, r8, r14, r17, r21, r26, r28, r35, r51, r58, r60}:
            return sh3_scan(11)
        return 0

def db_12():
    global r12
    global q
    global idle
    while True:
        rev = None
        if c20 == c12:
            if z20 < z12:
                push(North)
                dcur_12()
                dae_20(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z20 > z12:
                    rev = R_48
        if c13 == c12:
            if z13 < z12:
                push(East)
                dcur_12()
                dae_13(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z13 > z12:
                    rev = R_49
        if c4 == c12:
            if z4 < z12:
                push(South)
                dcur_12()
                dae_4(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z4 > z12:
                    rev = R_50
        if c11 == c12:
            if z11 < z12:
                push(West)
                dcur_12()
                dae_11(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_12:
            r = bf_12()
            if r:
                return exec_bf(12, r)
        nxt = sh2_12()
        if nxt:
            return nxt
        nxt = r1bf_12()
        if nxt:
            return nxt
        if True in {r2, r6, r9, r15, r18, r22, r27, r29, r36, r52, r59, r61}:
            return sh3_scan(12)
        return 0

def db_13():
    global r13
    global q
    global idle
    while True:
        rev = None
        if c21 == c13:
            if z21 < z13:
                push(North)
                dcur_13()
                dae_21(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z21 > z13:
                    rev = R_52
        if c14 == c13:
            if z14 < z13:
                push(East)
                dcur_13()
                dae_14(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z14 > z13:
                    rev = R_53
        if c5 == c13:
            if z5 < z13:
                push(South)
                dcur_13()
                dae_5(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z5 > z13:
                    rev = R_54
        if c12 == c13:
            if z12 < z13:
                push(West)
                dcur_13()
                dae_12(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_13:
            r = bf_13()
            if r:
                return exec_bf(13, r)
        nxt = sh2_13()
        if nxt:
            return nxt
        nxt = r1bf_13()
        if nxt:
            return nxt
        if True in {r3, r7, r8, r10, r19, r23, r28, r30, r37, r53, r60, r62}:
            return sh3_scan(13)
        return 0

def db_14():
    global r14
    global q
    global idle
    while True:
        rev = None
        if c22 == c14:
            if z22 < z14:
                push(North)
                dcur_14()
                dae_22(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z22 > z14:
                    rev = R_56
        if c15 == c14:
            if z15 < z14:
                push(East)
                dcur_14()
                dae_15(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z15 > z14:
                    rev = R_57
        if c6 == c14:
            if z6 < z14:
                push(South)
                dcur_14()
                dae_6(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z6 > z14:
                    rev = R_58
        if c13 == c14:
            if z13 < z14:
                push(West)
                dcur_14()
                dae_13(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_14:
            r = bf_14()
            if r:
                return exec_bf(14, r)
        nxt = sh2_14()
        if nxt:
            return nxt
        nxt = r1bf_14()
        if nxt:
            return nxt
        if True in {r4, r9, r11, r16, r20, r29, r31, r38, r54, r61, r63}:
            return sh3_scan(14)
        return 0

def db_15():
    global r15
    global q
    global idle
    while True:
        rev = None
        if c23 == c15:
            if z23 < z15:
                push(North)
                dcur_15()
                dae_23(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z23 > z15:
                    rev = R_60
        if c8 == c15:
            if z8 < z15:
                push(East)
                dcur_15()
                dae_8(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z8 > z15:
                    rev = R_61
        if c7 == c15:
            if z7 < z15:
                push(South)
                dcur_15()
                dae_7(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z7 > z15:
                    rev = R_62
        if c14 == c15:
            if z14 < z15:
                push(West)
                dcur_15()
                dae_14(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_15:
            r = bf_15()
            if r:
                return exec_bf(15, r)
        nxt = sh2_15()
        if nxt:
            return nxt
        nxt = r1bf_15()
        if nxt:
            return nxt
        if True in {r1, r5, r10, r12, r17, r21, r24, r30, r39, r55, r56, r62}:
            return sh3_scan(15)
        return 0

def db_16():
    global r16
    global q
    global idle
    while True:
        rev = None
        if c24 == c16:
            if z24 < z16:
                push(North)
                dcur_16()
                dae_24(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z24 > z16:
                    rev = R_64
        if c17 == c16:
            if z17 < z16:
                push(East)
                dcur_16()
                dae_17(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z17 > z16:
                    rev = R_65
        if c8 == c16:
            if z8 < z16:
                push(South)
                dcur_16()
                dae_8(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z8 > z16:
                    rev = R_66
        if c23 == c16:
            if z23 < z16:
                push(West)
                dcur_16()
                dae_23(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_16:
            r = bf_16()
            if r:
                return exec_bf(16, r)
        nxt = sh2_16()
        if nxt:
            return nxt
        nxt = r1bf_16()
        if nxt:
            return nxt
        if True in {r1, r7, r10, r14, r19, r21, r26, r30, r33, r39, r40, r56}:
            return sh3_scan(16)
        return 0

def db_17():
    global r17
    global q
    global idle
    while True:
        rev = None
        if c25 == c17:
            if z25 < z17:
                push(North)
                dcur_17()
                dae_25(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z25 > z17:
                    rev = R_68
        if c18 == c17:
            if z18 < z17:
                push(East)
                dcur_17()
                dae_18(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z18 > z17:
                    rev = R_69
        if c9 == c17:
            if z9 < z17:
                push(South)
                dcur_17()
                dae_9(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z9 > z17:
                    rev = R_70
        if c16 == c17:
            if z16 < z17:
                push(West)
                dcur_17()
                dae_16(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_17:
            r = bf_17()
            if r:
                return exec_bf(17, r)
        nxt = sh2_17()
        if nxt:
            return nxt
        nxt = r1bf_17()
        if nxt:
            return nxt
        if True in {r2, r11, r15, r20, r22, r27, r31, r32, r34, r41, r57}:
            return sh3_scan(17)
        return 0

def db_18():
    global r18
    global q
    global idle
    while True:
        rev = None
        if c26 == c18:
            if z26 < z18:
                push(North)
                dcur_18()
                dae_26(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z26 > z18:
                    rev = R_72
        if c19 == c18:
            if z19 < z18:
                push(East)
                dcur_18()
                dae_19(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z19 > z18:
                    rev = R_73
        if c10 == c18:
            if z10 < z18:
                push(South)
                dcur_18()
                dae_10(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z10 > z18:
                    rev = R_74
        if c17 == c18:
            if z17 < z18:
                push(West)
                dcur_18()
                dae_17(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_18:
            r = bf_18()
            if r:
                return exec_bf(18, r)
        nxt = sh2_18()
        if nxt:
            return nxt
        nxt = r1bf_18()
        if nxt:
            return nxt
        if True in {r1, r3, r8, r12, r21, r23, r24, r28, r33, r35, r42, r58}:
            return sh3_scan(18)
        return 0

def db_19():
    global r19
    global q
    global idle
    while True:
        rev = None
        if c27 == c19:
            if z27 < z19:
                push(North)
                dcur_19()
                dae_27(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z27 > z19:
                    rev = R_76
        if c20 == c19:
            if z20 < z19:
                push(East)
                dcur_19()
                dae_20(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z20 > z19:
                    rev = R_77
        if c11 == c19:
            if z11 < z19:
                push(South)
                dcur_19()
                dae_11(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z11 > z19:
                    rev = R_78
        if c18 == c19:
            if z18 < z19:
                push(West)
                dcur_19()
                dae_18(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_19:
            r = bf_19()
            if r:
                return exec_bf(19, r)
        nxt = sh2_19()
        if nxt:
            return nxt
        nxt = r1bf_19()
        if nxt:
            return nxt
        if True in {r2, r4, r9, r13, r16, r22, r25, r29, r34, r36, r43, r59}:
            return sh3_scan(19)
        return 0

def db_20():
    global r20
    global q
    global idle
    while True:
        rev = None
        if c28 == c20:
            if z28 < z20:
                push(North)
                dcur_20()
                dae_28(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z28 > z20:
                    rev = R_80
        if c21 == c20:
            if z21 < z20:
                push(East)
                dcur_20()
                dae_21(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z21 > z20:
                    rev = R_81
        if c12 == c20:
            if z12 < z20:
                push(South)
                dcur_20()
                dae_12(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z12 > z20:
                    rev = R_82
        if c19 == c20:
            if z19 < z20:
                push(West)
                dcur_20()
                dae_19(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_20:
            r = bf_20()
            if r:
                return exec_bf(20, r)
        nxt = sh2_20()
        if nxt:
            return nxt
        nxt = r1bf_20()
        if nxt:
            return nxt
        if True in {r3, r5, r10, r14, r17, r23, r26, r30, r35, r37, r44, r60}:
            return sh3_scan(20)
        return 0

def db_21():
    global r21
    global q
    global idle
    while True:
        rev = None
        if c29 == c21:
            if z29 < z21:
                push(North)
                dcur_21()
                dae_29(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z29 > z21:
                    rev = R_84
        if c22 == c21:
            if z22 < z21:
                push(East)
                dcur_21()
                dae_22(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z22 > z21:
                    rev = R_85
        if c13 == c21:
            if z13 < z21:
                push(South)
                dcur_21()
                dae_13(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z13 > z21:
                    rev = R_86
        if c20 == c21:
            if z20 < z21:
                push(West)
                dcur_21()
                dae_20(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_21:
            r = bf_21()
            if r:
                return exec_bf(21, r)
        nxt = sh2_21()
        if nxt:
            return nxt
        nxt = r1bf_21()
        if nxt:
            return nxt
        if True in {r4, r6, r11, r15, r16, r18, r27, r31, r36, r38, r45, r61}:
            return sh3_scan(21)
        return 0

def db_22():
    global r22
    global q
    global idle
    while True:
        rev = None
        if c30 == c22:
            if z30 < z22:
                push(North)
                dcur_22()
                dae_30(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z30 > z22:
                    rev = R_88
        if c23 == c22:
            if z23 < z22:
                push(East)
                dcur_22()
                dae_23(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z23 > z22:
                    rev = R_89
        if c14 == c22:
            if z14 < z22:
                push(South)
                dcur_22()
                dae_14(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z14 > z22:
                    rev = R_90
        if c21 == c22:
            if z21 < z22:
                push(West)
                dcur_22()
                dae_21(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_22:
            r = bf_22()
            if r:
                return exec_bf(22, r)
        nxt = sh2_22()
        if nxt:
            return nxt
        nxt = r1bf_22()
        if nxt:
            return nxt
        if True in {r5, r7, r8, r12, r17, r19, r24, r28, r37, r39, r46, r62}:
            return sh3_scan(22)
        return 0

def db_23():
    global r23
    global q
    global idle
    while True:
        rev = None
        if c31 == c23:
            if z31 < z23:
                push(North)
                dcur_23()
                dae_31(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z31 > z23:
                    rev = R_92
        if c16 == c23:
            if z16 < z23:
                push(East)
                dcur_23()
                dae_16(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z16 > z23:
                    rev = R_93
        if c15 == c23:
            if z15 < z23:
                push(South)
                dcur_23()
                dae_15(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z15 > z23:
                    rev = R_94
        if c22 == c23:
            if z22 < z23:
                push(West)
                dcur_23()
                dae_22(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_23:
            r = bf_23()
            if r:
                return exec_bf(23, r)
        nxt = sh2_23()
        if nxt:
            return nxt
        nxt = r1bf_23()
        if nxt:
            return nxt
        if True in {r6, r9, r13, r18, r20, r25, r29, r32, r38, r47, r63}:
            return sh3_scan(23)
        return 0

def db_24():
    global r24
    global q
    global idle
    while True:
        rev = None
        if c32 == c24:
            if z32 < z24:
                push(North)
                dcur_24()
                dae_32(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z32 > z24:
                    rev = R_96
        if c25 == c24:
            if z25 < z24:
                push(East)
                dcur_24()
                dae_25(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z25 > z24:
                    rev = R_97
        if c16 == c24:
            if z16 < z24:
                push(South)
                dcur_24()
                dae_16(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z16 > z24:
                    rev = R_98
        if c31 == c24:
            if z31 < z24:
                push(West)
                dcur_24()
                dae_31(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_24:
            r = bf_24()
            if r:
                return exec_bf(24, r)
        nxt = sh2_24()
        if nxt:
            return nxt
        nxt = r1bf_24()
        if nxt:
            return nxt
        if True in {r9, r15, r18, r22, r27, r29, r34, r38, r41, r47, r48}:
            return sh3_scan(24)
        return 0

def db_25():
    global r25
    global q
    global idle
    while True:
        rev = None
        if c33 == c25:
            if z33 < z25:
                push(North)
                dcur_25()
                dae_33(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z33 > z25:
                    rev = R_100
        if c26 == c25:
            if z26 < z25:
                push(East)
                dcur_25()
                dae_26(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z26 > z25:
                    rev = R_101
        if c17 == c25:
            if z17 < z25:
                push(South)
                dcur_25()
                dae_17(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z17 > z25:
                    rev = R_102
        if c24 == c25:
            if z24 < z25:
                push(West)
                dcur_25()
                dae_24(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_25:
            r = bf_25()
            if r:
                return exec_bf(25, r)
        nxt = sh2_25()
        if nxt:
            return nxt
        nxt = r1bf_25()
        if nxt:
            return nxt
        if True in {r1, r8, r10, r19, r23, r28, r30, r35, r39, r40, r42, r49}:
            return sh3_scan(25)
        return 0

def db_26():
    global r26
    global q
    global idle
    while True:
        rev = None
        if c34 == c26:
            if z34 < z26:
                push(North)
                dcur_26()
                dae_34(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z34 > z26:
                    rev = R_104
        if c27 == c26:
            if z27 < z26:
                push(East)
                dcur_26()
                dae_27(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z27 > z26:
                    rev = R_105
        if c18 == c26:
            if z18 < z26:
                push(South)
                dcur_26()
                dae_18(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z18 > z26:
                    rev = R_106
        if c25 == c26:
            if z25 < z26:
                push(West)
                dcur_26()
                dae_25(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_26:
            r = bf_26()
            if r:
                return exec_bf(26, r)
        nxt = sh2_26()
        if nxt:
            return nxt
        nxt = r1bf_26()
        if nxt:
            return nxt
        if True in {r2, r9, r11, r16, r20, r29, r31, r32, r36, r41, r43, r50}:
            return sh3_scan(26)
        return 0

def db_27():
    global r27
    global q
    global idle
    while True:
        rev = None
        if c35 == c27:
            if z35 < z27:
                push(North)
                dcur_27()
                dae_35(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z35 > z27:
                    rev = R_108
        if c28 == c27:
            if z28 < z27:
                push(East)
                dcur_27()
                dae_28(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z28 > z27:
                    rev = R_109
        if c19 == c27:
            if z19 < z27:
                push(South)
                dcur_27()
                dae_19(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z19 > z27:
                    rev = R_110
        if c26 == c27:
            if z26 < z27:
                push(West)
                dcur_27()
                dae_26(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_27:
            r = bf_27()
            if r:
                return exec_bf(27, r)
        nxt = sh2_27()
        if nxt:
            return nxt
        nxt = r1bf_27()
        if nxt:
            return nxt
        if True in {r3, r10, r12, r17, r21, r24, r30, r33, r37, r42, r44, r51}:
            return sh3_scan(27)
        return 0

def db_28():
    global r28
    global q
    global idle
    while True:
        rev = None
        if c36 == c28:
            if z36 < z28:
                push(North)
                dcur_28()
                dae_36(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z36 > z28:
                    rev = R_112
        if c29 == c28:
            if z29 < z28:
                push(East)
                dcur_28()
                dae_29(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z29 > z28:
                    rev = R_113
        if c20 == c28:
            if z20 < z28:
                push(South)
                dcur_28()
                dae_20(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z20 > z28:
                    rev = R_114
        if c27 == c28:
            if z27 < z28:
                push(West)
                dcur_28()
                dae_27(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_28:
            r = bf_28()
            if r:
                return exec_bf(28, r)
        nxt = sh2_28()
        if nxt:
            return nxt
        nxt = r1bf_28()
        if nxt:
            return nxt
        if True in {r4, r11, r13, r18, r22, r25, r31, r34, r38, r43, r45, r52}:
            return sh3_scan(28)
        return 0

def db_29():
    global r29
    global q
    global idle
    while True:
        rev = None
        if c37 == c29:
            if z37 < z29:
                push(North)
                dcur_29()
                dae_37(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z37 > z29:
                    rev = R_116
        if c30 == c29:
            if z30 < z29:
                push(East)
                dcur_29()
                dae_30(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z30 > z29:
                    rev = R_117
        if c21 == c29:
            if z21 < z29:
                push(South)
                dcur_29()
                dae_21(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z21 > z29:
                    rev = R_118
        if c28 == c29:
            if z28 < z29:
                push(West)
                dcur_29()
                dae_28(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_29:
            r = bf_29()
            if r:
                return exec_bf(29, r)
        nxt = sh2_29()
        if nxt:
            return nxt
        nxt = r1bf_29()
        if nxt:
            return nxt
        if True in {r5, r12, r14, r19, r23, r24, r26, r35, r39, r44, r46, r53}:
            return sh3_scan(29)
        return 0

def db_30():
    global r30
    global q
    global idle
    while True:
        rev = None
        if c38 == c30:
            if z38 < z30:
                push(North)
                dcur_30()
                dae_38(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z38 > z30:
                    rev = R_120
        if c31 == c30:
            if z31 < z30:
                push(East)
                dcur_30()
                dae_31(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z31 > z30:
                    rev = R_121
        if c22 == c30:
            if z22 < z30:
                push(South)
                dcur_30()
                dae_22(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z22 > z30:
                    rev = R_122
        if c29 == c30:
            if z29 < z30:
                push(West)
                dcur_30()
                dae_29(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_30:
            r = bf_30()
            if r:
                return exec_bf(30, r)
        nxt = sh2_30()
        if nxt:
            return nxt
        nxt = r1bf_30()
        if nxt:
            return nxt
        if True in {r6, r13, r15, r16, r20, r25, r27, r32, r36, r45, r47, r54}:
            return sh3_scan(30)
        return 0

def db_31():
    global r31
    global q
    global idle
    while True:
        rev = None
        if c39 == c31:
            if z39 < z31:
                push(North)
                dcur_31()
                dae_39(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z39 > z31:
                    rev = R_124
        if c24 == c31:
            if z24 < z31:
                push(East)
                dcur_31()
                dae_24(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z24 > z31:
                    rev = R_125
        if c23 == c31:
            if z23 < z31:
                push(South)
                dcur_31()
                dae_23(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z23 > z31:
                    rev = R_126
        if c30 == c31:
            if z30 < z31:
                push(West)
                dcur_31()
                dae_30(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_31:
            r = bf_31()
            if r:
                return exec_bf(31, r)
        nxt = sh2_31()
        if nxt:
            return nxt
        nxt = r1bf_31()
        if nxt:
            return nxt
        if True in {r7, r8, r14, r17, r21, r26, r28, r33, r37, r40, r46, r55}:
            return sh3_scan(31)
        return 0

def db_32():
    global r32
    global q
    global idle
    while True:
        rev = None
        if c40 == c32:
            if z40 < z32:
                push(North)
                dcur_32()
                dae_40(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z40 > z32:
                    rev = R_128
        if c33 == c32:
            if z33 < z32:
                push(East)
                dcur_32()
                dae_33(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z33 > z32:
                    rev = R_129
        if c24 == c32:
            if z24 < z32:
                push(South)
                dcur_32()
                dae_24(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z24 > z32:
                    rev = R_130
        if c39 == c32:
            if z39 < z32:
                push(West)
                dcur_32()
                dae_39(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_32:
            r = bf_32()
            if r:
                return exec_bf(32, r)
        nxt = sh2_32()
        if nxt:
            return nxt
        nxt = r1bf_32()
        if nxt:
            return nxt
        if True in {r8, r17, r23, r26, r30, r35, r37, r42, r46, r49, r55, r56}:
            return sh3_scan(32)
        return 0

def db_33():
    global r33
    global q
    global idle
    while True:
        rev = None
        if c41 == c33:
            if z41 < z33:
                push(North)
                dcur_33()
                dae_41(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z41 > z33:
                    rev = R_132
        if c34 == c33:
            if z34 < z33:
                push(East)
                dcur_33()
                dae_34(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z34 > z33:
                    rev = R_133
        if c25 == c33:
            if z25 < z33:
                push(South)
                dcur_33()
                dae_25(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z25 > z33:
                    rev = R_134
        if c32 == c33:
            if z32 < z33:
                push(West)
                dcur_33()
                dae_32(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_33:
            r = bf_33()
            if r:
                return exec_bf(33, r)
        nxt = sh2_33()
        if nxt:
            return nxt
        nxt = r1bf_33()
        if nxt:
            return nxt
        if True in {r9, r16, r18, r27, r31, r36, r38, r43, r47, r48, r50, r57}:
            return sh3_scan(33)
        return 0

def db_34():
    global r34
    global q
    global idle
    while True:
        rev = None
        if c42 == c34:
            if z42 < z34:
                push(North)
                dcur_34()
                dae_42(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z42 > z34:
                    rev = R_136
        if c35 == c34:
            if z35 < z34:
                push(East)
                dcur_34()
                dae_35(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z35 > z34:
                    rev = R_137
        if c26 == c34:
            if z26 < z34:
                push(South)
                dcur_34()
                dae_26(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z26 > z34:
                    rev = R_138
        if c33 == c34:
            if z33 < z34:
                push(West)
                dcur_34()
                dae_33(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_34:
            r = bf_34()
            if r:
                return exec_bf(34, r)
        nxt = sh2_34()
        if nxt:
            return nxt
        nxt = r1bf_34()
        if nxt:
            return nxt
        if True in {r10, r17, r19, r24, r28, r37, r39, r40, r44, r49, r51, r58}:
            return sh3_scan(34)
        return 0

def db_35():
    global r35
    global q
    global idle
    while True:
        rev = None
        if c43 == c35:
            if z43 < z35:
                push(North)
                dcur_35()
                dae_43(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z43 > z35:
                    rev = R_140
        if c36 == c35:
            if z36 < z35:
                push(East)
                dcur_35()
                dae_36(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z36 > z35:
                    rev = R_141
        if c27 == c35:
            if z27 < z35:
                push(South)
                dcur_35()
                dae_27(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z27 > z35:
                    rev = R_142
        if c34 == c35:
            if z34 < z35:
                push(West)
                dcur_35()
                dae_34(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_35:
            r = bf_35()
            if r:
                return exec_bf(35, r)
        nxt = sh2_35()
        if nxt:
            return nxt
        nxt = r1bf_35()
        if nxt:
            return nxt
        if True in {r11, r18, r20, r25, r29, r32, r38, r41, r45, r50, r52, r59}:
            return sh3_scan(35)
        return 0

def db_36():
    global r36
    global q
    global idle
    while True:
        rev = None
        if c44 == c36:
            if z44 < z36:
                push(North)
                dcur_36()
                dae_44(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z44 > z36:
                    rev = R_144
        if c37 == c36:
            if z37 < z36:
                push(East)
                dcur_36()
                dae_37(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z37 > z36:
                    rev = R_145
        if c28 == c36:
            if z28 < z36:
                push(South)
                dcur_36()
                dae_28(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z28 > z36:
                    rev = R_146
        if c35 == c36:
            if z35 < z36:
                push(West)
                dcur_36()
                dae_35(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_36:
            r = bf_36()
            if r:
                return exec_bf(36, r)
        nxt = sh2_36()
        if nxt:
            return nxt
        nxt = r1bf_36()
        if nxt:
            return nxt
        if True in {r12, r19, r21, r26, r30, r33, r39, r42, r46, r51, r53, r60}:
            return sh3_scan(36)
        return 0

def db_37():
    global r37
    global q
    global idle
    while True:
        rev = None
        if c45 == c37:
            if z45 < z37:
                push(North)
                dcur_37()
                dae_45(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z45 > z37:
                    rev = R_148
        if c38 == c37:
            if z38 < z37:
                push(East)
                dcur_37()
                dae_38(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z38 > z37:
                    rev = R_149
        if c29 == c37:
            if z29 < z37:
                push(South)
                dcur_37()
                dae_29(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z29 > z37:
                    rev = R_150
        if c36 == c37:
            if z36 < z37:
                push(West)
                dcur_37()
                dae_36(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_37:
            r = bf_37()
            if r:
                return exec_bf(37, r)
        nxt = sh2_37()
        if nxt:
            return nxt
        nxt = r1bf_37()
        if nxt:
            return nxt
        if True in {r13, r20, r22, r27, r31, r32, r34, r43, r47, r52, r54, r61}:
            return sh3_scan(37)
        return 0

def db_38():
    global r38
    global q
    global idle
    while True:
        rev = None
        if c46 == c38:
            if z46 < z38:
                push(North)
                dcur_38()
                dae_46(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z46 > z38:
                    rev = R_152
        if c39 == c38:
            if z39 < z38:
                push(East)
                dcur_38()
                dae_39(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z39 > z38:
                    rev = R_153
        if c30 == c38:
            if z30 < z38:
                push(South)
                dcur_38()
                dae_30(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z30 > z38:
                    rev = R_154
        if c37 == c38:
            if z37 < z38:
                push(West)
                dcur_38()
                dae_37(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_38:
            r = bf_38()
            if r:
                return exec_bf(38, r)
        nxt = sh2_38()
        if nxt:
            return nxt
        nxt = r1bf_38()
        if nxt:
            return nxt
        if True in {r14, r21, r23, r24, r28, r33, r35, r40, r44, r53, r55, r62}:
            return sh3_scan(38)
        return 0

def db_39():
    global r39
    global q
    global idle
    while True:
        rev = None
        if c47 == c39:
            if z47 < z39:
                push(North)
                dcur_39()
                dae_47(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z47 > z39:
                    rev = R_156
        if c32 == c39:
            if z32 < z39:
                push(East)
                dcur_39()
                dae_32(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z32 > z39:
                    rev = R_157
        if c31 == c39:
            if z31 < z39:
                push(South)
                dcur_39()
                dae_31(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z31 > z39:
                    rev = R_158
        if c38 == c39:
            if z38 < z39:
                push(West)
                dcur_39()
                dae_38(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_39:
            r = bf_39()
            if r:
                return exec_bf(39, r)
        nxt = sh2_39()
        if nxt:
            return nxt
        nxt = r1bf_39()
        if nxt:
            return nxt
        if True in {r15, r16, r22, r25, r29, r34, r36, r41, r45, r48, r54, r63}:
            return sh3_scan(39)
        return 0

def db_40():
    global r40
    global q
    global idle
    while True:
        rev = None
        if c48 == c40:
            if z48 < z40:
                push(North)
                dcur_40()
                dae_48(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z48 > z40:
                    rev = R_160
        if c41 == c40:
            if z41 < z40:
                push(East)
                dcur_40()
                dae_41(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z41 > z40:
                    rev = R_161
        if c32 == c40:
            if z32 < z40:
                push(South)
                dcur_40()
                dae_32(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z32 > z40:
                    rev = R_162
        if c47 == c40:
            if z47 < z40:
                push(West)
                dcur_40()
                dae_47(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_40:
            r = bf_40()
            if r:
                return exec_bf(40, r)
        nxt = sh2_40()
        if nxt:
            return nxt
        nxt = r1bf_40()
        if nxt:
            return nxt
        if True in {r16, r25, r31, r34, r38, r43, r45, r50, r54, r57, r63}:
            return sh3_scan(40)
        return 0

def db_41():
    global r41
    global q
    global idle
    while True:
        rev = None
        if c49 == c41:
            if z49 < z41:
                push(North)
                dcur_41()
                dae_49(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z49 > z41:
                    rev = R_164
        if c42 == c41:
            if z42 < z41:
                push(East)
                dcur_41()
                dae_42(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z42 > z41:
                    rev = R_165
        if c33 == c41:
            if z33 < z41:
                push(South)
                dcur_41()
                dae_33(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z33 > z41:
                    rev = R_166
        if c40 == c41:
            if z40 < z41:
                push(West)
                dcur_41()
                dae_40(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_41:
            r = bf_41()
            if r:
                return exec_bf(41, r)
        nxt = sh2_41()
        if nxt:
            return nxt
        nxt = r1bf_41()
        if nxt:
            return nxt
        if True in {r1, r17, r24, r26, r35, r39, r44, r46, r51, r55, r56, r58}:
            return sh3_scan(41)
        return 0

def db_42():
    global r42
    global q
    global idle
    while True:
        rev = None
        if c50 == c42:
            if z50 < z42:
                push(North)
                dcur_42()
                dae_50(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z50 > z42:
                    rev = R_168
        if c43 == c42:
            if z43 < z42:
                push(East)
                dcur_42()
                dae_43(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z43 > z42:
                    rev = R_169
        if c34 == c42:
            if z34 < z42:
                push(South)
                dcur_42()
                dae_34(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z34 > z42:
                    rev = R_170
        if c41 == c42:
            if z41 < z42:
                push(West)
                dcur_42()
                dae_41(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_42:
            r = bf_42()
            if r:
                return exec_bf(42, r)
        nxt = sh2_42()
        if nxt:
            return nxt
        nxt = r1bf_42()
        if nxt:
            return nxt
        if True in {r2, r18, r25, r27, r32, r36, r45, r47, r48, r52, r57, r59}:
            return sh3_scan(42)
        return 0

def db_43():
    global r43
    global q
    global idle
    while True:
        rev = None
        if c51 == c43:
            if z51 < z43:
                push(North)
                dcur_43()
                dae_51(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z51 > z43:
                    rev = R_172
        if c44 == c43:
            if z44 < z43:
                push(East)
                dcur_43()
                dae_44(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z44 > z43:
                    rev = R_173
        if c35 == c43:
            if z35 < z43:
                push(South)
                dcur_43()
                dae_35(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z35 > z43:
                    rev = R_174
        if c42 == c43:
            if z42 < z43:
                push(West)
                dcur_43()
                dae_42(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_43:
            r = bf_43()
            if r:
                return exec_bf(43, r)
        nxt = sh2_43()
        if nxt:
            return nxt
        nxt = r1bf_43()
        if nxt:
            return nxt
        if True in {r3, r19, r26, r28, r33, r37, r40, r46, r49, r53, r58, r60}:
            return sh3_scan(43)
        return 0

def db_44():
    global r44
    global q
    global idle
    while True:
        rev = None
        if c52 == c44:
            if z52 < z44:
                push(North)
                dcur_44()
                dae_52(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z52 > z44:
                    rev = R_176
        if c45 == c44:
            if z45 < z44:
                push(East)
                dcur_44()
                dae_45(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z45 > z44:
                    rev = R_177
        if c36 == c44:
            if z36 < z44:
                push(South)
                dcur_44()
                dae_36(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z36 > z44:
                    rev = R_178
        if c43 == c44:
            if z43 < z44:
                push(West)
                dcur_44()
                dae_43(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_44:
            r = bf_44()
            if r:
                return exec_bf(44, r)
        nxt = sh2_44()
        if nxt:
            return nxt
        nxt = r1bf_44()
        if nxt:
            return nxt
        if True in {r4, r20, r27, r29, r34, r38, r41, r47, r50, r54, r59, r61}:
            return sh3_scan(44)
        return 0

def db_45():
    global r45
    global q
    global idle
    while True:
        rev = None
        if c53 == c45:
            if z53 < z45:
                push(North)
                dcur_45()
                dae_53(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z53 > z45:
                    rev = R_180
        if c46 == c45:
            if z46 < z45:
                push(East)
                dcur_45()
                dae_46(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z46 > z45:
                    rev = R_181
        if c37 == c45:
            if z37 < z45:
                push(South)
                dcur_45()
                dae_37(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z37 > z45:
                    rev = R_182
        if c44 == c45:
            if z44 < z45:
                push(West)
                dcur_45()
                dae_44(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_45:
            r = bf_45()
            if r:
                return exec_bf(45, r)
        nxt = sh2_45()
        if nxt:
            return nxt
        nxt = r1bf_45()
        if nxt:
            return nxt
        if True in {r5, r21, r28, r30, r35, r39, r40, r42, r51, r55, r60, r62}:
            return sh3_scan(45)
        return 0

def db_46():
    global r46
    global q
    global idle
    while True:
        rev = None
        if c54 == c46:
            if z54 < z46:
                push(North)
                dcur_46()
                dae_54(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z54 > z46:
                    rev = R_184
        if c47 == c46:
            if z47 < z46:
                push(East)
                dcur_46()
                dae_47(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z47 > z46:
                    rev = R_185
        if c38 == c46:
            if z38 < z46:
                push(South)
                dcur_46()
                dae_38(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z38 > z46:
                    rev = R_186
        if c45 == c46:
            if z45 < z46:
                push(West)
                dcur_46()
                dae_45(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_46:
            r = bf_46()
            if r:
                return exec_bf(46, r)
        nxt = sh2_46()
        if nxt:
            return nxt
        nxt = r1bf_46()
        if nxt:
            return nxt
        if True in {r6, r22, r29, r31, r32, r36, r41, r43, r48, r52, r61, r63}:
            return sh3_scan(46)
        return 0

def db_47():
    global r47
    global q
    global idle
    while True:
        rev = None
        if c55 == c47:
            if z55 < z47:
                push(North)
                dcur_47()
                dae_55(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z55 > z47:
                    rev = R_188
        if c40 == c47:
            if z40 < z47:
                push(East)
                dcur_47()
                dae_40(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z40 > z47:
                    rev = R_189
        if c39 == c47:
            if z39 < z47:
                push(South)
                dcur_47()
                dae_39(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z39 > z47:
                    rev = R_190
        if c46 == c47:
            if z46 < z47:
                push(West)
                dcur_47()
                dae_46(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_47:
            r = bf_47()
            if r:
                return exec_bf(47, r)
        nxt = sh2_47()
        if nxt:
            return nxt
        nxt = r1bf_47()
        if nxt:
            return nxt
        if True in {r7, r23, r24, r30, r33, r37, r42, r44, r49, r53, r56, r62}:
            return sh3_scan(47)
        return 0

def db_48():
    global r48
    global q
    global idle
    while True:
        rev = None
        if c56 == c48:
            if z56 < z48:
                push(North)
                dcur_48()
                dae_56(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z56 > z48:
                    rev = R_192
        if c49 == c48:
            if z49 < z48:
                push(East)
                dcur_48()
                dae_49(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z49 > z48:
                    rev = R_193
        if c40 == c48:
            if z40 < z48:
                push(South)
                dcur_48()
                dae_40(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z40 > z48:
                    rev = R_194
        if c55 == c48:
            if z55 < z48:
                push(West)
                dcur_48()
                dae_55(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_48:
            r = bf_48()
            if r:
                return exec_bf(48, r)
        nxt = sh2_48()
        if nxt:
            return nxt
        nxt = r1bf_48()
        if nxt:
            return nxt
        if True in {r1, r7, r8, r24, r33, r39, r42, r46, r51, r53, r58, r62}:
            return sh3_scan(48)
        return 0

def db_49():
    global r49
    global q
    global idle
    while True:
        rev = None
        if c57 == c49:
            if z57 < z49:
                push(North)
                dcur_49()
                dae_57(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z57 > z49:
                    rev = R_196
        if c50 == c49:
            if z50 < z49:
                push(East)
                dcur_49()
                dae_50(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z50 > z49:
                    rev = R_197
        if c41 == c49:
            if z41 < z49:
                push(South)
                dcur_49()
                dae_41(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z41 > z49:
                    rev = R_198
        if c48 == c49:
            if z48 < z49:
                push(West)
                dcur_49()
                dae_48(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_49:
            r = bf_49()
            if r:
                return exec_bf(49, r)
        nxt = sh2_49()
        if nxt:
            return nxt
        nxt = r1bf_49()
        if nxt:
            return nxt
        if True in {r2, r9, r25, r32, r34, r43, r47, r52, r54, r59, r63}:
            return sh3_scan(49)
        return 0

def db_50():
    global r50
    global q
    global idle
    while True:
        rev = None
        if c58 == c50:
            if z58 < z50:
                push(North)
                dcur_50()
                dae_58(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z58 > z50:
                    rev = R_200
        if c51 == c50:
            if z51 < z50:
                push(East)
                dcur_50()
                dae_51(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z51 > z50:
                    rev = R_201
        if c42 == c50:
            if z42 < z50:
                push(South)
                dcur_50()
                dae_42(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z42 > z50:
                    rev = R_202
        if c49 == c50:
            if z49 < z50:
                push(West)
                dcur_50()
                dae_49(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_50:
            r = bf_50()
            if r:
                return exec_bf(50, r)
        nxt = sh2_50()
        if nxt:
            return nxt
        nxt = r1bf_50()
        if nxt:
            return nxt
        if True in {r1, r3, r10, r26, r33, r35, r40, r44, r53, r55, r56, r60}:
            return sh3_scan(50)
        return 0

def db_51():
    global r51
    global q
    global idle
    while True:
        rev = None
        if c59 == c51:
            if z59 < z51:
                push(North)
                dcur_51()
                dae_59(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z59 > z51:
                    rev = R_204
        if c52 == c51:
            if z52 < z51:
                push(East)
                dcur_51()
                dae_52(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z52 > z51:
                    rev = R_205
        if c43 == c51:
            if z43 < z51:
                push(South)
                dcur_51()
                dae_43(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z43 > z51:
                    rev = R_206
        if c50 == c51:
            if z50 < z51:
                push(West)
                dcur_51()
                dae_50(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_51:
            r = bf_51()
            if r:
                return exec_bf(51, r)
        nxt = sh2_51()
        if nxt:
            return nxt
        nxt = r1bf_51()
        if nxt:
            return nxt
        if True in {r2, r4, r11, r27, r34, r36, r41, r45, r48, r54, r57, r61}:
            return sh3_scan(51)
        return 0

def db_52():
    global r52
    global q
    global idle
    while True:
        rev = None
        if c60 == c52:
            if z60 < z52:
                push(North)
                dcur_52()
                dae_60(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z60 > z52:
                    rev = R_208
        if c53 == c52:
            if z53 < z52:
                push(East)
                dcur_52()
                dae_53(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z53 > z52:
                    rev = R_209
        if c44 == c52:
            if z44 < z52:
                push(South)
                dcur_52()
                dae_44(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z44 > z52:
                    rev = R_210
        if c51 == c52:
            if z51 < z52:
                push(West)
                dcur_52()
                dae_51(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_52:
            r = bf_52()
            if r:
                return exec_bf(52, r)
        nxt = sh2_52()
        if nxt:
            return nxt
        nxt = r1bf_52()
        if nxt:
            return nxt
        if True in {r3, r5, r12, r28, r35, r37, r42, r46, r49, r55, r58, r62}:
            return sh3_scan(52)
        return 0

def db_53():
    global r53
    global q
    global idle
    while True:
        rev = None
        if c61 == c53:
            if z61 < z53:
                push(North)
                dcur_53()
                dae_61(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z61 > z53:
                    rev = R_212
        if c54 == c53:
            if z54 < z53:
                push(East)
                dcur_53()
                dae_54(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z54 > z53:
                    rev = R_213
        if c45 == c53:
            if z45 < z53:
                push(South)
                dcur_53()
                dae_45(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z45 > z53:
                    rev = R_214
        if c52 == c53:
            if z52 < z53:
                push(West)
                dcur_53()
                dae_52(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_53:
            r = bf_53()
            if r:
                return exec_bf(53, r)
        nxt = sh2_53()
        if nxt:
            return nxt
        nxt = r1bf_53()
        if nxt:
            return nxt
        if True in {r4, r6, r13, r29, r36, r38, r43, r47, r48, r50, r59, r63}:
            return sh3_scan(53)
        return 0

def db_54():
    global r54
    global q
    global idle
    while True:
        rev = None
        if c62 == c54:
            if z62 < z54:
                push(North)
                dcur_54()
                dae_62(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z62 > z54:
                    rev = R_216
        if c55 == c54:
            if z55 < z54:
                push(East)
                dcur_54()
                dae_55(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z55 > z54:
                    rev = R_217
        if c46 == c54:
            if z46 < z54:
                push(South)
                dcur_54()
                dae_46(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z46 > z54:
                    rev = R_218
        if c53 == c54:
            if z53 < z54:
                push(West)
                dcur_54()
                dae_53(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_54:
            r = bf_54()
            if r:
                return exec_bf(54, r)
        nxt = sh2_54()
        if nxt:
            return nxt
        nxt = r1bf_54()
        if nxt:
            return nxt
        if True in {r5, r7, r14, r30, r37, r39, r40, r44, r49, r51, r56, r60}:
            return sh3_scan(54)
        return 0

def db_55():
    global r55
    global q
    global idle
    while True:
        rev = None
        if c63 == c55:
            if z63 < z55:
                push(North)
                dcur_55()
                dae_63(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z63 > z55:
                    rev = R_220
        if c48 == c55:
            if z48 < z55:
                push(East)
                dcur_55()
                dae_48(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z48 > z55:
                    rev = R_221
        if c47 == c55:
            if z47 < z55:
                push(South)
                dcur_55()
                dae_47(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z47 > z55:
                    rev = R_222
        if c54 == c55:
            if z54 < z55:
                push(West)
                dcur_55()
                dae_54(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_55:
            r = bf_55()
            if r:
                return exec_bf(55, r)
        nxt = sh2_55()
        if nxt:
            return nxt
        nxt = r1bf_55()
        if nxt:
            return nxt
        if True in {r6, r15, r31, r32, r38, r41, r45, r50, r52, r57, r61}:
            return sh3_scan(55)
        return 0

def db_56():
    global r56
    global q
    global idle
    while True:
        rev = None
        if c0 == c56:
            if z0 < z56:
                push(North)
                dcur_56()
                dae_0(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z0 > z56:
                    rev = R_224
        if c57 == c56:
            if z57 < z56:
                push(East)
                dcur_56()
                dae_57(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z57 > z56:
                    rev = R_225
        if c48 == c56:
            if z48 < z56:
                push(South)
                dcur_56()
                dae_48(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z48 > z56:
                    rev = R_226
        if c63 == c56:
            if z63 < z56:
                push(West)
                dcur_56()
                dae_63(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_56:
            r = bf_56()
            if r:
                return exec_bf(56, r)
        nxt = sh2_56()
        if nxt:
            return nxt
        nxt = r1bf_56()
        if nxt:
            return nxt
        if True in {r2, r6, r9, r15, r16, r32, r41, r47, r50, r54, r59, r61}:
            return sh3_scan(56)
        return 0

def db_57():
    global r57
    global q
    global idle
    while True:
        rev = None
        if c1 == c57:
            if z1 < z57:
                push(North)
                dcur_57()
                dae_1(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z1 > z57:
                    rev = R_228
        if c58 == c57:
            if z58 < z57:
                push(East)
                dcur_57()
                dae_58(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z58 > z57:
                    rev = R_229
        if c49 == c57:
            if z49 < z57:
                push(South)
                dcur_57()
                dae_49(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z49 > z57:
                    rev = R_230
        if c56 == c57:
            if z56 < z57:
                push(West)
                dcur_57()
                dae_56(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_57:
            r = bf_57()
            if r:
                return exec_bf(57, r)
        nxt = sh2_57()
        if nxt:
            return nxt
        nxt = r1bf_57()
        if nxt:
            return nxt
        if True in {r3, r7, r8, r10, r17, r33, r40, r42, r51, r55, r60, r62}:
            return sh3_scan(57)
        return 0

def db_58():
    global r58
    global q
    global idle
    while True:
        rev = None
        if c2 == c58:
            if z2 < z58:
                push(North)
                dcur_58()
                dae_2(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z2 > z58:
                    rev = R_232
        if c59 == c58:
            if z59 < z58:
                push(East)
                dcur_58()
                dae_59(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z59 > z58:
                    rev = R_233
        if c50 == c58:
            if z50 < z58:
                push(South)
                dcur_58()
                dae_50(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z50 > z58:
                    rev = R_234
        if c57 == c58:
            if z57 < z58:
                push(West)
                dcur_58()
                dae_57(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_58:
            r = bf_58()
            if r:
                return exec_bf(58, r)
        nxt = sh2_58()
        if nxt:
            return nxt
        nxt = r1bf_58()
        if nxt:
            return nxt
        if True in {r4, r9, r11, r18, r34, r41, r43, r48, r52, r61, r63}:
            return sh3_scan(58)
        return 0

def db_59():
    global r59
    global q
    global idle
    while True:
        rev = None
        if c3 == c59:
            if z3 < z59:
                push(North)
                dcur_59()
                dae_3(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z3 > z59:
                    rev = R_236
        if c60 == c59:
            if z60 < z59:
                push(East)
                dcur_59()
                dae_60(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z60 > z59:
                    rev = R_237
        if c51 == c59:
            if z51 < z59:
                push(South)
                dcur_59()
                dae_51(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z51 > z59:
                    rev = R_238
        if c58 == c59:
            if z58 < z59:
                push(West)
                dcur_59()
                dae_58(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_59:
            r = bf_59()
            if r:
                return exec_bf(59, r)
        nxt = sh2_59()
        if nxt:
            return nxt
        nxt = r1bf_59()
        if nxt:
            return nxt
        if True in {r1, r5, r10, r12, r19, r35, r42, r44, r49, r53, r56, r62}:
            return sh3_scan(59)
        return 0

def db_60():
    global r60
    global q
    global idle
    while True:
        rev = None
        if c4 == c60:
            if z4 < z60:
                push(North)
                dcur_60()
                dae_4(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z4 > z60:
                    rev = R_240
        if c61 == c60:
            if z61 < z60:
                push(East)
                dcur_60()
                dae_61(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z61 > z60:
                    rev = R_241
        if c52 == c60:
            if z52 < z60:
                push(South)
                dcur_60()
                dae_52(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z52 > z60:
                    rev = R_242
        if c59 == c60:
            if z59 < z60:
                push(West)
                dcur_60()
                dae_59(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_60:
            r = bf_60()
            if r:
                return exec_bf(60, r)
        nxt = sh2_60()
        if nxt:
            return nxt
        nxt = r1bf_60()
        if nxt:
            return nxt
        if True in {r2, r6, r11, r13, r20, r36, r43, r45, r50, r54, r57, r63}:
            return sh3_scan(60)
        return 0

def db_61():
    global r61
    global q
    global idle
    while True:
        rev = None
        if c5 == c61:
            if z5 < z61:
                push(North)
                dcur_61()
                dae_5(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z5 > z61:
                    rev = R_244
        if c62 == c61:
            if z62 < z61:
                push(East)
                dcur_61()
                dae_62(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z62 > z61:
                    rev = R_245
        if c53 == c61:
            if z53 < z61:
                push(South)
                dcur_61()
                dae_53(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z53 > z61:
                    rev = R_246
        if c60 == c61:
            if z60 < z61:
                push(West)
                dcur_61()
                dae_60(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_61:
            r = bf_61()
            if r:
                return exec_bf(61, r)
        nxt = sh2_61()
        if nxt:
            return nxt
        nxt = r1bf_61()
        if nxt:
            return nxt
        if True in {r3, r7, r12, r14, r21, r37, r44, r46, r51, r55, r56, r58}:
            return sh3_scan(61)
        return 0

def db_62():
    global r62
    global q
    global idle
    while True:
        rev = None
        if c6 == c62:
            if z6 < z62:
                push(North)
                dcur_62()
                dae_6(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z6 > z62:
                    rev = R_248
        if c63 == c62:
            if z63 < z62:
                push(East)
                dcur_62()
                dae_63(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z63 > z62:
                    rev = R_249
        if c54 == c62:
            if z54 < z62:
                push(South)
                dcur_62()
                dae_54(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z54 > z62:
                    rev = R_250
        if c61 == c62:
            if z61 < z62:
                push(West)
                dcur_62()
                dae_61(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_62:
            r = bf_62()
            if r:
                return exec_bf(62, r)
        nxt = sh2_62()
        if nxt:
            return nxt
        nxt = r1bf_62()
        if nxt:
            return nxt
        if True in {r4, r13, r15, r22, r38, r45, r47, r48, r52, r57, r59}:
            return sh3_scan(62)
        return 0

def db_63():
    global r63
    global q
    global idle
    while True:
        rev = None
        if c7 == c63:
            if z7 < z63:
                push(North)
                dcur_63()
                dae_7(North)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z7 > z63:
                    rev = R_252
        if c56 == c63:
            if z56 < z63:
                push(East)
                dcur_63()
                dae_56(East)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z56 > z63:
                    rev = R_253
        if c55 == c63:
            if z55 < z63:
                push(South)
                dcur_63()
                dae_55(South)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
            if not rev:
                if z55 > z63:
                    rev = R_254
        if c62 == c63:
            if z62 < z63:
                push(West)
                dcur_63()
                dae_62(West)
                q, _ = q
                idle = 0
                if not q:
                    return 0
                continue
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
        if g2_63:
            r = bf_63()
            if r:
                return exec_bf(63, r)
        nxt = sh2_63()
        if nxt:
            return nxt
        nxt = r1bf_63()
        if nxt:
            return nxt
        if True in {r1, r5, r8, r14, r23, r39, r40, r46, r49, r53, r58, r60}:
            return sh3_scan(63)
        return 0

DB = (None, db_0, db_1, db_2, db_3, db_4, db_5, db_6, db_7, db_8, db_9, db_10, db_11, db_12, db_13, db_14, db_15, db_16, db_17, db_18, db_19, db_20, db_21, db_22, db_23, db_24, db_25, db_26, db_27, db_28, db_29, db_30, db_31, db_32, db_33, db_34, db_35, db_36, db_37, db_38, db_39, db_40, db_41, db_42, db_43, db_44, db_45, db_46, db_47, db_48, db_49, db_50, db_51, db_52, db_53, db_54, db_55, db_56, db_57, db_58, db_59, db_60, db_61, db_62, db_63)
def stk_at(a1):
    za = GZ[a1]()
    if za < 2:
        return None
    bz = za
    bd = None
    b0, b1, b2, b3 = ADJ1[a1]
    zb = GZ[b0]()
    if zb < bz:
        if zb >= 0:
            bz = zb
            bd = North
            bb1 = b0
    zb = GZ[b1]()
    if zb < bz:
        if zb >= 0:
            bz = zb
            bd = East
            bb1 = b1
    zb = GZ[b2]()
    if zb < bz:
        if zb >= 0:
            bz = zb
            bd = South
            bb1 = b2
    zb = GZ[b3]()
    if zb < bz:
        if zb >= 0:
            bd = West
            bb1 = b3
    if not bd:
        return None
    return (a1, bd, DCUR[a1 - 1], INC_UR[bb1 - 1])

def find_r1stk(cur):
    b0, b1, b2, b3 = ADJ1[cur]
    r = stk_at(b0)
    if r:
        return r
    r = stk_at(b1)
    if r:
        return r
    r = stk_at(b2)
    if r:
        return r
    return stk_at(b3)

def find_stk_partial(cur, vis, acts):
    for nb1 in ADJ1[cur]:
        if vis[nb1]:
            r = stk_at(nb1)
            if r:
                return r
    for a1 in acts:
        r = stk_at(a1)
        if r:
            return r
    return None


if __name__ == "__main__":
    lb_mushrooms_single()
