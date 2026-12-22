"""Generator for lb_pumpkins v15 (balanced 7x7 ribid + fwdC shortcut + 6x6 merge-only ribid + hybrid FIFO/NN finish).

Produces standalone vanilla-TFWR-Python scripts via leaderboard/research/generate.py
and lb_pumpkins.codegen.json.
"""

import ast
import math
from collections import deque
from itertools import pairwise
from pathlib import Path

WORLD = 32
DIRECTIONS = ((1, 0, 'East'), (0, 1, 'North'), (-1, 0, 'West'), (0, -1, 'South'))
STEP = {(0, 1): 'North', (1, 0): 'East', (0, -1): 'South', (-1, 0): 'West'}
VEC = {'East': (1, 0), 'North': (0, 1), 'West': (-1, 0), 'South': (0, -1)}

BOUND_BUCKETS = 64

DEFAULT_BLOCKS = (
    (0, 0, 6),
    (7, 0, 7),
    (15, 0, 8),
    (24, 0, 8),
    (0, 7, 7),
    (8, 8, 8),
    (16, 16, 8),
    (17, 9, 6),
    (9, 17, 6),
    (25, 18, 7),
    (24, 9, 8),
    (0, 15, 8),
    (0, 24, 8),
    (9, 24, 8),
    (18, 25, 7),
    (26, 26, 6),
)


def compute_bound_dt(buckets=BOUND_BUCKETS):
    """Conservative worst-case maturity duration table indexed by floor(get_water() * buckets).

    Because buckets = 64 is a power of 2, IEEE-754 multiplication w * 64 is exact, so
    k = int(w * 64) satisfies k / 64 <= w with zero rounding error.
    We require dt * (1 + 4 * w_lo * 0.99**(ceil(10 * dt) + 2)) >= 3.801 and add +0.002s:
      - 3.801 > 3.8 = meanGrowTime(2.0) * (1 + growTimeDeviationPercent(0.9))
      - +2 decays covers both the 0.1s clock phase boundary AND up to 1 decay in the 4-tick
        window between get_water() and plant(PUMPKIN)
      - +0.002s covers the <=3-tick (~0.0005s) gap between get_time() and plant(PUMPKIN).
    """
    table = []
    for k in range(buckets + 1):
        w_lo = k / buckets
        lo, hi = 0.5, 4.0
        for _ in range(64):
            mid = (lo + hi) * 0.5
            if mid * (1.0 + 4.0 * w_lo * (0.99 ** (math.ceil(10.0 * mid) + 2))) >= 3.801:
                hi = mid
            else:
                lo = mid
        val = math.ceil((hi + 0.002) * 10000.0) / 10000.0
        dt_eff = val - 0.002
        assert dt_eff * (1.0 + 4.0 * w_lo * (0.99 ** (math.ceil(10.0 * dt_eff) + 2))) >= 3.801
        table.append(val)
    return tuple(table)


def rib_cycle(size):
    """Continuous 2x2 U-turn Hamiltonian cycle for left half of 6x6 or 8x8."""
    pts = []
    for y0 in range(0, size, 2):
        pts.extend([(1, y0), (0, y0), (0, y0 + 1), (1, y0 + 1)])
    if size == 8:
        pts.extend([(3 - x, 7 - y) for x, y in pts])
    elif size == 6:
        pts.extend([(2, y) for y in range(5, -1, -1)])
    else:
        raise ValueError(f'Unsupported rib size: {size}')
    return pts


def rib_cycle_7(lane):
    """Balanced 7x7 ribid half-cycles: 25 cells for owner (lane 0), 24 cells for aux (lane 1)."""
    if lane == 0:
        return [
            (2, 6), (2, 5), (2, 4),
            (2, 3), (3, 3), (3, 2), (2, 2),
            (2, 1), (3, 1), (3, 0), (2, 0),
            (1, 0), (0, 0), (0, 1), (1, 1),
            (1, 2), (0, 2), (0, 3), (1, 3),
            (1, 4), (0, 4), (0, 5), (1, 5),
            (1, 6), (0, 6),
        ]
    return [
        (4, 0), (4, 1), (4, 2), (4, 3), (4, 4),
        (3, 4), (3, 5), (3, 6), (4, 6), (4, 5),
        (5, 5), (5, 6), (6, 6), (6, 5),
        (6, 4), (5, 4),
        (5, 3), (6, 3), (6, 2), (5, 2),
        (5, 1), (6, 1), (6, 0), (5, 0),
    ]


