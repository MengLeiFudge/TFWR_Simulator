from __builtins__ import *
# 全科技功能版：胡萝卜混合种植，单文件入口，来源 lb_carrots.py。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 来源：enihsyou/The-Farmer-Was-Replaced，blob 0f9dcb9479abcf8219819eaa38c0bd6f785196b3。
# 布局：除伴生格之外整田都是胡萝卜，不留空格也不占树位；伴生格按作物请求的实体和位置种下并持续维持。
# 分工：入口按当前田宽把整行切成连续份额，除主机外先派机，容量不够就地执行同一份额。

W = 0.15


def carrot():
    set_world_size(0)
    clear()
    cost = get_cost(Entities.Carrot)
    if cost == None or num_items(Items.Hay) < cost[Items.Hay] or num_items(Items.Wood) < cost[Items.Wood]:
        quick_print("胡萝卜：种子材料不足，停止播种。")
        return
    if num_items(Items.Water) == 0:
        quick_print("胡萝卜：水源为空，成熟等待会变长")
    dispatch_bands()


def dispatch_bands():
    size = get_world_size()
    workers = min(max_drones(), size)
    handles = []
    for owner in range(0, workers - 1):
        y0 = owner * size // workers
        rows = (owner + 1) * size // workers - y0
        worker = spawn_drone(carrot_band, y0, rows)
        if worker == None:
            carrot_band(y0, rows)
        else:
            handles.append(worker)
    # 主机取最后一份，余数并入，与前面的份额不重叠也不留空。
    y0 = (workers - 1) * size // workers
    carrot_band(y0, size - y0)
    for worker in handles:
        wait_for(worker)


def carrot_band(y0, rows):
    size = get_world_size()
    cost = get_cost(Entities.Carrot)
    supports = {}
    while True:
        goto(0, y0)
        y = y0
        while y < y0 + rows:
            x = 0
            while x < size:
                if carrot_cell(supports, y0, rows, cost):
                    return
                move(East)
                x = x + 1
            move(North)
            y = y + 1


def carrot_cell(supports, y0, rows, cost):
    t = (get_pos_x(), get_pos_y())
    if t in supports:
        keep_support(supports, t)
        return False
    if num_items(Items.Hay) < cost[Items.Hay] or num_items(Items.Wood) < cost[Items.Wood]:
        quick_print("胡萝卜：种子材料不足，退出")
        return True
    if get_entity_type() == Entities.Carrot:
        if not can_harvest():
            if get_water() < W and num_items(Items.Water) > 32:
                use_item(Items.Water, 4)
            return False
        harvest()
    if get_ground_type() != Grounds.Soil:
        till()
    if not plant(Entities.Carrot):
        quick_print("胡萝卜：播种失败，检查干草和木材。")
        return True
    request_companion(supports, y0, rows)
    return False


def request_companion(supports, y0, rows):
    # 只接受能原样兑现的请求：实体和位置都照办，且落在本机份额内。
    entity, position = get_companion()
    if entity == Entities.Tree:
        return
    if position[0] % 2 == 0 or position[1] < y0 or position[1] >= y0 + rows:
        return
    if position in supports and supports[position] != entity:
        return
    supports[position] = entity


def keep_support(supports, t):
    wanted = supports[t]
    if get_entity_type() == wanted:
        return
    harvest()
    if plant(wanted):
        return
    # 伴生种料不足时退回草，保证格子不空。
    supports.pop(t)
    plant(Entities.Grass)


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
    carrot()
