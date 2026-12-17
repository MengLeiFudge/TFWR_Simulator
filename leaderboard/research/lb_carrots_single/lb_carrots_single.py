from __builtins__ import *
# 完整轮时间：3:51.061（原版 C# 游戏随机，40 轮，SE 0.268s，24 种子配对 -0.687s 23/24 胜，2026-12-17）。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 来源：enihsyou/The-Farmer-Was-Replaced，blob 6564437d28f4ce02a160373ce1efbd1af283f29f。


def lb_carrots_single():
    global remaining
    set_world_size(SIZE)
    while num_items(Items.Carrot) < TAIL_START:
        sweep()
    remaining = (100000000 - num_items(Items.Carrot) + 81919) // 81920 - count_active()
    while not sweep_tail():
        continue


#@visit
def visit():
    #@globals
    c = wish
    if growing:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        #@check_goal
        if c:
            wish = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity = c
            hard = c != GRASS
            growing = False
            #@return
        #@check_remaining_cont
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
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil/hard 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        #@count_plant_cont
        #@return
    if c:
        wish = None
        e = entity
        if e != c:
            woody = c != GRASS
            if woody:
                if hard:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard:
                if soil:
                    till()  # 恢复草地
                    soil = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity = c
            hard = woody
        #@return
    #@check_remaining
    if soil:
        if hard:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil = True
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
