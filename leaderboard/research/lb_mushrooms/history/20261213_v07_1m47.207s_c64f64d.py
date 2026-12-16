from __builtins__ import *
# 完整轮时间：实机 1:47.207（2026-12-13，68 轮，请求 633）。原版随机模拟 1:46.739（24 轮）。
# 生成自：leaderboard/research/lb_mushrooms/mushroom_multi_gen.py + leaderboard/research/lb_mushrooms/lb_mushrooms.py
# 生成配置：leaderboard/research/lb_mushrooms/lb_mushrooms.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

def lb_mushrooms():
    for batch in range(512):
        remaining = 240000 - num_items(Items.Mushroom)
        if remaining <= 0:
            return
        h_min = 5
        if remaining <= 16000:
            h_min = 3
        elif remaining <= 26000:
            h_min = 4
        clear()
        while get_ground_type() != Grounds.Mushroom:
            if not dig():
                return
        top = get_pos_z()
        h = 1
        dig()
        while h < 5 and get_ground_type() == Grounds.Mushroom:
            dig()
            h += 1
        if get_ground_type() == Grounds.Mushroom:
            h += 1
        if h < h_min:
            continue
        if h == 6:
            budget = 12.0
        elif h == 5:
            budget = 10.0
        elif h == 4:
            budget = 7.5
        else:
            budget = 6.0
        deadline = get_time() + budget
        tree_worker(0, 32, top, top - h, deadline, remaining <= 55000)


def tree_worker(lo, hi, top, bottom, deadline, check_goal):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(tree_worker, mid, hi, top, bottom, deadline, check_goal)
        if h != None:
            handles.append(h)
        hi = mid
    work_block(lo, top, bottom, deadline, check_goal)
    for h in handles:
        wait_for(h)


def resync_pair(u, v, d, bottom, z_arr, c_arr):
    zu = get_pos_z()
    z_arr[u] = zu
    if zu > bottom:
        mc = measure()
        if mc == None:
            c_arr[u] = -1
        else:
            c_arr[u] = mc
    else:
        c_arr[u] = -1
    zv = get_pos_z(d)
    z_arr[v] = zv
    if zv > bottom:
        mv = measure(d)
        if mv == None:
            c_arr[v] = -1
        else:
            c_arr[v] = mv
    else:
        c_arr[v] = -1


def bridge_probe(paths, c, z, cu, zu):
    fusion = None
    for m, md, connections in paths:
        zm = z[m]
        if zm >= zu:
            continue
        for w, wd, back in connections:
            if c[w] == cu:
                zw = z[w]
                if zw <= zm:
                    return (False, m, w, md, wd)
                if fusion == None and zw >= zm + 2:
                    fusion = (True, m, w, md, back)
    return fusion


def work_block(block, top, bottom, deadline, check_goal):
    MOVE_WORLD[block]()
    # 两个轴分别按环绕距离选择脊线入口。
    orientation = U_ORIENTATION[block]
    spine = U_CELLS[orientation]
    spine_dirs = U_DIRS[orientation]
    wing_dirs = U_SIDES[orientation]
    wing_offset = 1
    if wing_dirs[0] == West:
        wing_offset = -1

    z_arr = []
    c_arr = []
    for _ in range(32):
        z_arr.append(bottom)
        c_arr.append(-1)
    # 哨兵槽 32：颜色 -2 永不匹配，高度 9999 永不更低，消除热循环越界分支。
    z_arr.append(9999)
    c_arr.append(-2)

    rem_blocks = 0
    for idx in range(16):
        if idx > 0:
            move(spine_dirs[idx - 1])
        sc = spine[idx]
        zc = get_pos_z()
        if zc > top:
            while get_pos_z() > top:
                dig()
            dig()
            zc = get_pos_z()
        elif zc == top:
            dig()
            zc = get_pos_z()
        if idx < 8:
            side_nb = sc + wing_offset
            side_d = wing_dirs[0]
        else:
            side_nb = sc - wing_offset
            side_d = wing_dirs[1]
        zn = get_pos_z(side_d)
        if zn > top:
            dig()
            zc = get_pos_z()
            zn = get_pos_z(side_d)
        z_arr[sc] = zc
        if zc > bottom:
            mc = measure()
            if mc != None:
                c_arr[sc] = mc
                rem_blocks += zc - bottom
        z_arr[side_nb] = zn
        if zn <= top and zn > bottom:
            mn = measure(side_d)
            if mn != None:
                c_arr[side_nb] = mn
                rem_blocks += zn - bottom

    cur = spine[15]
    min_stack_z = bottom + 2
    max_idle = 10
    n0, n1, n2, n3 = N0, N1, N2, N3
    direct, stack, add_edges = DIRECT, LOW, ADD_EDGES
    routes, dist = MOVE_ROUTE, DIST
    edge_src, edge_dst, edge_dir = EDGE_SRC, EDGE_DST, EDGE_DIR

    ready = []
    for a in range(32):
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
    # 每次配对消耗两块，按 14 块的换场阈值计算本场配额。
    field_quota = (rem_blocks - 14 + 1) // 2
    quota = field_quota
    # 只有临近终点的场次需要在工作循环中检查共享库存。
    until_check = 0
    if not check_goal:
        until_check = 9999
    while quota > 0 and get_time() < deadline:
        if until_check == 0:
            if num_items(Items.Mushroom) >= 240000:
                return
            until_check = 4
        until_check -= 1
        cu = c_arr[cur]
        zu = z_arr[cur]

        # 单格预编译探测按直推、反推的顺序返回就绪边。
        if cu >= 0:
            e = direct[cur](c_arr, z_arr, cu, zu)
            if e >= 0:
                v = edge_dst[e]
                d = edge_dir[e]
                if not push(d):
                    resync_pair(cur, v, d, bottom, z_arr, c_arr)
                    continue
                zu -= 1
                z_arr[cur] = zu
                zv = z_arr[v] - 1
                z_arr[v] = zv
                if zu > bottom:
                    nc = measure()
                    if nc == None:
                        nc = -1
                        z_arr[cur] = get_pos_z()
                else:
                    nc = -1
                c_arr[cur] = nc
                if zv > bottom:
                    nv = measure(d)
                    if nv == None:
                        nv = -1
                        z_arr[v] = get_pos_z(d)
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
                if not push(rbd):
                    resync_pair(cur, old, rbd, bottom, z_arr, c_arr)
                    continue
                zc = z_arr[cur] - 1
                z_arr[cur] = zc
                zu -= 1
                z_arr[old] = zu
                if zc > bottom:
                    nc = measure()
                    if nc == None:
                        nc = -1
                        z_arr[cur] = get_pos_z()
                else:
                    nc = -1
                c_arr[cur] = nc
                if zu > bottom:
                    nv = measure(rbd)
                    if nv == None:
                        nv = -1
                        z_arr[old] = get_pos_z(rbd)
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
            pattern = bridge_probe(BRIDGE_PATHS[cur], c_arr, z_arr, cu, zu)
        if pattern != None and not pattern[0]:
            _, bm, bw, md1, pd2 = pattern
            if not push(md1):
                resync_pair(cur, bm, md1, bottom, z_arr, c_arr)
                continue
            zu -= 1
            z_arr[cur] = zu
            if zu > bottom:
                nc = measure()
                if nc == None:
                    nc = -1
                    z_arr[cur] = get_pos_z()
            else:
                nc = -1
            c_arr[cur] = nc
            old = cur
            move(md1)
            cur = bm
            if not push(pd2):
                resync_pair(cur, bw, pd2, bottom, z_arr, c_arr)
                continue
            zw = z_arr[bw] - 1
            z_arr[bw] = zw
            if zw > bottom:
                nv = measure(pd2)
                if nv == None:
                    nv = -1
                    z_arr[bw] = get_pos_z(pd2)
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
            _, fm, fw, fmd1, fpd2 = pattern
            if not push(fmd1):
                resync_pair(cur, fm, fmd1, bottom, z_arr, c_arr)
                continue
            zu -= 1
            z_arr[cur] = zu
            if zu > bottom:
                nc = measure()
                if nc == None:
                    nc = -1
                    z_arr[cur] = get_pos_z()
            else:
                nc = -1
            c_arr[cur] = nc
            old = cur
            routes[cur][fw]()
            cur = fw
            if not push(fpd2):
                resync_pair(cur, fm, fpd2, bottom, z_arr, c_arr)
                continue
            zw = z_arr[fw] - 1
            z_arr[fw] = zw
            if zw > bottom:
                nv = measure()
                if nv == None:
                    nv = -1
                    z_arr[fw] = get_pos_z()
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
            if c_arr[a] < 0 or c_arr[a] != c_arr[b]:
                continue
            if z_arr[a] <= z_arr[b]:
                continue
            if idle < 3 and cu >= 0 and zu >= min_stack_z:
                da = dist[cur][a]
                if da >= 3:
                    sd_edge = stack[cur](z_arr, zu)
                    if sd_edge >= 0:
                        sv = edge_dst[sd_edge]
                        sd = edge_dir[sd_edge]
                        ready.append(e)
                        if not push(sd):
                            resync_pair(cur, sv, sd, bottom, z_arr, c_arr)
                            fa = -2
                            break
                        zu -= 1
                        z_arr[cur] = zu
                        zv = z_arr[sv] + 1
                        z_arr[sv] = zv
                        c_arr[sv] = cu
                        if zu > bottom:
                            nc = measure()
                            if nc == None:
                                nc = -1
                                z_arr[cur] = get_pos_z()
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
            if not push(fd):
                resync_pair(fa, fb, fd, bottom, z_arr, c_arr)
                continue
            za = z_arr[fa] - 1
            z_arr[fa] = za
            zb = z_arr[fb] - 1
            z_arr[fb] = zb
            if za > bottom:
                nc = measure()
                if nc == None:
                    nc = -1
                    z_arr[fa] = get_pos_z()
            else:
                nc = -1
            c_arr[fa] = nc
            if zb > bottom:
                nv = measure(fd)
                if nv == None:
                    nv = -1
                    z_arr[fb] = get_pos_z(fd)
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
        if cu >= 0 and zu >= min_stack_z:
            sd_edge = stack[cur](z_arr, zu)
            if sd_edge >= 0:
                sv = edge_dst[sd_edge]
                sd = edge_dir[sd_edge]
                if not push(sd):
                    resync_pair(cur, sv, sd, bottom, z_arr, c_arr)
                    continue
                zu -= 1
                z_arr[cur] = zu
                zv = z_arr[sv] + 1
                z_arr[sv] = zv
                c_arr[sv] = cu
                if zu > bottom:
                    nc = measure()
                    if nc == None:
                        nc = -1
                        z_arr[cur] = get_pos_z()
                else:
                    nc = -1
                c_arr[cur] = nc
                idle += 1
                add_edges[sv](c_arr, z_arr, cu, zv, ready)
                continue

        # 从上次扫描位置继续找一根可以向低邻堆叠的柱。
        sa = -1
        tries = 32
        while tries:
            tries -= 1
            a = scan_cur
            scan_cur = (scan_cur + 1) % 32
            za = z_arr[a]
            if za < min_stack_z or c_arr[a] < 0:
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
        if not push(sd):
            resync_pair(sa, sv, sd, bottom, z_arr, c_arr)
            continue
        za = z_arr[sa] - 1
        z_arr[sa] = za
        zv = z_arr[sv] + 1
        z_arr[sv] = zv
        c_arr[sv] = ca
        if za > bottom:
            nc = measure()
            if nc == None:
                nc = -1
                z_arr[sa] = get_pos_z()
        else:
            nc = -1
        c_arr[sa] = nc
        idle += 1
        add_edges[sv](c_arr, z_arr, ca, zv, ready)


