from __builtins__ import *
# 石化南瓜生成在第 3～5 号岩层（深度 48～95）。每隔 8 层尝试放一块
# 边长为 3 或 5 的石化南瓜，块顶盖着泥土，所以不能只扫裸露的橙色地块。

BAND_END = -96


def pumpkin_petrified():
    set_world_size(0)
    clear()
    size = get_world_size()
    if size < 4 or num_unlocked(Unlocks.Petrified_Pumpkins) < 1:
        quick_print("石化南瓜：需要至少 4 格田边，并解锁石化南瓜。")
        return
    workers = min(max_drones(), size * size)
    if num_unlocked(Unlocks.Jump) > 0:
        # 跃层会改变全田地形，只在第一批、派机前执行一次。
        jump(Unlocks.Petrified_Pumpkins)
    offset = 0
    while True:
        handles = []
        ok = True
        for worker in range(1, workers):
            cell = (offset + worker) % (size * size)
            drone = spawn_drone(scan_column, cell, size)
            if drone == None:
                ok = False
                break
            handles.append(drone)
        ok = scan_column(offset, size) and ok
        for drone in handles:
            ok = wait_for(drone) and ok
        if not ok:
            quick_print("石化南瓜：有矿柱无法抵达或挖掘。")
            return
        # 地下没有向上走的动作。清场回到地表，下一批换列推进采样。
        clear()
        offset = (offset + workers) % (size * size)


def scan_column(cell, size):
    change_hat(Hats.Mining_Hat)
    x = cell % size
    y = (cell // size + 3 * x) % size
    for goal, here, forward, backward in [(x, get_pos_x(), East, West), (y, get_pos_y(), North, South)]:
        delta = (goal - here) % size
        direction = forward
        if delta > size // 2:
            delta = size - delta
            direction = backward
        for _ in range(delta):
            if not move(direction):
                return False
    while get_pos_z() > BAND_END:
        # 清掉岩石和封顶泥土，进入 8 层周期的矿带；每格产出直接入库。
        if get_hardness() >= 10000000 or not dig():
            return False
    return True


if __name__ == "__main__":
    pumpkin_petrified()
