"""生成 32 机紧凑分区木头榜的固定路线与伴生派发。"""
from builtins import abs, enumerate, int, len, list, range, set, sorted, str, tuple
from functools import lru_cache
from itertools import product
import re

SIZE = 32
LATTICE = ((6, 2), (2, 6))
CORES = ((0, 0), (1, -1), (1, 1), (-1, -1), (-1, 1), (2, 0), (0, -2), (0, 2), (-2, 0), (2, -2), (2, 2), (-2, -2))
GRASS = ((3, -1), (3, 1), (1, -3), (1, 3), (-3, 0), (0, 3))
KINDS = ('Grass', 'Bush', 'Carrot')
CARDINAL = ((1, 0), (-1, 0), (0, 1), (0, -1))
CELL_FIELDS = re.compile(r'\b(wish|entity|growing|dirty|soil)\b')
Cell = tuple[int, int]


def shift(cell: Cell, delta: Cell) -> Cell:
    x, y = cell
    dx, dy = delta
    return (x + dx) % SIZE, (y + dy) % SIZE


def distances(a: Cell, b: Cell) -> Cell:
    half = SIZE // 2
    dx = (b[0] - a[0] + half) % SIZE - half
    dy = (b[1] - a[1] + half) % SIZE - half
    return dx, dy


def distance(a: Cell, b: Cell) -> int:
    dx, dy = distances(a, b)
    return abs(dx) + abs(dy)


def directions(a, b):
    dx, dy = distances(a, b)
    return ('East' if dx > 0 else 'West',) * abs(dx) + ('North' if dy > 0 else 'South',) * abs(dy)


