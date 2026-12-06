from __builtins__ import *

# 石英生成在第 3、4、6 号岩层的竖针里（z -48~-79 与 -96~-111，-80~-95 为空层）。
# 定位沿用已验证的三点三维距离解算：prospect_quartz() 返回最近石英的直线距离，各锚点用实际
# 高度读平方距离，再解 x/z 一次式求整数根，命中当前列就按解出的深度下挖，未命中就退回本列。
# 分区深钻：机位按格点铺满可用区域，每台无人机负责一列。
QUARTZ_Z_TOP = -48
QUARTZ_Z_BOTTOM = -112
QUARTZ_STEP_LIMIT = 118
QUARTZ_PROBE_IRON = 6
QUARTZ_ESCAPE_IRON = 9


def quartz():
    set_world_size(0)
    clear()
    if num_items(Items.Iron) < QUARTZ_PROBE_IRON:
        quick_print("石英勘探需要铁，停止开采。")
        return
    size = get_world_size()
    workers = quartz_workers(size)
    while True:
        before = num_items(Items.Quartz)
        clear()
        starts = quartz_starts(workers, size)
        handles = []
        for i in range(1, workers):
            handle = spawn_drone(quartz_worker, starts[i])
            if handle == None:
                continue
            handles.append(handle)
        ok = quartz_worker(starts[0])
        for i in range(len(handles)):
            if not wait_for(handles[i]):
                ok = False
        quick_print("quartz_round", ok, num_items(Items.Quartz) - before, get_time(), num_items(Items.Quartz))
        if not ok:
            return False
        if num_items(Items.Quartz) <= before:
            quick_print("石英深钻无产出，停止：本层未命中矿脉。", size, workers)
            return False


def quartz_workers(size):
    workers = max_drones()
    # 每个机位占一列独立矿脉通道，列数上限为 size²。
    if workers > size * size:
        workers = size * size
    return workers


