"""从冻结的四格伴生策略与优化派机路线生成多机干草榜脚本。"""
from builtins import float, len, list, min, set, sorted, sum, tuple
from collections import Counter, defaultdict
from itertools import permutations, product
import json

WIDTH = 32
STEPS = ((0, 0), (1, 0), (0, 1), (1, 1))
DIAMOND = tuple((dx, dy) for dx, dy in product(range(-3, 4), repeat=2) if 0 < abs(dx) + abs(dy) <= 3)
WEIGHTS = (21, 45, 1, 1, 1, 1, 1, 1)
ROLES = ('Bush', 'Tree', 'Carrot')
COMMANDS = {'X': 'horizontal()', 'Y': 'vertical()',
            'B': 'plant(Entities.Bush)', 'T': 'plant(Entities.Tree)'}

ENTRY_BASE = '''def lb_hay():
    global plans
    plans = prepare_plans()
    {launch_call}


{launch_helper}def hay_produce(x, y):
    global plan
    global h_dir
    global h_back
    global v_dir
    global v_back
    h_dir = East
    h_back = West
    v_dir = North
    v_back = South
    warm_pair(x, y)
    build_decode(x, y)
    harvest()
    plan = plans[0]
    for _ in range({precheck_harvests}):
        harvest_one()
    while True:
        for _ in range({check_interval}):
            harvest_one()
        if num_items(Items.Hay) >= 2000000000:
            clear()
            return


def first_bucket():
    if get_water() == 0:
        if num_items(Items.Water) >= {one_bucket_reserve}:
            use_item(Items.Water, 1)


def warm_pair(x, y):
    # 缺水时只轮收下面两格，上面两格临时作灌木。
    here = (x, y)
    other = ((x + 1) % 32, y)
    harvest()
    first_bucket()
    warm_roll(here)
    move(West)
    harvest()
    first_bucket()
    warm_roll(other)
    move(East)
    for _ in range({warm_pair_rounds}):
        harvest_full()
        first_bucket()
        warm_roll(here)
        move(West)
        harvest_full()
        first_bucket()
        warm_roll(other)
        move(East)
    harvest_full()
    move(North)
    harvest()
    first_bucket()
    move(West)
    harvest()
    first_bucket()
    move(South)


def warm_roll(other):
    while True:
        kind, position = get_companion()
        if kind == Entities.Bush:
            if position != other:
                return
        harvest()


def harvest_one():
    while plan[decode[get_companion()]]():
        continue


def harvest_full():
    if not can_harvest():
        if get_water() < {hydration}:
            fill_water()
        while not can_harvest():
            continue
    harvest()


def fill_water():
    amount = 4 - (get_water() * 4) // 1
    if amount > 0:
        stock = num_items(Items.Water)
        if stock >= {fill_reserve}:
            use_item(Items.Water, amount)
        elif stock >= {two_bucket_reserve}:
            use_item(Items.Water, min(2, amount))
        elif stock >= {one_bucket_reserve}:
            use_item(Items.Water, 1)'''

ORIG_LAUNCH_HELPER = '''def hay_launch(owner):
    for direction in APPROACH[owner]:
        move(direction)
    for child in CHILDREN[owner]:
        spawn_drone(hay_launch, child)
    for route in SUPPORT[owner]:
        for direction in route:
            move(direction)
        plant(Entities.Bush)
    for direction in BACK[owner]:
        move(direction)
    x, y = BLOCKS[owner]
    hay_produce(x, y)


'''


def frequent_edges(rows, limit):
    visits = {0: 1.0}
    counts = defaultdict(float)
    for _ in range(96):
        following = defaultdict(float)
        for state, mass in visits.items():
            for edge, weight in zip(rows[state], WEIGHTS):
                chance = mass * weight / 72
                if edge == -1:
                    following[state] += chance
                else:
                    following[edge[0]] += chance
                    counts[tuple(edge)] += chance
        visits = following
    return set(sorted(counts, key=lambda edge: (-counts[edge], edge))[:limit])


