from __builtins__ import *
# 完整轮时间：3:08.271（本地原版随机 39 轮均值）。
# 生成自：leaderboard/research/lb_carrots/carrots_multi_gen.py + leaderboard/research/lb_carrots/lb_carrots.py
# 生成配置：leaderboard/research/lb_carrots/lb_carrots.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 来源：enihsyou/The-Farmer-Was-Replaced，blob 0f9dcb9479abcf8219819eaa38c0bd6f785196b3。


def lb_carrots():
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
    warmup(build_warm_decode(x, y))
    for _ in range(36):
        sweep()
    checking = True
    while not sweep():
        continue


def hydrate(water):
    if water >= 0.90:
        return
    stock = num_items(Items.Water)
    if stock < 12:
        if stock >= 9 and water < 0.25:
            use_item(Items.Water, 1)
    elif stock < 32:
        if water < 0.50:
            use_item(Items.Water, 1)
    elif stock < 72:
        if water < 0.75:
            use_item(Items.Water, 1)
    elif stock <= 100:
        use_item(Items.Water, 1)
    else:
        if water < 0.75:
            use_item(Items.Water, 2)
        else:
            use_item(Items.Water, 1)


def reject():
    return 0


def reuse_grass():
    return 1


def cross_grass():
    return 2


def sweep():
    global wish_26
    global wish_25
    global wish_8
    global wish_30
    global wish_14
    global wish_21
    global wish_6
    global wish_7
    global wish_24
    global wish_3
    global wish_19
    global wish_13
    global wish_28
    global wish_27
    if visit_17():
        return True
    move(West)
    if visit_16():
        return True
    move(North)
    if visit_10():
        return True
    if dirty_26:
        move(North)
        visit_26()
        if dirty_25:
            move(West)
            visit_25()
            move(South)
            if visit_9():
                return True
        else:
            wish_25 = None
            move(West)
            move(South)
            if visit_9():
                return True
    else:
        wish_26 = None
        if dirty_25:
            move(West)
            move(North)
            visit_25()
            move(South)
            if visit_9():
                return True
        else:
            wish_25 = None
            move(West)
            if visit_9():
                return True
    if dirty_8:
        move(West)
        visit_8()
        move(East)
        move(South)
        if visit_31():
            return True
    else:
        wish_8 = None
        move(South)
        if visit_31():
            return True
    if dirty_30:
        move(West)
        visit_30()
        if dirty_14:
            move(South)
            visit_14()
            if dirty_21:
                move(East)
                move(South)
                visit_21()
                move(North)
                if visit_15():
                    return True
            else:
                wish_21 = None
                move(East)
                if visit_15():
                    return True
        else:
            wish_14 = None
            if dirty_21:
                move(East)
                move(South)
                move(South)
                visit_21()
                move(North)
                if visit_15():
                    return True
            else:
                wish_21 = None
                move(East)
                move(South)
                if visit_15():
                    return True
    else:
        wish_30 = None
        if dirty_14:
            move(West)
            move(South)
            visit_14()
            if dirty_21:
                move(East)
                move(South)
                visit_21()
                move(North)
                if visit_15():
                    return True
            else:
                wish_21 = None
                move(East)
                if visit_15():
                    return True
        else:
            wish_14 = None
            if dirty_21:
                move(South)
                move(South)
                visit_21()
                move(North)
                if visit_15():
                    return True
            else:
                wish_21 = None
                move(South)
                if visit_15():
                    return True
    move(East)
    if visit_0():
        return True
    move(South)
    if visit_22():
        return True
    if dirty_6:
        move(South)
        visit_6()
        if dirty_7:
            move(East)
            visit_7()
            move(North)
            if visit_23():
                return True
        else:
            wish_7 = None
            move(East)
            move(North)
            if visit_23():
                return True
    else:
        wish_6 = None
        if dirty_7:
            move(East)
            move(South)
            visit_7()
            move(North)
            if visit_23():
                return True
        else:
            wish_7 = None
            move(East)
            if visit_23():
                return True
    move(North)
    if visit_1():
        return True
    if dirty_24:
        move(East)
        move(South)
        visit_24()
        move(North)
        if visit_2():
            return True
    else:
        wish_24 = None
        move(East)
        if visit_2():
            return True
    if dirty_3:
        move(East)
        visit_3()
        if dirty_19:
            move(North)
            visit_19()
            move(West)
            if visit_18():
                return True
        else:
            wish_19 = None
            move(West)
            move(North)
            if visit_18():
                return True
    else:
        wish_3 = None
        if dirty_19:
            move(East)
            move(North)
            visit_19()
            move(West)
            if visit_18():
                return True
        else:
            wish_19 = None
            move(North)
            if visit_18():
                return True
    if dirty_13:
        move(East)
        move(North)
        visit_13()
        if dirty_28:
            move(West)
            move(North)
            visit_28()
            move(South)
            if visit_12():
                return True
        else:
            wish_28 = None
            move(West)
            if visit_12():
                return True
    else:
        wish_13 = None
        if dirty_28:
            move(North)
            move(North)
            visit_28()
            move(South)
            if visit_12():
                return True
        else:
            wish_28 = None
            move(North)
            if visit_12():
                return True
    move(West)
    if visit_11():
        return True
    if dirty_27:
        move(North)
        visit_27()
        move(South)
        move(South)
    else:
        wish_27 = None
        move(South)
    return False


def build_decode(x, y):
    x_4 = (x + (-4)) % 32
    x_5 = (x + (-3)) % 32
    x_6 = (x + (-2)) % 32
    x_7 = (x + (-1)) % 32
    x_8 = (x + (0)) % 32
    x_9 = (x + (1)) % 32
    x_10 = (x + (2)) % 32
    x_11 = (x + (3)) % 32
    x_12 = (x + (4)) % 32
    x_13 = (x + (5)) % 32
    y_4 = (y + (-4)) % 32
    y_5 = (y + (-3)) % 32
    y_6 = (y + (-2)) % 32
    y_7 = (y + (-1)) % 32
    y_8 = (y + (0)) % 32
    y_9 = (y + (1)) % 32
    y_10 = (y + (2)) % 32
    y_11 = (y + (3)) % 32
    y_12 = (y + (4)) % 32
    y_13 = (y + (5)) % 32
    p_0 = (x_4, y_8)
    p_1 = (x_4, y_9)
    p_2 = (x_4, y_10)
    p_3 = (x_5, y_7)
    p_4 = (x_5, y_8)
    p_5 = (x_5, y_9)
    p_6 = (x_5, y_10)
    p_7 = (x_5, y_11)
    p_8 = (x_6, y_6)
    p_9 = (x_6, y_7)
    p_10 = (x_6, y_8)
    p_11 = (x_6, y_9)
    p_12 = (x_6, y_10)
    p_13 = (x_6, y_11)
    p_14 = (x_6, y_12)
    p_15 = (x_7, y_5)
    p_16 = (x_7, y_6)
    p_17 = (x_7, y_7)
    p_18 = (x_7, y_8)
    p_19 = (x_7, y_9)
    p_20 = (x_7, y_10)
    p_21 = (x_7, y_11)
    p_22 = (x_7, y_12)
    p_23 = (x_7, y_13)
    p_24 = (x_8, y_4)
    p_25 = (x_8, y_5)
    p_26 = (x_8, y_6)
    p_27 = (x_8, y_7)
    p_28 = (x_8, y_8)
    p_29 = (x_8, y_9)
    p_30 = (x_8, y_10)
    p_31 = (x_8, y_11)
    p_32 = (x_8, y_12)
    p_33 = (x_8, y_13)
    p_34 = (x_9, y_4)
    p_35 = (x_9, y_5)
    p_36 = (x_9, y_6)
    p_37 = (x_9, y_7)
    p_38 = (x_9, y_8)
    p_39 = (x_9, y_9)
    p_40 = (x_9, y_10)
    p_41 = (x_9, y_11)
    p_42 = (x_9, y_12)
    p_43 = (x_9, y_13)
    p_44 = (x_10, y_5)
    p_45 = (x_10, y_6)
    p_46 = (x_10, y_7)
    p_47 = (x_10, y_8)
    p_48 = (x_10, y_9)
    p_49 = (x_10, y_10)
    p_50 = (x_10, y_11)
    p_51 = (x_10, y_12)
    p_52 = (x_10, y_13)
    p_53 = (x_11, y_6)
    p_54 = (x_11, y_7)
    p_55 = (x_11, y_8)
    p_56 = (x_11, y_9)
    p_57 = (x_11, y_10)
    p_58 = (x_11, y_11)
    p_59 = (x_11, y_12)
    p_60 = (x_12, y_7)
    p_61 = (x_12, y_8)
    p_62 = (x_12, y_9)
    p_63 = (x_12, y_10)
    p_64 = (x_12, y_11)
    p_65 = (x_13, y_8)
    p_66 = (x_13, y_9)
    p_67 = (x_13, y_10)
    return {
        (Entities.Grass, p_0): reject,
        (Entities.Bush, p_0): reject,
        (Entities.Tree, p_0): reject,
        (Entities.Grass, p_1): reject,
        (Entities.Bush, p_1): reject,
        (Entities.Tree, p_1): reject,
        (Entities.Grass, p_2): reject,
        (Entities.Bush, p_2): reject,
        (Entities.Tree, p_2): reject,
        (Entities.Grass, p_3): reject,
        (Entities.Bush, p_3): reject,
        (Entities.Tree, p_3): reject,
        (Entities.Grass, p_4): reject,
        (Entities.Bush, p_4): reject,
        (Entities.Tree, p_4): reject,
        (Entities.Grass, p_5): reuse_grass,
        (Entities.Bush, p_5): reject,
        (Entities.Tree, p_5): reject,
        (Entities.Grass, p_6): reject,
        (Entities.Bush, p_6): reject,
        (Entities.Tree, p_6): reject,
        (Entities.Grass, p_7): reject,
        (Entities.Bush, p_7): reject,
        (Entities.Tree, p_7): reject,
        (Entities.Grass, p_8): cross_grass,
        (Entities.Bush, p_8): reject,
        (Entities.Tree, p_8): reject,
        (Entities.Grass, p_9): reuse_grass,
        (Entities.Bush, p_9): reject,
        (Entities.Tree, p_9): reject,
        (Entities.Grass, p_10): claim_14_grass,
        (Entities.Bush, p_10): claim_14_bush,
        (Entities.Tree, p_10): claim_14_tree,
        (Entities.Grass, p_11): claim_30_grass,
        (Entities.Bush, p_11): claim_30_bush,
        (Entities.Tree, p_11): claim_30_tree,
        (Entities.Grass, p_12): claim_8_grass,
        (Entities.Bush, p_12): claim_8_bush,
        (Entities.Tree, p_12): claim_8_tree,
        (Entities.Grass, p_13): reject,
        (Entities.Bush, p_13): reject,
        (Entities.Tree, p_13): reject,
        (Entities.Grass, p_14): reject,
        (Entities.Bush, p_14): reject,
        (Entities.Tree, p_14): reject,
        (Entities.Grass, p_15): reject,
        (Entities.Bush, p_15): reject,
        (Entities.Tree, p_15): reject,
        (Entities.Grass, p_16): reuse_grass,
        (Entities.Bush, p_16): reject,
        (Entities.Tree, p_16): reject,
        (Entities.Grass, p_17): claim_21_grass,
        (Entities.Bush, p_17): claim_21_bush,
        (Entities.Tree, p_17): claim_21_tree,
        (Entities.Grass, p_18): claim_15_grass,
        (Entities.Bush, p_18): claim_15_bush,
        (Entities.Tree, p_18): claim_15_tree,
        (Entities.Grass, p_19): claim_31_grass,
        (Entities.Bush, p_19): claim_31_bush,
        (Entities.Tree, p_19): claim_31_tree,
        (Entities.Grass, p_20): claim_9_grass,
        (Entities.Bush, p_20): claim_9_bush,
        (Entities.Tree, p_20): claim_9_tree,
        (Entities.Grass, p_21): claim_25_grass,
        (Entities.Bush, p_21): claim_25_bush,
        (Entities.Tree, p_21): claim_25_tree,
        (Entities.Grass, p_22): reject,
        (Entities.Bush, p_22): reject,
        (Entities.Tree, p_22): reject,
        (Entities.Grass, p_23): reject,
        (Entities.Bush, p_23): reject,
        (Entities.Tree, p_23): reject,
        (Entities.Grass, p_24): reject,
        (Entities.Bush, p_24): reject,
        (Entities.Tree, p_24): reject,
        (Entities.Grass, p_25): reject,
        (Entities.Bush, p_25): reject,
        (Entities.Tree, p_25): reject,
        (Entities.Grass, p_26): claim_6_grass,
        (Entities.Bush, p_26): claim_6_bush,
        (Entities.Tree, p_26): claim_6_tree,
        (Entities.Grass, p_27): claim_22_grass,
        (Entities.Bush, p_27): claim_22_bush,
        (Entities.Tree, p_27): claim_22_tree,
        (Entities.Grass, p_28): claim_0_grass,
        (Entities.Bush, p_28): claim_0_bush,
        (Entities.Tree, p_28): claim_0_tree,
        (Entities.Grass, p_29): claim_16_grass,
        (Entities.Bush, p_29): claim_16_bush,
        (Entities.Tree, p_29): claim_16_tree,
        (Entities.Grass, p_30): claim_10_grass,
        (Entities.Bush, p_30): claim_10_bush,
        (Entities.Tree, p_30): claim_10_tree,
        (Entities.Grass, p_31): claim_26_grass,
        (Entities.Bush, p_31): claim_26_bush,
        (Entities.Tree, p_31): claim_26_tree,
        (Entities.Grass, p_32): reuse_grass,
        (Entities.Bush, p_32): reject,
        (Entities.Tree, p_32): reject,
        (Entities.Grass, p_33): cross_grass,
        (Entities.Bush, p_33): reject,
        (Entities.Tree, p_33): reject,
        (Entities.Grass, p_34): reject,
        (Entities.Bush, p_34): reject,
        (Entities.Tree, p_34): reject,
        (Entities.Grass, p_35): cross_grass,
        (Entities.Bush, p_35): reject,
        (Entities.Tree, p_35): reject,
        (Entities.Grass, p_36): claim_7_grass,
        (Entities.Bush, p_36): claim_7_bush,
        (Entities.Tree, p_36): claim_7_tree,
        (Entities.Grass, p_37): claim_23_grass,
        (Entities.Bush, p_37): claim_23_bush,
        (Entities.Tree, p_37): claim_23_tree,
        (Entities.Grass, p_38): claim_1_grass,
        (Entities.Bush, p_38): claim_1_bush,
        (Entities.Tree, p_38): claim_1_tree,
        (Entities.Grass, p_39): claim_17_grass,
        (Entities.Bush, p_39): claim_17_bush,
        (Entities.Tree, p_39): claim_17_tree,
        (Entities.Grass, p_40): claim_11_grass,
        (Entities.Bush, p_40): claim_11_bush,
        (Entities.Tree, p_40): claim_11_tree,
        (Entities.Grass, p_41): claim_27_grass,
        (Entities.Bush, p_41): claim_27_bush,
        (Entities.Tree, p_41): claim_27_tree,
        (Entities.Grass, p_42): cross_grass,
        (Entities.Bush, p_42): reject,
        (Entities.Tree, p_42): reject,
        (Entities.Grass, p_43): reject,
        (Entities.Bush, p_43): reject,
        (Entities.Tree, p_43): reject,
        (Entities.Grass, p_44): reject,
        (Entities.Bush, p_44): reject,
        (Entities.Tree, p_44): reject,
        (Entities.Grass, p_45): reject,
        (Entities.Bush, p_45): reject,
        (Entities.Tree, p_45): reject,
        (Entities.Grass, p_46): claim_24_grass,
        (Entities.Bush, p_46): claim_24_bush,
        (Entities.Tree, p_46): claim_24_tree,
        (Entities.Grass, p_47): claim_2_grass,
        (Entities.Bush, p_47): claim_2_bush,
        (Entities.Tree, p_47): claim_2_tree,
        (Entities.Grass, p_48): claim_18_grass,
        (Entities.Bush, p_48): claim_18_bush,
        (Entities.Tree, p_48): claim_18_tree,
        (Entities.Grass, p_49): claim_12_grass,
        (Entities.Bush, p_49): claim_12_bush,
        (Entities.Tree, p_49): claim_12_tree,
        (Entities.Grass, p_50): claim_28_grass,
        (Entities.Bush, p_50): claim_28_bush,
        (Entities.Tree, p_50): claim_28_tree,
        (Entities.Grass, p_51): reject,
        (Entities.Bush, p_51): reject,
        (Entities.Tree, p_51): reject,
        (Entities.Grass, p_52): reject,
        (Entities.Bush, p_52): reject,
        (Entities.Tree, p_52): reject,
        (Entities.Grass, p_53): reject,
        (Entities.Bush, p_53): reject,
        (Entities.Tree, p_53): reject,
        (Entities.Grass, p_54): reject,
        (Entities.Bush, p_54): reject,
        (Entities.Tree, p_54): reject,
        (Entities.Grass, p_55): claim_3_grass,
        (Entities.Bush, p_55): claim_3_bush,
        (Entities.Tree, p_55): claim_3_tree,
        (Entities.Grass, p_56): claim_19_grass,
        (Entities.Bush, p_56): claim_19_bush,
        (Entities.Tree, p_56): claim_19_tree,
        (Entities.Grass, p_57): claim_13_grass,
        (Entities.Bush, p_57): claim_13_bush,
        (Entities.Tree, p_57): claim_13_tree,
        (Entities.Grass, p_58): cross_grass,
        (Entities.Bush, p_58): reject,
        (Entities.Tree, p_58): reject,
        (Entities.Grass, p_59): reject,
        (Entities.Bush, p_59): reject,
        (Entities.Tree, p_59): reject,
        (Entities.Grass, p_60): reject,
        (Entities.Bush, p_60): reject,
        (Entities.Tree, p_60): reject,
        (Entities.Grass, p_61): cross_grass,
        (Entities.Bush, p_61): reject,
        (Entities.Tree, p_61): reject,
        (Entities.Grass, p_62): cross_grass,
        (Entities.Bush, p_62): reject,
        (Entities.Tree, p_62): reject,
        (Entities.Grass, p_63): reject,
        (Entities.Bush, p_63): reject,
        (Entities.Tree, p_63): reject,
        (Entities.Grass, p_64): reject,
        (Entities.Bush, p_64): reject,
        (Entities.Tree, p_64): reject,
        (Entities.Grass, p_65): cross_grass,
        (Entities.Bush, p_65): reject,
        (Entities.Tree, p_65): reject,
        (Entities.Grass, p_66): reject,
        (Entities.Bush, p_66): reject,
        (Entities.Tree, p_66): reject,
        (Entities.Grass, p_67): reject,
        (Entities.Bush, p_67): reject,
        (Entities.Tree, p_67): reject,
    }


