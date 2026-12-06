from __builtins__ import *
# 全科技功能初版；来源 lb_pumpkins.py，本地对照见docs/script-rate-validation.md。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 固定布局占824格；15个派发子机加16个区域助手，连同主机最多32机。
# 32×32且机数够时走这套成熟布局；其他尺寸与机数按块切分回落。


def active(item, target):
    return target == -1 or num_items(item) < target


def pumpkin(target=-1):
    global s
    global m
    if not active(Items.Pumpkin, target):
        return
    if get_world_size() == 32 and max_drones() >= DISPATCH_DRONES + len(JOBS):
        set_world_size(32)
        clear()
        s = get_world_size()
        m = s - 1
        dispatch(JOBS, target)
        return
    # 其他尺寸与机数：清场后按块切分，块内自行种植、催熟并结算。
    clear()
    s = get_world_size()
    m = s - 1
    dispatch_blocks(target)


W = 0.80
B = 5.5

JOBS = [((3, 3), 7), ((11, 0), 8), ((20, 0), 8), ((28, 0), 6), ((3, 8), 8), ((12, 12), 7), ((19, 19), 7), ((19, 9), 6), ((11, 17), 6), ((27, 16), 8), ((28, 11), 7), ((3, 17), 8), ((2, 26), 6), ((11, 24), 8), ((20, 24), 8), ((28, 26), 6)]
RESERVE = 32
# 16个区域需要15个派发子机，加每区域至多1个助手，主机占最后一格。
DISPATCH_DRONES = 15


def traverse_rectangle(fn, w, h, mirror):
    if mirror:
        base, back = (West, East)
    else:
        base, back = (East, West)
    fn()
    for i in range(1, h):
        move(North)
        fn()
    move(base)
    for i in range(h, 0, -2):
        for j in range(w, 1, -1):
            fn()
            if j != 2:
                move(base)
        move(South)
        for j in range(w, 1, -1):
            fn()
            if j != 2:
                move(back)
        if i != 2:
            move(South)
    move(back)


def traverse_spiral(fn, w, h, cww):
    if cww:
        pair_even = (East, South)
        pair_odd = (West, North)
    else:
        pair_even = (West, North)
        pair_odd = (East, South)
    fn()
    i = 0
    while True:
        if not (w and h):
            break
        if i % 2:
            dir_x, dir_y = pair_even
        else:
            dir_x, dir_y = pair_odd
        for _ in range(w):
            move(dir_x)
            fn()
        for _ in range(h):
            move(dir_y)
            fn()
        w -= 1
        h -= 1
        i += 1


def seven_loop_part_cw(fn):
    for _ in range(2):
        move(North)
        fn()
    move(North)
    traverse_spiral(fn, 3, 6, False)
    for _ in range(2):
        move(West)
        move(North)


def seven_loop_part_cww(fn):
    for _ in range(2):
        move(South)
        fn()
    move(South)
    traverse_spiral(fn, 3, 6, True)
    for _ in range(2):
        move(East)
        move(South)


