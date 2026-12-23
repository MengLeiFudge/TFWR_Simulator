"""Generate the single-drone pumpkin spiral, local dispatch and infection budget."""
import ast
from functools import lru_cache
from textwrap import dedent

SIZE = 8
CELLS = SIZE * SIZE
TARGET = 10_000_000
YIELD = CELLS * 6 * 512
UNTRACKED = 1_000_000_000
DIRECTIONS = ((1, 0, 'East', 'West'), (0, 1, 'North', 'South'),
              (-1, 0, 'West', 'East'), (0, -1, 'South', 'North'))


def spiral():
    cells = [(0, 0)]
    moves = []
    for segment in range(2 * SIZE):
        dx, dy, direction, _ = DIRECTIONS[segment % 4]
        for _ in range(segment // 2 + 1):
            if len(cells) == CELLS:
                assert len(set(cells)) == CELLS
                return cells, moves
            x, y = cells[-1]
            cells.append(((x + dx) % SIZE, (y + dy) % SIZE))
            moves.append(direction)
    raise ValueError('螺旋没有覆盖田块')


def geometry(cells):
    indices = {point: i for i, point in enumerate(cells)}
    links, distance, hops = [], [], []
    for x, y in cells:
        links.append([(indices[(x + dx) % SIZE, (y + dy) % SIZE], direction, back)
                      for dx, dy, direction, back in DIRECTIONS])
        lengths, row = [], []
        for tx, ty in cells:
            dx, dy = (tx - x) % SIZE, (ty - y) % SIZE
            sx, sy = min(dx, SIZE - dx), min(dy, SIZE - dy)
            lengths.append(sx + sy)
            if sx:
                first = 0 if sx == dx else 2
            else:
                first = 1 if sy == dy else 3
            # Unused self-entry preserves constant table indexing.
            step, direction, _ = links[-1][first]
            row.append((direction, step))
        distance.append(lengths)
        hops.append(row)
    return indices, links, distance, hops


def emit_tuple(name, values):
    return [f'{name} = (', *(f'    {value},' for value in values), ')', '']


def emit_forward_sowing(lines, links, moves, p, cold=False, dry_mode=0):
    # A cell can be published early only after its last possible observation or repair.
    witnesses = [[] for _ in links]

    def rejoin(prior, at, reverse):
        if at + 1 < CELLS:
            onward = moves[at]
            middle = next(other for other, step, _ in links[prior] if step == onward)
            if middle < at and any(other == at + 1 and step == reverse for other, step, _ in links[middle]):
                return middle
        return None

    for slot, neighbors in enumerate(links[:CELLS - 14]):
        later = [(other, back, direction) for other, direction, back in neighbors if other > slot]
        if later:
            at, direction, reverse = sorted(later)[-1]
            witnesses[at].append((slot, direction, reverse))

    name = 'sow_cold' if cold else ('sow_warm_dry' if dry_mode == 2 else ('sow_warm_late' if dry_mode == 1 else 'sow_warm'))
    if cold:
        lines.extend(['def cold_observe(due, slot, direction, reverse):',
                      '    if get_entity_type(direction) == DEAD:', '        move(direction)',
                      '        place_cold()', '        due[slot] = get_time() + ETA', '        move(reverse)',
                      '    elif due[slot] <= get_time():', '        due[slot] = NEVER', '', '',
                      'def cold_rejoin(due, prior, middle, direction, onward, reverse, witnesses):',
                      '    if get_entity_type(direction) == DEAD:', '        move(direction)', '        place_cold()',
                      '        due[prior] = get_time() + ETA', '        move(onward)',
                      '        if get_entity_type() == DEAD:', '            place_cold()',
                      '            due[middle] = get_time() + ETA', '        elif can_harvest():',
                      '            due[middle] = NEVER',
                      '        for slot, look, back in witnesses:', '            cold_observe(due, slot, look, back)',
                      '        move(reverse)', '    else:', '        if due[prior] <= get_time():',
                      '            due[prior] = NEVER', '        move(onward)', '', ''])
    lines.extend([f'def {name}():', '    global unc', '    unc = {}'])
    if cold:
        lines.append('    due = [' + ', '.join(['NEVER'] * CELLS) + ']')
    deadline = lambda slot: f'due[{slot}]' if cold else f'due_{slot}'
    place = 'place_cold' if cold else 'place_warm'

    plans = {}
    last_detour = {}
    for at, candidates in enumerate(witnesses):
        for candidate in candidates:
            prior, direction, reverse = candidate
            middle = rejoin(prior, at, reverse)
            if middle is not None:
                plans[at] = candidate, middle, moves[at]
        if at in plans:
            (prior, _, _), middle, _ = plans[at]
            last_detour[middle] = at
            for other, _, _ in links[middle]:
                if other < middle and other != prior:
                    last_detour[other] = at
    primary = {slot: at for at, row in enumerate(witnesses) for slot, _, _ in row}
    last_primary = {}
    immediate = set()
    if not cold:
        last_primary = {slot: at for slot, at in primary.items() if last_detour.get(slot, -1) < at}
        immediate = set(range(CELLS)) - (primary.keys() | last_detour.keys())
    zero_deadlines = set()
    # Warm locals use 0 for retired and -1 for a conservatively known elapsed deadline.
    retired = 'NEVER' if cold else '0'

    def retire_seen(slot, indent):
        value = deadline(slot)
        if slot in zero_deadlines:
            lines.append(f'{indent}{value} = {retired}')
        else:
            lines.extend([f'{indent}if {value} <= get_time():', f'{indent}    {value} = {retired}'])

    def set_replanted(slot, indent, final=False):
        value = 'get_time() + ETA'
        line = f'publish_{slot}({value})' if final else f'{deadline(slot)} = {value}'
        lines.append(f'{indent}{line}')

    def observe(slot, direction, reverse, indent, final=False, detour_place=None):
        value = deadline(slot)
        if cold:
            lines.append(f'{indent}cold_observe(due, {slot}, {direction}, {reverse})')
            return
        dplace = detour_place or place
        dstmt = 'plant(PUMPKIN)' if dplace == 'plant_only' else f'{dplace}()'
        lines.extend([f'{indent}if get_entity_type({direction}) == DEAD:', f'{indent}    move({direction})',
                      f'{indent}    {dstmt}'])
        set_replanted(slot, indent + '    ', final)
        lines.append(f'{indent}    move({reverse})')
        if final:
            if slot not in zero_deadlines:
                lines.extend([f'{indent}elif {value} > get_time():',
                              f'{indent}    publish_{slot}({value})'])
        elif slot in zero_deadlines:
            lines.extend([f'{indent}else:', f'{indent}    {value} = {retired}'])
        else:
            lines.extend([f'{indent}elif {value} <= get_time():', f'{indent}    {value} = {retired}'])
        zero_deadlines.discard(slot)

    for slot in range(CELLS):
        if dry_mode == 2 or (dry_mode == 1 and slot < CELLS - p['warm_cells']):
            current_place = 'plant_only'
        else:
            current_place = 'place_early' if not cold and slot < CELLS - p['warm_cells'] else place
        direct = 'get_time() + ETA'
        witness = primary.get(slot)
        if p['zero_due'] and witness is not None and (witness - slot) * 400 >= p['eta'] * 6075:
            direct = '0' if cold else '-1'
            if not cold:
                zero_deadlines.add(slot)
        lines.append('    plant(PUMPKIN)' if current_place == 'plant_only' else f'    {current_place}()')
        if slot in immediate:
            lines.append(f'    publish_{slot}({direct})')
        else:
            lines.append(f'    {deadline(slot)} = {direct}')
        detour_place = 'plant_only' if (not cold and (dry_mode == 2 or slot < p['detour_warm_start'])) else place
        dstmt = 'plant(PUMPKIN)' if detour_place == 'plant_only' else f'{detour_place}()'
        forward = plans.get(slot)
        for candidate in witnesses[slot]:
            if not forward or candidate != forward[0]:
                prior, direction, reverse = candidate
                observe(prior, direction, reverse, '    ', prior in last_primary, detour_place)
        if forward:
            (prior, direction, reverse), middle, onward = forward
            if cold:
                extras = [f'({other}, {look}, {back})' for other, look, back in links[middle]
                          if other < slot and other != prior and other < middle]
                visits = '(' + ','.join(extras) + (',' if extras else '') + ')'
                lines.append(f'    cold_rejoin(due, {prior}, {middle}, {direction}, {onward}, {reverse}, {visits})')
                continue
            final = prior in last_primary
            lines.extend([f'    if get_entity_type({direction}) == DEAD:', f'        move({direction})', f'        {dstmt}'])
            set_replanted(prior, '        ', final)
            lines.extend([f'        move({onward})',
                          '        if get_entity_type() == DEAD:', f'            {dstmt}',
                          f'            {deadline(middle)} = get_time() + ETA', '        elif can_harvest():',
                          f'            {deadline(middle)} = {retired}'])
            prior_is_zero = prior in zero_deadlines
            zero_deadlines.discard(prior)
            zero_deadlines.discard(middle)
            peers = [(other, look, back) for other, look, back in links[middle]
                     if other < slot and other != prior and other < middle]
            for peer in peers:
                other, look, back = peer
                observe(other, look, back, '        ', False, detour_place)
            lines.extend([f'        move({reverse})', '    else:'])
            if final:
                value = deadline(prior)
                if not prior_is_zero:
                    lines.extend([f'        if {value} > get_time():', f'            publish_{prior}({value})'])
            elif prior_is_zero:
                lines.append(f'        {deadline(prior)} = {retired}')
            else:
                retire_seen(prior, '        ')
            lines.append(f'        move({onward})')
        elif slot < CELLS - 1:
            lines.append(f'    move({moves[slot]})')
    for slot in range(CELLS):
        if slot in immediate or slot in last_primary:
            continue
        value = deadline(slot)
        check = f'{value} < NEVER' if cold else value
        lines.extend([f'    if {check}:', f'        publish_{slot}({value})'])
    lines.extend(['', ''])


def compile_ring():
    # The phase normally has only one or two ready cells. Give sparse masks more weight.
    sectors = [((i - 1) % 4 + 4, i, i + 4) for i in range(4)]
    widths = list(range(8))
    groups: list[tuple[int, ...]] = [(i,) for i in widths]
    groups.extend(tuple((i + j) % 4 + base for j in range(2)) for i in range(4) for base in (0, 4))
    groups += [tuple(range(0, 4)), tuple(range(4, 8)), tuple(widths)]
    flags = [sum(1 << mask for mask in range(256) if any(mask & (1 << bit) for bit in group))
             for group in groups]
    choice_masks = [0] * 5
    for mask in range(256):
        scores = [sum((mask >> i) & 1 for i in sector) for sector in sectors]
        candidates = [i for i in range(4) if scores[i] == max(scores)] if mask else [4]
        for winner in candidates:
            choice_masks[winner] |= 1 << mask
    weights = [2 ** (8 - mask.bit_count()) for mask in range(256)]
    universe = (1 << 256) - 1

    @lru_cache(None)
    def tree(active):
        for outcome, allowed in enumerate(choice_masks):
            if active & allowed == active:
                return 0, 1, -1 if outcome == 4 else outcome
        mass = 0
        rest = active
        while rest:
            low = rest & -rest
            mass += weights[low.bit_length() - 1]
            rest ^= low
        best = None
        for test_index, (group, accepts) in enumerate(zip(groups, flags)):
            matched = active & accepts
            if matched == active or not matched:
                continue
            yes = tree(matched)
            no = tree(active ^ matched)
            test_cost = 2 if test_index < 8 else 3
            cost = (mass * test_cost + yes[0] + no[0], 1 + yes[1] + no[1])
            if best is None or cost < best[:2]:
                best = (*cost, (group, yes[2], no[2]))
        assert best is not None
        return best

    root = tree(universe)[2]
    for mask in range(256):
        node = root
        while isinstance(node, tuple):
            group, yes, no = node
            node = yes if any(mask & (1 << bit) for bit in group) else no
        assert choice_masks[4 if node < 0 else node] & (1 << mask)
    return root


def emit_ring_tree(lines):
    lines.append('def ring_family(t, a0, a1, a2, a3, a4, a5, a6, a7, pos, d0, q0, d1, q1, d2, q2, d3, q3):')

    def emit(node, indent):
        if isinstance(node, int):
            if node < 0:
                lines.append(f'{indent}return choose(pos, t)')
            else:
                lines.extend([f'{indent}move(d{node})', f'{indent}return q{node}'])
            return
        test, yes, no = node
        if len(test) == 1:
            ready = f'a{test[0]}'
        else:
            ready = 'min(' + ', '.join(f'a{bit}' for bit in test) + ')'
        lines.append(f'{indent}if {ready} <= t:')
        emit(yes, indent + '    ')
        emit(no, indent)

    emit(compile_ring(), '    ')
    lines.extend(['', ''])


def emit_scans(lines, links, distance):
    emit_ring_tree(lines)
    for slot, neighbors in enumerate(links):
        lines += [f'def scan_{slot}(t):']
        for i, (other, direction, _) in enumerate(neighbors):
            lines += [f'    if get_entity_type({direction}) != PUMPKIN:']
            for later, look, _ in neighbors[i + 1:]:
                lines += [f'        if eta_{later} <= t:',
                          f'            if get_entity_type({look}) == PUMPKIN:',
                          f'                retire_{later}()']
            lines += [f'        return repair({other}, {direction})',
                      f'    if eta_{other} <= t:', f'        retire_{other}()']
        lines += [f'    if {slot} in unc:', f'        service({slot})']
        lines += ['    if not unc:']
        lines += [f'        return empty_next({slot})']
        ring = [other for other, gap in enumerate(distance[slot]) if gap == 2]
        axes = [links[step][i][0] for i, (step, _, _) in enumerate(neighbors)]
        diagonals = [links[step][(i + 1) % 4][0] for i, (step, _, _) in enumerate(neighbors)]
        roles = axes + diagonals
        assert set(roles) == set(ring)
        args = ', '.join(f'eta_{other}' for other in roles)
        exits = ', '.join(f'{direction}, {step}' for step, direction, _ in neighbors)
        lines += [f'    return ring_family(t, {args}, {slot}, {exits})', '', '']


def emit_dense(lines, order, count, ahead):
    hot = range(CELLS - 1, CELLS - count - 1, -1)
    lines.append('def first_ready(t, a, b, c, d, e, f, g, h):')
    lines.append('    if min(a, b, c, d, e, f, g, h) > t:')
    lines.append('        return -1')
    for i, arg in enumerate('abcdefg'):
        lines += [f'    if {arg} <= t:', f'        return {i}']
    lines += ['    return 7', '', '']
    for slot in hot:
        row = order[slot]
        lines.append(f'def dense_{slot}(pos, t):')
        lines.append(f'    u = {ahead}')
        for i in range(0, CELLS, 8):
            args = ', '.join(f'eta_{other}' for other in row[i:i + 8])
            lines += [f'    index = first_ready(u, {args})', '    if index >= 0:',
                      f'        return ORDER[{slot}][{i} + index]']
        lines += ['    return ordered_target(pos, t)', '', '']
    lines += ['DENSE = (' + ', '.join(f'dense_{i}' if i in hot else 'ordered_target' for i in range(CELLS)) + ')', '']


def generate(params, template):
    defaults = dict(
        eta=0.84,
        warm_cells=21,
        early_water=0.35,
        warm_water=0.55,
        waves=52,
        frontload=1,
        fertilizer=14,
        chain_threshold=93,
        dense_count=12,
        lookahead=0.1,
        unguarded_warm=True,
        zero_due=True,
        time='未取得',
        quota_curve=1,
        early_period=1,
        init_dry=0,
        detour_warm_start=0,
    )
    if template is not None or set(params) - defaults.keys():
        raise ValueError('南瓜生成器仅接受已知的配方参数')
    p = defaults | params
    if (not 0.80 <= p['eta'] <= 0.90 or not 0 <= p['warm_cells'] <= CELLS
            or not 0 <= p['fertilizer'] <= CELLS or not 0 <= p['dense_count'] <= CELLS):
        raise ValueError('南瓜配方的回访时刻或尾段范围越界')
    cells, _ = spiral()
    cells = [(x, -y % SIZE) for x, y in cells]
    indices, links, distance, hops = geometry(cells)
    moves = [next(d for cell, d, _ in links[i] if cell == i + 1) for i in range(CELLS - 1)]
    waves = p['waves']
    infection_limit = (waves * YIELD - TARGET) // 1536
    if waves not in (51, 52):
        raise ValueError('单机南瓜仅支持 51 或 52 波次')
    # Release the budget earlier in sparse waves, while keeping the final yield above TARGET.
    quota = [min(infection_limit, 5 + p['frontload'] + ((infection_limit - 5) * wave // (waves - 1)
                 if p['quota_curve'] == 1 else int((infection_limit - 5) * (wave / (waves - 1)) ** p['quota_curve'])))
             for wave in range(waves)]
    quota[-1] = infection_limit
    # 28-step stride-3 closed dominating cycle (rows y=0, 3, 6 with 2-cell bridges) covers all 64 cells.
    dom_cycle = [
        (0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0),
        (6, 1), (6, 2),
        (6, 3), (5, 3), (4, 3), (3, 3), (2, 3), (1, 3), (0, 3),
        (0, 4), (0, 5),
        (0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6),
        (7, 7), (7, 0),
    ]
    cycle_slots = [indices[point] for point in dom_cycle]
    covered = set()
    cycle_next = {}
    for i, a in enumerate(cycle_slots):
        b = cycle_slots[(i + 1) % len(cycle_slots)]
        assert distance[a][b] == 1
        cycle_next[a] = b
        covered.add(a)
        for nb, _, _ in links[a]:
            covered.add(nb)
    assert len(covered) == CELLS
    loop = [''] * CELLS
    for a in range(CELLS):
        b = cycle_next[a] if a in cycle_next else next(nb for nb, _, _ in links[a] if nb in cycle_next)
        direction, step = hops[a][b]
        assert step == b
        loop[a] = f'({direction}, {step})'
    edges, towards = [], []
    for y in range(SIZE):
        for x in range(SIZE):
            steps = (x, SIZE - 1 - x, y, SIZE - 1 - y)
            d = ('West', 'East', 'South', 'North')[steps.index(min(steps))]
            edges.append(d if min(steps) == 0 else 'None')
            towards.append(d)
    lines = ["from __builtins__ import *", f"# 完整轮时间：{p['time']}。", '']
    lines += dedent(f'''
        def lb_pumpkins_single():
            global cap
            global spent
            global repairs
            global wave
            global tried_edge
            set_world_size(8)
            clear()
            spent = 0
            repairs = 0
            wave = 0
            while num_items(Items.Pumpkin) < {TARGET}:
                cap = QUOTA[wave]
                tried_edge = False
                if not wave:
                    sow_cold()
                elif wave <= {p['init_dry']}:
                    sow_warm_dry()
                elif not wave % {p['early_period']}:
                    sow_warm()
                else:
                    sow_warm_late()
                finish()
                wave += 1
    ''').strip('\n').splitlines()
    lines += ['', '', f'ETA = {p["eta"]}', f'NEVER = {UNTRACKED}', f'QUOTA = {tuple(quota)}',
              'PUMPKIN = Entities.Pumpkin', 'DEAD = Entities.Dead_Pumpkin', 'unc = {}',
              f'SEAM = ({", ".join(edges)})', f'BORDER = ({", ".join(towards)})', '']
    lines += emit_tuple('WALK', loop)
    lines += emit_tuple('STEPS', ['(' + ', '.join(f'({d}, {j})' for j, d, _ in row) + ')' for row in links])
    # The slot is the sowing index. A step always outweighs the slot tie-break.
    costs = [[CELLS * gap + slot for slot, gap in enumerate(row)] for row in distance]
    order = [sorted(range(CELLS), key=row.__getitem__) for row in costs]
    lines += emit_tuple('ORDER', [repr(tuple(row)) for row in order])
    lines += emit_tuple('FIRST', [repr(tuple(next(k for k, (_, d, _) in enumerate(links[i]) if d == direction)
                                            for direction, _ in row)) for i, row in enumerate(hops)])
    for slot in range(CELLS):
        lines += [f'eta_{slot} = NEVER',
                  f'def publish_{slot}(value):', f'    global eta_{slot}', f'    eta_{slot} = value',
                  f'    unc[{slot}] = value', f'def retire_{slot}():', f'    global eta_{slot}',
                  f'    eta_{slot} = NEVER', f'    unc.pop({slot})', '']
    for name, fn in [('PUBLISH', 'publish'), ('RETIRE', 'retire')]:
        lines += [f'{name} = (' + ', '.join(f'{fn}_{i}' for i in range(CELLS)) + ')', '']
    lines += dedent('''
        def place_cold():
            if get_ground_type() != Grounds.Soil:
                till()
            wet(0.55)
            plant(PUMPKIN)
    ''').strip('\n').splitlines() + ['', '']
    lines += dedent(f'''
        def wet(threshold):
            if get_water() < threshold:
                stock = num_items(Items.Water)
                if stock >= 4:
                    use_item(Items.Water, 4)
                elif stock > 0:
                    use_item(Items.Water, stock)  # ty: ignore[invalid-argument-type]  水箱库存按整箱增减。

        def place_early():
            wet({p['early_water']})
            plant(PUMPKIN)

        def place_warm():
            wet({p['warm_water']})
            plant(PUMPKIN)

        def force(slot):
            global spent
            paid = False
            while True:
                if can_harvest():
                    if paid:
                        spent += 1
                    RETIRE[slot]()
                    return
                if get_entity_type() == DEAD:
                    place_warm()
                    PUBLISH[slot](get_time() + ETA)
                    paid = False
                if spent >= cap:
                    break
                if not use_item(Items.Fertilizer, 1):
                    break
                paid = True
            if paid:
                spent += 1

        def service(slot):
            if can_harvest():
                RETIRE[slot]()
            elif get_entity_type() == DEAD:
                resow(slot)
            elif spent < cap:
                if len(unc) <= {p['fertilizer']}:
                    force(slot)

        def resow(slot, accelerate=True):
            global repairs
            place_warm()
            PUBLISH[slot](get_time() + ETA)
            if wave < 12:
                repairs += 1
            if accelerate:
                if spent < cap:
                    if len(unc) <= {p['fertilizer']}:
                        force(slot)

        def repair(slot, direction):
            move(direction)
            resow(slot, False)
            if len(unc) <= {p['fertilizer']}:
                if wave >= 12:
                    if repairs >= {p['chain_threshold']}:
                        if len(unc) > 2:
                            for direction, other in STEPS[slot]:
                                if other in unc:
                                    if get_entity_type(direction) == DEAD:
                                        move(direction)
                                        resow(other)
                                        return other
                if spent < cap:
                    force(slot)
            return slot
    ''').strip('\n').splitlines()
    if p['unguarded_warm']:
        for i in range(lines.index('def force(slot):'), len(lines)):
            if lines[i].strip() == 'place_warm()':
                lines[i] = lines[i].replace('place_warm()', 'place_repair()')
        start = lines.index('def force(slot):')
        lines[start:start] = [
            'def set_cold_repair():',
            '    global place_repair',
            '    def place_repair():',
            '        place_cold()',
            '',
            'def set_warm_repair():',
            '    global place_repair',
            '    def place_repair():',
            f'        if get_water() < {p["warm_water"]}:',
            '            use_item(Items.Water, 4)',
            '        plant(PUMPKIN)',
            '',
            'def place_repair():',
            '    place_cold()',
            '',
            '',
        ]
        for name, threshold in [('early', p['early_water']), ('warm', p['warm_water'])]:
            start = lines.index(f'def place_{name}():') + 1
            lines[start:start + 1] = [f'    if get_water() < {threshold}:', '        use_item(Items.Water, 4)']
        start = lines.index('    wave = 0') + 1
        lines.insert(start, '    set_cold_repair()')
        at = lines.index('        wave += 1') + 1
        lines[at:at] = ['        if wave == 1:', '            set_warm_repair()']
    lines += ['', '']
    ahead = f't + {p["lookahead"]}' if p['lookahead'] else 't'
    lines += emit_tuple('DIST', [repr(tuple(row)) for row in costs])
    lines += dedent(f'''
        def choose(pos, t):
            count = len(unc)
            if count == 1:
                for nearest in unc:
                    break
            elif count <= 6:
                nearest = nearest_active(pos, t)
            else:
                nearest = ordered_target(pos, t)
            if nearest < 0:
                return pos
            if nearest == pos:
                direction, step = WALK[pos]
            else:
                direction, step = STEPS[pos][FIRST[pos][nearest]]
            move(direction)
            return step

        def nearest_active(pos, t):
            cutoff = {ahead}
            row = DIST[pos]
            best = 10000
            nearest = -1
            for other in unc:
                rank = row[other]
                if unc[other] > cutoff:
                    rank += 1000
                if rank < best:
                    best = rank
                    nearest = other
            return nearest
    ''').strip('\n').splitlines()
    lines += ['', '']
    lines += dedent(f'''
        def ordered_target(pos, t):
            cutoff = {ahead}
            nearest = -1
            for other in ORDER[pos]:
                if other not in unc:
                    continue
                if nearest < 0:
                    nearest = other
                if unc[other] <= cutoff:
                    nearest = other
                    break
    ''').strip('\n').splitlines()
    lines.append('    return nearest')
    if p['dense_count']:
        at = lines.index('        nearest = ordered_target(pos, t)')
        lines[at] = '        nearest = DENSE[pos](pos, t)'
        lines.extend(['', ''])
        emit_dense(lines, order, p['dense_count'], ahead)
    lines += ['', '']
    lines += dedent(f'''
        def empty_next(pos):
            if not tried_edge:
                direction = BORDER[get_pos_x() + 8 * get_pos_y()]
                if direction == East:
                    d, step = STEPS[pos][0]
                elif direction == North:
                    d, step = STEPS[pos][1]
                elif direction == West:
                    d, step = STEPS[pos][2]
                else:
                    d, step = STEPS[pos][3]
            else:
                d, step = WALK[pos]
            move(d)
            return step

        def finish():
            global tried_edge
            global unc
            pos = 63
            origin_x = (get_pos_x() - {cells[-1][0]}) % 8
            origin_y = (get_pos_y() - {cells[-1][1]}) % 8
            edges = EDGE_TABLE[origin_x + 8 * origin_y]
            while True:
                direction = edges[pos]
                if direction:
                    key = measure()
                    if key:
                        if key == measure(direction):
                            if can_harvest():
                                harvest()
                                for slot in unc:
                                    RESET[slot]()
                                unc = {{}}
                                return
                    if not unc:
    ''').splitlines()
    lines += ['                tried_edge = True', '        pos = SCAN[pos](get_time())']
    lines += ['', '']
    for slot in range(CELLS):
        lines += [f'def reset_{slot}():', f'    global eta_{slot}', f'    eta_{slot} = NEVER', '']
    lines += ['RESET = (' + ', '.join(f'reset_{i}' for i in range(CELLS)) + ')', '', '']
    emit_scans(lines, links, distance)
    lines += ['SCAN = (' + ', '.join(f'scan_{i}' for i in range(CELLS)) + ')', '', '']
    emit_forward_sowing(lines, links, moves, p, cold=True)
    emit_forward_sowing(lines, links, moves, p)
    if p['early_period'] > 1:
        emit_forward_sowing(lines, links, moves, p, dry_mode=1)
    if p['init_dry'] > 0:
        emit_forward_sowing(lines, links, moves, p, dry_mode=2)
    table = []
    for y in range(SIZE):
        for x in range(SIZE):
            row = [((x + dx) % SIZE) + SIZE * ((y + dy) % SIZE) for dx, dy in cells]
            table.append('(' + ', '.join(edges[i] for i in row) + ')')
    lines += emit_tuple('EDGE_TABLE', table)
    lines += ['if __name__ == "__main__":', '    lb_pumpkins_single()']
    source = '\n'.join(lines) + '\n'
    if sum(1 for _ in ast.walk(ast.parse(source))) >= 100_000:
        raise ValueError('单机南瓜生成物须低于 100,000 个 AST 节点')
    return source
