"""Generate the single-drone pumpkin spiral, local dispatch and infection budget."""
import ast
from functools import lru_cache
from textwrap import dedent

SIZE = 8
CELLS = SIZE * SIZE
WAVES = 52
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


def emit_forward_sowing(lines, links, moves, p, cold=False):
    # Delay publishing until each observation path has merged back into the spiral.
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
            at, direction, reverse = max(later)
            witnesses[at].append((slot, direction, reverse))

    name = 'sow_cold' if cold else 'sow_warm'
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

    def observe(slot, direction, reverse, indent):
        value = deadline(slot)
        if cold:
            lines.append(f'{indent}cold_observe(due, {slot}, {direction}, {reverse})')
            return
        lines.extend([f'{indent}if get_entity_type({direction}) == DEAD:', f'{indent}    move({direction})',
                      f'{indent}    {place}()', f'{indent}    {value} = get_time() + ETA',
                      f'{indent}    move({reverse})', f'{indent}elif {value} <= get_time():',
                      f'{indent}    {value} = NEVER'])

    for slot in range(CELLS):
        current_place = 'place_early' if not cold and slot < CELLS - p['warm_cells'] else place
        direct = 'get_time() + ETA'
        scheduled = [at for at, checks in enumerate(witnesses) if any(q == slot for q, _, _ in checks)]
        if p['zero_due'] and scheduled and (scheduled[0] - slot) * 400 >= p['eta'] * 6075:
            direct = '0'
        lines.extend([f'    {current_place}()', f'    {deadline(slot)} = {direct}'])
        forward = None
        if slot + 1 < CELLS:
            onward = moves[slot]
            for candidate in witnesses[slot]:
                prior, direction, reverse = candidate
                middle = rejoin(prior, slot, reverse)
                if middle is not None:
                    forward = candidate, middle, onward
        for candidate in witnesses[slot]:
            if not forward or candidate != forward[0]:
                prior, direction, reverse = candidate
                observe(prior, direction, reverse, '    ')
        if forward:
            (prior, direction, reverse), middle, onward = forward
            if cold:
                extras = [f'({other}, {look}, {back})' for other, look, back in links[middle]
                          if other < slot and other != prior and other < middle]
                visits = '(' + ','.join(extras) + (',' if extras else '') + ')'
                lines.append(f'    cold_rejoin(due, {prior}, {middle}, {direction}, {onward}, {reverse}, {visits})')
                continue
            lines.extend([f'    if get_entity_type({direction}) == DEAD:', f'        move({direction})',
                          f'        {place}()', f'        {deadline(prior)} = get_time() + ETA', f'        move({onward})',
                          '        if get_entity_type() == DEAD:', f'            {place}()',
                          f'            {deadline(middle)} = get_time() + ETA', '        elif can_harvest():',
                          f'            {deadline(middle)} = NEVER'])
            peers = [(other, look, back) for other, look, back in links[middle]
                     if other < slot and other != prior and other < middle]
            for peer in peers:
                other, look, back = peer
                observe(other, look, back, '        ')
            lines.extend([f'        move({reverse})', '    else:', f'        if {deadline(prior)} <= get_time():',
                          f'            {deadline(prior)} = NEVER', f'        move({onward})'])
        elif slot < CELLS - 1:
            lines.append(f'    move({moves[slot]})')
    for slot in range(CELLS):
        value = deadline(slot)
        lines.extend([f'    if {value} < NEVER:', f'        publish_{slot}({value})'])
    lines.extend(['', ''])


def compile_ring():
    # Four axes followed by the diagonals between successive axes.
    sectors = [((i - 1) % 4 + 4, i, i + 4) for i in range(4)]
    labels = []
    for mask in range(256):
        coverage = [sum((mask >> bit) & 1 for bit in sector) for sector in sectors]
        labels.append(coverage.index(max(coverage)) if mask else -1)

    @lru_cache(None)
    def tree(known, bits):
        masks = [mask for mask in range(256) if mask & known == bits]
        if len({labels[mask] for mask in masks}) == 1:
            return 0, 1, labels[masks[0]]
        best = None
        for bit in range(8):
            flag = 1 << bit
            if known & flag:
                continue
            yes = tree(known | flag, bits | flag)
            no = tree(known | flag, bits)
            cost = (len(masks) + yes[0] + no[0], 1 + yes[1] + no[1])
            if best is None or cost < best[:2]:
                best = (*cost, (bit, yes[2], no[2]))
        assert best is not None
        return best

    root = tree(0, 0)[2]
    for mask, expected in enumerate(labels):
        node = root
        while isinstance(node, tuple):
            bit, yes, no = node
            node = yes if mask & (1 << bit) else no
        assert node == expected
    return root