def visit_17():
    global wish_17
    global entity_17
    global growing_17
    global soil_17
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_17
    if growing_17:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_17 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_17:
        till()
        soil_17 = True
        e = None
    c = wish_17
    if c:
        wish_17 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_17 = c
        growing_17 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_17 = accepted
    entity_17 = None
    return False


def visit_16():
    global wish_16
    global entity_16
    global growing_16
    global soil_16
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_16
    if growing_16:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_16 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_16:
        till()
        soil_16 = True
        e = None
    c = wish_16
    if c:
        wish_16 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_16 = c
        growing_16 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_16 = accepted
    entity_16 = None
    return False


def visit_10():
    global wish_10
    global entity_10
    global growing_10
    global soil_10
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_10
    if growing_10:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_10 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_10:
        till()
        soil_10 = True
        e = None
    c = wish_10
    if c:
        wish_10 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_10 = c
        growing_10 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_10 = accepted
    entity_10 = None
    return False


def visit_26():
    global wish_26
    global entity_26
    global dirty_26
    c = wish_26
    wish_26 = None
    dirty_26 = False
    if entity_26 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_26 = c


def visit_25():
    global wish_25
    global entity_25
    global dirty_25
    c = wish_25
    wish_25 = None
    dirty_25 = False
    if entity_25 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_25 = c


def visit_9():
    global wish_9
    global entity_9
    global growing_9
    global soil_9
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_9
    if growing_9:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_9 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_9:
        till()
        soil_9 = True
        e = None
    c = wish_9
    if c:
        wish_9 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_9 = c
        growing_9 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_9 = accepted
    entity_9 = None
    return False


def visit_8():
    global wish_8
    global entity_8
    global dirty_8
    c = wish_8
    wish_8 = None
    dirty_8 = False
    if entity_8 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_8 = c


def visit_31():
    global wish_31
    global entity_31
    global growing_31
    global soil_31
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_31
    if growing_31:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_31 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_31:
        till()
        soil_31 = True
        e = None
    c = wish_31
    if c:
        wish_31 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_31 = c
        growing_31 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_31 = accepted
    entity_31 = None
    return False


def visit_30():
    global wish_30
    global entity_30
    global dirty_30
    c = wish_30
    wish_30 = None
    dirty_30 = False
    if entity_30 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_30 = c


def visit_14():
    global wish_14
    global entity_14
    global dirty_14
    c = wish_14
    wish_14 = None
    dirty_14 = False
    if entity_14 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_14 = c


def visit_21():
    global wish_21
    global entity_21
    global dirty_21
    c = wish_21
    wish_21 = None
    dirty_21 = False
    if entity_21 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_21 = c


def visit_15():
    global wish_15
    global entity_15
    global growing_15
    global soil_15
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_15
    if growing_15:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_15 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_15:
        till()
        soil_15 = True
        e = None
    c = wish_15
    if c:
        wish_15 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_15 = c
        growing_15 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_15 = accepted
    entity_15 = None
    return False


def visit_0():
    global wish_0
    global entity_0
    global growing_0
    global soil_0
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_0
    if growing_0:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_0 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_0:
        till()
        soil_0 = True
        e = None
    c = wish_0
    if c:
        wish_0 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_0 = c
        growing_0 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_0 = accepted
    entity_0 = None
    return False


def visit_22():
    global wish_22
    global entity_22
    global growing_22
    global soil_22
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_22
    if growing_22:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_22 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_22:
        till()
        soil_22 = True
        e = None
    c = wish_22
    if c:
        wish_22 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_22 = c
        growing_22 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_22 = accepted
    entity_22 = None
    return False


def visit_6():
    global wish_6
    global entity_6
    global dirty_6
    c = wish_6
    wish_6 = None
    dirty_6 = False
    if entity_6 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_6 = c


def visit_7():
    global wish_7
    global entity_7
    global dirty_7
    c = wish_7
    wish_7 = None
    dirty_7 = False
    if entity_7 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_7 = c


def visit_23():
    global wish_23
    global entity_23
    global growing_23
    global soil_23
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_23
    if growing_23:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_23 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_23:
        till()
        soil_23 = True
        e = None
    c = wish_23
    if c:
        wish_23 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_23 = c
        growing_23 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_23 = accepted
    entity_23 = None
    return False


def visit_1():
    global wish_1
    global entity_1
    global growing_1
    global soil_1
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_1
    if growing_1:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_1 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_1:
        till()
        soil_1 = True
        e = None
    c = wish_1
    if c:
        wish_1 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_1 = c
        growing_1 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_1 = accepted
    entity_1 = None
    return False


def visit_24():
    global wish_24
    global entity_24
    global dirty_24
    c = wish_24
    wish_24 = None
    dirty_24 = False
    if entity_24 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_24 = c


def visit_2():
    global wish_2
    global entity_2
    global growing_2
    global soil_2
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_2
    if growing_2:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_2 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_2:
        till()
        soil_2 = True
        e = None
    c = wish_2
    if c:
        wish_2 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_2 = c
        growing_2 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_2 = accepted
    entity_2 = None
    return False


def visit_3():
    global wish_3
    global entity_3
    global dirty_3
    c = wish_3
    wish_3 = None
    dirty_3 = False
    if entity_3 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_3 = c


def visit_19():
    global wish_19
    global entity_19
    global dirty_19
    c = wish_19
    wish_19 = None
    dirty_19 = False
    if entity_19 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_19 = c


def visit_18():
    global wish_18
    global entity_18
    global growing_18
    global soil_18
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_18
    if growing_18:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_18 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_18:
        till()
        soil_18 = True
        e = None
    c = wish_18
    if c:
        wish_18 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_18 = c
        growing_18 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_18 = accepted
    entity_18 = None
    return False


def visit_13():
    global wish_13
    global entity_13
    global dirty_13
    c = wish_13
    wish_13 = None
    dirty_13 = False
    if entity_13 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_13 = c


def visit_28():
    global wish_28
    global entity_28
    global dirty_28
    c = wish_28
    wish_28 = None
    dirty_28 = False
    if entity_28 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_28 = c


