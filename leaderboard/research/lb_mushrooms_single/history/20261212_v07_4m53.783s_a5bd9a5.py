from __builtins__ import *
# 完整轮时间：4:54.329（原版游戏随机固定抽样 30 轮，普通 95% CI ±3.159 秒）。
# 生成自：leaderboard/research/lb_mushrooms_single/mushroom_single_gen.py + leaderboard/research/lb_mushrooms_single/lb_mushrooms_single.py
# 生成配置：leaderboard/research/lb_mushrooms_single/lb_mushrooms_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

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


N0 = [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7]
N1 = [1, 2, 3, 4, 5, 6, 7, 0, 9, 10, 11, 12, 13, 14, 15, 8, 17, 18, 19, 20, 21, 22, 23, 16, 25, 26, 27, 28, 29, 30, 31, 24, 33, 34, 35, 36, 37, 38, 39, 32, 41, 42, 43, 44, 45, 46, 47, 40, 49, 50, 51, 52, 53, 54, 55, 48, 57, 58, 59, 60, 61, 62, 63, 56]
N2 = [56, 57, 58, 59, 60, 61, 62, 63, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55]
N3 = [7, 0, 1, 2, 3, 4, 5, 6, 15, 8, 9, 10, 11, 12, 13, 14, 23, 16, 17, 18, 19, 20, 21, 22, 31, 24, 25, 26, 27, 28, 29, 30, 39, 32, 33, 34, 35, 36, 37, 38, 47, 40, 41, 42, 43, 44, 45, 46, 55, 48, 49, 50, 51, 52, 53, 54, 63, 56, 57, 58, 59, 60, 61, 62]
SPINE_CELLS = [0, 1, 2, 3, 4, 5, 6, 7, 15, 23, 31, 30, 29, 28, 27, 26, 25, 24, 32, 40, 48, 49, 50, 51, 52, 53, 54, 55]
SPINE_DIRS = [East, East, East, East, East, East, East, North, North, North, West, West, West, West, West, West, West, North, North, North, East, East, East, East, East, East, East]
SPINE_READS = [
    [(8, North)],
    [(9, North)],
    [(10, North)],
    [(11, North)],
    [(12, North)],
    [(13, North)],
    [(14, North)],
    [],
    [],
    [(22, West)],
    [(39, North)],
    [(38, North)],
    [(37, North), (21, South)],
    [(36, North), (20, South)],
    [(35, North), (19, South)],
    [(34, North), (18, South)],
    [(33, North), (17, South)],
    [(16, South)],
    [],
    [(41, East)],
    [(56, North)],
    [(57, North)],
    [(58, North), (42, South)],
    [(59, North), (43, South)],
    [(60, North), (44, South)],
    [(61, North), (45, South)],
    [(62, North), (46, South)],
    [(63, North), (47, South)],
]
EMPTY_COLORS = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]
EDGE_SRC = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8, 9, 9, 9, 9, 10, 10, 10, 10, 11, 11, 11, 11, 12, 12, 12, 12, 13, 13, 13, 13, 14, 14, 14, 14, 15, 15, 15, 15, 16, 16, 16, 16, 17, 17, 17, 17, 18, 18, 18, 18, 19, 19, 19, 19, 20, 20, 20, 20, 21, 21, 21, 21, 22, 22, 22, 22, 23, 23, 23, 23, 24, 24, 24, 24, 25, 25, 25, 25, 26, 26, 26, 26, 27, 27, 27, 27, 28, 28, 28, 28, 29, 29, 29, 29, 30, 30, 30, 30, 31, 31, 31, 31, 32, 32, 32, 32, 33, 33, 33, 33, 34, 34, 34, 34, 35, 35, 35, 35, 36, 36, 36, 36, 37, 37, 37, 37, 38, 38, 38, 38, 39, 39, 39, 39, 40, 40, 40, 40, 41, 41, 41, 41, 42, 42, 42, 42, 43, 43, 43, 43, 44, 44, 44, 44, 45, 45, 45, 45, 46, 46, 46, 46, 47, 47, 47, 47, 48, 48, 48, 48, 49, 49, 49, 49, 50, 50, 50, 50, 51, 51, 51, 51, 52, 52, 52, 52, 53, 53, 53, 53, 54, 54, 54, 54, 55, 55, 55, 55, 56, 56, 56, 56, 57, 57, 57, 57, 58, 58, 58, 58, 59, 59, 59, 59, 60, 60, 60, 60, 61, 61, 61, 61, 62, 62, 62, 62, 63, 63, 63, 63]
EDGE_DST = [8, 1, 56, 7, 9, 2, 57, 0, 10, 3, 58, 1, 11, 4, 59, 2, 12, 5, 60, 3, 13, 6, 61, 4, 14, 7, 62, 5, 15, 0, 63, 6, 16, 9, 0, 15, 17, 10, 1, 8, 18, 11, 2, 9, 19, 12, 3, 10, 20, 13, 4, 11, 21, 14, 5, 12, 22, 15, 6, 13, 23, 8, 7, 14, 24, 17, 8, 23, 25, 18, 9, 16, 26, 19, 10, 17, 27, 20, 11, 18, 28, 21, 12, 19, 29, 22, 13, 20, 30, 23, 14, 21, 31, 16, 15, 22, 32, 25, 16, 31, 33, 26, 17, 24, 34, 27, 18, 25, 35, 28, 19, 26, 36, 29, 20, 27, 37, 30, 21, 28, 38, 31, 22, 29, 39, 24, 23, 30, 40, 33, 24, 39, 41, 34, 25, 32, 42, 35, 26, 33, 43, 36, 27, 34, 44, 37, 28, 35, 45, 38, 29, 36, 46, 39, 30, 37, 47, 32, 31, 38, 48, 41, 32, 47, 49, 42, 33, 40, 50, 43, 34, 41, 51, 44, 35, 42, 52, 45, 36, 43, 53, 46, 37, 44, 54, 47, 38, 45, 55, 40, 39, 46, 56, 49, 40, 55, 57, 50, 41, 48, 58, 51, 42, 49, 59, 52, 43, 50, 60, 53, 44, 51, 61, 54, 45, 52, 62, 55, 46, 53, 63, 48, 47, 54, 0, 57, 48, 63, 1, 58, 49, 56, 2, 59, 50, 57, 3, 60, 51, 58, 4, 61, 52, 59, 5, 62, 53, 60, 6, 63, 54, 61, 7, 56, 55, 62]
EDGE_DIR = [North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West]
OPPOSITE = (South, West, North, East)


def route_0_0():
    return


def route_0_1():
    move(North)


def route_0_2():
    move(North)
    move(North)


def route_0_3():
    move(North)
    move(North)
    move(North)


def route_0_4():
    move(North)
    move(North)
    move(North)
    move(North)


def route_0_5():
    move(South)
    move(South)
    move(South)


def route_0_6():
    move(South)
    move(South)


def route_0_7():
    move(South)


def route_1_0():
    move(East)


def route_1_1():
    move(East)
    move(North)


def route_1_2():
    move(East)
    move(North)
    move(North)


def route_1_3():
    move(East)
    move(North)
    move(North)
    move(North)


def route_1_4():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def route_1_5():
    move(East)
    move(South)
    move(South)
    move(South)


def route_1_6():
    move(East)
    move(South)
    move(South)


def route_1_7():
    move(East)
    move(South)


def route_2_0():
    move(East)
    move(East)


def route_2_1():
    move(East)
    move(East)
    move(North)


def route_2_2():
    move(East)
    move(East)
    move(North)
    move(North)


def route_2_3():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)


def route_2_4():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def route_2_5():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)


def route_2_6():
    move(East)
    move(East)
    move(South)
    move(South)


def route_2_7():
    move(East)
    move(East)
    move(South)


def route_3_0():
    move(East)
    move(East)
    move(East)


def route_3_1():
    move(East)
    move(East)
    move(East)
    move(North)


def route_3_2():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)


def route_3_3():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)


def route_3_4():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def route_3_5():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)


def route_3_6():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)


def route_3_7():
    move(East)
    move(East)
    move(East)
    move(South)


def route_4_0():
    move(East)
    move(East)
    move(East)
    move(East)


def route_4_1():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)


def route_4_2():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)


def route_4_3():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)


def route_4_4():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def route_4_5():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)


def route_4_6():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)


def route_4_7():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)


def route_5_0():
    move(West)
    move(West)
    move(West)


def route_5_1():
    move(West)
    move(West)
    move(West)
    move(North)


def route_5_2():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)


def route_5_3():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)


def route_5_4():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def route_5_5():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)


def route_5_6():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)


def route_5_7():
    move(West)
    move(West)
    move(West)
    move(South)


def route_6_0():
    move(West)
    move(West)


def route_6_1():
    move(West)
    move(West)
    move(North)


def route_6_2():
    move(West)
    move(West)
    move(North)
    move(North)


def route_6_3():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)


def route_6_4():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def route_6_5():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)


def route_6_6():
    move(West)
    move(West)
    move(South)
    move(South)


def route_6_7():
    move(West)
    move(West)
    move(South)


def route_7_0():
    move(West)


def route_7_1():
    move(West)
    move(North)


def route_7_2():
    move(West)
    move(North)
    move(North)


def route_7_3():
    move(West)
    move(North)
    move(North)
    move(North)


def route_7_4():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def route_7_5():
    move(West)
    move(South)
    move(South)
    move(South)


def route_7_6():
    move(West)
    move(South)
    move(South)


def route_7_7():
    move(West)
    move(South)


MOVE_ROUTE = [
    [route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7],
    [route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7],
    [route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7],
    [route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7],
    [route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7],
    [route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7],
    [route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7],
    [route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7],
    [route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6],
    [route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6],
    [route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6],
    [route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6],
    [route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6],
    [route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6],
    [route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6],
    [route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6],
    [route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5],
    [route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5],
    [route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5],
    [route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5],
    [route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5],
    [route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5],
    [route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5],
    [route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5],
    [route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4],
    [route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4],
    [route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4],
    [route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4],
    [route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4],
    [route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4],
    [route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4],
    [route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4],
    [route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3],
    [route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3],
    [route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3],
    [route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3],
    [route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3],
    [route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3],
    [route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3],
    [route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3],
    [route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2],
    [route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2],
    [route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2],
    [route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2],
    [route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2],
    [route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2],
    [route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2],
    [route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2],
    [route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1],
    [route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1],
    [route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1],
    [route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1],
    [route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1],
    [route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1],
    [route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1],
    [route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1],
    [route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0],
    [route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0],
    [route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0],
    [route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_1, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_2, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_3, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_4, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_5, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_6, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_7, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0, route_4_0],
    [route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_1, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_2, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_3, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_4, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_5, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_6, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_7, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0, route_3_0],
    [route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_1, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_2, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_3, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_4, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_5, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_6, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_7, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0, route_2_0],
    [route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_1, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_2, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_3, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_4, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_5, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_6, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_7, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0, route_1_0],
    [route_1_1, route_2_1, route_3_1, route_4_1, route_5_1, route_6_1, route_7_1, route_0_1, route_1_2, route_2_2, route_3_2, route_4_2, route_5_2, route_6_2, route_7_2, route_0_2, route_1_3, route_2_3, route_3_3, route_4_3, route_5_3, route_6_3, route_7_3, route_0_3, route_1_4, route_2_4, route_3_4, route_4_4, route_5_4, route_6_4, route_7_4, route_0_4, route_1_5, route_2_5, route_3_5, route_4_5, route_5_5, route_6_5, route_7_5, route_0_5, route_1_6, route_2_6, route_3_6, route_4_6, route_5_6, route_6_6, route_7_6, route_0_6, route_1_7, route_2_7, route_3_7, route_4_7, route_5_7, route_6_7, route_7_7, route_0_7, route_1_0, route_2_0, route_3_0, route_4_0, route_5_0, route_6_0, route_7_0, route_0_0],
]


DIST = [
    [0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2],
    [1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3],
    [2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4],
    [3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5],
    [4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4],
    [3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3],
    [2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2],
    [1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1],
    [1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3],
    [2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4],
    [3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5],
    [4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6],
    [5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5],
    [4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4],
    [3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3],
    [2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2],
    [2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4],
    [3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5],
    [4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6],
    [5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7],
    [6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6],
    [5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5],
    [4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4],
    [3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3],
    [3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5],
    [4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6],
    [5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7],
    [6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8],
    [7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7],
    [6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6],
    [5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5],
    [4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4],
    [4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4],
    [5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5],
    [6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6],
    [7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7],
    [8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6],
    [7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5],
    [6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4],
    [5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3],
    [3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3],
    [4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4],
    [5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5],
    [6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6],
    [7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5],
    [6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4],
    [5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3],
    [4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2],
    [2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2],
    [3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3],
    [4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4],
    [5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5],
    [6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4],
    [5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3],
    [4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2],
    [3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1],
    [1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1],
    [2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2],
    [3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3],
    [4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4],
    [5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3],
    [4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2],
    [3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1],
    [2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0],
]


def direct_0(c, z, cu, zu):
    reverse_edge = -1
    if c[8] == cu:
        zn = z[8]
        if zn < zu:
            return 0
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -36
    if c[1] == cu:
        zn = z[1]
        if zn < zu:
            return 1
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -9
    if c[56] == cu:
        zn = z[56]
        if zn < zu:
            return 2
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -226
    if c[7] == cu:
        zn = z[7]
        if zn < zu:
            return 3
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -31
    return reverse_edge


def direct_1(c, z, cu, zu):
    reverse_edge = -1
    if c[9] == cu:
        zn = z[9]
        if zn < zu:
            return 4
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -40
    if c[2] == cu:
        zn = z[2]
        if zn < zu:
            return 5
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -13
    if c[57] == cu:
        zn = z[57]
        if zn < zu:
            return 6
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -230
    if c[0] == cu:
        zn = z[0]
        if zn < zu:
            return 7
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -3
    return reverse_edge


def direct_2(c, z, cu, zu):
    reverse_edge = -1
    if c[10] == cu:
        zn = z[10]
        if zn < zu:
            return 8
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -44
    if c[3] == cu:
        zn = z[3]
        if zn < zu:
            return 9
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -17
    if c[58] == cu:
        zn = z[58]
        if zn < zu:
            return 10
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -234
    if c[1] == cu:
        zn = z[1]
        if zn < zu:
            return 11
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -7
    return reverse_edge


def direct_3(c, z, cu, zu):
    reverse_edge = -1
    if c[11] == cu:
        zn = z[11]
        if zn < zu:
            return 12
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -48
    if c[4] == cu:
        zn = z[4]
        if zn < zu:
            return 13
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -21
    if c[59] == cu:
        zn = z[59]
        if zn < zu:
            return 14
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -238
    if c[2] == cu:
        zn = z[2]
        if zn < zu:
            return 15
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -11
    return reverse_edge


def direct_4(c, z, cu, zu):
    reverse_edge = -1
    if c[12] == cu:
        zn = z[12]
        if zn < zu:
            return 16
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -52
    if c[5] == cu:
        zn = z[5]
        if zn < zu:
            return 17
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -25
    if c[60] == cu:
        zn = z[60]
        if zn < zu:
            return 18
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -242
    if c[3] == cu:
        zn = z[3]
        if zn < zu:
            return 19
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -15
    return reverse_edge


def direct_5(c, z, cu, zu):
    reverse_edge = -1
    if c[13] == cu:
        zn = z[13]
        if zn < zu:
            return 20
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -56
    if c[6] == cu:
        zn = z[6]
        if zn < zu:
            return 21
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -29
    if c[61] == cu:
        zn = z[61]
        if zn < zu:
            return 22
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -246
    if c[4] == cu:
        zn = z[4]
        if zn < zu:
            return 23
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -19
    return reverse_edge


def direct_6(c, z, cu, zu):
    reverse_edge = -1
    if c[14] == cu:
        zn = z[14]
        if zn < zu:
            return 24
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -60
    if c[7] == cu:
        zn = z[7]
        if zn < zu:
            return 25
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -33
    if c[62] == cu:
        zn = z[62]
        if zn < zu:
            return 26
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -250
    if c[5] == cu:
        zn = z[5]
        if zn < zu:
            return 27
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -23
    return reverse_edge


def direct_7(c, z, cu, zu):
    reverse_edge = -1
    if c[15] == cu:
        zn = z[15]
        if zn < zu:
            return 28
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -64
    if c[0] == cu:
        zn = z[0]
        if zn < zu:
            return 29
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -5
    if c[63] == cu:
        zn = z[63]
        if zn < zu:
            return 30
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -254
    if c[6] == cu:
        zn = z[6]
        if zn < zu:
            return 31
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -27
    return reverse_edge


def direct_8(c, z, cu, zu):
    reverse_edge = -1
    if c[16] == cu:
        zn = z[16]
        if zn < zu:
            return 32
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -68
    if c[9] == cu:
        zn = z[9]
        if zn < zu:
            return 33
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -41
    if c[0] == cu:
        zn = z[0]
        if zn < zu:
            return 34
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -2
    if c[15] == cu:
        zn = z[15]
        if zn < zu:
            return 35
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -63
    return reverse_edge


def direct_9(c, z, cu, zu):
    reverse_edge = -1
    if c[17] == cu:
        zn = z[17]
        if zn < zu:
            return 36
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -72
    if c[10] == cu:
        zn = z[10]
        if zn < zu:
            return 37
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -45
    if c[1] == cu:
        zn = z[1]
        if zn < zu:
            return 38
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -6
    if c[8] == cu:
        zn = z[8]
        if zn < zu:
            return 39
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -35
    return reverse_edge


def direct_10(c, z, cu, zu):
    reverse_edge = -1
    if c[18] == cu:
        zn = z[18]
        if zn < zu:
            return 40
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -76
    if c[11] == cu:
        zn = z[11]
        if zn < zu:
            return 41
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -49
    if c[2] == cu:
        zn = z[2]
        if zn < zu:
            return 42
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -10
    if c[9] == cu:
        zn = z[9]
        if zn < zu:
            return 43
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -39
    return reverse_edge


def direct_11(c, z, cu, zu):
    reverse_edge = -1
    if c[19] == cu:
        zn = z[19]
        if zn < zu:
            return 44
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -80
    if c[12] == cu:
        zn = z[12]
        if zn < zu:
            return 45
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -53
    if c[3] == cu:
        zn = z[3]
        if zn < zu:
            return 46
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -14
    if c[10] == cu:
        zn = z[10]
        if zn < zu:
            return 47
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -43
    return reverse_edge


def direct_12(c, z, cu, zu):
    reverse_edge = -1
    if c[20] == cu:
        zn = z[20]
        if zn < zu:
            return 48
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -84
    if c[13] == cu:
        zn = z[13]
        if zn < zu:
            return 49
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -57
    if c[4] == cu:
        zn = z[4]
        if zn < zu:
            return 50
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -18
    if c[11] == cu:
        zn = z[11]
        if zn < zu:
            return 51
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -47
    return reverse_edge


def direct_13(c, z, cu, zu):
    reverse_edge = -1
    if c[21] == cu:
        zn = z[21]
        if zn < zu:
            return 52
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -88
    if c[14] == cu:
        zn = z[14]
        if zn < zu:
            return 53
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -61
    if c[5] == cu:
        zn = z[5]
        if zn < zu:
            return 54
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -22
    if c[12] == cu:
        zn = z[12]
        if zn < zu:
            return 55
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -51
    return reverse_edge


def direct_14(c, z, cu, zu):
    reverse_edge = -1
    if c[22] == cu:
        zn = z[22]
        if zn < zu:
            return 56
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -92
    if c[15] == cu:
        zn = z[15]
        if zn < zu:
            return 57
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -65
    if c[6] == cu:
        zn = z[6]
        if zn < zu:
            return 58
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -26
    if c[13] == cu:
        zn = z[13]
        if zn < zu:
            return 59
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -55
    return reverse_edge


def direct_15(c, z, cu, zu):
    reverse_edge = -1
    if c[23] == cu:
        zn = z[23]
        if zn < zu:
            return 60
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -96
    if c[8] == cu:
        zn = z[8]
        if zn < zu:
            return 61
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -37
    if c[7] == cu:
        zn = z[7]
        if zn < zu:
            return 62
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -30
    if c[14] == cu:
        zn = z[14]
        if zn < zu:
            return 63
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -59
    return reverse_edge


