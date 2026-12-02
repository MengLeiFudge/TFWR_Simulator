"""Generate the single-drone pumpkin spiral, local dispatch and infection budget."""
import ast
from itertools import combinations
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


def emit_sowing(lines, links, moves, p, cold=False):
    """Schedule one later path observation before publishing a slot."""
    witnesses = {}
    for slot, neighbors in enumerate(links):
        if slot >= CELLS - p['tail_cells']:
            continue
        later = sorted((other, back, direction) for other, direction, back in neighbors if other > slot)
        if later:
            after_gap = [item for item in later if item[0] - slot >= p['witness_gap']]
            other, direction, back = after_gap[0] if p['witness_gap'] and after_gap else later[-1]
            witnesses[slot] = (other, direction, back)
    checks = [[] for _ in range(CELLS)]
    for slot, (witness, direction, back) in witnesses.items():
        checks[witness].append((slot, direction, back))
    name = 'sow_cold' if cold else 'sow_warm'
    lines += [f'def {name}():', '    global unc',
              '    unc = {' + ', '.join(f'{i}: True' for i in range(CELLS) if i not in witnesses) + '}']
    for slot in range(CELLS):
        early = not cold and slot < CELLS - p['warm_cells']
        if p['dry_gap'] and slot in witnesses:
            early = early and witnesses[slot][0] - slot >= p['dry_gap']
        if p['warm_window'] and slot in witnesses:
            early = not cold and witnesses[slot][0] - slot >= p['warm_window']
        if cold:
            lines.append('    till()')
        place = 'place_cold' if cold else ('place_early' if early else 'place_warm')
        lines += [f'    {place}()', f'    due_{slot} = get_time() + ETA']
        if slot not in witnesses:
            lines.append(f'    publish_{slot}(due_{slot})')
        for prior, direction, back in checks[slot]:
            lines += [f'    if get_entity_type({direction}) == DEAD:', f'        move({direction})',
                      f'        {"place_cold" if cold else "place_warm"}()', f'        publish_{prior}(get_time() + ETA)']
            if p['early_force'] and slot >= CELLS - p['early_force']:
                lines += ['        if spent < cap and num_items(Items.Fertilizer) > 3:', f'            force({prior})']
            if p['sow_peek']:
                # This look is free of movement. A known late-dead tile must stay in the queue.
                for other, look, _ in links[prior]:
                    if other < slot and other != prior and other in witnesses and witnesses[other][0] < slot:
                        lines.append(f'        if get_entity_type({look}) == DEAD:')
                        if p['sow_chain']:
                            reverse = next(d for cell, d, _ in links[other] if cell == prior)
                            lines += [f'            move({look})', f'            {"place_cold" if cold else "place_warm"}()',
                                      f'            publish_{other}(get_time() + ETA)', f'            move({reverse})']
                        else:
                            lines.append(f'            publish_{other}(0)')
            lines += [f'        move({back})', f'    elif due_{prior} > get_time():', f'        publish_{prior}(due_{prior})']
        if slot < CELLS - 1:
            lines.append(f'    move({moves[slot]})')
    lines += ['', '']


def emit_scans(lines, links, distance, hops, p):
    deadline = f't + {p["ring_ahead"]}' if p['ring_ahead'] else 't'
    for slot, neighbors in enumerate(links):
        lines += [f'def scan_{slot}(t):']
        if p['service_first']:
            lines += [f'    if {slot} in unc:', f'        service({slot})']
        for other, direction, _ in neighbors:
            lines += [f'    if get_entity_type({direction}) != PUMPKIN:',
                      f'        return repair({other}, {direction})',
                      f'    if eta_{other} <= t:', f'        retire_{other}()']
        if not p['service_first']:
            lines += [f'    if {slot} in unc:', f'        service({slot})']
        lines += ['    if not unc:', f'        return empty_next({slot})']
        ring = [other for other, gap in enumerate(distance[slot]) if gap == 2]
        if p['coverage']:
            lines += [f'    return ring_family_{slot}({deadline})', '', '']
            continue
        for other in ring:
            direction, step = hops[slot][other]
            lines.append(f'    if eta_{other} <= {deadline}:')
            if p['diagonal_look']:
                alternatives = [(j, d) for j, d, _ in neighbors if j != step and distance[j][other] == 1]
                if alternatives:
                    alternate, via = alternatives[0]
                    lines += [f'        if eta_{alternate} < eta_{step}:',
                              f'            move({via})', f'            return {alternate}']
            lines += [f'        move({direction})', f'        return {step}']
        lines += [f'    return choose({slot}, t)', '', '']


