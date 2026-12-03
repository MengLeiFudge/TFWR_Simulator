"""Generate closed paired routes and compile moves for the multiplayer pumpkin board."""

import ast
from collections import deque
from itertools import pairwise

WORLD = 32
DIRECTIONS = ((1, 0, 'East'), (0, 1, 'North'), (-1, 0, 'West'), (0, -1, 'South'))
STEP = {(0, 1): 'North', (1, 0): 'East', (0, -1): 'South', (-1, 0): 'West'}


def cycle(width, height):
    """Use a return column on even rectangles and a short closing path on the odd half."""
    if height % 2 and not width % 2:
        return [(y, x) for x, y in cycle(height, width)]
    if height % 2:
        return [(x, y) for y in range(height)
                for x in (range(width) if y % 2 == 0 else range(width - 1, -1, -1))]
    points = [(0, y) for y in range(height)]
    for offset, y in enumerate(range(height - 1, -1, -1)):
        xs = range(1, width) if offset % 2 == 0 else range(width - 1, 0, -1)
        points.extend((x, y) for x in xs)
    return points


def direction(dx, dy):
    if dx > 0:
        return 'East'
    if dx < 0:
        return 'West'
    if dy > 0:
        return 'North'
    return 'South'


def compact_path(cells):
    start = min(cells)
    edges = {cell: [near for dx, dy, _ in DIRECTIONS
                    if (near := (cell[0] + dx, cell[1] + dy)) in cells] for cell in cells}
    path = [start]
    seen = {start}
    attempts = 0
    close = 1 + len(cells) % 2
    def search(cell):
        nonlocal attempts
        attempts += 1
        if attempts > 20_000:
            return False
        if len(path) == len(cells):
            return abs(cell[0] - start[0]) + abs(cell[1] - start[1]) <= close
        candidates = sorted((other for other in edges[cell] if other not in seen),
                            key=lambda other: sum(n not in seen for n in edges[other]))
        for other in candidates:
            seen.add(other)
            path.append(other)
            if search(other):
                return True
            path.pop()
            seen.remove(other)
        return False
    if not search(start):
        raise ValueError('南瓜半区闭环搜索没有在预算内完成')
    return path


def checked_blocks(blocks):
    occupied = {}
    for index, (x, y, size) in enumerate(blocks):
        cells = {(cx, cy) for cx in range(x, x + size) for cy in range(y, y + size)}
        if size not in (6, 7, 8) or any(cell in occupied or not (0 <= cell[0] < WORLD and 0 <= cell[1] < WORLD) for cell in cells):
            raise ValueError(f'南瓜分区重叠或越界：{x}, {y}, {size}')
        occupied.update(dict.fromkeys(cells, index))
    # Any larger cross-block square also contains a mixed 2×2.
    for x in range(WORLD - 1):
        for y in range(WORLD - 1):
            owners = {occupied.get((x + dx, y + dy)) for dx in range(2) for dy in range(2)}
            if None not in owners and len(owners) > 1:
                raise ValueError(f'南瓜可能跨分区合并：{x}, {y}')
    if len(blocks) != WORLD // 2:
        raise ValueError('多机南瓜需要 16 个双机分区')
    return blocks