def direction(dx, dy):
    if dx > 0:
        return 'East'
    if dx < 0:
        return 'West'
    if dy > 0:
        return 'North'
    return 'South'


def checked_blocks(blocks):
    occupied = {}
    for index, (x, y, size) in enumerate(blocks):
        cells = {(cx, cy) for cx in range(x, x + size) for cy in range(y, y + size)}
        if size not in (6, 7, 8) or any(
            cell in occupied or not (0 <= cell[0] < WORLD and 0 <= cell[1] < WORLD) for cell in cells
        ):
            raise ValueError(f'Block overlap or out of bounds: {x}, {y}, {size}')
        occupied.update(dict.fromkeys(cells, index))
    for x in range(WORLD - 1):
        for y in range(WORLD - 1):
            owners = {occupied.get((x + dx, y + dy)) for dx in range(2) for dy in range(2)}
            if None not in owners and len(owners) > 1:
                raise ValueError(f'Cross-block 2x2 seam at ({x}, {y})')
    if len(blocks) != WORLD // 2:
        raise ValueError('Multiplayer pumpkins requires 16 blocks')
    return blocks


def route_data(size, lane):
    if size == 7:
        return rib_cycle_7(lane)
    pts = rib_cycle(size)
    if lane:
        return [(size - 1 - x, y) for x, y in pts]
    return pts


def neighbors(points):
    indices = {point: i for i, point in enumerate(points)}
    return [{indices[x + dx, y + dy]: step for (dx, dy), step in STEP.items()
             if (x + dx, y + dy) in indices} for x, y in points]


def shortest(edges, start):
    paths = {start: ()}
    queue = deque([start])
    while queue:
        here = queue.popleft()
        for nxt, d in edges[here].items():
            if nxt not in paths:
                paths[nxt] = (*paths[here], (nxt, d))
                queue.append(nxt)
    assert len(paths) == len(edges)
    return paths


def unpack(seq):
    return '(' + ''.join(f'{entry}, ' for entry in seq) + ')'


def build_uturn_table(points):
    n = len(points)
    table = [None] * n
    for a in range(n):
        b, c, d = (a + 1) % n, (a + 2) % n, (a + 3) % n
        ax, ay = points[a]
        bx, by = points[b]
        cx, cy = points[c]
        dx, dy = points[d]
        if (
            abs(ax - bx) + abs(ay - by) == 1
            and abs(bx - cx) + abs(by - cy) == 1
            and abs(cx - dx) + abs(cy - dy) == 1
            and abs(ax - dx) + abs(ay - dy) == 1
        ):
            dir_ab = direction(bx - ax, by - ay)
            dir_ad = direction(dx - ax, dy - ay)
            dir_dc = direction(cx - dx, cy - dy)
            dir_cd = direction(dx - cx, dy - cy)
            assert (ax + VEC[dir_ab][0], ay + VEC[dir_ab][1]) == (bx, by)
            assert (ax + VEC[dir_ad][0], ay + VEC[dir_ad][1]) == (dx, dy)
            assert (dx + VEC[dir_dc][0], dy + VEC[dir_dc][1]) == (cx, cy)
            assert (cx + VEC[dir_cd][0], cy + VEC[dir_cd][1]) == (dx, dy)
            table[a] = (b, c, d, dir_ab, dir_ad, dir_dc, dir_cd)
    for a in range(n):
        if table[a] is not None:
            d = table[a][2]
            if table[d] is not None:
                table[d] = None
    for entry in table:
        if entry is not None:
            assert table[entry[2]] is None, f'D={entry[2]} is also a U-turn start!'
    return table


