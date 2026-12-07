from __builtins__ import *
# 完整轮时间：3:33.200（2026-12-07 实机官方完整 34 轮均值 #1，请求 590；本地原版随机 34 轮均值 3:33.100）。
# 生成自：leaderboard/research/lb_wood/wood_multi_gen.py + leaderboard/research/lb_wood/lb_wood.py
# 生成配置：leaderboard/research/lb_wood/lb_wood.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。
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
    for _ in range(60):
        sweep()
    checking = True
    while not sweep():
        continue


def hydrate(water, rescuing):
    stock = num_items(Items.Water)
    if stock >= 72 and (rescuing or water < 0.75):
        if water < 0.25:
            use_item(Items.Water, 4)
        elif water < 0.5:
            use_item(Items.Water, 3)
        else:
            use_item(Items.Water, 2)
    elif stock >= 32:
        if water < 0.5:
            use_item(Items.Water, 1)
    elif stock >= 12 and water < 0.25:
        use_item(Items.Water, 1)


def reject():
    return 0


def reuse_grass():
    return 1


def cross_grass():
    return 2


def sweep():
    global wish_2
    global blocked_2_1
    global blocked_2_2
    global blocked_2_3
    global dirty_2
    global wish_4
    global blocked_4_1
    global blocked_4_2
    global blocked_4_3
    global dirty_4
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global blocked_9_3
    global dirty_9
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global dirty_12
    global wish_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global dirty_14
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    global wish_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global blocked_23_3
    global dirty_23
    global wish_25
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global dirty_25
    global wish_27
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global dirty_27
    global wish_29
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global dirty_29
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    global dirty_30
    global wish_31
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global dirty_31
    if visit_13():
        return True
    if dirty_7:
        move(West)
        visit_7()
        if dirty_12:
            move(East)
            move(South)
            visit_12()
            move(East)
            if visit_19():
                return True
        else:
            wish_12 = 0
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
            move(East)
            move(East)
            move(South)
            if visit_19():
                return True
    else:
        wish_7 = 0
        blocked_7_1 = False
        blocked_7_2 = False
        blocked_7_3 = False
        dirty_7 = False
        if dirty_12:
            move(South)
            visit_12()
            move(East)
            if visit_19():
                return True
        else:
            wish_12 = 0
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
            move(East)
            move(South)
            if visit_19():
                return True
    if dirty_20:
        move(North)
        visit_20()
        move(North)
        if visit_21():
            return True
    else:
        wish_20 = 0
        blocked_20_1 = False
        blocked_20_2 = False
        blocked_20_3 = False
        dirty_20 = False
        move(North)
        move(North)
        if visit_21():
            return True
    if dirty_23:
        move(North)
        move(North)
        visit_23()
        if dirty_22:
            move(South)
            visit_22()
            move(East)
            if visit_28():
                return True
        else:
            wish_22 = 0
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
            move(East)
            move(South)
            if visit_28():
                return True
    else:
        wish_23 = 0
        blocked_23_1 = False
        blocked_23_2 = False
        blocked_23_3 = False
        dirty_23 = False
        if dirty_22:
            move(North)
            visit_22()
            move(East)
            if visit_28():
                return True
        else:
            wish_22 = 0
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
            move(East)
            move(North)
            if visit_28():
                return True
    if dirty_31:
        move(East)
        move(South)
        visit_31()
        if dirty_27:
            move(West)
            visit_27()
            move(South)
            if visit_26():
                return True
        else:
            wish_27 = 0
            blocked_27_1 = False
            blocked_27_2 = False
            blocked_27_3 = False
            dirty_27 = False
            move(West)
            move(South)
            if visit_26():
                return True
    else:
        wish_31 = 0
        blocked_31_1 = False
        blocked_31_2 = False
        blocked_31_3 = False
        dirty_31 = False
        if dirty_27:
            move(South)
            visit_27()
            move(South)
            if visit_26():
                return True
        else:
            wish_27 = 0
            blocked_27_1 = False
            blocked_27_2 = False
            blocked_27_3 = False
            dirty_27 = False
            move(South)
            move(South)
            if visit_26():
                return True
    if dirty_30:
        move(East)
        visit_30()
        if dirty_29:
            move(South)
            visit_29()
            if dirty_25:
                move(West)
                visit_25()
                move(South)
                if visit_24():
                    return True
            else:
                wish_25 = 0
                blocked_25_1 = False
                blocked_25_2 = False
                blocked_25_3 = False
                dirty_25 = False
                move(West)
                move(South)
                if visit_24():
                    return True
        else:
            wish_29 = 0
            blocked_29_1 = False
            blocked_29_2 = False
            blocked_29_3 = False
            dirty_29 = False
            if dirty_25:
                move(West)
                move(South)
                visit_25()
                move(South)
                if visit_24():
                    return True
            else:
                wish_25 = 0
                blocked_25_1 = False
                blocked_25_2 = False
                blocked_25_3 = False
                dirty_25 = False
                move(West)
                move(South)
                move(South)
                if visit_24():
                    return True
    else:
        wish_30 = 0
        blocked_30_1 = False
        blocked_30_2 = False
        blocked_30_3 = False
        dirty_30 = False
        if dirty_29:
            move(East)
            move(South)
            visit_29()
            if dirty_25:
                move(West)
                visit_25()
                move(South)
                if visit_24():
                    return True
            else:
                wish_25 = 0
                blocked_25_1 = False
                blocked_25_2 = False
                blocked_25_3 = False
                dirty_25 = False
                move(West)
                move(South)
                if visit_24():
                    return True
        else:
            wish_29 = 0
            blocked_29_1 = False
            blocked_29_2 = False
            blocked_29_3 = False
            dirty_29 = False
            if dirty_25:
                move(South)
                visit_25()
                move(South)
                if visit_24():
                    return True
            else:
                wish_25 = 0
                blocked_25_1 = False
                blocked_25_2 = False
                blocked_25_3 = False
                dirty_25 = False
                move(South)
                move(South)
                if visit_24():
                    return True
    if dirty_18:
        move(West)
        visit_18()
        move(West)
        if visit_11():
            return True
    else:
        wish_18 = 0
        blocked_18_1 = False
        blocked_18_2 = False
        blocked_18_3 = False
        dirty_18 = False
        move(West)
        move(West)
        if visit_11():
            return True
    if dirty_5:
        move(West)
        visit_5()
        move(North)
        if visit_6():
            return True
    else:
        wish_5 = 0
        blocked_5_1 = False
        blocked_5_2 = False
        blocked_5_3 = False
        dirty_5 = False
        move(West)
        move(North)
        if visit_6():
            return True
    if dirty_2:
        move(West)
        visit_2()
        move(North)
        if visit_3():
            return True
    else:
        wish_2 = 0
        blocked_2_1 = False
        blocked_2_2 = False
        blocked_2_3 = False
        dirty_2 = False
        move(West)
        move(North)
        if visit_3():
            return True
    if dirty_4:
        move(North)
        visit_4()
        move(East)
        if visit_8():
            return True
    else:
        wish_4 = 0
        blocked_4_1 = False
        blocked_4_2 = False
        blocked_4_3 = False
        dirty_4 = False
        move(East)
        move(North)
        if visit_8():
            return True
    if dirty_9:
        move(North)
        visit_9()
        move(East)
        if visit_15():
            return True
    else:
        wish_9 = 0
        blocked_9_1 = False
        blocked_9_2 = False
        blocked_9_3 = False
        dirty_9 = False
        move(East)
        move(North)
        if visit_15():
            return True
    if dirty_14:
        move(South)
        visit_14()
        move(South)
    else:
        wish_14 = 0
        blocked_14_1 = False
        blocked_14_2 = False
        blocked_14_3 = False
        dirty_14 = False
        move(South)
        move(South)
    return False


