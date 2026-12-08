"""生成恐龙的贴边追果方向表与双半场分带路径。"""
from itertools import groupby

SIZE = 32
CELLS = SIZE * SIZE
DIRECTIONS = ("North", "East", "South", "West")
DELTAS = (SIZE, 1, -SIZE, -1)
PAIRS = ((0, 1), (0, 3), (1, 0), (1, 2), (2, 1), (2, 3), (3, 0), (3, 2))
HALF = SIZE // 2


def pursuit_rows():
    # 反向 BFS 按到苹果的距离出队，同长最短路再按累计距边界格数择优。
    pair_index = {pair: str(index) for index, pair in enumerate(PAIRS)}
    incoming = [[] for _ in range(CELLS)]
    outgoing = []
    wall_distance = []
    for tile in range(CELLS):
        x, y = tile % SIZE, tile // SIZE
        horizontal = 1 if y % 2 == 0 else 3
        vertical = 2 if x % 2 == 0 else 0
        wall_distance.append(min(x, y, SIZE - 1 - x, SIZE - 1 - y))
        options = []
        for direction, fallback in sorted(((horizontal, vertical), (vertical, horizontal))):
            stride = DELTAS[direction]
            if direction % 2 == 0:
                if not 0 <= y + stride // SIZE < SIZE:
                    continue
            elif not 0 <= x + stride < SIZE:
                continue
            neighbor = tile + stride
            options.append((neighbor, direction, fallback))
            incoming[neighbor].append(tile)
        outgoing.append(options)

    rows = []
    for apple in range(CELLS):
        distance = [-1] * CELLS
        distance[apple] = 0
        order = [apple]
        for tile in order:
            for previous in incoming[tile]:
                if distance[previous] < 0:
                    distance[previous] = distance[tile] + 1
                    order.append(previous)
        assert len(order) == CELLS
        cost = [0] * CELLS
        row = [''] * CELLS
        for tile in order:
            neighbor, direction, fallback = min(outgoing[tile], key=lambda entry: (
                distance[entry[0]], cost[entry[0]] + wall_distance[entry[0]]
            ))
            cost[tile] = cost[neighbor] + wall_distance[neighbor]
            row[tile] = pair_index[direction, fallback]
        rows.append(''.join(row))
    return rows


def tree_band(height, root_row, column):
    # 局部 x=1 是脊线。2×2 小环先横接，再沿 column 竖接，最后接入脊线。
    edges = {}

    def join(a, b):
        edges.setdefault(a, set()).add(b)
        edges.setdefault(b, set()).add(a)

    def splice(a, b, c, d):
        edges[a].remove(b)
        edges[b].remove(a)
        edges[c].remove(d)
        edges[d].remove(c)
        join(a, c)
        join(b, d)

    for y in range(height - 1):
        join(1 + HALF * y, 1 + HALF * (y + 1))
    for y in range(0, height, 2):
        for x in range(2, HALF, 2):
            a = x + HALF * y
            join(a, a + 1)
            join(a + 1, a + HALF + 1)
            join(a + HALF + 1, a + HALF)
            join(a + HALF, a)
        for x in range(3, HALF - 1, 2):
            a = x + HALF * y
            splice(a, a + HALF, a + 1, a + HALF + 1)
    for y in range(1, height - 1, 2):
        a = column + HALF * y
        splice(a, a + 1, a + HALF, a + HALF + 1)
    a = 1 + HALF * root_row
    splice(a, a + HALF, a + 1, a + HALF + 1)

    result = []
    tile, previous = 1, -1
    while True:
        result.append(tile)
        successors = edges[tile] - {previous}
        if not successors:
            break
        previous, tile = tile, successors.pop()
    assert len(result) == len(set(result)) == (HALF - 1) * height
    assert result[-1] == 1 + HALF * (height - 1)
    return result


def comb_band(height):
    return [x + HALF * y for y in range(height)
            for x in (range(1, HALF) if y % 2 == 0 else range(HALF - 1, 0, -1))]


