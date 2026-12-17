"""生成单机向日葵的 8×8 环绕移动、64 格循环后继与近邻表。"""


SIZE = 8
AREA = SIZE * SIZE
BOOT_STRIDE = 2 * SIZE
MARKER = "#@sun_route_tables"


def route_axis(delta, positive, negative):
    if delta <= SIZE // 2:
        return [positive] * delta
    return [negative] * (SIZE - delta)


def torus_dist(a, b):
    dx = (b % SIZE - a % SIZE) % SIZE
    if dx > SIZE // 2:
        dx = SIZE - dx
    dy = (b // SIZE - a // SIZE) % SIZE
    if dy > SIZE // 2:
        dy = SIZE - dy
    return dx + dy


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

    sweep = []
    for x in range(SIZE):
        rows = range(SIZE) if x % 2 == 0 else range(SIZE - 1, -1, -1)
        sweep.extend(y * SIZE + x for y in rows)
    sweep_idx = [0] * AREA
    for i, pos in enumerate(sweep):
        sweep_idx[pos] = i

    next_pos = [0] * AREA
    for i, pos in enumerate(sweep):
        next_pos[pos] = sweep[(i + 1) % AREA]

    # 首电前只查相对偏移。留出列间空位，使横纵偏移可唯一解码。
    slots = [y * BOOT_STRIDE + x for y in range(SIZE) for x in range(SIZE)]
    span = slots[-1]
    boot_route_ids = []
    for delta in range(-span, span + 1):
        dx = (delta + SIZE - 1) % BOOT_STRIDE - (SIZE - 1)
        dy = (delta - dx) // BOOT_STRIDE
        boot_route_ids.append(dx % SIZE * SIZE + dy % SIZE)

    near_tbl = []
    for pos in range(AREA):
        others = [q for q in range(AREA) if q != pos and torus_dist(pos, q) <= 3]
        others.sort(key=lambda q: (torus_dist(pos, q), sweep_idx[q]))
        near_tbl.append(others)

    lines.extend((f"SUN_SWEEP = {sweep}", f"SUN_SLOT = {slots}"))
    lines.append("SUN_BOOT_ROUTE = [" + ", ".join(f"sun_move_{index}" for index in boot_route_ids) + "]")
    lines.append(f"SUN_BOOT_DIST = {[len(routes[index]) for index in boot_route_ids]}")
    lines.extend(("", "", "def sunflower_tables():"))

    # 通电后按 y * 8 + x 直接查表，行是起点，列是终点。
    route_ids = []
    for start in range(AREA):
        row = []
        for target in range(AREA):
            dx = (target % SIZE - start % SIZE) % SIZE
            dy = (target // SIZE - start // SIZE) % SIZE
            row.append(dx * SIZE + dy)
        route_ids.append(row)
    lines.append("    routes = [")
    for row in route_ids:
        lines.append("        [" + ", ".join(f"sun_move_{index}" for index in row) + "],")
    lines.extend(("    ]", "", "    distances = ["))
    for row in route_ids:
        lines.append(f"        {[len(routes[index]) for index in row]},")
    lines.extend(("    ]", "", f"    next_pos = {next_pos}", "", "    near = ["))
    for row in near_tbl:
        lines.append(f"        {row},")
    lines.extend(("    ]", "    return routes, distances, next_pos, near"))
    return source.replace(MARKER, "\n".join(lines))
