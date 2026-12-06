from __builtins__ import *
# 全科技功能版：木材混合种植，单文件入口，来源 lb_wood.py 的树棋盘格。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 布局：真棋盘格 (x+y)%2==0 种树，其余格子只放作物请求的伴生实体，不占树位、不留空格。
# 分工：入口按当前田宽把整行切成连续份额，除主机外先派机，容量不够就地执行同一份额。

W = 0.35


def wood():
    set_world_size(0)
    clear()
    if not plant(Entities.Tree):
        quick_print("木材：缺少种树材料 ", get_cost(Entities.Tree))
        return
    if num_items(Items.Water) == 0:
        quick_print("木材：水源为空，成熟等待会变长")
    dispatch_bands()


def dispatch_bands():
    size = get_world_size()
    workers = min(max_drones(), size)
    handles = []
    for owner in range(0, workers - 1):
        y0 = owner * size // workers
        rows = (owner + 1) * size // workers - y0
        worker = spawn_drone(wood_band, y0, rows)
        if worker == None:
            wood_band(y0, rows)
        else:
            handles.append(worker)
    # 主机取最后一份，余数并入，与前面的份额不重叠也不留空。
    y0 = (workers - 1) * size // workers
    wood_band(y0, size - y0)
    for worker in handles:
        wait_for(worker)


def wood_band(y0, rows):
    size = get_world_size()
    supports = {}
    while True:
        goto(0, y0)
        y = y0
        while y < y0 + rows:
            x = 0
            while x < size:
                wood_cell(supports, y0, rows)
                move(East)
                x = x + 1
            move(North)
            y = y + 1


def wood_cell(supports, y0, rows):
    t = (get_pos_x(), get_pos_y())
    if t in supports:
        keep_support(supports, t)
        return
    if not is_tree_cell(t[0], t[1]):
        # 空闲格种灌木，接到其他伴生请求再就地替换；灌木相邻不拖慢树。
        if get_entity_type() != Entities.Bush or can_harvest():
            harvest()
            plant(Entities.Bush)
        return
    if get_water() < W and num_items(Items.Water) > 32:
        # 一次补满水位，库存检查仍为并发调用保留余量。
        use_item(Items.Water, 4)
    if get_entity_type() == Entities.Tree:
        if not can_harvest():
            return
        harvest()
    if not plant(Entities.Tree):
        return
    request_companion(supports, y0, rows)


def request_companion(supports, y0, rows):
    # 只接受能原样兑现的请求：实体和位置都照办，且落在本机份额内。
    entity, position = get_companion()
    if entity == Entities.Tree:
        return  # 树位已由棋盘格占满
    if is_tree_cell(position[0], position[1]):
        return
    if position[1] < y0 or position[1] >= y0 + rows:
        return
    if position in supports and supports[position] != entity:
        return
    supports[position] = entity


def keep_support(supports, t):
    wanted = supports[t]
    if get_entity_type() == wanted:
        return
    if wanted == Entities.Carrot:
        cost = get_cost(wanted)
        for item in cost:
            if num_items(item) < cost[item]:
                supports.pop(t)
                return
        if get_ground_type() != Grounds.Soil:
            till()
    harvest()
    if plant(wanted):
        return
    # 伴生种料不足时退回草，保证格子不空且仍是合法伴生。
    supports.pop(t)
    plant(Entities.Grass)


def is_tree_cell(x, y):
    size = get_world_size()
    if size > 1 and size % 2 != 0 and (x == size - 1 or y == size - 1):
        return False  # 奇数田的环绕接缝留给伴生，避免两棵树紧邻。
    return (x + y) % 2 == 0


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


if __name__ == "__main__":
    wood()
