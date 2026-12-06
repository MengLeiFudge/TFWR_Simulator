"""从四格活动区的伴生策略生成单机干草榜脚本。"""
from collections import Counter
from itertools import product


BUSH, TREE = 8, 9
FIXED, MISS = 0, 1
ROLES = ('Bush', 'Tree', 'Carrot')
COMMANDS = {'X': 'horizontal()', 'Y': 'vertical()',
            'B': 'plant(Entities.Bush)', 'T': 'plant(Entities.Tree)'}


def offset_weights():
    # Growable.ChooseCompanion 拒绝菱形边界外和环绕后指向自己的偏移。
    offsets = Counter((dx % 3, dy % 3) for dx, dy in product(range(-3, 4), repeat=2)
                      if abs(dx) + abs(dy) <= 3 and (dx % 3 or dy % 3))
    horizontal, vertical, diagonal = offsets[1, 0], offsets[0, 1], offsets[1, 1]
    total = sum(offsets.values())
    outside = total - horizontal - vertical - diagonal
    return outside, total + outside, horizontal, horizontal, vertical, vertical, diagonal, diagonal


def matched(cells):
    wish = cells[0]
    if wish == FIXED:
        return True
    if not 2 <= wish < BUSH:
        return False
    target, role = divmod(wish - 2, 2)
    return cells[target + 1] == BUSH + role


def solve(params):
    weights = offset_weights()
    probability = [weight / sum(weights) for weight in weights]
    reward = params['reward']
    harvest_cost = params['harvest_cost']
    move_cost = params['move_cost']
    plant_cost = params['plant_cost']
    wait_cost = params['wait_cost']

    # 每状态按脚下、横邻、纵邻、对角编码。移动交换相对槽位。
    # 收割产生唯一的随机转移，同一后三格共用后继期望。
    actions = []
    for fresh, a, b, c, d in product(range(2), *(range(10) for _ in range(4))):
        tail = b * 100 + c * 10 + d
        earned = reward if matched((a, b, c, d)) else reward / 160 if a < BUSH else 0
        paid = (0 if fresh else earned) - harvest_cost
        options = [(-1 - tail, paid, 'H'), (b * 1000 + a * 100 + d * 10 + c, -move_cost, 'X'),
                   (c * 1000 + d * 100 + a * 10 + b, -move_cost, 'Y')]
        if a < BUSH:
            options.extend([(8000 + tail, -plant_cost, 'B'), (9000 + tail, -plant_cost, 'T')])
            if fresh:
                options.append((a * 1000 + tail, -wait_cost, 'W'))
        actions.append(options)

    values = [0.0] * len(actions)
    for _ in range(params['iterations'] + 1):
        after_harvest = [sum(values[10000 + wish * 1000 + tail] * p for wish, p in enumerate(probability))
                         for tail in range(1000)]
        next_values = []
        policy = []
        for options in actions:
            best = float('-inf')
            picked = None
            for destination, payment, action in options:
                score = payment + (values[destination] if destination >= 0 else after_harvest[-1 - destination])
                if score > best:
                    best = score
                    picked = action
            next_values.append(best)
            policy.append(picked)
        offset = (values[0] + next_values[0]) * 0.5
        values = [(old + new) * 0.5 - offset for old, new in zip(values, next_values)]
    return policy


def run_to_harvest(policy, reader, wish):
    cells = (wish, *reader)
    fresh = 1
    commands = []
    seen = set()
    while (fresh, cells) not in seen:
        seen.add((fresh, cells))
        a, b, c, d = cells
        action = policy[fresh * 10000 + a * 1000 + b * 100 + c * 10 + d]
        if action == 'H':
            return tuple(commands), not fresh and matched(cells), (b, c, d)
        if action == 'X':
            cells = (b, a, d, c)
        elif action == 'Y':
            cells = (c, d, a, b)
        elif action == 'B':
            cells = (BUSH, b, c, d)
        elif action == 'T':
            cells = (TREE, b, c, d)
        if action != 'W':
            commands.append(action)
        # 等熟由生成后的收割门槛兑现，移动期间的实际生长也计入。
        fresh = 0
    raise ValueError(f'收割前的确定性动作形成循环 {reader}, {wish}')


def observations(x, y):
    for kind, px, py in product(range(3), range(3), range(3)):
        if (px, py) == (x, y):
            continue
        if kind == 2:
            wish = MISS
        elif px == 2 or py == 0:
            wish = FIXED if kind == 0 else MISS
        else:
            wish = 2 * ((px != x) + 2 * (py != y)) + kind
        yield (kind, px, py), wish


