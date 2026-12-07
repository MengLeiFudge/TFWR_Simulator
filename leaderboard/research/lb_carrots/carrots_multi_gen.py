"""生成多机胡萝卜的格点分区、巡回和固定格伴生派发。"""
from builtins import abs, enumerate, int, len, list, range, set, sorted, str, tuple
from itertools import product
import re

SIZE = 32
LATTICE = ((16, 0), (6, 2))
CORES = (16, 0, 17, 1, 10, 31, 11, 15, 9, 18, 22, 2, 23, 12)
GRASS = (29, 4, 5, 20)
ORDER = (17, 16, 10, 26, 25, 9, 8, 31, 30, 14, 21, 15, 0, 22, 6, 7, 23, 1, 24, 2, 3, 19, 18, 13, 28, 12, 11, 27)
KINDS = ('Grass', 'Bush', 'Tree')
CELL_FIELDS = re.compile(r'\b(wish|entity|growing|dirty|soil)\b')
Cell = tuple[int, int]


def shift(cell: Cell, delta: Cell) -> Cell:
    return (cell[0] + delta[0]) % SIZE, (cell[1] + delta[1]) % SIZE


def distances(a: Cell, b: Cell) -> Cell:
    half = SIZE // 2
    return (b[0] - a[0] + half) % SIZE - half, (b[1] - a[1] + half) % SIZE - half


def distance(a: Cell, b: Cell) -> int:
    dx, dy = distances(a, b)
    return abs(dx) + abs(dy)


def directions(a, b):
    dx, dy = distances(a, b)
    return ('East' if dx > 0 else 'West',) * abs(dx) + ('North' if dy > 0 else 'South',) * abs(dy)


