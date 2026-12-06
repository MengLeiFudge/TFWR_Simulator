"""从冻结的四格伴生策略与派机路线生成多机干草榜脚本。"""
from builtins import float, len, list, min, set, sorted, tuple
from collections import defaultdict
from itertools import product
import json

WIDTH = 32
STEPS = ((0, 0), (1, 0), (0, 1), (1, 1))
DIAMOND = tuple((dx, dy) for dx, dy in product(range(-3, 4), repeat=2) if 0 < abs(dx) + abs(dy) <= 3)
WEIGHTS = (21, 45, 1, 1, 1, 1, 1, 1)
ROLES = ('Bush', 'Tree', 'Carrot')
COMMANDS = {'X': 'horizontal()', 'Y': 'vertical()',
            'B': 'plant(Entities.Bush)', 'T': 'plant(Entities.Tree)'}

ENTRY = '''def lb_hay():
    global plans
    plans = prepare_plans()
    hay_launch(0)


def hay_launch(owner):
    for direction in APPROACH[owner]:
        move(direction)
    for child in CHILDREN[owner]:
        spawn_drone(hay_launch, child)
    for route in SUPPORT[owner]:
        for direction in route:
            move(direction)
        if not plant(Entities.Bush):
            print("Warning: support", owner)
            return
    for direction in BACK[owner]:
        move(direction)
    x, y = BLOCKS[owner]
    hay_produce(x, y)


def hay_produce(x, y):
    global plan
    global h_dir
    global h_back
    global v_dir
    global v_back
    h_dir = East
    h_back = West
    v_dir = North
    v_back = South
    build_decode(x, y)
    harvest()
    plan = plans[0]
    for _ in range({warm_harvests}):
        harvest_one()
    while True:
        for _ in range({check_interval}):
            harvest_one()
        if num_items(Items.Hay) >= 2000000000:
            clear()
            return


def harvest_one():
    while plan[decode[get_companion()]]():
        continue


def harvest_full():
    if not can_harvest():
        if get_water() < {hydration}:
            fill_water()
        while not can_harvest():
            pass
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
            use_item(Items.Water, 1)


def harvest_wait():
    fill_water()
    while not can_harvest():
        continue
    harvest()'''


def frequent_edges(rows, limit):
    # 每次读点来自新抽到的愿望。按 24 个偏移及三种伴生类型估算转移频次。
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
    # 共享每台机内的绝对坐标和愿望键，走一步只交换表引用。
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
            yield '    harvest_full()' if commands else '    harvest_wait()'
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


def moves(start, end):
    directions = []
    for a, b, positive, negative in zip(start, end, ('East', 'North'), ('West', 'South')):
        count = (b - a) % WIDTH
        directions.extend([positive] * count if count <= WIDTH // 2 else [negative] * (WIDTH - count))
    return tuple_source(directions)


def tuple_source(values):
    return '(' + ''.join(f'{value}, ' for value in values) + ')'


def startup_sources(layout):
    blocks = tuple(map(tuple, layout['blocks']))
    children = tuple(map(tuple, layout['children']))
    routes = [list(map(tuple, route)) for route in layout['routes']]
    if len(blocks) != 32 or blocks[0] != (0, 0) or len(children) != 32 or len(routes) != 32:
        raise ValueError('开局需要从 (0, 0) 派发 32 个活动区')
    parents = {child: owner for owner, descendants in enumerate(children) for child in descendants}
    reachable = [0]
    seen = {0}
    for owner in reachable:
        for child in children[owner]:
            if child in seen or not 0 < child < 32:
                raise ValueError('派机树有重复或越界机位')
            seen.add(child)
            reachable.append(child)
    if len(seen) != 32:
        raise ValueError('派机树缺少机位')

    patches = [{shift(origin, delta) for delta in STEPS} for origin in blocks]
    active = set().union(*patches)
    if len(active) != 128:
        raise ValueError('活动区有重叠')
    required = set()
    planted = set()
    for owner, origin in enumerate(blocks):
        route = routes[owner]
        if route[0] != origin or route[-1] != origin:
            raise ValueError(f'机位 {owner} 的铺设路线须回到活动区起点')
        local = {shift(cell, delta) for cell in patches[owner] for delta in DIAMOND} - patches[owner]
        if local & active:
            raise ValueError(f'机位 {owner} 的伴生范围覆盖其他活动区')
        required |= local
        points = set(route[1:-1])
        if not points <= local or points & planted or len(points) != len(route) - 2:
            raise ValueError(f'机位 {owner} 的灌木路线重叠或越界')
        planted |= points
    if planted != required:
        raise ValueError('派机路线未覆盖所有固定伴生灌木')

    yield 'BLOCKS = ' + repr(blocks)
    yield 'CHILDREN = ' + repr(children)
    yield 'APPROACH = ('
    for i, origin in enumerate(blocks):
        yield '    ' + moves(blocks[parents.get(i, 0)], origin) + ','
    yield ')'
    yield 'SUPPORT = ('
    for route in routes:
        yield '    ' + tuple_source(moves(a, b) for a, b in zip(route, route[1:-1])) + ','
    yield ')'
    yield 'BACK = ('
    for route in routes:
        yield '    ' + moves(route[-2], route[-1]) + ','
    yield ')'


def generate(params, template):
    policy = json.loads(template)
    rows, methods = policy['rows'], policy['methods']
    for row in rows:
        if len(row) != len(WEIGHTS):
            raise ValueError('策略读点须包含八类愿望')
        for edge in row:
            if edge != -1 and not (0 <= edge[0] < len(rows) and 0 <= edge[1] < len(methods)):
                raise ValueError('策略后继越界')
    opening = ENTRY.format(**params)
    specialized = frequent_edges(rows, params['specialized_successors'])
    lines = ['from __builtins__ import *', f'# 完整轮时间：{params["finish"]}', '', '', opening, '', '',
             *decoder_sources(), '', '', *mirror_sources(), *dispatch_sources(rows, methods, specialized),
             '', '', *startup_sources(policy['layout']), '', '', 'if __name__ == "__main__":', '    lb_hay()', '']
    return '\n'.join(lines)
