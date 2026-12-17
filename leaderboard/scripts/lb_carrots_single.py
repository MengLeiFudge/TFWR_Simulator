from __builtins__ import *
# 完整轮时间：3:51.061（原版 C# 游戏随机，40 轮，SE 0.268s，24 种子配对 -0.687s 23/24 胜，2026-12-17）。
# 生成自：leaderboard/research/lb_carrots_single/carrots_single_gen.py + leaderboard/research/lb_carrots_single/lb_carrots_single.py
# 生成配置：leaderboard/research/lb_carrots_single/lb_carrots_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 来源：enihsyou/The-Farmer-Was-Replaced，blob 6564437d28f4ce02a160373ce1efbd1af283f29f。


def lb_carrots_single():
    global remaining
    set_world_size(5)
    while num_items(Items.Carrot) < 95904000:
        sweep()
    remaining = (100000000 - num_items(Items.Carrot) + 81919) // 81920 - count_active()
    while not sweep_tail():
        continue


def sweep():
    visit_0()
    move(North)
    visit_1()
    move(North)
    visit_2()
    move(East)
    visit_3()
    move(North)
    visit_4()
    move(East)
    visit_5()
    move(North)
    visit_6()
    move(North)
    visit_7()
    move(East)
    visit_8()
    move(North)
    visit_9()
    move(East)
    visit_10()
    move(North)
    visit_11()
    move(North)
    visit_12()
    move(East)
    visit_13()
    move(North)
    visit_14()
    move(East)
    visit_15()
    move(North)
    visit_16()
    move(North)
    visit_17()
    move(East)
    visit_18()
    move(North)
    visit_19()
    move(East)
    visit_20()
    move(North)
    visit_21()
    move(North)
    visit_22()
    move(East)
    visit_23()
    move(North)
    visit_24()
    move(East)


def visit_0():
    global entity_0
    global wish_0
    global growing_0
    global hard_0
    global soil_0
    c = wish_0
    if growing_0:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_0 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_0 = c
            hard_0 = c != GRASS
            growing_0 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_0/hard_0 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_0 = None
        e = entity_0
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_0:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_0:
                if soil_0:
                    till()  # 恢复草地
                    soil_0 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_0 = c
            hard_0 = woody
        return
    if soil_0:
        if hard_0:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_0 = True
    water = get_water()
    if water < 0.52:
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
    entity_0 = None
    hard_0 = False
    growing_0 = True
    return


def visit_1():
    global entity_1
    global wish_1
    global growing_1
    global hard_1
    global soil_1
    c = wish_1
    if growing_1:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_1 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_1 = c
            hard_1 = c != GRASS
            growing_1 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_1/hard_1 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_1 = None
        e = entity_1
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_1:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_1:
                if soil_1:
                    till()  # 恢复草地
                    soil_1 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_1 = c
            hard_1 = woody
        return
    if soil_1:
        if hard_1:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_1 = True
    water = get_water()
    if water < 0.52:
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
    entity_1 = None
    hard_1 = False
    growing_1 = True
    return


def visit_2():
    global entity_2
    global wish_2
    global growing_2
    global hard_2
    global soil_2
    c = wish_2
    if growing_2:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_2 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_2 = c
            hard_2 = c != GRASS
            growing_2 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_2/hard_2 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_2 = None
        e = entity_2
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_2:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_2:
                if soil_2:
                    till()  # 恢复草地
                    soil_2 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_2 = c
            hard_2 = woody
        return
    if soil_2:
        if hard_2:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_2 = True
    water = get_water()
    if water < 0.52:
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
    entity_2 = None
    hard_2 = False
    growing_2 = True
    return


def visit_3():
    global entity_3
    global wish_3
    global growing_3
    global hard_3
    global soil_3
    c = wish_3
    if growing_3:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_3 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_3 = c
            hard_3 = c != GRASS
            growing_3 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_3/hard_3 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_3 = None
        e = entity_3
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_3:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_3:
                if soil_3:
                    till()  # 恢复草地
                    soil_3 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_3 = c
            hard_3 = woody
        return
    if soil_3:
        if hard_3:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_3 = True
    water = get_water()
    if water < 0.52:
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
    entity_3 = None
    hard_3 = False
    growing_3 = True
    return


def visit_4():
    global entity_4
    global wish_4
    global growing_4
    global hard_4
    global soil_4
    c = wish_4
    if growing_4:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_4 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_4 = c
            hard_4 = c != GRASS
            growing_4 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_4/hard_4 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_4 = None
        e = entity_4
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_4:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_4:
                if soil_4:
                    till()  # 恢复草地
                    soil_4 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_4 = c
            hard_4 = woody
        return
    if soil_4:
        if hard_4:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_4 = True
    water = get_water()
    if water < 0.52:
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
    entity_4 = None
    hard_4 = False
    growing_4 = True
    return


def visit_5():
    global entity_5
    global wish_5
    global growing_5
    global hard_5
    global soil_5
    c = wish_5
    if growing_5:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_5 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_5 = c
            hard_5 = c != GRASS
            growing_5 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_5/hard_5 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_5 = None
        e = entity_5
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_5:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_5:
                if soil_5:
                    till()  # 恢复草地
                    soil_5 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_5 = c
            hard_5 = woody
        return
    if soil_5:
        if hard_5:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_5 = True
    water = get_water()
    if water < 0.52:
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
    entity_5 = None
    hard_5 = False
    growing_5 = True
    return


def visit_6():
    global entity_6
    global wish_6
    global growing_6
    global hard_6
    global soil_6
    c = wish_6
    if growing_6:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_6 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_6 = c
            hard_6 = c != GRASS
            growing_6 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_6/hard_6 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_6 = None
        e = entity_6
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_6:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_6:
                if soil_6:
                    till()  # 恢复草地
                    soil_6 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_6 = c
            hard_6 = woody
        return
    if soil_6:
        if hard_6:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_6 = True
    water = get_water()
    if water < 0.52:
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
    entity_6 = None
    hard_6 = False
    growing_6 = True
    return


def visit_7():
    global entity_7
    global wish_7
    global growing_7
    global hard_7
    global soil_7
    c = wish_7
    if growing_7:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_7 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_7 = c
            hard_7 = c != GRASS
            growing_7 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_7/hard_7 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_7 = None
        e = entity_7
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_7:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_7:
                if soil_7:
                    till()  # 恢复草地
                    soil_7 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_7 = c
            hard_7 = woody
        return
    if soil_7:
        if hard_7:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_7 = True
    water = get_water()
    if water < 0.52:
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
    entity_7 = None
    hard_7 = False
    growing_7 = True
    return


