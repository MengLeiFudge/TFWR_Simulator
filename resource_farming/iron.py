from __builtins__ import *

# 铁生成在第 2、3 号岩层的三维团块里（z -32~-63）。prospect_iron() 每次付 1 煤，返回最近铁矿的
# 水平方向或 None（已对齐/该方向挡住），入口按返回方向逐格跟到位，再沿列向下取铁。
# 分区深钻：机位按格点铺满可用区域，每台无人机负责一列。
IRON_Z_TOP = -32
IRON_Z_BOTTOM = -64
IRON_STEP_LIMIT = 70
IRON_PROBE_COAL = 8


def iron():
    set_world_size(0)
    clear()
    if num_items(Items.Coal) < IRON_PROBE_COAL:
        quick_print("铁矿勘探需要煤，停止开采。")
        return
    size = get_world_size()
    workers = iron_workers(size)
    while True:
        before = num_items(Items.Iron)
        clear()
        starts = iron_starts(workers, size)
        handles = []
        for i in range(1, workers):
            handle = spawn_drone(iron_worker, starts[i])
            if handle == None:
                continue
            handles.append(handle)
        ok = iron_worker(starts[0])
        for i in range(len(handles)):
            if not wait_for(handles[i]):
                ok = False
        quick_print("iron_round", ok, num_items(Items.Iron) - before, get_time(), num_items(Items.Iron))
        if not ok:
            return False
        if num_items(Items.Iron) <= before:
            quick_print("铁深钻无产出，停止：本层未命中矿脉。", size, workers)
            return False


def iron_workers(size):
    workers = max_drones()
    if workers > size * size:
        workers = size * size
    return workers


def iron_starts(workers, size):
    side = 1
    while side * side < workers:
        side += 1
    step = size // side
    if step < 1:
        step = 1
    starts = []
    for i in range(workers):
        sx = (i % side) * step + step // 2
        sy = (i // side) * step + step // 2
        if sx >= size:
            sx = size - 1
        if sy >= size:
            sy = size - 1
        starts.append((sx, sy))
    return starts


def iron_worker(start):
    change_hat(Hats.Mining_Hat)
    size = get_world_size()
    if not iron_move_to(start[0], start[1], size):
        return False
    if not iron_dig_to(IRON_Z_TOP + 1):
        quick_print("铁深钻停止：无法挖到铁层。", get_pos_x(), get_pos_y(), get_pos_z())
        return False
    if num_items(Items.Coal) < IRON_PROBE_COAL:
        quick_print("铁方向定位缺煤，停止：需至少", IRON_PROBE_COAL, "煤。", num_items(Items.Coal))
        return False
    step = 0
    while step < IRON_STEP_LIMIT:
        if get_pos_z() <= IRON_Z_BOTTOM:
            return True
        if get_ground_type() == Grounds.Iron:
            iron_side_near()
        else:
            if num_items(Items.Coal) < 1:
                quick_print("铁方向定位缺煤，停止：需至少 1 煤。", num_items(Items.Coal))
                return False
            # 沿探测方向逐格移动，方向为 None 表示已对齐或该方向被岩层挡住。
            for _ in range(2 * size):
                if num_items(Items.Coal) < 1:
                    quick_print("铁方向定位缺煤，停止：需至少 1 煤。", num_items(Items.Coal))
                    return False
                direction = prospect_iron()
                if direction == None:
                    break
                if not move(direction):
                    break
        if not dig():
            quick_print("铁深钻停止：挖掘失败。", get_pos_x(), get_pos_y(), get_pos_z())
            return False
        step += 1
    return True


# 顺采当前位置相邻的同层铁矿，采完回原列；回不去就从新列继续，不阻塞其他无人机。
def iron_side_near():
    size = get_world_size()
    for d_dir, back_dir, dx, dy in [(East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)]:
        nx = get_pos_x() + dx
        ny = get_pos_y() + dy
        if nx < 0 or nx >= size or ny < 0 or ny >= size:
            continue
        if get_ground_type(d_dir) != Grounds.Iron:
            continue
        if not move(d_dir):
            continue
        for _ in range(8):
            if get_ground_type() != Grounds.Iron:
                break
            if not dig():
                break
        if not move(back_dir):
            return


def iron_dig_to(depth):
    for _ in range(120):
        if get_pos_z() <= depth:
            return True
        if not dig():
            return False
    return get_pos_z() <= depth


def iron_move_to(tx, ty, size):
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
    iron()
