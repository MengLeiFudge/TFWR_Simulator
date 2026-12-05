from __builtins__ import *
# 完整轮时间：4:07.717（2026-12-05，本地原版游戏随机完整30轮）。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。


def lb_wood():
    global carrot_hay_reserve
    global carrot_wood_reserve
    set_world_size(32)
    clear()
    cost = get_cost(Entities.Carrot)
    carrot_hay_reserve = cost[Items.Hay] * 32
    carrot_wood_reserve = cost[Items.Wood] * 32
    child = spawn_drone(straight_move_do(BLOCK_H, North, spawn_drone_task1(North)))
    spawn_drone_task1(South)()
    wait_for(child)


W = 0.50
BLOCK_W, BLOCK_H = 4, 8


def field_route(x0, y0):
    route = [((x0, y0), North)]
    for x in range(4):
        if x % 2 == 0:
            for y in range(1, 7):
                route.append(((x0 + x, y0 + y), North))
            route.append(((x0 + x, y0 + 7), East))
        else:
            for y in range(7, 1, -1):
                route.append(((x0 + x, y0 + y), South))
            if x == 3:
                route.append(((x0 + x, y0 + 1), South))
            else:
                route.append(((x0 + x, y0 + 1), East))
    for x in range(3, 0, -1):
        route.append(((x0 + x, y0), West))
    return route


def work_drone_task():
    wants = {}
    x_lower, y_lower = get_pos_x(), get_pos_y()
    x_upper, y_upper = x_lower + 4, y_lower + 8
    route = field_route(x_lower, y_lower)

    def on_eachcell(t):
        if t in wants:
            c = wants.pop(t)
            entity = get_entity_type()
            if entity != c:
                if entity != Entities.Grass:
                    harvest()
                # 给并发种植留足种子材料，库存不足时改种灌木。
                if c == Entities.Carrot and (num_items(Items.Hay) < carrot_hay_reserve or num_items(Items.Wood) < carrot_wood_reserve):
                    plant(Entities.Bush)
                else:
                    plant(c)
            return

        x, y = t
        if (x + y) % 2 != 0:
            return
        if get_water() < W and num_items(Items.Water) > 32:
            use_item(Items.Water)
        while True:
            harvest()
            plant(Entities.Tree)
            c, p = get_companion()
            px, py = p
            tree_pos = (px + py) % 2 == 0
            if tree_pos and c == Entities.Carrot:
                continue
            if not (x_lower <= px < x_upper and y_lower <= py < y_upper):
                # 接受越区奇数格的草请求，支撑类型以收获时的地块状态为准。
                if not tree_pos and c == Entities.Grass:
                    return
                continue
            if p not in wants or wants[p] == c:
                wants[p] = c
                return

    for t, direction in route:
        till()
        on_eachcell(t)
        move(direction)
    for _ in range(22):
        for t, direction in route:
            on_eachcell(t)
            move(direction)
    while True:
        for t, direction in route:
            on_eachcell(t)
            if num_items(Items.Wood) >= 10000000000:
                return
            move(direction)


def straight_move_do(side_length, d, do):
    def fn():
        for _ in range(side_length):
            move(d)
        do()

    return fn


def spawn_drone_task1(face):
    def fn():
        child = spawn_drone(straight_move_do(BLOCK_H, face, spawn_drone_task2()))
        spawn_drone_task2()()
        wait_for(child)

    return fn


def spawn_drone_task2():
    def fn():
        child = spawn_drone(straight_move_do(BLOCK_W, East, spawn_drone_task3(East)))
        spawn_drone_task3(West)()
        wait_for(child)

    return fn


def spawn_drone_task3(face):
    def fn():
        children = []
        for _ in range(3):
            children.append(spawn_drone(work_drone_task))
            for _ in range(BLOCK_W):
                move(face)
        work_drone_task()
        for child in children:
            wait_for(child)

    return fn


if __name__ == "__main__":
    lb_wood()