def direct_16(c, z, cu, zu):
    reverse_edge = -1
    if c[24] == cu:
        zn = z[24]
        if zn < zu:
            return 64
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -100
    if c[17] == cu:
        zn = z[17]
        if zn < zu:
            return 65
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -73
    if c[8] == cu:
        zn = z[8]
        if zn < zu:
            return 66
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -34
    if c[23] == cu:
        zn = z[23]
        if zn < zu:
            return 67
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -95
    return reverse_edge


def direct_17(c, z, cu, zu):
    reverse_edge = -1
    if c[25] == cu:
        zn = z[25]
        if zn < zu:
            return 68
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -104
    if c[18] == cu:
        zn = z[18]
        if zn < zu:
            return 69
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -77
    if c[9] == cu:
        zn = z[9]
        if zn < zu:
            return 70
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -38
    if c[16] == cu:
        zn = z[16]
        if zn < zu:
            return 71
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -67
    return reverse_edge


def direct_18(c, z, cu, zu):
    reverse_edge = -1
    if c[26] == cu:
        zn = z[26]
        if zn < zu:
            return 72
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -108
    if c[19] == cu:
        zn = z[19]
        if zn < zu:
            return 73
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -81
    if c[10] == cu:
        zn = z[10]
        if zn < zu:
            return 74
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -42
    if c[17] == cu:
        zn = z[17]
        if zn < zu:
            return 75
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -71
    return reverse_edge


def direct_19(c, z, cu, zu):
    reverse_edge = -1
    if c[27] == cu:
        zn = z[27]
        if zn < zu:
            return 76
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -112
    if c[20] == cu:
        zn = z[20]
        if zn < zu:
            return 77
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -85
    if c[11] == cu:
        zn = z[11]
        if zn < zu:
            return 78
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -46
    if c[18] == cu:
        zn = z[18]
        if zn < zu:
            return 79
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -75
    return reverse_edge


def direct_20(c, z, cu, zu):
    reverse_edge = -1
    if c[28] == cu:
        zn = z[28]
        if zn < zu:
            return 80
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -116
    if c[21] == cu:
        zn = z[21]
        if zn < zu:
            return 81
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -89
    if c[12] == cu:
        zn = z[12]
        if zn < zu:
            return 82
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -50
    if c[19] == cu:
        zn = z[19]
        if zn < zu:
            return 83
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -79
    return reverse_edge


def direct_21(c, z, cu, zu):
    reverse_edge = -1
    if c[29] == cu:
        zn = z[29]
        if zn < zu:
            return 84
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -120
    if c[22] == cu:
        zn = z[22]
        if zn < zu:
            return 85
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -93
    if c[13] == cu:
        zn = z[13]
        if zn < zu:
            return 86
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -54
    if c[20] == cu:
        zn = z[20]
        if zn < zu:
            return 87
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -83
    return reverse_edge


def direct_22(c, z, cu, zu):
    reverse_edge = -1
    if c[30] == cu:
        zn = z[30]
        if zn < zu:
            return 88
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -124
    if c[23] == cu:
        zn = z[23]
        if zn < zu:
            return 89
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -97
    if c[14] == cu:
        zn = z[14]
        if zn < zu:
            return 90
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -58
    if c[21] == cu:
        zn = z[21]
        if zn < zu:
            return 91
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -87
    return reverse_edge


def direct_23(c, z, cu, zu):
    reverse_edge = -1
    if c[31] == cu:
        zn = z[31]
        if zn < zu:
            return 92
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -128
    if c[16] == cu:
        zn = z[16]
        if zn < zu:
            return 93
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -69
    if c[15] == cu:
        zn = z[15]
        if zn < zu:
            return 94
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -62
    if c[22] == cu:
        zn = z[22]
        if zn < zu:
            return 95
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -91
    return reverse_edge


def direct_24(c, z, cu, zu):
    reverse_edge = -1
    if c[32] == cu:
        zn = z[32]
        if zn < zu:
            return 96
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -132
    if c[25] == cu:
        zn = z[25]
        if zn < zu:
            return 97
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -105
    if c[16] == cu:
        zn = z[16]
        if zn < zu:
            return 98
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -66
    if c[31] == cu:
        zn = z[31]
        if zn < zu:
            return 99
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -127
    return reverse_edge


def direct_25(c, z, cu, zu):
    reverse_edge = -1
    if c[33] == cu:
        zn = z[33]
        if zn < zu:
            return 100
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -136
    if c[26] == cu:
        zn = z[26]
        if zn < zu:
            return 101
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -109
    if c[17] == cu:
        zn = z[17]
        if zn < zu:
            return 102
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -70
    if c[24] == cu:
        zn = z[24]
        if zn < zu:
            return 103
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -99
    return reverse_edge


def direct_26(c, z, cu, zu):
    reverse_edge = -1
    if c[34] == cu:
        zn = z[34]
        if zn < zu:
            return 104
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -140
    if c[27] == cu:
        zn = z[27]
        if zn < zu:
            return 105
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -113
    if c[18] == cu:
        zn = z[18]
        if zn < zu:
            return 106
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -74
    if c[25] == cu:
        zn = z[25]
        if zn < zu:
            return 107
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -103
    return reverse_edge


def direct_27(c, z, cu, zu):
    reverse_edge = -1
    if c[35] == cu:
        zn = z[35]
        if zn < zu:
            return 108
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -144
    if c[28] == cu:
        zn = z[28]
        if zn < zu:
            return 109
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -117
    if c[19] == cu:
        zn = z[19]
        if zn < zu:
            return 110
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -78
    if c[26] == cu:
        zn = z[26]
        if zn < zu:
            return 111
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -107
    return reverse_edge


def direct_28(c, z, cu, zu):
    reverse_edge = -1
    if c[36] == cu:
        zn = z[36]
        if zn < zu:
            return 112
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -148
    if c[29] == cu:
        zn = z[29]
        if zn < zu:
            return 113
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -121
    if c[20] == cu:
        zn = z[20]
        if zn < zu:
            return 114
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -82
    if c[27] == cu:
        zn = z[27]
        if zn < zu:
            return 115
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -111
    return reverse_edge


def direct_29(c, z, cu, zu):
    reverse_edge = -1
    if c[37] == cu:
        zn = z[37]
        if zn < zu:
            return 116
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -152
    if c[30] == cu:
        zn = z[30]
        if zn < zu:
            return 117
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -125
    if c[21] == cu:
        zn = z[21]
        if zn < zu:
            return 118
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -86
    if c[28] == cu:
        zn = z[28]
        if zn < zu:
            return 119
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -115
    return reverse_edge


def direct_30(c, z, cu, zu):
    reverse_edge = -1
    if c[38] == cu:
        zn = z[38]
        if zn < zu:
            return 120
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -156
    if c[31] == cu:
        zn = z[31]
        if zn < zu:
            return 121
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -129
    if c[22] == cu:
        zn = z[22]
        if zn < zu:
            return 122
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -90
    if c[29] == cu:
        zn = z[29]
        if zn < zu:
            return 123
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -119
    return reverse_edge


def direct_31(c, z, cu, zu):
    reverse_edge = -1
    if c[39] == cu:
        zn = z[39]
        if zn < zu:
            return 124
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -160
    if c[24] == cu:
        zn = z[24]
        if zn < zu:
            return 125
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -101
    if c[23] == cu:
        zn = z[23]
        if zn < zu:
            return 126
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -94
    if c[30] == cu:
        zn = z[30]
        if zn < zu:
            return 127
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -123
    return reverse_edge


def direct_32(c, z, cu, zu):
    reverse_edge = -1
    if c[40] == cu:
        zn = z[40]
        if zn < zu:
            return 128
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -164
    if c[33] == cu:
        zn = z[33]
        if zn < zu:
            return 129
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -137
    if c[24] == cu:
        zn = z[24]
        if zn < zu:
            return 130
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -98
    if c[39] == cu:
        zn = z[39]
        if zn < zu:
            return 131
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -159
    return reverse_edge


def direct_33(c, z, cu, zu):
    reverse_edge = -1
    if c[41] == cu:
        zn = z[41]
        if zn < zu:
            return 132
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -168
    if c[34] == cu:
        zn = z[34]
        if zn < zu:
            return 133
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -141
    if c[25] == cu:
        zn = z[25]
        if zn < zu:
            return 134
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -102
    if c[32] == cu:
        zn = z[32]
        if zn < zu:
            return 135
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -131
    return reverse_edge


def direct_34(c, z, cu, zu):
    reverse_edge = -1
    if c[42] == cu:
        zn = z[42]
        if zn < zu:
            return 136
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -172
    if c[35] == cu:
        zn = z[35]
        if zn < zu:
            return 137
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -145
    if c[26] == cu:
        zn = z[26]
        if zn < zu:
            return 138
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -106
    if c[33] == cu:
        zn = z[33]
        if zn < zu:
            return 139
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -135
    return reverse_edge


def direct_35(c, z, cu, zu):
    reverse_edge = -1
    if c[43] == cu:
        zn = z[43]
        if zn < zu:
            return 140
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -176
    if c[36] == cu:
        zn = z[36]
        if zn < zu:
            return 141
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -149
    if c[27] == cu:
        zn = z[27]
        if zn < zu:
            return 142
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -110
    if c[34] == cu:
        zn = z[34]
        if zn < zu:
            return 143
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -139
    return reverse_edge


def direct_36(c, z, cu, zu):
    reverse_edge = -1
    if c[44] == cu:
        zn = z[44]
        if zn < zu:
            return 144
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -180
    if c[37] == cu:
        zn = z[37]
        if zn < zu:
            return 145
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -153
    if c[28] == cu:
        zn = z[28]
        if zn < zu:
            return 146
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -114
    if c[35] == cu:
        zn = z[35]
        if zn < zu:
            return 147
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -143
    return reverse_edge


def direct_37(c, z, cu, zu):
    reverse_edge = -1
    if c[45] == cu:
        zn = z[45]
        if zn < zu:
            return 148
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -184
    if c[38] == cu:
        zn = z[38]
        if zn < zu:
            return 149
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -157
    if c[29] == cu:
        zn = z[29]
        if zn < zu:
            return 150
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -118
    if c[36] == cu:
        zn = z[36]
        if zn < zu:
            return 151
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -147
    return reverse_edge


def direct_38(c, z, cu, zu):
    reverse_edge = -1
    if c[46] == cu:
        zn = z[46]
        if zn < zu:
            return 152
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -188
    if c[39] == cu:
        zn = z[39]
        if zn < zu:
            return 153
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -161
    if c[30] == cu:
        zn = z[30]
        if zn < zu:
            return 154
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -122
    if c[37] == cu:
        zn = z[37]
        if zn < zu:
            return 155
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -151
    return reverse_edge


def direct_39(c, z, cu, zu):
    reverse_edge = -1
    if c[47] == cu:
        zn = z[47]
        if zn < zu:
            return 156
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -192
    if c[32] == cu:
        zn = z[32]
        if zn < zu:
            return 157
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -133
    if c[31] == cu:
        zn = z[31]
        if zn < zu:
            return 158
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -126
    if c[38] == cu:
        zn = z[38]
        if zn < zu:
            return 159
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -155
    return reverse_edge


def direct_40(c, z, cu, zu):
    reverse_edge = -1
    if c[48] == cu:
        zn = z[48]
        if zn < zu:
            return 160
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -196
    if c[41] == cu:
        zn = z[41]
        if zn < zu:
            return 161
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -169
    if c[32] == cu:
        zn = z[32]
        if zn < zu:
            return 162
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -130
    if c[47] == cu:
        zn = z[47]
        if zn < zu:
            return 163
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -191
    return reverse_edge


def direct_41(c, z, cu, zu):
    reverse_edge = -1
    if c[49] == cu:
        zn = z[49]
        if zn < zu:
            return 164
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -200
    if c[42] == cu:
        zn = z[42]
        if zn < zu:
            return 165
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -173
    if c[33] == cu:
        zn = z[33]
        if zn < zu:
            return 166
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -134
    if c[40] == cu:
        zn = z[40]
        if zn < zu:
            return 167
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -163
    return reverse_edge


def direct_42(c, z, cu, zu):
    reverse_edge = -1
    if c[50] == cu:
        zn = z[50]
        if zn < zu:
            return 168
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -204
    if c[43] == cu:
        zn = z[43]
        if zn < zu:
            return 169
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -177
    if c[34] == cu:
        zn = z[34]
        if zn < zu:
            return 170
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -138
    if c[41] == cu:
        zn = z[41]
        if zn < zu:
            return 171
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -167
    return reverse_edge


def direct_43(c, z, cu, zu):
    reverse_edge = -1
    if c[51] == cu:
        zn = z[51]
        if zn < zu:
            return 172
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -208
    if c[44] == cu:
        zn = z[44]
        if zn < zu:
            return 173
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -181
    if c[35] == cu:
        zn = z[35]
        if zn < zu:
            return 174
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -142
    if c[42] == cu:
        zn = z[42]
        if zn < zu:
            return 175
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -171
    return reverse_edge


def direct_44(c, z, cu, zu):
    reverse_edge = -1
    if c[52] == cu:
        zn = z[52]
        if zn < zu:
            return 176
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -212
    if c[45] == cu:
        zn = z[45]
        if zn < zu:
            return 177
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -185
    if c[36] == cu:
        zn = z[36]
        if zn < zu:
            return 178
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -146
    if c[43] == cu:
        zn = z[43]
        if zn < zu:
            return 179
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -175
    return reverse_edge


def direct_45(c, z, cu, zu):
    reverse_edge = -1
    if c[53] == cu:
        zn = z[53]
        if zn < zu:
            return 180
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -216
    if c[46] == cu:
        zn = z[46]
        if zn < zu:
            return 181
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -189
    if c[37] == cu:
        zn = z[37]
        if zn < zu:
            return 182
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -150
    if c[44] == cu:
        zn = z[44]
        if zn < zu:
            return 183
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -179
    return reverse_edge


def direct_46(c, z, cu, zu):
    reverse_edge = -1
    if c[54] == cu:
        zn = z[54]
        if zn < zu:
            return 184
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -220
    if c[47] == cu:
        zn = z[47]
        if zn < zu:
            return 185
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -193
    if c[38] == cu:
        zn = z[38]
        if zn < zu:
            return 186
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -154
    if c[45] == cu:
        zn = z[45]
        if zn < zu:
            return 187
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -183
    return reverse_edge


def direct_47(c, z, cu, zu):
    reverse_edge = -1
    if c[55] == cu:
        zn = z[55]
        if zn < zu:
            return 188
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -224
    if c[40] == cu:
        zn = z[40]
        if zn < zu:
            return 189
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -165
    if c[39] == cu:
        zn = z[39]
        if zn < zu:
            return 190
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -158
    if c[46] == cu:
        zn = z[46]
        if zn < zu:
            return 191
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -187
    return reverse_edge


def direct_48(c, z, cu, zu):
    reverse_edge = -1
    if c[56] == cu:
        zn = z[56]
        if zn < zu:
            return 192
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -228
    if c[49] == cu:
        zn = z[49]
        if zn < zu:
            return 193
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -201
    if c[40] == cu:
        zn = z[40]
        if zn < zu:
            return 194
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -162
    if c[55] == cu:
        zn = z[55]
        if zn < zu:
            return 195
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -223
    return reverse_edge


def direct_49(c, z, cu, zu):
    reverse_edge = -1
    if c[57] == cu:
        zn = z[57]
        if zn < zu:
            return 196
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -232
    if c[50] == cu:
        zn = z[50]
        if zn < zu:
            return 197
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -205
    if c[41] == cu:
        zn = z[41]
        if zn < zu:
            return 198
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -166
    if c[48] == cu:
        zn = z[48]
        if zn < zu:
            return 199
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -195
    return reverse_edge


def direct_50(c, z, cu, zu):
    reverse_edge = -1
    if c[58] == cu:
        zn = z[58]
        if zn < zu:
            return 200
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -236
    if c[51] == cu:
        zn = z[51]
        if zn < zu:
            return 201
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -209
    if c[42] == cu:
        zn = z[42]
        if zn < zu:
            return 202
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -170
    if c[49] == cu:
        zn = z[49]
        if zn < zu:
            return 203
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -199
    return reverse_edge


def direct_51(c, z, cu, zu):
    reverse_edge = -1
    if c[59] == cu:
        zn = z[59]
        if zn < zu:
            return 204
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -240
    if c[52] == cu:
        zn = z[52]
        if zn < zu:
            return 205
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -213
    if c[43] == cu:
        zn = z[43]
        if zn < zu:
            return 206
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -174
    if c[50] == cu:
        zn = z[50]
        if zn < zu:
            return 207
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -203
    return reverse_edge


def direct_52(c, z, cu, zu):
    reverse_edge = -1
    if c[60] == cu:
        zn = z[60]
        if zn < zu:
            return 208
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -244
    if c[53] == cu:
        zn = z[53]
        if zn < zu:
            return 209
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -217
    if c[44] == cu:
        zn = z[44]
        if zn < zu:
            return 210
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -178
    if c[51] == cu:
        zn = z[51]
        if zn < zu:
            return 211
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -207
    return reverse_edge


def direct_53(c, z, cu, zu):
    reverse_edge = -1
    if c[61] == cu:
        zn = z[61]
        if zn < zu:
            return 212
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -248
    if c[54] == cu:
        zn = z[54]
        if zn < zu:
            return 213
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -221
    if c[45] == cu:
        zn = z[45]
        if zn < zu:
            return 214
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -182
    if c[52] == cu:
        zn = z[52]
        if zn < zu:
            return 215
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -211
    return reverse_edge


def direct_54(c, z, cu, zu):
    reverse_edge = -1
    if c[62] == cu:
        zn = z[62]
        if zn < zu:
            return 216
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -252
    if c[55] == cu:
        zn = z[55]
        if zn < zu:
            return 217
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -225
    if c[46] == cu:
        zn = z[46]
        if zn < zu:
            return 218
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -186
    if c[53] == cu:
        zn = z[53]
        if zn < zu:
            return 219
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -215
    return reverse_edge


def direct_55(c, z, cu, zu):
    reverse_edge = -1
    if c[63] == cu:
        zn = z[63]
        if zn < zu:
            return 220
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -256
    if c[48] == cu:
        zn = z[48]
        if zn < zu:
            return 221
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -197
    if c[47] == cu:
        zn = z[47]
        if zn < zu:
            return 222
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -190
    if c[54] == cu:
        zn = z[54]
        if zn < zu:
            return 223
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -219
    return reverse_edge


def direct_56(c, z, cu, zu):
    reverse_edge = -1
    if c[0] == cu:
        zn = z[0]
        if zn < zu:
            return 224
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -4
    if c[57] == cu:
        zn = z[57]
        if zn < zu:
            return 225
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -233
    if c[48] == cu:
        zn = z[48]
        if zn < zu:
            return 226
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -194
    if c[63] == cu:
        zn = z[63]
        if zn < zu:
            return 227
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -255
    return reverse_edge


def direct_57(c, z, cu, zu):
    reverse_edge = -1
    if c[1] == cu:
        zn = z[1]
        if zn < zu:
            return 228
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -8
    if c[58] == cu:
        zn = z[58]
        if zn < zu:
            return 229
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -237
    if c[49] == cu:
        zn = z[49]
        if zn < zu:
            return 230
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -198
    if c[56] == cu:
        zn = z[56]
        if zn < zu:
            return 231
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -227
    return reverse_edge


def direct_58(c, z, cu, zu):
    reverse_edge = -1
    if c[2] == cu:
        zn = z[2]
        if zn < zu:
            return 232
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -12
    if c[59] == cu:
        zn = z[59]
        if zn < zu:
            return 233
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -241
    if c[50] == cu:
        zn = z[50]
        if zn < zu:
            return 234
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -202
    if c[57] == cu:
        zn = z[57]
        if zn < zu:
            return 235
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -231
    return reverse_edge


