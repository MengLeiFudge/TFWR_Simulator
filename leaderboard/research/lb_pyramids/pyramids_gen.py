"""Generate compressed repair paths for a 27-wide pyramid."""
from textwrap import indent


def symbol(x, y):
    return chr(0x4E00 + 27 * x + y)


def cone(ex, ey):
    radius = min(ex, ey, 26 - ex, 26 - ey, 6)
    layers = [''] * (2 * radius + 2)
    flip = abs(ey - 13) < abs(ex - 13)
    a, b = (ey, ex) if flip else (ex, ey)
    reverse = False
    for u in range(max(1, a - radius), min(25, a + radius) + 1):
        limit = min(radius, (13 - abs(u - 13)) // 2) - abs(u - a)
        if limit < 0:
            continue
        columns = range(max(b - limit, 1), min(b + limit, 25) + 1)
        for v in reversed(columns) if reverse else columns:
            x, y = (v, u) if flip else (u, v)
            top = min(13, 14 - max(abs(x - 13), abs(y - 13)))
            bottom = max(1, 2 * (abs(x - ex) + abs(y - ey)))
            for level in range(bottom + 1, top + 1):
                layers[level] += symbol(x, y)
        reverse = not reverse
    return tuple(layers)


def emit(rows):
    if len(rows) == 1:
        return f'return {rows[0][1]!r}\n'
    mid = len(rows) // 2
    return f'if k < {rows[mid][0]}:\n' + indent(emit(rows[:mid]), '    ') + emit(rows[mid:])


def central_scans(tail_columns=2):
    assert tail_columns in (1, 2)
    lines = []
    seen = set()

    def scan_column(x, y):
        for yy, direction in ((y - 1, 'South'), (y, ''), (y + 1, 'North')):
            assert (x, yy) not in seen, (x, yy)
            seen.add((x, yy))
            height = 14 - max(abs(x - 13), abs(yy - 13))
            lines.extend([
                f'    while get_pos_z({direction}) > floor + {height}:',
                '        if get_world_size() != 27 or get_time() > deadline:',
                '            return [(-3, y, 0)]',
                f'    if get_ground_type({direction}) != sand:',
                f'        report_hole(found, {x}, {yy}, floor)',
            ])

    for i, columns in ((6, range(1, 14)), (7, range(25, 13 + tail_columns, -1)),
                       (8, range(1, 14 - tail_columns)), (9, range(25, 13 + tail_columns, -1)),
                       (4, range(1, 14)), (5, range(25, 13, -1)),
                       (10, range(1, 14)), (11, range(25, 13, -1))):
        y = 3 + (i // 2) * 3
        lines.append(f'if i == {i}:')
        for x in columns:
            if x != columns.start:
                lines.append('    move(d)')
            scan_column(x, y)
        if i in (5, 10, 11):
            vertical = 'North' if i == 5 else 'South'
            y += 3 if i == 5 else -3
            lines.extend([f'    move({vertical})'] * 3)
            x = columns[-1]
            scan_column(x, y)
            if tail_columns == 2:
                lines.append('    move(West)' if i == 10 else '    move(East)')
                scan_column(x - 1 if i == 10 else x + 1, y)
        lines.append('    return found')
    assert seen == {(x, y) for x in range(1, 26) for y in range(8, 20)}
    return '\n'.join(lines)


def generate(params, source):
    marker = '# PYRAMID_TABLES'
    if params or source.count(marker) != 1:
        raise ValueError('Expected one pyramid table marker and no options')
    cells = {symbol(x, y): (x, y) for x in range(1, 26) for y in range(1, 26)}
    rows = [(27 * x + y, cone(x, y)) for x, y in cells.values()]
    table = f'PYR_XY = {cells!r}\n\ndef pyramid_layers(k):\n' + indent(emit(rows), '    ')
    source = source.replace('    # PYRAMID_SCANS', indent(central_scans(), '    '))
    return source.replace(marker, table.replace("'", '"'))
