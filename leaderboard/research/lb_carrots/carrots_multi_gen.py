"""生成多机胡萝卜的格点分区、巡回和固定格伴生派发。"""
from builtins import abs, enumerate, int, len, list, range, set, sorted, str, tuple
from itertools import product
import re

SIZE = 32
LATTICE = ((16, 0), (6, 2))
CORES = (16, 0, 17, 1, 10, 31, 11, 15, 9, 18, 22, 2, 23, 12)
GRASS = (29, 4, 5, 20)
ORDER = (17, 16, 10, 26, 25, 9, 8, 31, 30, 14, 21, 15, 0, 22, 6, 7, 23, 1, 24, 2, 3, 19, 18, 13, 28, 12, 11, 27)
KINDS = ('Grass', 'Bush', 'Tree')
CELL_FIELDS = re.compile(r'\b(wish|entity|growing|dirty|soil)\b')
Cell = tuple[int, int]


def shift(cell: Cell, delta: Cell) -> Cell:
    return (cell[0] + delta[0]) % SIZE, (cell[1] + delta[1]) % SIZE


def distances(a: Cell, b: Cell) -> Cell:
    half = SIZE // 2
    return (b[0] - a[0] + half) % SIZE - half, (b[1] - a[1] + half) % SIZE - half


def distance(a: Cell, b: Cell) -> int:
    dx, dy = distances(a, b)
    return abs(dx) + abs(dy)


def directions(a, b):
    dx, dy = distances(a, b)
    return ('East' if dx > 0 else 'West',) * abs(dx) + ('North' if dy > 0 else 'South',) * abs(dy)


