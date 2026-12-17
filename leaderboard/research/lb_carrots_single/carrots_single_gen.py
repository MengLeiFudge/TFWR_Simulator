"""生成单机胡萝卜的环面巡回、分格状态与伴生派发。"""
from builtins import enumerate, len, set, str
import re

KINDS = ('Grass', 'Bush', 'Tree')
CELL_FIELDS = re.compile(r'\b(entity|wish|growing|hard|soil)\b')
TARGET = 100000000
YIELD = 81920


def route(size, pattern):
    if len(pattern) != size or set(pattern) != {'North', 'East'}:
        raise ValueError('步序须为一组与田边等长的北、东移动')
    cells = []
    x = y = 0
    for step in pattern * size:
        cells.append((x, y, step))
        if step == 'North':
            y = (y + 1) % size
        else:
            x = (x + 1) % size
    if (x, y) != (0, 0) or len({(x, y) for x, y, _ in cells}) != size ** 2:
        raise ValueError('巡回须恰好遍历全图并返回原点')
    return cells


def sweep_sources(cells, name):
    yield f'def {name}():'
    for i, (_, _, step) in enumerate(cells):
        if name == 'sweep_tail':
            yield f'    if visit_{i}_tail():'
            yield '        return True'
        else:
            yield f'    visit_{i}()'
        yield f'    move({step})'
    if name == 'sweep_tail':
        yield '    return False'
    yield ''
    yield ''


def visit_sources(cells, template, tail):
    fields = ['entity', 'wish']
    replacements = {
        '        #@check_goal\n': '',
        '        #@check_remaining_cont\n': '',
        '        #@count_plant_cont\n': '',
        '    #@check_remaining\n': '',
        '    #@count_plant\n': '',
        '#@return': 'return',
    }
    suffix = ''
    if tail:
        fields.append('remaining')
        replacements.update({
            '        #@check_goal\n': '        if not remaining and num_items(Items.Carrot) >= 100000000:\n            return True\n',
            '        #@check_remaining_cont\n': '        if not remaining:\n            growing = False\n            return False\n',
            '        #@count_plant_cont\n': '        if remaining > 0:\n            remaining -= 1\n',
            '    #@check_remaining\n': '    if not remaining:\n        return False\n',
            '    #@count_plant\n': '    if remaining > 0:\n        remaining -= 1\n',
            '#@return': 'return False',
        })
        suffix = '_tail'
    fields.extend(('growing', 'hard', 'soil'))
    source = template.replace('    #@globals', '\n'.join(f'    global {field}' for field in fields))
    for marker, statement in replacements.items():
        source = source.replace(marker, statement)
    for i, _ in enumerate(cells):
        yield CELL_FIELDS.sub(lambda match: f'{match[0]}_{i}', source).replace('def visit():', f'def visit_{i}{suffix}():')
        yield ''
        yield ''


def claim_sources(cells):
    for name in KINDS:
        yield f'{name.upper()} = Entities.{name}'
    yield ''
    yield ''
    for i, _ in enumerate(cells):
        for kind, name in enumerate(KINDS, 1):
            yield f'def claim_{i}_{kind}():'
            yield f'    global wish_{i}'
            yield f'    if wish_{i}:'
            yield f'        return wish_{i} != {name.upper()}'
            yield f'    wish_{i} = {name.upper()}'
            yield '    return False'
            yield ''
            yield ''
    yield 'REJECT_WISH = {'
    for i, (x, y, _) in enumerate(cells):
        for kind, name in enumerate(KINDS, 1):
            yield f'    (Entities.{name}, ({x}, {y})): claim_{i}_{kind},'
    yield '}'
    yield ''
    yield ''


def state_sources(cells):
    yield 'remaining = -1'
    for i, _ in enumerate(cells):
        yield f'entity_{i} = GRASS'
        yield f'soil_{i} = False'
        yield f'wish_{i} = None'
        yield f'hard_{i} = False'
        yield f'growing_{i} = False'
    yield ''
    yield ''
    yield 'def count_active():'
    yield '    return ' + ' + '.join(f'growing_{i}' for i, _ in enumerate(cells))
    yield ''
    yield ''


def generate(params, template):
    cells = route(params['size'], params['pattern'])
    entry, visit = template.split('\n#@visit\n')
    # 一圈最多收全图，每格也最多留一株已接受的胡萝卜。
    entry = entry.replace('SIZE', str(params['size'])).replace('TAIL_START', str(TARGET - 2 * len(cells) * YIELD))
    entry = entry.replace('本地验收中。', params.get('finish', '本地验收中。'))
    visit = visit.rstrip().replace('WATER_THRESHOLD', str(params['water_threshold']))
    lines = [entry.rstrip(), '', '', *sweep_sources(cells, 'sweep')]
    lines.extend(visit_sources(cells, visit, tail=False))
    lines.extend(sweep_sources(cells, 'sweep_tail'))
    lines.extend(visit_sources(cells, visit, tail=True))
    lines.extend(claim_sources(cells))
    lines.extend(state_sources(cells))
    lines.extend(('if __name__ == "__main__":', '    lb_carrots_single()', ''))
    return '\n'.join(lines)
