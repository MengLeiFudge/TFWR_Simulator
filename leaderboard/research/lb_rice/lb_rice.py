"""生成稻米多机脚本。将行号、浇水策略和交错换带的路线在生成时展开。"""
from textwrap import indent


SIZE = 32
# 已收第二茬的行数、下一带提前播种的行数。
OVERLAP = ((16, 10), (18, 10), (20, 8))


def launch():
    lines = ['def lb_rice():', '    rice_16(0)']
    for step in (16, 8, 4, 2, 1):
        child = f'rice_{step // 2}' if step > 1 else 'rice_start'
        lines.extend(['', '', f'def rice_{step}(lo):',
                      f'    spawn_drone({child}, lo + {step})', f'    {child}(lo)'])
    lines.append('''

def rice_start(lo):
    # 每四列共用第二列的井口。距最浅黏土不足四层时由各列自行找土。
    center = lo // 4 * 4 + 1
    if center <= 16:
        for _ in range(center):
            move(East)
    else:
        for _ in range(32 - center):
            move(West)
    for _ in range(4):
        if get_pos_z() > -13:
            dig()
    if lo < center:
        move(West)
    else:
        for _ in range(lo - center):
            move(East)
    rice_worker(lo)''')
    return '\n'.join(lines)


def open_well(band):
    # 深度坐标向下为负。四个停挖点相差一层，越接近黏土，参与者越少。
    return f'''slot = col % 4
if slot == 0:
    move(East)
elif slot == 2:
    move(West)
elif slot == 3:
    move(West)
    move(West)
stop = -{16 * (band + 1)} + slot
while get_pos_z() > stop:
    if not dig():
        return
if slot == 0:
    move(West)
elif slot == 2:
    move(East)
elif slot == 3:
    move(East)
    move(East)'''


def wait_for_rice(name, level):
    return f'''def {name}(rank):
    if get_entity_type() != Entities.Rice:
        return False
    if get_water() < {level}:
        if num_items(Items.Water) > rank // 4 + 3:
            use_item(Items.Water)
    while not can_harvest():
        if get_entity_type() != Entities.Rice:
            return False
        for _ in range(16):
            pass
    return harvest()'''


def water(band, y, replant=False):
    # 复种越靠后，距第二次收割越近。末带只复种前缀，回访窗口从第 0 行起缩短。
    rank = f'(col + {y}) % 32 // 4'
    if band == 7 and replant:
        level = 0.29
        if y >= 7:
            level = 0.42
        elif y >= 4:
            level = 0.35
        # 其他机可能已用掉库存，单桶分支临取水前再读一次。
        return f'''if get_water() < {level}:
    stock = num_items(Items.Water)
    if stock >= 64:
        use_item(Items.Water, 2)
    elif {rank} + 4 < num_items(Items.Water):
        use_item(Items.Water)'''
    level = 0.15
    if replant:
        if band >= 4 and y >= 29:
            level = 0.46
        elif band >= 4 and y >= 26:
            level = (0.31, 0.33, 0.36)[y - 26]
        elif (band == 3 and y >= 23) or (band >= 4 and y >= 22):
            level = 0.3
    elif band >= 4 and (y < 6 or band == 7):
        level = 0.3
    condition = f'get_water() < {level}'
    if band == 1:
        condition += ' and get_time() >= 20'
    return f'''if {condition}:
    if num_items(Items.Water) > {rank} + 3:
        use_item(Items.Water)'''


def nest(condition, body):
    return f'if {condition}:\n' + indent(body, '    ')


def sow(band, y, limit=None):
    dig = 'while get_ground_type() != Grounds.Clay:\n'
    if limit is not None:
        dig += f'    if get_pos_z() <= -{limit}:\n        resume = {y}\n        break\n'
    dig += '    if not dig():\n        return\n'
    plant = 'plant(Entities.Rice)'
    if band and (band != 7 or y < 10):
        plant = nest(plant, water(band, y))
    if limit is None:
        return dig + plant
    ready = f'resume == {OVERLAP[band - 1][1]}'
    return nest(ready, dig + nest(ready, plant))


FINISH = '''if num_items(Items.Rice) >= 2000000:
    clear()
    return'''