U_CELLS = [
    [1, 5, 9, 13, 17, 21, 25, 29, 30, 26, 22, 18, 14, 10, 6, 2],
    [2, 6, 10, 14, 18, 22, 26, 30, 29, 25, 21, 17, 13, 9, 5, 1],
    [29, 25, 21, 17, 13, 9, 5, 1, 2, 6, 10, 14, 18, 22, 26, 30],
    [30, 26, 22, 18, 14, 10, 6, 2, 1, 5, 9, 13, 17, 21, 25, 29],
]
U_DIRS = [
    [North, North, North, North, North, North, North, East, South, South, South, South, South, South, South],
    [North, North, North, North, North, North, North, West, South, South, South, South, South, South, South],
    [South, South, South, South, South, South, South, East, North, North, North, North, North, North, North],
    [South, South, South, South, South, South, South, West, North, North, North, North, North, North, North],
]
U_SIDES = [
    [West, East],
    [East, West],
    [West, East],
    [East, West],
]
U_ORIENTATION = [0, 0, 1, 0, 2, 0, 1, 0, 1, 2, 3, 0, 1, 0, 1, 2, 3, 2, 3, 1, 3, 0, 1, 2, 3, 2, 3, 1, 2, 3, 2, 3]


N0 = [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 32, 32, 32]
N1 = [1, 2, 3, 32, 5, 6, 7, 32, 9, 10, 11, 32, 13, 14, 15, 32, 17, 18, 19, 32, 21, 22, 23, 32, 25, 26, 27, 32, 29, 30, 31, 32]
N2 = [32, 32, 32, 32, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
N3 = [32, 0, 1, 2, 32, 4, 5, 6, 32, 8, 9, 10, 32, 12, 13, 14, 32, 16, 17, 18, 32, 20, 21, 22, 32, 24, 25, 26, 32, 28, 29, 30]
EDGE_SRC = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8, 9, 9, 9, 9, 10, 10, 10, 10, 11, 11, 11, 11, 12, 12, 12, 12, 13, 13, 13, 13, 14, 14, 14, 14, 15, 15, 15, 15, 16, 16, 16, 16, 17, 17, 17, 17, 18, 18, 18, 18, 19, 19, 19, 19, 20, 20, 20, 20, 21, 21, 21, 21, 22, 22, 22, 22, 23, 23, 23, 23, 24, 24, 24, 24, 25, 25, 25, 25, 26, 26, 26, 26, 27, 27, 27, 27, 28, 28, 28, 28, 29, 29, 29, 29, 30, 30, 30, 30, 31, 31, 31, 31]
EDGE_DST = [4, 1, 32, 32, 5, 2, 32, 0, 6, 3, 32, 1, 7, 32, 32, 2, 8, 5, 0, 32, 9, 6, 1, 4, 10, 7, 2, 5, 11, 32, 3, 6, 12, 9, 4, 32, 13, 10, 5, 8, 14, 11, 6, 9, 15, 32, 7, 10, 16, 13, 8, 32, 17, 14, 9, 12, 18, 15, 10, 13, 19, 32, 11, 14, 20, 17, 12, 32, 21, 18, 13, 16, 22, 19, 14, 17, 23, 32, 15, 18, 24, 21, 16, 32, 25, 22, 17, 20, 26, 23, 18, 21, 27, 32, 19, 22, 28, 25, 20, 32, 29, 26, 21, 24, 30, 27, 22, 25, 31, 32, 23, 26, 32, 29, 24, 32, 32, 30, 25, 28, 32, 31, 26, 29, 32, 32, 27, 30]
EDGE_DIR = [North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West, North, East, South, West]
OPPOSITE = (South, West, North, East)


def route_0_0():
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


def route_0_1():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_0_2():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_0_3():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)


def route_0_4():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)


def route_0_5():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)


def route_0_6():
    move(West)
    move(West)
    move(West)
    move(South)


def route_0_7():
    move(West)
    move(West)
    move(West)


def route_0_8():
    move(West)
    move(West)
    move(West)
    move(North)


def route_0_9():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)


def route_0_10():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)


def route_0_11():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def route_0_12():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_0_13():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_0_14():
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


def route_1_0():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_1_1():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_1_2():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_1_3():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)


def route_1_4():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)


def route_1_5():
    move(West)
    move(West)
    move(South)
    move(South)


def route_1_6():
    move(West)
    move(West)
    move(South)


def route_1_7():
    move(West)
    move(West)


def route_1_8():
    move(West)
    move(West)
    move(North)


def route_1_9():
    move(West)
    move(West)
    move(North)
    move(North)


def route_1_10():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)


def route_1_11():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def route_1_12():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_1_13():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_1_14():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_2_0():
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_2_1():
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_2_2():
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_2_3():
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)


def route_2_4():
    move(West)
    move(South)
    move(South)
    move(South)


def route_2_5():
    move(West)
    move(South)
    move(South)


def route_2_6():
    move(West)
    move(South)


def route_2_7():
    move(West)


def route_2_8():
    move(West)
    move(North)


def route_2_9():
    move(West)
    move(North)
    move(North)


def route_2_10():
    move(West)
    move(North)
    move(North)
    move(North)


def route_2_11():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def route_2_12():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_2_13():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_2_14():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_3_0():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_3_1():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_3_2():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_3_3():
    move(South)
    move(South)
    move(South)
    move(South)


def route_3_4():
    move(South)
    move(South)
    move(South)


def route_3_5():
    move(South)
    move(South)


def route_3_6():
    move(South)


def route_3_7():
    return


def route_3_8():
    move(North)


def route_3_9():
    move(North)
    move(North)


def route_3_10():
    move(North)
    move(North)
    move(North)


def route_3_11():
    move(North)
    move(North)
    move(North)
    move(North)


def route_3_12():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_3_13():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_3_14():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_4_0():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_4_1():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_4_2():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_4_3():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)


def route_4_4():
    move(East)
    move(South)
    move(South)
    move(South)


def route_4_5():
    move(East)
    move(South)
    move(South)


def route_4_6():
    move(East)
    move(South)


def route_4_7():
    move(East)


def route_4_8():
    move(East)
    move(North)


def route_4_9():
    move(East)
    move(North)
    move(North)


def route_4_10():
    move(East)
    move(North)
    move(North)
    move(North)


def route_4_11():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def route_4_12():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_4_13():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_4_14():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_5_0():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_5_1():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_5_2():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_5_3():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)


def route_5_4():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)


def route_5_5():
    move(East)
    move(East)
    move(South)
    move(South)


def route_5_6():
    move(East)
    move(East)
    move(South)


def route_5_7():
    move(East)
    move(East)


def route_5_8():
    move(East)
    move(East)
    move(North)


def route_5_9():
    move(East)
    move(East)
    move(North)
    move(North)


def route_5_10():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)


def route_5_11():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def route_5_12():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_5_13():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_5_14():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_6_0():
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


def route_6_1():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_6_2():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)


def route_6_3():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)


def route_6_4():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)


def route_6_5():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)


def route_6_6():
    move(East)
    move(East)
    move(East)
    move(South)


def route_6_7():
    move(East)
    move(East)
    move(East)


def route_6_8():
    move(East)
    move(East)
    move(East)
    move(North)


def route_6_9():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)


def route_6_10():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)


def route_6_11():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def route_6_12():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_6_13():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def route_6_14():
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


def world_0():
    move(East)


def world_1():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)


def world_2():
    move(West)
    move(West)


def world_3():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)


def world_4():
    move(East)
    move(South)


def world_5():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)


def world_6():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)


def world_7():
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


def world_8():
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


def world_9():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)


def world_10():
    move(West)
    move(West)
    move(South)


def world_11():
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
    move(East)
    move(East)


def world_12():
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


def world_13():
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


def world_14():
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


def world_15():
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


def world_16():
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


def world_17():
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


def world_18():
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


def world_19():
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


def world_20():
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
    move(West)
    move(West)
    move(South)


def world_21():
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


def world_22():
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


def world_23():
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
    move(East)
    move(East)
    move(South)


def world_24():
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


def world_25():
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


def world_26():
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


def world_27():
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
    move(West)
    move(West)


def world_28():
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


def world_29():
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


def world_30():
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


def world_31():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)


