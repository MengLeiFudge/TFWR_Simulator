from __builtins__ import *
# 完整轮时间：4:54.329（原版游戏随机固定抽样 30 轮，普通 95% CI ±3.159 秒）。

def lb_mushrooms_single():
    h_min = 5
    early_stop = 96
    max_idle = 6
    n0, n1, n2, n3 = N0, N1, N2, N3
    direct = DIRECT
    bridge = BRIDGE
    stack = STACK
    add_edges = ADD_EDGES
    routes, dist = MOVE_ROUTE, DIST
    edge_src, edge_dst, edge_dir = EDGE_SRC, EDGE_DST, EDGE_DIR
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
        h = 0
        while get_ground_type() == Grounds.Mushroom:
            dig()
            h += 1
        if h < h_min:
            continue
        bottom = top - h
        min_stack_z = bottom + 2

        z_arr = [bottom, bottom, bottom, bottom, bottom, bottom, bottom, bottom,
                 bottom, bottom, bottom, bottom, bottom, bottom, bottom, bottom,
                 bottom, bottom, bottom, bottom, bottom, bottom, bottom, bottom,
                 bottom, bottom, bottom, bottom, bottom, bottom, bottom, bottom,
                 bottom, bottom, bottom, bottom, bottom, bottom, bottom, bottom,
                 bottom, bottom, bottom, bottom, bottom, bottom, bottom, bottom,
                 bottom, bottom, bottom, bottom, bottom, bottom, bottom, bottom,
                 bottom, bottom, bottom, bottom, bottom, bottom, bottom, bottom]
        c_arr = EMPTY_COLORS[:]
        rem_blocks = 0
        # 每一步沿实体相邻格挖开覆盖层，使塌落能传到下一格。
        for idx in range(28):
            if idx:
                move(SPINE_DIRS[idx - 1])
                while get_pos_z() > top:
                    dig()
                sc = SPINE_CELLS[idx]
                if get_pos_z() == top:
                    dig()
                zc = get_pos_z()
                for nb, d in SPINE_READS[idx]:
                    if get_pos_z(d) > top:
                        dig()
                        zc = get_pos_z()
                z_arr[sc] = zc
                if zc > bottom:
                    c_arr[sc] = measure()
                    rem_blocks += zc - bottom
            for nb, d in SPINE_READS[idx]:
                zn = get_pos_z(d)
                z_arr[nb] = zn
                if zn > bottom:
                    c_arr[nb] = measure(d)
                    rem_blocks += zn - bottom

        cur = 55

        ready = []
        for a in range(64):
            ca = c_arr[a]
            if ca < 0:
                continue
            za = z_arr[a]
            nb = n0[a]
            if c_arr[nb] == ca:
                zn = z_arr[nb]
                if za > zn:
                    ready.append(a * 4)
                elif zn > za:
                    ready.append(nb * 4 + 2)
            nb = n1[a]
            if c_arr[nb] == ca:
                zn = z_arr[nb]
                if za > zn:
                    ready.append(a * 4 + 1)
                elif zn > za:
                    ready.append(nb * 4 + 3)

        idle = 0
        scan_cur = 0
        # 一次合并消耗两块，按换场阈值算出本场最多可做的合并数。
        field_quota = min(rem_matches, (rem_blocks - early_stop + 1) // 2)
        quota = field_quota
        while quota > 0:
            cu = c_arr[cur]
            zu = z_arr[cur]

            # 单格预编译探测按直推、反推的顺序返回就绪边。
            if cu >= 0:
                e = direct[cur](c_arr, z_arr, cu, zu)
                if e >= 0:
                    v = edge_dst[e]
                    d = edge_dir[e]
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
                    quota -= 1
                    idle = 0
                    if nv >= 0:
                        add_edges[v](c_arr, z_arr, nv, zv, ready)
                    continue

                if e < -1:
                    e = -e - 2
                    rv = edge_src[e]
                    rd = OPPOSITE[e % 4]
                    rbd = edge_dir[e]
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
                    quota -= 1
                    idle = 0
                    if nv >= 0:
                        add_edges[old](c_arr, z_arr, nv, zu, ready)
                    continue

            # 两步过桥优先，只有没有正推路线时才用反向汇合。
            pattern = None
            if cu >= 0:
                pattern = bridge[cur](c_arr, z_arr, cu, zu)
            if pattern != None and not pattern[0]:
                _, bm, bw, md1, pd2 = pattern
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
                quota -= 1
                idle = 0
                if nc >= 0:
                    add_edges[old](c_arr, z_arr, nc, zu, ready)
                if nv >= 0:
                    add_edges[bw](c_arr, z_arr, nv, zw, ready)
                continue

            if pattern != None:
                _, _, fw, fmd1, fpd2 = pattern
                push(fmd1)
                zu -= 1
                z_arr[cur] = zu
                if zu > bottom:
                    nc = measure()
                else:
                    nc = -1
                c_arr[cur] = nc
                old = cur
                routes[cur][fw]()
                cur = fw
                push(fpd2)
                zw = z_arr[fw] - 1
                z_arr[fw] = zw
                if zw > bottom:
                    nv = measure()
                else:
                    nv = -1
                c_arr[fw] = nv
                quota -= 1
                idle = 0
                if nc >= 0:
                    add_edges[old](c_arr, z_arr, nc, zu, ready)
                continue

            # 栈按源格和方向存边号。目标较远时，先尝试原地堆叠以露出新颜色。
            fa = -1
            while ready:
                e = ready.pop()
                a = edge_src[e]
                b = edge_dst[e]
                if c_arr[a] != c_arr[b]:
                    continue
                if z_arr[a] <= z_arr[b]:
                    continue
                if idle < 3 and zu >= min_stack_z:
                    da = dist[cur][a]
                    if da >= 3:
                        sd_edge = stack[cur](z_arr, zu)
                        if sd_edge >= 0:
                            sv = edge_dst[sd_edge]
                            sd = edge_dir[sd_edge]
                            ready.append(e)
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
                            add_edges[sv](c_arr, z_arr, cu, zv, ready)
                            fa = -2
                            break
                fa = a
                fb = b
                fd = edge_dir[e]
                break

            if fa == -2:
                continue
            if fa >= 0:
                routes[cur][fa]()
                cur = fa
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
                quota -= 1
                idle = 0
                if nv >= 0:
                    add_edges[fb](c_arr, z_arr, nv, zb, ready)
                continue

            # 就绪栈为空时，继续用原地异色堆叠露出新颜色。
            if idle >= max_idle:
                break
            if zu >= min_stack_z:
                sd_edge = stack[cur](z_arr, zu)
                if sd_edge >= 0:
                    sv = edge_dst[sd_edge]
                    sd = edge_dir[sd_edge]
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
                    add_edges[sv](c_arr, z_arr, cu, zv, ready)
                    continue

            # 从上次扫描位置继续找一根可以向低邻堆叠的柱。
            sa = -1
            tries = 64
            while tries:
                tries -= 1
                a = scan_cur
                scan_cur = (scan_cur + 1) % 64
                za = z_arr[a]
                if za < min_stack_z:
                    continue
                nb = n0[a]
                if z_arr[nb] < za:
                    sa = a
                    sv = nb
                    sd = North
                    break
                nb = n1[a]
                if z_arr[nb] < za:
                    sa = a
                    sv = nb
                    sd = East
                    break
                nb = n2[a]
                if z_arr[nb] < za:
                    sa = a
                    sv = nb
                    sd = South
                    break
                nb = n3[a]
                if z_arr[nb] < za:
                    sa = a
                    sv = nb
                    sd = West
                    break
            if sa < 0:
                break
            routes[cur][sa]()
            cur = sa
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
            add_edges[sv](c_arr, z_arr, ca, zv, ready)

        rem_matches -= field_quota - quota


#@mushroom_tables


if __name__ == "__main__":
    lb_mushrooms_single()