def emit_ring_tree(lines):
    lines.append('def ring_family(t, a0, a1, a2, a3, a4, a5, a6, a7):')

    def emit(node, indent):
        if isinstance(node, int):
            lines.append(f'{indent}return {node}')
            return
        bit, yes, no = node
        lines.append(f'{indent}if a{bit} <= t:')
        emit(yes, indent + '    ')
        emit(no, indent)

    emit(compile_ring(), '    ')
    lines.extend(['', ''])


def emit_scans(lines, links, distance):
    emit_ring_tree(lines)
    for slot, neighbors in enumerate(links):
        lines += [f'def scan_{slot}(t):']
        for other, direction, _ in neighbors:
            lines += [f'    if get_entity_type({direction}) != PUMPKIN:',
                      f'        return repair({other}, {direction})',
                      f'    if eta_{other} <= t:', f'        retire_{other}()']
        lines += [f'    if {slot} in unc:', f'        service({slot})']
        lines += ['    if not unc:', f'        return empty_next({slot})']
        ring = [other for other, gap in enumerate(distance[slot]) if gap == 2]
        axes = [links[step][i][0] for i, (step, _, _) in enumerate(neighbors)]
        diagonals = [links[step][(i + 1) % 4][0] for i, (step, _, _) in enumerate(neighbors)]
        roles = axes + diagonals
        assert set(roles) == set(ring)
        args = ', '.join(f'eta_{other}' for other in roles)
        lines += [f'    sector = ring_family(t, {args})', '    if sector >= 0:',
                  f'        direction, step = STEPS[{slot}][sector]', '        move(direction)', '        return step',
                  f'    return choose({slot}, t)', '', '']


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
    defaults = dict(eta=0.84, warm_cells=21, fertilizer=14, chain_threshold=93,
                    frontload=1, dense_count=12, early_water=0.35, warm_water=0.55,
                    time='未取得', waves=52, lookahead=0.1, unguarded_warm=True, zero_due=True)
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
    quota = [min(infection_limit, 5 + p['frontload'] + (infection_limit - 5) * wave // (waves - 1))
             for wave in range(waves)]
    ring = [(x, y) for y in range(SIZE)
            for x in (range(SIZE) if y % 2 == 0 else range(SIZE - 1, -1, -1))]
    loop = [''] * CELLS
    for source, target in zip(ring, ring[1:] + ring[:1]):
        a, b = indices[source], indices[target]
        assert distance[a][b] == 1
        direction, step = hops[a][b]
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
                if wave == 0:
                    sow_cold()
                else:
                    sow_warm()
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
        lines += [f'eta_{slot} = NEVER', f'def due_{slot}():', f'    return eta_{slot}',
                  f'def publish_{slot}(value):', f'    global eta_{slot}', f'    eta_{slot} = value',
                  f'    unc[{slot}] = True', f'def retire_{slot}():', f'    global eta_{slot}',
                  f'    eta_{slot} = NEVER', f'    unc.pop({slot})', '']
    for name, fn in [('DUE', 'due'), ('PUBLISH', 'publish'), ('RETIRE', 'retire')]:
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
                n = 1
                if get_water() < 0.50:
                    n = 2
                if spent >= cap or num_items(Items.Fertilizer) < n:
                    break
                if not use_item(Items.Fertilizer, n):
                    break
                paid = True
            if paid:
                spent += 1

        def service(slot):
            if can_harvest():
                RETIRE[slot]()
            elif get_entity_type() == DEAD:
                resow(slot)
            elif spent < cap and len(unc) <= {p['fertilizer']}:
                force(slot)

        def resow(slot, accelerate=True):
            global repairs
            place_warm()
            PUBLISH[slot](get_time() + ETA)
            if wave < 12:
                repairs += 1
            if accelerate and spent < cap and len(unc) <= {p['fertilizer']}:
                force(slot)

        def repair(slot, direction):
            move(direction)
            resow(slot, False)
            if len(unc) <= {p['fertilizer']}:
                if wave >= 12 and repairs >= {p['chain_threshold']} and len(unc) > 2:
                    for direction, other in STEPS[slot]:
                        if other in unc and get_entity_type(direction) == DEAD:
                            move(direction)
                            resow(other)
                            return other
                force(slot)
            return slot
    ''').strip('\n').splitlines()
    if p['unguarded_warm']:
        for i in range(lines.index('def force(slot):'), len(lines)):
            if lines[i].strip() == 'place_warm()':
                lines[i] = lines[i].replace('place_warm()', 'place_repair()')
        start = lines.index('def force(slot):')
        lines[start:start] = ['def place_repair():', '    if wave == 0:', '        place_cold()',
                              '    else:', '        place_warm()', '', '']
        for name, threshold in [('early', p['early_water']), ('warm', p['warm_water'])]:
            start = lines.index(f'def place_{name}():') + 1
            lines[start:start + 1] = [f'    if get_water() < {threshold}:', '        use_item(Items.Water, 4)']
    lines += ['', '']
    ahead = f't + {p["lookahead"]}' if p['lookahead'] else 't'
    lines += emit_tuple('DIST', [repr(tuple(row)) for row in costs])
    lines += dedent(f'''
        def choose(pos, t):
            if len(unc) <= 6:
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
            row = DIST[pos]
            best = 10000
            nearest = -1
            for other in unc:
                rank = row[other]
                if DUE[other]() > {ahead}:
                    rank += 1000
                if rank < best or (rank == best and other < nearest):
                    best = rank
                    nearest = other
            return nearest
    ''').strip('\n').splitlines()
    lines += ['', '']
    lines += dedent(f'''
        def ordered_target(pos, t):
            nearest = -1
            row = FIRST[pos]
            for other in ORDER[pos]:
                if other not in unc:
                    continue
                if nearest < 0:
                    nearest = other
                if DUE[other]() <= {ahead}:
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
    lines += dedent('''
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
            while True:
                direction = SEAM[get_pos_x() + 8 * get_pos_y()]
                if direction != None:
                    key = measure()
                    if key != None and key == measure(direction) and can_harvest():
                        harvest()
                        for slot in unc:
                            RESET[slot]()
                        unc = {}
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
    lines[lines.index('    pos = 63') + 1:lines.index('    pos = 63') + 1] = [
        f'    origin_x = (get_pos_x() - {cells[-1][0]}) % 8',
        f'    origin_y = (get_pos_y() - {cells[-1][1]}) % 8',
        '    edges, borders = EDGE_TABLE[origin_x + 8 * origin_y]']
    lines[lines.index('        direction = SEAM[get_pos_x() + 8 * get_pos_y()]')] = '        direction = edges[pos]'
    lines[lines.index('    if not tried_edge:') + 1] = '        direction = borders[pos]'
    lines[lines.index('def empty_next(pos):')] = 'def empty_next(pos, borders):'
    for i, line in enumerate(lines):
        if 'return empty_next(' in line or 'def scan_' in line or 'pos = SCAN[pos]' in line:
            lines[i] = line[:line.rindex(')')] + ', borders' + line[line.rindex(')'):]
    table = []
    for y in range(SIZE):
        for x in range(SIZE):
            row = [((x + dx) % SIZE) + SIZE * ((y + dy) % SIZE) for dx, dy in cells]
            table.append('((' + ', '.join(edges[i] for i in row) + '), ('
                         + ', '.join(towards[i] for i in row) + '))')
    lines += emit_tuple('EDGE_TABLE', table)
    lines += ['if __name__ == "__main__":', '    lb_pumpkins_single()']
    source = '\n'.join(lines) + '\n'
    if sum(1 for _ in ast.walk(ast.parse(source))) >= 100_000:
        raise ValueError('单机南瓜生成物须低于 100,000 个 AST 节点')
    return source