MOVE_ROUTE = [
    [route_3_7, route_4_7, route_5_7, route_6_7, route_3_8, route_4_8, route_5_8, route_6_8, route_3_9, route_4_9, route_5_9, route_6_9, route_3_10, route_4_10, route_5_10, route_6_10, route_3_11, route_4_11, route_5_11, route_6_11, route_3_12, route_4_12, route_5_12, route_6_12, route_3_13, route_4_13, route_5_13, route_6_13, route_3_14, route_4_14, route_5_14, route_6_14],
    [route_2_7, route_3_7, route_4_7, route_5_7, route_2_8, route_3_8, route_4_8, route_5_8, route_2_9, route_3_9, route_4_9, route_5_9, route_2_10, route_3_10, route_4_10, route_5_10, route_2_11, route_3_11, route_4_11, route_5_11, route_2_12, route_3_12, route_4_12, route_5_12, route_2_13, route_3_13, route_4_13, route_5_13, route_2_14, route_3_14, route_4_14, route_5_14],
    [route_1_7, route_2_7, route_3_7, route_4_7, route_1_8, route_2_8, route_3_8, route_4_8, route_1_9, route_2_9, route_3_9, route_4_9, route_1_10, route_2_10, route_3_10, route_4_10, route_1_11, route_2_11, route_3_11, route_4_11, route_1_12, route_2_12, route_3_12, route_4_12, route_1_13, route_2_13, route_3_13, route_4_13, route_1_14, route_2_14, route_3_14, route_4_14],
    [route_0_7, route_1_7, route_2_7, route_3_7, route_0_8, route_1_8, route_2_8, route_3_8, route_0_9, route_1_9, route_2_9, route_3_9, route_0_10, route_1_10, route_2_10, route_3_10, route_0_11, route_1_11, route_2_11, route_3_11, route_0_12, route_1_12, route_2_12, route_3_12, route_0_13, route_1_13, route_2_13, route_3_13, route_0_14, route_1_14, route_2_14, route_3_14],
    [route_3_6, route_4_6, route_5_6, route_6_6, route_3_7, route_4_7, route_5_7, route_6_7, route_3_8, route_4_8, route_5_8, route_6_8, route_3_9, route_4_9, route_5_9, route_6_9, route_3_10, route_4_10, route_5_10, route_6_10, route_3_11, route_4_11, route_5_11, route_6_11, route_3_12, route_4_12, route_5_12, route_6_12, route_3_13, route_4_13, route_5_13, route_6_13],
    [route_2_6, route_3_6, route_4_6, route_5_6, route_2_7, route_3_7, route_4_7, route_5_7, route_2_8, route_3_8, route_4_8, route_5_8, route_2_9, route_3_9, route_4_9, route_5_9, route_2_10, route_3_10, route_4_10, route_5_10, route_2_11, route_3_11, route_4_11, route_5_11, route_2_12, route_3_12, route_4_12, route_5_12, route_2_13, route_3_13, route_4_13, route_5_13],
    [route_1_6, route_2_6, route_3_6, route_4_6, route_1_7, route_2_7, route_3_7, route_4_7, route_1_8, route_2_8, route_3_8, route_4_8, route_1_9, route_2_9, route_3_9, route_4_9, route_1_10, route_2_10, route_3_10, route_4_10, route_1_11, route_2_11, route_3_11, route_4_11, route_1_12, route_2_12, route_3_12, route_4_12, route_1_13, route_2_13, route_3_13, route_4_13],
    [route_0_6, route_1_6, route_2_6, route_3_6, route_0_7, route_1_7, route_2_7, route_3_7, route_0_8, route_1_8, route_2_8, route_3_8, route_0_9, route_1_9, route_2_9, route_3_9, route_0_10, route_1_10, route_2_10, route_3_10, route_0_11, route_1_11, route_2_11, route_3_11, route_0_12, route_1_12, route_2_12, route_3_12, route_0_13, route_1_13, route_2_13, route_3_13],
    [route_3_5, route_4_5, route_5_5, route_6_5, route_3_6, route_4_6, route_5_6, route_6_6, route_3_7, route_4_7, route_5_7, route_6_7, route_3_8, route_4_8, route_5_8, route_6_8, route_3_9, route_4_9, route_5_9, route_6_9, route_3_10, route_4_10, route_5_10, route_6_10, route_3_11, route_4_11, route_5_11, route_6_11, route_3_12, route_4_12, route_5_12, route_6_12],
    [route_2_5, route_3_5, route_4_5, route_5_5, route_2_6, route_3_6, route_4_6, route_5_6, route_2_7, route_3_7, route_4_7, route_5_7, route_2_8, route_3_8, route_4_8, route_5_8, route_2_9, route_3_9, route_4_9, route_5_9, route_2_10, route_3_10, route_4_10, route_5_10, route_2_11, route_3_11, route_4_11, route_5_11, route_2_12, route_3_12, route_4_12, route_5_12],
    [route_1_5, route_2_5, route_3_5, route_4_5, route_1_6, route_2_6, route_3_6, route_4_6, route_1_7, route_2_7, route_3_7, route_4_7, route_1_8, route_2_8, route_3_8, route_4_8, route_1_9, route_2_9, route_3_9, route_4_9, route_1_10, route_2_10, route_3_10, route_4_10, route_1_11, route_2_11, route_3_11, route_4_11, route_1_12, route_2_12, route_3_12, route_4_12],
    [route_0_5, route_1_5, route_2_5, route_3_5, route_0_6, route_1_6, route_2_6, route_3_6, route_0_7, route_1_7, route_2_7, route_3_7, route_0_8, route_1_8, route_2_8, route_3_8, route_0_9, route_1_9, route_2_9, route_3_9, route_0_10, route_1_10, route_2_10, route_3_10, route_0_11, route_1_11, route_2_11, route_3_11, route_0_12, route_1_12, route_2_12, route_3_12],
    [route_3_4, route_4_4, route_5_4, route_6_4, route_3_5, route_4_5, route_5_5, route_6_5, route_3_6, route_4_6, route_5_6, route_6_6, route_3_7, route_4_7, route_5_7, route_6_7, route_3_8, route_4_8, route_5_8, route_6_8, route_3_9, route_4_9, route_5_9, route_6_9, route_3_10, route_4_10, route_5_10, route_6_10, route_3_11, route_4_11, route_5_11, route_6_11],
    [route_2_4, route_3_4, route_4_4, route_5_4, route_2_5, route_3_5, route_4_5, route_5_5, route_2_6, route_3_6, route_4_6, route_5_6, route_2_7, route_3_7, route_4_7, route_5_7, route_2_8, route_3_8, route_4_8, route_5_8, route_2_9, route_3_9, route_4_9, route_5_9, route_2_10, route_3_10, route_4_10, route_5_10, route_2_11, route_3_11, route_4_11, route_5_11],
    [route_1_4, route_2_4, route_3_4, route_4_4, route_1_5, route_2_5, route_3_5, route_4_5, route_1_6, route_2_6, route_3_6, route_4_6, route_1_7, route_2_7, route_3_7, route_4_7, route_1_8, route_2_8, route_3_8, route_4_8, route_1_9, route_2_9, route_3_9, route_4_9, route_1_10, route_2_10, route_3_10, route_4_10, route_1_11, route_2_11, route_3_11, route_4_11],
    [route_0_4, route_1_4, route_2_4, route_3_4, route_0_5, route_1_5, route_2_5, route_3_5, route_0_6, route_1_6, route_2_6, route_3_6, route_0_7, route_1_7, route_2_7, route_3_7, route_0_8, route_1_8, route_2_8, route_3_8, route_0_9, route_1_9, route_2_9, route_3_9, route_0_10, route_1_10, route_2_10, route_3_10, route_0_11, route_1_11, route_2_11, route_3_11],
    [route_3_3, route_4_3, route_5_3, route_6_3, route_3_4, route_4_4, route_5_4, route_6_4, route_3_5, route_4_5, route_5_5, route_6_5, route_3_6, route_4_6, route_5_6, route_6_6, route_3_7, route_4_7, route_5_7, route_6_7, route_3_8, route_4_8, route_5_8, route_6_8, route_3_9, route_4_9, route_5_9, route_6_9, route_3_10, route_4_10, route_5_10, route_6_10],
    [route_2_3, route_3_3, route_4_3, route_5_3, route_2_4, route_3_4, route_4_4, route_5_4, route_2_5, route_3_5, route_4_5, route_5_5, route_2_6, route_3_6, route_4_6, route_5_6, route_2_7, route_3_7, route_4_7, route_5_7, route_2_8, route_3_8, route_4_8, route_5_8, route_2_9, route_3_9, route_4_9, route_5_9, route_2_10, route_3_10, route_4_10, route_5_10],
    [route_1_3, route_2_3, route_3_3, route_4_3, route_1_4, route_2_4, route_3_4, route_4_4, route_1_5, route_2_5, route_3_5, route_4_5, route_1_6, route_2_6, route_3_6, route_4_6, route_1_7, route_2_7, route_3_7, route_4_7, route_1_8, route_2_8, route_3_8, route_4_8, route_1_9, route_2_9, route_3_9, route_4_9, route_1_10, route_2_10, route_3_10, route_4_10],
    [route_0_3, route_1_3, route_2_3, route_3_3, route_0_4, route_1_4, route_2_4, route_3_4, route_0_5, route_1_5, route_2_5, route_3_5, route_0_6, route_1_6, route_2_6, route_3_6, route_0_7, route_1_7, route_2_7, route_3_7, route_0_8, route_1_8, route_2_8, route_3_8, route_0_9, route_1_9, route_2_9, route_3_9, route_0_10, route_1_10, route_2_10, route_3_10],
    [route_3_2, route_4_2, route_5_2, route_6_2, route_3_3, route_4_3, route_5_3, route_6_3, route_3_4, route_4_4, route_5_4, route_6_4, route_3_5, route_4_5, route_5_5, route_6_5, route_3_6, route_4_6, route_5_6, route_6_6, route_3_7, route_4_7, route_5_7, route_6_7, route_3_8, route_4_8, route_5_8, route_6_8, route_3_9, route_4_9, route_5_9, route_6_9],
    [route_2_2, route_3_2, route_4_2, route_5_2, route_2_3, route_3_3, route_4_3, route_5_3, route_2_4, route_3_4, route_4_4, route_5_4, route_2_5, route_3_5, route_4_5, route_5_5, route_2_6, route_3_6, route_4_6, route_5_6, route_2_7, route_3_7, route_4_7, route_5_7, route_2_8, route_3_8, route_4_8, route_5_8, route_2_9, route_3_9, route_4_9, route_5_9],
    [route_1_2, route_2_2, route_3_2, route_4_2, route_1_3, route_2_3, route_3_3, route_4_3, route_1_4, route_2_4, route_3_4, route_4_4, route_1_5, route_2_5, route_3_5, route_4_5, route_1_6, route_2_6, route_3_6, route_4_6, route_1_7, route_2_7, route_3_7, route_4_7, route_1_8, route_2_8, route_3_8, route_4_8, route_1_9, route_2_9, route_3_9, route_4_9],
    [route_0_2, route_1_2, route_2_2, route_3_2, route_0_3, route_1_3, route_2_3, route_3_3, route_0_4, route_1_4, route_2_4, route_3_4, route_0_5, route_1_5, route_2_5, route_3_5, route_0_6, route_1_6, route_2_6, route_3_6, route_0_7, route_1_7, route_2_7, route_3_7, route_0_8, route_1_8, route_2_8, route_3_8, route_0_9, route_1_9, route_2_9, route_3_9],
    [route_3_1, route_4_1, route_5_1, route_6_1, route_3_2, route_4_2, route_5_2, route_6_2, route_3_3, route_4_3, route_5_3, route_6_3, route_3_4, route_4_4, route_5_4, route_6_4, route_3_5, route_4_5, route_5_5, route_6_5, route_3_6, route_4_6, route_5_6, route_6_6, route_3_7, route_4_7, route_5_7, route_6_7, route_3_8, route_4_8, route_5_8, route_6_8],
    [route_2_1, route_3_1, route_4_1, route_5_1, route_2_2, route_3_2, route_4_2, route_5_2, route_2_3, route_3_3, route_4_3, route_5_3, route_2_4, route_3_4, route_4_4, route_5_4, route_2_5, route_3_5, route_4_5, route_5_5, route_2_6, route_3_6, route_4_6, route_5_6, route_2_7, route_3_7, route_4_7, route_5_7, route_2_8, route_3_8, route_4_8, route_5_8],
    [route_1_1, route_2_1, route_3_1, route_4_1, route_1_2, route_2_2, route_3_2, route_4_2, route_1_3, route_2_3, route_3_3, route_4_3, route_1_4, route_2_4, route_3_4, route_4_4, route_1_5, route_2_5, route_3_5, route_4_5, route_1_6, route_2_6, route_3_6, route_4_6, route_1_7, route_2_7, route_3_7, route_4_7, route_1_8, route_2_8, route_3_8, route_4_8],
    [route_0_1, route_1_1, route_2_1, route_3_1, route_0_2, route_1_2, route_2_2, route_3_2, route_0_3, route_1_3, route_2_3, route_3_3, route_0_4, route_1_4, route_2_4, route_3_4, route_0_5, route_1_5, route_2_5, route_3_5, route_0_6, route_1_6, route_2_6, route_3_6, route_0_7, route_1_7, route_2_7, route_3_7, route_0_8, route_1_8, route_2_8, route_3_8],
    [route_3_0, route_4_0, route_5_0, route_6_0, route_3_1, route_4_1, route_5_1, route_6_1, route_3_2, route_4_2, route_5_2, route_6_2, route_3_3, route_4_3, route_5_3, route_6_3, route_3_4, route_4_4, route_5_4, route_6_4, route_3_5, route_4_5, route_5_5, route_6_5, route_3_6, route_4_6, route_5_6, route_6_6, route_3_7, route_4_7, route_5_7, route_6_7],
    [route_2_0, route_3_0, route_4_0, route_5_0, route_2_1, route_3_1, route_4_1, route_5_1, route_2_2, route_3_2, route_4_2, route_5_2, route_2_3, route_3_3, route_4_3, route_5_3, route_2_4, route_3_4, route_4_4, route_5_4, route_2_5, route_3_5, route_4_5, route_5_5, route_2_6, route_3_6, route_4_6, route_5_6, route_2_7, route_3_7, route_4_7, route_5_7],
    [route_1_0, route_2_0, route_3_0, route_4_0, route_1_1, route_2_1, route_3_1, route_4_1, route_1_2, route_2_2, route_3_2, route_4_2, route_1_3, route_2_3, route_3_3, route_4_3, route_1_4, route_2_4, route_3_4, route_4_4, route_1_5, route_2_5, route_3_5, route_4_5, route_1_6, route_2_6, route_3_6, route_4_6, route_1_7, route_2_7, route_3_7, route_4_7],
    [route_0_0, route_1_0, route_2_0, route_3_0, route_0_1, route_1_1, route_2_1, route_3_1, route_0_2, route_1_2, route_2_2, route_3_2, route_0_3, route_1_3, route_2_3, route_3_3, route_0_4, route_1_4, route_2_4, route_3_4, route_0_5, route_1_5, route_2_5, route_3_5, route_0_6, route_1_6, route_2_6, route_3_6, route_0_7, route_1_7, route_2_7, route_3_7],
]


