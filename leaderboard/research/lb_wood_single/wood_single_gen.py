"""为单机木头榜生成固定格访问、伴生派发和 2×2 折返路线。"""
from builtins import divmod, len, list, range, set, sorted, sum, tuple
import re

WIDTH = 8
TILES = range(WIDTH * WIDTH)
KINDS = ('Grass', 'Bush', 'Carrot')
DIRECTIONS = {(1, 0): 'East', (WIDTH - 1, 0): 'West', (0, 1): 'North', (0, WIDTH - 1): 'South'}
CELL_FIELDS = re.compile(r'\b(entity|wish|growing|wet_due|soil)\b')


def is_odd(cell):
    return sum(divmod(cell, WIDTH)) % 2


def restrictions(cell):
    return tuple(f'blocked_{cell}_{kind}' for kind in range(1, 3 + is_odd(cell)))


def release(cell):
    yield f'wish_{cell} = 0'
    yield from (f'{flag} = False' for flag in restrictions(cell))


def direction(start, end):
    x, y = divmod(start, WIDTH)
    nx, ny = divmod(end, WIDTH)
    return DIRECTIONS[((nx - x) % WIDTH, (ny - y) % WIDTH)]


def visit(cell):
    if is_odd(cell):
        yield f'visit_{cell}()'
    else:
        yield f'if visit_{cell}():'
        yield '    return'


def route_sources(blocks, refill_lap, tail_start, tail_every):
    yield f'if lap == {refill_lap}:'
    yield from (f'    wet_due_{cell} = True' for cell in TILES if not is_odd(cell))
    yield 'lap += 1'
    yield 'plan_finish()'
    for i, (a, b, c, d) in enumerate(blocks):
        if i and i % tail_every == 0:
            yield f'if num_items(Items.Wood) >= {tail_start}:'
            yield '    plan_finish()'
        odd, even = (b, c) if is_odd(b) else (c, b)
        yield from visit(a)
        # 两个中间格都可就地满足时，保留实体并从入口直达出口。
        yield (f'if (not wish_{odd} or wish_{odd} == entity_{odd}) and wish_{even}'
               f' and wish_{even} == entity_{even} and not growing_{even}:')
        yield from ('    ' + line for cell in (even, odd) for line in release(cell))
        yield f'    move({direction(a, d)})'
        yield 'else:'
        yield f'    move({direction(a, b)})'
        yield from ('    ' + line for line in visit(b))
        yield f'    move({direction(b, c)})'
        yield from ('    ' + line for line in visit(c))
        yield f'    move({direction(c, d)})'
        yield from visit(d)
        yield f'move({direction(d, blocks[(i + 1) % len(blocks)][0])})'


def finish_sources(tail_start, reserve):
    yield 'def plan_finish():'
    yield '    global finish_sweep'
    yield '    wood = num_items(Items.Wood)'
    yield f'    if wood < {tail_start}:'
    yield '        return'
    yield '    live = 0'
    for cell in TILES:
        if not is_odd(cell):
            yield f'    if growing_{cell}:'
            yield '        live += 1'
    yield f'    finish_sweep = wood + live * 409600 >= {500000000 + reserve}'


def visit_source(cell, template):
    odd = is_odd(cell)
    names = [f'entity_{cell}', f'wish_{cell}', *restrictions(cell)]
    if odd:
        names.append(f'soil_{cell}')
    else:
        names.extend([f'growing_{cell}', f'wet_due_{cell}'])
    body = template.replace(f'visit_{"odd" if odd else "even"}', f'visit_{cell}')
    body = CELL_FIELDS.sub(lambda match: f'{match[0]}_{cell}', body)
    body = body.replace('    #@visit_globals', '\n'.join(f'    global {name}' for name in names))
    return body.replace('        #@release', '\n'.join('        ' + line for line in release(cell)))


def wish_sources():
    yield 'def reject_even_carrot():'
    yield '    return True'
    yield ''
    yield ''
    entries = []
    for cell in TILES:
        x, y = divmod(cell, WIDTH)
        guards = restrictions(cell)
        for kind, name in enumerate(KINDS, 1):
            function = 'reject_even_carrot'
            if kind <= len(guards):
                function = f'reject_{cell}_{kind}'
                yield f'def {function}():'
                yield f'    global wish_{cell}'
                yield from (f'    global {flag}' for flag in guards)
                yield f'    if {guards[kind - 1]}:'
                yield '        return True'
                yield f'    wish_{cell} = {kind}'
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
        if is_odd(cell):
            yield f'soil_{cell} = False'
        else:
            yield f'growing_{cell} = False'
            yield f'wet_due_{cell} = True'


def generate(params, template):
    blocks = params['blocks']
    if any(len(block) != 4 for block in blocks) or sorted(cell for block in blocks for cell in block) != list(TILES):
        raise ValueError('每个 2×2 区块须访问四格，路线须覆盖整张棋盘')
    if blocks[0][0] != 0 or params['tail_every_blocks'] < 1:
        raise ValueError('路线须由原点出发，收尾检查间隔须为正整数')
    for block in blocks:
        xs, ys = zip(*(divmod(cell, WIDTH) for cell in block))
        if len(set(xs)) != 2 or len(set(ys)) != 2:
            raise ValueError('折返必须位于同一个 2×2 区块')
    entry, visits = template.split('\n#@even\n')
    even, odd = visits.split('\n#@odd\n')
    # 只为折返省走时会释放的两格声明变量。
    middle = [cell for block in blocks for cell in block[1:3]]
    declarations = [name for cell in middle for name in (f'wish_{cell}', *restrictions(cell))]
    declarations.extend(f'wet_due_{cell}' for cell in TILES if not is_odd(cell))
    entry = entry.replace('    #@entry_globals', '\n'.join(f'    global {name}' for name in declarations))
    tail_start = params['tail_start']
    walk = route_sources(blocks, params['refill_lap'], tail_start, params['tail_every_blocks'])
    entry = entry.replace('        pass  #@walk', '\n'.join('        ' + line for line in walk))
    lines = [entry.rstrip(), '', '', *finish_sources(tail_start, params['tail_reserve']), '', '']
    for cell in TILES:
        lines.extend((visit_source(cell, odd if is_odd(cell) else even).rstrip(), '', ''))
    lines.extend((*wish_sources(), '', '', *state_sources(), '', '', 'if __name__ == "__main__":', '    lb_wood_single()', ''))
    return '\n'.join(lines)