def compile_routes(sizes, rib_sizes, rib6_merge):
    shapes = [(size, lane, route_data(size, lane)) for size in sizes for lane in (0, 1)]
    # Verify exact partition for each size
    for s_idx, size in enumerate(sizes):
        left = set(shapes[2 * s_idx][2])
        right = set(shapes[2 * s_idx + 1][2])
        expected = {(x, y) for x in range(size) for y in range(size)}
        assert not (left & right) and (left | right) == expected

    lines = []
    jumps = {}
    is2_flags = []
    for i, (size, lane, shape) in enumerate(shapes):
        points = tuple(shape)
        n = len(points)
        assert len(set(points)) == n
        edges = neighbors(points)
        paths = [shortest(edges, start) for start in range(n)]
        rotation = [direction(b[0] - a[0], b[1] - a[1]) for a, b in pairwise(points)]
        end = tuple(d for _, d in paths[-1][0])
        rotation.append(end[0])
        steps = [(d, 'None', (j + 1) % n) for j, d in enumerate(rotation)]
        if len(end) == 2:
            steps[-1] = (end[0], end[1], 0)
        assert len(end) <= 2
        is2 = len(end) == 2
        is2_flags.append(1 if is2 else 0)
        if not is2:
            for j in range(n):
                p0 = points[j]
                p1 = points[(j + 1) % n]
                assert abs(p0[0] - p1[0]) + abs(p0[1] - p1[1]) == 1

        lines.append(f'P{i} = {points}')
        if not is2:
            lines.append(f'S{i} = ' + unpack(f'({a}, {j})' for a, _, j in steps))
        else:
            lines.append(f'S{i} = ' + unpack(f'({a}, {b}, {j})' for a, b, j in steps))
        rank = tuple(points.index((x, y)) if (x, y) in points else -1 for y in range(size) for x in range(size))
        lines.append(f'R{i} = {rank}')

        rows = []
        for start, path_row in enumerate(paths):
            row = []
            for end_index in range(n):
                path = path_row[end_index]
                pre = tuple(d for _, d in path[:-1])
                jid = jumps.setdefault(pre, len(jumps))
                near = path[-2][0] if len(path) >= 2 else start
                final = path[-1][1] if path else 'None'
                row.append(f'({jid}, {near}, {final})')
            rows.append(unpack(row))
        lines.append(f'H{i} = ' + unpack(rows))

        is_rib = size in rib_sizes
        is_rib6_m = (size == 6 and rib6_merge)
        if is_rib:
            uturn = build_uturn_table(points)
            need_bound = {idx for u in uturn if u is not None for idx in (u[0], u[1])}
            u_entries = []
            for a, u in enumerate(uturn):
                if u is None:
                    u_entries.append('None')
                else:
                    b, c, d, dir_ab, dir_ad, dir_dc, dir_cd = u
                    if not is2:
                        e = (d + 1) % n
                        f = (d + 2) % n
                        cx, cy = points[c]
                        ex, ey = points[e]
                        fx, fy = points[f]
                        dx, dy = points[d]
                        if (
                            abs(cx - fx) + abs(cy - fy) == 1
                            and abs(fx - ex) + abs(fy - ey) == 1
                            and abs(dx - ex) + abs(dy - ey) == 1
                        ):
                            need_bound.add(e)
                            dcf = direction(fx - cx, fy - cy)
                            dfe = direction(ex - fx, ey - fy)
                            def_ = direction(fx - ex, fy - ey)
                            u_entries.append(
                                f'({b}, {c}, {d}, {dir_ab}, {dir_ad}, {dir_dc}, {dir_cd}, {e}, {f}, {dcf}, {dfe}, {def_})'
                            )
                            continue
                    u_entries.append(f'({b}, {c}, {d}, {dir_ab}, {dir_ad}, {dir_dc}, {dir_cd}, -1, -1, None, None, None)')
            lines.append(f'U{i} = ' + unpack(u_entries))
        elif is_rib6_m:
            uturn = build_uturn_table(points)
            need_bound = set()
            u_entries = []
            for u in uturn:
                if u is None:
                    u_entries.append('None')
                else:
                    b, c, d, dir_ab, dir_ad, dir_dc, dir_cd = u
                    u_entries.append(f'({b}, {c}, {d}, {dir_ab}, {dir_ad}, {dir_dc}, {dir_cd})')
            lines.append(f'U{i} = ' + unpack(u_entries))
        else:
            need_bound = set()
            lines.append(f'U{i} = None')

        lines.append(
            f'D{i} = ' + unpack(str(tuple(99 if j == r_i else len(row[j]) for j in range(n))) for r_i, row in enumerate(paths))
        )

        chunk = 8 if n in (24, 32) else (6 if n == 18 else 5)
        for j in range(n):
            if is_rib:
                lines.append(f'def sow_{i}_{j}(bounds):')
            else:
                lines.append(f'def sow_{i}_{j}():')
            current = j
            for _ in range(chunk):
                a, b, nxt = steps[current]
                if is_rib and current in need_bound:
                    lines.append(f'    bounds[{current}] = BOUND_DT[get_water() * {BOUND_BUCKETS}] + get_time()')
                lines.extend(['    plant(PUMPKIN)', f'    move({a})'])
                if b != 'None':
                    lines.append(f'    move({b})')
                current = nxt
            lines.extend([f'    return {current}', ''])
        lines.append(f'W{i} = ' + unpack(f'sow_{i}_{j}' for j in range(n)))

    for path, i in jumps.items():
        lines.append(f'def jump_{i}():')
        lines.extend(f'    move({d})' for d in path)
        if not path:
            lines.append('    return')
    lines.append('JUMPS = ' + unpack(f'jump_{i}' for i in range(len(jumps))))
    lines.append('ROUTES = ' + unpack(f'(P{i}, S{i}, R{i}, H{i}, U{i}, W{i}, D{i}, {is2_flags[i]})' for i in range(len(shapes))))
    return '\n'.join(lines)