DIST = [
    [0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 5, 6, 4, 5, 6, 7, 5, 6, 7, 8, 6, 7, 8, 9, 7, 8, 9, 10],
    [1, 0, 1, 2, 2, 1, 2, 3, 3, 2, 3, 4, 4, 3, 4, 5, 5, 4, 5, 6, 6, 5, 6, 7, 7, 6, 7, 8, 8, 7, 8, 9],
    [2, 1, 0, 1, 3, 2, 1, 2, 4, 3, 2, 3, 5, 4, 3, 4, 6, 5, 4, 5, 7, 6, 5, 6, 8, 7, 6, 7, 9, 8, 7, 8],
    [3, 2, 1, 0, 4, 3, 2, 1, 5, 4, 3, 2, 6, 5, 4, 3, 7, 6, 5, 4, 8, 7, 6, 5, 9, 8, 7, 6, 10, 9, 8, 7],
    [1, 2, 3, 4, 0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 5, 6, 4, 5, 6, 7, 5, 6, 7, 8, 6, 7, 8, 9],
    [2, 1, 2, 3, 1, 0, 1, 2, 2, 1, 2, 3, 3, 2, 3, 4, 4, 3, 4, 5, 5, 4, 5, 6, 6, 5, 6, 7, 7, 6, 7, 8],
    [3, 2, 1, 2, 2, 1, 0, 1, 3, 2, 1, 2, 4, 3, 2, 3, 5, 4, 3, 4, 6, 5, 4, 5, 7, 6, 5, 6, 8, 7, 6, 7],
    [4, 3, 2, 1, 3, 2, 1, 0, 4, 3, 2, 1, 5, 4, 3, 2, 6, 5, 4, 3, 7, 6, 5, 4, 8, 7, 6, 5, 9, 8, 7, 6],
    [2, 3, 4, 5, 1, 2, 3, 4, 0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 5, 6, 4, 5, 6, 7, 5, 6, 7, 8],
    [3, 2, 3, 4, 2, 1, 2, 3, 1, 0, 1, 2, 2, 1, 2, 3, 3, 2, 3, 4, 4, 3, 4, 5, 5, 4, 5, 6, 6, 5, 6, 7],
    [4, 3, 2, 3, 3, 2, 1, 2, 2, 1, 0, 1, 3, 2, 1, 2, 4, 3, 2, 3, 5, 4, 3, 4, 6, 5, 4, 5, 7, 6, 5, 6],
    [5, 4, 3, 2, 4, 3, 2, 1, 3, 2, 1, 0, 4, 3, 2, 1, 5, 4, 3, 2, 6, 5, 4, 3, 7, 6, 5, 4, 8, 7, 6, 5],
    [3, 4, 5, 6, 2, 3, 4, 5, 1, 2, 3, 4, 0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 5, 6, 4, 5, 6, 7],
    [4, 3, 4, 5, 3, 2, 3, 4, 2, 1, 2, 3, 1, 0, 1, 2, 2, 1, 2, 3, 3, 2, 3, 4, 4, 3, 4, 5, 5, 4, 5, 6],
    [5, 4, 3, 4, 4, 3, 2, 3, 3, 2, 1, 2, 2, 1, 0, 1, 3, 2, 1, 2, 4, 3, 2, 3, 5, 4, 3, 4, 6, 5, 4, 5],
    [6, 5, 4, 3, 5, 4, 3, 2, 4, 3, 2, 1, 3, 2, 1, 0, 4, 3, 2, 1, 5, 4, 3, 2, 6, 5, 4, 3, 7, 6, 5, 4],
    [4, 5, 6, 7, 3, 4, 5, 6, 2, 3, 4, 5, 1, 2, 3, 4, 0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 5, 6],
    [5, 4, 5, 6, 4, 3, 4, 5, 3, 2, 3, 4, 2, 1, 2, 3, 1, 0, 1, 2, 2, 1, 2, 3, 3, 2, 3, 4, 4, 3, 4, 5],
    [6, 5, 4, 5, 5, 4, 3, 4, 4, 3, 2, 3, 3, 2, 1, 2, 2, 1, 0, 1, 3, 2, 1, 2, 4, 3, 2, 3, 5, 4, 3, 4],
    [7, 6, 5, 4, 6, 5, 4, 3, 5, 4, 3, 2, 4, 3, 2, 1, 3, 2, 1, 0, 4, 3, 2, 1, 5, 4, 3, 2, 6, 5, 4, 3],
    [5, 6, 7, 8, 4, 5, 6, 7, 3, 4, 5, 6, 2, 3, 4, 5, 1, 2, 3, 4, 0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5],
    [6, 5, 6, 7, 5, 4, 5, 6, 4, 3, 4, 5, 3, 2, 3, 4, 2, 1, 2, 3, 1, 0, 1, 2, 2, 1, 2, 3, 3, 2, 3, 4],
    [7, 6, 5, 6, 6, 5, 4, 5, 5, 4, 3, 4, 4, 3, 2, 3, 3, 2, 1, 2, 2, 1, 0, 1, 3, 2, 1, 2, 4, 3, 2, 3],
    [8, 7, 6, 5, 7, 6, 5, 4, 6, 5, 4, 3, 5, 4, 3, 2, 4, 3, 2, 1, 3, 2, 1, 0, 4, 3, 2, 1, 5, 4, 3, 2],
    [6, 7, 8, 9, 5, 6, 7, 8, 4, 5, 6, 7, 3, 4, 5, 6, 2, 3, 4, 5, 1, 2, 3, 4, 0, 1, 2, 3, 1, 2, 3, 4],
    [7, 6, 7, 8, 6, 5, 6, 7, 5, 4, 5, 6, 4, 3, 4, 5, 3, 2, 3, 4, 2, 1, 2, 3, 1, 0, 1, 2, 2, 1, 2, 3],
    [8, 7, 6, 7, 7, 6, 5, 6, 6, 5, 4, 5, 5, 4, 3, 4, 4, 3, 2, 3, 3, 2, 1, 2, 2, 1, 0, 1, 3, 2, 1, 2],
    [9, 8, 7, 6, 8, 7, 6, 5, 7, 6, 5, 4, 6, 5, 4, 3, 5, 4, 3, 2, 4, 3, 2, 1, 3, 2, 1, 0, 4, 3, 2, 1],
    [7, 8, 9, 10, 6, 7, 8, 9, 5, 6, 7, 8, 4, 5, 6, 7, 3, 4, 5, 6, 2, 3, 4, 5, 1, 2, 3, 4, 0, 1, 2, 3],
    [8, 7, 8, 9, 7, 6, 7, 8, 6, 5, 6, 7, 5, 4, 5, 6, 4, 3, 4, 5, 3, 2, 3, 4, 2, 1, 2, 3, 1, 0, 1, 2],
    [9, 8, 7, 8, 8, 7, 6, 7, 7, 6, 5, 6, 6, 5, 4, 5, 5, 4, 3, 4, 4, 3, 2, 3, 3, 2, 1, 2, 2, 1, 0, 1],
    [10, 9, 8, 7, 9, 8, 7, 6, 8, 7, 6, 5, 7, 6, 5, 4, 6, 5, 4, 3, 5, 4, 3, 2, 4, 3, 2, 1, 3, 2, 1, 0],
]


MOVE_WORLD = [world_0, world_1, world_2, world_3, world_4, world_5, world_6, world_7, world_8, world_9, world_10, world_11, world_12, world_13, world_14, world_15, world_16, world_17, world_18, world_19, world_20, world_21, world_22, world_23, world_24, world_25, world_26, world_27, world_28, world_29, world_30, world_31]


def direct_0(c, z, cu, zu):
    reverse_edge = -1
    if c[4] == cu:
        zn = z[4]
        if zn < zu:
            return 0
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -20
    if c[1] == cu:
        zn = z[1]
        if zn < zu:
            return 1
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -9
    return reverse_edge


def direct_1(c, z, cu, zu):
    reverse_edge = -1
    if c[5] == cu:
        zn = z[5]
        if zn < zu:
            return 4
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -24
    if c[2] == cu:
        zn = z[2]
        if zn < zu:
            return 5
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -13
    if c[0] == cu:
        zn = z[0]
        if zn < zu:
            return 7
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -3
    return reverse_edge


def direct_2(c, z, cu, zu):
    reverse_edge = -1
    if c[6] == cu:
        zn = z[6]
        if zn < zu:
            return 8
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -28
    if c[3] == cu:
        zn = z[3]
        if zn < zu:
            return 9
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -17
    if c[1] == cu:
        zn = z[1]
        if zn < zu:
            return 11
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -7
    return reverse_edge


def direct_3(c, z, cu, zu):
    reverse_edge = -1
    if c[7] == cu:
        zn = z[7]
        if zn < zu:
            return 12
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -32
    if c[2] == cu:
        zn = z[2]
        if zn < zu:
            return 15
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -11
    return reverse_edge


def direct_4(c, z, cu, zu):
    reverse_edge = -1
    if c[8] == cu:
        zn = z[8]
        if zn < zu:
            return 16
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -36
    if c[5] == cu:
        zn = z[5]
        if zn < zu:
            return 17
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -25
    if c[0] == cu:
        zn = z[0]
        if zn < zu:
            return 18
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -2
    return reverse_edge


def direct_5(c, z, cu, zu):
    reverse_edge = -1
    if c[9] == cu:
        zn = z[9]
        if zn < zu:
            return 20
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -40
    if c[6] == cu:
        zn = z[6]
        if zn < zu:
            return 21
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -29
    if c[1] == cu:
        zn = z[1]
        if zn < zu:
            return 22
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -6
    if c[4] == cu:
        zn = z[4]
        if zn < zu:
            return 23
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -19
    return reverse_edge