def cell_id(cell: Cell) -> int:
    x, y = cell
    return 16 * (y % 2) + (x - 6 * (y // 2)) % 16


def partition():
    origins = {(0, 0)}
    pending = [(0, 0)]
    for origin in pending:
        for basis in LATTICE:
            next_origin = shift(origin, basis)
            if next_origin not in origins:
                origins.add(next_origin)
                pending.append(next_origin)
    if len(origins) != 32:
        raise ValueError('格点须有 32 个互异原点')
    axis = range(-SIZE // 2, SIZE // 2)
    nearest = sorted(((x, y) for x in axis for y in axis),
                     key=lambda cell: ((4 * cell[0] - 1) ** 2 + (4 * cell[1] - 3) ** 2, cell[1], cell[0]))
    covered = set()
    reps = {}
    for cell in nearest:
        if shift(cell, (0, 0)) in covered:
            continue
        tiles = {shift(origin, cell) for origin in origins}
        if len(tiles) != 32 or covered & tiles:
            raise ValueError('平移分区须互不相交')
        reps[cell_id(cell)] = cell
        covered.update(tiles)
    if sorted(reps) != list(range(32)) or len(covered) != SIZE ** 2:
        raise ValueError('分区须按编号覆盖 1,024 格')
    if len(set(CORES)) != 14 or len(set(GRASS)) != 4 or set(CORES) & set(GRASS):
        raise ValueError('每区须有 14 个核心和 4 格永久草')
    if len(ORDER) != 28 or set(ORDER) != set(reps) - set(GRASS) or ORDER[0] not in CORES:
        raise ValueError('巡回须从核心出发并遍历 28 个可写格')
    return sorted(origins, key=lambda cell: (distance((0, 0), cell), cell)), [reps[i] for i in range(32)]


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


def sweep_segments():
    segment = [ORDER[0]]
    for i in (*ORDER[1:], ORDER[0]):
        segment.append(i)
        if i in CORES:
            yield segment
            segment = [i]


def advance(position, remaining, end, local):
    if not remaining:
        yield from (f'move({direction})' for direction in directions(local[position], local[end]))
        if end != ORDER[0]:
            yield f'if visit_{end}():'
            yield '    return True'
        return
    i, *rest = remaining
    yield f'if dirty_{i}:'
    yield from (f'    move({step})' for step in directions(local[position], local[i]))
    yield f'    visit_{i}()'
    yield from ('    ' + line for line in advance(i, rest, end, local))
    yield 'else:'
    yield f'    wish_{i} = None'
    yield from ('    ' + line for line in advance(position, rest, end, local))


def sweep_sources(local):
    yield 'def sweep():'
    yield from (f'    global wish_{i}' for i in ORDER if i not in CORES)
    yield f'    if visit_{ORDER[0]}():'
    yield '        return True'
    for first, *rest, final in sweep_segments():
        yield from ('    ' + line for line in advance(first, rest, final, local))
    yield '    return False'


def decoded_cells(origins, local):
    world_grass = {shift(origin, local[i]) for origin in origins for i in GRASS}
    reachable = {(local[i][0] + dx, local[i][1] + dy) for i in CORES for dx, dy in product(range(-3, 4), repeat=2)
                 if 0 < abs(dx) + abs(dy) <= 3}
    for cell in sorted(reachable):
        if cell in local:
            at = local.index(cell)
            yield cell, -1 if at in GRASS else at
        else:
            yield cell, -2 if shift(cell, (0, 0)) in world_grass else -3


def decode_sources(origins, local, warm=False):
    targets = list(decoded_cells(origins, local))
    yield 'def build_warm_decode(x, y):' if warm else 'def build_decode(x, y):'
    x_names = {x: f'x_{x + 8}' for x in sorted({p[0] for p, _ in targets})}
    y_names = {y: f'y_{y + 8}' for y in sorted({p[1] for p, _ in targets})}
    for axis, names in [('x', x_names), ('y', y_names)]:
        yield from (f'    {name} = ({axis} + ({offset})) % 32' for offset, name in names.items())
    for i, ((x, y), _) in enumerate(targets):
        yield f'    p_{i} = ({x_names[x]}, {y_names[y]})'
    yield '    return {'
    for i, (_, at) in enumerate(targets):
        for kind in KINDS:
            if warm:
                target = at if at >= 0 or kind == 'Grass' else -3
                yield f'        (Entities.{kind}, p_{i}): ({target}, {kind.upper()}),'
                continue
            if at >= 0:
                handler = f'claim_{at}_{kind.lower()}'
            elif kind == 'Grass' and at in (-1, -2):
                handler = 'reuse_grass' if at == -1 else 'cross_grass'
            else:
                handler = 'reject'
            yield f'        (Entities.{kind}, p_{i}): {handler},'
    yield '    }'


def visit_sources(core, support):
    for i in ORDER:
        fields = ['wish', 'entity']
        if i in CORES:
            fields.extend(('growing', 'soil'))
            body = core.replace('visit_core()', f'visit_{i}()')
        else:
            fields.append('dirty')
            body = support.replace('visit_support()', f'visit_{i}()')
        body = body.replace('    #@globals', '\n'.join(f'    global {field}' for field in fields))
        yield CELL_FIELDS.sub(lambda match: f'{match[0]}_{i}', body.rstrip())
        yield ''
        yield ''


def claims():
    for kind in KINDS:
        yield f'{kind.upper()} = Entities.{kind}'
    yield ''
    yield ''
    for i in ORDER:
        for kind in KINDS:
            value = kind.upper()
            yield f'def claim_{i}_{kind.lower()}():'
            yield f'    global wish_{i}'
            if i not in CORES:
                yield f'    global dirty_{i}'
            yield f'    if wish_{i}:'
            yield f'        return wish_{i} == {value}'
            yield f'    wish_{i} = {value}'
            if i not in CORES:
                yield f'    dirty_{i} = entity_{i} != {value}'
            yield '    return 1'
            yield ''
            yield ''


def state_sources():
    yield 'checking = False'
    for i in ORDER:
        yield f'wish_{i} = None'
        yield f'entity_{i} = GRASS'
        if i in CORES:
            yield f'growing_{i} = 0'
            yield f'soil_{i} = False'
        else:
            yield f'dirty_{i} = False'


def path_literal(path):
    return '(' + ''.join(f'{step}, ' for step in path) + ')'


def warm_sources(origins, local, source, seconds):
    source = source.replace('WARM_SECONDS', str(seconds)).replace('START_SITE', str(ORDER[0]))
    for name, value in [('EMPTY', 'None'), ('ZERO', '0'), ('GRASS', 'GRASS'), ('FALSE', 'False'), ('UNSET', '-3')]:
        source = source.replace(f'WARM_{name}', '[' + ', '.join([value] * 32) + ']')
    yield source.rstrip()
    yield ''
    yield ''
    yield 'def resume_sweep(plants, soil):'
    for i in ORDER:
        yield f'    global entity_{i}'
        if i in CORES:
            yield f'    global soil_{i}'
    for i in ORDER:
        yield f'    entity_{i} = plants[{i}]'
        if i in CORES:
            yield f'    soil_{i} = soil[{i}]'
    yield ''
    yield ''
    yield from decode_sources(origins, local, warm=True)
    yield ''
    yield ''
    grid = [[directions(a, b) for b in local] for a in local]
    paths = {path: f'path_{i}' for i, path in enumerate(sorted({path for row in grid for path in row}))}
    for path, name in paths.items():
        yield f'{name} = {path_literal(path)}'
    yield 'WARM_PATHS = ('
    for row in grid:
        yield '    (' + ', '.join(paths[path] for path in row) + '),'
    yield ')'
    yield 'WARM_NEAR = ('
    for a in local:
        near = sorted((distance(a, local[i]), i) for i in ORDER)
        yield '    ' + repr(tuple((i, round(steps * 0.032974, 6)) for steps, i in near)) + ','
    yield ')'
    yield f'WARM_CORE = {tuple(i in CORES for i in range(32))!r}'
    yield 'CARROT = Entities.Carrot'
    yield ''
    yield ''


def generate(params, template):
    origins, local = partition()
    children, approach = spawn_tree(origins)
    entry, visits = template.split('\n#@core\n')
    core, support_and_warm = visits.split('\n#@support\n')
    support, warm_template = support_and_warm.split('\n#@warm\n')
    warm = params.get('warm_seconds', 0)
    if warm:
        start = '    warmup(build_warm_decode(x, y))'
    else:
        start = '\n'.join(f'    move({step})' for step in directions((0, 0), local[ORDER[0]]))
    entry = entry.replace('    #@start', start)
    entry = entry.replace('CHECK_LAP', str(params['check_lap'])).replace('MIN_WATER', str(params['min_water']))
    entry = entry.replace('本地验收中。', params.get('finish', '本地验收中。'))
    lines = [entry.rstrip(), '', '', *sweep_sources(local), '', '', *decode_sources(origins, local), '', '']
    lines.extend(visit_sources(core, support))
    lines.extend(claims())
    if warm:
        lines.extend(warm_sources(origins, local, warm_template, warm))
    lines.extend((f'ORIGINS = {tuple(origins)!r}', f'CHILDREN = {tuple(map(tuple, children))!r}', 'APPROACH = ('))
    lines.extend('    (' + ''.join(f'{step}, ' for step in path) + '),' for path in approach)
    lines.extend((')', '', '', *state_sources(), '', '', 'if __name__ == "__main__":', '    lb_carrots()', ''))
    return '\n'.join(lines)
