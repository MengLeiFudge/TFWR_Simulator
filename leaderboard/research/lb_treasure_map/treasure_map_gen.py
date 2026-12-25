"""生成藏宝图榜脚本（R2 v3：64格平面状态机 + 0t标量移层 + 延续队列BFS + 64格静态父链 + 静态井口步进与逆序Bellman）。"""


def build_planar_source():
    lines = []

    # 1. Module-level scalar registers (0t)
    lines.append('state = None')
    lines.append('cur_s6 = None')
    lines.append('cur_s7 = None')
    lines.append('head = None')
    lines.append('tail_set = None')
    for prefix in ('o', 'b', 't', 'l4', 'l5', 'l6', 'l7', 'l8', 'v'):
        for i in range(64):
            lines.append(f'{prefix}_{i} = False')
    for prefix in ('w', 'p', 'dr', 'nxt'):
        for i in range(64):
            lines.append(f'{prefix}_{i} = None')

    # 2. Single 0t layer-shift function (used by both 'D' during parse AND layer advance during BFS)
    lines.append('')
    lines.append('def shift_in():')
    for prefix in ('o', 'b', 't', 'l4', 'l5', 'l6', 'l7', 'l8', 'v'):
        for i in range(64):
            lines.append(f'    global {prefix}_{i}')
    for i in range(64):
        lines.append(f'    o_{i} = b_{i}')
        lines.append(f'    b_{i} = t_{i}')
        lines.append(f'    t_{i} = l4_{i}')
        lines.append(f'    l4_{i} = l5_{i}')
        lines.append(f'    l5_{i} = l6_{i}')
        lines.append(f'    l6_{i} = l7_{i}')
        lines.append(f'    l7_{i} = l8_{i}')
        lines.append(f'    l8_{i} = v_{i}')
        lines.append(f'    v_{i} = False')

    # 3. 64 planar enter functions e_i (0t body)
    for i in range(64):
        lines.append('')
        lines.append(f'def e_{i}():')
        lines.append('    global state')
        lines.append(f'    global v_{i}')
        lines.append(f'    state = T_{i}')
        lines.append(f'    v_{i} = True')

    # 4. 64 planar drop functions dp_i (0t body: static shift_in + static e_i)
    for i in range(64):
        lines.append('')
        lines.append(f'def dp_{i}():')
        lines.append('    shift_in()')
        lines.append(f'    e_{i}()')

    # 5. 64 planar transition dicts T_i
    lines.append('')
    for y in range(8):
        row = y * 8
        nr = ((y + 1) % 8) * 8
        sr = ((y - 1) % 8) * 8
        for x in range(8):
            i = row + x
            ei = row + (x + 1) % 8
            wi = row + (x - 1) % 8
            ni = nr + x
            si = sr + x
            lines.append(
                f'T_{i} = {{"E": e_{ei}, "W": e_{wi}, "N": e_{ni}, "S": e_{si}, "D": dp_{i}}}'
            )

    # 6. Continuation-passing FIFO queue setters (0t body; 1t dynamic enqueue, 1t dynamic pop, 0t loop/if)
    lines.append('')
    lines.append('def set_head(fn):')
    lines.append('    global head')
    lines.append('    head = fn')

    for i in range(64):
        lines.append('')
        lines.append(f'def set_{i}(fn):')
        lines.append(f'    global nxt_{i}')
        lines.append(f'    nxt_{i} = fn')

    # 7. 4 root-step walk functions + 64 static parent-chain walk functions via_i
    for name, dname in (('mv_E', 'East'), ('mv_W', 'West'), ('mv_N', 'North'), ('mv_S', 'South')):
        lines.append('')
        lines.append(f'def {name}():')
        lines.append(f'    move({dname})')

    for i in range(64):
        lines.append('')
        lines.append(f'def via_{i}():')
        lines.append(f'    p_{i}()')
        lines.append(f'    move(dr_{i})')

    # 8. 64 BFS expansion functions ex_i (shared by L1-6, L7, L8 depth >= 2)
    for y in range(8):
        row = y * 8
        nr = ((y + 1) % 8) * 8
        sr = ((y - 1) % 8) * 8
        for x in range(8):
            i = row + x
            nbrs = [
                (row + (x + 1) % 8, 'East'),
                (row + (x - 1) % 8, 'West'),
                (nr + x, 'North'),
                (sr + x, 'South'),
            ]
            lines.append('')
            lines.append(f'def ex_{i}():')
            lines.append('    global cur_s6')
            lines.append('    global cur_s7')
            lines.append('    global tail_set')
            for j, _ in nbrs:
                lines.append(f'    global o_{j}')
                lines.append(f'    global p_{j}')
                lines.append(f'    global dr_{j}')
                lines.append(f'    global w_{j}')
            for j, dname in nbrs:
                lines.append(f'    if o_{j}:')
                lines.append(f'        if b_{j}:')
                lines.append(f'            w_{i}()')
                lines.append(f'            move({dname})')
                lines.append(f'            cur_s6 = s6_{j}')
                lines.append(f'            cur_s7 = s7_{j}')
                lines.append('            return')
                lines.append(f'        o_{j} = False')
                lines.append(f'        p_{j} = w_{i}')
                lines.append(f'        dr_{j} = {dname}')
                lines.append(f'        w_{j} = via_{j}')
                lines.append(f'        tail_set(ex_{j})')
                lines.append(f'        tail_set = set_{j}')
            lines.append(f'    nxt_{i}()')

    # 9. 64 L1-6 entry functions s6_i (zero-step + d=1 2-layer lookahead + continuation BFS)
    for y in range(8):
        row = y * 8
        nr = ((y + 1) % 8) * 8
        sr = ((y - 1) % 8) * 8
        for x in range(8):
            i = row + x
            nbrs = [
                (row + (x + 1) % 8, 'East', 'mv_E'),
                (row + (x - 1) % 8, 'West', 'mv_W'),
                (nr + x, 'North', 'mv_N'),
                (sr + x, 'South', 'mv_S'),
            ]
            lines.append('')
            lines.append(f'def s6_{i}():')
            lines.append('    global cur_s6')
            lines.append('    global cur_s7')
            lines.append('    global head')
            lines.append('    global tail_set')
            lines.append(f'    global o_{i}')
            for j, _, _ in nbrs:
                lines.append(f'    global o_{j}')
                lines.append(f'    global w_{j}')
            lines.append(f'    if b_{i}:')
            lines.append('        return')
            lines.append(f'    o_{i} = False')
            lines.append('    hit_mv = None')
            j0, d0, mv0 = nbrs[0]
            lines.append(f'    if o_{j0}:')
            lines.append(f'        if b_{j0}:')
            lines.append(f'            if t_{j0}:')
            lines.append(f'                move({d0})')
            lines.append(f'                cur_s6 = s6_{j0}')
            lines.append(f'                cur_s7 = s7_{j0}')
            lines.append('                return')
            lines.append(f'            hit_mv = {d0}')
            lines.append(f'            hit_s6 = s6_{j0}')
            lines.append(f'            hit_s7 = s7_{j0}')
            lines.append('            tail_set = set_head')
            lines.append('        else:')
            lines.append(f'            o_{j0} = False')
            lines.append(f'            w_{j0} = {mv0}')
            lines.append(f'            head = ex_{j0}')
            lines.append(f'            tail_set = set_{j0}')
            lines.append('    else:')
            lines.append('        tail_set = set_head')
            for j, dname, mvname in nbrs[1:]:
                lines.append(f'    if o_{j}:')
                lines.append(f'        if b_{j}:')
                lines.append(f'            if t_{j}:')
                lines.append(f'                move({dname})')
                lines.append(f'                cur_s6 = s6_{j}')
                lines.append(f'                cur_s7 = s7_{j}')
                lines.append('                return')
                lines.append('            if not hit_mv:')
                lines.append(f'                hit_mv = {dname}')
                lines.append(f'                hit_s6 = s6_{j}')
                lines.append(f'                hit_s7 = s7_{j}')
                lines.append('        else:')
                lines.append(f'            o_{j} = False')
                lines.append(f'            w_{j} = {mvname}')
                lines.append(f'            tail_set(ex_{j})')
                lines.append(f'            tail_set = set_{j}')
            lines.append('    if hit_mv:')
            lines.append('        move(hit_mv)')
            lines.append('        cur_s6 = hit_s6')
            lines.append('        cur_s7 = hit_s7')
            lines.append('        return')
            lines.append('    head()')

    # 10. 64 L7 & L8 entry functions s7_i (zero-step + d=1 immediate hit + continuation BFS)
    for y in range(8):
        row = y * 8
        nr = ((y + 1) % 8) * 8
        sr = ((y - 1) % 8) * 8
        for x in range(8):
            i = row + x
            nbrs = [
                (row + (x + 1) % 8, 'East', 'mv_E'),
                (row + (x - 1) % 8, 'West', 'mv_W'),
                (nr + x, 'North', 'mv_N'),
                (sr + x, 'South', 'mv_S'),
            ]
            lines.append('')
            lines.append(f'def s7_{i}():')
            lines.append('    global cur_s7')
            lines.append('    global head')
            lines.append('    global tail_set')
            lines.append(f'    global o_{i}')
            for j, _, _ in nbrs:
                lines.append(f'    global o_{j}')
                lines.append(f'    global w_{j}')
            lines.append(f'    if b_{i}:')
            lines.append('        return')
            lines.append(f'    o_{i} = False')
            j0, d0, mv0 = nbrs[0]
            lines.append(f'    if o_{j0}:')
            lines.append(f'        if b_{j0}:')
            lines.append(f'            move({d0})')
            lines.append(f'            cur_s7 = s7_{j0}')
            lines.append('            return')
            lines.append(f'        o_{j0} = False')
            lines.append(f'        w_{j0} = {mv0}')
            lines.append(f'        head = ex_{j0}')
            lines.append(f'        tail_set = set_{j0}')
            lines.append('    else:')
            lines.append('        tail_set = set_head')
            for j, dname, mvname in nbrs[1:]:
                lines.append(f'    if o_{j}:')
                lines.append(f'        if b_{j}:')
                lines.append(f'            move({dname})')
                lines.append(f'            cur_s7 = s7_{j}')
                lines.append('            return')
                lines.append(f'        o_{j} = False')
                lines.append(f'        w_{j} = {mvname}')
                lines.append(f'        tail_set(ex_{j})')
                lines.append(f'        tail_set = set_{j}')
            lines.append('    head()')

    # 11. 16 unrolled fresh-well walk functions fw_{tx}_{ty} + fresh_info table
    entries = []
    for ty in range(2, 6):
        for tx in range(2, 6):
            idx = ty * 8 + tx
            dx = tx - 3
            dy = ty - 3
            steps = []
            if dx > 0:
                steps.extend(['East'] * dx)
            elif dx < 0:
                steps.extend(['West'] * (-dx))
            if dy > 0:
                steps.extend(['North'] * dy)
            elif dy < 0:
                steps.extend(['South'] * (-dy))
            nd = len(steps)
            fn = f'fw_{tx}_{ty}'
            lines.append('')
            lines.append(f'def {fn}():')
            if nd == 0:
                lines.append('    return')
            elif nd == 1:
                lines.append(f'    move({steps[0]})')
            else:
                lines.append(f'    if -get_pos_z() > {nd}:')
                for k, d in enumerate(steps):
                    lines.append(f'        move({d})')
                    if k + 1 < nd:
                        lines.append('        dig()')
                lines.append('    else:')
                for d in steps:
                    lines.append(f'        move({d})')
            entries.append(f'({tx}, {ty}): (T_{idx}, s6_{idx}, s7_{idx}, {fn})')

    lines.append('')
    lines.append('fresh_info = (')
    lines.append('    None,')
    lines.append('    None,')
    for ty in range(2, 6):
        row_items = ['None', 'None']
        for tx in range(2, 6):
            idx = ty * 8 + tx
            row_items.append(f'(T_{idx}, s6_{idx}, s7_{idx}, fw_{tx}_{ty})')
        comma = ',' if ty < 5 else ''
        lines.append('    (' + ', '.join(row_items) + ')' + comma)
    lines.append(')')

    return '\n'.join(lines)