def direct_6(c, z, cu, zu):
    reverse_edge = -1
    if c[10] == cu:
        zn = z[10]
        if zn < zu:
            return 24
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -44
    if c[7] == cu:
        zn = z[7]
        if zn < zu:
            return 25
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -33
    if c[2] == cu:
        zn = z[2]
        if zn < zu:
            return 26
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -10
    if c[5] == cu:
        zn = z[5]
        if zn < zu:
            return 27
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -23
    return reverse_edge


def direct_7(c, z, cu, zu):
    reverse_edge = -1
    if c[11] == cu:
        zn = z[11]
        if zn < zu:
            return 28
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -48
    if c[3] == cu:
        zn = z[3]
        if zn < zu:
            return 30
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -14
    if c[6] == cu:
        zn = z[6]
        if zn < zu:
            return 31
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -27
    return reverse_edge


def direct_8(c, z, cu, zu):
    reverse_edge = -1
    if c[12] == cu:
        zn = z[12]
        if zn < zu:
            return 32
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -52
    if c[9] == cu:
        zn = z[9]
        if zn < zu:
            return 33
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -41
    if c[4] == cu:
        zn = z[4]
        if zn < zu:
            return 34
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -18
    return reverse_edge


def direct_9(c, z, cu, zu):
    reverse_edge = -1
    if c[13] == cu:
        zn = z[13]
        if zn < zu:
            return 36
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -56
    if c[10] == cu:
        zn = z[10]
        if zn < zu:
            return 37
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -45
    if c[5] == cu:
        zn = z[5]
        if zn < zu:
            return 38
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -22
    if c[8] == cu:
        zn = z[8]
        if zn < zu:
            return 39
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -35
    return reverse_edge


def direct_10(c, z, cu, zu):
    reverse_edge = -1
    if c[14] == cu:
        zn = z[14]
        if zn < zu:
            return 40
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -60
    if c[11] == cu:
        zn = z[11]
        if zn < zu:
            return 41
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -49
    if c[6] == cu:
        zn = z[6]
        if zn < zu:
            return 42
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -26
    if c[9] == cu:
        zn = z[9]
        if zn < zu:
            return 43
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -39
    return reverse_edge


def direct_11(c, z, cu, zu):
    reverse_edge = -1
    if c[15] == cu:
        zn = z[15]
        if zn < zu:
            return 44
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -64
    if c[7] == cu:
        zn = z[7]
        if zn < zu:
            return 46
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -30
    if c[10] == cu:
        zn = z[10]
        if zn < zu:
            return 47
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -43
    return reverse_edge


def direct_12(c, z, cu, zu):
    reverse_edge = -1
    if c[16] == cu:
        zn = z[16]
        if zn < zu:
            return 48
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -68
    if c[13] == cu:
        zn = z[13]
        if zn < zu:
            return 49
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -57
    if c[8] == cu:
        zn = z[8]
        if zn < zu:
            return 50
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -34
    return reverse_edge


def direct_13(c, z, cu, zu):
    reverse_edge = -1
    if c[17] == cu:
        zn = z[17]
        if zn < zu:
            return 52
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -72
    if c[14] == cu:
        zn = z[14]
        if zn < zu:
            return 53
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -61
    if c[9] == cu:
        zn = z[9]
        if zn < zu:
            return 54
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -38
    if c[12] == cu:
        zn = z[12]
        if zn < zu:
            return 55
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -51
    return reverse_edge


def direct_14(c, z, cu, zu):
    reverse_edge = -1
    if c[18] == cu:
        zn = z[18]
        if zn < zu:
            return 56
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -76
    if c[15] == cu:
        zn = z[15]
        if zn < zu:
            return 57
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -65
    if c[10] == cu:
        zn = z[10]
        if zn < zu:
            return 58
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -42
    if c[13] == cu:
        zn = z[13]
        if zn < zu:
            return 59
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -55
    return reverse_edge


def direct_15(c, z, cu, zu):
    reverse_edge = -1
    if c[19] == cu:
        zn = z[19]
        if zn < zu:
            return 60
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -80
    if c[11] == cu:
        zn = z[11]
        if zn < zu:
            return 62
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -46
    if c[14] == cu:
        zn = z[14]
        if zn < zu:
            return 63
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -59
    return reverse_edge


def direct_16(c, z, cu, zu):
    reverse_edge = -1
    if c[20] == cu:
        zn = z[20]
        if zn < zu:
            return 64
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -84
    if c[17] == cu:
        zn = z[17]
        if zn < zu:
            return 65
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -73
    if c[12] == cu:
        zn = z[12]
        if zn < zu:
            return 66
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -50
    return reverse_edge


def direct_17(c, z, cu, zu):
    reverse_edge = -1
    if c[21] == cu:
        zn = z[21]
        if zn < zu:
            return 68
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -88
    if c[18] == cu:
        zn = z[18]
        if zn < zu:
            return 69
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -77
    if c[13] == cu:
        zn = z[13]
        if zn < zu:
            return 70
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -54
    if c[16] == cu:
        zn = z[16]
        if zn < zu:
            return 71
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -67
    return reverse_edge


def direct_18(c, z, cu, zu):
    reverse_edge = -1
    if c[22] == cu:
        zn = z[22]
        if zn < zu:
            return 72
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -92
    if c[19] == cu:
        zn = z[19]
        if zn < zu:
            return 73
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -81
    if c[14] == cu:
        zn = z[14]
        if zn < zu:
            return 74
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -58
    if c[17] == cu:
        zn = z[17]
        if zn < zu:
            return 75
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -71
    return reverse_edge


def direct_19(c, z, cu, zu):
    reverse_edge = -1
    if c[23] == cu:
        zn = z[23]
        if zn < zu:
            return 76
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -96
    if c[15] == cu:
        zn = z[15]
        if zn < zu:
            return 78
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -62
    if c[18] == cu:
        zn = z[18]
        if zn < zu:
            return 79
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -75
    return reverse_edge


def direct_20(c, z, cu, zu):
    reverse_edge = -1
    if c[24] == cu:
        zn = z[24]
        if zn < zu:
            return 80
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -100
    if c[21] == cu:
        zn = z[21]
        if zn < zu:
            return 81
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -89
    if c[16] == cu:
        zn = z[16]
        if zn < zu:
            return 82
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -66
    return reverse_edge


def direct_21(c, z, cu, zu):
    reverse_edge = -1
    if c[25] == cu:
        zn = z[25]
        if zn < zu:
            return 84
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -104
    if c[22] == cu:
        zn = z[22]
        if zn < zu:
            return 85
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -93
    if c[17] == cu:
        zn = z[17]
        if zn < zu:
            return 86
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -70
    if c[20] == cu:
        zn = z[20]
        if zn < zu:
            return 87
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -83
    return reverse_edge


def direct_22(c, z, cu, zu):
    reverse_edge = -1
    if c[26] == cu:
        zn = z[26]
        if zn < zu:
            return 88
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -108
    if c[23] == cu:
        zn = z[23]
        if zn < zu:
            return 89
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -97
    if c[18] == cu:
        zn = z[18]
        if zn < zu:
            return 90
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -74
    if c[21] == cu:
        zn = z[21]
        if zn < zu:
            return 91
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -87
    return reverse_edge


def direct_23(c, z, cu, zu):
    reverse_edge = -1
    if c[27] == cu:
        zn = z[27]
        if zn < zu:
            return 92
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -112
    if c[19] == cu:
        zn = z[19]
        if zn < zu:
            return 94
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -78
    if c[22] == cu:
        zn = z[22]
        if zn < zu:
            return 95
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -91
    return reverse_edge


def direct_24(c, z, cu, zu):
    reverse_edge = -1
    if c[28] == cu:
        zn = z[28]
        if zn < zu:
            return 96
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -116
    if c[25] == cu:
        zn = z[25]
        if zn < zu:
            return 97
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -105
    if c[20] == cu:
        zn = z[20]
        if zn < zu:
            return 98
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -82
    return reverse_edge


def direct_25(c, z, cu, zu):
    reverse_edge = -1
    if c[29] == cu:
        zn = z[29]
        if zn < zu:
            return 100
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -120
    if c[26] == cu:
        zn = z[26]
        if zn < zu:
            return 101
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -109
    if c[21] == cu:
        zn = z[21]
        if zn < zu:
            return 102
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -86
    if c[24] == cu:
        zn = z[24]
        if zn < zu:
            return 103
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -99
    return reverse_edge


def direct_26(c, z, cu, zu):
    reverse_edge = -1
    if c[30] == cu:
        zn = z[30]
        if zn < zu:
            return 104
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -124
    if c[27] == cu:
        zn = z[27]
        if zn < zu:
            return 105
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -113
    if c[22] == cu:
        zn = z[22]
        if zn < zu:
            return 106
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -90
    if c[25] == cu:
        zn = z[25]
        if zn < zu:
            return 107
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -103
    return reverse_edge


def direct_27(c, z, cu, zu):
    reverse_edge = -1
    if c[31] == cu:
        zn = z[31]
        if zn < zu:
            return 108
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -128
    if c[23] == cu:
        zn = z[23]
        if zn < zu:
            return 110
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -94
    if c[26] == cu:
        zn = z[26]
        if zn < zu:
            return 111
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -107
    return reverse_edge


def direct_28(c, z, cu, zu):
    reverse_edge = -1
    if c[29] == cu:
        zn = z[29]
        if zn < zu:
            return 113
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -121
    if c[24] == cu:
        zn = z[24]
        if zn < zu:
            return 114
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -98
    return reverse_edge


def direct_29(c, z, cu, zu):
    reverse_edge = -1
    if c[30] == cu:
        zn = z[30]
        if zn < zu:
            return 117
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -125
    if c[25] == cu:
        zn = z[25]
        if zn < zu:
            return 118
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -102
    if c[28] == cu:
        zn = z[28]
        if zn < zu:
            return 119
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -115
    return reverse_edge


def direct_30(c, z, cu, zu):
    reverse_edge = -1
    if c[31] == cu:
        zn = z[31]
        if zn < zu:
            return 121
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -129
    if c[26] == cu:
        zn = z[26]
        if zn < zu:
            return 122
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -106
    if c[29] == cu:
        zn = z[29]
        if zn < zu:
            return 123
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -119
    return reverse_edge


def direct_31(c, z, cu, zu):
    reverse_edge = -1
    if c[27] == cu:
        zn = z[27]
        if zn < zu:
            return 126
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -110
    if c[30] == cu:
        zn = z[30]
        if zn < zu:
            return 127
        if reverse_edge == -1 and zn > zu:
            reverse_edge = -123
    return reverse_edge


DIRECT = [direct_0, direct_1, direct_2, direct_3, direct_4, direct_5, direct_6, direct_7, direct_8, direct_9, direct_10, direct_11, direct_12, direct_13, direct_14, direct_15, direct_16, direct_17, direct_18, direct_19, direct_20, direct_21, direct_22, direct_23, direct_24, direct_25, direct_26, direct_27, direct_28, direct_29, direct_30, direct_31]


