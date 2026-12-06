from __builtins__ import *
# 全科技功能初版；来源 lb_cactus.py，本地对照见docs/script-rate-validation.md。
# 行带并行播种、按行排序，再并行按列排序。仙人掌从西往东、从南往北不降，
# 且全田成熟时，harvest() 会一次引爆整张田。

WATER = 0.75
WATER_RESERVE = 32
MATURE_SECONDS = 60.0


def cactus():
    set_world_size(0)
    clear()
    size = get_world_size()
    workers = min(max_drones(), size)
    while True:
        # 每格一株，播齐一田的种料不足时不开始。
        cost = get_cost(Entities.Cactus)
        if cost == None:
            quick_print("仙人掌无法播种，停止：", num_items(Items.Cactus))
            return
        for item in cost:
            if num_items(item) < cost[item] * size * size:
                quick_print("仙人掌种子材料不足，停止：", item)
                return
        before = num_items(Items.Cactus)
        # 各机播齐并排好各行。排完行再排列，同一行的左右大小关系仍成立：
        # 左列逐项不大于右列，分别排序后两列的第 k 小值仍保持该关系。
        if not dispatch(size, workers, True):
            quick_print("仙人掌播种失败，停止本田。")
            return
        if not dispatch(size, workers, False):
            quick_print("仙人掌：列排序失败。")
            return
        if not wait_grown(size):
            quick_print("仙人掌：全田成熟超时。")
            return
        # 四邻有序且全熟。只收一次，再核对整张田是否清空。
        harvest()
        left = count_cactus(size)
        if left > 0:
            quick_print("仙人掌整田没有一次收完，剩余株数：", left)
            return
        if num_items(Items.Cactus) <= before:
            quick_print("仙人掌本轮无入库，停止：", before)
            return


def dispatch(size, workers, rows):
    handles = []
    ok = True
    for owner in range(1, workers):
        lo = owner * size // workers
        hi = (owner + 1) * size // workers
        handle = spawn_drone(line_band, size, lo, hi, rows)
        if handle == None:
            ok = line_band(size, lo, hi, rows) and ok
        else:
            handles.append(handle)
    ok = line_band(size, 0, size // workers, rows) and ok
    for handle in handles:
        ok = wait_for(handle) and ok
    return ok


def line_band(size, lo, hi, rows):
    for index in range(lo, hi):
        if rows:
            if not plant_row(size, index):
                return False
            sort_span(size, East, West)
        else:
            go(size, index, 0)
            sort_span(size, North, South)
    return True


def plant_row(size, y):
    go(size, 0, y)
    for _ in range(size):
        entity = get_entity_type()
        if entity == None or entity == Entities.Grass:
            if get_ground_type() != Grounds.Soil:
                till()
            if not plant(Entities.Cactus):
                return False
        move(East)
    return True


def wait_grown(size):
    # 未成熟的植株会中断连锁，等整田成熟才收割。
    deadline = get_time() + MATURE_SECONDS
    while True:
        pending = 0
        for row in range(size):
            go(size, 0, row)
            for _ in range(size):
                if not can_harvest():
                    pending += 1
                    if get_water() < WATER and num_items(Items.Water) > WATER_RESERVE:
                        use_item(Items.Water, 4)
                move(East)
        if pending == 0:
            return True
        if get_time() > deadline:
            return False


def sort_span(size, forward, backward):
    # 冒泡：从西/南开始比较相邻两株；这一趟的最大值会移到末端。
    # 每趟少看一格。途中没有交换就说明整条线已经排好。
    for end in range(size - 1, 0, -1):
        changed = False
        left = measure()
        for _ in range(end):
            right = measure(forward)
            if left > right:
                swap(forward)
                changed = True
            else:
                left = right
            move(forward)
        for _ in range(end):
            move(backward)
        if not changed:
            break
    return 0


def count_cactus(size):
    # 整田单次收割的验收：收完场上不应再有仙人掌株。
    left = 0
    for row in range(size):
        go(size, 0, row)
        for _ in range(size):
            if get_entity_type() == Entities.Cactus:
                left += 1
            move(East)
    return left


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
    cactus()
