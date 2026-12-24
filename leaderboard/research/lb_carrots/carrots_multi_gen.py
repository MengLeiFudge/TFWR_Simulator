"""Modular v2 generator for lb_carrots (Carrots Multi-Drone).
Supports:
- Direction A: Binary-tree fast_spawn (with folded start_approach), defer_decodes,
  wave0_mode ('none'|'cores_first'), no_hol_block, prio_q, dyn_handoff, idle_water,
  order_fwd_near, defer_outer_untill, t_open, est_factor, retry_bump, scaled_retry.
- Direction B: Modern water tiers, non_wasting_bulk, no_t3_trap, inline_fast_water,
  water_skip_n, steady_ceil/ramp_ceil/rescue_ceil, ramp_laps/fast_laps,
  early_fert_unlock + cured safe fertilizing (warm/ramp/fast dry-only).
- Direction C: Configurable cores/grass/core_route/edge_plan, optional multi_slot +
  dedup_decode, no_bool_op nested ifs, const tuple tables.
"""
from builtins import abs, enumerate, int, len, list, range, set, sorted, str, tuple
import itertools
from itertools import product

SIZE = 32
LATTICE = ((16, 0), (6, 2))
DEFAULT_CORES = (16, 0, 17, 1, 10, 31, 11, 15, 9, 18, 22, 2, 23, 12)
DEFAULT_GRASS = (29, 4, 5, 20)
DEFAULT_CORE_SEQ = (17, 16, 10, 9, 31, 15, 0, 22, 23, 1, 2, 18, 12, 11)
DEFAULT_ORDER = (17, 16, 10, 26, 25, 9, 8, 31, 30, 14, 21, 15, 0, 22, 6, 7, 23, 1, 24, 2, 3, 19, 18, 13, 12, 28, 27, 11)
KINDS = ('Grass', 'Bush', 'Tree')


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


