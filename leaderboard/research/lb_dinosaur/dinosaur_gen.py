"""生成恐龙的内潜惩罚双阶段追果表、29 助手分块解包与 O(1) 双半场拉链三重可重入路径表。"""
import heapq
from itertools import groupby

SIZE = 32
CELLS = SIZE * SIZE
HALF = SIZE // 2
BAND_TO_WORLD_DIR = ("South", "East", "North", "West")
DELTAS = (SIZE, 1, -SIZE, -1)
HALF_DELTAS = (HALF, 1, -HALF, -1)
PAIRS = ((0, 1), (0, 3), (1, 0), (1, 2), (2, 1), (2, 3), (3, 0), (3, 2))
PAIR_INDEX = {pair: str(index) for index, pair in enumerate(PAIRS)}


def weighted_pursuit_rows(wall_w, hb, inward_pen):
    """反向 Dijkstra 生成 1024×1024 交错网格追果表，目标格填哨兵 '8'。"""
    incoming = [[] for _ in range(CELLS)]
    outgoing = [[] for _ in range(CELLS)]
    wd = [min(t % SIZE, t // SIZE, SIZE - 1 - t % SIZE, SIZE - 1 - t // SIZE) for t in range(CELLS)]
    for u in range(CELLS):
        x, y = u % SIZE, u // SIZE
        h_dir = 1 if y % 2 == 0 else 3
        v_dir = 2 if x % 2 == 0 else 0
        for d, fb in sorted(((h_dir, v_dir), (v_dir, h_dir))):
            s = DELTAS[d]
            if d % 2 == 0:
                if not 0 <= y + s // SIZE < SIZE:
                    continue
            elif not 0 <= x + s < SIZE:
                continue
            v = u + s
            w = (hb if (d & 1) else 1.0) + wall_w * wd[v] + (inward_pen if wd[v] > wd[u] else 0.0)
            outgoing[u].append((v, d, fb, w))
            incoming[v].append((u, w))

    rows = []
    for apple in range(CELLS):
        dist = [1e18] * CELLS
        dist[apple] = 0.0
        pq = [(0.0, apple)]
        while pq:
            du, u = heapq.heappop(pq)
            if du > dist[u]:
                continue
            for prev, w in incoming[u]:
                nd = du + w
                if nd < dist[prev]:
                    dist[prev] = nd
                    heapq.heappush(pq, (nd, prev))
        row = ['0'] * CELLS
        for u in range(CELLS):
            if u == apple:
                row[u] = '8'
            else:
                _, d, fb, _ = min(outgoing[u], key=lambda entry: (dist[entry[0]] + entry[3], entry[3]))
                row[u] = PAIR_INDEX[(d, fb)]
        rows.append(''.join(row))
    return rows


def build_zipper_cycle():
    """构造 100% 兼容交错网格的 2-Strip 双半场拉链基环（全部 k_t=0）。"""
    order = []
    for s in (1, 0):
        x0 = s * HALF
        x1 = x0 + HALF - 1
        for y in range(1, SIZE - 1):
            order.append(x1 + SIZE * y)
        for x in range(x1, x0 - 1, -1):
            order.append(x + SIZE * (SIZE - 1))
        for t in range(14, -1, -1):
            y1 = 2 * t + 2
            y0 = 2 * t + 1
            for x in range(x0, x1):
                order.append(x + SIZE * y1)
            for x in range(x1 - 1, x0 - 1, -1):
                order.append(x + SIZE * y0)
    for x in range(SIZE):
        order.append(x)
    assert len(order) == len(set(order)) == CELLS
    return order


def tree_band(height, root_row, column):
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


def build_bottom_even_w_paths(width, height):
    """构造 14×r 下半矩形的 2×2 宏格生成树哈密顿路径族（入/出口 (2*mc, r-1) -> (2*mc+1, r-1)）。"""
    m_cols = width // 2
    n_rows = height // 2

    def tree_to_path(edges, mc):
        g = {t: set() for t in range(width * height)}

        def join(a, b):
            g[a].add(b)
            g[b].add(a)

        def cut(a, b):
            g[a].remove(b)
            g[b].remove(a)

        for my in range(n_rows):
            for mx in range(m_cols):
                c00 = 2 * mx + width * (2 * my)
                c10 = c00 + 1
                c11 = c00 + width + 1
                c01 = c00 + width
                join(c00, c10)
                join(c10, c11)
                join(c11, c01)
                join(c01, c00)
        for u, v in edges:
            ux, uy = u % m_cols, u // m_cols
            vx, vy = v % m_cols, v // m_cols
            if vx == ux + 1 and vy == uy:
                a = 2 * ux + 1 + width * (2 * uy)
                b = a + width
                c = a + 1
                d = b + 1
            elif vy == uy + 1 and vx == ux:
                a = 2 * ux + width * (2 * uy + 1)
                b = a + 1
                c = a + width
                d = b + width
            else:
                raise ValueError((u, v))
            cut(a, b)
            cut(c, d)
            join(a, c)
            join(b, d)
        start = 2 * mc + width * (height - 1)
        end = start + 1
        cut(start, end)
        path = []
        cur, prev = start, -1
        while True:
            path.append(cur)
            nxts = [nxt for nxt in g[cur] if nxt != prev]
            if not nxts:
                break
            prev, cur = cur, nxts[0]
        assert len(path) == width * height and path[0] == start and path[-1] == end
        return path

    per_mc = {}
    for mc in range(m_cols):
        variants = []
        edges_a = set()
        for my in range(n_rows - 1):
            edges_a.add((my * m_cols + mc, (my + 1) * m_cols + mc))
        for my in range(n_rows):
            for mx in range(m_cols - 1):
                edges_a.add((my * m_cols + mx, my * m_cols + mx + 1))
        variants.append(tree_to_path(edges_a, mc))
        for sy in range(n_rows):
            edges_b = set()
            for mx in range(m_cols - 1):
                edges_b.add((sy * m_cols + mx, sy * m_cols + mx + 1))
            for mx in range(m_cols):
                for my in range(sy, n_rows - 1):
                    edges_b.add((my * m_cols + mx, (my + 1) * m_cols + mx))
                for my in range(0, sy):
                    edges_b.add((my * m_cols + mx, (my + 1) * m_cols + mx))
            variants.append(tree_to_path(edges_b, mc))
        for mc2 in range(m_cols):
            if mc2 == mc:
                continue
            edges_c = set()
            for my in range(n_rows - 1):
                edges_c.add((my * m_cols + mc2, (my + 1) * m_cols + mc2))
            for my in range(n_rows):
                for mx in range(m_cols - 1):
                    edges_c.add((my * m_cols + mx, my * m_cols + mx + 1))
            variants.append(tree_to_path(edges_c, mc))

        best = [0] * (width * height)
        dist = [width * height] * (width * height)
        for idx, path in enumerate(variants):
            for step, tile in enumerate(path):
                if step < dist[tile]:
                    dist[tile] = step
                    best[tile] = idx
        used = sorted(set(best))
        remap = {old: new for new, old in enumerate(used)}
        per_mc[mc] = ([variants[i] for i in used], [remap[i] for i in best])
    return per_mc


def symbol(number):
    return chr(0x4E00 + number)


def run_symbol(direction, length):
    return chr(0x5100 + SIZE * direction + length - 1)


def literal_list(rows):
    return "[\n" + ",\n".join("        " + repr(row) for row in rows) + "\n    ]"


def handoff_routes_source(zip_cyc):
    fn_names = ("n", "e", "s", "w")
    deltas = ((0, 1), (1, 0), (0, -1), (-1, 0))
    routes = [''] * CELLS
    for tile, neighbor in zip(zip_cyc, zip_cyc[1:] + zip_cyc[:1]):
        x, y = tile % SIZE, tile // SIZE
        dirs = [d for d, (dx, dy) in enumerate(deltas) if 0 <= x + dx < SIZE and 0 <= y + dy < SIZE]
        d = DELTAS.index(neighbor - tile)
        dirs.remove(d)
        lane = (1 if y % 2 == 0 else 3, 2 if x % 2 == 0 else 0)
        fb = next((dd for dd in dirs if dd in lane), dirs[0])
        routes[tile] = f"({fn_names[d]}, {neighbor}, {fn_names[fb]}, {tile + DELTAS[fb]})"
    return "[\n" + ",\n".join("        " + r for r in routes) + "\n    ]"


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


def encode_14_bottom_tables(maximum, codes):
    b_walks, b_pos, b_best, b_dist = [], [], [], []
    d14 = (14, 1, -14, -1)
    closing_south = run_symbol(0, 1)
    codes.add((0, 1))
    for r in range(2, maximum, 2):
        per_mc = build_bottom_even_w_paths(14, r)
        rw, rp, rb, rd = [], [], [], []
        for mc in range(7):
            variants, best = per_mc[mc]
            ew, ep = [], []
            for path in variants:
                dirs = [d14.index(b - a) for a, b in zip(path, path[1:])]
                runs = [(d, sum(1 for _ in g)) for d, g in groupby(dirs)]
                codes.update(runs)
                wstr = ''.join(run_symbol(d, n) for d, n in runs) + closing_south
                ew.append(wstr)
                inv = [0] * (14 * r)
                for idx, t in enumerate(path):
                    inv[t] = idx
                ep.append(''.join(map(symbol, inv)))
            dists = [variants[best[t]].index(t) for t in range(14 * r)]
            rw.append(ew)
            rp.append(ep)
            rb.append(''.join(map(symbol, best)))
            rd.append(''.join(map(symbol, dists)))
        b_walks.append(rw)
        b_pos.append(rp)
        b_best.append(rb)
        b_dist.append(rd)
    return b_walks, b_pos, b_best, b_dist


def band_tables_source(maximum):
    zip_cyc = build_zipper_cycle()
    cyc_pos = [0] * CELLS
    for idx, tile in enumerate(zip_cyc):
        cyc_pos[tile] = idx

    end_pos = [[0] * 15, [0] * 15]
    for s in (0, 1):
        x0 = s * HALF
        for dt in range(15):
            t = 14 - dt
            end_pos[s][dt] = cyc_pos[x0 + SIZE * (2 * t + 1)]

    walks, positions, choices = [], [], []
    closings = (run_symbol(0, 1), run_symbol(3, 1))
    codes = {(0, 1), (3, 1), (1, 1), (2, 1)}

    for height in range(2, maximum + 1, 2):
        variants, best = band_choices(height)
        ew, ep = [], []
        for path in variants:
            dirs = (HALF_DELTAS.index(b - a) for a, b in zip(path, path[1:]))
            runs = [(d, sum(1 for _ in g)) for d, g in groupby(dirs)]
            codes.update(runs)
            wstr = ''.join(run_symbol(d, n) for d, n in runs)
            ew.append(tuple(wstr + cl for cl in closings))
            inv = [0] * (height * HALF)
            for idx, tile in enumerate(path):
                inv[tile] = idx
            ep.append(''.join(map(symbol, inv)))
        walks.append(ew)
        positions.append(ep)
        choices.append(''.join(map(symbol, best)))

    b_walks, b_pos, b_best, b_dist = encode_14_bottom_tables(maximum, codes)
    max_num = max(HALF * maximum, 14 * maximum)
    numbers = ', '.join(f'{symbol(n)!r}: {n}' for n in range(max_num))
    entries = (f'{run_symbol(d, n)!r}: (run_{n:02d}, {BAND_TO_WORLD_DIR[d]}, {n})' for d, n in sorted(codes))
    run_codes_src = '{' + ', '.join(entries) + '}'

    entry_entries = []
    for s in (0, 1):
        x0 = s * HALF
        x1 = x0 + HALF - 1
        for t in range(15):
            entry_entries.append(f"{x1 + SIZE * (2 * t + 1)}: ({s}, 0, {t})")
        for dt in range(15):
            entry_entries.append(f"{x0 + SIZE * (30 - 2 * dt)}: ({s}, 1, {dt})")
    entry_map_src = "{" + ", ".join(entry_entries) + "}"

    return '\n'.join((
        '    n = North.move',
        '    e = East.move',
        '    s = South.move',
        '    w = West.move',
        '    follows = ' + handoff_routes_source(zip_cyc),
        '    walks = ' + literal_list(walks),
        '    positions = ' + literal_list(positions),
        '    best = ' + literal_list(choices),
        '    b_walks = ' + literal_list(b_walks),
        '    b_pos = ' + literal_list(b_pos),
        '    b_best = ' + literal_list(b_best),
        '    b_dist = ' + literal_list(b_dist),
        '    numbers = {' + numbers + '}',
        '    run_codes = ' + run_codes_src,
        '    entry_map = ' + entry_map_src,
        '    cyc_pos = ' + repr(cyc_pos),
        '    end_pos = ' + repr(end_pos),
    ))


def pol1_chunks_source(pol1_rows, n_chunks):
    funcs = []
    chunk_size = (CELLS + n_chunks - 1) // n_chunks
    starts = list(range(0, CELLS, chunk_size))
    for idx, st in enumerate(starts):
        en = min(CELLS, st + chunk_size)
        chunk = pol1_rows[st:en]
        rows_lit = "[\n" + ",\n".join("        " + repr(r) for r in chunk) + "\n    ]"
        funcs.append(f"def unpack_p1_{idx:02d}():\n    return unpack_chunk({rows_lit})")
    spawn_list = "[" + ", ".join(f"spawn_drone(unpack_p1_{i:02d})" for i in range(len(starts))) + "]"
    fallback_list = "[" + ", ".join(f"unpack_p1_{i:02d}" for i in range(len(starts))) + "]"
    return "\n\n\n".join(funcs), spawn_list, fallback_list


def generate(params, template):
    split1 = params['split1']
    switch = params['switch']
    maximum = params['band_height']
    up_max_k = params['up_max_k']
    n_chunks = params['unpack_chunks']
    w0 = params['w0']
    hb0 = params['hb0']
    ip0 = params['ip0']
    w1 = params['w1']
    hb1 = params['hb1']
    ip1 = params['ip1']
    time = params['time']

    if type(split1) is not int or not 1 < split1 < switch < CELLS - 1:
        raise ValueError('切表果数与交接果数必须满足 1 < split1 < switch < 1023')
    if type(maximum) is not int or maximum not in range(2, SIZE, 2):
        raise ValueError('双半场拉链分带上限必须为 2～30 的偶数')
    if type(up_max_k) is not int or not 0 <= up_max_k <= 14:
        raise ValueError('上行最大探深必须在 0～14 之间')
    if type(n_chunks) is not int or not 1 <= n_chunks <= 30:
        raise ValueError('并行解包块数必须在 1～30 之间')
    if not isinstance(time, str) or not time or len(time.splitlines()) != 1:
        raise ValueError('完整轮时间必须为单行文本')

    pol0 = weighted_pursuit_rows(w0, hb0, ip0)
    pol1 = weighted_pursuit_rows(w1, hb1, ip1)
    pol1_funcs, spawn_list, fallback_list = pol1_chunks_source(pol1, n_chunks)

    replacements = {
        '# 完整轮时间：见单榜文档。': '# 完整轮时间：' + time,
        'SPLIT1_APPLES': str(split1),
        'SWITCH_APPLES': str(switch),
        'UP_MAX_K': str(up_max_k),
        'UNPACKERS_SPAWN': spawn_list,
        'UNPACKERS_FALLBACKS': fallback_list,
        '#@straight_runs': straight_runs_source(),
        '#@bridge_runs': bridge_runs_source(),
        '    #@band_tables': band_tables_source(maximum),
        '    #@policy_early': '    return ' + literal_list(pol0),
        '#@policy_mid_chunks': pol1_funcs,
    }
    for marker, replacement in replacements.items():
        if marker in ('UP_MAX_K',):
            if template.count(marker) < 1:
                raise ValueError(f'恐龙母版应包含生成标记 {marker!r}')
        elif template.count(marker) != 1:
            raise ValueError(f'恐龙母版应包含一个生成标记 {marker!r}')
        template = template.replace(marker, replacement)
    assert chr(34) * 3 not in template and chr(39) * 3 not in template
    return template