def visit_12():
    global wish_12
    global entity_12
    global growing_12
    global soil_12
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_12
    if growing_12:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_12 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_12:
        till()
        soil_12 = True
        e = None
    c = wish_12
    if c:
        wish_12 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_12 = c
        growing_12 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_12 = accepted
    entity_12 = None
    return False


def visit_11():
    global wish_11
    global entity_11
    global growing_11
    global soil_11
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity_11
    if growing_11:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing_11 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil_11:
        till()
        soil_11 = True
        e = None
    c = wish_11
    if c:
        wish_11 = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity_11 = c
        growing_11 = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing_11 = accepted
    entity_11 = None
    return False


def visit_27():
    global wish_27
    global entity_27
    global dirty_27
    c = wish_27
    wish_27 = None
    dirty_27 = False
    if entity_27 != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity_27 = c


GRASS = Entities.Grass
BUSH = Entities.Bush
TREE = Entities.Tree


def claim_17_grass():
    global wish_17
    if wish_17:
        return wish_17 == GRASS
    wish_17 = GRASS
    return 1


def claim_17_bush():
    global wish_17
    if wish_17:
        return wish_17 == BUSH
    wish_17 = BUSH
    return 1


def claim_17_tree():
    global wish_17
    if wish_17:
        return wish_17 == TREE
    wish_17 = TREE
    return 1


def claim_16_grass():
    global wish_16
    if wish_16:
        return wish_16 == GRASS
    wish_16 = GRASS
    return 1


def claim_16_bush():
    global wish_16
    if wish_16:
        return wish_16 == BUSH
    wish_16 = BUSH
    return 1


def claim_16_tree():
    global wish_16
    if wish_16:
        return wish_16 == TREE
    wish_16 = TREE
    return 1


def claim_10_grass():
    global wish_10
    if wish_10:
        return wish_10 == GRASS
    wish_10 = GRASS
    return 1


def claim_10_bush():
    global wish_10
    if wish_10:
        return wish_10 == BUSH
    wish_10 = BUSH
    return 1


def claim_10_tree():
    global wish_10
    if wish_10:
        return wish_10 == TREE
    wish_10 = TREE
    return 1


def claim_26_grass():
    global wish_26
    global dirty_26
    if wish_26:
        return wish_26 == GRASS
    wish_26 = GRASS
    dirty_26 = entity_26 != GRASS
    return 1


def claim_26_bush():
    global wish_26
    global dirty_26
    if wish_26:
        return wish_26 == BUSH
    wish_26 = BUSH
    dirty_26 = entity_26 != BUSH
    return 1


def claim_26_tree():
    global wish_26
    global dirty_26
    if wish_26:
        return wish_26 == TREE
    wish_26 = TREE
    dirty_26 = entity_26 != TREE
    return 1


def claim_25_grass():
    global wish_25
    global dirty_25
    if wish_25:
        return wish_25 == GRASS
    wish_25 = GRASS
    dirty_25 = entity_25 != GRASS
    return 1


def claim_25_bush():
    global wish_25
    global dirty_25
    if wish_25:
        return wish_25 == BUSH
    wish_25 = BUSH
    dirty_25 = entity_25 != BUSH
    return 1


def claim_25_tree():
    global wish_25
    global dirty_25
    if wish_25:
        return wish_25 == TREE
    wish_25 = TREE
    dirty_25 = entity_25 != TREE
    return 1


def claim_9_grass():
    global wish_9
    if wish_9:
        return wish_9 == GRASS
    wish_9 = GRASS
    return 1


def claim_9_bush():
    global wish_9
    if wish_9:
        return wish_9 == BUSH
    wish_9 = BUSH
    return 1


def claim_9_tree():
    global wish_9
    if wish_9:
        return wish_9 == TREE
    wish_9 = TREE
    return 1


def claim_8_grass():
    global wish_8
    global dirty_8
    if wish_8:
        return wish_8 == GRASS
    wish_8 = GRASS
    dirty_8 = entity_8 != GRASS
    return 1


def claim_8_bush():
    global wish_8
    global dirty_8
    if wish_8:
        return wish_8 == BUSH
    wish_8 = BUSH
    dirty_8 = entity_8 != BUSH
    return 1


def claim_8_tree():
    global wish_8
    global dirty_8
    if wish_8:
        return wish_8 == TREE
    wish_8 = TREE
    dirty_8 = entity_8 != TREE
    return 1


def claim_31_grass():
    global wish_31
    if wish_31:
        return wish_31 == GRASS
    wish_31 = GRASS
    return 1


def claim_31_bush():
    global wish_31
    if wish_31:
        return wish_31 == BUSH
    wish_31 = BUSH
    return 1


def claim_31_tree():
    global wish_31
    if wish_31:
        return wish_31 == TREE
    wish_31 = TREE
    return 1


def claim_30_grass():
    global wish_30
    global dirty_30
    if wish_30:
        return wish_30 == GRASS
    wish_30 = GRASS
    dirty_30 = entity_30 != GRASS
    return 1


def claim_30_bush():
    global wish_30
    global dirty_30
    if wish_30:
        return wish_30 == BUSH
    wish_30 = BUSH
    dirty_30 = entity_30 != BUSH
    return 1


def claim_30_tree():
    global wish_30
    global dirty_30
    if wish_30:
        return wish_30 == TREE
    wish_30 = TREE
    dirty_30 = entity_30 != TREE
    return 1


def claim_14_grass():
    global wish_14
    global dirty_14
    if wish_14:
        return wish_14 == GRASS
    wish_14 = GRASS
    dirty_14 = entity_14 != GRASS
    return 1


def claim_14_bush():
    global wish_14
    global dirty_14
    if wish_14:
        return wish_14 == BUSH
    wish_14 = BUSH
    dirty_14 = entity_14 != BUSH
    return 1


def claim_14_tree():
    global wish_14
    global dirty_14
    if wish_14:
        return wish_14 == TREE
    wish_14 = TREE
    dirty_14 = entity_14 != TREE
    return 1


def claim_21_grass():
    global wish_21
    global dirty_21
    if wish_21:
        return wish_21 == GRASS
    wish_21 = GRASS
    dirty_21 = entity_21 != GRASS
    return 1


def claim_21_bush():
    global wish_21
    global dirty_21
    if wish_21:
        return wish_21 == BUSH
    wish_21 = BUSH
    dirty_21 = entity_21 != BUSH
    return 1


def claim_21_tree():
    global wish_21
    global dirty_21
    if wish_21:
        return wish_21 == TREE
    wish_21 = TREE
    dirty_21 = entity_21 != TREE
    return 1


def claim_15_grass():
    global wish_15
    if wish_15:
        return wish_15 == GRASS
    wish_15 = GRASS
    return 1


def claim_15_bush():
    global wish_15
    if wish_15:
        return wish_15 == BUSH
    wish_15 = BUSH
    return 1


def claim_15_tree():
    global wish_15
    if wish_15:
        return wish_15 == TREE
    wish_15 = TREE
    return 1


def claim_0_grass():
    global wish_0
    if wish_0:
        return wish_0 == GRASS
    wish_0 = GRASS
    return 1


def claim_0_bush():
    global wish_0
    if wish_0:
        return wish_0 == BUSH
    wish_0 = BUSH
    return 1


def claim_0_tree():
    global wish_0
    if wish_0:
        return wish_0 == TREE
    wish_0 = TREE
    return 1


def claim_22_grass():
    global wish_22
    if wish_22:
        return wish_22 == GRASS
    wish_22 = GRASS
    return 1


def claim_22_bush():
    global wish_22
    if wish_22:
        return wish_22 == BUSH
    wish_22 = BUSH
    return 1


def claim_22_tree():
    global wish_22
    if wish_22:
        return wish_22 == TREE
    wish_22 = TREE
    return 1


def claim_6_grass():
    global wish_6
    global dirty_6
    if wish_6:
        return wish_6 == GRASS
    wish_6 = GRASS
    dirty_6 = entity_6 != GRASS
    return 1


def claim_6_bush():
    global wish_6
    global dirty_6
    if wish_6:
        return wish_6 == BUSH
    wish_6 = BUSH
    dirty_6 = entity_6 != BUSH
    return 1


def claim_6_tree():
    global wish_6
    global dirty_6
    if wish_6:
        return wish_6 == TREE
    wish_6 = TREE
    dirty_6 = entity_6 != TREE
    return 1


def claim_7_grass():
    global wish_7
    global dirty_7
    if wish_7:
        return wish_7 == GRASS
    wish_7 = GRASS
    dirty_7 = entity_7 != GRASS
    return 1


def claim_7_bush():
    global wish_7
    global dirty_7
    if wish_7:
        return wish_7 == BUSH
    wish_7 = BUSH
    dirty_7 = entity_7 != BUSH
    return 1


def claim_7_tree():
    global wish_7
    global dirty_7
    if wish_7:
        return wish_7 == TREE
    wish_7 = TREE
    dirty_7 = entity_7 != TREE
    return 1


def claim_23_grass():
    global wish_23
    if wish_23:
        return wish_23 == GRASS
    wish_23 = GRASS
    return 1


def claim_23_bush():
    global wish_23
    if wish_23:
        return wish_23 == BUSH
    wish_23 = BUSH
    return 1


def claim_23_tree():
    global wish_23
    if wish_23:
        return wish_23 == TREE
    wish_23 = TREE
    return 1


def claim_1_grass():
    global wish_1
    if wish_1:
        return wish_1 == GRASS
    wish_1 = GRASS
    return 1


def claim_1_bush():
    global wish_1
    if wish_1:
        return wish_1 == BUSH
    wish_1 = BUSH
    return 1


def claim_1_tree():
    global wish_1
    if wish_1:
        return wish_1 == TREE
    wish_1 = TREE
    return 1


def claim_24_grass():
    global wish_24
    global dirty_24
    if wish_24:
        return wish_24 == GRASS
    wish_24 = GRASS
    dirty_24 = entity_24 != GRASS
    return 1


def claim_24_bush():
    global wish_24
    global dirty_24
    if wish_24:
        return wish_24 == BUSH
    wish_24 = BUSH
    dirty_24 = entity_24 != BUSH
    return 1


def claim_24_tree():
    global wish_24
    global dirty_24
    if wish_24:
        return wish_24 == TREE
    wish_24 = TREE
    dirty_24 = entity_24 != TREE
    return 1


def claim_2_grass():
    global wish_2
    if wish_2:
        return wish_2 == GRASS
    wish_2 = GRASS
    return 1


def claim_2_bush():
    global wish_2
    if wish_2:
        return wish_2 == BUSH
    wish_2 = BUSH
    return 1


def claim_2_tree():
    global wish_2
    if wish_2:
        return wish_2 == TREE
    wish_2 = TREE
    return 1


def claim_3_grass():
    global wish_3
    global dirty_3
    if wish_3:
        return wish_3 == GRASS
    wish_3 = GRASS
    dirty_3 = entity_3 != GRASS
    return 1


def claim_3_bush():
    global wish_3
    global dirty_3
    if wish_3:
        return wish_3 == BUSH
    wish_3 = BUSH
    dirty_3 = entity_3 != BUSH
    return 1


def claim_3_tree():
    global wish_3
    global dirty_3
    if wish_3:
        return wish_3 == TREE
    wish_3 = TREE
    dirty_3 = entity_3 != TREE
    return 1


def claim_19_grass():
    global wish_19
    global dirty_19
    if wish_19:
        return wish_19 == GRASS
    wish_19 = GRASS
    dirty_19 = entity_19 != GRASS
    return 1


def claim_19_bush():
    global wish_19
    global dirty_19
    if wish_19:
        return wish_19 == BUSH
    wish_19 = BUSH
    dirty_19 = entity_19 != BUSH
    return 1


def claim_19_tree():
    global wish_19
    global dirty_19
    if wish_19:
        return wish_19 == TREE
    wish_19 = TREE
    dirty_19 = entity_19 != TREE
    return 1


def claim_18_grass():
    global wish_18
    if wish_18:
        return wish_18 == GRASS
    wish_18 = GRASS
    return 1


def claim_18_bush():
    global wish_18
    if wish_18:
        return wish_18 == BUSH
    wish_18 = BUSH
    return 1


def claim_18_tree():
    global wish_18
    if wish_18:
        return wish_18 == TREE
    wish_18 = TREE
    return 1


def claim_13_grass():
    global wish_13
    global dirty_13
    if wish_13:
        return wish_13 == GRASS
    wish_13 = GRASS
    dirty_13 = entity_13 != GRASS
    return 1