def build_decode(x, y):
    x_3 = (x + (-5)) % 32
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
    y_3 = (y + (-5)) % 32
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
    p_0 = (x_3, y_8)
    p_1 = (x_4, y_7)
    p_2 = (x_4, y_8)
    p_3 = (x_4, y_9)
    p_4 = (x_5, y_6)
    p_5 = (x_5, y_7)
    p_6 = (x_5, y_8)
    p_7 = (x_5, y_9)
    p_8 = (x_5, y_10)
    p_9 = (x_6, y_5)
    p_10 = (x_6, y_6)
    p_11 = (x_6, y_7)
    p_12 = (x_6, y_8)
    p_13 = (x_6, y_9)
    p_14 = (x_6, y_10)
    p_15 = (x_6, y_11)
    p_16 = (x_7, y_4)
    p_17 = (x_7, y_5)
    p_18 = (x_7, y_6)
    p_19 = (x_7, y_7)
    p_20 = (x_7, y_8)
    p_21 = (x_7, y_9)
    p_22 = (x_7, y_10)
    p_23 = (x_7, y_11)
    p_24 = (x_7, y_12)
    p_25 = (x_8, y_3)
    p_26 = (x_8, y_4)
    p_27 = (x_8, y_5)
    p_28 = (x_8, y_6)
    p_29 = (x_8, y_7)
    p_30 = (x_8, y_8)
    p_31 = (x_8, y_9)
    p_32 = (x_8, y_10)
    p_33 = (x_8, y_11)
    p_34 = (x_8, y_12)
    p_35 = (x_8, y_13)
    p_36 = (x_9, y_4)
    p_37 = (x_9, y_5)
    p_38 = (x_9, y_6)
    p_39 = (x_9, y_7)
    p_40 = (x_9, y_8)
    p_41 = (x_9, y_9)
    p_42 = (x_9, y_10)
    p_43 = (x_9, y_11)
    p_44 = (x_9, y_12)
    p_45 = (x_10, y_3)
    p_46 = (x_10, y_4)
    p_47 = (x_10, y_5)
    p_48 = (x_10, y_6)
    p_49 = (x_10, y_7)
    p_50 = (x_10, y_8)
    p_51 = (x_10, y_9)
    p_52 = (x_10, y_10)
    p_53 = (x_10, y_11)
    p_54 = (x_10, y_12)
    p_55 = (x_10, y_13)
    p_56 = (x_11, y_4)
    p_57 = (x_11, y_5)
    p_58 = (x_11, y_6)
    p_59 = (x_11, y_7)
    p_60 = (x_11, y_8)
    p_61 = (x_11, y_9)
    p_62 = (x_11, y_10)
    p_63 = (x_11, y_11)
    p_64 = (x_11, y_12)
    p_65 = (x_12, y_5)
    p_66 = (x_12, y_6)
    p_67 = (x_12, y_7)
    p_68 = (x_12, y_8)
    p_69 = (x_12, y_9)
    p_70 = (x_12, y_10)
    p_71 = (x_12, y_11)
    p_72 = (x_13, y_6)
    p_73 = (x_13, y_8)
    p_74 = (x_13, y_10)
    return {
        (Entities.Grass, p_0): reject,
        (Entities.Bush, p_0): reject,
        (Entities.Carrot, p_0): reject,
        (Entities.Grass, p_1): reject,
        (Entities.Bush, p_1): reject,
        (Entities.Carrot, p_1): reject,
        (Entities.Grass, p_2): reject,
        (Entities.Bush, p_2): reject,
        (Entities.Carrot, p_2): reject,
        (Entities.Grass, p_3): cross_grass,
        (Entities.Bush, p_3): reject,
        (Entities.Carrot, p_3): reject,
        (Entities.Grass, p_4): reject,
        (Entities.Bush, p_4): reject,
        (Entities.Carrot, p_4): reject,
        (Entities.Grass, p_5): reject,
        (Entities.Bush, p_5): reject,
        (Entities.Carrot, p_5): reject,
        (Entities.Grass, p_6): reuse_grass,
        (Entities.Bush, p_6): reject,
        (Entities.Carrot, p_6): reject,
        (Entities.Grass, p_7): cross_grass,
        (Entities.Bush, p_7): reject,
        (Entities.Carrot, p_7): reject,
        (Entities.Grass, p_8): reject,
        (Entities.Bush, p_8): reject,
        (Entities.Carrot, p_8): reject,
        (Entities.Grass, p_9): cross_grass,
        (Entities.Bush, p_9): reject,
        (Entities.Carrot, p_9): reject,
        (Entities.Grass, p_10): reuse_grass,
        (Entities.Bush, p_10): reject,
        (Entities.Carrot, p_10): reject,
        (Entities.Grass, p_11): claim_2_1,
        (Entities.Bush, p_11): claim_2_2,
        (Entities.Carrot, p_11): claim_2_3,
        (Entities.Grass, p_12): claim_3_1,
        (Entities.Bush, p_12): claim_3_2,
        (Entities.Carrot, p_12): reject,
        (Entities.Grass, p_13): claim_4_1,
        (Entities.Bush, p_13): claim_4_2,
        (Entities.Carrot, p_13): claim_4_3,
        (Entities.Grass, p_14): reject,
        (Entities.Bush, p_14): reject,
        (Entities.Carrot, p_14): reject,
        (Entities.Grass, p_15): reject,
        (Entities.Bush, p_15): reject,
        (Entities.Carrot, p_15): reject,
        (Entities.Grass, p_16): reject,
        (Entities.Bush, p_16): reject,
        (Entities.Carrot, p_16): reject,
        (Entities.Grass, p_17): reject,
        (Entities.Bush, p_17): reject,
        (Entities.Carrot, p_17): reject,
        (Entities.Grass, p_18): claim_5_1,
        (Entities.Bush, p_18): claim_5_2,
        (Entities.Carrot, p_18): claim_5_3,
        (Entities.Grass, p_19): claim_6_1,
        (Entities.Bush, p_19): claim_6_2,
        (Entities.Carrot, p_19): reject,
        (Entities.Grass, p_20): claim_7_1,
        (Entities.Bush, p_20): claim_7_2,
        (Entities.Carrot, p_20): claim_7_3,
        (Entities.Grass, p_21): claim_8_1,
        (Entities.Bush, p_21): claim_8_2,
        (Entities.Carrot, p_21): reject,
        (Entities.Grass, p_22): claim_9_1,
        (Entities.Bush, p_22): claim_9_2,
        (Entities.Carrot, p_22): claim_9_3,
        (Entities.Grass, p_23): reject,
        (Entities.Bush, p_23): reject,
        (Entities.Carrot, p_23): reject,
        (Entities.Grass, p_24): reject,
        (Entities.Bush, p_24): reject,
        (Entities.Carrot, p_24): reject,
        (Entities.Grass, p_25): reject,
        (Entities.Bush, p_25): reject,
        (Entities.Carrot, p_25): reject,
        (Entities.Grass, p_26): reject,
        (Entities.Bush, p_26): reject,
        (Entities.Carrot, p_26): reject,
        (Entities.Grass, p_27): reuse_grass,
        (Entities.Bush, p_27): reject,
        (Entities.Carrot, p_27): reject,
        (Entities.Grass, p_28): claim_11_1,
        (Entities.Bush, p_28): claim_11_2,
        (Entities.Carrot, p_28): reject,
        (Entities.Grass, p_29): claim_12_1,
        (Entities.Bush, p_29): claim_12_2,
        (Entities.Carrot, p_29): claim_12_3,
        (Entities.Grass, p_30): claim_13_1,
        (Entities.Bush, p_30): claim_13_2,
        (Entities.Carrot, p_30): reject,
        (Entities.Grass, p_31): claim_14_1,
        (Entities.Bush, p_31): claim_14_2,
        (Entities.Carrot, p_31): claim_14_3,
        (Entities.Grass, p_32): claim_15_1,
        (Entities.Bush, p_32): claim_15_2,
        (Entities.Carrot, p_32): reject,
        (Entities.Grass, p_33): reuse_grass,
        (Entities.Bush, p_33): reject,
        (Entities.Carrot, p_33): reject,
        (Entities.Grass, p_34): cross_grass,
        (Entities.Bush, p_34): reject,
        (Entities.Carrot, p_34): reject,
        (Entities.Grass, p_35): reject,
        (Entities.Bush, p_35): reject,
        (Entities.Carrot, p_35): reject,
        (Entities.Grass, p_36): cross_grass,
        (Entities.Bush, p_36): reject,
        (Entities.Carrot, p_36): reject,
        (Entities.Grass, p_37): reuse_grass,
        (Entities.Bush, p_37): reject,
        (Entities.Carrot, p_37): reject,
        (Entities.Grass, p_38): claim_18_1,
        (Entities.Bush, p_38): claim_18_2,
        (Entities.Carrot, p_38): claim_18_3,
        (Entities.Grass, p_39): claim_19_1,
        (Entities.Bush, p_39): claim_19_2,
        (Entities.Carrot, p_39): reject,
        (Entities.Grass, p_40): claim_20_1,
        (Entities.Bush, p_40): claim_20_2,
        (Entities.Carrot, p_40): claim_20_3,
        (Entities.Grass, p_41): claim_21_1,
        (Entities.Bush, p_41): claim_21_2,
        (Entities.Carrot, p_41): reject,
        (Entities.Grass, p_42): claim_22_1,
        (Entities.Bush, p_42): claim_22_2,
        (Entities.Carrot, p_42): claim_22_3,
        (Entities.Grass, p_43): claim_23_1,
        (Entities.Bush, p_43): claim_23_2,
        (Entities.Carrot, p_43): claim_23_3,
        (Entities.Grass, p_44): reject,
        (Entities.Bush, p_44): reject,
        (Entities.Carrot, p_44): reject,
        (Entities.Grass, p_45): reject,
        (Entities.Bush, p_45): reject,
        (Entities.Carrot, p_45): reject,
        (Entities.Grass, p_46): reject,
        (Entities.Bush, p_46): reject,
        (Entities.Carrot, p_46): reject,
        (Entities.Grass, p_47): reject,
        (Entities.Bush, p_47): reject,
        (Entities.Carrot, p_47): reject,
        (Entities.Grass, p_48): claim_24_1,
        (Entities.Bush, p_48): claim_24_2,
        (Entities.Carrot, p_48): reject,
        (Entities.Grass, p_49): claim_25_1,
        (Entities.Bush, p_49): claim_25_2,
        (Entities.Carrot, p_49): claim_25_3,
        (Entities.Grass, p_50): claim_26_1,
        (Entities.Bush, p_50): claim_26_2,
        (Entities.Carrot, p_50): reject,
        (Entities.Grass, p_51): claim_27_1,
        (Entities.Bush, p_51): claim_27_2,
        (Entities.Carrot, p_51): claim_27_3,
        (Entities.Grass, p_52): claim_28_1,
        (Entities.Bush, p_52): claim_28_2,
        (Entities.Carrot, p_52): reject,
        (Entities.Grass, p_53): cross_grass,
        (Entities.Bush, p_53): reject,
        (Entities.Carrot, p_53): reject,
        (Entities.Grass, p_54): reject,
        (Entities.Bush, p_54): reject,
        (Entities.Carrot, p_54): reject,
        (Entities.Grass, p_55): reject,
        (Entities.Bush, p_55): reject,
        (Entities.Carrot, p_55): reject,
        (Entities.Grass, p_56): reject,
        (Entities.Bush, p_56): reject,
        (Entities.Carrot, p_56): reject,
        (Entities.Grass, p_57): reject,
        (Entities.Bush, p_57): reject,
        (Entities.Carrot, p_57): reject,
        (Entities.Grass, p_58): reject,
        (Entities.Bush, p_58): reject,
        (Entities.Carrot, p_58): reject,
        (Entities.Grass, p_59): claim_29_1,
        (Entities.Bush, p_59): claim_29_2,
        (Entities.Carrot, p_59): claim_29_3,
        (Entities.Grass, p_60): claim_30_1,
        (Entities.Bush, p_60): claim_30_2,
        (Entities.Carrot, p_60): claim_30_3,
        (Entities.Grass, p_61): claim_31_1,
        (Entities.Bush, p_61): claim_31_2,
        (Entities.Carrot, p_61): claim_31_3,
        (Entities.Grass, p_62): cross_grass,
        (Entities.Bush, p_62): reject,
        (Entities.Carrot, p_62): reject,
        (Entities.Grass, p_63): cross_grass,
        (Entities.Bush, p_63): reject,
        (Entities.Carrot, p_63): reject,
        (Entities.Grass, p_64): reject,
        (Entities.Bush, p_64): reject,
        (Entities.Carrot, p_64): reject,
        (Entities.Grass, p_65): reject,
        (Entities.Bush, p_65): reject,
        (Entities.Carrot, p_65): reject,
        (Entities.Grass, p_66): reject,
        (Entities.Bush, p_66): reject,
        (Entities.Carrot, p_66): reject,
        (Entities.Grass, p_67): cross_grass,
        (Entities.Bush, p_67): reject,
        (Entities.Carrot, p_67): reject,
        (Entities.Grass, p_68): cross_grass,
        (Entities.Bush, p_68): reject,
        (Entities.Carrot, p_68): reject,
        (Entities.Grass, p_69): reject,
        (Entities.Bush, p_69): reject,
        (Entities.Carrot, p_69): reject,
        (Entities.Grass, p_70): reject,
        (Entities.Bush, p_70): reject,
        (Entities.Carrot, p_70): reject,
        (Entities.Grass, p_71): reject,
        (Entities.Bush, p_71): reject,
        (Entities.Carrot, p_71): reject,
        (Entities.Grass, p_72): reject,
        (Entities.Bush, p_72): reject,
        (Entities.Carrot, p_72): reject,
        (Entities.Grass, p_73): reject,
        (Entities.Bush, p_73): reject,
        (Entities.Carrot, p_73): reject,
        (Entities.Grass, p_74): reject,
        (Entities.Bush, p_74): reject,
        (Entities.Carrot, p_74): reject,
    }