def visit_8():
    global entity_8
    global wish_8
    global growing_8
    global hard_8
    global soil_8
    c = wish_8
    if growing_8:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_8 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_8 = c
            hard_8 = c != GRASS
            growing_8 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_8/hard_8 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_8 = None
        e = entity_8
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_8:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_8:
                if soil_8:
                    till()  # 恢复草地
                    soil_8 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_8 = c
            hard_8 = woody
        return
    if soil_8:
        if hard_8:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_8 = True
    water = get_water()
    if water < 0.52:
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
    entity_8 = None
    hard_8 = False
    growing_8 = True
    return


def visit_9():
    global entity_9
    global wish_9
    global growing_9
    global hard_9
    global soil_9
    c = wish_9
    if growing_9:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_9 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_9 = c
            hard_9 = c != GRASS
            growing_9 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_9/hard_9 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_9 = None
        e = entity_9
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_9:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_9:
                if soil_9:
                    till()  # 恢复草地
                    soil_9 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_9 = c
            hard_9 = woody
        return
    if soil_9:
        if hard_9:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_9 = True
    water = get_water()
    if water < 0.52:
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
    entity_9 = None
    hard_9 = False
    growing_9 = True
    return


def visit_10():
    global entity_10
    global wish_10
    global growing_10
    global hard_10
    global soil_10
    c = wish_10
    if growing_10:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_10 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_10 = c
            hard_10 = c != GRASS
            growing_10 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_10/hard_10 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_10 = None
        e = entity_10
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_10:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_10:
                if soil_10:
                    till()  # 恢复草地
                    soil_10 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_10 = c
            hard_10 = woody
        return
    if soil_10:
        if hard_10:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_10 = True
    water = get_water()
    if water < 0.52:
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
    entity_10 = None
    hard_10 = False
    growing_10 = True
    return


def visit_11():
    global entity_11
    global wish_11
    global growing_11
    global hard_11
    global soil_11
    c = wish_11
    if growing_11:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_11 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_11 = c
            hard_11 = c != GRASS
            growing_11 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_11/hard_11 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_11 = None
        e = entity_11
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_11:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_11:
                if soil_11:
                    till()  # 恢复草地
                    soil_11 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_11 = c
            hard_11 = woody
        return
    if soil_11:
        if hard_11:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_11 = True
    water = get_water()
    if water < 0.52:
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
    entity_11 = None
    hard_11 = False
    growing_11 = True
    return


def visit_12():
    global entity_12
    global wish_12
    global growing_12
    global hard_12
    global soil_12
    c = wish_12
    if growing_12:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_12 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_12 = c
            hard_12 = c != GRASS
            growing_12 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_12/hard_12 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_12 = None
        e = entity_12
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_12:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_12:
                if soil_12:
                    till()  # 恢复草地
                    soil_12 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_12 = c
            hard_12 = woody
        return
    if soil_12:
        if hard_12:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_12 = True
    water = get_water()
    if water < 0.52:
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
    entity_12 = None
    hard_12 = False
    growing_12 = True
    return


def visit_13():
    global entity_13
    global wish_13
    global growing_13
    global hard_13
    global soil_13
    c = wish_13
    if growing_13:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_13 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_13 = c
            hard_13 = c != GRASS
            growing_13 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_13/hard_13 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_13 = None
        e = entity_13
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_13:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_13:
                if soil_13:
                    till()  # 恢复草地
                    soil_13 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_13 = c
            hard_13 = woody
        return
    if soil_13:
        if hard_13:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_13 = True
    water = get_water()
    if water < 0.52:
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
    entity_13 = None
    hard_13 = False
    growing_13 = True
    return


def visit_14():
    global entity_14
    global wish_14
    global growing_14
    global hard_14
    global soil_14
    c = wish_14
    if growing_14:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_14 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_14 = c
            hard_14 = c != GRASS
            growing_14 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_14/hard_14 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_14 = None
        e = entity_14
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_14:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_14:
                if soil_14:
                    till()  # 恢复草地
                    soil_14 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_14 = c
            hard_14 = woody
        return
    if soil_14:
        if hard_14:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_14 = True
    water = get_water()
    if water < 0.52:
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
    entity_14 = None
    hard_14 = False
    growing_14 = True
    return


def visit_15():
    global entity_15
    global wish_15
    global growing_15
    global hard_15
    global soil_15
    c = wish_15
    if growing_15:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_15 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_15 = c
            hard_15 = c != GRASS
            growing_15 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_15/hard_15 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_15 = None
        e = entity_15
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_15:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_15:
                if soil_15:
                    till()  # 恢复草地
                    soil_15 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_15 = c
            hard_15 = woody
        return
    if soil_15:
        if hard_15:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_15 = True
    water = get_water()
    if water < 0.52:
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
    entity_15 = None
    hard_15 = False
    growing_15 = True
    return


def visit_16():
    global entity_16
    global wish_16
    global growing_16
    global hard_16
    global soil_16
    c = wish_16
    if growing_16:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_16 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_16 = c
            hard_16 = c != GRASS
            growing_16 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_16/hard_16 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_16 = None
        e = entity_16
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_16:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_16:
                if soil_16:
                    till()  # 恢复草地
                    soil_16 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_16 = c
            hard_16 = woody
        return
    if soil_16:
        if hard_16:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_16 = True
    water = get_water()
    if water < 0.52:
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
    entity_16 = None
    hard_16 = False
    growing_16 = True
    return


def visit_17():
    global entity_17
    global wish_17
    global growing_17
    global hard_17
    global soil_17
    c = wish_17
    if growing_17:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_17 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_17 = c
            hard_17 = c != GRASS
            growing_17 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_17/hard_17 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_17 = None
        e = entity_17
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_17:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_17:
                if soil_17:
                    till()  # 恢复草地
                    soil_17 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_17 = c
            hard_17 = woody
        return
    if soil_17:
        if hard_17:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_17 = True
    water = get_water()
    if water < 0.52:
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
    entity_17 = None
    hard_17 = False
    growing_17 = True
    return


def visit_18():
    global entity_18
    global wish_18
    global growing_18
    global hard_18
    global soil_18
    c = wish_18
    if growing_18:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_18 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_18 = c
            hard_18 = c != GRASS
            growing_18 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_18/hard_18 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_18 = None
        e = entity_18
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_18:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_18:
                if soil_18:
                    till()  # 恢复草地
                    soil_18 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_18 = c
            hard_18 = woody
        return
    if soil_18:
        if hard_18:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_18 = True
    water = get_water()
    if water < 0.52:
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
    entity_18 = None
    hard_18 = False
    growing_18 = True
    return


def visit_19():
    global entity_19
    global wish_19
    global growing_19
    global hard_19
    global soil_19
    c = wish_19
    if growing_19:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_19 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_19 = c
            hard_19 = c != GRASS
            growing_19 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_19/hard_19 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_19 = None
        e = entity_19
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_19:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_19:
                if soil_19:
                    till()  # 恢复草地
                    soil_19 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_19 = c
            hard_19 = woody
        return
    if soil_19:
        if hard_19:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_19 = True
    water = get_water()
    if water < 0.52:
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
    entity_19 = None
    hard_19 = False
    growing_19 = True
    return


