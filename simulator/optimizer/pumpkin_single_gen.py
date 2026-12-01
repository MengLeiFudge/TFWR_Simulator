"""为单机南瓜生成离线螺旋路径、含水成熟上界和全轮感染预算。"""
from math import ceil

DIRECTIONS = ((1, 0, 'East', 'West'), (0, 1, 'North', 'South'),
              (-1, 0, 'West', 'East'), (0, -1, 'South', 'North'))
TARGET = 10_000_000


def spiral(size):
    x = y = 0
    cells = [(x, y)]
    moves = []
    for segment in range(2 * size):
        dx, dy, direction, _ = DIRECTIONS[segment % 4]
        for _ in range(segment // 2 + 1):
            if len(cells) == size * size:
                assert len(set(cells)) == len(cells)
                return cells, moves
            x, y = (x + dx) % size, (y + dy) % size
            cells.append((x, y))
            moves.append(direction)
    raise ValueError('螺旋没有覆盖田块')


def lanes(size):
    cells = [(x, y) for y in range(size)
             for x in (range(size) if y % 2 == 0 else range(size-1, -1, -1))]
    moves = ['North' if y != ny else 'East' if x < nx else 'West'
             for (x, y), (nx, ny) in zip(cells, cells[1:])]
    return cells, moves


def grow_bound(water):
    # Iterate in milliseconds. During this duration at most ceil(t / 0.1)
    # decay events run, so even the final moisture sustains the required rate.
    for ms in range(760, 3802):
        moisture = water * 0.99 ** ceil(ms / 100)
        if ms / 1000 >= 3.800001 / (1 + 4 * moisture):
            return ms / 1000 + 0.003
    raise ValueError('无法确定生长上界')


def route_tables(size, cells):
    order, hops, distances = [], [], []
    for x, y in cells:
        row, path = [], []
        for tx, ty in cells:
            dx, dy = (tx-x) % size, (ty-y) % size
            sx, sy = min(dx, size-dx), min(dy, size-dy)
            row.append(sx + sy)
            if sx:
                nx = (x + (1 if dx == sx else -1)) % size
                path.append(cells.index((nx, y)))
            elif sy:
                ny = (y + (1 if dy == sy else -1)) % size
                path.append(cells.index((x, ny)))
            else:
                path.append(-1)
        distances.append(row)
        order.append(sorted(range(len(cells)), key=row.__getitem__))
        hops.append(path)
    return order, hops, distances


def generate(params, template):
    defaults = dict(size=8, early_water=0.35, late_water=0.60, repair_water=0.55,
                    late_cells=18, credits=145, force_at=4, chain=False, jump=True,
                    sow_scan_gap=12, time='未取得', telemetry=False, scheduled=False,
                    pattern='spiral', merge_scan=False, water_first=False, urgency=0.8,
                    max_water_units=4, speculative=0, retry_force=False, adaptive=False,
                    quota_head=0, fast_route=False, tail_hop=False, hold_window=None)
    if template is not None or set(params) - defaults.keys():
        raise ValueError('南瓜生成器仅接受已知的配方参数')
    p = defaults | params
    size = p['size']
    early, late, repair = (p[key] for key in ('early_water','late_water','repair_water'))
    if size not in (6, 8) or any(not 0 <= value <= 1 for value in (early, late, repair)):
        raise ValueError('南瓜只支持 6×6 或 8×8 及 0..1 的补水阈值')
    cells, moves = {'spiral': spiral, 'lanes': lanes}[p['pattern']](size)
    n = len(cells)
    order, hops, distances = route_tables(size, cells)
    adjacent = [[(cells.index(((x+dx)%size,(y+dy)%size)), fwd, back) for dx,dy,fwd,back in DIRECTIONS] for x,y in cells]
    seams = ['West' if x == 0 else 'East' if x == size-1 else 'South' if y == 0 else 'North' if y == size-1 else 'None'
             for y in range(size) for x in range(size)]
    factor = min(size, 6) * 512
    waves = ceil(TARGET / (n * factor)) + (size == 8)
    budget = (waves*n*factor-TARGET) // (factor//2)
    if not 0 <= p['credits'] <= budget or not 0 <= p['late_cells'] <= n or not 0 <= p['force_at'] <= n:
        raise ValueError('南瓜配方的尾段或感染配额越界')
    quota = [min(p['credits'], p['quota_head'] + p['credits'] * (i+1) // waves) for i in range(waves)]
    lines = ["from __builtins__ import *", f"# 完整轮时间：{p['time']}。", '',
             'def lb_pumpkins_single():', f'    set_world_size({size})', '    clear()',
             '    wave = 0', '    while num_items(Items.Pumpkin) < 10000000:',
             '        cap = QUOTA[wave]', '        sow(wave == 0)',
             '        finish(cap, wave)', '        wave += 1']
    if p['telemetry']:
        lines += ['    quick_print("waves", wave, "spent", spent, "weird", num_items(Items.Weird_Substance), "early repairs", repairs)']
    lines += ['', '', f'SIZE = {size}', 'QUOTA = ' + repr(quota) + f' + [{p["credits"]}]',
              'spent = 0', 'repairs = 0', 'pending = set()', 'SEAMS = [' + ', '.join(seams) + ']','']
    # Compact table of next neighboring indices and axis-ordered shortest routes.
    for name, table in [('ORDER',order), ('HOP',hops), ('DISTANCE',distances)]:
        lines += [name+' = [', *('    '+repr(row)+',' for row in table), ']']
    lines += ['']
    step_rows = []
    for same in adjacent:
        row = {j:fwd for j,fwd,_ in same}
        step_rows.append('    {'+', '.join(f'{j}: {fwd}' for j,fwd in row.items())+'},')
    lines += ['STEP = [', *step_rows, ']', '', '']
    lines += ['def wet(threshold):', '    if get_water() < threshold:',
              '        stock = num_items(Items.Water)', '        if stock > 0:',
              f'            use_item(Items.Water, min(stock, {p["max_water_units"]}))', '', '',
              'def ready_by():', '    water = get_water()', '    now = get_time()']
    for water in (0.98, 0.85, 0.72, 0.60, 0.50, 0.40, 0.26, 0.12):
        lines += [f'    if water >= {water}:', f'        return now + {grow_bound(water):.3f}']
    lines += ['    return now + 3.804', '', '', 'def reap():',
              '    seam = SEAMS[get_pos_x() + get_pos_y() * SIZE]', '    if seam != None:',
              '        key = measure()', '        if key != None and key == measure(seam) and can_harvest():',
              '            harvest()', '            return True', '    return False', '', '',
              'def force(cap):', '    global spent']
    if p['retry_force']:
        lines += ['    replaced = False', '    while spent < cap and num_items(Items.Fertilizer) >= 2:',
                  '        if not use_item(Items.Fertilizer, 2):', '            break',
                  '        if get_entity_type() == Entities.Dead_Pumpkin:',
                  '            plant(Entities.Pumpkin)', f'            wet({repair})',
                  '            replaced = True', '            continue',
                  '        spent += 1', '        if can_harvest():', '            return 1',
                  '        break', '    if replaced:', '        return 2', '    return 0', '', '']
    else:
        lines += ['    if spent < cap and num_items(Items.Fertilizer) >= 2:',
                  '        if use_item(Items.Fertilizer, 2):', '            spent += 1',
                  '            if get_entity_type() == Entities.Dead_Pumpkin:', '                plant(Entities.Pumpkin)', '                return 2',
                  '            elif can_harvest():', '                return 1', '    return 0', '', '']
    # One function per pending tile. It observes the tile from a known neighbor,
    # and restores the physical position after reseeding.
    for i in range(n):
        lines += [f'def observe_{i}(direction, back, now, cap):', f'    global eta_{i}',
                  f'    if {i} not in pending:', '        return',
                  '    entity = get_entity_type(direction)', '    if entity == Entities.Dead_Pumpkin:',
                  '        move(direction)', '        plant(Entities.Pumpkin)', f'        wet({repair})',
                  f'        eta_{i} = ready_by()', '        if cap > spent:', '            result = force(cap)',
                  '            if result == 1:', f'                pending.remove({i})',
                  '            elif result == 2:', f'                eta_{i} = ready_by()', '        move(back)',
                  f'    elif now >= eta_{i} - {p["speculative"]} and entity == Entities.Pumpkin:', f'        pending.remove({i})']
        if p['merge_scan']:
            lines += ['    elif entity == Entities.Pumpkin:', '        key = measure()',
                      '        if key != None and key == measure(direction):', f'            pending.remove({i})']
        lines += ['', '']
        lines += [f'def scan_{i}(cap):', f'    global eta_{i}', f'    if {i} in pending:',
                  '        entity = get_entity_type()', '        if entity == Entities.Dead_Pumpkin:',
                  '            plant(Entities.Pumpkin)', f'            wet({repair})', f'            eta_{i} = ready_by()',
                  '        if can_harvest():', f'            pending.remove({i})',
                  '        elif cap > spent:', '            result = force(cap)',
                  '            if result == 1:', f'                pending.remove({i})',
                  '            elif result == 2:', f'                eta_{i} = ready_by()',
                  f'    cap_next = cap']
        if not p['chain']:
            lines += ['    cap_next = spent']
        lines += ['    now = get_time()']
        lines += [f'    observe_{j}({direction}, {back}, now, cap_next)' for j,direction,back in adjacent[i]]
        lines += ['', '']
        if p['scheduled']:
            lines += [f'def eta_at_{i}():', f'    return eta_{i}', '', '',
                      f'def tail_{i}(cap, wave):', f'    global eta_{i}', '    global repairs', f'    if {i} in pending:',
                      '        if get_entity_type() == Entities.Dead_Pumpkin:',
                      '            if wave < 12:', '                repairs += 1',
                      '            plant(Entities.Pumpkin)', f'            wet({repair})',
                      f'            eta_{i} = ready_by()', '        if can_harvest():',
                      f'            pending.remove({i})', '        elif cap > spent:',
                      '            result = force(cap)', '            if result == 1:',
                      f'                pending.remove({i})', '            elif result == 2:',
                      f'                eta_{i} = ready_by()', '    now = get_time()']
            for j, direction, _ in adjacent[i]:
                lines += [f'    if {j} in pending:', f'        entity = get_entity_type({direction})',
                          '        if entity == Entities.Dead_Pumpkin:', f'            move({direction})',
                          f'            return {j}', f'        if now >= eta_{j} - {p["speculative"]} and entity == Entities.Pumpkin:',
                          f'            pending.remove({j})']
                if p['merge_scan']:
                    lines += ['        elif entity == Entities.Pumpkin:', '            key = measure()',
                              f'            if key != None and key == measure({direction}):', f'                pending.remove({j})']
            lines += [f'    return {i}', '', '']
    lines += ['SCANS = [' + ', '.join(f'scan_{i}' for i in range(n)) + ']', '', '',
              'def sow(cold):', '    global pending', *(f'    global eta_{i}' for i in range(n)),
              '    pending = set()']
    for i in range(n):
        threshold = late if i >= n-p['late_cells'] else early
        if p['water_first']:
            lines += ['    if cold:', '        till()', f'    wet({threshold})', '    plant(Entities.Pumpkin)']
        else:
            lines += ['    if cold:', '        till()', '    plant(Entities.Pumpkin)', f'    wet({threshold})']
        lines += [f'    eta_{i} = ready_by()', f'    pending.add({i})']
        neighbors = [entry for entry in adjacent[i] if i-entry[0] >= p['sow_scan_gap']]
        if neighbors:
            lines += ['    now = get_time()']
            for j,direction,back in neighbors:
                lines.append(f'    observe_{j}({direction}, {back}, now, spent)')
        if i < n-1:
            lines.append(f'    move({moves[i]})')
    lines += ['', '']
    if p['scheduled']:
        lines += ['ETAS = [' + ', '.join(f'eta_at_{i}' for i in range(n)) + ']',
                  'TAIL = [' + ', '.join(f'tail_{i}' for i in range(n)) + ']', '', '',
                  'def finish(cap, wave):', f'    pos = {n-1}', '    while pending:',
                  '        allowance = spent', f'        if len(pending) <= {p["force_at"]}:',
                  '            allowance = cap']
        if p['adaptive']:
            lines += ['        elif wave >= 12 and repairs >= 90 and len(pending) <= 14:',
                      '            allowance = cap']
        lines += ['        if reap():', '            return',
                  '        after = TAIL[pos](allowance, wave)', '        if after != pos:',
                  '            pos = after', '            continue', '        if not pending:', '            break',
                  '        target = pos']
        if p['hold_window'] is not None:
            lines += ['        now = get_time()', '        row = STEP[pos]', '        for cell in ORDER[pos]:',
                      '            if cell == pos or cell not in pending:', '                continue',
                      '            if cell in row and allowance == spent:',
                      f'                if ETAS[cell]() <= now + {p["hold_window"]}:',
                      '                    break', '                continue', '            target = cell',
                      '            break']
        elif p['fast_route']:
            lines += ['        row = STEP[pos]', '        for cell in ORDER[pos]:',
                      '            if cell != pos and cell in pending:',
                      '                if cell in row and allowance == spent:', '                    break',
                      '                target = cell', '                break']
        else:
            lines += ['        now = get_time()', '        best = 10000',
                      '        for cell in pending:', '            if cell != pos:',
                      '                distance = DISTANCE[pos][cell]',
                      '                travel = (distance - 1) * 0.06',
                      '                delay = max(0, ETAS[cell]() - now - travel)',
                      f'                score = travel + delay * {p["urgency"]}',
                      '                if score < best:', '                    target = cell', '                    best = score',
                      '        if DISTANCE[pos][target] == 1 and allowance == spent:',
                      '            target = pos']
        lines += ['        if target != pos:', '            step = HOP[pos][target]',
                  '            move(STEP[pos][step])', '            pos = step']
        if p['tail_hop']:
            lines += ['            if len(pending) <= 4 and DISTANCE[pos][target] > 1:',
                      '                step = HOP[pos][target]', '                move(STEP[pos][step])', '                pos = step']
    else:
        lines += ['def finish(cap, wave):', f'    pos = {n-1}', '    while pending:',
                  f'        if len(pending) > {p["force_at"]}:', '            SCANS[pos](spent)', '        else:',
                  '            SCANS[pos](cap)', '            if reap():', '                return', '        if not pending:', '            break',
                  '        target = pos', '        for cell in ORDER[pos]:', '            if cell != pos and cell in pending:',
                  '                target = cell', '                break', '        if target != pos:',
                  '            step = HOP[pos][target]', '            move(STEP[pos][step])', '            pos = step']
        if p['jump']:
            lines += ['            if len(pending) <= 4 and DISTANCE[pos][target] > 1:',
                      '                step = HOP[pos][target]', '                move(STEP[pos][step])', '                pos = step']
    if p['speculative']:
        # A conservative ETA remains available; speculative retirement only changes the
        # visit order. If the whole group is still incomplete, walk a full recovery sweep.
        lines += ['    goal = pos', '    while True:', '        if reap():', '            return',
                  '        if get_entity_type() == Entities.Dead_Pumpkin:',
                  '            plant(Entities.Pumpkin)', f'            wet({repair})', '            force(cap)',
                  '        if pos == goal:', f'            goal = (goal + 1) % {n}',
                  '        step = HOP[pos][goal]', '        move(STEP[pos][step])', '        pos = step', '', '']
    else:
        lines += ['    while not reap():', '        x = get_pos_x()', '        y = get_pos_y()',
                  '        if x != 0 and x != SIZE-1 and y != 0 and y != SIZE-1:',
                  '            if min(x, SIZE-1-x) <= min(y, SIZE-1-y):',
                  '                if x < SIZE//2:', '                    move(West)', '                else:', '                    move(East)',
                  '            elif y < SIZE//2:', '                move(South)', '            else:', '                move(North)', '', '']
    lines += ['if __name__ == "__main__":', '    lb_pumpkins_single()']
    return '\n'.join(lines)+'\n'