def visit_2():
    global wish_2
    global entity_2
    global blocked_2_1
    global blocked_2_2
    global blocked_2_3
    global soil_2
    global dirty_2
    c = wish_2
    wish_2 = 0
    blocked_2_1 = False
    blocked_2_2 = False
    blocked_2_3 = False
    dirty_2 = False
    e = entity_2
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_2:
                till()
                soil_2 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_2 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_2:
        till()
        soil_2 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_2 = c


def visit_3():
    global wish_3
    global entity_3
    global blocked_3_1
    global blocked_3_2
    global growing_3
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_3
    e = entity_3
    if growing_3:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_3 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_3 = 0
        blocked_3_1 = False
        blocked_3_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_3 = c
        growing_3 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_3 = accepted
    entity_3 = 1
    return False


def visit_4():
    global wish_4
    global entity_4
    global blocked_4_1
    global blocked_4_2
    global blocked_4_3
    global soil_4
    global dirty_4
    c = wish_4
    wish_4 = 0
    blocked_4_1 = False
    blocked_4_2 = False
    blocked_4_3 = False
    dirty_4 = False
    e = entity_4
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_4:
                till()
                soil_4 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_4 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_4:
        till()
        soil_4 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_4 = c


def visit_5():
    global wish_5
    global entity_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global soil_5
    global dirty_5
    c = wish_5
    wish_5 = 0
    blocked_5_1 = False
    blocked_5_2 = False
    blocked_5_3 = False
    dirty_5 = False
    e = entity_5
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_5:
                till()
                soil_5 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_5 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_5:
        till()
        soil_5 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_5 = c


