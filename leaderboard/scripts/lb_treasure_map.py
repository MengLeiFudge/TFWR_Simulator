from __builtins__ import *
# 完整轮时间：21.884 秒（2026-12-23 v8.1 零分歧 VM 精简；Rust 40/40 与 C# 4/4 全胜 -0.040s）。
# 生成自：leaderboard/research/lb_treasure_map/treasure_map_gen.py
# 生成配置：leaderboard/research/lb_treasure_map/lb_treasure_map.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def lb_treasure_map():
    fresh_info = build_nodes()
    BASALT = Grounds.Basalt
    TMAP = Grounds.Treasure_Map
    GOLD = Items.Gold
    PE = (East, "W")
    PW = (West, "E")
    PN = (North, "S")
    PS = (South, "N")
    mark = 0
    move(East)
    move(North)
    move(East)
    move(North)
    move(East)
    move(North)
    is_fresh = True
    base_z = 0
    while True:
        if is_fresh:
            dig()
        while get_ground_type() != BASALT:
            dig()
        pos = measure()
        node, fnd, fwalk = fresh_info[pos]
        if is_fresh:
            if fnd > 1:
                if -get_pos_z() > fnd:
                    left = fnd
                    for d in fwalk:
                        move(d)
                        left -= 1
                        if left:
                            dig()
                else:
                    for d in fwalk:
                        move(d)
            else:
                for d in fwalk:
                    move(d)
        else:
            tx, ty = pos
            tunnel_reuse(tx, ty, base_z)
        dig()
        while get_ground_type() != TMAP:
            dig()
        path = measure()
        pl = len(path)
        rem = 115000 - num_items(GOLD)
        if (pl + 1) * 16 < rem:
            if rem <= 13000:
                clear()
                move(East)
                move(North)
                move(East)
                move(North)
                move(East)
                move(North)
                is_fresh = True
                base_z = 0
                continue
            if rem <= 19000:
                if pl < 380:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            elif rem <= 23000:
                if pl < 500:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            elif pl < 530:
                clear()
                move(East)
                move(North)
                move(East)
                move(North)
                move(East)
                move(North)
                is_fresh = True
                base_z = 0
                continue
        mark += 1
        cur = node["D"]
        for letter in path:
            node = node[letter]
            node[0] = mark
        goal = node
        dig()
        for _ in range(6):
            below = cur["D"]
            if below[0] == mark:
                dig()
                cur = below
                continue
            cur[0] = None
            hit_mv = None
            hit_qd = None
            q = cur["E"]
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    if qd["D"][0] == mark:
                        move(East)
                        dig()
                        cur = qd
                        continue
                    hit_mv = East
                    hit_qd = qd
                    queue = []
                else:
                    q[0] = PE
                    queue = [q]
            else:
                queue = []
            q = cur["W"]
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    if qd["D"][0] == mark:
                        move(West)
                        dig()
                        cur = qd
                        continue
                    if not hit_mv:
                        hit_mv = West
                        hit_qd = qd
                elif not hit_mv:
                    q[0] = PW
                    queue.append(q)
            q = cur["N"]
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    if qd["D"][0] == mark:
                        move(North)
                        dig()
                        cur = qd
                        continue
                    if not hit_mv:
                        hit_mv = North
                        hit_qd = qd
                elif not hit_mv:
                    q[0] = PN
                    queue.append(q)
            q = cur["S"]
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    if qd["D"][0] == mark:
                        move(South)
                        dig()
                        cur = qd
                        continue
                    if not hit_mv:
                        hit_mv = South
                        hit_qd = qd
                elif not hit_mv:
                    q[0] = PS
                    queue.append(q)
            if hit_mv:
                move(hit_mv)
                dig()
                cur = hit_qd
                continue
            found = None
            last_p = None
            last_mv = None
            for p in queue:
                q = p["E"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        found = qd
                        last_p = p
                        last_mv = East
                        break
                    q[0] = PE
                    queue.append(q)
                q = p["W"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        found = qd
                        last_p = p
                        last_mv = West
                        break
                    q[0] = PW
                    queue.append(q)
                q = p["N"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        found = qd
                        last_p = p
                        last_mv = North
                        break
                    q[0] = PN
                    queue.append(q)
                q = p["S"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        found = qd
                        last_p = p
                        last_mv = South
                        break
                    q[0] = PS
                    queue.append(q)
            mv1, b1 = last_p[0]
            c = last_p[b1]
            c0 = c[0]
            if not c0:
                move(mv1)
                move(last_mv)
            else:
                mv2, b2 = c0
                c = c[b2]
                c0 = c[0]
                if not c0:
                    move(mv2)
                    move(mv1)
                    move(last_mv)
                else:
                    route = [last_mv, mv1, mv2]
                    while c0:
                        mv, b = c0
                        route.append(mv)
                        c = c[b]
                        c0 = c[0]
                    while route:
                        move(route.pop())
            dig()
            cur = found
        below = cur["D"]
        if below[0] == mark:
            dig()
            cur = below
        else:
            cur[0] = None
            q = cur["E"]
            found = None
            if q[0] == mark:
                qd = q["D"]
                if qd[0] == mark:
                    move(East)
                    dig()
                    cur = qd
                    found = qd
                else:
                    q[0] = PE
                    queue = [q]
            else:
                queue = []
            if not found:
                q = cur["W"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        move(West)
                        dig()
                        cur = qd
                        found = qd
                    else:
                        q[0] = PW
                        queue.append(q)
            if not found:
                q = cur["N"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        move(North)
                        dig()
                        cur = qd
                        found = qd
                    else:
                        q[0] = PN
                        queue.append(q)
            if not found:
                q = cur["S"]
                if q[0] == mark:
                    qd = q["D"]
                    if qd[0] == mark:
                        move(South)
                        dig()
                        cur = qd
                        found = qd
                    else:
                        q[0] = PS
                        queue.append(q)
            if not found:
                last_p = None
                last_mv = None
                for p in queue:
                    q = p["E"]
                    if q[0] == mark:
                        qd = q["D"]
                        if qd[0] == mark:
                            found = qd
                            last_p = p
                            last_mv = East
                            break
                        q[0] = PE
                        queue.append(q)
                    q = p["W"]
                    if q[0] == mark:
                        qd = q["D"]
                        if qd[0] == mark:
                            found = qd
                            last_p = p
                            last_mv = West
                            break
                        q[0] = PW
                        queue.append(q)
                    q = p["N"]
                    if q[0] == mark:
                        qd = q["D"]
                        if qd[0] == mark:
                            found = qd
                            last_p = p
                            last_mv = North
                            break
                        q[0] = PN
                        queue.append(q)
                    q = p["S"]
                    if q[0] == mark:
                        qd = q["D"]
                        if qd[0] == mark:
                            found = qd
                            last_p = p
                            last_mv = South
                            break
                        q[0] = PS
                        queue.append(q)
                mv1, b1 = last_p[0]
                c = last_p[b1]
                c0 = c[0]
                if not c0:
                    move(mv1)
                    move(last_mv)
                else:
                    mv2, b2 = c0
                    c = c[b2]
                    c0 = c[0]
                    if not c0:
                        move(mv2)
                        move(mv1)
                        move(last_mv)
                    else:
                        route = [last_mv, mv1, mv2]
                        while c0:
                            mv, b = c0
                            route.append(mv)
                            c = c[b]
                            c0 = c[0]
                        while route:
                            move(route.pop())
                dig()
                cur = found
        gmark = -mark
        goal[0] = gmark
        if cur[0] != gmark:
            cur[0] = None
            q = cur["E"]
            q0 = q[0]
            if q0 == gmark:
                move(East)
            else:
                if q0 == mark:
                    q[0] = PE
                    queue = [q]
                else:
                    queue = []
                q = cur["W"]
                q0 = q[0]
                if q0 == gmark:
                    move(West)
                else:
                    if q0 == mark:
                        q[0] = PW
                        queue.append(q)
                    q = cur["N"]
                    q0 = q[0]
                    if q0 == gmark:
                        move(North)
                    else:
                        if q0 == mark:
                            q[0] = PN
                            queue.append(q)
                        q = cur["S"]
                        q0 = q[0]
                        if q0 == gmark:
                            move(South)
                        else:
                            if q0 == mark:
                                q[0] = PS
                                queue.append(q)
                            last_p = None
                            last_mv = None
                            for p in queue:
                                q = p["E"]
                                q0 = q[0]
                                if q0 == mark:
                                    q[0] = PE
                                    queue.append(q)
                                elif q0 == gmark:
                                    last_p = p
                                    last_mv = East
                                    break
                                q = p["W"]
                                q0 = q[0]
                                if q0 == mark:
                                    q[0] = PW
                                    queue.append(q)
                                elif q0 == gmark:
                                    last_p = p
                                    last_mv = West
                                    break
                                q = p["N"]
                                q0 = q[0]
                                if q0 == mark:
                                    q[0] = PN
                                    queue.append(q)
                                elif q0 == gmark:
                                    last_p = p
                                    last_mv = North
                                    break
                                q = p["S"]
                                q0 = q[0]
                                if q0 == mark:
                                    q[0] = PS
                                    queue.append(q)
                                elif q0 == gmark:
                                    last_p = p
                                    last_mv = South
                                    break
                            mv1, b1 = last_p[0]
                            c = last_p[b1]
                            c0 = c[0]
                            if not c0:
                                move(mv1)
                                move(last_mv)
                            else:
                                mv2, b2 = c0
                                c = c[b2]
                                c0 = c[0]
                                if not c0:
                                    move(mv2)
                                    move(mv1)
                                    move(last_mv)
                                else:
                                    route = [last_mv, mv1, mv2]
                                    while c0:
                                        mv, b = c0
                                        route.append(mv)
                                        c = c[b]
                                        c0 = c[0]
                                    while route:
                                        move(route.pop())
        dig()
        harvest()
        if num_items(GOLD) >= 115000:
            return
        z_abs = -get_pos_z()
        z_rel = z_abs % 16
        if z_rel >= 14:
            cx = get_pos_x()
            cy = get_pos_y()
            if cx < 3:
                db = 3 - cx
            elif cx > 4:
                db = cx - 4
            else:
                db = 0
            if cy < 3:
                db += 3 - cy
            elif cy > 4:
                db += cy - 4
            if z_rel == 15:
                if db <= 2:
                    is_fresh = False
                    base_z = z_abs - 3
                    continue
            elif db <= 1:
                is_fresh = False
                base_z = z_abs - 3
                continue
        clear()
        move(East)
        move(North)
        move(East)
        move(North)
        move(East)
        move(North)
        is_fresh = True
        base_z = 0


def tunnel_reuse(tx, ty, base_z):
    x = get_pos_x()
    y = get_pos_y()
    dx = tx - x
    dy = ty - y
    if dx >= 0:
        adx = dx
        hx = East
    else:
        adx = -dx
        hx = West
    if dy >= 0:
        ady = dy
        hy = North
    else:
        ady = -dy
        hy = South
    nd = adx + ady
    if not nd:
        return
    if nd == 1:
        if adx:
            move(hx)
        else:
            move(hy)
        return
    dz = -get_pos_z() - base_z
    if adx > 4:
        tdx = 8 - adx
        thx = West
        if hx == West:
            thx = East
    else:
        tdx = adx
        thx = hx
    if ady > 4:
        tdy = 8 - ady
        thy = South
        if hy == South:
            thy = North
    else:
        tdy = ady
        thy = hy
    if nd * 675 < (tdx + tdy) * 200 + dz * 475:
        left = nd
        for _ in range(adx):
            move(hx)
            left -= 1
            if left:
                dig()
        for _ in range(ady):
            move(hy)
            left -= 1
            if left:
                dig()
    else:
        for _ in range(tdx):
            move(thx)
        for _ in range(tdy):
            move(thy)


def build_nodes():
    m8_0 = {0: 0}
    m8_1 = {0: 0}
    m8_2 = {0: 0}
    m8_3 = {0: 0}
    m8_4 = {0: 0}
    m8_5 = {0: 0}
    m8_6 = {0: 0}
    m8_7 = {0: 0}
    m8_8 = {0: 0}
    m8_9 = {0: 0}
    m8_10 = {0: 0}
    m8_11 = {0: 0}
    m8_12 = {0: 0}
    m8_13 = {0: 0}
    m8_14 = {0: 0}
    m8_15 = {0: 0}
    m8_16 = {0: 0}
    m8_17 = {0: 0}
    m8_18 = {0: 0}
    m8_19 = {0: 0}
    m8_20 = {0: 0}
    m8_21 = {0: 0}
    m8_22 = {0: 0}
    m8_23 = {0: 0}
    m8_24 = {0: 0}
    m8_25 = {0: 0}
    m8_26 = {0: 0}
    m8_27 = {0: 0}
    m8_28 = {0: 0}
    m8_29 = {0: 0}
    m8_30 = {0: 0}
    m8_31 = {0: 0}
    m8_32 = {0: 0}
    m8_33 = {0: 0}
    m8_34 = {0: 0}
    m8_35 = {0: 0}
    m8_36 = {0: 0}
    m8_37 = {0: 0}
    m8_38 = {0: 0}
    m8_39 = {0: 0}
    m8_40 = {0: 0}
    m8_41 = {0: 0}
    m8_42 = {0: 0}
    m8_43 = {0: 0}
    m8_44 = {0: 0}
    m8_45 = {0: 0}
    m8_46 = {0: 0}
    m8_47 = {0: 0}
    m8_48 = {0: 0}
    m8_49 = {0: 0}
    m8_50 = {0: 0}
    m8_51 = {0: 0}
    m8_52 = {0: 0}
    m8_53 = {0: 0}
    m8_54 = {0: 0}
    m8_55 = {0: 0}
    m8_56 = {0: 0}
    m8_57 = {0: 0}
    m8_58 = {0: 0}
    m8_59 = {0: 0}
    m8_60 = {0: 0}
    m8_61 = {0: 0}
    m8_62 = {0: 0}
    m8_63 = {0: 0}
    m8_0["D"] = m8_0
    m8_0["E"] = m8_1
    m8_0["W"] = m8_7
    m8_0["N"] = m8_8
    m8_0["S"] = m8_56
    m8_1["D"] = m8_1
    m8_1["E"] = m8_2
    m8_1["W"] = m8_0
    m8_1["N"] = m8_9
    m8_1["S"] = m8_57
    m8_2["D"] = m8_2
    m8_2["E"] = m8_3
    m8_2["W"] = m8_1
    m8_2["N"] = m8_10
    m8_2["S"] = m8_58
    m8_3["D"] = m8_3
    m8_3["E"] = m8_4
    m8_3["W"] = m8_2
    m8_3["N"] = m8_11
    m8_3["S"] = m8_59
    m8_4["D"] = m8_4
    m8_4["E"] = m8_5
    m8_4["W"] = m8_3
    m8_4["N"] = m8_12
    m8_4["S"] = m8_60
    m8_5["D"] = m8_5
    m8_5["E"] = m8_6
    m8_5["W"] = m8_4
    m8_5["N"] = m8_13
    m8_5["S"] = m8_61
    m8_6["D"] = m8_6
    m8_6["E"] = m8_7
    m8_6["W"] = m8_5
    m8_6["N"] = m8_14
    m8_6["S"] = m8_62
    m8_7["D"] = m8_7
    m8_7["E"] = m8_0
    m8_7["W"] = m8_6
    m8_7["N"] = m8_15
    m8_7["S"] = m8_63
    m8_8["D"] = m8_8
    m8_8["E"] = m8_9
    m8_8["W"] = m8_15
    m8_8["N"] = m8_16
    m8_8["S"] = m8_0
    m8_9["D"] = m8_9
    m8_9["E"] = m8_10
    m8_9["W"] = m8_8
    m8_9["N"] = m8_17
    m8_9["S"] = m8_1
    m8_10["D"] = m8_10
    m8_10["E"] = m8_11
    m8_10["W"] = m8_9
    m8_10["N"] = m8_18
    m8_10["S"] = m8_2
    m8_11["D"] = m8_11
    m8_11["E"] = m8_12
    m8_11["W"] = m8_10
    m8_11["N"] = m8_19
    m8_11["S"] = m8_3
    m8_12["D"] = m8_12
    m8_12["E"] = m8_13
    m8_12["W"] = m8_11
    m8_12["N"] = m8_20
    m8_12["S"] = m8_4
    m8_13["D"] = m8_13
    m8_13["E"] = m8_14
    m8_13["W"] = m8_12
    m8_13["N"] = m8_21
    m8_13["S"] = m8_5
    m8_14["D"] = m8_14
    m8_14["E"] = m8_15
    m8_14["W"] = m8_13
    m8_14["N"] = m8_22
    m8_14["S"] = m8_6
    m8_15["D"] = m8_15
    m8_15["E"] = m8_8
    m8_15["W"] = m8_14
    m8_15["N"] = m8_23
    m8_15["S"] = m8_7
    m8_16["D"] = m8_16
    m8_16["E"] = m8_17
    m8_16["W"] = m8_23
    m8_16["N"] = m8_24
    m8_16["S"] = m8_8
    m8_17["D"] = m8_17
    m8_17["E"] = m8_18
    m8_17["W"] = m8_16
    m8_17["N"] = m8_25
    m8_17["S"] = m8_9
    m8_18["D"] = m8_18
    m8_18["E"] = m8_19
    m8_18["W"] = m8_17
    m8_18["N"] = m8_26
    m8_18["S"] = m8_10
    m8_19["D"] = m8_19
    m8_19["E"] = m8_20
    m8_19["W"] = m8_18
    m8_19["N"] = m8_27
    m8_19["S"] = m8_11
    m8_20["D"] = m8_20
    m8_20["E"] = m8_21
    m8_20["W"] = m8_19
    m8_20["N"] = m8_28
    m8_20["S"] = m8_12
    m8_21["D"] = m8_21
    m8_21["E"] = m8_22
    m8_21["W"] = m8_20
    m8_21["N"] = m8_29
    m8_21["S"] = m8_13
    m8_22["D"] = m8_22
    m8_22["E"] = m8_23
    m8_22["W"] = m8_21
    m8_22["N"] = m8_30
    m8_22["S"] = m8_14
    m8_23["D"] = m8_23
    m8_23["E"] = m8_16
    m8_23["W"] = m8_22
    m8_23["N"] = m8_31
    m8_23["S"] = m8_15
    m8_24["D"] = m8_24
    m8_24["E"] = m8_25
    m8_24["W"] = m8_31
    m8_24["N"] = m8_32
    m8_24["S"] = m8_16
    m8_25["D"] = m8_25
    m8_25["E"] = m8_26
    m8_25["W"] = m8_24
    m8_25["N"] = m8_33
    m8_25["S"] = m8_17
    m8_26["D"] = m8_26
    m8_26["E"] = m8_27
    m8_26["W"] = m8_25
    m8_26["N"] = m8_34
    m8_26["S"] = m8_18
    m8_27["D"] = m8_27
    m8_27["E"] = m8_28
    m8_27["W"] = m8_26
    m8_27["N"] = m8_35
    m8_27["S"] = m8_19
    m8_28["D"] = m8_28
    m8_28["E"] = m8_29
    m8_28["W"] = m8_27
    m8_28["N"] = m8_36
    m8_28["S"] = m8_20
    m8_29["D"] = m8_29
    m8_29["E"] = m8_30
    m8_29["W"] = m8_28
    m8_29["N"] = m8_37
    m8_29["S"] = m8_21
    m8_30["D"] = m8_30
    m8_30["E"] = m8_31
    m8_30["W"] = m8_29
    m8_30["N"] = m8_38
    m8_30["S"] = m8_22
    m8_31["D"] = m8_31
    m8_31["E"] = m8_24
    m8_31["W"] = m8_30
    m8_31["N"] = m8_39
    m8_31["S"] = m8_23
    m8_32["D"] = m8_32
    m8_32["E"] = m8_33
    m8_32["W"] = m8_39
    m8_32["N"] = m8_40
    m8_32["S"] = m8_24
    m8_33["D"] = m8_33
    m8_33["E"] = m8_34
    m8_33["W"] = m8_32
    m8_33["N"] = m8_41
    m8_33["S"] = m8_25
    m8_34["D"] = m8_34
    m8_34["E"] = m8_35
    m8_34["W"] = m8_33
    m8_34["N"] = m8_42
    m8_34["S"] = m8_26
    m8_35["D"] = m8_35
    m8_35["E"] = m8_36
    m8_35["W"] = m8_34
    m8_35["N"] = m8_43
    m8_35["S"] = m8_27
    m8_36["D"] = m8_36
    m8_36["E"] = m8_37
    m8_36["W"] = m8_35
    m8_36["N"] = m8_44
    m8_36["S"] = m8_28
    m8_37["D"] = m8_37
    m8_37["E"] = m8_38
    m8_37["W"] = m8_36
    m8_37["N"] = m8_45
    m8_37["S"] = m8_29
    m8_38["D"] = m8_38
    m8_38["E"] = m8_39
    m8_38["W"] = m8_37
    m8_38["N"] = m8_46
    m8_38["S"] = m8_30
    m8_39["D"] = m8_39
    m8_39["E"] = m8_32
    m8_39["W"] = m8_38
    m8_39["N"] = m8_47
    m8_39["S"] = m8_31
    m8_40["D"] = m8_40
    m8_40["E"] = m8_41
    m8_40["W"] = m8_47
    m8_40["N"] = m8_48
    m8_40["S"] = m8_32
    m8_41["D"] = m8_41
    m8_41["E"] = m8_42
    m8_41["W"] = m8_40
    m8_41["N"] = m8_49
    m8_41["S"] = m8_33
    m8_42["D"] = m8_42
    m8_42["E"] = m8_43
    m8_42["W"] = m8_41
    m8_42["N"] = m8_50
    m8_42["S"] = m8_34
    m8_43["D"] = m8_43
    m8_43["E"] = m8_44
    m8_43["W"] = m8_42
    m8_43["N"] = m8_51
    m8_43["S"] = m8_35
    m8_44["D"] = m8_44
    m8_44["E"] = m8_45
    m8_44["W"] = m8_43
    m8_44["N"] = m8_52
    m8_44["S"] = m8_36
    m8_45["D"] = m8_45
    m8_45["E"] = m8_46
    m8_45["W"] = m8_44
    m8_45["N"] = m8_53
    m8_45["S"] = m8_37
    m8_46["D"] = m8_46
    m8_46["E"] = m8_47
    m8_46["W"] = m8_45
    m8_46["N"] = m8_54
    m8_46["S"] = m8_38
    m8_47["D"] = m8_47
    m8_47["E"] = m8_40
    m8_47["W"] = m8_46
    m8_47["N"] = m8_55
    m8_47["S"] = m8_39
    m8_48["D"] = m8_48
    m8_48["E"] = m8_49
    m8_48["W"] = m8_55
    m8_48["N"] = m8_56
    m8_48["S"] = m8_40
    m8_49["D"] = m8_49
    m8_49["E"] = m8_50
    m8_49["W"] = m8_48
    m8_49["N"] = m8_57
    m8_49["S"] = m8_41
    m8_50["D"] = m8_50
    m8_50["E"] = m8_51
    m8_50["W"] = m8_49
    m8_50["N"] = m8_58
    m8_50["S"] = m8_42
    m8_51["D"] = m8_51
    m8_51["E"] = m8_52
    m8_51["W"] = m8_50
    m8_51["N"] = m8_59
    m8_51["S"] = m8_43
    m8_52["D"] = m8_52
    m8_52["E"] = m8_53
    m8_52["W"] = m8_51
    m8_52["N"] = m8_60
    m8_52["S"] = m8_44
    m8_53["D"] = m8_53
    m8_53["E"] = m8_54
    m8_53["W"] = m8_52
    m8_53["N"] = m8_61
    m8_53["S"] = m8_45
    m8_54["D"] = m8_54
    m8_54["E"] = m8_55
    m8_54["W"] = m8_53
    m8_54["N"] = m8_62
    m8_54["S"] = m8_46
    m8_55["D"] = m8_55
    m8_55["E"] = m8_48
    m8_55["W"] = m8_54
    m8_55["N"] = m8_63
    m8_55["S"] = m8_47
    m8_56["D"] = m8_56
    m8_56["E"] = m8_57
    m8_56["W"] = m8_63
    m8_56["N"] = m8_0
    m8_56["S"] = m8_48
    m8_57["D"] = m8_57
    m8_57["E"] = m8_58
    m8_57["W"] = m8_56
    m8_57["N"] = m8_1
    m8_57["S"] = m8_49
    m8_58["D"] = m8_58
    m8_58["E"] = m8_59
    m8_58["W"] = m8_57
    m8_58["N"] = m8_2
    m8_58["S"] = m8_50
    m8_59["D"] = m8_59
    m8_59["E"] = m8_60
    m8_59["W"] = m8_58
    m8_59["N"] = m8_3
    m8_59["S"] = m8_51
    m8_60["D"] = m8_60
    m8_60["E"] = m8_61
    m8_60["W"] = m8_59
    m8_60["N"] = m8_4
    m8_60["S"] = m8_52
    m8_61["D"] = m8_61
    m8_61["E"] = m8_62
    m8_61["W"] = m8_60
    m8_61["N"] = m8_5
    m8_61["S"] = m8_53
    m8_62["D"] = m8_62
    m8_62["E"] = m8_63
    m8_62["W"] = m8_61
    m8_62["N"] = m8_6
    m8_62["S"] = m8_54
    m8_63["D"] = m8_63
    m8_63["E"] = m8_56
    m8_63["W"] = m8_62
    m8_63["N"] = m8_7
    m8_63["S"] = m8_55
    m7_0 = {0: 0, "D": m8_0}
    m7_1 = {0: 0, "D": m8_1}
    m7_2 = {0: 0, "D": m8_2}
    m7_3 = {0: 0, "D": m8_3}
    m7_4 = {0: 0, "D": m8_4}
    m7_5 = {0: 0, "D": m8_5}
    m7_6 = {0: 0, "D": m8_6}
    m7_7 = {0: 0, "D": m8_7}
    m7_8 = {0: 0, "D": m8_8}
    m7_9 = {0: 0, "D": m8_9}
    m7_10 = {0: 0, "D": m8_10}
    m7_11 = {0: 0, "D": m8_11}
    m7_12 = {0: 0, "D": m8_12}
    m7_13 = {0: 0, "D": m8_13}
    m7_14 = {0: 0, "D": m8_14}
    m7_15 = {0: 0, "D": m8_15}
    m7_16 = {0: 0, "D": m8_16}
    m7_17 = {0: 0, "D": m8_17}
    m7_18 = {0: 0, "D": m8_18}
    m7_19 = {0: 0, "D": m8_19}
    m7_20 = {0: 0, "D": m8_20}
    m7_21 = {0: 0, "D": m8_21}
    m7_22 = {0: 0, "D": m8_22}
    m7_23 = {0: 0, "D": m8_23}
    m7_24 = {0: 0, "D": m8_24}
    m7_25 = {0: 0, "D": m8_25}
    m7_26 = {0: 0, "D": m8_26}
    m7_27 = {0: 0, "D": m8_27}
    m7_28 = {0: 0, "D": m8_28}
    m7_29 = {0: 0, "D": m8_29}
    m7_30 = {0: 0, "D": m8_30}
    m7_31 = {0: 0, "D": m8_31}
    m7_32 = {0: 0, "D": m8_32}
    m7_33 = {0: 0, "D": m8_33}
    m7_34 = {0: 0, "D": m8_34}
    m7_35 = {0: 0, "D": m8_35}
    m7_36 = {0: 0, "D": m8_36}
    m7_37 = {0: 0, "D": m8_37}
    m7_38 = {0: 0, "D": m8_38}
    m7_39 = {0: 0, "D": m8_39}
    m7_40 = {0: 0, "D": m8_40}
    m7_41 = {0: 0, "D": m8_41}
    m7_42 = {0: 0, "D": m8_42}
    m7_43 = {0: 0, "D": m8_43}
    m7_44 = {0: 0, "D": m8_44}
    m7_45 = {0: 0, "D": m8_45}
    m7_46 = {0: 0, "D": m8_46}
    m7_47 = {0: 0, "D": m8_47}
    m7_48 = {0: 0, "D": m8_48}
    m7_49 = {0: 0, "D": m8_49}
    m7_50 = {0: 0, "D": m8_50}
    m7_51 = {0: 0, "D": m8_51}
    m7_52 = {0: 0, "D": m8_52}
    m7_53 = {0: 0, "D": m8_53}
    m7_54 = {0: 0, "D": m8_54}
    m7_55 = {0: 0, "D": m8_55}
    m7_56 = {0: 0, "D": m8_56}
    m7_57 = {0: 0, "D": m8_57}
    m7_58 = {0: 0, "D": m8_58}
    m7_59 = {0: 0, "D": m8_59}
    m7_60 = {0: 0, "D": m8_60}
    m7_61 = {0: 0, "D": m8_61}
    m7_62 = {0: 0, "D": m8_62}
    m7_63 = {0: 0, "D": m8_63}
    m7_0["E"] = m7_1
    m7_0["W"] = m7_7
    m7_0["N"] = m7_8
    m7_0["S"] = m7_56
    m7_1["E"] = m7_2
    m7_1["W"] = m7_0
    m7_1["N"] = m7_9
    m7_1["S"] = m7_57
    m7_2["E"] = m7_3
    m7_2["W"] = m7_1
    m7_2["N"] = m7_10
    m7_2["S"] = m7_58
    m7_3["E"] = m7_4
    m7_3["W"] = m7_2
    m7_3["N"] = m7_11
    m7_3["S"] = m7_59
    m7_4["E"] = m7_5
    m7_4["W"] = m7_3
    m7_4["N"] = m7_12
    m7_4["S"] = m7_60
    m7_5["E"] = m7_6
    m7_5["W"] = m7_4
    m7_5["N"] = m7_13
    m7_5["S"] = m7_61
    m7_6["E"] = m7_7
    m7_6["W"] = m7_5
    m7_6["N"] = m7_14
    m7_6["S"] = m7_62
    m7_7["E"] = m7_0
    m7_7["W"] = m7_6
    m7_7["N"] = m7_15
    m7_7["S"] = m7_63
    m7_8["E"] = m7_9
    m7_8["W"] = m7_15
    m7_8["N"] = m7_16
    m7_8["S"] = m7_0
    m7_9["E"] = m7_10
    m7_9["W"] = m7_8
    m7_9["N"] = m7_17
    m7_9["S"] = m7_1
    m7_10["E"] = m7_11
    m7_10["W"] = m7_9
    m7_10["N"] = m7_18
    m7_10["S"] = m7_2
    m7_11["E"] = m7_12
    m7_11["W"] = m7_10
    m7_11["N"] = m7_19
    m7_11["S"] = m7_3
    m7_12["E"] = m7_13
    m7_12["W"] = m7_11
    m7_12["N"] = m7_20
    m7_12["S"] = m7_4
    m7_13["E"] = m7_14
    m7_13["W"] = m7_12
    m7_13["N"] = m7_21
    m7_13["S"] = m7_5
    m7_14["E"] = m7_15
    m7_14["W"] = m7_13
    m7_14["N"] = m7_22
    m7_14["S"] = m7_6
    m7_15["E"] = m7_8
    m7_15["W"] = m7_14
    m7_15["N"] = m7_23
    m7_15["S"] = m7_7
    m7_16["E"] = m7_17
    m7_16["W"] = m7_23
    m7_16["N"] = m7_24
    m7_16["S"] = m7_8
    m7_17["E"] = m7_18
    m7_17["W"] = m7_16
    m7_17["N"] = m7_25
    m7_17["S"] = m7_9
    m7_18["E"] = m7_19
    m7_18["W"] = m7_17
    m7_18["N"] = m7_26
    m7_18["S"] = m7_10
    m7_19["E"] = m7_20
    m7_19["W"] = m7_18
    m7_19["N"] = m7_27
    m7_19["S"] = m7_11
    m7_20["E"] = m7_21
    m7_20["W"] = m7_19
    m7_20["N"] = m7_28
    m7_20["S"] = m7_12
    m7_21["E"] = m7_22
    m7_21["W"] = m7_20
    m7_21["N"] = m7_29
    m7_21["S"] = m7_13
    m7_22["E"] = m7_23
    m7_22["W"] = m7_21
    m7_22["N"] = m7_30
    m7_22["S"] = m7_14
    m7_23["E"] = m7_16
    m7_23["W"] = m7_22
    m7_23["N"] = m7_31
    m7_23["S"] = m7_15
    m7_24["E"] = m7_25
    m7_24["W"] = m7_31
    m7_24["N"] = m7_32
    m7_24["S"] = m7_16
    m7_25["E"] = m7_26
    m7_25["W"] = m7_24
    m7_25["N"] = m7_33
    m7_25["S"] = m7_17
    m7_26["E"] = m7_27
    m7_26["W"] = m7_25
    m7_26["N"] = m7_34
    m7_26["S"] = m7_18
    m7_27["E"] = m7_28
    m7_27["W"] = m7_26
    m7_27["N"] = m7_35
    m7_27["S"] = m7_19
    m7_28["E"] = m7_29
    m7_28["W"] = m7_27
    m7_28["N"] = m7_36
    m7_28["S"] = m7_20
    m7_29["E"] = m7_30
    m7_29["W"] = m7_28
    m7_29["N"] = m7_37
    m7_29["S"] = m7_21
    m7_30["E"] = m7_31
    m7_30["W"] = m7_29
    m7_30["N"] = m7_38
    m7_30["S"] = m7_22
    m7_31["E"] = m7_24
    m7_31["W"] = m7_30
    m7_31["N"] = m7_39
    m7_31["S"] = m7_23
    m7_32["E"] = m7_33
    m7_32["W"] = m7_39
    m7_32["N"] = m7_40
    m7_32["S"] = m7_24
    m7_33["E"] = m7_34
    m7_33["W"] = m7_32
    m7_33["N"] = m7_41
    m7_33["S"] = m7_25
    m7_34["E"] = m7_35
    m7_34["W"] = m7_33
    m7_34["N"] = m7_42
    m7_34["S"] = m7_26
    m7_35["E"] = m7_36
    m7_35["W"] = m7_34
    m7_35["N"] = m7_43
    m7_35["S"] = m7_27
    m7_36["E"] = m7_37
    m7_36["W"] = m7_35
    m7_36["N"] = m7_44
    m7_36["S"] = m7_28
    m7_37["E"] = m7_38
    m7_37["W"] = m7_36
    m7_37["N"] = m7_45
    m7_37["S"] = m7_29
    m7_38["E"] = m7_39
    m7_38["W"] = m7_37
    m7_38["N"] = m7_46
    m7_38["S"] = m7_30
    m7_39["E"] = m7_32
    m7_39["W"] = m7_38
    m7_39["N"] = m7_47
    m7_39["S"] = m7_31
    m7_40["E"] = m7_41
    m7_40["W"] = m7_47
    m7_40["N"] = m7_48
    m7_40["S"] = m7_32
    m7_41["E"] = m7_42
    m7_41["W"] = m7_40
    m7_41["N"] = m7_49
    m7_41["S"] = m7_33
    m7_42["E"] = m7_43
    m7_42["W"] = m7_41
    m7_42["N"] = m7_50
    m7_42["S"] = m7_34
    m7_43["E"] = m7_44
    m7_43["W"] = m7_42
    m7_43["N"] = m7_51
    m7_43["S"] = m7_35
    m7_44["E"] = m7_45
    m7_44["W"] = m7_43
    m7_44["N"] = m7_52
    m7_44["S"] = m7_36
    m7_45["E"] = m7_46
    m7_45["W"] = m7_44
    m7_45["N"] = m7_53
    m7_45["S"] = m7_37
    m7_46["E"] = m7_47
    m7_46["W"] = m7_45
    m7_46["N"] = m7_54
    m7_46["S"] = m7_38
    m7_47["E"] = m7_40
    m7_47["W"] = m7_46
    m7_47["N"] = m7_55
    m7_47["S"] = m7_39
    m7_48["E"] = m7_49
    m7_48["W"] = m7_55
    m7_48["N"] = m7_56
    m7_48["S"] = m7_40
    m7_49["E"] = m7_50
    m7_49["W"] = m7_48
    m7_49["N"] = m7_57
    m7_49["S"] = m7_41
    m7_50["E"] = m7_51
    m7_50["W"] = m7_49
    m7_50["N"] = m7_58
    m7_50["S"] = m7_42
    m7_51["E"] = m7_52
    m7_51["W"] = m7_50
    m7_51["N"] = m7_59
    m7_51["S"] = m7_43
    m7_52["E"] = m7_53
    m7_52["W"] = m7_51
    m7_52["N"] = m7_60
    m7_52["S"] = m7_44
    m7_53["E"] = m7_54
    m7_53["W"] = m7_52
    m7_53["N"] = m7_61
    m7_53["S"] = m7_45
    m7_54["E"] = m7_55
    m7_54["W"] = m7_53
    m7_54["N"] = m7_62
    m7_54["S"] = m7_46
    m7_55["E"] = m7_48
    m7_55["W"] = m7_54
    m7_55["N"] = m7_63
    m7_55["S"] = m7_47
    m7_56["E"] = m7_57
    m7_56["W"] = m7_63
    m7_56["N"] = m7_0
    m7_56["S"] = m7_48
    m7_57["E"] = m7_58
    m7_57["W"] = m7_56
    m7_57["N"] = m7_1
    m7_57["S"] = m7_49
    m7_58["E"] = m7_59
    m7_58["W"] = m7_57
    m7_58["N"] = m7_2
    m7_58["S"] = m7_50
    m7_59["E"] = m7_60
    m7_59["W"] = m7_58
    m7_59["N"] = m7_3
    m7_59["S"] = m7_51
    m7_60["E"] = m7_61
    m7_60["W"] = m7_59
    m7_60["N"] = m7_4
    m7_60["S"] = m7_52
    m7_61["E"] = m7_62
    m7_61["W"] = m7_60
    m7_61["N"] = m7_5
    m7_61["S"] = m7_53
    m7_62["E"] = m7_63
    m7_62["W"] = m7_61
    m7_62["N"] = m7_6
    m7_62["S"] = m7_54
    m7_63["E"] = m7_56
    m7_63["W"] = m7_62
    m7_63["N"] = m7_7
    m7_63["S"] = m7_55
    m6_0 = {0: 0, "D": m7_0}
    m6_1 = {0: 0, "D": m7_1}
    m6_2 = {0: 0, "D": m7_2}
    m6_3 = {0: 0, "D": m7_3}
    m6_4 = {0: 0, "D": m7_4}
    m6_5 = {0: 0, "D": m7_5}
    m6_6 = {0: 0, "D": m7_6}
    m6_7 = {0: 0, "D": m7_7}
    m6_8 = {0: 0, "D": m7_8}
    m6_9 = {0: 0, "D": m7_9}
    m6_10 = {0: 0, "D": m7_10}
    m6_11 = {0: 0, "D": m7_11}
    m6_12 = {0: 0, "D": m7_12}
    m6_13 = {0: 0, "D": m7_13}
    m6_14 = {0: 0, "D": m7_14}
    m6_15 = {0: 0, "D": m7_15}
    m6_16 = {0: 0, "D": m7_16}
    m6_17 = {0: 0, "D": m7_17}
    m6_18 = {0: 0, "D": m7_18}
    m6_19 = {0: 0, "D": m7_19}
    m6_20 = {0: 0, "D": m7_20}
    m6_21 = {0: 0, "D": m7_21}
    m6_22 = {0: 0, "D": m7_22}
    m6_23 = {0: 0, "D": m7_23}
    m6_24 = {0: 0, "D": m7_24}
    m6_25 = {0: 0, "D": m7_25}
    m6_26 = {0: 0, "D": m7_26}
    m6_27 = {0: 0, "D": m7_27}
    m6_28 = {0: 0, "D": m7_28}
    m6_29 = {0: 0, "D": m7_29}
    m6_30 = {0: 0, "D": m7_30}
    m6_31 = {0: 0, "D": m7_31}
    m6_32 = {0: 0, "D": m7_32}
    m6_33 = {0: 0, "D": m7_33}
    m6_34 = {0: 0, "D": m7_34}
    m6_35 = {0: 0, "D": m7_35}
    m6_36 = {0: 0, "D": m7_36}
    m6_37 = {0: 0, "D": m7_37}
    m6_38 = {0: 0, "D": m7_38}
    m6_39 = {0: 0, "D": m7_39}
    m6_40 = {0: 0, "D": m7_40}
    m6_41 = {0: 0, "D": m7_41}
    m6_42 = {0: 0, "D": m7_42}
    m6_43 = {0: 0, "D": m7_43}
    m6_44 = {0: 0, "D": m7_44}
    m6_45 = {0: 0, "D": m7_45}
    m6_46 = {0: 0, "D": m7_46}
    m6_47 = {0: 0, "D": m7_47}
    m6_48 = {0: 0, "D": m7_48}
    m6_49 = {0: 0, "D": m7_49}
    m6_50 = {0: 0, "D": m7_50}
    m6_51 = {0: 0, "D": m7_51}
    m6_52 = {0: 0, "D": m7_52}
    m6_53 = {0: 0, "D": m7_53}
    m6_54 = {0: 0, "D": m7_54}
    m6_55 = {0: 0, "D": m7_55}
    m6_56 = {0: 0, "D": m7_56}
    m6_57 = {0: 0, "D": m7_57}
    m6_58 = {0: 0, "D": m7_58}
    m6_59 = {0: 0, "D": m7_59}
    m6_60 = {0: 0, "D": m7_60}
    m6_61 = {0: 0, "D": m7_61}
    m6_62 = {0: 0, "D": m7_62}
    m6_63 = {0: 0, "D": m7_63}
    m6_0["E"] = m6_1
    m6_0["W"] = m6_7
    m6_0["N"] = m6_8
    m6_0["S"] = m6_56
    m6_1["E"] = m6_2
    m6_1["W"] = m6_0
    m6_1["N"] = m6_9
    m6_1["S"] = m6_57
    m6_2["E"] = m6_3
    m6_2["W"] = m6_1
    m6_2["N"] = m6_10
    m6_2["S"] = m6_58
    m6_3["E"] = m6_4
    m6_3["W"] = m6_2
    m6_3["N"] = m6_11
    m6_3["S"] = m6_59
    m6_4["E"] = m6_5
    m6_4["W"] = m6_3
    m6_4["N"] = m6_12
    m6_4["S"] = m6_60
    m6_5["E"] = m6_6
    m6_5["W"] = m6_4
    m6_5["N"] = m6_13
    m6_5["S"] = m6_61
    m6_6["E"] = m6_7
    m6_6["W"] = m6_5
    m6_6["N"] = m6_14
    m6_6["S"] = m6_62
    m6_7["E"] = m6_0
    m6_7["W"] = m6_6
    m6_7["N"] = m6_15
    m6_7["S"] = m6_63
    m6_8["E"] = m6_9
    m6_8["W"] = m6_15
    m6_8["N"] = m6_16
    m6_8["S"] = m6_0
    m6_9["E"] = m6_10
    m6_9["W"] = m6_8
    m6_9["N"] = m6_17
    m6_9["S"] = m6_1
    m6_10["E"] = m6_11
    m6_10["W"] = m6_9
    m6_10["N"] = m6_18
    m6_10["S"] = m6_2
    m6_11["E"] = m6_12
    m6_11["W"] = m6_10
    m6_11["N"] = m6_19
    m6_11["S"] = m6_3
    m6_12["E"] = m6_13
    m6_12["W"] = m6_11
    m6_12["N"] = m6_20
    m6_12["S"] = m6_4
    m6_13["E"] = m6_14
    m6_13["W"] = m6_12
    m6_13["N"] = m6_21
    m6_13["S"] = m6_5
    m6_14["E"] = m6_15
    m6_14["W"] = m6_13
    m6_14["N"] = m6_22
    m6_14["S"] = m6_6
    m6_15["E"] = m6_8
    m6_15["W"] = m6_14
    m6_15["N"] = m6_23
    m6_15["S"] = m6_7
    m6_16["E"] = m6_17
    m6_16["W"] = m6_23
    m6_16["N"] = m6_24
    m6_16["S"] = m6_8
    m6_17["E"] = m6_18
    m6_17["W"] = m6_16
    m6_17["N"] = m6_25
    m6_17["S"] = m6_9
    m6_18["E"] = m6_19
    m6_18["W"] = m6_17
    m6_18["N"] = m6_26
    m6_18["S"] = m6_10
    m6_19["E"] = m6_20
    m6_19["W"] = m6_18
    m6_19["N"] = m6_27
    m6_19["S"] = m6_11
    m6_20["E"] = m6_21
    m6_20["W"] = m6_19
    m6_20["N"] = m6_28
    m6_20["S"] = m6_12
    m6_21["E"] = m6_22
    m6_21["W"] = m6_20
    m6_21["N"] = m6_29
    m6_21["S"] = m6_13
    m6_22["E"] = m6_23
    m6_22["W"] = m6_21
    m6_22["N"] = m6_30
    m6_22["S"] = m6_14
    m6_23["E"] = m6_16
    m6_23["W"] = m6_22
    m6_23["N"] = m6_31
    m6_23["S"] = m6_15
    m6_24["E"] = m6_25
    m6_24["W"] = m6_31
    m6_24["N"] = m6_32
    m6_24["S"] = m6_16
    m6_25["E"] = m6_26
    m6_25["W"] = m6_24
    m6_25["N"] = m6_33
    m6_25["S"] = m6_17
    m6_26["E"] = m6_27
    m6_26["W"] = m6_25
    m6_26["N"] = m6_34
    m6_26["S"] = m6_18
    m6_27["E"] = m6_28
    m6_27["W"] = m6_26
    m6_27["N"] = m6_35
    m6_27["S"] = m6_19
    m6_28["E"] = m6_29
    m6_28["W"] = m6_27
    m6_28["N"] = m6_36
    m6_28["S"] = m6_20
    m6_29["E"] = m6_30
    m6_29["W"] = m6_28
    m6_29["N"] = m6_37
    m6_29["S"] = m6_21
    m6_30["E"] = m6_31
    m6_30["W"] = m6_29
    m6_30["N"] = m6_38
    m6_30["S"] = m6_22
    m6_31["E"] = m6_24
    m6_31["W"] = m6_30
    m6_31["N"] = m6_39
    m6_31["S"] = m6_23
    m6_32["E"] = m6_33
    m6_32["W"] = m6_39
    m6_32["N"] = m6_40
    m6_32["S"] = m6_24
    m6_33["E"] = m6_34
    m6_33["W"] = m6_32
    m6_33["N"] = m6_41
    m6_33["S"] = m6_25
    m6_34["E"] = m6_35
    m6_34["W"] = m6_33
    m6_34["N"] = m6_42
    m6_34["S"] = m6_26
    m6_35["E"] = m6_36
    m6_35["W"] = m6_34
    m6_35["N"] = m6_43
    m6_35["S"] = m6_27
    m6_36["E"] = m6_37
    m6_36["W"] = m6_35
    m6_36["N"] = m6_44
    m6_36["S"] = m6_28
    m6_37["E"] = m6_38
    m6_37["W"] = m6_36
    m6_37["N"] = m6_45
    m6_37["S"] = m6_29
    m6_38["E"] = m6_39
    m6_38["W"] = m6_37
    m6_38["N"] = m6_46
    m6_38["S"] = m6_30
    m6_39["E"] = m6_32
    m6_39["W"] = m6_38
    m6_39["N"] = m6_47
    m6_39["S"] = m6_31
    m6_40["E"] = m6_41
    m6_40["W"] = m6_47
    m6_40["N"] = m6_48
    m6_40["S"] = m6_32
    m6_41["E"] = m6_42
    m6_41["W"] = m6_40
    m6_41["N"] = m6_49
    m6_41["S"] = m6_33
    m6_42["E"] = m6_43
    m6_42["W"] = m6_41
    m6_42["N"] = m6_50
    m6_42["S"] = m6_34
    m6_43["E"] = m6_44
    m6_43["W"] = m6_42
    m6_43["N"] = m6_51
    m6_43["S"] = m6_35
    m6_44["E"] = m6_45
    m6_44["W"] = m6_43
    m6_44["N"] = m6_52
    m6_44["S"] = m6_36
    m6_45["E"] = m6_46
    m6_45["W"] = m6_44
    m6_45["N"] = m6_53
    m6_45["S"] = m6_37
    m6_46["E"] = m6_47
    m6_46["W"] = m6_45
    m6_46["N"] = m6_54
    m6_46["S"] = m6_38
    m6_47["E"] = m6_40
    m6_47["W"] = m6_46
    m6_47["N"] = m6_55
    m6_47["S"] = m6_39
    m6_48["E"] = m6_49
    m6_48["W"] = m6_55
    m6_48["N"] = m6_56
    m6_48["S"] = m6_40
    m6_49["E"] = m6_50
    m6_49["W"] = m6_48
    m6_49["N"] = m6_57
    m6_49["S"] = m6_41
    m6_50["E"] = m6_51
    m6_50["W"] = m6_49
    m6_50["N"] = m6_58
    m6_50["S"] = m6_42
    m6_51["E"] = m6_52
    m6_51["W"] = m6_50
    m6_51["N"] = m6_59
    m6_51["S"] = m6_43
    m6_52["E"] = m6_53
    m6_52["W"] = m6_51
    m6_52["N"] = m6_60
    m6_52["S"] = m6_44
    m6_53["E"] = m6_54
    m6_53["W"] = m6_52
    m6_53["N"] = m6_61
    m6_53["S"] = m6_45
    m6_54["E"] = m6_55
    m6_54["W"] = m6_53
    m6_54["N"] = m6_62
    m6_54["S"] = m6_46
    m6_55["E"] = m6_48
    m6_55["W"] = m6_54
    m6_55["N"] = m6_63
    m6_55["S"] = m6_47
    m6_56["E"] = m6_57
    m6_56["W"] = m6_63
    m6_56["N"] = m6_0
    m6_56["S"] = m6_48
    m6_57["E"] = m6_58
    m6_57["W"] = m6_56
    m6_57["N"] = m6_1
    m6_57["S"] = m6_49
    m6_58["E"] = m6_59
    m6_58["W"] = m6_57
    m6_58["N"] = m6_2
    m6_58["S"] = m6_50
    m6_59["E"] = m6_60
    m6_59["W"] = m6_58
    m6_59["N"] = m6_3
    m6_59["S"] = m6_51
    m6_60["E"] = m6_61
    m6_60["W"] = m6_59
    m6_60["N"] = m6_4
    m6_60["S"] = m6_52
    m6_61["E"] = m6_62
    m6_61["W"] = m6_60
    m6_61["N"] = m6_5
    m6_61["S"] = m6_53
    m6_62["E"] = m6_63
    m6_62["W"] = m6_61
    m6_62["N"] = m6_6
    m6_62["S"] = m6_54
    m6_63["E"] = m6_56
    m6_63["W"] = m6_62
    m6_63["N"] = m6_7
    m6_63["S"] = m6_55
    m5_0 = {0: 0, "D": m6_0}
    m5_1 = {0: 0, "D": m6_1}
    m5_2 = {0: 0, "D": m6_2}
    m5_3 = {0: 0, "D": m6_3}
    m5_4 = {0: 0, "D": m6_4}
    m5_5 = {0: 0, "D": m6_5}
    m5_6 = {0: 0, "D": m6_6}
    m5_7 = {0: 0, "D": m6_7}
    m5_8 = {0: 0, "D": m6_8}
    m5_9 = {0: 0, "D": m6_9}
    m5_10 = {0: 0, "D": m6_10}
    m5_11 = {0: 0, "D": m6_11}
    m5_12 = {0: 0, "D": m6_12}
    m5_13 = {0: 0, "D": m6_13}
    m5_14 = {0: 0, "D": m6_14}
    m5_15 = {0: 0, "D": m6_15}
    m5_16 = {0: 0, "D": m6_16}
    m5_17 = {0: 0, "D": m6_17}
    m5_18 = {0: 0, "D": m6_18}
    m5_19 = {0: 0, "D": m6_19}
    m5_20 = {0: 0, "D": m6_20}
    m5_21 = {0: 0, "D": m6_21}
    m5_22 = {0: 0, "D": m6_22}
    m5_23 = {0: 0, "D": m6_23}
    m5_24 = {0: 0, "D": m6_24}
    m5_25 = {0: 0, "D": m6_25}
    m5_26 = {0: 0, "D": m6_26}
    m5_27 = {0: 0, "D": m6_27}
    m5_28 = {0: 0, "D": m6_28}
    m5_29 = {0: 0, "D": m6_29}
    m5_30 = {0: 0, "D": m6_30}
    m5_31 = {0: 0, "D": m6_31}
    m5_32 = {0: 0, "D": m6_32}
    m5_33 = {0: 0, "D": m6_33}
    m5_34 = {0: 0, "D": m6_34}
    m5_35 = {0: 0, "D": m6_35}
    m5_36 = {0: 0, "D": m6_36}
    m5_37 = {0: 0, "D": m6_37}
    m5_38 = {0: 0, "D": m6_38}
    m5_39 = {0: 0, "D": m6_39}
    m5_40 = {0: 0, "D": m6_40}
    m5_41 = {0: 0, "D": m6_41}
    m5_42 = {0: 0, "D": m6_42}
    m5_43 = {0: 0, "D": m6_43}
    m5_44 = {0: 0, "D": m6_44}
    m5_45 = {0: 0, "D": m6_45}
    m5_46 = {0: 0, "D": m6_46}
    m5_47 = {0: 0, "D": m6_47}
    m5_48 = {0: 0, "D": m6_48}
    m5_49 = {0: 0, "D": m6_49}
    m5_50 = {0: 0, "D": m6_50}
    m5_51 = {0: 0, "D": m6_51}
    m5_52 = {0: 0, "D": m6_52}
    m5_53 = {0: 0, "D": m6_53}
    m5_54 = {0: 0, "D": m6_54}
    m5_55 = {0: 0, "D": m6_55}
    m5_56 = {0: 0, "D": m6_56}
    m5_57 = {0: 0, "D": m6_57}
    m5_58 = {0: 0, "D": m6_58}
    m5_59 = {0: 0, "D": m6_59}
    m5_60 = {0: 0, "D": m6_60}
    m5_61 = {0: 0, "D": m6_61}
    m5_62 = {0: 0, "D": m6_62}
    m5_63 = {0: 0, "D": m6_63}
    m5_0["E"] = m5_1
    m5_0["W"] = m5_7
    m5_0["N"] = m5_8
    m5_0["S"] = m5_56
    m5_1["E"] = m5_2
    m5_1["W"] = m5_0
    m5_1["N"] = m5_9
    m5_1["S"] = m5_57
    m5_2["E"] = m5_3
    m5_2["W"] = m5_1
    m5_2["N"] = m5_10
    m5_2["S"] = m5_58
    m5_3["E"] = m5_4
    m5_3["W"] = m5_2
    m5_3["N"] = m5_11
    m5_3["S"] = m5_59
    m5_4["E"] = m5_5
    m5_4["W"] = m5_3
    m5_4["N"] = m5_12
    m5_4["S"] = m5_60
    m5_5["E"] = m5_6
    m5_5["W"] = m5_4
    m5_5["N"] = m5_13
    m5_5["S"] = m5_61
    m5_6["E"] = m5_7
    m5_6["W"] = m5_5
    m5_6["N"] = m5_14
    m5_6["S"] = m5_62
    m5_7["E"] = m5_0
    m5_7["W"] = m5_6
    m5_7["N"] = m5_15
    m5_7["S"] = m5_63
    m5_8["E"] = m5_9
    m5_8["W"] = m5_15
    m5_8["N"] = m5_16
    m5_8["S"] = m5_0
    m5_9["E"] = m5_10
    m5_9["W"] = m5_8
    m5_9["N"] = m5_17
    m5_9["S"] = m5_1
    m5_10["E"] = m5_11
    m5_10["W"] = m5_9
    m5_10["N"] = m5_18
    m5_10["S"] = m5_2
    m5_11["E"] = m5_12
    m5_11["W"] = m5_10
    m5_11["N"] = m5_19
    m5_11["S"] = m5_3
    m5_12["E"] = m5_13
    m5_12["W"] = m5_11
    m5_12["N"] = m5_20
    m5_12["S"] = m5_4
    m5_13["E"] = m5_14
    m5_13["W"] = m5_12
    m5_13["N"] = m5_21
    m5_13["S"] = m5_5
    m5_14["E"] = m5_15
    m5_14["W"] = m5_13
    m5_14["N"] = m5_22
    m5_14["S"] = m5_6
    m5_15["E"] = m5_8
    m5_15["W"] = m5_14
    m5_15["N"] = m5_23
    m5_15["S"] = m5_7
    m5_16["E"] = m5_17
    m5_16["W"] = m5_23
    m5_16["N"] = m5_24
    m5_16["S"] = m5_8
    m5_17["E"] = m5_18
    m5_17["W"] = m5_16
    m5_17["N"] = m5_25
    m5_17["S"] = m5_9
    m5_18["E"] = m5_19
    m5_18["W"] = m5_17
    m5_18["N"] = m5_26
    m5_18["S"] = m5_10
    m5_19["E"] = m5_20
    m5_19["W"] = m5_18
    m5_19["N"] = m5_27
    m5_19["S"] = m5_11
    m5_20["E"] = m5_21
    m5_20["W"] = m5_19
    m5_20["N"] = m5_28
    m5_20["S"] = m5_12
    m5_21["E"] = m5_22
    m5_21["W"] = m5_20
    m5_21["N"] = m5_29
    m5_21["S"] = m5_13
    m5_22["E"] = m5_23
    m5_22["W"] = m5_21
    m5_22["N"] = m5_30
    m5_22["S"] = m5_14
    m5_23["E"] = m5_16
    m5_23["W"] = m5_22
    m5_23["N"] = m5_31
    m5_23["S"] = m5_15
    m5_24["E"] = m5_25
    m5_24["W"] = m5_31
    m5_24["N"] = m5_32
    m5_24["S"] = m5_16
    m5_25["E"] = m5_26
    m5_25["W"] = m5_24
    m5_25["N"] = m5_33
    m5_25["S"] = m5_17
    m5_26["E"] = m5_27
    m5_26["W"] = m5_25
    m5_26["N"] = m5_34
    m5_26["S"] = m5_18
    m5_27["E"] = m5_28
    m5_27["W"] = m5_26
    m5_27["N"] = m5_35
    m5_27["S"] = m5_19
    m5_28["E"] = m5_29
    m5_28["W"] = m5_27
    m5_28["N"] = m5_36
    m5_28["S"] = m5_20
    m5_29["E"] = m5_30
    m5_29["W"] = m5_28
    m5_29["N"] = m5_37
    m5_29["S"] = m5_21
    m5_30["E"] = m5_31
    m5_30["W"] = m5_29
    m5_30["N"] = m5_38
    m5_30["S"] = m5_22
    m5_31["E"] = m5_24
    m5_31["W"] = m5_30
    m5_31["N"] = m5_39
    m5_31["S"] = m5_23
    m5_32["E"] = m5_33
    m5_32["W"] = m5_39
    m5_32["N"] = m5_40
    m5_32["S"] = m5_24
    m5_33["E"] = m5_34
    m5_33["W"] = m5_32
    m5_33["N"] = m5_41
    m5_33["S"] = m5_25
    m5_34["E"] = m5_35
    m5_34["W"] = m5_33
    m5_34["N"] = m5_42
    m5_34["S"] = m5_26
    m5_35["E"] = m5_36
    m5_35["W"] = m5_34
    m5_35["N"] = m5_43
    m5_35["S"] = m5_27
    m5_36["E"] = m5_37
    m5_36["W"] = m5_35
    m5_36["N"] = m5_44
    m5_36["S"] = m5_28
    m5_37["E"] = m5_38
    m5_37["W"] = m5_36
    m5_37["N"] = m5_45
    m5_37["S"] = m5_29
    m5_38["E"] = m5_39
    m5_38["W"] = m5_37
    m5_38["N"] = m5_46
    m5_38["S"] = m5_30
    m5_39["E"] = m5_32
    m5_39["W"] = m5_38
    m5_39["N"] = m5_47
    m5_39["S"] = m5_31
    m5_40["E"] = m5_41
    m5_40["W"] = m5_47
    m5_40["N"] = m5_48
    m5_40["S"] = m5_32
    m5_41["E"] = m5_42
    m5_41["W"] = m5_40
    m5_41["N"] = m5_49
    m5_41["S"] = m5_33
    m5_42["E"] = m5_43
    m5_42["W"] = m5_41
    m5_42["N"] = m5_50
    m5_42["S"] = m5_34
    m5_43["E"] = m5_44
    m5_43["W"] = m5_42
    m5_43["N"] = m5_51
    m5_43["S"] = m5_35
    m5_44["E"] = m5_45
    m5_44["W"] = m5_43
    m5_44["N"] = m5_52
    m5_44["S"] = m5_36
    m5_45["E"] = m5_46
    m5_45["W"] = m5_44
    m5_45["N"] = m5_53
    m5_45["S"] = m5_37
    m5_46["E"] = m5_47
    m5_46["W"] = m5_45
    m5_46["N"] = m5_54
    m5_46["S"] = m5_38
    m5_47["E"] = m5_40
    m5_47["W"] = m5_46
    m5_47["N"] = m5_55
    m5_47["S"] = m5_39
    m5_48["E"] = m5_49
    m5_48["W"] = m5_55
    m5_48["N"] = m5_56
    m5_48["S"] = m5_40
    m5_49["E"] = m5_50
    m5_49["W"] = m5_48
    m5_49["N"] = m5_57
    m5_49["S"] = m5_41
    m5_50["E"] = m5_51
    m5_50["W"] = m5_49
    m5_50["N"] = m5_58
    m5_50["S"] = m5_42
    m5_51["E"] = m5_52
    m5_51["W"] = m5_50
    m5_51["N"] = m5_59
    m5_51["S"] = m5_43
    m5_52["E"] = m5_53
    m5_52["W"] = m5_51
    m5_52["N"] = m5_60
    m5_52["S"] = m5_44
    m5_53["E"] = m5_54
    m5_53["W"] = m5_52
    m5_53["N"] = m5_61
    m5_53["S"] = m5_45
    m5_54["E"] = m5_55
    m5_54["W"] = m5_53
    m5_54["N"] = m5_62
    m5_54["S"] = m5_46
    m5_55["E"] = m5_48
    m5_55["W"] = m5_54
    m5_55["N"] = m5_63
    m5_55["S"] = m5_47
    m5_56["E"] = m5_57
    m5_56["W"] = m5_63
    m5_56["N"] = m5_0
    m5_56["S"] = m5_48
    m5_57["E"] = m5_58
    m5_57["W"] = m5_56
    m5_57["N"] = m5_1
    m5_57["S"] = m5_49
    m5_58["E"] = m5_59
    m5_58["W"] = m5_57
    m5_58["N"] = m5_2
    m5_58["S"] = m5_50
    m5_59["E"] = m5_60
    m5_59["W"] = m5_58
    m5_59["N"] = m5_3
    m5_59["S"] = m5_51
    m5_60["E"] = m5_61
    m5_60["W"] = m5_59
    m5_60["N"] = m5_4
    m5_60["S"] = m5_52
    m5_61["E"] = m5_62
    m5_61["W"] = m5_60
    m5_61["N"] = m5_5
    m5_61["S"] = m5_53
    m5_62["E"] = m5_63
    m5_62["W"] = m5_61
    m5_62["N"] = m5_6
    m5_62["S"] = m5_54
    m5_63["E"] = m5_56
    m5_63["W"] = m5_62
    m5_63["N"] = m5_7
    m5_63["S"] = m5_55
    m4_0 = {0: 0, "D": m5_0}
    m4_1 = {0: 0, "D": m5_1}
    m4_2 = {0: 0, "D": m5_2}
    m4_3 = {0: 0, "D": m5_3}
    m4_4 = {0: 0, "D": m5_4}
    m4_5 = {0: 0, "D": m5_5}
    m4_6 = {0: 0, "D": m5_6}
    m4_7 = {0: 0, "D": m5_7}
    m4_8 = {0: 0, "D": m5_8}
    m4_9 = {0: 0, "D": m5_9}
    m4_10 = {0: 0, "D": m5_10}
    m4_11 = {0: 0, "D": m5_11}
    m4_12 = {0: 0, "D": m5_12}
    m4_13 = {0: 0, "D": m5_13}
    m4_14 = {0: 0, "D": m5_14}
    m4_15 = {0: 0, "D": m5_15}
    m4_16 = {0: 0, "D": m5_16}
    m4_17 = {0: 0, "D": m5_17}
    m4_18 = {0: 0, "D": m5_18}
    m4_19 = {0: 0, "D": m5_19}
    m4_20 = {0: 0, "D": m5_20}
    m4_21 = {0: 0, "D": m5_21}
    m4_22 = {0: 0, "D": m5_22}
    m4_23 = {0: 0, "D": m5_23}
    m4_24 = {0: 0, "D": m5_24}
    m4_25 = {0: 0, "D": m5_25}
    m4_26 = {0: 0, "D": m5_26}
    m4_27 = {0: 0, "D": m5_27}
    m4_28 = {0: 0, "D": m5_28}
    m4_29 = {0: 0, "D": m5_29}
    m4_30 = {0: 0, "D": m5_30}
    m4_31 = {0: 0, "D": m5_31}
    m4_32 = {0: 0, "D": m5_32}
    m4_33 = {0: 0, "D": m5_33}
    m4_34 = {0: 0, "D": m5_34}
    m4_35 = {0: 0, "D": m5_35}
    m4_36 = {0: 0, "D": m5_36}
    m4_37 = {0: 0, "D": m5_37}
    m4_38 = {0: 0, "D": m5_38}
    m4_39 = {0: 0, "D": m5_39}
    m4_40 = {0: 0, "D": m5_40}
    m4_41 = {0: 0, "D": m5_41}
    m4_42 = {0: 0, "D": m5_42}
    m4_43 = {0: 0, "D": m5_43}
    m4_44 = {0: 0, "D": m5_44}
    m4_45 = {0: 0, "D": m5_45}
    m4_46 = {0: 0, "D": m5_46}
    m4_47 = {0: 0, "D": m5_47}
    m4_48 = {0: 0, "D": m5_48}
    m4_49 = {0: 0, "D": m5_49}
    m4_50 = {0: 0, "D": m5_50}
    m4_51 = {0: 0, "D": m5_51}
    m4_52 = {0: 0, "D": m5_52}
    m4_53 = {0: 0, "D": m5_53}
    m4_54 = {0: 0, "D": m5_54}
    m4_55 = {0: 0, "D": m5_55}
    m4_56 = {0: 0, "D": m5_56}
    m4_57 = {0: 0, "D": m5_57}
    m4_58 = {0: 0, "D": m5_58}
    m4_59 = {0: 0, "D": m5_59}
    m4_60 = {0: 0, "D": m5_60}
    m4_61 = {0: 0, "D": m5_61}
    m4_62 = {0: 0, "D": m5_62}
    m4_63 = {0: 0, "D": m5_63}
    m4_0["E"] = m4_1
    m4_0["W"] = m4_7
    m4_0["N"] = m4_8
    m4_0["S"] = m4_56
    m4_1["E"] = m4_2
    m4_1["W"] = m4_0
    m4_1["N"] = m4_9
    m4_1["S"] = m4_57
    m4_2["E"] = m4_3
    m4_2["W"] = m4_1
    m4_2["N"] = m4_10
    m4_2["S"] = m4_58
    m4_3["E"] = m4_4
    m4_3["W"] = m4_2
    m4_3["N"] = m4_11
    m4_3["S"] = m4_59
    m4_4["E"] = m4_5
    m4_4["W"] = m4_3
    m4_4["N"] = m4_12
    m4_4["S"] = m4_60
    m4_5["E"] = m4_6
    m4_5["W"] = m4_4
    m4_5["N"] = m4_13
    m4_5["S"] = m4_61
    m4_6["E"] = m4_7
    m4_6["W"] = m4_5
    m4_6["N"] = m4_14
    m4_6["S"] = m4_62
    m4_7["E"] = m4_0
    m4_7["W"] = m4_6
    m4_7["N"] = m4_15
    m4_7["S"] = m4_63
    m4_8["E"] = m4_9
    m4_8["W"] = m4_15
    m4_8["N"] = m4_16
    m4_8["S"] = m4_0
    m4_9["E"] = m4_10
    m4_9["W"] = m4_8
    m4_9["N"] = m4_17
    m4_9["S"] = m4_1
    m4_10["E"] = m4_11
    m4_10["W"] = m4_9
    m4_10["N"] = m4_18
    m4_10["S"] = m4_2
    m4_11["E"] = m4_12
    m4_11["W"] = m4_10
    m4_11["N"] = m4_19
    m4_11["S"] = m4_3
    m4_12["E"] = m4_13
    m4_12["W"] = m4_11
    m4_12["N"] = m4_20
    m4_12["S"] = m4_4
    m4_13["E"] = m4_14
    m4_13["W"] = m4_12
    m4_13["N"] = m4_21
    m4_13["S"] = m4_5
    m4_14["E"] = m4_15
    m4_14["W"] = m4_13
    m4_14["N"] = m4_22
    m4_14["S"] = m4_6
    m4_15["E"] = m4_8
    m4_15["W"] = m4_14
    m4_15["N"] = m4_23
    m4_15["S"] = m4_7
    m4_16["E"] = m4_17
    m4_16["W"] = m4_23
    m4_16["N"] = m4_24
    m4_16["S"] = m4_8
    m4_17["E"] = m4_18
    m4_17["W"] = m4_16
    m4_17["N"] = m4_25
    m4_17["S"] = m4_9
    m4_18["E"] = m4_19
    m4_18["W"] = m4_17
    m4_18["N"] = m4_26
    m4_18["S"] = m4_10
    m4_19["E"] = m4_20
    m4_19["W"] = m4_18
    m4_19["N"] = m4_27
    m4_19["S"] = m4_11
    m4_20["E"] = m4_21
    m4_20["W"] = m4_19
    m4_20["N"] = m4_28
    m4_20["S"] = m4_12
    m4_21["E"] = m4_22
    m4_21["W"] = m4_20
    m4_21["N"] = m4_29
    m4_21["S"] = m4_13
    m4_22["E"] = m4_23
    m4_22["W"] = m4_21
    m4_22["N"] = m4_30
    m4_22["S"] = m4_14
    m4_23["E"] = m4_16
    m4_23["W"] = m4_22
    m4_23["N"] = m4_31
    m4_23["S"] = m4_15
    m4_24["E"] = m4_25
    m4_24["W"] = m4_31
    m4_24["N"] = m4_32
    m4_24["S"] = m4_16
    m4_25["E"] = m4_26
    m4_25["W"] = m4_24
    m4_25["N"] = m4_33
    m4_25["S"] = m4_17
    m4_26["E"] = m4_27
    m4_26["W"] = m4_25
    m4_26["N"] = m4_34
    m4_26["S"] = m4_18
    m4_27["E"] = m4_28
    m4_27["W"] = m4_26
    m4_27["N"] = m4_35
    m4_27["S"] = m4_19
    m4_28["E"] = m4_29
    m4_28["W"] = m4_27
    m4_28["N"] = m4_36
    m4_28["S"] = m4_20
    m4_29["E"] = m4_30
    m4_29["W"] = m4_28
    m4_29["N"] = m4_37
    m4_29["S"] = m4_21
    m4_30["E"] = m4_31
    m4_30["W"] = m4_29
    m4_30["N"] = m4_38
    m4_30["S"] = m4_22
    m4_31["E"] = m4_24
    m4_31["W"] = m4_30
    m4_31["N"] = m4_39
    m4_31["S"] = m4_23
    m4_32["E"] = m4_33
    m4_32["W"] = m4_39
    m4_32["N"] = m4_40
    m4_32["S"] = m4_24
    m4_33["E"] = m4_34
    m4_33["W"] = m4_32
    m4_33["N"] = m4_41
    m4_33["S"] = m4_25
    m4_34["E"] = m4_35
    m4_34["W"] = m4_33
    m4_34["N"] = m4_42
    m4_34["S"] = m4_26
    m4_35["E"] = m4_36
    m4_35["W"] = m4_34
    m4_35["N"] = m4_43
    m4_35["S"] = m4_27
    m4_36["E"] = m4_37
    m4_36["W"] = m4_35
    m4_36["N"] = m4_44
    m4_36["S"] = m4_28
    m4_37["E"] = m4_38
    m4_37["W"] = m4_36
    m4_37["N"] = m4_45
    m4_37["S"] = m4_29
    m4_38["E"] = m4_39
    m4_38["W"] = m4_37
    m4_38["N"] = m4_46
    m4_38["S"] = m4_30
    m4_39["E"] = m4_32
    m4_39["W"] = m4_38
    m4_39["N"] = m4_47
    m4_39["S"] = m4_31
    m4_40["E"] = m4_41
    m4_40["W"] = m4_47
    m4_40["N"] = m4_48
    m4_40["S"] = m4_32
    m4_41["E"] = m4_42
    m4_41["W"] = m4_40
    m4_41["N"] = m4_49
    m4_41["S"] = m4_33
    m4_42["E"] = m4_43
    m4_42["W"] = m4_41
    m4_42["N"] = m4_50
    m4_42["S"] = m4_34
    m4_43["E"] = m4_44
    m4_43["W"] = m4_42
    m4_43["N"] = m4_51
    m4_43["S"] = m4_35
    m4_44["E"] = m4_45
    m4_44["W"] = m4_43
    m4_44["N"] = m4_52
    m4_44["S"] = m4_36
    m4_45["E"] = m4_46
    m4_45["W"] = m4_44
    m4_45["N"] = m4_53
    m4_45["S"] = m4_37
    m4_46["E"] = m4_47
    m4_46["W"] = m4_45
    m4_46["N"] = m4_54
    m4_46["S"] = m4_38
    m4_47["E"] = m4_40
    m4_47["W"] = m4_46
    m4_47["N"] = m4_55
    m4_47["S"] = m4_39
    m4_48["E"] = m4_49
    m4_48["W"] = m4_55
    m4_48["N"] = m4_56
    m4_48["S"] = m4_40
    m4_49["E"] = m4_50
    m4_49["W"] = m4_48
    m4_49["N"] = m4_57
    m4_49["S"] = m4_41
    m4_50["E"] = m4_51
    m4_50["W"] = m4_49
    m4_50["N"] = m4_58
    m4_50["S"] = m4_42
    m4_51["E"] = m4_52
    m4_51["W"] = m4_50
    m4_51["N"] = m4_59
    m4_51["S"] = m4_43
    m4_52["E"] = m4_53
    m4_52["W"] = m4_51
    m4_52["N"] = m4_60
    m4_52["S"] = m4_44
    m4_53["E"] = m4_54
    m4_53["W"] = m4_52
    m4_53["N"] = m4_61
    m4_53["S"] = m4_45
    m4_54["E"] = m4_55
    m4_54["W"] = m4_53
    m4_54["N"] = m4_62
    m4_54["S"] = m4_46
    m4_55["E"] = m4_48
    m4_55["W"] = m4_54
    m4_55["N"] = m4_63
    m4_55["S"] = m4_47
    m4_56["E"] = m4_57
    m4_56["W"] = m4_63
    m4_56["N"] = m4_0
    m4_56["S"] = m4_48
    m4_57["E"] = m4_58
    m4_57["W"] = m4_56
    m4_57["N"] = m4_1
    m4_57["S"] = m4_49
    m4_58["E"] = m4_59
    m4_58["W"] = m4_57
    m4_58["N"] = m4_2
    m4_58["S"] = m4_50
    m4_59["E"] = m4_60
    m4_59["W"] = m4_58
    m4_59["N"] = m4_3
    m4_59["S"] = m4_51
    m4_60["E"] = m4_61
    m4_60["W"] = m4_59
    m4_60["N"] = m4_4
    m4_60["S"] = m4_52
    m4_61["E"] = m4_62
    m4_61["W"] = m4_60
    m4_61["N"] = m4_5
    m4_61["S"] = m4_53
    m4_62["E"] = m4_63
    m4_62["W"] = m4_61
    m4_62["N"] = m4_6
    m4_62["S"] = m4_54
    m4_63["E"] = m4_56
    m4_63["W"] = m4_62
    m4_63["N"] = m4_7
    m4_63["S"] = m4_55
    m3_0 = {0: 0, "D": m4_0}
    m3_1 = {0: 0, "D": m4_1}
    m3_2 = {0: 0, "D": m4_2}
    m3_3 = {0: 0, "D": m4_3}
    m3_4 = {0: 0, "D": m4_4}
    m3_5 = {0: 0, "D": m4_5}
    m3_6 = {0: 0, "D": m4_6}
    m3_7 = {0: 0, "D": m4_7}
    m3_8 = {0: 0, "D": m4_8}
    m3_9 = {0: 0, "D": m4_9}
    m3_10 = {0: 0, "D": m4_10}
    m3_11 = {0: 0, "D": m4_11}
    m3_12 = {0: 0, "D": m4_12}
    m3_13 = {0: 0, "D": m4_13}
    m3_14 = {0: 0, "D": m4_14}
    m3_15 = {0: 0, "D": m4_15}
    m3_16 = {0: 0, "D": m4_16}
    m3_17 = {0: 0, "D": m4_17}
    m3_18 = {0: 0, "D": m4_18}
    m3_19 = {0: 0, "D": m4_19}
    m3_20 = {0: 0, "D": m4_20}
    m3_21 = {0: 0, "D": m4_21}
    m3_22 = {0: 0, "D": m4_22}
    m3_23 = {0: 0, "D": m4_23}
    m3_24 = {0: 0, "D": m4_24}
    m3_25 = {0: 0, "D": m4_25}
    m3_26 = {0: 0, "D": m4_26}
    m3_27 = {0: 0, "D": m4_27}
    m3_28 = {0: 0, "D": m4_28}
    m3_29 = {0: 0, "D": m4_29}
    m3_30 = {0: 0, "D": m4_30}
    m3_31 = {0: 0, "D": m4_31}
    m3_32 = {0: 0, "D": m4_32}
    m3_33 = {0: 0, "D": m4_33}
    m3_34 = {0: 0, "D": m4_34}
    m3_35 = {0: 0, "D": m4_35}
    m3_36 = {0: 0, "D": m4_36}
    m3_37 = {0: 0, "D": m4_37}
    m3_38 = {0: 0, "D": m4_38}
    m3_39 = {0: 0, "D": m4_39}
    m3_40 = {0: 0, "D": m4_40}
    m3_41 = {0: 0, "D": m4_41}
    m3_42 = {0: 0, "D": m4_42}
    m3_43 = {0: 0, "D": m4_43}
    m3_44 = {0: 0, "D": m4_44}
    m3_45 = {0: 0, "D": m4_45}
    m3_46 = {0: 0, "D": m4_46}
    m3_47 = {0: 0, "D": m4_47}
    m3_48 = {0: 0, "D": m4_48}
    m3_49 = {0: 0, "D": m4_49}
    m3_50 = {0: 0, "D": m4_50}
    m3_51 = {0: 0, "D": m4_51}
    m3_52 = {0: 0, "D": m4_52}
    m3_53 = {0: 0, "D": m4_53}
    m3_54 = {0: 0, "D": m4_54}
    m3_55 = {0: 0, "D": m4_55}
    m3_56 = {0: 0, "D": m4_56}
    m3_57 = {0: 0, "D": m4_57}
    m3_58 = {0: 0, "D": m4_58}
    m3_59 = {0: 0, "D": m4_59}
    m3_60 = {0: 0, "D": m4_60}
    m3_61 = {0: 0, "D": m4_61}
    m3_62 = {0: 0, "D": m4_62}
    m3_63 = {0: 0, "D": m4_63}
    m3_0["E"] = m3_1
    m3_0["W"] = m3_7
    m3_0["N"] = m3_8
    m3_0["S"] = m3_56
    m3_1["E"] = m3_2
    m3_1["W"] = m3_0
    m3_1["N"] = m3_9
    m3_1["S"] = m3_57
    m3_2["E"] = m3_3
    m3_2["W"] = m3_1
    m3_2["N"] = m3_10
    m3_2["S"] = m3_58
    m3_3["E"] = m3_4
    m3_3["W"] = m3_2
    m3_3["N"] = m3_11
    m3_3["S"] = m3_59
    m3_4["E"] = m3_5
    m3_4["W"] = m3_3
    m3_4["N"] = m3_12
    m3_4["S"] = m3_60
    m3_5["E"] = m3_6
    m3_5["W"] = m3_4
    m3_5["N"] = m3_13
    m3_5["S"] = m3_61
    m3_6["E"] = m3_7
    m3_6["W"] = m3_5
    m3_6["N"] = m3_14
    m3_6["S"] = m3_62
    m3_7["E"] = m3_0
    m3_7["W"] = m3_6
    m3_7["N"] = m3_15
    m3_7["S"] = m3_63
    m3_8["E"] = m3_9
    m3_8["W"] = m3_15
    m3_8["N"] = m3_16
    m3_8["S"] = m3_0
    m3_9["E"] = m3_10
    m3_9["W"] = m3_8
    m3_9["N"] = m3_17
    m3_9["S"] = m3_1
    m3_10["E"] = m3_11
    m3_10["W"] = m3_9
    m3_10["N"] = m3_18
    m3_10["S"] = m3_2
    m3_11["E"] = m3_12
    m3_11["W"] = m3_10
    m3_11["N"] = m3_19
    m3_11["S"] = m3_3
    m3_12["E"] = m3_13
    m3_12["W"] = m3_11
    m3_12["N"] = m3_20
    m3_12["S"] = m3_4
    m3_13["E"] = m3_14
    m3_13["W"] = m3_12
    m3_13["N"] = m3_21
    m3_13["S"] = m3_5
    m3_14["E"] = m3_15
    m3_14["W"] = m3_13
    m3_14["N"] = m3_22
    m3_14["S"] = m3_6
    m3_15["E"] = m3_8
    m3_15["W"] = m3_14
    m3_15["N"] = m3_23
    m3_15["S"] = m3_7
    m3_16["E"] = m3_17
    m3_16["W"] = m3_23
    m3_16["N"] = m3_24
    m3_16["S"] = m3_8
    m3_17["E"] = m3_18
    m3_17["W"] = m3_16
    m3_17["N"] = m3_25
    m3_17["S"] = m3_9
    m3_18["E"] = m3_19
    m3_18["W"] = m3_17
    m3_18["N"] = m3_26
    m3_18["S"] = m3_10
    m3_19["E"] = m3_20
    m3_19["W"] = m3_18
    m3_19["N"] = m3_27
    m3_19["S"] = m3_11
    m3_20["E"] = m3_21
    m3_20["W"] = m3_19
    m3_20["N"] = m3_28
    m3_20["S"] = m3_12
    m3_21["E"] = m3_22
    m3_21["W"] = m3_20
    m3_21["N"] = m3_29
    m3_21["S"] = m3_13
    m3_22["E"] = m3_23
    m3_22["W"] = m3_21
    m3_22["N"] = m3_30
    m3_22["S"] = m3_14
    m3_23["E"] = m3_16
    m3_23["W"] = m3_22
    m3_23["N"] = m3_31
    m3_23["S"] = m3_15
    m3_24["E"] = m3_25
    m3_24["W"] = m3_31
    m3_24["N"] = m3_32
    m3_24["S"] = m3_16
    m3_25["E"] = m3_26
    m3_25["W"] = m3_24
    m3_25["N"] = m3_33
    m3_25["S"] = m3_17
    m3_26["E"] = m3_27
    m3_26["W"] = m3_25
    m3_26["N"] = m3_34
    m3_26["S"] = m3_18
    m3_27["E"] = m3_28
    m3_27["W"] = m3_26
    m3_27["N"] = m3_35
    m3_27["S"] = m3_19
    m3_28["E"] = m3_29
    m3_28["W"] = m3_27
    m3_28["N"] = m3_36
    m3_28["S"] = m3_20
    m3_29["E"] = m3_30
    m3_29["W"] = m3_28
    m3_29["N"] = m3_37
    m3_29["S"] = m3_21
    m3_30["E"] = m3_31
    m3_30["W"] = m3_29
    m3_30["N"] = m3_38
    m3_30["S"] = m3_22
    m3_31["E"] = m3_24
    m3_31["W"] = m3_30
    m3_31["N"] = m3_39
    m3_31["S"] = m3_23
    m3_32["E"] = m3_33
    m3_32["W"] = m3_39
    m3_32["N"] = m3_40
    m3_32["S"] = m3_24
    m3_33["E"] = m3_34
    m3_33["W"] = m3_32
    m3_33["N"] = m3_41
    m3_33["S"] = m3_25
    m3_34["E"] = m3_35
    m3_34["W"] = m3_33
    m3_34["N"] = m3_42
    m3_34["S"] = m3_26
    m3_35["E"] = m3_36
    m3_35["W"] = m3_34
    m3_35["N"] = m3_43
    m3_35["S"] = m3_27
    m3_36["E"] = m3_37
    m3_36["W"] = m3_35
    m3_36["N"] = m3_44
    m3_36["S"] = m3_28
    m3_37["E"] = m3_38
    m3_37["W"] = m3_36
    m3_37["N"] = m3_45
    m3_37["S"] = m3_29
    m3_38["E"] = m3_39
    m3_38["W"] = m3_37
    m3_38["N"] = m3_46
    m3_38["S"] = m3_30
    m3_39["E"] = m3_32
    m3_39["W"] = m3_38
    m3_39["N"] = m3_47
    m3_39["S"] = m3_31
    m3_40["E"] = m3_41
    m3_40["W"] = m3_47
    m3_40["N"] = m3_48
    m3_40["S"] = m3_32
    m3_41["E"] = m3_42
    m3_41["W"] = m3_40
    m3_41["N"] = m3_49
    m3_41["S"] = m3_33
    m3_42["E"] = m3_43
    m3_42["W"] = m3_41
    m3_42["N"] = m3_50
    m3_42["S"] = m3_34
    m3_43["E"] = m3_44
    m3_43["W"] = m3_42
    m3_43["N"] = m3_51
    m3_43["S"] = m3_35
    m3_44["E"] = m3_45
    m3_44["W"] = m3_43
    m3_44["N"] = m3_52
    m3_44["S"] = m3_36
    m3_45["E"] = m3_46
    m3_45["W"] = m3_44
    m3_45["N"] = m3_53
    m3_45["S"] = m3_37
    m3_46["E"] = m3_47
    m3_46["W"] = m3_45
    m3_46["N"] = m3_54
    m3_46["S"] = m3_38
    m3_47["E"] = m3_40
    m3_47["W"] = m3_46
    m3_47["N"] = m3_55
    m3_47["S"] = m3_39
    m3_48["E"] = m3_49
    m3_48["W"] = m3_55
    m3_48["N"] = m3_56
    m3_48["S"] = m3_40
    m3_49["E"] = m3_50
    m3_49["W"] = m3_48
    m3_49["N"] = m3_57
    m3_49["S"] = m3_41
    m3_50["E"] = m3_51
    m3_50["W"] = m3_49
    m3_50["N"] = m3_58
    m3_50["S"] = m3_42
    m3_51["E"] = m3_52
    m3_51["W"] = m3_50
    m3_51["N"] = m3_59
    m3_51["S"] = m3_43
    m3_52["E"] = m3_53
    m3_52["W"] = m3_51
    m3_52["N"] = m3_60
    m3_52["S"] = m3_44
    m3_53["E"] = m3_54
    m3_53["W"] = m3_52
    m3_53["N"] = m3_61
    m3_53["S"] = m3_45
    m3_54["E"] = m3_55
    m3_54["W"] = m3_53
    m3_54["N"] = m3_62
    m3_54["S"] = m3_46
    m3_55["E"] = m3_48
    m3_55["W"] = m3_54
    m3_55["N"] = m3_63
    m3_55["S"] = m3_47
    m3_56["E"] = m3_57
    m3_56["W"] = m3_63
    m3_56["N"] = m3_0
    m3_56["S"] = m3_48
    m3_57["E"] = m3_58
    m3_57["W"] = m3_56
    m3_57["N"] = m3_1
    m3_57["S"] = m3_49
    m3_58["E"] = m3_59
    m3_58["W"] = m3_57
    m3_58["N"] = m3_2
    m3_58["S"] = m3_50
    m3_59["E"] = m3_60
    m3_59["W"] = m3_58
    m3_59["N"] = m3_3
    m3_59["S"] = m3_51
    m3_60["E"] = m3_61
    m3_60["W"] = m3_59
    m3_60["N"] = m3_4
    m3_60["S"] = m3_52
    m3_61["E"] = m3_62
    m3_61["W"] = m3_60
    m3_61["N"] = m3_5
    m3_61["S"] = m3_53
    m3_62["E"] = m3_63
    m3_62["W"] = m3_61
    m3_62["N"] = m3_6
    m3_62["S"] = m3_54
    m3_63["E"] = m3_56
    m3_63["W"] = m3_62
    m3_63["N"] = m3_7
    m3_63["S"] = m3_55
    m2_0 = {0: 0, "D": m3_0}
    m2_1 = {0: 0, "D": m3_1}
    m2_2 = {0: 0, "D": m3_2}
    m2_3 = {0: 0, "D": m3_3}
    m2_4 = {0: 0, "D": m3_4}
    m2_5 = {0: 0, "D": m3_5}
    m2_6 = {0: 0, "D": m3_6}
    m2_7 = {0: 0, "D": m3_7}
    m2_8 = {0: 0, "D": m3_8}
    m2_9 = {0: 0, "D": m3_9}
    m2_10 = {0: 0, "D": m3_10}
    m2_11 = {0: 0, "D": m3_11}
    m2_12 = {0: 0, "D": m3_12}
    m2_13 = {0: 0, "D": m3_13}
    m2_14 = {0: 0, "D": m3_14}
    m2_15 = {0: 0, "D": m3_15}
    m2_16 = {0: 0, "D": m3_16}
    m2_17 = {0: 0, "D": m3_17}
    m2_18 = {0: 0, "D": m3_18}
    m2_19 = {0: 0, "D": m3_19}
    m2_20 = {0: 0, "D": m3_20}
    m2_21 = {0: 0, "D": m3_21}
    m2_22 = {0: 0, "D": m3_22}
    m2_23 = {0: 0, "D": m3_23}
    m2_24 = {0: 0, "D": m3_24}
    m2_25 = {0: 0, "D": m3_25}
    m2_26 = {0: 0, "D": m3_26}
    m2_27 = {0: 0, "D": m3_27}
    m2_28 = {0: 0, "D": m3_28}
    m2_29 = {0: 0, "D": m3_29}
    m2_30 = {0: 0, "D": m3_30}
    m2_31 = {0: 0, "D": m3_31}
    m2_32 = {0: 0, "D": m3_32}
    m2_33 = {0: 0, "D": m3_33}
    m2_34 = {0: 0, "D": m3_34}
    m2_35 = {0: 0, "D": m3_35}
    m2_36 = {0: 0, "D": m3_36}
    m2_37 = {0: 0, "D": m3_37}
    m2_38 = {0: 0, "D": m3_38}
    m2_39 = {0: 0, "D": m3_39}
    m2_40 = {0: 0, "D": m3_40}
    m2_41 = {0: 0, "D": m3_41}
    m2_42 = {0: 0, "D": m3_42}
    m2_43 = {0: 0, "D": m3_43}
    m2_44 = {0: 0, "D": m3_44}
    m2_45 = {0: 0, "D": m3_45}
    m2_46 = {0: 0, "D": m3_46}
    m2_47 = {0: 0, "D": m3_47}
    m2_48 = {0: 0, "D": m3_48}
    m2_49 = {0: 0, "D": m3_49}
    m2_50 = {0: 0, "D": m3_50}
    m2_51 = {0: 0, "D": m3_51}
    m2_52 = {0: 0, "D": m3_52}
    m2_53 = {0: 0, "D": m3_53}
    m2_54 = {0: 0, "D": m3_54}
    m2_55 = {0: 0, "D": m3_55}
    m2_56 = {0: 0, "D": m3_56}
    m2_57 = {0: 0, "D": m3_57}
    m2_58 = {0: 0, "D": m3_58}
    m2_59 = {0: 0, "D": m3_59}
    m2_60 = {0: 0, "D": m3_60}
    m2_61 = {0: 0, "D": m3_61}
    m2_62 = {0: 0, "D": m3_62}
    m2_63 = {0: 0, "D": m3_63}
    m2_0["E"] = m2_1
    m2_0["W"] = m2_7
    m2_0["N"] = m2_8
    m2_0["S"] = m2_56
    m2_1["E"] = m2_2
    m2_1["W"] = m2_0
    m2_1["N"] = m2_9
    m2_1["S"] = m2_57
    m2_2["E"] = m2_3
    m2_2["W"] = m2_1
    m2_2["N"] = m2_10
    m2_2["S"] = m2_58
    m2_3["E"] = m2_4
    m2_3["W"] = m2_2
    m2_3["N"] = m2_11
    m2_3["S"] = m2_59
    m2_4["E"] = m2_5
    m2_4["W"] = m2_3
    m2_4["N"] = m2_12
    m2_4["S"] = m2_60
    m2_5["E"] = m2_6
    m2_5["W"] = m2_4
    m2_5["N"] = m2_13
    m2_5["S"] = m2_61
    m2_6["E"] = m2_7
    m2_6["W"] = m2_5
    m2_6["N"] = m2_14
    m2_6["S"] = m2_62
    m2_7["E"] = m2_0
    m2_7["W"] = m2_6
    m2_7["N"] = m2_15
    m2_7["S"] = m2_63
    m2_8["E"] = m2_9
    m2_8["W"] = m2_15
    m2_8["N"] = m2_16
    m2_8["S"] = m2_0
    m2_9["E"] = m2_10
    m2_9["W"] = m2_8
    m2_9["N"] = m2_17
    m2_9["S"] = m2_1
    m2_10["E"] = m2_11
    m2_10["W"] = m2_9
    m2_10["N"] = m2_18
    m2_10["S"] = m2_2
    m2_11["E"] = m2_12
    m2_11["W"] = m2_10
    m2_11["N"] = m2_19
    m2_11["S"] = m2_3
    m2_12["E"] = m2_13
    m2_12["W"] = m2_11
    m2_12["N"] = m2_20
    m2_12["S"] = m2_4
    m2_13["E"] = m2_14
    m2_13["W"] = m2_12
    m2_13["N"] = m2_21
    m2_13["S"] = m2_5
    m2_14["E"] = m2_15
    m2_14["W"] = m2_13
    m2_14["N"] = m2_22
    m2_14["S"] = m2_6
    m2_15["E"] = m2_8
    m2_15["W"] = m2_14
    m2_15["N"] = m2_23
    m2_15["S"] = m2_7
    m2_16["E"] = m2_17
    m2_16["W"] = m2_23
    m2_16["N"] = m2_24
    m2_16["S"] = m2_8
    m2_17["E"] = m2_18
    m2_17["W"] = m2_16
    m2_17["N"] = m2_25
    m2_17["S"] = m2_9
    m2_18["E"] = m2_19
    m2_18["W"] = m2_17
    m2_18["N"] = m2_26
    m2_18["S"] = m2_10
    m2_19["E"] = m2_20
    m2_19["W"] = m2_18
    m2_19["N"] = m2_27
    m2_19["S"] = m2_11
    m2_20["E"] = m2_21
    m2_20["W"] = m2_19
    m2_20["N"] = m2_28
    m2_20["S"] = m2_12
    m2_21["E"] = m2_22
    m2_21["W"] = m2_20
    m2_21["N"] = m2_29
    m2_21["S"] = m2_13
    m2_22["E"] = m2_23
    m2_22["W"] = m2_21
    m2_22["N"] = m2_30
    m2_22["S"] = m2_14
    m2_23["E"] = m2_16
    m2_23["W"] = m2_22
    m2_23["N"] = m2_31
    m2_23["S"] = m2_15
    m2_24["E"] = m2_25
    m2_24["W"] = m2_31
    m2_24["N"] = m2_32
    m2_24["S"] = m2_16
    m2_25["E"] = m2_26
    m2_25["W"] = m2_24
    m2_25["N"] = m2_33
    m2_25["S"] = m2_17
    m2_26["E"] = m2_27
    m2_26["W"] = m2_25
    m2_26["N"] = m2_34
    m2_26["S"] = m2_18
    m2_27["E"] = m2_28
    m2_27["W"] = m2_26
    m2_27["N"] = m2_35
    m2_27["S"] = m2_19
    m2_28["E"] = m2_29
    m2_28["W"] = m2_27
    m2_28["N"] = m2_36
    m2_28["S"] = m2_20
    m2_29["E"] = m2_30
    m2_29["W"] = m2_28
    m2_29["N"] = m2_37
    m2_29["S"] = m2_21
    m2_30["E"] = m2_31
    m2_30["W"] = m2_29
    m2_30["N"] = m2_38
    m2_30["S"] = m2_22
    m2_31["E"] = m2_24
    m2_31["W"] = m2_30
    m2_31["N"] = m2_39
    m2_31["S"] = m2_23
    m2_32["E"] = m2_33
    m2_32["W"] = m2_39
    m2_32["N"] = m2_40
    m2_32["S"] = m2_24
    m2_33["E"] = m2_34
    m2_33["W"] = m2_32
    m2_33["N"] = m2_41
    m2_33["S"] = m2_25
    m2_34["E"] = m2_35
    m2_34["W"] = m2_33
    m2_34["N"] = m2_42
    m2_34["S"] = m2_26
    m2_35["E"] = m2_36
    m2_35["W"] = m2_34
    m2_35["N"] = m2_43
    m2_35["S"] = m2_27
    m2_36["E"] = m2_37
    m2_36["W"] = m2_35
    m2_36["N"] = m2_44
    m2_36["S"] = m2_28
    m2_37["E"] = m2_38
    m2_37["W"] = m2_36
    m2_37["N"] = m2_45
    m2_37["S"] = m2_29
    m2_38["E"] = m2_39
    m2_38["W"] = m2_37
    m2_38["N"] = m2_46
    m2_38["S"] = m2_30
    m2_39["E"] = m2_32
    m2_39["W"] = m2_38
    m2_39["N"] = m2_47
    m2_39["S"] = m2_31
    m2_40["E"] = m2_41
    m2_40["W"] = m2_47
    m2_40["N"] = m2_48
    m2_40["S"] = m2_32
    m2_41["E"] = m2_42
    m2_41["W"] = m2_40
    m2_41["N"] = m2_49
    m2_41["S"] = m2_33
    m2_42["E"] = m2_43
    m2_42["W"] = m2_41
    m2_42["N"] = m2_50
    m2_42["S"] = m2_34
    m2_43["E"] = m2_44
    m2_43["W"] = m2_42
    m2_43["N"] = m2_51
    m2_43["S"] = m2_35
    m2_44["E"] = m2_45
    m2_44["W"] = m2_43
    m2_44["N"] = m2_52
    m2_44["S"] = m2_36
    m2_45["E"] = m2_46
    m2_45["W"] = m2_44
    m2_45["N"] = m2_53
    m2_45["S"] = m2_37
    m2_46["E"] = m2_47
    m2_46["W"] = m2_45
    m2_46["N"] = m2_54
    m2_46["S"] = m2_38
    m2_47["E"] = m2_40
    m2_47["W"] = m2_46
    m2_47["N"] = m2_55
    m2_47["S"] = m2_39
    m2_48["E"] = m2_49
    m2_48["W"] = m2_55
    m2_48["N"] = m2_56
    m2_48["S"] = m2_40
    m2_49["E"] = m2_50
    m2_49["W"] = m2_48
    m2_49["N"] = m2_57
    m2_49["S"] = m2_41
    m2_50["E"] = m2_51
    m2_50["W"] = m2_49
    m2_50["N"] = m2_58
    m2_50["S"] = m2_42
    m2_51["E"] = m2_52
    m2_51["W"] = m2_50
    m2_51["N"] = m2_59
    m2_51["S"] = m2_43
    m2_52["E"] = m2_53
    m2_52["W"] = m2_51
    m2_52["N"] = m2_60
    m2_52["S"] = m2_44
    m2_53["E"] = m2_54
    m2_53["W"] = m2_52
    m2_53["N"] = m2_61
    m2_53["S"] = m2_45
    m2_54["E"] = m2_55
    m2_54["W"] = m2_53
    m2_54["N"] = m2_62
    m2_54["S"] = m2_46
    m2_55["E"] = m2_48
    m2_55["W"] = m2_54
    m2_55["N"] = m2_63
    m2_55["S"] = m2_47
    m2_56["E"] = m2_57
    m2_56["W"] = m2_63
    m2_56["N"] = m2_0
    m2_56["S"] = m2_48
    m2_57["E"] = m2_58
    m2_57["W"] = m2_56
    m2_57["N"] = m2_1
    m2_57["S"] = m2_49
    m2_58["E"] = m2_59
    m2_58["W"] = m2_57
    m2_58["N"] = m2_2
    m2_58["S"] = m2_50
    m2_59["E"] = m2_60
    m2_59["W"] = m2_58
    m2_59["N"] = m2_3
    m2_59["S"] = m2_51
    m2_60["E"] = m2_61
    m2_60["W"] = m2_59
    m2_60["N"] = m2_4
    m2_60["S"] = m2_52
    m2_61["E"] = m2_62
    m2_61["W"] = m2_60
    m2_61["N"] = m2_5
    m2_61["S"] = m2_53
    m2_62["E"] = m2_63
    m2_62["W"] = m2_61
    m2_62["N"] = m2_6
    m2_62["S"] = m2_54
    m2_63["E"] = m2_56
    m2_63["W"] = m2_62
    m2_63["N"] = m2_7
    m2_63["S"] = m2_55
    m1_0 = {0: 0, "D": m2_0}
    m1_1 = {0: 0, "D": m2_1}
    m1_2 = {0: 0, "D": m2_2}
    m1_3 = {0: 0, "D": m2_3}
    m1_4 = {0: 0, "D": m2_4}
    m1_5 = {0: 0, "D": m2_5}
    m1_6 = {0: 0, "D": m2_6}
    m1_7 = {0: 0, "D": m2_7}
    m1_8 = {0: 0, "D": m2_8}
    m1_9 = {0: 0, "D": m2_9}
    m1_10 = {0: 0, "D": m2_10}
    m1_11 = {0: 0, "D": m2_11}
    m1_12 = {0: 0, "D": m2_12}
    m1_13 = {0: 0, "D": m2_13}
    m1_14 = {0: 0, "D": m2_14}
    m1_15 = {0: 0, "D": m2_15}
    m1_16 = {0: 0, "D": m2_16}
    m1_17 = {0: 0, "D": m2_17}
    m1_18 = {0: 0, "D": m2_18}
    m1_19 = {0: 0, "D": m2_19}
    m1_20 = {0: 0, "D": m2_20}
    m1_21 = {0: 0, "D": m2_21}
    m1_22 = {0: 0, "D": m2_22}
    m1_23 = {0: 0, "D": m2_23}
    m1_24 = {0: 0, "D": m2_24}
    m1_25 = {0: 0, "D": m2_25}
    m1_26 = {0: 0, "D": m2_26}
    m1_27 = {0: 0, "D": m2_27}
    m1_28 = {0: 0, "D": m2_28}
    m1_29 = {0: 0, "D": m2_29}
    m1_30 = {0: 0, "D": m2_30}
    m1_31 = {0: 0, "D": m2_31}
    m1_32 = {0: 0, "D": m2_32}
    m1_33 = {0: 0, "D": m2_33}
    m1_34 = {0: 0, "D": m2_34}
    m1_35 = {0: 0, "D": m2_35}
    m1_36 = {0: 0, "D": m2_36}
    m1_37 = {0: 0, "D": m2_37}
    m1_38 = {0: 0, "D": m2_38}
    m1_39 = {0: 0, "D": m2_39}
    m1_40 = {0: 0, "D": m2_40}
    m1_41 = {0: 0, "D": m2_41}
    m1_42 = {0: 0, "D": m2_42}
    m1_43 = {0: 0, "D": m2_43}
    m1_44 = {0: 0, "D": m2_44}
    m1_45 = {0: 0, "D": m2_45}
    m1_46 = {0: 0, "D": m2_46}
    m1_47 = {0: 0, "D": m2_47}
    m1_48 = {0: 0, "D": m2_48}
    m1_49 = {0: 0, "D": m2_49}
    m1_50 = {0: 0, "D": m2_50}
    m1_51 = {0: 0, "D": m2_51}
    m1_52 = {0: 0, "D": m2_52}
    m1_53 = {0: 0, "D": m2_53}
    m1_54 = {0: 0, "D": m2_54}
    m1_55 = {0: 0, "D": m2_55}
    m1_56 = {0: 0, "D": m2_56}
    m1_57 = {0: 0, "D": m2_57}
    m1_58 = {0: 0, "D": m2_58}
    m1_59 = {0: 0, "D": m2_59}
    m1_60 = {0: 0, "D": m2_60}
    m1_61 = {0: 0, "D": m2_61}
    m1_62 = {0: 0, "D": m2_62}
    m1_63 = {0: 0, "D": m2_63}
    m1_0["E"] = m1_1
    m1_0["W"] = m1_7
    m1_0["N"] = m1_8
    m1_0["S"] = m1_56
    m1_1["E"] = m1_2
    m1_1["W"] = m1_0
    m1_1["N"] = m1_9
    m1_1["S"] = m1_57
    m1_2["E"] = m1_3
    m1_2["W"] = m1_1
    m1_2["N"] = m1_10
    m1_2["S"] = m1_58
    m1_3["E"] = m1_4
    m1_3["W"] = m1_2
    m1_3["N"] = m1_11
    m1_3["S"] = m1_59
    m1_4["E"] = m1_5
    m1_4["W"] = m1_3
    m1_4["N"] = m1_12
    m1_4["S"] = m1_60
    m1_5["E"] = m1_6
    m1_5["W"] = m1_4
    m1_5["N"] = m1_13
    m1_5["S"] = m1_61
    m1_6["E"] = m1_7
    m1_6["W"] = m1_5
    m1_6["N"] = m1_14
    m1_6["S"] = m1_62
    m1_7["E"] = m1_0
    m1_7["W"] = m1_6
    m1_7["N"] = m1_15
    m1_7["S"] = m1_63
    m1_8["E"] = m1_9
    m1_8["W"] = m1_15
    m1_8["N"] = m1_16
    m1_8["S"] = m1_0
    m1_9["E"] = m1_10
    m1_9["W"] = m1_8
    m1_9["N"] = m1_17
    m1_9["S"] = m1_1
    m1_10["E"] = m1_11
    m1_10["W"] = m1_9
    m1_10["N"] = m1_18
    m1_10["S"] = m1_2
    m1_11["E"] = m1_12
    m1_11["W"] = m1_10
    m1_11["N"] = m1_19
    m1_11["S"] = m1_3
    m1_12["E"] = m1_13
    m1_12["W"] = m1_11
    m1_12["N"] = m1_20
    m1_12["S"] = m1_4
    m1_13["E"] = m1_14
    m1_13["W"] = m1_12
    m1_13["N"] = m1_21
    m1_13["S"] = m1_5
    m1_14["E"] = m1_15
    m1_14["W"] = m1_13
    m1_14["N"] = m1_22
    m1_14["S"] = m1_6
    m1_15["E"] = m1_8
    m1_15["W"] = m1_14
    m1_15["N"] = m1_23
    m1_15["S"] = m1_7
    m1_16["E"] = m1_17
    m1_16["W"] = m1_23
    m1_16["N"] = m1_24
    m1_16["S"] = m1_8
    m1_17["E"] = m1_18
    m1_17["W"] = m1_16
    m1_17["N"] = m1_25
    m1_17["S"] = m1_9
    m1_18["E"] = m1_19
    m1_18["W"] = m1_17
    m1_18["N"] = m1_26
    m1_18["S"] = m1_10
    m1_19["E"] = m1_20
    m1_19["W"] = m1_18
    m1_19["N"] = m1_27
    m1_19["S"] = m1_11
    m1_20["E"] = m1_21
    m1_20["W"] = m1_19
    m1_20["N"] = m1_28
    m1_20["S"] = m1_12
    m1_21["E"] = m1_22
    m1_21["W"] = m1_20
    m1_21["N"] = m1_29
    m1_21["S"] = m1_13
    m1_22["E"] = m1_23
    m1_22["W"] = m1_21
    m1_22["N"] = m1_30
    m1_22["S"] = m1_14
    m1_23["E"] = m1_16
    m1_23["W"] = m1_22
    m1_23["N"] = m1_31
    m1_23["S"] = m1_15
    m1_24["E"] = m1_25
    m1_24["W"] = m1_31
    m1_24["N"] = m1_32
    m1_24["S"] = m1_16
    m1_25["E"] = m1_26
    m1_25["W"] = m1_24
    m1_25["N"] = m1_33
    m1_25["S"] = m1_17
    m1_26["E"] = m1_27
    m1_26["W"] = m1_25
    m1_26["N"] = m1_34
    m1_26["S"] = m1_18
    m1_27["E"] = m1_28
    m1_27["W"] = m1_26
    m1_27["N"] = m1_35
    m1_27["S"] = m1_19
    m1_28["E"] = m1_29
    m1_28["W"] = m1_27
    m1_28["N"] = m1_36
    m1_28["S"] = m1_20
    m1_29["E"] = m1_30
    m1_29["W"] = m1_28
    m1_29["N"] = m1_37
    m1_29["S"] = m1_21
    m1_30["E"] = m1_31
    m1_30["W"] = m1_29
    m1_30["N"] = m1_38
    m1_30["S"] = m1_22
    m1_31["E"] = m1_24
    m1_31["W"] = m1_30
    m1_31["N"] = m1_39
    m1_31["S"] = m1_23
    m1_32["E"] = m1_33
    m1_32["W"] = m1_39
    m1_32["N"] = m1_40
    m1_32["S"] = m1_24
    m1_33["E"] = m1_34
    m1_33["W"] = m1_32
    m1_33["N"] = m1_41
    m1_33["S"] = m1_25
    m1_34["E"] = m1_35
    m1_34["W"] = m1_33
    m1_34["N"] = m1_42
    m1_34["S"] = m1_26
    m1_35["E"] = m1_36
    m1_35["W"] = m1_34
    m1_35["N"] = m1_43
    m1_35["S"] = m1_27
    m1_36["E"] = m1_37
    m1_36["W"] = m1_35
    m1_36["N"] = m1_44
    m1_36["S"] = m1_28
    m1_37["E"] = m1_38
    m1_37["W"] = m1_36
    m1_37["N"] = m1_45
    m1_37["S"] = m1_29
    m1_38["E"] = m1_39
    m1_38["W"] = m1_37
    m1_38["N"] = m1_46
    m1_38["S"] = m1_30
    m1_39["E"] = m1_32
    m1_39["W"] = m1_38
    m1_39["N"] = m1_47
    m1_39["S"] = m1_31
    m1_40["E"] = m1_41
    m1_40["W"] = m1_47
    m1_40["N"] = m1_48
    m1_40["S"] = m1_32
    m1_41["E"] = m1_42
    m1_41["W"] = m1_40
    m1_41["N"] = m1_49
    m1_41["S"] = m1_33
    m1_42["E"] = m1_43
    m1_42["W"] = m1_41
    m1_42["N"] = m1_50
    m1_42["S"] = m1_34
    m1_43["E"] = m1_44
    m1_43["W"] = m1_42
    m1_43["N"] = m1_51
    m1_43["S"] = m1_35
    m1_44["E"] = m1_45
    m1_44["W"] = m1_43
    m1_44["N"] = m1_52
    m1_44["S"] = m1_36
    m1_45["E"] = m1_46
    m1_45["W"] = m1_44
    m1_45["N"] = m1_53
    m1_45["S"] = m1_37
    m1_46["E"] = m1_47
    m1_46["W"] = m1_45
    m1_46["N"] = m1_54
    m1_46["S"] = m1_38
    m1_47["E"] = m1_40
    m1_47["W"] = m1_46
    m1_47["N"] = m1_55
    m1_47["S"] = m1_39
    m1_48["E"] = m1_49
    m1_48["W"] = m1_55
    m1_48["N"] = m1_56
    m1_48["S"] = m1_40
    m1_49["E"] = m1_50
    m1_49["W"] = m1_48
    m1_49["N"] = m1_57
    m1_49["S"] = m1_41
    m1_50["E"] = m1_51
    m1_50["W"] = m1_49
    m1_50["N"] = m1_58
    m1_50["S"] = m1_42
    m1_51["E"] = m1_52
    m1_51["W"] = m1_50
    m1_51["N"] = m1_59
    m1_51["S"] = m1_43
    m1_52["E"] = m1_53
    m1_52["W"] = m1_51
    m1_52["N"] = m1_60
    m1_52["S"] = m1_44
    m1_53["E"] = m1_54
    m1_53["W"] = m1_52
    m1_53["N"] = m1_61
    m1_53["S"] = m1_45
    m1_54["E"] = m1_55
    m1_54["W"] = m1_53
    m1_54["N"] = m1_62
    m1_54["S"] = m1_46
    m1_55["E"] = m1_48
    m1_55["W"] = m1_54
    m1_55["N"] = m1_63
    m1_55["S"] = m1_47
    m1_56["E"] = m1_57
    m1_56["W"] = m1_63
    m1_56["N"] = m1_0
    m1_56["S"] = m1_48
    m1_57["E"] = m1_58
    m1_57["W"] = m1_56
    m1_57["N"] = m1_1
    m1_57["S"] = m1_49
    m1_58["E"] = m1_59
    m1_58["W"] = m1_57
    m1_58["N"] = m1_2
    m1_58["S"] = m1_50
    m1_59["E"] = m1_60
    m1_59["W"] = m1_58
    m1_59["N"] = m1_3
    m1_59["S"] = m1_51
    m1_60["E"] = m1_61
    m1_60["W"] = m1_59
    m1_60["N"] = m1_4
    m1_60["S"] = m1_52
    m1_61["E"] = m1_62
    m1_61["W"] = m1_60
    m1_61["N"] = m1_5
    m1_61["S"] = m1_53
    m1_62["E"] = m1_63
    m1_62["W"] = m1_61
    m1_62["N"] = m1_6
    m1_62["S"] = m1_54
    m1_63["E"] = m1_56
    m1_63["W"] = m1_62
    m1_63["N"] = m1_7
    m1_63["S"] = m1_55
    s_2_2 = {"D": m1_18}
    s_3_2 = {"D": m1_19}
    s_4_2 = {"D": m1_20}
    s_5_2 = {"D": m1_21}
    s_2_3 = {"D": m1_26}
    s_3_3 = {"D": m1_27}
    s_4_3 = {"D": m1_28}
    s_5_3 = {"D": m1_29}
    s_2_4 = {"D": m1_34}
    s_3_4 = {"D": m1_35}
    s_4_4 = {"D": m1_36}
    s_5_4 = {"D": m1_37}
    s_2_5 = {"D": m1_42}
    s_3_5 = {"D": m1_43}
    s_4_5 = {"D": m1_44}
    s_5_5 = {"D": m1_45}
    return {
        (2, 2): (s_2_2, 2, (West, South)),
        (3, 2): (s_3_2, 1, (South,)),
        (4, 2): (s_4_2, 2, (East, South)),
        (5, 2): (s_5_2, 3, (East, East, South)),
        (2, 3): (s_2_3, 1, (West,)),
        (3, 3): (s_3_3, 0, ()),
        (4, 3): (s_4_3, 1, (East,)),
        (5, 3): (s_5_3, 2, (East, East)),
        (2, 4): (s_2_4, 2, (West, North)),
        (3, 4): (s_3_4, 1, (North,)),
        (4, 4): (s_4_4, 2, (East, North)),
        (5, 4): (s_5_4, 3, (East, East, North)),
        (2, 5): (s_2_5, 3, (West, North, North)),
        (3, 5): (s_3_5, 2, (North, North)),
        (4, 5): (s_4_5, 3, (East, North, North)),
        (5, 5): (s_5_5, 4, (East, East, North, North))
    }


if __name__ == "__main__":
    lb_treasure_map()
