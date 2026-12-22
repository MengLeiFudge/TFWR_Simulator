"""为单机木头榜生成边框折半多米诺巡回、零开销布尔状态机与精确尾段配额代码。"""
from builtins import divmod, len, next, range, set, sorted, sum, tuple

WIDTH = 8
TILES = range(WIDTH * WIDTH)
KINDS = ('Grass', 'Bush', 'Carrot')
DIRECTIONS = {(1, 0): 'East', (WIDTH - 1, 0): 'West', (0, 1): 'North', (0, WIDTH - 1): 'South'}


def ortho_nonwrap(cell):
    x, y = divmod(cell, WIDTH)
    res = []
    if x > 0:
        res.append((x - 1) * WIDTH + y)
    if x + 1 < WIDTH:
        res.append((x + 1) * WIDTH + y)
    if y > 0:
        res.append(x * WIDTH + (y - 1))
    if y + 1 < WIDTH:
        res.append(x * WIDTH + (y + 1))
    return res


def direction(start, end):
    x, y = divmod(start, WIDTH)
    nx, ny = divmod(end, WIDTH)
    return DIRECTIONS[((nx - x) % WIDTH, (ny - y) % WIDTH)]


def domino_stations(shift_x):
    """生成 16 个多米诺站点；shift_x=1 时沿 x 镜像使 (0,0)->(7,0) 跨越非环绕树邻界，得到 8 格永久 k=0 核心。"""
    if shift_x not in (0, 1):
        raise ValueError('shift_x 仅支持 0 或 1')
    stations = []
    q = y = 0
    for _ in range(16):
        if shift_x == 0:
            ax, bx = 2 * q, 2 * q + 1
            vx = 2 * ((q + 1) % 4)
        else:
            ax = (-2 * q) % WIDTH
            bx = (-2 * q - 1) % WIDTH
            vx = (-2 * ((q + 1) % 4)) % WIDTH
        a = ax * WIDTH + y
        b = bx * WIDTH + y
        next_q = (q + 1) % 4
        next_y = (y + (-1 if q == 3 else 1)) % WIDTH
        u = bx * WIDTH + next_y
        v = vx * WIDTH + y
        next_a = vx * WIDTH + next_y
        stations.append((a, b, u, v, next_a))
        q, y = next_q, next_y
    if (q, y) != (0, 0) or stations[0][0] != 0:
        raise ValueError('多米诺巡回须从原点出发并回到原点')
    cores = sorted(cell for a, b, _, _, _ in stations for cell in (a, b))
    sups = sorted(cell for _, _, u, v, _ in stations for cell in (u, v))
    if len(set(cores)) != 32 or len(set(sups)) != 32 or (set(cores) & set(sups)):
        raise ValueError('核心格与支撑格须各占 32 格且互不相交')
    return stations