ENTRY = """def lb_pumpkins():
    set_world_size(32)
    clear()
    dispatch(0, len(JOBS))
"""

CONSTANTS = """WATER_RESERVE = 32
FORCE_LIMIT = 2"""

BODY = '''
PUMPKIN = Entities.Pumpkin
DEAD = Entities.Dead_Pumpkin
TARGET = 200000000


def dispatch(lo, hi):
    if hi - lo == 1:
        work(JOBS[lo])
        return
    mid = (lo + hi) // 2
    child = spawn_drone(dispatch, mid, hi)
    dispatch(lo, mid)
    wait_for(child)


def cross_help(other_rank, points, pos, size, look, back, dx):
    x, y = points[pos]
    x += dx
    if x >= 0:
        if x < size:
            if other_rank[x + size * y] >= 0:
                if get_entity_type(look) == DEAD:
                    move(look)
                    plant(PUMPKIN)
                    move(back)


def get_w():
    t = get_time()
    if t >= 68:
        return 0.72
    if t >= 30:
        return 0.50
    return 0.25


def work(job):
    x, y, s, own_id, aux_id = job
    own = ROUTES[own_id]
    aux = ROUTES[aux_id]
    points = own[0]
    x0, y0 = points[0]
    walk_to(x + x0, y + y0)
    pos = 0
    cold = True
    w = get_w()
    entry = FIRST[own_id // 2][y0]
    child = spawn_drone(assist, entry - x0, aux, aux[2][entry + s * y0], True, w, s, own[2], False)
    while True:
        pos = half(own, pos, cold, w, s, child)
        if pos >= 0:
            if s == 6:
                if not has_finished(child):
                    cross_help(aux[2], points, pos, s, East, West, 1)
        right = wait_for(child)
        if pos < 0:
            return
        if not right:
            return
        if num_items(Items.Pumpkin) >= TARGET:
            return
        cx, cy = points[pos]
        w = get_w()
        entry = FIRST[own_id // 2][cy]
        child = spawn_drone(assist, entry - cx, aux, aux[2][entry + s * cy], False, w, s, own[2], True)
        harvest()
        cold = False


def assist(distance, route, pos, cold, w, s, other_rank, wait_harv):
    while distance:
        move(East)
        distance -= 1
    if wait_harv:
        while get_entity_type() == PUMPKIN:
            continue
    pos = half(route, pos, cold, w, s, None)
    if pos >= 0:
        if s == 6:
            cross_help(other_rank, route[0], pos, s, West, East, -1)
        return True
    return False


def walk_to(x, y):
    dx = (x - get_pos_x()) % 32
    dy = (y - get_pos_y()) % 32
    if dx > 16:
        for i in range(32 - dx):
            move(West)
    else:
        for i in range(dx):
            move(East)
    if dy > 16:
        for i in range(32 - dy):
            move(South)
    else:
        for i in range(dy):
            move(North)


def wet(w):
    if get_water() < w:
        if num_items(Items.Water) >= WATER_RESERVE:
            use_item(Items.Water)


def wet_tail():
    water = get_water()
    if water < 0.92:
        stock = num_items(Items.Water)
        if water < 0.48:
            if stock >= 64:
                use_item(Items.Water, 2)
            elif stock >= WATER_RESERVE:
                use_item(Items.Water)
        elif stock >= WATER_RESERVE:
            use_item(Items.Water)


def half(route, pos, cold, w, s, child):
    points, steps, rank, paths, uturn, warm, dist, is2 = route
    n = len(points)
    wave_t0 = get_time()
    pending = []
    if s != 6:
        bounds = {}
        if cold:
            for i in range(n):
                till()
                bounds[pos] = BOUND_DT[get_water() * 64] + get_time()
                plant(PUMPKIN)
                if is2:
                    step, extra, pos = steps[pos]
                    move(step)
                    if extra:
                        move(extra)
                else:
                    step, pos = steps[pos]
                    move(step)
        elif n == 32:
            for i in range(4):
                pos = warm[pos](bounds)
        elif n == 25:
            for i in range(5):
                pos = warm[pos](bounds)
        else:
            for i in range(3):
                pos = warm[pos](bounds)
        rem = n
        while rem:
            a_ripe = can_harvest()
            if not a_ripe:
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                if get_water() < w:
                    if num_items(Items.Water) >= WATER_RESERVE:
                        use_item(Items.Water)
                pending.append(pos)
            u = uturn[pos]
            if u != None:
                if rem >= 4:
                    b, c, d, dir_ab, dir_ad, dir_dc, dir_cd, e_idx, f_idx, dir_cf, dir_fe, dir_ef = u
                    now = get_time()
                    b_ok = False
                    if now >= bounds[b]:
                        if measure(dir_ab) != None:
                            b_ok = True
                    elif a_ripe:
                        mb = measure(dir_ab)
                        if mb != None:
                            if mb == measure():
                                b_ok = True
                    if b_ok:
                        move(dir_ad)
                        pos = d
                        d_ripe = can_harvest()
                        if not d_ripe:
                            if get_entity_type() == DEAD:
                                plant(PUMPKIN)
                            if get_water() < w:
                                if num_items(Items.Water) >= WATER_RESERVE:
                                    use_item(Items.Water)
                            pending.append(pos)
                        now = get_time()
                        c_ok = False
                        c_dead = False
                        if now >= bounds[c]:
                            if measure(dir_dc) != None:
                                c_ok = True
                            else:
                                c_dead = True
                        elif d_ripe:
                            mc = measure(dir_dc)
                            if mc == None:
                                c_dead = True
                            elif mc == measure():
                                c_ok = True
                        if not c_ok:
                            move(dir_dc)
                            if c_dead:
                                plant(PUMPKIN)
                                if get_water() < w:
                                    if num_items(Items.Water) >= WATER_RESERVE:
                                        use_item(Items.Water)
                                pending.append(c)
                            elif not can_harvest():
                                if get_entity_type() == DEAD:
                                    plant(PUMPKIN)
                                if get_water() < w:
                                    if num_items(Items.Water) >= WATER_RESERVE:
                                        use_item(Items.Water)
                                pending.append(c)
                            if rem >= 6:
                                if e_idx >= 0:
                                    move(dir_cf)
                                    pos = f_idx
                                    f_ripe = can_harvest()
                                    if not f_ripe:
                                        if get_entity_type() == DEAD:
                                            plant(PUMPKIN)
                                        if get_water() < w:
                                            if num_items(Items.Water) >= WATER_RESERVE:
                                                use_item(Items.Water)
                                        pending.append(f_idx)
                                    now = get_time()
                                    e_ok = False
                                    e_dead = False
                                    if now >= bounds[e_idx]:
                                        if measure(dir_fe) != None:
                                            e_ok = True
                                        else:
                                            e_dead = True
                                    elif f_ripe:
                                        me = measure(dir_fe)
                                        if me == None:
                                            e_dead = True
                                        elif me == measure():
                                            e_ok = True
                                    if not e_ok:
                                        move(dir_fe)
                                        if e_dead:
                                            plant(PUMPKIN)
                                            if get_water() < w:
                                                if num_items(Items.Water) >= WATER_RESERVE:
                                                    use_item(Items.Water)
                                            pending.append(e_idx)
                                        elif not can_harvest():
                                            if get_entity_type() == DEAD:
                                                plant(PUMPKIN)
                                            if get_water() < w:
                                                if num_items(Items.Water) >= WATER_RESERVE:
                                                    use_item(Items.Water)
                                            pending.append(e_idx)
                                        if rem > 6:
                                            move(dir_ef)
                                            step, pos = steps[f_idx]
                                            move(step)
                                        else:
                                            pos = e_idx
                                    elif rem > 6:
                                        step, pos = steps[f_idx]
                                        move(step)
                                    rem -= 6
                                    continue
                            if rem > 4:
                                move(dir_cd)
                                if is2:
                                    step, extra, pos = steps[d]
                                    move(step)
                                    if extra:
                                        move(extra)
                                else:
                                    step, pos = steps[d]
                                    move(step)
                            else:
                                pos = c
                        elif rem > 4:
                            if is2:
                                step, extra, pos = steps[d]
                                move(step)
                                if extra:
                                    move(extra)
                            else:
                                step, pos = steps[d]
                                move(step)
                        rem -= 4
                        continue
            if rem > 1:
                if is2:
                    step, extra, pos = steps[pos]
                    move(step)
                    if extra:
                        move(extra)
                else:
                    step, pos = steps[pos]
                    move(step)
            rem -= 1
    else:
        if cold:
            for i in range(n):
                till()
                plant(PUMPKIN)
                step, pos = steps[pos]
                move(step)
        else:
            for i in range(3):
                pos = warm[pos]()
        rem = n
        while rem:
            a_ripe = can_harvest()
            if not a_ripe:
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                if get_water() < w:
                    if num_items(Items.Water) >= WATER_RESERVE:
                        use_item(Items.Water)
                pending.append(pos)
            else:
                u = uturn[pos]
                if u != None:
                    if rem >= 4:
                        b, c, d, dir_ab, dir_ad, dir_dc, dir_cd = u
                        mb = measure(dir_ab)
                        if mb != None:
                            if mb == measure():
                                move(dir_ad)
                                pos = d
                                d_ripe = can_harvest()
                                if not d_ripe:
                                    if get_entity_type() == DEAD:
                                        plant(PUMPKIN)
                                    if get_water() < w:
                                        if num_items(Items.Water) >= WATER_RESERVE:
                                            use_item(Items.Water)
                                    pending.append(pos)
                                    c_ok = False
                                    c_dead = False
                                else:
                                    mc = measure(dir_dc)
                                    if mc == None:
                                        c_ok = False
                                        c_dead = True
                                    elif mc == measure():
                                        c_ok = True
                                        c_dead = False
                                    else:
                                        c_ok = False
                                        c_dead = False
                                if not c_ok:
                                    move(dir_dc)
                                    if c_dead:
                                        plant(PUMPKIN)
                                        if get_water() < w:
                                            if num_items(Items.Water) >= WATER_RESERVE:
                                                use_item(Items.Water)
                                        pending.append(c)
                                    elif not can_harvest():
                                        if get_entity_type() == DEAD:
                                            plant(PUMPKIN)
                                        if get_water() < w:
                                            if num_items(Items.Water) >= WATER_RESERVE:
                                                use_item(Items.Water)
                                        pending.append(c)
                                    if rem > 4:
                                        move(dir_cd)
                                        step, pos = steps[d]
                                        move(step)
                                    else:
                                        pos = c
                                elif rem > 4:
                                    step, pos = steps[d]
                                    move(step)
                                rem -= 4
                                continue
            if rem > 1:
                step, pos = steps[pos]
                move(step)
            rem -= 1
    return finish(pos, pending, paths, dist, w, s, child, wave_t0)


def finish(pos, pending, paths, dist, w, s, child, wave_t0):
    active = len(pending)
    checks = 0
    while active:
        if not checks:
            if get_time() >= 320:
                if num_items(Items.Pumpkin) >= TARGET:
                    return -1
        checks += 1
        if checks == 12:
            checks = 0
        if active == 1:
            target = pending[0]
            approach, near, look = paths[pos][target]
            if approach:
                JUMPS[approach]()
            pos = near
            if look:
                ml = measure(look)
                if ml != None:
                    if ml == measure():
                        return pos
                    move(look)
                    pos = target
                    return settle_last(pos, w, s, child, wave_t0)
                move(look)
                pos = target
                plant(PUMPKIN)
                wet_tail()
                return settle_last(pos, w, s, child, wave_t0)
            return settle_last(pos, w, s, child, wave_t0)
        rest = []
        if active >= 3:
            for target in pending:
                approach, near, look = paths[pos][target]
                if approach:
                    JUMPS[approach]()
                pos = near
                if look:
                    ml = measure(look)
                    if ml == None:
                        move(look)
                        pos = target
                        plant(PUMPKIN)
                        if active <= 2:
                            wet_tail()
                        else:
                            wet(w)
                        if active == 1:
                            return settle_last(target, w, s, child, wave_t0)
                        rest.append(target)
                        continue
                    if ml == measure():
                        active -= 1
                        continue
                    move(look)
                    pos = target
                if active == 1:
                    return settle_last(target, w, s, child, wave_t0)
                if can_harvest():
                    active -= 1
                    continue
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                    if active <= 2:
                        wet_tail()
                    else:
                        wet(w)
                rest.append(target)
        else:
            todo = {}
            for c in pending:
                todo[c] = True
            while todo:
                if len(todo) == 1:
                    for target in todo:
                        break
                else:
                    row = dist[pos]
                    best = 100
                    for c in todo:
                        sc = row[c]
                        if sc < best:
                            best = sc
                            target = c
                todo.pop(target)
                approach, near, look = paths[pos][target]
                if approach:
                    JUMPS[approach]()
                pos = near
                if look:
                    ml = measure(look)
                    if ml == None:
                        move(look)
                        pos = target
                        plant(PUMPKIN)
                        if active <= 2:
                            wet_tail()
                        else:
                            wet(w)
                        if active == 1:
                            return settle_last(target, w, s, child, wave_t0)
                        rest.append(target)
                        continue
                    if ml == measure():
                        active -= 1
                        continue
                    move(look)
                    pos = target
                if active == 1:
                    return settle_last(target, w, s, child, wave_t0)
                if can_harvest():
                    active -= 1
                    continue
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                    if active <= 2:
                        wet_tail()
                    else:
                        wet(w)
                rest.append(target)
        pending = rest
    return pos


def settle_last(pos, w, s, child, wave_t0):
    doses = 0
    next_dose = get_time()
    stopped = 0
    late = 4.4
    if s == 6:
        late = 2.6
    elif s == 7:
        late = 3.5
    while not can_harvest():
        if not stopped:
            if not doses:
                wet_tail()
        if get_entity_type() == DEAD:
            plant(PUMPKIN)
            wet_tail()
            next_dose = get_time()
        if doses < FORCE_LIMIT:
            now = get_time()
            if now >= next_dose:
                on_crit = False
                reserve = 16
                if child != None:
                    if has_finished(child):
                        on_crit = True
                        reserve = 8
                elif now - wave_t0 >= late:
                    on_crit = True
                    reserve = 12
                    if s != 8:
                        reserve = 20
                if on_crit:
                    if num_items(Items.Pumpkin) < 199500000:
                        if num_items(Items.Fertilizer) >= reserve:
                            if use_item(Items.Fertilizer):
                                doses += 1
                            next_dose = get_time() + 0.06
                        else:
                            next_dose = now + 0.25
        stopped += 1
        if stopped == 96:
            if get_time() >= 320:
                if num_items(Items.Pumpkin) >= TARGET:
                    return -1
            stopped = 0
    return pos


if __name__ == "__main__":
    lb_pumpkins()
'''