def direct_59(c, z, cu, zu):
    reverse_edge = -1
    if c[3] == cu:
        zn = z[3]
        if zn < zu:
            return 236
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -16
    if c[60] == cu:
        zn = z[60]
        if zn < zu:
            return 237
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -245
    if c[51] == cu:
        zn = z[51]
        if zn < zu:
            return 238
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -206
    if c[58] == cu:
        zn = z[58]
        if zn < zu:
            return 239
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -235
    return reverse_edge


def direct_60(c, z, cu, zu):
    reverse_edge = -1
    if c[4] == cu:
        zn = z[4]
        if zn < zu:
            return 240
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -20
    if c[61] == cu:
        zn = z[61]
        if zn < zu:
            return 241
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -249
    if c[52] == cu:
        zn = z[52]
        if zn < zu:
            return 242
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -210
    if c[59] == cu:
        zn = z[59]
        if zn < zu:
            return 243
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -239
    return reverse_edge


def direct_61(c, z, cu, zu):
    reverse_edge = -1
    if c[5] == cu:
        zn = z[5]
        if zn < zu:
            return 244
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -24
    if c[62] == cu:
        zn = z[62]
        if zn < zu:
            return 245
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -253
    if c[53] == cu:
        zn = z[53]
        if zn < zu:
            return 246
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -214
    if c[60] == cu:
        zn = z[60]
        if zn < zu:
            return 247
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -243
    return reverse_edge


def direct_62(c, z, cu, zu):
    reverse_edge = -1
    if c[6] == cu:
        zn = z[6]
        if zn < zu:
            return 248
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -28
    if c[63] == cu:
        zn = z[63]
        if zn < zu:
            return 249
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -257
    if c[54] == cu:
        zn = z[54]
        if zn < zu:
            return 250
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -218
    if c[61] == cu:
        zn = z[61]
        if zn < zu:
            return 251
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -247
    return reverse_edge


def direct_63(c, z, cu, zu):
    reverse_edge = -1
    if c[7] == cu:
        zn = z[7]
        if zn < zu:
            return 252
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -32
    if c[56] == cu:
        zn = z[56]
        if zn < zu:
            return 253
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -229
    if c[55] == cu:
        zn = z[55]
        if zn < zu:
            return 254
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -222
    if c[62] == cu:
        zn = z[62]
        if zn < zu:
            return 255
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -251
    return reverse_edge


DIRECT = [direct_0, direct_1, direct_2, direct_3, direct_4, direct_5, direct_6, direct_7, direct_8, direct_9, direct_10, direct_11, direct_12, direct_13, direct_14, direct_15, direct_16, direct_17, direct_18, direct_19, direct_20, direct_21, direct_22, direct_23, direct_24, direct_25, direct_26, direct_27, direct_28, direct_29, direct_30, direct_31, direct_32, direct_33, direct_34, direct_35, direct_36, direct_37, direct_38, direct_39, direct_40, direct_41, direct_42, direct_43, direct_44, direct_45, direct_46, direct_47, direct_48, direct_49, direct_50, direct_51, direct_52, direct_53, direct_54, direct_55, direct_56, direct_57, direct_58, direct_59, direct_60, direct_61, direct_62, direct_63]


def bridge_0(c, z, cu, zu):
    fusion = None
    zm = z[8]
    if zm < zu:
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 8, 16, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 16, North, South)
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 8, 9, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 9, North, West)
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 8, 15, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 15, North, East)
    zm = z[1]
    if zm < zu:
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 1, 9, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 9, East, South)
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 1, 2, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 2, East, West)
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 1, 57, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 57, East, North)
    zm = z[56]
    if zm < zu:
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 56, 57, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 57, South, West)
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 56, 48, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 48, South, North)
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 56, 63, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 63, South, East)
    zm = z[7]
    if zm < zu:
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 7, 15, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 15, West, South)
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 7, 63, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 63, West, North)
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 7, 6, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 6, West, East)
    return fusion


def bridge_1(c, z, cu, zu):
    fusion = None
    zm = z[9]
    if zm < zu:
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 9, 17, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 17, North, South)
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 9, 10, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 10, North, West)
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 9, 8, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 8, North, East)
    zm = z[2]
    if zm < zu:
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 2, 10, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 10, East, South)
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 2, 3, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 3, East, West)
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 2, 58, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 58, East, North)
    zm = z[57]
    if zm < zu:
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 57, 58, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 58, South, West)
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 57, 49, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 49, South, North)
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 57, 56, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 56, South, East)
    zm = z[0]
    if zm < zu:
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 0, 8, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 8, West, South)
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 0, 56, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 56, West, North)
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 0, 7, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 7, West, East)
    return fusion


def bridge_2(c, z, cu, zu):
    fusion = None
    zm = z[10]
    if zm < zu:
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 10, 18, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 18, North, South)
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 10, 11, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 11, North, West)
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 10, 9, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 9, North, East)
    zm = z[3]
    if zm < zu:
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 3, 11, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 11, East, South)
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 3, 4, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 4, East, West)
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 3, 59, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 59, East, North)
    zm = z[58]
    if zm < zu:
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 58, 59, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 59, South, West)
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 58, 50, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 50, South, North)
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 58, 57, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 57, South, East)
    zm = z[1]
    if zm < zu:
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 1, 9, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 9, West, South)
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 1, 57, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 57, West, North)
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 1, 0, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 0, West, East)
    return fusion


def bridge_3(c, z, cu, zu):
    fusion = None
    zm = z[11]
    if zm < zu:
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 11, 19, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 19, North, South)
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 11, 12, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 12, North, West)
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 11, 10, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 10, North, East)
    zm = z[4]
    if zm < zu:
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 4, 12, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 12, East, South)
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 4, 5, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 5, East, West)
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 4, 60, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 60, East, North)
    zm = z[59]
    if zm < zu:
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 59, 60, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 60, South, West)
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 59, 51, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 51, South, North)
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 59, 58, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 58, South, East)
    zm = z[2]
    if zm < zu:
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 2, 10, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 10, West, South)
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 2, 58, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 58, West, North)
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 2, 1, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 1, West, East)
    return fusion


def bridge_4(c, z, cu, zu):
    fusion = None
    zm = z[12]
    if zm < zu:
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 12, 20, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 20, North, South)
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 12, 13, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 13, North, West)
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 12, 11, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 11, North, East)
    zm = z[5]
    if zm < zu:
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 5, 13, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 13, East, South)
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 5, 6, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 6, East, West)
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 5, 61, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 61, East, North)
    zm = z[60]
    if zm < zu:
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 60, 61, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 61, South, West)
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 60, 52, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 52, South, North)
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 60, 59, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 59, South, East)
    zm = z[3]
    if zm < zu:
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 3, 11, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 11, West, South)
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 3, 59, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 59, West, North)
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 3, 2, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 2, West, East)
    return fusion


def bridge_5(c, z, cu, zu):
    fusion = None
    zm = z[13]
    if zm < zu:
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 13, 21, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 21, North, South)
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 13, 14, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 14, North, West)
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 13, 12, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 12, North, East)
    zm = z[6]
    if zm < zu:
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 6, 14, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 14, East, South)
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 6, 7, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 7, East, West)
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 6, 62, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 62, East, North)
    zm = z[61]
    if zm < zu:
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 61, 62, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 62, South, West)
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 61, 53, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 53, South, North)
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 61, 60, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 60, South, East)
    zm = z[4]
    if zm < zu:
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 4, 12, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 12, West, South)
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 4, 60, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 60, West, North)
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 4, 3, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 3, West, East)
    return fusion


def bridge_6(c, z, cu, zu):
    fusion = None
    zm = z[14]
    if zm < zu:
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 14, 22, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 22, North, South)
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 14, 15, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 15, North, West)
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 14, 13, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 13, North, East)
    zm = z[7]
    if zm < zu:
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 7, 15, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 15, East, South)
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 7, 0, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 0, East, West)
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 7, 63, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 63, East, North)
    zm = z[62]
    if zm < zu:
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 62, 63, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 63, South, West)
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 62, 54, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 54, South, North)
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 62, 61, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 61, South, East)
    zm = z[5]
    if zm < zu:
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 5, 13, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 13, West, South)
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 5, 61, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 61, West, North)
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 5, 4, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 4, West, East)
    return fusion


def bridge_7(c, z, cu, zu):
    fusion = None
    zm = z[15]
    if zm < zu:
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 15, 23, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 23, North, South)
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 15, 8, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 8, North, West)
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 15, 14, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 14, North, East)
    zm = z[0]
    if zm < zu:
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 0, 8, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 8, East, South)
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 0, 1, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 1, East, West)
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 0, 56, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 56, East, North)
    zm = z[63]
    if zm < zu:
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 63, 56, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 56, South, West)
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 63, 55, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 55, South, North)
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 63, 62, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 62, South, East)
    zm = z[6]
    if zm < zu:
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 6, 14, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 14, West, South)
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 6, 62, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 62, West, North)
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 6, 5, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 5, West, East)
    return fusion


def bridge_8(c, z, cu, zu):
    fusion = None
    zm = z[16]
    if zm < zu:
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 16, 24, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 24, North, South)
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 16, 17, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 17, North, West)
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 16, 23, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 23, North, East)
    zm = z[9]
    if zm < zu:
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 9, 17, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 17, East, South)
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 9, 10, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 10, East, West)
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 9, 1, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 1, East, North)
    zm = z[0]
    if zm < zu:
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 0, 1, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 1, South, West)
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 0, 56, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 56, South, North)
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 0, 7, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 7, South, East)
    zm = z[15]
    if zm < zu:
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 15, 23, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 23, West, South)
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 15, 7, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 7, West, North)
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 15, 14, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 14, West, East)
    return fusion


def bridge_9(c, z, cu, zu):
    fusion = None
    zm = z[17]
    if zm < zu:
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 17, 25, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 25, North, South)
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 17, 18, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 18, North, West)
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 17, 16, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 16, North, East)
    zm = z[10]
    if zm < zu:
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 10, 18, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 18, East, South)
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 10, 11, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 11, East, West)
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 10, 2, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 2, East, North)
    zm = z[1]
    if zm < zu:
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 1, 2, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 2, South, West)
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 1, 57, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 57, South, North)
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 1, 0, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 0, South, East)
    zm = z[8]
    if zm < zu:
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 8, 16, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 16, West, South)
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 8, 0, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 0, West, North)
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 8, 15, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 15, West, East)
    return fusion


def bridge_10(c, z, cu, zu):
    fusion = None
    zm = z[18]
    if zm < zu:
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 18, 26, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 26, North, South)
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 18, 19, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 19, North, West)
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 18, 17, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 17, North, East)
    zm = z[11]
    if zm < zu:
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 11, 19, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 19, East, South)
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 11, 12, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 12, East, West)
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 11, 3, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 3, East, North)
    zm = z[2]
    if zm < zu:
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 2, 3, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 3, South, West)
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 2, 58, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 58, South, North)
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 2, 1, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 1, South, East)
    zm = z[9]
    if zm < zu:
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 9, 17, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 17, West, South)
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 9, 1, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 1, West, North)
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 9, 8, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 8, West, East)
    return fusion


def bridge_11(c, z, cu, zu):
    fusion = None
    zm = z[19]
    if zm < zu:
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 19, 27, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 27, North, South)
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 19, 20, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 20, North, West)
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 19, 18, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 18, North, East)
    zm = z[12]
    if zm < zu:
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 12, 20, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 20, East, South)
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 12, 13, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 13, East, West)
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 12, 4, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 4, East, North)
    zm = z[3]
    if zm < zu:
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 3, 4, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 4, South, West)
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 3, 59, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 59, South, North)
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 3, 2, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 2, South, East)
    zm = z[10]
    if zm < zu:
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 10, 18, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 18, West, South)
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 10, 2, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 2, West, North)
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 10, 9, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 9, West, East)
    return fusion


def bridge_12(c, z, cu, zu):
    fusion = None
    zm = z[20]
    if zm < zu:
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 20, 28, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 28, North, South)
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 20, 21, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 21, North, West)
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 20, 19, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 19, North, East)
    zm = z[13]
    if zm < zu:
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 13, 21, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 21, East, South)
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 13, 14, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 14, East, West)
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 13, 5, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 5, East, North)
    zm = z[4]
    if zm < zu:
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 4, 5, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 5, South, West)
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 4, 60, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 60, South, North)
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 4, 3, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 3, South, East)
    zm = z[11]
    if zm < zu:
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 11, 19, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 19, West, South)
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 11, 3, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 3, West, North)
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 11, 10, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 10, West, East)
    return fusion


def bridge_13(c, z, cu, zu):
    fusion = None
    zm = z[21]
    if zm < zu:
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 21, 29, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 29, North, South)
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 21, 22, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 22, North, West)
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 21, 20, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 20, North, East)
    zm = z[14]
    if zm < zu:
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 14, 22, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 22, East, South)
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 14, 15, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 15, East, West)
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 14, 6, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 6, East, North)
    zm = z[5]
    if zm < zu:
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 5, 6, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 6, South, West)
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 5, 61, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 61, South, North)
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 5, 4, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 4, South, East)
    zm = z[12]
    if zm < zu:
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 12, 20, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 20, West, South)
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 12, 4, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 4, West, North)
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 12, 11, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 11, West, East)
    return fusion


def bridge_14(c, z, cu, zu):
    fusion = None
    zm = z[22]
    if zm < zu:
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 22, 30, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 30, North, South)
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 22, 23, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 23, North, West)
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 22, 21, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 21, North, East)
    zm = z[15]
    if zm < zu:
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 15, 23, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 23, East, South)
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 15, 8, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 8, East, West)
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 15, 7, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 7, East, North)
    zm = z[6]
    if zm < zu:
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 6, 7, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 7, South, West)
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 6, 62, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 62, South, North)
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 6, 5, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 5, South, East)
    zm = z[13]
    if zm < zu:
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 13, 21, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 21, West, South)
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 13, 5, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 5, West, North)
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 13, 12, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 12, West, East)
    return fusion


def bridge_15(c, z, cu, zu):
    fusion = None
    zm = z[23]
    if zm < zu:
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 23, 31, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 31, North, South)
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 23, 16, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 16, North, West)
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 23, 22, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 22, North, East)
    zm = z[8]
    if zm < zu:
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 8, 16, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 16, East, South)
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 8, 9, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 9, East, West)
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 8, 0, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 0, East, North)
    zm = z[7]
    if zm < zu:
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 7, 0, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 0, South, West)
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 7, 63, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 63, South, North)
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 7, 6, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 6, South, East)
    zm = z[14]
    if zm < zu:
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 14, 22, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 22, West, South)
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 14, 6, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 6, West, North)
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 14, 13, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 13, West, East)
    return fusion


def bridge_16(c, z, cu, zu):
    fusion = None
    zm = z[24]
    if zm < zu:
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 24, 32, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 32, North, South)
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 24, 25, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 25, North, West)
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 24, 31, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 31, North, East)
    zm = z[17]
    if zm < zu:
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 17, 25, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 25, East, South)
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 17, 18, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 18, East, West)
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 17, 9, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 9, East, North)
    zm = z[8]
    if zm < zu:
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 8, 9, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 9, South, West)
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 8, 0, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 0, South, North)
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 8, 15, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 8, 15, South, East)
    zm = z[23]
    if zm < zu:
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 23, 31, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 31, West, South)
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 23, 15, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 15, West, North)
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 23, 22, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 22, West, East)
    return fusion


def bridge_17(c, z, cu, zu):
    fusion = None
    zm = z[25]
    if zm < zu:
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 25, 33, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 33, North, South)
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 25, 26, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 26, North, West)
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 25, 24, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 24, North, East)
    zm = z[18]
    if zm < zu:
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 18, 26, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 26, East, South)
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 18, 19, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 19, East, West)
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 18, 10, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 10, East, North)
    zm = z[9]
    if zm < zu:
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 9, 10, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 10, South, West)
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 9, 1, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 1, South, North)
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 9, 8, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 9, 8, South, East)
    zm = z[16]
    if zm < zu:
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 16, 24, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 24, West, South)
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 16, 8, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 8, West, North)
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 16, 23, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 23, West, East)
    return fusion


def bridge_18(c, z, cu, zu):
    fusion = None
    zm = z[26]
    if zm < zu:
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 26, 34, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 34, North, South)
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 26, 27, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 27, North, West)
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 26, 25, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 25, North, East)
    zm = z[19]
    if zm < zu:
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 19, 27, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 27, East, South)
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 19, 20, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 20, East, West)
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 19, 11, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 11, East, North)
    zm = z[10]
    if zm < zu:
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 10, 11, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 11, South, West)
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 10, 2, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 2, South, North)
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 10, 9, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 10, 9, South, East)
    zm = z[17]
    if zm < zu:
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 17, 25, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 25, West, South)
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 17, 9, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 9, West, North)
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 17, 16, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 16, West, East)
    return fusion


def bridge_19(c, z, cu, zu):
    fusion = None
    zm = z[27]
    if zm < zu:
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 27, 35, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 35, North, South)
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 27, 28, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 28, North, West)
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 27, 26, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 26, North, East)
    zm = z[20]
    if zm < zu:
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 20, 28, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 28, East, South)
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 20, 21, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 21, East, West)
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 20, 12, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 12, East, North)
    zm = z[11]
    if zm < zu:
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 11, 12, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 12, South, West)
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 11, 3, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 3, South, North)
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 11, 10, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 11, 10, South, East)
    zm = z[18]
    if zm < zu:
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 18, 26, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 26, West, South)
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 18, 10, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 10, West, North)
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 18, 17, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 17, West, East)
    return fusion


def bridge_20(c, z, cu, zu):
    fusion = None
    zm = z[28]
    if zm < zu:
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 28, 36, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 36, North, South)
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 28, 29, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 29, North, West)
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 28, 27, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 27, North, East)
    zm = z[21]
    if zm < zu:
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 21, 29, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 29, East, South)
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 21, 22, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 22, East, West)
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 21, 13, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 13, East, North)
    zm = z[12]
    if zm < zu:
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 12, 13, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 13, South, West)
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 12, 4, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 4, South, North)
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 12, 11, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 12, 11, South, East)
    zm = z[19]
    if zm < zu:
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 19, 27, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 27, West, South)
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 19, 11, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 11, West, North)
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 19, 18, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 18, West, East)
    return fusion


def bridge_21(c, z, cu, zu):
    fusion = None
    zm = z[29]
    if zm < zu:
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 29, 37, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 37, North, South)
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 29, 30, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 30, North, West)
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 29, 28, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 28, North, East)
    zm = z[22]
    if zm < zu:
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 22, 30, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 30, East, South)
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 22, 23, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 23, East, West)
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 22, 14, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 14, East, North)
    zm = z[13]
    if zm < zu:
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 13, 14, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 14, South, West)
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 13, 5, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 5, South, North)
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 13, 12, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 13, 12, South, East)
    zm = z[20]
    if zm < zu:
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 20, 28, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 28, West, South)
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 20, 12, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 12, West, North)
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 20, 19, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 19, West, East)
    return fusion


def bridge_22(c, z, cu, zu):
    fusion = None
    zm = z[30]
    if zm < zu:
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 30, 38, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 38, North, South)
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 30, 31, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 31, North, West)
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 30, 29, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 29, North, East)
    zm = z[23]
    if zm < zu:
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 23, 31, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 31, East, South)
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 23, 16, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 16, East, West)
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 23, 15, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 15, East, North)
    zm = z[14]
    if zm < zu:
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 14, 15, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 15, South, West)
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 14, 6, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 6, South, North)
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 14, 13, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 14, 13, South, East)
    zm = z[21]
    if zm < zu:
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 21, 29, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 29, West, South)
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 21, 13, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 13, West, North)
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 21, 20, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 20, West, East)
    return fusion


def bridge_23(c, z, cu, zu):
    fusion = None
    zm = z[31]
    if zm < zu:
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 31, 39, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 39, North, South)
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 31, 24, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 24, North, West)
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 31, 30, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 30, North, East)
    zm = z[16]
    if zm < zu:
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 16, 24, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 24, East, South)
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 16, 17, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 17, East, West)
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 16, 8, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 8, East, North)
    zm = z[15]
    if zm < zu:
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 15, 8, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 8, South, West)
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 15, 7, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 7, South, North)
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 15, 14, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 15, 14, South, East)
    zm = z[22]
    if zm < zu:
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 22, 30, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 30, West, South)
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 22, 14, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 14, West, North)
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 22, 21, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 21, West, East)
    return fusion