def compile_readers(policy):
    # 初次收割后，其余三个活动格是愿望未知的原生草，可作普通草处理。
    start = (MISS, MISS, MISS)
    readers = [start]
    indices = {start: 0}
    rows = []
    for reader in readers:
        row = []
        for wish in range(8):
            commands, earned, target = run_to_harvest(policy, reader, wish)
            if target not in indices:
                indices[target] = len(readers)
                readers.append(target)
            row.append((commands, earned, indices[target]))
        rows.append(row)

    # 相同愿望对应相同动作、收益和后继时，共用读点。
    groups = [0] * len(rows)
    while True:
        classes = {}
        next_groups = []
        for row in rows:
            signature = tuple((commands, earned, groups[target]) for commands, earned, target in row)
            next_groups.append(classes.setdefault(signature, len(classes)))
        if next_groups == groups:
            break
        groups = next_groups
    unique = {}
    for row, group in zip(rows, groups):
        unique.setdefault(group, [(commands, earned, groups[target]) for commands, earned, target in row])
    return [unique[i] for i in range(len(unique))]


def decode_tables():
    lines = []
    for name, x, y in (('decode', 1, 2), ('decode_h', 0, 2), ('decode_v', 1, 1), ('decode_both', 0, 1)):
        entries = [f'(Entities.{ROLES[kind]}, ({px}, {py})): {wish}'
                   for (kind, px, py), wish in observations(x, y)]
        lines += [f'    global {name}', f'    {name} = {{{", ".join(entries)}}}']
    return lines


def movement_functions():
    lines = []
    for function, axis, other in (('horizontal', 'h', 'v'), ('vertical', 'v', 'h')):
        pairs = [(f'{axis}_dir', f'{axis}_back'), ('decode', f'decode_{axis}'),
                 (f'decode_{other}', 'decode_both')]
        lines += ['', '', f'def {function}():', *(f'    global {name}' for pair in pairs for name in pair),
                  f'    move({axis}_dir)']
        # 三次普通赋值交换引用，移动后选择对应的绝对坐标表。
        for left, right in pairs:
            lines += [f'    previous = {left}', f'    {left} = {right}', f'    {right} = previous']
    return lines


def generate(params, template):
    rows = compile_readers(solve(params))
    lines = ['from __builtins__ import *', f'# 完整轮时间：{params["finish"]}', '', '',
             'def lb_hay_single():', '    global plan', '    set_world_size(3)',
             '    # 活动区外铺五株灌木，其他三个活动格从原生草开始。']
    for direction in ('East', 'East', 'North', 'North', 'West'):
        lines += ['    plant(Entities.Bush)', f'    move({direction})']
    lines += ['    global h_dir', '    global h_back', '    global v_dir', '    global v_back',
              '    h_dir = West', '    h_back = East', '    v_dir = South', '    v_back = North', *decode_tables(),
              '    harvest()', '    plan = plans[0]', '    # 每次跳出内循环都已兑现一次满伴生收获。',
              '    for _ in range(1221):', '        while plan[decode[get_companion()]]():', '            continue',
              '', '', 'def harvest_full():', '    if not can_harvest():',
              f'        if get_water() < {params["hydration"]}:', '            if num_items(Items.Water) >= 4:',
              '                use_item(Items.Water, 4)', '        while not can_harvest():',
              '            pass', '    harvest()', '', '', 'def reroll():', '    harvest()', '    return True']
    lines += movement_functions()
    lines += ['', '', 'def harvest_wait():', '    # 这株草刚重抽，灌水动作计入本来就要等的成熟时间。',
              '    if num_items(Items.Water) >= 4:', '        use_item(Items.Water, 4)',
              '    while not can_harvest():', '        continue', '    harvest()']

    commands = {}
    tables = []
    wish_order = list(dict.fromkeys(wish for _, wish in observations(0, 1)))
    for state, row in enumerate(rows):
        handlers = [''] * len(row)
        for wish in wish_order:
            actions, earned, target = row[wish]
            if not actions and not earned and target == state:
                handlers[wish] = 'reroll'
            else:
                number = commands.setdefault((actions, earned), len(commands))
                # 游戏允许在数值上绑定函数的首参。动作相同的边共用函数。
                handlers[wish] = f'({target}).step_{number}'
        tables.append('    (' + ', '.join(handlers) + '),')
    for (actions, earned), number in commands.items():
        lines += ['', '', f'def step_{number}(target):', '    global plan']
        lines += ['    ' + COMMANDS[action] for action in actions]
        harvest = 'harvest_wait()' if earned and not actions else 'harvest_full()' if earned else 'harvest()'
        lines += ['    ' + harvest, '    plan = plans[target]', '    return False' if earned else '    return True']
    lines += ['', '', 'plans = (', *tables, ')', '', '', 'if __name__ == "__main__":', '    lb_hay_single()', '']
    return '\n'.join(lines)