def visit_6():
    global wish_6
    global entity_6
    global blocked_6_1
    global blocked_6_2
    global growing_6
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_6
    e = entity_6
    if growing_6:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_6 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_6 = 0
        blocked_6_1 = False
        blocked_6_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_6 = c
        growing_6 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_6 = accepted
    entity_6 = 1
    return False


def visit_7():
    global wish_7
    global entity_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global soil_7
    global dirty_7
    c = wish_7
    wish_7 = 0
    blocked_7_1 = False
    blocked_7_2 = False
    blocked_7_3 = False
    dirty_7 = False
    e = entity_7
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_7:
                till()
                soil_7 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_7 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_7:
        till()
        soil_7 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_7 = c


def visit_8():
    global wish_8
    global entity_8
    global blocked_8_1
    global blocked_8_2
    global growing_8
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_8
    e = entity_8
    if growing_8:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_8 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_8 = 0
        blocked_8_1 = False
        blocked_8_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_8 = c
        growing_8 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_8 = accepted
    entity_8 = 1
    return False


def visit_9():
    global wish_9
    global entity_9
    global blocked_9_1
    global blocked_9_2
    global blocked_9_3
    global soil_9
    global dirty_9
    c = wish_9
    wish_9 = 0
    blocked_9_1 = False
    blocked_9_2 = False
    blocked_9_3 = False
    dirty_9 = False
    e = entity_9
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_9:
                till()
                soil_9 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_9 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_9:
        till()
        soil_9 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_9 = c


def visit_11():
    global wish_11
    global entity_11
    global blocked_11_1
    global blocked_11_2
    global growing_11
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_11
    e = entity_11
    if growing_11:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_11 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_11 = 0
        blocked_11_1 = False
        blocked_11_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_11 = c
        growing_11 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_11 = accepted
    entity_11 = 1
    return False


def visit_12():
    global wish_12
    global entity_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global soil_12
    global dirty_12
    c = wish_12
    wish_12 = 0
    blocked_12_1 = False
    blocked_12_2 = False
    blocked_12_3 = False
    dirty_12 = False
    e = entity_12
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_12:
                till()
                soil_12 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_12 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_12:
        till()
        soil_12 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_12 = c


def visit_13():
    global wish_13
    global entity_13
    global blocked_13_1
    global blocked_13_2
    global growing_13
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_13
    e = entity_13
    if growing_13:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_13 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_13 = 0
        blocked_13_1 = False
        blocked_13_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_13 = c
        growing_13 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_13 = accepted
    entity_13 = 1
    return False


def visit_14():
    global wish_14
    global entity_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global soil_14
    global dirty_14
    c = wish_14
    wish_14 = 0
    blocked_14_1 = False
    blocked_14_2 = False
    blocked_14_3 = False
    dirty_14 = False
    e = entity_14
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_14:
                till()
                soil_14 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_14 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_14:
        till()
        soil_14 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_14 = c


def visit_15():
    global wish_15
    global entity_15
    global blocked_15_1
    global blocked_15_2
    global growing_15
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_15
    e = entity_15
    if growing_15:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_15 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_15 = 0
        blocked_15_1 = False
        blocked_15_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_15 = c
        growing_15 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_15 = accepted
    entity_15 = 1
    return False