def cell_id(cell: Cell) -> int:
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
        raise ValueError('格点须有 32 个互异原点')
    axis = range(-SIZE // 2, SIZE // 2)
    nearest = sorted(((x, y) for x in axis for y in axis),
                     key=lambda cell: ((4 * cell[0] - 1) ** 2 + (4 * cell[1] - 3) ** 2, cell[1], cell[0]))
    covered = set()
    reps = {}
    for cell in nearest:
        if shift(cell, (0, 0)) in covered:
            continue
        tiles = {shift(origin, cell) for origin in origins}
        if len(tiles) != 32 or covered & tiles:
            raise ValueError('平移分区须互不相交')
        reps[cell_id(cell)] = cell
        covered.update(tiles)
    if sorted(reps) != list(range(32)) or len(covered) != SIZE ** 2:
        raise ValueError('分区须按编号覆盖 1,024 格')
    if len(set(CORES)) != 14 or len(set(GRASS)) != 4 or set(CORES) & set(GRASS):
        raise ValueError('每区须有 14 个核心和 4 格永久草')
    if len(ORDER) != 28 or set(ORDER) != set(reps) - set(GRASS) or ORDER[0] not in CORES:
        raise ValueError('巡回须从核心出发并遍历 28 个可写格')
    return sorted(origins, key=lambda cell: (distance((0, 0), cell), cell)), [reps[i] for i in range(32)]


def spawn_tree(origins):
    children = [[] for _ in origins]
    approach: list[tuple[str, ...]] = [()] * len(origins)
    arrives = {0: 0}
    todo = set(range(1, len(origins)))
    while todo:
        time, _, parent, child = sorted(
            (start + len(children[parent]) + 1 + distance(origins[parent], origins[child]),
             distance(origins[parent], origins[child]), parent, child)
            for parent, start in arrives.items() if len(children[parent]) < 2 for child in todo
        )[0]
        arrives[child] = time
        children[parent].append(child)
        approach[child] = directions(origins[parent], origins[child])
        todo.remove(child)
    return children, approach


def sweep_segments():
    segment = [ORDER[0]]
    for i in (*ORDER[1:], ORDER[0]):
        segment.append(i)
        if i in CORES:
            yield segment
            segment = [i]


def advance(position, remaining, end, local):
    if not remaining:
        yield from (f'move({direction})' for direction in directions(local[position], local[end]))
        if end != ORDER[0]:
            yield f'if visit_{end}():'
            yield '    return True'
        return
    i, *rest = remaining
    yield f'if dirty_{i}:'
    yield from (f'    move({step})' for step in directions(local[position], local[i]))
    yield f'    visit_{i}()'
    yield from ('    ' + line for line in advance(i, rest, end, local))
    yield 'else:'
    yield f'    wish_{i} = None'
    yield from ('    ' + line for line in advance(position, rest, end, local))


def sweep_sources(local):
    yield 'def sweep():'
    yield from (f'    global wish_{i}' for i in ORDER if i not in CORES)
    yield f'    if visit_{ORDER[0]}():'
    yield '        return True'
    for first, *rest, final in sweep_segments():
        yield from ('    ' + line for line in advance(first, rest, final, local))
    yield '    return False'


def decoded_cells(origins, local):
    world_grass = {shift(origin, local[i]) for origin in origins for i in GRASS}
    reachable = {(local[i][0] + dx, local[i][1] + dy) for i in CORES for dx, dy in product(range(-3, 4), repeat=2)
                 if 0 < abs(dx) + abs(dy) <= 3}
    for cell in sorted(reachable):
        if cell in local:
            at = local.index(cell)
            yield cell, -1 if at in GRASS else at
        else:
            yield cell, -2 if shift(cell, (0, 0)) in world_grass else -3


def decode_sources(origins, local, warm=False):
    targets = list(decoded_cells(origins, local))
    yield 'def build_warm_decode(x, y):' if warm else 'def build_decode(x, y):'
    x_names = {x: f'x_{x + 8}' for x in sorted({p[0] for p, _ in targets})}
    y_names = {y: f'y_{y + 8}' for y in sorted({p[1] for p, _ in targets})}
    for axis, names in [('x', x_names), ('y', y_names)]:
        yield from (f'    {name} = ({axis} + ({offset})) % 32' for offset, name in names.items())
    for i, ((x, y), _) in enumerate(targets):
        yield f'    p_{i} = ({x_names[x]}, {y_names[y]})'
    yield '    return {'
    for i, (_, at) in enumerate(targets):
        for kind in KINDS:
            if warm:
                target = at if at >= 0 or kind == 'Grass' else -3
                yield f'        (Entities.{kind}, p_{i}): ({target}, {kind.upper()}),'
                continue
            if at >= 0:
                handler = f'claim_{at}_{kind.lower()}'
            elif kind == 'Grass' and at in (-1, -2):
                handler = 'reuse_grass' if at == -1 else 'cross_grass'
            else:
                handler = 'reject'
            yield f'        (Entities.{kind}, p_{i}): {handler},'
    yield '    }'


def visit_sources(core, support):
    for i in ORDER:
        fields = ['wish', 'entity']
        if i in CORES:
            fields.extend(('growing', 'soil'))
            body = core.replace('visit_core()', f'visit_{i}()')
        else:
            fields.append('dirty')
            body = support.replace('visit_support()', f'visit_{i}()')
        body = body.replace('    #@globals', '\n'.join(f'    global {field}' for field in fields))
        yield CELL_FIELDS.sub(lambda match: f'{match[0]}_{i}', body.rstrip())
        yield ''
        yield ''


def claims():
    for kind in KINDS:
        yield f'{kind.upper()} = Entities.{kind}'
    yield ''
    yield ''
    for i in ORDER:
        for kind in KINDS:
            value = kind.upper()
            yield f'def claim_{i}_{kind.lower()}():'
            yield f'    global wish_{i}'
            if i not in CORES:
                yield f'    global dirty_{i}'
            yield f'    if wish_{i}:'
            yield f'        return wish_{i} == {value}'
            yield f'    wish_{i} = {value}'
            if i not in CORES:
                yield f'    dirty_{i} = entity_{i} != {value}'
            yield '    return 1'
            yield ''
            yield ''


def state_sources():
    yield 'checking = False'
    for i in ORDER:
        yield f'wish_{i} = None'
        yield f'entity_{i} = GRASS'
        if i in CORES:
            yield f'growing_{i} = 0'
            yield f'soil_{i} = False'
        else:
            yield f'dirty_{i} = False'


def path_literal(path):
    return '(' + ''.join(f'{step}, ' for step in path) + ')'


def warm_sources(origins, local, source, seconds):
    source = source.replace('WARM_SECONDS', str(seconds)).replace('START_SITE', str(ORDER[0]))
    for name, value in [('EMPTY', 'None'), ('ZERO', '0'), ('GRASS', 'GRASS'), ('FALSE', 'False'), ('UNSET', '-3')]:
        source = source.replace(f'WARM_{name}', '[' + ', '.join([value] * 32) + ']')
    yield source.rstrip()
    yield ''
    yield ''
    yield 'def resume_sweep(plants, soil):'
    for i in ORDER:
        yield f'    global entity_{i}'
        if i in CORES:
            yield f'    global soil_{i}'
    for i in ORDER:
        yield f'    entity_{i} = plants[{i}]'
        if i in CORES:
            yield f'    soil_{i} = soil[{i}]'
    yield ''
    yield ''
    yield from decode_sources(origins, local, warm=True)
    yield ''
    yield ''
    grid = [[directions(a, b) for b in local] for a in local]
    paths = {path: f'path_{i}' for i, path in enumerate(sorted({path for row in grid for path in row}))}
    for path, name in paths.items():
        yield f'{name} = {path_literal(path)}'
    yield 'WARM_PATHS = ('
    for row in grid:
        yield '    (' + ', '.join(paths[path] for path in row) + '),'
    yield ')'
    yield 'WARM_NEAR = ('
    for a in local:
        near = sorted((distance(a, local[i]), i) for i in ORDER)
        yield '    ' + repr(tuple((i, round(steps * 0.032974, 6)) for steps, i in near)) + ','
    yield ')'
    yield f'WARM_CORE = {tuple(i in CORES for i in range(32))!r}'
    yield 'CARROT = Entities.Carrot'
    yield ''
    yield ''


def build_prototype(
    t_open=36,
    est_factor=6.0,
    retry_bump=0.20,
    ramp_laps=12,
    fast_laps=38,
    steady_ceil=0.75,
    defer_outer_untill=False,
    order_fwd_near=False,
    finish=None,
):
    origins, local = partition()
    children, approach = spawn_tree(origins)
    core_set = set(CORES)

    finish_note = finish or '本地验收中。'
    lines = [
        'from __builtins__ import *',
        f'# 完整轮时间：{finish_note}',
        f'# Wave 5: 28-tile ready_at q_list open (t={t_open}s, est={est_factor}, retry={retry_bump})',
        f'#   + two-regime bulk water (ramp {ramp_laps}L -> inlined fast {fast_laps}L ceil={steady_ceil}) + clear()',
        f'#   + defer_outer_untill={defer_outer_untill}, order_fwd_near={order_fwd_near}',
        '',
        '',
        'def lb_carrots():',
        '    launch(0)',
        '',
        '',
        'def launch(owner):',
        '    for direction in APPROACH[owner]:',
        '        move(direction)',
        '    for child in CHILDREN[owner]:',
        '        spawn_drone(launch, child)',
        '    x, y = ORIGINS[owner]',
        '    produce(x, y)',
        '',
        '',
        'def produce(x, y):',
        '    global decode',
        '    decode = build_decode(x, y)',
        '    warmup(build_warm_decode(x, y))',
        f'    for _ in range({ramp_laps}):',
        '        sweep_ramp()',
        f'    sweep_fast({fast_laps})',
        '    while not sweep_end():',
        '        continue',
        '',
        '',
        'def hydrate_ramp(water):',
        '    stock = num_items(Items.Water)',
        '    if stock < 12:',
        '        if stock >= 9 and water < 0.25:',
        '            use_item(Items.Water, 1)',
        '            return water + 0.25',
        '    elif stock < 24:',
        '        if water < 0.50:',
        '            use_item(Items.Water, 1)',
        '            return water + 0.25',
        '    elif stock < 48:',
        '        if water < 0.75:',
        '            use_item(Items.Water, 1)',
        '            return water + 0.25',
        '    elif stock < 84:',
        '        use_item(Items.Water, 1)',
        '        return water + 0.25',
        '    else:',
        '        if water < 0.25:',
        '            use_item(Items.Water, 4)',
        '            return 1.0',
        '        elif water < 0.50:',
        '            use_item(Items.Water, 3)',
        '            return 1.0',
        '        elif water < 0.75:',
        '            use_item(Items.Water, 2)',
        '            return 1.0',
        '        else:',
        '            use_item(Items.Water, 1)',
        '            return 1.0',
        '    return water',
        '',
        '',
        'def hydrate_steady(water):',
        '    stock = num_items(Items.Water)',
        '    if stock >= 84:',
        '        if water < 0.25:',
        '            use_item(Items.Water, 4)',
        '        elif water < 0.50:',
        '            use_item(Items.Water, 3)',
        '        elif water < 0.75:',
        '            use_item(Items.Water, 2)',
        '        else:',
        '            use_item(Items.Water, 1)',
        '    elif stock >= 48:',
        '        use_item(Items.Water, 1)',
        '    elif stock >= 24:',
        '        if water < 0.75:',
        '            use_item(Items.Water, 1)',
        '    elif stock >= 12:',
        '        if water < 0.50:',
        '            use_item(Items.Water, 1)',
        '    elif stock >= 9 and water < 0.25:',
        '        use_item(Items.Water, 1)',
        '',
        '',
        'def reject():',
        '    return 0',
        '',
        '',
        'def reuse_grass():',
        '    return 1',
        '',
        '',
        'def cross_grass():',
        '    return 1',
        '',
        '',
    ]

    # Emit sweep_ramp (calls vr_i) and sweep_end (calls ve_i with clear())
    def emit_sweep(fn_name, visit_prefix, check_ret):
        out = [f'def {fn_name}():']
        for i in ORDER:
            if i not in core_set:
                out.append(f'    global wish_{i}')
        if check_ret:
            out.append(f'    if {visit_prefix}_{ORDER[0]}():')
            out.append('        return True')
        else:
            out.append(f'    {visit_prefix}_{ORDER[0]}()')

        def adv(pos, rem, end):
            if not rem:
                for step in directions(local[pos], local[end]):
                    yield f'move({step})'
                if end != ORDER[0]:
                    if check_ret:
                        yield f'if {visit_prefix}_{end}():'
                        yield '    return True'
                    else:
                        yield f'{visit_prefix}_{end}()'
                return
            i, *rest = rem
            yield f'if dirty_{i}:'
            for step in directions(local[pos], local[i]):
                yield f'    move({step})'
            yield f'    visit_s_{i}()'
            for line in adv(i, rest, end):
                yield '    ' + line
            yield 'else:'
            yield f'    wish_{i} = None'
            for line in adv(pos, rest, end):
                yield '    ' + line

        for first, *rest, final in sweep_segments():
            for line in adv(first, rest, final):
                out.append('    ' + line)
        if check_ret:
            out.append('    return False')
        out.append('')
        out.append('')
        return out

    # Emit ultra-lean INLINED sweep_fast(laps):
    # All 14 core visits inlined directly inside `for _ in range(laps):` with split growing_i hot path!
    def emit_inline_core(i, indent):
        ind = indent
        return [
            f'{ind}if growing_{i}:',
            f'{ind}    if not can_harvest():',
            f'{ind}        w = get_water()',
            f'{ind}        if w < 0.90:',
            f'{ind}            hydrate_steady(w)',
            f'{ind}        while not can_harvest():',
            f'{ind}            continue',
            f'{ind}    harvest()',
            f'{ind}    c = wish_{i}',
            f'{ind}    if c:',
            f'{ind}        wish_{i} = None',
            f'{ind}        plant(c)',
            f'{ind}        entity_{i} = c',
            f'{ind}        growing_{i} = 0',
            f'{ind}    else:',
            f'{ind}        w = get_water()',
            f'{ind}        if w < {steady_ceil}:',
            f'{ind}            hydrate_steady(w)',
            f'{ind}        plant(CARROT)',
            f'{ind}        while not decode[get_companion()]():',
            f'{ind}            harvest()',
            f'{ind}            plant(CARROT)',
            f'{ind}else:',
            f'{ind}    c = wish_{i}',
            f'{ind}    e = entity_{i}',
            f'{ind}    if c:',
            f'{ind}        wish_{i} = None',
            f'{ind}        if e != c:',
            f'{ind}            if e != GRASS:',
            f'{ind}                harvest()',
            f'{ind}            plant(c)',
            f'{ind}            entity_{i} = c',
            f'{ind}    else:',
            f'{ind}        if e != GRASS:',
            f'{ind}            harvest()',
            f'{ind}        w = get_water()',
            f'{ind}        if w < {steady_ceil}:',
            f'{ind}            hydrate_steady(w)',
            f'{ind}        plant(CARROT)',
            f'{ind}        while not decode[get_companion()]():',
            f'{ind}            harvest()',
            f'{ind}            plant(CARROT)',
            f'{ind}        growing_{i} = 1',
            f'{ind}        entity_{i} = None',
        ]

    def emit_sweep_fast_inlined():
        out = ['def sweep_fast(laps):']
        for i in ORDER:
            out.append(f'    global wish_{i}')
            if i in core_set:
                out.append(f'    global entity_{i}')
                out.append(f'    global growing_{i}')
        out.append('    for _ in range(laps):')
        out.extend(emit_inline_core(ORDER[0], '        '))

        def adv_fast(pos, rem, end, base_ind):
            if not rem:
                for step in directions(local[pos], local[end]):
                    out.append(f'{base_ind}move({step})')
                return
            i, *rest = rem
            out.append(f'{base_ind}if dirty_{i}:')
            for step in directions(local[pos], local[i]):
                out.append(f'{base_ind}    move({step})')
            out.append(f'{base_ind}    visit_s_{i}()')
            adv_fast(i, rest, end, base_ind + '    ')
            out.append(f'{base_ind}else:')
            out.append(f'{base_ind}    wish_{i} = None')
            adv_fast(pos, rest, end, base_ind + '    ')

        # Note: emit each segment's support moves at current indent, then emit next core at top loop indent!
        # That prevents nesting core code inside `if dirty_i:` branches (zero code blowup!).
        for first, *rest, final in sweep_segments():
            adv_fast(first, rest, final, '        ')
            if final != ORDER[0]:
                out.extend(emit_inline_core(final, '        '))
        out.append('')
        out.append('')
        return out

    lines.extend(emit_sweep('sweep_ramp', 'vr', False))
    lines.extend(emit_sweep_fast_inlined())
    lines.extend(emit_sweep('sweep_end', 've', True))

    # Decode table (shared)
    lines.extend(decode_sources(origins, local, warm=False))
    lines.extend(['', ''])

    # Per-core visit functions: vr_i (ramp), ve_i (end with clear()); vf_i is inlined in sweep_fast!
    for i in ORDER:
        if i in core_set:
            lines.extend([
                f'def vr_{i}():',
                f'    global wish_{i}',
                f'    global entity_{i}',
                f'    global growing_{i}',
                f'    global soil_{i}',
                f'    e = entity_{i}',
                f'    if growing_{i}:',
                '        if not can_harvest():',
                '            w = get_water()',
                '            if w < 0.90:',
                '                hydrate_ramp(w)',
                '            while not can_harvest():',
                '                continue',
                '        harvest()',
                '        e = None',
                f'    elif not soil_{i}:',
                '        till()',
                f'        soil_{i} = True',
                '        e = None',
                f'    c = wish_{i}',
                '    if c:',
                f'        wish_{i} = None',
                '        if e != c:',
                '            if e and e != GRASS:',
                '                harvest()',
                '            plant(c)',
                f'        entity_{i} = c',
                f'        growing_{i} = 0',
                '        return',
                '    if e and e != GRASS:',
                '        harvest()',
                '    w = get_water()',
                '    if w < 0.90:',
                '        hydrate_ramp(w)',
                '    plant(CARROT)',
                '    while not decode[get_companion()]():',
                '        harvest()',
                '        plant(CARROT)',
                f'    growing_{i} = 1',
                f'    entity_{i} = None',
                '',
                '',
            ])
            lines.extend([
                f'def ve_{i}():',
                f'    global wish_{i}',
                f'    global entity_{i}',
                f'    global growing_{i}',
                '    if num_items(Items.Carrot) >= 2000000000:',
                '        clear()',
                '        return True',
                f'    if growing_{i}:',
                '        if not can_harvest():',
                '            w = get_water()',
                '            if w < 0.90:',
                '                hydrate_steady(w)',
                '            while not can_harvest():',
                '                continue',
                '        harvest()',
                f'        c = wish_{i}',
                '        if c:',
                f'            wish_{i} = None',
                '            plant(c)',
                f'            entity_{i} = c',
                f'            growing_{i} = 0',
                '            return False',
                '    else:',
                f'        c = wish_{i}',
                f'        e = entity_{i}',
                '        if c:',
                f'            wish_{i} = None',
                '            if e != c:',
                '                if e != GRASS:',
                '                    harvest()',
                '                plant(c)',
                f'                entity_{i} = c',
                '            return False',
                '        if e != GRASS:',
                '            harvest()',
                '    w = get_water()',
                f'    if w < {steady_ceil}:',
                '        hydrate_steady(w)',
                '    plant(CARROT)',
                '    while not decode[get_companion()]():',
                '        harvest()',
                '        plant(CARROT)',
                f'    growing_{i} = 1',
                f'    entity_{i} = None',
                '    return False',
                '',
                '',
            ])
        else:
            if defer_outer_untill:
                lines.extend([
                    f'def visit_s_{i}():',
                    f'    global wish_{i}',
                    f'    global entity_{i}',
                    f'    global dirty_{i}',
                    f'    global soil_{i}',
                    f'    c = wish_{i}',
                    f'    wish_{i} = None',
                    f'    dirty_{i} = False',
                    f'    if entity_{i} and entity_{i} != GRASS:',
                    '        harvest()',
                    '    if c == GRASS:',
                    f'        if soil_{i}:',
                    '            till()',
                    f'            soil_{i} = False',
                    '    else:',
                    '        plant(c)',
                    f'    entity_{i} = c',
                    '',
                    '',
                ])
            else:
                lines.extend([
                    f'def visit_s_{i}():',
                    f'    global wish_{i}',
                    f'    global entity_{i}',
                    f'    global dirty_{i}',
                    f'    c = wish_{i}',
                    f'    wish_{i} = None',
                    f'    dirty_{i} = False',
                    f'    if entity_{i} != GRASS:',
                    '        harvest()',
                    '    if c != GRASS:',
                    '        plant(c)',
                    f'    entity_{i} = c',
                    '',
                    '',
                ])

    # Claims + entity constants
    lines.extend(claims())
    lines.extend(['CARROT = Entities.Carrot', '', ''])

    # Zero-waste warmup with drone-global arrays (initialized post-spawn so spawn_drone stays O(1)!),
    # hoisted WARM_NEAR scan loop, and finishing handoff check ONLY on state changes!
    init_ready = [99999 if i in GRASS else 0 for i in range(32)]
    pos_ord = {li: idx for idx, li in enumerate(ORDER)}
    outer_list = tuple(i for i in ORDER if i not in core_set)
    core_list = tuple(i for i in ORDER if i in core_set)

    lines.extend([
        'w_q = None',
        'w_ck = None',
        'w_plants = None',
        'w_soil = None',
        'w_comp = None',
        'w_ready = None',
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
        '    if sowing_outer:',
        '        w_ready[at] = 0',
    ])
    if not defer_outer_untill:
        lines.extend([
            '    elif w_soil[at]:',
            '        w_ready[at] = 0',
        ])
    lines.extend([
        '    else:',
        '        w_ready[at] = 99999',
        '',
        '',
        'def take_q(at, other, kind):',
        '    if other < 0:',
        '        return other != -3',
        '    if w_plants[other] == CARROT:',
        '        next_site = other',
        '        while next_site >= 0:',
        '            if next_site == at:',
        '                return False',
        '            if w_plants[next_site] != CARROT:',
        '                break',
        '            next_site = w_comp[next_site]',
        '    q = w_q[other]',
        '    was_empty = not q',
        '    q.append(at)',
        '    if was_empty and w_plants[other] != CARROT:',
        '        if w_plants[other] != kind:',
        '            w_ready[other] = 0',
        '        else:',
        '            w_ready[other] = 99999',
        '    return True',
        '',
        '',
        'def warmup(decode_goal):',
        '    global w_q',
        '    global w_ck',
        '    global w_plants',
        '    global w_soil',
        '    global w_comp',
        '    global w_ready',
        '    q_list = []',
        '    for _ in range(32):',
        '        q_list.append([])',
        '    comp_kind = [' + ', '.join(['None'] * 32) + ']',
        '    growing_until = [' + ', '.join(['0'] * 32) + ']',
        '    plants = [' + ', '.join(['GRASS'] * 32) + ']',
        '    soil = [' + ', '.join(['False'] * 32) + ']',
        '    companion = [' + ', '.join(['-3'] * 32) + ']',
        f'    ready_at = {init_ready!r}',
        '    w_q = q_list',
        '    w_ck = comp_kind',
        '    w_plants = plants',
        '    w_soil = soil',
        '    w_comp = companion',
        '    w_ready = ready_at',
        f'    cursor = {ORDER[0]}',
        '    for step in START_APPROACH:',
        '        move(step)',
        '    outer_live = 0',
        '    outer_soil = 0',
        '    outer_stopped = False',
        '    finishing = False',
        '    sowing_outer = True',
        '    while True:',
        '        if outer_stopped and not finishing:',
    ])
    if defer_outer_untill:
        lines.append('            if not outer_live:')
    else:
        lines.append('            if not outer_live and not outer_soil:')
    lines.extend([
        '                finishing = True',
        '                for ci in CORE_LIST:',
        '                    update_tile_ready(ci, False, True)',
        '        if finishing:',
        '            ready_handoff = True',
        '            init_wish = [' + ', '.join(['None'] * 32) + ']',
        '            for ci in CORE_LIST:',
        '                if plants[ci] == CARROT:',
        '                    sp = companion[ci]',
        '                    if sp >= 0:',
        '                        ck = comp_kind[ci]',
        '                        if plants[sp] != ck:',
        '                            ready_handoff = False',
        '                            break',
        '                        if ORD_POS[sp] < ORD_POS[ci]:',
        '                            if init_wish[sp] and init_wish[sp] != ck:',
        '                                ready_handoff = False',
        '                                break',
        '                            init_wish[sp] = ck',
        '            if ready_handoff:',
        f'                for step in WARM_PATHS[cursor][{ORDER[0]}]:',
        '                    move(step)',
        '                resume_sweep(plants, soil, init_wish)',
        '                return',
        '        near = WARM_NEAR[cursor]',
        '        chosen = -1',
        '        while True:',
        '            now = get_time()',
        '            if not outer_stopped and now >= ' + str(t_open) + ':',
        '                outer_stopped = True',
        '                sowing_outer = False',
        '                for oi in OUTER_LIST:',
        '                    update_tile_ready(oi, False, False)',
        '                break',
        '            for at in near:',
        '                if ready_at[at] <= now:',
        '                    chosen = at',
        '                    break',
        '            if chosen >= 0:',
        '                break',
        '        if chosen < 0:',
        '            continue',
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
        '                elif (WARM_CORE[at] and not finishing) or (not WARM_CORE[at] and sowing_outer):',
        '                    if WARM_CORE[at]:',
        '                        w = get_water()',
        '                        if w < 0.90:',
        '                            w = hydrate_ramp(w)',
        '                            if w > 1.0:',
        '                                w = 1.0',
        '                    else:',
        '                        w = 0',
        '                    plant(CARROT)',
        '                    sp2, k2 = decode_goal[get_companion()]',
        '                    while not take_q(at, sp2, k2):',
        '                        harvest()',
        '                        plant(CARROT)',
        '                        sp2, k2 = decode_goal[get_companion()]',
        '                    plants[at] = CARROT',
        '                    companion[at] = sp2',
        '                    comp_kind[at] = k2',
        '                    if not WARM_CORE[at]:',
        '                        outer_live += 1',
        f'                    gu = get_time() + {est_factor} / (1 + 4 * w)',
        '                    growing_until[at] = gu',
        '                    if sp2 < 0 or plants[sp2] == k2:',
        '                        ready_at[at] = gu',
        '                    else:',
        '                        ready_at[at] = 99999',
        '                else:',
    ])
    if not defer_outer_untill:
        lines.extend([
            '                    if not WARM_CORE[at] and soil[at]:',
            '                        till()',
            '                        soil[at] = False',
            '                        outer_soil -= 1',
            '                        plants[at] = GRASS',
        ])
    lines.extend([
        '                    ready_at[at] = 99999',
        '            else:',
        '                if WARM_CORE[at]:',
        '                    w = get_water()',
        '                    if w < 0.90:',
        '                        hydrate_ramp(w)',
        f'                gu = get_time() + {retry_bump}',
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
        '        elif (WARM_CORE[at] and not finishing) or (not WARM_CORE[at] and sowing_outer):',
        '            if not soil[at]:',
        '                till()',
        '                soil[at] = True',
        '                if not WARM_CORE[at]:',
        '                    outer_soil += 1',
        '            elif kind and kind != GRASS:',
        '                harvest()',
        '            if WARM_CORE[at]:',
        '                w = get_water()',
        '                if w < 0.90:',
        '                    w = hydrate_ramp(w)',
        '                    if w > 1.0:',
        '                        w = 1.0',
        '            else:',
        '                w = 0',
        '            plant(CARROT)',
        '            sp2, k2 = decode_goal[get_companion()]',
        '            while not take_q(at, sp2, k2):',
        '                harvest()',
        '                plant(CARROT)',
        '                sp2, k2 = decode_goal[get_companion()]',
        '            plants[at] = CARROT',
        '            companion[at] = sp2',
        '            comp_kind[at] = k2',
        '            if not WARM_CORE[at]:',
        '                outer_live += 1',
        f'            gu = get_time() + {est_factor} / (1 + 4 * w)',
        '            growing_until[at] = gu',
        '            if sp2 < 0 or plants[sp2] == k2:',
        '                ready_at[at] = gu',
        '            else:',
        '                ready_at[at] = 99999',
        '        else:',
    ])
    if not defer_outer_untill:
        lines.extend([
            '            if not WARM_CORE[at] and soil[at]:',
            '                if kind and kind != GRASS:',
            '                    harvest()',
            '                till()',
            '                soil[at] = False',
            '                outer_soil -= 1',
            '                plants[at] = GRASS',
        ])
    lines.extend([
        '            ready_at[at] = 99999',
        '',
        '',
    ])

    # resume_sweep: hand off live inner Carrots, entities, soils, wishes!
    lines.append('def resume_sweep(plants, soil, init_wish):')
    for i in ORDER:
        lines.append(f'    global entity_{i}')
        lines.append(f'    global wish_{i}')
        if i in core_set:
            lines.append(f'    global growing_{i}')
            lines.append(f'    global soil_{i}')
        else:
            lines.append(f'    global dirty_{i}')
            if defer_outer_untill:
                lines.append(f'    global soil_{i}')
    for i in ORDER:
        lines.append(f'    wish_{i} = init_wish[{i}]')
        if i in core_set:
            lines.append(f'    soil_{i} = soil[{i}]')
            lines.append(f'    if plants[{i}] == CARROT:')
            lines.append(f'        growing_{i} = 1')
            lines.append(f'        entity_{i} = None')
            lines.append('    else:')
            lines.append(f'        growing_{i} = 0')
            lines.append(f'        entity_{i} = plants[{i}]')
        else:
            lines.append(f'    entity_{i} = plants[{i}]')
            lines.append(f'    dirty_{i} = False')
            if defer_outer_untill:
                lines.append(f'    soil_{i} = soil[{i}]')
    lines.extend(['', ''])

    # Warm decode table (must cover B_3 of ALL 28 ORDER tiles!)
    world_grass = {shift(origin, local[i]) for origin in origins for i in GRASS}
    warm_reachable = {
        (local[i][0] + dx, local[i][1] + dy)
        for i in ORDER
        for dx, dy in product(range(-3, 4), repeat=2)
        if 0 < abs(dx) + abs(dy) <= 3
    }
    warm_targets = []
    for cell in sorted(warm_reachable):
        if cell in local:
            at = local.index(cell)
            warm_targets.append((cell, -1 if at in GRASS else at))
        else:
            warm_targets.append((cell, -2 if shift(cell, (0, 0)) in world_grass else -3))
    lines.append('def build_warm_decode(x, y):')
    wx_names = {xv: f'x_{xv + 10}' for xv in sorted({p[0] for p, _ in warm_targets})}
    wy_names = {yv: f'y_{yv + 10}' for yv in sorted({p[1] for p, _ in warm_targets})}
    for axis, names in [('x', wx_names), ('y', wy_names)]:
        for offset, name in names.items():
            lines.append(f'    {name} = ({axis} + ({offset})) % 32')
    for idx_t, ((tx, ty), _) in enumerate(warm_targets):
        lines.append(f'    p_{idx_t} = ({wx_names[tx]}, {wy_names[ty]})')
    lines.append('    return {')
    for idx_t, (_, at) in enumerate(warm_targets):
        for kind in KINDS:
            target = at if at >= 0 or kind == 'Grass' else -3
            lines.append(f'        (Entities.{kind}, p_{idx_t}): ({target}, {kind.upper()}),')
    lines.append('    }')
    lines.extend(['', ''])

    # Paths & tables
    grid = [[directions(a, b) for b in local] for a in local]
    paths = {path: f'path_{i}' for i, path in enumerate(sorted({path for row in grid for path in row}))}
    for path, name in paths.items():
        lines.append(f'{name} = {path_literal(path)}')
    lines.append('WARM_PATHS = (')
    for row in grid:
        lines.append('    (' + ', '.join(paths[path] for path in row) + '),')
    lines.append(')')
    lines.append('WARM_NEAR = (')
    n_ord = len(ORDER)
    for a_idx, a in enumerate(local):
        p_a = pos_ord.get(a_idx, 0)
        if order_fwd_near:
            near = sorted((distance(a, local[i]), (pos_ord[i] - p_a) % n_ord, i) for i in ORDER)
            lines.append('    ' + repr(tuple(i for _, _, i in near)) + ',')
        else:
            near = sorted((distance(a, local[i]), i) for i in ORDER)
            lines.append('    ' + repr(tuple(i for _, i in near)) + ',')
    lines.append(')')
    lines.append(f'WARM_CORE = {tuple(i in core_set for i in range(32))!r}')
    lines.append(f'CORE_LIST = {core_list!r}')
    lines.append(f'OUTER_LIST = {outer_list!r}')
    ord_pos_arr = tuple(pos_ord.get(i, 99) for i in range(32))
    lines.append(f'ORD_POS = {ord_pos_arr!r}')
    start_app = directions((0, 0), local[ORDER[0]])
    lines.append(f'START_APPROACH = {path_literal(start_app)}')
    lines.extend(['', ''])

    # Origins / Children / Approach
    lines.append(f'ORIGINS = {tuple(origins)!r}')
    lines.append(f'CHILDREN = {tuple(map(tuple, children))!r}')
    lines.append('APPROACH = (')
    for path in approach:
        lines.append('    ' + path_literal(path) + ',')
    lines.append(')')
    lines.extend(['', ''])

    # Global per-tile state
    for i in ORDER:
        lines.append(f'wish_{i} = None')
        lines.append(f'entity_{i} = GRASS')
        if i in core_set:
            lines.append(f'growing_{i} = 0')
            lines.append(f'soil_{i} = False')
        else:
            lines.append(f'dirty_{i} = False')
            if defer_outer_untill:
                lines.append(f'soil_{i} = False')
    lines.extend(['', '', 'if __name__ == "__main__":', '    lb_carrots()', ''])

    return '\n'.join(lines)




def generate(params, template):
    if params.get('mode') == 'wave5_ready_bulk':
        return build_prototype(
            t_open=params.get('t_open', 36),
            est_factor=params.get('est_factor', 6.0),
            retry_bump=params.get('retry_bump', 0.20),
            ramp_laps=params.get('ramp_laps', 12),
            fast_laps=params.get('fast_laps', 38),
            steady_ceil=params.get('steady_ceil', 0.75),
            defer_outer_untill=params.get('defer_outer_untill', False),
            order_fwd_near=params.get('order_fwd_near', False),
            finish=params.get('finish'),
        )
    origins, local = partition()
    children, approach = spawn_tree(origins)
    entry, visits = template.split('\n#@core\n')
    core, support_and_warm = visits.split('\n#@support\n')
    support, warm_template = support_and_warm.split('\n#@warm\n')
    warm = params.get('warm_seconds', 0)
    if warm:
        start = '    warmup(build_warm_decode(x, y))'
    else:
        start = '\n'.join(f'    move({step})' for step in directions((0, 0), local[ORDER[0]]))
    entry = entry.replace('    #@start', start)
    entry = entry.replace('CHECK_LAP', str(params['check_lap'])).replace('MIN_WATER', str(params['min_water']))
    entry = entry.replace('本地验收中。', params.get('finish', '本地验收中。'))
    lines = [entry.rstrip(), '', '', *sweep_sources(local), '', '', *decode_sources(origins, local), '', '']
    lines.extend(visit_sources(core, support))
    lines.extend(claims())
    if warm:
        lines.extend(warm_sources(origins, local, warm_template, warm))
    lines.extend((f'ORIGINS = {tuple(origins)!r}', f'CHILDREN = {tuple(map(tuple, children))!r}', 'APPROACH = ('))
    lines.extend('    (' + ''.join(f'{step}, ' for step in path) + '),' for path in approach)
    lines.extend((')', '', '', *state_sources(), '', '', 'if __name__ == "__main__":', '    lb_carrots()', ''))
    return '\n'.join(lines)
