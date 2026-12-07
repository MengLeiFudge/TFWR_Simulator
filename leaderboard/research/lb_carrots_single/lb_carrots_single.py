from __builtins__ import *
# 完整轮时间：本地验收中。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 来源：enihsyou/The-Farmer-Was-Replaced，blob 6564437d28f4ce02a160373ce1efbd1af283f29f。


def lb_carrots_single():
    global remaining
    set_world_size(SIZE)
    prepare()
    while num_items(Items.Carrot) < TAIL_START:
        sweep()
    remaining = (100000000 - num_items(Items.Carrot) + 81919) // 81920 - count_active()
    while not sweep_tail():
        continue


#@visit
def visit():
    #@globals
    e = entity
    if growing:
        while not can_harvest():
            pass
        harvest()  # 生产收割
        growing = False
        #@check_goal
    c = wish
    if c:
        wish = None
        if e != c:
            if hard:
                harvest()  # 清支撑
            plant(c)  # 种支撑
            entity = c
            hard = c != GRASS
        #@return
    #@check_remaining
    if hard:
        harvest()  # 清支撑
    water = get_water()
    if water < WATER_THRESHOLD:
        stock = num_items(Items.Water)
        if stock >= 4 and water < 0.25:
            use_item(Items.Water, 4)
        elif stock >= 3 and water < 0.5:
            use_item(Items.Water, 3)
        elif stock >= 2:
            use_item(Items.Water, 2)
        elif stock:
            use_item(Items.Water, 1)
    plant(Entities.Carrot)  # 首种生产
    while REJECT_WISH[get_companion()]():
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
    entity = None
    hard = False
    growing = True
    #@count_plant
    #@return
