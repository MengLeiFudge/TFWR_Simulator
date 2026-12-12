"""展开蘑菇单机的 8×8 邻接探测、就绪边和环绕路线。"""

SIZE = 8
CELLS = range(SIZE * SIZE)
DIRECTIONS = ("North", "East", "South", "West")
STEPS = ((0, 1), (1, 0), (0, -1), (-1, 0))
MARKER = "#@mushroom_tables"
SPINE = (0, 1, 2, 3, 4, 5, 6, 7, 15, 23, 31, 30, 29, 28, 27, 26, 25, 24,
         32, 40, 48, 49, 50, 51, 52, 53, 54, 55)


def neighbors(cell):
    x, y = cell % SIZE, cell // SIZE
    return tuple(((y + dy) % SIZE) * SIZE + (x + dx) % SIZE for dx, dy in STEPS)


def edge(cell, direction):
    return cell * len(DIRECTIONS) + direction


def reverse(direction):
    return (direction + 2) % len(DIRECTIONS)


def table(name, rows):
    return [f"{name} = [", *(f"    [{', '.join(map(str, row))}]," for row in rows), "]"]


def geometry():
    adjacent = [neighbors(cell) for cell in CELLS]
    lines = [f"N{i} = {list(row)}" for i, row in enumerate(zip(*adjacent))]
    spine_dirs = [DIRECTIONS[adjacent[a].index(b)] for a, b in zip(SPINE, SPINE[1:])]
    lines.extend((f"SPINE_CELLS = {list(SPINE)}", f"SPINE_DIRS = [{', '.join(spine_dirs)}]"))

    remaining = set(CELLS) - set(SPINE)
    reads = []
    for cell in SPINE:
        row = []
        for (dx, dy), direction in zip(STEPS, DIRECTIONS):
            x, y = cell % SIZE + dx, cell // SIZE + dy
            neighbor = y * SIZE + x
            # 游戏移动会环绕，挖掘造成的塌落以田地边界为止。
            if 0 <= x < SIZE and 0 <= y < SIZE and neighbor in remaining:
                row.append(f"({neighbor}, {direction})")
                remaining.remove(neighbor)
        reads.append(row)
    if remaining:
        raise ValueError(f"脊线遗漏读格 {sorted(remaining)}")
    lines.extend(table("SPINE_READS", reads))
    lines.append(f"EMPTY_COLORS = {[-1 for _ in CELLS]}")
    lines.append(f"EDGE_SRC = {[a for a in CELLS for _ in DIRECTIONS]}")
    lines.append(f"EDGE_DST = {[b for row in adjacent for b in row]}")
    lines.append(f"EDGE_DIR = [{', '.join(DIRECTIONS * len(CELLS))}]")
    lines.append("OPPOSITE = (South, West, North, East)")
    return "\n".join(lines)


def move_axis(delta, positive, negative):
    if delta <= SIZE // 2:
        return [positive] * delta
    return [negative] * (SIZE - delta)


def routes():
    functions = []
    lengths = {}
    for dx in range(SIZE):
        for dy in range(SIZE):
            steps = move_axis(dx, "East", "West") + move_axis(dy, "North", "South")
            lengths[dx, dy] = len(steps)
            body = [f"    move({direction})" for direction in steps] or ["    return"]
            functions.append("\n".join([f"def route_{dx}_{dy}():", *body]))
    routes_by_cell = []
    distances_by_cell = []
    for a in CELLS:
        deltas = [((b % SIZE - a % SIZE) % SIZE, (b // SIZE - a // SIZE) % SIZE) for b in CELLS]
        routes_by_cell.append([f"route_{dx}_{dy}" for dx, dy in deltas])
        distances_by_cell.append([lengths[delta] for delta in deltas])
    return "\n\n\n".join([*functions, "\n".join(table("MOVE_ROUTE", routes_by_cell)),
                           "\n".join(table("DIST", distances_by_cell))])


def direct_body(a):
    lines = ["    reverse_edge = -1"]
    for i, b in enumerate(neighbors(a)):
        lines.extend((f"    if c[{b}] == cu:", f"        zn = z[{b}]", "        if zn < zu:",
                      f"            return {edge(a, i)}", "        if reverse_edge == -1 and zn > zu:",
                      f"            reverse_edge = {-2 - edge(b, reverse(i))}"))
    return [*lines, "    return reverse_edge"]


def bridge_body(a):
    lines = ["    fusion = None"]
    for i, m in enumerate(neighbors(a)):
        lines.extend((f"    zm = z[{m}]", "    if zm < zu:"))
        for j, w in enumerate(neighbors(m)):
            if w == a:
                continue
            d = DIRECTIONS[i]
            lines.extend((f"        if c[{w}] == cu:", f"            zw = z[{w}]", "            if zw <= zm:",
                          f"                return (False, {m}, {w}, {d}, {DIRECTIONS[j]})",
                          "            if fusion == None and zw >= zm + 2:",
                          f"                fusion = (True, {m}, {w}, {d}, {DIRECTIONS[reverse(j)]})"))
    return [*lines, "    return fusion"]


def edges_body(a):
    lines = []
    for i, b in enumerate(neighbors(a)):
        lines.extend((f"    if c[{b}] == cp:", f"        zn = z[{b}]", "        if zp > zn:",
                      f"            ready.append({edge(a, i)})", "        elif zn > zp:",
                      f"            ready.append({edge(b, reverse(i))})"))
    return lines


def stack_body(a):
    lines = ["    best_z = zu", "    best_edge = -1"]
    for i, b in enumerate(neighbors(a)):
        lines.extend((f"    zn = z[{b}]", "    if zn < best_z:", "        best_z = zn",
                      f"        best_edge = {edge(a, i)}"))
    return [*lines, "    return best_edge"]


def per_cell(name, lookup, arguments, body):
    functions = ["\n".join((f"def {name}_{a}({arguments}):", *body(a))) for a in CELLS]
    lookup_table = f"{lookup} = [" + ", ".join(f"{name}_{a}" for a in CELLS) + "]"
    return "\n\n\n".join((*functions, lookup_table))


def generate(params, source):
    if params or source is None or source.splitlines().count(MARKER) != 1:
        raise ValueError("蘑菇单机母版须有唯一的生成标记，配方参数须为空")
    blocks = [geometry(), routes(),
              per_cell("direct", "DIRECT", "c, z, cu, zu", direct_body),
              per_cell("bridge", "BRIDGE", "c, z, cu, zu", bridge_body),
              per_cell("edges", "ADD_EDGES", "c, z, cp, zp, ready", edges_body),
              per_cell("stack", "STACK", "z, zu", stack_body)]
    return source.replace(MARKER, "\n\n\n".join(blocks))