def visit_20():
    global entity_20
    global wish_20
    global growing_20
    global hard_20
    global soil_20
    c = wish_20
    if growing_20:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_20 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_20 = c
            hard_20 = c != GRASS
            growing_20 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_20/hard_20 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_20 = None
        e = entity_20
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_20:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_20:
                if soil_20:
                    till()  # 恢复草地
                    soil_20 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_20 = c
            hard_20 = woody
        return
    if soil_20:
        if hard_20:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_20 = True
    water = get_water()
    if water < 0.52:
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
    entity_20 = None
    hard_20 = False
    growing_20 = True
    return


def visit_21():
    global entity_21
    global wish_21
    global growing_21
    global hard_21
    global soil_21
    c = wish_21
    if growing_21:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_21 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_21 = c
            hard_21 = c != GRASS
            growing_21 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_21/hard_21 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_21 = None
        e = entity_21
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_21:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_21:
                if soil_21:
                    till()  # 恢复草地
                    soil_21 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_21 = c
            hard_21 = woody
        return
    if soil_21:
        if hard_21:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_21 = True
    water = get_water()
    if water < 0.52:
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
    entity_21 = None
    hard_21 = False
    growing_21 = True
    return


def visit_22():
    global entity_22
    global wish_22
    global growing_22
    global hard_22
    global soil_22
    c = wish_22
    if growing_22:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_22 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_22 = c
            hard_22 = c != GRASS
            growing_22 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_22/hard_22 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_22 = None
        e = entity_22
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_22:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_22:
                if soil_22:
                    till()  # 恢复草地
                    soil_22 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_22 = c
            hard_22 = woody
        return
    if soil_22:
        if hard_22:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_22 = True
    water = get_water()
    if water < 0.52:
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
    entity_22 = None
    hard_22 = False
    growing_22 = True
    return


def visit_23():
    global entity_23
    global wish_23
    global growing_23
    global hard_23
    global soil_23
    c = wish_23
    if growing_23:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_23 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_23 = c
            hard_23 = c != GRASS
            growing_23 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_23/hard_23 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_23 = None
        e = entity_23
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_23:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_23:
                if soil_23:
                    till()  # 恢复草地
                    soil_23 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_23 = c
            hard_23 = woody
        return
    if soil_23:
        if hard_23:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_23 = True
    water = get_water()
    if water < 0.52:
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
    entity_23 = None
    hard_23 = False
    growing_23 = True
    return


def visit_24():
    global entity_24
    global wish_24
    global growing_24
    global hard_24
    global soil_24
    c = wish_24
    if growing_24:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if c:
            wish_24 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_24 = c
            hard_24 = c != GRASS
            growing_24 = False
            return
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_24/hard_24 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        return
    if c:
        wish_24 = None
        e = entity_24
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_24:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_24:
                if soil_24:
                    till()  # 恢复草地
                    soil_24 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_24 = c
            hard_24 = woody
        return
    if soil_24:
        if hard_24:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_24 = True
    water = get_water()
    if water < 0.52:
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
    entity_24 = None
    hard_24 = False
    growing_24 = True
    return


def sweep_tail():
    if visit_0_tail():
        return True
    move(North)
    if visit_1_tail():
        return True
    move(North)
    if visit_2_tail():
        return True
    move(East)
    if visit_3_tail():
        return True
    move(North)
    if visit_4_tail():
        return True
    move(East)
    if visit_5_tail():
        return True
    move(North)
    if visit_6_tail():
        return True
    move(North)
    if visit_7_tail():
        return True
    move(East)
    if visit_8_tail():
        return True
    move(North)
    if visit_9_tail():
        return True
    move(East)
    if visit_10_tail():
        return True
    move(North)
    if visit_11_tail():
        return True
    move(North)
    if visit_12_tail():
        return True
    move(East)
    if visit_13_tail():
        return True
    move(North)
    if visit_14_tail():
        return True
    move(East)
    if visit_15_tail():
        return True
    move(North)
    if visit_16_tail():
        return True
    move(North)
    if visit_17_tail():
        return True
    move(East)
    if visit_18_tail():
        return True
    move(North)
    if visit_19_tail():
        return True
    move(East)
    if visit_20_tail():
        return True
    move(North)
    if visit_21_tail():
        return True
    move(North)
    if visit_22_tail():
        return True
    move(East)
    if visit_23_tail():
        return True
    move(North)
    if visit_24_tail():
        return True
    move(East)
    return False