def visit_18():
    global wish_18
    global entity_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global soil_18
    global dirty_18
    c = wish_18
    wish_18 = 0
    blocked_18_1 = False
    blocked_18_2 = False
    blocked_18_3 = False
    dirty_18 = False
    e = entity_18
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_18:
                till()
                soil_18 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_18 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_18:
        till()
        soil_18 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_18 = c


def visit_19():
    global wish_19
    global entity_19
    global blocked_19_1
    global blocked_19_2
    global growing_19
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_19
    e = entity_19
    if growing_19:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_19 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_19 = 0
        blocked_19_1 = False
        blocked_19_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_19 = c
        growing_19 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_19 = accepted
    entity_19 = 1
    return False


def visit_20():
    global wish_20
    global entity_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global soil_20
    global dirty_20
    c = wish_20
    wish_20 = 0
    blocked_20_1 = False
    blocked_20_2 = False
    blocked_20_3 = False
    dirty_20 = False
    e = entity_20
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_20:
                till()
                soil_20 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_20 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_20:
        till()
        soil_20 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_20 = c


def visit_21():
    global wish_21
    global entity_21
    global blocked_21_1
    global blocked_21_2
    global growing_21
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_21
    e = entity_21
    if growing_21:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_21 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_21 = 0
        blocked_21_1 = False
        blocked_21_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_21 = c
        growing_21 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_21 = accepted
    entity_21 = 1
    return False


def visit_22():
    global wish_22
    global entity_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global soil_22
    global dirty_22
    c = wish_22
    wish_22 = 0
    blocked_22_1 = False
    blocked_22_2 = False
    blocked_22_3 = False
    dirty_22 = False
    e = entity_22
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_22:
                till()
                soil_22 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_22 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_22:
        till()
        soil_22 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_22 = c


def visit_23():
    global wish_23
    global entity_23
    global blocked_23_1
    global blocked_23_2
    global blocked_23_3
    global soil_23
    global dirty_23
    c = wish_23
    wish_23 = 0
    blocked_23_1 = False
    blocked_23_2 = False
    blocked_23_3 = False
    dirty_23 = False
    e = entity_23
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_23:
                till()
                soil_23 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_23 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_23:
        till()
        soil_23 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_23 = c


def visit_24():
    global wish_24
    global entity_24
    global blocked_24_1
    global blocked_24_2
    global growing_24
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_24
    e = entity_24
    if growing_24:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_24 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_24 = 0
        blocked_24_1 = False
        blocked_24_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_24 = c
        growing_24 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_24 = accepted
    entity_24 = 1
    return False


def visit_25():
    global wish_25
    global entity_25
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global soil_25
    global dirty_25
    c = wish_25
    wish_25 = 0
    blocked_25_1 = False
    blocked_25_2 = False
    blocked_25_3 = False
    dirty_25 = False
    e = entity_25
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_25:
                till()
                soil_25 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_25 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_25:
        till()
        soil_25 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_25 = c


def visit_26():
    global wish_26
    global entity_26
    global blocked_26_1
    global blocked_26_2
    global growing_26
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_26
    e = entity_26
    if growing_26:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_26 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_26 = 0
        blocked_26_1 = False
        blocked_26_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_26 = c
        growing_26 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_26 = accepted
    entity_26 = 1
    return False


def visit_27():
    global wish_27
    global entity_27
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global soil_27
    global dirty_27
    c = wish_27
    wish_27 = 0
    blocked_27_1 = False
    blocked_27_2 = False
    blocked_27_3 = False
    dirty_27 = False
    e = entity_27
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_27:
                till()
                soil_27 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_27 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_27:
        till()
        soil_27 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_27 = c


def visit_28():
    global wish_28
    global entity_28
    global blocked_28_1
    global blocked_28_2
    global growing_28
    if checking and num_items(Items.Wood) >= 10000000000:
        return True
    c = wish_28
    e = entity_28
    if growing_28:
        if not can_harvest():
            hydrate(get_water(), True)
            while not can_harvest():
                pass
        if growing_28 == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 49152 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_28 = 0
        blocked_28_1 = False
        blocked_28_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_28 = c
        growing_28 = 0
        return False
    water = get_water()
    if water < 0.75:
        hydrate(water, False)
    plant(Entities.Tree)
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽树苗
        plant(Entities.Tree)
        accepted = decode[get_companion()]()
    growing_28 = accepted
    entity_28 = 1
    return False


def visit_29():
    global wish_29
    global entity_29
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global soil_29
    global dirty_29
    c = wish_29
    wish_29 = 0
    blocked_29_1 = False
    blocked_29_2 = False
    blocked_29_3 = False
    dirty_29 = False
    e = entity_29
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_29:
                till()
                soil_29 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_29 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_29:
        till()
        soil_29 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_29 = c


def visit_30():
    global wish_30
    global entity_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    global soil_30
    global dirty_30
    c = wish_30
    wish_30 = 0
    blocked_30_1 = False
    blocked_30_2 = False
    blocked_30_3 = False
    dirty_30 = False
    e = entity_30
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_30:
                till()
                soil_30 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_30 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_30:
        till()
        soil_30 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_30 = c


def visit_31():
    global wish_31
    global entity_31
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global soil_31
    global dirty_31
    c = wish_31
    wish_31 = 0
    blocked_31_1 = False
    blocked_31_2 = False
    blocked_31_3 = False
    dirty_31 = False
    e = entity_31
    if c == 3:
        if num_items(Items.Hay) >= carrot_hay_reserve and num_items(Items.Wood) >= carrot_wood_reserve:
            if not soil_31:
                till()
                soil_31 = True
            elif e:
                harvest()
            plant(Entities.Carrot)
            entity_31 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_31:
        till()
        soil_31 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(Entities.Bush)
    entity_31 = c


def claim_2_1():
    global wish_2
    global blocked_2_2
    global blocked_2_3
    global dirty_2
    if blocked_2_1:
        return 0
    wish_2 = 1
    dirty_2 = entity_2 != 1
    blocked_2_2 = True
    blocked_2_3 = True
    return 1


def claim_2_2():
    global wish_2
    global blocked_2_1
    global blocked_2_3
    global dirty_2
    if blocked_2_2:
        return 0
    wish_2 = 2
    dirty_2 = entity_2 != 2
    blocked_2_1 = True
    blocked_2_3 = True
    return 1


def claim_2_3():
    global wish_2
    global blocked_2_1
    global blocked_2_2
    global dirty_2
    if blocked_2_3:
        return 0
    wish_2 = 3
    dirty_2 = entity_2 != 3
    blocked_2_1 = True
    blocked_2_2 = True
    return 1


