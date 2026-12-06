from __builtins__ import *
# 全科技功能初版；来源 lb_hay.py，本地对照见docs/script-rate-validation.md。
# 32×32保持已验证的32组双锚点伴生草与4/8间距；其他尺寸按单元份额拆分，主机取最后一份。

def active(item, target):
    return target == -1 or num_items(item) < target


def hay(target=-1):
    set_world_size(0)
    clear()
    if not active(Items.Hay, target):
        return
    cols = pair_columns(get_world_size())
    rows = pair_rows(get_world_size())
    pair_count = rows * cols
    if pair_count == 0:
        clear()
        size = get_world_size()
        while active(Items.Hay, target):
            for _ in range(size):
                for _ in range(size):
                    harvest_ready_grass()
                    move(East)
                move(North)
        return
    workers = min(max_drones(), pair_count)
    handles = []
    # 除主机外的份额先派工；容量不足时按同一顺序就地执行，不丢分区。
    for owner in range(0, workers - 1):
        first = owner * pair_count // workers
        count = (owner + 1) * pair_count // workers - first
        worker = spawn_drone(hay_share, first, count, target, cols)
        if worker == None:
            hay_share(first, count, target, cols)
        else:
            handles.append(worker)
    # 主机取最后一份，余数并入，与前面的份额不重叠也不留空。
    last = (workers - 1) * pair_count // workers
    hay_share(last, pair_count - last, target, cols)
    for worker in handles:
        wait_for(worker)
    if not active(Items.Hay, target):
        quick_print("hay done hay=", num_items(Items.Hay), " time=", get_time())


# 单元起点为 x=1+4k、y=1+8k；32×32时正好是原来的8列4行共32组。
def pair_columns(size):
    return (size + 2) // 4


def pair_rows(size):
    return (size + 5) // 8


def pair_base_x(index, cols):
    return 1 + (index % cols) * PAIR_DX


def pair_base_y(index, cols):
    return 1 + (index // cols) * PAIR_DY


def hay_share(first, count, target, cols):
    size = get_world_size()
    # 先补齐本份额的伴生支撑，之后在同一批单元上轮流收获。
    index = first
    while index < first + count:
        if not active(Items.Hay, target):
            return
        goto(pair_base_x(index, cols), pair_base_y(index, cols))
        init_pair_support(get_pos_x(), get_pos_y())
        index = index + 1
    while active(Items.Hay, target):
        index = first
        while index < first + count:
            if not active(Items.Hay, target):
                return
            run_pair_pass(pair_base_x(index, cols), pair_base_y(index, cols), target, size)
            index = index + 1


PAIR_DX = 4
PAIR_DY = 8
PAIR_SUPPORT_OFFSETS = (
    (0, -3), (1, -2), (0, -2), (-1, -2),
    (-2, -1), (-1, -1), (0, -1), (1, -1), (2, -1),
    (3, 0), (2, 0), (1, 0), (-1, 0), (-2, 0), (-3, 0),
    (-3, 1), (-2, 1), (-1, 1), (1, 1), (2, 1), (3, 1),
    (2, 2), (1, 2), (0, 2), (-1, 2), (-2, 2),
    (-1, 3), (0, 3), (1, 3),
    (0, 4),
)


def goto(tx, ty):
    size = get_world_size()
    half = size // 2
    x = get_pos_x()
    y = get_pos_y()
    dx = (tx - x) % size
    if dx <= half:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(size - dx):
            move(West)
    dy = (ty - y) % size
    if dy <= half:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(size - dy):
            move(South)


# 单元的草位不能被任何伴生支撑覆盖，邻机按同一算式判断，避免互相清掉草。
def is_pair_cell(x, y):
    if (x + PAIR_DX - 1) % PAIR_DX != 0:
        return False
    if (y + PAIR_DY - 1) % PAIR_DY == 0:
        return True
    return (y + PAIR_DY - 2) % PAIR_DY == 0


def init_pair_support(base_x, base_y):
    # 分散单元间距为 x=4 / y=8；每个单元只初始化自身可能用到的伴生支撑区。
    size = get_world_size()
    for dx, dy in PAIR_SUPPORT_OFFSETS:
        x = (base_x + dx + size) % size
        y = (base_y + dy + size) % size
        if is_pair_cell(x, y):
            continue
        goto(x, y)
        entity = get_entity_type()
        if entity != Entities.Bush:
            if entity != None:
                harvest()
            plant(Entities.Bush)

    goto(base_x, base_y)
    plant(Entities.Grass)
    move(North)
    plant(Entities.Grass)
    move(South)


def run_pair_pass(base_x, base_y, target, size):
    north_y = (base_y + 1) % size
    goto(base_x, base_y)
    harvest_ready_grass()
    roll_bush_companion((base_x, north_y), target)
    move(North)

    harvest_ready_grass()
    roll_bush_companion((base_x, base_y), target)
    move(South)


def harvest_ready_grass():
    if not can_harvest():
        water_pair_slot()
    harvest()


def water_pair_slot():
    # 32 线程会同时抢水；只在仍有库存时补水，避免无水时反复调用。
    water = num_items(Items.Water)
    if water > 2:
        use_item(Items.Water, 3)
    elif water > 1:
        use_item(Items.Water, 2)
    elif water > 0:
        use_item(Items.Water)


def roll_bush_companion(blocked_pos, target):
    while active(Items.Hay, target):
        companion_entity, companion_pos = get_companion()
        if companion_entity == Entities.Bush and companion_pos != blocked_pos:
            break
        harvest()


if __name__ == "__main__":
    hay()