def visit_0_tail():
    global entity_0
    global wish_0
    global remaining
    global growing_0
    global hard_0
    global soil_0
    c = wish_0
    if growing_0:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_0 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_0 = c
            hard_0 = c != GRASS
            growing_0 = False
            return False
        if not remaining:
            growing_0 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_0/hard_0 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_0 = None
        e = entity_0
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_0:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_0:
                if soil_0:
                    till()  # 恢复草地
                    soil_0 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_0 = c
            hard_0 = woody
        return False
    if not remaining:
        return False
    if soil_0:
        if hard_0:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_0 = True
    water = get_water()
    if water < 0.52:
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
    entity_0 = None
    hard_0 = False
    growing_0 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_1_tail():
    global entity_1
    global wish_1
    global remaining
    global growing_1
    global hard_1
    global soil_1
    c = wish_1
    if growing_1:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_1 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_1 = c
            hard_1 = c != GRASS
            growing_1 = False
            return False
        if not remaining:
            growing_1 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_1/hard_1 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_1 = None
        e = entity_1
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_1:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_1:
                if soil_1:
                    till()  # 恢复草地
                    soil_1 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_1 = c
            hard_1 = woody
        return False
    if not remaining:
        return False
    if soil_1:
        if hard_1:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_1 = True
    water = get_water()
    if water < 0.52:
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
    entity_1 = None
    hard_1 = False
    growing_1 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_2_tail():
    global entity_2
    global wish_2
    global remaining
    global growing_2
    global hard_2
    global soil_2
    c = wish_2
    if growing_2:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_2 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_2 = c
            hard_2 = c != GRASS
            growing_2 = False
            return False
        if not remaining:
            growing_2 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_2/hard_2 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_2 = None
        e = entity_2
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_2:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_2:
                if soil_2:
                    till()  # 恢复草地
                    soil_2 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_2 = c
            hard_2 = woody
        return False
    if not remaining:
        return False
    if soil_2:
        if hard_2:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_2 = True
    water = get_water()
    if water < 0.52:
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
    entity_2 = None
    hard_2 = False
    growing_2 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_3_tail():
    global entity_3
    global wish_3
    global remaining
    global growing_3
    global hard_3
    global soil_3
    c = wish_3
    if growing_3:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_3 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_3 = c
            hard_3 = c != GRASS
            growing_3 = False
            return False
        if not remaining:
            growing_3 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_3/hard_3 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_3 = None
        e = entity_3
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_3:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_3:
                if soil_3:
                    till()  # 恢复草地
                    soil_3 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_3 = c
            hard_3 = woody
        return False
    if not remaining:
        return False
    if soil_3:
        if hard_3:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_3 = True
    water = get_water()
    if water < 0.52:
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
    entity_3 = None
    hard_3 = False
    growing_3 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_4_tail():
    global entity_4
    global wish_4
    global remaining
    global growing_4
    global hard_4
    global soil_4
    c = wish_4
    if growing_4:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_4 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_4 = c
            hard_4 = c != GRASS
            growing_4 = False
            return False
        if not remaining:
            growing_4 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_4/hard_4 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_4 = None
        e = entity_4
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_4:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_4:
                if soil_4:
                    till()  # 恢复草地
                    soil_4 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_4 = c
            hard_4 = woody
        return False
    if not remaining:
        return False
    if soil_4:
        if hard_4:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_4 = True
    water = get_water()
    if water < 0.52:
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
    entity_4 = None
    hard_4 = False
    growing_4 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_5_tail():
    global entity_5
    global wish_5
    global remaining
    global growing_5
    global hard_5
    global soil_5
    c = wish_5
    if growing_5:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_5 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_5 = c
            hard_5 = c != GRASS
            growing_5 = False
            return False
        if not remaining:
            growing_5 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_5/hard_5 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_5 = None
        e = entity_5
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_5:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_5:
                if soil_5:
                    till()  # 恢复草地
                    soil_5 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_5 = c
            hard_5 = woody
        return False
    if not remaining:
        return False
    if soil_5:
        if hard_5:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_5 = True
    water = get_water()
    if water < 0.52:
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
    entity_5 = None
    hard_5 = False
    growing_5 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_6_tail():
    global entity_6
    global wish_6
    global remaining
    global growing_6
    global hard_6
    global soil_6
    c = wish_6
    if growing_6:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_6 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_6 = c
            hard_6 = c != GRASS
            growing_6 = False
            return False
        if not remaining:
            growing_6 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_6/hard_6 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_6 = None
        e = entity_6
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_6:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_6:
                if soil_6:
                    till()  # 恢复草地
                    soil_6 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_6 = c
            hard_6 = woody
        return False
    if not remaining:
        return False
    if soil_6:
        if hard_6:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_6 = True
    water = get_water()
    if water < 0.52:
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
    entity_6 = None
    hard_6 = False
    growing_6 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_7_tail():
    global entity_7
    global wish_7
    global remaining
    global growing_7
    global hard_7
    global soil_7
    c = wish_7
    if growing_7:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_7 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_7 = c
            hard_7 = c != GRASS
            growing_7 = False
            return False
        if not remaining:
            growing_7 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_7/hard_7 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_7 = None
        e = entity_7
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_7:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_7:
                if soil_7:
                    till()  # 恢复草地
                    soil_7 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_7 = c
            hard_7 = woody
        return False
    if not remaining:
        return False
    if soil_7:
        if hard_7:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_7 = True
    water = get_water()
    if water < 0.52:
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
    entity_7 = None
    hard_7 = False
    growing_7 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_8_tail():
    global entity_8
    global wish_8
    global remaining
    global growing_8
    global hard_8
    global soil_8
    c = wish_8
    if growing_8:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_8 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_8 = c
            hard_8 = c != GRASS
            growing_8 = False
            return False
        if not remaining:
            growing_8 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_8/hard_8 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_8 = None
        e = entity_8
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_8:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_8:
                if soil_8:
                    till()  # 恢复草地
                    soil_8 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_8 = c
            hard_8 = woody
        return False
    if not remaining:
        return False
    if soil_8:
        if hard_8:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_8 = True
    water = get_water()
    if water < 0.52:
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
    entity_8 = None
    hard_8 = False
    growing_8 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_9_tail():
    global entity_9
    global wish_9
    global remaining
    global growing_9
    global hard_9
    global soil_9
    c = wish_9
    if growing_9:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_9 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_9 = c
            hard_9 = c != GRASS
            growing_9 = False
            return False
        if not remaining:
            growing_9 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_9/hard_9 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_9 = None
        e = entity_9
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_9:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_9:
                if soil_9:
                    till()  # 恢复草地
                    soil_9 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_9 = c
            hard_9 = woody
        return False
    if not remaining:
        return False
    if soil_9:
        if hard_9:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_9 = True
    water = get_water()
    if water < 0.52:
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
    entity_9 = None
    hard_9 = False
    growing_9 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_10_tail():
    global entity_10
    global wish_10
    global remaining
    global growing_10
    global hard_10
    global soil_10
    c = wish_10
    if growing_10:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_10 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_10 = c
            hard_10 = c != GRASS
            growing_10 = False
            return False
        if not remaining:
            growing_10 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_10/hard_10 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_10 = None
        e = entity_10
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_10:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_10:
                if soil_10:
                    till()  # 恢复草地
                    soil_10 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_10 = c
            hard_10 = woody
        return False
    if not remaining:
        return False
    if soil_10:
        if hard_10:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_10 = True
    water = get_water()
    if water < 0.52:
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
    entity_10 = None
    hard_10 = False
    growing_10 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_11_tail():
    global entity_11
    global wish_11
    global remaining
    global growing_11
    global hard_11
    global soil_11
    c = wish_11
    if growing_11:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_11 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_11 = c
            hard_11 = c != GRASS
            growing_11 = False
            return False
        if not remaining:
            growing_11 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_11/hard_11 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_11 = None
        e = entity_11
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_11:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_11:
                if soil_11:
                    till()  # 恢复草地
                    soil_11 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_11 = c
            hard_11 = woody
        return False
    if not remaining:
        return False
    if soil_11:
        if hard_11:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_11 = True
    water = get_water()
    if water < 0.52:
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
    entity_11 = None
    hard_11 = False
    growing_11 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_12_tail():
    global entity_12
    global wish_12
    global remaining
    global growing_12
    global hard_12
    global soil_12
    c = wish_12
    if growing_12:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_12 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_12 = c
            hard_12 = c != GRASS
            growing_12 = False
            return False
        if not remaining:
            growing_12 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_12/hard_12 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_12 = None
        e = entity_12
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_12:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_12:
                if soil_12:
                    till()  # 恢复草地
                    soil_12 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_12 = c
            hard_12 = woody
        return False
    if not remaining:
        return False
    if soil_12:
        if hard_12:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_12 = True
    water = get_water()
    if water < 0.52:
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
    entity_12 = None
    hard_12 = False
    growing_12 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_13_tail():
    global entity_13
    global wish_13
    global remaining
    global growing_13
    global hard_13
    global soil_13
    c = wish_13
    if growing_13:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_13 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_13 = c
            hard_13 = c != GRASS
            growing_13 = False
            return False
        if not remaining:
            growing_13 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_13/hard_13 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_13 = None
        e = entity_13
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_13:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_13:
                if soil_13:
                    till()  # 恢复草地
                    soil_13 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_13 = c
            hard_13 = woody
        return False
    if not remaining:
        return False
    if soil_13:
        if hard_13:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_13 = True
    water = get_water()
    if water < 0.52:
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
    entity_13 = None
    hard_13 = False
    growing_13 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_14_tail():
    global entity_14
    global wish_14
    global remaining
    global growing_14
    global hard_14
    global soil_14
    c = wish_14
    if growing_14:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_14 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_14 = c
            hard_14 = c != GRASS
            growing_14 = False
            return False
        if not remaining:
            growing_14 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_14/hard_14 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_14 = None
        e = entity_14
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_14:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_14:
                if soil_14:
                    till()  # 恢复草地
                    soil_14 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_14 = c
            hard_14 = woody
        return False
    if not remaining:
        return False
    if soil_14:
        if hard_14:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_14 = True
    water = get_water()
    if water < 0.52:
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
    entity_14 = None
    hard_14 = False
    growing_14 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_15_tail():
    global entity_15
    global wish_15
    global remaining
    global growing_15
    global hard_15
    global soil_15
    c = wish_15
    if growing_15:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_15 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_15 = c
            hard_15 = c != GRASS
            growing_15 = False
            return False
        if not remaining:
            growing_15 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_15/hard_15 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_15 = None
        e = entity_15
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_15:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_15:
                if soil_15:
                    till()  # 恢复草地
                    soil_15 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_15 = c
            hard_15 = woody
        return False
    if not remaining:
        return False
    if soil_15:
        if hard_15:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_15 = True
    water = get_water()
    if water < 0.52:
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
    entity_15 = None
    hard_15 = False
    growing_15 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_16_tail():
    global entity_16
    global wish_16
    global remaining
    global growing_16
    global hard_16
    global soil_16
    c = wish_16
    if growing_16:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_16 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_16 = c
            hard_16 = c != GRASS
            growing_16 = False
            return False
        if not remaining:
            growing_16 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_16/hard_16 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_16 = None
        e = entity_16
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_16:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_16:
                if soil_16:
                    till()  # 恢复草地
                    soil_16 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_16 = c
            hard_16 = woody
        return False
    if not remaining:
        return False
    if soil_16:
        if hard_16:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_16 = True
    water = get_water()
    if water < 0.52:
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
    entity_16 = None
    hard_16 = False
    growing_16 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_17_tail():
    global entity_17
    global wish_17
    global remaining
    global growing_17
    global hard_17
    global soil_17
    c = wish_17
    if growing_17:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_17 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_17 = c
            hard_17 = c != GRASS
            growing_17 = False
            return False
        if not remaining:
            growing_17 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_17/hard_17 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_17 = None
        e = entity_17
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_17:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_17:
                if soil_17:
                    till()  # 恢复草地
                    soil_17 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_17 = c
            hard_17 = woody
        return False
    if not remaining:
        return False
    if soil_17:
        if hard_17:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_17 = True
    water = get_water()
    if water < 0.52:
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
    entity_17 = None
    hard_17 = False
    growing_17 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_18_tail():
    global entity_18
    global wish_18
    global remaining
    global growing_18
    global hard_18
    global soil_18
    c = wish_18
    if growing_18:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_18 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_18 = c
            hard_18 = c != GRASS
            growing_18 = False
            return False
        if not remaining:
            growing_18 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_18/hard_18 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_18 = None
        e = entity_18
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_18:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_18:
                if soil_18:
                    till()  # 恢复草地
                    soil_18 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_18 = c
            hard_18 = woody
        return False
    if not remaining:
        return False
    if soil_18:
        if hard_18:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_18 = True
    water = get_water()
    if water < 0.52:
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
    entity_18 = None
    hard_18 = False
    growing_18 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_19_tail():
    global entity_19
    global wish_19
    global remaining
    global growing_19
    global hard_19
    global soil_19
    c = wish_19
    if growing_19:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_19 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_19 = c
            hard_19 = c != GRASS
            growing_19 = False
            return False
        if not remaining:
            growing_19 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_19/hard_19 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_19 = None
        e = entity_19
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_19:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_19:
                if soil_19:
                    till()  # 恢复草地
                    soil_19 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_19 = c
            hard_19 = woody
        return False
    if not remaining:
        return False
    if soil_19:
        if hard_19:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_19 = True
    water = get_water()
    if water < 0.52:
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
    entity_19 = None
    hard_19 = False
    growing_19 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_20_tail():
    global entity_20
    global wish_20
    global remaining
    global growing_20
    global hard_20
    global soil_20
    c = wish_20
    if growing_20:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_20 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_20 = c
            hard_20 = c != GRASS
            growing_20 = False
            return False
        if not remaining:
            growing_20 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_20/hard_20 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_20 = None
        e = entity_20
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_20:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_20:
                if soil_20:
                    till()  # 恢复草地
                    soil_20 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_20 = c
            hard_20 = woody
        return False
    if not remaining:
        return False
    if soil_20:
        if hard_20:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_20 = True
    water = get_water()
    if water < 0.52:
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
    entity_20 = None
    hard_20 = False
    growing_20 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_21_tail():
    global entity_21
    global wish_21
    global remaining
    global growing_21
    global hard_21
    global soil_21
    c = wish_21
    if growing_21:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_21 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_21 = c
            hard_21 = c != GRASS
            growing_21 = False
            return False
        if not remaining:
            growing_21 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_21/hard_21 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_21 = None
        e = entity_21
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_21:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_21:
                if soil_21:
                    till()  # 恢复草地
                    soil_21 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_21 = c
            hard_21 = woody
        return False
    if not remaining:
        return False
    if soil_21:
        if hard_21:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_21 = True
    water = get_water()
    if water < 0.52:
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
    entity_21 = None
    hard_21 = False
    growing_21 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_22_tail():
    global entity_22
    global wish_22
    global remaining
    global growing_22
    global hard_22
    global soil_22
    c = wish_22
    if growing_22:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_22 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_22 = c
            hard_22 = c != GRASS
            growing_22 = False
            return False
        if not remaining:
            growing_22 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_22/hard_22 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_22 = None
        e = entity_22
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_22:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_22:
                if soil_22:
                    till()  # 恢复草地
                    soil_22 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_22 = c
            hard_22 = woody
        return False
    if not remaining:
        return False
    if soil_22:
        if hard_22:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_22 = True
    water = get_water()
    if water < 0.52:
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
    entity_22 = None
    hard_22 = False
    growing_22 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_23_tail():
    global entity_23
    global wish_23
    global remaining
    global growing_23
    global hard_23
    global soil_23
    c = wish_23
    if growing_23:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_23 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_23 = c
            hard_23 = c != GRASS
            growing_23 = False
            return False
        if not remaining:
            growing_23 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_23/hard_23 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_23 = None
        e = entity_23
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_23:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_23:
                if soil_23:
                    till()  # 恢复草地
                    soil_23 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_23 = c
            hard_23 = woody
        return False
    if not remaining:
        return False
    if soil_23:
        if hard_23:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_23 = True
    water = get_water()
    if water < 0.52:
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
    entity_23 = None
    hard_23 = False
    growing_23 = True
    if remaining > 0:
        remaining -= 1
    return False