# 按可用机位取铺满全图的格点，间距 = size / ceil(sqrt(workers))，每台机一个物理分区。
def quartz_starts(workers, size):
    side = 1
    while side * side < workers:
        side += 1
    step = size // side
    if step < 1:
        step = 1
    starts = []
    for i in range(workers):
        sx = (i % side) * step + step // 2
        sy = (i // side) * step + step // 2
        if sx >= size:
            sx = size - 1
        if sy >= size:
            sy = size - 1
        starts.append((sx, sy))
    return starts


def quartz_worker(start):
    change_hat(Hats.Mining_Hat)
    size = get_world_size()
    if not quartz_move_to(start[0], start[1], size):
        return False
    spheres = []
    tried = {}
    just_mined = False
    escapes = 0
    step = 0
    while step < QUARTZ_STEP_LIMIT:
        if not quartz_dig_to(QUARTZ_Z_TOP):
            quick_print("石英深钻停止：无法挖到石英层。", get_pos_x(), get_pos_y(), get_pos_z())
            return False
        adj = quartz_check_adj(size)
        if adj != None:
            if not quartz_move_to(adj[0], adj[1], size):
                return False
            if not quartz_mine_col():
                quick_print("石英深钻停止：挖掘失败。", get_pos_x(), get_pos_y(), get_pos_z())
                return False
            just_mined = True
            escapes = 0
            continue
        before_z = get_pos_z()
        if before_z <= QUARTZ_Z_BOTTOM:
            return True
        if num_items(Items.Iron) < QUARTZ_PROBE_IRON:
            quick_print("石英定位缺铁，停止：需至少", QUARTZ_PROBE_IRON, "铁。", num_items(Items.Iron))
            return False
        x0 = get_pos_x()
        y0 = get_pos_y()
        z0 = get_pos_z()
        d0 = prospect_quartz()
        if d0 == None:
            if not quartz_dig_to(QUARTZ_Z_BOTTOM):
                quick_print("石英深钻停止：挖到层底失败。", get_pos_x(), get_pos_y(), get_pos_z())
                return False
            return True
        r0 = (d0 * d0 + 0.5) // 1
        spheres.append((x0, y0, z0, r0))
        target3 = None
        if just_mined and r0 <= 2:
            target3 = quartz_track_shift(x0, y0, z0, r0, size, spheres)
            just_mined = False
        if target3 == None:
            res = quartz_triangulate(x0, y0, z0, r0, size, spheres, tried, escapes < 2)
            if res == None:
                target3 = None
            elif res[0] == -1:
                escapes += 1
                if not quartz_move_to(res[1], res[2], size):
                    return False
                just_mined = False
                continue
            else:
                target3 = res
        if target3 == None:
            if not quartz_dig_to(get_pos_z() - 4):
                quick_print("石英深钻停止：定位失败后无法继续下挖。", get_pos_x(), get_pos_y(), get_pos_z())
                return False
            step += 4
            continue
        escapes = 0
        tx, ty, tz = target3
        if tx != get_pos_x() or ty != get_pos_y():
            # 只能借塌方打开的相邻格换列；换不成就留在本列，靠本列石英推进。
            if not quartz_move_to(tx, ty, size):
                tried[(tx, ty)] = get_pos_z()
        found = False
        for _ in range(64):
            if get_ground_type() == Grounds.Quartz:
                if not dig():
                    quick_print("石英深钻停止：挖掘失败。", get_pos_x(), get_pos_y(), get_pos_z())
                    return False
                found = True
                continue
            if found or get_pos_z() < tz:
                break
            if not dig():
                quick_print("石英深钻停止：挖掘失败。", get_pos_x(), get_pos_y(), get_pos_z())
                return False
            step += 1
        if found:
            just_mined = True
        else:
            tried[(tx, ty)] = get_pos_z()
            just_mined = False
        if get_pos_z() <= QUARTZ_Z_BOTTOM:
            return True
    return True


def quartz_check_adj(size):
    x = get_pos_x()
    y = get_pos_y()
    if x + 1 < size and get_ground_type(East) == Grounds.Quartz:
        return (x + 1, y, get_pos_z(East))
    if x > 0 and get_ground_type(West) == Grounds.Quartz:
        return (x - 1, y, get_pos_z(West))
    if y + 1 < size and get_ground_type(North) == Grounds.Quartz:
        return (x, y + 1, get_pos_z(North))
    if y > 0 and get_ground_type(South) == Grounds.Quartz:
        return (x, y - 1, get_pos_z(South))
    return None


def quartz_mine_col():
    for _ in range(52):
        if get_ground_type() != Grounds.Quartz:
            return True
        if not dig():
            return False
    return True


# 采完一针后，用相邻同深探点锁定下一针所在列。
def quartz_track_shift(x0, y0, z0, r0, size, spheres):
    # 只处理已验证的距离 1 情形：相邻同深探点直接锁定下一针所在列；其余交回三角定位。
    if r0 != 1:
        return None
    step = 1
    near_r = 1
    far_r = 4
    if x0 + step < size:
        dx_dir = East
        back_x = West
        nx = x0 + step
        ox = x0 - step
    else:
        dx_dir = West
        back_x = East
        nx = x0 - step
        ox = x0 + step
    if not move(dx_dir):
        return None
    if get_ground_type() == Grounds.Quartz:
        return (nx, y0, get_pos_z())
    z1 = get_pos_z()
    if num_items(Items.Iron) < 1:
        return None
    d1 = prospect_quartz()
    if d1 == None:
        return None
    r1 = (d1 * d1 + 0.5) // 1
    spheres.append((nx, y0, z1, r1))
    dz1 = z0 - z1
    if r1 <= dz1 * dz1:
        return (nx, y0, z0)
    if ox >= 0 and ox < size and (r1 == far_r + dz1 * dz1 or r1 == far_r):
        return (ox, y0, z0)
    if not move(back_x):
        return None
    if y0 + step < size:
        dy_dir = North
        ny = y0 + step
        oy = y0 - step
    else:
        dy_dir = South
        ny = y0 - step
        oy = y0 + step
    if not move(dy_dir):
        return None
    if get_ground_type() == Grounds.Quartz:
        return (x0, ny, get_pos_z())
    z2 = get_pos_z()
    if num_items(Items.Iron) < 1:
        return None
    d2 = prospect_quartz()
    if d2 == None:
        return None
    r2 = (d2 * d2 + 0.5) // 1
    spheres.append((x0, ny, z2, r2))
    dz2 = z0 - z2
    if r2 <= dz2 * dz2:
        return (x0, ny, z0)
    if oy >= 0 and oy < size and (r2 == far_r + dz2 * dz2 or r2 == far_r):
        return (x0, oy, z0)
    return (x0, y0, z0 - 1)


# 四锚点组合求解：先试 L 形闭式解，失败再退到 Voronoi 挪格或球面枚举。
def quartz_triangulate(x0, y0, z0, r0, size, spheres, tried, allow_escape):
    if x0 + 1 < size:
        nx1 = x0 + 1
        dx_dir = East
        back_x = West
    else:
        nx1 = x0 - 1
        dx_dir = West
        back_x = East
    if y0 + 1 < size:
        ny2 = y0 + 1
        dy_dir = North
    else:
        ny2 = y0 - 1
        dy_dir = South
    if not move(dx_dir):
        return None
    if get_ground_type() == Grounds.Quartz:
        return (nx1, y0, get_pos_z())
    z1 = get_pos_z()
    if num_items(Items.Iron) < QUARTZ_PROBE_IRON:
        return None
    d1 = prospect_quartz()
    if d1 == None:
        return None
    r1 = (d1 * d1 + 0.5) // 1
    spheres.append((nx1, y0, z1, r1))
    if not move(back_x):
        return None
    if not move(dy_dir):
        return None
    if get_ground_type() == Grounds.Quartz:
        return (x0, ny2, get_pos_z())
    z2 = get_pos_z()
    if num_items(Items.Iron) < QUARTZ_PROBE_IRON - 1:
        return None
    d2 = prospect_quartz()
    if d2 == None:
        return None
    r2 = (d2 * d2 + 0.5) // 1
    spheres.append((x0, ny2, z2, r2))
    p = quartz_solve_l_shape(x0, y0, z0, r0, nx1, z1, r1, ny2, z2, r2, size, tried)
    if p != None:
        return p
    if not move(dx_dir):
        return None
    z3 = get_pos_z()
    if num_items(Items.Iron) < 1:
        return None
    d3 = prospect_quartz()
    if d3 == None:
        return None
    r3 = (d3 * d3 + 0.5) // 1
    spheres.append((nx1, ny2, z3, r3))
    p = quartz_solve_l_shape(nx1, ny2, z3, r3, x0, z2, r2, y0, z1, r1, size, tried)
    if p != None:
        return p
    p = quartz_solve_l_shape(nx1, y0, z1, r1, x0, z0, r0, ny2, z3, r3, size, tried)
    if p != None:
        return p
    p = quartz_solve_l_shape(x0, ny2, z2, r2, nx1, z3, r3, y0, z0, r0, size, tried)
    if p != None:
        return p
    if allow_escape and num_items(Items.Iron) >= QUARTZ_ESCAPE_IRON:
        return quartz_voronoi_escape(x0, y0, r0, nx1, y0, r1, x0, ny2, r2, nx1, ny2, r3, size)
    return quartz_fallback_sphere(x0, y0, z0, r0, nx1, y0, z1, r1, x0, ny2, z2, r2, nx1, ny2, z3, r3, size, spheres, tried)


def quartz_voronoi_escape(x0, y0, r0, x1, y1, r1, x2, y2, r2, x3, y3, r3, size):
    bx = x0
    by = y0
    br = r0
    if r1 < br:
        bx = x1
        by = y1
        br = r1
    if r2 < br:
        bx = x2
        by = y2
        br = r2
    if r3 < br:
        bx = x3
        by = y3
        br = r3
    if bx == x0 and x0 != x1:
        tx = bx + (x0 - x1)
    else:
        tx = bx + (x1 - x0)
    if by == y0 and y0 != y2:
        ty = by + (y0 - y2)
    else:
        ty = by + (y2 - y0)
    if tx < 0:
        tx = 0
    if tx >= size:
        tx = size - 1
    if ty < 0:
        ty = 0
    if ty >= size:
        ty = size - 1
    if tx == x0 and ty == y0:
        tx = bx
        ty = by
    return (-1, tx, ty)


# 枚举石英带内的整数候选，先按 r0 球面裁剪，再用其余锚点与挖空记录筛掉矛盾解。
def quartz_fallback_sphere(x0, y0, z0, r0, x1, y1, z1, r1, x2, y2, z2, r2, x3, y3, z3, r3, size, spheres, tried):
    best = None
    best_score = 100000000
    n_sp = len(spheres)
    start_sp = n_sp - 8
    if start_sp < 0:
        start_sp = 0
    for x in range(size):
        dx = x - x0
        dx2 = dx * dx
        if dx2 > r0:
            continue
        for y in range(size):
            dy = y - y0
            sq = r0 - dx2 - dy * dy
            if sq < 0:
                continue
            dz = (sq ** 0.5 + 0.5) // 1
            if dz * dz != sq:
                continue
            for z in [z0 - dz, z0 + dz]:
                if z > QUARTZ_Z_TOP or z < QUARTZ_Z_BOTTOM:
                    continue
                if (x, y) in tried and z > tried[(x, y)]:
                    continue
                valid = True
                for i in range(start_sp, n_sp):
                    sx, sy, sz, sr = spheres[i]
                    if (x - sx) ** 2 + (y - sy) ** 2 + (z - sz) ** 2 < sr:
                        valid = False
                        break
                if not valid:
                    continue
                score = (x - x1) ** 2 + (y - y1) ** 2 + (z - z1) ** 2 - r1
                score += (x - x2) ** 2 + (y - y2) ** 2 + (z - z2) ** 2 - r2
                score += (x - x3) ** 2 + (y - y3) ** 2 + (z - z3) ** 2 - r3
                if score < best_score:
                    best_score = score
                    best = (x, y, z)
    return best


# L 形三点闭式解：把 x、y 写成深度 z 的一次式，在石英带内找满足三维距离平方的整数根。
def quartz_solve_l_shape(x0, y0, z0, r0, x1, z1, r1, y2, z2, r2, size, tried):
    dx1 = x1 - x0
    dy2 = y2 - y0
    sx_sum = x0 + x1
    sy_sum = y0 + y2
    drx = r0 - r1
    dry = r0 - r2
    if z0 <= QUARTZ_Z_TOP and z1 <= QUARTZ_Z_TOP and z2 <= QUARTZ_Z_TOP:
        nx2 = sx_sum + dx1 * drx
        if nx2 % 2 == 0:
            x = nx2 // 2
            if x >= 0 and x < size:
                ny2 = sy_sum + dy2 * dry
                if ny2 % 2 == 0:
                    y = ny2 // 2
                    if y >= 0 and y < size:
                        if (x - x0) ** 2 + (y - y0) ** 2 == r0:
                            if not ((x, y) in tried and z0 > tried[(x, y)]):
                                return (x, y, z0)
    z0_sq = z0 * z0
    bx2 = sx_sum + dx1 * (drx - z0_sq + z1 * z1)
    if bx2 % 2 != 0:
        return None
    by2 = sy_sum + dy2 * (dry - z0_sq + z2 * z2)
    if by2 % 2 != 0:
        return None
    bx = bx2 // 2
    by = by2 // 2
    mx = dx1 * (z0 - z1)
    my = dy2 * (z0 - z2)
    if mx == 0 and my == 0:
        if bx < 0 or bx >= size or by < 0 or by >= size:
            return None
        sq = r0 - (bx - x0) ** 2 - (by - y0) ** 2
        if sq < 0:
            return None
        dz = (sq ** 0.5 + 0.5) // 1
        if dz * dz != sq:
            return None
        for z in [z0 - dz, z0 + dz]:
            if z <= QUARTZ_Z_TOP and z >= QUARTZ_Z_BOTTOM:
                if not ((bx, by) in tried and z > tried[(bx, by)]):
                    return (bx, by, z)
        return None
    for z in range(QUARTZ_Z_TOP, QUARTZ_Z_BOTTOM - 1, -1):
        x = bx + mx * z
        if x < 0 or x >= size:
            continue
        y = by + my * z
        if y < 0 or y >= size:
            continue
        if (x - x0) ** 2 + (y - y0) ** 2 + (z - z0) ** 2 == r0:
            if not ((x, y) in tried and z > tried[(x, y)]):
                return (x, y, z)
    return None


def quartz_dig_to(depth):
    for _ in range(120):
        if get_pos_z() <= depth:
            return True
        if not dig():
            return False
    return get_pos_z() <= depth


# 只走已塌开或已挖通的方向；走不通就返回 False，让调用方留在本列继续。
def quartz_move_to(tx, ty, size):
    cx = get_pos_x()
    cy = get_pos_y()
    dx = (tx - cx) % size
    direction = East
    if dx > size // 2:
        direction = West
        dx = size - dx
    for _ in range(dx):
        if not move(direction):
            return False
    dy = (ty - cy) % size
    direction = North
    if dy > size // 2:
        direction = South
        dy = size - dy
    for _ in range(dy):
        if not move(direction):
            return False
    return True


if __name__ == "__main__":
    quartz()
