from __builtins__ import *
# 全科技功能版：干草混合种植，单文件入口，来源 lb_hay.py 的伴生草思路。
# 布局：除伴生格之外整田都是草，不留空格也不占树位；伴生格按作物请求的实体和位置种下并持续维持。
# 分工：入口按当前田宽把整行切成连续份额，除主机外先派机，容量不够就地执行同一份额。

def hay():
    set_world_size(0)
    clear()
    if not plant(Entities.Grass):
        quick_print("干草：缺少种草材料 ", get_cost(Entities.Grass))
        return
    if num_items(Items.Water) == 0:
        quick_print("干草：水源为空，成熟等待会变长")
    dispatch_bands()


def dispatch_bands():
    size = get_world_size()
    workers = min(max_drones(), size)
    handles = []
    for owner in range(0, workers - 1):
        y0 = owner * size // workers
        rows = (owner + 1) * size // workers - y0
        worker = spawn_drone(hay_band, y0, rows)
        if worker == None:
            hay_band(y0, rows)
        else:
            handles.append(worker)
    # 主机取最后一份，余数并入，与前面的份额不重叠也不留空。
    y0 = (workers - 1) * size // workers
    hay_band(y0, size - y0)
    for worker in handles:
        wait_for(worker)


def hay_band(y0, rows):
    size = get_world_size()
    supports = {}
    while True:
        goto(0, y0)
        y = y0
        while y < y0 + rows:
            x = 0
            while x < size:
                hay_cell(supports, y0, rows)
                move(East)
                x = x + 1
            move(North)
            y = y + 1


def hay_cell(supports, y0, rows):
    t = (get_pos_x(), get_pos_y())
    if t in supports:
        keep_support(supports, t)
        return
    if get_entity_type() != Entities.Grass:
        harvest()
        if not plant(Entities.Grass):
            return
    if not can_harvest():
        if get_water() < 0.5:
            water_slot()
        return
    harvest()
    if get_entity_type() != Entities.Grass:
        plant(Entities.Grass)
    request_companion(supports, y0, rows)


def request_companion(supports, y0, rows):
    # 只接受能原样兑现的请求：实体和位置都照办，且落在本机份额内。
    companion = get_companion()
    if companion == None:
        return
    entity, position = companion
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
    # 伴生种料不足时退回草，保证格子不空。
    supports.pop(t)
    plant(Entities.Grass)


def water_slot():
    # 多机同时抢水；只在仍有库存时补水，避免无水时反复调用。
    water = num_items(Items.Water)
    if water > 2:
        use_item(Items.Water, 3)
    elif water > 1:
        use_item(Items.Water, 2)
    elif water > 0:
        use_item(Items.Water)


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
    hay()
