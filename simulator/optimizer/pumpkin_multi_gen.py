"""Generate closed routes for the two workers in each pumpkin block."""
import ast
from textwrap import dedent

WORLD = 32
TARGET = 200_000_000
# Coordinates are lower-left corners, not dispatch positions.
BLOCKS = [(0, 0, 6), (7, 0, 8), (16, 0, 8), (26, 0, 6), (0, 8, 8),
          (9, 9, 7), (16, 16, 7), (17, 9, 6), (9, 17, 6), (24, 16, 8),
          (24, 7, 8), (0, 17, 8), (0, 26, 6), (8, 24, 8), (17, 24, 8), (26, 26, 6)]
DIRECTIONS = ((1, 0, 'East'), (0, 1, 'North'), (-1, 0, 'West'), (0, -1, 'South'))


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


def describe(width, height, points=None, mirror=False):
    if points is None:
        points = cycle(width, height)
    if mirror:
        points = [(width - 1 - x, y) for x, y in points]
    indices = {point: i for i, point in enumerate(points)}
    steps = [direction(nx - x, ny - y) for (x, y), (nx, ny) in zip(points, points[1:])]
    neighbors = [[(d, indices[x + dx, y + dy]) for dx, dy, d in DIRECTIONS
                  if (x + dx, y + dy) in indices] for x, y in points]
    rank = [indices.get((x, y), -1) for y in range(height) for x in range(width)]
    x, y = points[-1]
    nx, ny = points[0]
    closing = ([direction(nx - x, 0)] * int(abs(nx - x))
               + [direction(0, ny - y)] * int(abs(ny - y)))
    if (nx, y) not in indices:
        closing.reverse()
    ns = ', '.join('(' + ', '.join(f'({d}, {j})' for d, j in row) + ')' for row in neighbors)
    return (f'({tuple(points)}, ({", ".join(steps)}), ({ns}), {tuple(rank)}, '
            f'({", ".join(closing)},))')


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