def bridge_24(c, z, cu, zu):
    fusion = None
    zm = z[32]
    if zm < zu:
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 32, 40, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 40, North, South)
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 32, 33, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 33, North, West)
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 32, 39, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 39, North, East)
    zm = z[25]
    if zm < zu:
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 25, 33, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 33, East, South)
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 25, 26, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 26, East, West)
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 25, 17, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 17, East, North)
    zm = z[16]
    if zm < zu:
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 16, 17, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 17, South, West)
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 16, 8, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 8, South, North)
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 16, 23, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 16, 23, South, East)
    zm = z[31]
    if zm < zu:
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 31, 39, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 39, West, South)
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 31, 23, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 23, West, North)
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 31, 30, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 30, West, East)
    return fusion


def bridge_25(c, z, cu, zu):
    fusion = None
    zm = z[33]
    if zm < zu:
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 33, 41, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 41, North, South)
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 33, 34, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 34, North, West)
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 33, 32, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 32, North, East)
    zm = z[26]
    if zm < zu:
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 26, 34, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 34, East, South)
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 26, 27, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 27, East, West)
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 26, 18, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 18, East, North)
    zm = z[17]
    if zm < zu:
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 17, 18, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 18, South, West)
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 17, 9, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 9, South, North)
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 17, 16, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 17, 16, South, East)
    zm = z[24]
    if zm < zu:
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 24, 32, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 32, West, South)
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 24, 16, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 16, West, North)
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 24, 31, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 31, West, East)
    return fusion


def bridge_26(c, z, cu, zu):
    fusion = None
    zm = z[34]
    if zm < zu:
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 34, 42, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 42, North, South)
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 34, 35, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 35, North, West)
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 34, 33, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 33, North, East)
    zm = z[27]
    if zm < zu:
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 27, 35, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 35, East, South)
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 27, 28, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 28, East, West)
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 27, 19, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 19, East, North)
    zm = z[18]
    if zm < zu:
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 18, 19, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 19, South, West)
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 18, 10, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 10, South, North)
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 18, 17, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 18, 17, South, East)
    zm = z[25]
    if zm < zu:
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 25, 33, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 33, West, South)
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 25, 17, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 17, West, North)
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 25, 24, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 24, West, East)
    return fusion


def bridge_27(c, z, cu, zu):
    fusion = None
    zm = z[35]
    if zm < zu:
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 35, 43, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 43, North, South)
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 35, 36, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 36, North, West)
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 35, 34, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 34, North, East)
    zm = z[28]
    if zm < zu:
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 28, 36, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 36, East, South)
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 28, 29, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 29, East, West)
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 28, 20, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 20, East, North)
    zm = z[19]
    if zm < zu:
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 19, 20, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 20, South, West)
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 19, 11, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 11, South, North)
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 19, 18, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 19, 18, South, East)
    zm = z[26]
    if zm < zu:
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 26, 34, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 34, West, South)
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 26, 18, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 18, West, North)
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 26, 25, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 25, West, East)
    return fusion


def bridge_28(c, z, cu, zu):
    fusion = None
    zm = z[36]
    if zm < zu:
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 36, 44, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 44, North, South)
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 36, 37, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 37, North, West)
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 36, 35, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 35, North, East)
    zm = z[29]
    if zm < zu:
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 29, 37, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 37, East, South)
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 29, 30, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 30, East, West)
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 29, 21, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 21, East, North)
    zm = z[20]
    if zm < zu:
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 20, 21, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 21, South, West)
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 20, 12, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 12, South, North)
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 20, 19, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 20, 19, South, East)
    zm = z[27]
    if zm < zu:
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 27, 35, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 35, West, South)
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 27, 19, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 19, West, North)
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 27, 26, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 26, West, East)
    return fusion


def bridge_29(c, z, cu, zu):
    fusion = None
    zm = z[37]
    if zm < zu:
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 37, 45, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 45, North, South)
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 37, 38, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 38, North, West)
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 37, 36, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 36, North, East)
    zm = z[30]
    if zm < zu:
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 30, 38, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 38, East, South)
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 30, 31, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 31, East, West)
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 30, 22, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 22, East, North)
    zm = z[21]
    if zm < zu:
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 21, 22, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 22, South, West)
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 21, 13, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 13, South, North)
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 21, 20, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 21, 20, South, East)
    zm = z[28]
    if zm < zu:
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 28, 36, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 36, West, South)
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 28, 20, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 20, West, North)
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 28, 27, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 27, West, East)
    return fusion


def bridge_30(c, z, cu, zu):
    fusion = None
    zm = z[38]
    if zm < zu:
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 38, 46, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 46, North, South)
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 38, 39, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 39, North, West)
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 38, 37, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 37, North, East)
    zm = z[31]
    if zm < zu:
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 31, 39, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 39, East, South)
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 31, 24, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 24, East, West)
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 31, 23, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 23, East, North)
    zm = z[22]
    if zm < zu:
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 22, 23, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 23, South, West)
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 22, 14, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 14, South, North)
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 22, 21, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 22, 21, South, East)
    zm = z[29]
    if zm < zu:
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 29, 37, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 37, West, South)
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 29, 21, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 21, West, North)
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 29, 28, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 28, West, East)
    return fusion


def bridge_31(c, z, cu, zu):
    fusion = None
    zm = z[39]
    if zm < zu:
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 39, 47, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 47, North, South)
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 39, 32, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 32, North, West)
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 39, 38, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 38, North, East)
    zm = z[24]
    if zm < zu:
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 24, 32, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 32, East, South)
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 24, 25, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 25, East, West)
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 24, 16, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 16, East, North)
    zm = z[23]
    if zm < zu:
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 23, 16, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 16, South, West)
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 23, 15, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 15, South, North)
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 23, 22, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 23, 22, South, East)
    zm = z[30]
    if zm < zu:
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 30, 38, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 38, West, South)
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 30, 22, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 22, West, North)
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 30, 29, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 29, West, East)
    return fusion


def bridge_32(c, z, cu, zu):
    fusion = None
    zm = z[40]
    if zm < zu:
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 40, 48, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 48, North, South)
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 40, 41, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 41, North, West)
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 40, 47, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 47, North, East)
    zm = z[33]
    if zm < zu:
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 33, 41, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 41, East, South)
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 33, 34, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 34, East, West)
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 33, 25, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 25, East, North)
    zm = z[24]
    if zm < zu:
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 24, 25, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 25, South, West)
        if c[16] == cu:
            zw = z[16]
            if zw <= zm:
                return (False, 24, 16, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 16, South, North)
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 24, 31, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 24, 31, South, East)
    zm = z[39]
    if zm < zu:
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 39, 47, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 47, West, South)
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 39, 31, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 31, West, North)
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 39, 38, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 38, West, East)
    return fusion


def bridge_33(c, z, cu, zu):
    fusion = None
    zm = z[41]
    if zm < zu:
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 41, 49, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 49, North, South)
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 41, 42, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 42, North, West)
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 41, 40, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 40, North, East)
    zm = z[34]
    if zm < zu:
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 34, 42, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 42, East, South)
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 34, 35, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 35, East, West)
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 34, 26, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 26, East, North)
    zm = z[25]
    if zm < zu:
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 25, 26, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 26, South, West)
        if c[17] == cu:
            zw = z[17]
            if zw <= zm:
                return (False, 25, 17, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 17, South, North)
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 25, 24, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 25, 24, South, East)
    zm = z[32]
    if zm < zu:
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 32, 40, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 40, West, South)
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 32, 24, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 24, West, North)
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 32, 39, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 39, West, East)
    return fusion


def bridge_34(c, z, cu, zu):
    fusion = None
    zm = z[42]
    if zm < zu:
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 42, 50, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 50, North, South)
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 42, 43, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 43, North, West)
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 42, 41, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 41, North, East)
    zm = z[35]
    if zm < zu:
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 35, 43, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 43, East, South)
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 35, 36, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 36, East, West)
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 35, 27, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 27, East, North)
    zm = z[26]
    if zm < zu:
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 26, 27, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 27, South, West)
        if c[18] == cu:
            zw = z[18]
            if zw <= zm:
                return (False, 26, 18, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 18, South, North)
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 26, 25, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 26, 25, South, East)
    zm = z[33]
    if zm < zu:
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 33, 41, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 41, West, South)
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 33, 25, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 25, West, North)
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 33, 32, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 32, West, East)
    return fusion


def bridge_35(c, z, cu, zu):
    fusion = None
    zm = z[43]
    if zm < zu:
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 43, 51, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 51, North, South)
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 43, 44, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 44, North, West)
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 43, 42, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 42, North, East)
    zm = z[36]
    if zm < zu:
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 36, 44, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 44, East, South)
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 36, 37, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 37, East, West)
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 36, 28, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 28, East, North)
    zm = z[27]
    if zm < zu:
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 27, 28, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 28, South, West)
        if c[19] == cu:
            zw = z[19]
            if zw <= zm:
                return (False, 27, 19, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 19, South, North)
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 27, 26, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 27, 26, South, East)
    zm = z[34]
    if zm < zu:
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 34, 42, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 42, West, South)
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 34, 26, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 26, West, North)
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 34, 33, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 33, West, East)
    return fusion


def bridge_36(c, z, cu, zu):
    fusion = None
    zm = z[44]
    if zm < zu:
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 44, 52, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 52, North, South)
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 44, 45, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 45, North, West)
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 44, 43, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 43, North, East)
    zm = z[37]
    if zm < zu:
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 37, 45, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 45, East, South)
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 37, 38, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 38, East, West)
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 37, 29, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 29, East, North)
    zm = z[28]
    if zm < zu:
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 28, 29, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 29, South, West)
        if c[20] == cu:
            zw = z[20]
            if zw <= zm:
                return (False, 28, 20, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 20, South, North)
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 28, 27, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 28, 27, South, East)
    zm = z[35]
    if zm < zu:
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 35, 43, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 43, West, South)
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 35, 27, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 27, West, North)
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 35, 34, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 34, West, East)
    return fusion


def bridge_37(c, z, cu, zu):
    fusion = None
    zm = z[45]
    if zm < zu:
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 45, 53, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 53, North, South)
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 45, 46, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 46, North, West)
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 45, 44, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 44, North, East)
    zm = z[38]
    if zm < zu:
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 38, 46, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 46, East, South)
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 38, 39, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 39, East, West)
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 38, 30, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 30, East, North)
    zm = z[29]
    if zm < zu:
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 29, 30, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 30, South, West)
        if c[21] == cu:
            zw = z[21]
            if zw <= zm:
                return (False, 29, 21, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 21, South, North)
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 29, 28, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 29, 28, South, East)
    zm = z[36]
    if zm < zu:
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 36, 44, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 44, West, South)
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 36, 28, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 28, West, North)
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 36, 35, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 35, West, East)
    return fusion


def bridge_38(c, z, cu, zu):
    fusion = None
    zm = z[46]
    if zm < zu:
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 46, 54, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 54, North, South)
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 46, 47, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 47, North, West)
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 46, 45, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 45, North, East)
    zm = z[39]
    if zm < zu:
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 39, 47, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 47, East, South)
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 39, 32, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 32, East, West)
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 39, 31, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 31, East, North)
    zm = z[30]
    if zm < zu:
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 30, 31, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 31, South, West)
        if c[22] == cu:
            zw = z[22]
            if zw <= zm:
                return (False, 30, 22, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 22, South, North)
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 30, 29, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 30, 29, South, East)
    zm = z[37]
    if zm < zu:
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 37, 45, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 45, West, South)
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 37, 29, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 29, West, North)
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 37, 36, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 36, West, East)
    return fusion


def bridge_39(c, z, cu, zu):
    fusion = None
    zm = z[47]
    if zm < zu:
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 47, 55, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 55, North, South)
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 47, 40, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 40, North, West)
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 47, 46, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 46, North, East)
    zm = z[32]
    if zm < zu:
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 32, 40, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 40, East, South)
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 32, 33, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 33, East, West)
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 32, 24, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 24, East, North)
    zm = z[31]
    if zm < zu:
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 31, 24, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 24, South, West)
        if c[23] == cu:
            zw = z[23]
            if zw <= zm:
                return (False, 31, 23, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 23, South, North)
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 31, 30, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 31, 30, South, East)
    zm = z[38]
    if zm < zu:
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 38, 46, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 46, West, South)
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 38, 30, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 30, West, North)
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 38, 37, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 37, West, East)
    return fusion


def bridge_40(c, z, cu, zu):
    fusion = None
    zm = z[48]
    if zm < zu:
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 48, 56, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 56, North, South)
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 48, 49, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 49, North, West)
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 48, 55, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 55, North, East)
    zm = z[41]
    if zm < zu:
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 41, 49, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 49, East, South)
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 41, 42, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 42, East, West)
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 41, 33, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 33, East, North)
    zm = z[32]
    if zm < zu:
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 32, 33, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 33, South, West)
        if c[24] == cu:
            zw = z[24]
            if zw <= zm:
                return (False, 32, 24, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 24, South, North)
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 32, 39, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 32, 39, South, East)
    zm = z[47]
    if zm < zu:
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 47, 55, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 55, West, South)
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 47, 39, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 39, West, North)
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 47, 46, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 46, West, East)
    return fusion


def bridge_41(c, z, cu, zu):
    fusion = None
    zm = z[49]
    if zm < zu:
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 49, 57, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 57, North, South)
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 49, 50, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 50, North, West)
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 49, 48, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 48, North, East)
    zm = z[42]
    if zm < zu:
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 42, 50, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 50, East, South)
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 42, 43, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 43, East, West)
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 42, 34, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 34, East, North)
    zm = z[33]
    if zm < zu:
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 33, 34, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 34, South, West)
        if c[25] == cu:
            zw = z[25]
            if zw <= zm:
                return (False, 33, 25, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 25, South, North)
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 33, 32, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 33, 32, South, East)
    zm = z[40]
    if zm < zu:
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 40, 48, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 48, West, South)
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 40, 32, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 32, West, North)
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 40, 47, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 47, West, East)
    return fusion


def bridge_42(c, z, cu, zu):
    fusion = None
    zm = z[50]
    if zm < zu:
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 50, 58, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 58, North, South)
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 50, 51, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 51, North, West)
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 50, 49, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 49, North, East)
    zm = z[43]
    if zm < zu:
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 43, 51, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 51, East, South)
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 43, 44, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 44, East, West)
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 43, 35, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 35, East, North)
    zm = z[34]
    if zm < zu:
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 34, 35, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 35, South, West)
        if c[26] == cu:
            zw = z[26]
            if zw <= zm:
                return (False, 34, 26, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 26, South, North)
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 34, 33, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 34, 33, South, East)
    zm = z[41]
    if zm < zu:
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 41, 49, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 49, West, South)
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 41, 33, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 33, West, North)
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 41, 40, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 40, West, East)
    return fusion


def bridge_43(c, z, cu, zu):
    fusion = None
    zm = z[51]
    if zm < zu:
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 51, 59, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 59, North, South)
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 51, 52, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 52, North, West)
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 51, 50, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 50, North, East)
    zm = z[44]
    if zm < zu:
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 44, 52, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 52, East, South)
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 44, 45, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 45, East, West)
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 44, 36, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 36, East, North)
    zm = z[35]
    if zm < zu:
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 35, 36, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 36, South, West)
        if c[27] == cu:
            zw = z[27]
            if zw <= zm:
                return (False, 35, 27, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 27, South, North)
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 35, 34, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 35, 34, South, East)
    zm = z[42]
    if zm < zu:
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 42, 50, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 50, West, South)
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 42, 34, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 34, West, North)
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 42, 41, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 41, West, East)
    return fusion


def bridge_44(c, z, cu, zu):
    fusion = None
    zm = z[52]
    if zm < zu:
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 52, 60, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 60, North, South)
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 52, 53, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 53, North, West)
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 52, 51, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 51, North, East)
    zm = z[45]
    if zm < zu:
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 45, 53, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 53, East, South)
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 45, 46, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 46, East, West)
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 45, 37, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 37, East, North)
    zm = z[36]
    if zm < zu:
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 36, 37, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 37, South, West)
        if c[28] == cu:
            zw = z[28]
            if zw <= zm:
                return (False, 36, 28, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 28, South, North)
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 36, 35, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 36, 35, South, East)
    zm = z[43]
    if zm < zu:
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 43, 51, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 51, West, South)
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 43, 35, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 35, West, North)
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 43, 42, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 42, West, East)
    return fusion


def bridge_45(c, z, cu, zu):
    fusion = None
    zm = z[53]
    if zm < zu:
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 53, 61, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 61, North, South)
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 53, 54, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 54, North, West)
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 53, 52, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 52, North, East)
    zm = z[46]
    if zm < zu:
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 46, 54, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 54, East, South)
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 46, 47, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 47, East, West)
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 46, 38, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 38, East, North)
    zm = z[37]
    if zm < zu:
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 37, 38, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 38, South, West)
        if c[29] == cu:
            zw = z[29]
            if zw <= zm:
                return (False, 37, 29, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 29, South, North)
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 37, 36, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 37, 36, South, East)
    zm = z[44]
    if zm < zu:
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 44, 52, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 52, West, South)
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 44, 36, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 36, West, North)
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 44, 43, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 43, West, East)
    return fusion


def bridge_46(c, z, cu, zu):
    fusion = None
    zm = z[54]
    if zm < zu:
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 54, 62, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 62, North, South)
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 54, 55, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 55, North, West)
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 54, 53, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 53, North, East)
    zm = z[47]
    if zm < zu:
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 47, 55, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 55, East, South)
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 47, 40, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 40, East, West)
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 47, 39, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 39, East, North)
    zm = z[38]
    if zm < zu:
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 38, 39, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 39, South, West)
        if c[30] == cu:
            zw = z[30]
            if zw <= zm:
                return (False, 38, 30, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 30, South, North)
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 38, 37, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 38, 37, South, East)
    zm = z[45]
    if zm < zu:
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 45, 53, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 53, West, South)
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 45, 37, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 37, West, North)
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 45, 44, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 44, West, East)
    return fusion


def bridge_47(c, z, cu, zu):
    fusion = None
    zm = z[55]
    if zm < zu:
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 55, 63, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 63, North, South)
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 55, 48, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 48, North, West)
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 55, 54, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 54, North, East)
    zm = z[40]
    if zm < zu:
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 40, 48, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 48, East, South)
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 40, 41, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 41, East, West)
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 40, 32, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 32, East, North)
    zm = z[39]
    if zm < zu:
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 39, 32, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 32, South, West)
        if c[31] == cu:
            zw = z[31]
            if zw <= zm:
                return (False, 39, 31, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 31, South, North)
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 39, 38, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 39, 38, South, East)
    zm = z[46]
    if zm < zu:
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 46, 54, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 54, West, South)
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 46, 38, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 38, West, North)
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 46, 45, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 45, West, East)
    return fusion


def bridge_48(c, z, cu, zu):
    fusion = None
    zm = z[56]
    if zm < zu:
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 56, 0, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 0, North, South)
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 56, 57, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 57, North, West)
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 56, 63, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 63, North, East)
    zm = z[49]
    if zm < zu:
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 49, 57, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 57, East, South)
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 49, 50, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 50, East, West)
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 49, 41, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 41, East, North)
    zm = z[40]
    if zm < zu:
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 40, 41, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 41, South, West)
        if c[32] == cu:
            zw = z[32]
            if zw <= zm:
                return (False, 40, 32, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 32, South, North)
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 40, 47, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 40, 47, South, East)
    zm = z[55]
    if zm < zu:
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 55, 63, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 63, West, South)
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 55, 47, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 47, West, North)
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 55, 54, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 54, West, East)
    return fusion