def generate(params, template):
    shift_x = params['shift_x']
    refill_period = params['refill_period']
    k0_refill_laps = tuple(params['k0_refill_laps'])
    east_first = set(params['east_first_stations'])
    hay_safe_threshold = params['hay_safe_threshold']
    lap0_plant_first_until = params['lap0_plant_first_until']
    fast_wood_limit = params['fast_wood_limit']
    tail_reserve = params['tail_reserve']

    stations = domino_stations(shift_x)
    if east_first - set(range(len(stations))):
        raise ValueError('支撑过道顺序须引用有效站号')
    if refill_period < 1:
        raise ValueError('轮灌周期须为正整数')

    core_set = {cell for a, b, _, _, _ in stations for cell in (a, b)}
    is_sup = [cell not in core_set for cell in TILES]
    static_k = [sum(1 for nb in ortho_nonwrap(cell) if nb in core_set) for cell in TILES]
    k0_set = {cell for cell in core_set if static_k[cell] == 0}
    k1_cores = [cell for a, b, _, _, _ in stations for cell in (a, b) if cell not in k0_set]
    k0_cores = [cell for a, b, _, _, _ in stations for cell in (a, b) if cell in k0_set]
    step_dir = 'East' if shift_x == 0 else 'West'
    other_side = {cell: other for _, _, u, v, _ in stations for cell, other in ((u, v), (v, u))}
    sup_station = {cell: idx for idx, (_, _, u, v, _) in enumerate(stations) for cell in (u, v)}

    def restrictions(cell):
        n = 3 if is_sup[cell] else 2
        return tuple(f'blocked_{cell}_{kind}' for kind in range(1, n + 1))

    def release(cell):
        if not is_sup[cell]:
            yield f'wish_{cell} = False'
        yield from (f'{flag} = False' for flag in restrictions(cell))
        if is_sup[cell]:
            yield f'dirty_{cell} = False'

    def set_sup_entity(cell, kind, indent):
        return [f'{indent}not_{cell}_{k} = {k != kind}' for k in (1, 2, 3)]

    def gen_core_func(cell, mode):
        fname = f'visit_{mode}_{cell}'
        is_k0 = cell in k0_set
        names = [f'bush_{cell}', f'wish_{cell}', *restrictions(cell), f'growing_{cell}']
        if mode in ('hay', 'tail') and not is_k0:
            names.append(f'wet_due_{cell}')
        if mode == 'tail':
            names.append('tail_need')
        lines = [f'def {fname}():']
        lines.extend(f'    global {n}' for n in names)

        def emit_water(indent):
            out = []
            if mode == 'wet' and not is_k0:
                out.append(f'{indent}use_item(Items.Water, 4)')
            elif mode == 'wet_k0' and is_k0:
                out.append(f'{indent}use_item(Items.Water, 4)')
            elif mode in ('hay', 'tail') and not is_k0:
                out.append(f'{indent}if wet_due_{cell}:')
                out.append(f'{indent}    use_item(Items.Water, 4)')
                out.append(f'{indent}    wet_due_{cell} = False')
            return out

        def emit_plant(indent):
            out = emit_water(indent)
            out.append(f'{indent}plant(Entities.Tree)')
            out.append(f'{indent}while REJECT_WISH[get_companion()]():')
            out.append(f'{indent}    harvest()')
            out.append(f'{indent}    plant(Entities.Tree)')
            out.append(f'{indent}bush_{cell} = False')
            out.append(f'{indent}growing_{cell} = True')
            if mode == 'tail':
                out.append(f'{indent}tail_need -= 409600')
                out.append(f'{indent}return False')
            return out

        # 热路径：该核心格正长树，收割后必为草地（bush=False）。
        lines.append(f'    if growing_{cell}:')
        lines.append('        if not can_harvest():')
        lines.append('            if num_items(Items.Water) >= 4:')
        lines.append('                use_item(Items.Water, 4)')
        lines.append('            while not can_harvest():')
        lines.append('                continue')
        lines.append('        harvest()')
        if mode == 'tail':
            lines.append('        if num_items(Items.Wood) >= 500000000:')
            lines.append('            return True')
        lines.append(f'        if wish_{cell}:')
        lines.append(f'            want_bush = blocked_{cell}_1')
        lines.extend('            ' + line for line in release(cell))
        lines.extend(emit_water('            '))
        lines.append('            if want_bush:')
        lines.append('                plant(Entities.Bush)')
        lines.append(f'                bush_{cell} = True')
        lines.append('            else:')
        lines.append(f'                bush_{cell} = False')
        lines.append(f'            growing_{cell} = False')
        lines.append('            return False' if mode == 'tail' else '            return')
        if mode == 'tail':
            lines.append('        if tail_need <= 0:')
            lines.append(f'            growing_{cell} = False')
            lines.append(f'            bush_{cell} = False')
            lines.append('            return False')
        lines.extend(emit_plant('        '))
        if mode != 'tail':
            lines.append('        return')

        # 冷路径：上圈为支撑格（草或灌木）。
        lines.append(f'    if wish_{cell}:')
        lines.append(f'        want_bush = blocked_{cell}_1')
        lines.extend('        ' + line for line in release(cell))
        lines.extend(emit_water('        '))
        lines.append('        if want_bush:')
        lines.append(f'            if not bush_{cell}:')
        lines.append('                plant(Entities.Bush)')
        lines.append(f'                bush_{cell} = True')
        lines.append(f'        elif bush_{cell}:')
        lines.append('            harvest()')
        lines.append(f'            bush_{cell} = False')
        lines.append('        return False' if mode == 'tail' else '        return')
        if mode in ('hay', 'tail'):
            lines.append(f'    if bush_{cell}:')
            lines.append('        harvest()')
            lines.append('    elif num_items(Items.Hay) < 4096:')
            lines.append('        if can_harvest():')
            lines.append('            harvest()')
        else:
            lines.append(f'    if bush_{cell}:')
            lines.append('        harvest()')
        if mode == 'tail':
            lines.append('    if tail_need <= 0:')
            lines.append(f'        bush_{cell} = False')
            lines.append('        return False')
        lines.extend(emit_plant('    '))
        return '\n'.join(lines)

    def gen_support_func(cell, check_stock):
        fname = f'work_{"safe" if check_stock else "fast"}_{cell}'
        names = [f'not_{cell}_1', f'not_{cell}_2', f'not_{cell}_3', *restrictions(cell), f'soil_{cell}', f'dirty_{cell}']
        lines = [f'def {fname}():']
        lines.extend(f'    global {n}' for n in names)
        lines.append(f'    b2 = blocked_{cell}_2')
        lines.append(f'    b1 = blocked_{cell}_1')
        lines.extend('    ' + line for line in release(cell))
        lines.append('    if not b2:')
        lines.append(f'        if soil_{cell}:')
        lines.append('            harvest()')
        lines.append('        plant(Entities.Bush)')
        lines.extend(set_sup_entity(cell, 2, '        '))
        lines.append('        return')
        lines.append('    if not b1:')
        lines.append(f'        if soil_{cell}:')
        lines.append('            till()')
        lines.append(f'            soil_{cell} = False')
        lines.append('        else:')
        lines.append('            harvest()')
        lines.extend(set_sup_entity(cell, 1, '        '))
        lines.append('        return')
        if not check_stock:
            lines.append(f'    if soil_{cell}:')
            lines.append('        harvest()')
            lines.append('    else:')
            lines.append('        till()')
            lines.append(f'        soil_{cell} = True')
            lines.append('    plant(Entities.Carrot)')
            lines.extend(set_sup_entity(cell, 3, '    '))
        else:
            lines.append('    if num_items(Items.Hay) >= c_hay:')
            lines.append('        if num_items(Items.Wood) >= c_wood:')
            lines.append(f'            if soil_{cell}:')
            lines.append('                harvest()')
            lines.append('            else:')
            lines.append('                till()')
            lines.append(f'                soil_{cell} = True')
            lines.append('            plant(Entities.Carrot)')
            lines.extend(set_sup_entity(cell, 3, '            '))
            lines.append('            return')
            lines.append(f'    if not_{cell}_2:')
            lines.append(f'        if soil_{cell}:')
            lines.append('            harvest()')
            lines.append('        plant(Entities.Bush)')
            lines.extend(set_sup_entity(cell, 2, '        '))
        return '\n'.join(lines)

    def gen_lap0_core_func(cell, st_idx):
        fname = f'visit_l0_{cell}'
        names = [f'bush_{cell}', f'wish_{cell}', *restrictions(cell), f'growing_{cell}']
        lines = [f'def {fname}():']
        lines.extend(f'    global {n}' for n in names)
        lines.append(f'    if wish_{cell}:')
        lines.append(f'        want_bush = blocked_{cell}_1')
        lines.extend('        ' + line for line in release(cell))
        lines.append('        soak()')
        lines.append('        if want_bush:')
        lines.append('            plant(Entities.Bush)')
        lines.append(f'            bush_{cell} = True')
        lines.append('        return')
        lines.append('    if num_items(Items.Hay) < 4096:')
        lines.append('        harvest()')
        if st_idx <= lap0_plant_first_until:
            lines.append('    plant(Entities.Tree)')
            lines.append(f'    while REJECT_WISH_L0[get_companion()]({st_idx}):')
            lines.append('        harvest()')
            lines.append('        plant(Entities.Tree)')
            lines.append('    soak()')
            lines.append(f'    growing_{cell} = True')
        else:
            lines.append('    soak()')
            lines.append('    plant(Entities.Tree)')
            lines.append(f'    while REJECT_WISH_L0[get_companion()]({st_idx}):')
            lines.append('        harvest()')
            lines.append('        plant(Entities.Tree)')
            lines.append(f'    growing_{cell} = True')
        return '\n'.join(lines)

    def emit_corridor(i, b, u, v, next_a, sup_mode):
        first, second = (v, u) if i in east_first else (u, v)
        out = [
            f'if dirty_{first}:',
            f'    move({direction(b, first)})',
            f'    work_{sup_mode}_{first}()',
            f'    if dirty_{second}:',
            f'        move({direction(first, b)})',
            f'        move({direction(b, second)})',
            f'        work_{sup_mode}_{second}()',
            f'        move({direction(second, next_a)})',
            '    else:',
            *('        ' + line for line in release(second)),
            f'        move({direction(first, next_a)})',
            'else:',
            *('    ' + line for line in release(first)),
            f'    move({direction(b, second)})',
            f'    if dirty_{second}:',
            f'        work_{sup_mode}_{second}()',
            '    else:',
            *('        ' + line for line in release(second)),
            f'    move({direction(second, next_a)})',
        ]
        return out

    def emit_lap_func(name, core_mode, sup_mode, is_tail=False, is_lap0=False):
        lines = [f'def {name}():']
        gnames = [n for _, _, u, v, _ in stations for s in (u, v) for n in (*restrictions(s), f'dirty_{s}')]
        lines.extend(f'    global {n}' for n in gnames)
        if is_tail:
            lines.append('    plan_finish()')
        for i, (a, b, u, v, next_a) in enumerate(stations):
            if is_lap0:
                lines.append(f'    visit_l0_{a}()')
                lines.append(f'    move({step_dir})')
                lines.append(f'    visit_l0_{b}()')
            elif is_tail:
                lines.append(f'    if visit_tail_{a}():')
                lines.append('        return True')
                lines.append(f'    move({step_dir})')
                lines.append(f'    if visit_tail_{b}():')
                lines.append('        return True')
            else:
                def pick(c):
                    if core_mode == 'wet_k0':
                        return 'wet_k0' if c in k0_set else 'dry'
                    if core_mode == 'wet':
                        return 'dry' if c in k0_set else 'wet'
                    return core_mode
                lines.append(f'    visit_{pick(a)}_{a}()')
                lines.append(f'    move({step_dir})')
                lines.append(f'    visit_{pick(b)}_{b}()')
            lines.extend('    ' + line for line in emit_corridor(i, b, u, v, next_a, sup_mode))
        if is_tail:
            lines.append('    return False')
        return '\n'.join(lines)

    def wish_sources():
        yield 'def reject_core_carrot():'
        yield '    return True'
        yield ''
        yield ''
        entries = []
        for cell in TILES:
            x, y = divmod(cell, WIDTH)
            support = is_sup[cell]
            guards = restrictions(cell)
            for kind, name in enumerate(KINDS, 1):
                function = 'reject_core_carrot'
                if kind <= len(guards):
                    function = f'reject_{cell}_{kind}'
                    yield f'def {function}():'
                    if support:
                        yield f'    global dirty_{cell}'
                    else:
                        yield f'    global wish_{cell}'
                    yield from (f'    global {flag}' for flag in guards)
                    yield f'    if {guards[kind - 1]}:'
                    yield '        return True'
                    if support and name == 'Carrot':
                        yield f'    if dirty_{other_side[cell]}:'
                        yield f'        if not dirty_{cell}:'
                        yield f'            if not_{cell}_3:'
                        yield '                return True'
                    if support:
                        yield f'    dirty_{cell} = not_{cell}_{kind}'
                    else:
                        yield f'    wish_{cell} = True'
                    yield from (f'    {flag} = True' for i, flag in enumerate(guards, 1) if i != kind)
                    yield '    return False'
                    yield ''
                    yield ''
                entries.append(f'    (Entities.{name}, ({x}, {y})): {function},')
        yield 'REJECT_WISH = {'
        yield from entries
        yield '}'
        yield ''
        yield ''
        yield 'def reject_l0_always(st):'
        yield '    return True'
        yield ''
        yield ''
        l0_entries = []
        for cell in TILES:
            x, y = divmod(cell, WIDTH)
            support = is_sup[cell]
            for kind, name in enumerate(KINDS, 1):
                if not support and name == 'Carrot':
                    fn = 'reject_l0_always'
                elif support and name == 'Carrot':
                    fn = f'reject_l0_{cell}_3'
                    s_st = sup_station[cell]
                    yield f'def {fn}(st):'
                    yield f'    if {s_st} >= st:'
                    yield '        return True'
                    yield f'    return reject_{cell}_3()'
                    yield ''
                    yield ''
                else:
                    fn = f'reject_l0_{cell}_{kind}'
                    yield f'def {fn}(st):'
                    yield f'    return reject_{cell}_{kind}()'
                    yield ''
                    yield ''
                l0_entries.append(f'    (Entities.{name}, ({x}, {y})): {fn},')
        yield 'REJECT_WISH_L0 = {'
        yield from l0_entries
        yield '}'

    # Assemble entry from template
    entry, shared = template.split('\n#@common\n')
    entry = entry.replace('    #@entry_globals', '\n'.join(f'    global wet_due_{c}' for c in k1_cores))

    main_body = [
        'lap_zero()',
        f'if num_items(Items.Hay) < {hay_safe_threshold}:',
        '    lap_hay()',
        f'elif not growing_{stations[0][0]}:',
        f'    if not growing_{stations[0][1]}:',
        '        lap_hay()',
        '    else:',
        '        lap_dry()',
        'else:',
        '    lap_dry()',
        'lap = 2',
        f'while num_items(Items.Wood) < {fast_wood_limit}:',
        f'    if not (lap % {refill_period}):',
        '        lap += 1',
        f'        if num_items(Items.Hay) < {hay_safe_threshold}:',
        *(f'            wet_due_{c} = True' for c in k1_cores),
        '            lap_hay()',
        '        else:',
        '            lap_wet()',
    ]
    if k0_cores and k0_refill_laps:
        for lp in k0_refill_laps:
            main_body.extend([
                f'    elif lap == {lp}:',
                '        lap += 1',
                '        lap_wet_k0()',
            ])
    main_body.extend([
        '    else:',
        '        lap += 1',
        f'        if num_items(Items.Hay) < {hay_safe_threshold}:',
        '            lap_hay()',
        '        else:',
        '            lap_dry()',
        'while True:',
        f'    if not (lap % {refill_period}):',
        *(f'        wet_due_{c} = True' for c in k1_cores),
        '    lap += 1',
        '    if lap_tail():',
        '        return',
    ])
    entry = entry.replace('    pass  #@main_body', '\n'.join('    ' + line for line in main_body))

    pf_lines = [
        'def plan_finish():',
        '    global tail_need',
        '    wood = num_items(Items.Wood)',
        '    live = 0',
        *(line for c in TILES if not is_sup[c] for line in (f'    if growing_{c}:', '        live += 1')),
        f'    tail_need = {500000000 + tail_reserve} - wood - live * 409600',
    ]

    lines = [entry.rstrip(), '', '', *pf_lines, '', '', shared.rstrip(), '', '']
    lines.extend((emit_lap_func('lap_zero', 'l0', 'safe', is_lap0=True), '', ''))
    lines.extend((emit_lap_func('lap_dry', 'dry', 'fast'), '', ''))
    lines.extend((emit_lap_func('lap_wet', 'wet', 'fast'), '', ''))
    if k0_cores and k0_refill_laps:
        lines.extend((emit_lap_func('lap_wet_k0', 'wet_k0', 'fast'), '', ''))
    lines.extend((emit_lap_func('lap_hay', 'hay', 'safe'), '', ''))
    lines.extend((emit_lap_func('lap_tail', 'tail', 'safe', is_tail=True), '', ''))

    for cell in TILES:
        if is_sup[cell]:
            lines.extend((gen_support_func(cell, check_stock=False), '', ''))
            lines.extend((gen_support_func(cell, check_stock=True), '', ''))
        else:
            st_idx = next(i for i, (a, b, _, _, _) in enumerate(stations) if cell in (a, b))
            lines.extend((gen_lap0_core_func(cell, st_idx), '', ''))
            lines.extend((gen_core_func(cell, 'dry'), '', ''))
            if cell not in k0_set:
                lines.extend((gen_core_func(cell, 'wet'), '', ''))
            elif k0_refill_laps:
                lines.extend((gen_core_func(cell, 'wet_k0'), '', ''))
            lines.extend((gen_core_func(cell, 'hay'), '', ''))
            lines.extend((gen_core_func(cell, 'tail'), '', ''))

    lines.extend((*wish_sources(), '', ''))
    for cell in TILES:
        lines.extend(release(cell))
        if is_sup[cell]:
            lines.extend(set_sup_entity(cell, 1, ''))
            lines.append(f'soil_{cell} = False')
        else:
            lines.append(f'bush_{cell} = False')
            lines.append(f'growing_{cell} = False')
            if cell not in k0_set:
                lines.append(f'wet_due_{cell} = False')
    lines.extend(['', '', 'if __name__ == "__main__":', '    lb_wood_single()', ''])
    return '\n'.join(lines)