def visit_24_tail():
    global entity_24
    global wish_24
    global remaining
    global growing_24
    global hard_24
    global soil_24
    c = wish_24
    if growing_24:
        while not can_harvest():
            continue
        harvest()  # 生产收割
        if not remaining and num_items(Items.Carrot) >= 100000000:
            return True
        if c:
            wish_24 = None
            plant(c)  # 产后直种支撑（已知土且无硬支撑）
            entity_24 = c
            hard_24 = c != GRASS
            growing_24 = False
            return False
        if not remaining:
            growing_24 = False
            return False
        water = get_water()
        if water < 0.52:
            stock = num_items(Items.Water)
            if stock >= 4 and water < 0.25:
                use_item(Items.Water, 4)
            elif stock >= 3 and water < 0.5:
                use_item(Items.Water, 3)
            elif stock >= 2:
                use_item(Items.Water, 2)
            elif stock:
                use_item(Items.Water, 1)
        plant(Entities.Carrot)  # 连续生产（跳过已知 soil_24/hard_24 检查）
        while REJECT_WISH[get_companion()]():
            harvest()  # 重抽
            plant(Entities.Carrot)  # 重抽
        if remaining > 0:
            remaining -= 1
        return False
    if c:
        wish_24 = None
        e = entity_24
        if e != c:
            woody = c != GRASS
            if woody:
                if hard_24:
                    harvest()  # 清支撑
                plant(c)  # 种支撑
            elif hard_24:
                if soil_24:
                    till()  # 恢复草地
                    soil_24 = False
                else:
                    harvest()  # 清支撑
            else:
                plant(GRASS)  # 空土补草
            entity_24 = c
            hard_24 = woody
        return False
    if not remaining:
        return False
    if soil_24:
        if hard_24:
            harvest()  # 清支撑
    else:
        till()  # 生产翻地
        soil_24 = True
    water = get_water()
    if water < 0.52:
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
    entity_24 = None
    hard_24 = False
    growing_24 = True
    if remaining > 0:
        remaining -= 1
    return False