def bridge_49(c, z, cu, zu):
    fusion = None
    zm = z[57]
    if zm < zu:
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 57, 1, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 1, North, South)
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 57, 58, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 58, North, West)
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 57, 56, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 56, North, East)
    zm = z[50]
    if zm < zu:
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 50, 58, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 58, East, South)
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 50, 51, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 51, East, West)
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 50, 42, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 42, East, North)
    zm = z[41]
    if zm < zu:
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 41, 42, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 42, South, West)
        if c[33] == cu:
            zw = z[33]
            if zw <= zm:
                return (False, 41, 33, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 33, South, North)
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 41, 40, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 41, 40, South, East)
    zm = z[48]
    if zm < zu:
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 48, 56, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 56, West, South)
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 48, 40, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 40, West, North)
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 48, 55, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 55, West, East)
    return fusion


def bridge_50(c, z, cu, zu):
    fusion = None
    zm = z[58]
    if zm < zu:
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 58, 2, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 2, North, South)
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 58, 59, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 59, North, West)
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 58, 57, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 57, North, East)
    zm = z[51]
    if zm < zu:
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 51, 59, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 59, East, South)
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 51, 52, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 52, East, West)
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 51, 43, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 43, East, North)
    zm = z[42]
    if zm < zu:
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 42, 43, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 43, South, West)
        if c[34] == cu:
            zw = z[34]
            if zw <= zm:
                return (False, 42, 34, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 34, South, North)
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 42, 41, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 42, 41, South, East)
    zm = z[49]
    if zm < zu:
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 49, 57, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 57, West, South)
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 49, 41, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 41, West, North)
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 49, 48, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 48, West, East)
    return fusion


def bridge_51(c, z, cu, zu):
    fusion = None
    zm = z[59]
    if zm < zu:
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 59, 3, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 3, North, South)
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 59, 60, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 60, North, West)
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 59, 58, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 58, North, East)
    zm = z[52]
    if zm < zu:
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 52, 60, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 60, East, South)
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 52, 53, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 53, East, West)
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 52, 44, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 44, East, North)
    zm = z[43]
    if zm < zu:
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 43, 44, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 44, South, West)
        if c[35] == cu:
            zw = z[35]
            if zw <= zm:
                return (False, 43, 35, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 35, South, North)
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 43, 42, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 43, 42, South, East)
    zm = z[50]
    if zm < zu:
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 50, 58, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 58, West, South)
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 50, 42, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 42, West, North)
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 50, 49, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 49, West, East)
    return fusion


def bridge_52(c, z, cu, zu):
    fusion = None
    zm = z[60]
    if zm < zu:
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 60, 4, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 4, North, South)
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 60, 61, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 61, North, West)
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 60, 59, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 59, North, East)
    zm = z[53]
    if zm < zu:
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 53, 61, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 61, East, South)
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 53, 54, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 54, East, West)
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 53, 45, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 45, East, North)
    zm = z[44]
    if zm < zu:
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 44, 45, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 45, South, West)
        if c[36] == cu:
            zw = z[36]
            if zw <= zm:
                return (False, 44, 36, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 36, South, North)
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 44, 43, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 44, 43, South, East)
    zm = z[51]
    if zm < zu:
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 51, 59, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 59, West, South)
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 51, 43, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 43, West, North)
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 51, 50, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 50, West, East)
    return fusion


def bridge_53(c, z, cu, zu):
    fusion = None
    zm = z[61]
    if zm < zu:
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 61, 5, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 5, North, South)
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 61, 62, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 62, North, West)
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 61, 60, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 60, North, East)
    zm = z[54]
    if zm < zu:
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 54, 62, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 62, East, South)
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 54, 55, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 55, East, West)
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 54, 46, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 46, East, North)
    zm = z[45]
    if zm < zu:
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 45, 46, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 46, South, West)
        if c[37] == cu:
            zw = z[37]
            if zw <= zm:
                return (False, 45, 37, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 37, South, North)
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 45, 44, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 45, 44, South, East)
    zm = z[52]
    if zm < zu:
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 52, 60, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 60, West, South)
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 52, 44, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 44, West, North)
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 52, 51, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 51, West, East)
    return fusion


def bridge_54(c, z, cu, zu):
    fusion = None
    zm = z[62]
    if zm < zu:
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 62, 6, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 6, North, South)
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 62, 63, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 63, North, West)
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 62, 61, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 61, North, East)
    zm = z[55]
    if zm < zu:
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 55, 63, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 63, East, South)
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 55, 48, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 48, East, West)
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 55, 47, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 47, East, North)
    zm = z[46]
    if zm < zu:
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 46, 47, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 47, South, West)
        if c[38] == cu:
            zw = z[38]
            if zw <= zm:
                return (False, 46, 38, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 38, South, North)
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 46, 45, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 46, 45, South, East)
    zm = z[53]
    if zm < zu:
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 53, 61, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 61, West, South)
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 53, 45, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 45, West, North)
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 53, 52, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 52, West, East)
    return fusion


def bridge_55(c, z, cu, zu):
    fusion = None
    zm = z[63]
    if zm < zu:
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 63, 7, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 7, North, South)
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 63, 56, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 56, North, West)
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 63, 62, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 62, North, East)
    zm = z[48]
    if zm < zu:
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 48, 56, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 56, East, South)
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 48, 49, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 49, East, West)
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 48, 40, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 40, East, North)
    zm = z[47]
    if zm < zu:
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 47, 40, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 40, South, West)
        if c[39] == cu:
            zw = z[39]
            if zw <= zm:
                return (False, 47, 39, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 39, South, North)
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 47, 46, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 47, 46, South, East)
    zm = z[54]
    if zm < zu:
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 54, 62, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 62, West, South)
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 54, 46, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 46, West, North)
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 54, 53, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 53, West, East)
    return fusion


def bridge_56(c, z, cu, zu):
    fusion = None
    zm = z[0]
    if zm < zu:
        if c[8] == cu:
            zw = z[8]
            if zw <= zm:
                return (False, 0, 8, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 8, North, South)
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 0, 1, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 1, North, West)
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 0, 7, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 0, 7, North, East)
    zm = z[57]
    if zm < zu:
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 57, 1, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 1, East, South)
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 57, 58, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 58, East, West)
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 57, 49, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 49, East, North)
    zm = z[48]
    if zm < zu:
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 48, 49, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 49, South, West)
        if c[40] == cu:
            zw = z[40]
            if zw <= zm:
                return (False, 48, 40, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 40, South, North)
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 48, 55, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 48, 55, South, East)
    zm = z[63]
    if zm < zu:
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 63, 7, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 7, West, South)
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 63, 55, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 55, West, North)
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 63, 62, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 62, West, East)
    return fusion


def bridge_57(c, z, cu, zu):
    fusion = None
    zm = z[1]
    if zm < zu:
        if c[9] == cu:
            zw = z[9]
            if zw <= zm:
                return (False, 1, 9, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 9, North, South)
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 1, 2, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 2, North, West)
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 1, 0, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 1, 0, North, East)
    zm = z[58]
    if zm < zu:
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 58, 2, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 2, East, South)
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 58, 59, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 59, East, West)
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 58, 50, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 50, East, North)
    zm = z[49]
    if zm < zu:
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 49, 50, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 50, South, West)
        if c[41] == cu:
            zw = z[41]
            if zw <= zm:
                return (False, 49, 41, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 41, South, North)
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 49, 48, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 49, 48, South, East)
    zm = z[56]
    if zm < zu:
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 56, 0, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 0, West, South)
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 56, 48, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 48, West, North)
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 56, 63, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 63, West, East)
    return fusion


def bridge_58(c, z, cu, zu):
    fusion = None
    zm = z[2]
    if zm < zu:
        if c[10] == cu:
            zw = z[10]
            if zw <= zm:
                return (False, 2, 10, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 10, North, South)
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 2, 3, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 3, North, West)
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 2, 1, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 2, 1, North, East)
    zm = z[59]
    if zm < zu:
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 59, 3, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 3, East, South)
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 59, 60, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 60, East, West)
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 59, 51, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 51, East, North)
    zm = z[50]
    if zm < zu:
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 50, 51, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 51, South, West)
        if c[42] == cu:
            zw = z[42]
            if zw <= zm:
                return (False, 50, 42, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 42, South, North)
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 50, 49, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 50, 49, South, East)
    zm = z[57]
    if zm < zu:
        if c[1] == cu:
            zw = z[1]
            if zw <= zm:
                return (False, 57, 1, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 1, West, South)
        if c[49] == cu:
            zw = z[49]
            if zw <= zm:
                return (False, 57, 49, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 49, West, North)
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 57, 56, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 57, 56, West, East)
    return fusion


def bridge_59(c, z, cu, zu):
    fusion = None
    zm = z[3]
    if zm < zu:
        if c[11] == cu:
            zw = z[11]
            if zw <= zm:
                return (False, 3, 11, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 11, North, South)
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 3, 4, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 4, North, West)
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 3, 2, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 3, 2, North, East)
    zm = z[60]
    if zm < zu:
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 60, 4, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 4, East, South)
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 60, 61, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 61, East, West)
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 60, 52, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 52, East, North)
    zm = z[51]
    if zm < zu:
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 51, 52, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 52, South, West)
        if c[43] == cu:
            zw = z[43]
            if zw <= zm:
                return (False, 51, 43, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 43, South, North)
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 51, 50, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 51, 50, South, East)
    zm = z[58]
    if zm < zu:
        if c[2] == cu:
            zw = z[2]
            if zw <= zm:
                return (False, 58, 2, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 2, West, South)
        if c[50] == cu:
            zw = z[50]
            if zw <= zm:
                return (False, 58, 50, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 50, West, North)
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 58, 57, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 58, 57, West, East)
    return fusion


def bridge_60(c, z, cu, zu):
    fusion = None
    zm = z[4]
    if zm < zu:
        if c[12] == cu:
            zw = z[12]
            if zw <= zm:
                return (False, 4, 12, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 12, North, South)
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 4, 5, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 5, North, West)
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 4, 3, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 4, 3, North, East)
    zm = z[61]
    if zm < zu:
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 61, 5, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 5, East, South)
        if c[62] == cu:
            zw = z[62]
            if zw <= zm:
                return (False, 61, 62, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 62, East, West)
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 61, 53, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 53, East, North)
    zm = z[52]
    if zm < zu:
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 52, 53, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 53, South, West)
        if c[44] == cu:
            zw = z[44]
            if zw <= zm:
                return (False, 52, 44, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 44, South, North)
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 52, 51, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 52, 51, South, East)
    zm = z[59]
    if zm < zu:
        if c[3] == cu:
            zw = z[3]
            if zw <= zm:
                return (False, 59, 3, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 3, West, South)
        if c[51] == cu:
            zw = z[51]
            if zw <= zm:
                return (False, 59, 51, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 51, West, North)
        if c[58] == cu:
            zw = z[58]
            if zw <= zm:
                return (False, 59, 58, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 59, 58, West, East)
    return fusion


def bridge_61(c, z, cu, zu):
    fusion = None
    zm = z[5]
    if zm < zu:
        if c[13] == cu:
            zw = z[13]
            if zw <= zm:
                return (False, 5, 13, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 13, North, South)
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 5, 6, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 6, North, West)
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 5, 4, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 5, 4, North, East)
    zm = z[62]
    if zm < zu:
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 62, 6, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 6, East, South)
        if c[63] == cu:
            zw = z[63]
            if zw <= zm:
                return (False, 62, 63, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 63, East, West)
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 62, 54, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 54, East, North)
    zm = z[53]
    if zm < zu:
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 53, 54, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 54, South, West)
        if c[45] == cu:
            zw = z[45]
            if zw <= zm:
                return (False, 53, 45, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 45, South, North)
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 53, 52, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 53, 52, South, East)
    zm = z[60]
    if zm < zu:
        if c[4] == cu:
            zw = z[4]
            if zw <= zm:
                return (False, 60, 4, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 4, West, South)
        if c[52] == cu:
            zw = z[52]
            if zw <= zm:
                return (False, 60, 52, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 52, West, North)
        if c[59] == cu:
            zw = z[59]
            if zw <= zm:
                return (False, 60, 59, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 60, 59, West, East)
    return fusion


def bridge_62(c, z, cu, zu):
    fusion = None
    zm = z[6]
    if zm < zu:
        if c[14] == cu:
            zw = z[14]
            if zw <= zm:
                return (False, 6, 14, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 14, North, South)
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 6, 7, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 7, North, West)
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 6, 5, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 6, 5, North, East)
    zm = z[63]
    if zm < zu:
        if c[7] == cu:
            zw = z[7]
            if zw <= zm:
                return (False, 63, 7, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 7, East, South)
        if c[56] == cu:
            zw = z[56]
            if zw <= zm:
                return (False, 63, 56, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 56, East, West)
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 63, 55, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 63, 55, East, North)
    zm = z[54]
    if zm < zu:
        if c[55] == cu:
            zw = z[55]
            if zw <= zm:
                return (False, 54, 55, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 55, South, West)
        if c[46] == cu:
            zw = z[46]
            if zw <= zm:
                return (False, 54, 46, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 46, South, North)
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 54, 53, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 54, 53, South, East)
    zm = z[61]
    if zm < zu:
        if c[5] == cu:
            zw = z[5]
            if zw <= zm:
                return (False, 61, 5, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 5, West, South)
        if c[53] == cu:
            zw = z[53]
            if zw <= zm:
                return (False, 61, 53, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 53, West, North)
        if c[60] == cu:
            zw = z[60]
            if zw <= zm:
                return (False, 61, 60, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 61, 60, West, East)
    return fusion


def bridge_63(c, z, cu, zu):
    fusion = None
    zm = z[7]
    if zm < zu:
        if c[15] == cu:
            zw = z[15]
            if zw <= zm:
                return (False, 7, 15, North, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 15, North, South)
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 7, 0, North, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 0, North, West)
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 7, 6, North, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 7, 6, North, East)
    zm = z[56]
    if zm < zu:
        if c[0] == cu:
            zw = z[0]
            if zw <= zm:
                return (False, 56, 0, East, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 0, East, South)
        if c[57] == cu:
            zw = z[57]
            if zw <= zm:
                return (False, 56, 57, East, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 57, East, West)
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 56, 48, East, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 56, 48, East, North)
    zm = z[55]
    if zm < zu:
        if c[48] == cu:
            zw = z[48]
            if zw <= zm:
                return (False, 55, 48, South, East)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 48, South, West)
        if c[47] == cu:
            zw = z[47]
            if zw <= zm:
                return (False, 55, 47, South, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 47, South, North)
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 55, 54, South, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 55, 54, South, East)
    zm = z[62]
    if zm < zu:
        if c[6] == cu:
            zw = z[6]
            if zw <= zm:
                return (False, 62, 6, West, North)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 6, West, South)
        if c[54] == cu:
            zw = z[54]
            if zw <= zm:
                return (False, 62, 54, West, South)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 54, West, North)
        if c[61] == cu:
            zw = z[61]
            if zw <= zm:
                return (False, 62, 61, West, West)
            if fusion == None and zw >= zm + 2:
                fusion = (True, 62, 61, West, East)
    return fusion


BRIDGE = [bridge_0, bridge_1, bridge_2, bridge_3, bridge_4, bridge_5, bridge_6, bridge_7, bridge_8, bridge_9, bridge_10, bridge_11, bridge_12, bridge_13, bridge_14, bridge_15, bridge_16, bridge_17, bridge_18, bridge_19, bridge_20, bridge_21, bridge_22, bridge_23, bridge_24, bridge_25, bridge_26, bridge_27, bridge_28, bridge_29, bridge_30, bridge_31, bridge_32, bridge_33, bridge_34, bridge_35, bridge_36, bridge_37, bridge_38, bridge_39, bridge_40, bridge_41, bridge_42, bridge_43, bridge_44, bridge_45, bridge_46, bridge_47, bridge_48, bridge_49, bridge_50, bridge_51, bridge_52, bridge_53, bridge_54, bridge_55, bridge_56, bridge_57, bridge_58, bridge_59, bridge_60, bridge_61, bridge_62, bridge_63]


def edges_0(c, z, cp, zp, ready):
    if c[8] == cp:
        zn = z[8]
        if zp > zn:
            ready.append(0)
        elif zn > zp:
            ready.append(34)
    if c[1] == cp:
        zn = z[1]
        if zp > zn:
            ready.append(1)
        elif zn > zp:
            ready.append(7)
    if c[56] == cp:
        zn = z[56]
        if zp > zn:
            ready.append(2)
        elif zn > zp:
            ready.append(224)
    if c[7] == cp:
        zn = z[7]
        if zp > zn:
            ready.append(3)
        elif zn > zp:
            ready.append(29)


def edges_1(c, z, cp, zp, ready):
    if c[9] == cp:
        zn = z[9]
        if zp > zn:
            ready.append(4)
        elif zn > zp:
            ready.append(38)
    if c[2] == cp:
        zn = z[2]
        if zp > zn:
            ready.append(5)
        elif zn > zp:
            ready.append(11)
    if c[57] == cp:
        zn = z[57]
        if zp > zn:
            ready.append(6)
        elif zn > zp:
            ready.append(228)
    if c[0] == cp:
        zn = z[0]
        if zp > zn:
            ready.append(7)
        elif zn > zp:
            ready.append(1)


def edges_2(c, z, cp, zp, ready):
    if c[10] == cp:
        zn = z[10]
        if zp > zn:
            ready.append(8)
        elif zn > zp:
            ready.append(42)
    if c[3] == cp:
        zn = z[3]
        if zp > zn:
            ready.append(9)
        elif zn > zp:
            ready.append(15)
    if c[58] == cp:
        zn = z[58]
        if zp > zn:
            ready.append(10)
        elif zn > zp:
            ready.append(232)
    if c[1] == cp:
        zn = z[1]
        if zp > zn:
            ready.append(11)
        elif zn > zp:
            ready.append(5)


def edges_3(c, z, cp, zp, ready):
    if c[11] == cp:
        zn = z[11]
        if zp > zn:
            ready.append(12)
        elif zn > zp:
            ready.append(46)
    if c[4] == cp:
        zn = z[4]
        if zp > zn:
            ready.append(13)
        elif zn > zp:
            ready.append(19)
    if c[59] == cp:
        zn = z[59]
        if zp > zn:
            ready.append(14)
        elif zn > zp:
            ready.append(236)
    if c[2] == cp:
        zn = z[2]
        if zp > zn:
            ready.append(15)
        elif zn > zp:
            ready.append(9)


def edges_4(c, z, cp, zp, ready):
    if c[12] == cp:
        zn = z[12]
        if zp > zn:
            ready.append(16)
        elif zn > zp:
            ready.append(50)
    if c[5] == cp:
        zn = z[5]
        if zp > zn:
            ready.append(17)
        elif zn > zp:
            ready.append(23)
    if c[60] == cp:
        zn = z[60]
        if zp > zn:
            ready.append(18)
        elif zn > zp:
            ready.append(240)
    if c[3] == cp:
        zn = z[3]
        if zp > zn:
            ready.append(19)
        elif zn > zp:
            ready.append(13)


def edges_5(c, z, cp, zp, ready):
    if c[13] == cp:
        zn = z[13]
        if zp > zn:
            ready.append(20)
        elif zn > zp:
            ready.append(54)
    if c[6] == cp:
        zn = z[6]
        if zp > zn:
            ready.append(21)
        elif zn > zp:
            ready.append(27)
    if c[61] == cp:
        zn = z[61]
        if zp > zn:
            ready.append(22)
        elif zn > zp:
            ready.append(244)
    if c[4] == cp:
        zn = z[4]
        if zp > zn:
            ready.append(23)
        elif zn > zp:
            ready.append(17)


def edges_6(c, z, cp, zp, ready):
    if c[14] == cp:
        zn = z[14]
        if zp > zn:
            ready.append(24)
        elif zn > zp:
            ready.append(58)
    if c[7] == cp:
        zn = z[7]
        if zp > zn:
            ready.append(25)
        elif zn > zp:
            ready.append(31)
    if c[62] == cp:
        zn = z[62]
        if zp > zn:
            ready.append(26)
        elif zn > zp:
            ready.append(248)
    if c[5] == cp:
        zn = z[5]
        if zp > zn:
            ready.append(27)
        elif zn > zp:
            ready.append(21)