def check_vanilla_tfwr_syntax(source, filename='<generated>'):
    """Strict static check for vanilla TFWR Python syntax restrictions."""
    tree = ast.parse(source, filename=filename)
    func_names = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
    forbidden = (
        ast.IfExp,
        ast.ListComp,
        ast.SetComp,
        ast.DictComp,
        ast.GeneratorExp,
        ast.Lambda,
        ast.JoinedStr,
        ast.FormattedValue,
        ast.NamedExpr,
        ast.Try,
        ast.With,
        ast.ClassDef,
        ast.Yield,
        ast.YieldFrom,
        ast.Await,
        ast.AsyncFunctionDef,
    )
    for node in ast.walk(tree):
        if isinstance(node, forbidden):
            raise SyntaxError(f'{filename}:{getattr(node, "lineno", 0)} forbidden node {type(node).__name__}')
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            if isinstance(node.operand, ast.Name) and node.operand.id in func_names:
                raise SyntaxError(f'{filename}:{node.lineno} forbidden `not <func>`')
        if isinstance(node, ast.Compare):
            names = []
            if isinstance(node.left, ast.Name):
                names.append(node.left.id)
            for comp in node.comparators:
                if isinstance(comp, ast.Name):
                    names.append(comp.id)
            for nm in names:
                if nm in func_names:
                    raise SyntaxError(f'{filename}:{node.lineno} forbidden comparison on func {nm}')
    return sum(1 for _ in ast.walk(tree))