GRASS = Entities.Grass
BUSH = Entities.Bush
TREE = Entities.Tree


def claim_0_1():
    global wish_0
    if wish_0:
        return wish_0 != GRASS
    wish_0 = GRASS
    return False


def claim_0_2():
    global wish_0
    if wish_0:
        return wish_0 != BUSH
    wish_0 = BUSH
    return False


def claim_0_3():
    global wish_0
    if wish_0:
        return wish_0 != TREE
    wish_0 = TREE
    return False


def claim_1_1():
    global wish_1
    if wish_1:
        return wish_1 != GRASS
    wish_1 = GRASS
    return False


def claim_1_2():
    global wish_1
    if wish_1:
        return wish_1 != BUSH
    wish_1 = BUSH
    return False


def claim_1_3():
    global wish_1
    if wish_1:
        return wish_1 != TREE
    wish_1 = TREE
    return False


def claim_2_1():
    global wish_2
    if wish_2:
        return wish_2 != GRASS
    wish_2 = GRASS
    return False


def claim_2_2():
    global wish_2
    if wish_2:
        return wish_2 != BUSH
    wish_2 = BUSH
    return False


def claim_2_3():
    global wish_2
    if wish_2:
        return wish_2 != TREE
    wish_2 = TREE
    return False


def claim_3_1():
    global wish_3
    if wish_3:
        return wish_3 != GRASS
    wish_3 = GRASS
    return False


def claim_3_2():
    global wish_3
    if wish_3:
        return wish_3 != BUSH
    wish_3 = BUSH
    return False


def claim_3_3():
    global wish_3
    if wish_3:
        return wish_3 != TREE
    wish_3 = TREE
    return False


def claim_4_1():
    global wish_4
    if wish_4:
        return wish_4 != GRASS
    wish_4 = GRASS
    return False


def claim_4_2():
    global wish_4
    if wish_4:
        return wish_4 != BUSH
    wish_4 = BUSH
    return False


def claim_4_3():
    global wish_4
    if wish_4:
        return wish_4 != TREE
    wish_4 = TREE
    return False


def claim_5_1():
    global wish_5
    if wish_5:
        return wish_5 != GRASS
    wish_5 = GRASS
    return False


def claim_5_2():
    global wish_5
    if wish_5:
        return wish_5 != BUSH
    wish_5 = BUSH
    return False


def claim_5_3():
    global wish_5
    if wish_5:
        return wish_5 != TREE
    wish_5 = TREE
    return False


def claim_6_1():
    global wish_6
    if wish_6:
        return wish_6 != GRASS
    wish_6 = GRASS
    return False


def claim_6_2():
    global wish_6
    if wish_6:
        return wish_6 != BUSH
    wish_6 = BUSH
    return False


def claim_6_3():
    global wish_6
    if wish_6:
        return wish_6 != TREE
    wish_6 = TREE
    return False


def claim_7_1():
    global wish_7
    if wish_7:
        return wish_7 != GRASS
    wish_7 = GRASS
    return False


def claim_7_2():
    global wish_7
    if wish_7:
        return wish_7 != BUSH
    wish_7 = BUSH
    return False


def claim_7_3():
    global wish_7
    if wish_7:
        return wish_7 != TREE
    wish_7 = TREE
    return False


def claim_8_1():
    global wish_8
    if wish_8:
        return wish_8 != GRASS
    wish_8 = GRASS
    return False


def claim_8_2():
    global wish_8
    if wish_8:
        return wish_8 != BUSH
    wish_8 = BUSH
    return False


def claim_8_3():
    global wish_8
    if wish_8:
        return wish_8 != TREE
    wish_8 = TREE
    return False


def claim_9_1():
    global wish_9
    if wish_9:
        return wish_9 != GRASS
    wish_9 = GRASS
    return False


def claim_9_2():
    global wish_9
    if wish_9:
        return wish_9 != BUSH
    wish_9 = BUSH
    return False


def claim_9_3():
    global wish_9
    if wish_9:
        return wish_9 != TREE
    wish_9 = TREE
    return False


def claim_10_1():
    global wish_10
    if wish_10:
        return wish_10 != GRASS
    wish_10 = GRASS
    return False


