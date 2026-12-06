from __builtins__ import *
# 全科技功能初版；来源 lb_wood.py，本地对照见docs/script-rate-validation.md。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 32×32且32机时保留已验证的4×8区域级联；其他尺寸按整行份额拆分，主机取最后一份。

def active(item, target):
    return target == -1 or num_items(item) < target


def wood(target=-1):
    global carrot_hay
    global carrot_wood
    set_world_size(0)
    clear()
    if not active(Items.Wood, target):
        return
    size = get_world_size()
    cost = get_cost(Entities.Carrot)
    carrot_hay = cost[Items.Hay]
    carrot_wood = cost[Items.Wood]
    if size == 32 and max_drones() >= 32:
        child = spawn_drone(straight_move_do(BLOCK_H, North, spawn_drone_task1(North, target)))
        if child == None:
            straight_move_do(BLOCK_H, North, spawn_drone_task1(North, target))()
        spawn_drone_task1(South, target)()
        if child != None:
            wait_for(child)
        return
    dispatch_bands(size, target)

W = 0.35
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
        worker = spawn_drone(wood_band, y0, rows, target)
        if worker == None:
            wood_band(y0, rows, target)
        else:
            handles.append(worker)
    # 主机取最后一份，余数并入，与前面的份额不重叠也不留空。
    y0 = (workers - 1) * size // workers
    wood_band(y0, size - y0, target)
    for worker in handles:
        wait_for(worker)


def wood_band(y0, rows, target):
    goto(0, y0)
    wood_region(target, y0, rows, get_world_size(), False)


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


def is_tree_pos(p):
    x, y = p
    return (x + y) % 2 == 0


def wood_region(target, y0, rows, w, snake):
    wants = {}

    def on_eachcell():
        if not active(Items.Wood, target):
            return
        t = (get_pos_x(), get_pos_y())

        # 满足当前位置的种植需求
        if t in wants:
            c = wants.pop(t)
            if get_entity_type() != c:
                harvest()
                # 启动期缺Carrot材料时保持原来的Bush退路。
                if c == Entities.Carrot and (num_items(Items.Hay) < carrot_hay or num_items(Items.Wood) < carrot_wood):
                    plant(Entities.Bush)
                else:
                    plant(c)
            return

        # 在树的位置种树，其他位置不管
        if is_tree_pos(t):
            # 只在树的位置浇水
            if get_water() < W and num_items(Items.Water) > 32:
                # 一次补满水位，库存检查仍为并发调用保留余量。
                use_item(Items.Water, 4)
            while active(Items.Wood, target):
                harvest()
                if not plant(Entities.Tree):
                    return
                c, p = get_companion()
                if not snake and (p == t or p[1] < y0 or p[1] >= y0 + rows):
                    break
                if is_tree_pos(p):
                    continue  #  和树的位置冲突
                if p in wants and wants[p] != c:
                    continue  # 和其他植物的请求种植的冲突
                wants[p] = c  # 份额外的请求不会交给邻机；其低倍率收获按实际收益计入。
                break
            return

    def first_round():
        till()
        on_eachcell()

    def range_round():
        on_eachcell()

    def while_round():
        on_eachcell()
        return not active(Items.Wood, target)

    if snake:
        traverse_rectangle(first_round, w, rows)
        for _ in range(22):
            if not active(Items.Wood, target):
                return
            traverse_rectangle(range_round, w, rows)
        while traverse_rectangle_if(while_round, w, rows):
            continue
        return
    band_sweep(first_round, y0, rows)
    for _ in range(22):
        if not active(Items.Wood, target):
            return
        band_sweep(range_round, y0, rows)
    while band_sweep_if(while_round, y0, rows):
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
            child = spawn_drone(wood_region, target, 0, BLOCK_H, BLOCK_W, True)
            if child == None:
                wood_region(target, 0, BLOCK_H, BLOCK_W, True)
            else:
                children.append(child)
            for _ in range(BLOCK_W):
                move(face)
        wood_region(target, 0, BLOCK_H, BLOCK_W, True)
        for child in children:
            wait_for(child)

    return fn


if __name__ == "__main__":
    wood()