TEMPLATE = '''from __builtins__ import *
# 完整轮时间：{finish}


def lb_treasure_map():
    global state
    global cur_s6
    global cur_s7
    GOLD = Items.Gold
    move(East)
    move(North)
    move(East)
    move(North)
    move(East)
    move(North)
    is_fresh = True
    base_z = 0
    while True:
        if is_fresh:
            dig()
        pos = measure()
        while not pos:
            dig()
            pos = measure()
        z_tmap = get_pos_z() - 1
        tx, ty = pos
        state, cur_s6, cur_s7, fwalk = fresh_info[ty][tx]
        if is_fresh:
            fwalk()
        else:
            tunnel_reuse(tx, ty, base_z)
        for _ in range(get_pos_z() - z_tmap):
            dig()
        path = measure()
        pl = len(path)
        rem16 = 114984 - num_items(GOLD)
        if pl * 16 < rem16:
            if rem16 > {bellman_mid2_rem16}:
                if pl < {bellman_steady_len}:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            elif rem16 > {bellman_mid1_rem16}:
                if pl < {bellman_mid2_len}:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            elif rem16 > {bellman_1map_rem16}:
                if pl < {bellman_mid1_len}:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            else:
                clear()
                move(East)
                move(North)
                move(East)
                move(North)
                move(East)
                move(North)
                is_fresh = True
                base_z = 0
                continue
        for letter in path:
            state[letter]()
        dig()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s7()
        dig()
        shift_in()
        cur_s7()
        dig()
        harvest()
        if num_items(GOLD) >= 115000:
            return
        z_abs = -get_pos_z()
        z_rel = z_abs % 16
        if z_rel >= 14:
            cx = get_pos_x()
            cy = get_pos_y()
            if cx < 3:
                db = 3 - cx
            elif cx > 4:
                db = cx - 4
            else:
                db = 0
            if cy < 3:
                db += 3 - cy
            elif cy > 4:
                db += cy - 4
            if z_rel == 15:
                if db <= {reuse_z15_dist}:
                    is_fresh = False
                    base_z = z_abs - {reuse_base_z_offset}
                    continue
            elif db <= {reuse_z14_dist}:
                is_fresh = False
                base_z = z_abs - {reuse_base_z_offset}
                continue
        clear()
        move(East)
        move(North)
        move(East)
        move(North)
        move(East)
        move(North)
        is_fresh = True
        base_z = 0


def tunnel_reuse(tx, ty, base_z):
    x = get_pos_x()
    y = get_pos_y()
    dx = tx - x
    dy = ty - y
    if dx >= 0:
        adx = dx
        hx = East
    else:
        adx = -dx
        hx = West
    if dy >= 0:
        ady = dy
        hy = North
    else:
        ady = -dy
        hy = South
    nd = adx + ady
    if not nd:
        return
    if nd == 1:
        if adx:
            move(hx)
        else:
            move(hy)
        return
    dz = -get_pos_z() - base_z
    if adx > 4:
        tdx = 8 - adx
        thx = West
        if hx == West:
            thx = East
    else:
        tdx = adx
        thx = hx
    if ady > 4:
        tdy = 8 - ady
        thy = South
        if hy == South:
            thy = North
    else:
        tdy = ady
        thy = hy
    if nd * 675 < (tdx + tdy) * 200 + dz * 475:
        left = nd
        for _ in range(adx):
            move(hx)
            left -= 1
            if left:
                dig()
        for _ in range(ady):
            move(hy)
            left -= 1
            if left:
                dig()
    else:
        for _ in range(tdx):
            move(thx)
        for _ in range(tdy):
            move(thy)


{builder}


if __name__ == "__main__":
    lb_treasure_map()
'''


def generate(params, template=None):
    if template is not None:
        raise ValueError('独立生成器不接受母版文件')
    return TEMPLATE.format(
        finish=params['finish'],
        reuse_z15_dist=int(params['reuse_z15_dist']),
        reuse_z14_dist=int(params['reuse_z14_dist']),
        reuse_base_z_offset=int(params['reuse_base_z_offset']),
        bellman_1map_rem16=int(params['bellman_1map_rem']) - 16,
        bellman_mid1_rem16=int(params['bellman_mid1_rem']) - 16,
        bellman_mid1_len=int(params['bellman_mid1_len']),
        bellman_mid2_rem16=int(params['bellman_mid2_rem']) - 16,
        bellman_mid2_len=int(params['bellman_mid2_len']),
        bellman_steady_len=int(params['bellman_steady_len']),
        builder=build_planar_source(),
    )
