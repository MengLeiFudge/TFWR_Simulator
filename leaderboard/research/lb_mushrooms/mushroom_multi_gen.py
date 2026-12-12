"""生成蘑菇多机的分区、揭盖路线与邻接探测。"""

from itertools import product

WIDTH = 4
HEIGHT = 8
SIZE = 32
CELLS = range(WIDTH * HEIGHT)
OUTSIDE = len(CELLS)
DIRECTIONS = ("North", "East", "South", "West")
STEPS = ((0, 1), (1, 0), (0, -1), (-1, 0))
MARKER = "#@mushroom_tables"
# 二叉树右侧先派工，较远的区块优先出发。
BLOCKS = (
    (0, 0), (4, 0), (28, 0), (0, 8), (0, 24), (8, 0), (24, 0), (4, 8),
    (28, 8), (4, 24), (28, 24), (12, 0), (20, 0), (8, 8), (24, 8), (8, 24),
    (16, 16), (12, 16), (20, 16), (16, 8), (16, 24), (12, 8), (20, 8), (12, 24),
    (20, 24), (8, 16), (24, 16), (16, 0), (4, 16), (28, 16), (0, 16), (24, 24),
)


def neighbors(cell):
    x, y = cell % WIDTH, cell // WIDTH
    return tuple((y + dy) * WIDTH + x + dx if 0 <= x + dx < WIDTH and 0 <= y + dy < HEIGHT
                 else OUTSIDE for dx, dy in STEPS)


def edge(cell, direction):
    return cell * len(DIRECTIONS) + direction


def reverse(direction):
    return (direction + 2) % len(DIRECTIONS)


def table(name, rows):
    return "\n".join([f"{name} = [", *(f"    [{', '.join(map(str, row))}]," for row in rows), "]"])


def world_delta(value):
    return value if value <= SIZE // 2 else value - SIZE


def entry(bx, by):
    high_x = abs(world_delta(bx + 2)) < abs(world_delta(bx + 1))
    high_y = abs(world_delta(by + HEIGHT - 1)) < abs(world_delta(by))
    return bx + 1 + high_x, by + (HEIGHT - 1) * high_y, int(high_x) + 2 * int(high_y)


def spines():
    cells = []
    routes = []
    sides = []
    for high_y, high_x in product((False, True), repeat=2):
        x1, x2 = (2, 1) if high_x else (1, 2)
        rows = list(reversed(range(HEIGHT)) if high_y else range(HEIGHT))
        forward, backward = ("South", "North") if high_y else ("North", "South")
        turn = "West" if high_x else "East"
        cells.append([y * WIDTH + x1 for y in rows] + [y * WIDTH + x2 for y in reversed(rows)])
        routes.append([forward] * (HEIGHT - 1) + [turn] + [backward] * (HEIGHT - 1))
        sides.append(("East", "West") if high_x else ("West", "East"))
    orientations = [entry(x, y)[2] for x, y in BLOCKS]
    return "\n".join((table("U_CELLS", cells), table("U_DIRS", routes), table("U_SIDES", sides),
                      f"U_ORIENTATION = {orientations}"))


def geometry():
    adjacent = [neighbors(cell) for cell in CELLS]
    lines = [f"N{i} = {list(row)}" for i, row in enumerate(zip(*adjacent))]
    lines.append(f"EDGE_SRC = {[a for a in CELLS for _ in DIRECTIONS]}")
    lines.append(f"EDGE_DST = {[b for row in adjacent for b in row]}")
    lines.append(f"EDGE_DIR = [{', '.join(DIRECTIONS * len(CELLS))}]")
    lines.append("OPPOSITE = (South, West, North, East)")
    return "\n".join(lines)


def route(name, dx, dy):
    steps = ["East" if dx > 0 else "West"] * abs(dx) + ["North" if dy > 0 else "South"] * abs(dy)
    body = [f"    move({direction})" for direction in steps] or ["    return"]
    return "\n".join((f"def {name}():", *body))


def routes():
    def local_name(dx, dy):
        return f"route_{dx + WIDTH - 1}_{dy + HEIGHT - 1}"

    functions = [route(local_name(dx, dy), dx, dy)
                 for dx, dy in product(range(1 - WIDTH, WIDTH), range(1 - HEIGHT, HEIGHT))]
    for i, (bx, by) in enumerate(BLOCKS):
        x, y, _ = entry(bx, by)
        functions.append(route(f"world_{i}", world_delta(x), world_delta(y)))
    deltas = [[(b % WIDTH - a % WIDTH, b // WIDTH - a // WIDTH) for b in CELLS] for a in CELLS]
    return "\n\n\n".join((*functions, table("MOVE_ROUTE", [[local_name(*d) for d in row] for row in deltas]),
                           table("DIST", [[abs(dx) + abs(dy) for dx, dy in row] for row in deltas]),
                           "MOVE_WORLD = [" + ", ".join(f"world_{i}" for i in range(len(BLOCKS))) + "]"))


def direct_body(a):
    lines = ["    reverse_edge = -1"]
    for i, b in enumerate(neighbors(a)):
        if b != OUTSIDE:
            lines.extend((f"    if c[{b}] == cu:", f"        zn = z[{b}]", "        if zn < zu:",
                          f"            return {edge(a, i)}", "        if reverse_edge == -1 and zn > zu:",
                          f"            reverse_edge = {-2 - edge(b, reverse(i))}"))
    return [*lines, "    return reverse_edge"]


def bridge_paths():
    rows = []
    for a in CELLS:
        row = []
        for i, m in enumerate(neighbors(a)):
            if m == OUTSIDE:
                continue
            connections = [f"({w}, {DIRECTIONS[j]}, {DIRECTIONS[reverse(j)]})"
                           for j, w in enumerate(neighbors(m)) if w not in (a, OUTSIDE)]
            row.append(f"({m}, {DIRECTIONS[i]}, [{', '.join(connections)}])")
        rows.append(row)
    return table("BRIDGE_PATHS", rows)


def edges_body(a):
    lines = []
    for i, b in enumerate(neighbors(a)):
        if b != OUTSIDE:
            lines.extend((f"    if c[{b}] == cp:", f"        zn = z[{b}]", "        if zp > zn:",
                          f"            ready.append({edge(a, i)})", "        elif zn > zp:",
                          f"            ready.append({edge(b, reverse(i))})"))
    return lines


def low_body(a):
    lines = ["    best_z = zu", "    best_edge = -1"]
    for i, b in enumerate(neighbors(a)):
        if b != OUTSIDE:
            lines.extend((f"    zn = z[{b}]", "    if zn < best_z:", "        best_z = zn",
                          f"        best_edge = {edge(a, i)}"))
    return [*lines, "    return best_edge"]


def per_cell(name, lookup, arguments, body):
    functions = ["\n".join((f"def {name}_{a}({arguments}):", *body(a))) for a in CELLS]
    lookup_table = f"{lookup} = [" + ", ".join(f"{name}_{a}" for a in CELLS) + "]"
    return "\n\n\n".join((*functions, lookup_table))


def generate(params, source):
    if params or source is None or source.splitlines().count(MARKER) != 1:
        raise ValueError("蘑菇多机母版须有唯一的生成标记，配方参数须为空")
    blocks = [spines(), geometry(), routes(),
              per_cell("direct", "DIRECT", "c, z, cu, zu", direct_body), bridge_paths(),
              per_cell("edges", "ADD_EDGES", "c, z, cp, zp, ready", edges_body),
              per_cell("low", "LOW", "z, zu", low_body)]
    return source.replace(MARKER, "\n\n\n".join(blocks))