def cell_id(cell):
    x, y = cell
    return 16 * (y % 2) + (x - 6 * (y // 2)) % 16


def partition():
    origins = {(0, 0)}
    pending = [(0, 0)]
    for origin in pending:
        for basis in LATTICE:
            next_origin = shift(origin, basis)
            if next_origin not in origins:
                origins.add(next_origin)
                pending.append(next_origin)
    if len(origins) != 32:
        raise ValueError('Lattice must yield 32 origins')
    axis = range(-SIZE // 2, SIZE // 2)
    nearest = sorted(
        ((x, y) for x in axis for y in axis),
        key=lambda cell: ((4 * cell[0] - 1) ** 2 + (4 * cell[1] - 3) ** 2, cell[1], cell[0]),
    )
    covered = set()
    reps = {}
    for cell in nearest:
        if shift(cell, (0, 0)) in covered:
            continue
        tiles = {shift(origin, cell) for origin in origins}
        if len(tiles) != 32 or covered & tiles:
            raise ValueError('Partition overlap')
        reps[cell_id(cell)] = cell
        covered.update(tiles)
    if sorted(reps) != list(range(32)) or len(covered) != SIZE ** 2:
        raise ValueError('Partition must cover 1024 tiles')
    return sorted(origins, key=lambda cell: (distance((0, 0), cell), cell)), [reps[i] for i in range(32)]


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


def build_edge_plan(local, core_indices, grass_indices, custom_order=None,
                    multi_slot=False, max_visits_per_edge=3, max_slots_per_supp=2,
                    min_slot_gap=2, spread_det2=True):
    """Build per-edge support schedule and slot mapping."""
    K = len(core_indices)
    loop = [local[i] for i in core_indices]
    core_set = set(core_indices)
    grass_set = set(grass_indices)
    supp_indices = sorted(set(range(32)) - core_set - grass_set)
    idx_of = {local[i]: i for i in range(32)}

    if not multi_slot and custom_order is not None:
        # Use exact custom_order segments (preserves exact baseline ORDER when default)
        segs = []
        seg = [custom_order[0]]
        for i in (*custom_order[1:], custom_order[0]):
            seg.append(i)
            if i in core_set:
                segs.append(seg)
                seg = [i]
        ve = {}
        ordered_edge_visits = []
        for e, s_seg in enumerate(segs):
            supps_e = s_seg[1:-1]
            ordered_edge_visits.append([(si, 0) for si in supps_e])
            for si in supps_e:
                ve[si] = (e,)
        return loop, ve, ordered_edge_visits

    ve = {}
    edge_load = [0] * K
    if multi_slot:
        for si in supp_indices:
            sc = local[si]
            dets = [distance(loop[e], sc) + distance(sc, loop[(e + 1) % K]) - distance(loop[e], loop[(e + 1) % K])
                    for e in range(K)]
            md = min(dets)
            cand_e = [e for e in range(K) if dets[e] == md]
            if len(cand_e) >= 2 and max_slots_per_supp >= 2:
                best_sub = (cand_e[0],)
                best_key = (1, 0, -edge_load[cand_e[0]])
                for r in range(2, min(max_slots_per_supp, len(cand_e)) + 1):
                    for comb in itertools.combinations(cand_e, r):
                        mg = min((comb[(j + 1) % r] - comb[j]) % K for j in range(r))
                        if mg >= min_slot_gap:
                            key = (r, mg, -sum(edge_load[e] for e in comb))
                            if key > best_key:
                                best_key = key
                                best_sub = comb
                ve[si] = tuple(sorted(best_sub))
            else:
                if spread_det2:
                    be = min(cand_e, key=lambda e: (edge_load[e], e))
                else:
                    be = cand_e[0]
                ve[si] = (be,)
            for e in ve[si]:
                edge_load[e] += 1
    else:
        # Single-slot greedy min-detour insertion (clustering adjacent supports on same edge!)
        route = [[loop[e], loop[(e + 1) % K]] for e in range(K)]
        todo = set(supp_indices)
        edge_of = {}
        while todo:
            choice = sorted(
                (distance(a, local[si]) + distance(local[si], b) - distance(a, b),
                 len(seg), e, pos, si)
                for si in todo for e, seg in enumerate(route)
                for pos, (a, b) in enumerate(zip(seg, seg[1:]), 1)
            )[0]
            _, _, e, pos, si = choice
            route[e].insert(pos, local[si])
            edge_of[si] = e
            todo.remove(si)
        ordered_edge_visits = []
        for e in range(K):
            ordered_edge_visits.append([(idx_of[c], 0) for c in route[e][1:-1]])
        for si in supp_indices:
            ve[si] = (edge_of[si],)
        return loop, ve, ordered_edge_visits

    edge_raw = [[] for _ in range(K)]
    for si, edges in ve.items():
        for sl, e in enumerate(edges):
            edge_raw[e].append((si, sl))

    for e in range(K):
        while len(edge_raw[e]) > max_visits_per_edge:
            droppable = [it for it in edge_raw[e] if len(ve[it[0]]) >= 2]
            if not droppable:
                break
            drop_si, drop_sl = min(droppable, key=lambda it: sum(1 for c in loop if 0 < distance(c, local[it[0]]) <= 3))
            edge_raw[e].remove((drop_si, drop_sl))
            new_edges = tuple(ed for ed in ve[drop_si] if ed != e)
            ve[drop_si] = new_edges
            for ee in range(K):
                for idx_r, (ss, ssl) in enumerate(edge_raw[ee]):
                    if ss == drop_si:
                        edge_raw[ee][idx_r] = (ss, new_edges.index(ee))

    ordered_edge_visits = []
    for e in range(K):
        a, b = loop[e], loop[(e + 1) % K]
        seg = [(a, None), (b, None)]
        todo = list(edge_raw[e])
        while todo:
            best = None
            for item in todo:
                si, sl = item
                sc = local[si]
                for pos in range(1, len(seg)):
                    det = distance(seg[pos - 1][0], sc) + distance(sc, seg[pos][0]) - distance(seg[pos - 1][0], seg[pos][0])
                    cand = (det, pos, item)
                    if best is None or cand < best:
                        best = cand
            _, pos, item = best
            seg.insert(pos, (local[item[0]], item))
            todo.remove(item)
        ordered_edge_visits.append([item for _, item in seg[1:-1]])

    return loop, ve, ordered_edge_visits


def build_carrots_script(
    # Geometry
    cores=DEFAULT_CORE_SEQ,
    grass=DEFAULT_GRASS,
    use_default_order=True,
    multi_slot=False,
    max_slots_per_supp=2,
    min_slot_gap=2,
    dedup_decode=True,
    # Direction A: Spawn & Warmup
    fast_spawn=False,
    fold_start_approach=False,
    defer_decodes=False,
    wave0_mode='none',       # 'none' | 'cores_first' | 'all_warm'
    t_open=36,
    warm_outer=True,
    open_n=28,
    est_factor=6.0,
    retry_bump=0.20,
    scaled_retry=False,
    order_fwd_near=False,
    defer_outer_untill=False,
    no_hol_block=False,
    hol_slack=0.0,
    prio_q=False,
    dyn_handoff=False,
    multi_p0_handoff=False,
    idle_water='none',       # 'none' | 'driest' | 'first'
    idle_water_min_rem=0.4,
    idle_water_min_gap=0.45,
    # Direction B: Water & Fertilizer
    water_tiers=(9, 12, 24, 48),
    bulk_stock=84,
    non_wasting_bulk=False,
    no_t3_trap=False,
    ramp_ceil=0.90,
    rescue_ceil=0.90,
    steady_ceil=0.75,
    inline_fast_water=False,
    safe_inline_water=True,
    water_min_fast=4,
    water_skip_n=1,
    ramp_laps=12,
    fast_laps=38,
    early_fert_unlock=False,
    fert_mode='none',        # 'none' | 'ramp_safe' | 'warm_ramp_safe' | 'all_safe' | 'uncured_ramp' | 'uncured_warm_ramp' | 'uncured_all'
    fert_min_safe=2,
    fert_fast_dry_ceil=0.0,
    fert_ramp_dry_ceil=1.01,
    fert_on_plant_ceil=0.0,
    # Direction C: VM & Micro
    no_bool_op=False,
    skip_free_unripe=False,
    defer_unripe='none',     # 'none' | 'ramp' | 'ramp_fast' | 'all'
    defer_water_ceil=0.90,
    finish='实验原型。',
):
    if fert_mode in ('ramp_safe', 'warm_ramp_safe', 'all_safe'):
        early_fert_unlock = True
    use_defer = defer_unripe != 'none'
    if use_defer:
        skip_free_unripe = False

    origins, local = partition()
    local_set = set(local)
    idx_of = {local[i]: i for i in range(32)}

    core_indices = tuple(cores)
    core_set = set(core_indices)
    grass_indices = tuple(grass)
    grass_set = set(grass_indices)
    if core_set & grass_set:
        raise ValueError('cores and grass overlap')
    supp_indices = tuple(sorted(set(range(32)) - core_set - grass_set))
    supp_set = set(supp_indices)
    K = len(core_indices)
    core_pos_of_idx = {ci: p for p, ci in enumerate(core_indices)}

    custom_order = DEFAULT_ORDER if (use_default_order and core_indices == DEFAULT_CORE_SEQ and grass_indices == DEFAULT_GRASS and not multi_slot) else None
    loop, ve, ordered_edge_visits = build_edge_plan(
        local, core_indices, grass_indices, custom_order=custom_order,
        multi_slot=multi_slot, max_slots_per_supp=max_slots_per_supp, min_slot_gap=min_slot_gap,
    )

    # Build ORDER of all non-grass tiles in cyclic order
    if custom_order is not None:
        order = tuple(custom_order)
    else:
        ord_list = []
        seen = set()
        for p in range(K):
            ci = core_indices[p]
            if ci not in seen:
                ord_list.append(ci)
                seen.add(ci)
            for si, _ in ordered_edge_visits[p]:
                if si not in seen:
                    ord_list.append(si)
                    seen.add(si)
        order = tuple(ord_list)
    pos_ord = {li: idx for idx, li in enumerate(order)}
    start_site = core_indices[0]
    start_approach = directions((0, 0), local[start_site])

    # Build support slots
    supp_slots = []
    supp_slot_id = {}
    for si in supp_indices:
        for sl, e in enumerate(ve[si]):
            sid = len(supp_slots)
            supp_slots.append((si, sl, e))
            supp_slot_id[(si, sl)] = sid
    n_sslots = len(supp_slots)

    core_to_supp_slot = {}
    for p in range(K):
        for si in supp_indices:
            edges = ve[si]
            best_sl = min(range(len(edges)), key=lambda sl: (p - 1 - edges[sl]) % K)
            core_to_supp_slot[(p, si)] = best_sl

    # Warmup outer tiles
    if warm_outer and open_n > K:
        outer_cands = sorted(
            supp_indices,
            key=lambda i: ((4 * local[i][0] - 1) ** 2 + (4 * local[i][1] - 3) ** 2, i),
        )
        warm_outer_idx = tuple(outer_cands[:max(0, open_n - K)])
    else:
        warm_outer_idx = ()
    warm_outer_set = set(warm_outer_idx)
    warm_grow_set = core_set | warm_outer_set

    # Precompute decode groups (multi-slot dedup)
    core_reaches = []
    for p in range(K):
        cx, cy = loop[p]
        core_reaches.append(sorted({
            (cx + dx, cy + dy)
            for dx, dy in product(range(-3, 4), repeat=2)
            if 0 < abs(dx) + abs(dy) <= 3
        }))

    if multi_slot and dedup_decode:
        groups = []
        core_dec_id = [0] * K
        for p in range(K):
            p_map = {}
            for cell in core_reaches[p]:
                if cell in local_set:
                    ii = idx_of[cell]
                    if ii in supp_set:
                        p_map[ii] = supp_slot_id[(ii, core_to_supp_slot[(p, ii)])]
            placed = False
            for g_idx, (g_cores, g_map) in enumerate(groups):
                if all(g_map[ii] == sid for ii, sid in p_map.items() if ii in g_map):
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

    # Build renew code table if defer_unripe enabled
    renew_funcs = ['reject', 'reuse_grass']  # 0=reject, 1=reuse_grass
    core_claim_code = {}
    supp_claim_code = {}
    if use_defer:
        for ci in core_indices:
            for kind in KINDS:
                code = len(renew_funcs)
                core_claim_code[(ci, kind)] = code
                renew_funcs.append(f'claim_c_{ci}_{kind.lower()}')
        for sid, (si, sl, _) in enumerate(supp_slots):
            for kind in KINDS:
                code = len(renew_funcs)
                supp_claim_code[(sid, kind)] = code
                renew_funcs.append(f'claim_s_{sid}_{kind.lower()}')

    children, approach = spawn_tree(origins)

    # Emit header & constants
    lines = [
        'from __builtins__ import *',
        f'# 完整轮时间：{finish}',
        '',
        '',
        'GRASS = Entities.Grass',
        'BUSH = Entities.Bush',
        'TREE = Entities.Tree',
        'CARROT = Entities.Carrot',
        'WATER = Items.Water',
        'FERT = Items.Fertilizer',
        'WEIRD = Items.Weird_Substance',
        'CARROT_ITEM = Items.Carrot',
        '',
        '',
        'def lb_carrots():',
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
            '    for child in CHILDREN[owner]:',
            '        spawn_drone(launch, child)',
            '    x, y = ORIGINS[owner]',
            '    produce(x, y' + (', owner' if early_fert_unlock else '') + ')',
        ])

    lines.extend([
        '',
        '',
        'def produce(x, y' + (', owner' if early_fert_unlock else '') + '):',
    ])
    defer_in_warm = defer_decodes and t_open > 0 and wave0_mode != 'none'
    if not defer_in_warm:
        lines.append('    build_decodes(x, y)')
    if t_open > 0:
        w_args = ['build_warm_decode(x, y)']
        if defer_in_warm:
            w_args.extend(['x', 'y'])
        if early_fert_unlock:
            w_args.append('owner')
        lines.append(f'    warmup({", ".join(w_args)})')
    else:
        if not (fast_spawn and fold_start_approach):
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

    # Hydrate functions
    t0, t1, t2, t3 = water_tiers
    if non_wasting_bulk:
        b4, b3, b2 = 0.15, 0.40, 0.65
    else:
        b4, b3, b2 = 0.25, 0.50, 0.75

    lines.extend([
        'def hydrate_ramp(water):',
        '    stock = num_items(WATER)',
        f'    if stock < {t1}:',
        f'        if stock >= {t0}:',
        '            if water < 0.25:',
        '                use_item(WATER, 1)',
        '                return water + 0.25',
        f'    elif stock < {t2}:',
        '        if water < 0.50:',
        '            use_item(WATER, 1)',
        '            return water + 0.25',
        f'    elif stock < {t3}:',
        '        if water < 0.75:',
        '            use_item(WATER, 1)',
        '            return water + 0.25',
    ] + ([
        f'    elif stock < {bulk_stock}:',
        '        use_item(WATER, 1)',
        '        return water + 0.25',
    ] if t3 < bulk_stock else []) + [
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
        f'    elif stock >= {t0}:',
        '        if water < 0.25:',
        '            use_item(WATER, 1)',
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

    # Helper to emit watering snippet
    def emit_water_check(out, ind, mode, w_ceil, do_water=True):
        if not do_water:
            return
        use_inl = inline_fast_water and mode != 'ramp'
        if use_inl:
            wcond = f'num_items(WATER) >= {water_min_fast}' if water_min_fast > 1 else 'num_items(WATER)'
            if safe_inline_water:
                out.append(f'{ind}if get_water() < {w_ceil}:')
                out.append(f'{ind}    if {wcond}:')
                out.append(f'{ind}        use_item(WATER, 1)')
            else:
                out.append(f'{ind}if get_water() < {w_ceil}:')
                out.append(f'{ind}    use_item(WATER, 1)')
        else:
            hyd = 'hydrate_ramp' if mode == 'ramp' else 'hydrate_steady'
            out.append(f'{ind}w = get_water()')
            out.append(f'{ind}if w < {w_ceil}:')
            out.append(f'{ind}    {hyd}(w)')

    def emit_unripe_rescue(out, ind, mode):
        use_inl = inline_fast_water and mode != 'ramp'
        hyd = 'hydrate_ramp' if mode == 'ramp' else 'hydrate_steady'
        wcond = f'num_items(WATER) >= {water_min_fast}' if water_min_fast > 1 else 'num_items(WATER)'
        fcond = f'num_items(FERT) >= {fert_min_safe}' if fert_min_safe > 1 else 'num_items(FERT)'
        is_uncured = fert_mode.startswith('uncured_')

        if is_uncured and (
            (mode == 'ramp' and fert_mode in ('uncured_ramp', 'uncured_warm_ramp', 'uncured_all'))
            or (mode in ('fast', 'end') and (fert_mode == 'uncured_all' or fert_fast_dry_ceil > 0))
        ):
            fceil = fert_ramp_dry_ceil if mode == 'ramp' else (fert_fast_dry_ceil if fert_fast_dry_ceil > 0 else 1.01)
            out.append(f'{ind}w = get_water()')
            if fceil < 1.0:
                out.append(f'{ind}if w < {fceil}:')
                out.append(f'{ind}    if {fcond}:')
                out.append(f'{ind}        use_item(FERT)')
            else:
                out.append(f'{ind}if {fcond}:')
                out.append(f'{ind}    use_item(FERT)')
            out.append(f'{ind}if not can_harvest():')
            out.append(f'{ind}    if w < {rescue_ceil}:')
            if use_inl:
                if safe_inline_water:
                    out.append(f'{ind}        if {wcond}:')
                    out.append(f'{ind}            use_item(WATER, 1)')
                else:
                    out.append(f'{ind}        use_item(WATER, 1)')
            else:
                out.append(f'{ind}        {hyd}(w)')
            out.append(f'{ind}    while not can_harvest():')
            out.append(f'{ind}        continue')
        elif fert_fast_dry_ceil > 0 and mode in ('fast', 'end') and not is_uncured:
            out.append(f'{ind}w = get_water()')
            out.append(f'{ind}if w < {fert_fast_dry_ceil}:')
            out.append(f'{ind}    if num_items(WEIRD):')
            out.append(f'{ind}        if {fcond}:')
            out.append(f'{ind}            if use_item(FERT):')
            out.append(f'{ind}                use_item(WEIRD)')
            out.append(f'{ind}if not can_harvest():')
            out.append(f'{ind}    if w < {rescue_ceil}:')
            if use_inl:
                if safe_inline_water:
                    out.append(f'{ind}        if {wcond}:')
                    out.append(f'{ind}            use_item(WATER, 1)')
                else:
                    out.append(f'{ind}        use_item(WATER, 1)')
            else:
                out.append(f'{ind}        {hyd}(w)')
            out.append(f'{ind}    while not can_harvest():')
            out.append(f'{ind}        continue')
        elif (fert_mode == 'all_safe' and mode in ('fast', 'end')) or (fert_mode in ('ramp_safe', 'warm_ramp_safe', 'all_safe') and mode == 'ramp'):
            out.append(f'{ind}if num_items(WEIRD):')
            out.append(f'{ind}    if {fcond}:')
            out.append(f'{ind}        if use_item(FERT):')
            out.append(f'{ind}            use_item(WEIRD)')
            out.append(f'{ind}if not can_harvest():')
            if use_inl:
                out.append(f'{ind}    if get_water() < {rescue_ceil}:')
                if safe_inline_water:
                    out.append(f'{ind}        if {wcond}:')
                    out.append(f'{ind}            use_item(WATER, 1)')
                else:
                    out.append(f'{ind}        use_item(WATER, 1)')
            else:
                out.append(f'{ind}    w = get_water()')
                out.append(f'{ind}    if w < {rescue_ceil}:')
                out.append(f'{ind}        {hyd}(w)')
            out.append(f'{ind}    while not can_harvest():')
            out.append(f'{ind}        continue')
        else:
            if use_inl:
                out.append(f'{ind}if get_water() < {rescue_ceil}:')
                if safe_inline_water:
                    out.append(f'{ind}    if {wcond}:')
                    out.append(f'{ind}        use_item(WATER, 1)')
                else:
                    out.append(f'{ind}    use_item(WATER, 1)')
            else:
                out.append(f'{ind}w = get_water()')
                out.append(f'{ind}if w < {rescue_ceil}:')
                out.append(f'{ind}    {hyd}(w)')
            out.append(f'{ind}while not can_harvest():')
            out.append(f'{ind}    continue')

    # Emit core body for ramp / fast / end
    def emit_core_body(p, ind, mode, do_water=True):
        ci = core_indices[p]
        dec_name = f'decode_{core_dec_id[p]}'
        w_ceil = ramp_ceil if mode == 'ramp' else steady_ceil
        out = []
        if mode == 'end':
            out.append(f'{ind}if num_items(CARROT_ITEM) >= 2000000000:')
            out.append(f'{ind}    clear()')
            out.append(f'{ind}    return True')

        if mode == 'ramp':
            defer_here = defer_unripe in ('ramp', 'ramp_fast', 'all')
            out.append(f'{ind}e = entity_{ci}')
            out.append(f'{ind}if growing_{ci}:')
            out.append(f'{ind}    if not can_harvest():')
            if defer_here:
                out.append(f'{ind}        if not wish_{ci}:')
                out.append(f'{ind}            if RENEW_TBL[growing_{ci}]():')
                emit_water_check(out, ind + '                ', 'ramp', defer_water_ceil, do_water=True)
                out.append(f'{ind}                return')
            emit_unripe_rescue(out, ind + '        ', 'ramp')
            out.append(f'{ind}    harvest()')
            out.append(f'{ind}    e = None')
            out.append(f'{ind}elif not soil_{ci}:')
            out.append(f'{ind}    till()')
            out.append(f'{ind}    soil_{ci} = True')
            out.append(f'{ind}    e = None')
            out.append(f'{ind}c = wish_{ci}')
            out.append(f'{ind}if c:')
            out.append(f'{ind}    wish_{ci} = None')
            out.append(f'{ind}    if e != c:')
            if no_bool_op:
                out.append(f'{ind}        if e:')
                out.append(f'{ind}            if e != GRASS:')
                out.append(f'{ind}                harvest()')
            else:
                out.append(f'{ind}        if e and e != GRASS:')
                out.append(f'{ind}            harvest()')
            out.append(f'{ind}        plant(c)')
            out.append(f'{ind}    entity_{ci} = c')
            out.append(f'{ind}    growing_{ci} = 0')
            out.append(f'{ind}    return')
            if no_bool_op:
                out.append(f'{ind}if e:')
                out.append(f'{ind}    if e != GRASS:')
                out.append(f'{ind}        harvest()')
            else:
                out.append(f'{ind}if e and e != GRASS:')
                out.append(f'{ind}    harvest()')
            emit_water_check(out, ind, 'ramp', w_ceil, do_water=True)
            out.append(f'{ind}plant(CARROT)')
            if skip_free_unripe or use_defer:
                out.append(f'{ind}r = {dec_name}[get_companion()]()')
                out.append(f'{ind}while not r:')
                out.append(f'{ind}    harvest()')
                out.append(f'{ind}    plant(CARROT)')
                out.append(f'{ind}    r = {dec_name}[get_companion()]()')
                out.append(f'{ind}growing_{ci} = r')
            else:
                out.append(f'{ind}while not {dec_name}[get_companion()]():')
                out.append(f'{ind}    harvest()')
                out.append(f'{ind}    plant(CARROT)')
                out.append(f'{ind}growing_{ci} = 1')
            out.append(f'{ind}entity_{ci} = None')
            return out

        # Fast or End mode (all cores are already tilled!)
        defer_here = (mode == 'fast' and defer_unripe in ('ramp_fast', 'all')) or (mode == 'end' and defer_unripe == 'all')
        out.append(f'{ind}if growing_{ci}:')
        if defer_here:
            if mode == 'fast':
                out.append(f'{ind}    do_h = True')
            out.append(f'{ind}    if not can_harvest():')
            out.append(f'{ind}        if not wish_{ci}:')
            out.append(f'{ind}            if RENEW_TBL[growing_{ci}]():')
            emit_water_check(out, ind + '                ', mode, defer_water_ceil, do_water=True)
            if mode == 'fast':
                out.append(f'{ind}                do_h = False')
            else:
                out.append(f'{ind}                return False')
            if mode == 'fast':
                out.append(f'{ind}        if do_h:')
                emit_unripe_rescue(out, ind + '            ', mode)
            else:
                emit_unripe_rescue(out, ind + '        ', mode)
            hind = (ind + '        ') if mode == 'fast' else (ind + '    ')
            if mode == 'fast':
                out.append(f'{ind}    if do_h:')
        elif skip_free_unripe:
            if mode == 'fast':
                out.append(f'{ind}    do_h = True')
            out.append(f'{ind}    if not can_harvest():')
            out.append(f'{ind}        if growing_{ci} == 2:')
            out.append(f'{ind}            if not wish_{ci}:')
            emit_water_check(out, ind + '                ', mode, rescue_ceil, do_water=True)
            if mode == 'fast':
                out.append(f'{ind}                do_h = False')
            else:
                out.append(f'{ind}                return False')
            out.append(f'{ind}            else:')
            emit_unripe_rescue(out, ind + '                ', mode)
            out.append(f'{ind}        else:')
            emit_unripe_rescue(out, ind + '            ', mode)
            hind = (ind + '        ') if mode == 'fast' else (ind + '    ')
            if mode == 'fast':
                out.append(f'{ind}    if do_h:')
        else:
            hind = ind + '    '
            out.append(f'{ind}    if not can_harvest():')
            emit_unripe_rescue(out, ind + '        ', mode)

        out.append(f'{hind}harvest()')
        out.append(f'{hind}c = wish_{ci}')
        out.append(f'{hind}if c:')
        out.append(f'{hind}    wish_{ci} = None')
        out.append(f'{hind}    plant(c)')
        out.append(f'{hind}    entity_{ci} = c')
        out.append(f'{hind}    growing_{ci} = 0')
        if mode == 'end':
            out.append(f'{hind}    return False')
        out.append(f'{hind}else:')
        emit_water_check(out, hind + '    ', mode, w_ceil, do_water=do_water)
        out.append(f'{hind}    plant(CARROT)')
        if skip_free_unripe or use_defer:
            out.append(f'{hind}    r = {dec_name}[get_companion()]()')
            out.append(f'{hind}    while not r:')
            out.append(f'{hind}        harvest()')
            out.append(f'{hind}        plant(CARROT)')
            out.append(f'{hind}        r = {dec_name}[get_companion()]()')
            out.append(f'{hind}    growing_{ci} = r')
        else:
            out.append(f'{hind}    while not {dec_name}[get_companion()]():')
            out.append(f'{hind}        harvest()')
            out.append(f'{hind}        plant(CARROT)')
        if mode == 'end':
            out.append(f'{hind}    return False')
        out.append(f'{ind}else:')
        out.append(f'{ind}    c = wish_{ci}')
        out.append(f'{ind}    e = entity_{ci}')
        out.append(f'{ind}    if c:')
        out.append(f'{ind}        wish_{ci} = None')
        out.append(f'{ind}        if e != c:')
        out.append(f'{ind}            if e != GRASS:')
        out.append(f'{ind}                harvest()')
        out.append(f'{ind}            plant(c)')
        out.append(f'{ind}            entity_{ci} = c')
        if mode == 'end':
            out.append(f'{ind}        return False')
        out.append(f'{ind}    else:')
        out.append(f'{ind}        if e != GRASS:')
        out.append(f'{ind}            harvest()')
        emit_water_check(out, ind + '        ', mode, w_ceil, do_water=do_water)
        out.append(f'{ind}        plant(CARROT)')
        if skip_free_unripe or use_defer:
            out.append(f'{ind}        r = {dec_name}[get_companion()]()')
            out.append(f'{ind}        while not r:')
            out.append(f'{ind}            harvest()')
            out.append(f'{ind}            plant(CARROT)')
            out.append(f'{ind}            r = {dec_name}[get_companion()]()')
            out.append(f'{ind}        growing_{ci} = r')
        else:
            out.append(f'{ind}        while not {dec_name}[get_companion()]():')
            out.append(f'{ind}            harvest()')
            out.append(f'{ind}            plant(CARROT)')
            out.append(f'{ind}        growing_{ci} = 1')
        out.append(f'{ind}        entity_{ci} = None')
        if mode == 'end':
            out.append(f'{ind}        return False')
        return out

    # Emit edge advancement (supports!)
    def emit_edge_adv(pos_cell, rem, end_cell, base_ind, out):
        if not rem:
            for step in directions(pos_cell, end_cell):
                out.append(f'{base_ind}move({step})')
            return
        (si, sl), *rest = rem
        s_cell = local[si]
        sid = supp_slot_id[(si, sl)]
        if len(ve[si]) == 1:
            out.append(f'{base_ind}if sdir_{sid}:')
            for step in directions(pos_cell, s_cell):
                out.append(f'{base_ind}    move({step})')
            out.append(f'{base_ind}    visit_s_{si}(swish_{sid})')
            out.append(f'{base_ind}    swish_{sid} = None')
            out.append(f'{base_ind}    sdir_{sid} = False')
            emit_edge_adv(s_cell, rest, end_cell, base_ind + '    ', out)
            out.append(f'{base_ind}else:')
            out.append(f'{base_ind}    swish_{sid} = None')
            emit_edge_adv(pos_cell, rest, end_cell, base_ind + '    ', out)
        else:
            out.append(f'{base_ind}if swish_{sid}:')
            out.append(f'{base_ind}    if swish_{sid} != entity_{si}:')
            for step in directions(pos_cell, s_cell):
                out.append(f'{base_ind}        move({step})')
            out.append(f'{base_ind}        visit_s_{si}(swish_{sid})')
            out.append(f'{base_ind}        swish_{sid} = None')
            emit_edge_adv(s_cell, rest, end_cell, base_ind + '        ', out)
            out.append(f'{base_ind}    else:')
            out.append(f'{base_ind}        swish_{sid} = None')
            emit_edge_adv(pos_cell, rest, end_cell, base_ind + '        ', out)
            out.append(f'{base_ind}else:')
            emit_edge_adv(pos_cell, rest, end_cell, base_ind + '    ', out)

    def emit_sweep(fn_name, visit_prefix, check_ret):
        out = [f'def {fn_name}():']
        for sid, (si, sl, _) in enumerate(supp_slots):
            out.append(f'    global swish_{sid}')
            if len(ve[si]) == 1:
                out.append(f'    global sdir_{sid}')
        if check_ret:
            out.append(f'    if {visit_prefix}_{start_site}():')
            out.append('        return True')
        else:
            out.append(f'    {visit_prefix}_{start_site}()')
        for p in range(K):
            emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '    ', out)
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
        for ci in core_indices:
            out.append(f'    global wish_{ci}')
            out.append(f'    global entity_{ci}')
            out.append(f'    global growing_{ci}')
        for sid, (si, sl, _) in enumerate(supp_slots):
            out.append(f'    global swish_{sid}')
            if len(ve[si]) == 1:
                out.append(f'    global sdir_{sid}')
        if water_skip_n >= 2:
            out.append(f'    for _ in range(laps // {water_skip_n}):')
            out.extend(emit_core_body(0, '        ', 'fast', do_water=True))
            for p in range(K):
                emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '        ', out)
                nxt_p = (p + 1) % K
                if nxt_p != 0:
                    out.extend(emit_core_body(nxt_p, '        ', 'fast', do_water=True))
            for _sk in range(water_skip_n - 1):
                out.extend(emit_core_body(0, '        ', 'fast', do_water=False))
                for p in range(K):
                    emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '        ', out)
                    nxt_p = (p + 1) % K
                    if nxt_p != 0:
                        out.extend(emit_core_body(nxt_p, '        ', 'fast', do_water=False))
        else:
            out.append('    for _ in range(laps):')
            out.extend(emit_core_body(0, '        ', 'fast', do_water=True))
            for p in range(K):
                emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '        ', out)
                nxt_p = (p + 1) % K
                if nxt_p != 0:
                    out.extend(emit_core_body(nxt_p, '        ', 'fast', do_water=True))
        out.extend(['', ''])
        return out

    if ramp_laps > 0:
        lines.extend(emit_sweep('sweep_ramp', 'vr', False))
    if dyn_handoff and t_open > 0:
        out_t = ['def sweep_ramp_tail(p0):']
        for sid, (si, sl, _) in enumerate(supp_slots):
            out_t.append(f'    global swish_{sid}')
            if len(ve[si]) == 1:
                out_t.append(f'    global sdir_{sid}')
        vpref = 'vr' if ramp_laps > 0 else 've'
        for p in range(K):
            ci = core_indices[p]
            out_t.append(f'    if p0 <= {p}:')
            out_t.append(f'        {vpref}_{ci}()')
            emit_edge_adv(loop[p], ordered_edge_visits[p], loop[(p + 1) % K], '        ', out_t)
        out_t.extend(['', ''])
        lines.extend(out_t)
    if fast_laps > 0:
        lines.extend(emit_sweep_fast_inlined())
    lines.extend(emit_sweep('sweep_end', 've', True))

    # Build decodes
    world_grass = {shift(o, local[g]) for o in origins for g in grass_set}
    reachable_all = sorted({
        (cx + dx, cy + dy)
        for cx, cy in loop
        for dx, dy in product(range(-3, 4), repeat=2)
        if 0 < abs(dx) + abs(dy) <= 3
    })
    reach_idx = {cell: i for i, cell in enumerate(reachable_all)}
    lines.append('def build_decodes(x, y):')
    for g_idx in range(n_dec):
        lines.append(f'    global decode_{g_idx}')
    x_names = {xv: f'x_{xv + 10}' for xv in sorted({pt[0] for pt in reachable_all})}
    y_names = {yv: f'y_{yv + 10}' for yv in sorted({pt[1] for pt in reachable_all})}
    for axis, names in [('x', x_names), ('y', y_names)]:
        for offset, name in names.items():
            lines.append(f'    {name} = ({axis} + ({offset})) % 32')
    for idx_r, (rx, ry) in enumerate(reachable_all):
        lines.append(f'    p_{idx_r} = ({x_names[rx]}, {y_names[ry]})')
    for g_idx, (g_cores, g_map) in enumerate(groups):
        union_reach = sorted({cell for p in g_cores for cell in core_reaches[p]}) if multi_slot else reachable_all
        lines.append(f'    decode_{g_idx} = {{')
        for cell in union_reach:
            rid = reach_idx[cell]
            for kind in KINDS:
                if cell in local_set:
                    ii = idx_of[cell]
                    if ii in grass_set:
                        handler = 'reuse_grass' if kind == 'Grass' else 'reject'
                    elif ii in core_set:
                        handler = f'claim_c_{ii}_{kind.lower()}'
                    else:
                        if multi_slot:
                            sid = g_map[ii] if dedup_decode else supp_slot_id[(ii, core_to_supp_slot[(g_cores[0], ii)])]
                        else:
                            sid = supp_slot_id[(ii, 0)]
                        handler = f'claim_s_{sid}_{kind.lower()}'
                else:
                    if kind == 'Grass' and shift(cell, (0, 0)) in world_grass:
                        handler = 'reuse_grass'
                    else:
                        handler = 'reject'
                lines.append(f'        (Entities.{kind}, p_{rid}): {handler},')
        lines.append('    }')
    lines.extend(['', ''])

    # Per-core vr_i, ve_i
    for p, ci in enumerate(core_indices):
        if ramp_laps > 0:
            lines.extend([
                f'def vr_{ci}():',
                f'    global wish_{ci}',
                f'    global entity_{ci}',
                f'    global growing_{ci}',
                f'    global soil_{ci}',
            ])
            lines.extend(emit_core_body(p, '    ', 'ramp'))
            lines.extend(['', ''])
        lines.extend([
            f'def ve_{ci}():',
            f'    global wish_{ci}',
            f'    global entity_{ci}',
            f'    global growing_{ci}',
        ])
        lines.extend(emit_core_body(p, '    ', 'end'))
        lines.extend(['', ''])

    # Support visitors
    for si in supp_indices:
        if defer_outer_untill:
            lines.extend([
                f'def visit_s_{si}(c):',
                f'    global entity_{si}',
                f'    global soil_{si}',
                f'    e = entity_{si}',
                '    if e:',
                '        if e != GRASS:',
                '            harvest()',
                '    if c == GRASS:',
                f'        if soil_{si}:',
                '            till()',
                f'            soil_{si} = False',
                '    else:',
                '        plant(c)',
                f'    entity_{si} = c',
                '',
                '',
            ])
        else:
            lines.extend([
                f'def visit_s_{si}(c):',
                f'    global entity_{si}',
                f'    if entity_{si} != GRASS:',
                '        harvest()',
                '    if c != GRASS:',
                '        plant(c)',
                f'    entity_{si} = c',
                '',
                '',
            ])

    # Claim functions for cores
    for ci in core_indices:
        for kind in KINDS:
            val = kind.upper()
            ret_val = core_claim_code[(ci, kind)] if use_defer else 1
            lines.extend([
                f'def claim_c_{ci}_{kind.lower()}():',
                f'    global wish_{ci}',
                f'    if wish_{ci}:',
            ])
            if use_defer:
                lines.extend([
                    f'        if wish_{ci} == {val}:',
                    f'            return {ret_val}',
                    '        return 0',
                ])
            else:
                lines.append(f'        return wish_{ci} == {val}')
            lines.extend([
                f'    wish_{ci} = {val}',
                f'    return {ret_val}',
                '',
                '',
            ])

    # Claim functions for support slots
    for sid, (si, sl, _) in enumerate(supp_slots):
        is_single = len(ve[si]) == 1
        for kind in KINDS:
            val = kind.upper()
            ret_val = supp_claim_code[(sid, kind)] if use_defer else 1
            lines.extend([
                f'def claim_s_{sid}_{kind.lower()}():',
                f'    global swish_{sid}',
            ])
            if is_single:
                lines.append(f'    global sdir_{sid}')
            lines.append(f'    if swish_{sid}:')
            if use_defer:
                lines.extend([
                    f'        if swish_{sid} == {val}:',
                    f'            return {ret_val}',
                    '        return 0',
                ])
            else:
                lines.append(f'        return swish_{sid} == {val}')
            lines.append(f'    swish_{sid} = {val}')
            if is_single:
                lines.append(f'    sdir_{sid} = entity_{si} != {val}')
            lines.extend([
                f'    return {ret_val}',
                '',
                '',
            ])

    if use_defer:
        lines.append('RENEW_TBL = (' + ', '.join(renew_funcs) + ')')
        # Map (tile, kind) -> renew_code (single-slot supports and cores)
        w2c_entries = []
        for ci in core_indices:
            for kind in KINDS:
                w2c_entries.append(f'({ci}, {kind.upper()}): {core_claim_code[(ci, kind)]}')
        for si in supp_indices:
            sid0 = supp_slot_id[(si, 0)]
            for kind in KINDS:
                w2c_entries.append(f'({si}, {kind.upper()}): {supp_claim_code[(sid0, kind)]}')
        lines.append('WARM_TO_CODE = {' + ', '.join(w2c_entries) + '}')
        lines.extend(['', ''])

    # Warmup module
    if t_open > 0:
        core_pos_arr = tuple(core_pos_of_idx.get(i, -1) for i in range(32))
        supp_slots_of = []
        for i in range(32):
            if i in supp_set:
                supp_slots_of.append(tuple((supp_slot_id[(i, sl)], e) for sl, e in enumerate(ve[i])))
            else:
                supp_slots_of.append(())
        init_ready = [0 if i in warm_grow_set else 99999 for i in range(32)]

        lines.extend([
            'w_q = None',
            'w_ck = None',
            'w_plants = None',
            'w_soil = None',
            'w_comp = None',
            'w_ready = None',
            'w_gu = None',
            '',
            '',
            'def update_tile_ready(at, sowing_outer, finishing):',
            '    if w_plants[at] == CARROT:',
            '        return',
            '    q = w_q[at]',
            '    if q:',
            '        if w_plants[at] != w_ck[q[0]]:',
            '            w_ready[at] = 0',
            '        else:',
            '            w_ready[at] = 99999',
            '        return',
            '    if WARM_CORE[at]:',
            '        if finishing:',
            '            w_ready[at] = 99999',
            '        else:',
            '            w_ready[at] = 0',
            '        return',
            '    if WARM_OUTER[at]:',
            '        if sowing_outer:',
            '            w_ready[at] = 0',
            '            return',
        ] + ([] if defer_outer_untill else [
            '    if w_soil[at]:',
            '        w_ready[at] = 0',
            '        return',
        ]) + [
            '    w_ready[at] = 99999',
            '',
            '',
            'def take_q(at, other, kind' + (', gu_est' if no_hol_block else '') + '):',
            '    if other < 0:',
            '        return other != -3',
            '    if w_plants[other] == CARROT:',
        ] + ([
            f'        if w_gu[other] > gu_est + {hol_slack}:',
            '            return False',
        ] if no_hol_block else []) + [
            '        next_site = other',
            '        while next_site >= 0:',
            '            if next_site == at:',
            '                return False',
            '            if w_plants[next_site] != CARROT:',
            '                break',
            '            next_site = w_comp[next_site]',
            '    q = w_q[other]',
            '    was_empty = not q',
        ] + ([
            '    if not was_empty:',
            '        q0 = q[0]',
            '        if w_ck[q0] != kind:',
            '            if w_plants[other] != CARROT:',
            '                if gu_est + 0.3 < w_gu[q0]:',
            '                    for wc in q:',
            '                        if w_ck[wc] != kind:',
            '                            w_ready[wc] = 99999',
            '                    q.insert(0, at)',
            '                    if w_plants[other] != kind:',
            '                        w_ready[other] = 0',
            '                    return True',
            f'            if w_gu[q0] > gu_est + {hol_slack}:',
            '                return False',
        ] if (no_hol_block and prio_q) else ([
            '    if not was_empty:',
            '        q0 = q[0]',
            '        if w_ck[q0] != kind:',
            f'            if w_gu[q0] > gu_est + {hol_slack}:',
            '                return False',
        ] if no_hol_block else [])) + [
            '    q.append(at)',
            '    if was_empty:',
            '        if w_plants[other] != CARROT:',
            '            if w_plants[other] != kind:',
            '                w_ready[other] = 0',
            '            else:',
            '                w_ready[other] = 99999',
            '    return True',
            '',
            '',
        ])

        w_sig = ['decode_goal']
        if defer_in_warm:
            w_sig.extend(['wx', 'wy'])
        if early_fert_unlock:
            w_sig.append('owner')
        lines.extend([
            f'def warmup({", ".join(w_sig)}):',
            '    global w_q',
            '    global w_ck',
            '    global w_plants',
            '    global w_soil',
            '    global w_comp',
            '    global w_ready',
            '    global w_gu',
            '    q_list = []',
            '    for _ in range(32):',
            '        q_list.append([])',
            '    comp_kind = list(INIT_NONE)',
            '    growing_until = list(INIT_ZERO)',
            '    plants = list(INIT_GRASS)',
            '    soil = list(INIT_FALSE)',
            '    companion = list(INIT_UNSET)',
            '    ready_at = list(INIT_READY)',
            '    w_q = q_list',
            '    w_ck = comp_kind',
            '    w_plants = plants',
            '    w_soil = soil',
            '    w_comp = companion',
            '    w_ready = ready_at',
            '    w_gu = growing_until',
            f'    cursor = {start_site}',
        ])
        if not (fast_spawn and fold_start_approach):
            lines.extend([
                '    for step in START_APPROACH:',
                '        move(step)',
            ])
        lines.extend([
            '    outer_live = 0',
            '    outer_soil = 0',
            '    outer_stopped = False',
            '    finishing = False',
            '    sowing_outer = ' + ('True' if warm_outer_idx else 'False'),
        ])
        if idle_water != 'none':
            lines.extend([
                '    w_lvl = list(INIT_ZERO_F)',
                '    rem_base = list(INIT_ZERO_F)',
                '    last_t = list(INIT_ZERO_F)',
            ])
        if early_fert_unlock:
            lines.append('    fert_done = owner != 0')

        # Optional wave0 fast planting loop!
        if wave0_mode != 'none':
            lines.extend([
                '    for at in WAVE0_ORDER:',
                '        for step in WARM_PATHS[cursor][at]:',
                '            move(step)',
                '        cursor = at',
                '        q = q_list[at]',
                '        if q:',
                '            want = comp_kind[q[0]]',
                '            if want != GRASS:',
                '                plant(want)',
                '                plants[at] = want',
                '            for waiting_c in q:',
                '                if comp_kind[waiting_c] == want:',
                '                    ready_at[waiting_c] = growing_until[waiting_c]',
                '                else:',
                '                    ready_at[waiting_c] = 99999',
                '            ready_at[at] = 99999',
                '            continue',
                '        till()',
                '        soil[at] = True',
                '        if not WARM_CORE[at]:',
                '            outer_soil += 1',
                '            w = 0',
                '        else:',
                '            w = get_water()',
                f'            if w < {ramp_ceil}:',
                '                w = hydrate_ramp(w)',
                '                if w > 1.0:',
                '                    w = 1.0',
                '        plant(CARROT)',
                f'        dur = {est_factor} / (1 + 4 * w)',
                '        gu_est = get_time() + dur',
                '        sp2, k2 = decode_goal[get_companion()]',
                '        while not take_q(at, sp2, k2' + (', gu_est' if no_hol_block else '') + '):',
                '            harvest()',
                '            plant(CARROT)',
                '            sp2, k2 = decode_goal[get_companion()]',
                '        plants[at] = CARROT',
                '        companion[at] = sp2',
                '        comp_kind[at] = k2',
                '        if not WARM_CORE[at]:',
                '            outer_live += 1',
            ])
            if idle_water != 'none':
                lines.extend([
                    '        t_p = get_time()',
                    '        w_lvl[at] = w',
                    f'        rem_base[at] = {est_factor}',
                    '        last_t[at] = t_p',
                ])
                if early_fert_unlock:
                    lines.extend([
                        '        if not fert_done:',
                        '            if WARM_CORE[at]:',
                        '                if num_items(FERT):',
                        '                    if use_item(FERT):',
                        '                        fert_done = True',
                        '                        rem_base[at] = 4.0',
                        '                        gu = t_p + 4.0 / (1 + 4 * w)',
                        '                    else:',
                        '                        gu = t_p + dur',
                        '                else:',
                        '                    gu = t_p + dur',
                        '            else:',
                        '                gu = t_p + dur',
                        '        else:',
                        '            gu = t_p + dur',
                    ])
                else:
                    lines.append('        gu = t_p + dur')
            elif early_fert_unlock:
                lines.extend([
                    '        if not fert_done:',
                    '            if WARM_CORE[at]:',
                    '                if num_items(FERT):',
                    '                    if use_item(FERT):',
                    '                        fert_done = True',
                    '                        gu = get_time() + 4.0 / (1 + 4 * w)',
                    '                    else:',
                    '                        gu = get_time() + dur',
                    '                else:',
                    '                    gu = get_time() + dur',
                    '            else:',
                    '                gu = get_time() + dur',
                    '        else:',
                    '            gu = get_time() + dur',
                ])
            else:
                lines.append('        gu = get_time() + dur')
            lines.extend([
                '        growing_until[at] = gu',
                '        if sp2 < 0:',
                '            ready_at[at] = gu',
                '        elif plants[sp2] == k2:',
                '            ready_at[at] = gu',
                '        else:',
                '            ready_at[at] = 99999',
            ])
            if defer_in_warm:
                lines.append('    build_decodes(wx, wy)')

        # Main warmup loop
        lines.extend([
            '    while True:',
            '        if outer_stopped:',
            '            if not finishing:',
        ])
        if defer_outer_untill:
            lines.append('                if not outer_live:')
        else:
            lines.extend([
                '                if not outer_live:',
                '                    if not outer_soil:',
            ])
        f_ind = '                    ' if defer_outer_untill else '                        '
        lines.extend([
            f'{f_ind}finishing = True',
            f'{f_ind}for ci in CORE_LIST:',
            f'{f_ind}    update_tile_ready(ci, False, True)',
        ])

        # Handoff check
        if dyn_handoff and multi_p0_handoff:
            lines.extend([
                '        if finishing:',
                '            all_supp_ok = True',
                '            for ci in CORE_LIST:',
                '                if plants[ci] == CARROT:',
                '                    sp = companion[ci]',
                '                    if sp >= 0:',
                '                        if plants[sp] != comp_kind[ci]:',
                '                            all_supp_ok = False',
                '                            break',
                '            if all_supp_ok:',
                '                best_p0 = -1',
                '                best_p0_val = 999999',
                '                best_cwish = None',
                '                best_swish = None',
                f'                for p0 in range({K}):',
                '                    ci_p = CORE_LIST[p0]',
                '                    if plants[ci_p] == CARROT:',
                '                        pv = growing_until[ci_p]',
                '                    else:',
                '                        pv = 0',
                '                    if pv >= best_p0_val:',
                '                        continue',
                '                    ok_p0 = True',
                '                    init_cwish = list(INIT_NONE)',
                '                    init_swish = list(INIT_SWISH)',
                '                    for ci in CORE_LIST:',
                '                        if plants[ci] == CARROT:',
                '                            sp = companion[ci]',
                '                            if sp >= 0:',
                '                                ck = comp_kind[ci]',
                f'                                r_ci = (CORE_POS[ci] - p0) % {K}',
                '                                cp_sp = CORE_POS[sp]',
                '                                if cp_sp >= 0:',
                f'                                    if (cp_sp - p0) % {K} < r_ci:',
                '                                        if init_cwish[sp]:',
                '                                            if init_cwish[sp] != ck:',
                '                                                ok_p0 = False',
                '                                                break',
                '                                        init_cwish[sp] = ck',
                '                                else:',
                '                                    for sid, ed in SUPP_SLOTS_OF[sp]:',
                f'                                        if (ed - p0) % {K} < r_ci:',
                '                                            if init_swish[sid]:',
                '                                                if init_swish[sid] != ck:',
                '                                                    ok_p0 = False',
                '                                                    break',
                '                                            init_swish[sid] = ck',
                '                                    if not ok_p0:',
                '                                        break',
                '                    if ok_p0:',
                '                        best_p0 = p0',
                '                        best_p0_val = pv',
                '                        best_cwish = init_cwish',
                '                        best_swish = init_swish',
                '                if best_p0 >= 0:',
                '                    for step in WARM_PATHS[cursor][CORE_LIST[best_p0]]:',
                '                        move(step)',
                '                    resume_sweep(plants, soil, best_cwish, best_swish' + (', companion, comp_kind' if use_defer else (', companion' if skip_free_unripe else '')) + ')',
                '                    if best_p0 > 0:',
                '                        sweep_ramp_tail(best_p0)',
                '                    return',
            ])
        elif dyn_handoff:
            lines.extend([
                '        if finishing:',
                '            p0 = 0',
                '            best_p0_val = 999999',
                f'            for p_idx in range({K}):',
                '                ci_p = CORE_LIST[p_idx]',
                '                if plants[ci_p] == CARROT:',
                '                    pv = growing_until[ci_p]',
                '                else:',
                '                    pv = 0',
                '                if pv < best_p0_val:',
                '                    best_p0_val = pv',
                '                    p0 = p_idx',
                '            ready_handoff = True',
                '            init_cwish = list(INIT_NONE)',
                '            init_swish = list(INIT_SWISH)',
                '            for ci in CORE_LIST:',
                '                if plants[ci] == CARROT:',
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
                '                                if init_cwish[sp]:',
                '                                    if init_cwish[sp] != ck:',
                '                                        ready_handoff = False',
                '                                        break',
                '                                init_cwish[sp] = ck',
                '                        else:',
                '                            for sid, ed in SUPP_SLOTS_OF[sp]:',
                f'                                if (ed - p0) % {K} < r_ci:',
                '                                    if init_swish[sid]:',
                '                                        if init_swish[sid] != ck:',
                '                                            ready_handoff = False',
                '                                            break',
                '                                    init_swish[sid] = ck',
                '                            if not ready_handoff:',
                '                                break',
                '            if ready_handoff:',
                '                for step in WARM_PATHS[cursor][CORE_LIST[p0]]:',
                '                    move(step)',
                '                resume_sweep(plants, soil, init_cwish, init_swish' + (', companion, comp_kind' if use_defer else (', companion' if skip_free_unripe else '')) + ')',
                '                if p0 > 0:',
                '                    sweep_ramp_tail(p0)',
                '                return',
            ])
        else:
            lines.extend([
                '        if finishing:',
                '            ready_handoff = True',
                '            init_cwish = list(INIT_NONE)',
                '            init_swish = list(INIT_SWISH)',
                '            for ci in CORE_LIST:',
                '                if plants[ci] == CARROT:',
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
                '                                if init_cwish[sp]:',
                '                                    if init_cwish[sp] != ck:',
                '                                        ready_handoff = False',
                '                                        break',
                '                                init_cwish[sp] = ck',
                '                        else:',
                '                            for sid, ed in SUPP_SLOTS_OF[sp]:',
                '                                if ed < cp_ci:',
                '                                    if init_swish[sid]:',
                '                                        if init_swish[sid] != ck:',
                '                                            ready_handoff = False',
                '                                            break',
                '                                    init_swish[sid] = ck',
                '                            if not ready_handoff:',
                '                                break',
                '            if ready_handoff:',
                f'                for step in WARM_PATHS[cursor][{start_site}]:',
                '                    move(step)',
                '                resume_sweep(plants, soil, init_cwish, init_swish' + (', companion, comp_kind' if use_defer else (', companion' if skip_free_unripe else '')) + ')',
                '                return',
            ])

        lines.append('        near = WARM_NEAR[cursor]')
        if idle_water != 'none':
            lines.extend([
                '        near_cw = WARM_NEAR_CORE[cursor]',
                '        idle_w = -1',
            ])
        lines.extend([
            '        chosen = -1',
            '        while True:',
            '            now = get_time()',
            '            if not outer_stopped:',
            f'                if now >= {t_open}:',
            '                    outer_stopped = True',
            '                    sowing_outer = False',
            '                    for oi in OUTER_LIST:',
            '                        update_tile_ready(oi, False, False)',
            '                    break',
        ])
        if idle_water != 'none' and idle_water_min_gap > 0:
            lines.extend([
                '            min_r = 99999',
                '            for at in near:',
                '                ra = ready_at[at]',
                '                if ra <= now:',
                '                    chosen = at',
                '                    break',
                '                if ra < min_r:',
                '                    min_r = ra',
            ])
        else:
            lines.extend([
                '            for at in near:',
                '                if ready_at[at] <= now:',
                '                    chosen = at',
                '                    break',
            ])
        lines.extend([
            '            if chosen >= 0:',
            '                break',
        ])
        if idle_water != 'none':
            if idle_water_min_gap > 0:
                lines.append(f'            if min_r > now + {idle_water_min_gap}:')
            else:
                lines.append('            if True:')
            lines.extend([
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
            ])
            if idle_water == 'driest':
                lines.extend([
                    '                    best_wl = tw',
                    '                    for at in near_cw:',
                    '                        if plants[at] == CARROT:',
                    '                            if w_lvl[at] < best_wl:',
                    f'                                if growing_until[at] > now + {idle_water_min_rem}:',
                    '                                    best_wl = w_lvl[at]',
                    '                                    idle_w = at',
                    '                    if idle_w >= 0:',
                    '                        break',
                ])
            else:
                lines.extend([
                    '                    for at in near_cw:',
                    '                        if plants[at] == CARROT:',
                    '                            if w_lvl[at] < tw:',
                    f'                                if growing_until[at] > now + {idle_water_min_rem}:',
                    '                                    idle_w = at',
                    '                                    break',
                    '                    if idle_w >= 0:',
                    '                        break',
                ])

        lines.append('        if chosen < 0:')
        if idle_water != 'none':
            lines.extend([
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
                '                if sp < 0:',
                '                    ready_at[idle_w] = gu',
                '                elif plants[sp] == comp_kind[idle_w]:',
                '                    ready_at[idle_w] = gu',
                '            continue',
            ])
        else:
            lines.append('            continue')

        # Execute chosen tile in warmup
        lines.extend([
            '        at = chosen',
            '        for step in WARM_PATHS[cursor][at]:',
            '            move(step)',
            '        cursor = at',
            '        kind = plants[at]',
            '        q = q_list[at]',
            '        if kind == CARROT:',
            '            if can_harvest():',
            '                harvest()',
            '                if not WARM_CORE[at]:',
            '                    outer_live -= 1',
            '                sp = companion[at]',
            '                plants[at] = None',
            '                companion[at] = -3',
            '                comp_kind[at] = None',
            '                if sp >= 0:',
            '                    q_list[sp].remove(at)',
            '                    update_tile_ready(sp, sowing_outer, finishing)',
            '                if q:',
            '                    want = comp_kind[q[0]]',
            '                    if want == GRASS:',
            '                        if WARM_CORE[at]:',
            '                            plant(GRASS)',
            '                        elif soil[at]:',
            '                            till()',
            '                            soil[at] = False',
            '                            outer_soil -= 1',
            '                    else:',
            '                        plant(want)',
            '                    plants[at] = want',
            '                    for waiting_c in q:',
            '                        if comp_kind[waiting_c] == want:',
            '                            ready_at[waiting_c] = growing_until[waiting_c]',
            '                        else:',
            '                            ready_at[waiting_c] = 99999',
            '                    ready_at[at] = 99999',
            '                elif (WARM_CORE[at] and not finishing) or (WARM_OUTER[at] and sowing_outer):',
            '                    if WARM_CORE[at]:',
            '                        w = get_water()',
            f'                        if w < {ramp_ceil}:',
            '                            w = hydrate_ramp(w)',
            '                            if w > 1.0:',
            '                                w = 1.0',
            '                    else:',
            '                        w = 0',
            '                    plant(CARROT)',
            f'                    dur = {est_factor} / (1 + 4 * w)',
            '                    gu_est = get_time() + dur',
            '                    sp2, k2 = decode_goal[get_companion()]',
            '                    while not take_q(at, sp2, k2' + (', gu_est' if no_hol_block else '') + '):',
            '                        harvest()',
            '                        plant(CARROT)',
            '                        sp2, k2 = decode_goal[get_companion()]',
            '                    plants[at] = CARROT',
            '                    companion[at] = sp2',
            '                    comp_kind[at] = k2',
            '                    if not WARM_CORE[at]:',
            '                        outer_live += 1',
        ])
        if idle_water != 'none':
            lines.extend([
                '                    t_p = get_time()',
                '                    w_lvl[at] = w',
                f'                    rem_base[at] = {est_factor}',
                '                    last_t[at] = t_p',
                '                    gu = t_p + dur',
            ])
        else:
            lines.append('                    gu = get_time() + dur')
        lines.extend([
            '                    growing_until[at] = gu',
            '                    if sp2 < 0:',
            '                        ready_at[at] = gu',
            '                    elif plants[sp2] == k2:',
            '                        ready_at[at] = gu',
            '                    else:',
            '                        ready_at[at] = 99999',
            '                else:',
        ])
        if not defer_outer_untill:
            lines.extend([
                '                    if not WARM_CORE[at]:',
                '                        if soil[at]:',
                '                            till()',
                '                            soil[at] = False',
                '                            outer_soil -= 1',
                '                            plants[at] = GRASS',
            ])
        lines.extend([
            '                    ready_at[at] = 99999',
            '            else:',
        ])
        if fert_mode in ('warm_ramp_safe', 'all_safe'):
            fcond = f'num_items(FERT) >= {fert_min_safe}' if fert_min_safe > 1 else 'num_items(FERT)'
            lines.extend([
                '                if num_items(WEIRD):',
                f'                    if {fcond}:',
                '                        if use_item(FERT):',
                '                            use_item(WEIRD)',
                '                if can_harvest():',
                '                    ready_at[at] = 0',
                '                    continue',
            ])
        elif fert_mode in ('uncured_warm_ramp', 'uncured_all'):
            fcond = f'num_items(FERT) >= {fert_min_safe}' if fert_min_safe > 1 else 'num_items(FERT)'
            lines.extend([
                f'                if {fcond}:',
                '                    use_item(FERT)',
                '                if can_harvest():',
                '                    ready_at[at] = 0',
                '                    continue',
            ])
        lines.extend([
            '                if WARM_CORE[at]:',
            '                    w = get_water()',
            f'                    if w < {ramp_ceil}:',
            '                        w = hydrate_ramp(w)',
            '                        if w > 1.0:',
            '                            w = 1.0',
        ])
        if idle_water != 'none':
            lines.extend([
                '                    w_lvl[at] = w',
                '                    last_t[at] = get_time()',
                f'                    rem_base[at] = {retry_bump} * (1 + 4 * w)',
            ])
        if scaled_retry:
            lines.extend([
                f'                    gu = get_time() + {retry_bump} / (1 + 4 * w)',
                '                else:',
                f'                    gu = get_time() + {retry_bump}',
            ])
        else:
            lines.append(f'                gu = get_time() + {retry_bump}')
        lines.extend([
            '                growing_until[at] = gu',
            '                ready_at[at] = gu',
            '        elif q:',
            '            want = comp_kind[q[0]]',
            '            if kind != want:',
            '                if WARM_CORE[at] and not soil[at]:',
            '                    till()',
            '                    soil[at] = True',
            '                    kind = None',
            '                elif kind and kind != GRASS:',
            '                    harvest()',
            '                    if soil[at]:',
            '                        kind = None',
            '                    else:',
            '                        kind = GRASS',
            '                if want == GRASS:',
            '                    if soil[at]:',
            '                        if WARM_CORE[at]:',
            '                            plant(GRASS)',
            '                        else:',
            '                            till()',
            '                            soil[at] = False',
            '                            outer_soil -= 1',
            '                else:',
            '                    plant(want)',
            '                plants[at] = want',
            '            for waiting_c in q:',
            '                if comp_kind[waiting_c] == want:',
            '                    ready_at[waiting_c] = growing_until[waiting_c]',
            '                else:',
            '                    ready_at[waiting_c] = 99999',
            '            ready_at[at] = 99999',
            '        elif (WARM_CORE[at] and not finishing) or (WARM_OUTER[at] and sowing_outer):',
            '            if not soil[at]:',
            '                till()',
            '                soil[at] = True',
            '                if not WARM_CORE[at]:',
            '                    outer_soil += 1',
            '            elif kind and kind != GRASS:',
            '                harvest()',
            '            if WARM_CORE[at]:',
            '                w = get_water()',
            f'                if w < {ramp_ceil}:',
            '                    w = hydrate_ramp(w)',
            '                    if w > 1.0:',
            '                        w = 1.0',
            '            else:',
            '                w = 0',
            '            plant(CARROT)',
            f'            dur = {est_factor} / (1 + 4 * w)',
            '            gu_est = get_time() + dur',
            '            sp2, k2 = decode_goal[get_companion()]',
            '            while not take_q(at, sp2, k2' + (', gu_est' if no_hol_block else '') + '):',
            '                harvest()',
            '                plant(CARROT)',
            '                sp2, k2 = decode_goal[get_companion()]',
            '            plants[at] = CARROT',
            '            companion[at] = sp2',
            '            comp_kind[at] = k2',
            '            if not WARM_CORE[at]:',
            '                outer_live += 1',
        ])
        if idle_water != 'none':
            lines.extend([
                '            t_p = get_time()',
                '            w_lvl[at] = w',
                f'            rem_base[at] = {est_factor}',
                '            last_t[at] = t_p',
            ])
            if early_fert_unlock:
                lines.extend([
                    '            if not fert_done:',
                    '                if WARM_CORE[at]:',
                    '                    if num_items(FERT):',
                    '                        if use_item(FERT):',
                    '                            fert_done = True',
                    '                            rem_base[at] = 4.0',
                    '                            gu = t_p + 4.0 / (1 + 4 * w)',
                    '                        else:',
                    '                            gu = t_p + dur',
                    '                    else:',
                    '                        gu = t_p + dur',
                    '                else:',
                    '                    gu = t_p + dur',
                    '            else:',
                    '                gu = t_p + dur',
                ])
            else:
                lines.append('            gu = t_p + dur')
        elif early_fert_unlock:
            lines.extend([
                '            if not fert_done:',
                '                if WARM_CORE[at]:',
                '                    if num_items(FERT):',
                '                        if use_item(FERT):',
                '                            fert_done = True',
                '                            gu = get_time() + 4.0 / (1 + 4 * w)',
                '                        else:',
                '                            gu = get_time() + dur',
                '                    else:',
                '                        gu = get_time() + dur',
                '                else:',
                '                    gu = get_time() + dur',
                '            else:',
                '                gu = get_time() + dur',
            ])
        else:
            lines.append('            gu = get_time() + dur')
        lines.extend([
            '            growing_until[at] = gu',
            '            if sp2 < 0:',
            '                ready_at[at] = gu',
            '            elif plants[sp2] == k2:',
            '                ready_at[at] = gu',
            '            else:',
            '                ready_at[at] = 99999',
            '        else:',
        ])
        if not defer_outer_untill:
            lines.extend([
                '            if not WARM_CORE[at]:',
                '                if soil[at]:',
                '                    if kind and kind != GRASS:',
                '                        harvest()',
                '                    till()',
                '                    soil[at] = False',
                '                    outer_soil -= 1',
                '                    plants[at] = GRASS',
            ])
        lines.extend([
            '            ready_at[at] = 99999',
            '',
            '',
        ])

        # resume_sweep
        lines.append('def resume_sweep(plants, soil, init_cwish, init_swish' + (', companion, comp_kind' if use_defer else (', companion' if skip_free_unripe else '')) + '):')
        for ci in core_indices:
            lines.append(f'    global entity_{ci}')
            lines.append(f'    global wish_{ci}')
            lines.append(f'    global growing_{ci}')
            lines.append(f'    global soil_{ci}')
        for si in supp_indices:
            lines.append(f'    global entity_{si}')
            if defer_outer_untill:
                lines.append(f'    global soil_{si}')
        for sid, (si, sl, _) in enumerate(supp_slots):
            lines.append(f'    global swish_{sid}')
            if len(ve[si]) == 1:
                lines.append(f'    global sdir_{sid}')
        for ci in core_indices:
            lines.append(f'    wish_{ci} = init_cwish[{ci}]')
            lines.append(f'    soil_{ci} = soil[{ci}]')
            lines.append(f'    if plants[{ci}] == CARROT:')
            if use_defer:
                lines.append(f'        sp = companion[{ci}]')
                lines.append('        if sp < 0:')
                lines.append(f'            growing_{ci} = 1')
                lines.append('        else:')
                lines.append(f'            growing_{ci} = WARM_TO_CODE[(sp, comp_kind[{ci}])]')
            elif skip_free_unripe:
                lines.append(f'        if companion[{ci}] < 0:')
                lines.append(f'            growing_{ci} = 2')
                lines.append('        else:')
                lines.append(f'            growing_{ci} = 1')
            else:
                lines.append(f'        growing_{ci} = 1')
            lines.append(f'        entity_{ci} = None')
            lines.append('    else:')
            lines.append(f'        growing_{ci} = 0')
            lines.append(f'        entity_{ci} = plants[{ci}]')
        for si in supp_indices:
            lines.append(f'    entity_{si} = plants[{si}]')
            if defer_outer_untill:
                lines.append(f'    soil_{si} = soil[{si}]')
        for sid, (si, sl, _) in enumerate(supp_slots):
            lines.append(f'    swish_{sid} = init_swish[{sid}]')
            if len(ve[si]) == 1:
                lines.append(f'    sdir_{sid} = False')
        lines.extend(['', ''])

        # build_warm_decode
        warm_reachable = sorted({
            (local[i][0] + dx, local[i][1] + dy)
            for i in warm_grow_set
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
                target_g = -1 if at in grass_set else at
            else:
                target_g = -2 if shift(cell, (0, 0)) in world_grass else -3
            for kind in KINDS:
                target = target_g if (target_g >= 0 or kind == 'Grass') else -3
                lines.append(f'        (Entities.{kind}, p_{idx_t}): ({target}, {kind.upper()}),')
        lines.extend(['    }', '', ''])

        # Static tuple tables (O(1) const tuples!)
        lines.append('INIT_NONE = (' + ', '.join(['None'] * 32) + ')')
        lines.append('INIT_ZERO = (' + ', '.join(['0'] * 32) + ')')
        if idle_water != 'none':
            lines.append('INIT_ZERO_F = (' + ', '.join(['0.0'] * 32) + ')')
        lines.append('INIT_GRASS = (' + ', '.join(['GRASS'] * 32) + ')')
        lines.append('INIT_FALSE = (' + ', '.join(['False'] * 32) + ')')
        lines.append('INIT_UNSET = (' + ', '.join(['-3'] * 32) + ')')
        lines.append(f'INIT_READY = {tuple(init_ready)!r}')
        lines.append('INIT_SWISH = (' + ', '.join(['None'] * n_sslots) + ')')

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
                lines.append('    ' + repr(tuple(i for _, _, i in near)) + ',')
            else:
                near = sorted((distance(a, local[i]), i) for i in order)
                lines.append('    ' + repr(tuple(i for _, i in near)) + ',')
        lines.append(')')
        if idle_water != 'none':
            lines.append('WARM_NEAR_CORE = (')
            for a_idx, a in enumerate(local):
                near_c = sorted((distance(a, local[i]), i) for i in core_indices)
                lines.append('    ' + repr(tuple(i for _, i in near_c)) + ',')
            lines.append(')')
        lines.append(f'WARM_CORE = {tuple(i in core_set for i in range(32))!r}')
        lines.append(f'WARM_OUTER = {tuple(i in warm_outer_set for i in range(32))!r}')
        lines.append(f'CORE_LIST = {core_indices!r}')
        lines.append(f'OUTER_LIST = {supp_indices!r}')
        lines.append(f'CORE_POS = {core_pos_arr!r}')
        lines.append(f'SUPP_SLOTS_OF = {tuple(supp_slots_of)!r}')
        lines.append(f'START_APPROACH = {path_literal(start_approach)}')
        if wave0_mode != 'none':
            if wave0_mode == 'cores_first':
                w0_seq = list(core_indices)
                rem_out = list(warm_outer_idx)
                cur_c = local[w0_seq[-1]]
                while rem_out:
                    nxt = min(rem_out, key=lambda oi: (distance(cur_c, local[oi]), oi))
                    w0_seq.append(nxt)
                    rem_out.remove(nxt)
                    cur_c = local[nxt]
            else:
                # All cores only
                w0_seq = list(core_indices)
            lines.append(f'WAVE0_ORDER = {tuple(w0_seq)!r}')
        lines.extend(['', ''])

    # Origins / Children / Approach
    lines.append(f'ORIGINS = {tuple(origins)!r}')
    if fast_spawn:
        lines.append('APPROACH = (')
        for o in origins:
            target = shift(o, local[start_site]) if fold_start_approach else o
            lines.append('    ' + path_literal(directions((0, 0), target)) + ',')
        lines.extend([')', '', ''])
    else:
        lines.append(f'CHILDREN = {tuple(map(tuple, children))!r}')
        lines.append('APPROACH = (')
        for path in approach:
            lines.append('    ' + path_literal(path) + ',')
        lines.extend([')', '', ''])

    # Globals
    for g_idx in range(n_dec):
        lines.append(f'decode_{g_idx} = None')
    for ci in core_indices:
        lines.append(f'wish_{ci} = None')
        lines.append(f'entity_{ci} = GRASS')
        lines.append(f'growing_{ci} = 0')
        lines.append(f'soil_{ci} = False')
    for si in supp_indices:
        lines.append(f'entity_{si} = GRASS')
        if defer_outer_untill:
            lines.append(f'soil_{si} = False')
    for sid, (si, sl, _) in enumerate(supp_slots):
        lines.append(f'swish_{sid} = None')
        if len(ve[si]) == 1:
            lines.append(f'sdir_{sid} = False')

    lines.extend(['', '', 'if __name__ == "__main__":', '    lb_carrots()', ''])
    return '\n'.join(lines)


def _to_tuples(val):
    if isinstance(val, list):
        return tuple(_to_tuples(x) for x in val)
    return val


def generate(params, template=None):
    kw = {}
    for k, v in params.items():
        if k == 'finish':
            continue
        kw[k] = _to_tuples(v)
    return build_carrots_script(**kw, finish=params.get('finish', '本地验收中。'))