def band_choices(height):
    variants = [comb_band(height)]
    variants.extend(tree_band(height, y, x) for y in range(0, height, 2) for x in range(2, HALF, 2))
    variants.extend([tile % HALF + (height - 1 - tile // HALF) * HALF for tile in reversed(path)]
                    for path in variants[:])
    best = [0] * (height * HALF)
    distance = [height * HALF] * (height * HALF)
    for choice, path in enumerate(variants):
        for index, tile in enumerate(path):
            if index < distance[tile]:
                distance[tile] = index
                best[tile] = choice
    used = sorted(set(best))
    remap = {choice: index for index, choice in enumerate(used)}
    return [variants[choice] for choice in used], [remap[choice] for choice in best]


def symbol(number):
    return chr(0x4E00 + number)


def run_symbol(direction, length):
    return chr(0x5100 + SIZE * direction + length - 1)


def literal_list(rows):
    return "[\n" + ",\n".join("        " + repr(row) for row in rows) + "\n    ]"


def direction_pairs_source(pairs):
    entries = (f"{str(i)!r}: ({DIRECTIONS[d]}, {DELTAS[d]}, {DIRECTIONS[f]}, {DELTAS[f]})"
               for i, (d, f) in enumerate(pairs))
    return "{" + ", ".join(entries) + "}"


def world_tile(side, local):
    x, y = local % HALF, local // HALF
    if side == 0:
        return HALF + x + SIZE * y
    return HALF - 1 - x + SIZE * (SIZE - 1 - y)


def handoff_routes():
    # 右半场从 (17, 0) 开始，左半场沿同一条梳形路径旋转 180°。
    band = comb_band(SIZE)
    order = [world_tile(0, tile) for tile in band]
    order.extend(world_tile(0, HALF * y) for y in range(SIZE - 1, 0, -1))
    order.extend(world_tile(1, HALF * y) for y in range(SIZE - 2, -1, -1))
    order.extend(world_tile(1, tile) for tile in band)
    order.extend((HALF - 1, HALF))
    assert len(order) == len(set(order)) == CELLS
    routes = [''] * CELLS
    deltas = ((0, 1), (1, 0), (0, -1), (-1, 0))
    for tile, neighbor in zip(order, order[1:] + order[:1]):
        x, y = tile % SIZE, tile // SIZE
        directions = [d for d, (dx, dy) in enumerate(deltas)
                      if 0 <= x + dx < SIZE and 0 <= y + dy < SIZE]
        direction = DELTAS.index(neighbor - tile)
        directions.remove(direction)
        lane = (1 if y % 2 == 0 else 3, 2 if x % 2 == 0 else 0)
        fallback = next((d for d in directions if d in lane), directions[0])
        routes[tile] = (f'({DIRECTIONS[direction]}, {DELTAS[direction]}, '
                        f'{DIRECTIONS[fallback]}, {DELTAS[fallback]})')
    return routes


def straight_runs_source():
    return "\n\n".join(
        f"def run_{steps:02d}(direction):\n" + "\n".join(["    move(direction)"] * steps)
        for steps in range(1, SIZE + 1)
    )


def bridge_runs_source():
    blocks = []
    for direction, axis, first, last, distance, remaining in (
        ('East', 'x', 'start <= ax', 'ax < end', 'ax - start', 'end - start'),
        ('West', 'x', 'start >= ax', 'ax > end', 'start - ax', 'start - end'),
        ('North', 'y', 'start <= ay', 'ay < end', 'ay - start', 'end - start'),
        ('South', 'y', 'start >= ay', 'ay > end', 'start - ay', 'start - end'),
    ):
        other = 'ay' if axis == 'x' else 'ax'
        blocks.append(f'''def walk_{direction.lower()}(start, end, line, ax, ay, eaten, runs):
    while line == {other} and {first} and {last}:
        runs[{distance}]({direction})
        start = a{axis}
        if eaten == 1022:
            move({direction})
            return ax, ay, 1023
        ax, ay = measure()
        eaten += 1
    runs[{remaining}]({direction})
    return ax, ay, eaten''')
    return '\n\n\n'.join(blocks)


def band_source(maximum):
    walks, positions, choices = [], [], []
    closings = (run_symbol(0, 1), run_symbol(3, 1))
    codes = {(0, 1), (3, 1)}
    deltas = (HALF, 1, -HALF, -1)
    for height in range(2, maximum + 1, 2):
        variants, best = band_choices(height)
        encoded_walks, encoded_positions = [], []
        for path in variants:
            directions = (deltas.index(b - a) for a, b in zip(path, path[1:]))
            runs = [(direction, sum(1 for _ in steps)) for direction, steps in groupby(directions)]
            codes.update(runs)
            walk = ''.join(run_symbol(d, n) for d, n in runs)
            encoded_walks.append(tuple(walk + closing for closing in closings))
            inverse = [0] * (height * HALF)
            for index, tile in enumerate(path):
                inverse[tile] = index
            encoded_positions.append(''.join(map(symbol, inverse)))
        walks.append(encoded_walks)
        positions.append(encoded_positions)
        choices.append(''.join(map(symbol, best)))
    assert max(length for _, length in codes) <= SIZE
    numbers = ', '.join(f'{symbol(n)!r}: {n}' for n in range(HALF * maximum))
    run_codes = []
    local_tiles = []
    for side in range(2):
        entries = (f'{run_symbol(d, n)!r}: (run_{n:02d}, {DIRECTIONS[(d + 2 * side) % 4]}, {n})'
                   for d, n in sorted(codes))
        run_codes.append('{' + ', '.join(entries) + '}')
        local = [-CELLS] * CELLS
        for tile in range(HALF * SIZE):
            local[world_tile(side, tile)] = tile
        local_tiles.append(local)
    follows = '[\n' + ',\n'.join('        ' + route for route in handoff_routes()) + '\n    ]'
    return '\n'.join((
        '    follows = ' + follows,
        '    walks = ' + literal_list(walks),
        '    positions = ' + literal_list(positions),
        '    best = ' + literal_list(choices),
        '    numbers = {' + numbers + '}',
        '    run_codes = [\n        ' + ',\n        '.join(run_codes) + '\n    ]',
        '    local_tiles = ' + literal_list(local_tiles),
    ))


def generate(params, template):
    switch = params['switch']
    maximum = params['band_height']
    time = params['time']
    if type(switch) is not int or not 1 < switch < CELLS - 1:
        raise ValueError('交接果数必须在 2～1022 之间')
    if type(maximum) is not int or maximum not in range(2, SIZE + 1, 2):
        raise ValueError('分带上限必须为 2～32 的偶数')
    if not isinstance(time, str) or not time or len(time.splitlines()) != 1:
        raise ValueError('完整轮时间必须为单行文本')
    replacements = {
        '# 完整轮时间：见单榜文档。': '# 完整轮时间：' + time,
        '            if eaten == SWITCH_APPLES:': f'            if eaten == {switch}:',
        '                limit = min(MAX_BAND_HEIGHT, 32 - 2 * tooth)':
            f'                limit = min({maximum}, 32 - 2 * tooth)',
        '    pairs = DIRECTION_PAIRS': '    pairs = ' + direction_pairs_source(PAIRS),
        '#@straight_runs': straight_runs_source(),
        '#@bridge_runs': bridge_runs_source(),
        '    #@band_tables': band_source(maximum),
        '    #@direction_policy': '    return ' + literal_list(pursuit_rows()),
    }
    for marker, replacement in replacements.items():
        if template.count(marker) != 1:
            raise ValueError(f'恐龙母版应包含一个生成标记 {marker!r}')
        template = template.replace(marker, replacement)
    return template
