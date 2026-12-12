from __builtins__ import *
# 完整轮时间：5:13.606（原版游戏随机 23 轮，累计 7212.938 游戏秒，95% 自适应 CI ±6.296 秒）。

def lb_mushrooms_single():
    h_min = 5
    early_stop = 96
    max_idle = 10

    rem_matches = 1875
    for batch in range(512):
        if rem_matches <= 0:
            if num_items(Items.Mushroom) >= 30000:
                return
            rem_matches = (30000 - num_items(Items.Mushroom) + 15) // 16
        clear()
        while get_ground_type() != Grounds.Mushroom:
            if not dig():
                return
        top = get_pos_z()
        ok_h = True
        for _ in range(h_min - 1):
            if get_ground_type() != Grounds.Mushroom:
                ok_h = False
                break
            dig()
        if not ok_h or get_ground_type() != Grounds.Mushroom:
            continue
        dig()
        if get_ground_type() == Grounds.Mushroom:
            h_actual = 6
        else:
            h_actual = 5
        bottom = top - h_actual
        min_stack_z = bottom + 2

        z_arr = []
        c_arr = []
        for _ in range(64):
            z_arr.append(0)
            c_arr.append(-1)

        rem_blocks = 0
        zc = get_pos_z()
        z_arr[0] = zc
        if zc > bottom:
            c_arr[0] = measure()
            rem_blocks += zc - bottom
        for nb, d in SPINE_READS[0]:
            zn = get_pos_z(d)
            z_arr[nb] = zn
            if zn > bottom:
                c_arr[nb] = measure(d)
                rem_blocks += zn - bottom

        for idx in range(1, 28):
            move(SPINE_DIRS[idx - 1])
            sc = SPINE_CELLS[idx]
            # 桥接格由相邻脊线揭盖，这里只走过。
            if sc in (15, 23, 32, 40):
                continue
            zc = get_pos_z()
            # 外侧两条脊线顺手向上一格配对，侧边仍有覆盖就继续挖开。
            if idx < 8 or idx > 18 and idx != 20:
                previous = SPINE_CELLS[idx - 1]
                if get_pos_z() > z_arr[previous] and z_arr[previous] >= top - 2:
                    color = measure()
                    if color != None and color == c_arr[previous]:
                        if zc == top and rem_matches > 0 and push(SPINE_BACK[idx - 1]):
                            rem_matches -= 1
                            z_arr[previous] -= 1
                            c_arr[previous] = measure(SPINE_BACK[idx - 1])
                            rem_blocks -= 1
                            zc = get_pos_z()
            if zc == top:
                dig()
                zc -= 1
            elif idx == 1:
                if get_pos_z(East) > top or get_pos_z(North) > top:
                    dig()
                    zc = get_pos_z()
            elif zc > top:
                while get_pos_z() > top:
                    dig()
                dig()
                zc = top - 1
            z_arr[sc] = zc
            if zc > bottom:
                c_arr[sc] = measure()
                rem_blocks += zc - bottom
            for nb, d in SPINE_READS[idx]:
                zn = get_pos_z(d)
                if zn > top:
                    dig()
                    zc = get_pos_z()
                    z_arr[sc] = zc
                    if zc > bottom:
                        c_arr[sc] = measure()
                    else:
                        c_arr[sc] = -1
                    zn = get_pos_z(d)
                z_arr[nb] = zn
                if zn <= top and zn > bottom:
                    c_arr[nb] = measure(d)
                    rem_blocks += zn - bottom

        cur = 55

        ready = []
        for a in range(64):
            ca = c_arr[a]
            if ca < 0:
                continue
            za = z_arr[a]
            nb = N0[a]
            if c_arr[nb] == ca:
                zn = z_arr[nb]
                if za > zn:
                    ready.append((a, nb, North))
                elif zn > za:
                    ready.append((nb, a, South))
            nb = N1[a]
            if c_arr[nb] == ca:
                zn = z_arr[nb]
                if za > zn:
                    ready.append((a, nb, East))
                elif zn > za:
                    ready.append((nb, a, West))

        idle = 0
        scan_cur = 0
        while rem_blocks > early_stop and rem_matches > 0:
            cu = c_arr[cur]
            zu = z_arr[cur]

            # 1+2：原地四邻直推（200t）与邻格反推（400t）合并一次扫描。
            if cu >= 0:
                v = -1
                rv = -1
                nb = N0[cur]
                if c_arr[nb] == cu:
                    zn = z_arr[nb]
                    if zn < zu:
                        v = nb
                        d = North
                    elif zn > zu:
                        rv = nb
                        rd = North
                        rbd = South
                if v < 0:
                    nb = N1[cur]
                    if c_arr[nb] == cu:
                        zn = z_arr[nb]
                        if zn < zu:
                            v = nb
                            d = East
                        elif rv < 0 and zn > zu:
                            rv = nb
                            rd = East
                            rbd = West
                if v < 0:
                    nb = N2[cur]
                    if c_arr[nb] == cu:
                        zn = z_arr[nb]
                        if zn < zu:
                            v = nb
                            d = South
                        elif rv < 0 and zn > zu:
                            rv = nb
                            rd = South
                            rbd = North
                if v < 0:
                    nb = N3[cur]
                    if c_arr[nb] == cu:
                        zn = z_arr[nb]
                        if zn < zu:
                            v = nb
                            d = West
                        elif rv < 0 and zn > zu:
                            rv = nb
                            rd = West
                            rbd = East
                if v >= 0:
                    push(d)
                    zu -= 1
                    z_arr[cur] = zu
                    zv = z_arr[v] - 1
                    z_arr[v] = zv
                    if zu > bottom:
                        nc = measure()
                    else:
                        nc = -1
                    c_arr[cur] = nc
                    if zv > bottom:
                        nv = measure(d)
                    else:
                        nv = -1
                    c_arr[v] = nv
                    rem_blocks -= 2
                    rem_matches -= 1
                    idle = 0
                    if nv >= 0:
                        add_edges(v, nv, zv, z_arr, c_arr, ready)
                    continue

                if rv >= 0:
                    old = cur
                    move(rd)
                    cur = rv
                    push(rbd)
                    zc = z_arr[cur] - 1
                    z_arr[cur] = zc
                    zu -= 1
                    z_arr[old] = zu
                    if zc > bottom:
                        nc = measure()
                    else:
                        nc = -1
                    c_arr[cur] = nc
                    if zu > bottom:
                        nv = measure(rbd)
                    else:
                        nv = -1
                    c_arr[old] = nv
                    rem_blocks -= 2
                    rem_matches -= 1
                    idle = 0
                    if nv >= 0:
                        add_edges(old, nv, zu, z_arr, c_arr, ready)
                    continue

            # 4：展开式两步过桥（600t）与双邻汇合（800t）。
            bm = -1
            fm = -1
            while cu >= 0:
                m = N0[cur]
                zm = z_arr[m]
                if zm < zu:
                    w = N0[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = North
                            pd2 = North
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = North
                            fpd2 = South
                    w = N1[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = North
                            pd2 = East
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = North
                            fpd2 = West
                    w = N3[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = North
                            pd2 = West
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = North
                            fpd2 = East
                m = N1[cur]
                zm = z_arr[m]
                if zm < zu:
                    w = N0[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = East
                            pd2 = North
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = East
                            fpd2 = South
                    w = N1[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = East
                            pd2 = East
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = East
                            fpd2 = West
                    w = N2[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = East
                            pd2 = South
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = East
                            fpd2 = North
                m = N2[cur]
                zm = z_arr[m]
                if zm < zu:
                    w = N1[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = South
                            pd2 = East
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = South
                            fpd2 = West
                    w = N2[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = South
                            pd2 = South
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = South
                            fpd2 = North
                    w = N3[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = South
                            pd2 = West
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = South
                            fpd2 = East
                m = N3[cur]
                zm = z_arr[m]
                if zm < zu:
                    w = N0[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = West
                            pd2 = North
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = West
                            fpd2 = South
                    w = N2[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = West
                            pd2 = South
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = West
                            fpd2 = North
                    w = N3[m]
                    if c_arr[w] == cu:
                        zw = z_arr[w]
                        if zw <= zm:
                            bm = m
                            bw = w
                            md1 = West
                            pd2 = West
                            break
                        if fm < 0 and zw >= zm + 2:
                            fm = m
                            fw = w
                            fmd1 = West
                            fpd2 = East
                break

            if bm >= 0:
                push(md1)
                zu -= 1
                z_arr[cur] = zu
                if zu > bottom:
                    nc = measure()
                else:
                    nc = -1
                c_arr[cur] = nc
                old = cur
                move(md1)
                cur = bm
                push(pd2)
                zw = z_arr[bw] - 1
                z_arr[bw] = zw
                if zw > bottom:
                    nv = measure(pd2)
                else:
                    nv = -1
                c_arr[bw] = nv
                rem_blocks -= 2
                rem_matches -= 1
                idle = 0
                if nc >= 0:
                    add_edges(old, nc, zu, z_arr, c_arr, ready)
                if nv >= 0:
                    add_edges(bw, nv, zw, z_arr, c_arr, ready)
                continue

            if fm >= 0:
                push(fmd1)
                zu -= 1
                z_arr[cur] = zu
                if zu > bottom:
                    nc = measure()
                else:
                    nc = -1
                c_arr[cur] = nc
                old = cur
                cur = move_xy(cur, fw)
                push(fpd2)
                zw = z_arr[fw] - 1
                z_arr[fw] = zw
                if zw > bottom:
                    nv = measure()
                else:
                    nv = -1
                c_arr[fw] = nv
                rem_blocks -= 2
                rem_matches -= 1
                idle = 0
                if nc >= 0:
                    add_edges(old, nc, zu, z_arr, c_arr, ready)
                continue

            # 5：弹出LIFO就绪边；若距离>=3优先原地0移动异色堆叠蓄色。
            fa = -1
            cx = CELL_X[cur]
            cy = CELL_Y[cur]
            while ready:
                a, b, d = ready.pop()
                if c_arr[a] == c_arr[b] and z_arr[a] > z_arr[b]:
                    if idle < 3 and zu >= min_stack_z:
                        da = DX[CELL_X[a] - cx] + DX[CELL_Y[a] - cy]
                        if da >= 3:
                            sv = -1
                            best_zv = 999
                            nb = N0[cur]
                            if z_arr[nb] < zu and z_arr[nb] < best_zv:
                                best_zv = z_arr[nb]
                                sv = nb
                                sd = North
                            nb = N1[cur]
                            if z_arr[nb] < zu and z_arr[nb] < best_zv:
                                best_zv = z_arr[nb]
                                sv = nb
                                sd = East
                            nb = N2[cur]
                            if z_arr[nb] < zu and z_arr[nb] < best_zv:
                                best_zv = z_arr[nb]
                                sv = nb
                                sd = South
                            nb = N3[cur]
                            if z_arr[nb] < zu and z_arr[nb] < best_zv:
                                best_zv = z_arr[nb]
                                sv = nb
                                sd = West
                            if sv >= 0:
                                ready.append((a, b, d))
                                push(sd)
                                zu -= 1
                                z_arr[cur] = zu
                                zv = z_arr[sv] + 1
                                z_arr[sv] = zv
                                c_arr[sv] = cu
                                if zu > bottom:
                                    nc = measure()
                                else:
                                    nc = -1
                                c_arr[cur] = nc
                                idle += 1
                                add_edges(sv, cu, zv, z_arr, c_arr, ready)
                                fa = -2
                                break
                    fa = a
                    fb = b
                    fd = d
                    break

            if fa == -2:
                continue
            if fa >= 0:
                cur = move_xy(cur, fa)
                push(fd)
                za = z_arr[fa] - 1
                z_arr[fa] = za
                zb = z_arr[fb] - 1
                z_arr[fb] = zb
                if za > bottom:
                    nc = measure()
                else:
                    nc = -1
                c_arr[fa] = nc
                if zb > bottom:
                    nv = measure(fd)
                else:
                    nv = -1
                c_arr[fb] = nv
                rem_blocks -= 2
                rem_matches -= 1
                idle = 0
                if nv >= 0:
                    add_edges(fb, nv, zb, z_arr, c_arr, ready)
                continue

            # 6：就绪栈为空时，原地异色堆叠暴露新色。
            if idle >= max_idle:
                break
            if zu >= min_stack_z:
                sv = -1
                best_zv = 999
                nb = N0[cur]
                if z_arr[nb] < zu and z_arr[nb] < best_zv:
                    best_zv = z_arr[nb]
                    sv = nb
                    sd = North
                nb = N1[cur]
                if z_arr[nb] < zu and z_arr[nb] < best_zv:
                    best_zv = z_arr[nb]
                    sv = nb
                    sd = East
                nb = N2[cur]
                if z_arr[nb] < zu and z_arr[nb] < best_zv:
                    best_zv = z_arr[nb]
                    sv = nb
                    sd = South
                nb = N3[cur]
                if z_arr[nb] < zu and z_arr[nb] < best_zv:
                    best_zv = z_arr[nb]
                    sv = nb
                    sd = West
                if sv >= 0:
                    push(sd)
                    zu -= 1
                    z_arr[cur] = zu
                    zv = z_arr[sv] + 1
                    z_arr[sv] = zv
                    c_arr[sv] = cu
                    if zu > bottom:
                        nc = measure()
                    else:
                        nc = -1
                    c_arr[cur] = nc
                    idle += 1
                    add_edges(sv, cu, zv, z_arr, c_arr, ready)
                    continue

            # 7：O(1) 均摊环形游标兜底，找首个高柱向低邻堆叠。
            sa = -1
            tries = 64
            while tries:
                tries -= 1
                a = scan_cur
                scan_cur = (scan_cur + 1) % 64
                za = z_arr[a]
                if za < min_stack_z:
                    continue
                nb = N0[a]
                if z_arr[nb] < za:
                    sa = a
                    sv = nb
                    sd = North
                    break
                nb = N1[a]
                if z_arr[nb] < za:
                    sa = a
                    sv = nb
                    sd = East
                    break
                nb = N2[a]
                if z_arr[nb] < za:
                    sa = a
                    sv = nb
                    sd = South
                    break
                nb = N3[a]
                if z_arr[nb] < za:
                    sa = a
                    sv = nb
                    sd = West
                    break
            if sa < 0:
                break
            cur = move_xy(cur, sa)
            ca = c_arr[sa]
            push(sd)
            za = z_arr[sa] - 1
            z_arr[sa] = za
            zv = z_arr[sv] + 1
            z_arr[sv] = zv
            c_arr[sv] = ca
            if za > bottom:
                nc = measure()
            else:
                nc = -1
            c_arr[sa] = nc
            idle += 1
            add_edges(sv, ca, zv, z_arr, c_arr, ready)


def move_xy(cur, target):
    dx = CELL_X[target] - CELL_X[cur]
    dy = CELL_Y[target] - CELL_Y[cur]
    for d in ROUTES[dx * 15 + dy + 112]:
        move(d)
    return target


ROUTES = [
    (East, North),
    (East, North, North),
    (East, North, North, North),
    (East, North, North, North, North),
    (East, South, South, South),
    (East, South, South),
    (East, South),
    (East,),
    (East, North),
    (East, North, North),
    (East, North, North, North),
    (East, North, North, North, North),
    (East, South, South, South),
    (East, South, South),
    (East, South),
    (East, East, North),
    (East, East, North, North),
    (East, East, North, North, North),
    (East, East, North, North, North, North),
    (East, East, South, South, South),
    (East, East, South, South),
    (East, East, South),
    (East, East),
    (East, East, North),
    (East, East, North, North),
    (East, East, North, North, North),
    (East, East, North, North, North, North),
    (East, East, South, South, South),
    (East, East, South, South),
    (East, East, South),
    (East, East, East, North),
    (East, East, East, North, North),
    (East, East, East, North, North, North),
    (East, East, East, North, North, North, North),
    (East, East, East, South, South, South),
    (East, East, East, South, South),
    (East, East, East, South),
    (East, East, East),
    (East, East, East, North),
    (East, East, East, North, North),
    (East, East, East, North, North, North),
    (East, East, East, North, North, North, North),
    (East, East, East, South, South, South),
    (East, East, East, South, South),
    (East, East, East, South),
    (East, East, East, East, North),
    (East, East, East, East, North, North),
    (East, East, East, East, North, North, North),
    (East, East, East, East, North, North, North, North),
    (East, East, East, East, South, South, South),
    (East, East, East, East, South, South),
    (East, East, East, East, South),
    (East, East, East, East),
    (East, East, East, East, North),
    (East, East, East, East, North, North),
    (East, East, East, East, North, North, North),
    (East, East, East, East, North, North, North, North),
    (East, East, East, East, South, South, South),
    (East, East, East, East, South, South),
    (East, East, East, East, South),
    (West, West, West, North),
    (West, West, West, North, North),
    (West, West, West, North, North, North),
    (West, West, West, North, North, North, North),
    (West, West, West, South, South, South),
    (West, West, West, South, South),
    (West, West, West, South),
    (West, West, West),
    (West, West, West, North),
    (West, West, West, North, North),
    (West, West, West, North, North, North),
    (West, West, West, North, North, North, North),
    (West, West, West, South, South, South),
    (West, West, West, South, South),
    (West, West, West, South),
    (West, West, North),
    (West, West, North, North),
    (West, West, North, North, North),
    (West, West, North, North, North, North),
    (West, West, South, South, South),
    (West, West, South, South),
    (West, West, South),
    (West, West),
    (West, West, North),
    (West, West, North, North),
    (West, West, North, North, North),
    (West, West, North, North, North, North),
    (West, West, South, South, South),
    (West, West, South, South),
    (West, West, South),
    (West, North),
    (West, North, North),
    (West, North, North, North),
    (West, North, North, North, North),
    (West, South, South, South),
    (West, South, South),
    (West, South),
    (West,),
    (West, North),
    (West, North, North),
    (West, North, North, North),
    (West, North, North, North, North),
    (West, South, South, South),
    (West, South, South),
    (West, South),
    (North,),
    (North, North),
    (North, North, North),
    (North, North, North, North),
    (South, South, South),
    (South, South),
    (South,),
    (),
    (North,),
    (North, North),
    (North, North, North),
    (North, North, North, North),
    (South, South, South),
    (South, South),
    (South,),
    (East, North),
    (East, North, North),
    (East, North, North, North),
    (East, North, North, North, North),
    (East, South, South, South),
    (East, South, South),
    (East, South),
    (East,),
    (East, North),
    (East, North, North),
    (East, North, North, North),
    (East, North, North, North, North),
    (East, South, South, South),
    (East, South, South),
    (East, South),
    (East, East, North),
    (East, East, North, North),
    (East, East, North, North, North),
    (East, East, North, North, North, North),
    (East, East, South, South, South),
    (East, East, South, South),
    (East, East, South),
    (East, East),
    (East, East, North),
    (East, East, North, North),
    (East, East, North, North, North),
    (East, East, North, North, North, North),
    (East, East, South, South, South),
    (East, East, South, South),
    (East, East, South),
    (East, East, East, North),
    (East, East, East, North, North),
    (East, East, East, North, North, North),
    (East, East, East, North, North, North, North),
    (East, East, East, South, South, South),
    (East, East, East, South, South),
    (East, East, East, South),
    (East, East, East),
    (East, East, East, North),
    (East, East, East, North, North),
    (East, East, East, North, North, North),
    (East, East, East, North, North, North, North),
    (East, East, East, South, South, South),
    (East, East, East, South, South),
    (East, East, East, South),
    (East, East, East, East, North),
    (East, East, East, East, North, North),
    (East, East, East, East, North, North, North),
    (East, East, East, East, North, North, North, North),
    (East, East, East, East, South, South, South),
    (East, East, East, East, South, South),
    (East, East, East, East, South),
    (East, East, East, East),
    (East, East, East, East, North),
    (East, East, East, East, North, North),
    (East, East, East, East, North, North, North),
    (East, East, East, East, North, North, North, North),
    (East, East, East, East, South, South, South),
    (East, East, East, East, South, South),
    (East, East, East, East, South),
    (West, West, West, North),
    (West, West, West, North, North),
    (West, West, West, North, North, North),
    (West, West, West, North, North, North, North),
    (West, West, West, South, South, South),
    (West, West, West, South, South),
    (West, West, West, South),
    (West, West, West),
    (West, West, West, North),
    (West, West, West, North, North),
    (West, West, West, North, North, North),
    (West, West, West, North, North, North, North),
    (West, West, West, South, South, South),
    (West, West, West, South, South),
    (West, West, West, South),
    (West, West, North),
    (West, West, North, North),
    (West, West, North, North, North),
    (West, West, North, North, North, North),
    (West, West, South, South, South),
    (West, West, South, South),
    (West, West, South),
    (West, West),
    (West, West, North),
    (West, West, North, North),
    (West, West, North, North, North),
    (West, West, North, North, North, North),
    (West, West, South, South, South),
    (West, West, South, South),
    (West, West, South),
    (West, North),
    (West, North, North),
    (West, North, North, North),
    (West, North, North, North, North),
    (West, South, South, South),
    (West, South, South),
    (West, South),
    (West,),
    (West, North),
    (West, North, North),
    (West, North, North, North),
    (West, North, North, North, North),
    (West, South, South, South),
    (West, South, South),
    (West, South)
]


def add_edges(p, cp, zp, z_arr, c_arr, ready):
    nb = N0[p]
    if c_arr[nb] == cp:
        zn = z_arr[nb]
        if zp > zn:
            ready.append((p, nb, North))
        elif zn > zp:
            ready.append((nb, p, South))
    nb = N1[p]
    if c_arr[nb] == cp:
        zn = z_arr[nb]
        if zp > zn:
            ready.append((p, nb, East))
        elif zn > zp:
            ready.append((nb, p, West))
    nb = N2[p]
    if c_arr[nb] == cp:
        zn = z_arr[nb]
        if zp > zn:
            ready.append((p, nb, South))
        elif zn > zp:
            ready.append((nb, p, North))
    nb = N3[p]
    if c_arr[nb] == cp:
        zn = z_arr[nb]
        if zp > zn:
            ready.append((p, nb, West))
        elif zn > zp:
            ready.append((nb, p, East))


CELL_X = [0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7]
CELL_Y = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7]
N0 = [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7]
N1 = [1, 2, 3, 4, 5, 6, 7, 0, 9, 10, 11, 12, 13, 14, 15, 8, 17, 18, 19, 20, 21, 22, 23, 16, 25, 26, 27, 28, 29, 30, 31, 24, 33, 34, 35, 36, 37, 38, 39, 32, 41, 42, 43, 44, 45, 46, 47, 40, 49, 50, 51, 52, 53, 54, 55, 48, 57, 58, 59, 60, 61, 62, 63, 56]
N2 = [56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55]
N3 = [7, 0, 1, 2, 3, 4, 5, 6, 15, 8, 9, 10, 11, 12, 13, 14, 23, 16, 17, 18, 19, 20, 21, 22, 31, 24, 25, 26, 27, 28, 29, 30, 39, 32, 33, 34, 35, 36, 37, 38, 47, 40, 41, 42, 43, 44, 45, 46, 55, 48, 49, 50, 51, 52, 53, 54, 63, 56, 57, 58, 59, 60, 61, 62]
SPINE_BACK = [West, West, West, West, West, West, West, South, South, South, East, East, East, East, East, East, East, South, South, South, West, West, West, West, West, West, West]
SPINE_READS = [
    [(8, North)],
    [(9, North)],
    [(10, North)],
    [(11, North)],
    [(12, North)],
    [(13, North)],
    [(14, North)],
    [(15, North)],
    [],
    [],
    [(39, North), (23, South)],
    [(38, North), (22, South)],
    [(37, North), (21, South)],
    [(36, North), (20, South)],
    [(35, North), (19, South)],
    [(34, North), (18, South)],
    [(33, North), (17, South)],
    [(32, North), (16, South)],
    [],
    [],
    [(56, North), (40, South)],
    [(57, North), (41, South)],
    [(58, North), (42, South)],
    [(59, North), (43, South)],
    [(60, North), (44, South)],
    [(61, North), (45, South)],
    [(62, North), (46, South)],
    [(63, North), (47, South)]
]

DX = [0, 1, 2, 3, 4, 3, 2, 1]
STEP_D = [0, 1, 2, 3, 4, -3, -2, -1]

SPINE_CELLS = [
    0, 1, 2, 3, 4, 5, 6, 7,
    15, 23,
    31, 30, 29, 28, 27, 26, 25, 24,
    32, 40,
    48, 49, 50, 51, 52, 53, 54, 55
]
SPINE_DIRS = [
    East, East, East, East, East, East, East,
    North, North, North,
    West, West, West, West, West, West, West,
    North, North, North,
    East, East, East, East, East, East, East
]


if __name__ == "__main__":
    lb_mushrooms_single()