def generate(params, template):
    defaults = dict(one_pass=True, water='tiered', fertilizer='tail', fertilize_limit=2,
                    early_seconds=90, force_count=3, time='该版本未实机打榜',
                    blocks=None, telemetry=False, fifo=False, merge_peek=False, sow_water=True,
                    wait_near=False, repair_water_only=False, balanced=False, mirror=False,
                    sow_repair=False, tight_eta=False, stop_at_last=False,
                    steady_water=(0.80, 0.70, 0.60))
    if template is not None or set(params) - defaults.keys():
        raise ValueError('多机南瓜生成器仅接受已知配方项')
    p = defaults | params
    blocks = checked_blocks(p['blocks'] or BLOCKS)
    jobs = tuple(map(tuple, blocks))
    if not 0 <= p['fertilize_limit'] <= 2:
        raise ValueError('每个半区每波最多施肥两次')
    lines = ['from __builtins__ import *', f'# 完整轮时间：{p["time"]}。', '', 'def lb_pumpkins():',
             '    set_world_size(32)', '    clear()', f'    dispatch(0, {len(jobs)})', '', f'JOBS = {jobs}',
             f'TARGET = {TARGET}', 'PUMPKIN = Entities.Pumpkin', 'DEAD = Entities.Dead_Pumpkin', '']
    for size in (6, 7, 8):
        left = describe(size // 2, size, mirror=p['mirror'])
        right = describe(size - size // 2, size)
        if size == 7 and p['balanced']:
            cells = {(x, y) for y in range(7) for x in range(7)}
            own = {(x, y) for x, y in cells if x < 3 or (x == 3 and y < 3)}
            left = describe(7, 7, compact_path(own))
            right = describe(7, 7, compact_path(cells - own))
        lines += [f'def paths_{size}():']
        if left == right:
            lines += [f'    route = {left}', '    return route, route', '']
        else:
            lines += [f'    return {left}, {right}', '']
    lines += dedent(f'''
        def dispatch(first, last):
            if last - first == 1:
                x, y, size = JOBS[first]
                work(x, y, size)
                return
            middle = (first + last) // 2
            child = spawn_drone(dispatch, middle, last)
            dispatch(first, middle)
            wait_for(child)

        def walk_to(x, y):
            dx = (x - get_pos_x()) % 32
            dy = (y - get_pos_y()) % 32
            if dx > 16:
                for _ in range(32 - dx):
                    move(West)
            else:
                for _ in range(dx):
                    move(East)
            if dy > 16:
                for _ in range(32 - dy):
                    move(South)
            else:
                for _ in range(dy):
                    move(North)

        def work(x, y, size):
            width = size // 2
            if size == 6:
                own, other = paths_6()
            elif size == 7:
                own, other = paths_7()
            else:
                own, other = paths_8()
            balanced = {p['balanced']} and size == 7
            if balanced:
                walk_to(x + 3, y)
            else:
                walk_to(x + width - 1, y)
            cold = True
            wave = 0
            began = get_time()
            while num_items(Items.Pumpkin) < TARGET:
                start_y = get_pos_y()
                w = water_line(size)
                if balanced:
                    entry = x + 3
                    if start_y - y < 3:
                        entry = x + 4
                    child = spawn_drone(assist, x, y, entry, 7, other, cold, w)
                    ready = half(x, y, 7, own, cold, w)
                else:
                    child = spawn_drone(assist, x + width, y, x + width, size - width, other, cold, w)
                    ready = half(x, y, width, own, cold, w)
                child_ready = wait_for(child)
                if not ready or not child_ready or num_items(Items.Pumpkin) >= TARGET:
                    break
                harvest()
                cold = False
                wave += 1
    ''').strip('\n').splitlines()
    if p['telemetry']:
        lines += ['    quick_print("block", size, x, y, wave, get_time() - began)']
    lines += ['', '']
    if p['water'] == 'tiered':
        lines += ['def water_line(size):', f'    if get_time() < {p["early_seconds"]}:', '        return 0.40',
                  '    if size == 6:', f'        return {p["steady_water"][0]}',
                  '    if size == 7:', f'        return {p["steady_water"][1]}',
                  f'    return {p["steady_water"][2]}', '']
    else:
        lines += ['def water_line(size):', '    return 0.80', '']
    lines += dedent('''
        def assist(x, y, entry, width, route, cold, w):
            for _ in range(entry - get_pos_x()):
                move(East)
            return half(x, y, width, route, cold, w)

        def wet(w):
            if get_water() < w and num_items(Items.Water) >= 32:
                use_item(Items.Water)

    ''').strip('\n').splitlines()
    lines += ['', '', 'def ready_by():', '    water = get_water()', '    now = get_time()']
    if p['tight_eta']:
        # Use the previous conservative bound to bound the number of decay ticks.
        lines += ['    if water >= 0.44:', '        return now + 3.81 / (1 + 3.32 * water)',
                  '    if water >= 0.20:', '        return now + 3.81 / (1 + 3.10 * water)',
                  '    if water >= 0.05:', '        return now + 3.81 / (1 + 2.83 * water)']
    lines += ['    return now + 3.81 / (1 + 2.7 * water)', '', '']
    lines += dedent('''

        def advance(pos, count, steps, closing):
            if pos + 1 < count:
                move(steps[pos])
                return pos + 1
            for d in closing:
                move(d)
            return 0

        def step_to(cx, cy, x, y):
            for _ in range(x - cx):
                move(East)
            for _ in range(cx - x):
                move(West)
            for _ in range(y - cy):
                move(North)
            for _ in range(cy - y):
                move(South)

        def go_near(cx, cy, x, y):
            if x < cx:
                step_to(cx, cy, x + 1, y)
                return West
            if x > cx:
                step_to(cx, cy, x - 1, y)
                return East
            if y < cy:
                step_to(cx, cy, x, y + 1)
                return South
            if y > cy:
                step_to(cx, cy, x, y - 1)
                return North
            return None

        def half(x0, y0, width, route, cold, w):
            points, steps, neighbors, rank, closing = route
            count = len(points)
            pos = rank[get_pos_x() - x0 + width * (get_pos_y() - y0)]
            eta = {}
            started = get_time()
            for i in range(count):
                if i % 4 == 0 and num_items(Items.Pumpkin) >= TARGET:
                    return False
                if cold:
                    till()
                plant(PUMPKIN)
    ''').strip('\n').splitlines()
    if p['one_pass']:
        if p['sow_water']:
            lines.append('        wet(w)')
        lines += ['        eta[pos] = ready_by()', '        now = get_time()',
                  '        for d, cell in neighbors[pos]:']
        if p['sow_repair']:
            lines += ['            if cell in eta:', '                entity = get_entity_type(d)',
                      '                if entity == DEAD:', '                    move(d)', '                    plant(PUMPKIN)',
                      '                    wet(w)', '                    eta[cell] = ready_by()',
                      '                    move(BACK[d])', '                elif eta[cell] <= now and entity == PUMPKIN:',
                      '                    eta.pop(cell)']
            lines.insert(lines.index('def half(x0, y0, width, route, cold, w):'),
                         'BACK = {East: West, West: East, North: South, South: North}\n')
        else:
            lines += ['            if cell in eta and eta[cell] <= now:',
                      '                entity = get_entity_type(d)', '                if entity == PUMPKIN:',
                      '                    eta.pop(cell)', '                elif entity == DEAD:', '                    eta[cell] = 0']
    lines += ['        pos = advance(pos, count, steps, closing)']
    if not p['one_pass']:
        lines += ['    for i in range(count):', '        if i % 4 == 0 and num_items(Items.Pumpkin) >= TARGET:',
                  '            return False', '        if not can_harvest():', '            if get_entity_type() == DEAD:',
                  '                plant(PUMPKIN)',
                  '                wet(w)' if p['repair_water_only'] else '            wet(w)',
                  '            eta[pos] = ready_by()']
        if p['stop_at_last']:
            lines += ['        if i + 1 < count:', '            pos = advance(pos, count, steps, closing)']
        else:
            lines.append('        pos = advance(pos, count, steps, closing)')
    lines += [
        *(['    pending = list(eta)', '    index = 0'] if p['fifo'] else []),
        '    doses = 0', '    visits = 0', '    while eta:',
        '        if visits % 4 == 0 and num_items(Items.Pumpkin) >= TARGET:', '            return False',
        '        visits += 1', '        now = get_time()', '        cx, cy = points[pos]',
        *(['        if index >= len(pending):', '            pending = list(eta)', '            index = 0',
           '        target = pending[index]', '        index += 1'] if p['fifo'] else
          ['        target = pick(eta, points, cx, cy, now)']), '        x, y = points[target]',
        *(['        if width == 7:',
           '            if cx == 3 and x != 3 and cy != y:',
           '                step_to(cx, cy, x, cy)', '                cx = x',
           '            elif x == 3 and cx != 3:',
           '                step_to(cx, cy, cx, y)', '                cy = y'] if p['balanced'] else []),
        '        d = go_near(cx, cy, x, y)', '        if d != None:',
        '            px = get_pos_x() - x0', '            py = get_pos_y() - y0', '            pos = rank[px + width * py]',
        *(['            key = measure()', '            if key != None and key == measure(d):',
           '                eta.pop(target)', '                continue'] if p['merge_peek'] else []),
        *(['            if len(eta) <= 3 and get_time() < eta[target]:',
           '                while get_time() < eta[target] and get_entity_type(d) == PUMPKIN:',
           '                    pass'] if p['wait_near'] else []),
        '            if eta[target] <= get_time() and get_entity_type(d) == PUMPKIN:',
        '                eta.pop(target)', '                continue', '            move(d)', '            pos = target',
        '        if can_harvest():', '            eta.pop(target)', '            continue',
        '        if get_entity_type() != PUMPKIN:', '            plant(PUMPKIN)', '            wet(w)',
        '            eta[target] = ready_by()']
    if p['fertilizer'] != 'off':
        condition = f'len(eta) <= {p["force_count"]}'
        if p['fertilizer'] == 'delay':
            condition = 'get_time() - started > 5.5'
        if p['fertilizer'] == 'window':
            condition += ' and get_time() - started > count * 0.13'
        lines += [f'        if {condition} and doses < {p["fertilize_limit"]}:',
                  '            spent, grown = force(w)', '            doses += spent', '            if grown:',
                  '                eta.pop(target)', '                continue', '            if spent:', '                eta[target] = ready_by()']
    lines += ['    return True', '', '']
    lines += dedent('''
        def pick(eta, points, cx, cy, now):
            best = 10000
            target = 0
            for cell in eta:
                x, y = points[cell]
                distance = abs(cx - x) + abs(cy - y)
                delay = eta[cell] - now
                if delay > 0:
                    distance += delay * 14
                if distance < best:
                    best = distance
                    target = cell
            return target

        def force(w):
            units = 1
            if get_water() < 0.50:
                units = 2
            # Leave one action per drone in stock and room for two live doses per half.
            if num_items(Items.Fertilizer) < 32 * units or num_items(Items.Weird_Substance) >= 491520:
                return 0, False
            if not use_item(Items.Fertilizer, units):
                return 0, False
            if get_entity_type() == DEAD:
                plant(PUMPKIN)
                wet(w)
                return 1, False
            return 1, can_harvest()

        if __name__ == "__main__":
            lb_pumpkins()
    ''').strip('\n').splitlines()
    source = '\n'.join(lines) + '\n'
    if sum(1 for _ in ast.walk(ast.parse(source))) >= 100_000:
        raise ValueError('多机南瓜生成物须低于 100,000 个 AST 节点')
    return source