def finish_ring_family(lines, links, distance, hops):
    for slot, neighbors in enumerate(links):
        ring = [cell for cell, gap in enumerate(distance[slot]) if gap == 2]
        sectors = [(step, direction, [cell for cell in ring if distance[step][cell] == 1])
                   for step, direction, _ in neighbors]
        lines.append(f'def ring_family_{slot}(t):')
        for threshold in (3, 2):
            for step, direction, sector in sectors:
                checks = [' and '.join(f'eta_{cell} <= t' for cell in subset)
                          for subset in combinations(sector, threshold)]
                lines += ['    if ' + ' or '.join(checks) + ':', f'        move({direction})', f'        return {step}']
        for cell in ring:
            direction, step = hops[slot][cell]
            lines += [f'    if eta_{cell} <= t:', f'        move({direction})', f'        return {step}']
        lines += [f'    return choose({slot}, t)', '', '']


def generate(params, template):
    defaults = dict(eta=0.84, warm_cells=18, fertilizer=14, adaptive=False, chain_threshold=93,
                    sow_peek=True, time='未取得', telemetry=False, witness_gap=0,
                    ring_ahead=0, active_choose=False, tail_cells=14, edge_wait=0,
                    diagonal_look=False, ready_penalty=12, grouped=False, cold_scan=False,
                    sow_chain=False, dry_gap=0, indexed_edge=False, inline_water=False,
                    lookahead=0, coverage=False, frontload=0, early_force=0,
                    warm_water=0.55, early_water=0.35, force_units=2, waves=WAVES,
                    service_first=False, stationary=False, fresh_only=False, warm_window=0,
                    pulse_force=0, pattern='spiral', wait_weight=0)
    if template is not None or set(params) - defaults.keys():
        raise ValueError('南瓜生成器仅接受已知的配方参数')
    p = defaults | params
    if (not 0.80 <= p['eta'] <= 0.90 or not 0 <= p['warm_cells'] <= CELLS
            or not 1 <= p['tail_cells'] <= CELLS or not 0 <= p['fertilizer'] <= CELLS):
        raise ValueError('南瓜配方的回访时刻或尾段范围越界')
    cells, _ = spiral()
    if p['pattern'] == 'transpose':
        cells = [(y, x) for x, y in cells]
    elif p['pattern'] == 'lanes':
        cells = [(x, y) for y in range(SIZE)
                 for x in (range(SIZE) if y % 2 == 0 else range(SIZE - 1, -1, -1))]
    elif p['pattern'] == 'outside':
        start_x, start_y = cells[-1]
        cells = [((x - start_x) % SIZE, (y - start_y) % SIZE) for x, y in reversed(cells)]
    elif p['pattern'] != 'spiral':
        raise ValueError('未知南瓜播种路线')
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
    if p['telemetry']:
        lines.append('    quick_print("waves", wave, "infected", spent, "early repairs", repairs)')
    lines += ['', '', f'ETA = {p["eta"]}', f'NEVER = {UNTRACKED}', f'QUOTA = {tuple(quota)}',
              'PUMPKIN = Entities.Pumpkin', 'DEAD = Entities.Dead_Pumpkin', 'unc = {}',
              f'SEAM = ({", ".join(edges)})', f'BORDER = ({", ".join(towards)})', '']
    lines += emit_tuple('WALK', loop)
    lines += emit_tuple('STEPS', ['(' + ', '.join(f'({d}, {j})' for j, d, _ in row) + ')' for row in links])
    # Compact lookup for the occasional target outside the scalar two-step ring.
    order = [sorted((j for j in range(CELLS) if j != i), key=row.__getitem__)
             for i, row in enumerate(distance)]
    lines += emit_tuple('ORDER', [repr(tuple(row)) for row in order])
    if p['grouped']:
        groups = [row + [row[-1]] for row in order]
        lines += emit_tuple('GROUPS', [repr(tuple(tuple(row[i:i + 16]) for i in range(0, CELLS, 16)))
                                       for row in groups])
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
                    n = {p['force_units']}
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
            elif spent < cap and len(unc) <= {0 if p['fresh_only'] else p['fertilizer']}:
                force(slot)

        def resow(slot):
            global repairs
            place_warm()
            PUBLISH[slot](get_time() + ETA)
            if wave < 12:
                repairs += 1
            if spent < cap and len(unc) <= {p['fertilizer']}:
                force(slot)

        def repair(slot, direction):
            move(direction)
            resow(slot)
    ''').strip('\n').splitlines()
    if p['inline_water']:
        for name, threshold in [('early', p['early_water']), ('warm', p['warm_water'])]:
            start = lines.index(f'def place_{name}():') + 1
            lines[start:start + 1] = [f'    if get_water() < {threshold}:', '        stock = num_items(Items.Water)',
                                     '        if stock >= 4:', '            use_item(Items.Water, 4)',
                                     '        elif stock > 0:',
                                     '            use_item(Items.Water, stock)  # ty: ignore[invalid-argument-type]']
    if p['adaptive']:
        lines += [
            f'    if wave >= 12 and repairs >= {p["chain_threshold"]} and len(unc) <= {p["fertilizer"]}:',
            '        for direction, other in STEPS[slot]:', '            if get_entity_type(direction) == DEAD:',
            '                move(direction)', '                resow(other)', '                return other']
    if p['pulse_force']:
        start = lines.index('    if spent < cap and len(unc) <= ' + str(p['fertilizer']) + ':')
        lines[start] = f'    if spent < cap and len(unc) <= {p["fertilizer"]} and (len(unc) <= 3 or num_items(Items.Fertilizer) > {p["pulse_force"]}):'
    lines += ['    return slot', '', '']
    ahead = f't + {p["lookahead"]}' if p['lookahead'] else 't'
    if p['active_choose']:
        wait_near = ''
        if p['stationary']:
            wait_near = '\n                if DIST[pos][nearest] == 1 and DUE[nearest]() > t and spent >= cap:\n                    return pos'
        time_penalty = ''
        if p['wait_weight']:
            time_penalty = f'\n                            rank += (DUE[other]() - t) * {p["wait_weight"]}'
        lines += emit_tuple('DIST', [repr(tuple(row)) for row in distance])
        lines += dedent(f'''
            def choose(pos, t):
                if len(unc) <= 6:
                    nearest = nearest_active(pos, t)
                else:
                    nearest = ordered_target(pos, t)
                if nearest < 0:
                    return pos{wait_near}
                direction, step = STEPS[pos][FIRST[pos][nearest]]
                move(direction)
                return step

            def nearest_active(pos, t):
                row = DIST[pos]
                best = 10000
                nearest = -1
                for other in unc:
                    if other != pos:
                        rank = row[other]
                        if DUE[other]() > {ahead}:
                            rank += {p['ready_penalty']}{time_penalty}
                        if rank < best or (rank == best and other < nearest):
                            best = rank
                            nearest = other
                return nearest
        ''').strip('\n').splitlines()
        lines += ['', '']
        selector = 'ordered_target'
    else:
        selector = 'choose'
    if p['grouped']:
        args = ', '.join(f'cell{i}' for i in range(16))
        lines += [f'def first_ready(t, {args}):']
        for i in range(16):
            lines += [f'    if DUE[cell{i}]() <= {ahead}:', f'        return cell{i}']
        lines += ['    return -1', '', '', f'def {selector}(pos, t):',
                  '    row = FIRST[pos]', '    nearest = -1', '    for group in GROUPS[pos]:',
                  f'        {args} = group', f'        nearest = first_ready(t, {args})',
                  '        if nearest >= 0:', '            break', '    if nearest < 0:',
                  '        for cell in ORDER[pos]:', '            if cell in unc:',
                  '                nearest = cell', '                break']
    else:
        lines += dedent(f'''
            def {selector}(pos, t):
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
    if p['active_choose']:
        lines.append('    return nearest')
    else:
        lines += ['    if nearest < 0:', '        return pos',
                  '    direction, step = STEPS[pos][row[nearest]]', '    move(direction)', '    return step']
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
    if p['edge_wait']:
        lines += ['                if not tried_edge and key != None:',
                  f'                    until = get_time() + {p["edge_wait"]}',
                  '                    while get_time() < until:',
                  '                        key = measure()',
                  '                        if key != None and key == measure(direction) and can_harvest():',
                  '                            harvest()', '                            return']
    lines += ['                tried_edge = True', '        pos = SCAN[pos](get_time())']
    lines += ['', '']
    for slot in range(CELLS):
        lines += [f'def reset_{slot}():', f'    global eta_{slot}', f'    eta_{slot} = NEVER', '']
    lines += ['RESET = (' + ', '.join(f'reset_{i}' for i in range(CELLS)) + ')', '', '']
    emit_scans(lines, links, distance, hops, p)
    if p['coverage']:
        finish_ring_family(lines, links, distance, hops)
    lines += ['SCAN = (' + ', '.join(f'scan_{i}' for i in range(CELLS)) + ')', '', '']
    if p['cold_scan']:
        emit_sowing(lines, links, moves, p, cold=True)
    else:
        lines += ['def sow_cold():', f'    for i in range({CELLS - 1}):',
              '        till()', '        place_warm()', '        PUBLISH[i](get_time() + ETA)',
              '        move(SPIRAL[i])', '    till()', '    place_warm()', '    publish_63(get_time() + ETA)',
              '', f'SPIRAL = ({", ".join(moves)})', '', '']
    emit_sowing(lines, links, moves, p)
    if p['indexed_edge']:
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
