from __builtins__ import *
# 全科技功能初版；来源 lb_cactus.py，本地对照见docs/script-rate-validation.md。


# 在可正常结算的位置检查最终库存；默认持续生产。
def active(item, target):
    return target == -1 or num_items(item) < target

def cactus(target=-1):
    global size
    global max_drone_num
    set_world_size(0)
    clear()
    # 每次调用按当前田尺寸与无人机数量重新分配，1/4/32 机都覆盖整田。
    size = get_world_size()
    max_drone_num = min(max_drones(), size)
    if not active(Items.Cactus, target):
        return
    while True:
        cost = get_cost(Entities.Cactus)
        for item in cost:
            if num_items(item) < cost[item] * size * size:
                quick_print("仙人掌种子材料不足，停止：", item)
                return
        before = num_items(Items.Cactus)
        dispatch_lines(0, max_drone_num, max_drone_num, False)
        dispatch_lines(0, max_drone_num, max_drone_num, True)
        # 全田已排好，可就地连锁收割；只有继续生产才需要回到下一批起点。
        harvest()
        if num_items(Items.Cactus) == before:
            quick_print("仙人掌本轮无入库，停止：", before)
            return
        if not active(Items.Cactus, target):
            return
        goto(0, size - 1)


def dispatch_lines(first, count, stride, columns):
    # 每个分发者按步长 stride 处理自己那几条线；子机结束后才返回。
    handles = []
    while count > 1:
        left = count // 2
        handle = spawn_drone(dispatch_lines, first + left, count - left, stride, columns)
        if handle == None:
            # 容量意外不足时按同一分区顺序执行，不丢弃任务。
            dispatch_lines(first + left, count - left, stride, columns)
        else:
            handles.append(handle)
        count = left
    while first < size:
        index = size - 1 - first
        if columns:
            goto(index, 0)
            sort_one_way()
        else:
            goto(0, index)
            plant_and_sort_x()
        first += stride
    for handle in handles:
        wait_for(handle)


# 模块载入时的默认值，入口每次调用按实际田尺寸与机数重算。
size = get_world_size()
max_drone_num = min(max_drones(), size)


def goto(tx, ty):
    size = get_world_size()
    half_size = size // 2
    x, y = get_pos_x(), get_pos_y()
    # x方向
    dx = (tx - x) % size
    if dx <= half_size:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(size - dx):
            move(West)
    # y方向
    dy = (ty - y) % size
    if dy <= half_size:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(size - dy):
            move(South)


def plant_and_sort_x():
    # plant each row
    for _ in range(size):  # x
        entity = get_entity_type()
        if entity == None or entity == Entities.Grass:
            if get_ground_type() != Grounds.Soil:
                till()
            plant(Entities.Cactus)
        # 利用本行铺田的既有访问先消除左邻逆序。
        if get_pos_x() > 0 and measure(West) > measure():  # ty: ignore[unsupported-operator]  已铺仙人掌，测量值为整数。
            swap(West)
        move(East)
    # sort x
    sort_one_way("x")


# 调用前已完成仙人掌铺田；各排序窗口的measure结果都是整数大小。
def sort_one_way(dir="y"):
    if dir == "x":
        forward = East
        backward = West

        def move_to(tx):
            x = get_pos_x()
            dx = (tx - x) % size
            if dx <= size // 2:
                for _ in range(dx):
                    move(East)
            else:
                for _ in range(size - dx):
                    move(West)

    else:
        forward = North
        backward = South

        def move_to(ty):
            y = get_pos_y()
            dy = (ty - y) % size
            if dy <= size // 2:
                for _ in range(dy):
                    move(North)
            else:
                for _ in range(size - dy):
                    move(South)

    bound_low = 0
    bound_high = size - 1
    while True:
        # move forward
        swap_pos_last = -1
        move_to(bound_low)
        i = bound_low
        # 每趟重新读取起点两格；前移后只测量新进入窗口的一格。
        b = measure()
        c = measure(forward)
        while i < bound_high - 1:
            move(forward)
            i += 1
            # sort window 3
            a = b
            b = c
            c = measure(forward)
            if a > b:  # ty: ignore[unsupported-operator]
                swap(backward)
                swap_pos_last = i
                a, b = b, a
            if b > c:  # ty: ignore[unsupported-operator]
                swap(forward)
                swap_pos_last = i + 1
                b, c = c, b
                if a > b:  # ty: ignore[unsupported-operator]
                    swap(backward)
                    b = a
        if swap_pos_last == -1:  # no update
            break
        bound_high = swap_pos_last - 2
        if bound_low >= bound_high:
            break

        # move backward
        swap_pos_first = size
        move_to(bound_high)
        i = bound_high
        a = measure(backward)
        b = measure()
        while i > bound_low + 1:
            move(backward)
            i -= 1
            # sort window 3
            c = b
            b = a
            a = measure(backward)
            if b > c:  # ty: ignore[unsupported-operator]
                swap(forward)
                swap_pos_first = i
                b, c = c, b
            if a > b:  # ty: ignore[unsupported-operator]
                swap(backward)
                swap_pos_first = i - 1
                a, b = b, a
                if b > c:  # ty: ignore[unsupported-operator]
                    swap(forward)
                    b = c
        if swap_pos_first == size:  # no update
            break
        bound_low = swap_pos_first + 2
        if bound_low >= bound_high:
            break

    if bound_low + 1 == bound_high:
        move_to(bound_low)
        # sort window 2
        a = measure()
        b = measure(forward)
        if a > b:  # ty: ignore[unsupported-operator]
            swap(forward)


if __name__ == "__main__":
    cactus()