def edges_7(c, z, cp, zp, ready):
    if c[15] == cp:
        zn = z[15]
        if zp > zn:
            ready.append(28)
        elif zn > zp:
            ready.append(62)
    if c[0] == cp:
        zn = z[0]
        if zp > zn:
            ready.append(29)
        elif zn > zp:
            ready.append(3)
    if c[63] == cp:
        zn = z[63]
        if zp > zn:
            ready.append(30)
        elif zn > zp:
            ready.append(252)
    if c[6] == cp:
        zn = z[6]
        if zp > zn:
            ready.append(31)
        elif zn > zp:
            ready.append(25)


def edges_8(c, z, cp, zp, ready):
    if c[16] == cp:
        zn = z[16]
        if zp > zn:
            ready.append(32)
        elif zn > zp:
            ready.append(66)
    if c[9] == cp:
        zn = z[9]
        if zp > zn:
            ready.append(33)
        elif zn > zp:
            ready.append(39)
    if c[0] == cp:
        zn = z[0]
        if zp > zn:
            ready.append(34)
        elif zn > zp:
            ready.append(0)
    if c[15] == cp:
        zn = z[15]
        if zp > zn:
            ready.append(35)
        elif zn > zp:
            ready.append(61)


def edges_9(c, z, cp, zp, ready):
    if c[17] == cp:
        zn = z[17]
        if zp > zn:
            ready.append(36)
        elif zn > zp:
            ready.append(70)
    if c[10] == cp:
        zn = z[10]
        if zp > zn:
            ready.append(37)
        elif zn > zp:
            ready.append(43)
    if c[1] == cp:
        zn = z[1]
        if zp > zn:
            ready.append(38)
        elif zn > zp:
            ready.append(4)
    if c[8] == cp:
        zn = z[8]
        if zp > zn:
            ready.append(39)
        elif zn > zp:
            ready.append(33)


def edges_10(c, z, cp, zp, ready):
    if c[18] == cp:
        zn = z[18]
        if zp > zn:
            ready.append(40)
        elif zn > zp:
            ready.append(74)
    if c[11] == cp:
        zn = z[11]
        if zp > zn:
            ready.append(41)
        elif zn > zp:
            ready.append(47)
    if c[2] == cp:
        zn = z[2]
        if zp > zn:
            ready.append(42)
        elif zn > zp:
            ready.append(8)
    if c[9] == cp:
        zn = z[9]
        if zp > zn:
            ready.append(43)
        elif zn > zp:
            ready.append(37)


def edges_11(c, z, cp, zp, ready):
    if c[19] == cp:
        zn = z[19]
        if zp > zn:
            ready.append(44)
        elif zn > zp:
            ready.append(78)
    if c[12] == cp:
        zn = z[12]
        if zp > zn:
            ready.append(45)
        elif zn > zp:
            ready.append(51)
    if c[3] == cp:
        zn = z[3]
        if zp > zn:
            ready.append(46)
        elif zn > zp:
            ready.append(12)
    if c[10] == cp:
        zn = z[10]
        if zp > zn:
            ready.append(47)
        elif zn > zp:
            ready.append(41)


def edges_12(c, z, cp, zp, ready):
    if c[20] == cp:
        zn = z[20]
        if zp > zn:
            ready.append(48)
        elif zn > zp:
            ready.append(82)
    if c[13] == cp:
        zn = z[13]
        if zp > zn:
            ready.append(49)
        elif zn > zp:
            ready.append(55)
    if c[4] == cp:
        zn = z[4]
        if zp > zn:
            ready.append(50)
        elif zn > zp:
            ready.append(16)
    if c[11] == cp:
        zn = z[11]
        if zp > zn:
            ready.append(51)
        elif zn > zp:
            ready.append(45)


def edges_13(c, z, cp, zp, ready):
    if c[21] == cp:
        zn = z[21]
        if zp > zn:
            ready.append(52)
        elif zn > zp:
            ready.append(86)
    if c[14] == cp:
        zn = z[14]
        if zp > zn:
            ready.append(53)
        elif zn > zp:
            ready.append(59)
    if c[5] == cp:
        zn = z[5]
        if zp > zn:
            ready.append(54)
        elif zn > zp:
            ready.append(20)
    if c[12] == cp:
        zn = z[12]
        if zp > zn:
            ready.append(55)
        elif zn > zp:
            ready.append(49)


def edges_14(c, z, cp, zp, ready):
    if c[22] == cp:
        zn = z[22]
        if zp > zn:
            ready.append(56)
        elif zn > zp:
            ready.append(90)
    if c[15] == cp:
        zn = z[15]
        if zp > zn:
            ready.append(57)
        elif zn > zp:
            ready.append(63)
    if c[6] == cp:
        zn = z[6]
        if zp > zn:
            ready.append(58)
        elif zn > zp:
            ready.append(24)
    if c[13] == cp:
        zn = z[13]
        if zp > zn:
            ready.append(59)
        elif zn > zp:
            ready.append(53)


def edges_15(c, z, cp, zp, ready):
    if c[23] == cp:
        zn = z[23]
        if zp > zn:
            ready.append(60)
        elif zn > zp:
            ready.append(94)
    if c[8] == cp:
        zn = z[8]
        if zp > zn:
            ready.append(61)
        elif zn > zp:
            ready.append(35)
    if c[7] == cp:
        zn = z[7]
        if zp > zn:
            ready.append(62)
        elif zn > zp:
            ready.append(28)
    if c[14] == cp:
        zn = z[14]
        if zp > zn:
            ready.append(63)
        elif zn > zp:
            ready.append(57)


def edges_16(c, z, cp, zp, ready):
    if c[24] == cp:
        zn = z[24]
        if zp > zn:
            ready.append(64)
        elif zn > zp:
            ready.append(98)
    if c[17] == cp:
        zn = z[17]
        if zp > zn:
            ready.append(65)
        elif zn > zp:
            ready.append(71)
    if c[8] == cp:
        zn = z[8]
        if zp > zn:
            ready.append(66)
        elif zn > zp:
            ready.append(32)
    if c[23] == cp:
        zn = z[23]
        if zp > zn:
            ready.append(67)
        elif zn > zp:
            ready.append(93)


def edges_17(c, z, cp, zp, ready):
    if c[25] == cp:
        zn = z[25]
        if zp > zn:
            ready.append(68)
        elif zn > zp:
            ready.append(102)
    if c[18] == cp:
        zn = z[18]
        if zp > zn:
            ready.append(69)
        elif zn > zp:
            ready.append(75)
    if c[9] == cp:
        zn = z[9]
        if zp > zn:
            ready.append(70)
        elif zn > zp:
            ready.append(36)
    if c[16] == cp:
        zn = z[16]
        if zp > zn:
            ready.append(71)
        elif zn > zp:
            ready.append(65)


def edges_18(c, z, cp, zp, ready):
    if c[26] == cp:
        zn = z[26]
        if zp > zn:
            ready.append(72)
        elif zn > zp:
            ready.append(106)
    if c[19] == cp:
        zn = z[19]
        if zp > zn:
            ready.append(73)
        elif zn > zp:
            ready.append(79)
    if c[10] == cp:
        zn = z[10]
        if zp > zn:
            ready.append(74)
        elif zn > zp:
            ready.append(40)
    if c[17] == cp:
        zn = z[17]
        if zp > zn:
            ready.append(75)
        elif zn > zp:
            ready.append(69)


def edges_19(c, z, cp, zp, ready):
    if c[27] == cp:
        zn = z[27]
        if zp > zn:
            ready.append(76)
        elif zn > zp:
            ready.append(110)
    if c[20] == cp:
        zn = z[20]
        if zp > zn:
            ready.append(77)
        elif zn > zp:
            ready.append(83)
    if c[11] == cp:
        zn = z[11]
        if zp > zn:
            ready.append(78)
        elif zn > zp:
            ready.append(44)
    if c[18] == cp:
        zn = z[18]
        if zp > zn:
            ready.append(79)
        elif zn > zp:
            ready.append(73)


def edges_20(c, z, cp, zp, ready):
    if c[28] == cp:
        zn = z[28]
        if zp > zn:
            ready.append(80)
        elif zn > zp:
            ready.append(114)
    if c[21] == cp:
        zn = z[21]
        if zp > zn:
            ready.append(81)
        elif zn > zp:
            ready.append(87)
    if c[12] == cp:
        zn = z[12]
        if zp > zn:
            ready.append(82)
        elif zn > zp:
            ready.append(48)
    if c[19] == cp:
        zn = z[19]
        if zp > zn:
            ready.append(83)
        elif zn > zp:
            ready.append(77)


def edges_21(c, z, cp, zp, ready):
    if c[29] == cp:
        zn = z[29]
        if zp > zn:
            ready.append(84)
        elif zn > zp:
            ready.append(118)
    if c[22] == cp:
        zn = z[22]
        if zp > zn:
            ready.append(85)
        elif zn > zp:
            ready.append(91)
    if c[13] == cp:
        zn = z[13]
        if zp > zn:
            ready.append(86)
        elif zn > zp:
            ready.append(52)
    if c[20] == cp:
        zn = z[20]
        if zp > zn:
            ready.append(87)
        elif zn > zp:
            ready.append(81)


def edges_22(c, z, cp, zp, ready):
    if c[30] == cp:
        zn = z[30]
        if zp > zn:
            ready.append(88)
        elif zn > zp:
            ready.append(122)
    if c[23] == cp:
        zn = z[23]
        if zp > zn:
            ready.append(89)
        elif zn > zp:
            ready.append(95)
    if c[14] == cp:
        zn = z[14]
        if zp > zn:
            ready.append(90)
        elif zn > zp:
            ready.append(56)
    if c[21] == cp:
        zn = z[21]
        if zp > zn:
            ready.append(91)
        elif zn > zp:
            ready.append(85)


def edges_23(c, z, cp, zp, ready):
    if c[31] == cp:
        zn = z[31]
        if zp > zn:
            ready.append(92)
        elif zn > zp:
            ready.append(126)
    if c[16] == cp:
        zn = z[16]
        if zp > zn:
            ready.append(93)
        elif zn > zp:
            ready.append(67)
    if c[15] == cp:
        zn = z[15]
        if zp > zn:
            ready.append(94)
        elif zn > zp:
            ready.append(60)
    if c[22] == cp:
        zn = z[22]
        if zp > zn:
            ready.append(95)
        elif zn > zp:
            ready.append(89)


def edges_24(c, z, cp, zp, ready):
    if c[32] == cp:
        zn = z[32]
        if zp > zn:
            ready.append(96)
        elif zn > zp:
            ready.append(130)
    if c[25] == cp:
        zn = z[25]
        if zp > zn:
            ready.append(97)
        elif zn > zp:
            ready.append(103)
    if c[16] == cp:
        zn = z[16]
        if zp > zn:
            ready.append(98)
        elif zn > zp:
            ready.append(64)
    if c[31] == cp:
        zn = z[31]
        if zp > zn:
            ready.append(99)
        elif zn > zp:
            ready.append(125)


def edges_25(c, z, cp, zp, ready):
    if c[33] == cp:
        zn = z[33]
        if zp > zn:
            ready.append(100)
        elif zn > zp:
            ready.append(134)
    if c[26] == cp:
        zn = z[26]
        if zp > zn:
            ready.append(101)
        elif zn > zp:
            ready.append(107)
    if c[17] == cp:
        zn = z[17]
        if zp > zn:
            ready.append(102)
        elif zn > zp:
            ready.append(68)
    if c[24] == cp:
        zn = z[24]
        if zp > zn:
            ready.append(103)
        elif zn > zp:
            ready.append(97)


def edges_26(c, z, cp, zp, ready):
    if c[34] == cp:
        zn = z[34]
        if zp > zn:
            ready.append(104)
        elif zn > zp:
            ready.append(138)
    if c[27] == cp:
        zn = z[27]
        if zp > zn:
            ready.append(105)
        elif zn > zp:
            ready.append(111)
    if c[18] == cp:
        zn = z[18]
        if zp > zn:
            ready.append(106)
        elif zn > zp:
            ready.append(72)
    if c[25] == cp:
        zn = z[25]
        if zp > zn:
            ready.append(107)
        elif zn > zp:
            ready.append(101)


def edges_27(c, z, cp, zp, ready):
    if c[35] == cp:
        zn = z[35]
        if zp > zn:
            ready.append(108)
        elif zn > zp:
            ready.append(142)
    if c[28] == cp:
        zn = z[28]
        if zp > zn:
            ready.append(109)
        elif zn > zp:
            ready.append(115)
    if c[19] == cp:
        zn = z[19]
        if zp > zn:
            ready.append(110)
        elif zn > zp:
            ready.append(76)
    if c[26] == cp:
        zn = z[26]
        if zp > zn:
            ready.append(111)
        elif zn > zp:
            ready.append(105)


def edges_28(c, z, cp, zp, ready):
    if c[36] == cp:
        zn = z[36]
        if zp > zn:
            ready.append(112)
        elif zn > zp:
            ready.append(146)
    if c[29] == cp:
        zn = z[29]
        if zp > zn:
            ready.append(113)
        elif zn > zp:
            ready.append(119)
    if c[20] == cp:
        zn = z[20]
        if zp > zn:
            ready.append(114)
        elif zn > zp:
            ready.append(80)
    if c[27] == cp:
        zn = z[27]
        if zp > zn:
            ready.append(115)
        elif zn > zp:
            ready.append(109)


def edges_29(c, z, cp, zp, ready):
    if c[37] == cp:
        zn = z[37]
        if zp > zn:
            ready.append(116)
        elif zn > zp:
            ready.append(150)
    if c[30] == cp:
        zn = z[30]
        if zp > zn:
            ready.append(117)
        elif zn > zp:
            ready.append(123)
    if c[21] == cp:
        zn = z[21]
        if zp > zn:
            ready.append(118)
        elif zn > zp:
            ready.append(84)
    if c[28] == cp:
        zn = z[28]
        if zp > zn:
            ready.append(119)
        elif zn > zp:
            ready.append(113)


def edges_30(c, z, cp, zp, ready):
    if c[38] == cp:
        zn = z[38]
        if zp > zn:
            ready.append(120)
        elif zn > zp:
            ready.append(154)
    if c[31] == cp:
        zn = z[31]
        if zp > zn:
            ready.append(121)
        elif zn > zp:
            ready.append(127)
    if c[22] == cp:
        zn = z[22]
        if zp > zn:
            ready.append(122)
        elif zn > zp:
            ready.append(88)
    if c[29] == cp:
        zn = z[29]
        if zp > zn:
            ready.append(123)
        elif zn > zp:
            ready.append(117)


def edges_31(c, z, cp, zp, ready):
    if c[39] == cp:
        zn = z[39]
        if zp > zn:
            ready.append(124)
        elif zn > zp:
            ready.append(158)
    if c[24] == cp:
        zn = z[24]
        if zp > zn:
            ready.append(125)
        elif zn > zp:
            ready.append(99)
    if c[23] == cp:
        zn = z[23]
        if zp > zn:
            ready.append(126)
        elif zn > zp:
            ready.append(92)
    if c[30] == cp:
        zn = z[30]
        if zp > zn:
            ready.append(127)
        elif zn > zp:
            ready.append(121)


def edges_32(c, z, cp, zp, ready):
    if c[40] == cp:
        zn = z[40]
        if zp > zn:
            ready.append(128)
        elif zn > zp:
            ready.append(162)
    if c[33] == cp:
        zn = z[33]
        if zp > zn:
            ready.append(129)
        elif zn > zp:
            ready.append(135)
    if c[24] == cp:
        zn = z[24]
        if zp > zn:
            ready.append(130)
        elif zn > zp:
            ready.append(96)
    if c[39] == cp:
        zn = z[39]
        if zp > zn:
            ready.append(131)
        elif zn > zp:
            ready.append(157)


def edges_33(c, z, cp, zp, ready):
    if c[41] == cp:
        zn = z[41]
        if zp > zn:
            ready.append(132)
        elif zn > zp:
            ready.append(166)
    if c[34] == cp:
        zn = z[34]
        if zp > zn:
            ready.append(133)
        elif zn > zp:
            ready.append(139)
    if c[25] == cp:
        zn = z[25]
        if zp > zn:
            ready.append(134)
        elif zn > zp:
            ready.append(100)
    if c[32] == cp:
        zn = z[32]
        if zp > zn:
            ready.append(135)
        elif zn > zp:
            ready.append(129)


def edges_34(c, z, cp, zp, ready):
    if c[42] == cp:
        zn = z[42]
        if zp > zn:
            ready.append(136)
        elif zn > zp:
            ready.append(170)
    if c[35] == cp:
        zn = z[35]
        if zp > zn:
            ready.append(137)
        elif zn > zp:
            ready.append(143)
    if c[26] == cp:
        zn = z[26]
        if zp > zn:
            ready.append(138)
        elif zn > zp:
            ready.append(104)
    if c[33] == cp:
        zn = z[33]
        if zp > zn:
            ready.append(139)
        elif zn > zp:
            ready.append(133)


def edges_35(c, z, cp, zp, ready):
    if c[43] == cp:
        zn = z[43]
        if zp > zn:
            ready.append(140)
        elif zn > zp:
            ready.append(174)
    if c[36] == cp:
        zn = z[36]
        if zp > zn:
            ready.append(141)
        elif zn > zp:
            ready.append(147)
    if c[27] == cp:
        zn = z[27]
        if zp > zn:
            ready.append(142)
        elif zn > zp:
            ready.append(108)
    if c[34] == cp:
        zn = z[34]
        if zp > zn:
            ready.append(143)
        elif zn > zp:
            ready.append(137)


def edges_36(c, z, cp, zp, ready):
    if c[44] == cp:
        zn = z[44]
        if zp > zn:
            ready.append(144)
        elif zn > zp:
            ready.append(178)
    if c[37] == cp:
        zn = z[37]
        if zp > zn:
            ready.append(145)
        elif zn > zp:
            ready.append(151)
    if c[28] == cp:
        zn = z[28]
        if zp > zn:
            ready.append(146)
        elif zn > zp:
            ready.append(112)
    if c[35] == cp:
        zn = z[35]
        if zp > zn:
            ready.append(147)
        elif zn > zp:
            ready.append(141)


def edges_37(c, z, cp, zp, ready):
    if c[45] == cp:
        zn = z[45]
        if zp > zn:
            ready.append(148)
        elif zn > zp:
            ready.append(182)
    if c[38] == cp:
        zn = z[38]
        if zp > zn:
            ready.append(149)
        elif zn > zp:
            ready.append(155)
    if c[29] == cp:
        zn = z[29]
        if zp > zn:
            ready.append(150)
        elif zn > zp:
            ready.append(116)
    if c[36] == cp:
        zn = z[36]
        if zp > zn:
            ready.append(151)
        elif zn > zp:
            ready.append(145)


def edges_38(c, z, cp, zp, ready):
    if c[46] == cp:
        zn = z[46]
        if zp > zn:
            ready.append(152)
        elif zn > zp:
            ready.append(186)
    if c[39] == cp:
        zn = z[39]
        if zp > zn:
            ready.append(153)
        elif zn > zp:
            ready.append(159)
    if c[30] == cp:
        zn = z[30]
        if zp > zn:
            ready.append(154)
        elif zn > zp:
            ready.append(120)
    if c[37] == cp:
        zn = z[37]
        if zp > zn:
            ready.append(155)
        elif zn > zp:
            ready.append(149)


def edges_39(c, z, cp, zp, ready):
    if c[47] == cp:
        zn = z[47]
        if zp > zn:
            ready.append(156)
        elif zn > zp:
            ready.append(190)
    if c[32] == cp:
        zn = z[32]
        if zp > zn:
            ready.append(157)
        elif zn > zp:
            ready.append(131)
    if c[31] == cp:
        zn = z[31]
        if zp > zn:
            ready.append(158)
        elif zn > zp:
            ready.append(124)
    if c[38] == cp:
        zn = z[38]
        if zp > zn:
            ready.append(159)
        elif zn > zp:
            ready.append(153)