def collect(y, replant_band=None, final=False):
    wait = 'rice_wait_tail' if y >= 18 else 'rice_wait'
    store = 'picked = ' if replant_band is not None else ''
    take = f'''if can_harvest():
    {store}harvest()
else:
    {store}{wait}((col + {y}) % 32)'''
    if replant_band is None:
        return take + ('\n' + FINISH if final else '')
    plant = 'plant(Entities.Rice)'
    if replant_band:
        plant += '\n' + water(replant_band, y, replant=True)
    # 成熟稻米已形成干梯田。换带会引发坍塌，挖完仍须确认露出黏土。
    second = 'dig()\n' + nest('get_ground_type() == Grounds.Clay', plant)
    if final:
        second = nest(f'{y} < replant and get_ground_type() == Grounds.Dry_Rice_Terrace', second)
    return take + '\n' + nest('picked', (FINISH + '\n' if final else '') + second)


def scan(rows, action):
    return '\n'.join(action(y) + '\nmove(North)' for y in rows)


def overlap(band):
    """从旧带第 0 行出发，在新带完成第一轮播种后回到第 0 行。"""
    cut, lead = OVERLAP[band - 1]
    # 越靠近尚未收割的旧稻，允许挖到的深度越浅。遇到深层黏土就回程补种。
    guarded = cut - 13 if band <= 2 else lead
    floor = 16 * (band + 1)

    def advance(y):
        limit = floor + cut - y - 6 if y >= guarded else None
        return sow(band, y, limit)

    def resume(y):
        if y < guarded:
            return 'move(North)'
        return nest(f'resume <= {y}', sow(band, y)) + '\nmove(North)'

    return '\n'.join([
        scan(range(cut), collect), *['move(North)'] * (SIZE - cut), open_well(band),
        *([f'resume = {lead}'] if guarded < lead else []),
        scan(range(lead), advance), *['move(North)'] * (cut - lead),
        scan(range(cut, SIZE), collect), *(resume(y) for y in range(lead)),
        scan(range(lead, SIZE), lambda y: sow(band, y)),
    ])


def full_band(band, final=False):
    parts = [scan(range(SIZE), lambda y: sow(band, y))]
    prefix = 0
    if final:
        # 各列收完前三行才读库存，快列会多复种。按全场剩余 29 行首茬估算缺口，另留 60 株余量。
        # 慢列读到的库存已包含快列的收成，至少复种七行，避免全场少几株又要开一带。
        prefix = 3
        row_yield = SIZE * 128
        first_crop = (SIZE - prefix) * row_yield
        reserve = 60 * 128
        parts.append(f'replant = {prefix}')
        parts.append(scan(range(prefix), lambda y: collect(y, band, final)))
        parts.append(f'''remaining = 2000000 - num_items(Items.Rice) - {first_crop}
replant = min({SIZE}, max(7, (remaining + {reserve}) // {row_yield}))''')
    parts.append(scan(range(prefix, SIZE), lambda y: collect(y, band, final)))
    parts.append(scan(range(SIZE), lambda y: collect(y, final=final)))
    return '\n'.join(parts)


def generate(params, source):
    work = [scan(range(SIZE), lambda y: sow(0, y))]
    for band in range(3):
        work.append(scan(range(SIZE), lambda y: collect(y, band)))
        work.append(overlap(band + 1))
    work.append(scan(range(SIZE), lambda y: collect(y, 3)))
    work.append(scan(range(SIZE), collect))
    for band in range(4, 7):
        work.extend([open_well(band), 'rice_late(col)'])
    work.extend([open_well(7), 'for band in range(7, 20):', indent(full_band(7, True), '    ')])
    return '\n\n\n'.join([
        'from __builtins__ import *\n# 完整轮时间：' + params['time'],
        launch(), wait_for_rice('rice_wait', 0.4), wait_for_rice('rice_wait_tail', 0.65),
        'def rice_late(col):\n' + indent(full_band(4), '    '),
        'def rice_worker(col):\n' + indent('\n'.join(work), '    '),
        'if __name__ == "__main__":\n    lb_rice()',
    ]) + '\n'
