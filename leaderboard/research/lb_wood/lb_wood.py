from __builtins__ import *
# 完整轮时间：本地验收中。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。


def lb_wood():
    global carrot_hay_reserve
    global carrot_wood_reserve
    cost = get_cost(Entities.Carrot)
    carrot_hay_reserve = cost[Items.Hay] * 32
    carrot_wood_reserve = cost[Items.Wood] * 32
    launch(0)


def launch(owner):
    for direction in APPROACH[owner]:
        move(direction)
    children = []
    for child in CHILDREN[owner]:
        children.append(spawn_drone(launch, child))
    x, y = ORIGINS[owner]
    produce(x, y)
    for child in children:
        wait_for(child)


def produce(x, y):
    global decode
    global checking
    decode = build_decode(x, y)
    for _ in range(CHECK_LAP):
        sweep()
    checking = True
    while not sweep():
        continue


def hydrate(water, rescuing):
    stock = num_items(Items.Water)
    if stock >= HIGH_WATER and (rescuing or water < TARGET_WATER):
        if water < 0.25:
            use_item(Items.Water, 4)
        elif water < 0.5:
            use_item(Items.Water, 3)
        else:
            use_item(Items.Water, 2)
    elif stock >= MID_WATER:
        if water < 0.5:
            use_item(Items.Water, 1)
    elif stock >= LOW_WATER and water < 0.25:
        use_item(Items.Water, 1)


def reject():
    return 0


def reuse_grass():
    return 1


def cross_grass():
    return 2


#@core
def visit_core():
    #@globals
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish
    e = entity
    if growing:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < HAY_TARGET and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        #@release
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity = c
        growing = 0
        return False
    water = get_water()
    if water < TARGET_WATER:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing = accepted
    entity = 1
    return False


#@support
def visit_support():
    #@globals
    c = wish
    #@release
    e = entity
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil:
                till()
                soil = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil:
        till()
        soil = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity = c