BRIDGE_PATHS = [
    [(4, North, [(8, North, South), (5, East, West)]), (1, East, [(5, North, South), (2, East, West)])],
    [(5, North, [(9, North, South), (6, East, West), (4, West, East)]), (2, East, [(6, North, South), (3, East, West)]), (0, West, [(4, North, South)])],
    [(6, North, [(10, North, South), (7, East, West), (5, West, East)]), (3, East, [(7, North, South)]), (1, West, [(5, North, South), (0, West, East)])],
    [(7, North, [(11, North, South), (6, West, East)]), (2, West, [(6, North, South), (1, West, East)])],
    [(8, North, [(12, North, South), (9, East, West)]), (5, East, [(9, North, South), (6, East, West), (1, South, North)]), (0, South, [(1, East, West)])],
    [(9, North, [(13, North, South), (10, East, West), (8, West, East)]), (6, East, [(10, North, South), (7, East, West), (2, South, North)]), (1, South, [(2, East, West), (0, West, East)]), (4, West, [(8, North, South), (0, South, North)])],
    [(10, North, [(14, North, South), (11, East, West), (9, West, East)]), (7, East, [(11, North, South), (3, South, North)]), (2, South, [(3, East, West), (1, West, East)]), (5, West, [(9, North, South), (1, South, North), (4, West, East)])],
    [(11, North, [(15, North, South), (10, West, East)]), (3, South, [(2, West, East)]), (6, West, [(10, North, South), (2, South, North), (5, West, East)])],
    [(12, North, [(16, North, South), (13, East, West)]), (9, East, [(13, North, South), (10, East, West), (5, South, North)]), (4, South, [(5, East, West), (0, South, North)])],
    [(13, North, [(17, North, South), (14, East, West), (12, West, East)]), (10, East, [(14, North, South), (11, East, West), (6, South, North)]), (5, South, [(6, East, West), (1, South, North), (4, West, East)]), (8, West, [(12, North, South), (4, South, North)])],
    [(14, North, [(18, North, South), (15, East, West), (13, West, East)]), (11, East, [(15, North, South), (7, South, North)]), (6, South, [(7, East, West), (2, South, North), (5, West, East)]), (9, West, [(13, North, South), (5, South, North), (8, West, East)])],
    [(15, North, [(19, North, South), (14, West, East)]), (7, South, [(3, South, North), (6, West, East)]), (10, West, [(14, North, South), (6, South, North), (9, West, East)])],
    [(16, North, [(20, North, South), (17, East, West)]), (13, East, [(17, North, South), (14, East, West), (9, South, North)]), (8, South, [(9, East, West), (4, South, North)])],
    [(17, North, [(21, North, South), (18, East, West), (16, West, East)]), (14, East, [(18, North, South), (15, East, West), (10, South, North)]), (9, South, [(10, East, West), (5, South, North), (8, West, East)]), (12, West, [(16, North, South), (8, South, North)])],
    [(18, North, [(22, North, South), (19, East, West), (17, West, East)]), (15, East, [(19, North, South), (11, South, North)]), (10, South, [(11, East, West), (6, South, North), (9, West, East)]), (13, West, [(17, North, South), (9, South, North), (12, West, East)])],
    [(19, North, [(23, North, South), (18, West, East)]), (11, South, [(7, South, North), (10, West, East)]), (14, West, [(18, North, South), (10, South, North), (13, West, East)])],
    [(20, North, [(24, North, South), (21, East, West)]), (17, East, [(21, North, South), (18, East, West), (13, South, North)]), (12, South, [(13, East, West), (8, South, North)])],
    [(21, North, [(25, North, South), (22, East, West), (20, West, East)]), (18, East, [(22, North, South), (19, East, West), (14, South, North)]), (13, South, [(14, East, West), (9, South, North), (12, West, East)]), (16, West, [(20, North, South), (12, South, North)])],
    [(22, North, [(26, North, South), (23, East, West), (21, West, East)]), (19, East, [(23, North, South), (15, South, North)]), (14, South, [(15, East, West), (10, South, North), (13, West, East)]), (17, West, [(21, North, South), (13, South, North), (16, West, East)])],
    [(23, North, [(27, North, South), (22, West, East)]), (15, South, [(11, South, North), (14, West, East)]), (18, West, [(22, North, South), (14, South, North), (17, West, East)])],
    [(24, North, [(28, North, South), (25, East, West)]), (21, East, [(25, North, South), (22, East, West), (17, South, North)]), (16, South, [(17, East, West), (12, South, North)])],
    [(25, North, [(29, North, South), (26, East, West), (24, West, East)]), (22, East, [(26, North, South), (23, East, West), (18, South, North)]), (17, South, [(18, East, West), (13, South, North), (16, West, East)]), (20, West, [(24, North, South), (16, South, North)])],
    [(26, North, [(30, North, South), (27, East, West), (25, West, East)]), (23, East, [(27, North, South), (19, South, North)]), (18, South, [(19, East, West), (14, South, North), (17, West, East)]), (21, West, [(25, North, South), (17, South, North), (20, West, East)])],
    [(27, North, [(31, North, South), (26, West, East)]), (19, South, [(15, South, North), (18, West, East)]), (22, West, [(26, North, South), (18, South, North), (21, West, East)])],
    [(28, North, [(29, East, West)]), (25, East, [(29, North, South), (26, East, West), (21, South, North)]), (20, South, [(21, East, West), (16, South, North)])],
    [(29, North, [(30, East, West), (28, West, East)]), (26, East, [(30, North, South), (27, East, West), (22, South, North)]), (21, South, [(22, East, West), (17, South, North), (20, West, East)]), (24, West, [(28, North, South), (20, South, North)])],
    [(30, North, [(31, East, West), (29, West, East)]), (27, East, [(31, North, South), (23, South, North)]), (22, South, [(23, East, West), (18, South, North), (21, West, East)]), (25, West, [(29, North, South), (21, South, North), (24, West, East)])],
    [(31, North, [(30, West, East)]), (23, South, [(19, South, North), (22, West, East)]), (26, West, [(30, North, South), (22, South, North), (25, West, East)])],
    [(29, East, [(30, East, West), (25, South, North)]), (24, South, [(25, East, West), (20, South, North)])],
    [(30, East, [(31, East, West), (26, South, North)]), (25, South, [(26, East, West), (21, South, North), (24, West, East)]), (28, West, [(24, South, North)])],
    [(31, East, [(27, South, North)]), (26, South, [(27, East, West), (22, South, North), (25, West, East)]), (29, West, [(25, South, North), (28, West, East)])],
    [(27, South, [(23, South, North), (26, West, East)]), (30, West, [(26, South, North), (29, West, East)])],
]


def edges_0(c, z, cp, zp, ready):
    if c[4] == cp:
        zn = z[4]
        if zp > zn:
            ready.append(0)
        elif zn > zp:
            ready.append(18)
    if c[1] == cp:
        zn = z[1]
        if zp > zn:
            ready.append(1)
        elif zn > zp:
            ready.append(7)


def edges_1(c, z, cp, zp, ready):
    if c[5] == cp:
        zn = z[5]
        if zp > zn:
            ready.append(4)
        elif zn > zp:
            ready.append(22)
    if c[2] == cp:
        zn = z[2]
        if zp > zn:
            ready.append(5)
        elif zn > zp:
            ready.append(11)
    if c[0] == cp:
        zn = z[0]
        if zp > zn:
            ready.append(7)
        elif zn > zp:
            ready.append(1)


def edges_2(c, z, cp, zp, ready):
    if c[6] == cp:
        zn = z[6]
        if zp > zn:
            ready.append(8)
        elif zn > zp:
            ready.append(26)
    if c[3] == cp:
        zn = z[3]
        if zp > zn:
            ready.append(9)
        elif zn > zp:
            ready.append(15)
    if c[1] == cp:
        zn = z[1]
        if zp > zn:
            ready.append(11)
        elif zn > zp:
            ready.append(5)


def edges_3(c, z, cp, zp, ready):
    if c[7] == cp:
        zn = z[7]
        if zp > zn:
            ready.append(12)
        elif zn > zp:
            ready.append(30)
    if c[2] == cp:
        zn = z[2]
        if zp > zn:
            ready.append(15)
        elif zn > zp:
            ready.append(9)


def edges_4(c, z, cp, zp, ready):
    if c[8] == cp:
        zn = z[8]
        if zp > zn:
            ready.append(16)
        elif zn > zp:
            ready.append(34)
    if c[5] == cp:
        zn = z[5]
        if zp > zn:
            ready.append(17)
        elif zn > zp:
            ready.append(23)
    if c[0] == cp:
        zn = z[0]
        if zp > zn:
            ready.append(18)
        elif zn > zp:
            ready.append(0)


def edges_5(c, z, cp, zp, ready):
    if c[9] == cp:
        zn = z[9]
        if zp > zn:
            ready.append(20)
        elif zn > zp:
            ready.append(38)
    if c[6] == cp:
        zn = z[6]
        if zp > zn:
            ready.append(21)
        elif zn > zp:
            ready.append(27)
    if c[1] == cp:
        zn = z[1]
        if zp > zn:
            ready.append(22)
        elif zn > zp:
            ready.append(4)
    if c[4] == cp:
        zn = z[4]
        if zp > zn:
            ready.append(23)
        elif zn > zp:
            ready.append(17)


def edges_6(c, z, cp, zp, ready):
    if c[10] == cp:
        zn = z[10]
        if zp > zn:
            ready.append(24)
        elif zn > zp:
            ready.append(42)
    if c[7] == cp:
        zn = z[7]
        if zp > zn:
            ready.append(25)
        elif zn > zp:
            ready.append(31)
    if c[2] == cp:
        zn = z[2]
        if zp > zn:
            ready.append(26)
        elif zn > zp:
            ready.append(8)
    if c[5] == cp:
        zn = z[5]
        if zp > zn:
            ready.append(27)
        elif zn > zp:
            ready.append(21)


def edges_7(c, z, cp, zp, ready):
    if c[11] == cp:
        zn = z[11]
        if zp > zn:
            ready.append(28)
        elif zn > zp:
            ready.append(46)
    if c[3] == cp:
        zn = z[3]
        if zp > zn:
            ready.append(30)
        elif zn > zp:
            ready.append(12)
    if c[6] == cp:
        zn = z[6]
        if zp > zn:
            ready.append(31)
        elif zn > zp:
            ready.append(25)


def edges_8(c, z, cp, zp, ready):
    if c[12] == cp:
        zn = z[12]
        if zp > zn:
            ready.append(32)
        elif zn > zp:
            ready.append(50)
    if c[9] == cp:
        zn = z[9]
        if zp > zn:
            ready.append(33)
        elif zn > zp:
            ready.append(39)
    if c[4] == cp:
        zn = z[4]
        if zp > zn:
            ready.append(34)
        elif zn > zp:
            ready.append(16)


def edges_9(c, z, cp, zp, ready):
    if c[13] == cp:
        zn = z[13]
        if zp > zn:
            ready.append(36)
        elif zn > zp:
            ready.append(54)
    if c[10] == cp:
        zn = z[10]
        if zp > zn:
            ready.append(37)
        elif zn > zp:
            ready.append(43)
    if c[5] == cp:
        zn = z[5]
        if zp > zn:
            ready.append(38)
        elif zn > zp:
            ready.append(20)
    if c[8] == cp:
        zn = z[8]
        if zp > zn:
            ready.append(39)
        elif zn > zp:
            ready.append(33)