def claim_13_bush():
    global wish_13
    global dirty_13
    if wish_13:
        return wish_13 == BUSH
    wish_13 = BUSH
    dirty_13 = entity_13 != BUSH
    return 1


def claim_13_tree():
    global wish_13
    global dirty_13
    if wish_13:
        return wish_13 == TREE
    wish_13 = TREE
    dirty_13 = entity_13 != TREE
    return 1


def claim_28_grass():
    global wish_28
    global dirty_28
    if wish_28:
        return wish_28 == GRASS
    wish_28 = GRASS
    dirty_28 = entity_28 != GRASS
    return 1


def claim_28_bush():
    global wish_28
    global dirty_28
    if wish_28:
        return wish_28 == BUSH
    wish_28 = BUSH
    dirty_28 = entity_28 != BUSH
    return 1


def claim_28_tree():
    global wish_28
    global dirty_28
    if wish_28:
        return wish_28 == TREE
    wish_28 = TREE
    dirty_28 = entity_28 != TREE
    return 1


def claim_12_grass():
    global wish_12
    if wish_12:
        return wish_12 == GRASS
    wish_12 = GRASS
    return 1


def claim_12_bush():
    global wish_12
    if wish_12:
        return wish_12 == BUSH
    wish_12 = BUSH
    return 1


def claim_12_tree():
    global wish_12
    if wish_12:
        return wish_12 == TREE
    wish_12 = TREE
    return 1


def claim_11_grass():
    global wish_11
    if wish_11:
        return wish_11 == GRASS
    wish_11 = GRASS
    return 1


def claim_11_bush():
    global wish_11
    if wish_11:
        return wish_11 == BUSH
    wish_11 = BUSH
    return 1


def claim_11_tree():
    global wish_11
    if wish_11:
        return wish_11 == TREE
    wish_11 = TREE
    return 1


def claim_27_grass():
    global wish_27
    global dirty_27
    if wish_27:
        return wish_27 == GRASS
    wish_27 = GRASS
    dirty_27 = entity_27 != GRASS
    return 1


def claim_27_bush():
    global wish_27
    global dirty_27
    if wish_27:
        return wish_27 == BUSH
    wish_27 = BUSH
    dirty_27 = entity_27 != BUSH
    return 1


def claim_27_tree():
    global wish_27
    global dirty_27
    if wish_27:
        return wish_27 == TREE
    wish_27 = TREE
    dirty_27 = entity_27 != TREE
    return 1


def warmup(decode_goal):
    wanted = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
    refs = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    growing_until = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    plants = [GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS]
    soil = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    companion = [-3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3]
    cursor = 0
    live = 0
    while True:
        now = get_time()
        sowing = now < 48
        if not sowing and not live:
            break
        for at, travel in WARM_NEAR[cursor]:
            kind = plants[at]
            wish = wanted[at]
            if kind == CARROT:
                if growing_until[at] > now + travel:
                    continue
                support = companion[at]
                if support >= 0 and plants[support] != wanted[support]:
                    continue
                for step in WARM_PATHS[cursor][at]:
                    move(step)
                cursor = at
                if can_harvest():
                    if support == -2:
                        harvest()  # 越区生产
                    else:
                        harvest()  # 本区生产
                    live -= 1
                    plants[at] = None
                    companion[at] = -3
                    if support >= 0:
                        refs[support] -= 1
                        if not refs[support]:
                            wanted[support] = None
                else:
                    hydrate(get_water())
                    growing_until[at] = get_time() + 0.12
                break
            if wish:
                if kind == wish:
                    continue
                for step in WARM_PATHS[cursor][at]:
                    move(step)
                cursor = at
                if WARM_CORE[at] and not soil[at]:
                    till()
                    soil[at] = True
                elif kind and kind != GRASS:
                    harvest()  # 清支撑
                if wish != GRASS or soil[at]:
                    plant(wish)  # 种支撑
                plants[at] = wish
                break
            if not sowing or not WARM_CORE[at]:
                continue
            for step in WARM_PATHS[cursor][at]:
                move(step)
            cursor = at
            if not soil[at]:
                till()
                soil[at] = True
            elif kind and kind != GRASS:
                harvest()  # 清支撑
            hydrate(get_water())
            plant(Entities.Carrot)  # 首种生产
            support, kind = decode_goal[get_companion()]
            while not take_request(at, support, kind, wanted, refs, plants, companion):
                harvest()  # 重抽
                plant(Entities.Carrot)  # 重抽
                support, kind = decode_goal[get_companion()]
            plants[at] = CARROT
            companion[at] = support
            live += 1
            growing_until[at] = get_time() + 6.5 / (1 + 4 * get_water())
            break
    for step in WARM_PATHS[cursor][17]:
        move(step)
    resume_sweep(plants, soil)


def take_request(at, other, kind, wanted, refs, plants, companion):
    if other < 0:
        return other != -3
    request = wanted[other]
    if request and request != kind:
        return False
    if plants[other] == CARROT:
        next_site = other
        while next_site >= 0:
            if next_site == at:
                return False
            if plants[next_site] != CARROT:
                break
            next_site = companion[next_site]
    wanted[other] = kind
    refs[other] += 1
    return True


def resume_sweep(plants, soil):
    global entity_17
    global soil_17
    global entity_16
    global soil_16
    global entity_10
    global soil_10
    global entity_26
    global entity_25
    global entity_9
    global soil_9
    global entity_8
    global entity_31
    global soil_31
    global entity_30
    global entity_14
    global entity_21
    global entity_15
    global soil_15
    global entity_0
    global soil_0
    global entity_22
    global soil_22
    global entity_6
    global entity_7
    global entity_23
    global soil_23
    global entity_1
    global soil_1
    global entity_24
    global entity_2
    global soil_2
    global entity_3
    global entity_19
    global entity_18
    global soil_18
    global entity_13
    global entity_28
    global entity_12
    global soil_12
    global entity_11
    global soil_11
    global entity_27
    entity_17 = plants[17]
    soil_17 = soil[17]
    entity_16 = plants[16]
    soil_16 = soil[16]
    entity_10 = plants[10]
    soil_10 = soil[10]
    entity_26 = plants[26]
    entity_25 = plants[25]
    entity_9 = plants[9]
    soil_9 = soil[9]
    entity_8 = plants[8]
    entity_31 = plants[31]
    soil_31 = soil[31]
    entity_30 = plants[30]
    entity_14 = plants[14]
    entity_21 = plants[21]
    entity_15 = plants[15]
    soil_15 = soil[15]
    entity_0 = plants[0]
    soil_0 = soil[0]
    entity_22 = plants[22]
    soil_22 = soil[22]
    entity_6 = plants[6]
    entity_7 = plants[7]
    entity_23 = plants[23]
    soil_23 = soil[23]
    entity_1 = plants[1]
    soil_1 = soil[1]
    entity_24 = plants[24]
    entity_2 = plants[2]
    soil_2 = soil[2]
    entity_3 = plants[3]
    entity_19 = plants[19]
    entity_18 = plants[18]
    soil_18 = soil[18]
    entity_13 = plants[13]
    entity_28 = plants[28]
    entity_12 = plants[12]
    soil_12 = soil[12]
    entity_11 = plants[11]
    soil_11 = soil[11]
    entity_27 = plants[27]


