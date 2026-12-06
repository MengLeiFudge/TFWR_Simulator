"""从冻结的 T 形活动区策略生成单机干草榜脚本。"""
from builtins import bool, int, set, tuple
from collections import Counter
from itertools import product
import json


LAYOUT = ((0, 2), (1, 2), (2, 2), (0, 1))
# 冻结表沿用旧坐标。开局平移后，镜像轴经过新的中心 (2, 2)。
ORIGIN_X = 2
DECODER_CELLS = (0, 1, 3)
ROLES = ('Bush', 'Tree', 'Carrot')
ACTIONS = {
    'E': 'move(right)', 'L': 'move(left)', 'N': 'move(North)', 'S': 'move(South)',
    'B': 'plant(Entities.Bush)', 'T': 'plant(Entities.Tree)',
}
OPENING = '''def lb_hay_single():
    global plan
    set_world_size(3)
    global plans
    plans = prepare_plans()
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    global decode
    global left
    global right
    left = West
    right = East'''

PRODUCTION = '''    decode = f0
    count = 1221
    if decode[get_companion()] == 0:
        if can_harvest():
            count = 1220
    harvest()
    plan = plans[0]
    # 每次跳出内循环都已兑现一次满伴生收获。
    for _ in range(count):
        while plan[decode[get_companion()]]():
            continue


def harvest_full():
    if not can_harvest():
        if get_water() < {hydration}:
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
        while not can_harvest():
            pass
    harvest()


def harvest_wait():
    # 这株草刚重抽，灌水动作计入本来就要等的成熟时间。
    if num_items(Items.Water) >= 4:
        use_item(Items.Water, 4)
    while not can_harvest():
        continue
    harvest()'''


def wishes(index):
    cell = LAYOUT[index]
    active = [pos for pos in LAYOUT if pos != cell]
    for role, x, y in product(range(3), repeat=3):
        pos = (x, y)
        if pos == cell:
            continue
        if role == 2 or pos not in active:
            wish = min(role, 1)
        else:
            wish = 2 + 2 * active.index(pos) + role
        yield role, x, y, wish


def decoder_sources(origin_x):
    for x, y in product(range(3), repeat=2):
        yield f'    pos_{x}{y} = ({x}, {y})'
    for role, x, y in product(range(3), repeat=3):
        yield f'    wish_{role}{x}{y} = (Entities.{ROLES[role]}, pos_{x}{y})'
    for sign, direction in (('f', 1), ('r', -1)):
        for index in DECODER_CELLS:
            entries = [f'wish_{role}{(origin_x + direction * x) % 3}{y}: {wish}'
                       for role, x, y, wish in wishes(index)]
            name = f'{sign}{index}'
            yield f'    global {name}'
            yield f'    {name} = {{{", ".join(entries)}}}'


def reflection_source():
    pairs = [('left', 'right'), *((f'f{i}', f'r{i}') for i in DECODER_CELLS)]
    lines = ['def reflect():', *(f'    global {name}' for pair in pairs for name in pair)]
    for left, right in pairs:
        lines.extend([f'    old = {left}', f'    {left} = {right}', f'    {right} = old'])
    return lines


def action_source(name, method, target=None):
    commands, earned, landing, flip = method
    yield f'def {name}({"target" if target is None else ""}):'
    yield '    global plan'
    if landing is not None:
        yield '    global decode'
    yield from ('    ' + ACTIONS[command] for command in commands)
    if earned:
        yield '    harvest_full()' if commands else '    harvest_wait()'
    else:
        yield '    harvest()'
    yield '    plan = plans[target]' if target is None else f'    plan = row_{target}'
    if flip:
        yield '    reflect()'
    if landing is not None:
        yield f'    decode = f{landing}'
    yield '    return False' if earned else '    return True'
    yield ''
    yield ''


