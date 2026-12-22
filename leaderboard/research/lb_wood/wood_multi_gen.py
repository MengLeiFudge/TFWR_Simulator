"""Experimental L2 generator v2 for lb_wood:
- Time-multiplexed zero-detour multi-slot supports (per-core decode_p + live wish!=entity check)
- Non-wasting bulk hydrate_steady (exact 1/2/3/4 buckets without overfill waste)
- Wave-5 ready_at 16-even-tile warmup with live multi-slot-safe handoff & order_fwd_near
- Inlined sweep_fast + sweep_end with clear()
"""
from builtins import abs, enumerate, int, len, list, range, set, sorted, str, tuple
import itertools
from itertools import product

SIZE = 32
CARDINAL = ((1, 0), (-1, 0), (0, 1), (0, -1))
KINDS = ('Grass', 'Bush', 'Carrot')


def shift(cell, delta):
    return (cell[0] + delta[0]) % SIZE, (cell[1] + delta[1]) % SIZE


def distances(a, b):
    half = SIZE // 2
    return (b[0] - a[0] + half) % SIZE - half, (b[1] - a[1] + half) % SIZE - half


def distance(a, b):
    dx, dy = distances(a, b)
    return abs(dx) + abs(dy)


def directions(a, b):
    dx, dy = distances(a, b)
    return ('East' if dx > 0 else 'West',) * abs(dx) + ('North' if dy > 0 else 'South',) * abs(dy)


def path_literal(path):
    return '(' + ''.join(f'{step}, ' for step in path) + ')'