def work_drone_task(size, target):
    start = (get_pos_x(), get_pos_y())

    # 两栈保持先入先出，避免逐次从列表头部搬移元素。
    unripes_in_stack = []
    unripes_out_stack = []
    failed = [False]

    def dequeue():
        if not unripes_out_stack:
            while unripes_in_stack:
                unripes_out_stack.append(unripes_in_stack.pop())
        return unripes_out_stack.pop()

    def plant_pumpkin_no_till():
        if not failed[0] and not plant(Entities.Pumpkin):
            failed[0] = True

    def plant_pumpkin_with_till():
        till()
        plant_pumpkin_no_till()

    plant_pumpkin = plant_pumpkin_with_till

    def check_pumpkin():
        if failed[0] or can_harvest():
            return
        if get_entity_type() != Entities.Pumpkin and not plant(Entities.Pumpkin):
            failed[0] = True
            return
        if get_time() - start_time > B and num_items(Items.Fertilizer) > 32:
            use_item(Items.Fertilizer)
        if can_harvest():
            return
        if get_water() < W and num_items(Items.Water) > 32:
            use_item(Items.Water, 4)
        if can_harvest():
            return
        unripes_in_stack.append((get_pos_x(), get_pos_y()))

    def cycle_pumpkin():
        while (unripes_in_stack or unripes_out_stack) and not failed[0]:
            last_d = move_to_without_last_move(dequeue())
            if last_d:
                # 移动之前就能判断是否成熟
                merged = measure()
                if merged != None and merged == measure(last_d):
                    continue
                move(last_d)
            check_pumpkin()
        return not failed[0]

    def one_side_n(size, mirror):
        size_2 = size * 2

        def fn():
            traverse_rectangle(plant_pumpkin, size, size_2, mirror)
            traverse_rectangle(check_pumpkin, size, size_2, mirror)
            return cycle_pumpkin()

        return fn

    def merge_and_harvest(right_drone, right_work):
        move_to(start)
        right_ok = True
        # 派工失败时就地补跑右半，位置与子机返回后一致。
        if right_drone == None:
            move(East)
            right_ok = right_work()
            move_to(start)
        else:
            right_ok = wait_for(right_drone)
        if failed[0] or not right_ok:
            return False
        return harvest()

    def while_round_6():
        left_side = one_side_n(3, True)
        right_side = one_side_n(3, False)
        right_drone = spawn_drone(straight_move_do(1, East, right_side))
        left_side()
        return merge_and_harvest(right_drone, right_side)

    def while_round_8():
        left_side = one_side_n(4, True)
        right_side = one_side_n(4, False)
        right_drone = spawn_drone(straight_move_do(1, East, right_side))
        left_side()
        return merge_and_harvest(right_drone, right_side)

    def cw_side():
        plant_pumpkin()
        check_pumpkin()
        seven_loop_part_cw(plant_pumpkin)
        seven_loop_part_cw(check_pumpkin)
        return cycle_pumpkin()

    def cww_side(cw_drone):
        seven_loop_part_cww(plant_pumpkin)
        seven_loop_part_cww(check_pumpkin)
        local_ok = cycle_pumpkin()
        other_ok = True
        # 派工失败时同一位置就地补跑另一半环。
        if cw_drone == None:
            other_ok = cw_side()
        else:
            other_ok = wait_for(cw_drone)
        if not local_ok or not other_ok:
            return False
        return harvest()

    def while_round_7():
        ok = cww_side(spawn_drone(cw_side))
        move_to(start)
        return ok

    if size == 6:
        while_round = while_round_6
    if size == 7:
        while_round = while_round_7
    if size == 8:
        while_round = while_round_8
    while active(Items.Pumpkin, target):
        start_time = get_time()
        if not while_round():
            quick_print("南瓜种植或收获失败，本区域已回收助手，停止生产。")
            return
        unripes_in_stack = []
        unripes_out_stack = []
        plant_pumpkin = plant_pumpkin_no_till


def move_to(pos):
    cx, cy = get_pos_x(), get_pos_y()
    tx, ty = pos

    dx_east = (tx - cx) % s
    dx_west = s - dx_east
    if dx_east < dx_west:
        for _ in range(dx_east):
            move(East)
    else:
        for _ in range(dx_west):
            move(West)

    dy_north = (ty - cy) % s
    dy_south = s - dy_north
    if dy_north < dy_south:
        for _ in range(dy_north):
            move(North)
    else:
        for _ in range(dy_south):
            move(South)


def move_to_without_last_move(pos):
    cx, cy = get_pos_x(), get_pos_y()
    tx, ty = pos

    dx = abs(tx - cx)
    dy = abs(ty - cy)
    if dx == 0 and dy == 0:
        return None
    if cx < tx:
        dir_x = East
    else:
        dir_x = West
    if cy < ty:
        dir_y = North
    else:
        dir_y = South

    if dy > 0:
        dy -= 1
        return_d = dir_y
    elif dx > 0:
        dx -= 1
        return_d = dir_x
    for _ in range(dx):
        move(dir_x)
    for _ in range(dy):
        move(dir_y)
    return return_d


def straight_move_do(side_length, d, do):
    def fn():
        for _ in range(side_length):
            move(d)
        return do()

    return fn


