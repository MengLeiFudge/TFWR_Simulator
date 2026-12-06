from __builtins__ import *
# 全科技功能初版；来源 lb_sunflowers.py，本地对照见docs/script-rate-validation.md。
# 动态降瓣方案：整田播满（行带等分），逐格测量花瓣数，再按 15→7 瓣分批下降收割。
# 引擎加成条件（Sunflower.Harvest）：本株花瓣数等于全田最大值且田里至少10株；
# 并列的最大值都算命中，但一旦收到非最大值，下一次收割会再丢一次加成。
# 因此每个瓣档由主机逐个阶段派工并 wait_for 收齐，阶段之间天然硬同步。

WATER = 0.75
WATER_RESERVE = 32
ROUND_SECONDS = 240.0
PETALS_MAX = 15
PETALS_MIN = 7


def power_sunflower():
    set_world_size(0)
    clear()
    size = get_world_size()
    workers = min(max_drones(), size)
    if workers < 1:
        workers = 1
    # 加成要求田里同时有十株以上向日葵，整田播满后格数固定为 size²。
    if size * size < 10:
        quick_print("向日葵单田不足10格，加成不可达，按基础收益生产：", size)
    while True:
        before = num_items(Items.Power)
        if not sunflower_round(size, workers):
            quick_print("向日葵本轮失败，停止：", num_items(Items.Power))
            return
        if num_items(Items.Power) <= before:
            quick_print("向日葵本轮无入库，停止：", before)
            return


def sunflower_round(size, workers):
    # 整田一轮要播满一田花种，缺料时如实停下。
    cost = get_cost(Entities.Sunflower)
    if cost == None:
        quick_print("向日葵无法播种，停止。")
        return False
    for item in cost:
        if num_items(item) < cost[item] * size * size:
            quick_print("向日葵种子材料不足，停止：", item)
            return False
    deadline = get_time() + ROUND_SECONDS
    # 阶段一：整田播种并测量，各机回传自己行带的瓣数分组。
    buckets = []
    for _ in range(PETALS_MAX - PETALS_MIN + 1):
        buckets.append([])
    handles = []
    for owner in range(workers - 1):
        y0 = owner * size // workers
        rows = (owner + 1) * size // workers - y0
        handle = spawn_drone(measure_band, size, y0, rows, deadline)
        if handle == None:
            part = measure_band(size, y0, rows, deadline)
            if part == None:
                return False
            merge_buckets(buckets, part)
        else:
            handles.append(handle)
    y0 = (workers - 1) * size // workers
    part = measure_band(size, y0, size - y0, deadline)
    if part == None:
        return False
    merge_buckets(buckets, part)
    for handle in handles:
        part = wait_for(handle)
        if part == None:
            return False
        merge_buckets(buckets, part)
    # 阶段二到十：按 15→7 瓣逐个阶段收，每次等全部机位收完再降一档。
    for rank in range(PETALS_MAX - PETALS_MIN + 1):
        if not harvest_stage(size, buckets[rank], workers, deadline):
            return False
    return True


def merge_buckets(buckets, part):
    for rank in range(PETALS_MAX - PETALS_MIN + 1):
        cells = part[rank]
        index = 0
        while index < len(cells):
            buckets[rank].append(cells[index])
            index += 1


def measure_band(size, y0, rows, deadline):
    buckets = []
    for _ in range(PETALS_MAX - PETALS_MIN + 1):
        buckets.append([])
    for row in range(y0, y0 + rows):
        go(size, 0, row)
        for _ in range(size):
            if get_ground_type() != Grounds.Soil:
                till()
            if not plant(Entities.Sunflower):
                return None
            petals = measure()
            if petals == None or petals < PETALS_MIN or petals > PETALS_MAX:  # ty: ignore[unsupported-operator]  向日葵measure返回花瓣整数。
                return None
            rank = PETALS_MAX - petals  # ty: ignore[unsupported-operator]  向日葵measure返回花瓣整数。
            buckets[rank].append(get_pos_x())
            buckets[rank].append(row)
            if get_water() < WATER and num_items(Items.Water) > WATER_RESERVE:
                use_item(Items.Water, 4)
            move(East)
        if get_time() > deadline:
            return None
    return buckets


def harvest_stage(size, cells, workers, deadline):
    total = len(cells) // 2
    handles = []
    ok = True
    for owner in range(workers - 1):
        first = owner * total // workers
        end = (owner + 1) * total // workers
        part = take_cells(cells, first, end)
        handle = spawn_drone(harvest_cells, size, part, deadline)
        if handle == None:
            ok = harvest_cells(size, part, deadline) and ok
        else:
            handles.append(handle)
    first = (workers - 1) * total // workers
    part = take_cells(cells, first, total)
    ok = harvest_cells(size, part, deadline) and ok
    for handle in handles:
        ok = wait_for(handle) and ok
    return ok


def take_cells(cells, first, end):
    part = []
    index = first * 2
    while index < end * 2:
        part.append(cells[index])
        part.append(cells[index + 1])
        index += 2
    return part


def harvest_cells(size, cells, deadline):
    index = 0
    while index < len(cells):
        go(size, cells[index], cells[index + 1])
        while not can_harvest():
            if get_time() > deadline:
                return False
            do_a_flip()
        if not harvest():
            return False
        index += 2
    return True


def go(size, tx, ty):
    half = size // 2
    dx = (tx - get_pos_x()) % size
    if dx <= half:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(size - dx):
            move(West)
    dy = (ty - get_pos_y()) % size
    if dy <= half:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(size - dy):
            move(South)


if __name__ == "__main__":
    power_sunflower()