def edges_40(c, z, cp, zp, ready):
    if c[48] == cp:
        zn = z[48]
        if zp > zn:
            ready.append(160)
        elif zn > zp:
            ready.append(194)
    if c[41] == cp:
        zn = z[41]
        if zp > zn:
            ready.append(161)
        elif zn > zp:
            ready.append(167)
    if c[32] == cp:
        zn = z[32]
        if zp > zn:
            ready.append(162)
        elif zn > zp:
            ready.append(128)
    if c[47] == cp:
        zn = z[47]
        if zp > zn:
            ready.append(163)
        elif zn > zp:
            ready.append(189)


def edges_41(c, z, cp, zp, ready):
    if c[49] == cp:
        zn = z[49]
        if zp > zn:
            ready.append(164)
        elif zn > zp:
            ready.append(198)
    if c[42] == cp:
        zn = z[42]
        if zp > zn:
            ready.append(165)
        elif zn > zp:
            ready.append(171)
    if c[33] == cp:
        zn = z[33]
        if zp > zn:
            ready.append(166)
        elif zn > zp:
            ready.append(132)
    if c[40] == cp:
        zn = z[40]
        if zp > zn:
            ready.append(167)
        elif zn > zp:
            ready.append(161)


def edges_42(c, z, cp, zp, ready):
    if c[50] == cp:
        zn = z[50]
        if zp > zn:
            ready.append(168)
        elif zn > zp:
            ready.append(202)
    if c[43] == cp:
        zn = z[43]
        if zp > zn:
            ready.append(169)
        elif zn > zp:
            ready.append(175)
    if c[34] == cp:
        zn = z[34]
        if zp > zn:
            ready.append(170)
        elif zn > zp:
            ready.append(136)
    if c[41] == cp:
        zn = z[41]
        if zp > zn:
            ready.append(171)
        elif zn > zp:
            ready.append(165)


def edges_43(c, z, cp, zp, ready):
    if c[51] == cp:
        zn = z[51]
        if zp > zn:
            ready.append(172)
        elif zn > zp:
            ready.append(206)
    if c[44] == cp:
        zn = z[44]
        if zp > zn:
            ready.append(173)
        elif zn > zp:
            ready.append(179)
    if c[35] == cp:
        zn = z[35]
        if zp > zn:
            ready.append(174)
        elif zn > zp:
            ready.append(140)
    if c[42] == cp:
        zn = z[42]
        if zp > zn:
            ready.append(175)
        elif zn > zp:
            ready.append(169)


def edges_44(c, z, cp, zp, ready):
    if c[52] == cp:
        zn = z[52]
        if zp > zn:
            ready.append(176)
        elif zn > zp:
            ready.append(210)
    if c[45] == cp:
        zn = z[45]
        if zp > zn:
            ready.append(177)
        elif zn > zp:
            ready.append(183)
    if c[36] == cp:
        zn = z[36]
        if zp > zn:
            ready.append(178)
        elif zn > zp:
            ready.append(144)
    if c[43] == cp:
        zn = z[43]
        if zp > zn:
            ready.append(179)
        elif zn > zp:
            ready.append(173)


def edges_45(c, z, cp, zp, ready):
    if c[53] == cp:
        zn = z[53]
        if zp > zn:
            ready.append(180)
        elif zn > zp:
            ready.append(214)
    if c[46] == cp:
        zn = z[46]
        if zp > zn:
            ready.append(181)
        elif zn > zp:
            ready.append(187)
    if c[37] == cp:
        zn = z[37]
        if zp > zn:
            ready.append(182)
        elif zn > zp:
            ready.append(148)
    if c[44] == cp:
        zn = z[44]
        if zp > zn:
            ready.append(183)
        elif zn > zp:
            ready.append(177)


def edges_46(c, z, cp, zp, ready):
    if c[54] == cp:
        zn = z[54]
        if zp > zn:
            ready.append(184)
        elif zn > zp:
            ready.append(218)
    if c[47] == cp:
        zn = z[47]
        if zp > zn:
            ready.append(185)
        elif zn > zp:
            ready.append(191)
    if c[38] == cp:
        zn = z[38]
        if zp > zn:
            ready.append(186)
        elif zn > zp:
            ready.append(152)
    if c[45] == cp:
        zn = z[45]
        if zp > zn:
            ready.append(187)
        elif zn > zp:
            ready.append(181)


def edges_47(c, z, cp, zp, ready):
    if c[55] == cp:
        zn = z[55]
        if zp > zn:
            ready.append(188)
        elif zn > zp:
            ready.append(222)
    if c[40] == cp:
        zn = z[40]
        if zp > zn:
            ready.append(189)
        elif zn > zp:
            ready.append(163)
    if c[39] == cp:
        zn = z[39]
        if zp > zn:
            ready.append(190)
        elif zn > zp:
            ready.append(156)
    if c[46] == cp:
        zn = z[46]
        if zp > zn:
            ready.append(191)
        elif zn > zp:
            ready.append(185)


def edges_48(c, z, cp, zp, ready):
    if c[56] == cp:
        zn = z[56]
        if zp > zn:
            ready.append(192)
        elif zn > zp:
            ready.append(226)
    if c[49] == cp:
        zn = z[49]
        if zp > zn:
            ready.append(193)
        elif zn > zp:
            ready.append(199)
    if c[40] == cp:
        zn = z[40]
        if zp > zn:
            ready.append(194)
        elif zn > zp:
            ready.append(160)
    if c[55] == cp:
        zn = z[55]
        if zp > zn:
            ready.append(195)
        elif zn > zp:
            ready.append(221)


def edges_49(c, z, cp, zp, ready):
    if c[57] == cp:
        zn = z[57]
        if zp > zn:
            ready.append(196)
        elif zn > zp:
            ready.append(230)
    if c[50] == cp:
        zn = z[50]
        if zp > zn:
            ready.append(197)
        elif zn > zp:
            ready.append(203)
    if c[41] == cp:
        zn = z[41]
        if zp > zn:
            ready.append(198)
        elif zn > zp:
            ready.append(164)
    if c[48] == cp:
        zn = z[48]
        if zp > zn:
            ready.append(199)
        elif zn > zp:
            ready.append(193)


def edges_50(c, z, cp, zp, ready):
    if c[58] == cp:
        zn = z[58]
        if zp > zn:
            ready.append(200)
        elif zn > zp:
            ready.append(234)
    if c[51] == cp:
        zn = z[51]
        if zp > zn:
            ready.append(201)
        elif zn > zp:
            ready.append(207)
    if c[42] == cp:
        zn = z[42]
        if zp > zn:
            ready.append(202)
        elif zn > zp:
            ready.append(168)
    if c[49] == cp:
        zn = z[49]
        if zp > zn:
            ready.append(203)
        elif zn > zp:
            ready.append(197)


def edges_51(c, z, cp, zp, ready):
    if c[59] == cp:
        zn = z[59]
        if zp > zn:
            ready.append(204)
        elif zn > zp:
            ready.append(238)
    if c[52] == cp:
        zn = z[52]
        if zp > zn:
            ready.append(205)
        elif zn > zp:
            ready.append(211)
    if c[43] == cp:
        zn = z[43]
        if zp > zn:
            ready.append(206)
        elif zn > zp:
            ready.append(172)
    if c[50] == cp:
        zn = z[50]
        if zp > zn:
            ready.append(207)
        elif zn > zp:
            ready.append(201)


def edges_52(c, z, cp, zp, ready):
    if c[60] == cp:
        zn = z[60]
        if zp > zn:
            ready.append(208)
        elif zn > zp:
            ready.append(242)
    if c[53] == cp:
        zn = z[53]
        if zp > zn:
            ready.append(209)
        elif zn > zp:
            ready.append(215)
    if c[44] == cp:
        zn = z[44]
        if zp > zn:
            ready.append(210)
        elif zn > zp:
            ready.append(176)
    if c[51] == cp:
        zn = z[51]
        if zp > zn:
            ready.append(211)
        elif zn > zp:
            ready.append(205)


def edges_53(c, z, cp, zp, ready):
    if c[61] == cp:
        zn = z[61]
        if zp > zn:
            ready.append(212)
        elif zn > zp:
            ready.append(246)
    if c[54] == cp:
        zn = z[54]
        if zp > zn:
            ready.append(213)
        elif zn > zp:
            ready.append(219)
    if c[45] == cp:
        zn = z[45]
        if zp > zn:
            ready.append(214)
        elif zn > zp:
            ready.append(180)
    if c[52] == cp:
        zn = z[52]
        if zp > zn:
            ready.append(215)
        elif zn > zp:
            ready.append(209)


def edges_54(c, z, cp, zp, ready):
    if c[62] == cp:
        zn = z[62]
        if zp > zn:
            ready.append(216)
        elif zn > zp:
            ready.append(250)
    if c[55] == cp:
        zn = z[55]
        if zp > zn:
            ready.append(217)
        elif zn > zp:
            ready.append(223)
    if c[46] == cp:
        zn = z[46]
        if zp > zn:
            ready.append(218)
        elif zn > zp:
            ready.append(184)
    if c[53] == cp:
        zn = z[53]
        if zp > zn:
            ready.append(219)
        elif zn > zp:
            ready.append(213)


def edges_55(c, z, cp, zp, ready):
    if c[63] == cp:
        zn = z[63]
        if zp > zn:
            ready.append(220)
        elif zn > zp:
            ready.append(254)
    if c[48] == cp:
        zn = z[48]
        if zp > zn:
            ready.append(221)
        elif zn > zp:
            ready.append(195)
    if c[47] == cp:
        zn = z[47]
        if zp > zn:
            ready.append(222)
        elif zn > zp:
            ready.append(188)
    if c[54] == cp:
        zn = z[54]
        if zp > zn:
            ready.append(223)
        elif zn > zp:
            ready.append(217)


def edges_56(c, z, cp, zp, ready):
    if c[0] == cp:
        zn = z[0]
        if zp > zn:
            ready.append(224)
        elif zn > zp:
            ready.append(2)
    if c[57] == cp:
        zn = z[57]
        if zp > zn:
            ready.append(225)
        elif zn > zp:
            ready.append(231)
    if c[48] == cp:
        zn = z[48]
        if zp > zn:
            ready.append(226)
        elif zn > zp:
            ready.append(192)
    if c[63] == cp:
        zn = z[63]
        if zp > zn:
            ready.append(227)
        elif zn > zp:
            ready.append(253)


def edges_57(c, z, cp, zp, ready):
    if c[1] == cp:
        zn = z[1]
        if zp > zn:
            ready.append(228)
        elif zn > zp:
            ready.append(6)
    if c[58] == cp:
        zn = z[58]
        if zp > zn:
            ready.append(229)
        elif zn > zp:
            ready.append(235)
    if c[49] == cp:
        zn = z[49]
        if zp > zn:
            ready.append(230)
        elif zn > zp:
            ready.append(196)
    if c[56] == cp:
        zn = z[56]
        if zp > zn:
            ready.append(231)
        elif zn > zp:
            ready.append(225)


def edges_58(c, z, cp, zp, ready):
    if c[2] == cp:
        zn = z[2]
        if zp > zn:
            ready.append(232)
        elif zn > zp:
            ready.append(10)
    if c[59] == cp:
        zn = z[59]
        if zp > zn:
            ready.append(233)
        elif zn > zp:
            ready.append(239)
    if c[50] == cp:
        zn = z[50]
        if zp > zn:
            ready.append(234)
        elif zn > zp:
            ready.append(200)
    if c[57] == cp:
        zn = z[57]
        if zp > zn:
            ready.append(235)
        elif zn > zp:
            ready.append(229)


def edges_59(c, z, cp, zp, ready):
    if c[3] == cp:
        zn = z[3]
        if zp > zn:
            ready.append(236)
        elif zn > zp:
            ready.append(14)
    if c[60] == cp:
        zn = z[60]
        if zp > zn:
            ready.append(237)
        elif zn > zp:
            ready.append(243)
    if c[51] == cp:
        zn = z[51]
        if zp > zn:
            ready.append(238)
        elif zn > zp:
            ready.append(204)
    if c[58] == cp:
        zn = z[58]
        if zp > zn:
            ready.append(239)
        elif zn > zp:
            ready.append(233)


def edges_60(c, z, cp, zp, ready):
    if c[4] == cp:
        zn = z[4]
        if zp > zn:
            ready.append(240)
        elif zn > zp:
            ready.append(18)
    if c[61] == cp:
        zn = z[61]
        if zp > zn:
            ready.append(241)
        elif zn > zp:
            ready.append(247)
    if c[52] == cp:
        zn = z[52]
        if zp > zn:
            ready.append(242)
        elif zn > zp:
            ready.append(208)
    if c[59] == cp:
        zn = z[59]
        if zp > zn:
            ready.append(243)
        elif zn > zp:
            ready.append(237)


def edges_61(c, z, cp, zp, ready):
    if c[5] == cp:
        zn = z[5]
        if zp > zn:
            ready.append(244)
        elif zn > zp:
            ready.append(22)
    if c[62] == cp:
        zn = z[62]
        if zp > zn:
            ready.append(245)
        elif zn > zp:
            ready.append(251)
    if c[53] == cp:
        zn = z[53]
        if zp > zn:
            ready.append(246)
        elif zn > zp:
            ready.append(212)
    if c[60] == cp:
        zn = z[60]
        if zp > zn:
            ready.append(247)
        elif zn > zp:
            ready.append(241)


def edges_62(c, z, cp, zp, ready):
    if c[6] == cp:
        zn = z[6]
        if zp > zn:
            ready.append(248)
        elif zn > zp:
            ready.append(26)
    if c[63] == cp:
        zn = z[63]
        if zp > zn:
            ready.append(249)
        elif zn > zp:
            ready.append(255)
    if c[54] == cp:
        zn = z[54]
        if zp > zn:
            ready.append(250)
        elif zn > zp:
            ready.append(216)
    if c[61] == cp:
        zn = z[61]
        if zp > zn:
            ready.append(251)
        elif zn > zp:
            ready.append(245)


def edges_63(c, z, cp, zp, ready):
    if c[7] == cp:
        zn = z[7]
        if zp > zn:
            ready.append(252)
        elif zn > zp:
            ready.append(30)
    if c[56] == cp:
        zn = z[56]
        if zp > zn:
            ready.append(253)
        elif zn > zp:
            ready.append(227)
    if c[55] == cp:
        zn = z[55]
        if zp > zn:
            ready.append(254)
        elif zn > zp:
            ready.append(220)
    if c[62] == cp:
        zn = z[62]
        if zp > zn:
            ready.append(255)
        elif zn > zp:
            ready.append(249)


ADD_EDGES = [edges_0, edges_1, edges_2, edges_3, edges_4, edges_5, edges_6, edges_7, edges_8, edges_9, edges_10, edges_11, edges_12, edges_13, edges_14, edges_15, edges_16, edges_17, edges_18, edges_19, edges_20, edges_21, edges_22, edges_23, edges_24, edges_25, edges_26, edges_27, edges_28, edges_29, edges_30, edges_31, edges_32, edges_33, edges_34, edges_35, edges_36, edges_37, edges_38, edges_39, edges_40, edges_41, edges_42, edges_43, edges_44, edges_45, edges_46, edges_47, edges_48, edges_49, edges_50, edges_51, edges_52, edges_53, edges_54, edges_55, edges_56, edges_57, edges_58, edges_59, edges_60, edges_61, edges_62, edges_63]