def claim_10_2():
    global wish_10
    if wish_10:
        return wish_10 != BUSH
    wish_10 = BUSH
    return False


def claim_10_3():
    global wish_10
    if wish_10:
        return wish_10 != TREE
    wish_10 = TREE
    return False


def claim_11_1():
    global wish_11
    if wish_11:
        return wish_11 != GRASS
    wish_11 = GRASS
    return False


def claim_11_2():
    global wish_11
    if wish_11:
        return wish_11 != BUSH
    wish_11 = BUSH
    return False


def claim_11_3():
    global wish_11
    if wish_11:
        return wish_11 != TREE
    wish_11 = TREE
    return False


def claim_12_1():
    global wish_12
    if wish_12:
        return wish_12 != GRASS
    wish_12 = GRASS
    return False


def claim_12_2():
    global wish_12
    if wish_12:
        return wish_12 != BUSH
    wish_12 = BUSH
    return False


def claim_12_3():
    global wish_12
    if wish_12:
        return wish_12 != TREE
    wish_12 = TREE
    return False


def claim_13_1():
    global wish_13
    if wish_13:
        return wish_13 != GRASS
    wish_13 = GRASS
    return False


def claim_13_2():
    global wish_13
    if wish_13:
        return wish_13 != BUSH
    wish_13 = BUSH
    return False


def claim_13_3():
    global wish_13
    if wish_13:
        return wish_13 != TREE
    wish_13 = TREE
    return False


def claim_14_1():
    global wish_14
    if wish_14:
        return wish_14 != GRASS
    wish_14 = GRASS
    return False


def claim_14_2():
    global wish_14
    if wish_14:
        return wish_14 != BUSH
    wish_14 = BUSH
    return False


def claim_14_3():
    global wish_14
    if wish_14:
        return wish_14 != TREE
    wish_14 = TREE
    return False


def claim_15_1():
    global wish_15
    if wish_15:
        return wish_15 != GRASS
    wish_15 = GRASS
    return False


def claim_15_2():
    global wish_15
    if wish_15:
        return wish_15 != BUSH
    wish_15 = BUSH
    return False


def claim_15_3():
    global wish_15
    if wish_15:
        return wish_15 != TREE
    wish_15 = TREE
    return False


def claim_16_1():
    global wish_16
    if wish_16:
        return wish_16 != GRASS
    wish_16 = GRASS
    return False


def claim_16_2():
    global wish_16
    if wish_16:
        return wish_16 != BUSH
    wish_16 = BUSH
    return False


def claim_16_3():
    global wish_16
    if wish_16:
        return wish_16 != TREE
    wish_16 = TREE
    return False


def claim_17_1():
    global wish_17
    if wish_17:
        return wish_17 != GRASS
    wish_17 = GRASS
    return False


def claim_17_2():
    global wish_17
    if wish_17:
        return wish_17 != BUSH
    wish_17 = BUSH
    return False


def claim_17_3():
    global wish_17
    if wish_17:
        return wish_17 != TREE
    wish_17 = TREE
    return False


def claim_18_1():
    global wish_18
    if wish_18:
        return wish_18 != GRASS
    wish_18 = GRASS
    return False


def claim_18_2():
    global wish_18
    if wish_18:
        return wish_18 != BUSH
    wish_18 = BUSH
    return False


def claim_18_3():
    global wish_18
    if wish_18:
        return wish_18 != TREE
    wish_18 = TREE
    return False


def claim_19_1():
    global wish_19
    if wish_19:
        return wish_19 != GRASS
    wish_19 = GRASS
    return False


def claim_19_2():
    global wish_19
    if wish_19:
        return wish_19 != BUSH
    wish_19 = BUSH
    return False


def claim_19_3():
    global wish_19
    if wish_19:
        return wish_19 != TREE
    wish_19 = TREE
    return False


def claim_20_1():
    global wish_20
    if wish_20:
        return wish_20 != GRASS
    wish_20 = GRASS
    return False


def claim_20_2():
    global wish_20
    if wish_20:
        return wish_20 != BUSH
    wish_20 = BUSH
    return False


def claim_20_3():
    global wish_20
    if wish_20:
        return wish_20 != TREE
    wish_20 = TREE
    return False


def claim_21_1():
    global wish_21
    if wish_21:
        return wish_21 != GRASS
    wish_21 = GRASS
    return False


def claim_21_2():
    global wish_21
    if wish_21:
        return wish_21 != BUSH
    wish_21 = BUSH
    return False


def claim_21_3():
    global wish_21
    if wish_21:
        return wish_21 != TREE
    wish_21 = TREE
    return False


def claim_22_1():
    global wish_22
    if wish_22:
        return wish_22 != GRASS
    wish_22 = GRASS
    return False


def claim_22_2():
    global wish_22
    if wish_22:
        return wish_22 != BUSH
    wish_22 = BUSH
    return False


def claim_22_3():
    global wish_22
    if wish_22:
        return wish_22 != TREE
    wish_22 = TREE
    return False


def claim_23_1():
    global wish_23
    if wish_23:
        return wish_23 != GRASS
    wish_23 = GRASS
    return False


def claim_23_2():
    global wish_23
    if wish_23:
        return wish_23 != BUSH
    wish_23 = BUSH
    return False


def claim_23_3():
    global wish_23
    if wish_23:
        return wish_23 != TREE
    wish_23 = TREE
    return False


def claim_24_1():
    global wish_24
    if wish_24:
        return wish_24 != GRASS
    wish_24 = GRASS
    return False


def claim_24_2():
    global wish_24
    if wish_24:
        return wish_24 != BUSH
    wish_24 = BUSH
    return False


def claim_24_3():
    global wish_24
    if wish_24:
        return wish_24 != TREE
    wish_24 = TREE
    return False