def build_warm_decode(x, y):
    x_4 = (x + (-4)) % 32
    x_5 = (x + (-3)) % 32
    x_6 = (x + (-2)) % 32
    x_7 = (x + (-1)) % 32
    x_8 = (x + (0)) % 32
    x_9 = (x + (1)) % 32
    x_10 = (x + (2)) % 32
    x_11 = (x + (3)) % 32
    x_12 = (x + (4)) % 32
    x_13 = (x + (5)) % 32
    y_4 = (y + (-4)) % 32
    y_5 = (y + (-3)) % 32
    y_6 = (y + (-2)) % 32
    y_7 = (y + (-1)) % 32
    y_8 = (y + (0)) % 32
    y_9 = (y + (1)) % 32
    y_10 = (y + (2)) % 32
    y_11 = (y + (3)) % 32
    y_12 = (y + (4)) % 32
    y_13 = (y + (5)) % 32
    p_0 = (x_4, y_8)
    p_1 = (x_4, y_9)
    p_2 = (x_4, y_10)
    p_3 = (x_5, y_7)
    p_4 = (x_5, y_8)
    p_5 = (x_5, y_9)
    p_6 = (x_5, y_10)
    p_7 = (x_5, y_11)
    p_8 = (x_6, y_6)
    p_9 = (x_6, y_7)
    p_10 = (x_6, y_8)
    p_11 = (x_6, y_9)
    p_12 = (x_6, y_10)
    p_13 = (x_6, y_11)
    p_14 = (x_6, y_12)
    p_15 = (x_7, y_5)
    p_16 = (x_7, y_6)
    p_17 = (x_7, y_7)
    p_18 = (x_7, y_8)
    p_19 = (x_7, y_9)
    p_20 = (x_7, y_10)
    p_21 = (x_7, y_11)
    p_22 = (x_7, y_12)
    p_23 = (x_7, y_13)
    p_24 = (x_8, y_4)
    p_25 = (x_8, y_5)
    p_26 = (x_8, y_6)
    p_27 = (x_8, y_7)
    p_28 = (x_8, y_8)
    p_29 = (x_8, y_9)
    p_30 = (x_8, y_10)
    p_31 = (x_8, y_11)
    p_32 = (x_8, y_12)
    p_33 = (x_8, y_13)
    p_34 = (x_9, y_4)
    p_35 = (x_9, y_5)
    p_36 = (x_9, y_6)
    p_37 = (x_9, y_7)
    p_38 = (x_9, y_8)
    p_39 = (x_9, y_9)
    p_40 = (x_9, y_10)
    p_41 = (x_9, y_11)
    p_42 = (x_9, y_12)
    p_43 = (x_9, y_13)
    p_44 = (x_10, y_5)
    p_45 = (x_10, y_6)
    p_46 = (x_10, y_7)
    p_47 = (x_10, y_8)
    p_48 = (x_10, y_9)
    p_49 = (x_10, y_10)
    p_50 = (x_10, y_11)
    p_51 = (x_10, y_12)
    p_52 = (x_10, y_13)
    p_53 = (x_11, y_6)
    p_54 = (x_11, y_7)
    p_55 = (x_11, y_8)
    p_56 = (x_11, y_9)
    p_57 = (x_11, y_10)
    p_58 = (x_11, y_11)
    p_59 = (x_11, y_12)
    p_60 = (x_12, y_7)
    p_61 = (x_12, y_8)
    p_62 = (x_12, y_9)
    p_63 = (x_12, y_10)
    p_64 = (x_12, y_11)
    p_65 = (x_13, y_8)
    p_66 = (x_13, y_9)
    p_67 = (x_13, y_10)
    return {
        (Entities.Grass, p_0): (-3, GRASS),
        (Entities.Bush, p_0): (-3, BUSH),
        (Entities.Tree, p_0): (-3, TREE),
        (Entities.Grass, p_1): (-3, GRASS),
        (Entities.Bush, p_1): (-3, BUSH),
        (Entities.Tree, p_1): (-3, TREE),
        (Entities.Grass, p_2): (-3, GRASS),
        (Entities.Bush, p_2): (-3, BUSH),
        (Entities.Tree, p_2): (-3, TREE),
        (Entities.Grass, p_3): (-3, GRASS),
        (Entities.Bush, p_3): (-3, BUSH),
        (Entities.Tree, p_3): (-3, TREE),
        (Entities.Grass, p_4): (-3, GRASS),
        (Entities.Bush, p_4): (-3, BUSH),
        (Entities.Tree, p_4): (-3, TREE),
        (Entities.Grass, p_5): (-1, GRASS),
        (Entities.Bush, p_5): (-3, BUSH),
        (Entities.Tree, p_5): (-3, TREE),
        (Entities.Grass, p_6): (-3, GRASS),
        (Entities.Bush, p_6): (-3, BUSH),
        (Entities.Tree, p_6): (-3, TREE),
        (Entities.Grass, p_7): (-3, GRASS),
        (Entities.Bush, p_7): (-3, BUSH),
        (Entities.Tree, p_7): (-3, TREE),
        (Entities.Grass, p_8): (-2, GRASS),
        (Entities.Bush, p_8): (-3, BUSH),
        (Entities.Tree, p_8): (-3, TREE),
        (Entities.Grass, p_9): (-1, GRASS),
        (Entities.Bush, p_9): (-3, BUSH),
        (Entities.Tree, p_9): (-3, TREE),
        (Entities.Grass, p_10): (14, GRASS),
        (Entities.Bush, p_10): (14, BUSH),
        (Entities.Tree, p_10): (14, TREE),
        (Entities.Grass, p_11): (30, GRASS),
        (Entities.Bush, p_11): (30, BUSH),
        (Entities.Tree, p_11): (30, TREE),
        (Entities.Grass, p_12): (8, GRASS),
        (Entities.Bush, p_12): (8, BUSH),
        (Entities.Tree, p_12): (8, TREE),
        (Entities.Grass, p_13): (-3, GRASS),
        (Entities.Bush, p_13): (-3, BUSH),
        (Entities.Tree, p_13): (-3, TREE),
        (Entities.Grass, p_14): (-3, GRASS),
        (Entities.Bush, p_14): (-3, BUSH),
        (Entities.Tree, p_14): (-3, TREE),
        (Entities.Grass, p_15): (-3, GRASS),
        (Entities.Bush, p_15): (-3, BUSH),
        (Entities.Tree, p_15): (-3, TREE),
        (Entities.Grass, p_16): (-1, GRASS),
        (Entities.Bush, p_16): (-3, BUSH),
        (Entities.Tree, p_16): (-3, TREE),
        (Entities.Grass, p_17): (21, GRASS),
        (Entities.Bush, p_17): (21, BUSH),
        (Entities.Tree, p_17): (21, TREE),
        (Entities.Grass, p_18): (15, GRASS),
        (Entities.Bush, p_18): (15, BUSH),
        (Entities.Tree, p_18): (15, TREE),
        (Entities.Grass, p_19): (31, GRASS),
        (Entities.Bush, p_19): (31, BUSH),
        (Entities.Tree, p_19): (31, TREE),
        (Entities.Grass, p_20): (9, GRASS),
        (Entities.Bush, p_20): (9, BUSH),
        (Entities.Tree, p_20): (9, TREE),
        (Entities.Grass, p_21): (25, GRASS),
        (Entities.Bush, p_21): (25, BUSH),
        (Entities.Tree, p_21): (25, TREE),
        (Entities.Grass, p_22): (-3, GRASS),
        (Entities.Bush, p_22): (-3, BUSH),
        (Entities.Tree, p_22): (-3, TREE),
        (Entities.Grass, p_23): (-3, GRASS),
        (Entities.Bush, p_23): (-3, BUSH),
        (Entities.Tree, p_23): (-3, TREE),
        (Entities.Grass, p_24): (-3, GRASS),
        (Entities.Bush, p_24): (-3, BUSH),
        (Entities.Tree, p_24): (-3, TREE),
        (Entities.Grass, p_25): (-3, GRASS),
        (Entities.Bush, p_25): (-3, BUSH),
        (Entities.Tree, p_25): (-3, TREE),
        (Entities.Grass, p_26): (6, GRASS),
        (Entities.Bush, p_26): (6, BUSH),
        (Entities.Tree, p_26): (6, TREE),
        (Entities.Grass, p_27): (22, GRASS),
        (Entities.Bush, p_27): (22, BUSH),
        (Entities.Tree, p_27): (22, TREE),
        (Entities.Grass, p_28): (0, GRASS),
        (Entities.Bush, p_28): (0, BUSH),
        (Entities.Tree, p_28): (0, TREE),
        (Entities.Grass, p_29): (16, GRASS),
        (Entities.Bush, p_29): (16, BUSH),
        (Entities.Tree, p_29): (16, TREE),
        (Entities.Grass, p_30): (10, GRASS),
        (Entities.Bush, p_30): (10, BUSH),
        (Entities.Tree, p_30): (10, TREE),
        (Entities.Grass, p_31): (26, GRASS),
        (Entities.Bush, p_31): (26, BUSH),
        (Entities.Tree, p_31): (26, TREE),
        (Entities.Grass, p_32): (-1, GRASS),
        (Entities.Bush, p_32): (-3, BUSH),
        (Entities.Tree, p_32): (-3, TREE),
        (Entities.Grass, p_33): (-2, GRASS),
        (Entities.Bush, p_33): (-3, BUSH),
        (Entities.Tree, p_33): (-3, TREE),
        (Entities.Grass, p_34): (-3, GRASS),
        (Entities.Bush, p_34): (-3, BUSH),
        (Entities.Tree, p_34): (-3, TREE),
        (Entities.Grass, p_35): (-2, GRASS),
        (Entities.Bush, p_35): (-3, BUSH),
        (Entities.Tree, p_35): (-3, TREE),
        (Entities.Grass, p_36): (7, GRASS),
        (Entities.Bush, p_36): (7, BUSH),
        (Entities.Tree, p_36): (7, TREE),
        (Entities.Grass, p_37): (23, GRASS),
        (Entities.Bush, p_37): (23, BUSH),
        (Entities.Tree, p_37): (23, TREE),
        (Entities.Grass, p_38): (1, GRASS),
        (Entities.Bush, p_38): (1, BUSH),
        (Entities.Tree, p_38): (1, TREE),
        (Entities.Grass, p_39): (17, GRASS),
        (Entities.Bush, p_39): (17, BUSH),
        (Entities.Tree, p_39): (17, TREE),
        (Entities.Grass, p_40): (11, GRASS),
        (Entities.Bush, p_40): (11, BUSH),
        (Entities.Tree, p_40): (11, TREE),
        (Entities.Grass, p_41): (27, GRASS),
        (Entities.Bush, p_41): (27, BUSH),
        (Entities.Tree, p_41): (27, TREE),
        (Entities.Grass, p_42): (-2, GRASS),
        (Entities.Bush, p_42): (-3, BUSH),
        (Entities.Tree, p_42): (-3, TREE),
        (Entities.Grass, p_43): (-3, GRASS),
        (Entities.Bush, p_43): (-3, BUSH),
        (Entities.Tree, p_43): (-3, TREE),
        (Entities.Grass, p_44): (-3, GRASS),
        (Entities.Bush, p_44): (-3, BUSH),
        (Entities.Tree, p_44): (-3, TREE),
        (Entities.Grass, p_45): (-3, GRASS),
        (Entities.Bush, p_45): (-3, BUSH),
        (Entities.Tree, p_45): (-3, TREE),
        (Entities.Grass, p_46): (24, GRASS),
        (Entities.Bush, p_46): (24, BUSH),
        (Entities.Tree, p_46): (24, TREE),
        (Entities.Grass, p_47): (2, GRASS),
        (Entities.Bush, p_47): (2, BUSH),
        (Entities.Tree, p_47): (2, TREE),
        (Entities.Grass, p_48): (18, GRASS),
        (Entities.Bush, p_48): (18, BUSH),
        (Entities.Tree, p_48): (18, TREE),
        (Entities.Grass, p_49): (12, GRASS),
        (Entities.Bush, p_49): (12, BUSH),
        (Entities.Tree, p_49): (12, TREE),
        (Entities.Grass, p_50): (28, GRASS),
        (Entities.Bush, p_50): (28, BUSH),
        (Entities.Tree, p_50): (28, TREE),
        (Entities.Grass, p_51): (-3, GRASS),
        (Entities.Bush, p_51): (-3, BUSH),
        (Entities.Tree, p_51): (-3, TREE),
        (Entities.Grass, p_52): (-3, GRASS),
        (Entities.Bush, p_52): (-3, BUSH),
        (Entities.Tree, p_52): (-3, TREE),
        (Entities.Grass, p_53): (-3, GRASS),
        (Entities.Bush, p_53): (-3, BUSH),
        (Entities.Tree, p_53): (-3, TREE),
        (Entities.Grass, p_54): (-3, GRASS),
        (Entities.Bush, p_54): (-3, BUSH),
        (Entities.Tree, p_54): (-3, TREE),
        (Entities.Grass, p_55): (3, GRASS),
        (Entities.Bush, p_55): (3, BUSH),
        (Entities.Tree, p_55): (3, TREE),
        (Entities.Grass, p_56): (19, GRASS),
        (Entities.Bush, p_56): (19, BUSH),
        (Entities.Tree, p_56): (19, TREE),
        (Entities.Grass, p_57): (13, GRASS),
        (Entities.Bush, p_57): (13, BUSH),
        (Entities.Tree, p_57): (13, TREE),
        (Entities.Grass, p_58): (-2, GRASS),
        (Entities.Bush, p_58): (-3, BUSH),
        (Entities.Tree, p_58): (-3, TREE),
        (Entities.Grass, p_59): (-3, GRASS),
        (Entities.Bush, p_59): (-3, BUSH),
        (Entities.Tree, p_59): (-3, TREE),
        (Entities.Grass, p_60): (-3, GRASS),
        (Entities.Bush, p_60): (-3, BUSH),
        (Entities.Tree, p_60): (-3, TREE),
        (Entities.Grass, p_61): (-2, GRASS),
        (Entities.Bush, p_61): (-3, BUSH),
        (Entities.Tree, p_61): (-3, TREE),
        (Entities.Grass, p_62): (-2, GRASS),
        (Entities.Bush, p_62): (-3, BUSH),
        (Entities.Tree, p_62): (-3, TREE),
        (Entities.Grass, p_63): (-3, GRASS),
        (Entities.Bush, p_63): (-3, BUSH),
        (Entities.Tree, p_63): (-3, TREE),
        (Entities.Grass, p_64): (-3, GRASS),
        (Entities.Bush, p_64): (-3, BUSH),
        (Entities.Tree, p_64): (-3, TREE),
        (Entities.Grass, p_65): (-2, GRASS),
        (Entities.Bush, p_65): (-3, BUSH),
        (Entities.Tree, p_65): (-3, TREE),
        (Entities.Grass, p_66): (-3, GRASS),
        (Entities.Bush, p_66): (-3, BUSH),
        (Entities.Tree, p_66): (-3, TREE),
        (Entities.Grass, p_67): (-3, GRASS),
        (Entities.Bush, p_67): (-3, BUSH),
        (Entities.Tree, p_67): (-3, TREE),
    }