def stack_0(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[8]
    if zn < best_z:
        best_z = zn
        best_edge = 0
    zn = z[1]
    if zn < best_z:
        best_z = zn
        best_edge = 1
    zn = z[56]
    if zn < best_z:
        best_z = zn
        best_edge = 2
    zn = z[7]
    if zn < best_z:
        best_z = zn
        best_edge = 3
    return best_edge


def stack_1(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[9]
    if zn < best_z:
        best_z = zn
        best_edge = 4
    zn = z[2]
    if zn < best_z:
        best_z = zn
        best_edge = 5
    zn = z[57]
    if zn < best_z:
        best_z = zn
        best_edge = 6
    zn = z[0]
    if zn < best_z:
        best_z = zn
        best_edge = 7
    return best_edge


def stack_2(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[10]
    if zn < best_z:
        best_z = zn
        best_edge = 8
    zn = z[3]
    if zn < best_z:
        best_z = zn
        best_edge = 9
    zn = z[58]
    if zn < best_z:
        best_z = zn
        best_edge = 10
    zn = z[1]
    if zn < best_z:
        best_z = zn
        best_edge = 11
    return best_edge


def stack_3(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[11]
    if zn < best_z:
        best_z = zn
        best_edge = 12
    zn = z[4]
    if zn < best_z:
        best_z = zn
        best_edge = 13
    zn = z[59]
    if zn < best_z:
        best_z = zn
        best_edge = 14
    zn = z[2]
    if zn < best_z:
        best_z = zn
        best_edge = 15
    return best_edge


def stack_4(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[12]
    if zn < best_z:
        best_z = zn
        best_edge = 16
    zn = z[5]
    if zn < best_z:
        best_z = zn
        best_edge = 17
    zn = z[60]
    if zn < best_z:
        best_z = zn
        best_edge = 18
    zn = z[3]
    if zn < best_z:
        best_z = zn
        best_edge = 19
    return best_edge


def stack_5(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[13]
    if zn < best_z:
        best_z = zn
        best_edge = 20
    zn = z[6]
    if zn < best_z:
        best_z = zn
        best_edge = 21
    zn = z[61]
    if zn < best_z:
        best_z = zn
        best_edge = 22
    zn = z[4]
    if zn < best_z:
        best_z = zn
        best_edge = 23
    return best_edge


def stack_6(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[14]
    if zn < best_z:
        best_z = zn
        best_edge = 24
    zn = z[7]
    if zn < best_z:
        best_z = zn
        best_edge = 25
    zn = z[62]
    if zn < best_z:
        best_z = zn
        best_edge = 26
    zn = z[5]
    if zn < best_z:
        best_z = zn
        best_edge = 27
    return best_edge


def stack_7(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[15]
    if zn < best_z:
        best_z = zn
        best_edge = 28
    zn = z[0]
    if zn < best_z:
        best_z = zn
        best_edge = 29
    zn = z[63]
    if zn < best_z:
        best_z = zn
        best_edge = 30
    zn = z[6]
    if zn < best_z:
        best_z = zn
        best_edge = 31
    return best_edge


def stack_8(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[16]
    if zn < best_z:
        best_z = zn
        best_edge = 32
    zn = z[9]
    if zn < best_z:
        best_z = zn
        best_edge = 33
    zn = z[0]
    if zn < best_z:
        best_z = zn
        best_edge = 34
    zn = z[15]
    if zn < best_z:
        best_z = zn
        best_edge = 35
    return best_edge


def stack_9(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[17]
    if zn < best_z:
        best_z = zn
        best_edge = 36
    zn = z[10]
    if zn < best_z:
        best_z = zn
        best_edge = 37
    zn = z[1]
    if zn < best_z:
        best_z = zn
        best_edge = 38
    zn = z[8]
    if zn < best_z:
        best_z = zn
        best_edge = 39
    return best_edge


def stack_10(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[18]
    if zn < best_z:
        best_z = zn
        best_edge = 40
    zn = z[11]
    if zn < best_z:
        best_z = zn
        best_edge = 41
    zn = z[2]
    if zn < best_z:
        best_z = zn
        best_edge = 42
    zn = z[9]
    if zn < best_z:
        best_z = zn
        best_edge = 43
    return best_edge


def stack_11(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[19]
    if zn < best_z:
        best_z = zn
        best_edge = 44
    zn = z[12]
    if zn < best_z:
        best_z = zn
        best_edge = 45
    zn = z[3]
    if zn < best_z:
        best_z = zn
        best_edge = 46
    zn = z[10]
    if zn < best_z:
        best_z = zn
        best_edge = 47
    return best_edge


def stack_12(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[20]
    if zn < best_z:
        best_z = zn
        best_edge = 48
    zn = z[13]
    if zn < best_z:
        best_z = zn
        best_edge = 49
    zn = z[4]
    if zn < best_z:
        best_z = zn
        best_edge = 50
    zn = z[11]
    if zn < best_z:
        best_z = zn
        best_edge = 51
    return best_edge


def stack_13(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[21]
    if zn < best_z:
        best_z = zn
        best_edge = 52
    zn = z[14]
    if zn < best_z:
        best_z = zn
        best_edge = 53
    zn = z[5]
    if zn < best_z:
        best_z = zn
        best_edge = 54
    zn = z[12]
    if zn < best_z:
        best_z = zn
        best_edge = 55
    return best_edge


def stack_14(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[22]
    if zn < best_z:
        best_z = zn
        best_edge = 56
    zn = z[15]
    if zn < best_z:
        best_z = zn
        best_edge = 57
    zn = z[6]
    if zn < best_z:
        best_z = zn
        best_edge = 58
    zn = z[13]
    if zn < best_z:
        best_z = zn
        best_edge = 59
    return best_edge


def stack_15(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[23]
    if zn < best_z:
        best_z = zn
        best_edge = 60
    zn = z[8]
    if zn < best_z:
        best_z = zn
        best_edge = 61
    zn = z[7]
    if zn < best_z:
        best_z = zn
        best_edge = 62
    zn = z[14]
    if zn < best_z:
        best_z = zn
        best_edge = 63
    return best_edge


def stack_16(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[24]
    if zn < best_z:
        best_z = zn
        best_edge = 64
    zn = z[17]
    if zn < best_z:
        best_z = zn
        best_edge = 65
    zn = z[8]
    if zn < best_z:
        best_z = zn
        best_edge = 66
    zn = z[23]
    if zn < best_z:
        best_z = zn
        best_edge = 67
    return best_edge


def stack_17(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[25]
    if zn < best_z:
        best_z = zn
        best_edge = 68
    zn = z[18]
    if zn < best_z:
        best_z = zn
        best_edge = 69
    zn = z[9]
    if zn < best_z:
        best_z = zn
        best_edge = 70
    zn = z[16]
    if zn < best_z:
        best_z = zn
        best_edge = 71
    return best_edge


def stack_18(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[26]
    if zn < best_z:
        best_z = zn
        best_edge = 72
    zn = z[19]
    if zn < best_z:
        best_z = zn
        best_edge = 73
    zn = z[10]
    if zn < best_z:
        best_z = zn
        best_edge = 74
    zn = z[17]
    if zn < best_z:
        best_z = zn
        best_edge = 75
    return best_edge


def stack_19(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[27]
    if zn < best_z:
        best_z = zn
        best_edge = 76
    zn = z[20]
    if zn < best_z:
        best_z = zn
        best_edge = 77
    zn = z[11]
    if zn < best_z:
        best_z = zn
        best_edge = 78
    zn = z[18]
    if zn < best_z:
        best_z = zn
        best_edge = 79
    return best_edge


def stack_20(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[28]
    if zn < best_z:
        best_z = zn
        best_edge = 80
    zn = z[21]
    if zn < best_z:
        best_z = zn
        best_edge = 81
    zn = z[12]
    if zn < best_z:
        best_z = zn
        best_edge = 82
    zn = z[19]
    if zn < best_z:
        best_z = zn
        best_edge = 83
    return best_edge


def stack_21(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[29]
    if zn < best_z:
        best_z = zn
        best_edge = 84
    zn = z[22]
    if zn < best_z:
        best_z = zn
        best_edge = 85
    zn = z[13]
    if zn < best_z:
        best_z = zn
        best_edge = 86
    zn = z[20]
    if zn < best_z:
        best_z = zn
        best_edge = 87
    return best_edge


def stack_22(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[30]
    if zn < best_z:
        best_z = zn
        best_edge = 88
    zn = z[23]
    if zn < best_z:
        best_z = zn
        best_edge = 89
    zn = z[14]
    if zn < best_z:
        best_z = zn
        best_edge = 90
    zn = z[21]
    if zn < best_z:
        best_z = zn
        best_edge = 91
    return best_edge


def stack_23(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[31]
    if zn < best_z:
        best_z = zn
        best_edge = 92
    zn = z[16]
    if zn < best_z:
        best_z = zn
        best_edge = 93
    zn = z[15]
    if zn < best_z:
        best_z = zn
        best_edge = 94
    zn = z[22]
    if zn < best_z:
        best_z = zn
        best_edge = 95
    return best_edge


def stack_24(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[32]
    if zn < best_z:
        best_z = zn
        best_edge = 96
    zn = z[25]
    if zn < best_z:
        best_z = zn
        best_edge = 97
    zn = z[16]
    if zn < best_z:
        best_z = zn
        best_edge = 98
    zn = z[31]
    if zn < best_z:
        best_z = zn
        best_edge = 99
    return best_edge


def stack_25(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[33]
    if zn < best_z:
        best_z = zn
        best_edge = 100
    zn = z[26]
    if zn < best_z:
        best_z = zn
        best_edge = 101
    zn = z[17]
    if zn < best_z:
        best_z = zn
        best_edge = 102
    zn = z[24]
    if zn < best_z:
        best_z = zn
        best_edge = 103
    return best_edge


def stack_26(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[34]
    if zn < best_z:
        best_z = zn
        best_edge = 104
    zn = z[27]
    if zn < best_z:
        best_z = zn
        best_edge = 105
    zn = z[18]
    if zn < best_z:
        best_z = zn
        best_edge = 106
    zn = z[25]
    if zn < best_z:
        best_z = zn
        best_edge = 107
    return best_edge


def stack_27(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[35]
    if zn < best_z:
        best_z = zn
        best_edge = 108
    zn = z[28]
    if zn < best_z:
        best_z = zn
        best_edge = 109
    zn = z[19]
    if zn < best_z:
        best_z = zn
        best_edge = 110
    zn = z[26]
    if zn < best_z:
        best_z = zn
        best_edge = 111
    return best_edge


def stack_28(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[36]
    if zn < best_z:
        best_z = zn
        best_edge = 112
    zn = z[29]
    if zn < best_z:
        best_z = zn
        best_edge = 113
    zn = z[20]
    if zn < best_z:
        best_z = zn
        best_edge = 114
    zn = z[27]
    if zn < best_z:
        best_z = zn
        best_edge = 115
    return best_edge


def stack_29(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[37]
    if zn < best_z:
        best_z = zn
        best_edge = 116
    zn = z[30]
    if zn < best_z:
        best_z = zn
        best_edge = 117
    zn = z[21]
    if zn < best_z:
        best_z = zn
        best_edge = 118
    zn = z[28]
    if zn < best_z:
        best_z = zn
        best_edge = 119
    return best_edge


def stack_30(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[38]
    if zn < best_z:
        best_z = zn
        best_edge = 120
    zn = z[31]
    if zn < best_z:
        best_z = zn
        best_edge = 121
    zn = z[22]
    if zn < best_z:
        best_z = zn
        best_edge = 122
    zn = z[29]
    if zn < best_z:
        best_z = zn
        best_edge = 123
    return best_edge


def stack_31(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[39]
    if zn < best_z:
        best_z = zn
        best_edge = 124
    zn = z[24]
    if zn < best_z:
        best_z = zn
        best_edge = 125
    zn = z[23]
    if zn < best_z:
        best_z = zn
        best_edge = 126
    zn = z[30]
    if zn < best_z:
        best_z = zn
        best_edge = 127
    return best_edge


def stack_32(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[40]
    if zn < best_z:
        best_z = zn
        best_edge = 128
    zn = z[33]
    if zn < best_z:
        best_z = zn
        best_edge = 129
    zn = z[24]
    if zn < best_z:
        best_z = zn
        best_edge = 130
    zn = z[39]
    if zn < best_z:
        best_z = zn
        best_edge = 131
    return best_edge


def stack_33(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[41]
    if zn < best_z:
        best_z = zn
        best_edge = 132
    zn = z[34]
    if zn < best_z:
        best_z = zn
        best_edge = 133
    zn = z[25]
    if zn < best_z:
        best_z = zn
        best_edge = 134
    zn = z[32]
    if zn < best_z:
        best_z = zn
        best_edge = 135
    return best_edge


def stack_34(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[42]
    if zn < best_z:
        best_z = zn
        best_edge = 136
    zn = z[35]
    if zn < best_z:
        best_z = zn
        best_edge = 137
    zn = z[26]
    if zn < best_z:
        best_z = zn
        best_edge = 138
    zn = z[33]
    if zn < best_z:
        best_z = zn
        best_edge = 139
    return best_edge


def stack_35(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[43]
    if zn < best_z:
        best_z = zn
        best_edge = 140
    zn = z[36]
    if zn < best_z:
        best_z = zn
        best_edge = 141
    zn = z[27]
    if zn < best_z:
        best_z = zn
        best_edge = 142
    zn = z[34]
    if zn < best_z:
        best_z = zn
        best_edge = 143
    return best_edge


def stack_36(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[44]
    if zn < best_z:
        best_z = zn
        best_edge = 144
    zn = z[37]
    if zn < best_z:
        best_z = zn
        best_edge = 145
    zn = z[28]
    if zn < best_z:
        best_z = zn
        best_edge = 146
    zn = z[35]
    if zn < best_z:
        best_z = zn
        best_edge = 147
    return best_edge


def stack_37(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[45]
    if zn < best_z:
        best_z = zn
        best_edge = 148
    zn = z[38]
    if zn < best_z:
        best_z = zn
        best_edge = 149
    zn = z[29]
    if zn < best_z:
        best_z = zn
        best_edge = 150
    zn = z[36]
    if zn < best_z:
        best_z = zn
        best_edge = 151
    return best_edge


def stack_38(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[46]
    if zn < best_z:
        best_z = zn
        best_edge = 152
    zn = z[39]
    if zn < best_z:
        best_z = zn
        best_edge = 153
    zn = z[30]
    if zn < best_z:
        best_z = zn
        best_edge = 154
    zn = z[37]
    if zn < best_z:
        best_z = zn
        best_edge = 155
    return best_edge


def stack_39(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[47]
    if zn < best_z:
        best_z = zn
        best_edge = 156
    zn = z[32]
    if zn < best_z:
        best_z = zn
        best_edge = 157
    zn = z[31]
    if zn < best_z:
        best_z = zn
        best_edge = 158
    zn = z[38]
    if zn < best_z:
        best_z = zn
        best_edge = 159
    return best_edge


def stack_40(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[48]
    if zn < best_z:
        best_z = zn
        best_edge = 160
    zn = z[41]
    if zn < best_z:
        best_z = zn
        best_edge = 161
    zn = z[32]
    if zn < best_z:
        best_z = zn
        best_edge = 162
    zn = z[47]
    if zn < best_z:
        best_z = zn
        best_edge = 163
    return best_edge


def stack_41(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[49]
    if zn < best_z:
        best_z = zn
        best_edge = 164
    zn = z[42]
    if zn < best_z:
        best_z = zn
        best_edge = 165
    zn = z[33]
    if zn < best_z:
        best_z = zn
        best_edge = 166
    zn = z[40]
    if zn < best_z:
        best_z = zn
        best_edge = 167
    return best_edge


def stack_42(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[50]
    if zn < best_z:
        best_z = zn
        best_edge = 168
    zn = z[43]
    if zn < best_z:
        best_z = zn
        best_edge = 169
    zn = z[34]
    if zn < best_z:
        best_z = zn
        best_edge = 170
    zn = z[41]
    if zn < best_z:
        best_z = zn
        best_edge = 171
    return best_edge


def stack_43(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[51]
    if zn < best_z:
        best_z = zn
        best_edge = 172
    zn = z[44]
    if zn < best_z:
        best_z = zn
        best_edge = 173
    zn = z[35]
    if zn < best_z:
        best_z = zn
        best_edge = 174
    zn = z[42]
    if zn < best_z:
        best_z = zn
        best_edge = 175
    return best_edge


def stack_44(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[52]
    if zn < best_z:
        best_z = zn
        best_edge = 176
    zn = z[45]
    if zn < best_z:
        best_z = zn
        best_edge = 177
    zn = z[36]
    if zn < best_z:
        best_z = zn
        best_edge = 178
    zn = z[43]
    if zn < best_z:
        best_z = zn
        best_edge = 179
    return best_edge


def stack_45(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[53]
    if zn < best_z:
        best_z = zn
        best_edge = 180
    zn = z[46]
    if zn < best_z:
        best_z = zn
        best_edge = 181
    zn = z[37]
    if zn < best_z:
        best_z = zn
        best_edge = 182
    zn = z[44]
    if zn < best_z:
        best_z = zn
        best_edge = 183
    return best_edge


def stack_46(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[54]
    if zn < best_z:
        best_z = zn
        best_edge = 184
    zn = z[47]
    if zn < best_z:
        best_z = zn
        best_edge = 185
    zn = z[38]
    if zn < best_z:
        best_z = zn
        best_edge = 186
    zn = z[45]
    if zn < best_z:
        best_z = zn
        best_edge = 187
    return best_edge


def stack_47(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[55]
    if zn < best_z:
        best_z = zn
        best_edge = 188
    zn = z[40]
    if zn < best_z:
        best_z = zn
        best_edge = 189
    zn = z[39]
    if zn < best_z:
        best_z = zn
        best_edge = 190
    zn = z[46]
    if zn < best_z:
        best_z = zn
        best_edge = 191
    return best_edge


def stack_48(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[56]
    if zn < best_z:
        best_z = zn
        best_edge = 192
    zn = z[49]
    if zn < best_z:
        best_z = zn
        best_edge = 193
    zn = z[40]
    if zn < best_z:
        best_z = zn
        best_edge = 194
    zn = z[55]
    if zn < best_z:
        best_z = zn
        best_edge = 195
    return best_edge


def stack_49(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[57]
    if zn < best_z:
        best_z = zn
        best_edge = 196
    zn = z[50]
    if zn < best_z:
        best_z = zn
        best_edge = 197
    zn = z[41]
    if zn < best_z:
        best_z = zn
        best_edge = 198
    zn = z[48]
    if zn < best_z:
        best_z = zn
        best_edge = 199
    return best_edge


def stack_50(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[58]
    if zn < best_z:
        best_z = zn
        best_edge = 200
    zn = z[51]
    if zn < best_z:
        best_z = zn
        best_edge = 201
    zn = z[42]
    if zn < best_z:
        best_z = zn
        best_edge = 202
    zn = z[49]
    if zn < best_z:
        best_z = zn
        best_edge = 203
    return best_edge


def stack_51(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[59]
    if zn < best_z:
        best_z = zn
        best_edge = 204
    zn = z[52]
    if zn < best_z:
        best_z = zn
        best_edge = 205
    zn = z[43]
    if zn < best_z:
        best_z = zn
        best_edge = 206
    zn = z[50]
    if zn < best_z:
        best_z = zn
        best_edge = 207
    return best_edge


def stack_52(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[60]
    if zn < best_z:
        best_z = zn
        best_edge = 208
    zn = z[53]
    if zn < best_z:
        best_z = zn
        best_edge = 209
    zn = z[44]
    if zn < best_z:
        best_z = zn
        best_edge = 210
    zn = z[51]
    if zn < best_z:
        best_z = zn
        best_edge = 211
    return best_edge


def stack_53(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[61]
    if zn < best_z:
        best_z = zn
        best_edge = 212
    zn = z[54]
    if zn < best_z:
        best_z = zn
        best_edge = 213
    zn = z[45]
    if zn < best_z:
        best_z = zn
        best_edge = 214
    zn = z[52]
    if zn < best_z:
        best_z = zn
        best_edge = 215
    return best_edge


def stack_54(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[62]
    if zn < best_z:
        best_z = zn
        best_edge = 216
    zn = z[55]
    if zn < best_z:
        best_z = zn
        best_edge = 217
    zn = z[46]
    if zn < best_z:
        best_z = zn
        best_edge = 218
    zn = z[53]
    if zn < best_z:
        best_z = zn
        best_edge = 219
    return best_edge


def stack_55(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[63]
    if zn < best_z:
        best_z = zn
        best_edge = 220
    zn = z[48]
    if zn < best_z:
        best_z = zn
        best_edge = 221
    zn = z[47]
    if zn < best_z:
        best_z = zn
        best_edge = 222
    zn = z[54]
    if zn < best_z:
        best_z = zn
        best_edge = 223
    return best_edge


def stack_56(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[0]
    if zn < best_z:
        best_z = zn
        best_edge = 224
    zn = z[57]
    if zn < best_z:
        best_z = zn
        best_edge = 225
    zn = z[48]
    if zn < best_z:
        best_z = zn
        best_edge = 226
    zn = z[63]
    if zn < best_z:
        best_z = zn
        best_edge = 227
    return best_edge


def stack_57(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[1]
    if zn < best_z:
        best_z = zn
        best_edge = 228
    zn = z[58]
    if zn < best_z:
        best_z = zn
        best_edge = 229
    zn = z[49]
    if zn < best_z:
        best_z = zn
        best_edge = 230
    zn = z[56]
    if zn < best_z:
        best_z = zn
        best_edge = 231
    return best_edge


def stack_58(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[2]
    if zn < best_z:
        best_z = zn
        best_edge = 232
    zn = z[59]
    if zn < best_z:
        best_z = zn
        best_edge = 233
    zn = z[50]
    if zn < best_z:
        best_z = zn
        best_edge = 234
    zn = z[57]
    if zn < best_z:
        best_z = zn
        best_edge = 235
    return best_edge


def stack_59(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[3]
    if zn < best_z:
        best_z = zn
        best_edge = 236
    zn = z[60]
    if zn < best_z:
        best_z = zn
        best_edge = 237
    zn = z[51]
    if zn < best_z:
        best_z = zn
        best_edge = 238
    zn = z[58]
    if zn < best_z:
        best_z = zn
        best_edge = 239
    return best_edge


def stack_60(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[4]
    if zn < best_z:
        best_z = zn
        best_edge = 240
    zn = z[61]
    if zn < best_z:
        best_z = zn
        best_edge = 241
    zn = z[52]
    if zn < best_z:
        best_z = zn
        best_edge = 242
    zn = z[59]
    if zn < best_z:
        best_z = zn
        best_edge = 243
    return best_edge


def stack_61(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[5]
    if zn < best_z:
        best_z = zn
        best_edge = 244
    zn = z[62]
    if zn < best_z:
        best_z = zn
        best_edge = 245
    zn = z[53]
    if zn < best_z:
        best_z = zn
        best_edge = 246
    zn = z[60]
    if zn < best_z:
        best_z = zn
        best_edge = 247
    return best_edge


def stack_62(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[6]
    if zn < best_z:
        best_z = zn
        best_edge = 248
    zn = z[63]
    if zn < best_z:
        best_z = zn
        best_edge = 249
    zn = z[54]
    if zn < best_z:
        best_z = zn
        best_edge = 250
    zn = z[61]
    if zn < best_z:
        best_z = zn
        best_edge = 251
    return best_edge


def stack_63(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[7]
    if zn < best_z:
        best_z = zn
        best_edge = 252
    zn = z[56]
    if zn < best_z:
        best_z = zn
        best_edge = 253
    zn = z[55]
    if zn < best_z:
        best_z = zn
        best_edge = 254
    zn = z[62]
    if zn < best_z:
        best_z = zn
        best_edge = 255
    return best_edge


STACK = [stack_0, stack_1, stack_2, stack_3, stack_4, stack_5, stack_6, stack_7, stack_8, stack_9, stack_10, stack_11, stack_12, stack_13, stack_14, stack_15, stack_16, stack_17, stack_18, stack_19, stack_20, stack_21, stack_22, stack_23, stack_24, stack_25, stack_26, stack_27, stack_28, stack_29, stack_30, stack_31, stack_32, stack_33, stack_34, stack_35, stack_36, stack_37, stack_38, stack_39, stack_40, stack_41, stack_42, stack_43, stack_44, stack_45, stack_46, stack_47, stack_48, stack_49, stack_50, stack_51, stack_52, stack_53, stack_54, stack_55, stack_56, stack_57, stack_58, stack_59, stack_60, stack_61, stack_62, stack_63]


if __name__ == "__main__":
    lb_mushrooms_single()