def edges_10(c, z, cp, zp, ready):
    if c[14] == cp:
        zn = z[14]
        if zp > zn:
            ready.append(40)
        elif zn > zp:
            ready.append(58)
    if c[11] == cp:
        zn = z[11]
        if zp > zn:
            ready.append(41)
        elif zn > zp:
            ready.append(47)
    if c[6] == cp:
        zn = z[6]
        if zp > zn:
            ready.append(42)
        elif zn > zp:
            ready.append(24)
    if c[9] == cp:
        zn = z[9]
        if zp > zn:
            ready.append(43)
        elif zn > zp:
            ready.append(37)


def edges_11(c, z, cp, zp, ready):
    if c[15] == cp:
        zn = z[15]
        if zp > zn:
            ready.append(44)
        elif zn > zp:
            ready.append(62)
    if c[7] == cp:
        zn = z[7]
        if zp > zn:
            ready.append(46)
        elif zn > zp:
            ready.append(28)
    if c[10] == cp:
        zn = z[10]
        if zp > zn:
            ready.append(47)
        elif zn > zp:
            ready.append(41)


def edges_12(c, z, cp, zp, ready):
    if c[16] == cp:
        zn = z[16]
        if zp > zn:
            ready.append(48)
        elif zn > zp:
            ready.append(66)
    if c[13] == cp:
        zn = z[13]
        if zp > zn:
            ready.append(49)
        elif zn > zp:
            ready.append(55)
    if c[8] == cp:
        zn = z[8]
        if zp > zn:
            ready.append(50)
        elif zn > zp:
            ready.append(32)


def edges_13(c, z, cp, zp, ready):
    if c[17] == cp:
        zn = z[17]
        if zp > zn:
            ready.append(52)
        elif zn > zp:
            ready.append(70)
    if c[14] == cp:
        zn = z[14]
        if zp > zn:
            ready.append(53)
        elif zn > zp:
            ready.append(59)
    if c[9] == cp:
        zn = z[9]
        if zp > zn:
            ready.append(54)
        elif zn > zp:
            ready.append(36)
    if c[12] == cp:
        zn = z[12]
        if zp > zn:
            ready.append(55)
        elif zn > zp:
            ready.append(49)


def edges_14(c, z, cp, zp, ready):
    if c[18] == cp:
        zn = z[18]
        if zp > zn:
            ready.append(56)
        elif zn > zp:
            ready.append(74)
    if c[15] == cp:
        zn = z[15]
        if zp > zn:
            ready.append(57)
        elif zn > zp:
            ready.append(63)
    if c[10] == cp:
        zn = z[10]
        if zp > zn:
            ready.append(58)
        elif zn > zp:
            ready.append(40)
    if c[13] == cp:
        zn = z[13]
        if zp > zn:
            ready.append(59)
        elif zn > zp:
            ready.append(53)


def edges_15(c, z, cp, zp, ready):
    if c[19] == cp:
        zn = z[19]
        if zp > zn:
            ready.append(60)
        elif zn > zp:
            ready.append(78)
    if c[11] == cp:
        zn = z[11]
        if zp > zn:
            ready.append(62)
        elif zn > zp:
            ready.append(44)
    if c[14] == cp:
        zn = z[14]
        if zp > zn:
            ready.append(63)
        elif zn > zp:
            ready.append(57)


def edges_16(c, z, cp, zp, ready):
    if c[20] == cp:
        zn = z[20]
        if zp > zn:
            ready.append(64)
        elif zn > zp:
            ready.append(82)
    if c[17] == cp:
        zn = z[17]
        if zp > zn:
            ready.append(65)
        elif zn > zp:
            ready.append(71)
    if c[12] == cp:
        zn = z[12]
        if zp > zn:
            ready.append(66)
        elif zn > zp:
            ready.append(48)


def edges_17(c, z, cp, zp, ready):
    if c[21] == cp:
        zn = z[21]
        if zp > zn:
            ready.append(68)
        elif zn > zp:
            ready.append(86)
    if c[18] == cp:
        zn = z[18]
        if zp > zn:
            ready.append(69)
        elif zn > zp:
            ready.append(75)
    if c[13] == cp:
        zn = z[13]
        if zp > zn:
            ready.append(70)
        elif zn > zp:
            ready.append(52)
    if c[16] == cp:
        zn = z[16]
        if zp > zn:
            ready.append(71)
        elif zn > zp:
            ready.append(65)


def edges_18(c, z, cp, zp, ready):
    if c[22] == cp:
        zn = z[22]
        if zp > zn:
            ready.append(72)
        elif zn > zp:
            ready.append(90)
    if c[19] == cp:
        zn = z[19]
        if zp > zn:
            ready.append(73)
        elif zn > zp:
            ready.append(79)
    if c[14] == cp:
        zn = z[14]
        if zp > zn:
            ready.append(74)
        elif zn > zp:
            ready.append(56)
    if c[17] == cp:
        zn = z[17]
        if zp > zn:
            ready.append(75)
        elif zn > zp:
            ready.append(69)


def edges_19(c, z, cp, zp, ready):
    if c[23] == cp:
        zn = z[23]
        if zp > zn:
            ready.append(76)
        elif zn > zp:
            ready.append(94)
    if c[15] == cp:
        zn = z[15]
        if zp > zn:
            ready.append(78)
        elif zn > zp:
            ready.append(60)
    if c[18] == cp:
        zn = z[18]
        if zp > zn:
            ready.append(79)
        elif zn > zp:
            ready.append(73)


def edges_20(c, z, cp, zp, ready):
    if c[24] == cp:
        zn = z[24]
        if zp > zn:
            ready.append(80)
        elif zn > zp:
            ready.append(98)
    if c[21] == cp:
        zn = z[21]
        if zp > zn:
            ready.append(81)
        elif zn > zp:
            ready.append(87)
    if c[16] == cp:
        zn = z[16]
        if zp > zn:
            ready.append(82)
        elif zn > zp:
            ready.append(64)


def edges_21(c, z, cp, zp, ready):
    if c[25] == cp:
        zn = z[25]
        if zp > zn:
            ready.append(84)
        elif zn > zp:
            ready.append(102)
    if c[22] == cp:
        zn = z[22]
        if zp > zn:
            ready.append(85)
        elif zn > zp:
            ready.append(91)
    if c[17] == cp:
        zn = z[17]
        if zp > zn:
            ready.append(86)
        elif zn > zp:
            ready.append(68)
    if c[20] == cp:
        zn = z[20]
        if zp > zn:
            ready.append(87)
        elif zn > zp:
            ready.append(81)


def edges_22(c, z, cp, zp, ready):
    if c[26] == cp:
        zn = z[26]
        if zp > zn:
            ready.append(88)
        elif zn > zp:
            ready.append(106)
    if c[23] == cp:
        zn = z[23]
        if zp > zn:
            ready.append(89)
        elif zn > zp:
            ready.append(95)
    if c[18] == cp:
        zn = z[18]
        if zp > zn:
            ready.append(90)
        elif zn > zp:
            ready.append(72)
    if c[21] == cp:
        zn = z[21]
        if zp > zn:
            ready.append(91)
        elif zn > zp:
            ready.append(85)


def edges_23(c, z, cp, zp, ready):
    if c[27] == cp:
        zn = z[27]
        if zp > zn:
            ready.append(92)
        elif zn > zp:
            ready.append(110)
    if c[19] == cp:
        zn = z[19]
        if zp > zn:
            ready.append(94)
        elif zn > zp:
            ready.append(76)
    if c[22] == cp:
        zn = z[22]
        if zp > zn:
            ready.append(95)
        elif zn > zp:
            ready.append(89)


def edges_24(c, z, cp, zp, ready):
    if c[28] == cp:
        zn = z[28]
        if zp > zn:
            ready.append(96)
        elif zn > zp:
            ready.append(114)
    if c[25] == cp:
        zn = z[25]
        if zp > zn:
            ready.append(97)
        elif zn > zp:
            ready.append(103)
    if c[20] == cp:
        zn = z[20]
        if zp > zn:
            ready.append(98)
        elif zn > zp:
            ready.append(80)


def edges_25(c, z, cp, zp, ready):
    if c[29] == cp:
        zn = z[29]
        if zp > zn:
            ready.append(100)
        elif zn > zp:
            ready.append(118)
    if c[26] == cp:
        zn = z[26]
        if zp > zn:
            ready.append(101)
        elif zn > zp:
            ready.append(107)
    if c[21] == cp:
        zn = z[21]
        if zp > zn:
            ready.append(102)
        elif zn > zp:
            ready.append(84)
    if c[24] == cp:
        zn = z[24]
        if zp > zn:
            ready.append(103)
        elif zn > zp:
            ready.append(97)


def edges_26(c, z, cp, zp, ready):
    if c[30] == cp:
        zn = z[30]
        if zp > zn:
            ready.append(104)
        elif zn > zp:
            ready.append(122)
    if c[27] == cp:
        zn = z[27]
        if zp > zn:
            ready.append(105)
        elif zn > zp:
            ready.append(111)
    if c[22] == cp:
        zn = z[22]
        if zp > zn:
            ready.append(106)
        elif zn > zp:
            ready.append(88)
    if c[25] == cp:
        zn = z[25]
        if zp > zn:
            ready.append(107)
        elif zn > zp:
            ready.append(101)


def edges_27(c, z, cp, zp, ready):
    if c[31] == cp:
        zn = z[31]
        if zp > zn:
            ready.append(108)
        elif zn > zp:
            ready.append(126)
    if c[23] == cp:
        zn = z[23]
        if zp > zn:
            ready.append(110)
        elif zn > zp:
            ready.append(92)
    if c[26] == cp:
        zn = z[26]
        if zp > zn:
            ready.append(111)
        elif zn > zp:
            ready.append(105)


def edges_28(c, z, cp, zp, ready):
    if c[29] == cp:
        zn = z[29]
        if zp > zn:
            ready.append(113)
        elif zn > zp:
            ready.append(119)
    if c[24] == cp:
        zn = z[24]
        if zp > zn:
            ready.append(114)
        elif zn > zp:
            ready.append(96)


def edges_29(c, z, cp, zp, ready):
    if c[30] == cp:
        zn = z[30]
        if zp > zn:
            ready.append(117)
        elif zn > zp:
            ready.append(123)
    if c[25] == cp:
        zn = z[25]
        if zp > zn:
            ready.append(118)
        elif zn > zp:
            ready.append(100)
    if c[28] == cp:
        zn = z[28]
        if zp > zn:
            ready.append(119)
        elif zn > zp:
            ready.append(113)


def edges_30(c, z, cp, zp, ready):
    if c[31] == cp:
        zn = z[31]
        if zp > zn:
            ready.append(121)
        elif zn > zp:
            ready.append(127)
    if c[26] == cp:
        zn = z[26]
        if zp > zn:
            ready.append(122)
        elif zn > zp:
            ready.append(104)
    if c[29] == cp:
        zn = z[29]
        if zp > zn:
            ready.append(123)
        elif zn > zp:
            ready.append(117)