path_0 = ()
path_1 = (East, )
path_2 = (East, East, )
path_3 = (East, East, East, )
path_4 = (East, East, East, East, )
path_5 = (East, East, East, East, East, )
path_6 = (East, East, East, East, East, East, )
path_7 = (East, East, East, East, East, East, North, )
path_8 = (East, East, East, East, East, East, South, )
path_9 = (East, East, East, East, East, North, )
path_10 = (East, East, East, East, East, North, North, )
path_11 = (East, East, East, East, East, North, North, North, )
path_12 = (East, East, East, East, East, South, )
path_13 = (East, East, East, East, East, South, South, )
path_14 = (East, East, East, East, North, )
path_15 = (East, East, East, East, North, North, )
path_16 = (East, East, East, East, North, North, North, )
path_17 = (East, East, East, East, North, North, North, North, )
path_18 = (East, East, East, East, South, )
path_19 = (East, East, East, East, South, South, )
path_20 = (East, East, East, East, South, South, South, )
path_21 = (East, East, East, North, )
path_22 = (East, East, East, North, North, )
path_23 = (East, East, East, North, North, North, )
path_24 = (East, East, East, North, North, North, North, )
path_25 = (East, East, East, North, North, North, North, North, )
path_26 = (East, East, East, South, )
path_27 = (East, East, East, South, South, )
path_28 = (East, East, East, South, South, South, )
path_29 = (East, East, East, South, South, South, South, )
path_30 = (East, East, North, )
path_31 = (East, East, North, North, )
path_32 = (East, East, North, North, North, )
path_33 = (East, East, North, North, North, North, )
path_34 = (East, East, North, North, North, North, North, )
path_35 = (East, East, South, )
path_36 = (East, East, South, South, )
path_37 = (East, East, South, South, South, )
path_38 = (East, East, South, South, South, South, )
path_39 = (East, East, South, South, South, South, South, )
path_40 = (East, North, )
path_41 = (East, North, North, )
path_42 = (East, North, North, North, )
path_43 = (East, North, North, North, North, )
path_44 = (East, North, North, North, North, North, )
path_45 = (East, North, North, North, North, North, North, )
path_46 = (East, South, )
path_47 = (East, South, South, )
path_48 = (East, South, South, South, )
path_49 = (East, South, South, South, South, )
path_50 = (East, South, South, South, South, South, )
path_51 = (East, South, South, South, South, South, South, )
path_52 = (North, )
path_53 = (North, North, )
path_54 = (North, North, North, )
path_55 = (North, North, North, North, )
path_56 = (North, North, North, North, North, )
path_57 = (North, North, North, North, North, North, )
path_58 = (South, )
path_59 = (South, South, )
path_60 = (South, South, South, )
path_61 = (South, South, South, South, )
path_62 = (South, South, South, South, South, )
path_63 = (South, South, South, South, South, South, )
path_64 = (West, )
path_65 = (West, North, )
path_66 = (West, North, North, )
path_67 = (West, North, North, North, )
path_68 = (West, North, North, North, North, )
path_69 = (West, North, North, North, North, North, )
path_70 = (West, North, North, North, North, North, North, )
path_71 = (West, South, )
path_72 = (West, South, South, )
path_73 = (West, South, South, South, )
path_74 = (West, South, South, South, South, )
path_75 = (West, South, South, South, South, South, )
path_76 = (West, South, South, South, South, South, South, )
path_77 = (West, West, )
path_78 = (West, West, North, )
path_79 = (West, West, North, North, )
path_80 = (West, West, North, North, North, )
path_81 = (West, West, North, North, North, North, )
path_82 = (West, West, North, North, North, North, North, )
path_83 = (West, West, South, )
path_84 = (West, West, South, South, )
path_85 = (West, West, South, South, South, )
path_86 = (West, West, South, South, South, South, )
path_87 = (West, West, South, South, South, South, South, )
path_88 = (West, West, West, )
path_89 = (West, West, West, North, )
path_90 = (West, West, West, North, North, )
path_91 = (West, West, West, North, North, North, )
path_92 = (West, West, West, North, North, North, North, )
path_93 = (West, West, West, South, )
path_94 = (West, West, West, South, South, )
path_95 = (West, West, West, South, South, South, )
path_96 = (West, West, West, South, South, South, South, )
path_97 = (West, West, West, South, South, South, South, South, )
path_98 = (West, West, West, West, )
path_99 = (West, West, West, West, North, )
path_100 = (West, West, West, West, North, North, )
path_101 = (West, West, West, West, North, North, North, )
path_102 = (West, West, West, West, South, )
path_103 = (West, West, West, West, South, South, )
path_104 = (West, West, West, West, South, South, South, )
path_105 = (West, West, West, West, South, South, South, South, )
path_106 = (West, West, West, West, West, )
path_107 = (West, West, West, West, West, North, )
path_108 = (West, West, West, West, West, North, North, )
path_109 = (West, West, West, West, West, South, )
path_110 = (West, West, West, West, West, South, South, )
path_111 = (West, West, West, West, West, South, South, South, )
path_112 = (West, West, West, West, West, West, )
path_113 = (West, West, West, West, West, West, North, )
path_114 = (West, West, West, West, West, West, South, )
WARM_PATHS = (
    (path_0, path_1, path_2, path_3, path_55, path_72, path_59, path_47, path_79, path_66, path_53, path_41, path_31, path_22, path_77, path_64, path_52, path_40, path_30, path_21, path_83, path_71, path_58, path_46, path_35, path_67, path_54, path_42, path_32, path_89, path_78, path_65),
    (path_64, path_0, path_1, path_2, path_68, path_84, path_72, path_59, path_90, path_79, path_66, path_53, path_41, path_31, path_88, path_77, path_65, path_52, path_40, path_30, path_93, path_83, path_71, path_58, path_46, path_80, path_67, path_54, path_42, path_99, path_89, path_78),
    (path_77, path_64, path_0, path_1, path_81, path_94, path_84, path_72, path_100, path_90, path_79, path_66, path_53, path_41, path_98, path_88, path_78, path_65, path_52, path_40, path_102, path_93, path_83, path_71, path_58, path_91, path_80, path_67, path_54, path_107, path_99, path_89),
    (path_88, path_77, path_64, path_0, path_92, path_103, path_94, path_84, path_108, path_100, path_90, path_79, path_66, path_53, path_106, path_98, path_89, path_78, path_65, path_52, path_109, path_102, path_93, path_83, path_71, path_101, path_91, path_80, path_67, path_113, path_107, path_99),
    (path_61, path_49, path_38, path_29, path_0, path_76, path_63, path_51, path_84, path_72, path_59, path_47, path_36, path_27, path_86, path_74, path_60, path_48, path_37, path_28, path_87, path_75, path_62, path_50, path_39, path_71, path_58, path_46, path_35, path_95, path_85, path_73),
    (path_41, path_31, path_22, path_15, path_45, path_0, path_1, path_2, path_68, path_55, path_43, path_33, path_24, path_17, path_66, path_53, path_42, path_32, path_23, path_16, path_65, path_52, path_40, path_30, path_21, path_56, path_44, path_34, path_25, path_80, path_67, path_54),
    (path_53, path_41, path_31, path_22, path_57, path_64, path_0, path_1, path_81, path_68, path_55, path_43, path_33, path_24, path_79, path_66, path_54, path_42, path_32, path_23, path_78, path_65, path_52, path_40, path_30, path_69, path_56, path_44, path_34, path_91, path_80, path_67),
    (path_66, path_53, path_41, path_31, path_70, path_77, path_64, path_0, path_92, path_81, path_68, path_55, path_43, path_33, path_90, path_79, path_67, path_54, path_42, path_32, path_89, path_78, path_65, path_52, path_40, path_82, path_69, path_56, path_44, path_101, path_91, path_80),
    (path_36, path_27, path_19, path_13, path_31, path_49, path_38, path_29, path_0, path_1, path_2, path_3, path_4, path_5, path_59, path_47, path_35, path_26, path_18, path_12, path_60, path_48, path_37, path_28, path_20, path_40, path_30, path_21, path_14, path_71, path_58, path_46),
    (path_47, path_36, path_27, path_19, path_41, path_61, path_49, path_38, path_64, path_0, path_1, path_2, path_3, path_4, path_72, path_59, path_46, path_35, path_26, path_18, path_73, path_60, path_48, path_37, path_28, path_52, path_40, path_30, path_21, path_83, path_71, path_58),
    (path_59, path_47, path_36, path_27, path_53, path_74, path_61, path_49, path_77, path_64, path_0, path_1, path_2, path_3, path_84, path_72, path_58, path_46, path_35, path_26, path_85, path_73, path_60, path_48, path_37, path_65, path_52, path_40, path_30, path_93, path_83, path_71),
    (path_72, path_59, path_47, path_36, path_66, path_86, path_74, path_61, path_88, path_77, path_64, path_0, path_1, path_2, path_94, path_84, path_71, path_58, path_46, path_35, path_95, path_85, path_73, path_60, path_48, path_78, path_65, path_52, path_40, path_102, path_93, path_83),
    (path_84, path_72, path_59, path_47, path_79, path_96, path_86, path_74, path_98, path_88, path_77, path_64, path_0, path_1, path_103, path_94, path_83, path_71, path_58, path_46, path_104, path_95, path_85, path_73, path_60, path_89, path_78, path_65, path_52, path_109, path_102, path_93),
    (path_94, path_84, path_72, path_59, path_90, path_105, path_96, path_86, path_106, path_98, path_88, path_77, path_64, path_0, path_110, path_103, path_93, path_83, path_71, path_58, path_111, path_104, path_95, path_85, path_73, path_99, path_89, path_78, path_65, path_114, path_109, path_102),
    (path_2, path_3, path_4, path_5, path_33, path_47, path_36, path_27, path_53, path_41, path_31, path_22, path_15, path_10, path_0, path_1, path_30, path_21, path_14, path_9, path_58, path_46, path_35, path_26, path_18, path_42, path_32, path_23, path_16, path_65, path_52, path_40),
    (path_1, path_2, path_3, path_4, path_43, path_59, path_47, path_36, path_66, path_53, path_41, path_31, path_22, path_15, path_64, path_0, path_40, path_30, path_21, path_14, path_71, path_58, path_46, path_35, path_26, path_54, path_42, path_32, path_23, path_78, path_65, path_52),
    (path_58, path_46, path_35, path_26, path_54, path_73, path_60, path_48, path_78, path_65, path_52, path_40, path_30, path_21, path_83, path_71, path_0, path_1, path_2, path_3, path_84, path_72, path_59, path_47, path_36, path_66, path_53, path_41, path_31, path_88, path_77, path_64),
    (path_71, path_58, path_46, path_35, path_67, path_85, path_73, path_60, path_89, path_78, path_65, path_52, path_40, path_30, path_93, path_83, path_64, path_0, path_1, path_2, path_94, path_84, path_72, path_59, path_47, path_79, path_66, path_53, path_41, path_98, path_88, path_77),
    (path_83, path_71, path_58, path_46, path_80, path_95, path_85, path_73, path_99, path_89, path_78, path_65, path_52, path_40, path_102, path_93, path_77, path_64, path_0, path_1, path_103, path_94, path_84, path_72, path_59, path_90, path_79, path_66, path_53, path_106, path_98, path_88),
    (path_93, path_83, path_71, path_58, path_91, path_104, path_95, path_85, path_107, path_99, path_89, path_78, path_65, path_52, path_109, path_102, path_88, path_77, path_64, path_0, path_110, path_103, path_94, path_84, path_72, path_100, path_90, path_79, path_66, path_112, path_106, path_98),
    (path_30, path_21, path_14, path_9, path_34, path_46, path_35, path_26, path_54, path_42, path_32, path_23, path_16, path_11, path_52, path_40, path_31, path_22, path_15, path_10, path_0, path_1, path_2, path_3, path_4, path_43, path_33, path_24, path_17, path_66, path_53, path_41),
    (path_40, path_30, path_21, path_14, path_44, path_58, path_46, path_35, path_67, path_54, path_42, path_32, path_23, path_16, path_65, path_52, path_41, path_31, path_22, path_15, path_64, path_0, path_1, path_2, path_3, path_55, path_43, path_33, path_24, path_79, path_66, path_53),
    (path_52, path_40, path_30, path_21, path_56, path_71, path_58, path_46, path_80, path_67, path_54, path_42, path_32, path_23, path_78, path_65, path_53, path_41, path_31, path_22, path_77, path_64, path_0, path_1, path_2, path_68, path_55, path_43, path_33, path_90, path_79, path_66),
    (path_65, path_52, path_40, path_30, path_69, path_83, path_71, path_58, path_91, path_80, path_67, path_54, path_42, path_32, path_89, path_78, path_66, path_53, path_41, path_31, path_88, path_77, path_64, path_0, path_1, path_81, path_68, path_55, path_43, path_100, path_90, path_79),
    (path_78, path_65, path_52, path_40, path_82, path_93, path_83, path_71, path_101, path_91, path_80, path_67, path_54, path_42, path_99, path_89, path_79, path_66, path_53, path_41, path_98, path_88, path_77, path_64, path_0, path_92, path_81, path_68, path_55, path_108, path_100, path_90),
    (path_48, path_37, path_28, path_20, path_40, path_62, path_50, path_39, path_71, path_58, path_46, path_35, path_26, path_18, path_73, path_60, path_47, path_36, path_27, path_19, path_74, path_61, path_49, path_38, path_29, path_0, path_1, path_2, path_3, path_84, path_72, path_59),
    (path_60, path_48, path_37, path_28, path_52, path_75, path_62, path_50, path_83, path_71, path_58, path_46, path_35, path_26, path_85, path_73, path_59, path_47, path_36, path_27, path_86, path_74, path_61, path_49, path_38, path_64, path_0, path_1, path_2, path_94, path_84, path_72),
    (path_73, path_60, path_48, path_37, path_65, path_87, path_75, path_62, path_93, path_83, path_71, path_58, path_46, path_35, path_95, path_85, path_72, path_59, path_47, path_36, path_96, path_86, path_74, path_61, path_49, path_77, path_64, path_0, path_1, path_103, path_94, path_84),
    (path_85, path_73, path_60, path_48, path_78, path_97, path_87, path_75, path_102, path_93, path_83, path_71, path_58, path_46, path_104, path_95, path_84, path_72, path_59, path_47, path_105, path_96, path_86, path_74, path_61, path_88, path_77, path_64, path_0, path_110, path_103, path_94),
    (path_26, path_18, path_12, path_8, path_23, path_37, path_28, path_20, path_40, path_30, path_21, path_14, path_9, path_7, path_46, path_35, path_3, path_4, path_5, path_6, path_47, path_36, path_27, path_19, path_13, path_31, path_22, path_15, path_10, path_0, path_1, path_2),
    (path_35, path_26, path_18, path_12, path_32, path_48, path_37, path_28, path_52, path_40, path_30, path_21, path_14, path_9, path_58, path_46, path_2, path_3, path_4, path_5, path_59, path_47, path_36, path_27, path_19, path_41, path_31, path_22, path_15, path_64, path_0, path_1),
    (path_46, path_35, path_26, path_18, path_42, path_60, path_48, path_37, path_65, path_52, path_40, path_30, path_21, path_14, path_71, path_58, path_1, path_2, path_3, path_4, path_72, path_59, path_47, path_36, path_27, path_53, path_41, path_31, path_22, path_77, path_64, path_0),
)
WARM_NEAR = (
    ((0, 0.0), (1, 0.032974), (15, 0.032974), (16, 0.032974), (22, 0.032974), (2, 0.065948), (6, 0.065948), (10, 0.065948), (14, 0.065948), (17, 0.065948), (21, 0.065948), (23, 0.065948), (31, 0.065948), (3, 0.098922), (7, 0.098922), (9, 0.098922), (11, 0.098922), (18, 0.098922), (24, 0.098922), (26, 0.098922), (30, 0.098922), (8, 0.131896), (12, 0.131896), (19, 0.131896), (25, 0.131896), (27, 0.131896), (13, 0.16487), (28, 0.16487)),
    ((1, 0.0), (0, 0.032974), (2, 0.032974), (17, 0.032974), (23, 0.032974), (3, 0.065948), (7, 0.065948), (11, 0.065948), (15, 0.065948), (16, 0.065948), (18, 0.065948), (22, 0.065948), (24, 0.065948), (6, 0.098922), (10, 0.098922), (12, 0.098922), (14, 0.098922), (19, 0.098922), (21, 0.098922), (27, 0.098922), (31, 0.098922), (9, 0.131896), (13, 0.131896), (26, 0.131896), (28, 0.131896), (30, 0.131896), (8, 0.16487), (25, 0.16487)),
    ((2, 0.0), (1, 0.032974), (3, 0.032974), (18, 0.032974), (24, 0.032974), (0, 0.065948), (12, 0.065948), (17, 0.065948), (19, 0.065948), (23, 0.065948), (7, 0.098922), (11, 0.098922), (13, 0.098922), (15, 0.098922), (16, 0.098922), (22, 0.098922), (28, 0.098922), (6, 0.131896), (10, 0.131896), (14, 0.131896), (21, 0.131896), (27, 0.131896), (31, 0.131896), (9, 0.16487), (26, 0.16487), (30, 0.16487), (8, 0.197844), (25, 0.197844)),
    ((3, 0.0), (2, 0.032974), (19, 0.032974), (1, 0.065948), (13, 0.065948), (18, 0.065948), (24, 0.065948), (0, 0.098922), (12, 0.098922), (17, 0.098922), (23, 0.098922), (7, 0.131896), (11, 0.131896), (15, 0.131896), (16, 0.131896), (22, 0.131896), (28, 0.131896), (6, 0.16487), (10, 0.16487), (14, 0.16487), (21, 0.16487), (27, 0.16487), (31, 0.16487), (9, 0.197844), (26, 0.197844), (30, 0.197844), (8, 0.230818), (25, 0.230818)),
    ((26, 0.032974), (10, 0.065948), (25, 0.065948), (27, 0.065948), (9, 0.098922), (11, 0.098922), (16, 0.098922), (28, 0.098922), (0, 0.131896), (8, 0.131896), (12, 0.131896), (17, 0.131896), (31, 0.131896), (1, 0.16487), (13, 0.16487), (15, 0.16487), (18, 0.16487), (22, 0.16487), (30, 0.16487), (2, 0.197844), (6, 0.197844), (14, 0.197844), (19, 0.197844), (21, 0.197844), (23, 0.197844), (3, 0.230818), (7, 0.230818), (24, 0.230818)),
    ((6, 0.032974), (21, 0.032974), (7, 0.065948), (15, 0.065948), (22, 0.065948), (0, 0.098922), (14, 0.098922), (23, 0.098922), (31, 0.098922), (1, 0.131896), (9, 0.131896), (16, 0.131896), (24, 0.131896), (30, 0.131896), (2, 0.16487), (8, 0.16487), (10, 0.16487), (17, 0.16487), (25, 0.16487), (3, 0.197844), (11, 0.197844), (18, 0.197844), (26, 0.197844), (12, 0.230818), (19, 0.230818), (27, 0.230818), (13, 0.263792), (28, 0.263792)),
    ((6, 0.0), (7, 0.032974), (22, 0.032974), (0, 0.065948), (21, 0.065948), (23, 0.065948), (1, 0.098922), (15, 0.098922), (16, 0.098922), (24, 0.098922), (2, 0.131896), (10, 0.131896), (14, 0.131896), (17, 0.131896), (31, 0.131896), (3, 0.16487), (9, 0.16487), (11, 0.16487), (18, 0.16487), (26, 0.16487), (30, 0.16487), (8, 0.197844), (12, 0.197844), (19, 0.197844), (25, 0.197844), (27, 0.197844), (13, 0.230818), (28, 0.230818)),
    ((7, 0.0), (6, 0.032974), (23, 0.032974), (1, 0.065948), (22, 0.065948), (24, 0.065948), (0, 0.098922), (2, 0.098922), (17, 0.098922), (21, 0.098922), (3, 0.131896), (11, 0.131896), (15, 0.131896), (16, 0.131896), (18, 0.131896), (10, 0.16487), (12, 0.16487), (14, 0.16487), (19, 0.16487), (27, 0.16487), (31, 0.16487), (9, 0.197844), (13, 0.197844), (26, 0.197844), (28, 0.197844), (30, 0.197844), (8, 0.230818), (25, 0.230818)),
    ((8, 0.0), (9, 0.032974), (30, 0.032974), (10, 0.065948), (14, 0.065948), (25, 0.065948), (31, 0.065948), (11, 0.098922), (15, 0.098922), (16, 0.098922), (26, 0.098922), (0, 0.131896), (12, 0.131896), (17, 0.131896), (21, 0.131896), (27, 0.131896), (1, 0.16487), (13, 0.16487), (18, 0.16487), (22, 0.16487), (28, 0.16487), (2, 0.197844), (6, 0.197844), (19, 0.197844), (23, 0.197844), (3, 0.230818), (7, 0.230818), (24, 0.230818)),
    ((9, 0.0), (8, 0.032974), (10, 0.032974), (25, 0.032974), (31, 0.032974), (11, 0.065948), (15, 0.065948), (16, 0.065948), (26, 0.065948), (30, 0.065948), (0, 0.098922), (12, 0.098922), (14, 0.098922), (17, 0.098922), (21, 0.098922), (27, 0.098922), (1, 0.131896), (13, 0.131896), (18, 0.131896), (22, 0.131896), (28, 0.131896), (2, 0.16487), (6, 0.16487), (19, 0.16487), (23, 0.16487), (3, 0.197844), (7, 0.197844), (24, 0.197844)),
    ((10, 0.0), (9, 0.032974), (11, 0.032974), (16, 0.032974), (26, 0.032974), (0, 0.065948), (8, 0.065948), (12, 0.065948), (17, 0.065948), (25, 0.065948), (27, 0.065948), (31, 0.065948), (1, 0.098922), (13, 0.098922), (15, 0.098922), (18, 0.098922), (22, 0.098922), (28, 0.098922), (30, 0.098922), (2, 0.131896), (6, 0.131896), (14, 0.131896), (19, 0.131896), (21, 0.131896), (23, 0.131896), (3, 0.16487), (7, 0.16487), (24, 0.16487)),
    ((11, 0.0), (10, 0.032974), (12, 0.032974), (17, 0.032974), (27, 0.032974), (1, 0.065948), (9, 0.065948), (13, 0.065948), (16, 0.065948), (18, 0.065948), (26, 0.065948), (28, 0.065948), (0, 0.098922), (2, 0.098922), (8, 0.098922), (19, 0.098922), (23, 0.098922), (25, 0.098922), (31, 0.098922), (3, 0.131896), (7, 0.131896), (15, 0.131896), (22, 0.131896), (24, 0.131896), (30, 0.131896), (6, 0.16487), (14, 0.16487), (21, 0.16487)),
    ((12, 0.0), (11, 0.032974), (13, 0.032974), (18, 0.032974), (28, 0.032974), (2, 0.065948), (10, 0.065948), (17, 0.065948), (19, 0.065948), (27, 0.065948), (1, 0.098922), (3, 0.098922), (9, 0.098922), (16, 0.098922), (24, 0.098922), (26, 0.098922), (0, 0.131896), (8, 0.131896), (23, 0.131896), (25, 0.131896), (31, 0.131896), (7, 0.16487), (15, 0.16487), (22, 0.16487), (30, 0.16487), (6, 0.197844), (14, 0.197844), (21, 0.197844)),
    ((13, 0.0), (12, 0.032974), (19, 0.032974), (3, 0.065948), (11, 0.065948), (18, 0.065948), (28, 0.065948), (2, 0.098922), (10, 0.098922), (17, 0.098922), (27, 0.098922), (1, 0.131896), (9, 0.131896), (16, 0.131896), (24, 0.131896), (26, 0.131896), (0, 0.16487), (8, 0.16487), (23, 0.16487), (25, 0.16487), (31, 0.16487), (7, 0.197844), (15, 0.197844), (22, 0.197844), (30, 0.197844), (6, 0.230818), (14, 0.230818), (21, 0.230818)),
    ((14, 0.0), (15, 0.032974), (30, 0.032974), (0, 0.065948), (8, 0.065948), (21, 0.065948), (31, 0.065948), (1, 0.098922), (9, 0.098922), (16, 0.098922), (22, 0.098922), (2, 0.131896), (6, 0.131896), (10, 0.131896), (17, 0.131896), (23, 0.131896), (25, 0.131896), (3, 0.16487), (7, 0.16487), (11, 0.16487), (18, 0.16487), (24, 0.16487), (26, 0.16487), (12, 0.197844), (19, 0.197844), (27, 0.197844), (13, 0.230818), (28, 0.230818)),
    ((15, 0.0), (0, 0.032974), (14, 0.032974), (21, 0.032974), (31, 0.032974), (1, 0.065948), (9, 0.065948), (16, 0.065948), (22, 0.065948), (30, 0.065948), (2, 0.098922), (6, 0.098922), (8, 0.098922), (10, 0.098922), (17, 0.098922), (23, 0.098922), (25, 0.098922), (3, 0.131896), (7, 0.131896), (11, 0.131896), (18, 0.131896), (24, 0.131896), (26, 0.131896), (12, 0.16487), (19, 0.16487), (27, 0.16487), (13, 0.197844), (28, 0.197844)),
    ((16, 0.0), (0, 0.032974), (10, 0.032974), (17, 0.032974), (31, 0.032974), (1, 0.065948), (9, 0.065948), (11, 0.065948), (15, 0.065948), (18, 0.065948), (22, 0.065948), (26, 0.065948), (30, 0.065948), (2, 0.098922), (6, 0.098922), (8, 0.098922), (12, 0.098922), (14, 0.098922), (19, 0.098922), (21, 0.098922), (23, 0.098922), (25, 0.098922), (27, 0.098922), (3, 0.131896), (7, 0.131896), (13, 0.131896), (24, 0.131896), (28, 0.131896)),
    ((17, 0.0), (1, 0.032974), (11, 0.032974), (16, 0.032974), (18, 0.032974), (0, 0.065948), (2, 0.065948), (10, 0.065948), (12, 0.065948), (19, 0.065948), (23, 0.065948), (27, 0.065948), (31, 0.065948), (3, 0.098922), (7, 0.098922), (9, 0.098922), (13, 0.098922), (15, 0.098922), (22, 0.098922), (24, 0.098922), (26, 0.098922), (28, 0.098922), (30, 0.098922), (6, 0.131896), (8, 0.131896), (14, 0.131896), (21, 0.131896), (25, 0.131896)),
    ((18, 0.0), (2, 0.032974), (12, 0.032974), (17, 0.032974), (19, 0.032974), (1, 0.065948), (3, 0.065948), (11, 0.065948), (13, 0.065948), (16, 0.065948), (24, 0.065948), (28, 0.065948), (0, 0.098922), (10, 0.098922), (23, 0.098922), (27, 0.098922), (31, 0.098922), (7, 0.131896), (9, 0.131896), (15, 0.131896), (22, 0.131896), (26, 0.131896), (30, 0.131896), (6, 0.16487), (8, 0.16487), (14, 0.16487), (21, 0.16487), (25, 0.16487)),
    ((19, 0.0), (3, 0.032974), (13, 0.032974), (18, 0.032974), (2, 0.065948), (12, 0.065948), (17, 0.065948), (1, 0.098922), (11, 0.098922), (16, 0.098922), (24, 0.098922), (28, 0.098922), (0, 0.131896), (10, 0.131896), (23, 0.131896), (27, 0.131896), (31, 0.131896), (7, 0.16487), (9, 0.16487), (15, 0.16487), (22, 0.16487), (26, 0.16487), (30, 0.16487), (6, 0.197844), (8, 0.197844), (14, 0.197844), (21, 0.197844), (25, 0.197844)),
    ((14, 0.032974), (21, 0.032974), (15, 0.065948), (22, 0.065948), (30, 0.065948), (0, 0.098922), (6, 0.098922), (8, 0.098922), (23, 0.098922), (31, 0.098922), (1, 0.131896), (7, 0.131896), (9, 0.131896), (16, 0.131896), (24, 0.131896), (2, 0.16487), (10, 0.16487), (17, 0.16487), (25, 0.16487), (3, 0.197844), (11, 0.197844), (18, 0.197844), (26, 0.197844), (12, 0.230818), (19, 0.230818), (27, 0.230818), (13, 0.263792), (28, 0.263792)),
    ((21, 0.0), (15, 0.032974), (22, 0.032974), (0, 0.065948), (6, 0.065948), (14, 0.065948), (23, 0.065948), (31, 0.065948), (1, 0.098922), (7, 0.098922), (9, 0.098922), (16, 0.098922), (24, 0.098922), (30, 0.098922), (2, 0.131896), (8, 0.131896), (10, 0.131896), (17, 0.131896), (25, 0.131896), (3, 0.16487), (11, 0.16487), (18, 0.16487), (26, 0.16487), (12, 0.197844), (19, 0.197844), (27, 0.197844), (13, 0.230818), (28, 0.230818)),
    ((22, 0.0), (0, 0.032974), (6, 0.032974), (21, 0.032974), (23, 0.032974), (1, 0.065948), (7, 0.065948), (15, 0.065948), (16, 0.065948), (24, 0.065948), (2, 0.098922), (10, 0.098922), (14, 0.098922), (17, 0.098922), (31, 0.098922), (3, 0.131896), (9, 0.131896), (11, 0.131896), (18, 0.131896), (26, 0.131896), (30, 0.131896), (8, 0.16487), (12, 0.16487), (19, 0.16487), (25, 0.16487), (27, 0.16487), (13, 0.197844), (28, 0.197844)),
    ((23, 0.0), (1, 0.032974), (7, 0.032974), (22, 0.032974), (24, 0.032974), (0, 0.065948), (2, 0.065948), (6, 0.065948), (17, 0.065948), (21, 0.065948), (3, 0.098922), (11, 0.098922), (15, 0.098922), (16, 0.098922), (18, 0.098922), (10, 0.131896), (12, 0.131896), (14, 0.131896), (19, 0.131896), (27, 0.131896), (31, 0.131896), (9, 0.16487), (13, 0.16487), (26, 0.16487), (28, 0.16487), (30, 0.16487), (8, 0.197844), (25, 0.197844)),
    ((24, 0.0), (2, 0.032974), (23, 0.032974), (1, 0.065948), (3, 0.065948), (7, 0.065948), (18, 0.065948), (22, 0.065948), (0, 0.098922), (6, 0.098922), (12, 0.098922), (17, 0.098922), (19, 0.098922), (21, 0.098922), (11, 0.131896), (13, 0.131896), (15, 0.131896), (16, 0.131896), (28, 0.131896), (10, 0.16487), (14, 0.16487), (27, 0.16487), (31, 0.16487), (9, 0.197844), (26, 0.197844), (30, 0.197844), (8, 0.230818), (25, 0.230818)),
    ((25, 0.0), (9, 0.032974), (26, 0.032974), (8, 0.065948), (10, 0.065948), (27, 0.065948), (31, 0.065948), (11, 0.098922), (15, 0.098922), (16, 0.098922), (28, 0.098922), (30, 0.098922), (0, 0.131896), (12, 0.131896), (14, 0.131896), (17, 0.131896), (21, 0.131896), (1, 0.16487), (13, 0.16487), (18, 0.16487), (22, 0.16487), (2, 0.197844), (6, 0.197844), (19, 0.197844), (23, 0.197844), (3, 0.230818), (7, 0.230818), (24, 0.230818)),
    ((26, 0.0), (10, 0.032974), (25, 0.032974), (27, 0.032974), (9, 0.065948), (11, 0.065948), (16, 0.065948), (28, 0.065948), (0, 0.098922), (8, 0.098922), (12, 0.098922), (17, 0.098922), (31, 0.098922), (1, 0.131896), (13, 0.131896), (15, 0.131896), (18, 0.131896), (22, 0.131896), (30, 0.131896), (2, 0.16487), (6, 0.16487), (14, 0.16487), (19, 0.16487), (21, 0.16487), (23, 0.16487), (3, 0.197844), (7, 0.197844), (24, 0.197844)),
    ((27, 0.0), (11, 0.032974), (26, 0.032974), (28, 0.032974), (10, 0.065948), (12, 0.065948), (17, 0.065948), (25, 0.065948), (1, 0.098922), (9, 0.098922), (13, 0.098922), (16, 0.098922), (18, 0.098922), (0, 0.131896), (2, 0.131896), (8, 0.131896), (19, 0.131896), (23, 0.131896), (31, 0.131896), (3, 0.16487), (7, 0.16487), (15, 0.16487), (22, 0.16487), (24, 0.16487), (30, 0.16487), (6, 0.197844), (14, 0.197844), (21, 0.197844)),
    ((28, 0.0), (12, 0.032974), (27, 0.032974), (11, 0.065948), (13, 0.065948), (18, 0.065948), (26, 0.065948), (2, 0.098922), (10, 0.098922), (17, 0.098922), (19, 0.098922), (25, 0.098922), (1, 0.131896), (3, 0.131896), (9, 0.131896), (16, 0.131896), (24, 0.131896), (0, 0.16487), (8, 0.16487), (23, 0.16487), (31, 0.16487), (7, 0.197844), (15, 0.197844), (22, 0.197844), (30, 0.197844), (6, 0.230818), (14, 0.230818), (21, 0.230818)),
    ((30, 0.032974), (8, 0.065948), (14, 0.065948), (31, 0.065948), (9, 0.098922), (15, 0.098922), (16, 0.098922), (0, 0.131896), (10, 0.131896), (17, 0.131896), (21, 0.131896), (25, 0.131896), (1, 0.16487), (11, 0.16487), (18, 0.16487), (22, 0.16487), (26, 0.16487), (2, 0.197844), (6, 0.197844), (12, 0.197844), (19, 0.197844), (23, 0.197844), (27, 0.197844), (3, 0.230818), (7, 0.230818), (13, 0.230818), (24, 0.230818), (28, 0.230818)),
    ((30, 0.0), (8, 0.032974), (14, 0.032974), (31, 0.032974), (9, 0.065948), (15, 0.065948), (16, 0.065948), (0, 0.098922), (10, 0.098922), (17, 0.098922), (21, 0.098922), (25, 0.098922), (1, 0.131896), (11, 0.131896), (18, 0.131896), (22, 0.131896), (26, 0.131896), (2, 0.16487), (6, 0.16487), (12, 0.16487), (19, 0.16487), (23, 0.16487), (27, 0.16487), (3, 0.197844), (7, 0.197844), (13, 0.197844), (24, 0.197844), (28, 0.197844)),
    ((31, 0.0), (9, 0.032974), (15, 0.032974), (16, 0.032974), (30, 0.032974), (0, 0.065948), (8, 0.065948), (10, 0.065948), (14, 0.065948), (17, 0.065948), (21, 0.065948), (25, 0.065948), (1, 0.098922), (11, 0.098922), (18, 0.098922), (22, 0.098922), (26, 0.098922), (2, 0.131896), (6, 0.131896), (12, 0.131896), (19, 0.131896), (23, 0.131896), (27, 0.131896), (3, 0.16487), (7, 0.16487), (13, 0.16487), (24, 0.16487), (28, 0.16487)),
)
WARM_CORE = (True, True, True, False, False, False, False, False, False, True, True, True, True, False, False, True, True, True, True, False, False, False, True, True, False, False, False, False, False, False, False, True)
CARROT = Entities.Carrot