def decoder_sources():
    names = ('decode', 'decode_h', 'decode_v', 'decode_both')
    poses = [tuple((x + dx, y + dy) for dx, dy in DIAMOND) for x, y in STEPS]
    coords = sorted(set().union(*map(set, poses)))
    keys = {(x, y): f'p_{x + 3}_{y + 3}' for x, y in coords}
    yield 'def build_decode(x, y):'
    yield from (f'    global {name}' for name in names)
    for i, axis in enumerate(('x', 'y')):
        for d in sorted({coord[i] for coord in coords}):
            yield f'    {axis}_{d + 3} = ({axis} + {d}) % 32'
    for x, y in coords:
        yield f'    {keys[x, y]} = (x_{x + 3}, y_{y + 3})'
    for role, entity in enumerate(ROLES):
        for p in keys.values():
            yield f'    k_{role}_{p} = (Entities.{entity}, {p})'
    for pose, name in enumerate(names):
        entries = []
        for pos in poses[pose]:
            for role in range(3):
                if role == 2 or pos not in STEPS:
                    wish = min(role, 1)
                else:
                    wish = 2 * (pose ^ STEPS.index(pos)) + role
                entries.append(f'k_{role}_{keys[pos]}: {wish}')
        yield f'    {name} = {{{", ".join(entries)}}}'


def mirror_sources():
    for name, axis, other in (('horizontal', 'h', 'v'), ('vertical', 'v', 'h')):
        pairs = ((f'{axis}_dir', f'{axis}_back'), ('decode', f'decode_{axis}'), (f'decode_{other}', 'decode_both'))
        yield f'def {name}():'
        yield from (f'    global {variable}' for pair in pairs for variable in pair)
        yield f'    move({axis}_dir)'
        for left, right in pairs:
            yield f'    previous = {left}'
            yield f'    {left} = {right}'
            yield f'    {right} = previous'
        yield ''
        yield ''


def dispatch_sources(rows, methods, specialized):
    variants = [(f'step_{i}', i, None) for i in range(len(methods))]
    variants.extend((f'step_{method}_to_{target}', method, target) for target, method in sorted(specialized))
    for name, method, target in variants:
        commands, earned = methods[method]
        yield f'def {name}({"target" if target is None else ""}):'
        yield '    global plan'
        yield from ('    ' + COMMANDS[command] for command in commands)
        if earned:
            yield '    harvest_full()'
        else:
            yield '    harvest()'
        yield '    plan = plans[target]' if target is None else f'    plan = row_{target}'
        yield '    return False' if earned else '    return True'
        yield ''
        yield ''
    named_rows = {target for target, _ in specialized}
    sources = []
    yield 'def prepare_plans():'
    for i, row in enumerate(rows):
        handlers = []
        for edge in row:
            if edge == -1:
                handlers.append('harvest')
                continue
            target, method = edge
            name = f'step_{method}_to_{target}' if (target, method) in specialized else f'({target}).step_{method}'
            handlers.append(name)
        source = '(' + ', '.join(handlers) + ')'
        if i in named_rows:
            yield f'    global row_{i}'
            yield f'    row_{i} = {source}'
            source = f'row_{i}'
        sources.append(source)
    yield '    return ('
    yield from (f'        {source},' for source in sources)
    yield '    )'


def shift(cell, offset):
    return tuple((coordinate + delta) % WIDTH for coordinate, delta in zip(cell, offset))