def claim_3_1():
    global wish_3
    global blocked_3_2
    if blocked_3_1:
        return 0
    wish_3 = 1
    blocked_3_2 = True
    return 1


def claim_3_2():
    global wish_3
    global blocked_3_1
    if blocked_3_2:
        return 0
    wish_3 = 2
    blocked_3_1 = True
    return 1


def claim_4_1():
    global wish_4
    global blocked_4_2
    global blocked_4_3
    global dirty_4
    if blocked_4_1:
        return 0
    wish_4 = 1
    dirty_4 = entity_4 != 1
    blocked_4_2 = True
    blocked_4_3 = True
    return 1


def claim_4_2():
    global wish_4
    global blocked_4_1
    global blocked_4_3
    global dirty_4
    if blocked_4_2:
        return 0
    wish_4 = 2
    dirty_4 = entity_4 != 2
    blocked_4_1 = True
    blocked_4_3 = True
    return 1


def claim_4_3():
    global wish_4
    global blocked_4_1
    global blocked_4_2
    global dirty_4
    if blocked_4_3:
        return 0
    wish_4 = 3
    dirty_4 = entity_4 != 3
    blocked_4_1 = True
    blocked_4_2 = True
    return 1


def claim_5_1():
    global wish_5
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    if blocked_5_1:
        return 0
    wish_5 = 1
    dirty_5 = entity_5 != 1
    blocked_5_2 = True
    blocked_5_3 = True
    return 1


def claim_5_2():
    global wish_5
    global blocked_5_1
    global blocked_5_3
    global dirty_5
    if blocked_5_2:
        return 0
    wish_5 = 2
    dirty_5 = entity_5 != 2
    blocked_5_1 = True
    blocked_5_3 = True
    return 1


def claim_5_3():
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global dirty_5
    if blocked_5_3:
        return 0
    wish_5 = 3
    dirty_5 = entity_5 != 3
    blocked_5_1 = True
    blocked_5_2 = True
    return 1


def claim_6_1():
    global wish_6
    global blocked_6_2
    if blocked_6_1:
        return 0
    wish_6 = 1
    blocked_6_2 = True
    return 1


def claim_6_2():
    global wish_6
    global blocked_6_1
    if blocked_6_2:
        return 0
    wish_6 = 2
    blocked_6_1 = True
    return 1


def claim_7_1():
    global wish_7
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    if blocked_7_1:
        return 0
    wish_7 = 1
    dirty_7 = entity_7 != 1
    blocked_7_2 = True
    blocked_7_3 = True
    return 1


def claim_7_2():
    global wish_7
    global blocked_7_1
    global blocked_7_3
    global dirty_7
    if blocked_7_2:
        return 0
    wish_7 = 2
    dirty_7 = entity_7 != 2
    blocked_7_1 = True
    blocked_7_3 = True
    return 1


def claim_7_3():
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global dirty_7
    if blocked_7_3:
        return 0
    wish_7 = 3
    dirty_7 = entity_7 != 3
    blocked_7_1 = True
    blocked_7_2 = True
    return 1


def claim_8_1():
    global wish_8
    global blocked_8_2
    if blocked_8_1:
        return 0
    wish_8 = 1
    blocked_8_2 = True
    return 1


def claim_8_2():
    global wish_8
    global blocked_8_1
    if blocked_8_2:
        return 0
    wish_8 = 2
    blocked_8_1 = True
    return 1


def claim_9_1():
    global wish_9
    global blocked_9_2
    global blocked_9_3
    global dirty_9
    if blocked_9_1:
        return 0
    wish_9 = 1
    dirty_9 = entity_9 != 1
    blocked_9_2 = True
    blocked_9_3 = True
    return 1


def claim_9_2():
    global wish_9
    global blocked_9_1
    global blocked_9_3
    global dirty_9
    if blocked_9_2:
        return 0
    wish_9 = 2
    dirty_9 = entity_9 != 2
    blocked_9_1 = True
    blocked_9_3 = True
    return 1


def claim_9_3():
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global dirty_9
    if blocked_9_3:
        return 0
    wish_9 = 3
    dirty_9 = entity_9 != 3
    blocked_9_1 = True
    blocked_9_2 = True
    return 1


def claim_11_1():
    global wish_11
    global blocked_11_2
    if blocked_11_1:
        return 0
    wish_11 = 1
    blocked_11_2 = True
    return 1


def claim_11_2():
    global wish_11
    global blocked_11_1
    if blocked_11_2:
        return 0
    wish_11 = 2
    blocked_11_1 = True
    return 1


def claim_12_1():
    global wish_12
    global blocked_12_2
    global blocked_12_3
    global dirty_12
    if blocked_12_1:
        return 0
    wish_12 = 1
    dirty_12 = entity_12 != 1
    blocked_12_2 = True
    blocked_12_3 = True
    return 1


def claim_12_2():
    global wish_12
    global blocked_12_1
    global blocked_12_3
    global dirty_12
    if blocked_12_2:
        return 0
    wish_12 = 2
    dirty_12 = entity_12 != 2
    blocked_12_1 = True
    blocked_12_3 = True
    return 1


def claim_12_3():
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global dirty_12
    if blocked_12_3:
        return 0
    wish_12 = 3
    dirty_12 = entity_12 != 3
    blocked_12_1 = True
    blocked_12_2 = True
    return 1


def claim_13_1():
    global wish_13
    global blocked_13_2
    if blocked_13_1:
        return 0
    wish_13 = 1
    blocked_13_2 = True
    return 1


def claim_13_2():
    global wish_13
    global blocked_13_1
    if blocked_13_2:
        return 0
    wish_13 = 2
    blocked_13_1 = True
    return 1


def claim_14_1():
    global wish_14
    global blocked_14_2
    global blocked_14_3
    global dirty_14
    if blocked_14_1:
        return 0
    wish_14 = 1
    dirty_14 = entity_14 != 1
    blocked_14_2 = True
    blocked_14_3 = True
    return 1


def claim_14_2():
    global wish_14
    global blocked_14_1
    global blocked_14_3
    global dirty_14
    if blocked_14_2:
        return 0
    wish_14 = 2
    dirty_14 = entity_14 != 2
    blocked_14_1 = True
    blocked_14_3 = True
    return 1


def claim_14_3():
    global wish_14
    global blocked_14_1
    global blocked_14_2
    global dirty_14
    if blocked_14_3:
        return 0
    wish_14 = 3
    dirty_14 = entity_14 != 3
    blocked_14_1 = True
    blocked_14_2 = True
    return 1


def claim_15_1():
    global wish_15
    global blocked_15_2
    if blocked_15_1:
        return 0
    wish_15 = 1
    blocked_15_2 = True
    return 1