def route_data(size, lane):
    width = (size + lane) // 2
    if size != 7:
        points = cycle(width, size)
        if lane:
            return [(x + size // 2, y) for x, y in points]
        return [(width - 1 - x, y) for x, y in points]
    cells = {(x, y) for x in range(size) for y in range(size)}
    left = {(x, y) for x, y in cells if x < 3 or x == 3 and y < 3}
    return compact_path(cells - left if lane else left)


def neighbors(points):
    indices = {point: i for i, point in enumerate(points)}
    return [{indices[x + dx, y + dy]: step for (dx, dy), step in STEP.items()
             if (x + dx, y + dy) in indices} for x, y in points]


def shortest(edges, start):
    paths = {start: ()}
    queue = deque([start])
    while queue:
        here = queue.popleft()
        for nxt, d in edges[here].items():
            if nxt not in paths:
                paths[nxt] = (*paths[here], (nxt, d))
                queue.append(nxt)
    assert len(paths) == len(edges)
    return paths


def unpack(seq):
    return '(' + ''.join(f'{entry}, ' for entry in seq) + ')'


def compile_routes(sizes):
    shapes = [(size, route_data(size, lane)) for size in sizes for lane in (0, 1)]
    lines = []
    jumps = {}
    for i, (size, shape) in enumerate(shapes):
        points = tuple(shape)
        edges = neighbors(points)
        paths = [shortest(edges, start) for start in range(len(points))]
        rotation = [direction(b[0] - a[0], b[1] - a[1]) for a, b in pairwise(points)]
        end = tuple(d for _, d in paths[-1][0])
        rotation.append(end[0])
        # 闭环末步可能经过一个中间格，由表中第二个方向补齐。
        steps = [(d, 'None', (j + 1) % len(points)) for j, d in enumerate(rotation)]
        if len(end) == 2:
            steps[-1] = (end[0], end[1], 0)
        assert len(end) <= 2
        lines.extend([f'P{i} = {points}', f'S{i} = ' + unpack(f'({a}, {b}, {j})' for a, b, j in steps)])
        rank = tuple(points.index((x, y)) if (x, y) in points else -1 for y in range(size) for x in range(size))
        lines.append(f'R{i} = {rank}')
        rows = []
        for start, path_row in enumerate(paths):
            row = []
            for end_index in range(len(points)):
                path = path_row[end_index]
                pre = tuple(d for _, d in path[:-1])
                jid = jumps.setdefault(pre, len(jumps))
                near = path[-2][0] if len(path) >= 2 else start
                final = path[-1][1] if path else 'None'
                row.append(f'({jid}, {near}, {final})')
            rows.append(unpack(row))
        lines.append(f'H{i} = ' + unpack(rows))
        lines.append(f'V{i} = ' + unpack(unpack(f'({other}, {d})' for other, d in links.items()) for links in edges))
        # 每个落点可直接执行接下来的四次种植和移动。
        for j, _ in enumerate(points):
            lines.append(f'def sow_{i}_{j}():')
            current = j
            for _ in range(4):
                a, b, current = steps[current]
                lines.extend(['    plant(PUMPKIN)', f'    move({a})'])
                if b != 'None':
                    lines.append(f'    move({b})')
            lines.extend([f'    return {current}', ''])
        lines.append(f'W{i} = ' + unpack(f'sow_{i}_{j}' for j in range(len(points))))
    for path, i in jumps.items():
        lines.append(f'def jump_{i}():')
        lines.extend(f'    move({d})' for d in path)
        if not path:
            lines.append('    return')
    lines.append('JUMPS = ' + unpack(f'jump_{i}' for i in range(len(jumps))))
    lines.append('ROUTES = ' + unpack(f'(P{i}, S{i}, R{i}, H{i}, V{i}, W{i})' for i in range(len(shapes))))
    return '\n'.join(lines)


ENTRY = """def lb_pumpkins():
    set_world_size(32)
    clear()
    dispatch(0, len(JOBS))
"""

CONSTANTS = """SINGLE = 99
BULK = False
WATER_RESERVE = 32
FORCE_LIMIT = 2
FORCE_COUNT = 2
FERT_RESERVE = 32"""

BODY = '''
PUMPKIN = Entities.Pumpkin
DEAD = Entities.Dead_Pumpkin
TARGET = 200000000


def dispatch(lo, hi):
    if hi - lo == 1:
        work(JOBS[lo])
        return
    mid = (lo + hi) // 2
    child = spawn_drone(dispatch, mid, hi)
    dispatch(lo, mid)
    wait_for(child)


def cross_help(other_rank, points, pos, size, look, back, dx):
    x, y = points[pos]
    x += dx
    if x >= 0 and x < size and other_rank[x + size * y] >= 0:
        if get_entity_type(look) == DEAD:
            move(look)
            plant(PUMPKIN)
            move(back)


def work(job):
    x, y, s, own_id, aux_id = job
    own = ROUTES[own_id]
    aux = ROUTES[aux_id]
    points, steps, rank, paths, nearby, warm = own
    x0, y0 = points[0]
    walk_to(x + x0, y + y0)
    pos = 0
    cold = True
    while num_items(Items.Pumpkin) < TARGET:
        cx, cy = points[pos]
        w = 0.4
        if get_time() >= 90:
            w = 0.75
        entry = FIRST[own_id // 2][cy]
        child = spawn_drone(assist, entry - cx, aux, aux[2][entry + s * cy], cold, w, s, rank)
        pos = half(own, pos, cold, w, s)
        if pos >= 0 and not has_finished(child):
            cross_help(aux[2], points, pos, s, East, West, 1)
        right = wait_for(child)
        if pos < 0 or not right or num_items(Items.Pumpkin) >= TARGET:
            return
        harvest()
        cold = False


def assist(distance, route, pos, cold, w, s, other_rank):
    while distance:
        move(East)
        distance -= 1
    pos = half(route, pos, cold, w, s)
    if pos >= 0:
        cross_help(other_rank, route[0], pos, s, West, East, -1)
        return True
    return False


def walk_to(x, y):
    dx = (x - get_pos_x()) % 32
    dy = (y - get_pos_y()) % 32
    if dx > 16:
        for i in range(32 - dx):
            move(West)
    else:
        for i in range(dx):
            move(East)
    if dy > 16:
        for i in range(32 - dy):
            move(South)
    else:
        for i in range(dy):
            move(North)


def wet(w):
    water = get_water()
    if water < w:
        if BULK and water <= w - 0.23 and num_items(Items.Water) >= 64:
            use_item(Items.Water, 2)
            water += 0.5
        elif num_items(Items.Water) >= WATER_RESERVE:
            use_item(Items.Water)
            water += 0.25
    return min(water, 1)


def best_due(w):
    water = wet(w)
    return get_time() + 3.81 / (1 + 2.7 * water)


def place_stamped(w):
    plant(PUMPKIN)
    return best_due(w)


def half(route, pos, cold, w, s):
    points, steps, rank, paths, nearby, warm = route
    n = len(points)
    due = {}
    pending = []
    if s >= SINGLE:
        for i in range(n):
            if cold:
                till()
            due[pos] = place_stamped(w)
            pending.append(pos)
            now = get_time()
            for peer, look in nearby[pos]:
                if peer in due and due[peer] <= now:
                    if get_entity_type(look) == PUMPKIN:
                        due.pop(peer)
            step, extra, pos = steps[pos]
            move(step)
            if extra:
                move(extra)
    else:
        if cold:
            for i in range(n):
                till()
                plant(PUMPKIN)
                step, extra, pos = steps[pos]
                move(step)
                if extra:
                    move(extra)
        else:
            for i in range(n // 4):
                pos = warm[pos]()
            for i in range(n % 4):
                plant(PUMPKIN)
                step, extra, pos = steps[pos]
                move(step)
                if extra:
                    move(extra)
        for i in range(n):
            if not can_harvest():
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                due[pos] = best_due(w)
                pending.append(pos)
            step, extra, pos = steps[pos]
            move(step)
            if extra:
                move(extra)
    return finish(pos, pending, due, paths, w)


def finish(pos, pending, due, paths, w):
    doses = 0
    active = len(due)
    checks = 0
    fertilizer = True
    while active:
        if checks == 0 and num_items(Items.Pumpkin) >= TARGET:
            return -1
        checks = (checks + 1) % 12
        rest = []
        for target in pending:
            approach, near, look = paths[pos][target]
            if approach:
                JUMPS[approach]()
            pos = near
            if look:
                t = get_time()
                key = measure()
                if key != None and key == measure(look):
                    due.pop(target)
                    active -= 1
                    continue
                move(look)
                pos = target
            if active == 1:
                return settle_last(target, w, doses)
            if can_harvest():
                due.pop(target)
                active -= 1
                continue
            if get_entity_type() == DEAD:
                due[target] = place_stamped(w)
            if fertilizer and active <= FORCE_COUNT and doses < FORCE_LIMIT:
                if num_items(Items.Fertilizer) >= FERT_RESERVE:
                    if num_items(Items.Pumpkin) < 199500000 and use_item(Items.Fertilizer):
                        doses += 1
                        if can_harvest():
                            due.pop(target)
                            active -= 1
                            continue
                        if get_entity_type() == DEAD:
                            due[target] = place_stamped(w)
                else:
                    fertilizer = False
            rest.append(target)
        pending = rest
    return pos


def settle_last(pos, w, doses):
    until = get_time() + 0.12
    stopped = 0
    while not can_harvest():
        if get_entity_type() == DEAD:
            plant(PUMPKIN)
            wet(w)
            until = get_time() + 0.12
        if doses < FORCE_LIMIT and get_time() >= until:
            if num_items(Items.Fertilizer) >= FERT_RESERVE and num_items(Items.Pumpkin) < 199500000:
                if use_item(Items.Fertilizer):
                    doses += 1
            else:
                doses = FORCE_LIMIT
            until = get_time() + 0.12
        stopped += 1
        if stopped == 96:
            if num_items(Items.Pumpkin) >= TARGET:
                return -1
            stopped = 0
    return pos


if __name__ == "__main__":
    lb_pumpkins()
'''


def generate(params, template):
    if template is not None or set(params) != {'blocks', 'time'}:
        raise ValueError('多机南瓜配方要求分区坐标和时间注记')
    blocks = checked_blocks(tuple(map(tuple, params['blocks'])))
    sizes = sorted({size for _, _, size in blocks})
    ids = {size: i for i, size in enumerate(sizes)}
    jobs = tuple((x, y, size, 2 * ids[size], 2 * ids[size] + 1) for x, y, size in blocks)
    first = []
    for size in sizes:
        right = route_data(size, 1)
        first.append(tuple(min(x for x, y in right if y == row) for row in range(size)))
    source = '\n'.join([
        'from __builtins__ import *', f'# 完整轮时间：{params["time"]}。', '', ENTRY,
        f'JOBS = {jobs}', f'FIRST = {tuple(first)}', CONSTANTS, compile_routes(sizes), BODY,
    ])
    if sum(1 for _ in ast.walk(ast.parse(source))) >= 95_000:
        raise ValueError('多机南瓜生成物须低于 95,000 个 CPython AST 节点')
    return source
