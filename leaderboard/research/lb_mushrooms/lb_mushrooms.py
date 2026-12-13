from __builtins__ import *
# 完整轮时间：实机 1:47.207（2026-12-13，68 轮，请求 633）。原版随机模拟 1:46.739（24 轮）。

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


#@mushroom_tables


if __name__ == "__main__":
    lb_mushrooms()
