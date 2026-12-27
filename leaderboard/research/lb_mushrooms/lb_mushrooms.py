from __builtins__ import *
# 完整轮时间：1:13.256（2026-12-28 v14 Rust 随机 30+30 轮均值，固定与留出 39/40 胜，C# 种子 1 净产 240000）。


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
            # Strict K=7 Live Yield-Gated Pacing (~34,286/field, unlocked by interior-gravity high-z stack + Ring-2/3 bf!)
            if rem_mush <= 36500:
                fgoal = goal
                check_goal = True
                base_bud = 15.0
            else:
                k_left = (rem_mush + 34299) // 34300
                need = (rem_mush + k_left - 1) // k_left
                fgoal = cur_mush + need
                check_goal = False
                base_bud = 14.00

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
                    clear()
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
            clear()
            return


def launch_pair(slot, top, deadline, check_goal, fgoal, is_d0):
    b_self, b_part, threshold, route, step, unc_a, unc_b = SEAMS[slot]
    bottom = top - 6
    if top <= threshold:
        cutoff = get_time() + 2
        def assist():
            route()
            while True:
                z = get_pos_z()
                if z < top or get_time() >= cutoff:
                    break
                if (z - top) % 2:
                    dig()
            move(step)
            run_block(unc_b, top, bottom, deadline, check_goal, fgoal, False)
        spawn_drone(assist)
        route()
        while True:
            z = get_pos_z()
            if z <= top or get_time() >= cutoff + 0.02:
                break
            if not (z - top) % 2:
                dig()
        run_block(unc_a, top, bottom, deadline, check_goal, fgoal, is_d0)
        return
    def partner():
        work_block(b_part, top, bottom, deadline, check_goal, fgoal, False)
    spawn_drone(partner)
    work_block(b_self, top, bottom, deadline, check_goal, fgoal, is_d0)


def jh_rock_r(slot, target_z, check_goal, fgoal):
    if not target_z:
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
            launch_pair(slot, top, get_time() + 16.0, check_goal, fgoal, False)
            return
    if get_ground_type() == Grounds.Mushroom:
        top = get_pos_z()
        stop_z = top - 5
        while get_ground_type() == Grounds.Mushroom:
            if get_pos_z() <= stop_z:
                break
        if get_ground_type() != Grounds.Mushroom:
            return
        launch_pair(slot, top, get_time() + 16.0, check_goal, fgoal, False)
        return
    dig()
    if get_ground_type() != Grounds.Mushroom:
        return
    top = get_pos_z() + 5
    launch_pair(slot, top, get_time() + 16.0, check_goal, fgoal, False)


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
        launch_pair(slot, top, get_time() + 16.0, check_goal, fgoal, False)


def mk_jh_r(slot, span, check_goal, fgoal):
    def child():
        jh_spawn_recycled(slot, span, check_goal, fgoal)
    return child


def mk_jh_std(slot, span):
    def child():
        jh_spawn_std(slot, span)
    return child


def mk_sw_std(lo, span, top, bottom, deadline, check_goal, fgoal):
    def child():
        spawn_workers_std(lo, span, top, bottom, deadline, check_goal, fgoal)
    return child


def jh_spawn_recycled(slot, span, check_goal, fgoal):
    while span > 1:
        half = span // 2
        right_slot = slot + half
        right_span = span - half
        spawn_drone(mk_jh_r(right_slot, right_span, check_goal, fgoal))
        span = half
    if not slot:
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
    if not target_z:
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
        spawn_drone(mk_jh_std(right_slot, right_span))
        span = half
    if not slot:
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
        ch = mk_sw_std(right_lo, right_span, top, bottom, deadline, check_goal, fgoal)
        while spawn_drone(ch) == None:
            continue
        span = half
    work_block(lo, top, bottom, deadline, check_goal, fgoal, not lo)


