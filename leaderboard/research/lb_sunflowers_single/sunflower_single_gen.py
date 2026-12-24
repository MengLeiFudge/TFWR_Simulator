"""生成单机向日葵的 8×8 1D 槽位环绕表、紧凑冷启路径、64 格循环后继与内联步移近邻函数。"""


SIZE = 8
AREA = SIZE * SIZE
STRIDE = 2 * SIZE
SLOT_MAX = (SIZE - 1) * STRIDE + SIZE
MARKER = "#@sun_route_tables"


def to_slot(x, y):
    return y * STRIDE + x


def route_axis(delta, positive, negative):
    if delta <= SIZE // 2:
        return [positive] * delta
    return [negative] * (SIZE - delta)


def build_compact_boot_xy():
    """前 10 格组成紧凑 3×4 螺旋（末格 (1,2) 到前 10 格均距 1.50），后 54 格单步覆满全图。"""
    p_tight = [
        (0, 0), (0, 1), (0, 2), (0, 3), (1, 3),
        (2, 3), (2, 2), (2, 1), (1, 1), (1, 2),
    ]
    rem = (
        [(1, 0), (2, 0)]
        + [(3, y) for y in range(SIZE)]
        + [(4, y) for y in range(SIZE - 1, -1, -1)]
        + [(5, y) for y in range(SIZE)]
        + [(6, y) for y in range(SIZE - 1, -1, -1)]
        + [(7, y) for y in range(SIZE)]
        + [(0, y) for y in range(SIZE - 1, 3, -1)]
        + [(1, y) for y in range(4, SIZE)]
        + [(2, y) for y in range(SIZE - 1, 3, -1)]
    )
    return p_tight + rem


def step_direction(ax, ay, bx, by):
    dx = (bx - ax) % SIZE
    dy = (by - ay) % SIZE
    if dx == 1 and dy == 0:
        return "East"
    if dx == SIZE - 1 and dy == 0:
        return "West"
    if dx == 0 and dy == 1:
        return "North"
    if dx == 0 and dy == SIZE - 1:
        return "South"
    return "South"


def generate(params, source):
    if params or source is None or source.splitlines().count(MARKER) != 1:
        raise ValueError("单机向日葵母版须有唯一的路径表标记，配方参数须为空")

    routes = []
    lines = []
    for dx in range(SIZE):
        for dy in range(SIZE):
            route = route_axis(dx, "East", "West") + route_axis(dy, "North", "South")
            index = len(routes)
            routes.append(route)
            lines.append(f"def sun_move_{index}():")
            if route:
                lines.extend(f"    move({step})" for step in route)
            else:
                lines.append("    return")
            lines.extend(("", ""))

    # 1D 相对偏移表（下标 dst - cur + 119，共 239 项），免去 64×64 二维大表构造费。
    route_ids_1d = []
    dists_1d = []
    for delta in range(-119, 120):
        dx = (delta + SIZE - 1) % STRIDE - (SIZE - 1)
        dy = (delta - dx) // STRIDE
        rid = (dx % SIZE) * SIZE + (dy % SIZE)
        route_ids_1d.append(rid)
        dists_1d.append(len(routes[rid]))

    # 稳态蛇形环（槽位坐标）及单步方向表。
    sweep_std = []
    for x in range(SIZE):
        rows = range(SIZE) if x % 2 == 0 else range(SIZE - 1, -1, -1)
        sweep_std.extend(to_slot(x, y) for y in rows)
    next_pos = [0] * SLOT_MAX
    sweep_idx = [0] * SLOT_MAX
    step_dir = ["North"] * SLOT_MAX
    for i, s in enumerate(sweep_std):
        nxt = sweep_std[(i + 1) % AREA]
        next_pos[s] = nxt
        sweep_idx[s] = i
        step_dir[s] = step_direction(s % STRIDE, s // STRIDE, nxt % STRIDE, nxt // STRIDE)

    # 紧凑冷启路径及单步方向表。
    boot_xy = build_compact_boot_xy()
    boot_sweep = [to_slot(x, y) for x, y in boot_xy]
    boot_dirs = [
        step_direction(boot_xy[i][0], boot_xy[i][1], boot_xy[i + 1][0], boot_xy[i + 1][1])
        for i in range(AREA - 1)
    ]

    # 64 格静态内联步移近邻函数（收割半径 <= 3，补种半径 <= 2，按 (距离, qx, qy) 排序）。
    valid_slots = [to_slot(x, y) for y in range(SIZE) for x in range(SIZE)]
    go_near_names = ["sun_move_0"] * SLOT_MAX
    go_near_ripe_names = ["sun_move_0"] * SLOT_MAX
    rp_near_names = ["sun_move_0"] * SLOT_MAX
    for s in valid_slots:
        sx = s % STRIDE
        sy = s // STRIDE
        others = []
        for q in valid_slots:
            if q == s:
                continue
            qx = q % STRIDE
            qy = q // STRIDE
            dx = (qx - sx) % SIZE
            adx = min(dx, SIZE - dx)
            dy = (qy - sy) % SIZE
            ady = min(dy, SIZE - dy)
            if adx + ady <= 3:
                others.append((adx + ady, qx, qy, q, dx, dy))
        others.sort()

        gn_name = f"gn_{s}"
        go_near_names[s] = gn_name
        lines.append(f"def {gn_name}(positions):")
        for _, _, _, q, dx, dy in others:
            steps = route_axis(dx, "East", "West") + route_axis(dy, "North", "South")
            lines.append(f"    if {q} in positions:")
            lines.extend(f"        move({st})" for st in steps)
            lines.append(f"        return {q}")
        lines.extend(("    return -1", ""))

        gnr_name = f"gnr_{s}"
        go_near_ripe_names[s] = gnr_name
        lines.append(f"def {gnr_name}(positions, ready, now):")
        for _, _, _, q, dx, dy in others:
            steps = route_axis(dx, "East", "West") + route_axis(dy, "North", "South")
            lines.append(f"    if {q} in positions:")
            lines.append(f"        if ready[{q}] <= now:")
            lines.extend(f"            move({st})" for st in steps)
            lines.append(f"            return {q}")
        lines.extend(("    return -1", ""))

        rp_name = f"rp_{s}"
        rp_near_names[s] = rp_name
        lines.append(f"def {rp_name}(free):")
        for dist, _, _, q, dx, dy in others:
            if dist <= 2:
                steps = route_axis(dx, "East", "West") + route_axis(dy, "North", "South")
                lines.append(f"    if free[{q}]:")
                lines.extend(f"        move({st})" for st in steps)
                lines.append(f"        return {q}")
        lines.extend(("    return -1", ""))

    lines.append(f"SUN_BOOT_SWEEP = {boot_sweep}")
    lines.append("SUN_BOOT_DIRS = [" + ", ".join(boot_dirs) + "]")
    lines.extend(("", "def sunflower_tables():"))
    lines.append("    route1d = (" + ", ".join(f"sun_move_{i}" for i in route_ids_1d) + ",)")
    lines.append("    dist1d = (" + ", ".join(str(x) for x in dists_1d) + ",)")
    lines.append("    next_pos = (" + ", ".join(str(x) for x in next_pos) + ",)")
    lines.append("    go_near = (" + ", ".join(go_near_names) + ",)")
    lines.append("    go_near_ripe = (" + ", ".join(go_near_ripe_names) + ",)")
    lines.append("    rp_near = (" + ", ".join(rp_near_names) + ",)")
    lines.append("    return route1d, dist1d, next_pos, go_near, go_near_ripe, rp_near")
    return source.replace(MARKER, "\n".join(lines))
