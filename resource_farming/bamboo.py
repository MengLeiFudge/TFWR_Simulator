from __builtins__ import *
# 全科技功能版：单文件竹子入口，来源 lb_bamboo.py。
# 首遍把每格种成齐高竹桩（花节 4），再按 4/8/1 三档巡航切收；切回 1 时顺带补水。
# 分工：按当前田宽切行带，每行留一格起降位；机位不足的就地主机执行同一份。
# 首遍只做一次高度筛选，之后各份循环回收，竹桩与花节保持不变。

SELECT_WATER = 0.75
SWEEP_WATER = 0.25
INTERVAL = 3.0
LAP_LIMIT = 100
SEED_LIMIT = 256


def bamboo():
    set_world_size(0)  # ty: ignore[invalid-argument-type]  原版以 0 解除临时边长限制，后续扩田恢复生效。
    clear()
    size = get_world_size()
    if size < 4:
        quick_print("竹子：需要至少 4×4 的农场，当前田边 ", size)
        return
    if num_items(Items.Water) == 0:
        quick_print("竹子：水源为空，成熟等待会变长")
    workers = min(max_drones(), size)
    cost = get_cost(Entities.Bamboo)
    if cost == None:
        quick_print("竹子：请先解锁竹子。")
        return
    for item in cost:
        if num_items(item) < cost[item] * size * (size - 1):
            quick_print("竹子：播满全田需要更多水稻。")
            return
    ready = False
    batch = 0
    while True:
        ok = True
        handles = []
        for owner in range(workers - 1):
            y0 = owner * size // workers
            rows = (owner + 1) * size // workers - y0
            handle = spawn_drone(bamboo_band, y0, rows, ready)
            if handle == None:
                ok = bamboo_band(y0, rows, ready) and ok
            else:
                handles.append(handle)
        first = (workers - 1) * size // workers
        ok = bamboo_band(first, size - first, ready) and ok
        for handle in handles:
            ok = wait_for(handle) and ok
        quick_print("bamboo_batch", batch, ok, get_time(), num_items(Items.Bamboo))
        if not ok:
            quick_print("竹子：本批未完成，停止：检查机位、水量与土壤。", batch)
            return
        # 所有行已筛完，后续回收只重派切收工人，保留同一片竹桩。
        ready = True
        batch += 1


def bamboo_band(y0, rows, ready):
    hover(18)
    for _ in range((y0 - get_pos_y()) % get_world_size()):
        move(North)
    if not ready:
        if not bamboo_select(y0, rows):
            return False
    hover(1)
    last = get_time()
    bamboo_sweep(rows, SWEEP_WATER)
    for _ in range(4):
        for height in [4, 8, 1]:
            # 按每趟起点计时，上一趟巡回本身也计入生长间隔。
            while get_time() < last + INTERVAL:
                do_a_flip()
            last = get_time()
            hover(height)
            if height == 1:
                bamboo_sweep(rows, SWEEP_WATER)
            else:
                bamboo_sweep(rows, -1)
    return True


def bamboo_select(y0, rows):
    # 花节随竹桩保留；首两节统一为 4 和 8 后可以整片使用同一切割高度。
    size = get_world_size()
    selected = []
    for _ in range(rows):
        flags = []
        for x in range(size - 1):
            flags.append(False)
        selected.append(flags)
    left = rows * (size - 1)
    laps = 0
    while left > 0:
        hover(4)
        for row in range(rows):
            for x in range(size - 1):
                move(East)
                if not selected[row][x]:
                    seeded = False
                    if get_entity_type() != Entities.Bamboo:
                        if get_ground_type() != Grounds.Soil:
                            till()
                        if not bamboo_seed():
                            return False
                        seeded = True
                    elif measure() == 8:
                        selected[row][x] = True
                        left -= 1
                    elif measure() != 4:
                        harvest()
                        if not bamboo_seed():
                            return False
                        seeded = True
                    watered = bamboo_water(SELECT_WATER)
                    if seeded or watered:
                        hover(4)
            move(East)
            if row + 1 < rows:
                move(North)
        bamboo_return(rows, size)
        laps += 1
        if laps % 4 == 0:
            quick_print("bamboo_select", y0, left, get_time())
        if laps > LAP_LIMIT:
            quick_print("竹子：高度筛选未收敛，停止：", y0, left, get_time())
            return False
    return True


def bamboo_seed():
    # 播种后反复收割直到花节长到 4，和回收阶段的切割高度对齐。
    for _ in range(SEED_LIMIT):
        if not plant(Entities.Bamboo):
            quick_print("竹子：水稻不足或播种受阻。", get_pos_x(), get_pos_y())
            return False
        if measure() == 4:
            return True
        harvest()
    quick_print("竹子：播种未长到可切高度。", get_pos_x(), get_pos_y())
    return False


def bamboo_water(level):
    if get_water() < level:
        amount = 4
        if level < 0.5:
            amount = 1
        if num_items(Items.Water) >= amount:
            return use_item(Items.Water, amount)
    return False


def bamboo_sweep(rows, water_level):
    size = get_world_size()
    for row in range(rows):
        for x in range(size - 1):
            move(East)
            # 仅在切回高度 1 时浇水，避免供水把切花阶段的飞行高度重置。
            if water_level > 0:
                bamboo_water(water_level)
        move(East)
        if row + 1 < rows:
            move(North)
    bamboo_return(rows, size)


def bamboo_return(rows, size):
    if rows == size:
        move(North)
    else:
        for _ in range(rows - 1):
            move(South)


if __name__ == "__main__":
    bamboo()