def claim_15_2():
    global wish_15
    global blocked_15_1
    if blocked_15_2:
        return 0
    wish_15 = 2
    blocked_15_1 = True
    return 1


def claim_18_1():
    global wish_18
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    if blocked_18_1:
        return 0
    wish_18 = 1
    dirty_18 = entity_18 != 1
    blocked_18_2 = True
    blocked_18_3 = True
    return 1


def claim_18_2():
    global wish_18
    global blocked_18_1
    global blocked_18_3
    global dirty_18
    if blocked_18_2:
        return 0
    wish_18 = 2
    dirty_18 = entity_18 != 2
    blocked_18_1 = True
    blocked_18_3 = True
    return 1


def claim_18_3():
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global dirty_18
    if blocked_18_3:
        return 0
    wish_18 = 3
    dirty_18 = entity_18 != 3
    blocked_18_1 = True
    blocked_18_2 = True
    return 1


def claim_19_1():
    global wish_19
    global blocked_19_2
    if blocked_19_1:
        return 0
    wish_19 = 1
    blocked_19_2 = True
    return 1


def claim_19_2():
    global wish_19
    global blocked_19_1
    if blocked_19_2:
        return 0
    wish_19 = 2
    blocked_19_1 = True
    return 1


def claim_20_1():
    global wish_20
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    if blocked_20_1:
        return 0
    wish_20 = 1
    dirty_20 = entity_20 != 1
    blocked_20_2 = True
    blocked_20_3 = True
    return 1


def claim_20_2():
    global wish_20
    global blocked_20_1
    global blocked_20_3
    global dirty_20
    if blocked_20_2:
        return 0
    wish_20 = 2
    dirty_20 = entity_20 != 2
    blocked_20_1 = True
    blocked_20_3 = True
    return 1


def claim_20_3():
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global dirty_20
    if blocked_20_3:
        return 0
    wish_20 = 3
    dirty_20 = entity_20 != 3
    blocked_20_1 = True
    blocked_20_2 = True
    return 1


def claim_21_1():
    global wish_21
    global blocked_21_2
    if blocked_21_1:
        return 0
    wish_21 = 1
    blocked_21_2 = True
    return 1


def claim_21_2():
    global wish_21
    global blocked_21_1
    if blocked_21_2:
        return 0
    wish_21 = 2
    blocked_21_1 = True
    return 1


def claim_22_1():
    global wish_22
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    if blocked_22_1:
        return 0
    wish_22 = 1
    dirty_22 = entity_22 != 1
    blocked_22_2 = True
    blocked_22_3 = True
    return 1


def claim_22_2():
    global wish_22
    global blocked_22_1
    global blocked_22_3
    global dirty_22
    if blocked_22_2:
        return 0
    wish_22 = 2
    dirty_22 = entity_22 != 2
    blocked_22_1 = True
    blocked_22_3 = True
    return 1


def claim_22_3():
    global wish_22
    global blocked_22_1
    global blocked_22_2
    global dirty_22
    if blocked_22_3:
        return 0
    wish_22 = 3
    dirty_22 = entity_22 != 3
    blocked_22_1 = True
    blocked_22_2 = True
    return 1


def claim_23_1():
    global wish_23
    global blocked_23_2
    global blocked_23_3
    global dirty_23
    if blocked_23_1:
        return 0
    wish_23 = 1
    dirty_23 = entity_23 != 1
    blocked_23_2 = True
    blocked_23_3 = True
    return 1


def claim_23_2():
    global wish_23
    global blocked_23_1
    global blocked_23_3
    global dirty_23
    if blocked_23_2:
        return 0
    wish_23 = 2
    dirty_23 = entity_23 != 2
    blocked_23_1 = True
    blocked_23_3 = True
    return 1


def claim_23_3():
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global dirty_23
    if blocked_23_3:
        return 0
    wish_23 = 3
    dirty_23 = entity_23 != 3
    blocked_23_1 = True
    blocked_23_2 = True
    return 1


def claim_24_1():
    global wish_24
    global blocked_24_2
    if blocked_24_1:
        return 0
    wish_24 = 1
    blocked_24_2 = True
    return 1


def claim_24_2():
    global wish_24
    global blocked_24_1
    if blocked_24_2:
        return 0
    wish_24 = 2
    blocked_24_1 = True
    return 1


def claim_25_1():
    global wish_25
    global blocked_25_2
    global blocked_25_3
    global dirty_25
    if blocked_25_1:
        return 0
    wish_25 = 1
    dirty_25 = entity_25 != 1
    blocked_25_2 = True
    blocked_25_3 = True
    return 1


def claim_25_2():
    global wish_25
    global blocked_25_1
    global blocked_25_3
    global dirty_25
    if blocked_25_2:
        return 0
    wish_25 = 2
    dirty_25 = entity_25 != 2
    blocked_25_1 = True
    blocked_25_3 = True
    return 1


def claim_25_3():
    global wish_25
    global blocked_25_1
    global blocked_25_2
    global dirty_25
    if blocked_25_3:
        return 0
    wish_25 = 3
    dirty_25 = entity_25 != 3
    blocked_25_1 = True
    blocked_25_2 = True
    return 1


def claim_26_1():
    global wish_26
    global blocked_26_2
    if blocked_26_1:
        return 0
    wish_26 = 1
    blocked_26_2 = True
    return 1


def claim_26_2():
    global wish_26
    global blocked_26_1
    if blocked_26_2:
        return 0
    wish_26 = 2
    blocked_26_1 = True
    return 1


def claim_27_1():
    global wish_27
    global blocked_27_2
    global blocked_27_3
    global dirty_27
    if blocked_27_1:
        return 0
    wish_27 = 1
    dirty_27 = entity_27 != 1
    blocked_27_2 = True
    blocked_27_3 = True
    return 1


def claim_27_2():
    global wish_27
    global blocked_27_1
    global blocked_27_3
    global dirty_27
    if blocked_27_2:
        return 0
    wish_27 = 2
    dirty_27 = entity_27 != 2
    blocked_27_1 = True
    blocked_27_3 = True
    return 1


def claim_27_3():
    global wish_27
    global blocked_27_1
    global blocked_27_2
    global dirty_27
    if blocked_27_3:
        return 0
    wish_27 = 3
    dirty_27 = entity_27 != 3
    blocked_27_1 = True
    blocked_27_2 = True
    return 1


def claim_28_1():
    global wish_28
    global blocked_28_2
    if blocked_28_1:
        return 0
    wish_28 = 1
    blocked_28_2 = True
    return 1


def claim_28_2():
    global wish_28
    global blocked_28_1
    if blocked_28_2:
        return 0
    wish_28 = 2
    blocked_28_1 = True
    return 1


