from __builtins__ import *
# Copyright (c) 2026 enihsyou；MIT 许可见 enihsyou_LICENSE.txt。
# 参考 lb_pumpkins.py。每台机种齐并补熟自己的行带；全部合并后，主机只收一次。


def pumpkin():
    set_world_size(0)
    clear()
    size = get_world_size()
    workers = min(size, max_drones())
    cost = get_cost(Entities.Pumpkin)
    if cost == None:
        quick_print("南瓜：请先解锁南瓜。")
        return
    while True:
        for item in cost:
            if num_items(item) < cost[item] * size * size:
                quick_print("南瓜：种料不足，无法播满全田。")
                return
        before = num_items(Items.Pumpkin)
        handles = []
        ok = True
        for i in range(1, workers):
            lo = i * size // workers
            hi = (i + 1) * size // workers
            handle = spawn_drone(grow_band, size, lo, hi)
            if handle == None:
                ok = grow_band(size, lo, hi) and ok
            else:
                handles.append(handle)
        ok = grow_band(size, 0, size // workers) and ok
        for handle in handles:
            ok = wait_for(handle) and ok
        if not ok:
            quick_print("南瓜：补种材料不足、播种受阻或成熟超时。")
            return
        # 成熟的南瓜相连后会合并。补种耗材也计入这一轮净增。
        go_to_row(0, size)
        if not harvest() or get_entity_type() == Entities.Pumpkin or num_items(Items.Pumpkin) <= before:
            quick_print("南瓜：整田结算失败。")
            return


def grow_band(size, lo, hi):
    deadline = get_time() + 120
    while get_time() < deadline:
        ready = True
        for row in range(lo, hi):
            go_to_row(row, size)
            for _ in range(size):
                if get_entity_type() != Entities.Pumpkin:
                    ready = False
                    if get_ground_type() != Grounds.Soil:
                        till()
                    if not plant(Entities.Pumpkin):
                        return False
                if not can_harvest():
                    ready = False
                    if get_water() < 0.75 and num_items(Items.Water) >= 4:
                        use_item(Items.Water, 4)
                move(East)
        if ready:
            return True
    return False


def go_to_row(row, size):
    for delta, forward, backward in [((-get_pos_x()) % size, East, West), ((row - get_pos_y()) % size, North, South)]:
        if delta <= size // 2:
            for _ in range(delta):
                move(forward)
        else:
            for _ in range(size - delta):
                move(backward)


if __name__ == "__main__":
    pumpkin()