def generate_script(blocks=DEFAULT_BLOCKS, rib_sizes=(7, 8), rib6_merge=True, note='v15'):
    blocks = checked_blocks(tuple(map(tuple, blocks)))
    rib_sizes = tuple(sorted(set(rib_sizes)))
    sizes = sorted({size for _, _, size in blocks})
    ids = {size: i for i, size in enumerate(sizes)}
    jobs = tuple((x, y, size, 2 * ids[size], 2 * ids[size] + 1) for x, y, size in blocks)
    first = []
    for size in sizes:
        right = route_data(size, 1)
        first.append(tuple(min(x for x, y in right if y == row) for row in range(size)))
    bound_dt = compute_bound_dt(BOUND_BUCKETS)
    source = '\n'.join([
        'from __builtins__ import *',
        f'# 完整轮时间：{note}。',
        '',
        ENTRY,
        f'JOBS = {jobs}',
        f'FIRST = {tuple(first)}',
        f'BOUND_DT = {bound_dt}',
        CONSTANTS,
        compile_routes(sizes, rib_sizes, rib6_merge),
        BODY,
    ])
    ast_nodes = check_vanilla_tfwr_syntax(source, note)
    if ast_nodes >= 95_000:
        raise ValueError(f'AST node count {ast_nodes} >= 95,000')
    return source, ast_nodes


def generate(params, template=None):
    blocks = params.get('blocks', DEFAULT_BLOCKS)
    rib_sizes = tuple(params.get('rib_sizes', (7, 8)))
    rib6_merge = bool(params.get('rib6_merge', True))
    note = params.get('time', 'v15 验收中')
    source, _ = generate_script(blocks=blocks, rib_sizes=rib_sizes, rib6_merge=rib6_merge, note=note)
    return source + '\n'


def main():
    out_dir = Path(__file__).resolve().parent
    src, nodes = generate_script(DEFAULT_BLOCKS, rib_sizes=(7, 8), rib6_merge=True, note='v15 standalone')
    out_path = out_dir / 'pk_v15_preview.py'
    out_path.write_text(src, encoding='utf-8')
    print(f'Wrote {out_path.name}: {len(src.splitlines())} lines, {nodes} AST nodes')


if __name__ == '__main__':
    main()
