"""Generate compressed repair paths for a 27-wide pyramid."""
from builtins import abs, max, min, range, set, tuple
from textwrap import indent

from dispatch import relay, visit_order, walk
from export_m_cache_next_gen import pack
from movement import distance_block, move_block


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


def central_scans(tail_columns=None):
    if tail_columns not in (None, 1, 2):
        raise ValueError('Expected a three-way relay or one/two legacy tail columns')
    paths = {}
    for i in range(2, 14):
        columns = range(25, 13, -1) if i % 2 else range(1, 14)
        paths[i] = [(x, 3 + (i // 2) * 3) for x in columns]
    # The outer rows arrive early enough to visit two extra scan centers.
    # Leave scanner 6 on (13, 12) for the host's final step to the flower.
    order = (6, 7, 8, 9, 4, 5, 10, 11)
    if tail_columns is None:
        order += (2, 3, 12, 13)
    for outer, middle, inner in ((3, 5, 7), (12, 10, 8), (13, 11, 9)):
        if tail_columns is None:
            group = (outer, middle, inner)
            for worker, stops in zip(group, relay([paths[i] for i in group]), strict=True):
                # The entry is fixed by edge excavation. Ties retain report order.
                paths[worker] = visit_order(27, stops)
        else:
            paths[middle].extend(reversed(paths[inner][-tail_columns:]))
            del paths[inner][-tail_columns:]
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

    for i in order:
        lines.append(f'if i == {i}:')
        previous = paths[i][0]
        for point in paths[i]:
            lines.extend(f'    move({direction})' for direction in walk(27, previous, point))
            scan_column(*point)
            previous = point
        lines.append('    return found')
    rows = range(5, 23) if tail_columns is None else range(8, 20)
    assert seen == {(x, y) for x in range(1, 26) for y in rows}
    return '\n'.join(lines)


def generate(params, source):
    marker = '# PYRAMID_TABLES'
    if params or source.count(marker) != 1 or source.count('# PYRAMID_MOVEMENT') != 1:
        raise ValueError('Expected one pyramid table marker and no options')
    cells = {symbol(x, y): (x, y, pack(x, y, 27)) for x in range(1, 26) for y in range(1, 26)}
    rows = [(27 * x + y, cone(x, y)) for x, y, _ in cells.values()]
    table = f'PYR_XY = {cells!r}\n\ndef pyramid_layers(k):\n' + indent(emit(rows), '    ')
    source = source.replace('    # PYRAMID_SCANS', indent(central_scans(), '    '))
    source = source.replace('# PYRAMID_MOVEMENT', move_block(27) + '\n\n' + distance_block(27))
    return source.replace(marker, table.replace("'", '"'))