def move_dirs(a, b):
    directions = []
    for x, y, positive, negative in zip(a, b, ('East', 'North'), ('West', 'South')):
        count = (y - x) % WIDTH
        directions.extend([positive] * count if count <= WIDTH // 2 else [negative] * (WIDTH - count))
    return directions


def moves(start, end):
    return tuple_source(move_dirs(start, end))


def tuple_source(values):
    return '(' + ''.join(f'{value}, ' for value in values) + ')'


def distance(start, end):
    return sum(min((a - b) % WIDTH, (b - a) % WIDTH) for a, b in zip(start, end))


def warmup_route(route):
    origin = route[0]
    pair_start, *temporary = (shift(origin, offset) for offset in STEPS[1:])
    path = [*route[:-1], pair_start]
    options = []
    for order in permutations(temporary):
        candidate = path.copy()
        extra = 0
        for point in order:
            cost, index = min((distance(a, point) + distance(point, b) - distance(a, b), i)
                              for i, (a, b) in enumerate(zip(candidate, candidate[1:]), 1))
            candidate.insert(index, point)
            extra += cost
        options.append((extra, candidate))
    return min(options)[1]


def flat_startup_sources(layout, flat_startup):
    blocks = [tuple(b) for b in layout['blocks']]
    routes = [[tuple(p) for p in r] for r in flat_startup['routes']]
    events = flat_startup['events']
    for u in range(32):
        r = routes[u]
        ev_by_k = {}
        for k, c in events[u]:
            ev_by_k.setdefault(k, []).append(c)
        yield f'def launch_{u}():'
        for k in range(len(r)):
            if k > 0:
                for d in move_dirs(r[k - 1], r[k]):
                    yield f'    move({d})'
                if k < len(r) - 1:
                    yield '    plant(Entities.Bush)'
            for c in ev_by_k.get(k, []):
                yield f'    spawn_drone(launch_{c})'
        bx, by = blocks[u]
        yield f'    hay_produce({bx}, {by})'
        yield ''
        yield ''


def startup_sources(layout):
    blocks = tuple(map(tuple, layout['blocks']))
    children = tuple(map(tuple, layout['children']))
    routes = [list(map(tuple, route)) for route in layout['routes']]
    parents = {child: owner for owner, descendants in enumerate(children) for child in descendants}
    routes = [warmup_route(route) for route in routes]
    approach = [moves(blocks[parents.get(i, 0)], origin) for i, origin in enumerate(blocks)]
    support = [[moves(a, b) for a, b in zip(route, route[1:-1])] for route in routes]
    back = [moves(route[-2], route[-1]) for route in routes]
    counts = Counter(approach + [step for route in support for step in route] + back)
    repeated = sorted(step for step, count in counts.items() if step != '()' and count > 1)
    shared = {step: f'route_{i}' for i, step in enumerate(repeated)}
    yield 'BLOCKS = ' + repr(blocks)
    yield 'CHILDREN = ' + repr(children)
    yield from (f'{name} = {step}' for step, name in shared.items())
    yield 'APPROACH = ('
    yield from (f'    {shared.get(step, step)},' for step in approach)
    yield ')'
    yield 'SUPPORT = ('
    for route in support:
        yield '    ' + tuple_source(shared.get(step, step) for step in route) + ','
    yield ')'
    yield 'BACK = ('
    yield from (f'    {shared.get(step, step)},' for step in back)
    yield ')'


def generate(params, template):
    policy = json.loads(template)
    rows, methods = policy['rows'], policy['methods']
    pair_cycles = params['warm_pair_cycles']
    precheck_harvests = params['warm_harvests'] - (2 * pair_cycles - 1)
    use_flat = params.get('startup_mode', 'flat_midflight') == 'flat_midflight' and 'flat_startup' in policy
    opening = ENTRY_BASE.format(
        **params,
        warm_pair_rounds=pair_cycles - 1,
        precheck_harvests=precheck_harvests,
        launch_call='launch_0()' if use_flat else 'hay_launch(0)',
        launch_helper='' if use_flat else ORIG_LAUNCH_HELPER,
    )
    specialized = frequent_edges(rows, params['specialized_successors'])
    startup = flat_startup_sources(policy['layout'], policy['flat_startup']) if use_flat else startup_sources(policy['layout'])
    lines = ['from __builtins__ import *', f'# 完整轮时间：{params["finish"]}', '', '', opening, '', '',
             *decoder_sources(), '', '', *mirror_sources(), *dispatch_sources(rows, methods, specialized),
             '', '', *startup, '', 'if __name__ == "__main__":', '    lb_hay()', '']
    return '\n'.join(lines)