def partition():
    origins = {(0, 0)}
    pending = [(0, 0)]
    for origin in pending:
        for vector in LATTICE:
            next_origin = shift(origin, vector)
            if next_origin not in origins:
                origins.add(next_origin)
                pending.append(next_origin)
    if len(origins) != 32:
        raise ValueError('格点须有 32 个互异原点')
    axis = range(-SIZE // 2, SIZE // 2)
    nearest = sorted(
        ((x, y) for x in axis for y in axis),
        key=lambda cell: ((100 * cell[0] - 24) ** 2 + (100 * cell[1] - 16) ** 2, cell),
    )
    covered = set()
    local = []
    for cell in nearest:
        if shift(cell, (0, 0)) in covered:
            continue
        tiles = {shift(cell, origin) for origin in origins}
        if len(tiles) != 32 or covered & tiles:
            raise ValueError('格点平移等价类须互不相交')
        local.append(cell)
        covered.update(tiles)
    if len(local) != 32 or len(covered) != SIZE ** 2 or not set(CORES + GRASS) <= set(local):
        raise ValueError('分区须覆盖全图，核心与永久草须属于本区')
    trees = {shift(origin, cell) for origin in origins for cell in CORES}
    if len(trees) != 384 or any(shift(cell, step) in trees for cell in trees for step in CARDINAL):
        raise ValueError('核心格不能有相邻树')
    return sorted(origins, key=lambda cell: (distance((0, 0), cell), cell)), sorted(local)


def sweep_route(local, reverse):
    @lru_cache(None)
    def solve(last: int, remaining: int) -> tuple[int, tuple[int, ...]]:
        if not remaining:
            return distance(CORES[last], CORES[0]), ()
        options = []
        for i in range(1, len(CORES)):
            if remaining & (1 << i):
                length, route = solve(i, remaining ^ (1 << i))
                options.append((distance(CORES[last], CORES[i]) + length, (i, *route)))
        return sorted(options)[0]
    length, indices = solve(0, (1 << len(CORES)) - 2)
    core_route = (0, *indices)
    if reverse:
        core_route = (0, *reversed(indices))
    route = [[CORES[i], CORES[core_route[(j + 1) % len(CORES)]]] for j, i in enumerate(core_route)]
    if length != 24:
        raise ValueError('核心闭环须为 24 步')
    todo = set(local) - set(CORES + GRASS)
    while todo:
        choice = sorted(
            (distance(a, cell) + distance(cell, b) - distance(a, b), len(segment), slot, i, cell)
            for cell in todo for slot, segment in enumerate(route)
            for i, (a, b) in enumerate(zip(segment, segment[1:]), 1)
        )[0]
        _, _, slot, index, cell = choice
        route[slot].insert(index, cell)
        todo.remove(cell)
    if sum(len(segment) - 2 for segment in route) != 14:
        raise ValueError('路线须分配全部 14 个动态支撑')
    return route


def spawn_tree(origins):
    children = [[] for _ in origins]
    approach: list[tuple[str, ...]] = [()] * len(origins)
    arrives = {0: 0}
    todo = set(range(1, len(origins)))
    while todo:
        time, _, parent, child = sorted(
            (start + len(children[parent]) + 1 + distance(origins[parent], origins[child]),
             distance(origins[parent], origins[child]), parent, child)
            for parent, start in arrives.items() if len(children[parent]) < 2 for child in todo
        )[0]
        arrives[child] = time
        children[parent].append(child)
        approach[child] = directions(origins[parent], origins[child])
        todo.remove(child)
    return children, approach


def slot(cell, local):
    return local.index(cell)


def release(index, core):
    yield f'wish_{index} = 0'
    yield from (f'blocked_{index}_{i} = False' for i in range(1, 3 if core else 4))
    if not core:
        yield f'dirty_{index} = False'


def visit_source(cell, local, template):
    i = slot(cell, local)
    core = cell in CORES
    fields = [f'wish_{i}', f'entity_{i}', *(f'blocked_{i}_{kind}' for kind in range(1, 3 if core else 4))]
    fields.extend([f'growing_{i}'] if core else [f'soil_{i}', f'dirty_{i}'])
    indent = '        ' if core else '    '
    body = CELL_FIELDS.sub(lambda m: f'{m[0]}_{i}', template).replace(f'visit_{"core" if core else "support"}()', f'visit_{i}()')
    body = body.replace('    #@globals', '\n'.join(f'    global {var}' for var in fields))
    return body.replace(indent + '#@release', '\n'.join(indent + line for line in release(i, core)))


def advance(position, remaining, end, local):
    if not remaining:
        yield from (f'move({direction})' for direction in directions(position, end))
        return
    next_cell, *rest = remaining
    i = slot(next_cell, local)
    yield f'if dirty_{i}:'
    yield from (f'    move({direction})' for direction in directions(position, next_cell))
    yield f'    visit_{i}()'
    yield from ('    ' + line for line in advance(next_cell, rest, end, local))
    yield 'else:'
    yield from ('    ' + line for line in release(i, False))
    yield from ('    ' + line for line in advance(position, rest, end, local))


def sweep_sources(route, local):
    yield 'def sweep():'
    for cell in local:
        if cell not in CORES + GRASS:
            i = slot(cell, local)
            yield from (f'    global {line.split()[0]}' for line in release(i, False))
    for first, *rest, final in route:
        yield f'    if visit_{slot(first, local)}():'
        yield '        return True'
        yield from ('    ' + line for line in advance(first, rest, final, local))
    yield '    return False'


def decode_sources(origins, local):
    # 平移任一机位后，越区格的永久草身份相同。
    world_grass = {shift(origin, cell) for origin in origins for cell in GRASS}
    reachable = sorted({(x + dx, y + dy) for x, y in CORES for dx, dy in product(range(-3, 4), repeat=2)
                        if 0 < abs(dx) + abs(dy) <= 3})
    yield 'def build_decode(x, y):'
    x_names = {i: f'x_{i + 8}' for i in sorted({x for x, _ in reachable})}
    y_names = {i: f'y_{i + 8}' for i in sorted({y for _, y in reachable})}
    for axis, names in [('x', x_names), ('y', y_names)]:
        yield from (f'    {name} = ({axis} + ({i})) % 32' for i, name in names.items())
    for i, (x, y) in enumerate(reachable):
        yield f'    p_{i} = ({x_names[x]}, {y_names[y]})'
    yield '    return {'
    for i, cell in enumerate(reachable):
        for kind, name in enumerate(KINDS, 1):
            if cell in GRASS or cell not in local:
                handler = 'reject'
                if kind == 1 and cell in GRASS:
                    handler = 'reuse_grass'
                elif kind == 1 and shift(cell, (0, 0)) in world_grass:
                    handler = 'cross_grass'
            elif cell in CORES and kind == 3:
                handler = 'reject'
            else:
                handler = f'claim_{slot(cell, local)}_{kind}'
            yield f'        (Entities.{name}, p_{i}): {handler},'
    yield '    }'


def claims(local):
    for i, cell in enumerate(local):
        if cell in GRASS:
            continue
        core = cell in CORES
        flags = tuple(f'blocked_{i}_{k}' for k in range(1, 3 if core else 4))
        for kind, flag in enumerate(flags, 1):
            yield f'def claim_{i}_{kind}():'
            yield f'    global wish_{i}'
            yield from (f'    global {name}' for name in flags if name != flag)
            if not core:
                yield f'    global dirty_{i}'
            yield f'    if {flag}:'
            yield '        return 0'
            yield f'    wish_{i} = {kind}'
            if not core:
                yield f'    dirty_{i} = entity_{i} != {kind}'
            yield from (f'    {name} = True' for name in flags if name != flag)
            yield '    return 1'
            yield ''
            yield ''


def state_sources(local):
    yield 'checking = False'
    for i, cell in enumerate(local):
        if cell in GRASS:
            continue
        yield f'entity_{i} = 1'
        yield from release(i, cell in CORES)
        yield f'growing_{i} = 0' if cell in CORES else f'soil_{i} = False'


def generate(params, template):
    origins, local = partition()
    route = sweep_route(local, params.get('reverse', False))
    children, moves = spawn_tree(origins)
    entry, visits = template.split('\n#@core\n')
    core, support = visits.split('\n#@support\n')
    for name in ('TARGET_WATER', 'LOW_WATER', 'MID_WATER', 'HIGH_WATER'):
        entry = entry.replace(name, str(params[name.lower()]))
        core = core.replace(name, str(params[name.lower()]))
    entry = entry.replace('本地验收中。', params.get('finish', '本地验收中。'))
    lines = [entry.rstrip(), '', '', *sweep_sources(route, local), '', '', *decode_sources(origins, local), '', '']
    for cell in local:
        if cell not in GRASS:
            lines.extend((visit_source(cell, local, core if cell in CORES else support).rstrip(), '', ''))
    lines.extend(claims(local))
    lines.extend((f'ORIGINS = {tuple(origins)!r}', f'CHILDREN = {tuple(map(tuple, children))!r}', 'APPROACH = ('))
    lines.extend('    (' + ''.join(f'{step}, ' for step in path) + '),' for path in moves)
    lines.extend((')', '', '', *state_sources(local), '', '', 'if __name__ == "__main__":', '    lb_wood()', ''))
    return '\n'.join(lines)
