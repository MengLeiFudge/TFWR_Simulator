from __builtins__ import *
# 完整轮时间：本地原版随机 16 轮均值 1:17.782（77.782s，SD 2.039s，95% CI ±1.086s，2026-12-16，0 失败/0 警告）；近正方形铺砖 + 16→32 回收式多米诺探层 + 统一 6x7 0t 标量引擎 + K=8 实时产量门控。
# 生成自：leaderboard/research/lb_mushrooms/mushroom_multi_gen.py + leaderboard/research/lb_mushrooms/lb_mushrooms.py
# 生成配置：leaderboard/research/lb_mushrooms/lb_mushrooms.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def lb_mushrooms():
    goal = 240000
    first = True
    while True:
        cur_mush = num_items(Items.Mushroom)
        rem_mush = goal - cur_mush
        if rem_mush <= 0:
            return
        if not first:
            clear()
        first = False

        h_min = 6
        if rem_mush <= 7000:
            h_min = 3
        elif rem_mush <= 13500:
            h_min = 4
        elif rem_mush <= 21000:
            h_min = 5

        if h_min == 6:
            # Near-square K=8 Live Yield-Gated Pacing (~30,000/field, 100% self-calibrating!)
            if rem_mush <= 31800:
                fgoal = goal
                check_goal = True
                base_bud = 14.5
            else:
                k_left = (rem_mush + 30599) // 30600
                need = (rem_mush + k_left - 1) // k_left
                fgoal = cur_mush + need
                check_goal = False
                base_bud = 10.50

            top = probe_h6_recycled(check_goal, fgoal)
            deadline = get_time() + base_bud + (-top) * 0.080
            launch_pair(0, top, deadline, check_goal, fgoal, True)

            if check_goal:
                while num_items(Items.Mushroom) < goal:
                    if get_time() >= deadline:
                        break
                    if num_drones() <= 1:
                        break
                if num_items(Items.Mushroom) >= goal:
                    return
            else:
                while num_items(Items.Mushroom) < fgoal:
                    if get_time() >= deadline:
                        break
            continue

        # Rare fallback path when rem_mush <= 21,000 (accepts H < 6!)
        top, bottom, h = probe_jackhammer_std(h_min)
        if not h:
            return
        deadline = get_time() + 12.0 + (-top) * 0.080
        spawn_workers_std(0, 32, top, bottom, deadline, True, goal)
        while num_items(Items.Mushroom) < goal:
            if get_time() >= deadline:
                break
            if num_drones() <= 1:
                break
        if num_items(Items.Mushroom) >= goal:
            return


def launch_pair(slot, top, deadline, check_goal, fgoal, is_d0):
    sb1, sb2 = get_slot_blocks()
    b_self = sb1[slot]
    b_part = sb2[slot]
    bottom = top - 6
    def partner():
        work_block(b_part, top, bottom, deadline, check_goal, fgoal, False)
    spawn_drone(partner)
    work_block(b_self, top, bottom, deadline, check_goal, fgoal, is_d0)


def jh_rock_r(slot, target_z, check_goal, fgoal):
    if target_z == 0:
        a = get_pos_z()
        a = get_pos_z()
        a = get_pos_z()
        a = get_pos_z()
        a = get_pos_z()
        a = get_pos_z()
    while get_pos_z() > target_z:
        if get_ground_type() == Grounds.Mushroom:
            top = get_pos_z()
            stop_z = top - 5
            while get_ground_type() == Grounds.Mushroom:
                if get_pos_z() <= stop_z:
                    break
            if get_ground_type() != Grounds.Mushroom:
                return
            launch_pair(slot, top, get_time() + 15.0, check_goal, fgoal, False)
            return
    if get_ground_type() == Grounds.Mushroom:
        top = get_pos_z()
        stop_z = top - 5
        while get_ground_type() == Grounds.Mushroom:
            if get_pos_z() <= stop_z:
                break
        if get_ground_type() != Grounds.Mushroom:
            return
        launch_pair(slot, top, get_time() + 15.0, check_goal, fgoal, False)
        return
    dig()
    if get_ground_type() != Grounds.Mushroom:
        return
    top = get_pos_z() + 5
    launch_pair(slot, top, get_time() + 15.0, check_goal, fgoal, False)


def jh_mush_r(slot, offset, check_goal, fgoal):
    while get_ground_type() != Grounds.Mushroom:
        continue
    top = get_pos_z()
    target = top - offset
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    while get_pos_z() > target:
        if get_ground_type() != Grounds.Mushroom:
            return
    if get_ground_type() == Grounds.Mushroom:
        dig()
        if get_ground_type() != Grounds.Mushroom:
            return
        launch_pair(slot, top, get_time() + 15.0, check_goal, fgoal, False)


def jh_spawn_recycled(slot, span, check_goal, fgoal):
    while span > 1:
        half = span // 2
        right_slot = slot + half
        right_span = span - half
        def child():
            jh_spawn_recycled(right_slot, right_span, check_goal, fgoal)
        spawn_drone(child)
        span = half
    if slot == 0:
        return
    if slot <= 10:
        jh_rock_r(slot, -(slot - 1), check_goal, fgoal)
    else:
        jh_mush_r(slot, slot - 11, check_goal, fgoal)


def probe_h6_recycled(check_goal, fgoal):
    while True:
        jh_spawn_recycled(0, 16, check_goal, fgoal)
        while get_ground_type() != Grounds.Mushroom:
            if get_pos_z() <= -10:
                break
        if get_ground_type() != Grounds.Mushroom:
            clear()
            continue
        top = get_pos_z()
        stop_z = top - 5
        while get_ground_type() == Grounds.Mushroom:
            if get_pos_z() <= stop_z:
                break
        if get_ground_type() == Grounds.Mushroom:
            return top
        clear()


def jh_rock_std(target_z):
    if target_z == 0:
        a = get_pos_z()
        a = get_pos_z()
        a = get_pos_z()
        a = get_pos_z()
        a = get_pos_z()
        a = get_pos_z()
    while get_pos_z() > target_z:
        if get_ground_type() == Grounds.Mushroom:
            return
    if get_ground_type() != Grounds.Mushroom:
        dig()


def jh_mush_std(offset):
    while get_ground_type() != Grounds.Mushroom:
        continue
    top = get_pos_z()
    target = top - offset
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    a = get_pos_z()
    while get_pos_z() > target:
        if get_ground_type() != Grounds.Mushroom:
            return
    if get_ground_type() == Grounds.Mushroom:
        dig()


def jh_spawn_std(slot, span):
    while span > 1:
        half = span // 2
        right_slot = slot + half
        right_span = span - half
        def child():
            jh_spawn_std(right_slot, right_span)
        spawn_drone(child)
        span = half
    if slot == 0:
        return
    if slot <= 10:
        jh_rock_std(-(slot - 1))
    else:
        jh_mush_std(slot - 11)


def probe_jackhammer_std(h_min):
    while True:
        jh_spawn_std(0, 16)
        while get_ground_type() != Grounds.Mushroom:
            if get_pos_z() <= -10:
                break
        if get_ground_type() != Grounds.Mushroom:
            clear()
            continue
        top = get_pos_z()
        stop_z = top - 5
        while get_ground_type() == Grounds.Mushroom:
            if get_pos_z() <= stop_z:
                break
        if get_ground_type() == Grounds.Mushroom:
            h = 6
            bottom = top - 6
        else:
            bottom = get_pos_z()
            h = top - bottom
        if h >= h_min:
            return (top, bottom, h)
        clear()


def spawn_workers_std(lo, span, top, bottom, deadline, check_goal, fgoal):
    while span > 1:
        half = span // 2
        right_lo = lo + half
        right_span = span - half
        def child():
            spawn_workers_std(right_lo, right_span, top, bottom, deadline, check_goal, fgoal)
        while spawn_drone(child) == None:
            continue
        span = half
    work_block(lo, top, bottom, deadline, check_goal, fgoal, lo == 0)


def pair_loop_v12(cur, ready, deadline, check_goal, d0_fgoal,
                  routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn):
    idle = 0
    scan_cur = 1
    pk_init = ((((((None, 0), 0), 0), 0), 0), 0)
    if check_goal:
        if d0_fgoal:
            u_init = ((None, 0), 0)
        else:
            u_init = ((((None, 0), 0), 0), 0)
    elif d0_fgoal:
        u_init = ((((None, 0), 0), 0), 0)
    else:
        u_init = ((((((((((((((((((((((((None, 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0), 0)
    u = u_init

    while True:
        if u:
            u, _ = u
        else:
            if get_time() >= deadline:
                break
            if d0_fgoal:
                if num_items(Items.Mushroom) >= d0_fgoal:
                    break
            u = u_init

        # 1 & 2. 1-arg 0t self-healing static-exec dispatch: direct / rev / bridge / fusion!
        nxt = db_fn[cur](ready)
        if nxt:
            cur = nxt
            idle = 0
            continue

        # 3. Zero-buf in-place reverse scan 6-peek nearest-ready!
        be = None
        if ready:
            drow = dist_m1[cur]
            bda = 99
            pk = pk_init
            bi = -1
            i = len(ready)
            n = i
            while i:
                i -= 1
                e = ready[i]
                a1, b1, fd, vfn, dcf, daf, _ = e
                if vfn():
                    da = drow[a1]
                    if da < bda:
                        be = e
                        bi = i
                        ba1 = a1
                        bb1 = b1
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
            # Merged `bda >= 2` (dist >= 3): Ring-1 intercept -> gamble stack (without popping `be`!)
            if bda >= 2:
                r1 = r1bf_fn[cur]()
                if r1:
                    nxt = exec_r1bf(r1, ready)
                    if nxt:
                        cur = nxt
                        idle = 0
                        continue
                if not idle:
                    se = stk_fn[cur]()
                    if se:
                        sa1, sb1, sd, _, sdcf, _, siaf = se
                        if push(sd):
                            siaf(sdcf(), ready)
                            idle = 1
                        else:
                            fp(sa1, sb1, sd)
                        continue
            n -= 1
            last = ready.pop()
            if bi < n:
                ready[bi] = last
            routes[cur][ba1]()
            cur = ba1
            if push(bfd):
                bdcf()
                bdaf(bfd, ready)
                idle = 0
            else:
                fp(ba1, bb1, bfd)
            continue

        # 4. Static 0t Ring-1 bridge & fusion recovery!
        r1 = r1bf_fn[cur]()
        if r1:
            nxt = exec_r1bf(r1, ready)
            if nxt:
                cur = nxt
                idle = 0
                continue

        # 5. Idle stack: cur -> Ring-1 stk -> scan_cur (42-cell unified; masked cells return None!)
        if idle >= 36:
            break
        se = stk_fn[cur]()
        if se:
            sa1, sb1, sd, _, sdcf, _, siaf = se
            if push(sd):
                siaf(sdcf(), ready)
                idle += 1
            else:
                fp(sa1, sb1, sd)
            continue

        for nb1 in adj_nb[cur]:
            se = stk_fn[nb1]()
            if se:
                break
        if not se:
            tries = 42
            while tries:
                tries -= 1
                a1 = scan_cur
                scan_cur += 1
                if scan_cur > 42:
                    scan_cur = 1
                se = stk_fn[a1]()
                if se:
                    break
        if not se:
            break
        sa1, sb1, sd, _, sdcf, _, siaf = se
        routes[cur][sa1]()
        cur = sa1
        if push(sd):
            siaf(sdcf(), ready)
            idle += 1
        else:
            fp(sa1, sb1, sd)


def work_block(block, top, bottom, deadline, check_goal, fgoal, is_d0):
    global BOT
    BOT = bottom
    d0_fgoal = 0
    if is_d0:
        d0_fgoal = fgoal
    elif check_goal:
        d0_fgoal = fgoal
    move_world, unc_fns = get_world_tables()
    move_world[block]()
    ready = []
    cur = unc_fns[block](top, bottom, ready)
    routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn = get_tables_42()
    pair_loop_v12(cur, ready, deadline, check_goal, d0_fgoal,
                  routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn)


BOT = 0

c0 = -1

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

def gc_0():
    return c0

def sc_0(rz, mc):
    global c0
    global z0
    z0 = rz
    c0 = mc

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

def gc_1():
    return c1

def sc_1(rz, mc):
    global c1
    global z1
    z1 = rz
    c1 = mc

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

def gc_2():
    return c2

def sc_2(rz, mc):
    global c2
    global z2
    z2 = rz
    c2 = mc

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

def gc_3():
    return c3

def sc_3(rz, mc):
    global c3
    global z3
    z3 = rz
    c3 = mc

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

def gc_4():
    return c4

def sc_4(rz, mc):
    global c4
    global z4
    z4 = rz
    c4 = mc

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

def gc_5():
    return c5

def sc_5(rz, mc):
    global c5
    global z5
    z5 = rz
    c5 = mc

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

def gc_6():
    return c6

def sc_6(rz, mc):
    global c6
    global z6
    z6 = rz
    c6 = mc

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

def gc_7():
    return c7

def sc_7(rz, mc):
    global c7
    global z7
    z7 = rz
    c7 = mc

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

def gc_8():
    return c8

def sc_8(rz, mc):
    global c8
    global z8
    z8 = rz
    c8 = mc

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

def gc_9():
    return c9

def sc_9(rz, mc):
    global c9
    global z9
    z9 = rz
    c9 = mc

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

def gc_10():
    return c10

def sc_10(rz, mc):
    global c10
    global z10
    z10 = rz
    c10 = mc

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

def gc_11():
    return c11

def sc_11(rz, mc):
    global c11
    global z11
    z11 = rz
    c11 = mc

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

def gc_12():
    return c12

def sc_12(rz, mc):
    global c12
    global z12
    z12 = rz
    c12 = mc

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

def gc_13():
    return c13

def sc_13(rz, mc):
    global c13
    global z13
    z13 = rz
    c13 = mc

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

def gc_14():
    return c14

def sc_14(rz, mc):
    global c14
    global z14
    z14 = rz
    c14 = mc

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

def gc_15():
    return c15

def sc_15(rz, mc):
    global c15
    global z15
    z15 = rz
    c15 = mc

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

def gc_16():
    return c16

def sc_16(rz, mc):
    global c16
    global z16
    z16 = rz
    c16 = mc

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

def gc_17():
    return c17

def sc_17(rz, mc):
    global c17
    global z17
    z17 = rz
    c17 = mc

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

def gc_18():
    return c18

def sc_18(rz, mc):
    global c18
    global z18
    z18 = rz
    c18 = mc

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

def gc_19():
    return c19

def sc_19(rz, mc):
    global c19
    global z19
    z19 = rz
    c19 = mc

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

def gc_20():
    return c20

def sc_20(rz, mc):
    global c20
    global z20
    z20 = rz
    c20 = mc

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

def gc_21():
    return c21

def sc_21(rz, mc):
    global c21
    global z21
    z21 = rz
    c21 = mc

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

def gc_22():
    return c22

def sc_22(rz, mc):
    global c22
    global z22
    z22 = rz
    c22 = mc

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

def gc_23():
    return c23

def sc_23(rz, mc):
    global c23
    global z23
    z23 = rz
    c23 = mc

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

def gc_24():
    return c24

def sc_24(rz, mc):
    global c24
    global z24
    z24 = rz
    c24 = mc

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

def gc_25():
    return c25

def sc_25(rz, mc):
    global c25
    global z25
    z25 = rz
    c25 = mc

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

def gc_26():
    return c26

def sc_26(rz, mc):
    global c26
    global z26
    z26 = rz
    c26 = mc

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

def gc_27():
    return c27

def sc_27(rz, mc):
    global c27
    global z27
    z27 = rz
    c27 = mc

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

def gc_28():
    return c28

def sc_28(rz, mc):
    global c28
    global z28
    z28 = rz
    c28 = mc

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

def gc_29():
    return c29

def sc_29(rz, mc):
    global c29
    global z29
    z29 = rz
    c29 = mc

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

def gc_30():
    return c30

def sc_30(rz, mc):
    global c30
    global z30
    z30 = rz
    c30 = mc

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

def gc_31():
    return c31

def sc_31(rz, mc):
    global c31
    global z31
    z31 = rz
    c31 = mc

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

def gc_32():
    return c32

def sc_32(rz, mc):
    global c32
    global z32
    z32 = rz
    c32 = mc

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

def gc_33():
    return c33

def sc_33(rz, mc):
    global c33
    global z33
    z33 = rz
    c33 = mc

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

def gc_34():
    return c34

def sc_34(rz, mc):
    global c34
    global z34
    z34 = rz
    c34 = mc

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

def gc_35():
    return c35

def sc_35(rz, mc):
    global c35
    global z35
    z35 = rz
    c35 = mc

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

def gc_36():
    return c36

def sc_36(rz, mc):
    global c36
    global z36
    z36 = rz
    c36 = mc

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

def gc_37():
    return c37

def sc_37(rz, mc):
    global c37
    global z37
    z37 = rz
    c37 = mc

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

def gc_38():
    return c38

def sc_38(rz, mc):
    global c38
    global z38
    z38 = rz
    c38 = mc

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

def gc_39():
    return c39

def sc_39(rz, mc):
    global c39
    global z39
    z39 = rz
    c39 = mc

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

def gc_40():
    return c40

def sc_40(rz, mc):
    global c40
    global z40
    z40 = rz
    c40 = mc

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

def gc_41():
    return c41

def sc_41(rz, mc):
    global c41
    global z41
    z41 = rz
    c41 = mc

def get_sc_table():
    return (None, sc_0, sc_1, sc_2, sc_3, sc_4, sc_5, sc_6, sc_7, sc_8, sc_9, sc_10, sc_11, sc_12, sc_13, sc_14, sc_15, sc_16, sc_17, sc_18, sc_19, sc_20, sc_21, sc_22, sc_23, sc_24, sc_25, sc_26, sc_27, sc_28, sc_29, sc_30, sc_31, sc_32, sc_33, sc_34, sc_35, sc_36, sc_37, sc_38, sc_39, sc_40, sc_41)

def fix_nc(a1, rz):
    sc_t = get_sc_table()
    if rz > 0:
        sc_t[a1](9999, -3 - a1)
    else:
        sc_t[a1](0, -1)

def fp(a1, b1, d):
    sc_t = get_sc_table()
    rz = get_pos_z() - BOT
    mc = None
    if rz > 0:
        mc = measure()
    if mc != None:
        sc_t[a1](rz, mc)
    elif rz > 0:
        sc_t[a1](9999, -3 - a1)
    else:
        sc_t[a1](0, -1)
    rz = get_pos_z(d) - BOT
    mc = None
    if rz > 0:
        mc = measure(d)
    if mc != None:
        sc_t[b1](rz, mc)
    elif rz > 0:
        sc_t[b1](9999, -3 - b1)
    else:
        sc_t[b1](0, -1)

def exec_bf(a1, r, dcaef, ready):
    kind, nxt1, oth1, d1_dir, d2_dir, fn2, aux, _ = r
    if not push(d1_dir):
        if kind == 2:
            fp(a1, nxt1, d1_dir)
        else:
            fp(a1, oth1, d1_dir)
        return a1
    dcaef(ready)
    if kind == 2:
        move(d1_dir)
        if push(d2_dir):
            fn2(d2_dir, ready)
        else:
            fp(nxt1, oth1, d2_dir)
        return nxt1
    aux()
    if push(d2_dir):
        fn2()
    else:
        fp(nxt1, oth1, d2_dir)
    return nxt1

def exec_r1bf(r1, ready):
    r1u1, r1md, r1b, gcu, dcu, dcaeu = r1
    kind, nxt1, oth1, d1_dir, d2_dir, fn2, aux, aux2 = r1b
    if kind == 2:
        if aux() != gcu():
            move(r1md)
            if not push(d1_dir):
                fp(r1u1, nxt1, d1_dir)
                return r1u1
            dcaeu(ready)
            move(d1_dir)
            if push(d2_dir):
                fn2(d2_dir, ready)
            else:
                fp(nxt1, oth1, d2_dir)
            return nxt1
        move(r1md)
        if push(d1_dir):
            dcu()
            aux2(d1_dir, ready)
        else:
            fp(r1u1, nxt1, d1_dir)
        return r1u1
    if aux2() != gcu():
        move(r1md)
        if not push(d1_dir):
            fp(r1u1, oth1, d1_dir)
            return r1u1
        dcaeu(ready)
        aux()
        if push(d2_dir):
            fn2()
        else:
            fp(nxt1, oth1, d2_dir)
        return nxt1
    return 0


def w_0():
    move(East)

def w_1():
    move(East)
    move(South)

def w_2():
    move(West)
    move(West)

def w_3():
    move(West)
    move(West)
    move(South)

def w_4():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)

def w_5():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_6():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)

def w_7():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)

def w_8():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def w_9():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)

def w_10():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_11():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def w_12():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)

def w_13():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_14():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)

def w_15():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)

def w_16():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_17():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def w_18():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)

def w_19():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_20():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def w_21():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_22():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_23():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def w_24():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_25():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_26():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def w_27():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_28():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_29():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def w_30():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def w_31():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m5_m6():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m5_m5():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m5_m4():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m5_m3():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)

def d_m5_m2():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)

def d_m5_m1():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)

def d_m5_p0():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)

def d_m5_p1():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)

def d_m5_p2():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)

def d_m5_p3():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)

def d_m5_p4():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m5_p5():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m5_p6():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m4_m6():
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m4_m5():
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m4_m4():
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m4_m3():
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)

def d_m4_m2():
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)

def d_m4_m1():
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)

def d_m4_p0():
    move(West)
    move(West)
    move(West)
    move(West)

def d_m4_p1():
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)

def d_m4_p2():
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)

def d_m4_p3():
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)

def d_m4_p4():
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m4_p5():
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m4_p6():
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m3_m6():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m3_m5():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m3_m4():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m3_m3():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)

def d_m3_m2():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)

def d_m3_m1():
    move(West)
    move(West)
    move(West)
    move(South)

def d_m3_p0():
    move(West)
    move(West)
    move(West)

def d_m3_p1():
    move(West)
    move(West)
    move(West)
    move(North)

def d_m3_p2():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)

def d_m3_p3():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)

def d_m3_p4():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m3_p5():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m3_p6():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m2_m6():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m2_m5():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m2_m4():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m2_m3():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)

def d_m2_m2():
    move(West)
    move(West)
    move(South)
    move(South)

def d_m2_m1():
    move(West)
    move(West)
    move(South)

def d_m2_p0():
    move(West)
    move(West)

def d_m2_p1():
    move(West)
    move(West)
    move(North)

def d_m2_p2():
    move(West)
    move(West)
    move(North)
    move(North)

def d_m2_p3():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)

def d_m2_p4():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m2_p5():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m2_p6():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m1_m6():
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m1_m5():
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m1_m4():
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)

def d_m1_m3():
    move(West)
    move(South)
    move(South)
    move(South)

def d_m1_m2():
    move(West)
    move(South)
    move(South)

def d_m1_m1():
    move(West)
    move(South)

def d_m1_p0():
    move(West)

def d_m1_p1():
    move(West)
    move(North)

def d_m1_p2():
    move(West)
    move(North)
    move(North)

def d_m1_p3():
    move(West)
    move(North)
    move(North)
    move(North)

def d_m1_p4():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m1_p5():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_m1_p6():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p0_m6():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p0_m5():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p0_m4():
    move(South)
    move(South)
    move(South)
    move(South)

def d_p0_m3():
    move(South)
    move(South)
    move(South)

def d_p0_m2():
    move(South)
    move(South)

def d_p0_m1():
    move(South)

def d_p0_p0():
    return

def d_p0_p1():
    move(North)

def d_p0_p2():
    move(North)
    move(North)

def d_p0_p3():
    move(North)
    move(North)
    move(North)

def d_p0_p4():
    move(North)
    move(North)
    move(North)
    move(North)

def d_p0_p5():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p0_p6():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p1_m6():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p1_m5():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p1_m4():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p1_m3():
    move(East)
    move(South)
    move(South)
    move(South)

def d_p1_m2():
    move(East)
    move(South)
    move(South)

def d_p1_m1():
    move(East)
    move(South)

def d_p1_p0():
    move(East)

def d_p1_p1():
    move(East)
    move(North)

def d_p1_p2():
    move(East)
    move(North)
    move(North)

def d_p1_p3():
    move(East)
    move(North)
    move(North)
    move(North)

def d_p1_p4():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p1_p5():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p1_p6():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p2_m6():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p2_m5():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p2_m4():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p2_m3():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)

def d_p2_m2():
    move(East)
    move(East)
    move(South)
    move(South)

def d_p2_m1():
    move(East)
    move(East)
    move(South)

def d_p2_p0():
    move(East)
    move(East)

def d_p2_p1():
    move(East)
    move(East)
    move(North)

def d_p2_p2():
    move(East)
    move(East)
    move(North)
    move(North)

def d_p2_p3():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)

def d_p2_p4():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p2_p5():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p2_p6():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p3_m6():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p3_m5():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p3_m4():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p3_m3():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)

def d_p3_m2():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)

def d_p3_m1():
    move(East)
    move(East)
    move(East)
    move(South)

def d_p3_p0():
    move(East)
    move(East)
    move(East)

def d_p3_p1():
    move(East)
    move(East)
    move(East)
    move(North)

def d_p3_p2():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)

def d_p3_p3():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)

def d_p3_p4():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p3_p5():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p3_p6():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p4_m6():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p4_m5():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p4_m4():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p4_m3():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)

def d_p4_m2():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)

def d_p4_m1():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)

def d_p4_p0():
    move(East)
    move(East)
    move(East)
    move(East)

def d_p4_p1():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)

def d_p4_p2():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)

def d_p4_p3():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)

def d_p4_p4():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p4_p5():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p4_p6():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p5_m6():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p5_m5():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p5_m4():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)

def d_p5_m3():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)

def d_p5_m2():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)

def d_p5_m1():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)

def d_p5_p0():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)

def d_p5_p1():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)

def d_p5_p2():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)

def d_p5_p3():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)

def d_p5_p4():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p5_p5():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)

def d_p5_p6():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def v42_0_0():
    if c0 == c6:
        return z0 > z6
    return False

def v42_0_1():
    if c0 == c1:
        return z0 > z1
    return False

def v42_1_0():
    if c1 == c7:
        return z1 > z7
    return False

def v42_1_1():
    if c1 == c2:
        return z1 > z2
    return False

def v42_1_3():
    if c1 == c0:
        return z1 > z0
    return False

def v42_2_0():
    if c2 == c8:
        return z2 > z8
    return False

def v42_2_1():
    if c2 == c3:
        return z2 > z3
    return False

def v42_2_3():
    if c2 == c1:
        return z2 > z1
    return False

def v42_3_0():
    if c3 == c9:
        return z3 > z9
    return False

def v42_3_1():
    if c3 == c4:
        return z3 > z4
    return False

def v42_3_3():
    if c3 == c2:
        return z3 > z2
    return False

def v42_4_0():
    if c4 == c10:
        return z4 > z10
    return False

def v42_4_1():
    if c4 == c5:
        return z4 > z5
    return False

def v42_4_3():
    if c4 == c3:
        return z4 > z3
    return False

def v42_5_0():
    if c5 == c11:
        return z5 > z11
    return False

def v42_5_3():
    if c5 == c4:
        return z5 > z4
    return False

def v42_6_0():
    if c6 == c12:
        return z6 > z12
    return False

def v42_6_1():
    if c6 == c7:
        return z6 > z7
    return False

def v42_6_2():
    if c6 == c0:
        return z6 > z0
    return False

def v42_7_0():
    if c7 == c13:
        return z7 > z13
    return False

def v42_7_1():
    if c7 == c8:
        return z7 > z8
    return False

def v42_7_2():
    if c7 == c1:
        return z7 > z1
    return False

def v42_7_3():
    if c7 == c6:
        return z7 > z6
    return False

def v42_8_0():
    if c8 == c14:
        return z8 > z14
    return False

def v42_8_1():
    if c8 == c9:
        return z8 > z9
    return False

def v42_8_2():
    if c8 == c2:
        return z8 > z2
    return False

def v42_8_3():
    if c8 == c7:
        return z8 > z7
    return False

def v42_9_0():
    if c9 == c15:
        return z9 > z15
    return False

def v42_9_1():
    if c9 == c10:
        return z9 > z10
    return False

def v42_9_2():
    if c9 == c3:
        return z9 > z3
    return False

def v42_9_3():
    if c9 == c8:
        return z9 > z8
    return False

def v42_10_0():
    if c10 == c16:
        return z10 > z16
    return False

def v42_10_1():
    if c10 == c11:
        return z10 > z11
    return False

def v42_10_2():
    if c10 == c4:
        return z10 > z4
    return False

def v42_10_3():
    if c10 == c9:
        return z10 > z9
    return False

def v42_11_0():
    if c11 == c17:
        return z11 > z17
    return False

def v42_11_2():
    if c11 == c5:
        return z11 > z5
    return False

def v42_11_3():
    if c11 == c10:
        return z11 > z10
    return False

def v42_12_0():
    if c12 == c18:
        return z12 > z18
    return False

def v42_12_1():
    if c12 == c13:
        return z12 > z13
    return False

def v42_12_2():
    if c12 == c6:
        return z12 > z6
    return False

def v42_13_0():
    if c13 == c19:
        return z13 > z19
    return False

def v42_13_1():
    if c13 == c14:
        return z13 > z14
    return False

def v42_13_2():
    if c13 == c7:
        return z13 > z7
    return False

def v42_13_3():
    if c13 == c12:
        return z13 > z12
    return False

def v42_14_0():
    if c14 == c20:
        return z14 > z20
    return False

def v42_14_1():
    if c14 == c15:
        return z14 > z15
    return False

def v42_14_2():
    if c14 == c8:
        return z14 > z8
    return False

def v42_14_3():
    if c14 == c13:
        return z14 > z13
    return False

def v42_15_0():
    if c15 == c21:
        return z15 > z21
    return False

def v42_15_1():
    if c15 == c16:
        return z15 > z16
    return False

def v42_15_2():
    if c15 == c9:
        return z15 > z9
    return False

def v42_15_3():
    if c15 == c14:
        return z15 > z14
    return False

def v42_16_0():
    if c16 == c22:
        return z16 > z22
    return False

def v42_16_1():
    if c16 == c17:
        return z16 > z17
    return False

def v42_16_2():
    if c16 == c10:
        return z16 > z10
    return False

def v42_16_3():
    if c16 == c15:
        return z16 > z15
    return False

def v42_17_0():
    if c17 == c23:
        return z17 > z23
    return False

def v42_17_2():
    if c17 == c11:
        return z17 > z11
    return False

def v42_17_3():
    if c17 == c16:
        return z17 > z16
    return False

def v42_18_0():
    if c18 == c24:
        return z18 > z24
    return False

def v42_18_1():
    if c18 == c19:
        return z18 > z19
    return False

def v42_18_2():
    if c18 == c12:
        return z18 > z12
    return False

def v42_19_0():
    if c19 == c25:
        return z19 > z25
    return False

def v42_19_1():
    if c19 == c20:
        return z19 > z20
    return False

def v42_19_2():
    if c19 == c13:
        return z19 > z13
    return False

def v42_19_3():
    if c19 == c18:
        return z19 > z18
    return False

def v42_20_0():
    if c20 == c26:
        return z20 > z26
    return False

def v42_20_1():
    if c20 == c21:
        return z20 > z21
    return False

def v42_20_2():
    if c20 == c14:
        return z20 > z14
    return False

def v42_20_3():
    if c20 == c19:
        return z20 > z19
    return False

def v42_21_0():
    if c21 == c27:
        return z21 > z27
    return False

def v42_21_1():
    if c21 == c22:
        return z21 > z22
    return False

def v42_21_2():
    if c21 == c15:
        return z21 > z15
    return False

def v42_21_3():
    if c21 == c20:
        return z21 > z20
    return False

def v42_22_0():
    if c22 == c28:
        return z22 > z28
    return False

def v42_22_1():
    if c22 == c23:
        return z22 > z23
    return False

def v42_22_2():
    if c22 == c16:
        return z22 > z16
    return False

def v42_22_3():
    if c22 == c21:
        return z22 > z21
    return False

def v42_23_0():
    if c23 == c29:
        return z23 > z29
    return False

def v42_23_2():
    if c23 == c17:
        return z23 > z17
    return False

def v42_23_3():
    if c23 == c22:
        return z23 > z22
    return False

def v42_24_0():
    if c24 == c30:
        return z24 > z30
    return False

def v42_24_1():
    if c24 == c25:
        return z24 > z25
    return False

def v42_24_2():
    if c24 == c18:
        return z24 > z18
    return False

def v42_25_0():
    if c25 == c31:
        return z25 > z31
    return False

def v42_25_1():
    if c25 == c26:
        return z25 > z26
    return False

def v42_25_2():
    if c25 == c19:
        return z25 > z19
    return False

def v42_25_3():
    if c25 == c24:
        return z25 > z24
    return False

def v42_26_0():
    if c26 == c32:
        return z26 > z32
    return False

def v42_26_1():
    if c26 == c27:
        return z26 > z27
    return False

def v42_26_2():
    if c26 == c20:
        return z26 > z20
    return False

def v42_26_3():
    if c26 == c25:
        return z26 > z25
    return False

def v42_27_0():
    if c27 == c33:
        return z27 > z33
    return False

def v42_27_1():
    if c27 == c28:
        return z27 > z28
    return False

def v42_27_2():
    if c27 == c21:
        return z27 > z21
    return False

def v42_27_3():
    if c27 == c26:
        return z27 > z26
    return False

def v42_28_0():
    if c28 == c34:
        return z28 > z34
    return False

def v42_28_1():
    if c28 == c29:
        return z28 > z29
    return False

def v42_28_2():
    if c28 == c22:
        return z28 > z22
    return False

def v42_28_3():
    if c28 == c27:
        return z28 > z27
    return False

def v42_29_0():
    if c29 == c35:
        return z29 > z35
    return False

def v42_29_2():
    if c29 == c23:
        return z29 > z23
    return False

def v42_29_3():
    if c29 == c28:
        return z29 > z28
    return False

def v42_30_0():
    if c30 == c36:
        return z30 > z36
    return False

def v42_30_1():
    if c30 == c31:
        return z30 > z31
    return False

def v42_30_2():
    if c30 == c24:
        return z30 > z24
    return False

def v42_31_0():
    if c31 == c37:
        return z31 > z37
    return False

def v42_31_1():
    if c31 == c32:
        return z31 > z32
    return False

def v42_31_2():
    if c31 == c25:
        return z31 > z25
    return False

def v42_31_3():
    if c31 == c30:
        return z31 > z30
    return False

def v42_32_0():
    if c32 == c38:
        return z32 > z38
    return False

def v42_32_1():
    if c32 == c33:
        return z32 > z33
    return False

def v42_32_2():
    if c32 == c26:
        return z32 > z26
    return False

def v42_32_3():
    if c32 == c31:
        return z32 > z31
    return False

def v42_33_0():
    if c33 == c39:
        return z33 > z39
    return False

def v42_33_1():
    if c33 == c34:
        return z33 > z34
    return False

def v42_33_2():
    if c33 == c27:
        return z33 > z27
    return False

def v42_33_3():
    if c33 == c32:
        return z33 > z32
    return False

def v42_34_0():
    if c34 == c40:
        return z34 > z40
    return False

def v42_34_1():
    if c34 == c35:
        return z34 > z35
    return False

def v42_34_2():
    if c34 == c28:
        return z34 > z28
    return False

def v42_34_3():
    if c34 == c33:
        return z34 > z33
    return False

def v42_35_0():
    if c35 == c41:
        return z35 > z41
    return False

def v42_35_2():
    if c35 == c29:
        return z35 > z29
    return False

def v42_35_3():
    if c35 == c34:
        return z35 > z34
    return False

def v42_36_1():
    if c36 == c37:
        return z36 > z37
    return False

def v42_36_2():
    if c36 == c30:
        return z36 > z30
    return False

def v42_37_1():
    if c37 == c38:
        return z37 > z38
    return False

def v42_37_2():
    if c37 == c31:
        return z37 > z31
    return False

def v42_37_3():
    if c37 == c36:
        return z37 > z36
    return False

def v42_38_1():
    if c38 == c39:
        return z38 > z39
    return False

def v42_38_2():
    if c38 == c32:
        return z38 > z32
    return False

def v42_38_3():
    if c38 == c37:
        return z38 > z37
    return False

def v42_39_1():
    if c39 == c40:
        return z39 > z40
    return False

def v42_39_2():
    if c39 == c33:
        return z39 > z33
    return False

def v42_39_3():
    if c39 == c38:
        return z39 > z38
    return False

def v42_40_1():
    if c40 == c41:
        return z40 > z41
    return False

def v42_40_2():
    if c40 == c34:
        return z40 > z34
    return False

def v42_40_3():
    if c40 == c39:
        return z40 > z39
    return False

def v42_41_2():
    if c41 == c35:
        return z41 > z35
    return False

def v42_41_3():
    if c41 == c40:
        return z41 > z40
    return False

def ae42_0(ready):
    if c6 == c0:
        if z0 > z6:
            ready.append((1, 7, North, v42_0_0, dcur_0, dae42_6, inc_ae42_6))
        elif z6 > z0:
            ready.append((7, 1, South, v42_6_2, dcur_6, dae42_0, inc_ae42_0))
    if c1 == c0:
        if z0 > z1:
            ready.append((1, 2, East, v42_0_1, dcur_0, dae42_1, inc_ae42_1))
        elif z1 > z0:
            ready.append((2, 1, West, v42_1_3, dcur_1, dae42_0, inc_ae42_0))

def dae42_0(d, ready):
    global c0
    global z0
    z0 -= 1
    if z0:
        c0 = measure(d)
        ae42_0(ready)
    else:
        c0 = -1

def dcur_ae42_0(ready):
    global c0
    global z0
    z0 -= 1
    if z0:
        c0 = measure()
        ae42_0(ready)
    else:
        c0 = -1

def inc_ae42_0(col, ready):
    global c0
    global z0
    z0 += 1
    c0 = col
    ae42_0(ready)

def ae42_1(ready):
    if c7 == c1:
        if z1 > z7:
            ready.append((2, 8, North, v42_1_0, dcur_1, dae42_7, inc_ae42_7))
        elif z7 > z1:
            ready.append((8, 2, South, v42_7_2, dcur_7, dae42_1, inc_ae42_1))
    if c2 == c1:
        if z1 > z2:
            ready.append((2, 3, East, v42_1_1, dcur_1, dae42_2, inc_ae42_2))
        elif z2 > z1:
            ready.append((3, 2, West, v42_2_3, dcur_2, dae42_1, inc_ae42_1))
    if c0 == c1:
        if z1 > z0:
            ready.append((2, 1, West, v42_1_3, dcur_1, dae42_0, inc_ae42_0))
        elif z0 > z1:
            ready.append((1, 2, East, v42_0_1, dcur_0, dae42_1, inc_ae42_1))

def dae42_1(d, ready):
    global c1
    global z1
    z1 -= 1
    if z1:
        c1 = measure(d)
        ae42_1(ready)
    else:
        c1 = -1

def dcur_ae42_1(ready):
    global c1
    global z1
    z1 -= 1
    if z1:
        c1 = measure()
        ae42_1(ready)
    else:
        c1 = -1

def inc_ae42_1(col, ready):
    global c1
    global z1
    z1 += 1
    c1 = col
    ae42_1(ready)

def ae42_2(ready):
    if c8 == c2:
        if z2 > z8:
            ready.append((3, 9, North, v42_2_0, dcur_2, dae42_8, inc_ae42_8))
        elif z8 > z2:
            ready.append((9, 3, South, v42_8_2, dcur_8, dae42_2, inc_ae42_2))
    if c3 == c2:
        if z2 > z3:
            ready.append((3, 4, East, v42_2_1, dcur_2, dae42_3, inc_ae42_3))
        elif z3 > z2:
            ready.append((4, 3, West, v42_3_3, dcur_3, dae42_2, inc_ae42_2))
    if c1 == c2:
        if z2 > z1:
            ready.append((3, 2, West, v42_2_3, dcur_2, dae42_1, inc_ae42_1))
        elif z1 > z2:
            ready.append((2, 3, East, v42_1_1, dcur_1, dae42_2, inc_ae42_2))

def dae42_2(d, ready):
    global c2
    global z2
    z2 -= 1
    if z2:
        c2 = measure(d)
        ae42_2(ready)
    else:
        c2 = -1

def dcur_ae42_2(ready):
    global c2
    global z2
    z2 -= 1
    if z2:
        c2 = measure()
        ae42_2(ready)
    else:
        c2 = -1

def inc_ae42_2(col, ready):
    global c2
    global z2
    z2 += 1
    c2 = col
    ae42_2(ready)

def ae42_3(ready):
    if c9 == c3:
        if z3 > z9:
            ready.append((4, 10, North, v42_3_0, dcur_3, dae42_9, inc_ae42_9))
        elif z9 > z3:
            ready.append((10, 4, South, v42_9_2, dcur_9, dae42_3, inc_ae42_3))
    if c4 == c3:
        if z3 > z4:
            ready.append((4, 5, East, v42_3_1, dcur_3, dae42_4, inc_ae42_4))
        elif z4 > z3:
            ready.append((5, 4, West, v42_4_3, dcur_4, dae42_3, inc_ae42_3))
    if c2 == c3:
        if z3 > z2:
            ready.append((4, 3, West, v42_3_3, dcur_3, dae42_2, inc_ae42_2))
        elif z2 > z3:
            ready.append((3, 4, East, v42_2_1, dcur_2, dae42_3, inc_ae42_3))

def dae42_3(d, ready):
    global c3
    global z3
    z3 -= 1
    if z3:
        c3 = measure(d)
        ae42_3(ready)
    else:
        c3 = -1

def dcur_ae42_3(ready):
    global c3
    global z3
    z3 -= 1
    if z3:
        c3 = measure()
        ae42_3(ready)
    else:
        c3 = -1

def inc_ae42_3(col, ready):
    global c3
    global z3
    z3 += 1
    c3 = col
    ae42_3(ready)

def ae42_4(ready):
    if c10 == c4:
        if z4 > z10:
            ready.append((5, 11, North, v42_4_0, dcur_4, dae42_10, inc_ae42_10))
        elif z10 > z4:
            ready.append((11, 5, South, v42_10_2, dcur_10, dae42_4, inc_ae42_4))
    if c5 == c4:
        if z4 > z5:
            ready.append((5, 6, East, v42_4_1, dcur_4, dae42_5, inc_ae42_5))
        elif z5 > z4:
            ready.append((6, 5, West, v42_5_3, dcur_5, dae42_4, inc_ae42_4))
    if c3 == c4:
        if z4 > z3:
            ready.append((5, 4, West, v42_4_3, dcur_4, dae42_3, inc_ae42_3))
        elif z3 > z4:
            ready.append((4, 5, East, v42_3_1, dcur_3, dae42_4, inc_ae42_4))

def dae42_4(d, ready):
    global c4
    global z4
    z4 -= 1
    if z4:
        c4 = measure(d)
        ae42_4(ready)
    else:
        c4 = -1

def dcur_ae42_4(ready):
    global c4
    global z4
    z4 -= 1
    if z4:
        c4 = measure()
        ae42_4(ready)
    else:
        c4 = -1

def inc_ae42_4(col, ready):
    global c4
    global z4
    z4 += 1
    c4 = col
    ae42_4(ready)

def ae42_5(ready):
    if c11 == c5:
        if z5 > z11:
            ready.append((6, 12, North, v42_5_0, dcur_5, dae42_11, inc_ae42_11))
        elif z11 > z5:
            ready.append((12, 6, South, v42_11_2, dcur_11, dae42_5, inc_ae42_5))
    if c4 == c5:
        if z5 > z4:
            ready.append((6, 5, West, v42_5_3, dcur_5, dae42_4, inc_ae42_4))
        elif z4 > z5:
            ready.append((5, 6, East, v42_4_1, dcur_4, dae42_5, inc_ae42_5))

def dae42_5(d, ready):
    global c5
    global z5
    z5 -= 1
    if z5:
        c5 = measure(d)
        ae42_5(ready)
    else:
        c5 = -1

def dcur_ae42_5(ready):
    global c5
    global z5
    z5 -= 1
    if z5:
        c5 = measure()
        ae42_5(ready)
    else:
        c5 = -1

def inc_ae42_5(col, ready):
    global c5
    global z5
    z5 += 1
    c5 = col
    ae42_5(ready)

def ae42_6(ready):
    if c12 == c6:
        if z6 > z12:
            ready.append((7, 13, North, v42_6_0, dcur_6, dae42_12, inc_ae42_12))
        elif z12 > z6:
            ready.append((13, 7, South, v42_12_2, dcur_12, dae42_6, inc_ae42_6))
    if c7 == c6:
        if z6 > z7:
            ready.append((7, 8, East, v42_6_1, dcur_6, dae42_7, inc_ae42_7))
        elif z7 > z6:
            ready.append((8, 7, West, v42_7_3, dcur_7, dae42_6, inc_ae42_6))
    if c0 == c6:
        if z6 > z0:
            ready.append((7, 1, South, v42_6_2, dcur_6, dae42_0, inc_ae42_0))
        elif z0 > z6:
            ready.append((1, 7, North, v42_0_0, dcur_0, dae42_6, inc_ae42_6))

def dae42_6(d, ready):
    global c6
    global z6
    z6 -= 1
    if z6:
        c6 = measure(d)
        ae42_6(ready)
    else:
        c6 = -1

def dcur_ae42_6(ready):
    global c6
    global z6
    z6 -= 1
    if z6:
        c6 = measure()
        ae42_6(ready)
    else:
        c6 = -1

def inc_ae42_6(col, ready):
    global c6
    global z6
    z6 += 1
    c6 = col
    ae42_6(ready)

def ae42_7(ready):
    if c13 == c7:
        if z7 > z13:
            ready.append((8, 14, North, v42_7_0, dcur_7, dae42_13, inc_ae42_13))
        elif z13 > z7:
            ready.append((14, 8, South, v42_13_2, dcur_13, dae42_7, inc_ae42_7))
    if c8 == c7:
        if z7 > z8:
            ready.append((8, 9, East, v42_7_1, dcur_7, dae42_8, inc_ae42_8))
        elif z8 > z7:
            ready.append((9, 8, West, v42_8_3, dcur_8, dae42_7, inc_ae42_7))
    if c1 == c7:
        if z7 > z1:
            ready.append((8, 2, South, v42_7_2, dcur_7, dae42_1, inc_ae42_1))
        elif z1 > z7:
            ready.append((2, 8, North, v42_1_0, dcur_1, dae42_7, inc_ae42_7))
    if c6 == c7:
        if z7 > z6:
            ready.append((8, 7, West, v42_7_3, dcur_7, dae42_6, inc_ae42_6))
        elif z6 > z7:
            ready.append((7, 8, East, v42_6_1, dcur_6, dae42_7, inc_ae42_7))

def dae42_7(d, ready):
    global c7
    global z7
    z7 -= 1
    if z7:
        c7 = measure(d)
        ae42_7(ready)
    else:
        c7 = -1

def dcur_ae42_7(ready):
    global c7
    global z7
    z7 -= 1
    if z7:
        c7 = measure()
        ae42_7(ready)
    else:
        c7 = -1

def inc_ae42_7(col, ready):
    global c7
    global z7
    z7 += 1
    c7 = col
    ae42_7(ready)

def ae42_8(ready):
    if c14 == c8:
        if z8 > z14:
            ready.append((9, 15, North, v42_8_0, dcur_8, dae42_14, inc_ae42_14))
        elif z14 > z8:
            ready.append((15, 9, South, v42_14_2, dcur_14, dae42_8, inc_ae42_8))
    if c9 == c8:
        if z8 > z9:
            ready.append((9, 10, East, v42_8_1, dcur_8, dae42_9, inc_ae42_9))
        elif z9 > z8:
            ready.append((10, 9, West, v42_9_3, dcur_9, dae42_8, inc_ae42_8))
    if c2 == c8:
        if z8 > z2:
            ready.append((9, 3, South, v42_8_2, dcur_8, dae42_2, inc_ae42_2))
        elif z2 > z8:
            ready.append((3, 9, North, v42_2_0, dcur_2, dae42_8, inc_ae42_8))
    if c7 == c8:
        if z8 > z7:
            ready.append((9, 8, West, v42_8_3, dcur_8, dae42_7, inc_ae42_7))
        elif z7 > z8:
            ready.append((8, 9, East, v42_7_1, dcur_7, dae42_8, inc_ae42_8))

def dae42_8(d, ready):
    global c8
    global z8
    z8 -= 1
    if z8:
        c8 = measure(d)
        ae42_8(ready)
    else:
        c8 = -1

def dcur_ae42_8(ready):
    global c8
    global z8
    z8 -= 1
    if z8:
        c8 = measure()
        ae42_8(ready)
    else:
        c8 = -1

def inc_ae42_8(col, ready):
    global c8
    global z8
    z8 += 1
    c8 = col
    ae42_8(ready)

def ae42_9(ready):
    if c15 == c9:
        if z9 > z15:
            ready.append((10, 16, North, v42_9_0, dcur_9, dae42_15, inc_ae42_15))
        elif z15 > z9:
            ready.append((16, 10, South, v42_15_2, dcur_15, dae42_9, inc_ae42_9))
    if c10 == c9:
        if z9 > z10:
            ready.append((10, 11, East, v42_9_1, dcur_9, dae42_10, inc_ae42_10))
        elif z10 > z9:
            ready.append((11, 10, West, v42_10_3, dcur_10, dae42_9, inc_ae42_9))
    if c3 == c9:
        if z9 > z3:
            ready.append((10, 4, South, v42_9_2, dcur_9, dae42_3, inc_ae42_3))
        elif z3 > z9:
            ready.append((4, 10, North, v42_3_0, dcur_3, dae42_9, inc_ae42_9))
    if c8 == c9:
        if z9 > z8:
            ready.append((10, 9, West, v42_9_3, dcur_9, dae42_8, inc_ae42_8))
        elif z8 > z9:
            ready.append((9, 10, East, v42_8_1, dcur_8, dae42_9, inc_ae42_9))

def dae42_9(d, ready):
    global c9
    global z9
    z9 -= 1
    if z9:
        c9 = measure(d)
        ae42_9(ready)
    else:
        c9 = -1

def dcur_ae42_9(ready):
    global c9
    global z9
    z9 -= 1
    if z9:
        c9 = measure()
        ae42_9(ready)
    else:
        c9 = -1

def inc_ae42_9(col, ready):
    global c9
    global z9
    z9 += 1
    c9 = col
    ae42_9(ready)

def ae42_10(ready):
    if c16 == c10:
        if z10 > z16:
            ready.append((11, 17, North, v42_10_0, dcur_10, dae42_16, inc_ae42_16))
        elif z16 > z10:
            ready.append((17, 11, South, v42_16_2, dcur_16, dae42_10, inc_ae42_10))
    if c11 == c10:
        if z10 > z11:
            ready.append((11, 12, East, v42_10_1, dcur_10, dae42_11, inc_ae42_11))
        elif z11 > z10:
            ready.append((12, 11, West, v42_11_3, dcur_11, dae42_10, inc_ae42_10))
    if c4 == c10:
        if z10 > z4:
            ready.append((11, 5, South, v42_10_2, dcur_10, dae42_4, inc_ae42_4))
        elif z4 > z10:
            ready.append((5, 11, North, v42_4_0, dcur_4, dae42_10, inc_ae42_10))
    if c9 == c10:
        if z10 > z9:
            ready.append((11, 10, West, v42_10_3, dcur_10, dae42_9, inc_ae42_9))
        elif z9 > z10:
            ready.append((10, 11, East, v42_9_1, dcur_9, dae42_10, inc_ae42_10))

def dae42_10(d, ready):
    global c10
    global z10
    z10 -= 1
    if z10:
        c10 = measure(d)
        ae42_10(ready)
    else:
        c10 = -1

def dcur_ae42_10(ready):
    global c10
    global z10
    z10 -= 1
    if z10:
        c10 = measure()
        ae42_10(ready)
    else:
        c10 = -1

def inc_ae42_10(col, ready):
    global c10
    global z10
    z10 += 1
    c10 = col
    ae42_10(ready)

def ae42_11(ready):
    if c17 == c11:
        if z11 > z17:
            ready.append((12, 18, North, v42_11_0, dcur_11, dae42_17, inc_ae42_17))
        elif z17 > z11:
            ready.append((18, 12, South, v42_17_2, dcur_17, dae42_11, inc_ae42_11))
    if c5 == c11:
        if z11 > z5:
            ready.append((12, 6, South, v42_11_2, dcur_11, dae42_5, inc_ae42_5))
        elif z5 > z11:
            ready.append((6, 12, North, v42_5_0, dcur_5, dae42_11, inc_ae42_11))
    if c10 == c11:
        if z11 > z10:
            ready.append((12, 11, West, v42_11_3, dcur_11, dae42_10, inc_ae42_10))
        elif z10 > z11:
            ready.append((11, 12, East, v42_10_1, dcur_10, dae42_11, inc_ae42_11))

def dae42_11(d, ready):
    global c11
    global z11
    z11 -= 1
    if z11:
        c11 = measure(d)
        ae42_11(ready)
    else:
        c11 = -1

def dcur_ae42_11(ready):
    global c11
    global z11
    z11 -= 1
    if z11:
        c11 = measure()
        ae42_11(ready)
    else:
        c11 = -1

def inc_ae42_11(col, ready):
    global c11
    global z11
    z11 += 1
    c11 = col
    ae42_11(ready)

def ae42_12(ready):
    if c18 == c12:
        if z12 > z18:
            ready.append((13, 19, North, v42_12_0, dcur_12, dae42_18, inc_ae42_18))
        elif z18 > z12:
            ready.append((19, 13, South, v42_18_2, dcur_18, dae42_12, inc_ae42_12))
    if c13 == c12:
        if z12 > z13:
            ready.append((13, 14, East, v42_12_1, dcur_12, dae42_13, inc_ae42_13))
        elif z13 > z12:
            ready.append((14, 13, West, v42_13_3, dcur_13, dae42_12, inc_ae42_12))
    if c6 == c12:
        if z12 > z6:
            ready.append((13, 7, South, v42_12_2, dcur_12, dae42_6, inc_ae42_6))
        elif z6 > z12:
            ready.append((7, 13, North, v42_6_0, dcur_6, dae42_12, inc_ae42_12))

def dae42_12(d, ready):
    global c12
    global z12
    z12 -= 1
    if z12:
        c12 = measure(d)
        ae42_12(ready)
    else:
        c12 = -1

def dcur_ae42_12(ready):
    global c12
    global z12
    z12 -= 1
    if z12:
        c12 = measure()
        ae42_12(ready)
    else:
        c12 = -1

def inc_ae42_12(col, ready):
    global c12
    global z12
    z12 += 1
    c12 = col
    ae42_12(ready)

def ae42_13(ready):
    if c19 == c13:
        if z13 > z19:
            ready.append((14, 20, North, v42_13_0, dcur_13, dae42_19, inc_ae42_19))
        elif z19 > z13:
            ready.append((20, 14, South, v42_19_2, dcur_19, dae42_13, inc_ae42_13))
    if c14 == c13:
        if z13 > z14:
            ready.append((14, 15, East, v42_13_1, dcur_13, dae42_14, inc_ae42_14))
        elif z14 > z13:
            ready.append((15, 14, West, v42_14_3, dcur_14, dae42_13, inc_ae42_13))
    if c7 == c13:
        if z13 > z7:
            ready.append((14, 8, South, v42_13_2, dcur_13, dae42_7, inc_ae42_7))
        elif z7 > z13:
            ready.append((8, 14, North, v42_7_0, dcur_7, dae42_13, inc_ae42_13))
    if c12 == c13:
        if z13 > z12:
            ready.append((14, 13, West, v42_13_3, dcur_13, dae42_12, inc_ae42_12))
        elif z12 > z13:
            ready.append((13, 14, East, v42_12_1, dcur_12, dae42_13, inc_ae42_13))

def dae42_13(d, ready):
    global c13
    global z13
    z13 -= 1
    if z13:
        c13 = measure(d)
        ae42_13(ready)
    else:
        c13 = -1

def dcur_ae42_13(ready):
    global c13
    global z13
    z13 -= 1
    if z13:
        c13 = measure()
        ae42_13(ready)
    else:
        c13 = -1

def inc_ae42_13(col, ready):
    global c13
    global z13
    z13 += 1
    c13 = col
    ae42_13(ready)

def ae42_14(ready):
    if c20 == c14:
        if z14 > z20:
            ready.append((15, 21, North, v42_14_0, dcur_14, dae42_20, inc_ae42_20))
        elif z20 > z14:
            ready.append((21, 15, South, v42_20_2, dcur_20, dae42_14, inc_ae42_14))
    if c15 == c14:
        if z14 > z15:
            ready.append((15, 16, East, v42_14_1, dcur_14, dae42_15, inc_ae42_15))
        elif z15 > z14:
            ready.append((16, 15, West, v42_15_3, dcur_15, dae42_14, inc_ae42_14))
    if c8 == c14:
        if z14 > z8:
            ready.append((15, 9, South, v42_14_2, dcur_14, dae42_8, inc_ae42_8))
        elif z8 > z14:
            ready.append((9, 15, North, v42_8_0, dcur_8, dae42_14, inc_ae42_14))
    if c13 == c14:
        if z14 > z13:
            ready.append((15, 14, West, v42_14_3, dcur_14, dae42_13, inc_ae42_13))
        elif z13 > z14:
            ready.append((14, 15, East, v42_13_1, dcur_13, dae42_14, inc_ae42_14))

def dae42_14(d, ready):
    global c14
    global z14
    z14 -= 1
    if z14:
        c14 = measure(d)
        ae42_14(ready)
    else:
        c14 = -1

def dcur_ae42_14(ready):
    global c14
    global z14
    z14 -= 1
    if z14:
        c14 = measure()
        ae42_14(ready)
    else:
        c14 = -1

def inc_ae42_14(col, ready):
    global c14
    global z14
    z14 += 1
    c14 = col
    ae42_14(ready)

def ae42_15(ready):
    if c21 == c15:
        if z15 > z21:
            ready.append((16, 22, North, v42_15_0, dcur_15, dae42_21, inc_ae42_21))
        elif z21 > z15:
            ready.append((22, 16, South, v42_21_2, dcur_21, dae42_15, inc_ae42_15))
    if c16 == c15:
        if z15 > z16:
            ready.append((16, 17, East, v42_15_1, dcur_15, dae42_16, inc_ae42_16))
        elif z16 > z15:
            ready.append((17, 16, West, v42_16_3, dcur_16, dae42_15, inc_ae42_15))
    if c9 == c15:
        if z15 > z9:
            ready.append((16, 10, South, v42_15_2, dcur_15, dae42_9, inc_ae42_9))
        elif z9 > z15:
            ready.append((10, 16, North, v42_9_0, dcur_9, dae42_15, inc_ae42_15))
    if c14 == c15:
        if z15 > z14:
            ready.append((16, 15, West, v42_15_3, dcur_15, dae42_14, inc_ae42_14))
        elif z14 > z15:
            ready.append((15, 16, East, v42_14_1, dcur_14, dae42_15, inc_ae42_15))

def dae42_15(d, ready):
    global c15
    global z15
    z15 -= 1
    if z15:
        c15 = measure(d)
        ae42_15(ready)
    else:
        c15 = -1

def dcur_ae42_15(ready):
    global c15
    global z15
    z15 -= 1
    if z15:
        c15 = measure()
        ae42_15(ready)
    else:
        c15 = -1

def inc_ae42_15(col, ready):
    global c15
    global z15
    z15 += 1
    c15 = col
    ae42_15(ready)

def ae42_16(ready):
    if c22 == c16:
        if z16 > z22:
            ready.append((17, 23, North, v42_16_0, dcur_16, dae42_22, inc_ae42_22))
        elif z22 > z16:
            ready.append((23, 17, South, v42_22_2, dcur_22, dae42_16, inc_ae42_16))
    if c17 == c16:
        if z16 > z17:
            ready.append((17, 18, East, v42_16_1, dcur_16, dae42_17, inc_ae42_17))
        elif z17 > z16:
            ready.append((18, 17, West, v42_17_3, dcur_17, dae42_16, inc_ae42_16))
    if c10 == c16:
        if z16 > z10:
            ready.append((17, 11, South, v42_16_2, dcur_16, dae42_10, inc_ae42_10))
        elif z10 > z16:
            ready.append((11, 17, North, v42_10_0, dcur_10, dae42_16, inc_ae42_16))
    if c15 == c16:
        if z16 > z15:
            ready.append((17, 16, West, v42_16_3, dcur_16, dae42_15, inc_ae42_15))
        elif z15 > z16:
            ready.append((16, 17, East, v42_15_1, dcur_15, dae42_16, inc_ae42_16))

def dae42_16(d, ready):
    global c16
    global z16
    z16 -= 1
    if z16:
        c16 = measure(d)
        ae42_16(ready)
    else:
        c16 = -1

def dcur_ae42_16(ready):
    global c16
    global z16
    z16 -= 1
    if z16:
        c16 = measure()
        ae42_16(ready)
    else:
        c16 = -1

def inc_ae42_16(col, ready):
    global c16
    global z16
    z16 += 1
    c16 = col
    ae42_16(ready)

def ae42_17(ready):
    if c23 == c17:
        if z17 > z23:
            ready.append((18, 24, North, v42_17_0, dcur_17, dae42_23, inc_ae42_23))
        elif z23 > z17:
            ready.append((24, 18, South, v42_23_2, dcur_23, dae42_17, inc_ae42_17))
    if c11 == c17:
        if z17 > z11:
            ready.append((18, 12, South, v42_17_2, dcur_17, dae42_11, inc_ae42_11))
        elif z11 > z17:
            ready.append((12, 18, North, v42_11_0, dcur_11, dae42_17, inc_ae42_17))
    if c16 == c17:
        if z17 > z16:
            ready.append((18, 17, West, v42_17_3, dcur_17, dae42_16, inc_ae42_16))
        elif z16 > z17:
            ready.append((17, 18, East, v42_16_1, dcur_16, dae42_17, inc_ae42_17))

def dae42_17(d, ready):
    global c17
    global z17
    z17 -= 1
    if z17:
        c17 = measure(d)
        ae42_17(ready)
    else:
        c17 = -1

def dcur_ae42_17(ready):
    global c17
    global z17
    z17 -= 1
    if z17:
        c17 = measure()
        ae42_17(ready)
    else:
        c17 = -1

def inc_ae42_17(col, ready):
    global c17
    global z17
    z17 += 1
    c17 = col
    ae42_17(ready)

def ae42_18(ready):
    if c24 == c18:
        if z18 > z24:
            ready.append((19, 25, North, v42_18_0, dcur_18, dae42_24, inc_ae42_24))
        elif z24 > z18:
            ready.append((25, 19, South, v42_24_2, dcur_24, dae42_18, inc_ae42_18))
    if c19 == c18:
        if z18 > z19:
            ready.append((19, 20, East, v42_18_1, dcur_18, dae42_19, inc_ae42_19))
        elif z19 > z18:
            ready.append((20, 19, West, v42_19_3, dcur_19, dae42_18, inc_ae42_18))
    if c12 == c18:
        if z18 > z12:
            ready.append((19, 13, South, v42_18_2, dcur_18, dae42_12, inc_ae42_12))
        elif z12 > z18:
            ready.append((13, 19, North, v42_12_0, dcur_12, dae42_18, inc_ae42_18))

def dae42_18(d, ready):
    global c18
    global z18
    z18 -= 1
    if z18:
        c18 = measure(d)
        ae42_18(ready)
    else:
        c18 = -1

def dcur_ae42_18(ready):
    global c18
    global z18
    z18 -= 1
    if z18:
        c18 = measure()
        ae42_18(ready)
    else:
        c18 = -1

def inc_ae42_18(col, ready):
    global c18
    global z18
    z18 += 1
    c18 = col
    ae42_18(ready)

def ae42_19(ready):
    if c25 == c19:
        if z19 > z25:
            ready.append((20, 26, North, v42_19_0, dcur_19, dae42_25, inc_ae42_25))
        elif z25 > z19:
            ready.append((26, 20, South, v42_25_2, dcur_25, dae42_19, inc_ae42_19))
    if c20 == c19:
        if z19 > z20:
            ready.append((20, 21, East, v42_19_1, dcur_19, dae42_20, inc_ae42_20))
        elif z20 > z19:
            ready.append((21, 20, West, v42_20_3, dcur_20, dae42_19, inc_ae42_19))
    if c13 == c19:
        if z19 > z13:
            ready.append((20, 14, South, v42_19_2, dcur_19, dae42_13, inc_ae42_13))
        elif z13 > z19:
            ready.append((14, 20, North, v42_13_0, dcur_13, dae42_19, inc_ae42_19))
    if c18 == c19:
        if z19 > z18:
            ready.append((20, 19, West, v42_19_3, dcur_19, dae42_18, inc_ae42_18))
        elif z18 > z19:
            ready.append((19, 20, East, v42_18_1, dcur_18, dae42_19, inc_ae42_19))

def dae42_19(d, ready):
    global c19
    global z19
    z19 -= 1
    if z19:
        c19 = measure(d)
        ae42_19(ready)
    else:
        c19 = -1

def dcur_ae42_19(ready):
    global c19
    global z19
    z19 -= 1
    if z19:
        c19 = measure()
        ae42_19(ready)
    else:
        c19 = -1

def inc_ae42_19(col, ready):
    global c19
    global z19
    z19 += 1
    c19 = col
    ae42_19(ready)

def ae42_20(ready):
    if c26 == c20:
        if z20 > z26:
            ready.append((21, 27, North, v42_20_0, dcur_20, dae42_26, inc_ae42_26))
        elif z26 > z20:
            ready.append((27, 21, South, v42_26_2, dcur_26, dae42_20, inc_ae42_20))
    if c21 == c20:
        if z20 > z21:
            ready.append((21, 22, East, v42_20_1, dcur_20, dae42_21, inc_ae42_21))
        elif z21 > z20:
            ready.append((22, 21, West, v42_21_3, dcur_21, dae42_20, inc_ae42_20))
    if c14 == c20:
        if z20 > z14:
            ready.append((21, 15, South, v42_20_2, dcur_20, dae42_14, inc_ae42_14))
        elif z14 > z20:
            ready.append((15, 21, North, v42_14_0, dcur_14, dae42_20, inc_ae42_20))
    if c19 == c20:
        if z20 > z19:
            ready.append((21, 20, West, v42_20_3, dcur_20, dae42_19, inc_ae42_19))
        elif z19 > z20:
            ready.append((20, 21, East, v42_19_1, dcur_19, dae42_20, inc_ae42_20))

def dae42_20(d, ready):
    global c20
    global z20
    z20 -= 1
    if z20:
        c20 = measure(d)
        ae42_20(ready)
    else:
        c20 = -1

def dcur_ae42_20(ready):
    global c20
    global z20
    z20 -= 1
    if z20:
        c20 = measure()
        ae42_20(ready)
    else:
        c20 = -1

def inc_ae42_20(col, ready):
    global c20
    global z20
    z20 += 1
    c20 = col
    ae42_20(ready)

def ae42_21(ready):
    if c27 == c21:
        if z21 > z27:
            ready.append((22, 28, North, v42_21_0, dcur_21, dae42_27, inc_ae42_27))
        elif z27 > z21:
            ready.append((28, 22, South, v42_27_2, dcur_27, dae42_21, inc_ae42_21))
    if c22 == c21:
        if z21 > z22:
            ready.append((22, 23, East, v42_21_1, dcur_21, dae42_22, inc_ae42_22))
        elif z22 > z21:
            ready.append((23, 22, West, v42_22_3, dcur_22, dae42_21, inc_ae42_21))
    if c15 == c21:
        if z21 > z15:
            ready.append((22, 16, South, v42_21_2, dcur_21, dae42_15, inc_ae42_15))
        elif z15 > z21:
            ready.append((16, 22, North, v42_15_0, dcur_15, dae42_21, inc_ae42_21))
    if c20 == c21:
        if z21 > z20:
            ready.append((22, 21, West, v42_21_3, dcur_21, dae42_20, inc_ae42_20))
        elif z20 > z21:
            ready.append((21, 22, East, v42_20_1, dcur_20, dae42_21, inc_ae42_21))

def dae42_21(d, ready):
    global c21
    global z21
    z21 -= 1
    if z21:
        c21 = measure(d)
        ae42_21(ready)
    else:
        c21 = -1

def dcur_ae42_21(ready):
    global c21
    global z21
    z21 -= 1
    if z21:
        c21 = measure()
        ae42_21(ready)
    else:
        c21 = -1

def inc_ae42_21(col, ready):
    global c21
    global z21
    z21 += 1
    c21 = col
    ae42_21(ready)

def ae42_22(ready):
    if c28 == c22:
        if z22 > z28:
            ready.append((23, 29, North, v42_22_0, dcur_22, dae42_28, inc_ae42_28))
        elif z28 > z22:
            ready.append((29, 23, South, v42_28_2, dcur_28, dae42_22, inc_ae42_22))
    if c23 == c22:
        if z22 > z23:
            ready.append((23, 24, East, v42_22_1, dcur_22, dae42_23, inc_ae42_23))
        elif z23 > z22:
            ready.append((24, 23, West, v42_23_3, dcur_23, dae42_22, inc_ae42_22))
    if c16 == c22:
        if z22 > z16:
            ready.append((23, 17, South, v42_22_2, dcur_22, dae42_16, inc_ae42_16))
        elif z16 > z22:
            ready.append((17, 23, North, v42_16_0, dcur_16, dae42_22, inc_ae42_22))
    if c21 == c22:
        if z22 > z21:
            ready.append((23, 22, West, v42_22_3, dcur_22, dae42_21, inc_ae42_21))
        elif z21 > z22:
            ready.append((22, 23, East, v42_21_1, dcur_21, dae42_22, inc_ae42_22))

def dae42_22(d, ready):
    global c22
    global z22
    z22 -= 1
    if z22:
        c22 = measure(d)
        ae42_22(ready)
    else:
        c22 = -1

def dcur_ae42_22(ready):
    global c22
    global z22
    z22 -= 1
    if z22:
        c22 = measure()
        ae42_22(ready)
    else:
        c22 = -1

def inc_ae42_22(col, ready):
    global c22
    global z22
    z22 += 1
    c22 = col
    ae42_22(ready)

def ae42_23(ready):
    if c29 == c23:
        if z23 > z29:
            ready.append((24, 30, North, v42_23_0, dcur_23, dae42_29, inc_ae42_29))
        elif z29 > z23:
            ready.append((30, 24, South, v42_29_2, dcur_29, dae42_23, inc_ae42_23))
    if c17 == c23:
        if z23 > z17:
            ready.append((24, 18, South, v42_23_2, dcur_23, dae42_17, inc_ae42_17))
        elif z17 > z23:
            ready.append((18, 24, North, v42_17_0, dcur_17, dae42_23, inc_ae42_23))
    if c22 == c23:
        if z23 > z22:
            ready.append((24, 23, West, v42_23_3, dcur_23, dae42_22, inc_ae42_22))
        elif z22 > z23:
            ready.append((23, 24, East, v42_22_1, dcur_22, dae42_23, inc_ae42_23))

def dae42_23(d, ready):
    global c23
    global z23
    z23 -= 1
    if z23:
        c23 = measure(d)
        ae42_23(ready)
    else:
        c23 = -1

def dcur_ae42_23(ready):
    global c23
    global z23
    z23 -= 1
    if z23:
        c23 = measure()
        ae42_23(ready)
    else:
        c23 = -1

def inc_ae42_23(col, ready):
    global c23
    global z23
    z23 += 1
    c23 = col
    ae42_23(ready)

def ae42_24(ready):
    if c30 == c24:
        if z24 > z30:
            ready.append((25, 31, North, v42_24_0, dcur_24, dae42_30, inc_ae42_30))
        elif z30 > z24:
            ready.append((31, 25, South, v42_30_2, dcur_30, dae42_24, inc_ae42_24))
    if c25 == c24:
        if z24 > z25:
            ready.append((25, 26, East, v42_24_1, dcur_24, dae42_25, inc_ae42_25))
        elif z25 > z24:
            ready.append((26, 25, West, v42_25_3, dcur_25, dae42_24, inc_ae42_24))
    if c18 == c24:
        if z24 > z18:
            ready.append((25, 19, South, v42_24_2, dcur_24, dae42_18, inc_ae42_18))
        elif z18 > z24:
            ready.append((19, 25, North, v42_18_0, dcur_18, dae42_24, inc_ae42_24))

def dae42_24(d, ready):
    global c24
    global z24
    z24 -= 1
    if z24:
        c24 = measure(d)
        ae42_24(ready)
    else:
        c24 = -1

def dcur_ae42_24(ready):
    global c24
    global z24
    z24 -= 1
    if z24:
        c24 = measure()
        ae42_24(ready)
    else:
        c24 = -1

def inc_ae42_24(col, ready):
    global c24
    global z24
    z24 += 1
    c24 = col
    ae42_24(ready)

def ae42_25(ready):
    if c31 == c25:
        if z25 > z31:
            ready.append((26, 32, North, v42_25_0, dcur_25, dae42_31, inc_ae42_31))
        elif z31 > z25:
            ready.append((32, 26, South, v42_31_2, dcur_31, dae42_25, inc_ae42_25))
    if c26 == c25:
        if z25 > z26:
            ready.append((26, 27, East, v42_25_1, dcur_25, dae42_26, inc_ae42_26))
        elif z26 > z25:
            ready.append((27, 26, West, v42_26_3, dcur_26, dae42_25, inc_ae42_25))
    if c19 == c25:
        if z25 > z19:
            ready.append((26, 20, South, v42_25_2, dcur_25, dae42_19, inc_ae42_19))
        elif z19 > z25:
            ready.append((20, 26, North, v42_19_0, dcur_19, dae42_25, inc_ae42_25))
    if c24 == c25:
        if z25 > z24:
            ready.append((26, 25, West, v42_25_3, dcur_25, dae42_24, inc_ae42_24))
        elif z24 > z25:
            ready.append((25, 26, East, v42_24_1, dcur_24, dae42_25, inc_ae42_25))

def dae42_25(d, ready):
    global c25
    global z25
    z25 -= 1
    if z25:
        c25 = measure(d)
        ae42_25(ready)
    else:
        c25 = -1

def dcur_ae42_25(ready):
    global c25
    global z25
    z25 -= 1
    if z25:
        c25 = measure()
        ae42_25(ready)
    else:
        c25 = -1

def inc_ae42_25(col, ready):
    global c25
    global z25
    z25 += 1
    c25 = col
    ae42_25(ready)

def ae42_26(ready):
    if c32 == c26:
        if z26 > z32:
            ready.append((27, 33, North, v42_26_0, dcur_26, dae42_32, inc_ae42_32))
        elif z32 > z26:
            ready.append((33, 27, South, v42_32_2, dcur_32, dae42_26, inc_ae42_26))
    if c27 == c26:
        if z26 > z27:
            ready.append((27, 28, East, v42_26_1, dcur_26, dae42_27, inc_ae42_27))
        elif z27 > z26:
            ready.append((28, 27, West, v42_27_3, dcur_27, dae42_26, inc_ae42_26))
    if c20 == c26:
        if z26 > z20:
            ready.append((27, 21, South, v42_26_2, dcur_26, dae42_20, inc_ae42_20))
        elif z20 > z26:
            ready.append((21, 27, North, v42_20_0, dcur_20, dae42_26, inc_ae42_26))
    if c25 == c26:
        if z26 > z25:
            ready.append((27, 26, West, v42_26_3, dcur_26, dae42_25, inc_ae42_25))
        elif z25 > z26:
            ready.append((26, 27, East, v42_25_1, dcur_25, dae42_26, inc_ae42_26))

def dae42_26(d, ready):
    global c26
    global z26
    z26 -= 1
    if z26:
        c26 = measure(d)
        ae42_26(ready)
    else:
        c26 = -1

def dcur_ae42_26(ready):
    global c26
    global z26
    z26 -= 1
    if z26:
        c26 = measure()
        ae42_26(ready)
    else:
        c26 = -1

def inc_ae42_26(col, ready):
    global c26
    global z26
    z26 += 1
    c26 = col
    ae42_26(ready)

def ae42_27(ready):
    if c33 == c27:
        if z27 > z33:
            ready.append((28, 34, North, v42_27_0, dcur_27, dae42_33, inc_ae42_33))
        elif z33 > z27:
            ready.append((34, 28, South, v42_33_2, dcur_33, dae42_27, inc_ae42_27))
    if c28 == c27:
        if z27 > z28:
            ready.append((28, 29, East, v42_27_1, dcur_27, dae42_28, inc_ae42_28))
        elif z28 > z27:
            ready.append((29, 28, West, v42_28_3, dcur_28, dae42_27, inc_ae42_27))
    if c21 == c27:
        if z27 > z21:
            ready.append((28, 22, South, v42_27_2, dcur_27, dae42_21, inc_ae42_21))
        elif z21 > z27:
            ready.append((22, 28, North, v42_21_0, dcur_21, dae42_27, inc_ae42_27))
    if c26 == c27:
        if z27 > z26:
            ready.append((28, 27, West, v42_27_3, dcur_27, dae42_26, inc_ae42_26))
        elif z26 > z27:
            ready.append((27, 28, East, v42_26_1, dcur_26, dae42_27, inc_ae42_27))

def dae42_27(d, ready):
    global c27
    global z27
    z27 -= 1
    if z27:
        c27 = measure(d)
        ae42_27(ready)
    else:
        c27 = -1

def dcur_ae42_27(ready):
    global c27
    global z27
    z27 -= 1
    if z27:
        c27 = measure()
        ae42_27(ready)
    else:
        c27 = -1

def inc_ae42_27(col, ready):
    global c27
    global z27
    z27 += 1
    c27 = col
    ae42_27(ready)

def ae42_28(ready):
    if c34 == c28:
        if z28 > z34:
            ready.append((29, 35, North, v42_28_0, dcur_28, dae42_34, inc_ae42_34))
        elif z34 > z28:
            ready.append((35, 29, South, v42_34_2, dcur_34, dae42_28, inc_ae42_28))
    if c29 == c28:
        if z28 > z29:
            ready.append((29, 30, East, v42_28_1, dcur_28, dae42_29, inc_ae42_29))
        elif z29 > z28:
            ready.append((30, 29, West, v42_29_3, dcur_29, dae42_28, inc_ae42_28))
    if c22 == c28:
        if z28 > z22:
            ready.append((29, 23, South, v42_28_2, dcur_28, dae42_22, inc_ae42_22))
        elif z22 > z28:
            ready.append((23, 29, North, v42_22_0, dcur_22, dae42_28, inc_ae42_28))
    if c27 == c28:
        if z28 > z27:
            ready.append((29, 28, West, v42_28_3, dcur_28, dae42_27, inc_ae42_27))
        elif z27 > z28:
            ready.append((28, 29, East, v42_27_1, dcur_27, dae42_28, inc_ae42_28))

def dae42_28(d, ready):
    global c28
    global z28
    z28 -= 1
    if z28:
        c28 = measure(d)
        ae42_28(ready)
    else:
        c28 = -1

def dcur_ae42_28(ready):
    global c28
    global z28
    z28 -= 1
    if z28:
        c28 = measure()
        ae42_28(ready)
    else:
        c28 = -1

def inc_ae42_28(col, ready):
    global c28
    global z28
    z28 += 1
    c28 = col
    ae42_28(ready)

def ae42_29(ready):
    if c35 == c29:
        if z29 > z35:
            ready.append((30, 36, North, v42_29_0, dcur_29, dae42_35, inc_ae42_35))
        elif z35 > z29:
            ready.append((36, 30, South, v42_35_2, dcur_35, dae42_29, inc_ae42_29))
    if c23 == c29:
        if z29 > z23:
            ready.append((30, 24, South, v42_29_2, dcur_29, dae42_23, inc_ae42_23))
        elif z23 > z29:
            ready.append((24, 30, North, v42_23_0, dcur_23, dae42_29, inc_ae42_29))
    if c28 == c29:
        if z29 > z28:
            ready.append((30, 29, West, v42_29_3, dcur_29, dae42_28, inc_ae42_28))
        elif z28 > z29:
            ready.append((29, 30, East, v42_28_1, dcur_28, dae42_29, inc_ae42_29))

def dae42_29(d, ready):
    global c29
    global z29
    z29 -= 1
    if z29:
        c29 = measure(d)
        ae42_29(ready)
    else:
        c29 = -1

def dcur_ae42_29(ready):
    global c29
    global z29
    z29 -= 1
    if z29:
        c29 = measure()
        ae42_29(ready)
    else:
        c29 = -1

def inc_ae42_29(col, ready):
    global c29
    global z29
    z29 += 1
    c29 = col
    ae42_29(ready)

def ae42_30(ready):
    if c36 == c30:
        if z30 > z36:
            ready.append((31, 37, North, v42_30_0, dcur_30, dae42_36, inc_ae42_36))
        elif z36 > z30:
            ready.append((37, 31, South, v42_36_2, dcur_36, dae42_30, inc_ae42_30))
    if c31 == c30:
        if z30 > z31:
            ready.append((31, 32, East, v42_30_1, dcur_30, dae42_31, inc_ae42_31))
        elif z31 > z30:
            ready.append((32, 31, West, v42_31_3, dcur_31, dae42_30, inc_ae42_30))
    if c24 == c30:
        if z30 > z24:
            ready.append((31, 25, South, v42_30_2, dcur_30, dae42_24, inc_ae42_24))
        elif z24 > z30:
            ready.append((25, 31, North, v42_24_0, dcur_24, dae42_30, inc_ae42_30))

def dae42_30(d, ready):
    global c30
    global z30
    z30 -= 1
    if z30:
        c30 = measure(d)
        ae42_30(ready)
    else:
        c30 = -1

def dcur_ae42_30(ready):
    global c30
    global z30
    z30 -= 1
    if z30:
        c30 = measure()
        ae42_30(ready)
    else:
        c30 = -1

def inc_ae42_30(col, ready):
    global c30
    global z30
    z30 += 1
    c30 = col
    ae42_30(ready)

def ae42_31(ready):
    if c37 == c31:
        if z31 > z37:
            ready.append((32, 38, North, v42_31_0, dcur_31, dae42_37, inc_ae42_37))
        elif z37 > z31:
            ready.append((38, 32, South, v42_37_2, dcur_37, dae42_31, inc_ae42_31))
    if c32 == c31:
        if z31 > z32:
            ready.append((32, 33, East, v42_31_1, dcur_31, dae42_32, inc_ae42_32))
        elif z32 > z31:
            ready.append((33, 32, West, v42_32_3, dcur_32, dae42_31, inc_ae42_31))
    if c25 == c31:
        if z31 > z25:
            ready.append((32, 26, South, v42_31_2, dcur_31, dae42_25, inc_ae42_25))
        elif z25 > z31:
            ready.append((26, 32, North, v42_25_0, dcur_25, dae42_31, inc_ae42_31))
    if c30 == c31:
        if z31 > z30:
            ready.append((32, 31, West, v42_31_3, dcur_31, dae42_30, inc_ae42_30))
        elif z30 > z31:
            ready.append((31, 32, East, v42_30_1, dcur_30, dae42_31, inc_ae42_31))

def dae42_31(d, ready):
    global c31
    global z31
    z31 -= 1
    if z31:
        c31 = measure(d)
        ae42_31(ready)
    else:
        c31 = -1

def dcur_ae42_31(ready):
    global c31
    global z31
    z31 -= 1
    if z31:
        c31 = measure()
        ae42_31(ready)
    else:
        c31 = -1

def inc_ae42_31(col, ready):
    global c31
    global z31
    z31 += 1
    c31 = col
    ae42_31(ready)

def ae42_32(ready):
    if c38 == c32:
        if z32 > z38:
            ready.append((33, 39, North, v42_32_0, dcur_32, dae42_38, inc_ae42_38))
        elif z38 > z32:
            ready.append((39, 33, South, v42_38_2, dcur_38, dae42_32, inc_ae42_32))
    if c33 == c32:
        if z32 > z33:
            ready.append((33, 34, East, v42_32_1, dcur_32, dae42_33, inc_ae42_33))
        elif z33 > z32:
            ready.append((34, 33, West, v42_33_3, dcur_33, dae42_32, inc_ae42_32))
    if c26 == c32:
        if z32 > z26:
            ready.append((33, 27, South, v42_32_2, dcur_32, dae42_26, inc_ae42_26))
        elif z26 > z32:
            ready.append((27, 33, North, v42_26_0, dcur_26, dae42_32, inc_ae42_32))
    if c31 == c32:
        if z32 > z31:
            ready.append((33, 32, West, v42_32_3, dcur_32, dae42_31, inc_ae42_31))
        elif z31 > z32:
            ready.append((32, 33, East, v42_31_1, dcur_31, dae42_32, inc_ae42_32))

def dae42_32(d, ready):
    global c32
    global z32
    z32 -= 1
    if z32:
        c32 = measure(d)
        ae42_32(ready)
    else:
        c32 = -1

def dcur_ae42_32(ready):
    global c32
    global z32
    z32 -= 1
    if z32:
        c32 = measure()
        ae42_32(ready)
    else:
        c32 = -1

def inc_ae42_32(col, ready):
    global c32
    global z32
    z32 += 1
    c32 = col
    ae42_32(ready)

def ae42_33(ready):
    if c39 == c33:
        if z33 > z39:
            ready.append((34, 40, North, v42_33_0, dcur_33, dae42_39, inc_ae42_39))
        elif z39 > z33:
            ready.append((40, 34, South, v42_39_2, dcur_39, dae42_33, inc_ae42_33))
    if c34 == c33:
        if z33 > z34:
            ready.append((34, 35, East, v42_33_1, dcur_33, dae42_34, inc_ae42_34))
        elif z34 > z33:
            ready.append((35, 34, West, v42_34_3, dcur_34, dae42_33, inc_ae42_33))
    if c27 == c33:
        if z33 > z27:
            ready.append((34, 28, South, v42_33_2, dcur_33, dae42_27, inc_ae42_27))
        elif z27 > z33:
            ready.append((28, 34, North, v42_27_0, dcur_27, dae42_33, inc_ae42_33))
    if c32 == c33:
        if z33 > z32:
            ready.append((34, 33, West, v42_33_3, dcur_33, dae42_32, inc_ae42_32))
        elif z32 > z33:
            ready.append((33, 34, East, v42_32_1, dcur_32, dae42_33, inc_ae42_33))

def dae42_33(d, ready):
    global c33
    global z33
    z33 -= 1
    if z33:
        c33 = measure(d)
        ae42_33(ready)
    else:
        c33 = -1

def dcur_ae42_33(ready):
    global c33
    global z33
    z33 -= 1
    if z33:
        c33 = measure()
        ae42_33(ready)
    else:
        c33 = -1

def inc_ae42_33(col, ready):
    global c33
    global z33
    z33 += 1
    c33 = col
    ae42_33(ready)

def ae42_34(ready):
    if c40 == c34:
        if z34 > z40:
            ready.append((35, 41, North, v42_34_0, dcur_34, dae42_40, inc_ae42_40))
        elif z40 > z34:
            ready.append((41, 35, South, v42_40_2, dcur_40, dae42_34, inc_ae42_34))
    if c35 == c34:
        if z34 > z35:
            ready.append((35, 36, East, v42_34_1, dcur_34, dae42_35, inc_ae42_35))
        elif z35 > z34:
            ready.append((36, 35, West, v42_35_3, dcur_35, dae42_34, inc_ae42_34))
    if c28 == c34:
        if z34 > z28:
            ready.append((35, 29, South, v42_34_2, dcur_34, dae42_28, inc_ae42_28))
        elif z28 > z34:
            ready.append((29, 35, North, v42_28_0, dcur_28, dae42_34, inc_ae42_34))
    if c33 == c34:
        if z34 > z33:
            ready.append((35, 34, West, v42_34_3, dcur_34, dae42_33, inc_ae42_33))
        elif z33 > z34:
            ready.append((34, 35, East, v42_33_1, dcur_33, dae42_34, inc_ae42_34))

def dae42_34(d, ready):
    global c34
    global z34
    z34 -= 1
    if z34:
        c34 = measure(d)
        ae42_34(ready)
    else:
        c34 = -1

def dcur_ae42_34(ready):
    global c34
    global z34
    z34 -= 1
    if z34:
        c34 = measure()
        ae42_34(ready)
    else:
        c34 = -1

def inc_ae42_34(col, ready):
    global c34
    global z34
    z34 += 1
    c34 = col
    ae42_34(ready)

def ae42_35(ready):
    if c41 == c35:
        if z35 > z41:
            ready.append((36, 42, North, v42_35_0, dcur_35, dae42_41, inc_ae42_41))
        elif z41 > z35:
            ready.append((42, 36, South, v42_41_2, dcur_41, dae42_35, inc_ae42_35))
    if c29 == c35:
        if z35 > z29:
            ready.append((36, 30, South, v42_35_2, dcur_35, dae42_29, inc_ae42_29))
        elif z29 > z35:
            ready.append((30, 36, North, v42_29_0, dcur_29, dae42_35, inc_ae42_35))
    if c34 == c35:
        if z35 > z34:
            ready.append((36, 35, West, v42_35_3, dcur_35, dae42_34, inc_ae42_34))
        elif z34 > z35:
            ready.append((35, 36, East, v42_34_1, dcur_34, dae42_35, inc_ae42_35))

def dae42_35(d, ready):
    global c35
    global z35
    z35 -= 1
    if z35:
        c35 = measure(d)
        ae42_35(ready)
    else:
        c35 = -1

def dcur_ae42_35(ready):
    global c35
    global z35
    z35 -= 1
    if z35:
        c35 = measure()
        ae42_35(ready)
    else:
        c35 = -1

def inc_ae42_35(col, ready):
    global c35
    global z35
    z35 += 1
    c35 = col
    ae42_35(ready)

def ae42_36(ready):
    if c37 == c36:
        if z36 > z37:
            ready.append((37, 38, East, v42_36_1, dcur_36, dae42_37, inc_ae42_37))
        elif z37 > z36:
            ready.append((38, 37, West, v42_37_3, dcur_37, dae42_36, inc_ae42_36))
    if c30 == c36:
        if z36 > z30:
            ready.append((37, 31, South, v42_36_2, dcur_36, dae42_30, inc_ae42_30))
        elif z30 > z36:
            ready.append((31, 37, North, v42_30_0, dcur_30, dae42_36, inc_ae42_36))

def dae42_36(d, ready):
    global c36
    global z36
    z36 -= 1
    if z36:
        c36 = measure(d)
        ae42_36(ready)
    else:
        c36 = -1

def dcur_ae42_36(ready):
    global c36
    global z36
    z36 -= 1
    if z36:
        c36 = measure()
        ae42_36(ready)
    else:
        c36 = -1

def inc_ae42_36(col, ready):
    global c36
    global z36
    z36 += 1
    c36 = col
    ae42_36(ready)

def ae42_37(ready):
    if c38 == c37:
        if z37 > z38:
            ready.append((38, 39, East, v42_37_1, dcur_37, dae42_38, inc_ae42_38))
        elif z38 > z37:
            ready.append((39, 38, West, v42_38_3, dcur_38, dae42_37, inc_ae42_37))
    if c31 == c37:
        if z37 > z31:
            ready.append((38, 32, South, v42_37_2, dcur_37, dae42_31, inc_ae42_31))
        elif z31 > z37:
            ready.append((32, 38, North, v42_31_0, dcur_31, dae42_37, inc_ae42_37))
    if c36 == c37:
        if z37 > z36:
            ready.append((38, 37, West, v42_37_3, dcur_37, dae42_36, inc_ae42_36))
        elif z36 > z37:
            ready.append((37, 38, East, v42_36_1, dcur_36, dae42_37, inc_ae42_37))

def dae42_37(d, ready):
    global c37
    global z37
    z37 -= 1
    if z37:
        c37 = measure(d)
        ae42_37(ready)
    else:
        c37 = -1

def dcur_ae42_37(ready):
    global c37
    global z37
    z37 -= 1
    if z37:
        c37 = measure()
        ae42_37(ready)
    else:
        c37 = -1

def inc_ae42_37(col, ready):
    global c37
    global z37
    z37 += 1
    c37 = col
    ae42_37(ready)

def ae42_38(ready):
    if c39 == c38:
        if z38 > z39:
            ready.append((39, 40, East, v42_38_1, dcur_38, dae42_39, inc_ae42_39))
        elif z39 > z38:
            ready.append((40, 39, West, v42_39_3, dcur_39, dae42_38, inc_ae42_38))
    if c32 == c38:
        if z38 > z32:
            ready.append((39, 33, South, v42_38_2, dcur_38, dae42_32, inc_ae42_32))
        elif z32 > z38:
            ready.append((33, 39, North, v42_32_0, dcur_32, dae42_38, inc_ae42_38))
    if c37 == c38:
        if z38 > z37:
            ready.append((39, 38, West, v42_38_3, dcur_38, dae42_37, inc_ae42_37))
        elif z37 > z38:
            ready.append((38, 39, East, v42_37_1, dcur_37, dae42_38, inc_ae42_38))

def dae42_38(d, ready):
    global c38
    global z38
    z38 -= 1
    if z38:
        c38 = measure(d)
        ae42_38(ready)
    else:
        c38 = -1

def dcur_ae42_38(ready):
    global c38
    global z38
    z38 -= 1
    if z38:
        c38 = measure()
        ae42_38(ready)
    else:
        c38 = -1

def inc_ae42_38(col, ready):
    global c38
    global z38
    z38 += 1
    c38 = col
    ae42_38(ready)

def ae42_39(ready):
    if c40 == c39:
        if z39 > z40:
            ready.append((40, 41, East, v42_39_1, dcur_39, dae42_40, inc_ae42_40))
        elif z40 > z39:
            ready.append((41, 40, West, v42_40_3, dcur_40, dae42_39, inc_ae42_39))
    if c33 == c39:
        if z39 > z33:
            ready.append((40, 34, South, v42_39_2, dcur_39, dae42_33, inc_ae42_33))
        elif z33 > z39:
            ready.append((34, 40, North, v42_33_0, dcur_33, dae42_39, inc_ae42_39))
    if c38 == c39:
        if z39 > z38:
            ready.append((40, 39, West, v42_39_3, dcur_39, dae42_38, inc_ae42_38))
        elif z38 > z39:
            ready.append((39, 40, East, v42_38_1, dcur_38, dae42_39, inc_ae42_39))

def dae42_39(d, ready):
    global c39
    global z39
    z39 -= 1
    if z39:
        c39 = measure(d)
        ae42_39(ready)
    else:
        c39 = -1

def dcur_ae42_39(ready):
    global c39
    global z39
    z39 -= 1
    if z39:
        c39 = measure()
        ae42_39(ready)
    else:
        c39 = -1

def inc_ae42_39(col, ready):
    global c39
    global z39
    z39 += 1
    c39 = col
    ae42_39(ready)

def ae42_40(ready):
    if c41 == c40:
        if z40 > z41:
            ready.append((41, 42, East, v42_40_1, dcur_40, dae42_41, inc_ae42_41))
        elif z41 > z40:
            ready.append((42, 41, West, v42_41_3, dcur_41, dae42_40, inc_ae42_40))
    if c34 == c40:
        if z40 > z34:
            ready.append((41, 35, South, v42_40_2, dcur_40, dae42_34, inc_ae42_34))
        elif z34 > z40:
            ready.append((35, 41, North, v42_34_0, dcur_34, dae42_40, inc_ae42_40))
    if c39 == c40:
        if z40 > z39:
            ready.append((41, 40, West, v42_40_3, dcur_40, dae42_39, inc_ae42_39))
        elif z39 > z40:
            ready.append((40, 41, East, v42_39_1, dcur_39, dae42_40, inc_ae42_40))

def dae42_40(d, ready):
    global c40
    global z40
    z40 -= 1
    if z40:
        c40 = measure(d)
        ae42_40(ready)
    else:
        c40 = -1

def dcur_ae42_40(ready):
    global c40
    global z40
    z40 -= 1
    if z40:
        c40 = measure()
        ae42_40(ready)
    else:
        c40 = -1

def inc_ae42_40(col, ready):
    global c40
    global z40
    z40 += 1
    c40 = col
    ae42_40(ready)

def ae42_41(ready):
    if c35 == c41:
        if z41 > z35:
            ready.append((42, 36, South, v42_41_2, dcur_41, dae42_35, inc_ae42_35))
        elif z35 > z41:
            ready.append((36, 42, North, v42_35_0, dcur_35, dae42_41, inc_ae42_41))
    if c40 == c41:
        if z41 > z40:
            ready.append((42, 41, West, v42_41_3, dcur_41, dae42_40, inc_ae42_40))
        elif z40 > z41:
            ready.append((41, 42, East, v42_40_1, dcur_40, dae42_41, inc_ae42_41))

def dae42_41(d, ready):
    global c41
    global z41
    z41 -= 1
    if z41:
        c41 = measure(d)
        ae42_41(ready)
    else:
        c41 = -1

def dcur_ae42_41(ready):
    global c41
    global z41
    z41 -= 1
    if z41:
        c41 = measure()
        ae42_41(ready)
    else:
        c41 = -1

def inc_ae42_41(col, ready):
    global c41
    global z41
    z41 += 1
    c41 = col
    ae42_41(ready)

def bf42_0():
    fus = None
    if c7 == c0:
        if z6 < z0:
            if z7 <= z6:
                return (2, 7, 8, North, East, dae42_7, gc_6, dae42_6)
            if not fus:
                if z7 >= z6 + 2:
                    fus = (3, 8, 7, North, West, dcur_7, d_p1_p1, gc_6)
        if z1 < z0:
            if z7 <= z1:
                return (2, 2, 8, East, North, dae42_7, gc_1, dae42_1)
            if not fus:
                if z7 >= z1 + 2:
                    fus = (3, 8, 2, East, South, dcur_7, d_p1_p1, gc_1)
    if c12 == c0:
        if z6 < z0:
            if z12 <= z6:
                return (2, 7, 13, North, North, dae42_12, gc_6, dae42_6)
            if not fus:
                if z12 >= z6 + 2:
                    fus = (3, 13, 7, North, South, dcur_12, d_p0_p2, gc_6)
    if c2 == c0:
        if z1 < z0:
            if z2 <= z1:
                return (2, 2, 3, East, East, dae42_2, gc_1, dae42_1)
            if not fus:
                if z2 >= z1 + 2:
                    fus = (3, 3, 2, East, West, dcur_2, d_p2_p0, gc_1)
    return fus

def bf42_1():
    fus = None
    if c8 == c1:
        if z7 < z1:
            if z8 <= z7:
                return (2, 8, 9, North, East, dae42_8, gc_7, dae42_7)
            if not fus:
                if z8 >= z7 + 2:
                    fus = (3, 9, 8, North, West, dcur_8, d_p1_p1, gc_7)
        if z2 < z1:
            if z8 <= z2:
                return (2, 3, 9, East, North, dae42_8, gc_2, dae42_2)
            if not fus:
                if z8 >= z2 + 2:
                    fus = (3, 9, 3, East, South, dcur_8, d_p1_p1, gc_2)
    if c6 == c1:
        if z7 < z1:
            if z6 <= z7:
                return (2, 8, 7, North, West, dae42_6, gc_7, dae42_7)
            if not fus:
                if z6 >= z7 + 2:
                    fus = (3, 7, 8, North, East, dcur_6, d_m1_p1, gc_7)
        if z0 < z1:
            if z6 <= z0:
                return (2, 1, 7, West, North, dae42_6, gc_0, dae42_0)
            if not fus:
                if z6 >= z0 + 2:
                    fus = (3, 7, 1, West, South, dcur_6, d_m1_p1, gc_0)
    if c13 == c1:
        if z7 < z1:
            if z13 <= z7:
                return (2, 8, 14, North, North, dae42_13, gc_7, dae42_7)
            if not fus:
                if z13 >= z7 + 2:
                    fus = (3, 14, 8, North, South, dcur_13, d_p0_p2, gc_7)
    if c3 == c1:
        if z2 < z1:
            if z3 <= z2:
                return (2, 3, 4, East, East, dae42_3, gc_2, dae42_2)
            if not fus:
                if z3 >= z2 + 2:
                    fus = (3, 4, 3, East, West, dcur_3, d_p2_p0, gc_2)
    return fus

def bf42_2():
    fus = None
    if c9 == c2:
        if z8 < z2:
            if z9 <= z8:
                return (2, 9, 10, North, East, dae42_9, gc_8, dae42_8)
            if not fus:
                if z9 >= z8 + 2:
                    fus = (3, 10, 9, North, West, dcur_9, d_p1_p1, gc_8)
        if z3 < z2:
            if z9 <= z3:
                return (2, 4, 10, East, North, dae42_9, gc_3, dae42_3)
            if not fus:
                if z9 >= z3 + 2:
                    fus = (3, 10, 4, East, South, dcur_9, d_p1_p1, gc_3)
    if c7 == c2:
        if z8 < z2:
            if z7 <= z8:
                return (2, 9, 8, North, West, dae42_7, gc_8, dae42_8)
            if not fus:
                if z7 >= z8 + 2:
                    fus = (3, 8, 9, North, East, dcur_7, d_m1_p1, gc_8)
        if z1 < z2:
            if z7 <= z1:
                return (2, 2, 8, West, North, dae42_7, gc_1, dae42_1)
            if not fus:
                if z7 >= z1 + 2:
                    fus = (3, 8, 2, West, South, dcur_7, d_m1_p1, gc_1)
    if c14 == c2:
        if z8 < z2:
            if z14 <= z8:
                return (2, 9, 15, North, North, dae42_14, gc_8, dae42_8)
            if not fus:
                if z14 >= z8 + 2:
                    fus = (3, 15, 9, North, South, dcur_14, d_p0_p2, gc_8)
    if c4 == c2:
        if z3 < z2:
            if z4 <= z3:
                return (2, 4, 5, East, East, dae42_4, gc_3, dae42_3)
            if not fus:
                if z4 >= z3 + 2:
                    fus = (3, 5, 4, East, West, dcur_4, d_p2_p0, gc_3)
    if c0 == c2:
        if z1 < z2:
            if z0 <= z1:
                return (2, 2, 1, West, West, dae42_0, gc_1, dae42_1)
            if not fus:
                if z0 >= z1 + 2:
                    fus = (3, 1, 2, West, East, dcur_0, d_m2_p0, gc_1)
    return fus

def bf42_3():
    fus = None
    if c10 == c3:
        if z9 < z3:
            if z10 <= z9:
                return (2, 10, 11, North, East, dae42_10, gc_9, dae42_9)
            if not fus:
                if z10 >= z9 + 2:
                    fus = (3, 11, 10, North, West, dcur_10, d_p1_p1, gc_9)
        if z4 < z3:
            if z10 <= z4:
                return (2, 5, 11, East, North, dae42_10, gc_4, dae42_4)
            if not fus:
                if z10 >= z4 + 2:
                    fus = (3, 11, 5, East, South, dcur_10, d_p1_p1, gc_4)
    if c8 == c3:
        if z9 < z3:
            if z8 <= z9:
                return (2, 10, 9, North, West, dae42_8, gc_9, dae42_9)
            if not fus:
                if z8 >= z9 + 2:
                    fus = (3, 9, 10, North, East, dcur_8, d_m1_p1, gc_9)
        if z2 < z3:
            if z8 <= z2:
                return (2, 3, 9, West, North, dae42_8, gc_2, dae42_2)
            if not fus:
                if z8 >= z2 + 2:
                    fus = (3, 9, 3, West, South, dcur_8, d_m1_p1, gc_2)
    if c15 == c3:
        if z9 < z3:
            if z15 <= z9:
                return (2, 10, 16, North, North, dae42_15, gc_9, dae42_9)
            if not fus:
                if z15 >= z9 + 2:
                    fus = (3, 16, 10, North, South, dcur_15, d_p0_p2, gc_9)
    if c5 == c3:
        if z4 < z3:
            if z5 <= z4:
                return (2, 5, 6, East, East, dae42_5, gc_4, dae42_4)
            if not fus:
                if z5 >= z4 + 2:
                    fus = (3, 6, 5, East, West, dcur_5, d_p2_p0, gc_4)
    if c1 == c3:
        if z2 < z3:
            if z1 <= z2:
                return (2, 3, 2, West, West, dae42_1, gc_2, dae42_2)
            if not fus:
                if z1 >= z2 + 2:
                    fus = (3, 2, 3, West, East, dcur_1, d_m2_p0, gc_2)
    return fus

def bf42_4():
    fus = None
    if c11 == c4:
        if z10 < z4:
            if z11 <= z10:
                return (2, 11, 12, North, East, dae42_11, gc_10, dae42_10)
            if not fus:
                if z11 >= z10 + 2:
                    fus = (3, 12, 11, North, West, dcur_11, d_p1_p1, gc_10)
        if z5 < z4:
            if z11 <= z5:
                return (2, 6, 12, East, North, dae42_11, gc_5, dae42_5)
            if not fus:
                if z11 >= z5 + 2:
                    fus = (3, 12, 6, East, South, dcur_11, d_p1_p1, gc_5)
    if c9 == c4:
        if z10 < z4:
            if z9 <= z10:
                return (2, 11, 10, North, West, dae42_9, gc_10, dae42_10)
            if not fus:
                if z9 >= z10 + 2:
                    fus = (3, 10, 11, North, East, dcur_9, d_m1_p1, gc_10)
        if z3 < z4:
            if z9 <= z3:
                return (2, 4, 10, West, North, dae42_9, gc_3, dae42_3)
            if not fus:
                if z9 >= z3 + 2:
                    fus = (3, 10, 4, West, South, dcur_9, d_m1_p1, gc_3)
    if c16 == c4:
        if z10 < z4:
            if z16 <= z10:
                return (2, 11, 17, North, North, dae42_16, gc_10, dae42_10)
            if not fus:
                if z16 >= z10 + 2:
                    fus = (3, 17, 11, North, South, dcur_16, d_p0_p2, gc_10)
    if c2 == c4:
        if z3 < z4:
            if z2 <= z3:
                return (2, 4, 3, West, West, dae42_2, gc_3, dae42_3)
            if not fus:
                if z2 >= z3 + 2:
                    fus = (3, 3, 4, West, East, dcur_2, d_m2_p0, gc_3)
    return fus

def bf42_5():
    fus = None
    if c10 == c5:
        if z11 < z5:
            if z10 <= z11:
                return (2, 12, 11, North, West, dae42_10, gc_11, dae42_11)
            if not fus:
                if z10 >= z11 + 2:
                    fus = (3, 11, 12, North, East, dcur_10, d_m1_p1, gc_11)
        if z4 < z5:
            if z10 <= z4:
                return (2, 5, 11, West, North, dae42_10, gc_4, dae42_4)
            if not fus:
                if z10 >= z4 + 2:
                    fus = (3, 11, 5, West, South, dcur_10, d_m1_p1, gc_4)
    if c17 == c5:
        if z11 < z5:
            if z17 <= z11:
                return (2, 12, 18, North, North, dae42_17, gc_11, dae42_11)
            if not fus:
                if z17 >= z11 + 2:
                    fus = (3, 18, 12, North, South, dcur_17, d_p0_p2, gc_11)
    if c3 == c5:
        if z4 < z5:
            if z3 <= z4:
                return (2, 5, 4, West, West, dae42_3, gc_4, dae42_4)
            if not fus:
                if z3 >= z4 + 2:
                    fus = (3, 4, 5, West, East, dcur_3, d_m2_p0, gc_4)
    return fus

def bf42_6():
    fus = None
    if c13 == c6:
        if z12 < z6:
            if z13 <= z12:
                return (2, 13, 14, North, East, dae42_13, gc_12, dae42_12)
            if not fus:
                if z13 >= z12 + 2:
                    fus = (3, 14, 13, North, West, dcur_13, d_p1_p1, gc_12)
        if z7 < z6:
            if z13 <= z7:
                return (2, 8, 14, East, North, dae42_13, gc_7, dae42_7)
            if not fus:
                if z13 >= z7 + 2:
                    fus = (3, 14, 8, East, South, dcur_13, d_p1_p1, gc_7)
    if c1 == c6:
        if z7 < z6:
            if z1 <= z7:
                return (2, 8, 2, East, South, dae42_1, gc_7, dae42_7)
            if not fus:
                if z1 >= z7 + 2:
                    fus = (3, 2, 8, East, North, dcur_1, d_p1_m1, gc_7)
        if z0 < z6:
            if z1 <= z0:
                return (2, 1, 2, South, East, dae42_1, gc_0, dae42_0)
            if not fus:
                if z1 >= z0 + 2:
                    fus = (3, 2, 1, South, West, dcur_1, d_p1_m1, gc_0)
    if c18 == c6:
        if z12 < z6:
            if z18 <= z12:
                return (2, 13, 19, North, North, dae42_18, gc_12, dae42_12)
            if not fus:
                if z18 >= z12 + 2:
                    fus = (3, 19, 13, North, South, dcur_18, d_p0_p2, gc_12)
    if c8 == c6:
        if z7 < z6:
            if z8 <= z7:
                return (2, 8, 9, East, East, dae42_8, gc_7, dae42_7)
            if not fus:
                if z8 >= z7 + 2:
                    fus = (3, 9, 8, East, West, dcur_8, d_p2_p0, gc_7)
    return fus

def bf42_7():
    fus = None
    if c14 == c7:
        if z13 < z7:
            if z14 <= z13:
                return (2, 14, 15, North, East, dae42_14, gc_13, dae42_13)
            if not fus:
                if z14 >= z13 + 2:
                    fus = (3, 15, 14, North, West, dcur_14, d_p1_p1, gc_13)
        if z8 < z7:
            if z14 <= z8:
                return (2, 9, 15, East, North, dae42_14, gc_8, dae42_8)
            if not fus:
                if z14 >= z8 + 2:
                    fus = (3, 15, 9, East, South, dcur_14, d_p1_p1, gc_8)
    if c12 == c7:
        if z13 < z7:
            if z12 <= z13:
                return (2, 14, 13, North, West, dae42_12, gc_13, dae42_13)
            if not fus:
                if z12 >= z13 + 2:
                    fus = (3, 13, 14, North, East, dcur_12, d_m1_p1, gc_13)
        if z6 < z7:
            if z12 <= z6:
                return (2, 7, 13, West, North, dae42_12, gc_6, dae42_6)
            if not fus:
                if z12 >= z6 + 2:
                    fus = (3, 13, 7, West, South, dcur_12, d_m1_p1, gc_6)
    if c2 == c7:
        if z8 < z7:
            if z2 <= z8:
                return (2, 9, 3, East, South, dae42_2, gc_8, dae42_8)
            if not fus:
                if z2 >= z8 + 2:
                    fus = (3, 3, 9, East, North, dcur_2, d_p1_m1, gc_8)
        if z1 < z7:
            if z2 <= z1:
                return (2, 2, 3, South, East, dae42_2, gc_1, dae42_1)
            if not fus:
                if z2 >= z1 + 2:
                    fus = (3, 3, 2, South, West, dcur_2, d_p1_m1, gc_1)
    if c0 == c7:
        if z1 < z7:
            if z0 <= z1:
                return (2, 2, 1, South, West, dae42_0, gc_1, dae42_1)
            if not fus:
                if z0 >= z1 + 2:
                    fus = (3, 1, 2, South, East, dcur_0, d_m1_m1, gc_1)
        if z6 < z7:
            if z0 <= z6:
                return (2, 7, 1, West, South, dae42_0, gc_6, dae42_6)
            if not fus:
                if z0 >= z6 + 2:
                    fus = (3, 1, 7, West, North, dcur_0, d_m1_m1, gc_6)
    if c19 == c7:
        if z13 < z7:
            if z19 <= z13:
                return (2, 14, 20, North, North, dae42_19, gc_13, dae42_13)
            if not fus:
                if z19 >= z13 + 2:
                    fus = (3, 20, 14, North, South, dcur_19, d_p0_p2, gc_13)
    if c9 == c7:
        if z8 < z7:
            if z9 <= z8:
                return (2, 9, 10, East, East, dae42_9, gc_8, dae42_8)
            if not fus:
                if z9 >= z8 + 2:
                    fus = (3, 10, 9, East, West, dcur_9, d_p2_p0, gc_8)
    return fus

def bf42_8():
    fus = None
    if c15 == c8:
        if z14 < z8:
            if z15 <= z14:
                return (2, 15, 16, North, East, dae42_15, gc_14, dae42_14)
            if not fus:
                if z15 >= z14 + 2:
                    fus = (3, 16, 15, North, West, dcur_15, d_p1_p1, gc_14)
        if z9 < z8:
            if z15 <= z9:
                return (2, 10, 16, East, North, dae42_15, gc_9, dae42_9)
            if not fus:
                if z15 >= z9 + 2:
                    fus = (3, 16, 10, East, South, dcur_15, d_p1_p1, gc_9)
    if c13 == c8:
        if z14 < z8:
            if z13 <= z14:
                return (2, 15, 14, North, West, dae42_13, gc_14, dae42_14)
            if not fus:
                if z13 >= z14 + 2:
                    fus = (3, 14, 15, North, East, dcur_13, d_m1_p1, gc_14)
        if z7 < z8:
            if z13 <= z7:
                return (2, 8, 14, West, North, dae42_13, gc_7, dae42_7)
            if not fus:
                if z13 >= z7 + 2:
                    fus = (3, 14, 8, West, South, dcur_13, d_m1_p1, gc_7)
    if c3 == c8:
        if z9 < z8:
            if z3 <= z9:
                return (2, 10, 4, East, South, dae42_3, gc_9, dae42_9)
            if not fus:
                if z3 >= z9 + 2:
                    fus = (3, 4, 10, East, North, dcur_3, d_p1_m1, gc_9)
        if z2 < z8:
            if z3 <= z2:
                return (2, 3, 4, South, East, dae42_3, gc_2, dae42_2)
            if not fus:
                if z3 >= z2 + 2:
                    fus = (3, 4, 3, South, West, dcur_3, d_p1_m1, gc_2)
    if c1 == c8:
        if z2 < z8:
            if z1 <= z2:
                return (2, 3, 2, South, West, dae42_1, gc_2, dae42_2)
            if not fus:
                if z1 >= z2 + 2:
                    fus = (3, 2, 3, South, East, dcur_1, d_m1_m1, gc_2)
        if z7 < z8:
            if z1 <= z7:
                return (2, 8, 2, West, South, dae42_1, gc_7, dae42_7)
            if not fus:
                if z1 >= z7 + 2:
                    fus = (3, 2, 8, West, North, dcur_1, d_m1_m1, gc_7)
    if c20 == c8:
        if z14 < z8:
            if z20 <= z14:
                return (2, 15, 21, North, North, dae42_20, gc_14, dae42_14)
            if not fus:
                if z20 >= z14 + 2:
                    fus = (3, 21, 15, North, South, dcur_20, d_p0_p2, gc_14)
    if c10 == c8:
        if z9 < z8:
            if z10 <= z9:
                return (2, 10, 11, East, East, dae42_10, gc_9, dae42_9)
            if not fus:
                if z10 >= z9 + 2:
                    fus = (3, 11, 10, East, West, dcur_10, d_p2_p0, gc_9)
    if c6 == c8:
        if z7 < z8:
            if z6 <= z7:
                return (2, 8, 7, West, West, dae42_6, gc_7, dae42_7)
            if not fus:
                if z6 >= z7 + 2:
                    fus = (3, 7, 8, West, East, dcur_6, d_m2_p0, gc_7)
    return fus

def bf42_9():
    fus = None
    if c16 == c9:
        if z15 < z9:
            if z16 <= z15:
                return (2, 16, 17, North, East, dae42_16, gc_15, dae42_15)
            if not fus:
                if z16 >= z15 + 2:
                    fus = (3, 17, 16, North, West, dcur_16, d_p1_p1, gc_15)
        if z10 < z9:
            if z16 <= z10:
                return (2, 11, 17, East, North, dae42_16, gc_10, dae42_10)
            if not fus:
                if z16 >= z10 + 2:
                    fus = (3, 17, 11, East, South, dcur_16, d_p1_p1, gc_10)
    if c14 == c9:
        if z15 < z9:
            if z14 <= z15:
                return (2, 16, 15, North, West, dae42_14, gc_15, dae42_15)
            if not fus:
                if z14 >= z15 + 2:
                    fus = (3, 15, 16, North, East, dcur_14, d_m1_p1, gc_15)
        if z8 < z9:
            if z14 <= z8:
                return (2, 9, 15, West, North, dae42_14, gc_8, dae42_8)
            if not fus:
                if z14 >= z8 + 2:
                    fus = (3, 15, 9, West, South, dcur_14, d_m1_p1, gc_8)
    if c4 == c9:
        if z10 < z9:
            if z4 <= z10:
                return (2, 11, 5, East, South, dae42_4, gc_10, dae42_10)
            if not fus:
                if z4 >= z10 + 2:
                    fus = (3, 5, 11, East, North, dcur_4, d_p1_m1, gc_10)
        if z3 < z9:
            if z4 <= z3:
                return (2, 4, 5, South, East, dae42_4, gc_3, dae42_3)
            if not fus:
                if z4 >= z3 + 2:
                    fus = (3, 5, 4, South, West, dcur_4, d_p1_m1, gc_3)
    if c2 == c9:
        if z3 < z9:
            if z2 <= z3:
                return (2, 4, 3, South, West, dae42_2, gc_3, dae42_3)
            if not fus:
                if z2 >= z3 + 2:
                    fus = (3, 3, 4, South, East, dcur_2, d_m1_m1, gc_3)
        if z8 < z9:
            if z2 <= z8:
                return (2, 9, 3, West, South, dae42_2, gc_8, dae42_8)
            if not fus:
                if z2 >= z8 + 2:
                    fus = (3, 3, 9, West, North, dcur_2, d_m1_m1, gc_8)
    if c21 == c9:
        if z15 < z9:
            if z21 <= z15:
                return (2, 16, 22, North, North, dae42_21, gc_15, dae42_15)
            if not fus:
                if z21 >= z15 + 2:
                    fus = (3, 22, 16, North, South, dcur_21, d_p0_p2, gc_15)
    if c11 == c9:
        if z10 < z9:
            if z11 <= z10:
                return (2, 11, 12, East, East, dae42_11, gc_10, dae42_10)
            if not fus:
                if z11 >= z10 + 2:
                    fus = (3, 12, 11, East, West, dcur_11, d_p2_p0, gc_10)
    if c7 == c9:
        if z8 < z9:
            if z7 <= z8:
                return (2, 9, 8, West, West, dae42_7, gc_8, dae42_8)
            if not fus:
                if z7 >= z8 + 2:
                    fus = (3, 8, 9, West, East, dcur_7, d_m2_p0, gc_8)
    return fus

def bf42_10():
    fus = None
    if c17 == c10:
        if z16 < z10:
            if z17 <= z16:
                return (2, 17, 18, North, East, dae42_17, gc_16, dae42_16)
            if not fus:
                if z17 >= z16 + 2:
                    fus = (3, 18, 17, North, West, dcur_17, d_p1_p1, gc_16)
        if z11 < z10:
            if z17 <= z11:
                return (2, 12, 18, East, North, dae42_17, gc_11, dae42_11)
            if not fus:
                if z17 >= z11 + 2:
                    fus = (3, 18, 12, East, South, dcur_17, d_p1_p1, gc_11)
    if c15 == c10:
        if z16 < z10:
            if z15 <= z16:
                return (2, 17, 16, North, West, dae42_15, gc_16, dae42_16)
            if not fus:
                if z15 >= z16 + 2:
                    fus = (3, 16, 17, North, East, dcur_15, d_m1_p1, gc_16)
        if z9 < z10:
            if z15 <= z9:
                return (2, 10, 16, West, North, dae42_15, gc_9, dae42_9)
            if not fus:
                if z15 >= z9 + 2:
                    fus = (3, 16, 10, West, South, dcur_15, d_m1_p1, gc_9)
    if c5 == c10:
        if z11 < z10:
            if z5 <= z11:
                return (2, 12, 6, East, South, dae42_5, gc_11, dae42_11)
            if not fus:
                if z5 >= z11 + 2:
                    fus = (3, 6, 12, East, North, dcur_5, d_p1_m1, gc_11)
        if z4 < z10:
            if z5 <= z4:
                return (2, 5, 6, South, East, dae42_5, gc_4, dae42_4)
            if not fus:
                if z5 >= z4 + 2:
                    fus = (3, 6, 5, South, West, dcur_5, d_p1_m1, gc_4)
    if c3 == c10:
        if z4 < z10:
            if z3 <= z4:
                return (2, 5, 4, South, West, dae42_3, gc_4, dae42_4)
            if not fus:
                if z3 >= z4 + 2:
                    fus = (3, 4, 5, South, East, dcur_3, d_m1_m1, gc_4)
        if z9 < z10:
            if z3 <= z9:
                return (2, 10, 4, West, South, dae42_3, gc_9, dae42_9)
            if not fus:
                if z3 >= z9 + 2:
                    fus = (3, 4, 10, West, North, dcur_3, d_m1_m1, gc_9)
    if c22 == c10:
        if z16 < z10:
            if z22 <= z16:
                return (2, 17, 23, North, North, dae42_22, gc_16, dae42_16)
            if not fus:
                if z22 >= z16 + 2:
                    fus = (3, 23, 17, North, South, dcur_22, d_p0_p2, gc_16)
    if c8 == c10:
        if z9 < z10:
            if z8 <= z9:
                return (2, 10, 9, West, West, dae42_8, gc_9, dae42_9)
            if not fus:
                if z8 >= z9 + 2:
                    fus = (3, 9, 10, West, East, dcur_8, d_m2_p0, gc_9)
    return fus

def bf42_11():
    fus = None
    if c16 == c11:
        if z17 < z11:
            if z16 <= z17:
                return (2, 18, 17, North, West, dae42_16, gc_17, dae42_17)
            if not fus:
                if z16 >= z17 + 2:
                    fus = (3, 17, 18, North, East, dcur_16, d_m1_p1, gc_17)
        if z10 < z11:
            if z16 <= z10:
                return (2, 11, 17, West, North, dae42_16, gc_10, dae42_10)
            if not fus:
                if z16 >= z10 + 2:
                    fus = (3, 17, 11, West, South, dcur_16, d_m1_p1, gc_10)
    if c4 == c11:
        if z5 < z11:
            if z4 <= z5:
                return (2, 6, 5, South, West, dae42_4, gc_5, dae42_5)
            if not fus:
                if z4 >= z5 + 2:
                    fus = (3, 5, 6, South, East, dcur_4, d_m1_m1, gc_5)
        if z10 < z11:
            if z4 <= z10:
                return (2, 11, 5, West, South, dae42_4, gc_10, dae42_10)
            if not fus:
                if z4 >= z10 + 2:
                    fus = (3, 5, 11, West, North, dcur_4, d_m1_m1, gc_10)
    if c23 == c11:
        if z17 < z11:
            if z23 <= z17:
                return (2, 18, 24, North, North, dae42_23, gc_17, dae42_17)
            if not fus:
                if z23 >= z17 + 2:
                    fus = (3, 24, 18, North, South, dcur_23, d_p0_p2, gc_17)
    if c9 == c11:
        if z10 < z11:
            if z9 <= z10:
                return (2, 11, 10, West, West, dae42_9, gc_10, dae42_10)
            if not fus:
                if z9 >= z10 + 2:
                    fus = (3, 10, 11, West, East, dcur_9, d_m2_p0, gc_10)
    return fus

def bf42_12():
    fus = None
    if c19 == c12:
        if z18 < z12:
            if z19 <= z18:
                return (2, 19, 20, North, East, dae42_19, gc_18, dae42_18)
            if not fus:
                if z19 >= z18 + 2:
                    fus = (3, 20, 19, North, West, dcur_19, d_p1_p1, gc_18)
        if z13 < z12:
            if z19 <= z13:
                return (2, 14, 20, East, North, dae42_19, gc_13, dae42_13)
            if not fus:
                if z19 >= z13 + 2:
                    fus = (3, 20, 14, East, South, dcur_19, d_p1_p1, gc_13)
    if c7 == c12:
        if z13 < z12:
            if z7 <= z13:
                return (2, 14, 8, East, South, dae42_7, gc_13, dae42_13)
            if not fus:
                if z7 >= z13 + 2:
                    fus = (3, 8, 14, East, North, dcur_7, d_p1_m1, gc_13)
        if z6 < z12:
            if z7 <= z6:
                return (2, 7, 8, South, East, dae42_7, gc_6, dae42_6)
            if not fus:
                if z7 >= z6 + 2:
                    fus = (3, 8, 7, South, West, dcur_7, d_p1_m1, gc_6)
    if c24 == c12:
        if z18 < z12:
            if z24 <= z18:
                return (2, 19, 25, North, North, dae42_24, gc_18, dae42_18)
            if not fus:
                if z24 >= z18 + 2:
                    fus = (3, 25, 19, North, South, dcur_24, d_p0_p2, gc_18)
    if c14 == c12:
        if z13 < z12:
            if z14 <= z13:
                return (2, 14, 15, East, East, dae42_14, gc_13, dae42_13)
            if not fus:
                if z14 >= z13 + 2:
                    fus = (3, 15, 14, East, West, dcur_14, d_p2_p0, gc_13)
    if c0 == c12:
        if z6 < z12:
            if z0 <= z6:
                return (2, 7, 1, South, South, dae42_0, gc_6, dae42_6)
            if not fus:
                if z0 >= z6 + 2:
                    fus = (3, 1, 7, South, North, dcur_0, d_p0_m2, gc_6)
    return fus

def bf42_13():
    fus = None
    if c20 == c13:
        if z19 < z13:
            if z20 <= z19:
                return (2, 20, 21, North, East, dae42_20, gc_19, dae42_19)
            if not fus:
                if z20 >= z19 + 2:
                    fus = (3, 21, 20, North, West, dcur_20, d_p1_p1, gc_19)
        if z14 < z13:
            if z20 <= z14:
                return (2, 15, 21, East, North, dae42_20, gc_14, dae42_14)
            if not fus:
                if z20 >= z14 + 2:
                    fus = (3, 21, 15, East, South, dcur_20, d_p1_p1, gc_14)
    if c18 == c13:
        if z19 < z13:
            if z18 <= z19:
                return (2, 20, 19, North, West, dae42_18, gc_19, dae42_19)
            if not fus:
                if z18 >= z19 + 2:
                    fus = (3, 19, 20, North, East, dcur_18, d_m1_p1, gc_19)
        if z12 < z13:
            if z18 <= z12:
                return (2, 13, 19, West, North, dae42_18, gc_12, dae42_12)
            if not fus:
                if z18 >= z12 + 2:
                    fus = (3, 19, 13, West, South, dcur_18, d_m1_p1, gc_12)
    if c8 == c13:
        if z14 < z13:
            if z8 <= z14:
                return (2, 15, 9, East, South, dae42_8, gc_14, dae42_14)
            if not fus:
                if z8 >= z14 + 2:
                    fus = (3, 9, 15, East, North, dcur_8, d_p1_m1, gc_14)
        if z7 < z13:
            if z8 <= z7:
                return (2, 8, 9, South, East, dae42_8, gc_7, dae42_7)
            if not fus:
                if z8 >= z7 + 2:
                    fus = (3, 9, 8, South, West, dcur_8, d_p1_m1, gc_7)
    if c6 == c13:
        if z7 < z13:
            if z6 <= z7:
                return (2, 8, 7, South, West, dae42_6, gc_7, dae42_7)
            if not fus:
                if z6 >= z7 + 2:
                    fus = (3, 7, 8, South, East, dcur_6, d_m1_m1, gc_7)
        if z12 < z13:
            if z6 <= z12:
                return (2, 13, 7, West, South, dae42_6, gc_12, dae42_12)
            if not fus:
                if z6 >= z12 + 2:
                    fus = (3, 7, 13, West, North, dcur_6, d_m1_m1, gc_12)
    if c25 == c13:
        if z19 < z13:
            if z25 <= z19:
                return (2, 20, 26, North, North, dae42_25, gc_19, dae42_19)
            if not fus:
                if z25 >= z19 + 2:
                    fus = (3, 26, 20, North, South, dcur_25, d_p0_p2, gc_19)
    if c15 == c13:
        if z14 < z13:
            if z15 <= z14:
                return (2, 15, 16, East, East, dae42_15, gc_14, dae42_14)
            if not fus:
                if z15 >= z14 + 2:
                    fus = (3, 16, 15, East, West, dcur_15, d_p2_p0, gc_14)
    if c1 == c13:
        if z7 < z13:
            if z1 <= z7:
                return (2, 8, 2, South, South, dae42_1, gc_7, dae42_7)
            if not fus:
                if z1 >= z7 + 2:
                    fus = (3, 2, 8, South, North, dcur_1, d_p0_m2, gc_7)
    return fus

def bf42_14():
    fus = None
    if c21 == c14:
        if z20 < z14:
            if z21 <= z20:
                return (2, 21, 22, North, East, dae42_21, gc_20, dae42_20)
            if not fus:
                if z21 >= z20 + 2:
                    fus = (3, 22, 21, North, West, dcur_21, d_p1_p1, gc_20)
        if z15 < z14:
            if z21 <= z15:
                return (2, 16, 22, East, North, dae42_21, gc_15, dae42_15)
            if not fus:
                if z21 >= z15 + 2:
                    fus = (3, 22, 16, East, South, dcur_21, d_p1_p1, gc_15)
    if c19 == c14:
        if z20 < z14:
            if z19 <= z20:
                return (2, 21, 20, North, West, dae42_19, gc_20, dae42_20)
            if not fus:
                if z19 >= z20 + 2:
                    fus = (3, 20, 21, North, East, dcur_19, d_m1_p1, gc_20)
        if z13 < z14:
            if z19 <= z13:
                return (2, 14, 20, West, North, dae42_19, gc_13, dae42_13)
            if not fus:
                if z19 >= z13 + 2:
                    fus = (3, 20, 14, West, South, dcur_19, d_m1_p1, gc_13)
    if c9 == c14:
        if z15 < z14:
            if z9 <= z15:
                return (2, 16, 10, East, South, dae42_9, gc_15, dae42_15)
            if not fus:
                if z9 >= z15 + 2:
                    fus = (3, 10, 16, East, North, dcur_9, d_p1_m1, gc_15)
        if z8 < z14:
            if z9 <= z8:
                return (2, 9, 10, South, East, dae42_9, gc_8, dae42_8)
            if not fus:
                if z9 >= z8 + 2:
                    fus = (3, 10, 9, South, West, dcur_9, d_p1_m1, gc_8)
    if c7 == c14:
        if z8 < z14:
            if z7 <= z8:
                return (2, 9, 8, South, West, dae42_7, gc_8, dae42_8)
            if not fus:
                if z7 >= z8 + 2:
                    fus = (3, 8, 9, South, East, dcur_7, d_m1_m1, gc_8)
        if z13 < z14:
            if z7 <= z13:
                return (2, 14, 8, West, South, dae42_7, gc_13, dae42_13)
            if not fus:
                if z7 >= z13 + 2:
                    fus = (3, 8, 14, West, North, dcur_7, d_m1_m1, gc_13)
    if c26 == c14:
        if z20 < z14:
            if z26 <= z20:
                return (2, 21, 27, North, North, dae42_26, gc_20, dae42_20)
            if not fus:
                if z26 >= z20 + 2:
                    fus = (3, 27, 21, North, South, dcur_26, d_p0_p2, gc_20)
    if c16 == c14:
        if z15 < z14:
            if z16 <= z15:
                return (2, 16, 17, East, East, dae42_16, gc_15, dae42_15)
            if not fus:
                if z16 >= z15 + 2:
                    fus = (3, 17, 16, East, West, dcur_16, d_p2_p0, gc_15)
    if c2 == c14:
        if z8 < z14:
            if z2 <= z8:
                return (2, 9, 3, South, South, dae42_2, gc_8, dae42_8)
            if not fus:
                if z2 >= z8 + 2:
                    fus = (3, 3, 9, South, North, dcur_2, d_p0_m2, gc_8)
    if c12 == c14:
        if z13 < z14:
            if z12 <= z13:
                return (2, 14, 13, West, West, dae42_12, gc_13, dae42_13)
            if not fus:
                if z12 >= z13 + 2:
                    fus = (3, 13, 14, West, East, dcur_12, d_m2_p0, gc_13)
    return fus

def bf42_15():
    fus = None
    if c22 == c15:
        if z21 < z15:
            if z22 <= z21:
                return (2, 22, 23, North, East, dae42_22, gc_21, dae42_21)
            if not fus:
                if z22 >= z21 + 2:
                    fus = (3, 23, 22, North, West, dcur_22, d_p1_p1, gc_21)
        if z16 < z15:
            if z22 <= z16:
                return (2, 17, 23, East, North, dae42_22, gc_16, dae42_16)
            if not fus:
                if z22 >= z16 + 2:
                    fus = (3, 23, 17, East, South, dcur_22, d_p1_p1, gc_16)
    if c20 == c15:
        if z21 < z15:
            if z20 <= z21:
                return (2, 22, 21, North, West, dae42_20, gc_21, dae42_21)
            if not fus:
                if z20 >= z21 + 2:
                    fus = (3, 21, 22, North, East, dcur_20, d_m1_p1, gc_21)
        if z14 < z15:
            if z20 <= z14:
                return (2, 15, 21, West, North, dae42_20, gc_14, dae42_14)
            if not fus:
                if z20 >= z14 + 2:
                    fus = (3, 21, 15, West, South, dcur_20, d_m1_p1, gc_14)
    if c10 == c15:
        if z16 < z15:
            if z10 <= z16:
                return (2, 17, 11, East, South, dae42_10, gc_16, dae42_16)
            if not fus:
                if z10 >= z16 + 2:
                    fus = (3, 11, 17, East, North, dcur_10, d_p1_m1, gc_16)
        if z9 < z15:
            if z10 <= z9:
                return (2, 10, 11, South, East, dae42_10, gc_9, dae42_9)
            if not fus:
                if z10 >= z9 + 2:
                    fus = (3, 11, 10, South, West, dcur_10, d_p1_m1, gc_9)
    if c8 == c15:
        if z9 < z15:
            if z8 <= z9:
                return (2, 10, 9, South, West, dae42_8, gc_9, dae42_9)
            if not fus:
                if z8 >= z9 + 2:
                    fus = (3, 9, 10, South, East, dcur_8, d_m1_m1, gc_9)
        if z14 < z15:
            if z8 <= z14:
                return (2, 15, 9, West, South, dae42_8, gc_14, dae42_14)
            if not fus:
                if z8 >= z14 + 2:
                    fus = (3, 9, 15, West, North, dcur_8, d_m1_m1, gc_14)
    if c27 == c15:
        if z21 < z15:
            if z27 <= z21:
                return (2, 22, 28, North, North, dae42_27, gc_21, dae42_21)
            if not fus:
                if z27 >= z21 + 2:
                    fus = (3, 28, 22, North, South, dcur_27, d_p0_p2, gc_21)
    if c17 == c15:
        if z16 < z15:
            if z17 <= z16:
                return (2, 17, 18, East, East, dae42_17, gc_16, dae42_16)
            if not fus:
                if z17 >= z16 + 2:
                    fus = (3, 18, 17, East, West, dcur_17, d_p2_p0, gc_16)
    if c3 == c15:
        if z9 < z15:
            if z3 <= z9:
                return (2, 10, 4, South, South, dae42_3, gc_9, dae42_9)
            if not fus:
                if z3 >= z9 + 2:
                    fus = (3, 4, 10, South, North, dcur_3, d_p0_m2, gc_9)
    if c13 == c15:
        if z14 < z15:
            if z13 <= z14:
                return (2, 15, 14, West, West, dae42_13, gc_14, dae42_14)
            if not fus:
                if z13 >= z14 + 2:
                    fus = (3, 14, 15, West, East, dcur_13, d_m2_p0, gc_14)
    return fus

def bf42_16():
    fus = None
    if c23 == c16:
        if z22 < z16:
            if z23 <= z22:
                return (2, 23, 24, North, East, dae42_23, gc_22, dae42_22)
            if not fus:
                if z23 >= z22 + 2:
                    fus = (3, 24, 23, North, West, dcur_23, d_p1_p1, gc_22)
        if z17 < z16:
            if z23 <= z17:
                return (2, 18, 24, East, North, dae42_23, gc_17, dae42_17)
            if not fus:
                if z23 >= z17 + 2:
                    fus = (3, 24, 18, East, South, dcur_23, d_p1_p1, gc_17)
    if c21 == c16:
        if z22 < z16:
            if z21 <= z22:
                return (2, 23, 22, North, West, dae42_21, gc_22, dae42_22)
            if not fus:
                if z21 >= z22 + 2:
                    fus = (3, 22, 23, North, East, dcur_21, d_m1_p1, gc_22)
        if z15 < z16:
            if z21 <= z15:
                return (2, 16, 22, West, North, dae42_21, gc_15, dae42_15)
            if not fus:
                if z21 >= z15 + 2:
                    fus = (3, 22, 16, West, South, dcur_21, d_m1_p1, gc_15)
    if c11 == c16:
        if z17 < z16:
            if z11 <= z17:
                return (2, 18, 12, East, South, dae42_11, gc_17, dae42_17)
            if not fus:
                if z11 >= z17 + 2:
                    fus = (3, 12, 18, East, North, dcur_11, d_p1_m1, gc_17)
        if z10 < z16:
            if z11 <= z10:
                return (2, 11, 12, South, East, dae42_11, gc_10, dae42_10)
            if not fus:
                if z11 >= z10 + 2:
                    fus = (3, 12, 11, South, West, dcur_11, d_p1_m1, gc_10)
    if c9 == c16:
        if z10 < z16:
            if z9 <= z10:
                return (2, 11, 10, South, West, dae42_9, gc_10, dae42_10)
            if not fus:
                if z9 >= z10 + 2:
                    fus = (3, 10, 11, South, East, dcur_9, d_m1_m1, gc_10)
        if z15 < z16:
            if z9 <= z15:
                return (2, 16, 10, West, South, dae42_9, gc_15, dae42_15)
            if not fus:
                if z9 >= z15 + 2:
                    fus = (3, 10, 16, West, North, dcur_9, d_m1_m1, gc_15)
    if c28 == c16:
        if z22 < z16:
            if z28 <= z22:
                return (2, 23, 29, North, North, dae42_28, gc_22, dae42_22)
            if not fus:
                if z28 >= z22 + 2:
                    fus = (3, 29, 23, North, South, dcur_28, d_p0_p2, gc_22)
    if c4 == c16:
        if z10 < z16:
            if z4 <= z10:
                return (2, 11, 5, South, South, dae42_4, gc_10, dae42_10)
            if not fus:
                if z4 >= z10 + 2:
                    fus = (3, 5, 11, South, North, dcur_4, d_p0_m2, gc_10)
    if c14 == c16:
        if z15 < z16:
            if z14 <= z15:
                return (2, 16, 15, West, West, dae42_14, gc_15, dae42_15)
            if not fus:
                if z14 >= z15 + 2:
                    fus = (3, 15, 16, West, East, dcur_14, d_m2_p0, gc_15)
    return fus

def bf42_17():
    fus = None
    if c22 == c17:
        if z23 < z17:
            if z22 <= z23:
                return (2, 24, 23, North, West, dae42_22, gc_23, dae42_23)
            if not fus:
                if z22 >= z23 + 2:
                    fus = (3, 23, 24, North, East, dcur_22, d_m1_p1, gc_23)
        if z16 < z17:
            if z22 <= z16:
                return (2, 17, 23, West, North, dae42_22, gc_16, dae42_16)
            if not fus:
                if z22 >= z16 + 2:
                    fus = (3, 23, 17, West, South, dcur_22, d_m1_p1, gc_16)
    if c10 == c17:
        if z11 < z17:
            if z10 <= z11:
                return (2, 12, 11, South, West, dae42_10, gc_11, dae42_11)
            if not fus:
                if z10 >= z11 + 2:
                    fus = (3, 11, 12, South, East, dcur_10, d_m1_m1, gc_11)
        if z16 < z17:
            if z10 <= z16:
                return (2, 17, 11, West, South, dae42_10, gc_16, dae42_16)
            if not fus:
                if z10 >= z16 + 2:
                    fus = (3, 11, 17, West, North, dcur_10, d_m1_m1, gc_16)
    if c29 == c17:
        if z23 < z17:
            if z29 <= z23:
                return (2, 24, 30, North, North, dae42_29, gc_23, dae42_23)
            if not fus:
                if z29 >= z23 + 2:
                    fus = (3, 30, 24, North, South, dcur_29, d_p0_p2, gc_23)
    if c5 == c17:
        if z11 < z17:
            if z5 <= z11:
                return (2, 12, 6, South, South, dae42_5, gc_11, dae42_11)
            if not fus:
                if z5 >= z11 + 2:
                    fus = (3, 6, 12, South, North, dcur_5, d_p0_m2, gc_11)
    if c15 == c17:
        if z16 < z17:
            if z15 <= z16:
                return (2, 17, 16, West, West, dae42_15, gc_16, dae42_16)
            if not fus:
                if z15 >= z16 + 2:
                    fus = (3, 16, 17, West, East, dcur_15, d_m2_p0, gc_16)
    return fus

def bf42_18():
    fus = None
    if c25 == c18:
        if z24 < z18:
            if z25 <= z24:
                return (2, 25, 26, North, East, dae42_25, gc_24, dae42_24)
            if not fus:
                if z25 >= z24 + 2:
                    fus = (3, 26, 25, North, West, dcur_25, d_p1_p1, gc_24)
        if z19 < z18:
            if z25 <= z19:
                return (2, 20, 26, East, North, dae42_25, gc_19, dae42_19)
            if not fus:
                if z25 >= z19 + 2:
                    fus = (3, 26, 20, East, South, dcur_25, d_p1_p1, gc_19)
    if c13 == c18:
        if z19 < z18:
            if z13 <= z19:
                return (2, 20, 14, East, South, dae42_13, gc_19, dae42_19)
            if not fus:
                if z13 >= z19 + 2:
                    fus = (3, 14, 20, East, North, dcur_13, d_p1_m1, gc_19)
        if z12 < z18:
            if z13 <= z12:
                return (2, 13, 14, South, East, dae42_13, gc_12, dae42_12)
            if not fus:
                if z13 >= z12 + 2:
                    fus = (3, 14, 13, South, West, dcur_13, d_p1_m1, gc_12)
    if c30 == c18:
        if z24 < z18:
            if z30 <= z24:
                return (2, 25, 31, North, North, dae42_30, gc_24, dae42_24)
            if not fus:
                if z30 >= z24 + 2:
                    fus = (3, 31, 25, North, South, dcur_30, d_p0_p2, gc_24)
    if c20 == c18:
        if z19 < z18:
            if z20 <= z19:
                return (2, 20, 21, East, East, dae42_20, gc_19, dae42_19)
            if not fus:
                if z20 >= z19 + 2:
                    fus = (3, 21, 20, East, West, dcur_20, d_p2_p0, gc_19)
    if c6 == c18:
        if z12 < z18:
            if z6 <= z12:
                return (2, 13, 7, South, South, dae42_6, gc_12, dae42_12)
            if not fus:
                if z6 >= z12 + 2:
                    fus = (3, 7, 13, South, North, dcur_6, d_p0_m2, gc_12)
    return fus

def bf42_19():
    fus = None
    if c26 == c19:
        if z25 < z19:
            if z26 <= z25:
                return (2, 26, 27, North, East, dae42_26, gc_25, dae42_25)
            if not fus:
                if z26 >= z25 + 2:
                    fus = (3, 27, 26, North, West, dcur_26, d_p1_p1, gc_25)
        if z20 < z19:
            if z26 <= z20:
                return (2, 21, 27, East, North, dae42_26, gc_20, dae42_20)
            if not fus:
                if z26 >= z20 + 2:
                    fus = (3, 27, 21, East, South, dcur_26, d_p1_p1, gc_20)
    if c24 == c19:
        if z25 < z19:
            if z24 <= z25:
                return (2, 26, 25, North, West, dae42_24, gc_25, dae42_25)
            if not fus:
                if z24 >= z25 + 2:
                    fus = (3, 25, 26, North, East, dcur_24, d_m1_p1, gc_25)
        if z18 < z19:
            if z24 <= z18:
                return (2, 19, 25, West, North, dae42_24, gc_18, dae42_18)
            if not fus:
                if z24 >= z18 + 2:
                    fus = (3, 25, 19, West, South, dcur_24, d_m1_p1, gc_18)
    if c14 == c19:
        if z20 < z19:
            if z14 <= z20:
                return (2, 21, 15, East, South, dae42_14, gc_20, dae42_20)
            if not fus:
                if z14 >= z20 + 2:
                    fus = (3, 15, 21, East, North, dcur_14, d_p1_m1, gc_20)
        if z13 < z19:
            if z14 <= z13:
                return (2, 14, 15, South, East, dae42_14, gc_13, dae42_13)
            if not fus:
                if z14 >= z13 + 2:
                    fus = (3, 15, 14, South, West, dcur_14, d_p1_m1, gc_13)
    if c12 == c19:
        if z13 < z19:
            if z12 <= z13:
                return (2, 14, 13, South, West, dae42_12, gc_13, dae42_13)
            if not fus:
                if z12 >= z13 + 2:
                    fus = (3, 13, 14, South, East, dcur_12, d_m1_m1, gc_13)
        if z18 < z19:
            if z12 <= z18:
                return (2, 19, 13, West, South, dae42_12, gc_18, dae42_18)
            if not fus:
                if z12 >= z18 + 2:
                    fus = (3, 13, 19, West, North, dcur_12, d_m1_m1, gc_18)
    if c31 == c19:
        if z25 < z19:
            if z31 <= z25:
                return (2, 26, 32, North, North, dae42_31, gc_25, dae42_25)
            if not fus:
                if z31 >= z25 + 2:
                    fus = (3, 32, 26, North, South, dcur_31, d_p0_p2, gc_25)
    if c21 == c19:
        if z20 < z19:
            if z21 <= z20:
                return (2, 21, 22, East, East, dae42_21, gc_20, dae42_20)
            if not fus:
                if z21 >= z20 + 2:
                    fus = (3, 22, 21, East, West, dcur_21, d_p2_p0, gc_20)
    if c7 == c19:
        if z13 < z19:
            if z7 <= z13:
                return (2, 14, 8, South, South, dae42_7, gc_13, dae42_13)
            if not fus:
                if z7 >= z13 + 2:
                    fus = (3, 8, 14, South, North, dcur_7, d_p0_m2, gc_13)
    return fus

def bf42_20():
    fus = None
    if c27 == c20:
        if z26 < z20:
            if z27 <= z26:
                return (2, 27, 28, North, East, dae42_27, gc_26, dae42_26)
            if not fus:
                if z27 >= z26 + 2:
                    fus = (3, 28, 27, North, West, dcur_27, d_p1_p1, gc_26)
        if z21 < z20:
            if z27 <= z21:
                return (2, 22, 28, East, North, dae42_27, gc_21, dae42_21)
            if not fus:
                if z27 >= z21 + 2:
                    fus = (3, 28, 22, East, South, dcur_27, d_p1_p1, gc_21)
    if c25 == c20:
        if z26 < z20:
            if z25 <= z26:
                return (2, 27, 26, North, West, dae42_25, gc_26, dae42_26)
            if not fus:
                if z25 >= z26 + 2:
                    fus = (3, 26, 27, North, East, dcur_25, d_m1_p1, gc_26)
        if z19 < z20:
            if z25 <= z19:
                return (2, 20, 26, West, North, dae42_25, gc_19, dae42_19)
            if not fus:
                if z25 >= z19 + 2:
                    fus = (3, 26, 20, West, South, dcur_25, d_m1_p1, gc_19)
    if c15 == c20:
        if z21 < z20:
            if z15 <= z21:
                return (2, 22, 16, East, South, dae42_15, gc_21, dae42_21)
            if not fus:
                if z15 >= z21 + 2:
                    fus = (3, 16, 22, East, North, dcur_15, d_p1_m1, gc_21)
        if z14 < z20:
            if z15 <= z14:
                return (2, 15, 16, South, East, dae42_15, gc_14, dae42_14)
            if not fus:
                if z15 >= z14 + 2:
                    fus = (3, 16, 15, South, West, dcur_15, d_p1_m1, gc_14)
    if c13 == c20:
        if z14 < z20:
            if z13 <= z14:
                return (2, 15, 14, South, West, dae42_13, gc_14, dae42_14)
            if not fus:
                if z13 >= z14 + 2:
                    fus = (3, 14, 15, South, East, dcur_13, d_m1_m1, gc_14)
        if z19 < z20:
            if z13 <= z19:
                return (2, 20, 14, West, South, dae42_13, gc_19, dae42_19)
            if not fus:
                if z13 >= z19 + 2:
                    fus = (3, 14, 20, West, North, dcur_13, d_m1_m1, gc_19)
    if c32 == c20:
        if z26 < z20:
            if z32 <= z26:
                return (2, 27, 33, North, North, dae42_32, gc_26, dae42_26)
            if not fus:
                if z32 >= z26 + 2:
                    fus = (3, 33, 27, North, South, dcur_32, d_p0_p2, gc_26)
    if c22 == c20:
        if z21 < z20:
            if z22 <= z21:
                return (2, 22, 23, East, East, dae42_22, gc_21, dae42_21)
            if not fus:
                if z22 >= z21 + 2:
                    fus = (3, 23, 22, East, West, dcur_22, d_p2_p0, gc_21)
    if c8 == c20:
        if z14 < z20:
            if z8 <= z14:
                return (2, 15, 9, South, South, dae42_8, gc_14, dae42_14)
            if not fus:
                if z8 >= z14 + 2:
                    fus = (3, 9, 15, South, North, dcur_8, d_p0_m2, gc_14)
    if c18 == c20:
        if z19 < z20:
            if z18 <= z19:
                return (2, 20, 19, West, West, dae42_18, gc_19, dae42_19)
            if not fus:
                if z18 >= z19 + 2:
                    fus = (3, 19, 20, West, East, dcur_18, d_m2_p0, gc_19)
    return fus

def bf42_21():
    fus = None
    if c28 == c21:
        if z27 < z21:
            if z28 <= z27:
                return (2, 28, 29, North, East, dae42_28, gc_27, dae42_27)
            if not fus:
                if z28 >= z27 + 2:
                    fus = (3, 29, 28, North, West, dcur_28, d_p1_p1, gc_27)
        if z22 < z21:
            if z28 <= z22:
                return (2, 23, 29, East, North, dae42_28, gc_22, dae42_22)
            if not fus:
                if z28 >= z22 + 2:
                    fus = (3, 29, 23, East, South, dcur_28, d_p1_p1, gc_22)
    if c26 == c21:
        if z27 < z21:
            if z26 <= z27:
                return (2, 28, 27, North, West, dae42_26, gc_27, dae42_27)
            if not fus:
                if z26 >= z27 + 2:
                    fus = (3, 27, 28, North, East, dcur_26, d_m1_p1, gc_27)
        if z20 < z21:
            if z26 <= z20:
                return (2, 21, 27, West, North, dae42_26, gc_20, dae42_20)
            if not fus:
                if z26 >= z20 + 2:
                    fus = (3, 27, 21, West, South, dcur_26, d_m1_p1, gc_20)
    if c16 == c21:
        if z22 < z21:
            if z16 <= z22:
                return (2, 23, 17, East, South, dae42_16, gc_22, dae42_22)
            if not fus:
                if z16 >= z22 + 2:
                    fus = (3, 17, 23, East, North, dcur_16, d_p1_m1, gc_22)
        if z15 < z21:
            if z16 <= z15:
                return (2, 16, 17, South, East, dae42_16, gc_15, dae42_15)
            if not fus:
                if z16 >= z15 + 2:
                    fus = (3, 17, 16, South, West, dcur_16, d_p1_m1, gc_15)
    if c14 == c21:
        if z15 < z21:
            if z14 <= z15:
                return (2, 16, 15, South, West, dae42_14, gc_15, dae42_15)
            if not fus:
                if z14 >= z15 + 2:
                    fus = (3, 15, 16, South, East, dcur_14, d_m1_m1, gc_15)
        if z20 < z21:
            if z14 <= z20:
                return (2, 21, 15, West, South, dae42_14, gc_20, dae42_20)
            if not fus:
                if z14 >= z20 + 2:
                    fus = (3, 15, 21, West, North, dcur_14, d_m1_m1, gc_20)
    if c33 == c21:
        if z27 < z21:
            if z33 <= z27:
                return (2, 28, 34, North, North, dae42_33, gc_27, dae42_27)
            if not fus:
                if z33 >= z27 + 2:
                    fus = (3, 34, 28, North, South, dcur_33, d_p0_p2, gc_27)
    if c23 == c21:
        if z22 < z21:
            if z23 <= z22:
                return (2, 23, 24, East, East, dae42_23, gc_22, dae42_22)
            if not fus:
                if z23 >= z22 + 2:
                    fus = (3, 24, 23, East, West, dcur_23, d_p2_p0, gc_22)
    if c9 == c21:
        if z15 < z21:
            if z9 <= z15:
                return (2, 16, 10, South, South, dae42_9, gc_15, dae42_15)
            if not fus:
                if z9 >= z15 + 2:
                    fus = (3, 10, 16, South, North, dcur_9, d_p0_m2, gc_15)
    if c19 == c21:
        if z20 < z21:
            if z19 <= z20:
                return (2, 21, 20, West, West, dae42_19, gc_20, dae42_20)
            if not fus:
                if z19 >= z20 + 2:
                    fus = (3, 20, 21, West, East, dcur_19, d_m2_p0, gc_20)
    return fus

def bf42_22():
    fus = None
    if c29 == c22:
        if z28 < z22:
            if z29 <= z28:
                return (2, 29, 30, North, East, dae42_29, gc_28, dae42_28)
            if not fus:
                if z29 >= z28 + 2:
                    fus = (3, 30, 29, North, West, dcur_29, d_p1_p1, gc_28)
        if z23 < z22:
            if z29 <= z23:
                return (2, 24, 30, East, North, dae42_29, gc_23, dae42_23)
            if not fus:
                if z29 >= z23 + 2:
                    fus = (3, 30, 24, East, South, dcur_29, d_p1_p1, gc_23)
    if c27 == c22:
        if z28 < z22:
            if z27 <= z28:
                return (2, 29, 28, North, West, dae42_27, gc_28, dae42_28)
            if not fus:
                if z27 >= z28 + 2:
                    fus = (3, 28, 29, North, East, dcur_27, d_m1_p1, gc_28)
        if z21 < z22:
            if z27 <= z21:
                return (2, 22, 28, West, North, dae42_27, gc_21, dae42_21)
            if not fus:
                if z27 >= z21 + 2:
                    fus = (3, 28, 22, West, South, dcur_27, d_m1_p1, gc_21)
    if c17 == c22:
        if z23 < z22:
            if z17 <= z23:
                return (2, 24, 18, East, South, dae42_17, gc_23, dae42_23)
            if not fus:
                if z17 >= z23 + 2:
                    fus = (3, 18, 24, East, North, dcur_17, d_p1_m1, gc_23)
        if z16 < z22:
            if z17 <= z16:
                return (2, 17, 18, South, East, dae42_17, gc_16, dae42_16)
            if not fus:
                if z17 >= z16 + 2:
                    fus = (3, 18, 17, South, West, dcur_17, d_p1_m1, gc_16)
    if c15 == c22:
        if z16 < z22:
            if z15 <= z16:
                return (2, 17, 16, South, West, dae42_15, gc_16, dae42_16)
            if not fus:
                if z15 >= z16 + 2:
                    fus = (3, 16, 17, South, East, dcur_15, d_m1_m1, gc_16)
        if z21 < z22:
            if z15 <= z21:
                return (2, 22, 16, West, South, dae42_15, gc_21, dae42_21)
            if not fus:
                if z15 >= z21 + 2:
                    fus = (3, 16, 22, West, North, dcur_15, d_m1_m1, gc_21)
    if c34 == c22:
        if z28 < z22:
            if z34 <= z28:
                return (2, 29, 35, North, North, dae42_34, gc_28, dae42_28)
            if not fus:
                if z34 >= z28 + 2:
                    fus = (3, 35, 29, North, South, dcur_34, d_p0_p2, gc_28)
    if c10 == c22:
        if z16 < z22:
            if z10 <= z16:
                return (2, 17, 11, South, South, dae42_10, gc_16, dae42_16)
            if not fus:
                if z10 >= z16 + 2:
                    fus = (3, 11, 17, South, North, dcur_10, d_p0_m2, gc_16)
    if c20 == c22:
        if z21 < z22:
            if z20 <= z21:
                return (2, 22, 21, West, West, dae42_20, gc_21, dae42_21)
            if not fus:
                if z20 >= z21 + 2:
                    fus = (3, 21, 22, West, East, dcur_20, d_m2_p0, gc_21)
    return fus

def bf42_23():
    fus = None
    if c28 == c23:
        if z29 < z23:
            if z28 <= z29:
                return (2, 30, 29, North, West, dae42_28, gc_29, dae42_29)
            if not fus:
                if z28 >= z29 + 2:
                    fus = (3, 29, 30, North, East, dcur_28, d_m1_p1, gc_29)
        if z22 < z23:
            if z28 <= z22:
                return (2, 23, 29, West, North, dae42_28, gc_22, dae42_22)
            if not fus:
                if z28 >= z22 + 2:
                    fus = (3, 29, 23, West, South, dcur_28, d_m1_p1, gc_22)
    if c16 == c23:
        if z17 < z23:
            if z16 <= z17:
                return (2, 18, 17, South, West, dae42_16, gc_17, dae42_17)
            if not fus:
                if z16 >= z17 + 2:
                    fus = (3, 17, 18, South, East, dcur_16, d_m1_m1, gc_17)
        if z22 < z23:
            if z16 <= z22:
                return (2, 23, 17, West, South, dae42_16, gc_22, dae42_22)
            if not fus:
                if z16 >= z22 + 2:
                    fus = (3, 17, 23, West, North, dcur_16, d_m1_m1, gc_22)
    if c35 == c23:
        if z29 < z23:
            if z35 <= z29:
                return (2, 30, 36, North, North, dae42_35, gc_29, dae42_29)
            if not fus:
                if z35 >= z29 + 2:
                    fus = (3, 36, 30, North, South, dcur_35, d_p0_p2, gc_29)
    if c11 == c23:
        if z17 < z23:
            if z11 <= z17:
                return (2, 18, 12, South, South, dae42_11, gc_17, dae42_17)
            if not fus:
                if z11 >= z17 + 2:
                    fus = (3, 12, 18, South, North, dcur_11, d_p0_m2, gc_17)
    if c21 == c23:
        if z22 < z23:
            if z21 <= z22:
                return (2, 23, 22, West, West, dae42_21, gc_22, dae42_22)
            if not fus:
                if z21 >= z22 + 2:
                    fus = (3, 22, 23, West, East, dcur_21, d_m2_p0, gc_22)
    return fus

def bf42_24():
    fus = None
    if c31 == c24:
        if z30 < z24:
            if z31 <= z30:
                return (2, 31, 32, North, East, dae42_31, gc_30, dae42_30)
            if not fus:
                if z31 >= z30 + 2:
                    fus = (3, 32, 31, North, West, dcur_31, d_p1_p1, gc_30)
        if z25 < z24:
            if z31 <= z25:
                return (2, 26, 32, East, North, dae42_31, gc_25, dae42_25)
            if not fus:
                if z31 >= z25 + 2:
                    fus = (3, 32, 26, East, South, dcur_31, d_p1_p1, gc_25)
    if c19 == c24:
        if z25 < z24:
            if z19 <= z25:
                return (2, 26, 20, East, South, dae42_19, gc_25, dae42_25)
            if not fus:
                if z19 >= z25 + 2:
                    fus = (3, 20, 26, East, North, dcur_19, d_p1_m1, gc_25)
        if z18 < z24:
            if z19 <= z18:
                return (2, 19, 20, South, East, dae42_19, gc_18, dae42_18)
            if not fus:
                if z19 >= z18 + 2:
                    fus = (3, 20, 19, South, West, dcur_19, d_p1_m1, gc_18)
    if c36 == c24:
        if z30 < z24:
            if z36 <= z30:
                return (2, 31, 37, North, North, dae42_36, gc_30, dae42_30)
            if not fus:
                if z36 >= z30 + 2:
                    fus = (3, 37, 31, North, South, dcur_36, d_p0_p2, gc_30)
    if c26 == c24:
        if z25 < z24:
            if z26 <= z25:
                return (2, 26, 27, East, East, dae42_26, gc_25, dae42_25)
            if not fus:
                if z26 >= z25 + 2:
                    fus = (3, 27, 26, East, West, dcur_26, d_p2_p0, gc_25)
    if c12 == c24:
        if z18 < z24:
            if z12 <= z18:
                return (2, 19, 13, South, South, dae42_12, gc_18, dae42_18)
            if not fus:
                if z12 >= z18 + 2:
                    fus = (3, 13, 19, South, North, dcur_12, d_p0_m2, gc_18)
    return fus

def bf42_25():
    fus = None
    if c32 == c25:
        if z31 < z25:
            if z32 <= z31:
                return (2, 32, 33, North, East, dae42_32, gc_31, dae42_31)
            if not fus:
                if z32 >= z31 + 2:
                    fus = (3, 33, 32, North, West, dcur_32, d_p1_p1, gc_31)
        if z26 < z25:
            if z32 <= z26:
                return (2, 27, 33, East, North, dae42_32, gc_26, dae42_26)
            if not fus:
                if z32 >= z26 + 2:
                    fus = (3, 33, 27, East, South, dcur_32, d_p1_p1, gc_26)
    if c30 == c25:
        if z31 < z25:
            if z30 <= z31:
                return (2, 32, 31, North, West, dae42_30, gc_31, dae42_31)
            if not fus:
                if z30 >= z31 + 2:
                    fus = (3, 31, 32, North, East, dcur_30, d_m1_p1, gc_31)
        if z24 < z25:
            if z30 <= z24:
                return (2, 25, 31, West, North, dae42_30, gc_24, dae42_24)
            if not fus:
                if z30 >= z24 + 2:
                    fus = (3, 31, 25, West, South, dcur_30, d_m1_p1, gc_24)
    if c20 == c25:
        if z26 < z25:
            if z20 <= z26:
                return (2, 27, 21, East, South, dae42_20, gc_26, dae42_26)
            if not fus:
                if z20 >= z26 + 2:
                    fus = (3, 21, 27, East, North, dcur_20, d_p1_m1, gc_26)
        if z19 < z25:
            if z20 <= z19:
                return (2, 20, 21, South, East, dae42_20, gc_19, dae42_19)
            if not fus:
                if z20 >= z19 + 2:
                    fus = (3, 21, 20, South, West, dcur_20, d_p1_m1, gc_19)
    if c18 == c25:
        if z19 < z25:
            if z18 <= z19:
                return (2, 20, 19, South, West, dae42_18, gc_19, dae42_19)
            if not fus:
                if z18 >= z19 + 2:
                    fus = (3, 19, 20, South, East, dcur_18, d_m1_m1, gc_19)
        if z24 < z25:
            if z18 <= z24:
                return (2, 25, 19, West, South, dae42_18, gc_24, dae42_24)
            if not fus:
                if z18 >= z24 + 2:
                    fus = (3, 19, 25, West, North, dcur_18, d_m1_m1, gc_24)
    if c37 == c25:
        if z31 < z25:
            if z37 <= z31:
                return (2, 32, 38, North, North, dae42_37, gc_31, dae42_31)
            if not fus:
                if z37 >= z31 + 2:
                    fus = (3, 38, 32, North, South, dcur_37, d_p0_p2, gc_31)
    if c27 == c25:
        if z26 < z25:
            if z27 <= z26:
                return (2, 27, 28, East, East, dae42_27, gc_26, dae42_26)
            if not fus:
                if z27 >= z26 + 2:
                    fus = (3, 28, 27, East, West, dcur_27, d_p2_p0, gc_26)
    if c13 == c25:
        if z19 < z25:
            if z13 <= z19:
                return (2, 20, 14, South, South, dae42_13, gc_19, dae42_19)
            if not fus:
                if z13 >= z19 + 2:
                    fus = (3, 14, 20, South, North, dcur_13, d_p0_m2, gc_19)
    return fus

def bf42_26():
    fus = None
    if c33 == c26:
        if z32 < z26:
            if z33 <= z32:
                return (2, 33, 34, North, East, dae42_33, gc_32, dae42_32)
            if not fus:
                if z33 >= z32 + 2:
                    fus = (3, 34, 33, North, West, dcur_33, d_p1_p1, gc_32)
        if z27 < z26:
            if z33 <= z27:
                return (2, 28, 34, East, North, dae42_33, gc_27, dae42_27)
            if not fus:
                if z33 >= z27 + 2:
                    fus = (3, 34, 28, East, South, dcur_33, d_p1_p1, gc_27)
    if c31 == c26:
        if z32 < z26:
            if z31 <= z32:
                return (2, 33, 32, North, West, dae42_31, gc_32, dae42_32)
            if not fus:
                if z31 >= z32 + 2:
                    fus = (3, 32, 33, North, East, dcur_31, d_m1_p1, gc_32)
        if z25 < z26:
            if z31 <= z25:
                return (2, 26, 32, West, North, dae42_31, gc_25, dae42_25)
            if not fus:
                if z31 >= z25 + 2:
                    fus = (3, 32, 26, West, South, dcur_31, d_m1_p1, gc_25)
    if c21 == c26:
        if z27 < z26:
            if z21 <= z27:
                return (2, 28, 22, East, South, dae42_21, gc_27, dae42_27)
            if not fus:
                if z21 >= z27 + 2:
                    fus = (3, 22, 28, East, North, dcur_21, d_p1_m1, gc_27)
        if z20 < z26:
            if z21 <= z20:
                return (2, 21, 22, South, East, dae42_21, gc_20, dae42_20)
            if not fus:
                if z21 >= z20 + 2:
                    fus = (3, 22, 21, South, West, dcur_21, d_p1_m1, gc_20)
    if c19 == c26:
        if z20 < z26:
            if z19 <= z20:
                return (2, 21, 20, South, West, dae42_19, gc_20, dae42_20)
            if not fus:
                if z19 >= z20 + 2:
                    fus = (3, 20, 21, South, East, dcur_19, d_m1_m1, gc_20)
        if z25 < z26:
            if z19 <= z25:
                return (2, 26, 20, West, South, dae42_19, gc_25, dae42_25)
            if not fus:
                if z19 >= z25 + 2:
                    fus = (3, 20, 26, West, North, dcur_19, d_m1_m1, gc_25)
    if c38 == c26:
        if z32 < z26:
            if z38 <= z32:
                return (2, 33, 39, North, North, dae42_38, gc_32, dae42_32)
            if not fus:
                if z38 >= z32 + 2:
                    fus = (3, 39, 33, North, South, dcur_38, d_p0_p2, gc_32)
    if c28 == c26:
        if z27 < z26:
            if z28 <= z27:
                return (2, 28, 29, East, East, dae42_28, gc_27, dae42_27)
            if not fus:
                if z28 >= z27 + 2:
                    fus = (3, 29, 28, East, West, dcur_28, d_p2_p0, gc_27)
    if c14 == c26:
        if z20 < z26:
            if z14 <= z20:
                return (2, 21, 15, South, South, dae42_14, gc_20, dae42_20)
            if not fus:
                if z14 >= z20 + 2:
                    fus = (3, 15, 21, South, North, dcur_14, d_p0_m2, gc_20)
    if c24 == c26:
        if z25 < z26:
            if z24 <= z25:
                return (2, 26, 25, West, West, dae42_24, gc_25, dae42_25)
            if not fus:
                if z24 >= z25 + 2:
                    fus = (3, 25, 26, West, East, dcur_24, d_m2_p0, gc_25)
    return fus

def bf42_27():
    fus = None
    if c34 == c27:
        if z33 < z27:
            if z34 <= z33:
                return (2, 34, 35, North, East, dae42_34, gc_33, dae42_33)
            if not fus:
                if z34 >= z33 + 2:
                    fus = (3, 35, 34, North, West, dcur_34, d_p1_p1, gc_33)
        if z28 < z27:
            if z34 <= z28:
                return (2, 29, 35, East, North, dae42_34, gc_28, dae42_28)
            if not fus:
                if z34 >= z28 + 2:
                    fus = (3, 35, 29, East, South, dcur_34, d_p1_p1, gc_28)
    if c32 == c27:
        if z33 < z27:
            if z32 <= z33:
                return (2, 34, 33, North, West, dae42_32, gc_33, dae42_33)
            if not fus:
                if z32 >= z33 + 2:
                    fus = (3, 33, 34, North, East, dcur_32, d_m1_p1, gc_33)
        if z26 < z27:
            if z32 <= z26:
                return (2, 27, 33, West, North, dae42_32, gc_26, dae42_26)
            if not fus:
                if z32 >= z26 + 2:
                    fus = (3, 33, 27, West, South, dcur_32, d_m1_p1, gc_26)
    if c22 == c27:
        if z28 < z27:
            if z22 <= z28:
                return (2, 29, 23, East, South, dae42_22, gc_28, dae42_28)
            if not fus:
                if z22 >= z28 + 2:
                    fus = (3, 23, 29, East, North, dcur_22, d_p1_m1, gc_28)
        if z21 < z27:
            if z22 <= z21:
                return (2, 22, 23, South, East, dae42_22, gc_21, dae42_21)
            if not fus:
                if z22 >= z21 + 2:
                    fus = (3, 23, 22, South, West, dcur_22, d_p1_m1, gc_21)
    if c20 == c27:
        if z21 < z27:
            if z20 <= z21:
                return (2, 22, 21, South, West, dae42_20, gc_21, dae42_21)
            if not fus:
                if z20 >= z21 + 2:
                    fus = (3, 21, 22, South, East, dcur_20, d_m1_m1, gc_21)
        if z26 < z27:
            if z20 <= z26:
                return (2, 27, 21, West, South, dae42_20, gc_26, dae42_26)
            if not fus:
                if z20 >= z26 + 2:
                    fus = (3, 21, 27, West, North, dcur_20, d_m1_m1, gc_26)
    if c39 == c27:
        if z33 < z27:
            if z39 <= z33:
                return (2, 34, 40, North, North, dae42_39, gc_33, dae42_33)
            if not fus:
                if z39 >= z33 + 2:
                    fus = (3, 40, 34, North, South, dcur_39, d_p0_p2, gc_33)
    if c29 == c27:
        if z28 < z27:
            if z29 <= z28:
                return (2, 29, 30, East, East, dae42_29, gc_28, dae42_28)
            if not fus:
                if z29 >= z28 + 2:
                    fus = (3, 30, 29, East, West, dcur_29, d_p2_p0, gc_28)
    if c15 == c27:
        if z21 < z27:
            if z15 <= z21:
                return (2, 22, 16, South, South, dae42_15, gc_21, dae42_21)
            if not fus:
                if z15 >= z21 + 2:
                    fus = (3, 16, 22, South, North, dcur_15, d_p0_m2, gc_21)
    if c25 == c27:
        if z26 < z27:
            if z25 <= z26:
                return (2, 27, 26, West, West, dae42_25, gc_26, dae42_26)
            if not fus:
                if z25 >= z26 + 2:
                    fus = (3, 26, 27, West, East, dcur_25, d_m2_p0, gc_26)
    return fus

def bf42_28():
    fus = None
    if c35 == c28:
        if z34 < z28:
            if z35 <= z34:
                return (2, 35, 36, North, East, dae42_35, gc_34, dae42_34)
            if not fus:
                if z35 >= z34 + 2:
                    fus = (3, 36, 35, North, West, dcur_35, d_p1_p1, gc_34)
        if z29 < z28:
            if z35 <= z29:
                return (2, 30, 36, East, North, dae42_35, gc_29, dae42_29)
            if not fus:
                if z35 >= z29 + 2:
                    fus = (3, 36, 30, East, South, dcur_35, d_p1_p1, gc_29)
    if c33 == c28:
        if z34 < z28:
            if z33 <= z34:
                return (2, 35, 34, North, West, dae42_33, gc_34, dae42_34)
            if not fus:
                if z33 >= z34 + 2:
                    fus = (3, 34, 35, North, East, dcur_33, d_m1_p1, gc_34)
        if z27 < z28:
            if z33 <= z27:
                return (2, 28, 34, West, North, dae42_33, gc_27, dae42_27)
            if not fus:
                if z33 >= z27 + 2:
                    fus = (3, 34, 28, West, South, dcur_33, d_m1_p1, gc_27)
    if c23 == c28:
        if z29 < z28:
            if z23 <= z29:
                return (2, 30, 24, East, South, dae42_23, gc_29, dae42_29)
            if not fus:
                if z23 >= z29 + 2:
                    fus = (3, 24, 30, East, North, dcur_23, d_p1_m1, gc_29)
        if z22 < z28:
            if z23 <= z22:
                return (2, 23, 24, South, East, dae42_23, gc_22, dae42_22)
            if not fus:
                if z23 >= z22 + 2:
                    fus = (3, 24, 23, South, West, dcur_23, d_p1_m1, gc_22)
    if c21 == c28:
        if z22 < z28:
            if z21 <= z22:
                return (2, 23, 22, South, West, dae42_21, gc_22, dae42_22)
            if not fus:
                if z21 >= z22 + 2:
                    fus = (3, 22, 23, South, East, dcur_21, d_m1_m1, gc_22)
        if z27 < z28:
            if z21 <= z27:
                return (2, 28, 22, West, South, dae42_21, gc_27, dae42_27)
            if not fus:
                if z21 >= z27 + 2:
                    fus = (3, 22, 28, West, North, dcur_21, d_m1_m1, gc_27)
    if c40 == c28:
        if z34 < z28:
            if z40 <= z34:
                return (2, 35, 41, North, North, dae42_40, gc_34, dae42_34)
            if not fus:
                if z40 >= z34 + 2:
                    fus = (3, 41, 35, North, South, dcur_40, d_p0_p2, gc_34)
    if c16 == c28:
        if z22 < z28:
            if z16 <= z22:
                return (2, 23, 17, South, South, dae42_16, gc_22, dae42_22)
            if not fus:
                if z16 >= z22 + 2:
                    fus = (3, 17, 23, South, North, dcur_16, d_p0_m2, gc_22)
    if c26 == c28:
        if z27 < z28:
            if z26 <= z27:
                return (2, 28, 27, West, West, dae42_26, gc_27, dae42_27)
            if not fus:
                if z26 >= z27 + 2:
                    fus = (3, 27, 28, West, East, dcur_26, d_m2_p0, gc_27)
    return fus

def bf42_29():
    fus = None
    if c34 == c29:
        if z35 < z29:
            if z34 <= z35:
                return (2, 36, 35, North, West, dae42_34, gc_35, dae42_35)
            if not fus:
                if z34 >= z35 + 2:
                    fus = (3, 35, 36, North, East, dcur_34, d_m1_p1, gc_35)
        if z28 < z29:
            if z34 <= z28:
                return (2, 29, 35, West, North, dae42_34, gc_28, dae42_28)
            if not fus:
                if z34 >= z28 + 2:
                    fus = (3, 35, 29, West, South, dcur_34, d_m1_p1, gc_28)
    if c22 == c29:
        if z23 < z29:
            if z22 <= z23:
                return (2, 24, 23, South, West, dae42_22, gc_23, dae42_23)
            if not fus:
                if z22 >= z23 + 2:
                    fus = (3, 23, 24, South, East, dcur_22, d_m1_m1, gc_23)
        if z28 < z29:
            if z22 <= z28:
                return (2, 29, 23, West, South, dae42_22, gc_28, dae42_28)
            if not fus:
                if z22 >= z28 + 2:
                    fus = (3, 23, 29, West, North, dcur_22, d_m1_m1, gc_28)
    if c41 == c29:
        if z35 < z29:
            if z41 <= z35:
                return (2, 36, 42, North, North, dae42_41, gc_35, dae42_35)
            if not fus:
                if z41 >= z35 + 2:
                    fus = (3, 42, 36, North, South, dcur_41, d_p0_p2, gc_35)
    if c17 == c29:
        if z23 < z29:
            if z17 <= z23:
                return (2, 24, 18, South, South, dae42_17, gc_23, dae42_23)
            if not fus:
                if z17 >= z23 + 2:
                    fus = (3, 18, 24, South, North, dcur_17, d_p0_m2, gc_23)
    if c27 == c29:
        if z28 < z29:
            if z27 <= z28:
                return (2, 29, 28, West, West, dae42_27, gc_28, dae42_28)
            if not fus:
                if z27 >= z28 + 2:
                    fus = (3, 28, 29, West, East, dcur_27, d_m2_p0, gc_28)
    return fus

def bf42_30():
    fus = None
    if c37 == c30:
        if z36 < z30:
            if z37 <= z36:
                return (2, 37, 38, North, East, dae42_37, gc_36, dae42_36)
            if not fus:
                if z37 >= z36 + 2:
                    fus = (3, 38, 37, North, West, dcur_37, d_p1_p1, gc_36)
        if z31 < z30:
            if z37 <= z31:
                return (2, 32, 38, East, North, dae42_37, gc_31, dae42_31)
            if not fus:
                if z37 >= z31 + 2:
                    fus = (3, 38, 32, East, South, dcur_37, d_p1_p1, gc_31)
    if c25 == c30:
        if z31 < z30:
            if z25 <= z31:
                return (2, 32, 26, East, South, dae42_25, gc_31, dae42_31)
            if not fus:
                if z25 >= z31 + 2:
                    fus = (3, 26, 32, East, North, dcur_25, d_p1_m1, gc_31)
        if z24 < z30:
            if z25 <= z24:
                return (2, 25, 26, South, East, dae42_25, gc_24, dae42_24)
            if not fus:
                if z25 >= z24 + 2:
                    fus = (3, 26, 25, South, West, dcur_25, d_p1_m1, gc_24)
    if c32 == c30:
        if z31 < z30:
            if z32 <= z31:
                return (2, 32, 33, East, East, dae42_32, gc_31, dae42_31)
            if not fus:
                if z32 >= z31 + 2:
                    fus = (3, 33, 32, East, West, dcur_32, d_p2_p0, gc_31)
    if c18 == c30:
        if z24 < z30:
            if z18 <= z24:
                return (2, 25, 19, South, South, dae42_18, gc_24, dae42_24)
            if not fus:
                if z18 >= z24 + 2:
                    fus = (3, 19, 25, South, North, dcur_18, d_p0_m2, gc_24)
    return fus

def bf42_31():
    fus = None
    if c38 == c31:
        if z37 < z31:
            if z38 <= z37:
                return (2, 38, 39, North, East, dae42_38, gc_37, dae42_37)
            if not fus:
                if z38 >= z37 + 2:
                    fus = (3, 39, 38, North, West, dcur_38, d_p1_p1, gc_37)
        if z32 < z31:
            if z38 <= z32:
                return (2, 33, 39, East, North, dae42_38, gc_32, dae42_32)
            if not fus:
                if z38 >= z32 + 2:
                    fus = (3, 39, 33, East, South, dcur_38, d_p1_p1, gc_32)
    if c36 == c31:
        if z37 < z31:
            if z36 <= z37:
                return (2, 38, 37, North, West, dae42_36, gc_37, dae42_37)
            if not fus:
                if z36 >= z37 + 2:
                    fus = (3, 37, 38, North, East, dcur_36, d_m1_p1, gc_37)
        if z30 < z31:
            if z36 <= z30:
                return (2, 31, 37, West, North, dae42_36, gc_30, dae42_30)
            if not fus:
                if z36 >= z30 + 2:
                    fus = (3, 37, 31, West, South, dcur_36, d_m1_p1, gc_30)
    if c26 == c31:
        if z32 < z31:
            if z26 <= z32:
                return (2, 33, 27, East, South, dae42_26, gc_32, dae42_32)
            if not fus:
                if z26 >= z32 + 2:
                    fus = (3, 27, 33, East, North, dcur_26, d_p1_m1, gc_32)
        if z25 < z31:
            if z26 <= z25:
                return (2, 26, 27, South, East, dae42_26, gc_25, dae42_25)
            if not fus:
                if z26 >= z25 + 2:
                    fus = (3, 27, 26, South, West, dcur_26, d_p1_m1, gc_25)
    if c24 == c31:
        if z25 < z31:
            if z24 <= z25:
                return (2, 26, 25, South, West, dae42_24, gc_25, dae42_25)
            if not fus:
                if z24 >= z25 + 2:
                    fus = (3, 25, 26, South, East, dcur_24, d_m1_m1, gc_25)
        if z30 < z31:
            if z24 <= z30:
                return (2, 31, 25, West, South, dae42_24, gc_30, dae42_30)
            if not fus:
                if z24 >= z30 + 2:
                    fus = (3, 25, 31, West, North, dcur_24, d_m1_m1, gc_30)
    if c33 == c31:
        if z32 < z31:
            if z33 <= z32:
                return (2, 33, 34, East, East, dae42_33, gc_32, dae42_32)
            if not fus:
                if z33 >= z32 + 2:
                    fus = (3, 34, 33, East, West, dcur_33, d_p2_p0, gc_32)
    if c19 == c31:
        if z25 < z31:
            if z19 <= z25:
                return (2, 26, 20, South, South, dae42_19, gc_25, dae42_25)
            if not fus:
                if z19 >= z25 + 2:
                    fus = (3, 20, 26, South, North, dcur_19, d_p0_m2, gc_25)
    return fus

def bf42_32():
    fus = None
    if c39 == c32:
        if z38 < z32:
            if z39 <= z38:
                return (2, 39, 40, North, East, dae42_39, gc_38, dae42_38)
            if not fus:
                if z39 >= z38 + 2:
                    fus = (3, 40, 39, North, West, dcur_39, d_p1_p1, gc_38)
        if z33 < z32:
            if z39 <= z33:
                return (2, 34, 40, East, North, dae42_39, gc_33, dae42_33)
            if not fus:
                if z39 >= z33 + 2:
                    fus = (3, 40, 34, East, South, dcur_39, d_p1_p1, gc_33)
    if c37 == c32:
        if z38 < z32:
            if z37 <= z38:
                return (2, 39, 38, North, West, dae42_37, gc_38, dae42_38)
            if not fus:
                if z37 >= z38 + 2:
                    fus = (3, 38, 39, North, East, dcur_37, d_m1_p1, gc_38)
        if z31 < z32:
            if z37 <= z31:
                return (2, 32, 38, West, North, dae42_37, gc_31, dae42_31)
            if not fus:
                if z37 >= z31 + 2:
                    fus = (3, 38, 32, West, South, dcur_37, d_m1_p1, gc_31)
    if c27 == c32:
        if z33 < z32:
            if z27 <= z33:
                return (2, 34, 28, East, South, dae42_27, gc_33, dae42_33)
            if not fus:
                if z27 >= z33 + 2:
                    fus = (3, 28, 34, East, North, dcur_27, d_p1_m1, gc_33)
        if z26 < z32:
            if z27 <= z26:
                return (2, 27, 28, South, East, dae42_27, gc_26, dae42_26)
            if not fus:
                if z27 >= z26 + 2:
                    fus = (3, 28, 27, South, West, dcur_27, d_p1_m1, gc_26)
    if c25 == c32:
        if z26 < z32:
            if z25 <= z26:
                return (2, 27, 26, South, West, dae42_25, gc_26, dae42_26)
            if not fus:
                if z25 >= z26 + 2:
                    fus = (3, 26, 27, South, East, dcur_25, d_m1_m1, gc_26)
        if z31 < z32:
            if z25 <= z31:
                return (2, 32, 26, West, South, dae42_25, gc_31, dae42_31)
            if not fus:
                if z25 >= z31 + 2:
                    fus = (3, 26, 32, West, North, dcur_25, d_m1_m1, gc_31)
    if c34 == c32:
        if z33 < z32:
            if z34 <= z33:
                return (2, 34, 35, East, East, dae42_34, gc_33, dae42_33)
            if not fus:
                if z34 >= z33 + 2:
                    fus = (3, 35, 34, East, West, dcur_34, d_p2_p0, gc_33)
    if c20 == c32:
        if z26 < z32:
            if z20 <= z26:
                return (2, 27, 21, South, South, dae42_20, gc_26, dae42_26)
            if not fus:
                if z20 >= z26 + 2:
                    fus = (3, 21, 27, South, North, dcur_20, d_p0_m2, gc_26)
    if c30 == c32:
        if z31 < z32:
            if z30 <= z31:
                return (2, 32, 31, West, West, dae42_30, gc_31, dae42_31)
            if not fus:
                if z30 >= z31 + 2:
                    fus = (3, 31, 32, West, East, dcur_30, d_m2_p0, gc_31)
    return fus

def bf42_33():
    fus = None
    if c40 == c33:
        if z39 < z33:
            if z40 <= z39:
                return (2, 40, 41, North, East, dae42_40, gc_39, dae42_39)
            if not fus:
                if z40 >= z39 + 2:
                    fus = (3, 41, 40, North, West, dcur_40, d_p1_p1, gc_39)
        if z34 < z33:
            if z40 <= z34:
                return (2, 35, 41, East, North, dae42_40, gc_34, dae42_34)
            if not fus:
                if z40 >= z34 + 2:
                    fus = (3, 41, 35, East, South, dcur_40, d_p1_p1, gc_34)
    if c38 == c33:
        if z39 < z33:
            if z38 <= z39:
                return (2, 40, 39, North, West, dae42_38, gc_39, dae42_39)
            if not fus:
                if z38 >= z39 + 2:
                    fus = (3, 39, 40, North, East, dcur_38, d_m1_p1, gc_39)
        if z32 < z33:
            if z38 <= z32:
                return (2, 33, 39, West, North, dae42_38, gc_32, dae42_32)
            if not fus:
                if z38 >= z32 + 2:
                    fus = (3, 39, 33, West, South, dcur_38, d_m1_p1, gc_32)
    if c28 == c33:
        if z34 < z33:
            if z28 <= z34:
                return (2, 35, 29, East, South, dae42_28, gc_34, dae42_34)
            if not fus:
                if z28 >= z34 + 2:
                    fus = (3, 29, 35, East, North, dcur_28, d_p1_m1, gc_34)
        if z27 < z33:
            if z28 <= z27:
                return (2, 28, 29, South, East, dae42_28, gc_27, dae42_27)
            if not fus:
                if z28 >= z27 + 2:
                    fus = (3, 29, 28, South, West, dcur_28, d_p1_m1, gc_27)
    if c26 == c33:
        if z27 < z33:
            if z26 <= z27:
                return (2, 28, 27, South, West, dae42_26, gc_27, dae42_27)
            if not fus:
                if z26 >= z27 + 2:
                    fus = (3, 27, 28, South, East, dcur_26, d_m1_m1, gc_27)
        if z32 < z33:
            if z26 <= z32:
                return (2, 33, 27, West, South, dae42_26, gc_32, dae42_32)
            if not fus:
                if z26 >= z32 + 2:
                    fus = (3, 27, 33, West, North, dcur_26, d_m1_m1, gc_32)
    if c35 == c33:
        if z34 < z33:
            if z35 <= z34:
                return (2, 35, 36, East, East, dae42_35, gc_34, dae42_34)
            if not fus:
                if z35 >= z34 + 2:
                    fus = (3, 36, 35, East, West, dcur_35, d_p2_p0, gc_34)
    if c21 == c33:
        if z27 < z33:
            if z21 <= z27:
                return (2, 28, 22, South, South, dae42_21, gc_27, dae42_27)
            if not fus:
                if z21 >= z27 + 2:
                    fus = (3, 22, 28, South, North, dcur_21, d_p0_m2, gc_27)
    if c31 == c33:
        if z32 < z33:
            if z31 <= z32:
                return (2, 33, 32, West, West, dae42_31, gc_32, dae42_32)
            if not fus:
                if z31 >= z32 + 2:
                    fus = (3, 32, 33, West, East, dcur_31, d_m2_p0, gc_32)
    return fus

def bf42_34():
    fus = None
    if c41 == c34:
        if z40 < z34:
            if z41 <= z40:
                return (2, 41, 42, North, East, dae42_41, gc_40, dae42_40)
            if not fus:
                if z41 >= z40 + 2:
                    fus = (3, 42, 41, North, West, dcur_41, d_p1_p1, gc_40)
        if z35 < z34:
            if z41 <= z35:
                return (2, 36, 42, East, North, dae42_41, gc_35, dae42_35)
            if not fus:
                if z41 >= z35 + 2:
                    fus = (3, 42, 36, East, South, dcur_41, d_p1_p1, gc_35)
    if c39 == c34:
        if z40 < z34:
            if z39 <= z40:
                return (2, 41, 40, North, West, dae42_39, gc_40, dae42_40)
            if not fus:
                if z39 >= z40 + 2:
                    fus = (3, 40, 41, North, East, dcur_39, d_m1_p1, gc_40)
        if z33 < z34:
            if z39 <= z33:
                return (2, 34, 40, West, North, dae42_39, gc_33, dae42_33)
            if not fus:
                if z39 >= z33 + 2:
                    fus = (3, 40, 34, West, South, dcur_39, d_m1_p1, gc_33)
    if c29 == c34:
        if z35 < z34:
            if z29 <= z35:
                return (2, 36, 30, East, South, dae42_29, gc_35, dae42_35)
            if not fus:
                if z29 >= z35 + 2:
                    fus = (3, 30, 36, East, North, dcur_29, d_p1_m1, gc_35)
        if z28 < z34:
            if z29 <= z28:
                return (2, 29, 30, South, East, dae42_29, gc_28, dae42_28)
            if not fus:
                if z29 >= z28 + 2:
                    fus = (3, 30, 29, South, West, dcur_29, d_p1_m1, gc_28)
    if c27 == c34:
        if z28 < z34:
            if z27 <= z28:
                return (2, 29, 28, South, West, dae42_27, gc_28, dae42_28)
            if not fus:
                if z27 >= z28 + 2:
                    fus = (3, 28, 29, South, East, dcur_27, d_m1_m1, gc_28)
        if z33 < z34:
            if z27 <= z33:
                return (2, 34, 28, West, South, dae42_27, gc_33, dae42_33)
            if not fus:
                if z27 >= z33 + 2:
                    fus = (3, 28, 34, West, North, dcur_27, d_m1_m1, gc_33)
    if c22 == c34:
        if z28 < z34:
            if z22 <= z28:
                return (2, 29, 23, South, South, dae42_22, gc_28, dae42_28)
            if not fus:
                if z22 >= z28 + 2:
                    fus = (3, 23, 29, South, North, dcur_22, d_p0_m2, gc_28)
    if c32 == c34:
        if z33 < z34:
            if z32 <= z33:
                return (2, 34, 33, West, West, dae42_32, gc_33, dae42_33)
            if not fus:
                if z32 >= z33 + 2:
                    fus = (3, 33, 34, West, East, dcur_32, d_m2_p0, gc_33)
    return fus

def bf42_35():
    fus = None
    if c40 == c35:
        if z41 < z35:
            if z40 <= z41:
                return (2, 42, 41, North, West, dae42_40, gc_41, dae42_41)
            if not fus:
                if z40 >= z41 + 2:
                    fus = (3, 41, 42, North, East, dcur_40, d_m1_p1, gc_41)
        if z34 < z35:
            if z40 <= z34:
                return (2, 35, 41, West, North, dae42_40, gc_34, dae42_34)
            if not fus:
                if z40 >= z34 + 2:
                    fus = (3, 41, 35, West, South, dcur_40, d_m1_p1, gc_34)
    if c28 == c35:
        if z29 < z35:
            if z28 <= z29:
                return (2, 30, 29, South, West, dae42_28, gc_29, dae42_29)
            if not fus:
                if z28 >= z29 + 2:
                    fus = (3, 29, 30, South, East, dcur_28, d_m1_m1, gc_29)
        if z34 < z35:
            if z28 <= z34:
                return (2, 35, 29, West, South, dae42_28, gc_34, dae42_34)
            if not fus:
                if z28 >= z34 + 2:
                    fus = (3, 29, 35, West, North, dcur_28, d_m1_m1, gc_34)
    if c23 == c35:
        if z29 < z35:
            if z23 <= z29:
                return (2, 30, 24, South, South, dae42_23, gc_29, dae42_29)
            if not fus:
                if z23 >= z29 + 2:
                    fus = (3, 24, 30, South, North, dcur_23, d_p0_m2, gc_29)
    if c33 == c35:
        if z34 < z35:
            if z33 <= z34:
                return (2, 35, 34, West, West, dae42_33, gc_34, dae42_34)
            if not fus:
                if z33 >= z34 + 2:
                    fus = (3, 34, 35, West, East, dcur_33, d_m2_p0, gc_34)
    return fus

def bf42_36():
    fus = None
    if c31 == c36:
        if z37 < z36:
            if z31 <= z37:
                return (2, 38, 32, East, South, dae42_31, gc_37, dae42_37)
            if not fus:
                if z31 >= z37 + 2:
                    fus = (3, 32, 38, East, North, dcur_31, d_p1_m1, gc_37)
        if z30 < z36:
            if z31 <= z30:
                return (2, 31, 32, South, East, dae42_31, gc_30, dae42_30)
            if not fus:
                if z31 >= z30 + 2:
                    fus = (3, 32, 31, South, West, dcur_31, d_p1_m1, gc_30)
    if c38 == c36:
        if z37 < z36:
            if z38 <= z37:
                return (2, 38, 39, East, East, dae42_38, gc_37, dae42_37)
            if not fus:
                if z38 >= z37 + 2:
                    fus = (3, 39, 38, East, West, dcur_38, d_p2_p0, gc_37)
    if c24 == c36:
        if z30 < z36:
            if z24 <= z30:
                return (2, 31, 25, South, South, dae42_24, gc_30, dae42_30)
            if not fus:
                if z24 >= z30 + 2:
                    fus = (3, 25, 31, South, North, dcur_24, d_p0_m2, gc_30)
    return fus

def bf42_37():
    fus = None
    if c32 == c37:
        if z38 < z37:
            if z32 <= z38:
                return (2, 39, 33, East, South, dae42_32, gc_38, dae42_38)
            if not fus:
                if z32 >= z38 + 2:
                    fus = (3, 33, 39, East, North, dcur_32, d_p1_m1, gc_38)
        if z31 < z37:
            if z32 <= z31:
                return (2, 32, 33, South, East, dae42_32, gc_31, dae42_31)
            if not fus:
                if z32 >= z31 + 2:
                    fus = (3, 33, 32, South, West, dcur_32, d_p1_m1, gc_31)
    if c30 == c37:
        if z31 < z37:
            if z30 <= z31:
                return (2, 32, 31, South, West, dae42_30, gc_31, dae42_31)
            if not fus:
                if z30 >= z31 + 2:
                    fus = (3, 31, 32, South, East, dcur_30, d_m1_m1, gc_31)
        if z36 < z37:
            if z30 <= z36:
                return (2, 37, 31, West, South, dae42_30, gc_36, dae42_36)
            if not fus:
                if z30 >= z36 + 2:
                    fus = (3, 31, 37, West, North, dcur_30, d_m1_m1, gc_36)
    if c39 == c37:
        if z38 < z37:
            if z39 <= z38:
                return (2, 39, 40, East, East, dae42_39, gc_38, dae42_38)
            if not fus:
                if z39 >= z38 + 2:
                    fus = (3, 40, 39, East, West, dcur_39, d_p2_p0, gc_38)
    if c25 == c37:
        if z31 < z37:
            if z25 <= z31:
                return (2, 32, 26, South, South, dae42_25, gc_31, dae42_31)
            if not fus:
                if z25 >= z31 + 2:
                    fus = (3, 26, 32, South, North, dcur_25, d_p0_m2, gc_31)
    return fus

def bf42_38():
    fus = None
    if c33 == c38:
        if z39 < z38:
            if z33 <= z39:
                return (2, 40, 34, East, South, dae42_33, gc_39, dae42_39)
            if not fus:
                if z33 >= z39 + 2:
                    fus = (3, 34, 40, East, North, dcur_33, d_p1_m1, gc_39)
        if z32 < z38:
            if z33 <= z32:
                return (2, 33, 34, South, East, dae42_33, gc_32, dae42_32)
            if not fus:
                if z33 >= z32 + 2:
                    fus = (3, 34, 33, South, West, dcur_33, d_p1_m1, gc_32)
    if c31 == c38:
        if z32 < z38:
            if z31 <= z32:
                return (2, 33, 32, South, West, dae42_31, gc_32, dae42_32)
            if not fus:
                if z31 >= z32 + 2:
                    fus = (3, 32, 33, South, East, dcur_31, d_m1_m1, gc_32)
        if z37 < z38:
            if z31 <= z37:
                return (2, 38, 32, West, South, dae42_31, gc_37, dae42_37)
            if not fus:
                if z31 >= z37 + 2:
                    fus = (3, 32, 38, West, North, dcur_31, d_m1_m1, gc_37)
    if c40 == c38:
        if z39 < z38:
            if z40 <= z39:
                return (2, 40, 41, East, East, dae42_40, gc_39, dae42_39)
            if not fus:
                if z40 >= z39 + 2:
                    fus = (3, 41, 40, East, West, dcur_40, d_p2_p0, gc_39)
    if c26 == c38:
        if z32 < z38:
            if z26 <= z32:
                return (2, 33, 27, South, South, dae42_26, gc_32, dae42_32)
            if not fus:
                if z26 >= z32 + 2:
                    fus = (3, 27, 33, South, North, dcur_26, d_p0_m2, gc_32)
    if c36 == c38:
        if z37 < z38:
            if z36 <= z37:
                return (2, 38, 37, West, West, dae42_36, gc_37, dae42_37)
            if not fus:
                if z36 >= z37 + 2:
                    fus = (3, 37, 38, West, East, dcur_36, d_m2_p0, gc_37)
    return fus

def bf42_39():
    fus = None
    if c34 == c39:
        if z40 < z39:
            if z34 <= z40:
                return (2, 41, 35, East, South, dae42_34, gc_40, dae42_40)
            if not fus:
                if z34 >= z40 + 2:
                    fus = (3, 35, 41, East, North, dcur_34, d_p1_m1, gc_40)
        if z33 < z39:
            if z34 <= z33:
                return (2, 34, 35, South, East, dae42_34, gc_33, dae42_33)
            if not fus:
                if z34 >= z33 + 2:
                    fus = (3, 35, 34, South, West, dcur_34, d_p1_m1, gc_33)
    if c32 == c39:
        if z33 < z39:
            if z32 <= z33:
                return (2, 34, 33, South, West, dae42_32, gc_33, dae42_33)
            if not fus:
                if z32 >= z33 + 2:
                    fus = (3, 33, 34, South, East, dcur_32, d_m1_m1, gc_33)
        if z38 < z39:
            if z32 <= z38:
                return (2, 39, 33, West, South, dae42_32, gc_38, dae42_38)
            if not fus:
                if z32 >= z38 + 2:
                    fus = (3, 33, 39, West, North, dcur_32, d_m1_m1, gc_38)
    if c41 == c39:
        if z40 < z39:
            if z41 <= z40:
                return (2, 41, 42, East, East, dae42_41, gc_40, dae42_40)
            if not fus:
                if z41 >= z40 + 2:
                    fus = (3, 42, 41, East, West, dcur_41, d_p2_p0, gc_40)
    if c27 == c39:
        if z33 < z39:
            if z27 <= z33:
                return (2, 34, 28, South, South, dae42_27, gc_33, dae42_33)
            if not fus:
                if z27 >= z33 + 2:
                    fus = (3, 28, 34, South, North, dcur_27, d_p0_m2, gc_33)
    if c37 == c39:
        if z38 < z39:
            if z37 <= z38:
                return (2, 39, 38, West, West, dae42_37, gc_38, dae42_38)
            if not fus:
                if z37 >= z38 + 2:
                    fus = (3, 38, 39, West, East, dcur_37, d_m2_p0, gc_38)
    return fus

def bf42_40():
    fus = None
    if c35 == c40:
        if z41 < z40:
            if z35 <= z41:
                return (2, 42, 36, East, South, dae42_35, gc_41, dae42_41)
            if not fus:
                if z35 >= z41 + 2:
                    fus = (3, 36, 42, East, North, dcur_35, d_p1_m1, gc_41)
        if z34 < z40:
            if z35 <= z34:
                return (2, 35, 36, South, East, dae42_35, gc_34, dae42_34)
            if not fus:
                if z35 >= z34 + 2:
                    fus = (3, 36, 35, South, West, dcur_35, d_p1_m1, gc_34)
    if c33 == c40:
        if z34 < z40:
            if z33 <= z34:
                return (2, 35, 34, South, West, dae42_33, gc_34, dae42_34)
            if not fus:
                if z33 >= z34 + 2:
                    fus = (3, 34, 35, South, East, dcur_33, d_m1_m1, gc_34)
        if z39 < z40:
            if z33 <= z39:
                return (2, 40, 34, West, South, dae42_33, gc_39, dae42_39)
            if not fus:
                if z33 >= z39 + 2:
                    fus = (3, 34, 40, West, North, dcur_33, d_m1_m1, gc_39)
    if c28 == c40:
        if z34 < z40:
            if z28 <= z34:
                return (2, 35, 29, South, South, dae42_28, gc_34, dae42_34)
            if not fus:
                if z28 >= z34 + 2:
                    fus = (3, 29, 35, South, North, dcur_28, d_p0_m2, gc_34)
    if c38 == c40:
        if z39 < z40:
            if z38 <= z39:
                return (2, 40, 39, West, West, dae42_38, gc_39, dae42_39)
            if not fus:
                if z38 >= z39 + 2:
                    fus = (3, 39, 40, West, East, dcur_38, d_m2_p0, gc_39)
    return fus

def bf42_41():
    fus = None
    if c34 == c41:
        if z35 < z41:
            if z34 <= z35:
                return (2, 36, 35, South, West, dae42_34, gc_35, dae42_35)
            if not fus:
                if z34 >= z35 + 2:
                    fus = (3, 35, 36, South, East, dcur_34, d_m1_m1, gc_35)
        if z40 < z41:
            if z34 <= z40:
                return (2, 41, 35, West, South, dae42_34, gc_40, dae42_40)
            if not fus:
                if z34 >= z40 + 2:
                    fus = (3, 35, 41, West, North, dcur_34, d_m1_m1, gc_40)
    if c29 == c41:
        if z35 < z41:
            if z29 <= z35:
                return (2, 36, 30, South, South, dae42_29, gc_35, dae42_35)
            if not fus:
                if z29 >= z35 + 2:
                    fus = (3, 30, 36, South, North, dcur_29, d_p0_m2, gc_35)
    if c39 == c41:
        if z40 < z41:
            if z39 <= z40:
                return (2, 41, 40, West, West, dae42_39, gc_40, dae42_40)
            if not fus:
                if z39 >= z40 + 2:
                    fus = (3, 40, 41, West, East, dcur_39, d_m2_p0, gc_40)
    return fus

def db42_0(ready):
    rev = None
    if c6 == c0:
        if z6 < z0:
            if push(North):
                dcur_0()
                dae42_6(North, ready)
            else:
                fp(1, 7, North)
            return 1
        if not rev:
            if z6 > z0:
                rev = (North, South, dcur_6, 7)
    if c1 == c0:
        if z1 < z0:
            if push(East):
                dcur_0()
                dae42_1(East, ready)
            else:
                fp(1, 2, East)
            return 1
        if not rev:
            if z1 > z0:
                rev = (East, West, dcur_1, 2)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_0(rbd, ready)
        else:
            fp(b1, 1, rbd)
        return b1
    if z0 > 1:
        r = bf42_0()
        if r:
            return exec_bf(1, r, dcur_ae42_0, ready)
    return 0

def db42_1(ready):
    rev = None
    if c7 == c1:
        if z7 < z1:
            if push(North):
                dcur_1()
                dae42_7(North, ready)
            else:
                fp(2, 8, North)
            return 2
        if not rev:
            if z7 > z1:
                rev = (North, South, dcur_7, 8)
    if c2 == c1:
        if z2 < z1:
            if push(East):
                dcur_1()
                dae42_2(East, ready)
            else:
                fp(2, 3, East)
            return 2
        if not rev:
            if z2 > z1:
                rev = (East, West, dcur_2, 3)
    if c0 == c1:
        if z0 < z1:
            if push(West):
                dcur_1()
                dae42_0(West, ready)
            else:
                fp(2, 1, West)
            return 2
        if not rev:
            if z0 > z1:
                rev = (West, East, dcur_0, 1)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_1(rbd, ready)
        else:
            fp(b1, 2, rbd)
        return b1
    if z1 > 1:
        r = bf42_1()
        if r:
            return exec_bf(2, r, dcur_ae42_1, ready)
    return 0

def db42_2(ready):
    rev = None
    if c8 == c2:
        if z8 < z2:
            if push(North):
                dcur_2()
                dae42_8(North, ready)
            else:
                fp(3, 9, North)
            return 3
        if not rev:
            if z8 > z2:
                rev = (North, South, dcur_8, 9)
    if c3 == c2:
        if z3 < z2:
            if push(East):
                dcur_2()
                dae42_3(East, ready)
            else:
                fp(3, 4, East)
            return 3
        if not rev:
            if z3 > z2:
                rev = (East, West, dcur_3, 4)
    if c1 == c2:
        if z1 < z2:
            if push(West):
                dcur_2()
                dae42_1(West, ready)
            else:
                fp(3, 2, West)
            return 3
        if not rev:
            if z1 > z2:
                rev = (West, East, dcur_1, 2)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_2(rbd, ready)
        else:
            fp(b1, 3, rbd)
        return b1
    if z2 > 1:
        r = bf42_2()
        if r:
            return exec_bf(3, r, dcur_ae42_2, ready)
    return 0

def db42_3(ready):
    rev = None
    if c9 == c3:
        if z9 < z3:
            if push(North):
                dcur_3()
                dae42_9(North, ready)
            else:
                fp(4, 10, North)
            return 4
        if not rev:
            if z9 > z3:
                rev = (North, South, dcur_9, 10)
    if c4 == c3:
        if z4 < z3:
            if push(East):
                dcur_3()
                dae42_4(East, ready)
            else:
                fp(4, 5, East)
            return 4
        if not rev:
            if z4 > z3:
                rev = (East, West, dcur_4, 5)
    if c2 == c3:
        if z2 < z3:
            if push(West):
                dcur_3()
                dae42_2(West, ready)
            else:
                fp(4, 3, West)
            return 4
        if not rev:
            if z2 > z3:
                rev = (West, East, dcur_2, 3)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_3(rbd, ready)
        else:
            fp(b1, 4, rbd)
        return b1
    if z3 > 1:
        r = bf42_3()
        if r:
            return exec_bf(4, r, dcur_ae42_3, ready)
    return 0

def db42_4(ready):
    rev = None
    if c10 == c4:
        if z10 < z4:
            if push(North):
                dcur_4()
                dae42_10(North, ready)
            else:
                fp(5, 11, North)
            return 5
        if not rev:
            if z10 > z4:
                rev = (North, South, dcur_10, 11)
    if c5 == c4:
        if z5 < z4:
            if push(East):
                dcur_4()
                dae42_5(East, ready)
            else:
                fp(5, 6, East)
            return 5
        if not rev:
            if z5 > z4:
                rev = (East, West, dcur_5, 6)
    if c3 == c4:
        if z3 < z4:
            if push(West):
                dcur_4()
                dae42_3(West, ready)
            else:
                fp(5, 4, West)
            return 5
        if not rev:
            if z3 > z4:
                rev = (West, East, dcur_3, 4)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_4(rbd, ready)
        else:
            fp(b1, 5, rbd)
        return b1
    if z4 > 1:
        r = bf42_4()
        if r:
            return exec_bf(5, r, dcur_ae42_4, ready)
    return 0

def db42_5(ready):
    rev = None
    if c11 == c5:
        if z11 < z5:
            if push(North):
                dcur_5()
                dae42_11(North, ready)
            else:
                fp(6, 12, North)
            return 6
        if not rev:
            if z11 > z5:
                rev = (North, South, dcur_11, 12)
    if c4 == c5:
        if z4 < z5:
            if push(West):
                dcur_5()
                dae42_4(West, ready)
            else:
                fp(6, 5, West)
            return 6
        if not rev:
            if z4 > z5:
                rev = (West, East, dcur_4, 5)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_5(rbd, ready)
        else:
            fp(b1, 6, rbd)
        return b1
    if z5 > 1:
        r = bf42_5()
        if r:
            return exec_bf(6, r, dcur_ae42_5, ready)
    return 0

def db42_6(ready):
    rev = None
    if c12 == c6:
        if z12 < z6:
            if push(North):
                dcur_6()
                dae42_12(North, ready)
            else:
                fp(7, 13, North)
            return 7
        if not rev:
            if z12 > z6:
                rev = (North, South, dcur_12, 13)
    if c7 == c6:
        if z7 < z6:
            if push(East):
                dcur_6()
                dae42_7(East, ready)
            else:
                fp(7, 8, East)
            return 7
        if not rev:
            if z7 > z6:
                rev = (East, West, dcur_7, 8)
    if c0 == c6:
        if z0 < z6:
            if push(South):
                dcur_6()
                dae42_0(South, ready)
            else:
                fp(7, 1, South)
            return 7
        if not rev:
            if z0 > z6:
                rev = (South, North, dcur_0, 1)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_6(rbd, ready)
        else:
            fp(b1, 7, rbd)
        return b1
    if z6 > 1:
        r = bf42_6()
        if r:
            return exec_bf(7, r, dcur_ae42_6, ready)
    return 0

def db42_7(ready):
    rev = None
    if c13 == c7:
        if z13 < z7:
            if push(North):
                dcur_7()
                dae42_13(North, ready)
            else:
                fp(8, 14, North)
            return 8
        if not rev:
            if z13 > z7:
                rev = (North, South, dcur_13, 14)
    if c8 == c7:
        if z8 < z7:
            if push(East):
                dcur_7()
                dae42_8(East, ready)
            else:
                fp(8, 9, East)
            return 8
        if not rev:
            if z8 > z7:
                rev = (East, West, dcur_8, 9)
    if c1 == c7:
        if z1 < z7:
            if push(South):
                dcur_7()
                dae42_1(South, ready)
            else:
                fp(8, 2, South)
            return 8
        if not rev:
            if z1 > z7:
                rev = (South, North, dcur_1, 2)
    if c6 == c7:
        if z6 < z7:
            if push(West):
                dcur_7()
                dae42_6(West, ready)
            else:
                fp(8, 7, West)
            return 8
        if not rev:
            if z6 > z7:
                rev = (West, East, dcur_6, 7)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_7(rbd, ready)
        else:
            fp(b1, 8, rbd)
        return b1
    if z7 > 1:
        r = bf42_7()
        if r:
            return exec_bf(8, r, dcur_ae42_7, ready)
    return 0

def db42_8(ready):
    rev = None
    if c14 == c8:
        if z14 < z8:
            if push(North):
                dcur_8()
                dae42_14(North, ready)
            else:
                fp(9, 15, North)
            return 9
        if not rev:
            if z14 > z8:
                rev = (North, South, dcur_14, 15)
    if c9 == c8:
        if z9 < z8:
            if push(East):
                dcur_8()
                dae42_9(East, ready)
            else:
                fp(9, 10, East)
            return 9
        if not rev:
            if z9 > z8:
                rev = (East, West, dcur_9, 10)
    if c2 == c8:
        if z2 < z8:
            if push(South):
                dcur_8()
                dae42_2(South, ready)
            else:
                fp(9, 3, South)
            return 9
        if not rev:
            if z2 > z8:
                rev = (South, North, dcur_2, 3)
    if c7 == c8:
        if z7 < z8:
            if push(West):
                dcur_8()
                dae42_7(West, ready)
            else:
                fp(9, 8, West)
            return 9
        if not rev:
            if z7 > z8:
                rev = (West, East, dcur_7, 8)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_8(rbd, ready)
        else:
            fp(b1, 9, rbd)
        return b1
    if z8 > 1:
        r = bf42_8()
        if r:
            return exec_bf(9, r, dcur_ae42_8, ready)
    return 0

def db42_9(ready):
    rev = None
    if c15 == c9:
        if z15 < z9:
            if push(North):
                dcur_9()
                dae42_15(North, ready)
            else:
                fp(10, 16, North)
            return 10
        if not rev:
            if z15 > z9:
                rev = (North, South, dcur_15, 16)
    if c10 == c9:
        if z10 < z9:
            if push(East):
                dcur_9()
                dae42_10(East, ready)
            else:
                fp(10, 11, East)
            return 10
        if not rev:
            if z10 > z9:
                rev = (East, West, dcur_10, 11)
    if c3 == c9:
        if z3 < z9:
            if push(South):
                dcur_9()
                dae42_3(South, ready)
            else:
                fp(10, 4, South)
            return 10
        if not rev:
            if z3 > z9:
                rev = (South, North, dcur_3, 4)
    if c8 == c9:
        if z8 < z9:
            if push(West):
                dcur_9()
                dae42_8(West, ready)
            else:
                fp(10, 9, West)
            return 10
        if not rev:
            if z8 > z9:
                rev = (West, East, dcur_8, 9)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_9(rbd, ready)
        else:
            fp(b1, 10, rbd)
        return b1
    if z9 > 1:
        r = bf42_9()
        if r:
            return exec_bf(10, r, dcur_ae42_9, ready)
    return 0

def db42_10(ready):
    rev = None
    if c16 == c10:
        if z16 < z10:
            if push(North):
                dcur_10()
                dae42_16(North, ready)
            else:
                fp(11, 17, North)
            return 11
        if not rev:
            if z16 > z10:
                rev = (North, South, dcur_16, 17)
    if c11 == c10:
        if z11 < z10:
            if push(East):
                dcur_10()
                dae42_11(East, ready)
            else:
                fp(11, 12, East)
            return 11
        if not rev:
            if z11 > z10:
                rev = (East, West, dcur_11, 12)
    if c4 == c10:
        if z4 < z10:
            if push(South):
                dcur_10()
                dae42_4(South, ready)
            else:
                fp(11, 5, South)
            return 11
        if not rev:
            if z4 > z10:
                rev = (South, North, dcur_4, 5)
    if c9 == c10:
        if z9 < z10:
            if push(West):
                dcur_10()
                dae42_9(West, ready)
            else:
                fp(11, 10, West)
            return 11
        if not rev:
            if z9 > z10:
                rev = (West, East, dcur_9, 10)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_10(rbd, ready)
        else:
            fp(b1, 11, rbd)
        return b1
    if z10 > 1:
        r = bf42_10()
        if r:
            return exec_bf(11, r, dcur_ae42_10, ready)
    return 0

def db42_11(ready):
    rev = None
    if c17 == c11:
        if z17 < z11:
            if push(North):
                dcur_11()
                dae42_17(North, ready)
            else:
                fp(12, 18, North)
            return 12
        if not rev:
            if z17 > z11:
                rev = (North, South, dcur_17, 18)
    if c5 == c11:
        if z5 < z11:
            if push(South):
                dcur_11()
                dae42_5(South, ready)
            else:
                fp(12, 6, South)
            return 12
        if not rev:
            if z5 > z11:
                rev = (South, North, dcur_5, 6)
    if c10 == c11:
        if z10 < z11:
            if push(West):
                dcur_11()
                dae42_10(West, ready)
            else:
                fp(12, 11, West)
            return 12
        if not rev:
            if z10 > z11:
                rev = (West, East, dcur_10, 11)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_11(rbd, ready)
        else:
            fp(b1, 12, rbd)
        return b1
    if z11 > 1:
        r = bf42_11()
        if r:
            return exec_bf(12, r, dcur_ae42_11, ready)
    return 0

def db42_12(ready):
    rev = None
    if c18 == c12:
        if z18 < z12:
            if push(North):
                dcur_12()
                dae42_18(North, ready)
            else:
                fp(13, 19, North)
            return 13
        if not rev:
            if z18 > z12:
                rev = (North, South, dcur_18, 19)
    if c13 == c12:
        if z13 < z12:
            if push(East):
                dcur_12()
                dae42_13(East, ready)
            else:
                fp(13, 14, East)
            return 13
        if not rev:
            if z13 > z12:
                rev = (East, West, dcur_13, 14)
    if c6 == c12:
        if z6 < z12:
            if push(South):
                dcur_12()
                dae42_6(South, ready)
            else:
                fp(13, 7, South)
            return 13
        if not rev:
            if z6 > z12:
                rev = (South, North, dcur_6, 7)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_12(rbd, ready)
        else:
            fp(b1, 13, rbd)
        return b1
    if z12 > 1:
        r = bf42_12()
        if r:
            return exec_bf(13, r, dcur_ae42_12, ready)
    return 0

def db42_13(ready):
    rev = None
    if c19 == c13:
        if z19 < z13:
            if push(North):
                dcur_13()
                dae42_19(North, ready)
            else:
                fp(14, 20, North)
            return 14
        if not rev:
            if z19 > z13:
                rev = (North, South, dcur_19, 20)
    if c14 == c13:
        if z14 < z13:
            if push(East):
                dcur_13()
                dae42_14(East, ready)
            else:
                fp(14, 15, East)
            return 14
        if not rev:
            if z14 > z13:
                rev = (East, West, dcur_14, 15)
    if c7 == c13:
        if z7 < z13:
            if push(South):
                dcur_13()
                dae42_7(South, ready)
            else:
                fp(14, 8, South)
            return 14
        if not rev:
            if z7 > z13:
                rev = (South, North, dcur_7, 8)
    if c12 == c13:
        if z12 < z13:
            if push(West):
                dcur_13()
                dae42_12(West, ready)
            else:
                fp(14, 13, West)
            return 14
        if not rev:
            if z12 > z13:
                rev = (West, East, dcur_12, 13)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_13(rbd, ready)
        else:
            fp(b1, 14, rbd)
        return b1
    if z13 > 1:
        r = bf42_13()
        if r:
            return exec_bf(14, r, dcur_ae42_13, ready)
    return 0

def db42_14(ready):
    rev = None
    if c20 == c14:
        if z20 < z14:
            if push(North):
                dcur_14()
                dae42_20(North, ready)
            else:
                fp(15, 21, North)
            return 15
        if not rev:
            if z20 > z14:
                rev = (North, South, dcur_20, 21)
    if c15 == c14:
        if z15 < z14:
            if push(East):
                dcur_14()
                dae42_15(East, ready)
            else:
                fp(15, 16, East)
            return 15
        if not rev:
            if z15 > z14:
                rev = (East, West, dcur_15, 16)
    if c8 == c14:
        if z8 < z14:
            if push(South):
                dcur_14()
                dae42_8(South, ready)
            else:
                fp(15, 9, South)
            return 15
        if not rev:
            if z8 > z14:
                rev = (South, North, dcur_8, 9)
    if c13 == c14:
        if z13 < z14:
            if push(West):
                dcur_14()
                dae42_13(West, ready)
            else:
                fp(15, 14, West)
            return 15
        if not rev:
            if z13 > z14:
                rev = (West, East, dcur_13, 14)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_14(rbd, ready)
        else:
            fp(b1, 15, rbd)
        return b1
    if z14 > 1:
        r = bf42_14()
        if r:
            return exec_bf(15, r, dcur_ae42_14, ready)
    return 0

def db42_15(ready):
    rev = None
    if c21 == c15:
        if z21 < z15:
            if push(North):
                dcur_15()
                dae42_21(North, ready)
            else:
                fp(16, 22, North)
            return 16
        if not rev:
            if z21 > z15:
                rev = (North, South, dcur_21, 22)
    if c16 == c15:
        if z16 < z15:
            if push(East):
                dcur_15()
                dae42_16(East, ready)
            else:
                fp(16, 17, East)
            return 16
        if not rev:
            if z16 > z15:
                rev = (East, West, dcur_16, 17)
    if c9 == c15:
        if z9 < z15:
            if push(South):
                dcur_15()
                dae42_9(South, ready)
            else:
                fp(16, 10, South)
            return 16
        if not rev:
            if z9 > z15:
                rev = (South, North, dcur_9, 10)
    if c14 == c15:
        if z14 < z15:
            if push(West):
                dcur_15()
                dae42_14(West, ready)
            else:
                fp(16, 15, West)
            return 16
        if not rev:
            if z14 > z15:
                rev = (West, East, dcur_14, 15)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_15(rbd, ready)
        else:
            fp(b1, 16, rbd)
        return b1
    if z15 > 1:
        r = bf42_15()
        if r:
            return exec_bf(16, r, dcur_ae42_15, ready)
    return 0

def db42_16(ready):
    rev = None
    if c22 == c16:
        if z22 < z16:
            if push(North):
                dcur_16()
                dae42_22(North, ready)
            else:
                fp(17, 23, North)
            return 17
        if not rev:
            if z22 > z16:
                rev = (North, South, dcur_22, 23)
    if c17 == c16:
        if z17 < z16:
            if push(East):
                dcur_16()
                dae42_17(East, ready)
            else:
                fp(17, 18, East)
            return 17
        if not rev:
            if z17 > z16:
                rev = (East, West, dcur_17, 18)
    if c10 == c16:
        if z10 < z16:
            if push(South):
                dcur_16()
                dae42_10(South, ready)
            else:
                fp(17, 11, South)
            return 17
        if not rev:
            if z10 > z16:
                rev = (South, North, dcur_10, 11)
    if c15 == c16:
        if z15 < z16:
            if push(West):
                dcur_16()
                dae42_15(West, ready)
            else:
                fp(17, 16, West)
            return 17
        if not rev:
            if z15 > z16:
                rev = (West, East, dcur_15, 16)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_16(rbd, ready)
        else:
            fp(b1, 17, rbd)
        return b1
    if z16 > 1:
        r = bf42_16()
        if r:
            return exec_bf(17, r, dcur_ae42_16, ready)
    return 0

def db42_17(ready):
    rev = None
    if c23 == c17:
        if z23 < z17:
            if push(North):
                dcur_17()
                dae42_23(North, ready)
            else:
                fp(18, 24, North)
            return 18
        if not rev:
            if z23 > z17:
                rev = (North, South, dcur_23, 24)
    if c11 == c17:
        if z11 < z17:
            if push(South):
                dcur_17()
                dae42_11(South, ready)
            else:
                fp(18, 12, South)
            return 18
        if not rev:
            if z11 > z17:
                rev = (South, North, dcur_11, 12)
    if c16 == c17:
        if z16 < z17:
            if push(West):
                dcur_17()
                dae42_16(West, ready)
            else:
                fp(18, 17, West)
            return 18
        if not rev:
            if z16 > z17:
                rev = (West, East, dcur_16, 17)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_17(rbd, ready)
        else:
            fp(b1, 18, rbd)
        return b1
    if z17 > 1:
        r = bf42_17()
        if r:
            return exec_bf(18, r, dcur_ae42_17, ready)
    return 0

def db42_18(ready):
    rev = None
    if c24 == c18:
        if z24 < z18:
            if push(North):
                dcur_18()
                dae42_24(North, ready)
            else:
                fp(19, 25, North)
            return 19
        if not rev:
            if z24 > z18:
                rev = (North, South, dcur_24, 25)
    if c19 == c18:
        if z19 < z18:
            if push(East):
                dcur_18()
                dae42_19(East, ready)
            else:
                fp(19, 20, East)
            return 19
        if not rev:
            if z19 > z18:
                rev = (East, West, dcur_19, 20)
    if c12 == c18:
        if z12 < z18:
            if push(South):
                dcur_18()
                dae42_12(South, ready)
            else:
                fp(19, 13, South)
            return 19
        if not rev:
            if z12 > z18:
                rev = (South, North, dcur_12, 13)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_18(rbd, ready)
        else:
            fp(b1, 19, rbd)
        return b1
    if z18 > 1:
        r = bf42_18()
        if r:
            return exec_bf(19, r, dcur_ae42_18, ready)
    return 0

def db42_19(ready):
    rev = None
    if c25 == c19:
        if z25 < z19:
            if push(North):
                dcur_19()
                dae42_25(North, ready)
            else:
                fp(20, 26, North)
            return 20
        if not rev:
            if z25 > z19:
                rev = (North, South, dcur_25, 26)
    if c20 == c19:
        if z20 < z19:
            if push(East):
                dcur_19()
                dae42_20(East, ready)
            else:
                fp(20, 21, East)
            return 20
        if not rev:
            if z20 > z19:
                rev = (East, West, dcur_20, 21)
    if c13 == c19:
        if z13 < z19:
            if push(South):
                dcur_19()
                dae42_13(South, ready)
            else:
                fp(20, 14, South)
            return 20
        if not rev:
            if z13 > z19:
                rev = (South, North, dcur_13, 14)
    if c18 == c19:
        if z18 < z19:
            if push(West):
                dcur_19()
                dae42_18(West, ready)
            else:
                fp(20, 19, West)
            return 20
        if not rev:
            if z18 > z19:
                rev = (West, East, dcur_18, 19)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_19(rbd, ready)
        else:
            fp(b1, 20, rbd)
        return b1
    if z19 > 1:
        r = bf42_19()
        if r:
            return exec_bf(20, r, dcur_ae42_19, ready)
    return 0

def db42_20(ready):
    rev = None
    if c26 == c20:
        if z26 < z20:
            if push(North):
                dcur_20()
                dae42_26(North, ready)
            else:
                fp(21, 27, North)
            return 21
        if not rev:
            if z26 > z20:
                rev = (North, South, dcur_26, 27)
    if c21 == c20:
        if z21 < z20:
            if push(East):
                dcur_20()
                dae42_21(East, ready)
            else:
                fp(21, 22, East)
            return 21
        if not rev:
            if z21 > z20:
                rev = (East, West, dcur_21, 22)
    if c14 == c20:
        if z14 < z20:
            if push(South):
                dcur_20()
                dae42_14(South, ready)
            else:
                fp(21, 15, South)
            return 21
        if not rev:
            if z14 > z20:
                rev = (South, North, dcur_14, 15)
    if c19 == c20:
        if z19 < z20:
            if push(West):
                dcur_20()
                dae42_19(West, ready)
            else:
                fp(21, 20, West)
            return 21
        if not rev:
            if z19 > z20:
                rev = (West, East, dcur_19, 20)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_20(rbd, ready)
        else:
            fp(b1, 21, rbd)
        return b1
    if z20 > 1:
        r = bf42_20()
        if r:
            return exec_bf(21, r, dcur_ae42_20, ready)
    return 0

def db42_21(ready):
    rev = None
    if c27 == c21:
        if z27 < z21:
            if push(North):
                dcur_21()
                dae42_27(North, ready)
            else:
                fp(22, 28, North)
            return 22
        if not rev:
            if z27 > z21:
                rev = (North, South, dcur_27, 28)
    if c22 == c21:
        if z22 < z21:
            if push(East):
                dcur_21()
                dae42_22(East, ready)
            else:
                fp(22, 23, East)
            return 22
        if not rev:
            if z22 > z21:
                rev = (East, West, dcur_22, 23)
    if c15 == c21:
        if z15 < z21:
            if push(South):
                dcur_21()
                dae42_15(South, ready)
            else:
                fp(22, 16, South)
            return 22
        if not rev:
            if z15 > z21:
                rev = (South, North, dcur_15, 16)
    if c20 == c21:
        if z20 < z21:
            if push(West):
                dcur_21()
                dae42_20(West, ready)
            else:
                fp(22, 21, West)
            return 22
        if not rev:
            if z20 > z21:
                rev = (West, East, dcur_20, 21)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_21(rbd, ready)
        else:
            fp(b1, 22, rbd)
        return b1
    if z21 > 1:
        r = bf42_21()
        if r:
            return exec_bf(22, r, dcur_ae42_21, ready)
    return 0

def db42_22(ready):
    rev = None
    if c28 == c22:
        if z28 < z22:
            if push(North):
                dcur_22()
                dae42_28(North, ready)
            else:
                fp(23, 29, North)
            return 23
        if not rev:
            if z28 > z22:
                rev = (North, South, dcur_28, 29)
    if c23 == c22:
        if z23 < z22:
            if push(East):
                dcur_22()
                dae42_23(East, ready)
            else:
                fp(23, 24, East)
            return 23
        if not rev:
            if z23 > z22:
                rev = (East, West, dcur_23, 24)
    if c16 == c22:
        if z16 < z22:
            if push(South):
                dcur_22()
                dae42_16(South, ready)
            else:
                fp(23, 17, South)
            return 23
        if not rev:
            if z16 > z22:
                rev = (South, North, dcur_16, 17)
    if c21 == c22:
        if z21 < z22:
            if push(West):
                dcur_22()
                dae42_21(West, ready)
            else:
                fp(23, 22, West)
            return 23
        if not rev:
            if z21 > z22:
                rev = (West, East, dcur_21, 22)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_22(rbd, ready)
        else:
            fp(b1, 23, rbd)
        return b1
    if z22 > 1:
        r = bf42_22()
        if r:
            return exec_bf(23, r, dcur_ae42_22, ready)
    return 0

def db42_23(ready):
    rev = None
    if c29 == c23:
        if z29 < z23:
            if push(North):
                dcur_23()
                dae42_29(North, ready)
            else:
                fp(24, 30, North)
            return 24
        if not rev:
            if z29 > z23:
                rev = (North, South, dcur_29, 30)
    if c17 == c23:
        if z17 < z23:
            if push(South):
                dcur_23()
                dae42_17(South, ready)
            else:
                fp(24, 18, South)
            return 24
        if not rev:
            if z17 > z23:
                rev = (South, North, dcur_17, 18)
    if c22 == c23:
        if z22 < z23:
            if push(West):
                dcur_23()
                dae42_22(West, ready)
            else:
                fp(24, 23, West)
            return 24
        if not rev:
            if z22 > z23:
                rev = (West, East, dcur_22, 23)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_23(rbd, ready)
        else:
            fp(b1, 24, rbd)
        return b1
    if z23 > 1:
        r = bf42_23()
        if r:
            return exec_bf(24, r, dcur_ae42_23, ready)
    return 0

def db42_24(ready):
    rev = None
    if c30 == c24:
        if z30 < z24:
            if push(North):
                dcur_24()
                dae42_30(North, ready)
            else:
                fp(25, 31, North)
            return 25
        if not rev:
            if z30 > z24:
                rev = (North, South, dcur_30, 31)
    if c25 == c24:
        if z25 < z24:
            if push(East):
                dcur_24()
                dae42_25(East, ready)
            else:
                fp(25, 26, East)
            return 25
        if not rev:
            if z25 > z24:
                rev = (East, West, dcur_25, 26)
    if c18 == c24:
        if z18 < z24:
            if push(South):
                dcur_24()
                dae42_18(South, ready)
            else:
                fp(25, 19, South)
            return 25
        if not rev:
            if z18 > z24:
                rev = (South, North, dcur_18, 19)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_24(rbd, ready)
        else:
            fp(b1, 25, rbd)
        return b1
    if z24 > 1:
        r = bf42_24()
        if r:
            return exec_bf(25, r, dcur_ae42_24, ready)
    return 0

def db42_25(ready):
    rev = None
    if c31 == c25:
        if z31 < z25:
            if push(North):
                dcur_25()
                dae42_31(North, ready)
            else:
                fp(26, 32, North)
            return 26
        if not rev:
            if z31 > z25:
                rev = (North, South, dcur_31, 32)
    if c26 == c25:
        if z26 < z25:
            if push(East):
                dcur_25()
                dae42_26(East, ready)
            else:
                fp(26, 27, East)
            return 26
        if not rev:
            if z26 > z25:
                rev = (East, West, dcur_26, 27)
    if c19 == c25:
        if z19 < z25:
            if push(South):
                dcur_25()
                dae42_19(South, ready)
            else:
                fp(26, 20, South)
            return 26
        if not rev:
            if z19 > z25:
                rev = (South, North, dcur_19, 20)
    if c24 == c25:
        if z24 < z25:
            if push(West):
                dcur_25()
                dae42_24(West, ready)
            else:
                fp(26, 25, West)
            return 26
        if not rev:
            if z24 > z25:
                rev = (West, East, dcur_24, 25)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_25(rbd, ready)
        else:
            fp(b1, 26, rbd)
        return b1
    if z25 > 1:
        r = bf42_25()
        if r:
            return exec_bf(26, r, dcur_ae42_25, ready)
    return 0

def db42_26(ready):
    rev = None
    if c32 == c26:
        if z32 < z26:
            if push(North):
                dcur_26()
                dae42_32(North, ready)
            else:
                fp(27, 33, North)
            return 27
        if not rev:
            if z32 > z26:
                rev = (North, South, dcur_32, 33)
    if c27 == c26:
        if z27 < z26:
            if push(East):
                dcur_26()
                dae42_27(East, ready)
            else:
                fp(27, 28, East)
            return 27
        if not rev:
            if z27 > z26:
                rev = (East, West, dcur_27, 28)
    if c20 == c26:
        if z20 < z26:
            if push(South):
                dcur_26()
                dae42_20(South, ready)
            else:
                fp(27, 21, South)
            return 27
        if not rev:
            if z20 > z26:
                rev = (South, North, dcur_20, 21)
    if c25 == c26:
        if z25 < z26:
            if push(West):
                dcur_26()
                dae42_25(West, ready)
            else:
                fp(27, 26, West)
            return 27
        if not rev:
            if z25 > z26:
                rev = (West, East, dcur_25, 26)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_26(rbd, ready)
        else:
            fp(b1, 27, rbd)
        return b1
    if z26 > 1:
        r = bf42_26()
        if r:
            return exec_bf(27, r, dcur_ae42_26, ready)
    return 0

def db42_27(ready):
    rev = None
    if c33 == c27:
        if z33 < z27:
            if push(North):
                dcur_27()
                dae42_33(North, ready)
            else:
                fp(28, 34, North)
            return 28
        if not rev:
            if z33 > z27:
                rev = (North, South, dcur_33, 34)
    if c28 == c27:
        if z28 < z27:
            if push(East):
                dcur_27()
                dae42_28(East, ready)
            else:
                fp(28, 29, East)
            return 28
        if not rev:
            if z28 > z27:
                rev = (East, West, dcur_28, 29)
    if c21 == c27:
        if z21 < z27:
            if push(South):
                dcur_27()
                dae42_21(South, ready)
            else:
                fp(28, 22, South)
            return 28
        if not rev:
            if z21 > z27:
                rev = (South, North, dcur_21, 22)
    if c26 == c27:
        if z26 < z27:
            if push(West):
                dcur_27()
                dae42_26(West, ready)
            else:
                fp(28, 27, West)
            return 28
        if not rev:
            if z26 > z27:
                rev = (West, East, dcur_26, 27)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_27(rbd, ready)
        else:
            fp(b1, 28, rbd)
        return b1
    if z27 > 1:
        r = bf42_27()
        if r:
            return exec_bf(28, r, dcur_ae42_27, ready)
    return 0

def db42_28(ready):
    rev = None
    if c34 == c28:
        if z34 < z28:
            if push(North):
                dcur_28()
                dae42_34(North, ready)
            else:
                fp(29, 35, North)
            return 29
        if not rev:
            if z34 > z28:
                rev = (North, South, dcur_34, 35)
    if c29 == c28:
        if z29 < z28:
            if push(East):
                dcur_28()
                dae42_29(East, ready)
            else:
                fp(29, 30, East)
            return 29
        if not rev:
            if z29 > z28:
                rev = (East, West, dcur_29, 30)
    if c22 == c28:
        if z22 < z28:
            if push(South):
                dcur_28()
                dae42_22(South, ready)
            else:
                fp(29, 23, South)
            return 29
        if not rev:
            if z22 > z28:
                rev = (South, North, dcur_22, 23)
    if c27 == c28:
        if z27 < z28:
            if push(West):
                dcur_28()
                dae42_27(West, ready)
            else:
                fp(29, 28, West)
            return 29
        if not rev:
            if z27 > z28:
                rev = (West, East, dcur_27, 28)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_28(rbd, ready)
        else:
            fp(b1, 29, rbd)
        return b1
    if z28 > 1:
        r = bf42_28()
        if r:
            return exec_bf(29, r, dcur_ae42_28, ready)
    return 0

def db42_29(ready):
    rev = None
    if c35 == c29:
        if z35 < z29:
            if push(North):
                dcur_29()
                dae42_35(North, ready)
            else:
                fp(30, 36, North)
            return 30
        if not rev:
            if z35 > z29:
                rev = (North, South, dcur_35, 36)
    if c23 == c29:
        if z23 < z29:
            if push(South):
                dcur_29()
                dae42_23(South, ready)
            else:
                fp(30, 24, South)
            return 30
        if not rev:
            if z23 > z29:
                rev = (South, North, dcur_23, 24)
    if c28 == c29:
        if z28 < z29:
            if push(West):
                dcur_29()
                dae42_28(West, ready)
            else:
                fp(30, 29, West)
            return 30
        if not rev:
            if z28 > z29:
                rev = (West, East, dcur_28, 29)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_29(rbd, ready)
        else:
            fp(b1, 30, rbd)
        return b1
    if z29 > 1:
        r = bf42_29()
        if r:
            return exec_bf(30, r, dcur_ae42_29, ready)
    return 0

def db42_30(ready):
    rev = None
    if c36 == c30:
        if z36 < z30:
            if push(North):
                dcur_30()
                dae42_36(North, ready)
            else:
                fp(31, 37, North)
            return 31
        if not rev:
            if z36 > z30:
                rev = (North, South, dcur_36, 37)
    if c31 == c30:
        if z31 < z30:
            if push(East):
                dcur_30()
                dae42_31(East, ready)
            else:
                fp(31, 32, East)
            return 31
        if not rev:
            if z31 > z30:
                rev = (East, West, dcur_31, 32)
    if c24 == c30:
        if z24 < z30:
            if push(South):
                dcur_30()
                dae42_24(South, ready)
            else:
                fp(31, 25, South)
            return 31
        if not rev:
            if z24 > z30:
                rev = (South, North, dcur_24, 25)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_30(rbd, ready)
        else:
            fp(b1, 31, rbd)
        return b1
    if z30 > 1:
        r = bf42_30()
        if r:
            return exec_bf(31, r, dcur_ae42_30, ready)
    return 0

def db42_31(ready):
    rev = None
    if c37 == c31:
        if z37 < z31:
            if push(North):
                dcur_31()
                dae42_37(North, ready)
            else:
                fp(32, 38, North)
            return 32
        if not rev:
            if z37 > z31:
                rev = (North, South, dcur_37, 38)
    if c32 == c31:
        if z32 < z31:
            if push(East):
                dcur_31()
                dae42_32(East, ready)
            else:
                fp(32, 33, East)
            return 32
        if not rev:
            if z32 > z31:
                rev = (East, West, dcur_32, 33)
    if c25 == c31:
        if z25 < z31:
            if push(South):
                dcur_31()
                dae42_25(South, ready)
            else:
                fp(32, 26, South)
            return 32
        if not rev:
            if z25 > z31:
                rev = (South, North, dcur_25, 26)
    if c30 == c31:
        if z30 < z31:
            if push(West):
                dcur_31()
                dae42_30(West, ready)
            else:
                fp(32, 31, West)
            return 32
        if not rev:
            if z30 > z31:
                rev = (West, East, dcur_30, 31)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_31(rbd, ready)
        else:
            fp(b1, 32, rbd)
        return b1
    if z31 > 1:
        r = bf42_31()
        if r:
            return exec_bf(32, r, dcur_ae42_31, ready)
    return 0

def db42_32(ready):
    rev = None
    if c38 == c32:
        if z38 < z32:
            if push(North):
                dcur_32()
                dae42_38(North, ready)
            else:
                fp(33, 39, North)
            return 33
        if not rev:
            if z38 > z32:
                rev = (North, South, dcur_38, 39)
    if c33 == c32:
        if z33 < z32:
            if push(East):
                dcur_32()
                dae42_33(East, ready)
            else:
                fp(33, 34, East)
            return 33
        if not rev:
            if z33 > z32:
                rev = (East, West, dcur_33, 34)
    if c26 == c32:
        if z26 < z32:
            if push(South):
                dcur_32()
                dae42_26(South, ready)
            else:
                fp(33, 27, South)
            return 33
        if not rev:
            if z26 > z32:
                rev = (South, North, dcur_26, 27)
    if c31 == c32:
        if z31 < z32:
            if push(West):
                dcur_32()
                dae42_31(West, ready)
            else:
                fp(33, 32, West)
            return 33
        if not rev:
            if z31 > z32:
                rev = (West, East, dcur_31, 32)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_32(rbd, ready)
        else:
            fp(b1, 33, rbd)
        return b1
    if z32 > 1:
        r = bf42_32()
        if r:
            return exec_bf(33, r, dcur_ae42_32, ready)
    return 0

def db42_33(ready):
    rev = None
    if c39 == c33:
        if z39 < z33:
            if push(North):
                dcur_33()
                dae42_39(North, ready)
            else:
                fp(34, 40, North)
            return 34
        if not rev:
            if z39 > z33:
                rev = (North, South, dcur_39, 40)
    if c34 == c33:
        if z34 < z33:
            if push(East):
                dcur_33()
                dae42_34(East, ready)
            else:
                fp(34, 35, East)
            return 34
        if not rev:
            if z34 > z33:
                rev = (East, West, dcur_34, 35)
    if c27 == c33:
        if z27 < z33:
            if push(South):
                dcur_33()
                dae42_27(South, ready)
            else:
                fp(34, 28, South)
            return 34
        if not rev:
            if z27 > z33:
                rev = (South, North, dcur_27, 28)
    if c32 == c33:
        if z32 < z33:
            if push(West):
                dcur_33()
                dae42_32(West, ready)
            else:
                fp(34, 33, West)
            return 34
        if not rev:
            if z32 > z33:
                rev = (West, East, dcur_32, 33)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_33(rbd, ready)
        else:
            fp(b1, 34, rbd)
        return b1
    if z33 > 1:
        r = bf42_33()
        if r:
            return exec_bf(34, r, dcur_ae42_33, ready)
    return 0

def db42_34(ready):
    rev = None
    if c40 == c34:
        if z40 < z34:
            if push(North):
                dcur_34()
                dae42_40(North, ready)
            else:
                fp(35, 41, North)
            return 35
        if not rev:
            if z40 > z34:
                rev = (North, South, dcur_40, 41)
    if c35 == c34:
        if z35 < z34:
            if push(East):
                dcur_34()
                dae42_35(East, ready)
            else:
                fp(35, 36, East)
            return 35
        if not rev:
            if z35 > z34:
                rev = (East, West, dcur_35, 36)
    if c28 == c34:
        if z28 < z34:
            if push(South):
                dcur_34()
                dae42_28(South, ready)
            else:
                fp(35, 29, South)
            return 35
        if not rev:
            if z28 > z34:
                rev = (South, North, dcur_28, 29)
    if c33 == c34:
        if z33 < z34:
            if push(West):
                dcur_34()
                dae42_33(West, ready)
            else:
                fp(35, 34, West)
            return 35
        if not rev:
            if z33 > z34:
                rev = (West, East, dcur_33, 34)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_34(rbd, ready)
        else:
            fp(b1, 35, rbd)
        return b1
    if z34 > 1:
        r = bf42_34()
        if r:
            return exec_bf(35, r, dcur_ae42_34, ready)
    return 0

def db42_35(ready):
    rev = None
    if c41 == c35:
        if z41 < z35:
            if push(North):
                dcur_35()
                dae42_41(North, ready)
            else:
                fp(36, 42, North)
            return 36
        if not rev:
            if z41 > z35:
                rev = (North, South, dcur_41, 42)
    if c29 == c35:
        if z29 < z35:
            if push(South):
                dcur_35()
                dae42_29(South, ready)
            else:
                fp(36, 30, South)
            return 36
        if not rev:
            if z29 > z35:
                rev = (South, North, dcur_29, 30)
    if c34 == c35:
        if z34 < z35:
            if push(West):
                dcur_35()
                dae42_34(West, ready)
            else:
                fp(36, 35, West)
            return 36
        if not rev:
            if z34 > z35:
                rev = (West, East, dcur_34, 35)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_35(rbd, ready)
        else:
            fp(b1, 36, rbd)
        return b1
    if z35 > 1:
        r = bf42_35()
        if r:
            return exec_bf(36, r, dcur_ae42_35, ready)
    return 0

def db42_36(ready):
    rev = None
    if c37 == c36:
        if z37 < z36:
            if push(East):
                dcur_36()
                dae42_37(East, ready)
            else:
                fp(37, 38, East)
            return 37
        if not rev:
            if z37 > z36:
                rev = (East, West, dcur_37, 38)
    if c30 == c36:
        if z30 < z36:
            if push(South):
                dcur_36()
                dae42_30(South, ready)
            else:
                fp(37, 31, South)
            return 37
        if not rev:
            if z30 > z36:
                rev = (South, North, dcur_30, 31)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_36(rbd, ready)
        else:
            fp(b1, 37, rbd)
        return b1
    if z36 > 1:
        r = bf42_36()
        if r:
            return exec_bf(37, r, dcur_ae42_36, ready)
    return 0

def db42_37(ready):
    rev = None
    if c38 == c37:
        if z38 < z37:
            if push(East):
                dcur_37()
                dae42_38(East, ready)
            else:
                fp(38, 39, East)
            return 38
        if not rev:
            if z38 > z37:
                rev = (East, West, dcur_38, 39)
    if c31 == c37:
        if z31 < z37:
            if push(South):
                dcur_37()
                dae42_31(South, ready)
            else:
                fp(38, 32, South)
            return 38
        if not rev:
            if z31 > z37:
                rev = (South, North, dcur_31, 32)
    if c36 == c37:
        if z36 < z37:
            if push(West):
                dcur_37()
                dae42_36(West, ready)
            else:
                fp(38, 37, West)
            return 38
        if not rev:
            if z36 > z37:
                rev = (West, East, dcur_36, 37)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_37(rbd, ready)
        else:
            fp(b1, 38, rbd)
        return b1
    if z37 > 1:
        r = bf42_37()
        if r:
            return exec_bf(38, r, dcur_ae42_37, ready)
    return 0

def db42_38(ready):
    rev = None
    if c39 == c38:
        if z39 < z38:
            if push(East):
                dcur_38()
                dae42_39(East, ready)
            else:
                fp(39, 40, East)
            return 39
        if not rev:
            if z39 > z38:
                rev = (East, West, dcur_39, 40)
    if c32 == c38:
        if z32 < z38:
            if push(South):
                dcur_38()
                dae42_32(South, ready)
            else:
                fp(39, 33, South)
            return 39
        if not rev:
            if z32 > z38:
                rev = (South, North, dcur_32, 33)
    if c37 == c38:
        if z37 < z38:
            if push(West):
                dcur_38()
                dae42_37(West, ready)
            else:
                fp(39, 38, West)
            return 39
        if not rev:
            if z37 > z38:
                rev = (West, East, dcur_37, 38)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_38(rbd, ready)
        else:
            fp(b1, 39, rbd)
        return b1
    if z38 > 1:
        r = bf42_38()
        if r:
            return exec_bf(39, r, dcur_ae42_38, ready)
    return 0

def db42_39(ready):
    rev = None
    if c40 == c39:
        if z40 < z39:
            if push(East):
                dcur_39()
                dae42_40(East, ready)
            else:
                fp(40, 41, East)
            return 40
        if not rev:
            if z40 > z39:
                rev = (East, West, dcur_40, 41)
    if c33 == c39:
        if z33 < z39:
            if push(South):
                dcur_39()
                dae42_33(South, ready)
            else:
                fp(40, 34, South)
            return 40
        if not rev:
            if z33 > z39:
                rev = (South, North, dcur_33, 34)
    if c38 == c39:
        if z38 < z39:
            if push(West):
                dcur_39()
                dae42_38(West, ready)
            else:
                fp(40, 39, West)
            return 40
        if not rev:
            if z38 > z39:
                rev = (West, East, dcur_38, 39)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_39(rbd, ready)
        else:
            fp(b1, 40, rbd)
        return b1
    if z39 > 1:
        r = bf42_39()
        if r:
            return exec_bf(40, r, dcur_ae42_39, ready)
    return 0

def db42_40(ready):
    rev = None
    if c41 == c40:
        if z41 < z40:
            if push(East):
                dcur_40()
                dae42_41(East, ready)
            else:
                fp(41, 42, East)
            return 41
        if not rev:
            if z41 > z40:
                rev = (East, West, dcur_41, 42)
    if c34 == c40:
        if z34 < z40:
            if push(South):
                dcur_40()
                dae42_34(South, ready)
            else:
                fp(41, 35, South)
            return 41
        if not rev:
            if z34 > z40:
                rev = (South, North, dcur_34, 35)
    if c39 == c40:
        if z39 < z40:
            if push(West):
                dcur_40()
                dae42_39(West, ready)
            else:
                fp(41, 40, West)
            return 41
        if not rev:
            if z39 > z40:
                rev = (West, East, dcur_39, 40)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_40(rbd, ready)
        else:
            fp(b1, 41, rbd)
        return b1
    if z40 > 1:
        r = bf42_40()
        if r:
            return exec_bf(41, r, dcur_ae42_40, ready)
    return 0

def db42_41(ready):
    rev = None
    if c35 == c41:
        if z35 < z41:
            if push(South):
                dcur_41()
                dae42_35(South, ready)
            else:
                fp(42, 36, South)
            return 42
        if not rev:
            if z35 > z41:
                rev = (South, North, dcur_35, 36)
    if c40 == c41:
        if z40 < z41:
            if push(West):
                dcur_41()
                dae42_40(West, ready)
            else:
                fp(42, 41, West)
            return 42
        if not rev:
            if z40 > z41:
                rev = (West, East, dcur_40, 41)
    if rev:
        rd, rbd, dcb, b1 = rev
        move(rd)
        if push(rbd):
            dcb()
            dae42_41(rbd, ready)
        else:
            fp(b1, 42, rbd)
        return b1
    if z41 > 1:
        r = bf42_41()
        if r:
            return exec_bf(42, r, dcur_ae42_41, ready)
    return 0

def r1bf42_0():
    fus = None
    if z6 > 1:
        r = bf42_6()
        if r:
            t = (7, North, r, gc_6, dcur_6, dcur_ae42_6)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z1 > 1:
        r = bf42_1()
        if r:
            t = (2, East, r, gc_1, dcur_1, dcur_ae42_1)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_1():
    fus = None
    if z7 > 1:
        r = bf42_7()
        if r:
            t = (8, North, r, gc_7, dcur_7, dcur_ae42_7)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z2 > 1:
        r = bf42_2()
        if r:
            t = (3, East, r, gc_2, dcur_2, dcur_ae42_2)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z0 > 1:
        r = bf42_0()
        if r:
            t = (1, West, r, gc_0, dcur_0, dcur_ae42_0)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_2():
    fus = None
    if z8 > 1:
        r = bf42_8()
        if r:
            t = (9, North, r, gc_8, dcur_8, dcur_ae42_8)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z3 > 1:
        r = bf42_3()
        if r:
            t = (4, East, r, gc_3, dcur_3, dcur_ae42_3)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z1 > 1:
        r = bf42_1()
        if r:
            t = (2, West, r, gc_1, dcur_1, dcur_ae42_1)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_3():
    fus = None
    if z9 > 1:
        r = bf42_9()
        if r:
            t = (10, North, r, gc_9, dcur_9, dcur_ae42_9)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z4 > 1:
        r = bf42_4()
        if r:
            t = (5, East, r, gc_4, dcur_4, dcur_ae42_4)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z2 > 1:
        r = bf42_2()
        if r:
            t = (3, West, r, gc_2, dcur_2, dcur_ae42_2)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_4():
    fus = None
    if z10 > 1:
        r = bf42_10()
        if r:
            t = (11, North, r, gc_10, dcur_10, dcur_ae42_10)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z5 > 1:
        if z5 < 99:
            r = bf42_5()
            if r:
                t = (6, East, r, gc_5, dcur_5, dcur_ae42_5)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z3 > 1:
        r = bf42_3()
        if r:
            t = (4, West, r, gc_3, dcur_3, dcur_ae42_3)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_5():
    fus = None
    if z11 > 1:
        if z11 < 99:
            r = bf42_11()
            if r:
                t = (12, North, r, gc_11, dcur_11, dcur_ae42_11)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z4 > 1:
        r = bf42_4()
        if r:
            t = (5, West, r, gc_4, dcur_4, dcur_ae42_4)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_6():
    fus = None
    if z12 > 1:
        r = bf42_12()
        if r:
            t = (13, North, r, gc_12, dcur_12, dcur_ae42_12)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z7 > 1:
        r = bf42_7()
        if r:
            t = (8, East, r, gc_7, dcur_7, dcur_ae42_7)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z0 > 1:
        r = bf42_0()
        if r:
            t = (1, South, r, gc_0, dcur_0, dcur_ae42_0)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_7():
    fus = None
    if z13 > 1:
        r = bf42_13()
        if r:
            t = (14, North, r, gc_13, dcur_13, dcur_ae42_13)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z8 > 1:
        r = bf42_8()
        if r:
            t = (9, East, r, gc_8, dcur_8, dcur_ae42_8)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z1 > 1:
        r = bf42_1()
        if r:
            t = (2, South, r, gc_1, dcur_1, dcur_ae42_1)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z6 > 1:
        r = bf42_6()
        if r:
            t = (7, West, r, gc_6, dcur_6, dcur_ae42_6)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_8():
    fus = None
    if z14 > 1:
        r = bf42_14()
        if r:
            t = (15, North, r, gc_14, dcur_14, dcur_ae42_14)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z9 > 1:
        r = bf42_9()
        if r:
            t = (10, East, r, gc_9, dcur_9, dcur_ae42_9)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z2 > 1:
        r = bf42_2()
        if r:
            t = (3, South, r, gc_2, dcur_2, dcur_ae42_2)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z7 > 1:
        r = bf42_7()
        if r:
            t = (8, West, r, gc_7, dcur_7, dcur_ae42_7)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_9():
    fus = None
    if z15 > 1:
        r = bf42_15()
        if r:
            t = (16, North, r, gc_15, dcur_15, dcur_ae42_15)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z10 > 1:
        r = bf42_10()
        if r:
            t = (11, East, r, gc_10, dcur_10, dcur_ae42_10)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z3 > 1:
        r = bf42_3()
        if r:
            t = (4, South, r, gc_3, dcur_3, dcur_ae42_3)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z8 > 1:
        r = bf42_8()
        if r:
            t = (9, West, r, gc_8, dcur_8, dcur_ae42_8)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_10():
    fus = None
    if z16 > 1:
        r = bf42_16()
        if r:
            t = (17, North, r, gc_16, dcur_16, dcur_ae42_16)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z11 > 1:
        if z11 < 99:
            r = bf42_11()
            if r:
                t = (12, East, r, gc_11, dcur_11, dcur_ae42_11)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z4 > 1:
        r = bf42_4()
        if r:
            t = (5, South, r, gc_4, dcur_4, dcur_ae42_4)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z9 > 1:
        r = bf42_9()
        if r:
            t = (10, West, r, gc_9, dcur_9, dcur_ae42_9)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_11():
    fus = None
    if z17 > 1:
        if z17 < 99:
            r = bf42_17()
            if r:
                t = (18, North, r, gc_17, dcur_17, dcur_ae42_17)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z5 > 1:
        if z5 < 99:
            r = bf42_5()
            if r:
                t = (6, South, r, gc_5, dcur_5, dcur_ae42_5)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z10 > 1:
        r = bf42_10()
        if r:
            t = (11, West, r, gc_10, dcur_10, dcur_ae42_10)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_12():
    fus = None
    if z18 > 1:
        r = bf42_18()
        if r:
            t = (19, North, r, gc_18, dcur_18, dcur_ae42_18)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z13 > 1:
        r = bf42_13()
        if r:
            t = (14, East, r, gc_13, dcur_13, dcur_ae42_13)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z6 > 1:
        r = bf42_6()
        if r:
            t = (7, South, r, gc_6, dcur_6, dcur_ae42_6)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_13():
    fus = None
    if z19 > 1:
        r = bf42_19()
        if r:
            t = (20, North, r, gc_19, dcur_19, dcur_ae42_19)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z14 > 1:
        r = bf42_14()
        if r:
            t = (15, East, r, gc_14, dcur_14, dcur_ae42_14)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z7 > 1:
        r = bf42_7()
        if r:
            t = (8, South, r, gc_7, dcur_7, dcur_ae42_7)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z12 > 1:
        r = bf42_12()
        if r:
            t = (13, West, r, gc_12, dcur_12, dcur_ae42_12)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_14():
    fus = None
    if z20 > 1:
        r = bf42_20()
        if r:
            t = (21, North, r, gc_20, dcur_20, dcur_ae42_20)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z15 > 1:
        r = bf42_15()
        if r:
            t = (16, East, r, gc_15, dcur_15, dcur_ae42_15)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z8 > 1:
        r = bf42_8()
        if r:
            t = (9, South, r, gc_8, dcur_8, dcur_ae42_8)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z13 > 1:
        r = bf42_13()
        if r:
            t = (14, West, r, gc_13, dcur_13, dcur_ae42_13)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_15():
    fus = None
    if z21 > 1:
        r = bf42_21()
        if r:
            t = (22, North, r, gc_21, dcur_21, dcur_ae42_21)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z16 > 1:
        r = bf42_16()
        if r:
            t = (17, East, r, gc_16, dcur_16, dcur_ae42_16)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z9 > 1:
        r = bf42_9()
        if r:
            t = (10, South, r, gc_9, dcur_9, dcur_ae42_9)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z14 > 1:
        r = bf42_14()
        if r:
            t = (15, West, r, gc_14, dcur_14, dcur_ae42_14)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_16():
    fus = None
    if z22 > 1:
        r = bf42_22()
        if r:
            t = (23, North, r, gc_22, dcur_22, dcur_ae42_22)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z17 > 1:
        if z17 < 99:
            r = bf42_17()
            if r:
                t = (18, East, r, gc_17, dcur_17, dcur_ae42_17)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z10 > 1:
        r = bf42_10()
        if r:
            t = (11, South, r, gc_10, dcur_10, dcur_ae42_10)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z15 > 1:
        r = bf42_15()
        if r:
            t = (16, West, r, gc_15, dcur_15, dcur_ae42_15)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_17():
    fus = None
    if z23 > 1:
        if z23 < 99:
            r = bf42_23()
            if r:
                t = (24, North, r, gc_23, dcur_23, dcur_ae42_23)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z11 > 1:
        if z11 < 99:
            r = bf42_11()
            if r:
                t = (12, South, r, gc_11, dcur_11, dcur_ae42_11)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z16 > 1:
        r = bf42_16()
        if r:
            t = (17, West, r, gc_16, dcur_16, dcur_ae42_16)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_18():
    fus = None
    if z24 > 1:
        r = bf42_24()
        if r:
            t = (25, North, r, gc_24, dcur_24, dcur_ae42_24)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z19 > 1:
        r = bf42_19()
        if r:
            t = (20, East, r, gc_19, dcur_19, dcur_ae42_19)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z12 > 1:
        r = bf42_12()
        if r:
            t = (13, South, r, gc_12, dcur_12, dcur_ae42_12)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_19():
    fus = None
    if z25 > 1:
        r = bf42_25()
        if r:
            t = (26, North, r, gc_25, dcur_25, dcur_ae42_25)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z20 > 1:
        r = bf42_20()
        if r:
            t = (21, East, r, gc_20, dcur_20, dcur_ae42_20)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z13 > 1:
        r = bf42_13()
        if r:
            t = (14, South, r, gc_13, dcur_13, dcur_ae42_13)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z18 > 1:
        r = bf42_18()
        if r:
            t = (19, West, r, gc_18, dcur_18, dcur_ae42_18)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_20():
    fus = None
    if z26 > 1:
        r = bf42_26()
        if r:
            t = (27, North, r, gc_26, dcur_26, dcur_ae42_26)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z21 > 1:
        r = bf42_21()
        if r:
            t = (22, East, r, gc_21, dcur_21, dcur_ae42_21)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z14 > 1:
        r = bf42_14()
        if r:
            t = (15, South, r, gc_14, dcur_14, dcur_ae42_14)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z19 > 1:
        r = bf42_19()
        if r:
            t = (20, West, r, gc_19, dcur_19, dcur_ae42_19)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_21():
    fus = None
    if z27 > 1:
        r = bf42_27()
        if r:
            t = (28, North, r, gc_27, dcur_27, dcur_ae42_27)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z22 > 1:
        r = bf42_22()
        if r:
            t = (23, East, r, gc_22, dcur_22, dcur_ae42_22)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z15 > 1:
        r = bf42_15()
        if r:
            t = (16, South, r, gc_15, dcur_15, dcur_ae42_15)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z20 > 1:
        r = bf42_20()
        if r:
            t = (21, West, r, gc_20, dcur_20, dcur_ae42_20)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_22():
    fus = None
    if z28 > 1:
        r = bf42_28()
        if r:
            t = (29, North, r, gc_28, dcur_28, dcur_ae42_28)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z23 > 1:
        if z23 < 99:
            r = bf42_23()
            if r:
                t = (24, East, r, gc_23, dcur_23, dcur_ae42_23)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z16 > 1:
        r = bf42_16()
        if r:
            t = (17, South, r, gc_16, dcur_16, dcur_ae42_16)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z21 > 1:
        r = bf42_21()
        if r:
            t = (22, West, r, gc_21, dcur_21, dcur_ae42_21)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_23():
    fus = None
    if z29 > 1:
        if z29 < 99:
            r = bf42_29()
            if r:
                t = (30, North, r, gc_29, dcur_29, dcur_ae42_29)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z17 > 1:
        if z17 < 99:
            r = bf42_17()
            if r:
                t = (18, South, r, gc_17, dcur_17, dcur_ae42_17)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z22 > 1:
        r = bf42_22()
        if r:
            t = (23, West, r, gc_22, dcur_22, dcur_ae42_22)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_24():
    fus = None
    if z30 > 1:
        if z30 < 99:
            r = bf42_30()
            if r:
                t = (31, North, r, gc_30, dcur_30, dcur_ae42_30)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z25 > 1:
        r = bf42_25()
        if r:
            t = (26, East, r, gc_25, dcur_25, dcur_ae42_25)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z18 > 1:
        r = bf42_18()
        if r:
            t = (19, South, r, gc_18, dcur_18, dcur_ae42_18)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_25():
    fus = None
    if z31 > 1:
        if z31 < 99:
            r = bf42_31()
            if r:
                t = (32, North, r, gc_31, dcur_31, dcur_ae42_31)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z26 > 1:
        r = bf42_26()
        if r:
            t = (27, East, r, gc_26, dcur_26, dcur_ae42_26)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z19 > 1:
        r = bf42_19()
        if r:
            t = (20, South, r, gc_19, dcur_19, dcur_ae42_19)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z24 > 1:
        r = bf42_24()
        if r:
            t = (25, West, r, gc_24, dcur_24, dcur_ae42_24)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_26():
    fus = None
    if z32 > 1:
        if z32 < 99:
            r = bf42_32()
            if r:
                t = (33, North, r, gc_32, dcur_32, dcur_ae42_32)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z27 > 1:
        r = bf42_27()
        if r:
            t = (28, East, r, gc_27, dcur_27, dcur_ae42_27)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z20 > 1:
        r = bf42_20()
        if r:
            t = (21, South, r, gc_20, dcur_20, dcur_ae42_20)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z25 > 1:
        r = bf42_25()
        if r:
            t = (26, West, r, gc_25, dcur_25, dcur_ae42_25)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_27():
    fus = None
    if z33 > 1:
        if z33 < 99:
            r = bf42_33()
            if r:
                t = (34, North, r, gc_33, dcur_33, dcur_ae42_33)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z28 > 1:
        r = bf42_28()
        if r:
            t = (29, East, r, gc_28, dcur_28, dcur_ae42_28)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z21 > 1:
        r = bf42_21()
        if r:
            t = (22, South, r, gc_21, dcur_21, dcur_ae42_21)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z26 > 1:
        r = bf42_26()
        if r:
            t = (27, West, r, gc_26, dcur_26, dcur_ae42_26)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_28():
    fus = None
    if z34 > 1:
        if z34 < 99:
            r = bf42_34()
            if r:
                t = (35, North, r, gc_34, dcur_34, dcur_ae42_34)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z29 > 1:
        if z29 < 99:
            r = bf42_29()
            if r:
                t = (30, East, r, gc_29, dcur_29, dcur_ae42_29)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z22 > 1:
        r = bf42_22()
        if r:
            t = (23, South, r, gc_22, dcur_22, dcur_ae42_22)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z27 > 1:
        r = bf42_27()
        if r:
            t = (28, West, r, gc_27, dcur_27, dcur_ae42_27)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_29():
    fus = None
    if z35 > 1:
        if z35 < 99:
            r = bf42_35()
            if r:
                t = (36, North, r, gc_35, dcur_35, dcur_ae42_35)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z23 > 1:
        if z23 < 99:
            r = bf42_23()
            if r:
                t = (24, South, r, gc_23, dcur_23, dcur_ae42_23)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z28 > 1:
        r = bf42_28()
        if r:
            t = (29, West, r, gc_28, dcur_28, dcur_ae42_28)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_30():
    fus = None
    if z36 > 1:
        if z36 < 99:
            r = bf42_36()
            if r:
                t = (37, North, r, gc_36, dcur_36, dcur_ae42_36)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z31 > 1:
        if z31 < 99:
            r = bf42_31()
            if r:
                t = (32, East, r, gc_31, dcur_31, dcur_ae42_31)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z24 > 1:
        r = bf42_24()
        if r:
            t = (25, South, r, gc_24, dcur_24, dcur_ae42_24)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    return fus

def r1bf42_31():
    fus = None
    if z37 > 1:
        if z37 < 99:
            r = bf42_37()
            if r:
                t = (38, North, r, gc_37, dcur_37, dcur_ae42_37)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z32 > 1:
        if z32 < 99:
            r = bf42_32()
            if r:
                t = (33, East, r, gc_32, dcur_32, dcur_ae42_32)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z25 > 1:
        r = bf42_25()
        if r:
            t = (26, South, r, gc_25, dcur_25, dcur_ae42_25)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z30 > 1:
        if z30 < 99:
            r = bf42_30()
            if r:
                t = (31, West, r, gc_30, dcur_30, dcur_ae42_30)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_32():
    fus = None
    if z38 > 1:
        if z38 < 99:
            r = bf42_38()
            if r:
                t = (39, North, r, gc_38, dcur_38, dcur_ae42_38)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z33 > 1:
        if z33 < 99:
            r = bf42_33()
            if r:
                t = (34, East, r, gc_33, dcur_33, dcur_ae42_33)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z26 > 1:
        r = bf42_26()
        if r:
            t = (27, South, r, gc_26, dcur_26, dcur_ae42_26)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z31 > 1:
        if z31 < 99:
            r = bf42_31()
            if r:
                t = (32, West, r, gc_31, dcur_31, dcur_ae42_31)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_33():
    fus = None
    if z39 > 1:
        if z39 < 99:
            r = bf42_39()
            if r:
                t = (40, North, r, gc_39, dcur_39, dcur_ae42_39)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z34 > 1:
        if z34 < 99:
            r = bf42_34()
            if r:
                t = (35, East, r, gc_34, dcur_34, dcur_ae42_34)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z27 > 1:
        r = bf42_27()
        if r:
            t = (28, South, r, gc_27, dcur_27, dcur_ae42_27)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z32 > 1:
        if z32 < 99:
            r = bf42_32()
            if r:
                t = (33, West, r, gc_32, dcur_32, dcur_ae42_32)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_34():
    fus = None
    if z40 > 1:
        if z40 < 99:
            r = bf42_40()
            if r:
                t = (41, North, r, gc_40, dcur_40, dcur_ae42_40)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z35 > 1:
        if z35 < 99:
            r = bf42_35()
            if r:
                t = (36, East, r, gc_35, dcur_35, dcur_ae42_35)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z28 > 1:
        r = bf42_28()
        if r:
            t = (29, South, r, gc_28, dcur_28, dcur_ae42_28)
            if r[0] == 2:
                return t
            if not fus:
                fus = t
    if z33 > 1:
        if z33 < 99:
            r = bf42_33()
            if r:
                t = (34, West, r, gc_33, dcur_33, dcur_ae42_33)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_35():
    fus = None
    if z41 > 1:
        if z41 < 99:
            r = bf42_41()
            if r:
                t = (42, North, r, gc_41, dcur_41, dcur_ae42_41)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z29 > 1:
        if z29 < 99:
            r = bf42_29()
            if r:
                t = (30, South, r, gc_29, dcur_29, dcur_ae42_29)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z34 > 1:
        if z34 < 99:
            r = bf42_34()
            if r:
                t = (35, West, r, gc_34, dcur_34, dcur_ae42_34)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_36():
    fus = None
    if z37 > 1:
        if z37 < 99:
            r = bf42_37()
            if r:
                t = (38, East, r, gc_37, dcur_37, dcur_ae42_37)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z30 > 1:
        if z30 < 99:
            r = bf42_30()
            if r:
                t = (31, South, r, gc_30, dcur_30, dcur_ae42_30)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_37():
    fus = None
    if z38 > 1:
        if z38 < 99:
            r = bf42_38()
            if r:
                t = (39, East, r, gc_38, dcur_38, dcur_ae42_38)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z31 > 1:
        if z31 < 99:
            r = bf42_31()
            if r:
                t = (32, South, r, gc_31, dcur_31, dcur_ae42_31)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z36 > 1:
        if z36 < 99:
            r = bf42_36()
            if r:
                t = (37, West, r, gc_36, dcur_36, dcur_ae42_36)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_38():
    fus = None
    if z39 > 1:
        if z39 < 99:
            r = bf42_39()
            if r:
                t = (40, East, r, gc_39, dcur_39, dcur_ae42_39)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z32 > 1:
        if z32 < 99:
            r = bf42_32()
            if r:
                t = (33, South, r, gc_32, dcur_32, dcur_ae42_32)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z37 > 1:
        if z37 < 99:
            r = bf42_37()
            if r:
                t = (38, West, r, gc_37, dcur_37, dcur_ae42_37)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_39():
    fus = None
    if z40 > 1:
        if z40 < 99:
            r = bf42_40()
            if r:
                t = (41, East, r, gc_40, dcur_40, dcur_ae42_40)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z33 > 1:
        if z33 < 99:
            r = bf42_33()
            if r:
                t = (34, South, r, gc_33, dcur_33, dcur_ae42_33)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z38 > 1:
        if z38 < 99:
            r = bf42_38()
            if r:
                t = (39, West, r, gc_38, dcur_38, dcur_ae42_38)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_40():
    fus = None
    if z41 > 1:
        if z41 < 99:
            r = bf42_41()
            if r:
                t = (42, East, r, gc_41, dcur_41, dcur_ae42_41)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z34 > 1:
        if z34 < 99:
            r = bf42_34()
            if r:
                t = (35, South, r, gc_34, dcur_34, dcur_ae42_34)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z39 > 1:
        if z39 < 99:
            r = bf42_39()
            if r:
                t = (40, West, r, gc_39, dcur_39, dcur_ae42_39)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def r1bf42_41():
    fus = None
    if z35 > 1:
        if z35 < 99:
            r = bf42_35()
            if r:
                t = (36, South, r, gc_35, dcur_35, dcur_ae42_35)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    if z40 > 1:
        if z40 < 99:
            r = bf42_40()
            if r:
                t = (41, West, r, gc_40, dcur_40, dcur_ae42_40)
                if r[0] == 2:
                    return t
                if not fus:
                    fus = t
    return fus

def stk42_0():
    if z0 < 2:
        return None
    if z0 > 99:
        return None
    bz = z0
    be = None
    if z6 < bz:
        bz = z6
        be = (1, 7, North, None, dcur_0, None, inc_ae42_6)
    if z1 < bz:
        bz = z1
        be = (1, 2, East, None, dcur_0, None, inc_ae42_1)
    return be

def stk42_1():
    if z1 < 2:
        return None
    if z1 > 99:
        return None
    bz = z1
    be = None
    if z7 < bz:
        bz = z7
        be = (2, 8, North, None, dcur_1, None, inc_ae42_7)
    if z2 < bz:
        bz = z2
        be = (2, 3, East, None, dcur_1, None, inc_ae42_2)
    if z0 < bz:
        bz = z0
        be = (2, 1, West, None, dcur_1, None, inc_ae42_0)
    return be

def stk42_2():
    if z2 < 2:
        return None
    if z2 > 99:
        return None
    bz = z2
    be = None
    if z8 < bz:
        bz = z8
        be = (3, 9, North, None, dcur_2, None, inc_ae42_8)
    if z3 < bz:
        bz = z3
        be = (3, 4, East, None, dcur_2, None, inc_ae42_3)
    if z1 < bz:
        bz = z1
        be = (3, 2, West, None, dcur_2, None, inc_ae42_1)
    return be

def stk42_3():
    if z3 < 2:
        return None
    if z3 > 99:
        return None
    bz = z3
    be = None
    if z9 < bz:
        bz = z9
        be = (4, 10, North, None, dcur_3, None, inc_ae42_9)
    if z4 < bz:
        bz = z4
        be = (4, 5, East, None, dcur_3, None, inc_ae42_4)
    if z2 < bz:
        bz = z2
        be = (4, 3, West, None, dcur_3, None, inc_ae42_2)
    return be

def stk42_4():
    if z4 < 2:
        return None
    if z4 > 99:
        return None
    bz = z4
    be = None
    if z10 < bz:
        bz = z10
        be = (5, 11, North, None, dcur_4, None, inc_ae42_10)
    if z5 < bz:
        bz = z5
        be = (5, 6, East, None, dcur_4, None, inc_ae42_5)
    if z3 < bz:
        bz = z3
        be = (5, 4, West, None, dcur_4, None, inc_ae42_3)
    return be

def stk42_5():
    if z5 < 2:
        return None
    if z5 > 99:
        return None
    bz = z5
    be = None
    if z11 < bz:
        bz = z11
        be = (6, 12, North, None, dcur_5, None, inc_ae42_11)
    if z4 < bz:
        bz = z4
        be = (6, 5, West, None, dcur_5, None, inc_ae42_4)
    return be

def stk42_6():
    if z6 < 2:
        return None
    if z6 > 99:
        return None
    bz = z6
    be = None
    if z12 < bz:
        bz = z12
        be = (7, 13, North, None, dcur_6, None, inc_ae42_12)
    if z7 < bz:
        bz = z7
        be = (7, 8, East, None, dcur_6, None, inc_ae42_7)
    if z0 < bz:
        bz = z0
        be = (7, 1, South, None, dcur_6, None, inc_ae42_0)
    return be

def stk42_7():
    if z7 < 2:
        return None
    if z7 > 99:
        return None
    bz = z7
    be = None
    if z13 < bz:
        bz = z13
        be = (8, 14, North, None, dcur_7, None, inc_ae42_13)
    if z8 < bz:
        bz = z8
        be = (8, 9, East, None, dcur_7, None, inc_ae42_8)
    if z1 < bz:
        bz = z1
        be = (8, 2, South, None, dcur_7, None, inc_ae42_1)
    if z6 < bz:
        bz = z6
        be = (8, 7, West, None, dcur_7, None, inc_ae42_6)
    return be

def stk42_8():
    if z8 < 2:
        return None
    if z8 > 99:
        return None
    bz = z8
    be = None
    if z14 < bz:
        bz = z14
        be = (9, 15, North, None, dcur_8, None, inc_ae42_14)
    if z9 < bz:
        bz = z9
        be = (9, 10, East, None, dcur_8, None, inc_ae42_9)
    if z2 < bz:
        bz = z2
        be = (9, 3, South, None, dcur_8, None, inc_ae42_2)
    if z7 < bz:
        bz = z7
        be = (9, 8, West, None, dcur_8, None, inc_ae42_7)
    return be

def stk42_9():
    if z9 < 2:
        return None
    if z9 > 99:
        return None
    bz = z9
    be = None
    if z15 < bz:
        bz = z15
        be = (10, 16, North, None, dcur_9, None, inc_ae42_15)
    if z10 < bz:
        bz = z10
        be = (10, 11, East, None, dcur_9, None, inc_ae42_10)
    if z3 < bz:
        bz = z3
        be = (10, 4, South, None, dcur_9, None, inc_ae42_3)
    if z8 < bz:
        bz = z8
        be = (10, 9, West, None, dcur_9, None, inc_ae42_8)
    return be

def stk42_10():
    if z10 < 2:
        return None
    if z10 > 99:
        return None
    bz = z10
    be = None
    if z16 < bz:
        bz = z16
        be = (11, 17, North, None, dcur_10, None, inc_ae42_16)
    if z11 < bz:
        bz = z11
        be = (11, 12, East, None, dcur_10, None, inc_ae42_11)
    if z4 < bz:
        bz = z4
        be = (11, 5, South, None, dcur_10, None, inc_ae42_4)
    if z9 < bz:
        bz = z9
        be = (11, 10, West, None, dcur_10, None, inc_ae42_9)
    return be

def stk42_11():
    if z11 < 2:
        return None
    if z11 > 99:
        return None
    bz = z11
    be = None
    if z17 < bz:
        bz = z17
        be = (12, 18, North, None, dcur_11, None, inc_ae42_17)
    if z5 < bz:
        bz = z5
        be = (12, 6, South, None, dcur_11, None, inc_ae42_5)
    if z10 < bz:
        bz = z10
        be = (12, 11, West, None, dcur_11, None, inc_ae42_10)
    return be

def stk42_12():
    if z12 < 2:
        return None
    if z12 > 99:
        return None
    bz = z12
    be = None
    if z18 < bz:
        bz = z18
        be = (13, 19, North, None, dcur_12, None, inc_ae42_18)
    if z13 < bz:
        bz = z13
        be = (13, 14, East, None, dcur_12, None, inc_ae42_13)
    if z6 < bz:
        bz = z6
        be = (13, 7, South, None, dcur_12, None, inc_ae42_6)
    return be

def stk42_13():
    if z13 < 2:
        return None
    if z13 > 99:
        return None
    bz = z13
    be = None
    if z19 < bz:
        bz = z19
        be = (14, 20, North, None, dcur_13, None, inc_ae42_19)
    if z14 < bz:
        bz = z14
        be = (14, 15, East, None, dcur_13, None, inc_ae42_14)
    if z7 < bz:
        bz = z7
        be = (14, 8, South, None, dcur_13, None, inc_ae42_7)
    if z12 < bz:
        bz = z12
        be = (14, 13, West, None, dcur_13, None, inc_ae42_12)
    return be

def stk42_14():
    if z14 < 2:
        return None
    if z14 > 99:
        return None
    bz = z14
    be = None
    if z20 < bz:
        bz = z20
        be = (15, 21, North, None, dcur_14, None, inc_ae42_20)
    if z15 < bz:
        bz = z15
        be = (15, 16, East, None, dcur_14, None, inc_ae42_15)
    if z8 < bz:
        bz = z8
        be = (15, 9, South, None, dcur_14, None, inc_ae42_8)
    if z13 < bz:
        bz = z13
        be = (15, 14, West, None, dcur_14, None, inc_ae42_13)
    return be

def stk42_15():
    if z15 < 2:
        return None
    if z15 > 99:
        return None
    bz = z15
    be = None
    if z21 < bz:
        bz = z21
        be = (16, 22, North, None, dcur_15, None, inc_ae42_21)
    if z16 < bz:
        bz = z16
        be = (16, 17, East, None, dcur_15, None, inc_ae42_16)
    if z9 < bz:
        bz = z9
        be = (16, 10, South, None, dcur_15, None, inc_ae42_9)
    if z14 < bz:
        bz = z14
        be = (16, 15, West, None, dcur_15, None, inc_ae42_14)
    return be

def stk42_16():
    if z16 < 2:
        return None
    if z16 > 99:
        return None
    bz = z16
    be = None
    if z22 < bz:
        bz = z22
        be = (17, 23, North, None, dcur_16, None, inc_ae42_22)
    if z17 < bz:
        bz = z17
        be = (17, 18, East, None, dcur_16, None, inc_ae42_17)
    if z10 < bz:
        bz = z10
        be = (17, 11, South, None, dcur_16, None, inc_ae42_10)
    if z15 < bz:
        bz = z15
        be = (17, 16, West, None, dcur_16, None, inc_ae42_15)
    return be

def stk42_17():
    if z17 < 2:
        return None
    if z17 > 99:
        return None
    bz = z17
    be = None
    if z23 < bz:
        bz = z23
        be = (18, 24, North, None, dcur_17, None, inc_ae42_23)
    if z11 < bz:
        bz = z11
        be = (18, 12, South, None, dcur_17, None, inc_ae42_11)
    if z16 < bz:
        bz = z16
        be = (18, 17, West, None, dcur_17, None, inc_ae42_16)
    return be

def stk42_18():
    if z18 < 2:
        return None
    if z18 > 99:
        return None
    bz = z18
    be = None
    if z24 < bz:
        bz = z24
        be = (19, 25, North, None, dcur_18, None, inc_ae42_24)
    if z19 < bz:
        bz = z19
        be = (19, 20, East, None, dcur_18, None, inc_ae42_19)
    if z12 < bz:
        bz = z12
        be = (19, 13, South, None, dcur_18, None, inc_ae42_12)
    return be

def stk42_19():
    if z19 < 2:
        return None
    if z19 > 99:
        return None
    bz = z19
    be = None
    if z25 < bz:
        bz = z25
        be = (20, 26, North, None, dcur_19, None, inc_ae42_25)
    if z20 < bz:
        bz = z20
        be = (20, 21, East, None, dcur_19, None, inc_ae42_20)
    if z13 < bz:
        bz = z13
        be = (20, 14, South, None, dcur_19, None, inc_ae42_13)
    if z18 < bz:
        bz = z18
        be = (20, 19, West, None, dcur_19, None, inc_ae42_18)
    return be

def stk42_20():
    if z20 < 2:
        return None
    if z20 > 99:
        return None
    bz = z20
    be = None
    if z26 < bz:
        bz = z26
        be = (21, 27, North, None, dcur_20, None, inc_ae42_26)
    if z21 < bz:
        bz = z21
        be = (21, 22, East, None, dcur_20, None, inc_ae42_21)
    if z14 < bz:
        bz = z14
        be = (21, 15, South, None, dcur_20, None, inc_ae42_14)
    if z19 < bz:
        bz = z19
        be = (21, 20, West, None, dcur_20, None, inc_ae42_19)
    return be

def stk42_21():
    if z21 < 2:
        return None
    if z21 > 99:
        return None
    bz = z21
    be = None
    if z27 < bz:
        bz = z27
        be = (22, 28, North, None, dcur_21, None, inc_ae42_27)
    if z22 < bz:
        bz = z22
        be = (22, 23, East, None, dcur_21, None, inc_ae42_22)
    if z15 < bz:
        bz = z15
        be = (22, 16, South, None, dcur_21, None, inc_ae42_15)
    if z20 < bz:
        bz = z20
        be = (22, 21, West, None, dcur_21, None, inc_ae42_20)
    return be

def stk42_22():
    if z22 < 2:
        return None
    if z22 > 99:
        return None
    bz = z22
    be = None
    if z28 < bz:
        bz = z28
        be = (23, 29, North, None, dcur_22, None, inc_ae42_28)
    if z23 < bz:
        bz = z23
        be = (23, 24, East, None, dcur_22, None, inc_ae42_23)
    if z16 < bz:
        bz = z16
        be = (23, 17, South, None, dcur_22, None, inc_ae42_16)
    if z21 < bz:
        bz = z21
        be = (23, 22, West, None, dcur_22, None, inc_ae42_21)
    return be

def stk42_23():
    if z23 < 2:
        return None
    if z23 > 99:
        return None
    bz = z23
    be = None
    if z29 < bz:
        bz = z29
        be = (24, 30, North, None, dcur_23, None, inc_ae42_29)
    if z17 < bz:
        bz = z17
        be = (24, 18, South, None, dcur_23, None, inc_ae42_17)
    if z22 < bz:
        bz = z22
        be = (24, 23, West, None, dcur_23, None, inc_ae42_22)
    return be

def stk42_24():
    if z24 < 2:
        return None
    if z24 > 99:
        return None
    bz = z24
    be = None
    if z30 < bz:
        bz = z30
        be = (25, 31, North, None, dcur_24, None, inc_ae42_30)
    if z25 < bz:
        bz = z25
        be = (25, 26, East, None, dcur_24, None, inc_ae42_25)
    if z18 < bz:
        bz = z18
        be = (25, 19, South, None, dcur_24, None, inc_ae42_18)
    return be

def stk42_25():
    if z25 < 2:
        return None
    if z25 > 99:
        return None
    bz = z25
    be = None
    if z31 < bz:
        bz = z31
        be = (26, 32, North, None, dcur_25, None, inc_ae42_31)
    if z26 < bz:
        bz = z26
        be = (26, 27, East, None, dcur_25, None, inc_ae42_26)
    if z19 < bz:
        bz = z19
        be = (26, 20, South, None, dcur_25, None, inc_ae42_19)
    if z24 < bz:
        bz = z24
        be = (26, 25, West, None, dcur_25, None, inc_ae42_24)
    return be

def stk42_26():
    if z26 < 2:
        return None
    if z26 > 99:
        return None
    bz = z26
    be = None
    if z32 < bz:
        bz = z32
        be = (27, 33, North, None, dcur_26, None, inc_ae42_32)
    if z27 < bz:
        bz = z27
        be = (27, 28, East, None, dcur_26, None, inc_ae42_27)
    if z20 < bz:
        bz = z20
        be = (27, 21, South, None, dcur_26, None, inc_ae42_20)
    if z25 < bz:
        bz = z25
        be = (27, 26, West, None, dcur_26, None, inc_ae42_25)
    return be

def stk42_27():
    if z27 < 2:
        return None
    if z27 > 99:
        return None
    bz = z27
    be = None
    if z33 < bz:
        bz = z33
        be = (28, 34, North, None, dcur_27, None, inc_ae42_33)
    if z28 < bz:
        bz = z28
        be = (28, 29, East, None, dcur_27, None, inc_ae42_28)
    if z21 < bz:
        bz = z21
        be = (28, 22, South, None, dcur_27, None, inc_ae42_21)
    if z26 < bz:
        bz = z26
        be = (28, 27, West, None, dcur_27, None, inc_ae42_26)
    return be

def stk42_28():
    if z28 < 2:
        return None
    if z28 > 99:
        return None
    bz = z28
    be = None
    if z34 < bz:
        bz = z34
        be = (29, 35, North, None, dcur_28, None, inc_ae42_34)
    if z29 < bz:
        bz = z29
        be = (29, 30, East, None, dcur_28, None, inc_ae42_29)
    if z22 < bz:
        bz = z22
        be = (29, 23, South, None, dcur_28, None, inc_ae42_22)
    if z27 < bz:
        bz = z27
        be = (29, 28, West, None, dcur_28, None, inc_ae42_27)
    return be

def stk42_29():
    if z29 < 2:
        return None
    if z29 > 99:
        return None
    bz = z29
    be = None
    if z35 < bz:
        bz = z35
        be = (30, 36, North, None, dcur_29, None, inc_ae42_35)
    if z23 < bz:
        bz = z23
        be = (30, 24, South, None, dcur_29, None, inc_ae42_23)
    if z28 < bz:
        bz = z28
        be = (30, 29, West, None, dcur_29, None, inc_ae42_28)
    return be

def stk42_30():
    if z30 < 2:
        return None
    if z30 > 99:
        return None
    bz = z30
    be = None
    if z36 < bz:
        bz = z36
        be = (31, 37, North, None, dcur_30, None, inc_ae42_36)
    if z31 < bz:
        bz = z31
        be = (31, 32, East, None, dcur_30, None, inc_ae42_31)
    if z24 < bz:
        bz = z24
        be = (31, 25, South, None, dcur_30, None, inc_ae42_24)
    return be

def stk42_31():
    if z31 < 2:
        return None
    if z31 > 99:
        return None
    bz = z31
    be = None
    if z37 < bz:
        bz = z37
        be = (32, 38, North, None, dcur_31, None, inc_ae42_37)
    if z32 < bz:
        bz = z32
        be = (32, 33, East, None, dcur_31, None, inc_ae42_32)
    if z25 < bz:
        bz = z25
        be = (32, 26, South, None, dcur_31, None, inc_ae42_25)
    if z30 < bz:
        bz = z30
        be = (32, 31, West, None, dcur_31, None, inc_ae42_30)
    return be

def stk42_32():
    if z32 < 2:
        return None
    if z32 > 99:
        return None
    bz = z32
    be = None
    if z38 < bz:
        bz = z38
        be = (33, 39, North, None, dcur_32, None, inc_ae42_38)
    if z33 < bz:
        bz = z33
        be = (33, 34, East, None, dcur_32, None, inc_ae42_33)
    if z26 < bz:
        bz = z26
        be = (33, 27, South, None, dcur_32, None, inc_ae42_26)
    if z31 < bz:
        bz = z31
        be = (33, 32, West, None, dcur_32, None, inc_ae42_31)
    return be

def stk42_33():
    if z33 < 2:
        return None
    if z33 > 99:
        return None
    bz = z33
    be = None
    if z39 < bz:
        bz = z39
        be = (34, 40, North, None, dcur_33, None, inc_ae42_39)
    if z34 < bz:
        bz = z34
        be = (34, 35, East, None, dcur_33, None, inc_ae42_34)
    if z27 < bz:
        bz = z27
        be = (34, 28, South, None, dcur_33, None, inc_ae42_27)
    if z32 < bz:
        bz = z32
        be = (34, 33, West, None, dcur_33, None, inc_ae42_32)
    return be

def stk42_34():
    if z34 < 2:
        return None
    if z34 > 99:
        return None
    bz = z34
    be = None
    if z40 < bz:
        bz = z40
        be = (35, 41, North, None, dcur_34, None, inc_ae42_40)
    if z35 < bz:
        bz = z35
        be = (35, 36, East, None, dcur_34, None, inc_ae42_35)
    if z28 < bz:
        bz = z28
        be = (35, 29, South, None, dcur_34, None, inc_ae42_28)
    if z33 < bz:
        bz = z33
        be = (35, 34, West, None, dcur_34, None, inc_ae42_33)
    return be

def stk42_35():
    if z35 < 2:
        return None
    if z35 > 99:
        return None
    bz = z35
    be = None
    if z41 < bz:
        bz = z41
        be = (36, 42, North, None, dcur_35, None, inc_ae42_41)
    if z29 < bz:
        bz = z29
        be = (36, 30, South, None, dcur_35, None, inc_ae42_29)
    if z34 < bz:
        bz = z34
        be = (36, 35, West, None, dcur_35, None, inc_ae42_34)
    return be

def stk42_36():
    if z36 < 2:
        return None
    if z36 > 99:
        return None
    bz = z36
    be = None
    if z37 < bz:
        bz = z37
        be = (37, 38, East, None, dcur_36, None, inc_ae42_37)
    if z30 < bz:
        bz = z30
        be = (37, 31, South, None, dcur_36, None, inc_ae42_30)
    return be

def stk42_37():
    if z37 < 2:
        return None
    if z37 > 99:
        return None
    bz = z37
    be = None
    if z38 < bz:
        bz = z38
        be = (38, 39, East, None, dcur_37, None, inc_ae42_38)
    if z31 < bz:
        bz = z31
        be = (38, 32, South, None, dcur_37, None, inc_ae42_31)
    if z36 < bz:
        bz = z36
        be = (38, 37, West, None, dcur_37, None, inc_ae42_36)
    return be

def stk42_38():
    if z38 < 2:
        return None
    if z38 > 99:
        return None
    bz = z38
    be = None
    if z39 < bz:
        bz = z39
        be = (39, 40, East, None, dcur_38, None, inc_ae42_39)
    if z32 < bz:
        bz = z32
        be = (39, 33, South, None, dcur_38, None, inc_ae42_32)
    if z37 < bz:
        bz = z37
        be = (39, 38, West, None, dcur_38, None, inc_ae42_37)
    return be

def stk42_39():
    if z39 < 2:
        return None
    if z39 > 99:
        return None
    bz = z39
    be = None
    if z40 < bz:
        bz = z40
        be = (40, 41, East, None, dcur_39, None, inc_ae42_40)
    if z33 < bz:
        bz = z33
        be = (40, 34, South, None, dcur_39, None, inc_ae42_33)
    if z38 < bz:
        bz = z38
        be = (40, 39, West, None, dcur_39, None, inc_ae42_38)
    return be

def stk42_40():
    if z40 < 2:
        return None
    if z40 > 99:
        return None
    bz = z40
    be = None
    if z41 < bz:
        bz = z41
        be = (41, 42, East, None, dcur_40, None, inc_ae42_41)
    if z34 < bz:
        bz = z34
        be = (41, 35, South, None, dcur_40, None, inc_ae42_34)
    if z39 < bz:
        bz = z39
        be = (41, 40, West, None, dcur_40, None, inc_ae42_39)
    return be

def stk42_41():
    if z41 < 2:
        return None
    if z41 > 99:
        return None
    bz = z41
    be = None
    if z35 < bz:
        bz = z35
        be = (42, 36, South, None, dcur_41, None, inc_ae42_35)
    if z40 < bz:
        bz = z40
        be = (42, 41, West, None, dcur_41, None, inc_ae42_40)
    return be


def init_ready_42(ready):
    if c0 == c6:
        if z0 > z6:
            ready.append((1, 7, North, v42_0_0, dcur_0, dae42_6, inc_ae42_6))
        elif z6 > z0:
            ready.append((7, 1, South, v42_6_2, dcur_6, dae42_0, inc_ae42_0))
    if c0 == c1:
        if z0 > z1:
            ready.append((1, 2, East, v42_0_1, dcur_0, dae42_1, inc_ae42_1))
        elif z1 > z0:
            ready.append((2, 1, West, v42_1_3, dcur_1, dae42_0, inc_ae42_0))
    if c1 == c7:
        if z1 > z7:
            ready.append((2, 8, North, v42_1_0, dcur_1, dae42_7, inc_ae42_7))
        elif z7 > z1:
            ready.append((8, 2, South, v42_7_2, dcur_7, dae42_1, inc_ae42_1))
    if c1 == c2:
        if z1 > z2:
            ready.append((2, 3, East, v42_1_1, dcur_1, dae42_2, inc_ae42_2))
        elif z2 > z1:
            ready.append((3, 2, West, v42_2_3, dcur_2, dae42_1, inc_ae42_1))
    if c2 == c8:
        if z2 > z8:
            ready.append((3, 9, North, v42_2_0, dcur_2, dae42_8, inc_ae42_8))
        elif z8 > z2:
            ready.append((9, 3, South, v42_8_2, dcur_8, dae42_2, inc_ae42_2))
    if c2 == c3:
        if z2 > z3:
            ready.append((3, 4, East, v42_2_1, dcur_2, dae42_3, inc_ae42_3))
        elif z3 > z2:
            ready.append((4, 3, West, v42_3_3, dcur_3, dae42_2, inc_ae42_2))
    if c3 == c9:
        if z3 > z9:
            ready.append((4, 10, North, v42_3_0, dcur_3, dae42_9, inc_ae42_9))
        elif z9 > z3:
            ready.append((10, 4, South, v42_9_2, dcur_9, dae42_3, inc_ae42_3))
    if c3 == c4:
        if z3 > z4:
            ready.append((4, 5, East, v42_3_1, dcur_3, dae42_4, inc_ae42_4))
        elif z4 > z3:
            ready.append((5, 4, West, v42_4_3, dcur_4, dae42_3, inc_ae42_3))
    if c4 == c10:
        if z4 > z10:
            ready.append((5, 11, North, v42_4_0, dcur_4, dae42_10, inc_ae42_10))
        elif z10 > z4:
            ready.append((11, 5, South, v42_10_2, dcur_10, dae42_4, inc_ae42_4))
    if c4 == c5:
        if z4 > z5:
            ready.append((5, 6, East, v42_4_1, dcur_4, dae42_5, inc_ae42_5))
        elif z5 > z4:
            ready.append((6, 5, West, v42_5_3, dcur_5, dae42_4, inc_ae42_4))
    if c5 == c11:
        if z5 > z11:
            ready.append((6, 12, North, v42_5_0, dcur_5, dae42_11, inc_ae42_11))
        elif z11 > z5:
            ready.append((12, 6, South, v42_11_2, dcur_11, dae42_5, inc_ae42_5))
    if c6 == c12:
        if z6 > z12:
            ready.append((7, 13, North, v42_6_0, dcur_6, dae42_12, inc_ae42_12))
        elif z12 > z6:
            ready.append((13, 7, South, v42_12_2, dcur_12, dae42_6, inc_ae42_6))
    if c6 == c7:
        if z6 > z7:
            ready.append((7, 8, East, v42_6_1, dcur_6, dae42_7, inc_ae42_7))
        elif z7 > z6:
            ready.append((8, 7, West, v42_7_3, dcur_7, dae42_6, inc_ae42_6))
    if c7 == c13:
        if z7 > z13:
            ready.append((8, 14, North, v42_7_0, dcur_7, dae42_13, inc_ae42_13))
        elif z13 > z7:
            ready.append((14, 8, South, v42_13_2, dcur_13, dae42_7, inc_ae42_7))
    if c7 == c8:
        if z7 > z8:
            ready.append((8, 9, East, v42_7_1, dcur_7, dae42_8, inc_ae42_8))
        elif z8 > z7:
            ready.append((9, 8, West, v42_8_3, dcur_8, dae42_7, inc_ae42_7))
    if c8 == c14:
        if z8 > z14:
            ready.append((9, 15, North, v42_8_0, dcur_8, dae42_14, inc_ae42_14))
        elif z14 > z8:
            ready.append((15, 9, South, v42_14_2, dcur_14, dae42_8, inc_ae42_8))
    if c8 == c9:
        if z8 > z9:
            ready.append((9, 10, East, v42_8_1, dcur_8, dae42_9, inc_ae42_9))
        elif z9 > z8:
            ready.append((10, 9, West, v42_9_3, dcur_9, dae42_8, inc_ae42_8))
    if c9 == c15:
        if z9 > z15:
            ready.append((10, 16, North, v42_9_0, dcur_9, dae42_15, inc_ae42_15))
        elif z15 > z9:
            ready.append((16, 10, South, v42_15_2, dcur_15, dae42_9, inc_ae42_9))
    if c9 == c10:
        if z9 > z10:
            ready.append((10, 11, East, v42_9_1, dcur_9, dae42_10, inc_ae42_10))
        elif z10 > z9:
            ready.append((11, 10, West, v42_10_3, dcur_10, dae42_9, inc_ae42_9))
    if c10 == c16:
        if z10 > z16:
            ready.append((11, 17, North, v42_10_0, dcur_10, dae42_16, inc_ae42_16))
        elif z16 > z10:
            ready.append((17, 11, South, v42_16_2, dcur_16, dae42_10, inc_ae42_10))
    if c10 == c11:
        if z10 > z11:
            ready.append((11, 12, East, v42_10_1, dcur_10, dae42_11, inc_ae42_11))
        elif z11 > z10:
            ready.append((12, 11, West, v42_11_3, dcur_11, dae42_10, inc_ae42_10))
    if c11 == c17:
        if z11 > z17:
            ready.append((12, 18, North, v42_11_0, dcur_11, dae42_17, inc_ae42_17))
        elif z17 > z11:
            ready.append((18, 12, South, v42_17_2, dcur_17, dae42_11, inc_ae42_11))
    if c12 == c18:
        if z12 > z18:
            ready.append((13, 19, North, v42_12_0, dcur_12, dae42_18, inc_ae42_18))
        elif z18 > z12:
            ready.append((19, 13, South, v42_18_2, dcur_18, dae42_12, inc_ae42_12))
    if c12 == c13:
        if z12 > z13:
            ready.append((13, 14, East, v42_12_1, dcur_12, dae42_13, inc_ae42_13))
        elif z13 > z12:
            ready.append((14, 13, West, v42_13_3, dcur_13, dae42_12, inc_ae42_12))
    if c13 == c19:
        if z13 > z19:
            ready.append((14, 20, North, v42_13_0, dcur_13, dae42_19, inc_ae42_19))
        elif z19 > z13:
            ready.append((20, 14, South, v42_19_2, dcur_19, dae42_13, inc_ae42_13))
    if c13 == c14:
        if z13 > z14:
            ready.append((14, 15, East, v42_13_1, dcur_13, dae42_14, inc_ae42_14))
        elif z14 > z13:
            ready.append((15, 14, West, v42_14_3, dcur_14, dae42_13, inc_ae42_13))
    if c14 == c20:
        if z14 > z20:
            ready.append((15, 21, North, v42_14_0, dcur_14, dae42_20, inc_ae42_20))
        elif z20 > z14:
            ready.append((21, 15, South, v42_20_2, dcur_20, dae42_14, inc_ae42_14))
    if c14 == c15:
        if z14 > z15:
            ready.append((15, 16, East, v42_14_1, dcur_14, dae42_15, inc_ae42_15))
        elif z15 > z14:
            ready.append((16, 15, West, v42_15_3, dcur_15, dae42_14, inc_ae42_14))
    if c15 == c21:
        if z15 > z21:
            ready.append((16, 22, North, v42_15_0, dcur_15, dae42_21, inc_ae42_21))
        elif z21 > z15:
            ready.append((22, 16, South, v42_21_2, dcur_21, dae42_15, inc_ae42_15))
    if c15 == c16:
        if z15 > z16:
            ready.append((16, 17, East, v42_15_1, dcur_15, dae42_16, inc_ae42_16))
        elif z16 > z15:
            ready.append((17, 16, West, v42_16_3, dcur_16, dae42_15, inc_ae42_15))
    if c16 == c22:
        if z16 > z22:
            ready.append((17, 23, North, v42_16_0, dcur_16, dae42_22, inc_ae42_22))
        elif z22 > z16:
            ready.append((23, 17, South, v42_22_2, dcur_22, dae42_16, inc_ae42_16))
    if c16 == c17:
        if z16 > z17:
            ready.append((17, 18, East, v42_16_1, dcur_16, dae42_17, inc_ae42_17))
        elif z17 > z16:
            ready.append((18, 17, West, v42_17_3, dcur_17, dae42_16, inc_ae42_16))
    if c17 == c23:
        if z17 > z23:
            ready.append((18, 24, North, v42_17_0, dcur_17, dae42_23, inc_ae42_23))
        elif z23 > z17:
            ready.append((24, 18, South, v42_23_2, dcur_23, dae42_17, inc_ae42_17))
    if c18 == c24:
        if z18 > z24:
            ready.append((19, 25, North, v42_18_0, dcur_18, dae42_24, inc_ae42_24))
        elif z24 > z18:
            ready.append((25, 19, South, v42_24_2, dcur_24, dae42_18, inc_ae42_18))
    if c18 == c19:
        if z18 > z19:
            ready.append((19, 20, East, v42_18_1, dcur_18, dae42_19, inc_ae42_19))
        elif z19 > z18:
            ready.append((20, 19, West, v42_19_3, dcur_19, dae42_18, inc_ae42_18))
    if c19 == c25:
        if z19 > z25:
            ready.append((20, 26, North, v42_19_0, dcur_19, dae42_25, inc_ae42_25))
        elif z25 > z19:
            ready.append((26, 20, South, v42_25_2, dcur_25, dae42_19, inc_ae42_19))
    if c19 == c20:
        if z19 > z20:
            ready.append((20, 21, East, v42_19_1, dcur_19, dae42_20, inc_ae42_20))
        elif z20 > z19:
            ready.append((21, 20, West, v42_20_3, dcur_20, dae42_19, inc_ae42_19))
    if c20 == c26:
        if z20 > z26:
            ready.append((21, 27, North, v42_20_0, dcur_20, dae42_26, inc_ae42_26))
        elif z26 > z20:
            ready.append((27, 21, South, v42_26_2, dcur_26, dae42_20, inc_ae42_20))
    if c20 == c21:
        if z20 > z21:
            ready.append((21, 22, East, v42_20_1, dcur_20, dae42_21, inc_ae42_21))
        elif z21 > z20:
            ready.append((22, 21, West, v42_21_3, dcur_21, dae42_20, inc_ae42_20))
    if c21 == c27:
        if z21 > z27:
            ready.append((22, 28, North, v42_21_0, dcur_21, dae42_27, inc_ae42_27))
        elif z27 > z21:
            ready.append((28, 22, South, v42_27_2, dcur_27, dae42_21, inc_ae42_21))
    if c21 == c22:
        if z21 > z22:
            ready.append((22, 23, East, v42_21_1, dcur_21, dae42_22, inc_ae42_22))
        elif z22 > z21:
            ready.append((23, 22, West, v42_22_3, dcur_22, dae42_21, inc_ae42_21))
    if c22 == c28:
        if z22 > z28:
            ready.append((23, 29, North, v42_22_0, dcur_22, dae42_28, inc_ae42_28))
        elif z28 > z22:
            ready.append((29, 23, South, v42_28_2, dcur_28, dae42_22, inc_ae42_22))
    if c22 == c23:
        if z22 > z23:
            ready.append((23, 24, East, v42_22_1, dcur_22, dae42_23, inc_ae42_23))
        elif z23 > z22:
            ready.append((24, 23, West, v42_23_3, dcur_23, dae42_22, inc_ae42_22))
    if c23 == c29:
        if z23 > z29:
            ready.append((24, 30, North, v42_23_0, dcur_23, dae42_29, inc_ae42_29))
        elif z29 > z23:
            ready.append((30, 24, South, v42_29_2, dcur_29, dae42_23, inc_ae42_23))
    if c24 == c30:
        if z24 > z30:
            ready.append((25, 31, North, v42_24_0, dcur_24, dae42_30, inc_ae42_30))
        elif z30 > z24:
            ready.append((31, 25, South, v42_30_2, dcur_30, dae42_24, inc_ae42_24))
    if c24 == c25:
        if z24 > z25:
            ready.append((25, 26, East, v42_24_1, dcur_24, dae42_25, inc_ae42_25))
        elif z25 > z24:
            ready.append((26, 25, West, v42_25_3, dcur_25, dae42_24, inc_ae42_24))
    if c25 == c31:
        if z25 > z31:
            ready.append((26, 32, North, v42_25_0, dcur_25, dae42_31, inc_ae42_31))
        elif z31 > z25:
            ready.append((32, 26, South, v42_31_2, dcur_31, dae42_25, inc_ae42_25))
    if c25 == c26:
        if z25 > z26:
            ready.append((26, 27, East, v42_25_1, dcur_25, dae42_26, inc_ae42_26))
        elif z26 > z25:
            ready.append((27, 26, West, v42_26_3, dcur_26, dae42_25, inc_ae42_25))
    if c26 == c32:
        if z26 > z32:
            ready.append((27, 33, North, v42_26_0, dcur_26, dae42_32, inc_ae42_32))
        elif z32 > z26:
            ready.append((33, 27, South, v42_32_2, dcur_32, dae42_26, inc_ae42_26))
    if c26 == c27:
        if z26 > z27:
            ready.append((27, 28, East, v42_26_1, dcur_26, dae42_27, inc_ae42_27))
        elif z27 > z26:
            ready.append((28, 27, West, v42_27_3, dcur_27, dae42_26, inc_ae42_26))
    if c27 == c33:
        if z27 > z33:
            ready.append((28, 34, North, v42_27_0, dcur_27, dae42_33, inc_ae42_33))
        elif z33 > z27:
            ready.append((34, 28, South, v42_33_2, dcur_33, dae42_27, inc_ae42_27))
    if c27 == c28:
        if z27 > z28:
            ready.append((28, 29, East, v42_27_1, dcur_27, dae42_28, inc_ae42_28))
        elif z28 > z27:
            ready.append((29, 28, West, v42_28_3, dcur_28, dae42_27, inc_ae42_27))
    if c28 == c34:
        if z28 > z34:
            ready.append((29, 35, North, v42_28_0, dcur_28, dae42_34, inc_ae42_34))
        elif z34 > z28:
            ready.append((35, 29, South, v42_34_2, dcur_34, dae42_28, inc_ae42_28))
    if c28 == c29:
        if z28 > z29:
            ready.append((29, 30, East, v42_28_1, dcur_28, dae42_29, inc_ae42_29))
        elif z29 > z28:
            ready.append((30, 29, West, v42_29_3, dcur_29, dae42_28, inc_ae42_28))
    if c29 == c35:
        if z29 > z35:
            ready.append((30, 36, North, v42_29_0, dcur_29, dae42_35, inc_ae42_35))
        elif z35 > z29:
            ready.append((36, 30, South, v42_35_2, dcur_35, dae42_29, inc_ae42_29))
    if c30 == c36:
        if z30 > z36:
            ready.append((31, 37, North, v42_30_0, dcur_30, dae42_36, inc_ae42_36))
        elif z36 > z30:
            ready.append((37, 31, South, v42_36_2, dcur_36, dae42_30, inc_ae42_30))
    if c30 == c31:
        if z30 > z31:
            ready.append((31, 32, East, v42_30_1, dcur_30, dae42_31, inc_ae42_31))
        elif z31 > z30:
            ready.append((32, 31, West, v42_31_3, dcur_31, dae42_30, inc_ae42_30))
    if c31 == c37:
        if z31 > z37:
            ready.append((32, 38, North, v42_31_0, dcur_31, dae42_37, inc_ae42_37))
        elif z37 > z31:
            ready.append((38, 32, South, v42_37_2, dcur_37, dae42_31, inc_ae42_31))
    if c31 == c32:
        if z31 > z32:
            ready.append((32, 33, East, v42_31_1, dcur_31, dae42_32, inc_ae42_32))
        elif z32 > z31:
            ready.append((33, 32, West, v42_32_3, dcur_32, dae42_31, inc_ae42_31))
    if c32 == c38:
        if z32 > z38:
            ready.append((33, 39, North, v42_32_0, dcur_32, dae42_38, inc_ae42_38))
        elif z38 > z32:
            ready.append((39, 33, South, v42_38_2, dcur_38, dae42_32, inc_ae42_32))
    if c32 == c33:
        if z32 > z33:
            ready.append((33, 34, East, v42_32_1, dcur_32, dae42_33, inc_ae42_33))
        elif z33 > z32:
            ready.append((34, 33, West, v42_33_3, dcur_33, dae42_32, inc_ae42_32))
    if c33 == c39:
        if z33 > z39:
            ready.append((34, 40, North, v42_33_0, dcur_33, dae42_39, inc_ae42_39))
        elif z39 > z33:
            ready.append((40, 34, South, v42_39_2, dcur_39, dae42_33, inc_ae42_33))
    if c33 == c34:
        if z33 > z34:
            ready.append((34, 35, East, v42_33_1, dcur_33, dae42_34, inc_ae42_34))
        elif z34 > z33:
            ready.append((35, 34, West, v42_34_3, dcur_34, dae42_33, inc_ae42_33))
    if c34 == c40:
        if z34 > z40:
            ready.append((35, 41, North, v42_34_0, dcur_34, dae42_40, inc_ae42_40))
        elif z40 > z34:
            ready.append((41, 35, South, v42_40_2, dcur_40, dae42_34, inc_ae42_34))
    if c34 == c35:
        if z34 > z35:
            ready.append((35, 36, East, v42_34_1, dcur_34, dae42_35, inc_ae42_35))
        elif z35 > z34:
            ready.append((36, 35, West, v42_35_3, dcur_35, dae42_34, inc_ae42_34))
    if c35 == c41:
        if z35 > z41:
            ready.append((36, 42, North, v42_35_0, dcur_35, dae42_41, inc_ae42_41))
        elif z41 > z35:
            ready.append((42, 36, South, v42_41_2, dcur_41, dae42_35, inc_ae42_35))
    if c36 == c37:
        if z36 > z37:
            ready.append((37, 38, East, v42_36_1, dcur_36, dae42_37, inc_ae42_37))
        elif z37 > z36:
            ready.append((38, 37, West, v42_37_3, dcur_37, dae42_36, inc_ae42_36))
    if c37 == c38:
        if z37 > z38:
            ready.append((38, 39, East, v42_37_1, dcur_37, dae42_38, inc_ae42_38))
        elif z38 > z37:
            ready.append((39, 38, West, v42_38_3, dcur_38, dae42_37, inc_ae42_37))
    if c38 == c39:
        if z38 > z39:
            ready.append((39, 40, East, v42_38_1, dcur_38, dae42_39, inc_ae42_39))
        elif z39 > z38:
            ready.append((40, 39, West, v42_39_3, dcur_39, dae42_38, inc_ae42_38))
    if c39 == c40:
        if z39 > z40:
            ready.append((40, 41, East, v42_39_1, dcur_39, dae42_40, inc_ae42_40))
        elif z40 > z39:
            ready.append((41, 40, West, v42_40_3, dcur_40, dae42_39, inc_ae42_39))
    if c40 == c41:
        if z40 > z41:
            ready.append((41, 42, East, v42_40_1, dcur_40, dae42_41, inc_ae42_41))
        elif z41 > z40:
            ready.append((42, 41, West, v42_41_3, dcur_41, dae42_40, inc_ae42_40))

def uncover_block0(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(East)
    while get_pos_z() >= top:
        dig()
    z32 = get_pos_z() - bottom
    c32 = measure()
    if c32 == None:
        fix_nc(33, z32)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    init_ready_42(ready)
    return 4

def unc_5x6_1_3_1(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(East)
    while get_pos_z() >= top:
        dig()
    z2 = get_pos_z() - bottom
    c2 = measure()
    if c2 == None:
        fix_nc(3, z2)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    init_ready_42(ready)
    return 34

def unc_5x6_3_1_0(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    move(West)
    while get_pos_z() >= top:
        dig()
    z32 = get_pos_z() - bottom
    c32 = measure()
    if c32 == None:
        fix_nc(33, z32)
    move(West)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    init_ready_42(ready)
    return 2

def unc_5x6_3_1_1(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    move(West)
    while get_pos_z() >= top:
        dig()
    z2 = get_pos_z() - bottom
    c2 = measure()
    if c2 == None:
        fix_nc(3, z2)
    move(West)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    init_ready_42(ready)
    return 32

def unc_5x6_1_3_0(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(East)
    while get_pos_z() >= top:
        dig()
    z32 = get_pos_z() - bottom
    c32 = measure()
    if c32 == None:
        fix_nc(33, z32)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    init_ready_42(ready)
    return 4

def unc_5x7_1_3_1(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z37 = get_pos_z() - bottom
    c37 = measure()
    if c37 == None:
        fix_nc(38, z37)
    z36 = get_pos_z(West) - bottom
    c36 = measure(West)
    if c36 == None:
        fix_nc(37, z36)
    z38 = get_pos_z(East) - bottom
    c38 = measure(East)
    if c38 == None:
        fix_nc(39, z38)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(East)
    while get_pos_z() >= top:
        dig()
    z2 = get_pos_z() - bottom
    c2 = measure()
    if c2 == None:
        fix_nc(3, z2)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z39 = get_pos_z() - bottom
    c39 = measure()
    if c39 == None:
        fix_nc(40, z39)
    z38 = get_pos_z(West) - bottom
    c38 = measure(West)
    if c38 == None:
        fix_nc(39, z38)
    z40 = get_pos_z(East) - bottom
    c40 = measure(East)
    if c40 == None:
        fix_nc(41, z40)
    init_ready_42(ready)
    return 40

def unc_5x7_3_1_1(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z39 = get_pos_z() - bottom
    c39 = measure()
    if c39 == None:
        fix_nc(40, z39)
    z38 = get_pos_z(West) - bottom
    c38 = measure(West)
    if c38 == None:
        fix_nc(39, z38)
    z40 = get_pos_z(East) - bottom
    c40 = measure(East)
    if c40 == None:
        fix_nc(41, z40)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    move(West)
    while get_pos_z() >= top:
        dig()
    z2 = get_pos_z() - bottom
    c2 = measure()
    if c2 == None:
        fix_nc(3, z2)
    move(West)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z37 = get_pos_z() - bottom
    c37 = measure()
    if c37 == None:
        fix_nc(38, z37)
    z36 = get_pos_z(West) - bottom
    c36 = measure(West)
    if c36 == None:
        fix_nc(37, z36)
    z38 = get_pos_z(East) - bottom
    c38 = measure(East)
    if c38 == None:
        fix_nc(39, z38)
    init_ready_42(ready)
    return 38

def unc_6x5_1_4_0(top, bottom, ready):
    global c0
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
    z30 = 9999
    c30 = -34
    z31 = 9999
    c31 = -35
    z32 = 9999
    c32 = -36
    z33 = 9999
    c33 = -37
    z34 = 9999
    c34 = -38
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(East)
    while get_pos_z() >= top:
        dig()
    z26 = get_pos_z() - bottom
    c26 = measure()
    if c26 == None:
        fix_nc(27, z26)
    move(East)
    while get_pos_z() >= top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z28 = get_pos_z() - bottom
    c28 = measure()
    if c28 == None:
        fix_nc(29, z28)
    z27 = get_pos_z(West) - bottom
    c27 = measure(West)
    if c27 == None:
        fix_nc(28, z27)
    z29 = get_pos_z(East) - bottom
    c29 = measure(East)
    if c29 == None:
        fix_nc(30, z29)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z22 = get_pos_z() - bottom
    c22 = measure()
    if c22 == None:
        fix_nc(23, z22)
    z21 = get_pos_z(West) - bottom
    c21 = measure(West)
    if c21 == None:
        fix_nc(22, z21)
    z23 = get_pos_z(East) - bottom
    c23 = measure(East)
    if c23 == None:
        fix_nc(24, z23)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z16 = get_pos_z() - bottom
    c16 = measure()
    if c16 == None:
        fix_nc(17, z16)
    z15 = get_pos_z(West) - bottom
    c15 = measure(West)
    if c15 == None:
        fix_nc(16, z15)
    z17 = get_pos_z(East) - bottom
    c17 = measure(East)
    if c17 == None:
        fix_nc(18, z17)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z10 = get_pos_z() - bottom
    c10 = measure()
    if c10 == None:
        fix_nc(11, z10)
    z9 = get_pos_z(West) - bottom
    c9 = measure(West)
    if c9 == None:
        fix_nc(10, z9)
    z11 = get_pos_z(East) - bottom
    c11 = measure(East)
    if c11 == None:
        fix_nc(12, z11)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z4 = get_pos_z() - bottom
    c4 = measure()
    if c4 == None:
        fix_nc(5, z4)
    z3 = get_pos_z(West) - bottom
    c3 = measure(West)
    if c3 == None:
        fix_nc(4, z3)
    z5 = get_pos_z(East) - bottom
    c5 = measure(East)
    if c5 == None:
        fix_nc(6, z5)
    init_ready_42(ready)
    return 5

def unc_6x5_1_4_1(top, bottom, ready):
    global c0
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
    z30 = 9999
    c30 = -34
    z31 = 9999
    c31 = -35
    z32 = 9999
    c32 = -36
    z33 = 9999
    c33 = -37
    z34 = 9999
    c34 = -38
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(East)
    while get_pos_z() >= top:
        dig()
    z2 = get_pos_z() - bottom
    c2 = measure()
    if c2 == None:
        fix_nc(3, z2)
    move(East)
    while get_pos_z() >= top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z4 = get_pos_z() - bottom
    c4 = measure()
    if c4 == None:
        fix_nc(5, z4)
    z3 = get_pos_z(West) - bottom
    c3 = measure(West)
    if c3 == None:
        fix_nc(4, z3)
    z5 = get_pos_z(East) - bottom
    c5 = measure(East)
    if c5 == None:
        fix_nc(6, z5)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z10 = get_pos_z() - bottom
    c10 = measure()
    if c10 == None:
        fix_nc(11, z10)
    z9 = get_pos_z(West) - bottom
    c9 = measure(West)
    if c9 == None:
        fix_nc(10, z9)
    z11 = get_pos_z(East) - bottom
    c11 = measure(East)
    if c11 == None:
        fix_nc(12, z11)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z16 = get_pos_z() - bottom
    c16 = measure()
    if c16 == None:
        fix_nc(17, z16)
    z15 = get_pos_z(West) - bottom
    c15 = measure(West)
    if c15 == None:
        fix_nc(16, z15)
    z17 = get_pos_z(East) - bottom
    c17 = measure(East)
    if c17 == None:
        fix_nc(18, z17)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z22 = get_pos_z() - bottom
    c22 = measure()
    if c22 == None:
        fix_nc(23, z22)
    z21 = get_pos_z(West) - bottom
    c21 = measure(West)
    if c21 == None:
        fix_nc(22, z21)
    z23 = get_pos_z(East) - bottom
    c23 = measure(East)
    if c23 == None:
        fix_nc(24, z23)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z28 = get_pos_z() - bottom
    c28 = measure()
    if c28 == None:
        fix_nc(29, z28)
    z27 = get_pos_z(West) - bottom
    c27 = measure(West)
    if c27 == None:
        fix_nc(28, z27)
    z29 = get_pos_z(East) - bottom
    c29 = measure(East)
    if c29 == None:
        fix_nc(30, z29)
    init_ready_42(ready)
    return 29

def unc_6x5_4_1_0(top, bottom, ready):
    global c0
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
    z30 = 9999
    c30 = -34
    z31 = 9999
    c31 = -35
    z32 = 9999
    c32 = -36
    z33 = 9999
    c33 = -37
    z34 = 9999
    c34 = -38
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z4 = get_pos_z() - bottom
    c4 = measure()
    if c4 == None:
        fix_nc(5, z4)
    z3 = get_pos_z(West) - bottom
    c3 = measure(West)
    if c3 == None:
        fix_nc(4, z3)
    z5 = get_pos_z(East) - bottom
    c5 = measure(East)
    if c5 == None:
        fix_nc(6, z5)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z10 = get_pos_z() - bottom
    c10 = measure()
    if c10 == None:
        fix_nc(11, z10)
    z9 = get_pos_z(West) - bottom
    c9 = measure(West)
    if c9 == None:
        fix_nc(10, z9)
    z11 = get_pos_z(East) - bottom
    c11 = measure(East)
    if c11 == None:
        fix_nc(12, z11)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z16 = get_pos_z() - bottom
    c16 = measure()
    if c16 == None:
        fix_nc(17, z16)
    z15 = get_pos_z(West) - bottom
    c15 = measure(West)
    if c15 == None:
        fix_nc(16, z15)
    z17 = get_pos_z(East) - bottom
    c17 = measure(East)
    if c17 == None:
        fix_nc(18, z17)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z22 = get_pos_z() - bottom
    c22 = measure()
    if c22 == None:
        fix_nc(23, z22)
    z21 = get_pos_z(West) - bottom
    c21 = measure(West)
    if c21 == None:
        fix_nc(22, z21)
    z23 = get_pos_z(East) - bottom
    c23 = measure(East)
    if c23 == None:
        fix_nc(24, z23)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z28 = get_pos_z() - bottom
    c28 = measure()
    if c28 == None:
        fix_nc(29, z28)
    z27 = get_pos_z(West) - bottom
    c27 = measure(West)
    if c27 == None:
        fix_nc(28, z27)
    z29 = get_pos_z(East) - bottom
    c29 = measure(East)
    if c29 == None:
        fix_nc(30, z29)
    move(West)
    while get_pos_z() >= top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    move(West)
    while get_pos_z() >= top:
        dig()
    z26 = get_pos_z() - bottom
    c26 = measure()
    if c26 == None:
        fix_nc(27, z26)
    move(West)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    init_ready_42(ready)
    return 2

def unc_5x7_1_3_0(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z37 = get_pos_z() - bottom
    c37 = measure()
    if c37 == None:
        fix_nc(38, z37)
    z36 = get_pos_z(West) - bottom
    c36 = measure(West)
    if c36 == None:
        fix_nc(37, z36)
    z38 = get_pos_z(East) - bottom
    c38 = measure(East)
    if c38 == None:
        fix_nc(39, z38)
    move(East)
    while get_pos_z() >= top:
        dig()
    z38 = get_pos_z() - bottom
    c38 = measure()
    if c38 == None:
        fix_nc(39, z38)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z39 = get_pos_z() - bottom
    c39 = measure()
    if c39 == None:
        fix_nc(40, z39)
    z38 = get_pos_z(West) - bottom
    c38 = measure(West)
    if c38 == None:
        fix_nc(39, z38)
    z40 = get_pos_z(East) - bottom
    c40 = measure(East)
    if c40 == None:
        fix_nc(41, z40)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    init_ready_42(ready)
    return 4

def unc_6x5_4_1_1(top, bottom, ready):
    global c0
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
    z30 = 9999
    c30 = -34
    z31 = 9999
    c31 = -35
    z32 = 9999
    c32 = -36
    z33 = 9999
    c33 = -37
    z34 = 9999
    c34 = -38
    z35 = 9999
    c35 = -39
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z28 = get_pos_z() - bottom
    c28 = measure()
    if c28 == None:
        fix_nc(29, z28)
    z27 = get_pos_z(West) - bottom
    c27 = measure(West)
    if c27 == None:
        fix_nc(28, z27)
    z29 = get_pos_z(East) - bottom
    c29 = measure(East)
    if c29 == None:
        fix_nc(30, z29)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z22 = get_pos_z() - bottom
    c22 = measure()
    if c22 == None:
        fix_nc(23, z22)
    z21 = get_pos_z(West) - bottom
    c21 = measure(West)
    if c21 == None:
        fix_nc(22, z21)
    z23 = get_pos_z(East) - bottom
    c23 = measure(East)
    if c23 == None:
        fix_nc(24, z23)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z16 = get_pos_z() - bottom
    c16 = measure()
    if c16 == None:
        fix_nc(17, z16)
    z15 = get_pos_z(West) - bottom
    c15 = measure(West)
    if c15 == None:
        fix_nc(16, z15)
    z17 = get_pos_z(East) - bottom
    c17 = measure(East)
    if c17 == None:
        fix_nc(18, z17)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z10 = get_pos_z() - bottom
    c10 = measure()
    if c10 == None:
        fix_nc(11, z10)
    z9 = get_pos_z(West) - bottom
    c9 = measure(West)
    if c9 == None:
        fix_nc(10, z9)
    z11 = get_pos_z(East) - bottom
    c11 = measure(East)
    if c11 == None:
        fix_nc(12, z11)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z4 = get_pos_z() - bottom
    c4 = measure()
    if c4 == None:
        fix_nc(5, z4)
    z3 = get_pos_z(West) - bottom
    c3 = measure(West)
    if c3 == None:
        fix_nc(4, z3)
    z5 = get_pos_z(East) - bottom
    c5 = measure(East)
    if c5 == None:
        fix_nc(6, z5)
    move(West)
    while get_pos_z() >= top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    move(West)
    while get_pos_z() >= top:
        dig()
    z2 = get_pos_z() - bottom
    c2 = measure()
    if c2 == None:
        fix_nc(3, z2)
    move(West)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    init_ready_42(ready)
    return 26

def unc_5x7_3_1_0(top, bottom, ready):
    global c0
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
    z5 = 9999
    c5 = -9
    z11 = 9999
    c11 = -15
    z17 = 9999
    c17 = -21
    z23 = 9999
    c23 = -27
    z29 = 9999
    c29 = -33
    z35 = 9999
    c35 = -39
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    z2 = get_pos_z(West) - bottom
    c2 = measure(West)
    if c2 == None:
        fix_nc(3, z2)
    z4 = get_pos_z(East) - bottom
    c4 = measure(East)
    if c4 == None:
        fix_nc(5, z4)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z9 = get_pos_z() - bottom
    c9 = measure()
    if c9 == None:
        fix_nc(10, z9)
    z8 = get_pos_z(West) - bottom
    c8 = measure(West)
    if c8 == None:
        fix_nc(9, z8)
    z10 = get_pos_z(East) - bottom
    c10 = measure(East)
    if c10 == None:
        fix_nc(11, z10)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z15 = get_pos_z() - bottom
    c15 = measure()
    if c15 == None:
        fix_nc(16, z15)
    z14 = get_pos_z(West) - bottom
    c14 = measure(West)
    if c14 == None:
        fix_nc(15, z14)
    z16 = get_pos_z(East) - bottom
    c16 = measure(East)
    if c16 == None:
        fix_nc(17, z16)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z21 = get_pos_z() - bottom
    c21 = measure()
    if c21 == None:
        fix_nc(22, z21)
    z20 = get_pos_z(West) - bottom
    c20 = measure(West)
    if c20 == None:
        fix_nc(21, z20)
    z22 = get_pos_z(East) - bottom
    c22 = measure(East)
    if c22 == None:
        fix_nc(23, z22)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z27 = get_pos_z() - bottom
    c27 = measure()
    if c27 == None:
        fix_nc(28, z27)
    z26 = get_pos_z(West) - bottom
    c26 = measure(West)
    if c26 == None:
        fix_nc(27, z26)
    z28 = get_pos_z(East) - bottom
    c28 = measure(East)
    if c28 == None:
        fix_nc(29, z28)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    z32 = get_pos_z(West) - bottom
    c32 = measure(West)
    if c32 == None:
        fix_nc(33, z32)
    z34 = get_pos_z(East) - bottom
    c34 = measure(East)
    if c34 == None:
        fix_nc(35, z34)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z39 = get_pos_z() - bottom
    c39 = measure()
    if c39 == None:
        fix_nc(40, z39)
    z38 = get_pos_z(West) - bottom
    c38 = measure(West)
    if c38 == None:
        fix_nc(39, z38)
    z40 = get_pos_z(East) - bottom
    c40 = measure(East)
    if c40 == None:
        fix_nc(41, z40)
    move(West)
    while get_pos_z() >= top:
        dig()
    z38 = get_pos_z() - bottom
    c38 = measure()
    if c38 == None:
        fix_nc(39, z38)
    move(West)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z37 = get_pos_z() - bottom
    c37 = measure()
    if c37 == None:
        fix_nc(38, z37)
    z36 = get_pos_z(West) - bottom
    c36 = measure(West)
    if c36 == None:
        fix_nc(37, z36)
    z38 = get_pos_z(East) - bottom
    c38 = measure(East)
    if c38 == None:
        fix_nc(39, z38)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    init_ready_42(ready)
    return 2

def unc_6x6_1_4_0(top, bottom, ready):
    global c0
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
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(East)
    while get_pos_z() >= top:
        dig()
    z32 = get_pos_z() - bottom
    c32 = measure()
    if c32 == None:
        fix_nc(33, z32)
    move(East)
    while get_pos_z() >= top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z34 = get_pos_z() - bottom
    c34 = measure()
    if c34 == None:
        fix_nc(35, z34)
    z33 = get_pos_z(West) - bottom
    c33 = measure(West)
    if c33 == None:
        fix_nc(34, z33)
    z35 = get_pos_z(East) - bottom
    c35 = measure(East)
    if c35 == None:
        fix_nc(36, z35)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z28 = get_pos_z() - bottom
    c28 = measure()
    if c28 == None:
        fix_nc(29, z28)
    z27 = get_pos_z(West) - bottom
    c27 = measure(West)
    if c27 == None:
        fix_nc(28, z27)
    z29 = get_pos_z(East) - bottom
    c29 = measure(East)
    if c29 == None:
        fix_nc(30, z29)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z22 = get_pos_z() - bottom
    c22 = measure()
    if c22 == None:
        fix_nc(23, z22)
    z21 = get_pos_z(West) - bottom
    c21 = measure(West)
    if c21 == None:
        fix_nc(22, z21)
    z23 = get_pos_z(East) - bottom
    c23 = measure(East)
    if c23 == None:
        fix_nc(24, z23)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z16 = get_pos_z() - bottom
    c16 = measure()
    if c16 == None:
        fix_nc(17, z16)
    z15 = get_pos_z(West) - bottom
    c15 = measure(West)
    if c15 == None:
        fix_nc(16, z15)
    z17 = get_pos_z(East) - bottom
    c17 = measure(East)
    if c17 == None:
        fix_nc(18, z17)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z10 = get_pos_z() - bottom
    c10 = measure()
    if c10 == None:
        fix_nc(11, z10)
    z9 = get_pos_z(West) - bottom
    c9 = measure(West)
    if c9 == None:
        fix_nc(10, z9)
    z11 = get_pos_z(East) - bottom
    c11 = measure(East)
    if c11 == None:
        fix_nc(12, z11)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z4 = get_pos_z() - bottom
    c4 = measure()
    if c4 == None:
        fix_nc(5, z4)
    z3 = get_pos_z(West) - bottom
    c3 = measure(West)
    if c3 == None:
        fix_nc(4, z3)
    z5 = get_pos_z(East) - bottom
    c5 = measure(East)
    if c5 == None:
        fix_nc(6, z5)
    init_ready_42(ready)
    return 5

def unc_6x6_1_4_1(top, bottom, ready):
    global c0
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
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(East)
    while get_pos_z() >= top:
        dig()
    z2 = get_pos_z() - bottom
    c2 = measure()
    if c2 == None:
        fix_nc(3, z2)
    move(East)
    while get_pos_z() >= top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    move(East)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z4 = get_pos_z() - bottom
    c4 = measure()
    if c4 == None:
        fix_nc(5, z4)
    z3 = get_pos_z(West) - bottom
    c3 = measure(West)
    if c3 == None:
        fix_nc(4, z3)
    z5 = get_pos_z(East) - bottom
    c5 = measure(East)
    if c5 == None:
        fix_nc(6, z5)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z10 = get_pos_z() - bottom
    c10 = measure()
    if c10 == None:
        fix_nc(11, z10)
    z9 = get_pos_z(West) - bottom
    c9 = measure(West)
    if c9 == None:
        fix_nc(10, z9)
    z11 = get_pos_z(East) - bottom
    c11 = measure(East)
    if c11 == None:
        fix_nc(12, z11)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z16 = get_pos_z() - bottom
    c16 = measure()
    if c16 == None:
        fix_nc(17, z16)
    z15 = get_pos_z(West) - bottom
    c15 = measure(West)
    if c15 == None:
        fix_nc(16, z15)
    z17 = get_pos_z(East) - bottom
    c17 = measure(East)
    if c17 == None:
        fix_nc(18, z17)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z22 = get_pos_z() - bottom
    c22 = measure()
    if c22 == None:
        fix_nc(23, z22)
    z21 = get_pos_z(West) - bottom
    c21 = measure(West)
    if c21 == None:
        fix_nc(22, z21)
    z23 = get_pos_z(East) - bottom
    c23 = measure(East)
    if c23 == None:
        fix_nc(24, z23)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z28 = get_pos_z() - bottom
    c28 = measure()
    if c28 == None:
        fix_nc(29, z28)
    z27 = get_pos_z(West) - bottom
    c27 = measure(West)
    if c27 == None:
        fix_nc(28, z27)
    z29 = get_pos_z(East) - bottom
    c29 = measure(East)
    if c29 == None:
        fix_nc(30, z29)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z34 = get_pos_z() - bottom
    c34 = measure()
    if c34 == None:
        fix_nc(35, z34)
    z33 = get_pos_z(West) - bottom
    c33 = measure(West)
    if c33 == None:
        fix_nc(34, z33)
    z35 = get_pos_z(East) - bottom
    c35 = measure(East)
    if c35 == None:
        fix_nc(36, z35)
    init_ready_42(ready)
    return 35

def unc_6x6_4_1_0(top, bottom, ready):
    global c0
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
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z4 = get_pos_z() - bottom
    c4 = measure()
    if c4 == None:
        fix_nc(5, z4)
    z3 = get_pos_z(West) - bottom
    c3 = measure(West)
    if c3 == None:
        fix_nc(4, z3)
    z5 = get_pos_z(East) - bottom
    c5 = measure(East)
    if c5 == None:
        fix_nc(6, z5)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z10 = get_pos_z() - bottom
    c10 = measure()
    if c10 == None:
        fix_nc(11, z10)
    z9 = get_pos_z(West) - bottom
    c9 = measure(West)
    if c9 == None:
        fix_nc(10, z9)
    z11 = get_pos_z(East) - bottom
    c11 = measure(East)
    if c11 == None:
        fix_nc(12, z11)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z16 = get_pos_z() - bottom
    c16 = measure()
    if c16 == None:
        fix_nc(17, z16)
    z15 = get_pos_z(West) - bottom
    c15 = measure(West)
    if c15 == None:
        fix_nc(16, z15)
    z17 = get_pos_z(East) - bottom
    c17 = measure(East)
    if c17 == None:
        fix_nc(18, z17)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z22 = get_pos_z() - bottom
    c22 = measure()
    if c22 == None:
        fix_nc(23, z22)
    z21 = get_pos_z(West) - bottom
    c21 = measure(West)
    if c21 == None:
        fix_nc(22, z21)
    z23 = get_pos_z(East) - bottom
    c23 = measure(East)
    if c23 == None:
        fix_nc(24, z23)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z28 = get_pos_z() - bottom
    c28 = measure()
    if c28 == None:
        fix_nc(29, z28)
    z27 = get_pos_z(West) - bottom
    c27 = measure(West)
    if c27 == None:
        fix_nc(28, z27)
    z29 = get_pos_z(East) - bottom
    c29 = measure(East)
    if c29 == None:
        fix_nc(30, z29)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z34 = get_pos_z() - bottom
    c34 = measure()
    if c34 == None:
        fix_nc(35, z34)
    z33 = get_pos_z(West) - bottom
    c33 = measure(West)
    if c33 == None:
        fix_nc(34, z33)
    z35 = get_pos_z(East) - bottom
    c35 = measure(East)
    if c35 == None:
        fix_nc(36, z35)
    move(West)
    while get_pos_z() >= top:
        dig()
    z33 = get_pos_z() - bottom
    c33 = measure()
    if c33 == None:
        fix_nc(34, z33)
    move(West)
    while get_pos_z() >= top:
        dig()
    z32 = get_pos_z() - bottom
    c32 = measure()
    if c32 == None:
        fix_nc(33, z32)
    move(West)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    init_ready_42(ready)
    return 2

def unc_6x6_4_1_1(top, bottom, ready):
    global c0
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
    z36 = 9999
    c36 = -40
    z37 = 9999
    c37 = -41
    z38 = 9999
    c38 = -42
    z39 = 9999
    c39 = -43
    z40 = 9999
    c40 = -44
    z41 = 9999
    c41 = -45
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z34 = get_pos_z() - bottom
    c34 = measure()
    if c34 == None:
        fix_nc(35, z34)
    z33 = get_pos_z(West) - bottom
    c33 = measure(West)
    if c33 == None:
        fix_nc(34, z33)
    z35 = get_pos_z(East) - bottom
    c35 = measure(East)
    if c35 == None:
        fix_nc(36, z35)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z28 = get_pos_z() - bottom
    c28 = measure()
    if c28 == None:
        fix_nc(29, z28)
    z27 = get_pos_z(West) - bottom
    c27 = measure(West)
    if c27 == None:
        fix_nc(28, z27)
    z29 = get_pos_z(East) - bottom
    c29 = measure(East)
    if c29 == None:
        fix_nc(30, z29)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z22 = get_pos_z() - bottom
    c22 = measure()
    if c22 == None:
        fix_nc(23, z22)
    z21 = get_pos_z(West) - bottom
    c21 = measure(West)
    if c21 == None:
        fix_nc(22, z21)
    z23 = get_pos_z(East) - bottom
    c23 = measure(East)
    if c23 == None:
        fix_nc(24, z23)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z16 = get_pos_z() - bottom
    c16 = measure()
    if c16 == None:
        fix_nc(17, z16)
    z15 = get_pos_z(West) - bottom
    c15 = measure(West)
    if c15 == None:
        fix_nc(16, z15)
    z17 = get_pos_z(East) - bottom
    c17 = measure(East)
    if c17 == None:
        fix_nc(18, z17)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z10 = get_pos_z() - bottom
    c10 = measure()
    if c10 == None:
        fix_nc(11, z10)
    z9 = get_pos_z(West) - bottom
    c9 = measure(West)
    if c9 == None:
        fix_nc(10, z9)
    z11 = get_pos_z(East) - bottom
    c11 = measure(East)
    if c11 == None:
        fix_nc(12, z11)
    move(South)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z4 = get_pos_z() - bottom
    c4 = measure()
    if c4 == None:
        fix_nc(5, z4)
    z3 = get_pos_z(West) - bottom
    c3 = measure(West)
    if c3 == None:
        fix_nc(4, z3)
    z5 = get_pos_z(East) - bottom
    c5 = measure(East)
    if c5 == None:
        fix_nc(6, z5)
    move(West)
    while get_pos_z() >= top:
        dig()
    z3 = get_pos_z() - bottom
    c3 = measure()
    if c3 == None:
        fix_nc(4, z3)
    move(West)
    while get_pos_z() >= top:
        dig()
    z2 = get_pos_z() - bottom
    c2 = measure()
    if c2 == None:
        fix_nc(3, z2)
    move(West)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z1 = get_pos_z() - bottom
    c1 = measure()
    if c1 == None:
        fix_nc(2, z1)
    z0 = get_pos_z(West) - bottom
    c0 = measure(West)
    if c0 == None:
        fix_nc(1, z0)
    z2 = get_pos_z(East) - bottom
    c2 = measure(East)
    if c2 == None:
        fix_nc(3, z2)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z7 = get_pos_z() - bottom
    c7 = measure()
    if c7 == None:
        fix_nc(8, z7)
    z6 = get_pos_z(West) - bottom
    c6 = measure(West)
    if c6 == None:
        fix_nc(7, z6)
    z8 = get_pos_z(East) - bottom
    c8 = measure(East)
    if c8 == None:
        fix_nc(9, z8)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z13 = get_pos_z() - bottom
    c13 = measure()
    if c13 == None:
        fix_nc(14, z13)
    z12 = get_pos_z(West) - bottom
    c12 = measure(West)
    if c12 == None:
        fix_nc(13, z12)
    z14 = get_pos_z(East) - bottom
    c14 = measure(East)
    if c14 == None:
        fix_nc(15, z14)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z19 = get_pos_z() - bottom
    c19 = measure()
    if c19 == None:
        fix_nc(20, z19)
    z18 = get_pos_z(West) - bottom
    c18 = measure(West)
    if c18 == None:
        fix_nc(19, z18)
    z20 = get_pos_z(East) - bottom
    c20 = measure(East)
    if c20 == None:
        fix_nc(21, z20)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z25 = get_pos_z() - bottom
    c25 = measure()
    if c25 == None:
        fix_nc(26, z25)
    z24 = get_pos_z(West) - bottom
    c24 = measure(West)
    if c24 == None:
        fix_nc(25, z24)
    z26 = get_pos_z(East) - bottom
    c26 = measure(East)
    if c26 == None:
        fix_nc(27, z26)
    move(North)
    while get_pos_z() >= top:
        dig()
    if get_pos_z(West) > top:
        dig()
    elif get_pos_z(East) > top:
        dig()
    z31 = get_pos_z() - bottom
    c31 = measure()
    if c31 == None:
        fix_nc(32, z31)
    z30 = get_pos_z(West) - bottom
    c30 = measure(West)
    if c30 == None:
        fix_nc(31, z30)
    z32 = get_pos_z(East) - bottom
    c32 = measure(East)
    if c32 == None:
        fix_nc(33, z32)
    init_ready_42(ready)
    return 32


def get_world_tables():
    return (
        (w_0, w_1, w_2, w_3, w_4, w_5, w_6, w_7, w_8, w_9, w_10, w_11, w_12, w_13, w_14, w_15, w_16, w_17, w_18, w_19, w_20, w_21, w_22, w_23, w_24, w_25, w_26, w_27, w_28, w_29, w_30, w_31),
        (uncover_block0, unc_5x6_1_3_1, unc_5x6_3_1_0, unc_5x6_3_1_1, unc_5x6_1_3_0, unc_5x6_1_3_0, unc_5x6_1_3_1, unc_5x6_3_1_0, unc_5x7_1_3_1, unc_5x6_3_1_1, unc_5x6_3_1_0, unc_5x7_3_1_1, unc_6x5_1_4_0, unc_5x6_1_3_0, unc_6x5_1_4_1, unc_6x5_4_1_0, unc_5x7_1_3_0, unc_5x7_1_3_1, unc_6x5_4_1_1, unc_5x6_3_1_0, unc_5x7_3_1_1, unc_5x7_3_1_0, unc_6x5_1_4_0, unc_6x5_1_4_1, unc_6x5_4_1_0, unc_5x7_1_3_0, unc_6x5_4_1_1, unc_5x7_3_1_0, unc_6x6_1_4_0, unc_6x6_1_4_1, unc_6x6_4_1_0, unc_6x6_4_1_1),
    )

def get_slot_blocks():
    return (
        (31, 1, 3, 5, 7, 10, 21, 23, 26, 27, 29, 17, 19, 15, 13, 11),
        (30, 0, 2, 4, 6, 9, 20, 22, 24, 25, 28, 16, 18, 14, 12, 8),
    )


def get_tables_42():
    return (
        (
            None,
            (None, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_p5_p0, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_p5_p1, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_p5_p2, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_p4_p3, d_p5_p3, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4, d_p4_p4, d_p5_p4, d_p0_p5, d_p1_p5, d_p2_p5, d_p3_p5, d_p4_p5, d_p5_p5, d_p0_p6, d_p1_p6, d_p2_p6, d_p3_p6, d_p4_p6, d_p5_p6),
            (None, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_p4_p3, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4, d_p4_p4, d_m1_p5, d_p0_p5, d_p1_p5, d_p2_p5, d_p3_p5, d_p4_p5, d_m1_p6, d_p0_p6, d_p1_p6, d_p2_p6, d_p3_p6, d_p4_p6),
            (None, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4, d_m2_p5, d_m1_p5, d_p0_p5, d_p1_p5, d_p2_p5, d_p3_p5, d_m2_p6, d_m1_p6, d_p0_p6, d_p1_p6, d_p2_p6, d_p3_p6),
            (None, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4, d_m3_p5, d_m2_p5, d_m1_p5, d_p0_p5, d_p1_p5, d_p2_p5, d_m3_p6, d_m2_p6, d_m1_p6, d_p0_p6, d_p1_p6, d_p2_p6),
            (None, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_m4_p3, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_m4_p4, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4, d_m4_p5, d_m3_p5, d_m2_p5, d_m1_p5, d_p0_p5, d_p1_p5, d_m4_p6, d_m3_p6, d_m2_p6, d_m1_p6, d_p0_p6, d_p1_p6),
            (None, d_m5_p0, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_m5_p1, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_m5_p2, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_m5_p3, d_m4_p3, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_m5_p4, d_m4_p4, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4, d_m5_p5, d_m4_p5, d_m3_p5, d_m2_p5, d_m1_p5, d_p0_p5, d_m5_p6, d_m4_p6, d_m3_p6, d_m2_p6, d_m1_p6, d_p0_p6),
            (None, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_p5_m1, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_p5_p0, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_p5_p1, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_p5_p2, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_p4_p3, d_p5_p3, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4, d_p4_p4, d_p5_p4, d_p0_p5, d_p1_p5, d_p2_p5, d_p3_p5, d_p4_p5, d_p5_p5),
            (None, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_p4_p3, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4, d_p4_p4, d_m1_p5, d_p0_p5, d_p1_p5, d_p2_p5, d_p3_p5, d_p4_p5),
            (None, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4, d_m2_p5, d_m1_p5, d_p0_p5, d_p1_p5, d_p2_p5, d_p3_p5),
            (None, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4, d_m3_p5, d_m2_p5, d_m1_p5, d_p0_p5, d_p1_p5, d_p2_p5),
            (None, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_m4_p3, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_m4_p4, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4, d_m4_p5, d_m3_p5, d_m2_p5, d_m1_p5, d_p0_p5, d_p1_p5),
            (None, d_m5_m1, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_m5_p0, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_m5_p1, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_m5_p2, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_m5_p3, d_m4_p3, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_m5_p4, d_m4_p4, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4, d_m5_p5, d_m4_p5, d_m3_p5, d_m2_p5, d_m1_p5, d_p0_p5),
            (None, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_p5_m2, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_p5_m1, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_p5_p0, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_p5_p1, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_p5_p2, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_p4_p3, d_p5_p3, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4, d_p4_p4, d_p5_p4),
            (None, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_p4_p3, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4, d_p4_p4),
            (None, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4, d_p3_p4),
            (None, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4, d_p2_p4),
            (None, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_m4_p3, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_m4_p4, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4, d_p1_p4),
            (None, d_m5_m2, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_m5_m1, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_m5_p0, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_m5_p1, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_m5_p2, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_m5_p3, d_m4_p3, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_m5_p4, d_m4_p4, d_m3_p4, d_m2_p4, d_m1_p4, d_p0_p4),
            (None, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_p4_m3, d_p5_m3, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_p5_m2, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_p5_m1, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_p5_p0, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_p5_p1, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_p5_p2, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_p4_p3, d_p5_p3),
            (None, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_p4_m3, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3, d_p4_p3),
            (None, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3, d_p3_p3),
            (None, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3, d_p2_p3),
            (None, d_m4_m3, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_m4_p3, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3, d_p1_p3),
            (None, d_m5_m3, d_m4_m3, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_m5_m2, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_m5_m1, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_m5_p0, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_m5_p1, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_m5_p2, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_m5_p3, d_m4_p3, d_m3_p3, d_m2_p3, d_m1_p3, d_p0_p3),
            (None, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_p4_m4, d_p5_m4, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_p4_m3, d_p5_m3, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_p5_m2, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_p5_m1, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_p5_p0, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_p5_p1, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2, d_p5_p2),
            (None, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_p4_m4, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_p4_m3, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2, d_p4_p2),
            (None, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2, d_p3_p2),
            (None, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2, d_p2_p2),
            (None, d_m4_m4, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_m4_m3, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2, d_p1_p2),
            (None, d_m5_m4, d_m4_m4, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_m5_m3, d_m4_m3, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_m5_m2, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_m5_m1, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_m5_p0, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_m5_p1, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_m5_p2, d_m4_p2, d_m3_p2, d_m2_p2, d_m1_p2, d_p0_p2),
            (None, d_p0_m5, d_p1_m5, d_p2_m5, d_p3_m5, d_p4_m5, d_p5_m5, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_p4_m4, d_p5_m4, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_p4_m3, d_p5_m3, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_p5_m2, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_p5_m1, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_p5_p0, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1, d_p5_p1),
            (None, d_m1_m5, d_p0_m5, d_p1_m5, d_p2_m5, d_p3_m5, d_p4_m5, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_p4_m4, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_p4_m3, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1, d_p4_p1),
            (None, d_m2_m5, d_m1_m5, d_p0_m5, d_p1_m5, d_p2_m5, d_p3_m5, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1, d_p3_p1),
            (None, d_m3_m5, d_m2_m5, d_m1_m5, d_p0_m5, d_p1_m5, d_p2_m5, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1, d_p2_p1),
            (None, d_m4_m5, d_m3_m5, d_m2_m5, d_m1_m5, d_p0_m5, d_p1_m5, d_m4_m4, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_m4_m3, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1, d_p1_p1),
            (None, d_m5_m5, d_m4_m5, d_m3_m5, d_m2_m5, d_m1_m5, d_p0_m5, d_m5_m4, d_m4_m4, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_m5_m3, d_m4_m3, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_m5_m2, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_m5_m1, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_m5_p0, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_m5_p1, d_m4_p1, d_m3_p1, d_m2_p1, d_m1_p1, d_p0_p1),
            (None, d_p0_m6, d_p1_m6, d_p2_m6, d_p3_m6, d_p4_m6, d_p5_m6, d_p0_m5, d_p1_m5, d_p2_m5, d_p3_m5, d_p4_m5, d_p5_m5, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_p4_m4, d_p5_m4, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_p4_m3, d_p5_m3, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_p5_m2, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_p5_m1, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0, d_p5_p0),
            (None, d_m1_m6, d_p0_m6, d_p1_m6, d_p2_m6, d_p3_m6, d_p4_m6, d_m1_m5, d_p0_m5, d_p1_m5, d_p2_m5, d_p3_m5, d_p4_m5, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_p4_m4, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_p4_m3, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_p4_m2, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_p4_m1, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0, d_p4_p0),
            (None, d_m2_m6, d_m1_m6, d_p0_m6, d_p1_m6, d_p2_m6, d_p3_m6, d_m2_m5, d_m1_m5, d_p0_m5, d_p1_m5, d_p2_m5, d_p3_m5, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_p3_m4, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_p3_m3, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_p3_m2, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_p3_m1, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0, d_p3_p0),
            (None, d_m3_m6, d_m2_m6, d_m1_m6, d_p0_m6, d_p1_m6, d_p2_m6, d_m3_m5, d_m2_m5, d_m1_m5, d_p0_m5, d_p1_m5, d_p2_m5, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_p2_m4, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_p2_m3, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_p2_m2, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_p2_m1, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0, d_p2_p0),
            (None, d_m4_m6, d_m3_m6, d_m2_m6, d_m1_m6, d_p0_m6, d_p1_m6, d_m4_m5, d_m3_m5, d_m2_m5, d_m1_m5, d_p0_m5, d_p1_m5, d_m4_m4, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_p1_m4, d_m4_m3, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_p1_m3, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_p1_m2, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_p1_m1, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0, d_p1_p0),
            (None, d_m5_m6, d_m4_m6, d_m3_m6, d_m2_m6, d_m1_m6, d_p0_m6, d_m5_m5, d_m4_m5, d_m3_m5, d_m2_m5, d_m1_m5, d_p0_m5, d_m5_m4, d_m4_m4, d_m3_m4, d_m2_m4, d_m1_m4, d_p0_m4, d_m5_m3, d_m4_m3, d_m3_m3, d_m2_m3, d_m1_m3, d_p0_m3, d_m5_m2, d_m4_m2, d_m3_m2, d_m2_m2, d_m1_m2, d_p0_m2, d_m5_m1, d_m4_m1, d_m3_m1, d_m2_m1, d_m1_m1, d_p0_m1, d_m5_p0, d_m4_p0, d_m3_p0, d_m2_p0, d_m1_p0, d_p0_p0),
        ),
        (
            None,
            (0, 0, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 6, 2, 3, 4, 5, 6, 7, 3, 4, 5, 6, 7, 8, 4, 5, 6, 7, 8, 9, 5, 6, 7, 8, 9, 10),
            (0, 0, 0, 0, 1, 2, 3, 1, 0, 1, 2, 3, 4, 2, 1, 2, 3, 4, 5, 3, 2, 3, 4, 5, 6, 4, 3, 4, 5, 6, 7, 5, 4, 5, 6, 7, 8, 6, 5, 6, 7, 8, 9),
            (0, 1, 0, 0, 0, 1, 2, 2, 1, 0, 1, 2, 3, 3, 2, 1, 2, 3, 4, 4, 3, 2, 3, 4, 5, 5, 4, 3, 4, 5, 6, 6, 5, 4, 5, 6, 7, 7, 6, 5, 6, 7, 8),
            (0, 2, 1, 0, 0, 0, 1, 3, 2, 1, 0, 1, 2, 4, 3, 2, 1, 2, 3, 5, 4, 3, 2, 3, 4, 6, 5, 4, 3, 4, 5, 7, 6, 5, 4, 5, 6, 8, 7, 6, 5, 6, 7),
            (0, 3, 2, 1, 0, 0, 0, 4, 3, 2, 1, 0, 1, 5, 4, 3, 2, 1, 2, 6, 5, 4, 3, 2, 3, 7, 6, 5, 4, 3, 4, 8, 7, 6, 5, 4, 5, 9, 8, 7, 6, 5, 6),
            (0, 4, 3, 2, 1, 0, 0, 5, 4, 3, 2, 1, 0, 6, 5, 4, 3, 2, 1, 7, 6, 5, 4, 3, 2, 8, 7, 6, 5, 4, 3, 9, 8, 7, 6, 5, 4, 10, 9, 8, 7, 6, 5),
            (0, 0, 1, 2, 3, 4, 5, 0, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 6, 2, 3, 4, 5, 6, 7, 3, 4, 5, 6, 7, 8, 4, 5, 6, 7, 8, 9),
            (0, 1, 0, 1, 2, 3, 4, 0, 0, 0, 1, 2, 3, 1, 0, 1, 2, 3, 4, 2, 1, 2, 3, 4, 5, 3, 2, 3, 4, 5, 6, 4, 3, 4, 5, 6, 7, 5, 4, 5, 6, 7, 8),
            (0, 2, 1, 0, 1, 2, 3, 1, 0, 0, 0, 1, 2, 2, 1, 0, 1, 2, 3, 3, 2, 1, 2, 3, 4, 4, 3, 2, 3, 4, 5, 5, 4, 3, 4, 5, 6, 6, 5, 4, 5, 6, 7),
            (0, 3, 2, 1, 0, 1, 2, 2, 1, 0, 0, 0, 1, 3, 2, 1, 0, 1, 2, 4, 3, 2, 1, 2, 3, 5, 4, 3, 2, 3, 4, 6, 5, 4, 3, 4, 5, 7, 6, 5, 4, 5, 6),
            (0, 4, 3, 2, 1, 0, 1, 3, 2, 1, 0, 0, 0, 4, 3, 2, 1, 0, 1, 5, 4, 3, 2, 1, 2, 6, 5, 4, 3, 2, 3, 7, 6, 5, 4, 3, 4, 8, 7, 6, 5, 4, 5),
            (0, 5, 4, 3, 2, 1, 0, 4, 3, 2, 1, 0, 0, 5, 4, 3, 2, 1, 0, 6, 5, 4, 3, 2, 1, 7, 6, 5, 4, 3, 2, 8, 7, 6, 5, 4, 3, 9, 8, 7, 6, 5, 4),
            (0, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 0, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 6, 2, 3, 4, 5, 6, 7, 3, 4, 5, 6, 7, 8),
            (0, 2, 1, 2, 3, 4, 5, 1, 0, 1, 2, 3, 4, 0, 0, 0, 1, 2, 3, 1, 0, 1, 2, 3, 4, 2, 1, 2, 3, 4, 5, 3, 2, 3, 4, 5, 6, 4, 3, 4, 5, 6, 7),
            (0, 3, 2, 1, 2, 3, 4, 2, 1, 0, 1, 2, 3, 1, 0, 0, 0, 1, 2, 2, 1, 0, 1, 2, 3, 3, 2, 1, 2, 3, 4, 4, 3, 2, 3, 4, 5, 5, 4, 3, 4, 5, 6),
            (0, 4, 3, 2, 1, 2, 3, 3, 2, 1, 0, 1, 2, 2, 1, 0, 0, 0, 1, 3, 2, 1, 0, 1, 2, 4, 3, 2, 1, 2, 3, 5, 4, 3, 2, 3, 4, 6, 5, 4, 3, 4, 5),
            (0, 5, 4, 3, 2, 1, 2, 4, 3, 2, 1, 0, 1, 3, 2, 1, 0, 0, 0, 4, 3, 2, 1, 0, 1, 5, 4, 3, 2, 1, 2, 6, 5, 4, 3, 2, 3, 7, 6, 5, 4, 3, 4),
            (0, 6, 5, 4, 3, 2, 1, 5, 4, 3, 2, 1, 0, 4, 3, 2, 1, 0, 0, 5, 4, 3, 2, 1, 0, 6, 5, 4, 3, 2, 1, 7, 6, 5, 4, 3, 2, 8, 7, 6, 5, 4, 3),
            (0, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 0, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 6, 2, 3, 4, 5, 6, 7),
            (0, 3, 2, 3, 4, 5, 6, 2, 1, 2, 3, 4, 5, 1, 0, 1, 2, 3, 4, 0, 0, 0, 1, 2, 3, 1, 0, 1, 2, 3, 4, 2, 1, 2, 3, 4, 5, 3, 2, 3, 4, 5, 6),
            (0, 4, 3, 2, 3, 4, 5, 3, 2, 1, 2, 3, 4, 2, 1, 0, 1, 2, 3, 1, 0, 0, 0, 1, 2, 2, 1, 0, 1, 2, 3, 3, 2, 1, 2, 3, 4, 4, 3, 2, 3, 4, 5),
            (0, 5, 4, 3, 2, 3, 4, 4, 3, 2, 1, 2, 3, 3, 2, 1, 0, 1, 2, 2, 1, 0, 0, 0, 1, 3, 2, 1, 0, 1, 2, 4, 3, 2, 1, 2, 3, 5, 4, 3, 2, 3, 4),
            (0, 6, 5, 4, 3, 2, 3, 5, 4, 3, 2, 1, 2, 4, 3, 2, 1, 0, 1, 3, 2, 1, 0, 0, 0, 4, 3, 2, 1, 0, 1, 5, 4, 3, 2, 1, 2, 6, 5, 4, 3, 2, 3),
            (0, 7, 6, 5, 4, 3, 2, 6, 5, 4, 3, 2, 1, 5, 4, 3, 2, 1, 0, 4, 3, 2, 1, 0, 0, 5, 4, 3, 2, 1, 0, 6, 5, 4, 3, 2, 1, 7, 6, 5, 4, 3, 2),
            (0, 3, 4, 5, 6, 7, 8, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 0, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 6),
            (0, 4, 3, 4, 5, 6, 7, 3, 2, 3, 4, 5, 6, 2, 1, 2, 3, 4, 5, 1, 0, 1, 2, 3, 4, 0, 0, 0, 1, 2, 3, 1, 0, 1, 2, 3, 4, 2, 1, 2, 3, 4, 5),
            (0, 5, 4, 3, 4, 5, 6, 4, 3, 2, 3, 4, 5, 3, 2, 1, 2, 3, 4, 2, 1, 0, 1, 2, 3, 1, 0, 0, 0, 1, 2, 2, 1, 0, 1, 2, 3, 3, 2, 1, 2, 3, 4),
            (0, 6, 5, 4, 3, 4, 5, 5, 4, 3, 2, 3, 4, 4, 3, 2, 1, 2, 3, 3, 2, 1, 0, 1, 2, 2, 1, 0, 0, 0, 1, 3, 2, 1, 0, 1, 2, 4, 3, 2, 1, 2, 3),
            (0, 7, 6, 5, 4, 3, 4, 6, 5, 4, 3, 2, 3, 5, 4, 3, 2, 1, 2, 4, 3, 2, 1, 0, 1, 3, 2, 1, 0, 0, 0, 4, 3, 2, 1, 0, 1, 5, 4, 3, 2, 1, 2),
            (0, 8, 7, 6, 5, 4, 3, 7, 6, 5, 4, 3, 2, 6, 5, 4, 3, 2, 1, 5, 4, 3, 2, 1, 0, 4, 3, 2, 1, 0, 0, 5, 4, 3, 2, 1, 0, 6, 5, 4, 3, 2, 1),
            (0, 4, 5, 6, 7, 8, 9, 3, 4, 5, 6, 7, 8, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 0, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 5),
            (0, 5, 4, 5, 6, 7, 8, 4, 3, 4, 5, 6, 7, 3, 2, 3, 4, 5, 6, 2, 1, 2, 3, 4, 5, 1, 0, 1, 2, 3, 4, 0, 0, 0, 1, 2, 3, 1, 0, 1, 2, 3, 4),
            (0, 6, 5, 4, 5, 6, 7, 5, 4, 3, 4, 5, 6, 4, 3, 2, 3, 4, 5, 3, 2, 1, 2, 3, 4, 2, 1, 0, 1, 2, 3, 1, 0, 0, 0, 1, 2, 2, 1, 0, 1, 2, 3),
            (0, 7, 6, 5, 4, 5, 6, 6, 5, 4, 3, 4, 5, 5, 4, 3, 2, 3, 4, 4, 3, 2, 1, 2, 3, 3, 2, 1, 0, 1, 2, 2, 1, 0, 0, 0, 1, 3, 2, 1, 0, 1, 2),
            (0, 8, 7, 6, 5, 4, 5, 7, 6, 5, 4, 3, 4, 6, 5, 4, 3, 2, 3, 5, 4, 3, 2, 1, 2, 4, 3, 2, 1, 0, 1, 3, 2, 1, 0, 0, 0, 4, 3, 2, 1, 0, 1),
            (0, 9, 8, 7, 6, 5, 4, 8, 7, 6, 5, 4, 3, 7, 6, 5, 4, 3, 2, 6, 5, 4, 3, 2, 1, 5, 4, 3, 2, 1, 0, 4, 3, 2, 1, 0, 0, 5, 4, 3, 2, 1, 0),
            (0, 5, 6, 7, 8, 9, 10, 4, 5, 6, 7, 8, 9, 3, 4, 5, 6, 7, 8, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 0, 0, 1, 2, 3, 4),
            (0, 6, 5, 6, 7, 8, 9, 5, 4, 5, 6, 7, 8, 4, 3, 4, 5, 6, 7, 3, 2, 3, 4, 5, 6, 2, 1, 2, 3, 4, 5, 1, 0, 1, 2, 3, 4, 0, 0, 0, 1, 2, 3),
            (0, 7, 6, 5, 6, 7, 8, 6, 5, 4, 5, 6, 7, 5, 4, 3, 4, 5, 6, 4, 3, 2, 3, 4, 5, 3, 2, 1, 2, 3, 4, 2, 1, 0, 1, 2, 3, 1, 0, 0, 0, 1, 2),
            (0, 8, 7, 6, 5, 6, 7, 7, 6, 5, 4, 5, 6, 6, 5, 4, 3, 4, 5, 5, 4, 3, 2, 3, 4, 4, 3, 2, 1, 2, 3, 3, 2, 1, 0, 1, 2, 2, 1, 0, 0, 0, 1),
            (0, 9, 8, 7, 6, 5, 6, 8, 7, 6, 5, 4, 5, 7, 6, 5, 4, 3, 4, 6, 5, 4, 3, 2, 3, 5, 4, 3, 2, 1, 2, 4, 3, 2, 1, 0, 1, 3, 2, 1, 0, 0, 0),
            (0, 10, 9, 8, 7, 6, 5, 9, 8, 7, 6, 5, 4, 8, 7, 6, 5, 4, 3, 7, 6, 5, 4, 3, 2, 6, 5, 4, 3, 2, 1, 5, 4, 3, 2, 1, 0, 4, 3, 2, 1, 0, 0),
        ),
        (
            None,
            (7, 2),
            (8, 3, 1),
            (9, 4, 2),
            (10, 5, 3),
            (11, 6, 4),
            (12, 5),
            (13, 8, 1),
            (14, 9, 2, 7),
            (15, 10, 3, 8),
            (16, 11, 4, 9),
            (17, 12, 5, 10),
            (18, 6, 11),
            (19, 14, 7),
            (20, 15, 8, 13),
            (21, 16, 9, 14),
            (22, 17, 10, 15),
            (23, 18, 11, 16),
            (24, 12, 17),
            (25, 20, 13),
            (26, 21, 14, 19),
            (27, 22, 15, 20),
            (28, 23, 16, 21),
            (29, 24, 17, 22),
            (30, 18, 23),
            (31, 26, 19),
            (32, 27, 20, 25),
            (33, 28, 21, 26),
            (34, 29, 22, 27),
            (35, 30, 23, 28),
            (36, 24, 29),
            (37, 32, 25),
            (38, 33, 26, 31),
            (39, 34, 27, 32),
            (40, 35, 28, 33),
            (41, 36, 29, 34),
            (42, 30, 35),
            (38, 31),
            (39, 32, 37),
            (40, 33, 38),
            (41, 34, 39),
            (42, 35, 40),
            (36, 41),
        ),
        (None, db42_0, db42_1, db42_2, db42_3, db42_4, db42_5, db42_6, db42_7, db42_8, db42_9, db42_10, db42_11, db42_12, db42_13, db42_14, db42_15, db42_16, db42_17, db42_18, db42_19, db42_20, db42_21, db42_22, db42_23, db42_24, db42_25, db42_26, db42_27, db42_28, db42_29, db42_30, db42_31, db42_32, db42_33, db42_34, db42_35, db42_36, db42_37, db42_38, db42_39, db42_40, db42_41),
        (None, r1bf42_0, r1bf42_1, r1bf42_2, r1bf42_3, r1bf42_4, r1bf42_5, r1bf42_6, r1bf42_7, r1bf42_8, r1bf42_9, r1bf42_10, r1bf42_11, r1bf42_12, r1bf42_13, r1bf42_14, r1bf42_15, r1bf42_16, r1bf42_17, r1bf42_18, r1bf42_19, r1bf42_20, r1bf42_21, r1bf42_22, r1bf42_23, r1bf42_24, r1bf42_25, r1bf42_26, r1bf42_27, r1bf42_28, r1bf42_29, r1bf42_30, r1bf42_31, r1bf42_32, r1bf42_33, r1bf42_34, r1bf42_35, r1bf42_36, r1bf42_37, r1bf42_38, r1bf42_39, r1bf42_40, r1bf42_41),
        (None, stk42_0, stk42_1, stk42_2, stk42_3, stk42_4, stk42_5, stk42_6, stk42_7, stk42_8, stk42_9, stk42_10, stk42_11, stk42_12, stk42_13, stk42_14, stk42_15, stk42_16, stk42_17, stk42_18, stk42_19, stk42_20, stk42_21, stk42_22, stk42_23, stk42_24, stk42_25, stk42_26, stk42_27, stk42_28, stk42_29, stk42_30, stk42_31, stk42_32, stk42_33, stk42_34, stk42_35, stk42_36, stk42_37, stk42_38, stk42_39, stk42_40, stk42_41),
    )


if __name__ == "__main__":
    lb_mushrooms()
