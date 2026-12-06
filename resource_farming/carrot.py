from __builtins__ import *
# 全科技功能初版；来源 lb_carrots.py，本地对照见docs/script-rate-validation.md。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 来源：enihsyou/The-Farmer-Was-Replaced，blob 0f9dcb9479abcf8219819eaa38c0bd6f785196b3。
# 32×32且32机时保留已验证的4×8区域级联；其他尺寸按整行份额拆分，主机取最后一份。

def active(item, target):
    return target == -1 or num_items(item) < target


def carrot(target=-1):
    set_world_size(0)
    clear()
    if not active(Items.Carrot, target):
        return
    size = get_world_size()
    if size == 32 and max_drones() >= 32:
        child = spawn_drone(straight_move_do(BLOCK_H, North, spawn_drone_task1(North, target)))
        if child == None:
            straight_move_do(BLOCK_H, North, spawn_drone_task1(North, target))()
        spawn_drone_task1(South, target)()
        if child != None:
            wait_for(child)
        return
    dispatch_bands(size, target)

W = 0.15
BLOCK_W, BLOCK_H = 4, 8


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


def dispatch_bands(size, target):
    workers = min(max_drones(), size)
    handles = []
    # 除主机外的份额先派工；容量不足时就地执行同一份额，不丢分区。
    for owner in range(0, workers - 1):
        y0 = owner * size // workers
        rows = (owner + 1) * size // workers - y0
        worker = spawn_drone(carrot_band, y0, rows, target)
        if worker == None:
            carrot_band(y0, rows, target)
        else:
            handles.append(worker)
    # 主机取最后一份，余数并入，与前面的份额不重叠也不留空。
    y0 = (workers - 1) * size // workers
    carrot_band(y0, size - y0, target)
    for worker in handles:
        wait_for(worker)


def carrot_band(y0, rows, target):
    goto(0, y0)
    carrot_region(target, 0, y0, get_world_size(), y0 + rows, False)


def traverse_rectangle(fn, w, h):
    fn()
    move(North)
    for i in range(w, 0, -2):
        for j in range(h, 1, -1):
            fn()
            if j != 2:
                move(North)
        move(East)
        for j in range(h, 1, -1):
            fn()
            if j != 2:
                move(South)
        if i != 2:
            move(East)
    move(South)
    for _ in range(1, w):
        fn()
        move(West)


def traverse_rectangle_if(fn, w, h):
    if fn():
        return False
    move(North)
    for i in range(w, 0, -2):
        for j in range(h, 1, -1):
            if fn():
                return False
            if j != 2:
                move(North)
        move(East)
        for j in range(h, 1, -1):
            if fn():
                return False
            if j != 2:
                move(South)
        if i != 2:
            move(East)
    move(South)
    for _ in range(1, w):
        if fn():
            return False
        move(West)

    return True


# 每次从自己的起始行开扫，避免下一轮进入邻机条带。
def band_sweep(fn, y0, rows):
    size = get_world_size()
    goto(0, y0)
    y = y0
    while y < y0 + rows:
        x = 0
        while x < size:
            fn()
            move(East)
            x = x + 1
        move(North)
        y = y + 1


def band_sweep_if(fn, y0, rows):
    size = get_world_size()
    goto(0, y0)
    y = y0
    while y < y0 + rows:
        x = 0
        while x < size:
            if fn():
                return False
            move(East)
            x = x + 1
        move(North)
        y = y + 1

    return True


def carrot_region(target, x_lower, y_lower, x_upper, y_upper, snake):
    wants = {}

    def on_eachcell():
        if not active(Items.Carrot, target):
            return
        t = (get_pos_x(), get_pos_y())

        # 满足当前位置的种植需求
        if t in wants:
            c = wants.pop(t)
            if get_entity_type() != c:
                harvest()
                if not plant(c):
                    return True
            return

        if get_water() < W and num_items(Items.Water) > 32:
            use_item(Items.Water, 4)
        while active(Items.Carrot, target):
            harvest()
            if not plant(Entities.Carrot):
                return True
            c, p = get_companion()
            x, y = p
            if not snake and (p == t or y < y_lower or y >= y_upper):
                break
            if x_lower <= x < x_upper and y_lower <= y < y_upper:
                if p in wants and wants[p] != c:
                    continue  # 和其他植物的请求种植的冲突
                wants[p] = c  # 标记格子接下来要种植的作物
                break
        return

    def first_round():
        till()
        on_eachcell()

    def while_round():
        if on_eachcell():
            quick_print("胡萝卜种植失败，本区域停止，等待补料后重新派工。")
            return True
        return not active(Items.Carrot, target)

    if snake:
        traverse_rectangle(first_round, x_upper - x_lower, y_upper - y_lower)
        while traverse_rectangle_if(while_round, x_upper - x_lower, y_upper - y_lower):
            continue
        return
    band_sweep(first_round, y_lower, y_upper - y_lower)
    while band_sweep_if(while_round, y_lower, y_upper - y_lower):
        continue


def straight_move_do(side_length, d, do):
    def fn():
        for _ in range(side_length):
            move(d)
        do()

    return fn


def spawn_drone_task1(face, target):
    def fn():
        child = spawn_drone(straight_move_do(BLOCK_H, face, spawn_drone_task2(target)))
        if child == None:
            straight_move_do(BLOCK_H, face, spawn_drone_task2(target))()
        spawn_drone_task2(target)()
        if child != None:
            wait_for(child)

    return fn


def spawn_drone_task2(target):
    def fn():
        child = spawn_drone(straight_move_do(BLOCK_W, East, spawn_drone_task3(East, target)))
        if child == None:
            straight_move_do(BLOCK_W, East, spawn_drone_task3(East, target))()
        spawn_drone_task3(West, target)()
        if child != None:
            wait_for(child)

    return fn


def spawn_drone_task3(face, target):
    def fn():
        children = []
        for _ in range(3):
            child = spawn_drone(carrot_region, target, get_pos_x(), get_pos_y(), get_pos_x() + BLOCK_W, get_pos_y() + BLOCK_H, True)
            if child == None:
                carrot_region(target, get_pos_x(), get_pos_y(), get_pos_x() + BLOCK_W, get_pos_y() + BLOCK_H, True)
            else:
                children.append(child)
            for _ in range(BLOCK_W):
                move(face)
        carrot_region(target, get_pos_x(), get_pos_y(), get_pos_x() + BLOCK_W, get_pos_y() + BLOCK_H, True)
        for child in children:
            wait_for(child)

    return fn


if __name__ == "__main__":
    carrot()