def partition_hnf(hnf, bias=(24, 16), metric='l2'):
    a, b, c = hnf
    origins = {((i * a + j * b) % SIZE, (j * c) % SIZE) for i in range(SIZE) for j in range(SIZE)}
    if len(origins) != 32:
        raise ValueError(f'HNF {hnf} must yield 32 origins, got {len(origins)}')
    axis = range(-SIZE // 2, SIZE // 2)
    bx, by = bias
    if metric == 'l2':
        key = lambda p: ((100 * p[0] - bx) ** 2 + (100 * p[1] - by) ** 2, p)
    else:
        key = lambda p: (abs(100 * p[0] - bx) + abs(100 * p[1] - by), (100 * p[0] - bx) ** 2 + (100 * p[1] - by) ** 2, p)
    nearest = sorted(((x, y) for x in axis for y in axis), key=key)
    covered = set()
    local = []
    for cell in nearest:
        if shift(cell, (0, 0)) in covered:
            continue
        tiles = {shift(cell, o) for o in origins}
        if len(tiles) != 32 or (covered & tiles):
            raise ValueError('Partition tiles overlap')
        local.append(cell)
        covered.update(tiles)
    if len(local) != 32 or len(covered) != SIZE * SIZE:
        raise ValueError('Partition must cover 1024 tiles')
    return sorted(origins, key=lambda p: (distance((0, 0), p), p)), sorted(local)


def spawn_tree(origins):
    children = [[] for _ in origins]
    approach = [()] * len(origins)
    arrives = {0: 0}
    todo = set(range(1, len(origins)))
    while todo:
        t, _, parent, child = sorted(
            (start + len(children[parent]) + 1 + distance(origins[parent], origins[child]),
             distance(origins[parent], origins[child]), parent, child)
            for parent, start in arrives.items() if len(children[parent]) < 2 for child in todo
        )[0]
        arrives[child] = t
        children[parent].append(child)
        approach[child] = directions(origins[parent], origins[child])
        todo.remove(child)
    return children, approach


def tsp_cycle(cells):
    n = len(cells)
    if n <= 2:
        return tuple(range(n))
    d = [[distance(cells[i], cells[j]) for j in range(n)] for i in range(n)]
    dp = {(1 << i, i): d[0][i] for i in range(1, n)}
    par = {(1 << i, i): 0 for i in range(1, n)}
    for sz in range(2, n):
        for mask in range(1, 1 << n):
            if (mask & 1) or mask.bit_count() != sz:
                continue
            for last in range(1, n):
                if not (mask & (1 << last)):
                    continue
                pm = mask ^ (1 << last)
                best = 10 ** 9
                bp = -1
                m = pm
                while m:
                    lb = m & -m
                    p = lb.bit_length() - 1
                    v = dp[(pm, p)] + d[p][last]
                    if v < best:
                        best = v
                        bp = p
                    m ^= lb
                dp[(mask, last)] = best
                par[(mask, last)] = bp
    full = ((1 << n) - 1) ^ 1
    best = 10 ** 9
    lb = -1
    for last in range(1, n):
        v = dp[(full, last)] + d[last][0]
        if v < best:
            best = v
            lb = last
    ord_c = []
    mask = full
    cur = lb
    while cur != 0:
        ord_c.append(cur)
        p = par[(mask, cur)]
        mask ^= (1 << cur)
        cur = p
    ord_c.append(0)
    ord_c.reverse()
    return tuple(ord_c)


def build_edge_plan(local, cores, grass, core_route, multi_slot=True, max_visits_per_edge=3, min_slot_gap=1, spread_det2=False):
    """Build per-edge support visit schedule and slot mapping."""
    K = len(core_route)
    loop = [cores[i] for i in core_route]
    supp_set = set(local) - set(cores) - set(grass)

    # Determine which edges each support is visited on
    ve = {}
    edge_load = [0] * K
    if multi_slot:
        # First assign zero-detour supports
        det2_supps = []
        for s in sorted(supp_set):
            ze = [e for e in range(K) if distance(loop[e], s) + distance(s, loop[(e + 1) % K]) == distance(loop[e], loop[(e + 1) % K])]
            if ze:
                if min_slot_gap > 1 and len(ze) >= 2:
                    # Pick largest subset of ze with all pairwise cyclic gaps >= min_slot_gap (tie-break: max min-gap)
                    best_sub = (ze[0],)
                    best_key = (1, 0)
                    for r in range(2, len(ze) + 1):
                        for comb in itertools.combinations(ze, r):
                            mg = min((comb[(i + 1) % r] - comb[i]) % K for i in range(r))
                            if mg >= min_slot_gap:
                                key = (r, mg, -sum(edge_load[e] for e in comb))
                                if key > best_key:
                                    best_key = key
                                    best_sub = comb
                    ve[s] = tuple(sorted(best_sub))
                else:
                    ve[s] = tuple(ze)
                for e in ve[s]:
                    edge_load[e] += 1
            else:
                det2_supps.append(s)
        # Then assign detour>0 supports, spreading across least-loaded min-detour edges!
        for s in det2_supps:
            if spread_det2:
                best_e = min(range(K), key=lambda e: (distance(loop[e], s) + distance(s, loop[(e + 1) % K]) - distance(loop[e], loop[(e + 1) % K]), edge_load[e], e))
            else:
                best_e = min(range(K), key=lambda e: (distance(loop[e], s) + distance(s, loop[(e + 1) % K]) - distance(loop[e], loop[(e + 1) % K]), e))
            ve[s] = (best_e,)
            edge_load[best_e] += 1
    else:
        # Classic greedy min-detour single-slot insertion
        route = [[loop[e], loop[(e + 1) % K]] for e in range(K)]
        todo = set(supp_set)
        edge_of = {}
        while todo:
            choice = sorted(
                (distance(a, cell) + distance(cell, b) - distance(a, b), len(seg), e, i, cell)
                for cell in todo for e, seg in enumerate(route)
                for i, (a, b) in enumerate(zip(seg, seg[1:]), 1)
            )[0]
            _, _, e, idx, cell = choice
            route[e].insert(idx, cell)
            edge_of[cell] = e
            todo.remove(cell)
        for s in sorted(supp_set):
            ve[s] = (edge_of[s],)

    # Group visits by edge and order them greedily by min detour
    edge_raw = [[] for _ in range(K)]
    for s, edges in ve.items():
        for sl, e in enumerate(edges):
            edge_raw[e].append((s, sl))

    # Avoid exponential AST blowup: keep <= max_visits_per_edge visits per edge
    # (If an edge has > max_visits_per_edge, drop redundant extra slot visits on that edge if support has >=2 slots)
    for e in range(K):
        while len(edge_raw[e]) > max_visits_per_edge:
            # Find a support on edge e that has >= 2 total slots (prefer smallest k_int)
            droppable = [item for item in edge_raw[e] if len(ve[item[0]]) >= 2]
            if not droppable:
                break
            drop_s, drop_sl = min(droppable, key=lambda it: sum(1 for c in cores if 0 < distance(c, it[0]) <= 3))
            edge_raw[e].remove((drop_s, drop_sl))
            new_edges = tuple(ed for ed in ve[drop_s] if ed != e)
            ve[drop_s] = new_edges
            # Re-index slots for drop_s in edge_raw
            for ee in range(K):
                for idx_r, (ss, ssl) in enumerate(edge_raw[ee]):
                    if ss == drop_s:
                        edge_raw[ee][idx_r] = (ss, new_edges.index(ee))

    ordered_edge_visits = []
    for e in range(K):
        a, b = loop[e], loop[(e + 1) % K]
        seg = [(a, None), (b, None)]
        todo = list(edge_raw[e])
        while todo:
            best = None
            for item in todo:
                s, sl = item
                for i in range(1, len(seg)):
                    det = distance(seg[i - 1][0], s) + distance(s, seg[i][0]) - distance(seg[i - 1][0], seg[i][0])
                    cand = (det, i, item)
                    if best is None or cand < best:
                        best = cand
            _, idx, item = best
            seg.insert(idx, item)
            todo.remove(item)
        ordered_edge_visits.append(seg[1:-1])

    return loop, ve, ordered_edge_visits


def build_wood_script(
    hnf=(16, 6, 2),
    metric='l2',
    bias=(24, 16),
    cores=((0, 0), (1, 1), (1, -1), (-1, 1), (-1, -1), (2, 0), (0, 2), (0, -2), (-2, 0), (2, 2), (2, -2)),
    grass=((-3, 0), (-2, -1), (-2, 1), (0, -3), (0, 3), (3, 0)),
    post_warm_grass=(),
    core_route=(0, 1, 9, 6, 3, 8, 4, 7, 10, 5, 2),
    multi_slot=True,
    allow_core_carrot=False,
    open_mode='warmup',
    t_warm=28,
    est_factor=7.0,
    retry_bump=0.18,
    ramp_laps=4,
    fast_laps=66,
    ramp_ceil=0.90,
    rescue_ceil=0.90,
    steady_ceil=0.80,
    bulk_stock=64,
    water_tiers=(9, 12, 24, 48),
    non_wasting_bulk=False,
    hay_target=131072,
    use_clear=True,
    warm_water_outer=False,
    order_fwd_near=False,
    open_n=16,
    scaled_retry=False,
    no_finish_stall=False,
    fast_supp_opt=False,
    no_t3_trap=False,
    use_travel=False,
    idle_bush=False,
    use_fert=False,
    fert_min_stock=2,
    fert_in_warmup=True,
    reject_det2_carrot=False,
    no_hol_block=False,
    hol_slack=0.4,
    min_slot_gap=1,
    spread_det2=False,
    dedup_decode=False,
    inline_fast_water=False,
    safe_inline_water=True,
    water_min_fast=1,
    water_skip2=False,
    water_skip_n=1,
    prio_q=False,
    hay_per_lap=False,
    supp_lead=0.0,
    warm_allow_cc=False,
    tree_first_warm=False,
    warm_prio='none',
    idle_water='none',
    idle_water_min_rem=0.4,
    idle_water_min_gap=0.0,
    wave0_mode='none',
    dyn_handoff=False,
    skip_free_unripe=False,
    pwg_warm_full=False,
    fast_spawn=False,
    defer_decodes=False,
    no_bool_op=False,
    fert_in_ramp=False,
    fert_mode='none',
    fert_min_safe=1,
    fert_fast_dry_ceil=0.0,
    early_fert_unlock=False,
    finish='实验原型。',
):
    if tree_first_warm and warm_prio == 'none':
        warm_prio = 'tree_supp'
    if fert_mode != 'none':
        early_fert_unlock = True
    if water_skip2 and water_skip_n == 1:
        water_skip_n = 2
    origins, local = partition_hnf(hnf, bias=bias, metric=metric)
    local_set = set(local)
    core_set = set(cores)
    grass_set = set(grass)
    pwg_set = set(post_warm_grass)
    steady_grass_set = grass_set | pwg_set
    steady_grass = tuple(grass) + tuple(post_warm_grass)
    supp_set = local_set - core_set - steady_grass_set
    if not (core_set <= local_set and steady_grass_set <= local_set and not (core_set & steady_grass_set)):
        raise ValueError('Invalid cores/grass/post_warm_grass')
    world_cores = {shift(o, c) for o in origins for c in cores}
    if any(shift(c, s) in world_cores for c in world_cores for s in CARDINAL):
        raise ValueError('Cores have adjacent trees!')

    children, approach = spawn_tree(origins)
    K = len(core_route)
    loop, ve, ordered_edge_visits = build_edge_plan(local, cores, steady_grass, core_route, multi_slot=multi_slot, min_slot_gap=min_slot_gap, spread_det2=spread_det2)

    idx_of = {c: i for i, c in enumerate(local)}
    core_indices = [idx_of[c] for c in loop]  # in cycle order p = 0..K-1
    core_idx_set = set(core_indices)
    core_pos_of_idx = {ci: p for p, ci in enumerate(core_indices)}
    grass_idx_set = {idx_of[g] for g in grass}
    supp_indices = sorted(idx_of[s] for s in supp_set)
    pwg_indices = sorted(idx_of[s] for s in pwg_set)

    # Build cyclic ORDER of all non-grass tiles (for WARM_NEAR tie-breaking)
    order = []
    seen_ord = set()
    for p in range(K):
        ci = core_indices[p]
        if ci not in seen_ord:
            order.append(ci)
            seen_ord.add(ci)
        for s, sl in ordered_edge_visits[p]:
            si = idx_of[s]
            if si not in seen_ord:
                order.append(si)
                seen_ord.add(si)
    for pi in pwg_indices:
        if pi not in seen_ord:
            order.append(pi)
            seen_ord.add(pi)
    pos_ord = {li: idx for idx, li in enumerate(order)}

    # Build slot list: every (si, sl, edge) for supports
    supp_slots = []
    supp_slot_id = {}  # (si, sl) -> flat slot id 0..M-1
    for si in supp_indices:
        s = local[si]
        for sl, e in enumerate(ve[s]):
            sid = len(supp_slots)
            supp_slots.append((si, sl, e))
            supp_slot_id[(si, sl)] = sid

    # For each core p and support s, which slot sl belongs to core p?
    core_to_supp_slot = {}
    for p in range(K):
        for s in supp_set:
            edges = ve[s]
            best_sl = min(range(len(edges)), key=lambda sl: (p - 1 - edges[sl]) % K)
            core_to_supp_slot[(p, s)] = best_sl

    # Warmup tree tiles: all even-parity non-grass tiles (if globally non-adjacent)
    if t_warm > 0:
        warm_tree_cells = [c for c in local if (c[0] + c[1]) % 2 == 0 and c not in grass_set]
        world_wt = {shift(o, c) for o in origins for c in warm_tree_cells}
        if any(shift(c, s) in world_wt for c in world_wt for s in CARDINAL):
            warm_tree_cells = list(cores)
        if open_n < len(warm_tree_cells):
            # Keep all cores first, then closest outer evens
            outer_ev = [c for c in warm_tree_cells if c not in core_set]
            outer_ev.sort(key=lambda p: ((100 * p[0] - bias[0]) ** 2 + (100 * p[1] - bias[1]) ** 2, p))
            warm_tree_cells = list(cores) + outer_ev[:max(0, open_n - len(cores))]
        warm_tree_idx = tuple(idx_of[c] for c in warm_tree_cells)
        warm_tree_set = set(warm_tree_idx)
        outer_tree_idx = tuple(i for i in warm_tree_idx if i not in core_idx_set)
    else:
        warm_tree_idx = tuple(core_indices)
        warm_tree_set = set(core_indices)
        outer_tree_idx = ()

    start_site = core_indices[0]
    start_approach = directions((0, 0), local[start_site])

    lines = [
        'from __builtins__ import *',
        f'# 完整轮时间：{finish}',
        '',
        '',
        'TREE = Entities.Tree',
        'GRASS = Entities.Grass',
        'BUSH = Entities.Bush',
        'CARROT = Entities.Carrot',
        'WATER = Items.Water',
        'WOOD = Items.Wood',
        'HAY = Items.Hay',
        'FERT = Items.Fertilizer',
        'WEIRD = Items.Weird_Substance',
        '',
        '',
        'def lb_wood():',
        '    global carrot_hay_reserve',
        '    global carrot_wood_reserve',
        '    cost = get_cost(CARROT)',
        '    carrot_hay_reserve = cost[HAY] * 32',
        '    carrot_wood_reserve = cost[WOOD] * 32',
        '    launch(32)' if fast_spawn else '    launch(0)',
        '',
        '',
    ]
    if fast_spawn:
        lines.extend([
            'def launch(r):',
            '    lo = r // 64',
            '    hi = r % 64',
            '    while lo + 1 < hi:',
            '        mid = (lo + hi) // 2',
            '        spawn_drone(launch, mid * 64 + hi)',
            '        hi = mid',
            '    for direction in APPROACH[lo]:',
            '        move(direction)',
            '    x, y = ORIGINS[lo]',
            '    produce(x, y' + (', lo' if early_fert_unlock else '') + ')',
        ])
    else:
        lines.extend([
            'def launch(owner):',
            '    for direction in APPROACH[owner]:',
            '        move(direction)',
        ])
        if use_clear:
            lines.extend([
                '    for child in CHILDREN[owner]:',
                '        spawn_drone(launch, child)',
                '    x, y = ORIGINS[owner]',
                '    produce(x, y' + (', owner' if early_fert_unlock else '') + ')',
            ])
        else:
            lines.extend([
                '    children = []',
                '    for child in CHILDREN[owner]:',
                '        children.append(spawn_drone(launch, child))',
                '    x, y = ORIGINS[owner]',
                '    produce(x, y' + (', owner' if early_fert_unlock else '') + ')',
                '    for child in children:',
                '        wait_for(child)',
            ])

    lines.extend([
        '',
        '',
        'def produce(x, y' + (', owner' if early_fert_unlock else '') + '):',
    ] + ([] if (defer_decodes and t_warm > 0 and wave0_mode != 'none') else ['    build_decodes(x, y)']))
    if t_warm > 0:
        if open_mode == 'sweep16':
            lines.append('    sweep_open(build_warm_decode(x, y))')
        elif idle_bush:
            lines.append('    warmup(build_warm_decode(x, y), build_bush_decode(x, y))')
        elif defer_decodes and wave0_mode != 'none':
            lines.append('    warmup(build_warm_decode(x, y), x, y' + (', owner' if early_fert_unlock else '') + ')')
        elif early_fert_unlock:
            lines.append('    warmup(build_warm_decode(x, y), owner)')
        else:
            lines.append('    warmup(build_warm_decode(x, y))')
    else:
        for step in start_approach:
            lines.append(f'    move({step})')
    if ramp_laps > 0:
        lines.extend([
            f'    for _ in range({ramp_laps}):',
            '        sweep_ramp()',
        ])
    if fast_laps > 0:
        lines.append(f'    sweep_fast({fast_laps})')
    lines.extend([
        '    while not sweep_end():',
        '        continue',
        '',
        '',
    ])

    # Non-wasting bulk hydrate!
    # At stock >= bulk_stock: <0.01 -> 4, <0.25 -> 3 (Wait: 0.24+0.75=0.99; if 0.0 -> 4!), <0.50 -> 2, else 1!
    t0, t1, t2, t3 = water_tiers
    if non_wasting_bulk:
        b4, b3, b2 = 0.15, 0.40, 0.65
    else:
        b4, b3, b2 = 0.25, 0.50, 0.75
    lines.extend([
        'def hydrate_ramp(water):',
        '    stock = num_items(WATER)',
        f'    if stock < {t1}:',
        f'        if stock >= {t0} and water < 0.25:',
        '            use_item(WATER, 1)',
        '            return water + 0.25',
        f'    elif stock < {t2}:',
        '        if water < 0.50:',
        '            use_item(WATER, 1)',
        '            return water + 0.25',
        f'    elif stock < {t3}:',
        '        if water < 0.75:',
        '            use_item(WATER, 1)',
        '            return water + 0.25',
        f'    elif stock < {bulk_stock}:',
        '        use_item(WATER, 1)',
        '        return water + 0.25',
        '    else:',
        f'        if water < {b4}:',
        '            use_item(WATER, 4)',
        '            return 1.0',
        f'        elif water < {b3}:',
        '            use_item(WATER, 3)',
        '            return 1.0',
        f'        elif water < {b2}:',
        '            use_item(WATER, 2)',
        '            return 1.0',
        '        else:',
        '            use_item(WATER, 1)',
        '            return 1.0',
        '    return water',
        '',
        '',
        'def hydrate_steady(water):',
        '    stock = num_items(WATER)',
        f'    if stock >= {bulk_stock}:',
        f'        if water < {b4}:',
        '            use_item(WATER, 4)',
        f'        elif water < {b3}:',
        '            use_item(WATER, 3)',
        f'        elif water < {b2}:',
        '            use_item(WATER, 2)',
        '        else:',
        '            use_item(WATER, 1)',
    ] + ([] if no_t3_trap else [
        f'    elif stock >= {t3}:',
        '        use_item(WATER, 1)',
    ]) + [
        f'    elif stock >= {t2}:',
        '        if water < 0.75:',
        '            use_item(WATER, 1)',
        f'    elif stock >= {t1}:',
        '        if water < 0.50:',
        '            use_item(WATER, 1)',
        f'    elif stock >= {t0} and water < 0.25:',
        '        use_item(WATER, 1)',
        '',
        '',
        'def reject():',
        '    return 0',
        '',
        '',
        'def reuse_grass():',
        '    return 2' if skip_free_unripe else '    return 1',
        '',
        '',
    ])

    def core_release(ci):
        res = [f'wish_{ci} = 0']
        kmax = 4 if allow_core_carrot else 3
        for k in range(1, kmax):
            res.append(f'blocked_{ci}_{k} = False')
        return res

    def slot_release(sid):
        return [
            f'swish_{sid} = 0',
            f'sblk_{sid}_1 = False',
            f'sblk_{sid}_2 = False',
            f'sblk_{sid}_3 = False',
        ]

    # Precompute decode coloring (dedup_decode merges non-conflicting cores into shared decode_g dicts!)
    core_reaches = []
    for p in range(K):
        cx, cy = loop[p]
        core_reaches.append(sorted({(cx + dx, cy + dy) for dx, dy in product(range(-3, 4), repeat=2)
                                    if 0 < abs(dx) + abs(dy) <= 3}))
    if multi_slot and dedup_decode:
        # Build conflict graph: p1 and p2 conflict if they map any shared support to different slots
        groups = []  # list of (set_of_cores, dict cell->slot_sid)
        core_dec_id = [0] * K
        for p in range(K):
            p_map = {}
            for cell in core_reaches[p]:
                if cell in supp_set:
                    si = idx_of[cell]
                    p_map[cell] = supp_slot_id[(si, core_to_supp_slot[(p, cell)])]
            placed = False
            for g_idx, (g_cores, g_map) in enumerate(groups):
                if all(g_map[c] == sid for c, sid in p_map.items() if c in g_map):
                    g_cores.append(p)
                    g_map.update(p_map)
                    core_dec_id[p] = g_idx
                    placed = True
                    break
            if not placed:
                core_dec_id[p] = len(groups)
                groups.append(([p], dict(p_map)))
        n_dec = len(groups)
    elif multi_slot:
        groups = [([p], {}) for p in range(K)]
        core_dec_id = list(range(K))
        n_dec = K
    else:
        groups = [(list(range(K)), {})]
        core_dec_id = [0] * K
        n_dec = 1

    # Core visit body (p = 0..K-1, ci = core_indices[p])
    def emit_core_body(p, ind, mode, do_water=True):
        ci = core_indices[p]
        out = []
        hyd = 'hydrate_ramp' if mode == 'ramp' else 'hydrate_steady'
        w_ceil = ramp_ceil if mode == 'ramp' else steady_ceil
        dec_name = f'decode_r_{core_dec_id[p]}' if (mode == 'ramp' and pwg_set) else f'decode_{core_dec_id[p]}'
        use_inl_w = inline_fast_water and mode != 'ramp'
        if mode == 'end':
            out.append(f'{ind}if num_items(WOOD) >= 10000000000:')
            if use_clear:
                out.append(f'{ind}    clear()')
            out.append(f'{ind}    return True')

        out.append(f'{ind}if growing_{ci}:')
        if skip_free_unripe:
            if mode == 'fast':
                out.append(f'{ind}    do_harv = True')
            out.append(f'{ind}    if not can_harvest():')
            out.append(f'{ind}        if growing_{ci} == 2 and not wish_{ci}:')
            if use_inl_w:
                if safe_inline_water:
                    out.append(f'{ind}            if get_water() < {rescue_ceil} and num_items(WATER):')
                else:
                    out.append(f'{ind}            if get_water() < {rescue_ceil}:')
                out.append(f'{ind}                use_item(WATER, 1)')
            else:
                out.append(f'{ind}            w = get_water()')
                out.append(f'{ind}            if w < {rescue_ceil}:')
                out.append(f'{ind}                {hyd}(w)')
            if mode == 'fast':
                out.append(f'{ind}            do_harv = False')
            elif mode == 'end':
                out.append(f'{ind}            return False')
            else:
                out.append(f'{ind}            return')
            out.append(f'{ind}        else:')
            if use_inl_w:
                if safe_inline_water:
                    out.append(f'{ind}            if get_water() < {rescue_ceil} and num_items(WATER):')
                else:
                    out.append(f'{ind}            if get_water() < {rescue_ceil}:')
                out.append(f'{ind}                use_item(WATER, 1)')
            else:
                out.append(f'{ind}            w = get_water()')
                out.append(f'{ind}            if w < {rescue_ceil}:')
                out.append(f'{ind}                {hyd}(w)')
            out.append(f'{ind}            while not can_harvest():')
            out.append(f'{ind}                continue')
            hind = (ind + '        ') if mode == 'fast' else (ind + '    ')
            if mode == 'fast':
                out.append(f'{ind}    if do_harv:')
        else:
            hind = ind + '    '
            out.append(f'{ind}    if not can_harvest():')
            if use_fert:
                out.append(f'{ind}        if num_items(FERT) >= {fert_min_stock}:')
                out.append(f'{ind}            if use_item(FERT):')
                out.append(f'{ind}                if num_items(WEIRD) >= 1:')
                out.append(f'{ind}                    use_item(WEIRD)')
                out.append(f'{ind}        if not can_harvest():')
                out.append(f'{ind}            w = get_water()')
                out.append(f'{ind}            if w < {rescue_ceil}:')
                out.append(f'{ind}                {hyd}(w)')
                out.append(f'{ind}            while not can_harvest():')
                out.append(f'{ind}                continue')
            elif use_inl_w:
                wcond = f'num_items(WATER) >= {water_min_fast}' if water_min_fast > 1 else 'num_items(WATER)'
                fcond = f'num_items(FERT) >= {fert_min_safe}' if fert_min_safe > 1 else 'num_items(FERT)'
                if fert_fast_dry_ceil > 0 and mode == 'fast':
                    out.append(f'{ind}        w = get_water()')
                    out.append(f'{ind}        if w < {fert_fast_dry_ceil}:')
                    out.append(f'{ind}            if num_items(WEIRD):')
                    out.append(f'{ind}                if {fcond}:')
                    out.append(f'{ind}                    if use_item(FERT):')
                    out.append(f'{ind}                        use_item(WEIRD)')
                    out.append(f'{ind}        if not can_harvest():')
                    out.append(f'{ind}            if w < {rescue_ceil}:')
                    if safe_inline_water:
                        out.append(f'{ind}                if {wcond}:')
                        out.append(f'{ind}                    use_item(WATER, 1)')
                    else:
                        out.append(f'{ind}                use_item(WATER, 1)')
                    out.append(f'{ind}            while not can_harvest():')
                    out.append(f'{ind}                continue')
                elif fert_mode == 'all_safe' and mode == 'fast':
                    out.append(f'{ind}        if num_items(WEIRD):')
                    out.append(f'{ind}            if {fcond}:')
                    out.append(f'{ind}                if use_item(FERT):')
                    out.append(f'{ind}                    use_item(WEIRD)')
                    out.append(f'{ind}        if not can_harvest():')
                    if safe_inline_water:
                        if no_bool_op:
                            out.append(f'{ind}            if get_water() < {rescue_ceil}:')
                            out.append(f'{ind}                if {wcond}:')
                            out.append(f'{ind}                    use_item(WATER, 1)')
                        else:
                            out.append(f'{ind}            if get_water() < {rescue_ceil} and {wcond}:')
                            out.append(f'{ind}                use_item(WATER, 1)')
                    else:
                        out.append(f'{ind}            if get_water() < {rescue_ceil}:')
                        out.append(f'{ind}                use_item(WATER, 1)')
                    out.append(f'{ind}            while not can_harvest():')
                    out.append(f'{ind}                continue')
                else:
                    if safe_inline_water:
                        if no_bool_op:
                            out.append(f'{ind}        if get_water() < {rescue_ceil}:')
                            out.append(f'{ind}            if {wcond}:')
                            out.append(f'{ind}                use_item(WATER, 1)')
                        else:
                            out.append(f'{ind}        if get_water() < {rescue_ceil} and {wcond}:')
                            out.append(f'{ind}            use_item(WATER, 1)')
                    else:
                        out.append(f'{ind}        if get_water() < {rescue_ceil}:')
                        out.append(f'{ind}            use_item(WATER, 1)')
                    out.append(f'{ind}        while not can_harvest():')
                    out.append(f'{ind}            continue')
            else:
                fcond = f'num_items(FERT) >= {fert_min_safe}' if fert_min_safe > 1 else 'num_items(FERT)'
                if (fert_in_ramp or fert_mode in ('ramp_safe', 'warm_ramp_safe', 'all_safe')) and mode == 'ramp':
                    if fert_mode in ('ramp_safe', 'warm_ramp_safe', 'all_safe'):
                        out.append(f'{ind}        if num_items(WEIRD):')
                        out.append(f'{ind}            if {fcond}:')
                        out.append(f'{ind}                if use_item(FERT):')
                        out.append(f'{ind}                    use_item(WEIRD)')
                    else:
                        out.append(f'{ind}        if {fcond}:')
                        out.append(f'{ind}            if use_item(FERT):')
                        out.append(f'{ind}                if num_items(WEIRD):')
                        out.append(f'{ind}                    use_item(WEIRD)')
                    out.append(f'{ind}        if not can_harvest():')
                    out.append(f'{ind}            w = get_water()')
                    out.append(f'{ind}            if w < {rescue_ceil}:')
                    out.append(f'{ind}                {hyd}(w)')
                    out.append(f'{ind}            while not can_harvest():')
                    out.append(f'{ind}                continue')
                else:
                    out.append(f'{ind}        w = get_water()')
                    out.append(f'{ind}        if w < {rescue_ceil}:')
                    out.append(f'{ind}            {hyd}(w)')
                    out.append(f'{ind}        while not can_harvest():')
                    out.append(f'{ind}            continue')
        out.append(f'{hind}harvest()')
        out.append(f'{hind}c = wish_{ci}')
        out.append(f'{hind}if c:')
        for ln in core_release(ci):
            out.append(f'{hind}    {ln}')
        if allow_core_carrot:
            out.append(f'{hind}    if c == 3:')
            if mode == 'ramp':
                out.append(f'{hind}        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:')
            else:
                out.append(f'{hind}        if num_items(HAY) >= carrot_hay_reserve:')
            out.append(f'{hind}            till()')
            out.append(f'{hind}            plant(CARROT)')
            out.append(f'{hind}            entity_{ci} = 3')
            out.append(f'{hind}        else:')
            out.append(f'{hind}            plant(BUSH)')
            out.append(f'{hind}            entity_{ci} = 2')
            out.append(f'{hind}    elif c == 2:')
            out.append(f'{hind}        plant(BUSH)')
            out.append(f'{hind}        entity_{ci} = 2')
            out.append(f'{hind}    else:')
            out.append(f'{hind}        entity_{ci} = 1')
        else:
            out.append(f'{hind}    if c == 2:')
            out.append(f'{hind}        plant(BUSH)')
            out.append(f'{hind}    entity_{ci} = c')
        out.append(f'{hind}    growing_{ci} = 0')
        out.append(f'{hind}else:')
        if do_water:
            if use_inl_w:
                wcond = f'num_items(WATER) >= {water_min_fast}' if water_min_fast > 1 else 'num_items(WATER)'
                if safe_inline_water:
                    if no_bool_op:
                        out.append(f'{hind}    if get_water() < {w_ceil}:')
                        out.append(f'{hind}        if {wcond}:')
                        out.append(f'{hind}            use_item(WATER, 1)')
                    else:
                        out.append(f'{hind}    if get_water() < {w_ceil} and {wcond}:')
                        out.append(f'{hind}        use_item(WATER, 1)')
                else:
                    out.append(f'{hind}    if get_water() < {w_ceil}:')
                    out.append(f'{hind}        use_item(WATER, 1)')
            else:
                out.append(f'{hind}    w = get_water()')
                out.append(f'{hind}    if w < {w_ceil}:')
                out.append(f'{hind}        {hyd}(w)')
        out.append(f'{hind}    plant(TREE)')
        if skip_free_unripe:
            out.append(f'{hind}    r = {dec_name}[get_companion()]()')
            out.append(f'{hind}    while not r:')
            out.append(f'{hind}        harvest()')
            out.append(f'{hind}        plant(TREE)')
            out.append(f'{hind}        r = {dec_name}[get_companion()]()')
            out.append(f'{hind}    growing_{ci} = r')
        else:
            out.append(f'{hind}    while not {dec_name}[get_companion()]():')
            out.append(f'{hind}        harvest()')
            out.append(f'{hind}        plant(TREE)')
        out.append(f'{ind}else:')
        out.append(f'{ind}    c = wish_{ci}')
        out.append(f'{ind}    e = entity_{ci}')
        out.append(f'{ind}    if c:')
        for ln in core_release(ci):
            out.append(f'{ind}        {ln}')
        if allow_core_carrot:
            out.append(f'{ind}        if c == 3:')
            out.append(f'{ind}            if e != 3:')
            if mode == 'ramp':
                out.append(f'{ind}                if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:')
            else:
                out.append(f'{ind}                if num_items(HAY) >= carrot_hay_reserve:')
            out.append(f'{ind}                    till()')
            out.append(f'{ind}                    plant(CARROT)')
            out.append(f'{ind}                    entity_{ci} = 3')
            out.append(f'{ind}                else:')
            out.append(f'{ind}                    if e != 2:')
            out.append(f'{ind}                        plant(BUSH)')
            out.append(f'{ind}                    entity_{ci} = 2')
            out.append(f'{ind}        elif c == 2:')
            out.append(f'{ind}            if e != 2:')
            out.append(f'{ind}                if e == 3:')
            out.append(f'{ind}                    till()')
            out.append(f'{ind}                plant(BUSH)')
            out.append(f'{ind}                entity_{ci} = 2')
            out.append(f'{ind}        else:')
            out.append(f'{ind}            if e == 3:')
            out.append(f'{ind}                till()')
            out.append(f'{ind}            elif e == 2:')
            out.append(f'{ind}                harvest()')
            out.append(f'{ind}            entity_{ci} = 1')
        else:
            out.append(f'{ind}        if c == 2:')
            out.append(f'{ind}            if e != 2:')
            out.append(f'{ind}                plant(BUSH)')
            out.append(f'{ind}                entity_{ci} = 2')
            out.append(f'{ind}        elif e == 2:')
            out.append(f'{ind}            harvest()')
            out.append(f'{ind}            entity_{ci} = 1')
        out.append(f'{ind}    else:')
        if allow_core_carrot:
            out.append(f'{ind}        if e == 3:')
            out.append(f'{ind}            till()')
            out.append(f'{ind}        elif e == 2:')
            out.append(f'{ind}            harvest()')
            out.append(f'{ind}        elif num_items(HAY) < {hay_target}:')
            out.append(f'{ind}            if can_harvest():')
            out.append(f'{ind}                harvest()')
        else:
            out.append(f'{ind}        if e == 2:')
            out.append(f'{ind}            harvest()')
            if hay_per_lap and mode == 'fast':
                out.append(f'{ind}        elif hay_low:')
                if no_bool_op:
                    out.append(f'{ind}            harvest()')
                else:
                    out.append(f'{ind}            if can_harvest():')
                    out.append(f'{ind}                harvest()')
            else:
                out.append(f'{ind}        elif num_items(HAY) < {hay_target}:')
                if no_bool_op:
                    out.append(f'{ind}            harvest()')
                else:
                    out.append(f'{ind}            if can_harvest():')
                    out.append(f'{ind}                harvest()')
        if do_water:
            if use_inl_w:
                wcond = f'num_items(WATER) >= {water_min_fast}' if water_min_fast > 1 else 'num_items(WATER)'
                if safe_inline_water:
                    if no_bool_op:
                        out.append(f'{ind}        if get_water() < {w_ceil}:')
                        out.append(f'{ind}            if {wcond}:')
                        out.append(f'{ind}                use_item(WATER, 1)')
                    else:
                        out.append(f'{ind}        if get_water() < {w_ceil} and {wcond}:')
                        out.append(f'{ind}            use_item(WATER, 1)')
                else:
                    out.append(f'{ind}        if get_water() < {w_ceil}:')
                    out.append(f'{ind}            use_item(WATER, 1)')
            else:
                out.append(f'{ind}        w = get_water()')
                out.append(f'{ind}        if w < {w_ceil}:')
                out.append(f'{ind}            {hyd}(w)')
        out.append(f'{ind}        plant(TREE)')
        if skip_free_unripe:
            out.append(f'{ind}        r = {dec_name}[get_companion()]()')
            out.append(f'{ind}        while not r:')
            out.append(f'{ind}            harvest()')
            out.append(f'{ind}            plant(TREE)')
            out.append(f'{ind}            r = {dec_name}[get_companion()]()')
            out.append(f'{ind}        growing_{ci} = r')
        else:
            out.append(f'{ind}        while not {dec_name}[get_companion()]():')
            out.append(f'{ind}            harvest()')
            out.append(f'{ind}            plant(TREE)')
            out.append(f'{ind}        growing_{ci} = 1')
        out.append(f'{ind}        entity_{ci} = 1')
        if mode == 'end':
            out.append(f'{ind}return False')
        return out

    def emit_edge_adv(pos_cell, rem, end_cell, base_ind, out, fast_mode=False):
        if not rem:
            for step in directions(pos_cell, end_cell):
                out.append(f'{base_ind}move({step})')
            return
        (s_cell, sl), *rest = rem
        si = idx_of[s_cell]
        sid = supp_slot_id[(si, sl)]
        vs_fn = f'visit_sf_{si}' if (fast_supp_opt and fast_mode) else f'visit_s_{si}'
        if fast_supp_opt and len(ve[s_cell]) == 1:
            out.append(f'{base_ind}if sdir_{sid}:')
            for step in directions(pos_cell, s_cell):
                out.append(f'{base_ind}    move({step})')
            out.append(f'{base_ind}    {vs_fn}(swish_{sid})')
            for ln in slot_release(sid):
                out.append(f'{base_ind}    {ln}')
            out.append(f'{base_ind}    sdir_{sid} = False')
            emit_edge_adv(s_cell, rest, end_cell, base_ind + '    ', out, fast_mode=fast_mode)
            out.append(f'{base_ind}else:')
            for ln in slot_release(sid):
                out.append(f'{base_ind}    {ln}')
            out.append(f'{base_ind}    sdir_{sid} = False')
            emit_edge_adv(pos_cell, rest, end_cell, base_ind + '    ', out, fast_mode=fast_mode)
        elif no_bool_op:
            out.append(f'{base_ind}if swish_{sid}:')
            out.append(f'{base_ind}    if swish_{sid} != entity_{si}:')
            for step in directions(pos_cell, s_cell):
                out.append(f'{base_ind}        move({step})')
            out.append(f'{base_ind}        {vs_fn}(swish_{sid})')
            for ln in slot_release(sid):
                out.append(f'{base_ind}        {ln}')
            emit_edge_adv(s_cell, rest, end_cell, base_ind + '        ', out, fast_mode=fast_mode)
            out.append(f'{base_ind}    else:')
            for ln in slot_release(sid):
                out.append(f'{base_ind}        {ln}')
            emit_edge_adv(pos_cell, rest, end_cell, base_ind + '        ', out, fast_mode=fast_mode)
            out.append(f'{base_ind}else:')
            emit_edge_adv(pos_cell, rest, end_cell, base_ind + '    ', out, fast_mode=fast_mode)
        else:
            out.append(f'{base_ind}if swish_{sid} and swish_{sid} != entity_{si}:')
            for step in directions(pos_cell, s_cell):
                out.append(f'{base_ind}    move({step})')
            out.append(f'{base_ind}    {vs_fn}(swish_{sid})')
            for ln in slot_release(sid):
                out.append(f'{base_ind}    {ln}')
            emit_edge_adv(s_cell, rest, end_cell, base_ind + '    ', out, fast_mode=fast_mode)
            out.append(f'{base_ind}else:')
            for ln in slot_release(sid):
                out.append(f'{base_ind}    {ln}')
            emit_edge_adv(pos_cell, rest, end_cell, base_ind + '    ', out, fast_mode=fast_mode)

    def emit_sweep(fn_name, visit_prefix, check_ret):
        out = [f'def {fn_name}():']
        for sid, (si, sl, _) in enumerate(supp_slots):
            for ln in slot_release(sid):
                out.append(f'    global {ln.split()[0]}')
            if fast_supp_opt and len(ve[local[si]]) == 1:
                out.append(f'    global sdir_{sid}')
        if check_ret:
            out.append(f'    if {visit_prefix}_{start_site}():')
            out.append('        return True')
        else:
            out.append(f'    {visit_prefix}_{start_site}()')
        for p in range(K):
            emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '    ', out, fast_mode=(fn_name == 'sweep_end'))
            nxt_ci = core_indices[(p + 1) % K]
            if nxt_ci != start_site:
                if check_ret:
                    out.append(f'    if {visit_prefix}_{nxt_ci}():')
                    out.append('        return True')
                else:
                    out.append(f'    {visit_prefix}_{nxt_ci}()')
        if check_ret:
            out.append('    return False')
        out.extend(['', ''])
        return out

    def emit_sweep_fast_inlined():
        out = ['def sweep_fast(laps):']
        if hay_per_lap:
            out.append('    global hay_low')
        for ci in core_indices:
            for ln in core_release(ci):
                out.append(f'    global {ln.split()[0]}')
            out.append(f'    global entity_{ci}')
            out.append(f'    global growing_{ci}')
        for sid, (si, sl, _) in enumerate(supp_slots):
            for ln in slot_release(sid):
                out.append(f'    global {ln.split()[0]}')
            if fast_supp_opt and len(ve[local[si]]) == 1:
                out.append(f'    global sdir_{sid}')
        if water_skip_n >= 2:
            out.append(f'    for _ in range(laps // {water_skip_n}):')
            if hay_per_lap:
                out.append(f'        hay_low = num_items(HAY) < {hay_target}')
            out.extend(emit_core_body(0, '        ', 'fast', do_water=True))
            for p in range(K):
                emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '        ', out, fast_mode=True)
                nxt_p = (p + 1) % K
                if nxt_p != 0:
                    out.extend(emit_core_body(nxt_p, '        ', 'fast', do_water=True))
            for _sk in range(water_skip_n - 1):
                out.extend(emit_core_body(0, '        ', 'fast', do_water=False))
                for p in range(K):
                    emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '        ', out, fast_mode=True)
                    nxt_p = (p + 1) % K
                    if nxt_p != 0:
                        out.extend(emit_core_body(nxt_p, '        ', 'fast', do_water=False))
        else:
            out.append('    for _ in range(laps):')
            if hay_per_lap:
                out.append(f'        hay_low = num_items(HAY) < {hay_target}')
            out.extend(emit_core_body(0, '        ', 'fast'))
            for p in range(K):
                emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '        ', out, fast_mode=True)
                nxt_p = (p + 1) % K
                if nxt_p != 0:
                    out.extend(emit_core_body(nxt_p, '        ', 'fast'))
        if hay_per_lap:
            out.append('    hay_low = True')
        out.extend(['', ''])
        return out

    if ramp_laps > 0:
        lines.extend(emit_sweep('sweep_ramp', 'vr', False))
    if dyn_handoff and t_warm > 0:
        out_t = ['def sweep_ramp_tail(p0):']
        for sid, (si, sl, _) in enumerate(supp_slots):
            for ln in slot_release(sid):
                out_t.append(f'    global {ln.split()[0]}')
            if fast_supp_opt and len(ve[local[si]]) == 1:
                out_t.append(f'    global sdir_{sid}')
        vpref = 'vr' if ramp_laps > 0 else 've'
        for p in range(K):
            ci = core_indices[p]
            out_t.append(f'    if p0 <= {p}:')
            out_t.append(f'        {vpref}_{ci}()')
            emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '        ', out_t, fast_mode=(ramp_laps == 0))
        out_t.extend(['', ''])
        lines.extend(out_t)
    if fast_laps > 0:
        lines.extend(emit_sweep_fast_inlined())
    lines.extend(emit_sweep('sweep_end', 've', True))

    # Build decodes (per-core if multi_slot else single decode_0)
    world_grass = {shift(o, g) for o in origins for g in grass_set}
    world_steady_grass = {shift(o, g) for o in origins for g in steady_grass_set}
    reachable_all = sorted({(x + dx, y + dy) for x, y in cores for dx, dy in product(range(-3, 4), repeat=2)
                            if 0 < abs(dx) + abs(dy) <= 3})
    reach_idx = {cell: i for i, cell in enumerate(reachable_all)}
    lines.append('def build_decodes(x, y):')
    for p in range(n_dec):
        lines.append(f'    global decode_{p}')
        if pwg_set:
            lines.append(f'    global decode_r_{p}')
    x_names = {xv: f'x_{xv + 10}' for xv in sorted({pt[0] for pt in reachable_all})}
    y_names = {yv: f'y_{yv + 10}' for yv in sorted({pt[1] for pt in reachable_all})}
    for axis, names in [('x', x_names), ('y', y_names)]:
        for offset, name in names.items():
            lines.append(f'    {name} = ({axis} + ({offset})) % 32')
    for idx_r, (rx, ry) in enumerate(reachable_all):
        lines.append(f'    p_{idx_r} = ({x_names[rx]}, {y_names[ry]})')

    if multi_slot:
        dec_variants = [('decode', world_steady_grass)] + ([('decode_r', world_grass)] if pwg_set else [])
        for dec_pref, wg_cur in dec_variants:
            for g_idx, (g_cores, g_map) in enumerate(groups):
                union_reach = sorted({cell for p in g_cores for cell in core_reaches[p]})
                lines.append(f'    {dec_pref}_{g_idx} = {{')
                for cell in union_reach:
                    rid = reach_idx[cell]
                    for kind, name in enumerate(KINDS, 1):
                        if cell in steady_grass_set or cell not in local_set:
                            if kind == 1 and (cell in steady_grass_set or shift(cell, (0, 0)) in wg_cur):
                                handler = 'reuse_grass'
                            else:
                                handler = 'reject'
                        elif cell in core_set:
                            if kind == 3 and not allow_core_carrot:
                                handler = 'reject'
                            else:
                                handler = f'claim_c_{idx_of[cell]}_{kind}'
                        else:
                            if dedup_decode:
                                sid = g_map[cell]
                            else:
                                si = idx_of[cell]
                                sl = core_to_supp_slot[(g_cores[0], cell)]
                                sid = supp_slot_id[(si, sl)]
                            if reject_det2_carrot and kind == 3 and (cell[0] + cell[1]) % 2 == 0:
                                handler = 'reject'
                            else:
                                handler = f'claim_s_{sid}_{kind}'
                        lines.append(f'        (Entities.{name}, p_{rid}): {handler},')
                lines.append('    }')
    else:
        lines.append('    decode_0 = {')
        for idx_r, cell in enumerate(reachable_all):
            for kind, name in enumerate(KINDS, 1):
                if cell in steady_grass_set or cell not in local_set:
                    if kind == 1 and (cell in steady_grass_set or shift(cell, (0, 0)) in world_steady_grass):
                        handler = 'reuse_grass'
                    else:
                        handler = 'reject'
                elif cell in core_set:
                    if kind == 3 and not allow_core_carrot:
                        handler = 'reject'
                    else:
                        handler = f'claim_c_{idx_of[cell]}_{kind}'
                else:
                    si = idx_of[cell]
                    sid = supp_slot_id[(si, 0)]
                    handler = f'claim_s_{sid}_{kind}'
                lines.append(f'        (Entities.{name}, p_{idx_r}): {handler},')
        lines.append('    }')
    lines.extend(['', ''])

    # vr_i, ve_i, visit_s_i
    for p, ci in enumerate(core_indices):
        if ramp_laps > 0:
            lines.append(f'def vr_{ci}():')
            for ln in core_release(ci):
                lines.append(f'    global {ln.split()[0]}')
            lines.append(f'    global entity_{ci}')
            lines.append(f'    global growing_{ci}')
            lines.extend(emit_core_body(p, '    ', 'ramp'))
            lines.extend(['', ''])
        lines.append(f'def ve_{ci}():')
        for ln in core_release(ci):
            lines.append(f'    global {ln.split()[0]}')
        lines.append(f'    global entity_{ci}')
        lines.append(f'    global growing_{ci}')
        lines.extend(emit_core_body(p, '    ', 'end'))
        lines.extend(['', ''])

    for si in supp_indices:
        lines.append(f'def visit_s_{si}(c):')
        lines.append(f'    global entity_{si}')
        lines.append(f'    global soil_{si}')
        lines.append(f'    e = entity_{si}')
        lines.append('    if c == 3:')
        lines.append('        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:')
        lines.append(f'            if not soil_{si}:')
        lines.append('                till()')
        lines.append(f'                soil_{si} = True')
        lines.append('            elif e:')
        lines.append('                harvest()')
        lines.append('            plant(CARROT)')
        lines.append(f'            entity_{si} = 3')
        lines.append('            return')
        lines.append('        c = 2')
        lines.append('        if e == 2:')
        lines.append('            return')
        lines.append(f'    if c == 1 and soil_{si}:')
        lines.append('        till()')
        lines.append(f'        soil_{si} = False')
        lines.append('    else:')
        lines.append('        if e > 1:')
        lines.append('            harvest()')
        lines.append('        if c == 2:')
        lines.append('            plant(BUSH)')
        lines.append(f'    entity_{si} = c')
        lines.extend(['', ''])
        if fast_supp_opt:
            lines.append(f'def visit_sf_{si}(c):')
            lines.append(f'    global entity_{si}')
            lines.append(f'    global soil_{si}')
            lines.append(f'    e = entity_{si}')
            lines.append('    if c == 3:')
            if hay_per_lap and no_bool_op:
                lines.append('        if not hay_low:')
                lines.append(f'            if not soil_{si}:')
                lines.append('                till()')
                lines.append(f'                soil_{si} = True')
                lines.append('            else:')
                lines.append('                harvest()')
                lines.append('            plant(CARROT)')
                lines.append(f'            entity_{si} = 3')
                lines.append('            return')
                lines.append('        if num_items(HAY) >= carrot_hay_reserve:')
                lines.append(f'            if not soil_{si}:')
                lines.append('                till()')
                lines.append(f'                soil_{si} = True')
                lines.append('            else:')
                lines.append('                harvest()')
                lines.append('            plant(CARROT)')
                lines.append(f'            entity_{si} = 3')
                lines.append('            return')
            else:
                if hay_per_lap:
                    lines.append('        if not hay_low or num_items(HAY) >= carrot_hay_reserve:')
                else:
                    lines.append('        if num_items(HAY) >= carrot_hay_reserve:')
                lines.append(f'            if not soil_{si}:')
                lines.append('                till()')
                lines.append(f'                soil_{si} = True')
                lines.append('            elif e:')
                lines.append('                harvest()')
                lines.append('            plant(CARROT)')
                lines.append(f'            entity_{si} = 3')
                lines.append('            return')
            lines.append('        c = 2')
            lines.append('        if e == 2:')
            lines.append('            return')
            lines.append(f'    if c == 1 and soil_{si}:')
            lines.append('        till()')
            lines.append(f'        soil_{si} = False')
            lines.append('    else:')
            lines.append('        if e > 1:')
            lines.append('            harvest()')
            lines.append('        if c == 2:')
            lines.append('            plant(BUSH)')
            lines.append(f'    entity_{si} = c')
            lines.extend(['', ''])

    # Claim functions for cores
    for ci in core_indices:
        kmax = 4 if allow_core_carrot else 3
        flags = tuple(f'blocked_{ci}_{k}' for k in range(1, kmax))
        for kind, flag in enumerate(flags, 1):
            lines.append(f'def claim_c_{ci}_{kind}():')
            lines.append(f'    global wish_{ci}')
            for name in flags:
                if name != flag:
                    lines.append(f'    global {name}')
            lines.append(f'    if {flag}:')
            lines.append('        return 0')
            lines.append(f'    wish_{ci} = {kind}')
            for name in flags:
                if name != flag:
                    lines.append(f'    {name} = True')
            lines.append('    return 1')
            lines.extend(['', ''])

    # Claim functions for support slots
    for sid, (si, sl, _) in enumerate(supp_slots):
        is_single = fast_supp_opt and len(ve[local[si]]) == 1
        flags = tuple(f'sblk_{sid}_{k}' for k in range(1, 4))
        for kind, flag in enumerate(flags, 1):
            lines.append(f'def claim_s_{sid}_{kind}():')
            lines.append(f'    global swish_{sid}')
            for name in flags:
                if name != flag:
                    lines.append(f'    global {name}')
            if is_single:
                lines.append(f'    global sdir_{sid}')
            lines.append(f'    if {flag}:')
            lines.append('        return 0')
            lines.append(f'    swish_{sid} = {kind}')
            if is_single:
                lines.append(f'    sdir_{sid} = entity_{si} != {kind}')
            for name in flags:
                if name != flag:
                    lines.append(f'    {name} = True')
            lines.append('    return 1')
            lines.extend(['', ''])

    # Warmup / sweep_open module with multi-slot-safe handoff!
    if t_warm > 0:
        core_pos_arr = tuple(core_pos_of_idx.get(i, -1) for i in range(32))
        supp_slots_of = []
        for i in range(32):
            if i in supp_indices:
                s = local[i]
                supp_slots_of.append(tuple((supp_slot_id[(i, sl)], e) for sl, e in enumerate(ve[s])))
            else:
                supp_slots_of.append(())
        n_sslots = len(supp_slots)

        if open_mode == 'sweep16':
            # Build optimal TSP cycle on warm_tree_cells, rotated to start at local[start_site]
            wt_cells = [local[i] for i in warm_tree_idx]
            cyc_wt = tsp_cycle(wt_cells)
            loop_open = [wt_cells[i] for i in cyc_wt]
            st_pos = loop_open.index(local[start_site])
            loop_open = loop_open[st_pos:] + loop_open[:st_pos]
            M = len(loop_open)
            open_supps = sorted(local_set - set(loop_open) - grass_set)
            # Assign each open_supp to all its zero-detour edges (or single min-detour edge)
            open_edge_supps = [[] for _ in range(M)]
            for s in open_supps:
                ze = [e for e in range(M) if distance(loop_open[e], s) + distance(s, loop_open[(e + 1) % M]) == distance(loop_open[e], loop_open[(e + 1) % M])]
                if ze:
                    for e in ze[:2]:
                        open_edge_supps[e].append(idx_of[s])
                else:
                    be = min(range(M), key=lambda e: (distance(loop_open[e], s) + distance(s, loop_open[(e + 1) % M]) - distance(loop_open[e], loop_open[(e + 1) % M]), e))
                    open_edge_supps[be].append(idx_of[s])
            # Cap <= 2 visits per edge so code stays tiny
            for e in range(M):
                if len(open_edge_supps[e]) > 2:
                    # Keep supports that don't appear elsewhere first
                    counts = {si: sum(si in lst for lst in open_edge_supps) for si in open_edge_supps[e]}
                    open_edge_supps[e].sort(key=lambda si: counts[si])
                    while len(open_edge_supps[e]) > 2 and counts[open_edge_supps[e][-1]] > 1:
                        rem_si = open_edge_supps[e].pop()
                        counts[rem_si] -= 1

            # Build helper functions for sweep_open
            lines.extend([
                'o_plants = None',
                'o_soil = None',
                'o_comp = None',
                'o_ck = None',
                'o_hold = None',
                'o_wish = None',
                'o_pend = None',
                'o_wood_ok = False',
                'o_outer_live = 0',
                'o_stopping = False',
                'o_finishing = False',
                'o_decode = None',
                '',
                '',
                'def o_claim(sp, k):',
                '    global o_wood_ok',
                '    if sp < 0:',
                '        return sp != -3',
                '    if k == 3:',
                '        if not o_wood_ok:',
                '            if num_items(WOOD) < carrot_wood_reserve:',
                '                return False',
                '            o_wood_ok = True',
                '        if num_items(HAY) < carrot_hay_reserve:',
                '            return False',
                '    if o_plants[sp] == 4:',
                '        return False',
                '    if o_hold[sp]:',
                '        if o_plants[sp] == k:',
                '            o_hold[sp] += 1',
                '            return True',
                '        return False',
                '    w = o_wish[sp]',
                '    if w:',
                '        if w == k:',
                '            o_pend[sp] += 1',
                '            return True',
                '        return False',
                '    if o_plants[sp] == k:',
                '        o_hold[sp] = 1',
                '        return True',
                '    o_wish[sp] = k',
                '    o_pend[sp] = 1',
                '    return True',
                '',
                '',
                'def o_install(at, want):',
                '    kind = o_plants[at]',
                '    if kind == want:',
                '        return',
                '    if want == 3:',
                '        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:',
                '            if not o_soil[at]:',
                '                till()',
                '                o_soil[at] = True',
                '            elif kind:',
                '                harvest()',
                '            plant(CARROT)',
                '            o_plants[at] = 3',
                '            return',
                '        want = 2',
                '        if kind == 2:',
                '            return',
                '    if want == 1:',
                '        if o_soil[at]:',
                '            till()',
                '            o_soil[at] = False',
                '        elif kind > 1:',
                '            harvest()',
                '        o_plants[at] = 1',
                '    else:',
                '        if o_soil[at] and WARM_CORE[at]:',
                '            till()',
                '            o_soil[at] = False',
                '        elif kind > 1:',
                '            harvest()',
                '        plant(BUSH)',
                '        o_plants[at] = 2',
                '',
                '',
                'def o_visit_tree(at):',
                '    global o_outer_live',
                '    is_core = WARM_CORE[at]',
                '    if o_plants[at] == 4:',
                '        sp = o_comp[at]',
                '        if can_harvest() and (sp < 0 or o_plants[sp] == o_ck[at]):',
                '            harvest()',
                '            if not is_core:',
                '                o_outer_live -= 1',
                '            if sp >= 0:',
                '                o_hold[sp] -= 1',
                '            o_plants[at] = 1',
                '            o_comp[at] = -3',
                '            o_ck[at] = 0',
                '        else:',
                '            if is_core:',
                '                w = get_water()',
                f'                if w < {ramp_ceil}:',
                '                    hydrate_ramp(w)',
                '            return',
                '    if o_hold[at]:',
                '        return',
                '    if o_wish[at]:',
                '        o_install(at, o_wish[at])',
                '        o_hold[at] = o_pend[at]',
                '        o_pend[at] = 0',
                '        o_wish[at] = 0',
                '        return',
                '    if is_core:',
                '        if o_finishing:',
                '            return',
                '    elif o_stopping:',
                '        return',
                '    kind = o_plants[at]',
                '    if o_soil[at]:',
                '        till()',
                '        o_soil[at] = False',
                '    elif kind > 1:',
                '        harvest()',
                f'    elif num_items(HAY) < {hay_target}:',
                '        if can_harvest():',
                '            harvest()',
            ])
            if warm_water_outer:
                lines.extend([
                    '    w = get_water()',
                    f'    if w < {ramp_ceil}:',
                    '        hydrate_ramp(w)',
                ])
            else:
                lines.extend([
                    '    if is_core:',
                    '        w = get_water()',
                    f'        if w < {ramp_ceil}:',
                    '            hydrate_ramp(w)',
                ])
            lines.extend([
                '    plant(TREE)',
                '    sp2, k2 = o_decode[get_companion()]',
                '    while not o_claim(sp2, k2):',
                '        harvest()',
                '        plant(TREE)',
                '        sp2, k2 = o_decode[get_companion()]',
                '    o_plants[at] = 4',
                '    o_comp[at] = sp2',
                '    o_ck[at] = k2',
                '    if not is_core:',
                '        o_outer_live += 1',
                '',
                '',
                'def o_visit_supp(si):',
                '    o_install(si, o_wish[si])',
                '    o_hold[si] = o_pend[si]',
                '    o_pend[si] = 0',
                '    o_wish[si] = 0',
                '',
                '',
                'def o_lap():',
            ])
            # Emit unrolled 32-step loop with conditional support detours!
            def emit_o_adv(pos_cell, rem_sis, end_cell, ind):
                if not rem_sis:
                    for step in directions(pos_cell, end_cell):
                        lines.append(f'{ind}move({step})')
                    return
                si, *rest = rem_sis
                s_cell = local[si]
                lines.append(f'{ind}if not o_hold[{si}] and o_wish[{si}] and o_wish[{si}] != o_plants[{si}]:')
                for step in directions(pos_cell, s_cell):
                    lines.append(f'{ind}    move({step})')
                lines.append(f'{ind}    o_visit_supp({si})')
                emit_o_adv(s_cell, rest, end_cell, ind + '    ')
                lines.append(f'{ind}else:')
                lines.append(f'{ind}    if not o_hold[{si}] and o_wish[{si}]:')
                lines.append(f'{ind}        o_hold[{si}] = o_pend[{si}]')
                lines.append(f'{ind}        o_pend[{si}] = 0')
                lines.append(f'{ind}        o_wish[{si}] = 0')
                emit_o_adv(pos_cell, rest, end_cell, ind + '    ')

            lines.append(f'    o_visit_tree({idx_of[loop_open[0]]})')
            for e in range(M):
                emit_o_adv(loop_open[e], open_edge_supps[e], loop_open[(e + 1) % M], '    ')
                nxt_i = idx_of[loop_open[(e + 1) % M]]
                if nxt_i != start_site:
                    lines.append(f'    o_visit_tree({nxt_i})')
            lines.extend([
                '',
                '',
                'def sweep_open(decode_goal):',
                '    global o_plants',
                '    global o_soil',
                '    global o_comp',
                '    global o_ck',
                '    global o_hold',
                '    global o_wish',
                '    global o_pend',
                '    global o_wood_ok',
                '    global o_outer_live',
                '    global o_stopping',
                '    global o_finishing',
                '    global o_decode',
                '    o_plants = [' + ', '.join(['1'] * 32) + ']',
                '    o_soil = [' + ', '.join(['False'] * 32) + ']',
                '    o_comp = [' + ', '.join(['-3'] * 32) + ']',
                '    o_ck = [' + ', '.join(['0'] * 32) + ']',
                '    o_hold = [' + ', '.join(['0'] * 32) + ']',
                '    o_wish = [' + ', '.join(['0'] * 32) + ']',
                '    o_pend = [' + ', '.join(['0'] * 32) + ']',
                '    o_wood_ok = False',
                '    o_outer_live = 0',
                '    o_stopping = False',
                '    o_finishing = False',
                '    o_decode = decode_goal',
                '    for step in START_APPROACH:',
                '        move(step)',
                '    while True:',
                '        o_lap()',
                f'        if not o_stopping and get_time() >= {t_warm}:',
                '            o_stopping = True',
                '        if o_stopping and not o_finishing and not o_outer_live:',
                '            o_finishing = True',
                '        if o_finishing:',
                '            ready_handoff = True',
                '            init_cwish = [' + ', '.join(['0'] * 32) + ']',
                '            init_swish = [' + ', '.join(['0'] * n_sslots) + ']',
                '            for ci in CORE_LIST:',
                '                if o_plants[ci] == 4:',
                '                    sp = o_comp[ci]',
                '                    if sp >= 0:',
                '                        ck = o_ck[ci]',
                '                        if o_plants[sp] != ck:',
                '                            ready_handoff = False',
                '                            break',
                '                        cp_ci = CORE_POS[ci]',
                '                        cp_sp = CORE_POS[sp]',
                '                        if cp_sp >= 0:',
                '                            if cp_sp < cp_ci:',
                '                                if init_cwish[sp] and init_cwish[sp] != ck:',
                '                                    ready_handoff = False',
                '                                    break',
                '                                init_cwish[sp] = ck',
                '                        else:',
                '                            for sid, ed in SUPP_SLOTS_OF[sp]:',
                '                                if ed < cp_ci:',
                '                                    if init_swish[sid] and init_swish[sid] != ck:',
                '                                        ready_handoff = False',
                '                                        break',
                '                                    init_swish[sid] = ck',
                '                            if not ready_handoff:',
                '                                break',
                '            if ready_handoff:',
                '                for ci in CORE_LIST:',
                '                    if o_soil[ci] and o_plants[ci] != 3:',
                '                        ready_handoff = False',
                '                        break',
                '            if ready_handoff:',
                '                resume_sweep(o_plants, o_soil, init_cwish, init_swish)',
                '                return',
                '',
                '',
            ])
        else:
            init_ready = [0 if i in warm_tree_set else 99999 for i in range(32)]

            lines.extend([
                'w_q = None',
                'w_ck = None',
                'w_plants = None',
                'w_soil = None',
                'w_comp = None',
                'w_ready = None',
                'w_gu = None',
                'w_wood_ok = False',
                '',
                '',
                'def update_tile_ready(at, sowing_outer, finishing):',
                '    if w_plants[at] == 4:',
                '        return',
                '    q = w_q[at]',
                '    if q:',
                '        if w_plants[at] != w_ck[q[0]]:',
            ] + ([
                '            if finishing:',
                '                w_ready[at] = 0',
                '            else:',
                f'                w_ready[at] = w_gu[q[0]] - {supp_lead}',
            ] if supp_lead > 0 else [
                '            w_ready[at] = 0',
            ]) + [
                '        else:',
                '            w_ready[at] = 99999',
                '        return',
                '    if WARM_CORE[at]:',
                '        if finishing:',
            ] + ([
                '            if w_soil[at]:',
                '                w_ready[at] = 0',
                '            else:',
                '                w_ready[at] = 99999',
            ] if (warm_allow_cc and not allow_core_carrot) else [
                '            w_ready[at] = 99999',
            ]) + [
                '        else:',
                '            w_ready[at] = 0',
                '        return',
                '    if WARM_TREE[at] and sowing_outer:',
                '        w_ready[at] = 0',
            ] + ([
                '    elif finishing and WARM_PWG[at] and (w_plants[at] != 1 or w_soil[at]):',
                '        w_ready[at] = 0',
            ] if (pwg_set and pwg_warm_full) else []) + [
                '    else:',
                '        w_ready[at] = 99999',
                '',
                '',
                'def take_q(at, other, kind' + (', gu_est' if no_hol_block else '') + '):',
                '    global w_wood_ok',
                '    if other < 0:',
                '        return other != -3',
                '    if kind == 3:',
                '        if not w_wood_ok:',
                '            if num_items(WOOD) < carrot_wood_reserve:',
                '                return False',
                '            w_wood_ok = True',
                '        if num_items(HAY) < carrot_hay_reserve:',
                '            return False',
                '    if w_plants[other] == 4:',
            ] + ([
                f'        if w_gu[other] > gu_est + {hol_slack}:',
                '            return False',
            ] if no_hol_block else []) + [
                '        next_site = other',
                '        while next_site >= 0:',
                '            if next_site == at:',
                '                return False',
                '            if w_plants[next_site] != 4:',
                '                break',
                '            next_site = w_comp[next_site]',
                '    q = w_q[other]',
                '    was_empty = not q',
            ] + ([
                '    if not was_empty:',
                '        q0 = q[0]',
                '        if w_ck[q0] != kind:',
                '            if w_plants[other] != 4 and gu_est + 0.3 < w_gu[q0]:',
                '                for wc in q:',
                '                    if w_ck[wc] != kind:',
                '                        w_ready[wc] = 99999',
                '                q.insert(0, at)',
                '                if w_plants[other] != kind:',
                f'                    w_ready[other] = gu_est - {supp_lead}' if supp_lead > 0 else '                    w_ready[other] = 0',
                '                return True',
                f'            if w_gu[q0] > gu_est + {hol_slack}:',
                '                return False',
            ] if (no_hol_block and prio_q) else ([
                '    if not was_empty:',
                '        q0 = q[0]',
                f'        if w_ck[q0] != kind and w_gu[q0] > gu_est + {hol_slack}:',
                '            return False',
            ] if no_hol_block else [])) + [
                '    q.append(at)',
                '    if was_empty and w_plants[other] != 4:',
                '        if w_plants[other] != kind:',
                f'            w_ready[other] = gu_est - {supp_lead}' if (supp_lead > 0 and no_hol_block) else '            w_ready[other] = 0',
                '        else:',
                '            w_ready[other] = 99999',
                '    return True',
                '',
                '',
                'def warmup(decode_goal' + (', decode_bush' if idle_bush else ((', wx, wy' + (', owner' if early_fert_unlock else '')) if (defer_decodes and wave0_mode != 'none') else (', owner' if early_fert_unlock else ''))) + '):',
                '    global w_q',
                '    global w_ck',
                '    global w_plants',
                '    global w_soil',
                '    global w_comp',
                '    global w_ready',
                '    global w_gu',
                '    global w_wood_ok',
                '    w_wood_ok = False',
                '    q_list = []',
                '    for _ in range(32):',
                '        q_list.append([])',
                '    comp_kind = [' + ', '.join(['0'] * 32) + ']',
                '    growing_until = [' + ', '.join(['0'] * 32) + ']',
                '    plants = [' + ', '.join(['1'] * 32) + ']',
                '    soil = [' + ', '.join(['False'] * 32) + ']',
                '    companion = [' + ', '.join(['-3'] * 32) + ']',
                f'    ready_at = {init_ready!r}',
                '    w_q = q_list',
                '    w_ck = comp_kind',
                '    w_plants = plants',
                '    w_soil = soil',
                '    w_comp = companion',
                '    w_ready = ready_at',
                '    w_gu = growing_until',
                f'    cursor = {start_site}',
                '    for step in START_APPROACH:',
                '        move(step)',
                '    outer_live = 0',
                '    outer_stopped = False',
                '    finishing = False',
                '    sowing_outer = True',
            ] + ([
                '    w_lvl = [' + ', '.join(['0.0'] * 32) + ']',
                '    rem_base = [' + ', '.join(['0.0'] * 32) + ']',
                '    last_t = [' + ', '.join(['0.0'] * 32) + ']',
            ] if idle_water != 'none' else []) + (['    fert_done = owner != 0'] if early_fert_unlock else []) + ([
                '    for at in WAVE0_ORDER:',
                '        for step in WARM_PATHS[cursor][at]:',
                '            move(step)',
                '        cursor = at',
                '        q = q_list[at]',
                '        if q:',
                '            want = comp_kind[q[0]]',
                '            if want == 2:',
                '                plant(BUSH)',
                '                plants[at] = 2',
                '            elif want == 3:',
                '                if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:',
                '                    till()',
                '                    soil[at] = True',
                '                    plant(CARROT)',
                '                    plants[at] = 3',
                '                else:',
                '                    plant(BUSH)',
                '                    plants[at] = 2',
                '            cur_p = plants[at]',
                '            for waiting_c in q:',
                '                if comp_kind[waiting_c] == cur_p:',
                '                    ready_at[waiting_c] = growing_until[waiting_c]',
                '                else:',
                '                    ready_at[waiting_c] = 99999',
                '            ready_at[at] = 99999',
                '            continue',
                f'        if num_items(HAY) < {hay_target}:',
                '            if can_harvest():',
                '                harvest()',
                '        if WARM_CORE[at]:',
                '            w = get_water()',
                f'            if w < {ramp_ceil}:',
                '                w = hydrate_ramp(w)',
                '                if w > 1.0:',
                '                    w = 1.0',
                '        else:',
                '            w = 0',
                '        plant(TREE)',
                f'        dur = {est_factor} / (1 + 4 * w)',
                '        gu_est = get_time() + dur',
                '        sp2, k2 = decode_goal[get_companion()]',
                '        while not take_q(at, sp2, k2' + (', gu_est' if no_hol_block else '') + '):',
                '            harvest()',
                '            plant(TREE)',
                '            sp2, k2 = decode_goal[get_companion()]',
                '        plants[at] = 4',
                '        companion[at] = sp2',
                '        comp_kind[at] = k2',
                '        if not WARM_CORE[at]:',
                '            outer_live += 1',
            ] + ([
                '        t_p = get_time()',
                '        w_lvl[at] = w',
                f'        rem_base[at] = {est_factor}',
                '        last_t[at] = t_p',
                '        if not fert_done and WARM_CORE[at] and num_items(FERT):',
                '            if use_item(FERT):',
                '                fert_done = True',
                '                rem_base[at] = 4.6',
                '                gu = t_p + 4.6 / (1 + 4 * w)',
                '            else:',
                '                gu = t_p + dur',
                '        else:',
                '            gu = t_p + dur',
            ] if (idle_water != 'none' and early_fert_unlock) else ([
                '        t_p = get_time()',
                '        w_lvl[at] = w',
                f'        rem_base[at] = {est_factor}',
                '        last_t[at] = t_p',
                '        gu = t_p + dur',
            ] if idle_water != 'none' else [
                '        gu = get_time() + dur',
            ])) + [
                '        growing_until[at] = gu',
                '        if sp2 < 0 or plants[sp2] == k2:',
                '            ready_at[at] = gu',
                '        else:',
                '            ready_at[at] = 99999',
            ] + (['    build_decodes(wx, wy)'] if defer_decodes else []) if wave0_mode != 'none' else []) + [
                '    while True:',
                '        if outer_stopped and not finishing:',
                '            if not outer_live:',
            ] + ([
                '                if get_time() >= ' + str(t_warm + 8) + ':',
                '                    finishing = True',
                '                    for ci in CORE_LIST:',
                '                        update_tile_ready(ci, False, True)',
                '        if outer_stopped and not outer_live:',
            ] if no_finish_stall else [
                '                finishing = True',
                '                for ci in CORE_LIST:',
                '                    update_tile_ready(ci, False, True)',
            ] + ([
                '                for pi in PWG_LIST:',
                '                    update_tile_ready(pi, False, True)',
            ] if (pwg_set and pwg_warm_full) else []) + ([
                '                for oi in OUTER_SUPP_LIST:',
                '                    update_tile_ready(oi, False, True)',
            ] if supp_lead > 0 else []) + [
                '        if finishing:',
            ]) + ([
                '            p0 = 0',
                '            best_p0_val = 999999',
                '            for p_idx in range(' + str(K) + '):',
                '                ci_p = CORE_LIST[p_idx]',
                '                if plants[ci_p] == 4:',
                '                    pv = growing_until[ci_p]',
                '                else:',
                '                    pv = 0',
                '                if pv < best_p0_val:',
                '                    best_p0_val = pv',
                '                    p0 = p_idx',
                '            ready_handoff = True',
                '            init_cwish = [' + ', '.join(['0'] * 32) + ']',
                '            init_swish = [' + ', '.join(['0'] * n_sslots) + ']',
                '            for ci in CORE_LIST:',
                '                if plants[ci] == 4:',
                '                    sp = companion[ci]',
                '                    if sp >= 0:',
                '                        ck = comp_kind[ci]',
                '                        if plants[sp] != ck:',
                '                            ready_handoff = False',
                '                            break',
                f'                        r_ci = (CORE_POS[ci] - p0) % {K}',
                '                        cp_sp = CORE_POS[sp]',
                '                        if cp_sp >= 0:',
                f'                            if (cp_sp - p0) % {K} < r_ci:',
                '                                if init_cwish[sp] and init_cwish[sp] != ck:',
                '                                    ready_handoff = False',
                '                                    break',
                '                                init_cwish[sp] = ck',
                '                        else:',
                '                            for sid, ed in SUPP_SLOTS_OF[sp]:',
                f'                                if (ed - p0) % {K} < r_ci:',
                '                                    if init_swish[sid] and init_swish[sid] != ck:',
                '                                        ready_handoff = False',
                '                                        break',
                '                                    init_swish[sid] = ck',
                '                            if not ready_handoff:',
                '                                break',
                '            if ready_handoff:',
                '                for ci in CORE_LIST:',
                ('                    if soil[ci]:' if (warm_allow_cc and not allow_core_carrot) else '                    if soil[ci] and plants[ci] != 3:'),
                '                        ready_handoff = False',
                '                        break',
            ] + ([
                '            if ready_handoff:',
                '                for pi in PWG_LIST:',
                '                    if plants[pi] != 1 or soil[pi]:',
                '                        ready_handoff = False',
                '                        break',
            ] if (pwg_set and pwg_warm_full) else []) + [
                '            if ready_handoff:',
                '                for step in WARM_PATHS[cursor][CORE_LIST[p0]]:',
                '                    move(step)',
                '                resume_sweep(plants, soil, init_cwish, init_swish' + (', companion' if skip_free_unripe else '') + ')',
                '                if p0 > 0:',
                '                    sweep_ramp_tail(p0)',
                '                return',
            ] if dyn_handoff else [
                '            ready_handoff = True',
                '            init_cwish = [' + ', '.join(['0'] * 32) + ']',
                '            init_swish = [' + ', '.join(['0'] * n_sslots) + ']',
                '            for ci in CORE_LIST:',
                '                if plants[ci] == 4:',
                '                    sp = companion[ci]',
                '                    if sp >= 0:',
                '                        ck = comp_kind[ci]',
                '                        if plants[sp] != ck:',
                '                            ready_handoff = False',
                '                            break',
                '                        cp_ci = CORE_POS[ci]',
                '                        cp_sp = CORE_POS[sp]',
                '                        if cp_sp >= 0:',
                '                            if cp_sp < cp_ci:',
                '                                if init_cwish[sp] and init_cwish[sp] != ck:',
                '                                    ready_handoff = False',
                '                                    break',
                '                                init_cwish[sp] = ck',
                '                        else:',
                '                            for sid, ed in SUPP_SLOTS_OF[sp]:',
                '                                if ed < cp_ci:',
                '                                    if init_swish[sid] and init_swish[sid] != ck:',
                '                                        ready_handoff = False',
                '                                        break',
                '                                    init_swish[sid] = ck',
                '                            if not ready_handoff:',
                '                                break',
                '            if ready_handoff:',
                '                for ci in CORE_LIST:',
                ('                    if soil[ci]:' if (warm_allow_cc and not allow_core_carrot) else '                    if soil[ci] and plants[ci] != 3:'),
                '                        ready_handoff = False',
                '                        break',
            ] + ([
                '            if ready_handoff:',
                '                for pi in PWG_LIST:',
                '                    if plants[pi] != 1 or soil[pi]:',
                '                        ready_handoff = False',
                '                        break',
            ] if (pwg_set and pwg_warm_full) else []) + [
                '            if ready_handoff:',
                f'                for step in WARM_PATHS[cursor][{start_site}]:',
                '                    move(step)',
                '                resume_sweep(plants, soil, init_cwish, init_swish' + (', companion' if skip_free_unripe else '') + ')',
                '                return',
            ]) + (['        near_t = WARM_NEAR_TREE[cursor]', '        near_s = WARM_NEAR_SUPP[cursor]'] if warm_prio == 'tree_supp' else (['        near_c = WARM_NEAR_CORE[cursor]', '        near_o = WARM_NEAR_OUTER[cursor]', '        near_s = WARM_NEAR_SUPP[cursor]'] if warm_prio in ('core_outer_supp', 'core_supp_outer') else ['        near = WARM_NEAR[cursor]'])) + (['        near_cw = WARM_NEAR_CORE[cursor]', '        idle_w = -1'] if idle_water != 'none' else []) + [
                '        chosen = -1',
                '        while True:',
                '            now = get_time()',
                '            if not outer_stopped:',
                f'                if now >= {t_warm}:',
                '                    outer_stopped = True',
                '                    sowing_outer = False',
                '                    for oi in OUTER_TREE_LIST:',
                '                        update_tile_ready(oi, False, False)',
                '                    break',
            ] + ([
                '            for at in near_t:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
                '            if chosen >= 0:',
                '                break',
                '            for at in near_s:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
                '            if chosen >= 0:',
                '                break',
            ] if warm_prio == 'tree_supp' else ([
                '            for at in near_c:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
                '            if chosen >= 0:',
                '                break',
                '            for at in near_o:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
                '            if chosen >= 0:',
                '                break',
                '            for at in near_s:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
                '            if chosen >= 0:',
                '                break',
            ] if warm_prio == 'core_outer_supp' else ([
                '            for at in near_c:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
                '            if chosen >= 0:',
                '                break',
                '            for at in near_s:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
                '            if chosen >= 0:',
                '                break',
                '            for at in near_o:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
                '            if chosen >= 0:',
                '                break',
            ] if warm_prio == 'core_supp_outer' else ([
                '            for at, trv in near:',
                '                if ready_at[at] <= now + trv:',
                '                    chosen = at',
                '                    break',
            ] if use_travel else ([
                '            min_r = 99999',
                '            for at in near:',
                '                ra = ready_at[at]',
                '                if ra <= now:',
                '                    chosen = at',
                '                    break',
                '                if ra < min_r:',
                '                    min_r = ra',
            ] if (idle_water != 'none' and idle_water_min_gap > 0) else [
                '            for at in near:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
            ])) + ([
                '            if chosen >= 0:',
                '                break',
                f'            if not outer_stopped and now < {max(4, t_warm - 5)}:',
                '                for at' + (', trv' if use_travel else '') + ' in near:',
                '                    if not WARM_TREE[at] and plants[at] == 1 and not soil[at] and not q_list[at]:',
                '                        chosen = at',
                '                        break',
                '                if chosen >= 0:',
                '                    break',
            ] if idle_bush else ([
                '            if chosen >= 0:',
                '                break',
            ] + ([f'            if min_r > now + {idle_water_min_gap}:'] if idle_water_min_gap > 0 else ['            if True:']) + [
                '                stock_w = num_items(WATER)',
                f'                if stock_w >= {t0}:',
                f'                    if stock_w < {t1}:',
                '                        tw = 0.25',
                f'                    elif stock_w < {t2}:',
                '                        tw = 0.50',
                f'                    elif stock_w < {t3}:',
                '                        tw = 0.75',
                '                    else:',
                f'                        tw = {ramp_ceil}',
            ] + ([
                '                    best_wl = tw',
                '                    for at in near_cw:',
                f'                        if plants[at] == 4 and w_lvl[at] < best_wl and growing_until[at] > now + {idle_water_min_rem}:',
                '                            best_wl = w_lvl[at]',
                '                            idle_w = at',
                '                    if idle_w >= 0:',
                '                        break',
            ] if idle_water == 'driest' else [
                '                    for at in near_cw:',
                f'                        if plants[at] == 4 and w_lvl[at] < tw and growing_until[at] > now + {idle_water_min_rem}:',
                '                            idle_w = at',
                '                            break',
                '                    if idle_w >= 0:',
                '                        break',
            ])) if idle_water != 'none' else [
                '            if chosen >= 0:',
                '                break',
            ])))) + [
                '        if chosen < 0:',
            ] + ([
                '            if idle_w >= 0:',
                '                for step in WARM_PATHS[cursor][idle_w]:',
                '                    move(step)',
                '                cursor = idle_w',
                '                w = get_water()',
                '                now2 = get_time()',
                '                rem = rem_base[idle_w] - (now2 - last_t[idle_w]) * (1 + 4 * w_lvl[idle_w])',
                '                if rem < 0.2:',
                '                    rem = 0.2',
                f'                if w < {ramp_ceil}:',
                '                    w = hydrate_ramp(w)',
                '                    if w > 1.0:',
                '                        w = 1.0',
                '                w_lvl[idle_w] = w',
                '                rem_base[idle_w] = rem',
                '                last_t[idle_w] = now2',
                '                gu = now2 + rem / (1 + 4 * w)',
                '                growing_until[idle_w] = gu',
                '                sp = companion[idle_w]',
                '                if sp < 0 or plants[sp] == comp_kind[idle_w]:',
                '                    ready_at[idle_w] = gu',
                '            continue',
            ] if idle_water != 'none' else [
                '            continue',
            ]) + [
                '        at = chosen',
                '        for step in WARM_PATHS[cursor][at]:',
                '            move(step)',
                '        cursor = at',
                '        kind = plants[at]',
                '        q = q_list[at]',
            ] + ([
                '        if kind == 5 and not q:',
                '            if can_harvest():',
                '                harvest()',
                '                plants[at] = 1',
                '                ready_at[at] = 99999',
                '            else:',
                '                ready_at[at] = get_time() + 0.25',
                '            continue',
            ] if idle_bush else []) + [
                '        if kind == 4:',
                '            if can_harvest():',
                '                harvest()',
                '                if not WARM_CORE[at]:',
                '                    outer_live -= 1',
                '                sp = companion[at]',
                '                plants[at] = 1',
                '                companion[at] = -3',
                '                comp_kind[at] = 0',
                '                if sp >= 0:',
                '                    q_list[sp].remove(at)',
                '                    update_tile_ready(sp, sowing_outer, finishing)',
                '                if q:',
                '                    want = comp_kind[q[0]]',
                '                    if want == 3:',
                '                        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:',
                '                            till()',
                '                            soil[at] = True',
                '                            plant(CARROT)',
                '                            plants[at] = 3',
                '                        else:',
                '                            plant(BUSH)',
                '                            plants[at] = 2',
                '                    elif want == 2:',
                '                        plant(BUSH)',
                '                        plants[at] = 2',
                '                    else:',
                '                        plants[at] = 1',
                '                    cur_p = plants[at]',
                '                    for waiting_c in q:',
                '                        if comp_kind[waiting_c] == cur_p:',
                '                            ready_at[waiting_c] = growing_until[waiting_c]',
                '                        else:',
                '                            ready_at[waiting_c] = 99999',
                '                    ready_at[at] = 99999',
                '                elif (WARM_CORE[at] and not finishing) or (WARM_TREE[at] and not WARM_CORE[at] and sowing_outer):',
            ])
            if warm_water_outer:
                lines.extend([
                    '                    w = get_water()',
                    f'                    if w < {ramp_ceil}:',
                    '                        w = hydrate_ramp(w)',
                    '                        if w > 1.0:',
                    '                            w = 1.0',
                ])
            else:
                lines.extend([
                    '                    if WARM_CORE[at]:',
                    '                        w = get_water()',
                    f'                        if w < {ramp_ceil}:',
                    '                            w = hydrate_ramp(w)',
                    '                            if w > 1.0:',
                    '                                w = 1.0',
                    '                    else:',
                    '                        w = 0',
                ])
            lines.extend([
                '                    plant(TREE)',
                f'                    dur = {est_factor} / (1 + 4 * w)',
                '                    gu_est = get_time() + dur',
                '                    sp2, k2 = decode_goal[get_companion()]',
                '                    while not take_q(at, sp2, k2' + (', gu_est' if no_hol_block else '') + '):',
                '                        harvest()',
                '                        plant(TREE)',
                '                        sp2, k2 = decode_goal[get_companion()]',
                '                    plants[at] = 4',
                '                    companion[at] = sp2',
                '                    comp_kind[at] = k2',
                '                    if not WARM_CORE[at]:',
                '                        outer_live += 1',
            ] + ([
                '                    t_p = get_time()',
                '                    w_lvl[at] = w',
                f'                    rem_base[at] = {est_factor}',
                '                    last_t[at] = t_p',
                '                    gu = t_p + dur',
            ] if idle_water != 'none' else [
                '                    gu = get_time() + dur',
            ]) + [
                '                    growing_until[at] = gu',
                '                    if sp2 < 0 or plants[sp2] == k2:',
                '                        ready_at[at] = gu',
                '                    else:',
                '                        ready_at[at] = 99999',
                '                else:',
                '                    ready_at[at] = 99999',
                '            else:',
            ] + ([
                '                if num_items(WEIRD):',
                '                    if num_items(FERT):',
                '                        if use_item(FERT):',
                '                            use_item(WEIRD)',
                '                if can_harvest():',
                '                    ready_at[at] = 0',
                '                    continue',
            ] if fert_mode in ('warm_ramp_safe', 'all_safe') else ([
                f'                if num_items(FERT) >= {fert_min_stock}:',
                '                    if use_item(FERT):',
                '                        if num_items(WEIRD) >= 1:',
                '                            use_item(WEIRD)',
                '                if can_harvest():',
                '                    ready_at[at] = 0',
                '                    continue',
            ] if (use_fert and fert_in_warmup) else [])) + [
                '                if WARM_CORE[at]:',
                '                    w = get_water()',
                '                    if w < {ramp_ceil}:'.format(ramp_ceil=ramp_ceil),
                '                        w = hydrate_ramp(w)',
                '                        if w > 1.0:',
                '                            w = 1.0',
            ] + ([
                '                    w_lvl[at] = w',
                '                    last_t[at] = get_time()',
                f'                    rem_base[at] = {retry_bump} * (1 + 4 * w)',
            ] if idle_water != 'none' else []) + ([
                f'                    gu = get_time() + {retry_bump} / (1 + 4 * w)',
                '                else:',
                f'                    gu = get_time() + {retry_bump}',
            ] if scaled_retry else [
                f'                gu = get_time() + {retry_bump}',
            ]) + [
                '                growing_until[at] = gu',
                '                ready_at[at] = gu',
                '        elif q:',
                '            want = comp_kind[q[0]]',
                '            if kind != want:',
                '                if want == 3:',
                '                    if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:',
                '                        if not soil[at]:',
                '                            till()',
                '                            soil[at] = True',
                '                        elif kind:',
                '                            harvest()',
                '                        plant(CARROT)',
                '                        plants[at] = 3',
                '                    else:',
                '                        if soil[at] and WARM_CORE[at]:',
                '                            till()',
                '                            soil[at] = False',
                '                        elif kind > 1:',
                '                            harvest()',
                '                        if kind != 2:',
                '                            plant(BUSH)',
                '                        plants[at] = 2',
                '                elif want == 1:',
                '                    if soil[at]:',
                '                        till()',
                '                        soil[at] = False',
                '                    elif kind > 1:',
                '                        harvest()',
                '                    plants[at] = 1',
                '                else:',
                '                    if kind == 5:',
                '                        plants[at] = 2',
                '                    else:',
                '                        if soil[at] and WARM_CORE[at]:',
                '                            till()',
                '                            soil[at] = False',
                '                        elif kind > 1:',
                '                            harvest()',
                '                        plant(BUSH)',
                '                        plants[at] = 2',
                '            cur_p = plants[at]',
                '            for waiting_c in q:',
                '                if comp_kind[waiting_c] == cur_p:',
                '                    ready_at[waiting_c] = growing_until[waiting_c]',
                '                else:',
                '                    ready_at[waiting_c] = 99999',
                '            ready_at[at] = 99999',
                '        elif (WARM_CORE[at] and not finishing) or (WARM_TREE[at] and not WARM_CORE[at] and sowing_outer):',
                '            if soil[at]:',
                '                till()',
                '                soil[at] = False',
                '            elif kind > 1:',
                '                harvest()',
                f'            elif num_items(HAY) < {hay_target}:',
                '                if can_harvest():',
                '                    harvest()',
            ])
            if warm_water_outer:
                lines.extend([
                    '            w = get_water()',
                    f'            if w < {ramp_ceil}:',
                    '                w = hydrate_ramp(w)',
                    '                if w > 1.0:',
                    '                    w = 1.0',
                ])
            else:
                lines.extend([
                    '            if WARM_CORE[at]:',
                    '                w = get_water()',
                    f'                if w < {ramp_ceil}:',
                    '                    w = hydrate_ramp(w)',
                    '                    if w > 1.0:',
                    '                        w = 1.0',
                    '            else:',
                    '                w = 0',
                ])
            lines.extend([
                '            plant(TREE)',
                f'            dur = {est_factor} / (1 + 4 * w)',
                '            gu_est = get_time() + dur',
                '            sp2, k2 = decode_goal[get_companion()]',
                '            while not take_q(at, sp2, k2' + (', gu_est' if no_hol_block else '') + '):',
                '                harvest()',
                '                plant(TREE)',
                '                sp2, k2 = decode_goal[get_companion()]',
                '            plants[at] = 4',
                '            companion[at] = sp2',
                '            comp_kind[at] = k2',
                '            if not WARM_CORE[at]:',
                '                outer_live += 1',
            ] + ([
                '            t_p = get_time()',
                '            w_lvl[at] = w',
                f'            rem_base[at] = {est_factor}',
                '            last_t[at] = t_p',
                '            if not fert_done and WARM_CORE[at] and num_items(FERT):',
                '                if use_item(FERT):',
                '                    fert_done = True',
                '                    rem_base[at] = 4.6',
                '                    gu = t_p + 4.6 / (1 + 4 * w)',
                '                else:',
                '                    gu = t_p + dur',
                '            else:',
                '                gu = t_p + dur',
            ] if (early_fert_unlock and idle_water != 'none') else ([
                '            if not fert_done and WARM_CORE[at] and num_items(FERT) >= 1:',
                '                if use_item(FERT):',
                '                    fert_done = True',
                '                    gu = get_time() + 1.0',
                '                else:',
                '                    gu = get_time() + dur',
                '            else:',
                '                gu = get_time() + dur',
            ] if early_fert_unlock else ([
                '            t_p = get_time()',
                '            w_lvl[at] = w',
                f'            rem_base[at] = {est_factor}',
                '            last_t[at] = t_p',
                '            gu = t_p + dur',
            ] if idle_water != 'none' else [
                '            gu = get_time() + dur',
            ]))) + [
                '            growing_until[at] = gu',
                '            if sp2 < 0 or plants[sp2] == k2:',
                '                ready_at[at] = gu',
                '            else:',
                '                ready_at[at] = 99999',
                '        else:',
            ] + ([
                '            if WARM_CORE[at] and soil[at]:',
                '                till()',
                '                soil[at] = False',
                '                plants[at] = 1',
                '            ready_at[at] = 99999',
            ] if (warm_allow_cc and not allow_core_carrot and not idle_bush) else ([
                '            if not WARM_TREE[at] and kind == 1 and not soil[at]:',
                '                plant(BUSH)',
                '                ok_b = False',
                '                for _ in range(5):',
                '                    bsp = decode_bush[get_companion()]',
                '                    if bsp == -1 or (bsp >= 0 and plants[bsp] == 4):',
                '                        ok_b = True',
                '                        break',
                '                    harvest()',
                '                    plant(BUSH)',
                '                if ok_b:',
                '                    plants[at] = 5',
                '                    ready_at[at] = get_time() + 3.8',
                '                else:',
                '                    plants[at] = 2',
                '                    ready_at[at] = 99999',
                '            else:',
                '                ready_at[at] = 99999',
            ] if idle_bush else ([
                '            if finishing and WARM_PWG[at]:',
                '                if soil[at]:',
                '                    till()',
                '                    soil[at] = False',
                '                elif kind > 1:',
                '                    harvest()',
                '                plants[at] = 1',
                '            ready_at[at] = 99999',
            ] if (pwg_set and pwg_warm_full) else [
                '            ready_at[at] = 99999',
            ]))) + [
                '',
                '',
            ])

        lines.append('def resume_sweep(plants, soil, init_cwish, init_swish' + (', companion' if skip_free_unripe else '') + '):')
        for ci in core_indices:
            for ln in core_release(ci):
                lines.append(f'    global {ln.split()[0]}')
            lines.append(f'    global entity_{ci}')
            lines.append(f'    global growing_{ci}')
        for si in supp_indices:
            lines.append(f'    global entity_{si}')
            lines.append(f'    global soil_{si}')
        for sid, (si, sl, _) in enumerate(supp_slots):
            for ln in slot_release(sid):
                lines.append(f'    global {ln.split()[0]}')
            if fast_supp_opt and len(ve[local[si]]) == 1:
                lines.append(f'    global sdir_{sid}')
        for ci in core_indices:
            kmax = 4 if allow_core_carrot else 3
            lines.append(f'    w = init_cwish[{ci}]')
            lines.append(f'    wish_{ci} = w')
            for k in range(1, kmax):
                lines.append(f'    blocked_{ci}_{k} = (w != 0) and (w != {k})')
            lines.append(f'    if plants[{ci}] == 4:')
            if skip_free_unripe:
                lines.append(f'        if companion[{ci}] < 0:')
                lines.append(f'            growing_{ci} = 2')
                lines.append('        else:')
                lines.append(f'            growing_{ci} = 1')
            else:
                lines.append(f'        growing_{ci} = 1')
            lines.append(f'        entity_{ci} = 1')
            lines.append('    else:')
            lines.append(f'        growing_{ci} = 0')
            lines.append(f'        entity_{ci} = plants[{ci}]')
        for si in supp_indices:
            if idle_bush:
                lines.append(f'    p = plants[{si}]')
                lines.append('    if p == 5:')
                lines.append('        p = 2')
                lines.append(f'    entity_{si} = p')
            else:
                lines.append(f'    entity_{si} = plants[{si}]')
            lines.append(f'    soil_{si} = soil[{si}]')
        for sid, (si, sl, _) in enumerate(supp_slots):
            lines.append(f'    w = init_swish[{sid}]')
            lines.append(f'    swish_{sid} = w')
            for k in range(1, 4):
                lines.append(f'    sblk_{sid}_{k} = (w != 0) and (w != {k})')
            if fast_supp_opt and len(ve[local[si]]) == 1:
                lines.append(f'    sdir_{sid} = False')
        lines.extend(['', ''])

        # Warm decode table
        warm_reachable = sorted({
            (local[i][0] + dx, local[i][1] + dy)
            for i in warm_tree_idx
            for dx, dy in product(range(-3, 4), repeat=2)
            if 0 < abs(dx) + abs(dy) <= 3
        })
        lines.append('def build_warm_decode(x, y):')
        wx_names = {xv: f'x_{xv + 10}' for xv in sorted({p[0] for p in warm_reachable})}
        wy_names = {yv: f'y_{yv + 10}' for yv in sorted({p[1] for p in warm_reachable})}
        for axis, names in [('x', wx_names), ('y', wy_names)]:
            for offset, name in names.items():
                lines.append(f'    {name} = ({axis} + ({offset})) % 32')
        for idx_t, (tx, ty) in enumerate(warm_reachable):
            lines.append(f'    p_{idx_t} = ({wx_names[tx]}, {wy_names[ty]})')
        lines.append('    return {')
        for idx_t, cell in enumerate(warm_reachable):
            if cell in local_set:
                at = idx_of[cell]
                in_g = cell in grass_set
                in_c = cell in core_set
            else:
                at = -2 if shift(cell, (0, 0)) in world_grass else -3
                in_g = False
                in_c = False
            for kind, name in enumerate(KINDS, 1):
                if in_g:
                    target = -1 if kind == 1 else -3
                elif at < 0:
                    target = -2 if (at == -2 and kind == 1) else -3
                elif cell in pwg_set and not pwg_warm_full:
                    target = at if kind == 1 else -3
                elif in_c and kind == 3 and not allow_core_carrot and not warm_allow_cc:
                    target = -3
                else:
                    target = at
                lines.append(f'        (Entities.{name}, p_{idx_t}): ({target}, {kind}),')
        lines.extend(['    }', '', ''])

        if idle_bush:
            # Bush companions are (Grass, Carrot, Tree) on B_3 of odd supports
            odd_supps = [i for i in supp_indices if i not in warm_tree_set]
            bush_reach = sorted({
                (local[i][0] + dx, local[i][1] + dy)
                for i in odd_supps
                for dx, dy in product(range(-3, 4), repeat=2)
                if 0 < abs(dx) + abs(dy) <= 3
            })
            lines.append('def build_bush_decode(x, y):')
            bx_n = {xv: f'x_{xv + 10}' for xv in sorted({p[0] for p in bush_reach})}
            by_n = {yv: f'y_{yv + 10}' for yv in sorted({p[1] for p in bush_reach})}
            for axis, names in [('x', bx_n), ('y', by_n)]:
                for offset, name in names.items():
                    lines.append(f'    {name} = ({axis} + ({offset})) % 32')
            for idx_b, (bx, by) in enumerate(bush_reach):
                lines.append(f'    p_{idx_b} = ({bx_n[bx]}, {by_n[by]})')
            lines.append('    return {')
            for idx_b, cell in enumerate(bush_reach):
                in_g = cell in grass_set or (cell not in local_set and shift(cell, (0, 0)) in world_grass)
                tree_t = idx_of[cell] if (cell in local_set and idx_of[cell] in warm_tree_set) else -3
                lines.append(f'        (Entities.Grass, p_{idx_b}): {-1 if in_g else -3},')
                lines.append(f'        (Entities.Tree, p_{idx_b}): {tree_t},')
                lines.append(f'        (Entities.Carrot, p_{idx_b}): -3,')
            lines.extend(['    }', '', ''])

        grid = [[directions(a, b) for b in local] for a in local]
        paths = {path: f'path_{i}' for i, path in enumerate(sorted({path for row in grid for path in row}))}
        for path, name in paths.items():
            lines.append(f'{name} = {path_literal(path)}')
        lines.append('WARM_PATHS = (')
        for row in grid:
            lines.append('    (' + ', '.join(paths[path] for path in row) + '),')
        lines.append(')')
        lines.append('WARM_NEAR = (')
        n_ord = len(order)
        for a_idx, a in enumerate(local):
            p_a = pos_ord.get(a_idx, 0)
            if order_fwd_near:
                near = sorted((distance(a, local[i]), (pos_ord[i] - p_a) % n_ord, i) for i in order)
                if use_travel:
                    lines.append('    ' + repr(tuple((i, round(d * 0.032922, 6)) for d, _, i in near)) + ',')
                else:
                    lines.append('    ' + repr(tuple(i for _, _, i in near)) + ',')
            else:
                near = sorted((distance(a, local[i]), i) for i in order)
                if use_travel:
                    lines.append('    ' + repr(tuple((i, round(d * 0.032922, 6)) for d, i in near)) + ',')
                else:
                    lines.append('    ' + repr(tuple(i for _, i in near)) + ',')
        lines.append(')')
        if warm_prio == 'tree_supp':
            lines.append('WARM_NEAR_TREE = (')
            for a_idx, a in enumerate(local):
                near_t = sorted((distance(a, local[i]), i) for i in order if i in warm_tree_set)
                lines.append('    ' + repr(tuple(i for _, i in near_t)) + ',')
            lines.append(')')
            lines.append('WARM_NEAR_SUPP = (')
            for a_idx, a in enumerate(local):
                near_s = sorted((distance(a, local[i]), i) for i in order if i not in warm_tree_set)
                lines.append('    ' + repr(tuple(i for _, i in near_s)) + ',')
            lines.append(')')
        if warm_prio in ('core_outer_supp', 'core_supp_outer') or idle_water != 'none':
            lines.append('WARM_NEAR_CORE = (')
            for a_idx, a in enumerate(local):
                near_c = sorted((distance(a, local[i]), i) for i in order if i in core_idx_set)
                lines.append('    ' + repr(tuple(i for _, i in near_c)) + ',')
            lines.append(')')
        if warm_prio in ('core_outer_supp', 'core_supp_outer'):
            lines.append('WARM_NEAR_OUTER = (')
            for a_idx, a in enumerate(local):
                near_o = sorted((distance(a, local[i]), i) for i in order if i in warm_tree_set and i not in core_idx_set)
                lines.append('    ' + repr(tuple(i for _, i in near_o)) + ',')
            lines.append(')')
            lines.append('WARM_NEAR_SUPP = (')
            for a_idx, a in enumerate(local):
                near_s = sorted((distance(a, local[i]), i) for i in order if i not in warm_tree_set)
                lines.append('    ' + repr(tuple(i for _, i in near_s)) + ',')
            lines.append(')')
        lines.append(f'WARM_CORE = {tuple(i in core_idx_set for i in range(32))!r}')
        lines.append(f'WARM_TREE = {tuple(i in warm_tree_set for i in range(32))!r}')
        if pwg_set and pwg_warm_full:
            pwg_idx_set = set(pwg_indices)
            lines.append(f'WARM_PWG = {tuple(i in pwg_idx_set for i in range(32))!r}')
            lines.append(f'PWG_LIST = {tuple(pwg_indices)!r}')
        lines.append(f'CORE_LIST = {tuple(core_indices)!r}')
        lines.append(f'OUTER_TREE_LIST = {outer_tree_idx!r}')
        lines.append(f'OUTER_SUPP_LIST = {tuple(supp_indices)!r}')
        lines.append(f'CORE_POS = {core_pos_arr!r}')
        lines.append(f'SUPP_SLOTS_OF = {tuple(supp_slots_of)!r}')
        lines.append(f'START_APPROACH = {path_literal(start_approach)}')
        if wave0_mode != 'none':
            if wave0_mode == 'cores_first':
                w0_seq = list(core_indices)
                rem_out = list(outer_tree_idx)
                cur_c = local[w0_seq[-1]]
                while rem_out:
                    nxt = min(rem_out, key=lambda oi: (distance(cur_c, local[oi]), oi))
                    w0_seq.append(nxt)
                    rem_out.remove(nxt)
                    cur_c = local[nxt]
            else:
                wt_cells = [local[i] for i in warm_tree_idx]
                cyc_wt = tsp_cycle(wt_cells)
                lp_wt = [wt_cells[i] for i in cyc_wt]
                st_p = lp_wt.index(local[start_site])
                lp_wt = lp_wt[st_p:] + lp_wt[:st_p]
                w0_seq = [idx_of[c] for c in lp_wt]
            lines.append(f'WAVE0_ORDER = {tuple(w0_seq)!r}')
        lines.extend(['', ''])

    # Origins / Children / Approach
    lines.append(f'ORIGINS = {tuple(origins)!r}')
    if fast_spawn:
        lines.append('APPROACH = (')
        for o in origins:
            lines.append('    ' + path_literal(directions((0, 0), o)) + ',')
        lines.extend([')', '', ''])
    else:
        lines.append(f'CHILDREN = {tuple(map(tuple, children))!r}')
        lines.append('APPROACH = (')
        for path in approach:
            lines.append('    ' + path_literal(path) + ',')
        lines.extend([')', '', ''])

    # Globals
    for p in range(n_dec):
        lines.append(f'decode_{p} = None')
        if pwg_set:
            lines.append(f'decode_r_{p} = None')
    lines.append('carrot_hay_reserve = 0')
    lines.append('carrot_wood_reserve = 0')
    if hay_per_lap:
        lines.append('hay_low = True')
    for ci in core_indices:
        lines.append(f'entity_{ci} = 1')
        for ln in core_release(ci):
            lines.append(ln)
        lines.append(f'growing_{ci} = 0')
    for si in supp_indices:
        lines.append(f'entity_{si} = 1')
        lines.append(f'soil_{si} = False')
    for sid, (si, sl, _) in enumerate(supp_slots):
        for ln in slot_release(sid):
            lines.append(ln)
        if fast_supp_opt and len(ve[local[si]]) == 1:
            lines.append(f'sdir_{sid} = False')

    lines.extend(['', '', 'if __name__ == "__main__":', '    lb_wood()', ''])
    return '\n'.join(lines)


def _to_tuples(val):
    if isinstance(val, list):
        return tuple(_to_tuples(x) for x in val)
    return val


def generate(params, template=None):
    kw = {}
    for k, v in params.items():
        if k == "finish":
            continue
        kw[k] = _to_tuples(v)
    code = build_wood_script(**kw)
    finish = params.get("finish", "本地验收中。")
    old_hdr = "# 完整轮时间：实验原型。"
    new_hdr = f"# 完整轮时间：{finish}"
    if old_hdr not in code:
        raise ValueError("missing expected prototype header line")
    return code.replace(old_hdr, new_hdr, 1)