REJECT_WISH = {
    (Entities.Grass, (0, 0)): claim_0_1,
    (Entities.Bush, (0, 0)): claim_0_2,
    (Entities.Tree, (0, 0)): claim_0_3,
    (Entities.Grass, (0, 1)): claim_1_1,
    (Entities.Bush, (0, 1)): claim_1_2,
    (Entities.Tree, (0, 1)): claim_1_3,
    (Entities.Grass, (0, 2)): claim_2_1,
    (Entities.Bush, (0, 2)): claim_2_2,
    (Entities.Tree, (0, 2)): claim_2_3,
    (Entities.Grass, (1, 2)): claim_3_1,
    (Entities.Bush, (1, 2)): claim_3_2,
    (Entities.Tree, (1, 2)): claim_3_3,
    (Entities.Grass, (1, 3)): claim_4_1,
    (Entities.Bush, (1, 3)): claim_4_2,
    (Entities.Tree, (1, 3)): claim_4_3,
    (Entities.Grass, (2, 3)): claim_5_1,
    (Entities.Bush, (2, 3)): claim_5_2,
    (Entities.Tree, (2, 3)): claim_5_3,
    (Entities.Grass, (2, 4)): claim_6_1,
    (Entities.Bush, (2, 4)): claim_6_2,
    (Entities.Tree, (2, 4)): claim_6_3,
    (Entities.Grass, (2, 0)): claim_7_1,
    (Entities.Bush, (2, 0)): claim_7_2,
    (Entities.Tree, (2, 0)): claim_7_3,
    (Entities.Grass, (3, 0)): claim_8_1,
    (Entities.Bush, (3, 0)): claim_8_2,
    (Entities.Tree, (3, 0)): claim_8_3,
    (Entities.Grass, (3, 1)): claim_9_1,
    (Entities.Bush, (3, 1)): claim_9_2,
    (Entities.Tree, (3, 1)): claim_9_3,
    (Entities.Grass, (4, 1)): claim_10_1,
    (Entities.Bush, (4, 1)): claim_10_2,
    (Entities.Tree, (4, 1)): claim_10_3,
    (Entities.Grass, (4, 2)): claim_11_1,
    (Entities.Bush, (4, 2)): claim_11_2,
    (Entities.Tree, (4, 2)): claim_11_3,
    (Entities.Grass, (4, 3)): claim_12_1,
    (Entities.Bush, (4, 3)): claim_12_2,
    (Entities.Tree, (4, 3)): claim_12_3,
    (Entities.Grass, (0, 3)): claim_13_1,
    (Entities.Bush, (0, 3)): claim_13_2,
    (Entities.Tree, (0, 3)): claim_13_3,
    (Entities.Grass, (0, 4)): claim_14_1,
    (Entities.Bush, (0, 4)): claim_14_2,
    (Entities.Tree, (0, 4)): claim_14_3,
    (Entities.Grass, (1, 4)): claim_15_1,
    (Entities.Bush, (1, 4)): claim_15_2,
    (Entities.Tree, (1, 4)): claim_15_3,
    (Entities.Grass, (1, 0)): claim_16_1,
    (Entities.Bush, (1, 0)): claim_16_2,
    (Entities.Tree, (1, 0)): claim_16_3,
    (Entities.Grass, (1, 1)): claim_17_1,
    (Entities.Bush, (1, 1)): claim_17_2,
    (Entities.Tree, (1, 1)): claim_17_3,
    (Entities.Grass, (2, 1)): claim_18_1,
    (Entities.Bush, (2, 1)): claim_18_2,
    (Entities.Tree, (2, 1)): claim_18_3,
    (Entities.Grass, (2, 2)): claim_19_1,
    (Entities.Bush, (2, 2)): claim_19_2,
    (Entities.Tree, (2, 2)): claim_19_3,
    (Entities.Grass, (3, 2)): claim_20_1,
    (Entities.Bush, (3, 2)): claim_20_2,
    (Entities.Tree, (3, 2)): claim_20_3,
    (Entities.Grass, (3, 3)): claim_21_1,
    (Entities.Bush, (3, 3)): claim_21_2,
    (Entities.Tree, (3, 3)): claim_21_3,
    (Entities.Grass, (3, 4)): claim_22_1,
    (Entities.Bush, (3, 4)): claim_22_2,
    (Entities.Tree, (3, 4)): claim_22_3,
    (Entities.Grass, (4, 4)): claim_23_1,
    (Entities.Bush, (4, 4)): claim_23_2,
    (Entities.Tree, (4, 4)): claim_23_3,
    (Entities.Grass, (4, 0)): claim_24_1,
    (Entities.Bush, (4, 0)): claim_24_2,
    (Entities.Tree, (4, 0)): claim_24_3,
}


remaining = -1
entity_0 = GRASS
soil_0 = False
wish_0 = None
hard_0 = False
growing_0 = False
entity_1 = GRASS
soil_1 = False
wish_1 = None
hard_1 = False
growing_1 = False
entity_2 = GRASS
soil_2 = False
wish_2 = None
hard_2 = False
growing_2 = False
entity_3 = GRASS
soil_3 = False
wish_3 = None
hard_3 = False
growing_3 = False
entity_4 = GRASS
soil_4 = False
wish_4 = None
hard_4 = False
growing_4 = False
entity_5 = GRASS
soil_5 = False
wish_5 = None
hard_5 = False
growing_5 = False
entity_6 = GRASS
soil_6 = False
wish_6 = None
hard_6 = False
growing_6 = False
entity_7 = GRASS
soil_7 = False
wish_7 = None
hard_7 = False
growing_7 = False
entity_8 = GRASS
soil_8 = False
wish_8 = None
hard_8 = False
growing_8 = False
entity_9 = GRASS
soil_9 = False
wish_9 = None
hard_9 = False
growing_9 = False
entity_10 = GRASS
soil_10 = False
wish_10 = None
hard_10 = False
growing_10 = False
entity_11 = GRASS
soil_11 = False
wish_11 = None
hard_11 = False
growing_11 = False
entity_12 = GRASS
soil_12 = False
wish_12 = None
hard_12 = False
growing_12 = False
entity_13 = GRASS
soil_13 = False
wish_13 = None
hard_13 = False
growing_13 = False
entity_14 = GRASS
soil_14 = False
wish_14 = None
hard_14 = False
growing_14 = False
entity_15 = GRASS
soil_15 = False
wish_15 = None
hard_15 = False
growing_15 = False
entity_16 = GRASS
soil_16 = False
wish_16 = None
hard_16 = False
growing_16 = False
entity_17 = GRASS
soil_17 = False
wish_17 = None
hard_17 = False
growing_17 = False
entity_18 = GRASS
soil_18 = False
wish_18 = None
hard_18 = False
growing_18 = False
entity_19 = GRASS
soil_19 = False
wish_19 = None
hard_19 = False
growing_19 = False
entity_20 = GRASS
soil_20 = False
wish_20 = None
hard_20 = False
growing_20 = False
entity_21 = GRASS
soil_21 = False
wish_21 = None
hard_21 = False
growing_21 = False
entity_22 = GRASS
soil_22 = False
wish_22 = None
hard_22 = False
growing_22 = False
entity_23 = GRASS
soil_23 = False
wish_23 = None
hard_23 = False
growing_23 = False
entity_24 = GRASS
soil_24 = False
wish_24 = None
hard_24 = False
growing_24 = False


def count_active():
    return growing_0 + growing_1 + growing_2 + growing_3 + growing_4 + growing_5 + growing_6 + growing_7 + growing_8 + growing_9 + growing_10 + growing_11 + growing_12 + growing_13 + growing_14 + growing_15 + growing_16 + growing_17 + growing_18 + growing_19 + growing_20 + growing_21 + growing_22 + growing_23 + growing_24


if __name__ == "__main__":
    lb_carrots_single()