def pair_loop_d0(cur, ready, deadline, fgoal, routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn, bfr_nb, bf_fn, dcae_fn, gc_fn, dc_fn):
    idle = 0
    pk_init = (((None, 0), 0), 0)

    while True:
        if num_items(Items.Mushroom) >= fgoal:
            break
        if get_time() >= deadline:
            break
        # 1 & 2. 1-arg 0t self-healing static-exec dispatch: direct / rev / bridge / fusion (z >= 1)!
        nxt = db_fn[cur](ready)
        if nxt:
            cur = nxt
            idle = 0
            continue

        # 3. Zero-buf in-place reverse scan 3-peek nearest-ready!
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
                a1, b1, fd, vfn, dcf, daf = e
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
            # Merged `bda >= 2` (dist >= 3): Ring-1 intercept -> unlimited local gamble stack (without popping `be`!)
            if bda >= 2:
                r1 = r1bf_fn[cur]()
                if r1:
                    nxt = exec_r1bf(r1, ready)
                    if nxt:
                        cur = nxt
                        idle = 0
                        continue
                se = stk_fn[cur]()
                if se:
                    sa1, sb1, sd, sdcf, siaf, _ = se
                    if push(sd):
                        siaf(sdcf(), ready)
                        idle += 1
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

        # 5. Idle recovery: local stack -> Ring-2/3 bf match recovery -> interior-gravity max-z(>=4) stack!
        if idle >= 48:
            break
        se = stk_fn[cur]()
        if se:
            sa1, sb1, sd, sdcf, siaf, _ = se
            if push(sd):
                siaf(sdcf(), ready)
                idle += 1
            else:
                fp(sa1, sb1, sd)
            continue

        r2 = None
        for u1 in bfr_nb[cur]:
            r2 = bf_fn[u1]()
            if r2:
                cur = exec_bf_at(cur, u1, r2, routes, gc_fn[u1], dc_fn[u1], dcae_fn[u1], ready)
                idle = 0
                break
        if r2:
            continue

        best_se = None
        bsz = 0
        for nb1 in adj_nb[cur]:
            se = stk_fn[nb1]()
            if se:
                sz = se[5]
                if sz > bsz:
                    best_se = se
                    bsz = sz
                    if sz >= 4:
                        break
        se = best_se
        if not se:
            break
        sa1, sb1, sd, sdcf, siaf, _ = se
        routes[cur][sa1]()
        cur = sa1
        if push(sd):
            siaf(sdcf(), ready)
            idle += 1
        else:
            fp(sa1, sb1, sd)


def pair_loop_w(cur, ready, routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn, bfr_nb, bf_fn, dcae_fn, gc_fn, dc_fn):
    idle = 0
    pk_init = (((None, 0), 0), 0)

    while True:
        # 1 & 2. 1-arg 0t self-healing static-exec dispatch: direct / rev / bridge / fusion (z >= 1)!
        nxt = db_fn[cur](ready)
        if nxt:
            cur = nxt
            idle = 0
            continue

        # 3. Zero-buf in-place reverse scan 3-peek nearest-ready!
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
                a1, b1, fd, vfn, dcf, daf = e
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
            # Merged `bda >= 2` (dist >= 3): Ring-1 intercept -> unlimited local gamble stack (without popping `be`!)
            if bda >= 2:
                r1 = r1bf_fn[cur]()
                if r1:
                    nxt = exec_r1bf(r1, ready)
                    if nxt:
                        cur = nxt
                        idle = 0
                        continue
                se = stk_fn[cur]()
                if se:
                    sa1, sb1, sd, sdcf, siaf, _ = se
                    if push(sd):
                        siaf(sdcf(), ready)
                        idle += 1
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

        # 5. Idle recovery: local stack -> Ring-2/3 bf match recovery -> interior-gravity max-z(>=4) stack!
        if idle >= 48:
            break
        se = stk_fn[cur]()
        if se:
            sa1, sb1, sd, sdcf, siaf, _ = se
            if push(sd):
                siaf(sdcf(), ready)
                idle += 1
            else:
                fp(sa1, sb1, sd)
            continue

        r2 = None
        for u1 in bfr_nb[cur]:
            r2 = bf_fn[u1]()
            if r2:
                cur = exec_bf_at(cur, u1, r2, routes, gc_fn[u1], dc_fn[u1], dcae_fn[u1], ready)
                idle = 0
                break
        if r2:
            continue

        best_se = None
        bsz = 0
        for nb1 in adj_nb[cur]:
            se = stk_fn[nb1]()
            if se:
                sz = se[5]
                if sz > bsz:
                    best_se = se
                    bsz = sz
                    if sz >= 4:
                        break
        se = best_se
        if not se:
            break
        sa1, sb1, sd, sdcf, siaf, _ = se
        routes[cur][sa1]()
        cur = sa1
        if push(sd):
            siaf(sdcf(), ready)
            idle += 1
        else:
            fp(sa1, sb1, sd)


