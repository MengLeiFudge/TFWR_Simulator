"""生成恐龙的交错网格方向表与完整覆盖的分带路径。"""
from collections import deque
from itertools import groupby

SIZE = 32
CELLS = SIZE * SIZE
DIRECTIONS = ("North", "East", "South", "West")
DELTAS = (SIZE, 1, -SIZE, -1)
PAIRS = ((0, 1), (0, 3), (1, 0), (1, 2), (2, 1), (2, 3), (3, 0), (3, 2))


def pursuit_rows():
    # 每格保留原交错网格的一条横边和一条竖边。反向 BFS 为每颗苹果给出空棋盘距离。
    pair_index = {pair: str(index) for index, pair in enumerate(PAIRS)}
    incoming = [[] for _ in range(CELLS)]
    outgoing = []
    for tile in range(CELLS):
        x, y = tile % SIZE, tile // SIZE
        horizontal = 1 if y % 2 == 0 else 3
        vertical = 2 if x % 2 == 0 else 0
        options = []
        if 0 <= x + DELTAS[horizontal] < SIZE:
            options.append((tile + DELTAS[horizontal], horizontal, vertical))
        if 0 <= y + DELTAS[vertical] // SIZE < SIZE:
            options.append((tile + DELTAS[vertical], vertical, horizontal))
        outgoing.append(options)
        for neighbor, _, _ in options:
            incoming[neighbor].append(tile)

    rows = []
    for apple in range(CELLS):
        distance = [CELLS] * CELLS
        distance[apple] = 0
        queue = deque([apple])
        while queue:
            tile = queue.popleft()
            for previous in incoming[tile]:
                if distance[previous] == CELLS:
                    distance[previous] = distance[tile] + 1
                    queue.append(previous)
        ax, ay = apple % SIZE, apple // SIZE
        row = []
        for tile, options in enumerate(outgoing):
            prefer_vertical = abs(tile % SIZE - ax) >= abs(tile // SIZE - ay)
            _, direction, fallback = min(
                options, key=lambda entry: (distance[entry[0]], entry[1] % 2 == prefer_vertical)
            )
            row.append(pair_index[direction, fallback])
        rows.append("".join(row))
    return rows


def tree_band(height, root_row, column):
    # x=1 是脊线。2×2 小环先横向接成双行环，再沿 column 竖接，最后接入脊线。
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
        join(1 + SIZE * y, 1 + SIZE * (y + 1))
    for y in range(0, height, 2):
        for x in range(2, SIZE, 2):
            a = x + SIZE * y
            join(a, a + 1)
            join(a + 1, a + SIZE + 1)
            join(a + SIZE + 1, a + SIZE)
            join(a + SIZE, a)
        for x in range(3, SIZE - 1, 2):
            a = x + SIZE * y
            splice(a, a + SIZE, a + 1, a + SIZE + 1)
    for y in range(1, height - 1, 2):
        a = column + SIZE * y
        splice(a, a + 1, a + SIZE, a + SIZE + 1)
    a = 1 + SIZE * root_row
    splice(a, a + SIZE, a + 1, a + SIZE + 1)

    result = []
    tile, previous = 1, -1
    while True:
        result.append(tile)
        successors = edges[tile] - {previous}
        if not successors:
            break
        previous, tile = tile, successors.pop()
    assert len(result) == len(set(result)) == (SIZE - 1) * height
    assert result[-1] == 1 + SIZE * (height - 1)
    return result


def band_choices(height):
    variants = [[x + SIZE * y for y in range(height)
                 for x in (range(1, SIZE) if y % 2 == 0 else range(SIZE - 1, 0, -1))]]
    variants.extend(tree_band(height, y, x) for y in range(0, height, 2) for x in range(2, SIZE, 2))
    variants.extend([tile % SIZE + (height - 1 - tile // SIZE) * SIZE for tile in reversed(path)]
                    for path in variants[:])
    best = [0] * (height * SIZE)
    distance = [height * SIZE] * (height * SIZE)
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


def handoff_source():
    # 保留交错网格并入梳形环时各格的主方向与备用方向。
    pair_index = {}
    codes = []
    for tile in range(CELLS):
        x, y = tile % SIZE, tile // SIZE
        if y % 2:
            if x % 2:
                pair = (0, 3) if x == 1 and y < SIZE - 1 else (3, 0)
            else:
                pair = (3, 2) if x else (2, 3)
        elif x % 2:
            pair = (1, 0) if x < SIZE - 1 else (0, 1)
        else:
            pair = (2, 1) if x == 0 and y else (1, 2)
        codes.append(str(pair_index.setdefault(pair, len(pair_index))))
    return f"    seam = {''.join(codes)!r}\n    routes = {direction_pairs_source(pair_index)}"


def straight_runs_source():
    return "\n\n".join(
        f"def run_{steps:02d}(direction):\n" + "\n".join(["    move(direction)"] * steps)
        for steps in range(1, SIZE + 1)
    )


def band_source(maximum):
    walks, positions, choices = [], [], []
    closings = (run_symbol(0, 1), run_symbol(3, 1))
    codes = {(0, 1), (3, 1), (1, 1), (2, 31)}
    for height in range(2, maximum + 1, 2):
        variants, best = band_choices(height)
        encoded_walks, encoded_positions = [], []
        for path in variants:
            directions = (DELTAS.index(b - a) for a, b in zip(path, path[1:]))
            runs = [(direction, sum(1 for _ in steps)) for direction, steps in groupby(directions)]
            codes.update(runs)
            walk = "".join(run_symbol(d, n) for d, n in runs)
            encoded_walks.append(tuple(walk + closing for closing in closings))
            inverse = [0] * (height * SIZE)
            for index, tile in enumerate(path):
                inverse[tile] = index
            encoded_positions.append("".join(map(symbol, inverse)))
        walks.append(encoded_walks)
        positions.append(encoded_positions)
        choices.append("".join(map(symbol, best)))
    assert max(length for _, length in codes) <= SIZE
    numbers = ", ".join(f"{symbol(n)!r}: {n}" for n in range(SIZE * maximum))
    run_codes = ", ".join(f"{run_symbol(d, n)!r}: (run_{n:02d}, {DIRECTIONS[d]}, {n})"
                          for d, n in sorted(codes))
    return "\n".join((
        "    walks = " + literal_list(walks),
        "    positions = " + literal_list(positions),
        "    best = " + literal_list(choices),
        "    numbers = {" + numbers + "}",
        "    run_codes = {" + run_codes + "}",
    ))


def generate(params, template):
    switch = params["switch"]
    maximum = params["band_height"]
    time = params["time"]
    if type(switch) is not int or not 1 < switch < CELLS - 1:
        raise ValueError("交接果数必须在 2～1022 之间")
    if type(maximum) is not int or maximum not in range(2, 17, 2):
        raise ValueError("分带上限必须为 2～16 的偶数")
    if not isinstance(time, str) or not time or len(time.splitlines()) != 1:
        raise ValueError("完整轮时间必须为单行文本")
    replacements = {
        "# 完整轮时间：见单榜文档。": "# 完整轮时间：" + time,
        "            if eaten == SWITCH_APPLES:": f"            if eaten == {switch}:",
        "                if limit > MAX_BAND_HEIGHT:\n                    limit = MAX_BAND_HEIGHT":
            f"                if limit > {maximum}:\n                    limit = {maximum}",
        "    pairs = DIRECTION_PAIRS": "    pairs = " + direction_pairs_source(PAIRS),
        "    #@handoff_tables": handoff_source(),
        "#@straight_runs": straight_runs_source(),
        "    #@band_tables": band_source(maximum),
        "    #@direction_policy": "    return " + literal_list(pursuit_rows()),
    }
    for marker, replacement in replacements.items():
        if template.count(marker) != 1:
            raise ValueError(f"恐龙母版应包含一个生成标记 {marker!r}")
        template = template.replace(marker, replacement)
    return template