ORIGINS = ((0, 0), (2, 6), (4, 28), (6, 2), (26, 30), (28, 4), (30, 26), (2, 22), (10, 30), (22, 2), (30, 10), (0, 16), (4, 12), (8, 8), (8, 24), (12, 4), (16, 0), (20, 28), (24, 8), (24, 24), (28, 20), (6, 18), (14, 26), (18, 6), (26, 14), (10, 14), (12, 20), (14, 10), (18, 22), (20, 12), (22, 18), (16, 16))
CHILDREN = ((1, 2), (3, 5), (6, 7), (8, 13), (17,), (4, 9), (19, 20), (11, 14), (15, 16), (18, 23), (), (10, 21), (), (12, 25), (22, 26), (27,), (), (), (29,), (28, 30), (24,), (), (), (), (), (), (), (), (31,), (), (), ())
APPROACH = (
    (),
    (East, East, North, North, North, North, North, North, ),
    (East, East, East, East, South, South, South, South, ),
    (East, East, East, East, South, South, South, South, ),
    (West, West, South, South, South, South, South, South, ),
    (West, West, West, West, West, West, South, South, ),
    (West, West, West, West, West, West, South, South, ),
    (West, West, South, South, South, South, South, South, ),
    (East, East, East, East, South, South, South, South, ),
    (West, West, West, West, West, West, South, South, ),
    (West, West, South, South, South, South, South, South, ),
    (West, West, South, South, South, South, South, South, ),
    (West, West, West, West, North, North, North, North, ),
    (East, East, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, North, North, ),
    (East, East, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, North, North, ),
    (West, West, West, West, West, West, South, South, ),
    (East, East, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, South, South, ),
    (West, West, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, North, North, ),
    (East, East, East, East, East, East, North, North, ),
    (West, West, West, West, North, North, North, North, ),
    (West, West, South, South, South, South, South, South, ),
    (East, East, North, North, North, North, North, North, ),
    (East, East, East, East, South, South, South, South, ),
    (East, East, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, South, South, ),
    (West, West, West, West, North, North, North, North, ),
    (West, West, South, South, South, South, South, South, ),
    (West, West, South, South, South, South, South, South, ),
)


