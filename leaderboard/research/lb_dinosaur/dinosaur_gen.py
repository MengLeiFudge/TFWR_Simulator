"""v22 pursuit with short-circuit fallbacks, four-step routing and two clocks."""
import heapq

SIZE = 32
CELLS = SIZE * SIZE
DELTAS = (SIZE, 1, -SIZE, -1)
PAIRS = ((0, 1), (0, 3), (1, 0), (1, 2), (2, 1), (2, 3), (3, 0), (3, 2))
PAIR_INDEX = {pair: str(index) for index, pair in enumerate(PAIRS)}
DELTA_FN = {SIZE: "n", 1: "e", -SIZE: "s", -1: "w"}


def build_dual_tree_geometry():
    """Compute exact 32x32 staggered-grid Dual-Tree vertices, partner cells, and transitions."""
    # Vertices: primal 16x16 (0..255), outer boundary (256), dual interior (257..548), dummy free (549), stop (550)
    V = []
    for p in range(CELLS):
        y, x = divmod(p, SIZE)
        a = (y // 2) * 16 + (x // 2)
        b = 256 if (x in (0, SIZE - 1) or y in (0, SIZE - 1)) else 257 + ((y + 1) // 2) * 17 + ((x + 1) // 2)
        V.append((a, b))

    # Inner (around primal 2x2 clockwise/CCW consistent with staggered grid):
    # Staggered lanes: even y -> East (+1), odd y -> West (-1), even x -> South (-32), odd x -> North (+32)
    # In each 2x2 primal block (2mx, 2my):
    #   (2mx,   2my)   -> East  (+1)
    #   (2mx+1, 2my)   -> North (+32)
    #   (2mx+1, 2my+1) -> West  (-1)
    #   (2mx,   2my+1) -> South (-32)
    INNER = []
    OUTER = []
    PARTNER = []
    for p in range(CELLS):
        y, x = divmod(p, SIZE)
        px, py = x & 1, y & 1
        if px == 0 and py == 0:
            inner = p + 1
            outer = p - SIZE if y > 0 else -1
            partner = p - SIZE + 1 if y > 0 else -1
        elif px == 1 and py == 0:
            inner = p + SIZE
            outer = p + 1 if x < SIZE - 1 else -1
            partner = p + SIZE + 1 if x < SIZE - 1 else -1
        elif px == 1 and py == 1:
            inner = p - 1
            outer = p + SIZE if y < SIZE - 1 else -1
            partner = p + SIZE - 1 if y < SIZE - 1 else -1
        else:
            inner = p - SIZE
            outer = p - 1 if x > 0 else -1
            partner = p - SIZE - 1 if x > 0 else -1
        INNER.append(inner)
        OUTER.append(outer)
        PARTNER.append(partner)

    # Verify partner symmetry & outer == INNER[partner]
    OPTIONS = []
    BACK = [[] for _ in range(CELLS)]
    TABLE = []
    for p in range(CELLS):
        q = PARTNER[p]
        i = INNER[p]
        j = INNER[q] if q >= 0 else i
        if q >= 0:
            assert PARTNER[q] == p
            assert j == OUTER[p]
        b = V[i][1]
        a = V[j][0]
        OPTIONS.append((q, i, j, b, a))
        BACK[i].append(p)
        if q >= 0:
            BACK[j].append(p)
        xp, yp = V[p]
        b_key = 549 if q < 0 else b
        TABLE.append(((b_key, i, yp, j, xp), (a, j, xp, i, yp)))
    return V, PARTNER, OPTIONS, BACK, TABLE


V, PARTNER, OPTIONS, BACK, TABLE = build_dual_tree_geometry()


def weighted_pursuit_rows(wall_w, hb, inward_pen):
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


def comb_follows(spine_side):
    """Build 100% dual-tree-compatible comb Hamiltonian cycle follows table."""
    edges = set()

    def add(a, b):
        edges.add((min(a, b), max(a, b)))

    if spine_side in ('L', 'R'):
        sx = 0 if spine_side == 'L' else 15
        for my in range(15):
            add(my * 16 + sx, (my + 1) * 16 + sx)
        for my in range(16):
            for mx in range(15):
                add(my * 16 + mx, my * 16 + mx + 1)
    else:
        sy = 0 if spine_side == 'B' else 15
        for mx in range(15):
            add(sy * 16 + mx, sy * 16 + mx + 1)
        for mx in range(16):
            for my in range(15):
                add(my * 16 + mx, (my + 1) * 16 + mx)

    order = []
    cur = 0
    seen = set()
    for _ in range(CELLS):
        assert cur not in seen
        seen.add(cur)
        order.append(cur)
        q, i, j, b, a_next = OPTIONS[cur]
        a_cur = V[cur][0]
        if q >= 0 and (min(a_cur, a_next), max(a_cur, a_next)) in edges:
            cur = j
        else:
            cur = i
    assert cur == 0 and len(order) == CELLS

    follows = [None] * CELLS
    for idx in range(CELLS):
        u = order[idx]
        v = order[(idx + 1) % CELLS]
        q, i, j, b, a = OPTIONS[u]
        xu, yu = V[u]
        if v == i:
            follows[u] = (DELTA_FN[i - u], i, yu, DELTA_FN[j - u], j, xu) if q >= 0 else (DELTA_FN[i - u], i, yu, DELTA_FN[i - u], i, yu)
        else:
            assert q >= 0 and v == j
            follows[u] = (DELTA_FN[j - u], j, xu, DELTA_FN[i - u], i, yu)
    return follows


def dt_metric(side):
    if side == 'L':
        return [i % SIZE for i in range(CELLS)]
    if side == 'R':
        return [SIZE - 1 - (i % SIZE) for i in range(CELLS)]
    if side == 'B':
        return [i // SIZE for i in range(CELLS)]
    if side == 'T':
        return [SIZE - 1 - (i // SIZE) for i in range(CELLS)]
    raise ValueError(side)


def dt_policy_rows(side, w, bias, hb):
    metric = dt_metric(side)
    graph = [
        [
            (p, 10.0 * (hb if (p // SIZE == v // SIZE) else 1.0) + w * metric[v] + bias * max(0, metric[v] - metric[p]))
            for p in prev
        ]
        for v, prev in enumerate(BACK)
    ]
    rows = []
    for g in range(CELLS):
        d = [1e18] * CELLS
        d[g] = 0.0
        pq = [(0.0, g)]
        while pq:
            dist, v = heapq.heappop(pq)
            if dist > d[v]:
                continue
            for p, cost in graph[v]:
                val = dist + cost
                if val < d[p]:
                    d[p] = val
                    heapq.heappush(pq, (val, p))
        row = []
        for p, (q, i, j, b, a) in enumerate(OPTIONS):
            if p == g:
                row.append('2')
            elif q < 0:
                row.append('0')
            else:
                ci = d[i] + 10.0 * (hb if (p // SIZE == i // SIZE) else 1.0) + w * metric[i] + bias * max(0, metric[i] - metric[p])
                cj = d[j] + 10.0 * (hb if (p // SIZE == j // SIZE) else 1.0) + w * metric[j] + bias * max(0, metric[j] - metric[p])
                row.append('1' if ci > cj else '0')
        rows.append(''.join(row))
    return rows


def chunk_funcs_source(prefix, helper_name, rows, n_chunks):
    funcs = []
    chunk_size = (CELLS + n_chunks - 1) // n_chunks
    starts = list(range(0, CELLS, chunk_size))
    for idx, st in enumerate(starts):
        en = min(CELLS, st + chunk_size)
        chunk = rows[st:en]
        rows_lit = "(\n" + ",\n".join("        " + repr(r) for r in chunk) + ",\n    )"
        include_pairs = ', True' if prefix == 'unpack_dt' and idx == 0 else ''
        funcs.append(f"def {prefix}_{idx:02d}():\n    return {helper_name}({rows_lit}{include_pairs})")
    spawns = "(" + ", ".join(f"spawn_drone({prefix}_{i:02d})" for i in range(len(starts))) + ",)"
    fbs = "(" + ", ".join(f"{prefix}_{i:02d}" for i in range(len(starts))) + ",)"
    return "\n\n\n".join(funcs), spawns, fbs


def link_dt_row(row):
    codes = []
    for c, bit in enumerate(row):
        if bit == '2':
            codes.append('S')
        else:
            _, i, _, j, _ = TABLE[c][int(bit)]
            codes.append(chr(65 + 9 * int(bit) + 3 * int(row[i]) + int(row[j])))
    return ''.join(codes)


def dt_links_source():
    # Build only 18 combinations per cell on each decoder drone.
    lines = []
    for bit in range(2):
        lines.extend([
            f"        h{bit} = opts['{bit}']",
            f"        key, f, i, x, g, j, y = h{bit}",
            "        left = pairs[i]",
            "        right = pairs[j]",
        ])
        for k in range(3):
            lines.append(f"        a{bit}{k} = left['{k}']")
            lines.append(f"        b{bit}{k} = right['{k}']")
    lines.append("        links.append({")
    for n in range(18):
        bit, rem = divmod(n, 9)
        a, b = divmod(rem, 3)
        lines.append(f"            '{chr(65 + n)}': (h{bit}, a{bit}{a}, b{bit}{b}),")
    lines.append("            'S': stop_link})")
    return "\n".join(lines)


def dt_transitions_source():
    lines = [
        "def dt_transitions():",
        "    n = North.move",
        "    e = East.move",
        "    s = South.move",
        "    w = West.move",
        "    stop = (550, at_apple, 0, 0, at_apple, 0, 0)",
        "    return (",
    ]
    for p in range(CELLS):
        t0, t1 = TABLE[p]
        k0, i0, x0, j0, y0 = t0
        k1, i1, x1, j1, y1 = t1
        f0, g0 = DELTA_FN[i0 - p], DELTA_FN[j0 - p]
        f1, g1 = DELTA_FN[i1 - p], DELTA_FN[j1 - p]
        lines.append(
            f"        {{'0': ({k0}, {f0}, {i0}, {x0}, {g0}, {j0}, {y0}), "
            f"'1': ({k1}, {f1}, {i1}, {x1}, {g1}, {j1}, {y1}), '2': stop}},"
        )
    lines.append("    )")
    return "\n".join(lines)


def comb_table_source(follows):
    stamps_init = "[" + ", ".join(["-1"] * 550 + ["10000000"]) + "]"
    lines = [
        "def comb_table():",
        "    n = North.move",
        "    e = East.move",
        "    s = South.move",
        "    w = West.move",
        "    follows = (",
    ]
    for fn, nc, lv_i, fb, ac2, lv_fb in follows:
        lines.append(f"        ({fn}, {nc}, {lv_i}, {fb}, {ac2}, {lv_fb}),")
    lines.append("    )")
    lines.append(f"    stamps = {stamps_init}")
    lines.append("    return follows, stamps")
    return "\n".join(lines)


def phase1b_loop_and_unpacker(kstep, switch_apples, split1):
    if kstep == 1:
        loop = f"""    row = fast_pol1[ac]
    while eaten < {switch_apples}:
        for _ in range(100000):
            fn, nc, fb, ac2 = row[c]
            if fn():
                c = nc
            elif ac2 > -100:
                if fb():
                    c = ac2
                else:
                    change_hat(Hats.Brown_Hat)
                    return
            else:
                eaten += 1
                ax, ay = measure()
                ac = ax + 32 * ay
                if eaten == {switch_apples}:
                    break
                row = fast_pol1[ac]"""
        unpacker = """def unpack_p1_chunk(rows):
    n = North.move
    e = East.move
    s = South.move
    w = West.move
    p = {'0': (n, 32, e, 1), '1': (n, 32, w, -1), '2': (e, 1, n, 32), '3': (e, 1, s, -32), '4': (s, -32, e, 1), '5': (s, -32, w, -1), '6': (w, -1, n, 32), '7': (w, -1, s, -32), '8': (at_apple, 0, 0, -2000)}
    out = []
    for row in rows:
        arr = []
        for c in range(1024):
            fn, ds, fb, da = p[row[c]]
            arr.append((fn, c + ds, fb, c + da))
        out.append(arr)
    return out"""
        return loop, unpacker

    if kstep == 2:
        loop = f"""    for eaten in range({split1 + 1}, {switch_apples + 1}):
        row = fast_pol1[ac]
        while True:
            f1, fb1, a1, f2, c2, fb2, a2 = row[c]
            while f1():
                if f2():
                    c = c2
                elif fb2():
                    c = a2
                elif a2 > -100:
                    change_hat(Hats.Brown_Hat)
                    return
                else:
                    c = c2
                    fb1 = at_apple
                    a1 = a2
                    break
                f1, fb1, a1, f2, c2, fb2, a2 = row[c]
            if fb1():
                c = a1
                continue
            if a1 > -100:
                change_hat(Hats.Brown_Hat)
                return
            break
        ax, ay = measure()
        ac = ax + 32 * ay
    eaten = {switch_apples}"""
        unpacker = """def unpack_p1_chunk(rows):
    n = North.move
    e = East.move
    s = South.move
    w = West.move
    p = {'0': (n, 32, e, 1), '1': (n, 32, w, -1), '2': (e, 1, n, 32), '3': (e, 1, s, -32), '4': (s, -32, e, 1), '5': (s, -32, w, -1), '6': (w, -1, n, 32), '7': (w, -1, s, -32), '8': (at_apple, 0, at_apple, -2000)}
    out = []
    for row in rows:
        arr = []
        for c in range(1024):
            fn, ds, fb, da = p[row[c]]
            arr.append((fn, c + ds, fb, c + da))
        res = []
        for f1, c1, fb1, a1 in arr:
            f2, c2, fb2, a2 = arr[c1]
            res.append((f1, fb1, a1, f2, c2, fb2, a2))
        out.append(res)
    return out"""
        return loop, unpacker

    if kstep == 3:
        loop = f"""    row = fast_pol1[ac]
    while eaten < {switch_apples}:
        for _ in range(100000):
            f1, fb1, a1, f2, fb2, a2, f3, c3, fb3, a3 = row[c]
            if f1():
                if f2():
                    if f3():
                        c = c3
                        continue
                    if a3 > -100:
                        if fb3():
                            c = a3
                            continue
                        change_hat(Hats.Brown_Hat)
                        return
                    c = c3
                elif a2 > -100:
                    if fb2():
                        c = a2
                        continue
                    change_hat(Hats.Brown_Hat)
                    return
                else:
                    c = a2 + 2000
            elif a1 > -100:
                if fb1():
                    c = a1
                    continue
                change_hat(Hats.Brown_Hat)
                return
            eaten += 1
            ax, ay = measure()
            ac = ax + 32 * ay
            if eaten == {switch_apples}:
                break
            row = fast_pol1[ac]"""
        unpacker = """def unpack_p1_chunk(rows):
    n = North.move
    e = East.move
    s = South.move
    w = West.move
    p = {'0': (n, 32, e, 1), '1': (n, 32, w, -1), '2': (e, 1, n, 32), '3': (e, 1, s, -32), '4': (s, -32, e, 1), '5': (s, -32, w, -1), '6': (w, -1, n, 32), '7': (w, -1, s, -32), '8': (at_apple, 0, 0, -2000)}
    out = []
    for row in rows:
        arr = []
        for c in range(1024):
            fn, ds, fb, da = p[row[c]]
            arr.append((fn, c + ds, fb, c + da))
        res = []
        for f1, c1, fb1, a1 in arr:
            f2, c2, fb2, a2 = arr[c1]
            f3, c3, fb3, a3 = arr[c2]
            res.append((f1, fb1, a1, f2, fb2, a2, f3, c3, fb3, a3))
        out.append(res)
    return out"""
        return loop, unpacker

    if kstep == 4:
        loop = f"""    row = fast_pol1[ac]
    while eaten < {switch_apples}:
        for _ in range(100000):
            f1, fb1, a1, f2, fb2, a2, f3, fb3, a3, f4, c4, fb4, a4 = row[c]
            if f1():
                if f2():
                    if f3():
                        if f4():
                            c = c4
                            continue
                        if a4 > -100:
                            if fb4():
                                c = a4
                                continue
                            change_hat(Hats.Brown_Hat)
                            return
                        c = c4
                    elif a3 > -100:
                        if fb3():
                            c = a3
                            continue
                        change_hat(Hats.Brown_Hat)
                        return
                    else:
                        c = a3 + 2000
                elif a2 > -100:
                    if fb2():
                        c = a2
                        continue
                    change_hat(Hats.Brown_Hat)
                    return
                else:
                    c = a2 + 2000
            elif a1 > -100:
                if fb1():
                    c = a1
                    continue
                change_hat(Hats.Brown_Hat)
                return
            eaten += 1
            ax, ay = measure()
            ac = ax + 32 * ay
            if eaten == {switch_apples}:
                break
            row = fast_pol1[ac]"""
        unpacker = """def unpack_p1_chunk(rows):
    n = North.move
    e = East.move
    s = South.move
    w = West.move
    p = {'0': (n, 32, e, 1), '1': (n, 32, w, -1), '2': (e, 1, n, 32), '3': (e, 1, s, -32), '4': (s, -32, e, 1), '5': (s, -32, w, -1), '6': (w, -1, n, 32), '7': (w, -1, s, -32), '8': (at_apple, 0, 0, -2000)}
    out = []
    for row in rows:
        arr = []
        for c in range(1024):
            fn, ds, fb, da = p[row[c]]
            arr.append((fn, c + ds, fb, c + da))
        res = []
        for f1, c1, fb1, a1 in arr:
            f2, c2, fb2, a2 = arr[c1]
            f3, c3, fb3, a3 = arr[c2]
            f4, c4, fb4, a4 = arr[c3]
            res.append((f1, fb1, a1, f2, fb2, a2, f3, fb3, a3, f4, c4, fb4, a4))
        out.append(res)
    return out"""
        return loop, unpacker

    raise ValueError(kstep)


def four_step_arc():
    lines = ['        for _ in groups:']
    for step in range(4):
        source = 'row[c]' if step == 0 else 'nxt'
        if step < 3:
            lines.append(f'            head, left, right = {source}')
            source = 'head'
        lines.append(f'            key, f, i, x, g, j, y = {source}')
        for condition, dest, stamp, branch in (
            ('if stamps[key] < first', 'i', 'x', 'left'),
            ('elif g()', 'j', 'y', 'right'),
            ('elif f()', 'i', 'x', 'left'),
        ):
            lines.append(f'            {condition}:')
            if condition.startswith('if '):
                lines.append('                f()')
            lines.append(f'                stamps[{stamp}] = t')
            lines.append(f'                c = {dest}')
            if step < 3:
                lines.append(f'                nxt = {branch}')
        lines.extend(['            else:', '                break',
                      '            t, clock = clock', '            first, tail_clock = tail_clock'])
    return '\n'.join(lines) + """
        if c != ac:
            t = finish_arc(c, ac, t, eaten, dt_pairs, stamps)
            first = t - eaten
            if t <= renew:
                clock = times[last - t]
                tail_clock = times[last - first]
            c = ac"""


def generate(params, template=None):
    split1 = params['split1']
    switch = params['switch']
    w0 = params['w0']
    hb0 = params['hb0']
    ip0 = params['ip0']
    w1 = params['w1']
    hb1 = params['hb1']
    ip1 = params['ip1']
    dt_side = params['dt_side']
    dt_w = params['dt_w']
    dt_bias = params['dt_bias']
    dt_hb = params['dt_hb']
    comb_side = params['comb_side']
    p1_chunks = params['p1_chunks']
    dt_chunks = params['dt_chunks']
    p1_kstep = params['p1_kstep']
    time_note = params.get('time', '本地模拟验证中。')

    pol0 = weighted_pursuit_rows(w0, hb0, ip0)
    pol1 = weighted_pursuit_rows(w1, hb1, ip1)
    dt_rows = dt_policy_rows(dt_side, dt_w, dt_bias, dt_hb)
    dt_rows = [link_dt_row(row) for row in dt_rows]
    follows = comb_follows(comb_side)

    p1_funcs, p1_spawns, p1_fbs = chunk_funcs_source("unpack_p1", "unpack_p1_chunk", pol1, p1_chunks)
    dt_funcs, dt_spawns, dt_fbs = chunk_funcs_source("unpack_dt", "unpack_dt_chunk", dt_rows, dt_chunks)
    p1b_loop, p1_unpacker = phase1b_loop_and_unpacker(p1_kstep, switch, split1)
    pol0_lit = "(\n" + ",\n".join("        " + repr(r) for r in pol0) + ",\n    )"
    opposite_lit = "(" + ", ".join(str(x) for x in PARTNER) + ",)"

    return f"""from __builtins__ import *
# 完整轮时间：{time_note}


def lb_dinosaur():
    set_world_size(32)
    clear()
    p1_jobs = {p1_spawns}
    p1_fbs = {p1_fbs}
    change_hat(Hats.Dinosaur_Hat)
    pol0 = policy_early()
    n = North.move
    e = East.move
    s = South.move
    w = West.move
    pairs = {{'0': (n, 32, e, 1), '1': (n, 32, w, -1), '2': (e, 1, n, 32), '3': (e, 1, s, -32), '4': (s, -32, e, 1), '5': (s, -32, w, -1), '6': (w, -1, n, 32), '7': (w, -1, s, -32), '8': (at_apple, 0, at_apple, 0)}}
    c = 0
    eaten = 1
    ax, ay = measure()
    ac = ax + 32 * ay
    row = pol0[ac]

    while eaten < {split1}:
        for _ in range(100000):
            fn, ds, fb, da = pairs[row[c]]
            if fn():
                c += ds
            elif da:
                if fb():
                    c += da
                else:
                    change_hat(Hats.Brown_Hat)
                    return
            else:
                eaten += 1
                ax, ay = measure()
                ac = ax + 32 * ay
                if eaten == {split1}:
                    break
                row = pol0[ac]

    fast_pol1 = []
    idx = 0
    for h in p1_jobs:
        if h:
            chunk = wait_for(h)
        else:
            chunk = p1_fbs[idx]()
        for r in chunk:
            fast_pol1.append(r)
        idx += 1

    comb_h = spawn_drone(comb_table)
    time_h = spawn_drone(make_clock)
    dt_jobs = {dt_spawns}
    dt_fbs = {dt_fbs}

{p1b_loop}

    if comb_h:
        follows, stamps = wait_for(comb_h)
    else:
        follows, stamps = comb_table()

    if time_h:
        times = wait_for(time_h)
    else:
        times = make_clock()
    last = 65535
    renew = 64511

    dt_rows = []
    idx = 0
    for h in dt_jobs:
        if h:
            chunk = wait_for(h)
        else:
            chunk = dt_fbs[idx]()
        if not idx:
            chunk, dt_pairs = chunk
        for r in chunk:
            dt_rows.append(r)
        idx += 1

    unwound = 0
    need = eaten + 2
    t = 0
    while unwound < need:
        for t in range(t, t + 10000):
            if c == ac:
                eaten += 1
                need += 1
                if eaten == 1023:
                    fn, _, _, fb, _, _ = follows[c]
                    if not fn():
                        fb()
                    change_hat(Hats.Brown_Hat)
                    return
                ax, ay = measure()
                ac = ax + 32 * ay
            fn, nc, lv_i, fb, ac2, lv_fb = follows[c]
            if fn():
                stamps[lv_i] = t
                c = nc
                unwound += 1
                if unwound == need:
                    t += 1
                    break
            elif fb():
                stamps[lv_fb] = t
                c = ac2
                unwound = 0
            else:
                change_hat(Hats.Brown_Hat)
                return
        if unwound < need:
            t += 1

    first = t - eaten
    groups = range(256)
    if t > renew:
        times = clock_from(first)
        last = first + 65535
        renew = first + 64511
    clock = times[last - t]
    tail_clock = times[last - first]
    if c != ac:
        row = dt_rows[ac]
{four_step_arc()}

    for eaten in range(eaten + 1, 1023):
        ax, ay = measure()
        ac = ax + 32 * ay
        row = dt_rows[ac]
        if t > renew:
            times = clock_from(first)
            last = first + 65535
            renew = first + 64511
            clock = times[last - t]
            tail_clock = times[65535]
        head, left, right = row[c]
        key, f, i, x, g, j, y = head
        if stamps[key] < first:
            f()
            stamps[x] = t
            c = i
        elif g():
            stamps[y] = t
            c = j
        else:
            f()
            stamps[x] = t
            c = i
        t, clock = clock
{four_step_arc()}

    key, f, i, x, g, j, y = dt_pairs[c]['0']
    if not f():
        g()
    change_hat(Hats.Brown_Hat)


def finish_arc(c, goal, t, size, pairs, stamps):
    opposite = {opposite_lit}
    locked = {{}}
    start = t
    freeze = t + size
    while c != goal:
        opts = pairs[c]
        if t < freeze:
            first = t - size
            key, f, i, x, g, j, y = opts['0']
            if stamps[key] >= first:
                if g():
                    bit = '1'
                    stamps[y] = t
                    dest = j
                else:
                    bit = '0'
                    f()
                    stamps[x] = t
                    dest = i
            else:
                bit = '0'
                f()
                stamps[x] = t
                dest = i
        else:
            if c in locked:
                bit = locked[c]
            else:
                key, f, i, x, g, j, y = opts['0']
                bit = '0'
                if stamps[key] >= start:
                    bit = '1'
            key, f, i, x, g, j, y = opts[bit]
            f()
            stamps[x] = t
            dest = i
        locked[opposite[c]] = bit
        t += 1
        c = dest
    return t


def at_apple():
    return 0


{p1_unpacker}


def make_clock():
    return clock_from(0)


def clock_from(start):
    times = []
    link = None
    for step in range(start + 65536, start, -1):
        link = (step, link)
        times.append(link)
    return times


def unpack_dt_chunk(rows, include_pairs=False):
    pairs = dt_transitions()
    stop = pairs[0]['2']
    stop_link = (stop, stop, stop)
    links = []
    for opts in pairs:
{dt_links_source()}
    out = []
    for row in rows:
        arr = []
        for c in range(1024):
            arr.append(links[c][row[c]])
        for depth in range(2):
            more = []
            for head, left, right in arr:
                key, f, i, x, g, j, y = head
                more.append((head, arr[i], arr[j]))
            arr = more
        out.append(arr)
    if include_pairs:
        return out, pairs
    return out


{comb_table_source(follows)}


{dt_transitions_source()}


def policy_early():
    return {pol0_lit}


{p1_funcs}


{dt_funcs}


if __name__ == "__main__":
    lb_dinosaur()
"""