def pair_loop_last(cur, ready, fgoal, routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn, bfr_nb, bf_fn, dcae_fn, gc_fn, dc_fn):
    idle = 0
    pk_init = (((None, 0), 0), 0)

    while True:
        if num_items(Items.Mushroom) >= fgoal:
            clear()
            return
        # 1 & 2. 1-arg 0t self-healing static-exec dispatch: direct / rev / bridge / fusion (z >= 1)!
        nxt = db_fn[cur](ready)
        if nxt:
            cur = nxt
            idle = 0
            continue

        # 3. Zero-buf in-place reverse scan 3-peek nearest-ready!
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
                a1, b1, fd, vfn, dcf, daf = e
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
            # Merged `bda >= 2` (dist >= 3): Ring-1 intercept -> unlimited local gamble stack (without popping `be`!)
            if bda >= 2:
                r1 = r1bf_fn[cur]()
                if r1:
                    nxt = exec_r1bf(r1, ready)
                    if nxt:
                        cur = nxt
                        idle = 0
                        continue
                se = stk_fn[cur]()
                if se:
                    sa1, sb1, sd, sdcf, siaf, _ = se
                    if push(sd):
                        siaf(sdcf(), ready)
                        idle += 1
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

        # 5. Idle recovery: local stack -> Ring-2/3 bf match recovery -> interior-gravity max-z(>=4) stack!
        if idle >= 48:
            break
        se = stk_fn[cur]()
        if se:
            sa1, sb1, sd, sdcf, siaf, _ = se
            if push(sd):
                siaf(sdcf(), ready)
                idle += 1
            else:
                fp(sa1, sb1, sd)
            continue

        r2 = None
        for u1 in bfr_nb[cur]:
            r2 = bf_fn[u1]()
            if r2:
                cur = exec_bf_at(cur, u1, r2, routes, gc_fn[u1], dc_fn[u1], dcae_fn[u1], ready)
                idle = 0
                break
        if r2:
            continue

        best_se = None
        bsz = 0
        for nb1 in adj_nb[cur]:
            se = stk_fn[nb1]()
            if se:
                sz = se[5]
                if sz > bsz:
                    best_se = se
                    bsz = sz
                    if sz >= 4:
                        break
        se = best_se
        if not se:
            break
        sa1, sb1, sd, sdcf, siaf, _ = se
        routes[cur][sa1]()
        cur = sa1
        if push(sd):
            siaf(sdcf(), ready)
            idle += 1
        else:
            fp(sa1, sb1, sd)


def work_block(block, top, bottom, deadline, check_goal, fgoal, is_d0):
    move_world, unc_fns = get_world_tables()
    move_world[block]()
    run_block(unc_fns[block], top, bottom, deadline, check_goal, fgoal, is_d0)


def run_block(uncover, top, bottom, deadline, check_goal, fgoal, is_d0):
    global BOT
    BOT = bottom
    d0_fgoal = 0
    if is_d0:
        d0_fgoal = fgoal
    elif check_goal:
        d0_fgoal = fgoal
    ready = []
    cur = uncover(top, bottom, ready)
    routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn, bfr_nb, bf_fn, dcae_fn, gc_fn, dc_fn = get_tables_42()
    if check_goal:
        pair_loop_last(cur, ready, fgoal, routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn, bfr_nb, bf_fn, dcae_fn, gc_fn, dc_fn)
    elif d0_fgoal:
        pair_loop_d0(cur, ready, deadline, d0_fgoal, routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn, bfr_nb, bf_fn, dcae_fn, gc_fn, dc_fn)
    else:
        pair_loop_w(cur, ready, routes, dist_m1, adj_nb, db_fn, r1bf_fn, stk_fn, bfr_nb, bf_fn, dcae_fn, gc_fn, dc_fn)


#@mushroom_tables


if __name__ == "__main__":
    lb_mushrooms()