def frequent_edges(rows, methods, count):
    if count == 0:
        return set()
    weights = {}
    for pose in DECODER_CELLS:
        x0, y0 = LAYOUT[pose]
        weights[pose] = [0] * 8
        for _, x, y, wish in wishes(pose):
            # 模 3 后同轴偏移各有两种取法，斜向各三种，三种伴生等概率。
            weights[pose][wish] += 2 if x == x0 or y == y0 else 3

    # 每个读点都在收割后读取新愿望。没有切换解码表时保留当前落点。
    # 用有限长度的概率传播逼近长轮频次，合并不同读点上共用的后继。
    transitions = {}
    visits = {(0, 0): 1.0}
    frequency = Counter()
    for _ in range(128):
        following = Counter()
        for state_pose, mass in visits.items():
            state, pose = state_pose
            if state_pose not in transitions:
                edges = []
                for edge, weight in zip(rows[state], weights[pose]):
                    destination = state_pose
                    if edge != -1:
                        target, method = edge
                        landing = methods[method][2]
                        destination = (target, pose if landing is None else landing)
                    edges.append((edge, destination, weight / 60))
                transitions[state_pose] = edges
            for edge, following_pose, probability in transitions[state_pose]:
                flow = mass * probability
                following[following_pose] += flow
                if edge != -1:
                    frequency[edge] += flow
        visits = following
    return set(sorted(frequency, key=lambda edge: (-frequency[edge], edge))[:count])


def dispatch_source(rows, specialized):
    named_rows = {target for target, _ in specialized}
    row_sources = []
    for row in rows:
        handlers = []
        for edge in row:
            if edge == -1:
                handlers.append('harvest')
            else:
                target, method = edge
                if (target, method) in specialized:
                    handlers.append(f'step_{method}_to_{target}')
                else:
                    handlers.append(f'({target}).step_{method}')
        row_sources.append('(' + ', '.join(handlers) + ')')
    yield 'def prepare_plans():'
    for state in sorted(named_rows):
        yield f'    global row_{state}'
        yield f'    row_{state} = {row_sources[state]}'
    yield '    return ('
    for state, row in enumerate(row_sources):
        source = f'row_{state}' if state in named_rows else row
        yield f'        {source},'
    yield '    )'


def generate(params, template):
    if template is None:
        raise ValueError('缺少冻结的单机干草状态表')
    policy = json.loads(template)
    if tuple(map(tuple, policy['layout'])) != LAYOUT or policy['pricing'] != params['pricing']:
        raise ValueError('布局或定价与冻结状态表不一致')
    rows, methods = policy['rows'], policy['methods']
    if not rows or not methods or not 0 < params['hydration'] <= 1:
        raise ValueError('状态表为空或补水阈值无效')
    count = params['specialized_successors']
    if type(count) is not int or count < 0:
        raise ValueError('专用后继数量无效')
    for index, (commands, earned, landing, flip) in enumerate(methods):
        if any(command not in ACTIONS for command in commands) or type(earned) is not bool or type(flip) is not bool:
            raise ValueError(f'动作 {index} 的编码无效')
        if landing is not None and (type(landing) is not int or landing not in DECODER_CELLS):
            raise ValueError(f'动作 {index} 的终点无可用解码表')
        if flip and landing is None:
            raise ValueError(f'动作 {index} 改了镜向但未切换坐标表')
    for state, row in enumerate(rows):
        if len(row) != 8:
            raise ValueError(f'读点 {state} 不含八类愿望')
        for edge in row:
            if edge == -1:
                continue
            target, method = edge
            if (type(target) is not int or type(method) is not int
                    or not 0 <= target < len(rows) or not 0 <= method < len(methods)):
                raise ValueError(f'读点 {state} 的后继或动作越界')

    rows = [[edge if edge == -1 else tuple(edge) for edge in row] for row in rows]
    specialized = frequent_edges(rows, methods, count)
    lines = ['from __builtins__ import *', f'# 完整轮时间：{params["finish"]}', '', '',
             OPENING, *decoder_sources(ORIGIN_X), PRODUCTION.format(hydration=params['hydration']), '', '',
             *reflection_source(), '', '']
    for index, method in enumerate(methods):
        lines.extend(action_source(f'step_{index}', method))
    for target, index in sorted(specialized):
        lines.extend(action_source(f'step_{index}_to_{target}', methods[index], target))
    lines.extend(dispatch_source(rows, specialized))
    lines.extend(['', '', 'if __name__ == "__main__":', '    lb_hay_single()', ''])
    return '\n'.join(lines)