def claim_29_1():
    global wish_29
    global blocked_29_2
    global blocked_29_3
    global dirty_29
    if blocked_29_1:
        return 0
    wish_29 = 1
    dirty_29 = entity_29 != 1
    blocked_29_2 = True
    blocked_29_3 = True
    return 1


def claim_29_2():
    global wish_29
    global blocked_29_1
    global blocked_29_3
    global dirty_29
    if blocked_29_2:
        return 0
    wish_29 = 2
    dirty_29 = entity_29 != 2
    blocked_29_1 = True
    blocked_29_3 = True
    return 1


def claim_29_3():
    global wish_29
    global blocked_29_1
    global blocked_29_2
    global dirty_29
    if blocked_29_3:
        return 0
    wish_29 = 3
    dirty_29 = entity_29 != 3
    blocked_29_1 = True
    blocked_29_2 = True
    return 1


def claim_30_1():
    global wish_30
    global blocked_30_2
    global blocked_30_3
    global dirty_30
    if blocked_30_1:
        return 0
    wish_30 = 1
    dirty_30 = entity_30 != 1
    blocked_30_2 = True
    blocked_30_3 = True
    return 1


def claim_30_2():
    global wish_30
    global blocked_30_1
    global blocked_30_3
    global dirty_30
    if blocked_30_2:
        return 0
    wish_30 = 2
    dirty_30 = entity_30 != 2
    blocked_30_1 = True
    blocked_30_3 = True
    return 1


def claim_30_3():
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global dirty_30
    if blocked_30_3:
        return 0
    wish_30 = 3
    dirty_30 = entity_30 != 3
    blocked_30_1 = True
    blocked_30_2 = True
    return 1


def claim_31_1():
    global wish_31
    global blocked_31_2
    global blocked_31_3
    global dirty_31
    if blocked_31_1:
        return 0
    wish_31 = 1
    dirty_31 = entity_31 != 1
    blocked_31_2 = True
    blocked_31_3 = True
    return 1


def claim_31_2():
    global wish_31
    global blocked_31_1
    global blocked_31_3
    global dirty_31
    if blocked_31_2:
        return 0
    wish_31 = 2
    dirty_31 = entity_31 != 2
    blocked_31_1 = True
    blocked_31_3 = True
    return 1


def claim_31_3():
    global wish_31
    global blocked_31_1
    global blocked_31_2
    global dirty_31
    if blocked_31_3:
        return 0
    wish_31 = 3
    dirty_31 = entity_31 != 3
    blocked_31_1 = True
    blocked_31_2 = True
    return 1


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
entity_2 = 1
wish_2 = 0
blocked_2_1 = False
blocked_2_2 = False
blocked_2_3 = False
dirty_2 = False
soil_2 = False
entity_3 = 1
wish_3 = 0
blocked_3_1 = False
blocked_3_2 = False
growing_3 = 0
entity_4 = 1
wish_4 = 0
blocked_4_1 = False
blocked_4_2 = False
blocked_4_3 = False
dirty_4 = False
soil_4 = False
entity_5 = 1
wish_5 = 0
blocked_5_1 = False
blocked_5_2 = False
blocked_5_3 = False
dirty_5 = False
soil_5 = False
entity_6 = 1
wish_6 = 0
blocked_6_1 = False
blocked_6_2 = False
growing_6 = 0
entity_7 = 1
wish_7 = 0
blocked_7_1 = False
blocked_7_2 = False
blocked_7_3 = False
dirty_7 = False
soil_7 = False
entity_8 = 1
wish_8 = 0
blocked_8_1 = False
blocked_8_2 = False
growing_8 = 0
entity_9 = 1
wish_9 = 0
blocked_9_1 = False
blocked_9_2 = False
blocked_9_3 = False
dirty_9 = False
soil_9 = False
entity_11 = 1
wish_11 = 0
blocked_11_1 = False
blocked_11_2 = False
growing_11 = 0
entity_12 = 1
wish_12 = 0
blocked_12_1 = False
blocked_12_2 = False
blocked_12_3 = False
dirty_12 = False
soil_12 = False
entity_13 = 1
wish_13 = 0
blocked_13_1 = False
blocked_13_2 = False
growing_13 = 0
entity_14 = 1
wish_14 = 0
blocked_14_1 = False
blocked_14_2 = False
blocked_14_3 = False
dirty_14 = False
soil_14 = False
entity_15 = 1
wish_15 = 0
blocked_15_1 = False
blocked_15_2 = False
growing_15 = 0
entity_18 = 1
wish_18 = 0
blocked_18_1 = False
blocked_18_2 = False
blocked_18_3 = False
dirty_18 = False
soil_18 = False
entity_19 = 1
wish_19 = 0
blocked_19_1 = False
blocked_19_2 = False
growing_19 = 0
entity_20 = 1
wish_20 = 0
blocked_20_1 = False
blocked_20_2 = False
blocked_20_3 = False
dirty_20 = False
soil_20 = False
entity_21 = 1
wish_21 = 0
blocked_21_1 = False
blocked_21_2 = False
growing_21 = 0
entity_22 = 1
wish_22 = 0
blocked_22_1 = False
blocked_22_2 = False
blocked_22_3 = False
dirty_22 = False
soil_22 = False
entity_23 = 1
wish_23 = 0
blocked_23_1 = False
blocked_23_2 = False
blocked_23_3 = False
dirty_23 = False
soil_23 = False
entity_24 = 1
wish_24 = 0
blocked_24_1 = False
blocked_24_2 = False
growing_24 = 0
entity_25 = 1
wish_25 = 0
blocked_25_1 = False
blocked_25_2 = False
blocked_25_3 = False
dirty_25 = False
soil_25 = False
entity_26 = 1
wish_26 = 0
blocked_26_1 = False
blocked_26_2 = False
growing_26 = 0
entity_27 = 1
wish_27 = 0
blocked_27_1 = False
blocked_27_2 = False
blocked_27_3 = False
dirty_27 = False
soil_27 = False
entity_28 = 1
wish_28 = 0
blocked_28_1 = False
blocked_28_2 = False
growing_28 = 0
entity_29 = 1
wish_29 = 0
blocked_29_1 = False
blocked_29_2 = False
blocked_29_3 = False
dirty_29 = False
soil_29 = False
entity_30 = 1
wish_30 = 0
blocked_30_1 = False
blocked_30_2 = False
blocked_30_3 = False
dirty_30 = False
soil_30 = False
entity_31 = 1
wish_31 = 0
blocked_31_1 = False
blocked_31_2 = False
blocked_31_3 = False
dirty_31 = False
soil_31 = False


if __name__ == "__main__":
    lb_wood()
