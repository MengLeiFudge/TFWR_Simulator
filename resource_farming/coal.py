from __builtins__ import *

# 煤只生成在第 0 号岩层（z -2~-15）；第 7 号岩层起按循环重复同一形状，本入口只取浅层。
# 分区深钻：无人机按格点分工，各自沿本列挖到 -16，塌方打开的相邻煤块就近补采。
# 不调用 jump：跳层会清空整列地表，浅层煤块全部消失。
COAL_BOTTOM = -16
COAL_STEP_LIMIT = 20


def coal():
    set_world_size(0)
    clear()
    size = get_world_size()
    workers = min(max_drones(), size * size)
    offset = 0
    while True:
        starts = coal_starts(workers, size, offset)
        handles = []
        for i in range(1, workers):
            handle = spawn_drone(coal_worker, starts[i])
            if handle == None:
                continue
            handles.append(handle)
        ok = coal_worker(starts[0])
        for i in range(len(handles)):
            if not wait_for(handles[i]):
                ok = False
        if not ok:
            quick_print("煤矿：矿柱无法到达或挖掘。")
            return
        offset = (offset + workers) % (size * size)
        clear()


def coal_starts(workers, size, offset):
    # 相邻机位错开行，减少在同一片薄煤层重复开孔；下一轮换列。
    starts = []
    for i in range(workers):
        cell = (offset + i) % (size * size)
        x = cell % size
        starts.append((x, (cell // size + 3 * x) % size))
    return starts


def coal_worker(start):
    change_hat(Hats.Mining_Hat)
    if not coal_move_to(start[0], start[1], get_world_size()):
        return False
    step = 0
    while step < COAL_STEP_LIMIT:
        if get_pos_z() <= COAL_BOTTOM:
            return True
        if get_ground_type() == Grounds.Coal:
            coal_side_near()
        if not dig():
            quick_print("煤深钻停止：当前位置无法挖掘。", get_pos_x(), get_pos_y(), get_pos_z())
            return False
        step += 1
    return True


# 只走进已经塌开或本列的相邻格；补采后尽量回本列，回不去就从新列继续，不阻塞其他无人机。
def coal_side_near():
    size = get_world_size()
    for d_dir, back_dir, dx, dy in [(East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)]:
        nx = get_pos_x() + dx
        ny = get_pos_y() + dy
        if nx < 0 or nx >= size or ny < 0 or ny >= size:
            continue
        if get_ground_type(d_dir) != Grounds.Coal:
            continue
        if not move(d_dir):
            continue
        for _ in range(4):
            if get_ground_type() != Grounds.Coal:
                break
            if not dig():
                break
        if not move(back_dir):
            return


# 环面走位，只用于地表开局分配机位。
def coal_move_to(tx, ty, size):
    dx = (tx - get_pos_x()) % size
    direction = East
    if dx > size // 2:
        direction = West
        dx = size - dx
    for _ in range(dx):
        if not move(direction):
            return False
    dy = (ty - get_pos_y()) % size
    direction = North
    if dy > size // 2:
        direction = South
        dy = size - dy
    for _ in range(dy):
        if not move(direction):
            return False
    return True


if __name__ == "__main__":
    coal()