def edges_31(c, z, cp, zp, ready):
    if c[27] == cp:
        zn = z[27]
        if zp > zn:
            ready.append(126)
        elif zn > zp:
            ready.append(108)
    if c[30] == cp:
        zn = z[30]
        if zp > zn:
            ready.append(127)
        elif zn > zp:
            ready.append(121)


ADD_EDGES = [edges_0, edges_1, edges_2, edges_3, edges_4, edges_5, edges_6, edges_7, edges_8, edges_9, edges_10, edges_11, edges_12, edges_13, edges_14, edges_15, edges_16, edges_17, edges_18, edges_19, edges_20, edges_21, edges_22, edges_23, edges_24, edges_25, edges_26, edges_27, edges_28, edges_29, edges_30, edges_31]


def low_0(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[4]
    if zn < best_z:
        best_z = zn
        best_edge = 0
    zn = z[1]
    if zn < best_z:
        best_z = zn
        best_edge = 1
    return best_edge


def low_1(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[5]
    if zn < best_z:
        best_z = zn
        best_edge = 4
    zn = z[2]
    if zn < best_z:
        best_z = zn
        best_edge = 5
    zn = z[0]
    if zn < best_z:
        best_z = zn
        best_edge = 7
    return best_edge


def low_2(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[6]
    if zn < best_z:
        best_z = zn
        best_edge = 8
    zn = z[3]
    if zn < best_z:
        best_z = zn
        best_edge = 9
    zn = z[1]
    if zn < best_z:
        best_z = zn
        best_edge = 11
    return best_edge


def low_3(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[7]
    if zn < best_z:
        best_z = zn
        best_edge = 12
    zn = z[2]
    if zn < best_z:
        best_z = zn
        best_edge = 15
    return best_edge


def low_4(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[8]
    if zn < best_z:
        best_z = zn
        best_edge = 16
    zn = z[5]
    if zn < best_z:
        best_z = zn
        best_edge = 17
    zn = z[0]
    if zn < best_z:
        best_z = zn
        best_edge = 18
    return best_edge


def low_5(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[9]
    if zn < best_z:
        best_z = zn
        best_edge = 20
    zn = z[6]
    if zn < best_z:
        best_z = zn
        best_edge = 21
    zn = z[1]
    if zn < best_z:
        best_z = zn
        best_edge = 22
    zn = z[4]
    if zn < best_z:
        best_z = zn
        best_edge = 23
    return best_edge


def low_6(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[10]
    if zn < best_z:
        best_z = zn
        best_edge = 24
    zn = z[7]
    if zn < best_z:
        best_z = zn
        best_edge = 25
    zn = z[2]
    if zn < best_z:
        best_z = zn
        best_edge = 26
    zn = z[5]
    if zn < best_z:
        best_z = zn
        best_edge = 27
    return best_edge


def low_7(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[11]
    if zn < best_z:
        best_z = zn
        best_edge = 28
    zn = z[3]
    if zn < best_z:
        best_z = zn
        best_edge = 30
    zn = z[6]
    if zn < best_z:
        best_z = zn
        best_edge = 31
    return best_edge


def low_8(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[12]
    if zn < best_z:
        best_z = zn
        best_edge = 32
    zn = z[9]
    if zn < best_z:
        best_z = zn
        best_edge = 33
    zn = z[4]
    if zn < best_z:
        best_z = zn
        best_edge = 34
    return best_edge


def low_9(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[13]
    if zn < best_z:
        best_z = zn
        best_edge = 36
    zn = z[10]
    if zn < best_z:
        best_z = zn
        best_edge = 37
    zn = z[5]
    if zn < best_z:
        best_z = zn
        best_edge = 38
    zn = z[8]
    if zn < best_z:
        best_z = zn
        best_edge = 39
    return best_edge


def low_10(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[14]
    if zn < best_z:
        best_z = zn
        best_edge = 40
    zn = z[11]
    if zn < best_z:
        best_z = zn
        best_edge = 41
    zn = z[6]
    if zn < best_z:
        best_z = zn
        best_edge = 42
    zn = z[9]
    if zn < best_z:
        best_z = zn
        best_edge = 43
    return best_edge


def low_11(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[15]
    if zn < best_z:
        best_z = zn
        best_edge = 44
    zn = z[7]
    if zn < best_z:
        best_z = zn
        best_edge = 46
    zn = z[10]
    if zn < best_z:
        best_z = zn
        best_edge = 47
    return best_edge


def low_12(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[16]
    if zn < best_z:
        best_z = zn
        best_edge = 48
    zn = z[13]
    if zn < best_z:
        best_z = zn
        best_edge = 49
    zn = z[8]
    if zn < best_z:
        best_z = zn
        best_edge = 50
    return best_edge


def low_13(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[17]
    if zn < best_z:
        best_z = zn
        best_edge = 52
    zn = z[14]
    if zn < best_z:
        best_z = zn
        best_edge = 53
    zn = z[9]
    if zn < best_z:
        best_z = zn
        best_edge = 54
    zn = z[12]
    if zn < best_z:
        best_z = zn
        best_edge = 55
    return best_edge


def low_14(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[18]
    if zn < best_z:
        best_z = zn
        best_edge = 56
    zn = z[15]
    if zn < best_z:
        best_z = zn
        best_edge = 57
    zn = z[10]
    if zn < best_z:
        best_z = zn
        best_edge = 58
    zn = z[13]
    if zn < best_z:
        best_z = zn
        best_edge = 59
    return best_edge


def low_15(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[19]
    if zn < best_z:
        best_z = zn
        best_edge = 60
    zn = z[11]
    if zn < best_z:
        best_z = zn
        best_edge = 62
    zn = z[14]
    if zn < best_z:
        best_z = zn
        best_edge = 63
    return best_edge


def low_16(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[20]
    if zn < best_z:
        best_z = zn
        best_edge = 64
    zn = z[17]
    if zn < best_z:
        best_z = zn
        best_edge = 65
    zn = z[12]
    if zn < best_z:
        best_z = zn
        best_edge = 66
    return best_edge


def low_17(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[21]
    if zn < best_z:
        best_z = zn
        best_edge = 68
    zn = z[18]
    if zn < best_z:
        best_z = zn
        best_edge = 69
    zn = z[13]
    if zn < best_z:
        best_z = zn
        best_edge = 70
    zn = z[16]
    if zn < best_z:
        best_z = zn
        best_edge = 71
    return best_edge


def low_18(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[22]
    if zn < best_z:
        best_z = zn
        best_edge = 72
    zn = z[19]
    if zn < best_z:
        best_z = zn
        best_edge = 73
    zn = z[14]
    if zn < best_z:
        best_z = zn
        best_edge = 74
    zn = z[17]
    if zn < best_z:
        best_z = zn
        best_edge = 75
    return best_edge


def low_19(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[23]
    if zn < best_z:
        best_z = zn
        best_edge = 76
    zn = z[15]
    if zn < best_z:
        best_z = zn
        best_edge = 78
    zn = z[18]
    if zn < best_z:
        best_z = zn
        best_edge = 79
    return best_edge


def low_20(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[24]
    if zn < best_z:
        best_z = zn
        best_edge = 80
    zn = z[21]
    if zn < best_z:
        best_z = zn
        best_edge = 81
    zn = z[16]
    if zn < best_z:
        best_z = zn
        best_edge = 82
    return best_edge


def low_21(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[25]
    if zn < best_z:
        best_z = zn
        best_edge = 84
    zn = z[22]
    if zn < best_z:
        best_z = zn
        best_edge = 85
    zn = z[17]
    if zn < best_z:
        best_z = zn
        best_edge = 86
    zn = z[20]
    if zn < best_z:
        best_z = zn
        best_edge = 87
    return best_edge


def low_22(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[26]
    if zn < best_z:
        best_z = zn
        best_edge = 88
    zn = z[23]
    if zn < best_z:
        best_z = zn
        best_edge = 89
    zn = z[18]
    if zn < best_z:
        best_z = zn
        best_edge = 90
    zn = z[21]
    if zn < best_z:
        best_z = zn
        best_edge = 91
    return best_edge


def low_23(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[27]
    if zn < best_z:
        best_z = zn
        best_edge = 92
    zn = z[19]
    if zn < best_z:
        best_z = zn
        best_edge = 94
    zn = z[22]
    if zn < best_z:
        best_z = zn
        best_edge = 95
    return best_edge


def low_24(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[28]
    if zn < best_z:
        best_z = zn
        best_edge = 96
    zn = z[25]
    if zn < best_z:
        best_z = zn
        best_edge = 97
    zn = z[20]
    if zn < best_z:
        best_z = zn
        best_edge = 98
    return best_edge


def low_25(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[29]
    if zn < best_z:
        best_z = zn
        best_edge = 100
    zn = z[26]
    if zn < best_z:
        best_z = zn
        best_edge = 101
    zn = z[21]
    if zn < best_z:
        best_z = zn
        best_edge = 102
    zn = z[24]
    if zn < best_z:
        best_z = zn
        best_edge = 103
    return best_edge


def low_26(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[30]
    if zn < best_z:
        best_z = zn
        best_edge = 104
    zn = z[27]
    if zn < best_z:
        best_z = zn
        best_edge = 105
    zn = z[22]
    if zn < best_z:
        best_z = zn
        best_edge = 106
    zn = z[25]
    if zn < best_z:
        best_z = zn
        best_edge = 107
    return best_edge


def low_27(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[31]
    if zn < best_z:
        best_z = zn
        best_edge = 108
    zn = z[23]
    if zn < best_z:
        best_z = zn
        best_edge = 110
    zn = z[26]
    if zn < best_z:
        best_z = zn
        best_edge = 111
    return best_edge


def low_28(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[29]
    if zn < best_z:
        best_z = zn
        best_edge = 113
    zn = z[24]
    if zn < best_z:
        best_z = zn
        best_edge = 114
    return best_edge


def low_29(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[30]
    if zn < best_z:
        best_z = zn
        best_edge = 117
    zn = z[25]
    if zn < best_z:
        best_z = zn
        best_edge = 118
    zn = z[28]
    if zn < best_z:
        best_z = zn
        best_edge = 119
    return best_edge


def low_30(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[31]
    if zn < best_z:
        best_z = zn
        best_edge = 121
    zn = z[26]
    if zn < best_z:
        best_z = zn
        best_edge = 122
    zn = z[29]
    if zn < best_z:
        best_z = zn
        best_edge = 123
    return best_edge


def low_31(z, zu):
    best_z = zu
    best_edge = -1
    zn = z[27]
    if zn < best_z:
        best_z = zn
        best_edge = 126
    zn = z[30]
    if zn < best_z:
        best_z = zn
        best_edge = 127
    return best_edge


LOW = [low_0, low_1, low_2, low_3, low_4, low_5, low_6, low_7, low_8, low_9, low_10, low_11, low_12, low_13, low_14, low_15, low_16, low_17, low_18, low_19, low_20, low_21, low_22, low_23, low_24, low_25, low_26, low_27, low_28, low_29, low_30, low_31]


if __name__ == "__main__":
    lb_mushrooms()
