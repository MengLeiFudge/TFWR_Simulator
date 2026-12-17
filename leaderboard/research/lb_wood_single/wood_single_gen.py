"""为单机木头榜生成多米诺巡回、固定格访问和伴生派发。"""
from builtins import divmod, len, range, set, sorted, tuple
import re

WIDTH = 8
TILES = range(WIDTH * WIDTH)
KINDS = ('Grass', 'Bush', 'Carrot')
DIRECTIONS = {(1, 0): 'East', (WIDTH - 1, 0): 'West', (0, 1): 'North', (0, WIDTH - 1): 'South'}
CELL_FIELDS = re.compile(r'\b(entity|wish|growing|wet_due|soil|dirty)\b')


def is_support(cell):
    x, y = divmod(cell, WIDTH)
    return (x // 2 + y) % 2


def restrictions(cell):
    return tuple(f'blocked_{cell}_{kind}' for kind in range(1, 3 + is_support(cell)))


def release(cell):
    yield f'wish_{cell} = 0'
    yield from (f'{flag} = False' for flag in restrictions(cell))
    if is_support(cell):
        yield f'dirty_{cell} = False'


def direction(start, end):
    x, y = divmod(start, WIDTH)
    nx, ny = divmod(end, WIDTH)
    return DIRECTIONS[((nx - x) % WIDTH, (ny - y) % WIDTH)]


def domino_stations():
    stations = []
    q = y = 0
    for _ in range(16):
        a = 2 * q * WIDTH + y
        b = a + WIDTH
        next_q = (q + 1) % 4
        next_y = (y + (-1 if q == 3 else 1)) % WIDTH
        u = b - y + next_y
        v = 2 * next_q * WIDTH + y
        next_a = v - y + next_y
        stations.append((a, b, u, v, next_a))
        q, y = next_q, next_y
    if (q, y) != (0, 0):
        raise ValueError('多米诺巡回须回到原点')
    if sorted(cell for a, b, _, _, _ in stations for cell in (a, b)) != [cell for cell in TILES if not is_support(cell)]:
        raise ValueError('多米诺端点须遍历全部核心格')
    if sorted(cell for _, _, u, v, _ in stations for cell in (u, v)) != [cell for cell in TILES if is_support(cell)]:
        raise ValueError('每个支撑格须恰好归属一处过道')
    return stations


def visit_core(cell):
    yield f'if visit_{cell}():'
    yield '    return'


def route_sources(stations, east_first, refill_period, tail_start, tail_every, fast=False):
    yield f'if not (lap % {refill_period}):'
    yield from (f'    wet_due_{cell} = True' for a, b, _, _, _ in stations for cell in (a, b))
    yield 'lap += 1'
    if not fast:
        yield 'plan_finish()'
    for i, (a, b, u, v, next_a) in enumerate(stations):
        if not fast and i and i % tail_every == 0:
            yield f'if num_items(Items.Wood) >= {tail_start}:'
            yield '    plan_finish()'
        if fast:
            yield f'visit_fast_{a}()'
            yield 'move(East)'
            yield f'visit_fast_{b}()'
        else:
            yield from visit_core(a)
            yield 'move(East)'
            yield from visit_core(b)
        first, second = (v, u) if i in east_first else (u, v)
        # 同一过道的两个支撑都需改种时，返回右树再走另一侧。
        yield f'if dirty_{first}:'
        yield f'    move({direction(b, first)})'
        yield f'    visit_{first}()'
        yield f'    if dirty_{second}:'
        yield f'        move({direction(first, b)})'
        yield f'        move({direction(b, second)})'
        yield f'        visit_{second}()'
        yield f'        move({direction(second, next_a)})'
        yield '    else:'
        yield from ('        ' + line for line in release(second))
        yield f'        move({direction(first, next_a)})'
        yield 'else:'
        yield from ('    ' + line for line in release(first))
        yield f'    move({direction(b, second)})'
        yield f'    visit_{second}()'
        yield f'    move({direction(second, next_a)})'


def finish_sources(tail_start, reserve):
    yield 'def plan_finish():'
    yield '    global finish_sweep'
    yield '    wood = num_items(Items.Wood)'
    yield f'    if wood < {tail_start}:'
    yield '        return'
    yield '    live = 0'
    for cell in TILES:
        if not is_support(cell):
            yield f'    if growing_{cell}:'
            yield '        live += 1'
    yield f'    finish_sweep = wood + live * 409600 >= {500000000 + reserve}'


def visit_source(cell, template, fast=False):
    support = is_support(cell)
    names = [f'entity_{cell}', f'wish_{cell}', *restrictions(cell)]
    if support:
        names.extend([f'soil_{cell}', f'dirty_{cell}'])
    else:
        names.extend([f'growing_{cell}', f'wet_due_{cell}'])
    if support:
        body = template.replace('visit_support', f'visit_{cell}')
    elif fast:
        body = template.replace('visit_core_fast', f'visit_fast_{cell}')
    else:
        body = template.replace('visit_core', f'visit_{cell}')
    body = CELL_FIELDS.sub(lambda match: f'{match[0]}_{cell}', body)
    body = body.replace('    #@visit_globals', '\n'.join(f'    global {name}' for name in names))
    indent = '    ' if support else '        '
    return body.replace(indent + '#@release', '\n'.join(indent + line for line in release(cell)))


def wish_sources(stations):
    other_side = {cell: other for _, _, u, v, _ in stations for cell, other in ((u, v), (v, u))}
    yield 'def reject_core_carrot():'
    yield '    return True'
    yield ''
    yield ''
    entries = []
    for cell in TILES:
        x, y = divmod(cell, WIDTH)
        support = is_support(cell)
        guards = restrictions(cell)
        for kind, name in enumerate(KINDS, 1):
            function = 'reject_core_carrot'
            if kind <= len(guards):
                function = f'reject_{cell}_{kind}'
                yield f'def {function}():'
                if support:
                    yield f'    global dirty_{cell}'
                yield f'    global wish_{cell}'
                yield from (f'    global {flag}' for flag in guards)
                yield f'    if {guards[kind - 1]}:'
                yield '        return True'
                if name == 'Carrot':
                    # 已有一侧需改种时，重抽会新增折返的胡萝卜请求。
                    yield f'    if dirty_{other_side[cell]} and not dirty_{cell} and entity_{cell} != 3:'
                    yield '        return True'
                yield f'    wish_{cell} = {kind}'
                if support:
                    yield f'    dirty_{cell} = entity_{cell} != {kind}'
                yield from (f'    {flag} = True' for i, flag in enumerate(guards, 1) if i != kind)
                yield '    return False'
                yield ''
                yield ''
            entries.append(f'    (Entities.{name}, ({x}, {y})): {function},')
    yield 'REJECT_WISH = {'
    yield from entries
    yield '}'


def state_sources():
    for cell in TILES:
        yield f'entity_{cell} = 1'
        yield from release(cell)
        if is_support(cell):
            yield f'soil_{cell} = False'
        else:
            yield f'growing_{cell} = False'
            yield f'wet_due_{cell} = True'


def generate(params, template):
    stations = domino_stations()
    east_first = set(params['east_first_stations'])
    if east_first - set(range(len(stations))):
        raise ValueError('支撑过道顺序须引用有效站号')
    if params['refill_period'] < 1 or params['tail_every_stations'] < 1:
        raise ValueError('轮灌周期和收尾检查间隔须为正整数')
    entry, sections = template.split('\n#@common\n')
    shared, visits = sections.split('\n#@core_fast\n')
    core_fast, rest = visits.split('\n#@core\n')
    core, support = rest.split('\n#@support\n')
    declarations = []
    for cell in TILES:
        if is_support(cell):
            declarations.extend([f'wish_{cell}', *restrictions(cell), f'dirty_{cell}'])
        else:
            declarations.append(f'wet_due_{cell}')
    entry = entry.replace('    #@entry_globals', '\n'.join(f'    global {name}' for name in declarations))
    tail_start = params['tail_start']
    walk_fast = route_sources(stations, east_first, params['refill_period'], tail_start, params['tail_every_stations'], fast=True)
    walk = route_sources(stations, east_first, params['refill_period'], tail_start, params['tail_every_stations'], fast=False)
    entry = entry.replace('        pass  #@walk_fast', '\n'.join('        ' + line for line in walk_fast))
    entry = entry.replace('        pass  #@walk', '\n'.join('        ' + line for line in walk))
    lines = [entry.rstrip(), '', '', *finish_sources(tail_start, params['tail_reserve']), '', '', shared.rstrip(), '', '']
    for cell in TILES:
        if is_support(cell):
            lines.extend((visit_source(cell, support).rstrip(), '', ''))
        else:
            lines.extend((visit_source(cell, core_fast, fast=True).rstrip(), '', ''))
            lines.extend((visit_source(cell, core, fast=False).rstrip(), '', ''))
    lines.extend((*wish_sources(stations), '', '', *state_sources(), '', '', 'if __name__ == "__main__":', '    lb_wood_single()', ''))
    return '\n'.join(lines)