checking = False
wish_17 = None
entity_17 = GRASS
growing_17 = 0
soil_17 = False
wish_16 = None
entity_16 = GRASS
growing_16 = 0
soil_16 = False
wish_10 = None
entity_10 = GRASS
growing_10 = 0
soil_10 = False
wish_26 = None
entity_26 = GRASS
dirty_26 = False
wish_25 = None
entity_25 = GRASS
dirty_25 = False
wish_9 = None
entity_9 = GRASS
growing_9 = 0
soil_9 = False
wish_8 = None
entity_8 = GRASS
dirty_8 = False
wish_31 = None
entity_31 = GRASS
growing_31 = 0
soil_31 = False
wish_30 = None
entity_30 = GRASS
dirty_30 = False
wish_14 = None
entity_14 = GRASS
dirty_14 = False
wish_21 = None
entity_21 = GRASS
dirty_21 = False
wish_15 = None
entity_15 = GRASS
growing_15 = 0
soil_15 = False
wish_0 = None
entity_0 = GRASS
growing_0 = 0
soil_0 = False
wish_22 = None
entity_22 = GRASS
growing_22 = 0
soil_22 = False
wish_6 = None
entity_6 = GRASS
dirty_6 = False
wish_7 = None
entity_7 = GRASS
dirty_7 = False
wish_23 = None
entity_23 = GRASS
growing_23 = 0
soil_23 = False
wish_1 = None
entity_1 = GRASS
growing_1 = 0
soil_1 = False
wish_24 = None
entity_24 = GRASS
dirty_24 = False
wish_2 = None
entity_2 = GRASS
growing_2 = 0
soil_2 = False
wish_3 = None
entity_3 = GRASS
dirty_3 = False
wish_19 = None
entity_19 = GRASS
dirty_19 = False
wish_18 = None
entity_18 = GRASS
growing_18 = 0
soil_18 = False
wish_13 = None
entity_13 = GRASS
dirty_13 = False
wish_28 = None
entity_28 = GRASS
dirty_28 = False
wish_12 = None
entity_12 = GRASS
growing_12 = 0
soil_12 = False
wish_11 = None
entity_11 = GRASS
growing_11 = 0
soil_11 = False
wish_27 = None
entity_27 = GRASS
dirty_27 = False


if __name__ == "__main__":
    lb_carrots()