def dispatch(jobs, target):
    if len(jobs) == 1:
        pos, size = jobs[0]
        move_to(pos)
        work_drone_task(size, target)
        return
    left = []
    right = []
    middle = len(jobs) // 2
    for i in range(middle):
        left.append(jobs[i])
    for i in range(middle, len(jobs)):
        right.append(jobs[i])
    child = spawn_drone(dispatch, right, target)
    dispatch(left, target)
    # 机数不足时就地补跑右半，避免等待空句柄。
    if child == None:
        dispatch(right, target)
        return
    wait_for(child)


def block_grid(size, drones):
    # 列数近方形扩张，行数按余量取，保证块数不超过机数。
    if drones < 1:
        drones = 1
    cols = 1
    while cols < size and cols * cols < drones:
        cols += 1
    rows = drones // cols
    if rows < 1:
        rows = 1
    if rows > size:
        rows = size
    return cols, rows


def block_bounds(index, cols, rows, size):
    # 第index块的西/南角与宽高，按整除切分，各块互不重叠且铺满整块田。
    cx = index % cols
    cy = index // cols
    x0 = size * cx // cols
    y0 = size * cy // rows
    return x0, y0, size * (cx + 1) // cols - x0, size * (cy + 1) // rows - y0


def block_walk(x0, y0, w, h, fn):
    # 从块西南角起逐行蛇形，行内只走w-1格，折返留在块内不跨场。
    move_to((x0, y0))
    row = 0
    while row < h:
        col = 0
        while col < w:
            fn()
            col += 1
            if col < w:
                if row % 2:
                    move(West)
                else:
                    move(East)
        if row + 1 < h:
            move(North)
        row += 1


def count_ripe(x0, y0, w, h):
    ripe = [0]

    def fn():
        if can_harvest():
            ripe[0] += 1

    block_walk(x0, y0, w, h, fn)
    return ripe[0]


def block_task(index, cols, rows, target):
    size = get_world_size()
    x0, y0, w, h = block_bounds(index, cols, rows, size)
    if w <= 0 or h <= 0:
        return
    failed = [False]

    def sow_cell():
        if failed[0] or get_entity_type() == Entities.Pumpkin:
            return
        if get_ground_type() != Grounds.Soil:
            till()
        if not plant(Entities.Pumpkin):
            failed[0] = True

    def grow_cell():
        sow_cell()
        if failed[0] or can_harvest():
            return
        if get_time() - start_time > B and num_items(Items.Fertilizer) > RESERVE:
            use_item(Items.Fertilizer)
            if can_harvest():
                return
        if get_water() < W and num_items(Items.Water) > RESERVE:
            use_item(Items.Water, 4)

    def harvest_cell():
        if failed[0]:
            return
        if can_harvest():
            harvest()

    while active(Items.Pumpkin, target):
        start_time = get_time()
        before = num_items(Items.Pumpkin)
        # 先补种空地，成熟南瓜留给收获阶段。
        block_walk(x0, y0, w, h, sow_cell)
        # 让各格长熟并修补死苗，按游戏秒给小地块相同的成熟预算。
        while get_time() < start_time + 70 and not failed[0]:
            block_walk(x0, y0, w, h, grow_cell)
            if count_ripe(x0, y0, w, h) >= w * h:
                break
        if failed[0]:
            quick_print("南瓜种植失败，停止本块。")
            return
        # 只在整块催熟后收获，避免带着未成熟格进入下一轮。
        block_walk(x0, y0, w, h, harvest_cell)
        if num_items(Items.Pumpkin) <= before:
            quick_print("南瓜整块一轮没有收获到南瓜，停止本块。")
            return


def dispatch_blocks(target):
    size = get_world_size()
    cols, rows = block_grid(size, max_drones())
    count = cols * rows
    handles = []
    # 除主机外先派块；容量不足时就地执行同一块，不丢分区。
    for index in range(count - 1):
        worker = spawn_drone(block_task, index, cols, rows, target)
        if worker == None:
            block_task(index, cols, rows, target)
        else:
            handles.append(worker)
    # 主机取最后一块，余数并入，与其他块不重叠也不留空。
    block_task(count - 1, cols, rows, target)
    for worker in handles:
        wait_for(worker)


if __name__ == "__main__":
    pumpkin()
