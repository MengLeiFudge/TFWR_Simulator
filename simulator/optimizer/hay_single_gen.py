"""从冻结的 T 形活动区策略生成单机干草榜脚本。"""
from itertools import product
import json


LAYOUT = ((0, 2), (1, 2), (2, 2), (0, 1))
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
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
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


def decoder_sources():
    # 镜向只会交换东西两臂，原地重抽沿用当前坐标表。
    for sign in ('f', 'r'):
        for index, cell in enumerate(LAYOUT):
            active = [pos for pos in LAYOUT if pos != cell]
            entries = []
            for role, x, y in product(range(3), repeat=3):
                if (x, y) == cell:
                    continue
                wish = 1 if role == 2 else 2 + 2 * active.index((x, y)) + role if (x, y) in active else role
                game_x = -x % 3 if sign == 'r' else x
                entries.append(f'(Entities.{ROLES[role]}, ({game_x}, {y})): {wish}')
            name = f'{sign}{index}'
            yield f'    global {name}'
            yield f'    {name} = {{{", ".join(entries)}}}'


def reflection_source():
    pairs = [('left', 'right'), *((f'f{i}', f'r{i}') for i in range(4))]
    lines = ['def reflect():', *(f'    global {name}' for pair in pairs for name in pair)]
    for left, right in pairs:
        lines.extend([f'    old = {left}', f'    {left} = {right}', f'    {right} = old'])
    return lines


def action_source(methods):
    for index, (commands, earned, landing, flip) in enumerate(methods):
        if any(command not in ACTIONS for command in commands) or type(earned) is not bool or type(flip) is not bool:
            raise ValueError(f'动作 {index} 的编码无效')
        if landing is not None and (type(landing) is not int or not 0 <= landing < len(LAYOUT)):
            raise ValueError(f'动作 {index} 的终点无效')
        if flip and landing is None:
            raise ValueError(f'动作 {index} 改了镜向但未切换坐标表')
        yield f'def step_{index}(target):'
        yield '    global plan'
        if landing is not None:
            yield '    global decode'
        yield from ('    ' + ACTIONS[command] for command in commands)
        yield '    harvest_wait()' if earned and not commands else '    harvest_full()' if earned else '    harvest()'
        yield '    plan = plans[target]'
        if flip:
            yield '    reflect()'
        if landing is not None:
            yield f'    decode = f{landing}'
        yield '    return False' if earned else '    return True'
        yield ''
        yield ''


def dispatch_source(rows, method_count):
    yield 'def prepare_plans():'
    yield '    return ('
    for state, row in enumerate(rows):
        if len(row) != 8:
            raise ValueError(f'读点 {state} 不含八类愿望')
        handlers = []
        for edge in row:
            if edge == -1:
                handlers.append('harvest')
                continue
            target, method = edge
            if (type(target) is not int or type(method) is not int
                    or not 0 <= target < len(rows) or not 0 <= method < method_count):
                raise ValueError(f'读点 {state} 的后继或动作越界')
            handlers.append(f'({target}).step_{method}')
        yield '        (' + ', '.join(handlers) + '),'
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
    lines = ['from __builtins__ import *', f'# 完整轮时间：{params["finish"]}', '', '',
             OPENING, *decoder_sources(), PRODUCTION.format(hydration=params['hydration']), '', '',
             *reflection_source(), '', '', *action_source(methods), *dispatch_source(rows, len(methods)),
             '', '', 'if __name__ == "__main__":', '    lb_hay_single()', '']
    return '\n'.join(lines)
