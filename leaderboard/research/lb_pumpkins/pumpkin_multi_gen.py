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
        # 闭环末步可能经过一个中间格，由表中第二个方向补齐；偶数块无额外步。
        steps = [(d, 'None', (j + 1) % len(points)) for j, d in enumerate(rotation)]
        if len(end) == 2:
            steps[-1] = (end[0], end[1], 0)
        assert len(end) <= 2
        lines.append(f'P{i} = {points}')
        if size != 7:
            lines.append(f'S{i} = ' + unpack(f'({a}, {j})' for a, _, j in steps))
        else:
            lines.append(f'S{i} = ' + unpack(f'({a}, {b}, {j})' for a, b, j in steps))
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
        lines.append(f'D{i} = ' + unpack(str(tuple(len(row[j]) for j in range(len(points)))) for row in paths))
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
    lines.append('ROUTES = ' + unpack(f'(P{i}, S{i}, R{i}, H{i}, V{i}, W{i}, D{i})' for i in range(len(shapes))))
    return '\n'.join(lines)


ENTRY = """def lb_pumpkins():
    set_world_size(32)
    clear()
    dispatch(0, len(JOBS))
"""

CONSTANTS = """WATER_RESERVE = 32
FORCE_LIMIT = 2"""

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


def get_w():
    t = get_time()
    if t >= 68:
        return 0.72
    if t >= 30:
        return 0.50
    return 0.25


def work(job):
    x, y, s, own_id, aux_id = job
    own = ROUTES[own_id]
    aux = ROUTES[aux_id]
    points = own[0]
    x0, y0 = points[0]
    walk_to(x + x0, y + y0)
    pos = 0
    cold = True
    w = get_w()
    entry = FIRST[own_id // 2][y0]
    child = spawn_drone(assist, entry - x0, aux, aux[2][entry + s * y0], True, w, s, own[2], False)
    while True:
        pos = half(own, pos, cold, w, s, child)
        if pos >= 0 and not has_finished(child):
            cross_help(aux[2], points, pos, s, East, West, 1)
        right = wait_for(child)
        if pos < 0 or not right or num_items(Items.Pumpkin) >= TARGET:
            return
        cx, cy = points[pos]
        w = get_w()
        entry = FIRST[own_id // 2][cy]
        child = spawn_drone(assist, entry - cx, aux, aux[2][entry + s * cy], False, w, s, own[2], True)
        harvest()
        cold = False


def assist(distance, route, pos, cold, w, s, other_rank, wait_harv):
    while distance:
        move(East)
        distance -= 1
    if wait_harv:
        while get_entity_type() == PUMPKIN:
            pass
    pos = half(route, pos, cold, w, s, None)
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
    if water < w and num_items(Items.Water) >= WATER_RESERVE:
        use_item(Items.Water)


def wet_tail():
    water = get_water()
    if water < 0.92:
        stock = num_items(Items.Water)
        if water < 0.48 and stock >= 64:
            use_item(Items.Water, 2)
        elif stock >= WATER_RESERVE:
            use_item(Items.Water)


def half(route, pos, cold, w, s, child):
    points, steps, rank, paths, nearby, warm, dist = route
    n = len(points)
    wave_t0 = get_time()
    due = {}
    pending = []
    if s != 7:
        if cold:
            for i in range(n):
                till()
                plant(PUMPKIN)
                step, pos = steps[pos]
                move(step)
        else:
            for i in range(n // 4):
                pos = warm[pos]()
            if n == 18:
                plant(PUMPKIN)
                step, pos = steps[pos]
                move(step)
                plant(PUMPKIN)
                step, pos = steps[pos]
                move(step)
        for i in range(n):
            if not can_harvest():
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                if get_water() < w and num_items(Items.Water) >= WATER_RESERVE:
                    use_item(Items.Water)
                due[pos] = True
                pending.append(pos)
            step, pos = steps[pos]
            move(step)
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
                if get_water() < w and num_items(Items.Water) >= WATER_RESERVE:
                    use_item(Items.Water)
                due[pos] = True
                pending.append(pos)
            step, extra, pos = steps[pos]
            move(step)
            if extra:
                move(extra)
    return finish(pos, pending, due, paths, dist, w, s, child, wave_t0)


def finish(pos, pending, due, paths, dist, w, s, child, wave_t0):
    active = len(due)
    checks = 0
    while active:
        if get_time() >= 320 and checks == 0 and num_items(Items.Pumpkin) >= TARGET:
            return -1
        checks = (checks + 1) % 12
        if active == 1:
            target = pending[0]
            approach, near, look = paths[pos][target]
            if approach:
                JUMPS[approach]()
            pos = near
            if look:
                key = measure()
                if key != None and key == measure(look):
                    return pos
                move(look)
                pos = target
            return settle_last(pos, w, s, child, wave_t0)
        todo = {}
        for c in pending:
            todo[c] = True
        rest = []
        while todo:
            if len(todo) == 1:
                for target in todo:
                    break
            else:
                row = dist[pos]
                best = 100
                for c in todo:
                    sc = row[c]
                    if sc < best:
                        best = sc
                        target = c
            todo.pop(target)
            approach, near, look = paths[pos][target]
            if approach:
                JUMPS[approach]()
            pos = near
            if look:
                key = measure()
                if key != None and key == measure(look):
                    due.pop(target)
                    active -= 1
                    continue
                move(look)
                pos = target
            if active == 1:
                return settle_last(target, w, s, child, wave_t0)
            if can_harvest():
                due.pop(target)
                active -= 1
                continue
            if get_entity_type() == DEAD:
                plant(PUMPKIN)
                if active <= 2:
                    wet_tail()
                else:
                    wet(w)
            rest.append(target)
        pending = rest
    return pos


def settle_last(pos, w, s, child, wave_t0):
    doses = 0
    next_dose = get_time()
    stopped = 0
    late = 4.4
    if s == 6:
        late = 2.6
    elif s == 7:
        late = 3.5
    while not can_harvest():
        if doses == 0 and stopped == 0:
            wet_tail()
        if get_entity_type() == DEAD:
            plant(PUMPKIN)
            wet_tail()
            next_dose = get_time()
        now = get_time()
        if doses < FORCE_LIMIT and now >= next_dose:
            on_crit = False
            reserve = 16
            if child != None:
                if has_finished(child):
                    on_crit = True
                    reserve = 8
            elif now - wave_t0 >= late:
                on_crit = True
                reserve = 12
                if s != 8:
                    reserve = 20
            if on_crit and num_items(Items.Pumpkin) < 199500000:
                if num_items(Items.Fertilizer) >= reserve:
                    if use_item(Items.Fertilizer):
                        doses += 1
                    next_dose = get_time() + 0.06
                else:
                    next_dose = now + 0.25
        stopped += 1
        if stopped == 96:
            if get_time() >= 320 and num_items(Items.Pumpkin) >= TARGET:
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
