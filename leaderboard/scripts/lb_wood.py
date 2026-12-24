from __builtins__ import *
# 完整轮时间：3:23.629（2026-12-24 G4_SL0_FL62 Rust 随机 40 轮均值，较 v18 省 -0.523s；Dev20 -0.418s 16/20 胜；Holdout20 -0.695s 18/20 胜；C# 4 种子 -0.516s 4/4 胜，0 失败 0 警告）。
# 生成自：leaderboard/research/lb_wood/wood_multi_gen.py
# 生成配置：leaderboard/research/lb_wood/lb_wood.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


TREE = Entities.Tree
GRASS = Entities.Grass
BUSH = Entities.Bush
CARROT = Entities.Carrot
WATER = Items.Water
WOOD = Items.Wood
HAY = Items.Hay
FERT = Items.Fertilizer
WEIRD = Items.Weird_Substance


def lb_wood():
    global carrot_hay_reserve
    global carrot_wood_reserve
    cost = get_cost(CARROT)
    carrot_hay_reserve = cost[HAY] * 32
    carrot_wood_reserve = cost[WOOD] * 32
    launch(32)


def launch(r):
    lo = r // 64
    hi = r % 64
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        spawn_drone(launch, mid * 64 + hi)
        hi = mid
    for direction in APPROACH[lo]:
        move(direction)
    x, y = ORIGINS[lo]
    produce(x, y, lo)


def produce(x, y, owner):
    warmup(build_warm_decode(x, y), x, y, owner)
    for _ in range(10):
        sweep_ramp()
    sweep_fast(62)
    while not sweep_end():
        continue


def hydrate_ramp(water):
    stock = num_items(WATER)
    if stock < 10:
        if stock >= 6 and water < 0.25:
            use_item(WATER, 1)
            return water + 0.25
    elif stock < 18:
        if water < 0.50:
            use_item(WATER, 1)
            return water + 0.25
    elif stock < 32:
        if water < 0.75:
            use_item(WATER, 1)
            return water + 0.25
    elif stock < 32:
        use_item(WATER, 1)
        return water + 0.25
    else:
        if water < 0.15:
            use_item(WATER, 4)
            return 1.0
        elif water < 0.4:
            use_item(WATER, 3)
            return 1.0
        elif water < 0.65:
            use_item(WATER, 2)
            return 1.0
        else:
            use_item(WATER, 1)
            return 1.0
    return water


def hydrate_steady(water):
    stock = num_items(WATER)
    if stock >= 32:
        if water < 0.15:
            use_item(WATER, 4)
        elif water < 0.4:
            use_item(WATER, 3)
        elif water < 0.65:
            use_item(WATER, 2)
        else:
            use_item(WATER, 1)
    elif stock >= 18:
        if water < 0.75:
            use_item(WATER, 1)
    elif stock >= 10:
        if water < 0.50:
            use_item(WATER, 1)
    elif stock >= 6 and water < 0.25:
        use_item(WATER, 1)


def reject():
    return 0


def reuse_grass():
    return 1


def sweep_ramp():
    global swish_0
    global sblk_0_1
    global sblk_0_2
    global sblk_0_3
    global sdir_0
    global swish_1
    global sblk_1_1
    global sblk_1_2
    global sblk_1_3
    global sdir_1
    global swish_2
    global sblk_2_1
    global sblk_2_2
    global sblk_2_3
    global sdir_2
    global swish_3
    global sblk_3_1
    global sblk_3_2
    global sblk_3_3
    global sdir_3
    global swish_4
    global sblk_4_1
    global sblk_4_2
    global sblk_4_3
    global swish_5
    global sblk_5_1
    global sblk_5_2
    global sblk_5_3
    global swish_6
    global sblk_6_1
    global sblk_6_2
    global sblk_6_3
    global sdir_6
    global swish_7
    global sblk_7_1
    global sblk_7_2
    global sblk_7_3
    global swish_8
    global sblk_8_1
    global sblk_8_2
    global sblk_8_3
    global swish_9
    global sblk_9_1
    global sblk_9_2
    global sblk_9_3
    global swish_10
    global sblk_10_1
    global sblk_10_2
    global sblk_10_3
    global swish_11
    global sblk_11_1
    global sblk_11_2
    global sblk_11_3
    global sdir_11
    global swish_12
    global sblk_12_1
    global sblk_12_2
    global sblk_12_3
    global swish_13
    global sblk_13_1
    global sblk_13_2
    global sblk_13_3
    global swish_14
    global sblk_14_1
    global sblk_14_2
    global sblk_14_3
    global swish_15
    global sblk_15_1
    global sblk_15_2
    global sblk_15_3
    global swish_16
    global sblk_16_1
    global sblk_16_2
    global sblk_16_3
    global swish_17
    global sblk_17_1
    global sblk_17_2
    global sblk_17_3
    global sdir_17
    global swish_18
    global sblk_18_1
    global sblk_18_2
    global sblk_18_3
    global sdir_18
    global swish_19
    global sblk_19_1
    global sblk_19_2
    global sblk_19_3
    global sdir_19
    global swish_20
    global sblk_20_1
    global sblk_20_2
    global sblk_20_3
    global swish_21
    global sblk_21_1
    global sblk_21_2
    global sblk_21_3
    global swish_22
    global sblk_22_1
    global sblk_22_2
    global sblk_22_3
    global sdir_22
    global swish_23
    global sblk_23_1
    global sblk_23_2
    global sblk_23_3
    global sdir_23
    vr_13()
    if swish_14:
        if swish_14 != entity_20:
            move(East)
            visit_s_20(swish_14)
            swish_14 = 0
            sblk_14_1 = False
            sblk_14_2 = False
            sblk_14_3 = False
            if swish_9:
                if swish_9 != entity_14:
                    move(West)
                    move(North)
                    visit_s_14(swish_9)
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                else:
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(North)
            else:
                move(North)
        else:
            swish_14 = 0
            sblk_14_1 = False
            sblk_14_2 = False
            sblk_14_3 = False
            if swish_9:
                if swish_9 != entity_14:
                    move(North)
                    visit_s_14(swish_9)
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                else:
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                    move(North)
            else:
                move(East)
                move(North)
    else:
        if swish_9:
            if swish_9 != entity_14:
                move(North)
                visit_s_14(swish_9)
                swish_9 = 0
                sblk_9_1 = False
                sblk_9_2 = False
                sblk_9_3 = False
                move(East)
            else:
                swish_9 = 0
                sblk_9_1 = False
                sblk_9_2 = False
                sblk_9_3 = False
                move(East)
                move(North)
        else:
            move(East)
            move(North)
    vr_21()
    if swish_20:
        if swish_20 != entity_27:
            move(East)
            visit_s_27(swish_20)
            swish_20 = 0
            sblk_20_1 = False
            sblk_20_2 = False
            sblk_20_3 = False
            if swish_15:
                if swish_15 != entity_20:
                    move(West)
                    move(South)
                    visit_s_20(swish_15)
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                else:
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(South)
            else:
                move(South)
        else:
            swish_20 = 0
            sblk_20_1 = False
            sblk_20_2 = False
            sblk_20_3 = False
            if swish_15:
                if swish_15 != entity_20:
                    move(South)
                    visit_s_20(swish_15)
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                else:
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                    move(South)
            else:
                move(East)
                move(South)
    else:
        if swish_15:
            if swish_15 != entity_20:
                move(South)
                visit_s_20(swish_15)
                swish_15 = 0
                sblk_15_1 = False
                sblk_15_2 = False
                sblk_15_3 = False
                move(East)
            else:
                swish_15 = 0
                sblk_15_1 = False
                sblk_15_2 = False
                sblk_15_3 = False
                move(East)
                move(South)
        else:
            move(East)
            move(South)
    vr_26()
    if sdir_23:
        move(East)
        move(North)
        visit_s_31(swish_23)
        swish_23 = 0
        sblk_23_1 = False
        sblk_23_2 = False
        sblk_23_3 = False
        sdir_23 = False
        if swish_21:
            if swish_21 != entity_27:
                move(West)
                visit_s_27(swish_21)
                swish_21 = 0
                sblk_21_1 = False
                sblk_21_2 = False
                sblk_21_3 = False
                move(North)
            else:
                swish_21 = 0
                sblk_21_1 = False
                sblk_21_2 = False
                sblk_21_3 = False
                move(West)
                move(North)
        else:
            move(West)
            move(North)
    else:
        swish_23 = 0
        sblk_23_1 = False
        sblk_23_2 = False
        sblk_23_3 = False
        sdir_23 = False
        if swish_21:
            if swish_21 != entity_27:
                move(North)
                visit_s_27(swish_21)
                swish_21 = 0
                sblk_21_1 = False
                sblk_21_2 = False
                sblk_21_3 = False
                move(North)
            else:
                swish_21 = 0
                sblk_21_1 = False
                sblk_21_2 = False
                sblk_21_3 = False
                move(North)
                move(North)
        else:
            move(North)
            move(North)
    vr_28()
    if sdir_18:
        move(West)
        move(North)
        visit_s_23(swish_18)
        swish_18 = 0
        sblk_18_1 = False
        sblk_18_2 = False
        sblk_18_3 = False
        sdir_18 = False
        if sdir_17:
            move(South)
            visit_s_22(swish_17)
            swish_17 = 0
            sblk_17_1 = False
            sblk_17_2 = False
            sblk_17_3 = False
            sdir_17 = False
            move(West)
        else:
            swish_17 = 0
            sblk_17_1 = False
            sblk_17_2 = False
            sblk_17_3 = False
            sdir_17 = False
            move(West)
            move(South)
    else:
        swish_18 = 0
        sblk_18_1 = False
        sblk_18_2 = False
        sblk_18_3 = False
        sdir_18 = False
        if sdir_17:
            move(West)
            visit_s_22(swish_17)
            swish_17 = 0
            sblk_17_1 = False
            sblk_17_2 = False
            sblk_17_3 = False
            sdir_17 = False
            move(West)
        else:
            swish_17 = 0
            sblk_17_1 = False
            sblk_17_2 = False
            sblk_17_3 = False
            sdir_17 = False
            move(West)
            move(West)
    vr_15()
    if swish_10:
        if swish_10 != entity_14:
            move(South)
            visit_s_14(swish_10)
            swish_10 = 0
            sblk_10_1 = False
            sblk_10_2 = False
            sblk_10_3 = False
            if sdir_6:
                move(West)
                move(North)
                visit_s_9(swish_6)
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(South)
            else:
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(West)
        else:
            swish_10 = 0
            sblk_10_1 = False
            sblk_10_2 = False
            sblk_10_3 = False
            if sdir_6:
                move(West)
                visit_s_9(swish_6)
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(South)
            else:
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(West)
                move(South)
    else:
        if sdir_6:
            move(West)
            visit_s_9(swish_6)
            swish_6 = 0
            sblk_6_1 = False
            sblk_6_2 = False
            sblk_6_3 = False
            sdir_6 = False
            move(South)
        else:
            swish_6 = 0
            sblk_6_1 = False
            sblk_6_2 = False
            sblk_6_3 = False
            sdir_6 = False
            move(West)
            move(South)
    vr_8()
    if swish_4:
        if swish_4 != entity_7:
            move(South)
            visit_s_7(swish_4)
            swish_4 = 0
            sblk_4_1 = False
            sblk_4_2 = False
            sblk_4_3 = False
            if sdir_2:
                move(West)
                move(North)
                visit_s_4(swish_2)
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(South)
            else:
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(West)
        else:
            swish_4 = 0
            sblk_4_1 = False
            sblk_4_2 = False
            sblk_4_3 = False
            if sdir_2:
                move(West)
                visit_s_4(swish_2)
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(South)
            else:
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(West)
                move(South)
    else:
        if sdir_2:
            move(West)
            visit_s_4(swish_2)
            swish_2 = 0
            sblk_2_1 = False
            sblk_2_2 = False
            sblk_2_3 = False
            sdir_2 = False
            move(South)
        else:
            swish_2 = 0
            sblk_2_1 = False
            sblk_2_2 = False
            sblk_2_3 = False
            sdir_2 = False
            move(West)
            move(South)
    vr_3()
    if swish_5:
        if swish_5 != entity_7:
            move(East)
            visit_s_7(swish_5)
            swish_5 = 0
            sblk_5_1 = False
            sblk_5_2 = False
            sblk_5_3 = False
            if sdir_0:
                move(West)
                move(South)
                move(South)
                visit_s_1(swish_0)
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(North)
                    visit_s_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(North)
            else:
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(West)
                    move(South)
                    visit_s_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(South)
        else:
            swish_5 = 0
            sblk_5_1 = False
            sblk_5_2 = False
            sblk_5_3 = False
            if sdir_0:
                move(South)
                move(South)
                visit_s_1(swish_0)
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(North)
                    visit_s_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(North)
            else:
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(South)
                    visit_s_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(South)
    else:
        if sdir_0:
            move(South)
            move(South)
            visit_s_1(swish_0)
            swish_0 = 0
            sblk_0_1 = False
            sblk_0_2 = False
            sblk_0_3 = False
            sdir_0 = False
            if sdir_1:
                move(North)
                visit_s_2(swish_1)
                swish_1 = 0
                sblk_1_1 = False
                sblk_1_2 = False
                sblk_1_3 = False
                sdir_1 = False
                move(East)
            else:
                swish_1 = 0
                sblk_1_1 = False
                sblk_1_2 = False
                sblk_1_3 = False
                sdir_1 = False
                move(East)
                move(North)
        else:
            swish_0 = 0
            sblk_0_1 = False
            sblk_0_2 = False
            sblk_0_3 = False
            sdir_0 = False
            if sdir_1:
                move(South)
                visit_s_2(swish_1)
                swish_1 = 0
                sblk_1_1 = False
                sblk_1_2 = False
                sblk_1_3 = False
                sdir_1 = False
                move(East)
            else:
                swish_1 = 0
                sblk_1_1 = False
                sblk_1_2 = False
                sblk_1_3 = False
                sdir_1 = False
                move(East)
                move(South)
    vr_6()
    if swish_7:
        if swish_7 != entity_12:
            move(East)
            visit_s_12(swish_7)
            swish_7 = 0
            sblk_7_1 = False
            sblk_7_2 = False
            sblk_7_3 = False
            if sdir_3:
                move(West)
                move(South)
                visit_s_5(swish_3)
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
            else:
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(South)
        else:
            swish_7 = 0
            sblk_7_1 = False
            sblk_7_2 = False
            sblk_7_3 = False
            if sdir_3:
                move(South)
                visit_s_5(swish_3)
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
            else:
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
                move(South)
    else:
        if sdir_3:
            move(South)
            visit_s_5(swish_3)
            swish_3 = 0
            sblk_3_1 = False
            sblk_3_2 = False
            sblk_3_3 = False
            sdir_3 = False
            move(East)
        else:
            swish_3 = 0
            sblk_3_1 = False
            sblk_3_2 = False
            sblk_3_3 = False
            sdir_3 = False
            move(East)
            move(South)
    vr_11()
    if sdir_11:
        move(East)
        move(South)
        visit_s_17(swish_11)
        swish_11 = 0
        sblk_11_1 = False
        sblk_11_2 = False
        sblk_11_3 = False
        sdir_11 = False
        if swish_12:
            if swish_12 != entity_18:
                move(North)
                visit_s_18(swish_12)
                swish_12 = 0
                sblk_12_1 = False
                sblk_12_2 = False
                sblk_12_3 = False
                move(East)
            else:
                swish_12 = 0
                sblk_12_1 = False
                sblk_12_2 = False
                sblk_12_3 = False
                move(East)
                move(North)
        else:
            move(East)
            move(North)
    else:
        swish_11 = 0
        sblk_11_1 = False
        sblk_11_2 = False
        sblk_11_3 = False
        sdir_11 = False
        if swish_12:
            if swish_12 != entity_18:
                move(East)
                visit_s_18(swish_12)
                swish_12 = 0
                sblk_12_1 = False
                sblk_12_2 = False
                sblk_12_3 = False
                move(East)
            else:
                swish_12 = 0
                sblk_12_1 = False
                sblk_12_2 = False
                sblk_12_3 = False
                move(East)
                move(East)
        else:
            move(East)
            move(East)
    vr_24()
    if sdir_22:
        move(East)
        move(North)
        visit_s_29(swish_22)
        swish_22 = 0
        sblk_22_1 = False
        sblk_22_2 = False
        sblk_22_3 = False
        sdir_22 = False
        if sdir_19:
            move(West)
            visit_s_25(swish_19)
            swish_19 = 0
            sblk_19_1 = False
            sblk_19_2 = False
            sblk_19_3 = False
            sdir_19 = False
            if swish_13:
                if swish_13 != entity_18:
                    move(West)
                    move(South)
                    visit_s_18(swish_13)
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(North)
                else:
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(West)
            else:
                move(West)
        else:
            swish_19 = 0
            sblk_19_1 = False
            sblk_19_2 = False
            sblk_19_3 = False
            sdir_19 = False
            if swish_13:
                if swish_13 != entity_18:
                    move(West)
                    move(West)
                    move(South)
                    visit_s_18(swish_13)
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(North)
                else:
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(West)
                    move(West)
            else:
                move(West)
                move(West)
    else:
        swish_22 = 0
        sblk_22_1 = False
        sblk_22_2 = False
        sblk_22_3 = False
        sdir_22 = False
        if sdir_19:
            move(North)
            visit_s_25(swish_19)
            swish_19 = 0
            sblk_19_1 = False
            sblk_19_2 = False
            sblk_19_3 = False
            sdir_19 = False
            if swish_13:
                if swish_13 != entity_18:
                    move(West)
                    move(South)
                    visit_s_18(swish_13)
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(North)
                else:
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(West)
            else:
                move(West)
        else:
            swish_19 = 0
            sblk_19_1 = False
            sblk_19_2 = False
            sblk_19_3 = False
            sdir_19 = False
            if swish_13:
                if swish_13 != entity_18:
                    move(West)
                    visit_s_18(swish_13)
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(North)
                else:
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
    vr_19()
    if swish_16:
        if swish_16 != entity_20:
            move(North)
            visit_s_20(swish_16)
            swish_16 = 0
            sblk_16_1 = False
            sblk_16_2 = False
            sblk_16_3 = False
            if swish_8:
                if swish_8 != entity_12:
                    move(West)
                    move(South)
                    visit_s_12(swish_8)
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(North)
                else:
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(West)
            else:
                move(West)
        else:
            swish_16 = 0
            sblk_16_1 = False
            sblk_16_2 = False
            sblk_16_3 = False
            if swish_8:
                if swish_8 != entity_12:
                    move(West)
                    visit_s_12(swish_8)
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(North)
                else:
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
    else:
        if swish_8:
            if swish_8 != entity_12:
                move(West)
                visit_s_12(swish_8)
                swish_8 = 0
                sblk_8_1 = False
                sblk_8_2 = False
                sblk_8_3 = False
                move(North)
            else:
                swish_8 = 0
                sblk_8_1 = False
                sblk_8_2 = False
                sblk_8_3 = False
                move(West)
                move(North)
        else:
            move(West)
            move(North)


def sweep_ramp_tail(p0):
    global swish_0
    global sblk_0_1
    global sblk_0_2
    global sblk_0_3
    global sdir_0
    global swish_1
    global sblk_1_1
    global sblk_1_2
    global sblk_1_3
    global sdir_1
    global swish_2
    global sblk_2_1
    global sblk_2_2
    global sblk_2_3
    global sdir_2
    global swish_3
    global sblk_3_1
    global sblk_3_2
    global sblk_3_3
    global sdir_3
    global swish_4
    global sblk_4_1
    global sblk_4_2
    global sblk_4_3
    global swish_5
    global sblk_5_1
    global sblk_5_2
    global sblk_5_3
    global swish_6
    global sblk_6_1
    global sblk_6_2
    global sblk_6_3
    global sdir_6
    global swish_7
    global sblk_7_1
    global sblk_7_2
    global sblk_7_3
    global swish_8
    global sblk_8_1
    global sblk_8_2
    global sblk_8_3
    global swish_9
    global sblk_9_1
    global sblk_9_2
    global sblk_9_3
    global swish_10
    global sblk_10_1
    global sblk_10_2
    global sblk_10_3
    global swish_11
    global sblk_11_1
    global sblk_11_2
    global sblk_11_3
    global sdir_11
    global swish_12
    global sblk_12_1
    global sblk_12_2
    global sblk_12_3
    global swish_13
    global sblk_13_1
    global sblk_13_2
    global sblk_13_3
    global swish_14
    global sblk_14_1
    global sblk_14_2
    global sblk_14_3
    global swish_15
    global sblk_15_1
    global sblk_15_2
    global sblk_15_3
    global swish_16
    global sblk_16_1
    global sblk_16_2
    global sblk_16_3
    global swish_17
    global sblk_17_1
    global sblk_17_2
    global sblk_17_3
    global sdir_17
    global swish_18
    global sblk_18_1
    global sblk_18_2
    global sblk_18_3
    global sdir_18
    global swish_19
    global sblk_19_1
    global sblk_19_2
    global sblk_19_3
    global sdir_19
    global swish_20
    global sblk_20_1
    global sblk_20_2
    global sblk_20_3
    global swish_21
    global sblk_21_1
    global sblk_21_2
    global sblk_21_3
    global swish_22
    global sblk_22_1
    global sblk_22_2
    global sblk_22_3
    global sdir_22
    global swish_23
    global sblk_23_1
    global sblk_23_2
    global sblk_23_3
    global sdir_23
    if p0 <= 0:
        vr_13()
        if swish_14:
            if swish_14 != entity_20:
                move(East)
                visit_s_20(swish_14)
                swish_14 = 0
                sblk_14_1 = False
                sblk_14_2 = False
                sblk_14_3 = False
                if swish_9:
                    if swish_9 != entity_14:
                        move(West)
                        move(North)
                        visit_s_14(swish_9)
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                    else:
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(North)
                else:
                    move(North)
            else:
                swish_14 = 0
                sblk_14_1 = False
                sblk_14_2 = False
                sblk_14_3 = False
                if swish_9:
                    if swish_9 != entity_14:
                        move(North)
                        visit_s_14(swish_9)
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                    else:
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                        move(North)
                else:
                    move(East)
                    move(North)
        else:
            if swish_9:
                if swish_9 != entity_14:
                    move(North)
                    visit_s_14(swish_9)
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                else:
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                    move(North)
            else:
                move(East)
                move(North)
    if p0 <= 1:
        vr_21()
        if swish_20:
            if swish_20 != entity_27:
                move(East)
                visit_s_27(swish_20)
                swish_20 = 0
                sblk_20_1 = False
                sblk_20_2 = False
                sblk_20_3 = False
                if swish_15:
                    if swish_15 != entity_20:
                        move(West)
                        move(South)
                        visit_s_20(swish_15)
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                    else:
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(South)
                else:
                    move(South)
            else:
                swish_20 = 0
                sblk_20_1 = False
                sblk_20_2 = False
                sblk_20_3 = False
                if swish_15:
                    if swish_15 != entity_20:
                        move(South)
                        visit_s_20(swish_15)
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                    else:
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                        move(South)
                else:
                    move(East)
                    move(South)
        else:
            if swish_15:
                if swish_15 != entity_20:
                    move(South)
                    visit_s_20(swish_15)
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                else:
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                    move(South)
            else:
                move(East)
                move(South)
    if p0 <= 2:
        vr_26()
        if sdir_23:
            move(East)
            move(North)
            visit_s_31(swish_23)
            swish_23 = 0
            sblk_23_1 = False
            sblk_23_2 = False
            sblk_23_3 = False
            sdir_23 = False
            if swish_21:
                if swish_21 != entity_27:
                    move(West)
                    visit_s_27(swish_21)
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                else:
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
        else:
            swish_23 = 0
            sblk_23_1 = False
            sblk_23_2 = False
            sblk_23_3 = False
            sdir_23 = False
            if swish_21:
                if swish_21 != entity_27:
                    move(North)
                    visit_s_27(swish_21)
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                else:
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                    move(North)
            else:
                move(North)
                move(North)
    if p0 <= 3:
        vr_28()
        if sdir_18:
            move(West)
            move(North)
            visit_s_23(swish_18)
            swish_18 = 0
            sblk_18_1 = False
            sblk_18_2 = False
            sblk_18_3 = False
            sdir_18 = False
            if sdir_17:
                move(South)
                visit_s_22(swish_17)
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
            else:
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
                move(South)
        else:
            swish_18 = 0
            sblk_18_1 = False
            sblk_18_2 = False
            sblk_18_3 = False
            sdir_18 = False
            if sdir_17:
                move(West)
                visit_s_22(swish_17)
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
            else:
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
                move(West)
    if p0 <= 4:
        vr_15()
        if swish_10:
            if swish_10 != entity_14:
                move(South)
                visit_s_14(swish_10)
                swish_10 = 0
                sblk_10_1 = False
                sblk_10_2 = False
                sblk_10_3 = False
                if sdir_6:
                    move(West)
                    move(North)
                    visit_s_9(swish_6)
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(South)
                else:
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(West)
            else:
                swish_10 = 0
                sblk_10_1 = False
                sblk_10_2 = False
                sblk_10_3 = False
                if sdir_6:
                    move(West)
                    visit_s_9(swish_6)
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(South)
                else:
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(West)
                    move(South)
        else:
            if sdir_6:
                move(West)
                visit_s_9(swish_6)
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(South)
            else:
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(West)
                move(South)
    if p0 <= 5:
        vr_8()
        if swish_4:
            if swish_4 != entity_7:
                move(South)
                visit_s_7(swish_4)
                swish_4 = 0
                sblk_4_1 = False
                sblk_4_2 = False
                sblk_4_3 = False
                if sdir_2:
                    move(West)
                    move(North)
                    visit_s_4(swish_2)
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(South)
                else:
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(West)
            else:
                swish_4 = 0
                sblk_4_1 = False
                sblk_4_2 = False
                sblk_4_3 = False
                if sdir_2:
                    move(West)
                    visit_s_4(swish_2)
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(South)
                else:
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(West)
                    move(South)
        else:
            if sdir_2:
                move(West)
                visit_s_4(swish_2)
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(South)
            else:
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(West)
                move(South)
    if p0 <= 6:
        vr_3()
        if swish_5:
            if swish_5 != entity_7:
                move(East)
                visit_s_7(swish_5)
                swish_5 = 0
                sblk_5_1 = False
                sblk_5_2 = False
                sblk_5_3 = False
                if sdir_0:
                    move(West)
                    move(South)
                    move(South)
                    visit_s_1(swish_0)
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(North)
                        visit_s_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(North)
                else:
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(West)
                        move(South)
                        visit_s_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(South)
            else:
                swish_5 = 0
                sblk_5_1 = False
                sblk_5_2 = False
                sblk_5_3 = False
                if sdir_0:
                    move(South)
                    move(South)
                    visit_s_1(swish_0)
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(North)
                        visit_s_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(North)
                else:
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(South)
                        visit_s_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(South)
        else:
            if sdir_0:
                move(South)
                move(South)
                visit_s_1(swish_0)
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(North)
                    visit_s_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(North)
            else:
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(South)
                    visit_s_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(South)
    if p0 <= 7:
        vr_6()
        if swish_7:
            if swish_7 != entity_12:
                move(East)
                visit_s_12(swish_7)
                swish_7 = 0
                sblk_7_1 = False
                sblk_7_2 = False
                sblk_7_3 = False
                if sdir_3:
                    move(West)
                    move(South)
                    visit_s_5(swish_3)
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                else:
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(South)
            else:
                swish_7 = 0
                sblk_7_1 = False
                sblk_7_2 = False
                sblk_7_3 = False
                if sdir_3:
                    move(South)
                    visit_s_5(swish_3)
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                else:
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                    move(South)
        else:
            if sdir_3:
                move(South)
                visit_s_5(swish_3)
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
            else:
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
                move(South)
    if p0 <= 8:
        vr_11()
        if sdir_11:
            move(East)
            move(South)
            visit_s_17(swish_11)
            swish_11 = 0
            sblk_11_1 = False
            sblk_11_2 = False
            sblk_11_3 = False
            sdir_11 = False
            if swish_12:
                if swish_12 != entity_18:
                    move(North)
                    visit_s_18(swish_12)
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                else:
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                    move(North)
            else:
                move(East)
                move(North)
        else:
            swish_11 = 0
            sblk_11_1 = False
            sblk_11_2 = False
            sblk_11_3 = False
            sdir_11 = False
            if swish_12:
                if swish_12 != entity_18:
                    move(East)
                    visit_s_18(swish_12)
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                else:
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                    move(East)
            else:
                move(East)
                move(East)
    if p0 <= 9:
        vr_24()
        if sdir_22:
            move(East)
            move(North)
            visit_s_29(swish_22)
            swish_22 = 0
            sblk_22_1 = False
            sblk_22_2 = False
            sblk_22_3 = False
            sdir_22 = False
            if sdir_19:
                move(West)
                visit_s_25(swish_19)
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(South)
                        visit_s_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(West)
                        move(South)
                        visit_s_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                        move(West)
                else:
                    move(West)
                    move(West)
        else:
            swish_22 = 0
            sblk_22_1 = False
            sblk_22_2 = False
            sblk_22_3 = False
            sdir_22 = False
            if sdir_19:
                move(North)
                visit_s_25(swish_19)
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(South)
                        visit_s_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        visit_s_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                        move(North)
                else:
                    move(West)
                    move(North)
    if p0 <= 10:
        vr_19()
        if swish_16:
            if swish_16 != entity_20:
                move(North)
                visit_s_20(swish_16)
                swish_16 = 0
                sblk_16_1 = False
                sblk_16_2 = False
                sblk_16_3 = False
                if swish_8:
                    if swish_8 != entity_12:
                        move(West)
                        move(South)
                        visit_s_12(swish_8)
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(North)
                    else:
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_16 = 0
                sblk_16_1 = False
                sblk_16_2 = False
                sblk_16_3 = False
                if swish_8:
                    if swish_8 != entity_12:
                        move(West)
                        visit_s_12(swish_8)
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(North)
                    else:
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(West)
                        move(North)
                else:
                    move(West)
                    move(North)
        else:
            if swish_8:
                if swish_8 != entity_12:
                    move(West)
                    visit_s_12(swish_8)
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(North)
                else:
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)


def sweep_fast(laps):
    global hay_low
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global entity_13
    global growing_13
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global entity_21
    global growing_21
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global entity_26
    global growing_26
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global entity_28
    global growing_28
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global entity_15
    global growing_15
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global entity_8
    global growing_8
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global entity_3
    global growing_3
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global entity_6
    global growing_6
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global entity_11
    global growing_11
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global entity_24
    global growing_24
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global entity_19
    global growing_19
    global swish_0
    global sblk_0_1
    global sblk_0_2
    global sblk_0_3
    global sdir_0
    global swish_1
    global sblk_1_1
    global sblk_1_2
    global sblk_1_3
    global sdir_1
    global swish_2
    global sblk_2_1
    global sblk_2_2
    global sblk_2_3
    global sdir_2
    global swish_3
    global sblk_3_1
    global sblk_3_2
    global sblk_3_3
    global sdir_3
    global swish_4
    global sblk_4_1
    global sblk_4_2
    global sblk_4_3
    global swish_5
    global sblk_5_1
    global sblk_5_2
    global sblk_5_3
    global swish_6
    global sblk_6_1
    global sblk_6_2
    global sblk_6_3
    global sdir_6
    global swish_7
    global sblk_7_1
    global sblk_7_2
    global sblk_7_3
    global swish_8
    global sblk_8_1
    global sblk_8_2
    global sblk_8_3
    global swish_9
    global sblk_9_1
    global sblk_9_2
    global sblk_9_3
    global swish_10
    global sblk_10_1
    global sblk_10_2
    global sblk_10_3
    global swish_11
    global sblk_11_1
    global sblk_11_2
    global sblk_11_3
    global sdir_11
    global swish_12
    global sblk_12_1
    global sblk_12_2
    global sblk_12_3
    global swish_13
    global sblk_13_1
    global sblk_13_2
    global sblk_13_3
    global swish_14
    global sblk_14_1
    global sblk_14_2
    global sblk_14_3
    global swish_15
    global sblk_15_1
    global sblk_15_2
    global sblk_15_3
    global swish_16
    global sblk_16_1
    global sblk_16_2
    global sblk_16_3
    global swish_17
    global sblk_17_1
    global sblk_17_2
    global sblk_17_3
    global sdir_17
    global swish_18
    global sblk_18_1
    global sblk_18_2
    global sblk_18_3
    global sdir_18
    global swish_19
    global sblk_19_1
    global sblk_19_2
    global sblk_19_3
    global sdir_19
    global swish_20
    global sblk_20_1
    global sblk_20_2
    global sblk_20_3
    global swish_21
    global sblk_21_1
    global sblk_21_2
    global sblk_21_3
    global swish_22
    global sblk_22_1
    global sblk_22_2
    global sblk_22_3
    global sdir_22
    global swish_23
    global sblk_23_1
    global sblk_23_2
    global sblk_23_3
    global sdir_23
    for _ in range(laps // 2):
        hay_low = num_items(HAY) < 131072
        if growing_13:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_13
            if c:
                wish_13 = 0
                blocked_13_1 = False
                blocked_13_2 = False
                if c == 2:
                    plant(BUSH)
                entity_13 = c
                growing_13 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_13
            e = entity_13
            if c:
                wish_13 = 0
                blocked_13_1 = False
                blocked_13_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_13 = 2
                elif e == 2:
                    harvest()
                    entity_13 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_13 = 1
                entity_13 = 1
        if swish_14:
            if swish_14 != entity_20:
                move(East)
                visit_sf_20(swish_14)
                swish_14 = 0
                sblk_14_1 = False
                sblk_14_2 = False
                sblk_14_3 = False
                if swish_9:
                    if swish_9 != entity_14:
                        move(West)
                        move(North)
                        visit_sf_14(swish_9)
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                    else:
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(North)
                else:
                    move(North)
            else:
                swish_14 = 0
                sblk_14_1 = False
                sblk_14_2 = False
                sblk_14_3 = False
                if swish_9:
                    if swish_9 != entity_14:
                        move(North)
                        visit_sf_14(swish_9)
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                    else:
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                        move(North)
                else:
                    move(East)
                    move(North)
        else:
            if swish_9:
                if swish_9 != entity_14:
                    move(North)
                    visit_sf_14(swish_9)
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                else:
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                    move(North)
            else:
                move(East)
                move(North)
        if growing_21:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_21
            if c:
                wish_21 = 0
                blocked_21_1 = False
                blocked_21_2 = False
                if c == 2:
                    plant(BUSH)
                entity_21 = c
                growing_21 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_1[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_21
            e = entity_21
            if c:
                wish_21 = 0
                blocked_21_1 = False
                blocked_21_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_21 = 2
                elif e == 2:
                    harvest()
                    entity_21 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_1[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_21 = 1
                entity_21 = 1
        if swish_20:
            if swish_20 != entity_27:
                move(East)
                visit_sf_27(swish_20)
                swish_20 = 0
                sblk_20_1 = False
                sblk_20_2 = False
                sblk_20_3 = False
                if swish_15:
                    if swish_15 != entity_20:
                        move(West)
                        move(South)
                        visit_sf_20(swish_15)
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                    else:
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(South)
                else:
                    move(South)
            else:
                swish_20 = 0
                sblk_20_1 = False
                sblk_20_2 = False
                sblk_20_3 = False
                if swish_15:
                    if swish_15 != entity_20:
                        move(South)
                        visit_sf_20(swish_15)
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                    else:
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                        move(South)
                else:
                    move(East)
                    move(South)
        else:
            if swish_15:
                if swish_15 != entity_20:
                    move(South)
                    visit_sf_20(swish_15)
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                else:
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                    move(South)
            else:
                move(East)
                move(South)
        if growing_26:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_26
            if c:
                wish_26 = 0
                blocked_26_1 = False
                blocked_26_2 = False
                if c == 2:
                    plant(BUSH)
                entity_26 = c
                growing_26 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_2[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_26
            e = entity_26
            if c:
                wish_26 = 0
                blocked_26_1 = False
                blocked_26_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_26 = 2
                elif e == 2:
                    harvest()
                    entity_26 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_2[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_26 = 1
                entity_26 = 1
        if sdir_23:
            move(East)
            move(North)
            visit_sf_31(swish_23)
            swish_23 = 0
            sblk_23_1 = False
            sblk_23_2 = False
            sblk_23_3 = False
            sdir_23 = False
            if swish_21:
                if swish_21 != entity_27:
                    move(West)
                    visit_sf_27(swish_21)
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                else:
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
        else:
            swish_23 = 0
            sblk_23_1 = False
            sblk_23_2 = False
            sblk_23_3 = False
            sdir_23 = False
            if swish_21:
                if swish_21 != entity_27:
                    move(North)
                    visit_sf_27(swish_21)
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                else:
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                    move(North)
            else:
                move(North)
                move(North)
        if growing_28:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_28
            if c:
                wish_28 = 0
                blocked_28_1 = False
                blocked_28_2 = False
                if c == 2:
                    plant(BUSH)
                entity_28 = c
                growing_28 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_3[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_28
            e = entity_28
            if c:
                wish_28 = 0
                blocked_28_1 = False
                blocked_28_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_28 = 2
                elif e == 2:
                    harvest()
                    entity_28 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_3[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_28 = 1
                entity_28 = 1
        if sdir_18:
            move(West)
            move(North)
            visit_sf_23(swish_18)
            swish_18 = 0
            sblk_18_1 = False
            sblk_18_2 = False
            sblk_18_3 = False
            sdir_18 = False
            if sdir_17:
                move(South)
                visit_sf_22(swish_17)
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
            else:
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
                move(South)
        else:
            swish_18 = 0
            sblk_18_1 = False
            sblk_18_2 = False
            sblk_18_3 = False
            sdir_18 = False
            if sdir_17:
                move(West)
                visit_sf_22(swish_17)
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
            else:
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
                move(West)
        if growing_15:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_15
            if c:
                wish_15 = 0
                blocked_15_1 = False
                blocked_15_2 = False
                if c == 2:
                    plant(BUSH)
                entity_15 = c
                growing_15 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_3[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_15
            e = entity_15
            if c:
                wish_15 = 0
                blocked_15_1 = False
                blocked_15_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_15 = 2
                elif e == 2:
                    harvest()
                    entity_15 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_3[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_15 = 1
                entity_15 = 1
        if swish_10:
            if swish_10 != entity_14:
                move(South)
                visit_sf_14(swish_10)
                swish_10 = 0
                sblk_10_1 = False
                sblk_10_2 = False
                sblk_10_3 = False
                if sdir_6:
                    move(West)
                    move(North)
                    visit_sf_9(swish_6)
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(South)
                else:
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(West)
            else:
                swish_10 = 0
                sblk_10_1 = False
                sblk_10_2 = False
                sblk_10_3 = False
                if sdir_6:
                    move(West)
                    visit_sf_9(swish_6)
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(South)
                else:
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(West)
                    move(South)
        else:
            if sdir_6:
                move(West)
                visit_sf_9(swish_6)
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(South)
            else:
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(West)
                move(South)
        if growing_8:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_8
            if c:
                wish_8 = 0
                blocked_8_1 = False
                blocked_8_2 = False
                if c == 2:
                    plant(BUSH)
                entity_8 = c
                growing_8 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_4[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_8
            e = entity_8
            if c:
                wish_8 = 0
                blocked_8_1 = False
                blocked_8_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_8 = 2
                elif e == 2:
                    harvest()
                    entity_8 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_4[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_8 = 1
                entity_8 = 1
        if swish_4:
            if swish_4 != entity_7:
                move(South)
                visit_sf_7(swish_4)
                swish_4 = 0
                sblk_4_1 = False
                sblk_4_2 = False
                sblk_4_3 = False
                if sdir_2:
                    move(West)
                    move(North)
                    visit_sf_4(swish_2)
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(South)
                else:
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(West)
            else:
                swish_4 = 0
                sblk_4_1 = False
                sblk_4_2 = False
                sblk_4_3 = False
                if sdir_2:
                    move(West)
                    visit_sf_4(swish_2)
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(South)
                else:
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(West)
                    move(South)
        else:
            if sdir_2:
                move(West)
                visit_sf_4(swish_2)
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(South)
            else:
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(West)
                move(South)
        if growing_3:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_3
            if c:
                wish_3 = 0
                blocked_3_1 = False
                blocked_3_2 = False
                if c == 2:
                    plant(BUSH)
                entity_3 = c
                growing_3 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_5[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_3
            e = entity_3
            if c:
                wish_3 = 0
                blocked_3_1 = False
                blocked_3_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_3 = 2
                elif e == 2:
                    harvest()
                    entity_3 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_5[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_3 = 1
                entity_3 = 1
        if swish_5:
            if swish_5 != entity_7:
                move(East)
                visit_sf_7(swish_5)
                swish_5 = 0
                sblk_5_1 = False
                sblk_5_2 = False
                sblk_5_3 = False
                if sdir_0:
                    move(West)
                    move(South)
                    move(South)
                    visit_sf_1(swish_0)
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(North)
                        visit_sf_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(North)
                else:
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(West)
                        move(South)
                        visit_sf_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(South)
            else:
                swish_5 = 0
                sblk_5_1 = False
                sblk_5_2 = False
                sblk_5_3 = False
                if sdir_0:
                    move(South)
                    move(South)
                    visit_sf_1(swish_0)
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(North)
                        visit_sf_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(North)
                else:
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(South)
                        visit_sf_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(South)
        else:
            if sdir_0:
                move(South)
                move(South)
                visit_sf_1(swish_0)
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(North)
                    visit_sf_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(North)
            else:
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(South)
                    visit_sf_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(South)
        if growing_6:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_6
            if c:
                wish_6 = 0
                blocked_6_1 = False
                blocked_6_2 = False
                if c == 2:
                    plant(BUSH)
                entity_6 = c
                growing_6 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_4[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_6
            e = entity_6
            if c:
                wish_6 = 0
                blocked_6_1 = False
                blocked_6_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_6 = 2
                elif e == 2:
                    harvest()
                    entity_6 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_4[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_6 = 1
                entity_6 = 1
        if swish_7:
            if swish_7 != entity_12:
                move(East)
                visit_sf_12(swish_7)
                swish_7 = 0
                sblk_7_1 = False
                sblk_7_2 = False
                sblk_7_3 = False
                if sdir_3:
                    move(West)
                    move(South)
                    visit_sf_5(swish_3)
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                else:
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(South)
            else:
                swish_7 = 0
                sblk_7_1 = False
                sblk_7_2 = False
                sblk_7_3 = False
                if sdir_3:
                    move(South)
                    visit_sf_5(swish_3)
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                else:
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                    move(South)
        else:
            if sdir_3:
                move(South)
                visit_sf_5(swish_3)
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
            else:
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
                move(South)
        if growing_11:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_11
            if c:
                wish_11 = 0
                blocked_11_1 = False
                blocked_11_2 = False
                if c == 2:
                    plant(BUSH)
                entity_11 = c
                growing_11 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_6[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_11
            e = entity_11
            if c:
                wish_11 = 0
                blocked_11_1 = False
                blocked_11_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_11 = 2
                elif e == 2:
                    harvest()
                    entity_11 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_6[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_11 = 1
                entity_11 = 1
        if sdir_11:
            move(East)
            move(South)
            visit_sf_17(swish_11)
            swish_11 = 0
            sblk_11_1 = False
            sblk_11_2 = False
            sblk_11_3 = False
            sdir_11 = False
            if swish_12:
                if swish_12 != entity_18:
                    move(North)
                    visit_sf_18(swish_12)
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                else:
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                    move(North)
            else:
                move(East)
                move(North)
        else:
            swish_11 = 0
            sblk_11_1 = False
            sblk_11_2 = False
            sblk_11_3 = False
            sdir_11 = False
            if swish_12:
                if swish_12 != entity_18:
                    move(East)
                    visit_sf_18(swish_12)
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                else:
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                    move(East)
            else:
                move(East)
                move(East)
        if growing_24:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_24
            if c:
                wish_24 = 0
                blocked_24_1 = False
                blocked_24_2 = False
                if c == 2:
                    plant(BUSH)
                entity_24 = c
                growing_24 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_7[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_24
            e = entity_24
            if c:
                wish_24 = 0
                blocked_24_1 = False
                blocked_24_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_24 = 2
                elif e == 2:
                    harvest()
                    entity_24 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_7[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_24 = 1
                entity_24 = 1
        if sdir_22:
            move(East)
            move(North)
            visit_sf_29(swish_22)
            swish_22 = 0
            sblk_22_1 = False
            sblk_22_2 = False
            sblk_22_3 = False
            sdir_22 = False
            if sdir_19:
                move(West)
                visit_sf_25(swish_19)
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(South)
                        visit_sf_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(West)
                        move(South)
                        visit_sf_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                        move(West)
                else:
                    move(West)
                    move(West)
        else:
            swish_22 = 0
            sblk_22_1 = False
            sblk_22_2 = False
            sblk_22_3 = False
            sdir_22 = False
            if sdir_19:
                move(North)
                visit_sf_25(swish_19)
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(South)
                        visit_sf_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        visit_sf_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                        move(North)
                else:
                    move(West)
                    move(North)
        if growing_19:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_19
            if c:
                wish_19 = 0
                blocked_19_1 = False
                blocked_19_2 = False
                if c == 2:
                    plant(BUSH)
                entity_19 = c
                growing_19 = 0
            else:
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_6[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_19
            e = entity_19
            if c:
                wish_19 = 0
                blocked_19_1 = False
                blocked_19_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_19 = 2
                elif e == 2:
                    harvest()
                    entity_19 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                if get_water() < 0.8:
                    if num_items(WATER) >= 4:
                        use_item(WATER, 1)
                plant(TREE)
                while not decode_6[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_19 = 1
                entity_19 = 1
        if swish_16:
            if swish_16 != entity_20:
                move(North)
                visit_sf_20(swish_16)
                swish_16 = 0
                sblk_16_1 = False
                sblk_16_2 = False
                sblk_16_3 = False
                if swish_8:
                    if swish_8 != entity_12:
                        move(West)
                        move(South)
                        visit_sf_12(swish_8)
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(North)
                    else:
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_16 = 0
                sblk_16_1 = False
                sblk_16_2 = False
                sblk_16_3 = False
                if swish_8:
                    if swish_8 != entity_12:
                        move(West)
                        visit_sf_12(swish_8)
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(North)
                    else:
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(West)
                        move(North)
                else:
                    move(West)
                    move(North)
        else:
            if swish_8:
                if swish_8 != entity_12:
                    move(West)
                    visit_sf_12(swish_8)
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(North)
                else:
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
        if growing_13:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_13
            if c:
                wish_13 = 0
                blocked_13_1 = False
                blocked_13_2 = False
                if c == 2:
                    plant(BUSH)
                entity_13 = c
                growing_13 = 0
            else:
                plant(TREE)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_13
            e = entity_13
            if c:
                wish_13 = 0
                blocked_13_1 = False
                blocked_13_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_13 = 2
                elif e == 2:
                    harvest()
                    entity_13 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_13 = 1
                entity_13 = 1
        if swish_14:
            if swish_14 != entity_20:
                move(East)
                visit_sf_20(swish_14)
                swish_14 = 0
                sblk_14_1 = False
                sblk_14_2 = False
                sblk_14_3 = False
                if swish_9:
                    if swish_9 != entity_14:
                        move(West)
                        move(North)
                        visit_sf_14(swish_9)
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                    else:
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(North)
                else:
                    move(North)
            else:
                swish_14 = 0
                sblk_14_1 = False
                sblk_14_2 = False
                sblk_14_3 = False
                if swish_9:
                    if swish_9 != entity_14:
                        move(North)
                        visit_sf_14(swish_9)
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                    else:
                        swish_9 = 0
                        sblk_9_1 = False
                        sblk_9_2 = False
                        sblk_9_3 = False
                        move(East)
                        move(North)
                else:
                    move(East)
                    move(North)
        else:
            if swish_9:
                if swish_9 != entity_14:
                    move(North)
                    visit_sf_14(swish_9)
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                else:
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                    move(North)
            else:
                move(East)
                move(North)
        if growing_21:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_21
            if c:
                wish_21 = 0
                blocked_21_1 = False
                blocked_21_2 = False
                if c == 2:
                    plant(BUSH)
                entity_21 = c
                growing_21 = 0
            else:
                plant(TREE)
                while not decode_1[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_21
            e = entity_21
            if c:
                wish_21 = 0
                blocked_21_1 = False
                blocked_21_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_21 = 2
                elif e == 2:
                    harvest()
                    entity_21 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_1[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_21 = 1
                entity_21 = 1
        if swish_20:
            if swish_20 != entity_27:
                move(East)
                visit_sf_27(swish_20)
                swish_20 = 0
                sblk_20_1 = False
                sblk_20_2 = False
                sblk_20_3 = False
                if swish_15:
                    if swish_15 != entity_20:
                        move(West)
                        move(South)
                        visit_sf_20(swish_15)
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                    else:
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(South)
                else:
                    move(South)
            else:
                swish_20 = 0
                sblk_20_1 = False
                sblk_20_2 = False
                sblk_20_3 = False
                if swish_15:
                    if swish_15 != entity_20:
                        move(South)
                        visit_sf_20(swish_15)
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                    else:
                        swish_15 = 0
                        sblk_15_1 = False
                        sblk_15_2 = False
                        sblk_15_3 = False
                        move(East)
                        move(South)
                else:
                    move(East)
                    move(South)
        else:
            if swish_15:
                if swish_15 != entity_20:
                    move(South)
                    visit_sf_20(swish_15)
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                else:
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                    move(South)
            else:
                move(East)
                move(South)
        if growing_26:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_26
            if c:
                wish_26 = 0
                blocked_26_1 = False
                blocked_26_2 = False
                if c == 2:
                    plant(BUSH)
                entity_26 = c
                growing_26 = 0
            else:
                plant(TREE)
                while not decode_2[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_26
            e = entity_26
            if c:
                wish_26 = 0
                blocked_26_1 = False
                blocked_26_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_26 = 2
                elif e == 2:
                    harvest()
                    entity_26 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_2[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_26 = 1
                entity_26 = 1
        if sdir_23:
            move(East)
            move(North)
            visit_sf_31(swish_23)
            swish_23 = 0
            sblk_23_1 = False
            sblk_23_2 = False
            sblk_23_3 = False
            sdir_23 = False
            if swish_21:
                if swish_21 != entity_27:
                    move(West)
                    visit_sf_27(swish_21)
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                else:
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
        else:
            swish_23 = 0
            sblk_23_1 = False
            sblk_23_2 = False
            sblk_23_3 = False
            sdir_23 = False
            if swish_21:
                if swish_21 != entity_27:
                    move(North)
                    visit_sf_27(swish_21)
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                else:
                    swish_21 = 0
                    sblk_21_1 = False
                    sblk_21_2 = False
                    sblk_21_3 = False
                    move(North)
                    move(North)
            else:
                move(North)
                move(North)
        if growing_28:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_28
            if c:
                wish_28 = 0
                blocked_28_1 = False
                blocked_28_2 = False
                if c == 2:
                    plant(BUSH)
                entity_28 = c
                growing_28 = 0
            else:
                plant(TREE)
                while not decode_3[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_28
            e = entity_28
            if c:
                wish_28 = 0
                blocked_28_1 = False
                blocked_28_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_28 = 2
                elif e == 2:
                    harvest()
                    entity_28 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_3[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_28 = 1
                entity_28 = 1
        if sdir_18:
            move(West)
            move(North)
            visit_sf_23(swish_18)
            swish_18 = 0
            sblk_18_1 = False
            sblk_18_2 = False
            sblk_18_3 = False
            sdir_18 = False
            if sdir_17:
                move(South)
                visit_sf_22(swish_17)
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
            else:
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
                move(South)
        else:
            swish_18 = 0
            sblk_18_1 = False
            sblk_18_2 = False
            sblk_18_3 = False
            sdir_18 = False
            if sdir_17:
                move(West)
                visit_sf_22(swish_17)
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
            else:
                swish_17 = 0
                sblk_17_1 = False
                sblk_17_2 = False
                sblk_17_3 = False
                sdir_17 = False
                move(West)
                move(West)
        if growing_15:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_15
            if c:
                wish_15 = 0
                blocked_15_1 = False
                blocked_15_2 = False
                if c == 2:
                    plant(BUSH)
                entity_15 = c
                growing_15 = 0
            else:
                plant(TREE)
                while not decode_3[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_15
            e = entity_15
            if c:
                wish_15 = 0
                blocked_15_1 = False
                blocked_15_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_15 = 2
                elif e == 2:
                    harvest()
                    entity_15 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_3[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_15 = 1
                entity_15 = 1
        if swish_10:
            if swish_10 != entity_14:
                move(South)
                visit_sf_14(swish_10)
                swish_10 = 0
                sblk_10_1 = False
                sblk_10_2 = False
                sblk_10_3 = False
                if sdir_6:
                    move(West)
                    move(North)
                    visit_sf_9(swish_6)
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(South)
                else:
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(West)
            else:
                swish_10 = 0
                sblk_10_1 = False
                sblk_10_2 = False
                sblk_10_3 = False
                if sdir_6:
                    move(West)
                    visit_sf_9(swish_6)
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(South)
                else:
                    swish_6 = 0
                    sblk_6_1 = False
                    sblk_6_2 = False
                    sblk_6_3 = False
                    sdir_6 = False
                    move(West)
                    move(South)
        else:
            if sdir_6:
                move(West)
                visit_sf_9(swish_6)
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(South)
            else:
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(West)
                move(South)
        if growing_8:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_8
            if c:
                wish_8 = 0
                blocked_8_1 = False
                blocked_8_2 = False
                if c == 2:
                    plant(BUSH)
                entity_8 = c
                growing_8 = 0
            else:
                plant(TREE)
                while not decode_4[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_8
            e = entity_8
            if c:
                wish_8 = 0
                blocked_8_1 = False
                blocked_8_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_8 = 2
                elif e == 2:
                    harvest()
                    entity_8 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_4[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_8 = 1
                entity_8 = 1
        if swish_4:
            if swish_4 != entity_7:
                move(South)
                visit_sf_7(swish_4)
                swish_4 = 0
                sblk_4_1 = False
                sblk_4_2 = False
                sblk_4_3 = False
                if sdir_2:
                    move(West)
                    move(North)
                    visit_sf_4(swish_2)
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(South)
                else:
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(West)
            else:
                swish_4 = 0
                sblk_4_1 = False
                sblk_4_2 = False
                sblk_4_3 = False
                if sdir_2:
                    move(West)
                    visit_sf_4(swish_2)
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(South)
                else:
                    swish_2 = 0
                    sblk_2_1 = False
                    sblk_2_2 = False
                    sblk_2_3 = False
                    sdir_2 = False
                    move(West)
                    move(South)
        else:
            if sdir_2:
                move(West)
                visit_sf_4(swish_2)
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(South)
            else:
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(West)
                move(South)
        if growing_3:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_3
            if c:
                wish_3 = 0
                blocked_3_1 = False
                blocked_3_2 = False
                if c == 2:
                    plant(BUSH)
                entity_3 = c
                growing_3 = 0
            else:
                plant(TREE)
                while not decode_5[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_3
            e = entity_3
            if c:
                wish_3 = 0
                blocked_3_1 = False
                blocked_3_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_3 = 2
                elif e == 2:
                    harvest()
                    entity_3 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_5[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_3 = 1
                entity_3 = 1
        if swish_5:
            if swish_5 != entity_7:
                move(East)
                visit_sf_7(swish_5)
                swish_5 = 0
                sblk_5_1 = False
                sblk_5_2 = False
                sblk_5_3 = False
                if sdir_0:
                    move(West)
                    move(South)
                    move(South)
                    visit_sf_1(swish_0)
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(North)
                        visit_sf_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(North)
                else:
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(West)
                        move(South)
                        visit_sf_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(South)
            else:
                swish_5 = 0
                sblk_5_1 = False
                sblk_5_2 = False
                sblk_5_3 = False
                if sdir_0:
                    move(South)
                    move(South)
                    visit_sf_1(swish_0)
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(North)
                        visit_sf_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(North)
                else:
                    swish_0 = 0
                    sblk_0_1 = False
                    sblk_0_2 = False
                    sblk_0_3 = False
                    sdir_0 = False
                    if sdir_1:
                        move(South)
                        visit_sf_2(swish_1)
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                    else:
                        swish_1 = 0
                        sblk_1_1 = False
                        sblk_1_2 = False
                        sblk_1_3 = False
                        sdir_1 = False
                        move(East)
                        move(South)
        else:
            if sdir_0:
                move(South)
                move(South)
                visit_sf_1(swish_0)
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(North)
                    visit_sf_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(North)
            else:
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(South)
                    visit_sf_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(South)
        if growing_6:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_6
            if c:
                wish_6 = 0
                blocked_6_1 = False
                blocked_6_2 = False
                if c == 2:
                    plant(BUSH)
                entity_6 = c
                growing_6 = 0
            else:
                plant(TREE)
                while not decode_4[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_6
            e = entity_6
            if c:
                wish_6 = 0
                blocked_6_1 = False
                blocked_6_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_6 = 2
                elif e == 2:
                    harvest()
                    entity_6 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_4[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_6 = 1
                entity_6 = 1
        if swish_7:
            if swish_7 != entity_12:
                move(East)
                visit_sf_12(swish_7)
                swish_7 = 0
                sblk_7_1 = False
                sblk_7_2 = False
                sblk_7_3 = False
                if sdir_3:
                    move(West)
                    move(South)
                    visit_sf_5(swish_3)
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                else:
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(South)
            else:
                swish_7 = 0
                sblk_7_1 = False
                sblk_7_2 = False
                sblk_7_3 = False
                if sdir_3:
                    move(South)
                    visit_sf_5(swish_3)
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                else:
                    swish_3 = 0
                    sblk_3_1 = False
                    sblk_3_2 = False
                    sblk_3_3 = False
                    sdir_3 = False
                    move(East)
                    move(South)
        else:
            if sdir_3:
                move(South)
                visit_sf_5(swish_3)
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
            else:
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
                move(South)
        if growing_11:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_11
            if c:
                wish_11 = 0
                blocked_11_1 = False
                blocked_11_2 = False
                if c == 2:
                    plant(BUSH)
                entity_11 = c
                growing_11 = 0
            else:
                plant(TREE)
                while not decode_6[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_11
            e = entity_11
            if c:
                wish_11 = 0
                blocked_11_1 = False
                blocked_11_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_11 = 2
                elif e == 2:
                    harvest()
                    entity_11 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_6[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_11 = 1
                entity_11 = 1
        if sdir_11:
            move(East)
            move(South)
            visit_sf_17(swish_11)
            swish_11 = 0
            sblk_11_1 = False
            sblk_11_2 = False
            sblk_11_3 = False
            sdir_11 = False
            if swish_12:
                if swish_12 != entity_18:
                    move(North)
                    visit_sf_18(swish_12)
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                else:
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                    move(North)
            else:
                move(East)
                move(North)
        else:
            swish_11 = 0
            sblk_11_1 = False
            sblk_11_2 = False
            sblk_11_3 = False
            sdir_11 = False
            if swish_12:
                if swish_12 != entity_18:
                    move(East)
                    visit_sf_18(swish_12)
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                else:
                    swish_12 = 0
                    sblk_12_1 = False
                    sblk_12_2 = False
                    sblk_12_3 = False
                    move(East)
                    move(East)
            else:
                move(East)
                move(East)
        if growing_24:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_24
            if c:
                wish_24 = 0
                blocked_24_1 = False
                blocked_24_2 = False
                if c == 2:
                    plant(BUSH)
                entity_24 = c
                growing_24 = 0
            else:
                plant(TREE)
                while not decode_7[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_24
            e = entity_24
            if c:
                wish_24 = 0
                blocked_24_1 = False
                blocked_24_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_24 = 2
                elif e == 2:
                    harvest()
                    entity_24 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_7[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_24 = 1
                entity_24 = 1
        if sdir_22:
            move(East)
            move(North)
            visit_sf_29(swish_22)
            swish_22 = 0
            sblk_22_1 = False
            sblk_22_2 = False
            sblk_22_3 = False
            sdir_22 = False
            if sdir_19:
                move(West)
                visit_sf_25(swish_19)
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(South)
                        visit_sf_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(West)
                        move(South)
                        visit_sf_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                        move(West)
                else:
                    move(West)
                    move(West)
        else:
            swish_22 = 0
            sblk_22_1 = False
            sblk_22_2 = False
            sblk_22_3 = False
            sdir_22 = False
            if sdir_19:
                move(North)
                visit_sf_25(swish_19)
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        move(South)
                        visit_sf_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_19 = 0
                sblk_19_1 = False
                sblk_19_2 = False
                sblk_19_3 = False
                sdir_19 = False
                if swish_13:
                    if swish_13 != entity_18:
                        move(West)
                        visit_sf_18(swish_13)
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(North)
                    else:
                        swish_13 = 0
                        sblk_13_1 = False
                        sblk_13_2 = False
                        sblk_13_3 = False
                        move(West)
                        move(North)
                else:
                    move(West)
                    move(North)
        if growing_19:
            if not can_harvest():
                w = get_water()
                if w < 0.82:
                    if num_items(WEIRD):
                        if num_items(FERT) >= 2:
                            if use_item(FERT):
                                use_item(WEIRD)
                if not can_harvest():
                    if w < 0.9:
                        if num_items(WATER) >= 4:
                            use_item(WATER, 1)
                    while not can_harvest():
                        continue
            harvest()
            c = wish_19
            if c:
                wish_19 = 0
                blocked_19_1 = False
                blocked_19_2 = False
                if c == 2:
                    plant(BUSH)
                entity_19 = c
                growing_19 = 0
            else:
                plant(TREE)
                while not decode_6[get_companion()]():
                    harvest()
                    plant(TREE)
        else:
            c = wish_19
            e = entity_19
            if c:
                wish_19 = 0
                blocked_19_1 = False
                blocked_19_2 = False
                if c == 2:
                    if e != 2:
                        plant(BUSH)
                        entity_19 = 2
                elif e == 2:
                    harvest()
                    entity_19 = 1
            else:
                if e == 2:
                    harvest()
                elif hay_low:
                    harvest()
                plant(TREE)
                while not decode_6[get_companion()]():
                    harvest()
                    plant(TREE)
                growing_19 = 1
                entity_19 = 1
        if swish_16:
            if swish_16 != entity_20:
                move(North)
                visit_sf_20(swish_16)
                swish_16 = 0
                sblk_16_1 = False
                sblk_16_2 = False
                sblk_16_3 = False
                if swish_8:
                    if swish_8 != entity_12:
                        move(West)
                        move(South)
                        visit_sf_12(swish_8)
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(North)
                    else:
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(West)
                else:
                    move(West)
            else:
                swish_16 = 0
                sblk_16_1 = False
                sblk_16_2 = False
                sblk_16_3 = False
                if swish_8:
                    if swish_8 != entity_12:
                        move(West)
                        visit_sf_12(swish_8)
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(North)
                    else:
                        swish_8 = 0
                        sblk_8_1 = False
                        sblk_8_2 = False
                        sblk_8_3 = False
                        move(West)
                        move(North)
                else:
                    move(West)
                    move(North)
        else:
            if swish_8:
                if swish_8 != entity_12:
                    move(West)
                    visit_sf_12(swish_8)
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(North)
                else:
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
    hay_low = True


def sweep_end():
    global swish_0
    global sblk_0_1
    global sblk_0_2
    global sblk_0_3
    global sdir_0
    global swish_1
    global sblk_1_1
    global sblk_1_2
    global sblk_1_3
    global sdir_1
    global swish_2
    global sblk_2_1
    global sblk_2_2
    global sblk_2_3
    global sdir_2
    global swish_3
    global sblk_3_1
    global sblk_3_2
    global sblk_3_3
    global sdir_3
    global swish_4
    global sblk_4_1
    global sblk_4_2
    global sblk_4_3
    global swish_5
    global sblk_5_1
    global sblk_5_2
    global sblk_5_3
    global swish_6
    global sblk_6_1
    global sblk_6_2
    global sblk_6_3
    global sdir_6
    global swish_7
    global sblk_7_1
    global sblk_7_2
    global sblk_7_3
    global swish_8
    global sblk_8_1
    global sblk_8_2
    global sblk_8_3
    global swish_9
    global sblk_9_1
    global sblk_9_2
    global sblk_9_3
    global swish_10
    global sblk_10_1
    global sblk_10_2
    global sblk_10_3
    global swish_11
    global sblk_11_1
    global sblk_11_2
    global sblk_11_3
    global sdir_11
    global swish_12
    global sblk_12_1
    global sblk_12_2
    global sblk_12_3
    global swish_13
    global sblk_13_1
    global sblk_13_2
    global sblk_13_3
    global swish_14
    global sblk_14_1
    global sblk_14_2
    global sblk_14_3
    global swish_15
    global sblk_15_1
    global sblk_15_2
    global sblk_15_3
    global swish_16
    global sblk_16_1
    global sblk_16_2
    global sblk_16_3
    global swish_17
    global sblk_17_1
    global sblk_17_2
    global sblk_17_3
    global sdir_17
    global swish_18
    global sblk_18_1
    global sblk_18_2
    global sblk_18_3
    global sdir_18
    global swish_19
    global sblk_19_1
    global sblk_19_2
    global sblk_19_3
    global sdir_19
    global swish_20
    global sblk_20_1
    global sblk_20_2
    global sblk_20_3
    global swish_21
    global sblk_21_1
    global sblk_21_2
    global sblk_21_3
    global swish_22
    global sblk_22_1
    global sblk_22_2
    global sblk_22_3
    global sdir_22
    global swish_23
    global sblk_23_1
    global sblk_23_2
    global sblk_23_3
    global sdir_23
    if ve_13():
        return True
    if swish_14:
        if swish_14 != entity_20:
            move(East)
            visit_sf_20(swish_14)
            swish_14 = 0
            sblk_14_1 = False
            sblk_14_2 = False
            sblk_14_3 = False
            if swish_9:
                if swish_9 != entity_14:
                    move(West)
                    move(North)
                    visit_sf_14(swish_9)
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                else:
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(North)
            else:
                move(North)
        else:
            swish_14 = 0
            sblk_14_1 = False
            sblk_14_2 = False
            sblk_14_3 = False
            if swish_9:
                if swish_9 != entity_14:
                    move(North)
                    visit_sf_14(swish_9)
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                else:
                    swish_9 = 0
                    sblk_9_1 = False
                    sblk_9_2 = False
                    sblk_9_3 = False
                    move(East)
                    move(North)
            else:
                move(East)
                move(North)
    else:
        if swish_9:
            if swish_9 != entity_14:
                move(North)
                visit_sf_14(swish_9)
                swish_9 = 0
                sblk_9_1 = False
                sblk_9_2 = False
                sblk_9_3 = False
                move(East)
            else:
                swish_9 = 0
                sblk_9_1 = False
                sblk_9_2 = False
                sblk_9_3 = False
                move(East)
                move(North)
        else:
            move(East)
            move(North)
    if ve_21():
        return True
    if swish_20:
        if swish_20 != entity_27:
            move(East)
            visit_sf_27(swish_20)
            swish_20 = 0
            sblk_20_1 = False
            sblk_20_2 = False
            sblk_20_3 = False
            if swish_15:
                if swish_15 != entity_20:
                    move(West)
                    move(South)
                    visit_sf_20(swish_15)
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                else:
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(South)
            else:
                move(South)
        else:
            swish_20 = 0
            sblk_20_1 = False
            sblk_20_2 = False
            sblk_20_3 = False
            if swish_15:
                if swish_15 != entity_20:
                    move(South)
                    visit_sf_20(swish_15)
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                else:
                    swish_15 = 0
                    sblk_15_1 = False
                    sblk_15_2 = False
                    sblk_15_3 = False
                    move(East)
                    move(South)
            else:
                move(East)
                move(South)
    else:
        if swish_15:
            if swish_15 != entity_20:
                move(South)
                visit_sf_20(swish_15)
                swish_15 = 0
                sblk_15_1 = False
                sblk_15_2 = False
                sblk_15_3 = False
                move(East)
            else:
                swish_15 = 0
                sblk_15_1 = False
                sblk_15_2 = False
                sblk_15_3 = False
                move(East)
                move(South)
        else:
            move(East)
            move(South)
    if ve_26():
        return True
    if sdir_23:
        move(East)
        move(North)
        visit_sf_31(swish_23)
        swish_23 = 0
        sblk_23_1 = False
        sblk_23_2 = False
        sblk_23_3 = False
        sdir_23 = False
        if swish_21:
            if swish_21 != entity_27:
                move(West)
                visit_sf_27(swish_21)
                swish_21 = 0
                sblk_21_1 = False
                sblk_21_2 = False
                sblk_21_3 = False
                move(North)
            else:
                swish_21 = 0
                sblk_21_1 = False
                sblk_21_2 = False
                sblk_21_3 = False
                move(West)
                move(North)
        else:
            move(West)
            move(North)
    else:
        swish_23 = 0
        sblk_23_1 = False
        sblk_23_2 = False
        sblk_23_3 = False
        sdir_23 = False
        if swish_21:
            if swish_21 != entity_27:
                move(North)
                visit_sf_27(swish_21)
                swish_21 = 0
                sblk_21_1 = False
                sblk_21_2 = False
                sblk_21_3 = False
                move(North)
            else:
                swish_21 = 0
                sblk_21_1 = False
                sblk_21_2 = False
                sblk_21_3 = False
                move(North)
                move(North)
        else:
            move(North)
            move(North)
    if ve_28():
        return True
    if sdir_18:
        move(West)
        move(North)
        visit_sf_23(swish_18)
        swish_18 = 0
        sblk_18_1 = False
        sblk_18_2 = False
        sblk_18_3 = False
        sdir_18 = False
        if sdir_17:
            move(South)
            visit_sf_22(swish_17)
            swish_17 = 0
            sblk_17_1 = False
            sblk_17_2 = False
            sblk_17_3 = False
            sdir_17 = False
            move(West)
        else:
            swish_17 = 0
            sblk_17_1 = False
            sblk_17_2 = False
            sblk_17_3 = False
            sdir_17 = False
            move(West)
            move(South)
    else:
        swish_18 = 0
        sblk_18_1 = False
        sblk_18_2 = False
        sblk_18_3 = False
        sdir_18 = False
        if sdir_17:
            move(West)
            visit_sf_22(swish_17)
            swish_17 = 0
            sblk_17_1 = False
            sblk_17_2 = False
            sblk_17_3 = False
            sdir_17 = False
            move(West)
        else:
            swish_17 = 0
            sblk_17_1 = False
            sblk_17_2 = False
            sblk_17_3 = False
            sdir_17 = False
            move(West)
            move(West)
    if ve_15():
        return True
    if swish_10:
        if swish_10 != entity_14:
            move(South)
            visit_sf_14(swish_10)
            swish_10 = 0
            sblk_10_1 = False
            sblk_10_2 = False
            sblk_10_3 = False
            if sdir_6:
                move(West)
                move(North)
                visit_sf_9(swish_6)
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(South)
            else:
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(West)
        else:
            swish_10 = 0
            sblk_10_1 = False
            sblk_10_2 = False
            sblk_10_3 = False
            if sdir_6:
                move(West)
                visit_sf_9(swish_6)
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(South)
            else:
                swish_6 = 0
                sblk_6_1 = False
                sblk_6_2 = False
                sblk_6_3 = False
                sdir_6 = False
                move(West)
                move(South)
    else:
        if sdir_6:
            move(West)
            visit_sf_9(swish_6)
            swish_6 = 0
            sblk_6_1 = False
            sblk_6_2 = False
            sblk_6_3 = False
            sdir_6 = False
            move(South)
        else:
            swish_6 = 0
            sblk_6_1 = False
            sblk_6_2 = False
            sblk_6_3 = False
            sdir_6 = False
            move(West)
            move(South)
    if ve_8():
        return True
    if swish_4:
        if swish_4 != entity_7:
            move(South)
            visit_sf_7(swish_4)
            swish_4 = 0
            sblk_4_1 = False
            sblk_4_2 = False
            sblk_4_3 = False
            if sdir_2:
                move(West)
                move(North)
                visit_sf_4(swish_2)
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(South)
            else:
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(West)
        else:
            swish_4 = 0
            sblk_4_1 = False
            sblk_4_2 = False
            sblk_4_3 = False
            if sdir_2:
                move(West)
                visit_sf_4(swish_2)
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(South)
            else:
                swish_2 = 0
                sblk_2_1 = False
                sblk_2_2 = False
                sblk_2_3 = False
                sdir_2 = False
                move(West)
                move(South)
    else:
        if sdir_2:
            move(West)
            visit_sf_4(swish_2)
            swish_2 = 0
            sblk_2_1 = False
            sblk_2_2 = False
            sblk_2_3 = False
            sdir_2 = False
            move(South)
        else:
            swish_2 = 0
            sblk_2_1 = False
            sblk_2_2 = False
            sblk_2_3 = False
            sdir_2 = False
            move(West)
            move(South)
    if ve_3():
        return True
    if swish_5:
        if swish_5 != entity_7:
            move(East)
            visit_sf_7(swish_5)
            swish_5 = 0
            sblk_5_1 = False
            sblk_5_2 = False
            sblk_5_3 = False
            if sdir_0:
                move(West)
                move(South)
                move(South)
                visit_sf_1(swish_0)
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(North)
                    visit_sf_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(North)
            else:
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(West)
                    move(South)
                    visit_sf_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(South)
        else:
            swish_5 = 0
            sblk_5_1 = False
            sblk_5_2 = False
            sblk_5_3 = False
            if sdir_0:
                move(South)
                move(South)
                visit_sf_1(swish_0)
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(North)
                    visit_sf_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(North)
            else:
                swish_0 = 0
                sblk_0_1 = False
                sblk_0_2 = False
                sblk_0_3 = False
                sdir_0 = False
                if sdir_1:
                    move(South)
                    visit_sf_2(swish_1)
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                else:
                    swish_1 = 0
                    sblk_1_1 = False
                    sblk_1_2 = False
                    sblk_1_3 = False
                    sdir_1 = False
                    move(East)
                    move(South)
    else:
        if sdir_0:
            move(South)
            move(South)
            visit_sf_1(swish_0)
            swish_0 = 0
            sblk_0_1 = False
            sblk_0_2 = False
            sblk_0_3 = False
            sdir_0 = False
            if sdir_1:
                move(North)
                visit_sf_2(swish_1)
                swish_1 = 0
                sblk_1_1 = False
                sblk_1_2 = False
                sblk_1_3 = False
                sdir_1 = False
                move(East)
            else:
                swish_1 = 0
                sblk_1_1 = False
                sblk_1_2 = False
                sblk_1_3 = False
                sdir_1 = False
                move(East)
                move(North)
        else:
            swish_0 = 0
            sblk_0_1 = False
            sblk_0_2 = False
            sblk_0_3 = False
            sdir_0 = False
            if sdir_1:
                move(South)
                visit_sf_2(swish_1)
                swish_1 = 0
                sblk_1_1 = False
                sblk_1_2 = False
                sblk_1_3 = False
                sdir_1 = False
                move(East)
            else:
                swish_1 = 0
                sblk_1_1 = False
                sblk_1_2 = False
                sblk_1_3 = False
                sdir_1 = False
                move(East)
                move(South)
    if ve_6():
        return True
    if swish_7:
        if swish_7 != entity_12:
            move(East)
            visit_sf_12(swish_7)
            swish_7 = 0
            sblk_7_1 = False
            sblk_7_2 = False
            sblk_7_3 = False
            if sdir_3:
                move(West)
                move(South)
                visit_sf_5(swish_3)
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
            else:
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(South)
        else:
            swish_7 = 0
            sblk_7_1 = False
            sblk_7_2 = False
            sblk_7_3 = False
            if sdir_3:
                move(South)
                visit_sf_5(swish_3)
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
            else:
                swish_3 = 0
                sblk_3_1 = False
                sblk_3_2 = False
                sblk_3_3 = False
                sdir_3 = False
                move(East)
                move(South)
    else:
        if sdir_3:
            move(South)
            visit_sf_5(swish_3)
            swish_3 = 0
            sblk_3_1 = False
            sblk_3_2 = False
            sblk_3_3 = False
            sdir_3 = False
            move(East)
        else:
            swish_3 = 0
            sblk_3_1 = False
            sblk_3_2 = False
            sblk_3_3 = False
            sdir_3 = False
            move(East)
            move(South)
    if ve_11():
        return True
    if sdir_11:
        move(East)
        move(South)
        visit_sf_17(swish_11)
        swish_11 = 0
        sblk_11_1 = False
        sblk_11_2 = False
        sblk_11_3 = False
        sdir_11 = False
        if swish_12:
            if swish_12 != entity_18:
                move(North)
                visit_sf_18(swish_12)
                swish_12 = 0
                sblk_12_1 = False
                sblk_12_2 = False
                sblk_12_3 = False
                move(East)
            else:
                swish_12 = 0
                sblk_12_1 = False
                sblk_12_2 = False
                sblk_12_3 = False
                move(East)
                move(North)
        else:
            move(East)
            move(North)
    else:
        swish_11 = 0
        sblk_11_1 = False
        sblk_11_2 = False
        sblk_11_3 = False
        sdir_11 = False
        if swish_12:
            if swish_12 != entity_18:
                move(East)
                visit_sf_18(swish_12)
                swish_12 = 0
                sblk_12_1 = False
                sblk_12_2 = False
                sblk_12_3 = False
                move(East)
            else:
                swish_12 = 0
                sblk_12_1 = False
                sblk_12_2 = False
                sblk_12_3 = False
                move(East)
                move(East)
        else:
            move(East)
            move(East)
    if ve_24():
        return True
    if sdir_22:
        move(East)
        move(North)
        visit_sf_29(swish_22)
        swish_22 = 0
        sblk_22_1 = False
        sblk_22_2 = False
        sblk_22_3 = False
        sdir_22 = False
        if sdir_19:
            move(West)
            visit_sf_25(swish_19)
            swish_19 = 0
            sblk_19_1 = False
            sblk_19_2 = False
            sblk_19_3 = False
            sdir_19 = False
            if swish_13:
                if swish_13 != entity_18:
                    move(West)
                    move(South)
                    visit_sf_18(swish_13)
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(North)
                else:
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(West)
            else:
                move(West)
        else:
            swish_19 = 0
            sblk_19_1 = False
            sblk_19_2 = False
            sblk_19_3 = False
            sdir_19 = False
            if swish_13:
                if swish_13 != entity_18:
                    move(West)
                    move(West)
                    move(South)
                    visit_sf_18(swish_13)
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(North)
                else:
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(West)
                    move(West)
            else:
                move(West)
                move(West)
    else:
        swish_22 = 0
        sblk_22_1 = False
        sblk_22_2 = False
        sblk_22_3 = False
        sdir_22 = False
        if sdir_19:
            move(North)
            visit_sf_25(swish_19)
            swish_19 = 0
            sblk_19_1 = False
            sblk_19_2 = False
            sblk_19_3 = False
            sdir_19 = False
            if swish_13:
                if swish_13 != entity_18:
                    move(West)
                    move(South)
                    visit_sf_18(swish_13)
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(North)
                else:
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(West)
            else:
                move(West)
        else:
            swish_19 = 0
            sblk_19_1 = False
            sblk_19_2 = False
            sblk_19_3 = False
            sdir_19 = False
            if swish_13:
                if swish_13 != entity_18:
                    move(West)
                    visit_sf_18(swish_13)
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(North)
                else:
                    swish_13 = 0
                    sblk_13_1 = False
                    sblk_13_2 = False
                    sblk_13_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
    if ve_19():
        return True
    if swish_16:
        if swish_16 != entity_20:
            move(North)
            visit_sf_20(swish_16)
            swish_16 = 0
            sblk_16_1 = False
            sblk_16_2 = False
            sblk_16_3 = False
            if swish_8:
                if swish_8 != entity_12:
                    move(West)
                    move(South)
                    visit_sf_12(swish_8)
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(North)
                else:
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(West)
            else:
                move(West)
        else:
            swish_16 = 0
            sblk_16_1 = False
            sblk_16_2 = False
            sblk_16_3 = False
            if swish_8:
                if swish_8 != entity_12:
                    move(West)
                    visit_sf_12(swish_8)
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(North)
                else:
                    swish_8 = 0
                    sblk_8_1 = False
                    sblk_8_2 = False
                    sblk_8_3 = False
                    move(West)
                    move(North)
            else:
                move(West)
                move(North)
    else:
        if swish_8:
            if swish_8 != entity_12:
                move(West)
                visit_sf_12(swish_8)
                swish_8 = 0
                sblk_8_1 = False
                sblk_8_2 = False
                sblk_8_3 = False
                move(North)
            else:
                swish_8 = 0
                sblk_8_1 = False
                sblk_8_2 = False
                sblk_8_3 = False
                move(West)
                move(North)
        else:
            move(West)
            move(North)
    return False


def build_decodes(x, y):
    global decode_0
    global decode_1
    global decode_2
    global decode_3
    global decode_4
    global decode_5
    global decode_6
    global decode_7
    x_5 = (x + (-5)) % 32
    x_6 = (x + (-4)) % 32
    x_7 = (x + (-3)) % 32
    x_8 = (x + (-2)) % 32
    x_9 = (x + (-1)) % 32
    x_10 = (x + (0)) % 32
    x_11 = (x + (1)) % 32
    x_12 = (x + (2)) % 32
    x_13 = (x + (3)) % 32
    x_14 = (x + (4)) % 32
    x_15 = (x + (5)) % 32
    y_5 = (y + (-5)) % 32
    y_6 = (y + (-4)) % 32
    y_7 = (y + (-3)) % 32
    y_8 = (y + (-2)) % 32
    y_9 = (y + (-1)) % 32
    y_10 = (y + (0)) % 32
    y_11 = (y + (1)) % 32
    y_12 = (y + (2)) % 32
    y_13 = (y + (3)) % 32
    y_14 = (y + (4)) % 32
    y_15 = (y + (5)) % 32
    p_0 = (x_5, y_10)
    p_1 = (x_6, y_9)
    p_2 = (x_6, y_10)
    p_3 = (x_6, y_11)
    p_4 = (x_7, y_8)
    p_5 = (x_7, y_9)
    p_6 = (x_7, y_10)
    p_7 = (x_7, y_11)
    p_8 = (x_7, y_12)
    p_9 = (x_8, y_7)
    p_10 = (x_8, y_8)
    p_11 = (x_8, y_9)
    p_12 = (x_8, y_10)
    p_13 = (x_8, y_11)
    p_14 = (x_8, y_12)
    p_15 = (x_8, y_13)
    p_16 = (x_9, y_6)
    p_17 = (x_9, y_7)
    p_18 = (x_9, y_8)
    p_19 = (x_9, y_9)
    p_20 = (x_9, y_10)
    p_21 = (x_9, y_11)
    p_22 = (x_9, y_12)
    p_23 = (x_9, y_13)
    p_24 = (x_9, y_14)
    p_25 = (x_10, y_5)
    p_26 = (x_10, y_6)
    p_27 = (x_10, y_7)
    p_28 = (x_10, y_8)
    p_29 = (x_10, y_9)
    p_30 = (x_10, y_10)
    p_31 = (x_10, y_11)
    p_32 = (x_10, y_12)
    p_33 = (x_10, y_13)
    p_34 = (x_10, y_14)
    p_35 = (x_10, y_15)
    p_36 = (x_11, y_6)
    p_37 = (x_11, y_7)
    p_38 = (x_11, y_8)
    p_39 = (x_11, y_9)
    p_40 = (x_11, y_10)
    p_41 = (x_11, y_11)
    p_42 = (x_11, y_12)
    p_43 = (x_11, y_13)
    p_44 = (x_11, y_14)
    p_45 = (x_12, y_5)
    p_46 = (x_12, y_6)
    p_47 = (x_12, y_7)
    p_48 = (x_12, y_8)
    p_49 = (x_12, y_9)
    p_50 = (x_12, y_10)
    p_51 = (x_12, y_11)
    p_52 = (x_12, y_12)
    p_53 = (x_12, y_13)
    p_54 = (x_12, y_14)
    p_55 = (x_12, y_15)
    p_56 = (x_13, y_6)
    p_57 = (x_13, y_7)
    p_58 = (x_13, y_8)
    p_59 = (x_13, y_9)
    p_60 = (x_13, y_10)
    p_61 = (x_13, y_11)
    p_62 = (x_13, y_12)
    p_63 = (x_13, y_13)
    p_64 = (x_13, y_14)
    p_65 = (x_14, y_7)
    p_66 = (x_14, y_8)
    p_67 = (x_14, y_9)
    p_68 = (x_14, y_10)
    p_69 = (x_14, y_11)
    p_70 = (x_14, y_12)
    p_71 = (x_14, y_13)
    p_72 = (x_15, y_8)
    p_73 = (x_15, y_10)
    p_74 = (x_15, y_12)
    decode_0 = {
        (Entities.Grass, p_6): reuse_grass,
        (Entities.Bush, p_6): reject,
        (Entities.Carrot, p_6): reject,
        (Entities.Grass, p_11): claim_s_1_1,
        (Entities.Bush, p_11): claim_s_1_2,
        (Entities.Carrot, p_11): claim_s_1_3,
        (Entities.Grass, p_12): claim_c_3_1,
        (Entities.Bush, p_12): claim_c_3_2,
        (Entities.Carrot, p_12): reject,
        (Entities.Grass, p_13): claim_s_2_1,
        (Entities.Bush, p_13): claim_s_2_2,
        (Entities.Carrot, p_13): claim_s_2_3,
        (Entities.Grass, p_18): claim_s_3_1,
        (Entities.Bush, p_18): claim_s_3_2,
        (Entities.Carrot, p_18): claim_s_3_3,
        (Entities.Grass, p_19): claim_c_6_1,
        (Entities.Bush, p_19): claim_c_6_2,
        (Entities.Carrot, p_19): reject,
        (Entities.Grass, p_20): claim_s_5_1,
        (Entities.Bush, p_20): claim_s_5_2,
        (Entities.Carrot, p_20): claim_s_5_3,
        (Entities.Grass, p_21): claim_c_8_1,
        (Entities.Bush, p_21): claim_c_8_2,
        (Entities.Carrot, p_21): reject,
        (Entities.Grass, p_22): claim_s_6_1,
        (Entities.Bush, p_22): claim_s_6_2,
        (Entities.Carrot, p_22): claim_s_6_3,
        (Entities.Grass, p_27): reuse_grass,
        (Entities.Bush, p_27): reject,
        (Entities.Carrot, p_27): reject,
        (Entities.Grass, p_28): claim_c_11_1,
        (Entities.Bush, p_28): claim_c_11_2,
        (Entities.Carrot, p_28): reject,
        (Entities.Grass, p_29): claim_s_8_1,
        (Entities.Bush, p_29): claim_s_8_2,
        (Entities.Carrot, p_29): claim_s_8_3,
        (Entities.Grass, p_31): claim_s_10_1,
        (Entities.Bush, p_31): claim_s_10_2,
        (Entities.Carrot, p_31): claim_s_10_3,
        (Entities.Grass, p_32): claim_c_15_1,
        (Entities.Bush, p_32): claim_c_15_2,
        (Entities.Carrot, p_32): reject,
        (Entities.Grass, p_33): reuse_grass,
        (Entities.Bush, p_33): reject,
        (Entities.Carrot, p_33): reject,
        (Entities.Grass, p_38): claim_s_13_1,
        (Entities.Bush, p_38): claim_s_13_2,
        (Entities.Carrot, p_38): claim_s_13_3,
        (Entities.Grass, p_39): claim_c_19_1,
        (Entities.Bush, p_39): claim_c_19_2,
        (Entities.Carrot, p_39): reject,
        (Entities.Grass, p_40): claim_s_16_1,
        (Entities.Bush, p_40): claim_s_16_2,
        (Entities.Carrot, p_40): claim_s_16_3,
        (Entities.Grass, p_41): claim_c_21_1,
        (Entities.Bush, p_41): claim_c_21_2,
        (Entities.Carrot, p_41): reject,
        (Entities.Grass, p_42): claim_s_17_1,
        (Entities.Bush, p_42): claim_s_17_2,
        (Entities.Carrot, p_42): claim_s_17_3,
        (Entities.Grass, p_49): claim_s_19_1,
        (Entities.Bush, p_49): claim_s_19_2,
        (Entities.Carrot, p_49): claim_s_19_3,
        (Entities.Grass, p_50): claim_c_26_1,
        (Entities.Bush, p_50): claim_c_26_2,
        (Entities.Carrot, p_50): reject,
        (Entities.Grass, p_51): claim_s_21_1,
        (Entities.Bush, p_51): claim_s_21_2,
        (Entities.Carrot, p_51): claim_s_21_3,
        (Entities.Grass, p_60): reuse_grass,
        (Entities.Bush, p_60): reject,
        (Entities.Carrot, p_60): reject,
    }
    decode_1 = {
        (Entities.Grass, p_13): claim_s_2_1,
        (Entities.Bush, p_13): claim_s_2_2,
        (Entities.Carrot, p_13): claim_s_2_3,
        (Entities.Grass, p_20): claim_s_5_1,
        (Entities.Bush, p_20): claim_s_5_2,
        (Entities.Carrot, p_20): claim_s_5_3,
        (Entities.Grass, p_21): claim_c_8_1,
        (Entities.Bush, p_21): claim_c_8_2,
        (Entities.Carrot, p_21): reject,
        (Entities.Grass, p_22): claim_s_6_1,
        (Entities.Bush, p_22): claim_s_6_2,
        (Entities.Carrot, p_22): claim_s_6_3,
        (Entities.Grass, p_29): claim_s_8_1,
        (Entities.Bush, p_29): claim_s_8_2,
        (Entities.Carrot, p_29): claim_s_8_3,
        (Entities.Grass, p_30): claim_c_13_1,
        (Entities.Bush, p_30): claim_c_13_2,
        (Entities.Carrot, p_30): reject,
        (Entities.Grass, p_31): claim_s_9_1,
        (Entities.Bush, p_31): claim_s_9_2,
        (Entities.Carrot, p_31): claim_s_9_3,
        (Entities.Grass, p_32): claim_c_15_1,
        (Entities.Bush, p_32): claim_c_15_2,
        (Entities.Carrot, p_32): reject,
        (Entities.Grass, p_33): reuse_grass,
        (Entities.Bush, p_33): reject,
        (Entities.Carrot, p_33): reject,
        (Entities.Grass, p_38): claim_s_13_1,
        (Entities.Bush, p_38): claim_s_13_2,
        (Entities.Carrot, p_38): claim_s_13_3,
        (Entities.Grass, p_39): claim_c_19_1,
        (Entities.Bush, p_39): claim_c_19_2,
        (Entities.Carrot, p_39): reject,
        (Entities.Grass, p_40): claim_s_14_1,
        (Entities.Bush, p_40): claim_s_14_2,
        (Entities.Carrot, p_40): claim_s_14_3,
        (Entities.Grass, p_42): claim_s_17_1,
        (Entities.Bush, p_42): claim_s_17_2,
        (Entities.Carrot, p_42): claim_s_17_3,
        (Entities.Grass, p_43): claim_s_18_1,
        (Entities.Bush, p_43): claim_s_18_2,
        (Entities.Carrot, p_43): claim_s_18_3,
        (Entities.Grass, p_44): reject,
        (Entities.Bush, p_44): reject,
        (Entities.Carrot, p_44): reject,
        (Entities.Grass, p_49): claim_s_19_1,
        (Entities.Bush, p_49): claim_s_19_2,
        (Entities.Carrot, p_49): claim_s_19_3,
        (Entities.Grass, p_50): claim_c_26_1,
        (Entities.Bush, p_50): claim_c_26_2,
        (Entities.Carrot, p_50): reject,
        (Entities.Grass, p_51): claim_s_21_1,
        (Entities.Bush, p_51): claim_s_21_2,
        (Entities.Carrot, p_51): claim_s_21_3,
        (Entities.Grass, p_52): claim_c_28_1,
        (Entities.Bush, p_52): claim_c_28_2,
        (Entities.Carrot, p_52): reject,
        (Entities.Grass, p_53): reuse_grass,
        (Entities.Bush, p_53): reject,
        (Entities.Carrot, p_53): reject,
        (Entities.Grass, p_60): reuse_grass,
        (Entities.Bush, p_60): reject,
        (Entities.Carrot, p_60): reject,
        (Entities.Grass, p_61): claim_s_23_1,
        (Entities.Bush, p_61): claim_s_23_2,
        (Entities.Carrot, p_61): claim_s_23_3,
        (Entities.Grass, p_62): reuse_grass,
        (Entities.Bush, p_62): reject,
        (Entities.Carrot, p_62): reject,
        (Entities.Grass, p_69): reject,
        (Entities.Bush, p_69): reject,
        (Entities.Carrot, p_69): reject,
    }
    decode_2 = {
        (Entities.Grass, p_20): claim_s_5_1,
        (Entities.Bush, p_20): claim_s_5_2,
        (Entities.Carrot, p_20): claim_s_5_3,
        (Entities.Grass, p_29): claim_s_8_1,
        (Entities.Bush, p_29): claim_s_8_2,
        (Entities.Carrot, p_29): claim_s_8_3,
        (Entities.Grass, p_30): claim_c_13_1,
        (Entities.Bush, p_30): claim_c_13_2,
        (Entities.Carrot, p_30): reject,
        (Entities.Grass, p_31): claim_s_9_1,
        (Entities.Bush, p_31): claim_s_9_2,
        (Entities.Carrot, p_31): claim_s_9_3,
        (Entities.Grass, p_38): claim_s_13_1,
        (Entities.Bush, p_38): claim_s_13_2,
        (Entities.Carrot, p_38): claim_s_13_3,
        (Entities.Grass, p_39): claim_c_19_1,
        (Entities.Bush, p_39): claim_c_19_2,
        (Entities.Carrot, p_39): reject,
        (Entities.Grass, p_40): claim_s_15_1,
        (Entities.Bush, p_40): claim_s_15_2,
        (Entities.Carrot, p_40): claim_s_15_3,
        (Entities.Grass, p_41): claim_c_21_1,
        (Entities.Bush, p_41): claim_c_21_2,
        (Entities.Carrot, p_41): reject,
        (Entities.Grass, p_42): claim_s_17_1,
        (Entities.Bush, p_42): claim_s_17_2,
        (Entities.Carrot, p_42): claim_s_17_3,
        (Entities.Grass, p_47): reject,
        (Entities.Bush, p_47): reject,
        (Entities.Carrot, p_47): reject,
        (Entities.Grass, p_48): claim_c_24_1,
        (Entities.Bush, p_48): claim_c_24_2,
        (Entities.Carrot, p_48): reject,
        (Entities.Grass, p_49): claim_s_19_1,
        (Entities.Bush, p_49): claim_s_19_2,
        (Entities.Carrot, p_49): claim_s_19_3,
        (Entities.Grass, p_51): claim_s_20_1,
        (Entities.Bush, p_51): claim_s_20_2,
        (Entities.Carrot, p_51): claim_s_20_3,
        (Entities.Grass, p_52): claim_c_28_1,
        (Entities.Bush, p_52): claim_c_28_2,
        (Entities.Carrot, p_52): reject,
        (Entities.Grass, p_53): reuse_grass,
        (Entities.Bush, p_53): reject,
        (Entities.Carrot, p_53): reject,
        (Entities.Grass, p_58): reject,
        (Entities.Bush, p_58): reject,
        (Entities.Carrot, p_58): reject,
        (Entities.Grass, p_59): claim_s_22_1,
        (Entities.Bush, p_59): claim_s_22_2,
        (Entities.Carrot, p_59): claim_s_22_3,
        (Entities.Grass, p_60): reuse_grass,
        (Entities.Bush, p_60): reject,
        (Entities.Carrot, p_60): reject,
        (Entities.Grass, p_61): claim_s_23_1,
        (Entities.Bush, p_61): claim_s_23_2,
        (Entities.Carrot, p_61): claim_s_23_3,
        (Entities.Grass, p_62): reuse_grass,
        (Entities.Bush, p_62): reject,
        (Entities.Carrot, p_62): reject,
        (Entities.Grass, p_67): reuse_grass,
        (Entities.Bush, p_67): reject,
        (Entities.Carrot, p_67): reject,
        (Entities.Grass, p_68): reject,
        (Entities.Bush, p_68): reject,
        (Entities.Carrot, p_68): reject,
        (Entities.Grass, p_69): reject,
        (Entities.Bush, p_69): reject,
        (Entities.Carrot, p_69): reject,
        (Entities.Grass, p_73): reject,
        (Entities.Bush, p_73): reject,
        (Entities.Carrot, p_73): reject,
    }
    decode_3 = {
        (Entities.Grass, p_8): reject,
        (Entities.Bush, p_8): reject,
        (Entities.Carrot, p_8): reject,
        (Entities.Grass, p_13): claim_s_2_1,
        (Entities.Bush, p_13): claim_s_2_2,
        (Entities.Carrot, p_13): claim_s_2_3,
        (Entities.Grass, p_14): reject,
        (Entities.Bush, p_14): reject,
        (Entities.Carrot, p_14): reject,
        (Entities.Grass, p_15): reject,
        (Entities.Bush, p_15): reject,
        (Entities.Carrot, p_15): reject,
        (Entities.Grass, p_20): claim_s_5_1,
        (Entities.Bush, p_20): claim_s_5_2,
        (Entities.Carrot, p_20): claim_s_5_3,
        (Entities.Grass, p_21): claim_c_8_1,
        (Entities.Bush, p_21): claim_c_8_2,
        (Entities.Carrot, p_21): reject,
        (Entities.Grass, p_22): claim_s_6_1,
        (Entities.Bush, p_22): claim_s_6_2,
        (Entities.Carrot, p_22): claim_s_6_3,
        (Entities.Grass, p_23): reject,
        (Entities.Bush, p_23): reject,
        (Entities.Carrot, p_23): reject,
        (Entities.Grass, p_24): reuse_grass,
        (Entities.Bush, p_24): reject,
        (Entities.Carrot, p_24): reject,
        (Entities.Grass, p_29): claim_s_8_1,
        (Entities.Bush, p_29): claim_s_8_2,
        (Entities.Carrot, p_29): claim_s_8_3,
        (Entities.Grass, p_30): claim_c_13_1,
        (Entities.Bush, p_30): claim_c_13_2,
        (Entities.Carrot, p_30): reject,
        (Entities.Grass, p_31): claim_s_9_1,
        (Entities.Bush, p_31): claim_s_9_2,
        (Entities.Carrot, p_31): claim_s_9_3,
        (Entities.Grass, p_32): claim_c_15_1,
        (Entities.Bush, p_32): claim_c_15_2,
        (Entities.Carrot, p_32): reject,
        (Entities.Grass, p_33): reuse_grass,
        (Entities.Bush, p_33): reject,
        (Entities.Carrot, p_33): reject,
        (Entities.Grass, p_34): reject,
        (Entities.Bush, p_34): reject,
        (Entities.Carrot, p_34): reject,
        (Entities.Grass, p_35): reject,
        (Entities.Bush, p_35): reject,
        (Entities.Carrot, p_35): reject,
        (Entities.Grass, p_40): claim_s_15_1,
        (Entities.Bush, p_40): claim_s_15_2,
        (Entities.Carrot, p_40): claim_s_15_3,
        (Entities.Grass, p_41): claim_c_21_1,
        (Entities.Bush, p_41): claim_c_21_2,
        (Entities.Carrot, p_41): reject,
        (Entities.Grass, p_42): claim_s_17_1,
        (Entities.Bush, p_42): claim_s_17_2,
        (Entities.Carrot, p_42): claim_s_17_3,
        (Entities.Grass, p_43): claim_s_18_1,
        (Entities.Bush, p_43): claim_s_18_2,
        (Entities.Carrot, p_43): claim_s_18_3,
        (Entities.Grass, p_44): reject,
        (Entities.Bush, p_44): reject,
        (Entities.Carrot, p_44): reject,
        (Entities.Grass, p_49): claim_s_19_1,
        (Entities.Bush, p_49): claim_s_19_2,
        (Entities.Carrot, p_49): claim_s_19_3,
        (Entities.Grass, p_50): claim_c_26_1,
        (Entities.Bush, p_50): claim_c_26_2,
        (Entities.Carrot, p_50): reject,
        (Entities.Grass, p_51): claim_s_21_1,
        (Entities.Bush, p_51): claim_s_21_2,
        (Entities.Carrot, p_51): claim_s_21_3,
        (Entities.Grass, p_52): claim_c_28_1,
        (Entities.Bush, p_52): claim_c_28_2,
        (Entities.Carrot, p_52): reject,
        (Entities.Grass, p_53): reuse_grass,
        (Entities.Bush, p_53): reject,
        (Entities.Carrot, p_53): reject,
        (Entities.Grass, p_54): reject,
        (Entities.Bush, p_54): reject,
        (Entities.Carrot, p_54): reject,
        (Entities.Grass, p_55): reject,
        (Entities.Bush, p_55): reject,
        (Entities.Carrot, p_55): reject,
        (Entities.Grass, p_60): reuse_grass,
        (Entities.Bush, p_60): reject,
        (Entities.Carrot, p_60): reject,
        (Entities.Grass, p_61): claim_s_23_1,
        (Entities.Bush, p_61): claim_s_23_2,
        (Entities.Carrot, p_61): claim_s_23_3,
        (Entities.Grass, p_62): reuse_grass,
        (Entities.Bush, p_62): reject,
        (Entities.Carrot, p_62): reject,
        (Entities.Grass, p_63): reject,
        (Entities.Bush, p_63): reject,
        (Entities.Carrot, p_63): reject,
        (Entities.Grass, p_64): reject,
        (Entities.Bush, p_64): reject,
        (Entities.Carrot, p_64): reject,
        (Entities.Grass, p_69): reject,
        (Entities.Bush, p_69): reject,
        (Entities.Carrot, p_69): reject,
        (Entities.Grass, p_70): reject,
        (Entities.Bush, p_70): reject,
        (Entities.Carrot, p_70): reject,
        (Entities.Grass, p_71): reject,
        (Entities.Bush, p_71): reject,
        (Entities.Carrot, p_71): reject,
        (Entities.Grass, p_74): reject,
        (Entities.Bush, p_74): reject,
        (Entities.Carrot, p_74): reject,
    }
    decode_4 = {
        (Entities.Grass, p_1): reject,
        (Entities.Bush, p_1): reject,
        (Entities.Carrot, p_1): reject,
        (Entities.Grass, p_3): reuse_grass,
        (Entities.Bush, p_3): reject,
        (Entities.Carrot, p_3): reject,
        (Entities.Grass, p_4): reuse_grass,
        (Entities.Bush, p_4): reject,
        (Entities.Carrot, p_4): reject,
        (Entities.Grass, p_5): reject,
        (Entities.Bush, p_5): reject,
        (Entities.Carrot, p_5): reject,
        (Entities.Grass, p_6): reuse_grass,
        (Entities.Bush, p_6): reject,
        (Entities.Carrot, p_6): reject,
        (Entities.Grass, p_7): reject,
        (Entities.Bush, p_7): reject,
        (Entities.Carrot, p_7): reject,
        (Entities.Grass, p_8): reject,
        (Entities.Bush, p_8): reject,
        (Entities.Carrot, p_8): reject,
        (Entities.Grass, p_9): reuse_grass,
        (Entities.Bush, p_9): reject,
        (Entities.Carrot, p_9): reject,
        (Entities.Grass, p_10): claim_s_0_1,
        (Entities.Bush, p_10): claim_s_0_2,
        (Entities.Carrot, p_10): claim_s_0_3,
        (Entities.Grass, p_11): claim_s_1_1,
        (Entities.Bush, p_11): claim_s_1_2,
        (Entities.Carrot, p_11): claim_s_1_3,
        (Entities.Grass, p_12): claim_c_3_1,
        (Entities.Bush, p_12): claim_c_3_2,
        (Entities.Carrot, p_12): reject,
        (Entities.Grass, p_13): claim_s_2_1,
        (Entities.Bush, p_13): claim_s_2_2,
        (Entities.Carrot, p_13): claim_s_2_3,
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
        (Entities.Grass, p_18): claim_s_3_1,
        (Entities.Bush, p_18): claim_s_3_2,
        (Entities.Carrot, p_18): claim_s_3_3,
        (Entities.Grass, p_19): claim_c_6_1,
        (Entities.Bush, p_19): claim_c_6_2,
        (Entities.Carrot, p_19): reject,
        (Entities.Grass, p_20): claim_s_5_1,
        (Entities.Bush, p_20): claim_s_5_2,
        (Entities.Carrot, p_20): claim_s_5_3,
        (Entities.Grass, p_21): claim_c_8_1,
        (Entities.Bush, p_21): claim_c_8_2,
        (Entities.Carrot, p_21): reject,
        (Entities.Grass, p_22): claim_s_6_1,
        (Entities.Bush, p_22): claim_s_6_2,
        (Entities.Carrot, p_22): claim_s_6_3,
        (Entities.Grass, p_23): reject,
        (Entities.Bush, p_23): reject,
        (Entities.Carrot, p_23): reject,
        (Entities.Grass, p_24): reuse_grass,
        (Entities.Bush, p_24): reject,
        (Entities.Carrot, p_24): reject,
        (Entities.Grass, p_27): reuse_grass,
        (Entities.Bush, p_27): reject,
        (Entities.Carrot, p_27): reject,
        (Entities.Grass, p_28): claim_c_11_1,
        (Entities.Bush, p_28): claim_c_11_2,
        (Entities.Carrot, p_28): reject,
        (Entities.Grass, p_29): claim_s_8_1,
        (Entities.Bush, p_29): claim_s_8_2,
        (Entities.Carrot, p_29): claim_s_8_3,
        (Entities.Grass, p_30): claim_c_13_1,
        (Entities.Bush, p_30): claim_c_13_2,
        (Entities.Carrot, p_30): reject,
        (Entities.Grass, p_31): claim_s_10_1,
        (Entities.Bush, p_31): claim_s_10_2,
        (Entities.Carrot, p_31): claim_s_10_3,
        (Entities.Grass, p_32): claim_c_15_1,
        (Entities.Bush, p_32): claim_c_15_2,
        (Entities.Carrot, p_32): reject,
        (Entities.Grass, p_33): reuse_grass,
        (Entities.Bush, p_33): reject,
        (Entities.Carrot, p_33): reject,
        (Entities.Grass, p_38): claim_s_13_1,
        (Entities.Bush, p_38): claim_s_13_2,
        (Entities.Carrot, p_38): claim_s_13_3,
        (Entities.Grass, p_39): claim_c_19_1,
        (Entities.Bush, p_39): claim_c_19_2,
        (Entities.Carrot, p_39): reject,
        (Entities.Grass, p_40): claim_s_15_1,
        (Entities.Bush, p_40): claim_s_15_2,
        (Entities.Carrot, p_40): claim_s_15_3,
        (Entities.Grass, p_41): claim_c_21_1,
        (Entities.Bush, p_41): claim_c_21_2,
        (Entities.Carrot, p_41): reject,
        (Entities.Grass, p_42): claim_s_17_1,
        (Entities.Bush, p_42): claim_s_17_2,
        (Entities.Carrot, p_42): claim_s_17_3,
        (Entities.Grass, p_49): claim_s_19_1,
        (Entities.Bush, p_49): claim_s_19_2,
        (Entities.Carrot, p_49): claim_s_19_3,
        (Entities.Grass, p_51): claim_s_21_1,
        (Entities.Bush, p_51): claim_s_21_2,
        (Entities.Carrot, p_51): claim_s_21_3,
    }
    decode_5 = {
        (Entities.Grass, p_0): reject,
        (Entities.Bush, p_0): reject,
        (Entities.Carrot, p_0): reject,
        (Entities.Grass, p_1): reject,
        (Entities.Bush, p_1): reject,
        (Entities.Carrot, p_1): reject,
        (Entities.Grass, p_2): reject,
        (Entities.Bush, p_2): reject,
        (Entities.Carrot, p_2): reject,
        (Entities.Grass, p_3): reuse_grass,
        (Entities.Bush, p_3): reject,
        (Entities.Carrot, p_3): reject,
        (Entities.Grass, p_4): reuse_grass,
        (Entities.Bush, p_4): reject,
        (Entities.Carrot, p_4): reject,
        (Entities.Grass, p_5): reject,
        (Entities.Bush, p_5): reject,
        (Entities.Carrot, p_5): reject,
        (Entities.Grass, p_6): reuse_grass,
        (Entities.Bush, p_6): reject,
        (Entities.Carrot, p_6): reject,
        (Entities.Grass, p_7): reject,
        (Entities.Bush, p_7): reject,
        (Entities.Carrot, p_7): reject,
        (Entities.Grass, p_8): reject,
        (Entities.Bush, p_8): reject,
        (Entities.Carrot, p_8): reject,
        (Entities.Grass, p_9): reuse_grass,
        (Entities.Bush, p_9): reject,
        (Entities.Carrot, p_9): reject,
        (Entities.Grass, p_10): claim_s_0_1,
        (Entities.Bush, p_10): claim_s_0_2,
        (Entities.Carrot, p_10): claim_s_0_3,
        (Entities.Grass, p_11): claim_s_1_1,
        (Entities.Bush, p_11): claim_s_1_2,
        (Entities.Carrot, p_11): claim_s_1_3,
        (Entities.Grass, p_13): claim_s_2_1,
        (Entities.Bush, p_13): claim_s_2_2,
        (Entities.Carrot, p_13): claim_s_2_3,
        (Entities.Grass, p_14): reject,
        (Entities.Bush, p_14): reject,
        (Entities.Carrot, p_14): reject,
        (Entities.Grass, p_15): reject,
        (Entities.Bush, p_15): reject,
        (Entities.Carrot, p_15): reject,
        (Entities.Grass, p_18): claim_s_3_1,
        (Entities.Bush, p_18): claim_s_3_2,
        (Entities.Carrot, p_18): claim_s_3_3,
        (Entities.Grass, p_19): claim_c_6_1,
        (Entities.Bush, p_19): claim_c_6_2,
        (Entities.Carrot, p_19): reject,
        (Entities.Grass, p_20): claim_s_4_1,
        (Entities.Bush, p_20): claim_s_4_2,
        (Entities.Carrot, p_20): claim_s_4_3,
        (Entities.Grass, p_21): claim_c_8_1,
        (Entities.Bush, p_21): claim_c_8_2,
        (Entities.Carrot, p_21): reject,
        (Entities.Grass, p_22): claim_s_6_1,
        (Entities.Bush, p_22): claim_s_6_2,
        (Entities.Carrot, p_22): claim_s_6_3,
        (Entities.Grass, p_29): claim_s_8_1,
        (Entities.Bush, p_29): claim_s_8_2,
        (Entities.Carrot, p_29): claim_s_8_3,
        (Entities.Grass, p_30): claim_c_13_1,
        (Entities.Bush, p_30): claim_c_13_2,
        (Entities.Carrot, p_30): reject,
        (Entities.Grass, p_31): claim_s_10_1,
        (Entities.Bush, p_31): claim_s_10_2,
        (Entities.Carrot, p_31): claim_s_10_3,
        (Entities.Grass, p_40): claim_s_15_1,
        (Entities.Bush, p_40): claim_s_15_2,
        (Entities.Carrot, p_40): claim_s_15_3,
    }
    decode_6 = {
        (Entities.Grass, p_4): reuse_grass,
        (Entities.Bush, p_4): reject,
        (Entities.Carrot, p_4): reject,
        (Entities.Grass, p_9): reuse_grass,
        (Entities.Bush, p_9): reject,
        (Entities.Carrot, p_9): reject,
        (Entities.Grass, p_10): claim_s_0_1,
        (Entities.Bush, p_10): claim_s_0_2,
        (Entities.Carrot, p_10): claim_s_0_3,
        (Entities.Grass, p_11): claim_s_1_1,
        (Entities.Bush, p_11): claim_s_1_2,
        (Entities.Carrot, p_11): claim_s_1_3,
        (Entities.Grass, p_16): reject,
        (Entities.Bush, p_16): reject,
        (Entities.Carrot, p_16): reject,
        (Entities.Grass, p_17): reject,
        (Entities.Bush, p_17): reject,
        (Entities.Carrot, p_17): reject,
        (Entities.Grass, p_18): claim_s_3_1,
        (Entities.Bush, p_18): claim_s_3_2,
        (Entities.Carrot, p_18): claim_s_3_3,
        (Entities.Grass, p_19): claim_c_6_1,
        (Entities.Bush, p_19): claim_c_6_2,
        (Entities.Carrot, p_19): reject,
        (Entities.Grass, p_20): claim_s_5_1,
        (Entities.Bush, p_20): claim_s_5_2,
        (Entities.Carrot, p_20): claim_s_5_3,
        (Entities.Grass, p_25): reject,
        (Entities.Bush, p_25): reject,
        (Entities.Carrot, p_25): reject,
        (Entities.Grass, p_26): reject,
        (Entities.Bush, p_26): reject,
        (Entities.Carrot, p_26): reject,
        (Entities.Grass, p_27): reuse_grass,
        (Entities.Bush, p_27): reject,
        (Entities.Carrot, p_27): reject,
        (Entities.Grass, p_28): claim_c_11_1,
        (Entities.Bush, p_28): claim_c_11_2,
        (Entities.Carrot, p_28): reject,
        (Entities.Grass, p_29): claim_s_7_1,
        (Entities.Bush, p_29): claim_s_7_2,
        (Entities.Carrot, p_29): claim_s_7_3,
        (Entities.Grass, p_30): claim_c_13_1,
        (Entities.Bush, p_30): claim_c_13_2,
        (Entities.Carrot, p_30): reject,
        (Entities.Grass, p_31): claim_s_10_1,
        (Entities.Bush, p_31): claim_s_10_2,
        (Entities.Carrot, p_31): claim_s_10_3,
        (Entities.Grass, p_36): reuse_grass,
        (Entities.Bush, p_36): reject,
        (Entities.Carrot, p_36): reject,
        (Entities.Grass, p_37): claim_s_11_1,
        (Entities.Bush, p_37): claim_s_11_2,
        (Entities.Carrot, p_37): claim_s_11_3,
        (Entities.Grass, p_38): claim_s_13_1,
        (Entities.Bush, p_38): claim_s_13_2,
        (Entities.Carrot, p_38): claim_s_13_3,
        (Entities.Grass, p_39): claim_c_19_1,
        (Entities.Bush, p_39): claim_c_19_2,
        (Entities.Carrot, p_39): reject,
        (Entities.Grass, p_40): claim_s_15_1,
        (Entities.Bush, p_40): claim_s_15_2,
        (Entities.Carrot, p_40): claim_s_15_3,
        (Entities.Grass, p_41): claim_c_21_1,
        (Entities.Bush, p_41): claim_c_21_2,
        (Entities.Carrot, p_41): reject,
        (Entities.Grass, p_42): claim_s_17_1,
        (Entities.Bush, p_42): claim_s_17_2,
        (Entities.Carrot, p_42): claim_s_17_3,
        (Entities.Grass, p_47): reject,
        (Entities.Bush, p_47): reject,
        (Entities.Carrot, p_47): reject,
        (Entities.Grass, p_48): claim_c_24_1,
        (Entities.Bush, p_48): claim_c_24_2,
        (Entities.Carrot, p_48): reject,
        (Entities.Grass, p_49): claim_s_19_1,
        (Entities.Bush, p_49): claim_s_19_2,
        (Entities.Carrot, p_49): claim_s_19_3,
        (Entities.Grass, p_50): claim_c_26_1,
        (Entities.Bush, p_50): claim_c_26_2,
        (Entities.Carrot, p_50): reject,
        (Entities.Grass, p_51): claim_s_21_1,
        (Entities.Bush, p_51): claim_s_21_2,
        (Entities.Carrot, p_51): claim_s_21_3,
        (Entities.Grass, p_58): reject,
        (Entities.Bush, p_58): reject,
        (Entities.Carrot, p_58): reject,
        (Entities.Grass, p_59): claim_s_22_1,
        (Entities.Bush, p_59): claim_s_22_2,
        (Entities.Carrot, p_59): claim_s_22_3,
        (Entities.Grass, p_60): reuse_grass,
        (Entities.Bush, p_60): reject,
        (Entities.Carrot, p_60): reject,
        (Entities.Grass, p_67): reuse_grass,
        (Entities.Bush, p_67): reject,
        (Entities.Carrot, p_67): reject,
    }
    decode_7 = {
        (Entities.Grass, p_18): claim_s_3_1,
        (Entities.Bush, p_18): claim_s_3_2,
        (Entities.Carrot, p_18): claim_s_3_3,
        (Entities.Grass, p_27): reuse_grass,
        (Entities.Bush, p_27): reject,
        (Entities.Carrot, p_27): reject,
        (Entities.Grass, p_28): claim_c_11_1,
        (Entities.Bush, p_28): claim_c_11_2,
        (Entities.Carrot, p_28): reject,
        (Entities.Grass, p_29): claim_s_7_1,
        (Entities.Bush, p_29): claim_s_7_2,
        (Entities.Carrot, p_29): claim_s_7_3,
        (Entities.Grass, p_36): reuse_grass,
        (Entities.Bush, p_36): reject,
        (Entities.Carrot, p_36): reject,
        (Entities.Grass, p_37): claim_s_11_1,
        (Entities.Bush, p_37): claim_s_11_2,
        (Entities.Carrot, p_37): claim_s_11_3,
        (Entities.Grass, p_38): claim_s_12_1,
        (Entities.Bush, p_38): claim_s_12_2,
        (Entities.Carrot, p_38): claim_s_12_3,
        (Entities.Grass, p_39): claim_c_19_1,
        (Entities.Bush, p_39): claim_c_19_2,
        (Entities.Carrot, p_39): reject,
        (Entities.Grass, p_40): claim_s_15_1,
        (Entities.Bush, p_40): claim_s_15_2,
        (Entities.Carrot, p_40): claim_s_15_3,
        (Entities.Grass, p_45): reject,
        (Entities.Bush, p_45): reject,
        (Entities.Carrot, p_45): reject,
        (Entities.Grass, p_46): reject,
        (Entities.Bush, p_46): reject,
        (Entities.Carrot, p_46): reject,
        (Entities.Grass, p_47): reject,
        (Entities.Bush, p_47): reject,
        (Entities.Carrot, p_47): reject,
        (Entities.Grass, p_49): claim_s_19_1,
        (Entities.Bush, p_49): claim_s_19_2,
        (Entities.Carrot, p_49): claim_s_19_3,
        (Entities.Grass, p_50): claim_c_26_1,
        (Entities.Bush, p_50): claim_c_26_2,
        (Entities.Carrot, p_50): reject,
        (Entities.Grass, p_51): claim_s_21_1,
        (Entities.Bush, p_51): claim_s_21_2,
        (Entities.Carrot, p_51): claim_s_21_3,
        (Entities.Grass, p_56): reject,
        (Entities.Bush, p_56): reject,
        (Entities.Carrot, p_56): reject,
        (Entities.Grass, p_57): reject,
        (Entities.Bush, p_57): reject,
        (Entities.Carrot, p_57): reject,
        (Entities.Grass, p_58): reject,
        (Entities.Bush, p_58): reject,
        (Entities.Carrot, p_58): reject,
        (Entities.Grass, p_59): claim_s_22_1,
        (Entities.Bush, p_59): claim_s_22_2,
        (Entities.Carrot, p_59): claim_s_22_3,
        (Entities.Grass, p_60): reuse_grass,
        (Entities.Bush, p_60): reject,
        (Entities.Carrot, p_60): reject,
        (Entities.Grass, p_65): reject,
        (Entities.Bush, p_65): reject,
        (Entities.Carrot, p_65): reject,
        (Entities.Grass, p_66): reject,
        (Entities.Bush, p_66): reject,
        (Entities.Carrot, p_66): reject,
        (Entities.Grass, p_67): reuse_grass,
        (Entities.Bush, p_67): reject,
        (Entities.Carrot, p_67): reject,
        (Entities.Grass, p_72): reject,
        (Entities.Bush, p_72): reject,
        (Entities.Carrot, p_72): reject,
    }


def vr_13():
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global entity_13
    global growing_13
    if growing_13:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_13
        if c:
            wish_13 = 0
            blocked_13_1 = False
            blocked_13_2 = False
            if c == 2:
                plant(BUSH)
            entity_13 = c
            growing_13 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_0[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_13
        e = entity_13
        if c:
            wish_13 = 0
            blocked_13_1 = False
            blocked_13_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_13 = 2
            elif e == 2:
                harvest()
                entity_13 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_0[get_companion()]():
                harvest()
                plant(TREE)
            growing_13 = 1
            entity_13 = 1


def ve_13():
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global entity_13
    global growing_13
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_13:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_13
        if c:
            wish_13 = 0
            blocked_13_1 = False
            blocked_13_2 = False
            if c == 2:
                plant(BUSH)
            entity_13 = c
            growing_13 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_0[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_13
        e = entity_13
        if c:
            wish_13 = 0
            blocked_13_1 = False
            blocked_13_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_13 = 2
            elif e == 2:
                harvest()
                entity_13 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_0[get_companion()]():
                harvest()
                plant(TREE)
            growing_13 = 1
            entity_13 = 1
    return False


def vr_21():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global entity_21
    global growing_21
    if growing_21:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_21
        if c:
            wish_21 = 0
            blocked_21_1 = False
            blocked_21_2 = False
            if c == 2:
                plant(BUSH)
            entity_21 = c
            growing_21 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_1[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_21
        e = entity_21
        if c:
            wish_21 = 0
            blocked_21_1 = False
            blocked_21_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_21 = 2
            elif e == 2:
                harvest()
                entity_21 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_1[get_companion()]():
                harvest()
                plant(TREE)
            growing_21 = 1
            entity_21 = 1


def ve_21():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global entity_21
    global growing_21
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_21:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_21
        if c:
            wish_21 = 0
            blocked_21_1 = False
            blocked_21_2 = False
            if c == 2:
                plant(BUSH)
            entity_21 = c
            growing_21 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_1[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_21
        e = entity_21
        if c:
            wish_21 = 0
            blocked_21_1 = False
            blocked_21_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_21 = 2
            elif e == 2:
                harvest()
                entity_21 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_1[get_companion()]():
                harvest()
                plant(TREE)
            growing_21 = 1
            entity_21 = 1
    return False


def vr_26():
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global entity_26
    global growing_26
    if growing_26:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_26
        if c:
            wish_26 = 0
            blocked_26_1 = False
            blocked_26_2 = False
            if c == 2:
                plant(BUSH)
            entity_26 = c
            growing_26 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_2[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_26
        e = entity_26
        if c:
            wish_26 = 0
            blocked_26_1 = False
            blocked_26_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_26 = 2
            elif e == 2:
                harvest()
                entity_26 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_2[get_companion()]():
                harvest()
                plant(TREE)
            growing_26 = 1
            entity_26 = 1


def ve_26():
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global entity_26
    global growing_26
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_26:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_26
        if c:
            wish_26 = 0
            blocked_26_1 = False
            blocked_26_2 = False
            if c == 2:
                plant(BUSH)
            entity_26 = c
            growing_26 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_2[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_26
        e = entity_26
        if c:
            wish_26 = 0
            blocked_26_1 = False
            blocked_26_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_26 = 2
            elif e == 2:
                harvest()
                entity_26 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_2[get_companion()]():
                harvest()
                plant(TREE)
            growing_26 = 1
            entity_26 = 1
    return False


def vr_28():
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global entity_28
    global growing_28
    if growing_28:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_28
        if c:
            wish_28 = 0
            blocked_28_1 = False
            blocked_28_2 = False
            if c == 2:
                plant(BUSH)
            entity_28 = c
            growing_28 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_3[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_28
        e = entity_28
        if c:
            wish_28 = 0
            blocked_28_1 = False
            blocked_28_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_28 = 2
            elif e == 2:
                harvest()
                entity_28 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_3[get_companion()]():
                harvest()
                plant(TREE)
            growing_28 = 1
            entity_28 = 1


def ve_28():
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global entity_28
    global growing_28
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_28:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_28
        if c:
            wish_28 = 0
            blocked_28_1 = False
            blocked_28_2 = False
            if c == 2:
                plant(BUSH)
            entity_28 = c
            growing_28 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_3[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_28
        e = entity_28
        if c:
            wish_28 = 0
            blocked_28_1 = False
            blocked_28_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_28 = 2
            elif e == 2:
                harvest()
                entity_28 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_3[get_companion()]():
                harvest()
                plant(TREE)
            growing_28 = 1
            entity_28 = 1
    return False


def vr_15():
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global entity_15
    global growing_15
    if growing_15:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_15
        if c:
            wish_15 = 0
            blocked_15_1 = False
            blocked_15_2 = False
            if c == 2:
                plant(BUSH)
            entity_15 = c
            growing_15 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_3[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_15
        e = entity_15
        if c:
            wish_15 = 0
            blocked_15_1 = False
            blocked_15_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_15 = 2
            elif e == 2:
                harvest()
                entity_15 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_3[get_companion()]():
                harvest()
                plant(TREE)
            growing_15 = 1
            entity_15 = 1


def ve_15():
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global entity_15
    global growing_15
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_15:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_15
        if c:
            wish_15 = 0
            blocked_15_1 = False
            blocked_15_2 = False
            if c == 2:
                plant(BUSH)
            entity_15 = c
            growing_15 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_3[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_15
        e = entity_15
        if c:
            wish_15 = 0
            blocked_15_1 = False
            blocked_15_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_15 = 2
            elif e == 2:
                harvest()
                entity_15 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_3[get_companion()]():
                harvest()
                plant(TREE)
            growing_15 = 1
            entity_15 = 1
    return False


def vr_8():
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global entity_8
    global growing_8
    if growing_8:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_8
        if c:
            wish_8 = 0
            blocked_8_1 = False
            blocked_8_2 = False
            if c == 2:
                plant(BUSH)
            entity_8 = c
            growing_8 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_4[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_8
        e = entity_8
        if c:
            wish_8 = 0
            blocked_8_1 = False
            blocked_8_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_8 = 2
            elif e == 2:
                harvest()
                entity_8 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_4[get_companion()]():
                harvest()
                plant(TREE)
            growing_8 = 1
            entity_8 = 1


def ve_8():
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global entity_8
    global growing_8
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_8:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_8
        if c:
            wish_8 = 0
            blocked_8_1 = False
            blocked_8_2 = False
            if c == 2:
                plant(BUSH)
            entity_8 = c
            growing_8 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_4[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_8
        e = entity_8
        if c:
            wish_8 = 0
            blocked_8_1 = False
            blocked_8_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_8 = 2
            elif e == 2:
                harvest()
                entity_8 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_4[get_companion()]():
                harvest()
                plant(TREE)
            growing_8 = 1
            entity_8 = 1
    return False


def vr_3():
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global entity_3
    global growing_3
    if growing_3:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_3
        if c:
            wish_3 = 0
            blocked_3_1 = False
            blocked_3_2 = False
            if c == 2:
                plant(BUSH)
            entity_3 = c
            growing_3 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_5[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_3
        e = entity_3
        if c:
            wish_3 = 0
            blocked_3_1 = False
            blocked_3_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_3 = 2
            elif e == 2:
                harvest()
                entity_3 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_5[get_companion()]():
                harvest()
                plant(TREE)
            growing_3 = 1
            entity_3 = 1


def ve_3():
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global entity_3
    global growing_3
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_3:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_3
        if c:
            wish_3 = 0
            blocked_3_1 = False
            blocked_3_2 = False
            if c == 2:
                plant(BUSH)
            entity_3 = c
            growing_3 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_5[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_3
        e = entity_3
        if c:
            wish_3 = 0
            blocked_3_1 = False
            blocked_3_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_3 = 2
            elif e == 2:
                harvest()
                entity_3 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_5[get_companion()]():
                harvest()
                plant(TREE)
            growing_3 = 1
            entity_3 = 1
    return False


def vr_6():
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global entity_6
    global growing_6
    if growing_6:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_6
        if c:
            wish_6 = 0
            blocked_6_1 = False
            blocked_6_2 = False
            if c == 2:
                plant(BUSH)
            entity_6 = c
            growing_6 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_4[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_6
        e = entity_6
        if c:
            wish_6 = 0
            blocked_6_1 = False
            blocked_6_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_6 = 2
            elif e == 2:
                harvest()
                entity_6 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_4[get_companion()]():
                harvest()
                plant(TREE)
            growing_6 = 1
            entity_6 = 1


def ve_6():
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global entity_6
    global growing_6
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_6:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_6
        if c:
            wish_6 = 0
            blocked_6_1 = False
            blocked_6_2 = False
            if c == 2:
                plant(BUSH)
            entity_6 = c
            growing_6 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_4[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_6
        e = entity_6
        if c:
            wish_6 = 0
            blocked_6_1 = False
            blocked_6_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_6 = 2
            elif e == 2:
                harvest()
                entity_6 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_4[get_companion()]():
                harvest()
                plant(TREE)
            growing_6 = 1
            entity_6 = 1
    return False


def vr_11():
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global entity_11
    global growing_11
    if growing_11:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_11
        if c:
            wish_11 = 0
            blocked_11_1 = False
            blocked_11_2 = False
            if c == 2:
                plant(BUSH)
            entity_11 = c
            growing_11 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_6[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_11
        e = entity_11
        if c:
            wish_11 = 0
            blocked_11_1 = False
            blocked_11_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_11 = 2
            elif e == 2:
                harvest()
                entity_11 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_6[get_companion()]():
                harvest()
                plant(TREE)
            growing_11 = 1
            entity_11 = 1


def ve_11():
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global entity_11
    global growing_11
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_11:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_11
        if c:
            wish_11 = 0
            blocked_11_1 = False
            blocked_11_2 = False
            if c == 2:
                plant(BUSH)
            entity_11 = c
            growing_11 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_6[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_11
        e = entity_11
        if c:
            wish_11 = 0
            blocked_11_1 = False
            blocked_11_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_11 = 2
            elif e == 2:
                harvest()
                entity_11 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_6[get_companion()]():
                harvest()
                plant(TREE)
            growing_11 = 1
            entity_11 = 1
    return False


def vr_24():
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global entity_24
    global growing_24
    if growing_24:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_24
        if c:
            wish_24 = 0
            blocked_24_1 = False
            blocked_24_2 = False
            if c == 2:
                plant(BUSH)
            entity_24 = c
            growing_24 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_7[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_24
        e = entity_24
        if c:
            wish_24 = 0
            blocked_24_1 = False
            blocked_24_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_24 = 2
            elif e == 2:
                harvest()
                entity_24 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_7[get_companion()]():
                harvest()
                plant(TREE)
            growing_24 = 1
            entity_24 = 1


def ve_24():
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global entity_24
    global growing_24
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_24:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_24
        if c:
            wish_24 = 0
            blocked_24_1 = False
            blocked_24_2 = False
            if c == 2:
                plant(BUSH)
            entity_24 = c
            growing_24 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_7[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_24
        e = entity_24
        if c:
            wish_24 = 0
            blocked_24_1 = False
            blocked_24_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_24 = 2
            elif e == 2:
                harvest()
                entity_24 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_7[get_companion()]():
                harvest()
                plant(TREE)
            growing_24 = 1
            entity_24 = 1
    return False


def vr_19():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global entity_19
    global growing_19
    if growing_19:
        if not can_harvest():
            if num_items(WEIRD):
                if num_items(FERT) >= 2:
                    if use_item(FERT):
                        use_item(WEIRD)
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_ramp(w)
                while not can_harvest():
                    continue
        harvest()
        c = wish_19
        if c:
            wish_19 = 0
            blocked_19_1 = False
            blocked_19_2 = False
            if c == 2:
                plant(BUSH)
            entity_19 = c
            growing_19 = 0
        else:
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_6[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_19
        e = entity_19
        if c:
            wish_19 = 0
            blocked_19_1 = False
            blocked_19_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_19 = 2
            elif e == 2:
                harvest()
                entity_19 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            plant(TREE)
            while not decode_6[get_companion()]():
                harvest()
                plant(TREE)
            growing_19 = 1
            entity_19 = 1


def ve_19():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global entity_19
    global growing_19
    if num_items(WOOD) >= 10000000000:
        clear()
        return True
    if growing_19:
        if not can_harvest():
            if get_water() < 0.9:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            while not can_harvest():
                continue
        harvest()
        c = wish_19
        if c:
            wish_19 = 0
            blocked_19_1 = False
            blocked_19_2 = False
            if c == 2:
                plant(BUSH)
            entity_19 = c
            growing_19 = 0
        else:
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_6[get_companion()]():
                harvest()
                plant(TREE)
    else:
        c = wish_19
        e = entity_19
        if c:
            wish_19 = 0
            blocked_19_1 = False
            blocked_19_2 = False
            if c == 2:
                if e != 2:
                    plant(BUSH)
                    entity_19 = 2
            elif e == 2:
                harvest()
                entity_19 = 1
        else:
            if e == 2:
                harvest()
            elif num_items(HAY) < 131072:
                harvest()
            if get_water() < 0.8:
                if num_items(WATER) >= 4:
                    use_item(WATER, 1)
            plant(TREE)
            while not decode_6[get_companion()]():
                harvest()
                plant(TREE)
            growing_19 = 1
            entity_19 = 1
    return False


def visit_s_1(c):
    global entity_1
    global soil_1
    e = entity_1
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_1:
                till()
                soil_1 = True
            elif e:
                harvest()
            plant(CARROT)
            entity_1 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_1:
        till()
        soil_1 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(BUSH)
    entity_1 = c


def visit_sf_1(c):
    global entity_1
    global soil_1
    e = entity_1
    if c == 3:
        if not hay_low:
            if not soil_1:
                till()
                soil_1 = True
            else:
                harvest()
            plant(CARROT)
            entity_1 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_1:
                till()
                soil_1 = True
            else:
                harvest()
            plant(CARROT)
            entity_1 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_1:
        till()
        soil_1 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(BUSH)
    entity_1 = c


def visit_s_2(c):
    global entity_2
    global soil_2
    e = entity_2
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_2:
                till()
                soil_2 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_2 = c


def visit_sf_2(c):
    global entity_2
    global soil_2
    e = entity_2
    if c == 3:
        if not hay_low:
            if not soil_2:
                till()
                soil_2 = True
            else:
                harvest()
            plant(CARROT)
            entity_2 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_2:
                till()
                soil_2 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_2 = c


def visit_s_4(c):
    global entity_4
    global soil_4
    e = entity_4
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_4:
                till()
                soil_4 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_4 = c


def visit_sf_4(c):
    global entity_4
    global soil_4
    e = entity_4
    if c == 3:
        if not hay_low:
            if not soil_4:
                till()
                soil_4 = True
            else:
                harvest()
            plant(CARROT)
            entity_4 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_4:
                till()
                soil_4 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_4 = c


def visit_s_5(c):
    global entity_5
    global soil_5
    e = entity_5
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_5:
                till()
                soil_5 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_5 = c


def visit_sf_5(c):
    global entity_5
    global soil_5
    e = entity_5
    if c == 3:
        if not hay_low:
            if not soil_5:
                till()
                soil_5 = True
            else:
                harvest()
            plant(CARROT)
            entity_5 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_5:
                till()
                soil_5 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_5 = c


def visit_s_7(c):
    global entity_7
    global soil_7
    e = entity_7
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_7:
                till()
                soil_7 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_7 = c


def visit_sf_7(c):
    global entity_7
    global soil_7
    e = entity_7
    if c == 3:
        if not hay_low:
            if not soil_7:
                till()
                soil_7 = True
            else:
                harvest()
            plant(CARROT)
            entity_7 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_7:
                till()
                soil_7 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_7 = c


def visit_s_9(c):
    global entity_9
    global soil_9
    e = entity_9
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_9:
                till()
                soil_9 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_9 = c


def visit_sf_9(c):
    global entity_9
    global soil_9
    e = entity_9
    if c == 3:
        if not hay_low:
            if not soil_9:
                till()
                soil_9 = True
            else:
                harvest()
            plant(CARROT)
            entity_9 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_9:
                till()
                soil_9 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_9 = c


def visit_s_12(c):
    global entity_12
    global soil_12
    e = entity_12
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_12:
                till()
                soil_12 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_12 = c


def visit_sf_12(c):
    global entity_12
    global soil_12
    e = entity_12
    if c == 3:
        if not hay_low:
            if not soil_12:
                till()
                soil_12 = True
            else:
                harvest()
            plant(CARROT)
            entity_12 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_12:
                till()
                soil_12 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_12 = c


def visit_s_14(c):
    global entity_14
    global soil_14
    e = entity_14
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_14:
                till()
                soil_14 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_14 = c


def visit_sf_14(c):
    global entity_14
    global soil_14
    e = entity_14
    if c == 3:
        if not hay_low:
            if not soil_14:
                till()
                soil_14 = True
            else:
                harvest()
            plant(CARROT)
            entity_14 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_14:
                till()
                soil_14 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_14 = c


def visit_s_17(c):
    global entity_17
    global soil_17
    e = entity_17
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_17:
                till()
                soil_17 = True
            elif e:
                harvest()
            plant(CARROT)
            entity_17 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_17:
        till()
        soil_17 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(BUSH)
    entity_17 = c


def visit_sf_17(c):
    global entity_17
    global soil_17
    e = entity_17
    if c == 3:
        if not hay_low:
            if not soil_17:
                till()
                soil_17 = True
            else:
                harvest()
            plant(CARROT)
            entity_17 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_17:
                till()
                soil_17 = True
            else:
                harvest()
            plant(CARROT)
            entity_17 = 3
            return
        c = 2
        if e == 2:
            return
    if c == 1 and soil_17:
        till()
        soil_17 = False
    else:
        if e > 1:
            harvest()
        if c == 2:
            plant(BUSH)
    entity_17 = c


def visit_s_18(c):
    global entity_18
    global soil_18
    e = entity_18
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_18:
                till()
                soil_18 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_18 = c


def visit_sf_18(c):
    global entity_18
    global soil_18
    e = entity_18
    if c == 3:
        if not hay_low:
            if not soil_18:
                till()
                soil_18 = True
            else:
                harvest()
            plant(CARROT)
            entity_18 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_18:
                till()
                soil_18 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_18 = c


def visit_s_20(c):
    global entity_20
    global soil_20
    e = entity_20
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_20:
                till()
                soil_20 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_20 = c


def visit_sf_20(c):
    global entity_20
    global soil_20
    e = entity_20
    if c == 3:
        if not hay_low:
            if not soil_20:
                till()
                soil_20 = True
            else:
                harvest()
            plant(CARROT)
            entity_20 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_20:
                till()
                soil_20 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_20 = c


def visit_s_22(c):
    global entity_22
    global soil_22
    e = entity_22
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_22:
                till()
                soil_22 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_22 = c


def visit_sf_22(c):
    global entity_22
    global soil_22
    e = entity_22
    if c == 3:
        if not hay_low:
            if not soil_22:
                till()
                soil_22 = True
            else:
                harvest()
            plant(CARROT)
            entity_22 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_22:
                till()
                soil_22 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_22 = c


def visit_s_23(c):
    global entity_23
    global soil_23
    e = entity_23
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_23:
                till()
                soil_23 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_23 = c


def visit_sf_23(c):
    global entity_23
    global soil_23
    e = entity_23
    if c == 3:
        if not hay_low:
            if not soil_23:
                till()
                soil_23 = True
            else:
                harvest()
            plant(CARROT)
            entity_23 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_23:
                till()
                soil_23 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_23 = c


def visit_s_25(c):
    global entity_25
    global soil_25
    e = entity_25
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_25:
                till()
                soil_25 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_25 = c


def visit_sf_25(c):
    global entity_25
    global soil_25
    e = entity_25
    if c == 3:
        if not hay_low:
            if not soil_25:
                till()
                soil_25 = True
            else:
                harvest()
            plant(CARROT)
            entity_25 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_25:
                till()
                soil_25 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_25 = c


def visit_s_27(c):
    global entity_27
    global soil_27
    e = entity_27
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_27:
                till()
                soil_27 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_27 = c


def visit_sf_27(c):
    global entity_27
    global soil_27
    e = entity_27
    if c == 3:
        if not hay_low:
            if not soil_27:
                till()
                soil_27 = True
            else:
                harvest()
            plant(CARROT)
            entity_27 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_27:
                till()
                soil_27 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_27 = c


def visit_s_29(c):
    global entity_29
    global soil_29
    e = entity_29
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_29:
                till()
                soil_29 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_29 = c


def visit_sf_29(c):
    global entity_29
    global soil_29
    e = entity_29
    if c == 3:
        if not hay_low:
            if not soil_29:
                till()
                soil_29 = True
            else:
                harvest()
            plant(CARROT)
            entity_29 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_29:
                till()
                soil_29 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_29 = c


def visit_s_31(c):
    global entity_31
    global soil_31
    e = entity_31
    if c == 3:
        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
            if not soil_31:
                till()
                soil_31 = True
            elif e:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_31 = c


def visit_sf_31(c):
    global entity_31
    global soil_31
    e = entity_31
    if c == 3:
        if not hay_low:
            if not soil_31:
                till()
                soil_31 = True
            else:
                harvest()
            plant(CARROT)
            entity_31 = 3
            return
        if num_items(HAY) >= carrot_hay_reserve:
            if not soil_31:
                till()
                soil_31 = True
            else:
                harvest()
            plant(CARROT)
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
            plant(BUSH)
    entity_31 = c


def claim_c_13_1():
    global wish_13
    global blocked_13_2
    if blocked_13_1:
        return 0
    wish_13 = 1
    blocked_13_2 = True
    return 1


def claim_c_13_2():
    global wish_13
    global blocked_13_1
    if blocked_13_2:
        return 0
    wish_13 = 2
    blocked_13_1 = True
    return 1


def claim_c_21_1():
    global wish_21
    global blocked_21_2
    if blocked_21_1:
        return 0
    wish_21 = 1
    blocked_21_2 = True
    return 1


def claim_c_21_2():
    global wish_21
    global blocked_21_1
    if blocked_21_2:
        return 0
    wish_21 = 2
    blocked_21_1 = True
    return 1


def claim_c_26_1():
    global wish_26
    global blocked_26_2
    if blocked_26_1:
        return 0
    wish_26 = 1
    blocked_26_2 = True
    return 1


def claim_c_26_2():
    global wish_26
    global blocked_26_1
    if blocked_26_2:
        return 0
    wish_26 = 2
    blocked_26_1 = True
    return 1


def claim_c_28_1():
    global wish_28
    global blocked_28_2
    if blocked_28_1:
        return 0
    wish_28 = 1
    blocked_28_2 = True
    return 1


def claim_c_28_2():
    global wish_28
    global blocked_28_1
    if blocked_28_2:
        return 0
    wish_28 = 2
    blocked_28_1 = True
    return 1


def claim_c_15_1():
    global wish_15
    global blocked_15_2
    if blocked_15_1:
        return 0
    wish_15 = 1
    blocked_15_2 = True
    return 1


def claim_c_15_2():
    global wish_15
    global blocked_15_1
    if blocked_15_2:
        return 0
    wish_15 = 2
    blocked_15_1 = True
    return 1


def claim_c_8_1():
    global wish_8
    global blocked_8_2
    if blocked_8_1:
        return 0
    wish_8 = 1
    blocked_8_2 = True
    return 1


def claim_c_8_2():
    global wish_8
    global blocked_8_1
    if blocked_8_2:
        return 0
    wish_8 = 2
    blocked_8_1 = True
    return 1


def claim_c_3_1():
    global wish_3
    global blocked_3_2
    if blocked_3_1:
        return 0
    wish_3 = 1
    blocked_3_2 = True
    return 1


def claim_c_3_2():
    global wish_3
    global blocked_3_1
    if blocked_3_2:
        return 0
    wish_3 = 2
    blocked_3_1 = True
    return 1


def claim_c_6_1():
    global wish_6
    global blocked_6_2
    if blocked_6_1:
        return 0
    wish_6 = 1
    blocked_6_2 = True
    return 1


def claim_c_6_2():
    global wish_6
    global blocked_6_1
    if blocked_6_2:
        return 0
    wish_6 = 2
    blocked_6_1 = True
    return 1


def claim_c_11_1():
    global wish_11
    global blocked_11_2
    if blocked_11_1:
        return 0
    wish_11 = 1
    blocked_11_2 = True
    return 1


def claim_c_11_2():
    global wish_11
    global blocked_11_1
    if blocked_11_2:
        return 0
    wish_11 = 2
    blocked_11_1 = True
    return 1


def claim_c_24_1():
    global wish_24
    global blocked_24_2
    if blocked_24_1:
        return 0
    wish_24 = 1
    blocked_24_2 = True
    return 1


def claim_c_24_2():
    global wish_24
    global blocked_24_1
    if blocked_24_2:
        return 0
    wish_24 = 2
    blocked_24_1 = True
    return 1


def claim_c_19_1():
    global wish_19
    global blocked_19_2
    if blocked_19_1:
        return 0
    wish_19 = 1
    blocked_19_2 = True
    return 1


def claim_c_19_2():
    global wish_19
    global blocked_19_1
    if blocked_19_2:
        return 0
    wish_19 = 2
    blocked_19_1 = True
    return 1


def claim_s_0_1():
    global swish_0
    global sblk_0_2
    global sblk_0_3
    global sdir_0
    if sblk_0_1:
        return 0
    swish_0 = 1
    sdir_0 = entity_1 != 1
    sblk_0_2 = True
    sblk_0_3 = True
    return 1


def claim_s_0_2():
    global swish_0
    global sblk_0_1
    global sblk_0_3
    global sdir_0
    if sblk_0_2:
        return 0
    swish_0 = 2
    sdir_0 = entity_1 != 2
    sblk_0_1 = True
    sblk_0_3 = True
    return 1


def claim_s_0_3():
    global swish_0
    global sblk_0_1
    global sblk_0_2
    global sdir_0
    if sblk_0_3:
        return 0
    swish_0 = 3
    sdir_0 = entity_1 != 3
    sblk_0_1 = True
    sblk_0_2 = True
    return 1


def claim_s_1_1():
    global swish_1
    global sblk_1_2
    global sblk_1_3
    global sdir_1
    if sblk_1_1:
        return 0
    swish_1 = 1
    sdir_1 = entity_2 != 1
    sblk_1_2 = True
    sblk_1_3 = True
    return 1


def claim_s_1_2():
    global swish_1
    global sblk_1_1
    global sblk_1_3
    global sdir_1
    if sblk_1_2:
        return 0
    swish_1 = 2
    sdir_1 = entity_2 != 2
    sblk_1_1 = True
    sblk_1_3 = True
    return 1


def claim_s_1_3():
    global swish_1
    global sblk_1_1
    global sblk_1_2
    global sdir_1
    if sblk_1_3:
        return 0
    swish_1 = 3
    sdir_1 = entity_2 != 3
    sblk_1_1 = True
    sblk_1_2 = True
    return 1


def claim_s_2_1():
    global swish_2
    global sblk_2_2
    global sblk_2_3
    global sdir_2
    if sblk_2_1:
        return 0
    swish_2 = 1
    sdir_2 = entity_4 != 1
    sblk_2_2 = True
    sblk_2_3 = True
    return 1


def claim_s_2_2():
    global swish_2
    global sblk_2_1
    global sblk_2_3
    global sdir_2
    if sblk_2_2:
        return 0
    swish_2 = 2
    sdir_2 = entity_4 != 2
    sblk_2_1 = True
    sblk_2_3 = True
    return 1


def claim_s_2_3():
    global swish_2
    global sblk_2_1
    global sblk_2_2
    global sdir_2
    if sblk_2_3:
        return 0
    swish_2 = 3
    sdir_2 = entity_4 != 3
    sblk_2_1 = True
    sblk_2_2 = True
    return 1


def claim_s_3_1():
    global swish_3
    global sblk_3_2
    global sblk_3_3
    global sdir_3
    if sblk_3_1:
        return 0
    swish_3 = 1
    sdir_3 = entity_5 != 1
    sblk_3_2 = True
    sblk_3_3 = True
    return 1


def claim_s_3_2():
    global swish_3
    global sblk_3_1
    global sblk_3_3
    global sdir_3
    if sblk_3_2:
        return 0
    swish_3 = 2
    sdir_3 = entity_5 != 2
    sblk_3_1 = True
    sblk_3_3 = True
    return 1


def claim_s_3_3():
    global swish_3
    global sblk_3_1
    global sblk_3_2
    global sdir_3
    if sblk_3_3:
        return 0
    swish_3 = 3
    sdir_3 = entity_5 != 3
    sblk_3_1 = True
    sblk_3_2 = True
    return 1


def claim_s_4_1():
    global swish_4
    global sblk_4_2
    global sblk_4_3
    if sblk_4_1:
        return 0
    swish_4 = 1
    sblk_4_2 = True
    sblk_4_3 = True
    return 1


def claim_s_4_2():
    global swish_4
    global sblk_4_1
    global sblk_4_3
    if sblk_4_2:
        return 0
    swish_4 = 2
    sblk_4_1 = True
    sblk_4_3 = True
    return 1


def claim_s_4_3():
    global swish_4
    global sblk_4_1
    global sblk_4_2
    if sblk_4_3:
        return 0
    swish_4 = 3
    sblk_4_1 = True
    sblk_4_2 = True
    return 1


def claim_s_5_1():
    global swish_5
    global sblk_5_2
    global sblk_5_3
    if sblk_5_1:
        return 0
    swish_5 = 1
    sblk_5_2 = True
    sblk_5_3 = True
    return 1


def claim_s_5_2():
    global swish_5
    global sblk_5_1
    global sblk_5_3
    if sblk_5_2:
        return 0
    swish_5 = 2
    sblk_5_1 = True
    sblk_5_3 = True
    return 1


def claim_s_5_3():
    global swish_5
    global sblk_5_1
    global sblk_5_2
    if sblk_5_3:
        return 0
    swish_5 = 3
    sblk_5_1 = True
    sblk_5_2 = True
    return 1


def claim_s_6_1():
    global swish_6
    global sblk_6_2
    global sblk_6_3
    global sdir_6
    if sblk_6_1:
        return 0
    swish_6 = 1
    sdir_6 = entity_9 != 1
    sblk_6_2 = True
    sblk_6_3 = True
    return 1


def claim_s_6_2():
    global swish_6
    global sblk_6_1
    global sblk_6_3
    global sdir_6
    if sblk_6_2:
        return 0
    swish_6 = 2
    sdir_6 = entity_9 != 2
    sblk_6_1 = True
    sblk_6_3 = True
    return 1


def claim_s_6_3():
    global swish_6
    global sblk_6_1
    global sblk_6_2
    global sdir_6
    if sblk_6_3:
        return 0
    swish_6 = 3
    sdir_6 = entity_9 != 3
    sblk_6_1 = True
    sblk_6_2 = True
    return 1


def claim_s_7_1():
    global swish_7
    global sblk_7_2
    global sblk_7_3
    if sblk_7_1:
        return 0
    swish_7 = 1
    sblk_7_2 = True
    sblk_7_3 = True
    return 1


def claim_s_7_2():
    global swish_7
    global sblk_7_1
    global sblk_7_3
    if sblk_7_2:
        return 0
    swish_7 = 2
    sblk_7_1 = True
    sblk_7_3 = True
    return 1


def claim_s_7_3():
    global swish_7
    global sblk_7_1
    global sblk_7_2
    if sblk_7_3:
        return 0
    swish_7 = 3
    sblk_7_1 = True
    sblk_7_2 = True
    return 1


def claim_s_8_1():
    global swish_8
    global sblk_8_2
    global sblk_8_3
    if sblk_8_1:
        return 0
    swish_8 = 1
    sblk_8_2 = True
    sblk_8_3 = True
    return 1


def claim_s_8_2():
    global swish_8
    global sblk_8_1
    global sblk_8_3
    if sblk_8_2:
        return 0
    swish_8 = 2
    sblk_8_1 = True
    sblk_8_3 = True
    return 1


def claim_s_8_3():
    global swish_8
    global sblk_8_1
    global sblk_8_2
    if sblk_8_3:
        return 0
    swish_8 = 3
    sblk_8_1 = True
    sblk_8_2 = True
    return 1


def claim_s_9_1():
    global swish_9
    global sblk_9_2
    global sblk_9_3
    if sblk_9_1:
        return 0
    swish_9 = 1
    sblk_9_2 = True
    sblk_9_3 = True
    return 1


def claim_s_9_2():
    global swish_9
    global sblk_9_1
    global sblk_9_3
    if sblk_9_2:
        return 0
    swish_9 = 2
    sblk_9_1 = True
    sblk_9_3 = True
    return 1


def claim_s_9_3():
    global swish_9
    global sblk_9_1
    global sblk_9_2
    if sblk_9_3:
        return 0
    swish_9 = 3
    sblk_9_1 = True
    sblk_9_2 = True
    return 1


def claim_s_10_1():
    global swish_10
    global sblk_10_2
    global sblk_10_3
    if sblk_10_1:
        return 0
    swish_10 = 1
    sblk_10_2 = True
    sblk_10_3 = True
    return 1


def claim_s_10_2():
    global swish_10
    global sblk_10_1
    global sblk_10_3
    if sblk_10_2:
        return 0
    swish_10 = 2
    sblk_10_1 = True
    sblk_10_3 = True
    return 1


def claim_s_10_3():
    global swish_10
    global sblk_10_1
    global sblk_10_2
    if sblk_10_3:
        return 0
    swish_10 = 3
    sblk_10_1 = True
    sblk_10_2 = True
    return 1


def claim_s_11_1():
    global swish_11
    global sblk_11_2
    global sblk_11_3
    global sdir_11
    if sblk_11_1:
        return 0
    swish_11 = 1
    sdir_11 = entity_17 != 1
    sblk_11_2 = True
    sblk_11_3 = True
    return 1


def claim_s_11_2():
    global swish_11
    global sblk_11_1
    global sblk_11_3
    global sdir_11
    if sblk_11_2:
        return 0
    swish_11 = 2
    sdir_11 = entity_17 != 2
    sblk_11_1 = True
    sblk_11_3 = True
    return 1


def claim_s_11_3():
    global swish_11
    global sblk_11_1
    global sblk_11_2
    global sdir_11
    if sblk_11_3:
        return 0
    swish_11 = 3
    sdir_11 = entity_17 != 3
    sblk_11_1 = True
    sblk_11_2 = True
    return 1


def claim_s_12_1():
    global swish_12
    global sblk_12_2
    global sblk_12_3
    if sblk_12_1:
        return 0
    swish_12 = 1
    sblk_12_2 = True
    sblk_12_3 = True
    return 1


def claim_s_12_2():
    global swish_12
    global sblk_12_1
    global sblk_12_3
    if sblk_12_2:
        return 0
    swish_12 = 2
    sblk_12_1 = True
    sblk_12_3 = True
    return 1


def claim_s_12_3():
    global swish_12
    global sblk_12_1
    global sblk_12_2
    if sblk_12_3:
        return 0
    swish_12 = 3
    sblk_12_1 = True
    sblk_12_2 = True
    return 1


def claim_s_13_1():
    global swish_13
    global sblk_13_2
    global sblk_13_3
    if sblk_13_1:
        return 0
    swish_13 = 1
    sblk_13_2 = True
    sblk_13_3 = True
    return 1


def claim_s_13_2():
    global swish_13
    global sblk_13_1
    global sblk_13_3
    if sblk_13_2:
        return 0
    swish_13 = 2
    sblk_13_1 = True
    sblk_13_3 = True
    return 1


def claim_s_13_3():
    global swish_13
    global sblk_13_1
    global sblk_13_2
    if sblk_13_3:
        return 0
    swish_13 = 3
    sblk_13_1 = True
    sblk_13_2 = True
    return 1


def claim_s_14_1():
    global swish_14
    global sblk_14_2
    global sblk_14_3
    if sblk_14_1:
        return 0
    swish_14 = 1
    sblk_14_2 = True
    sblk_14_3 = True
    return 1


def claim_s_14_2():
    global swish_14
    global sblk_14_1
    global sblk_14_3
    if sblk_14_2:
        return 0
    swish_14 = 2
    sblk_14_1 = True
    sblk_14_3 = True
    return 1


def claim_s_14_3():
    global swish_14
    global sblk_14_1
    global sblk_14_2
    if sblk_14_3:
        return 0
    swish_14 = 3
    sblk_14_1 = True
    sblk_14_2 = True
    return 1


def claim_s_15_1():
    global swish_15
    global sblk_15_2
    global sblk_15_3
    if sblk_15_1:
        return 0
    swish_15 = 1
    sblk_15_2 = True
    sblk_15_3 = True
    return 1


def claim_s_15_2():
    global swish_15
    global sblk_15_1
    global sblk_15_3
    if sblk_15_2:
        return 0
    swish_15 = 2
    sblk_15_1 = True
    sblk_15_3 = True
    return 1


def claim_s_15_3():
    global swish_15
    global sblk_15_1
    global sblk_15_2
    if sblk_15_3:
        return 0
    swish_15 = 3
    sblk_15_1 = True
    sblk_15_2 = True
    return 1


def claim_s_16_1():
    global swish_16
    global sblk_16_2
    global sblk_16_3
    if sblk_16_1:
        return 0
    swish_16 = 1
    sblk_16_2 = True
    sblk_16_3 = True
    return 1


def claim_s_16_2():
    global swish_16
    global sblk_16_1
    global sblk_16_3
    if sblk_16_2:
        return 0
    swish_16 = 2
    sblk_16_1 = True
    sblk_16_3 = True
    return 1


def claim_s_16_3():
    global swish_16
    global sblk_16_1
    global sblk_16_2
    if sblk_16_3:
        return 0
    swish_16 = 3
    sblk_16_1 = True
    sblk_16_2 = True
    return 1


def claim_s_17_1():
    global swish_17
    global sblk_17_2
    global sblk_17_3
    global sdir_17
    if sblk_17_1:
        return 0
    swish_17 = 1
    sdir_17 = entity_22 != 1
    sblk_17_2 = True
    sblk_17_3 = True
    return 1


def claim_s_17_2():
    global swish_17
    global sblk_17_1
    global sblk_17_3
    global sdir_17
    if sblk_17_2:
        return 0
    swish_17 = 2
    sdir_17 = entity_22 != 2
    sblk_17_1 = True
    sblk_17_3 = True
    return 1


def claim_s_17_3():
    global swish_17
    global sblk_17_1
    global sblk_17_2
    global sdir_17
    if sblk_17_3:
        return 0
    swish_17 = 3
    sdir_17 = entity_22 != 3
    sblk_17_1 = True
    sblk_17_2 = True
    return 1


def claim_s_18_1():
    global swish_18
    global sblk_18_2
    global sblk_18_3
    global sdir_18
    if sblk_18_1:
        return 0
    swish_18 = 1
    sdir_18 = entity_23 != 1
    sblk_18_2 = True
    sblk_18_3 = True
    return 1


def claim_s_18_2():
    global swish_18
    global sblk_18_1
    global sblk_18_3
    global sdir_18
    if sblk_18_2:
        return 0
    swish_18 = 2
    sdir_18 = entity_23 != 2
    sblk_18_1 = True
    sblk_18_3 = True
    return 1


def claim_s_18_3():
    global swish_18
    global sblk_18_1
    global sblk_18_2
    global sdir_18
    if sblk_18_3:
        return 0
    swish_18 = 3
    sdir_18 = entity_23 != 3
    sblk_18_1 = True
    sblk_18_2 = True
    return 1


def claim_s_19_1():
    global swish_19
    global sblk_19_2
    global sblk_19_3
    global sdir_19
    if sblk_19_1:
        return 0
    swish_19 = 1
    sdir_19 = entity_25 != 1
    sblk_19_2 = True
    sblk_19_3 = True
    return 1


def claim_s_19_2():
    global swish_19
    global sblk_19_1
    global sblk_19_3
    global sdir_19
    if sblk_19_2:
        return 0
    swish_19 = 2
    sdir_19 = entity_25 != 2
    sblk_19_1 = True
    sblk_19_3 = True
    return 1


def claim_s_19_3():
    global swish_19
    global sblk_19_1
    global sblk_19_2
    global sdir_19
    if sblk_19_3:
        return 0
    swish_19 = 3
    sdir_19 = entity_25 != 3
    sblk_19_1 = True
    sblk_19_2 = True
    return 1


def claim_s_20_1():
    global swish_20
    global sblk_20_2
    global sblk_20_3
    if sblk_20_1:
        return 0
    swish_20 = 1
    sblk_20_2 = True
    sblk_20_3 = True
    return 1


def claim_s_20_2():
    global swish_20
    global sblk_20_1
    global sblk_20_3
    if sblk_20_2:
        return 0
    swish_20 = 2
    sblk_20_1 = True
    sblk_20_3 = True
    return 1


def claim_s_20_3():
    global swish_20
    global sblk_20_1
    global sblk_20_2
    if sblk_20_3:
        return 0
    swish_20 = 3
    sblk_20_1 = True
    sblk_20_2 = True
    return 1


def claim_s_21_1():
    global swish_21
    global sblk_21_2
    global sblk_21_3
    if sblk_21_1:
        return 0
    swish_21 = 1
    sblk_21_2 = True
    sblk_21_3 = True
    return 1


def claim_s_21_2():
    global swish_21
    global sblk_21_1
    global sblk_21_3
    if sblk_21_2:
        return 0
    swish_21 = 2
    sblk_21_1 = True
    sblk_21_3 = True
    return 1


def claim_s_21_3():
    global swish_21
    global sblk_21_1
    global sblk_21_2
    if sblk_21_3:
        return 0
    swish_21 = 3
    sblk_21_1 = True
    sblk_21_2 = True
    return 1


def claim_s_22_1():
    global swish_22
    global sblk_22_2
    global sblk_22_3
    global sdir_22
    if sblk_22_1:
        return 0
    swish_22 = 1
    sdir_22 = entity_29 != 1
    sblk_22_2 = True
    sblk_22_3 = True
    return 1


def claim_s_22_2():
    global swish_22
    global sblk_22_1
    global sblk_22_3
    global sdir_22
    if sblk_22_2:
        return 0
    swish_22 = 2
    sdir_22 = entity_29 != 2
    sblk_22_1 = True
    sblk_22_3 = True
    return 1


def claim_s_22_3():
    global swish_22
    global sblk_22_1
    global sblk_22_2
    global sdir_22
    if sblk_22_3:
        return 0
    swish_22 = 3
    sdir_22 = entity_29 != 3
    sblk_22_1 = True
    sblk_22_2 = True
    return 1


def claim_s_23_1():
    global swish_23
    global sblk_23_2
    global sblk_23_3
    global sdir_23
    if sblk_23_1:
        return 0
    swish_23 = 1
    sdir_23 = entity_31 != 1
    sblk_23_2 = True
    sblk_23_3 = True
    return 1


def claim_s_23_2():
    global swish_23
    global sblk_23_1
    global sblk_23_3
    global sdir_23
    if sblk_23_2:
        return 0
    swish_23 = 2
    sdir_23 = entity_31 != 2
    sblk_23_1 = True
    sblk_23_3 = True
    return 1


def claim_s_23_3():
    global swish_23
    global sblk_23_1
    global sblk_23_2
    global sdir_23
    if sblk_23_3:
        return 0
    swish_23 = 3
    sdir_23 = entity_31 != 3
    sblk_23_1 = True
    sblk_23_2 = True
    return 1


w_q = None
w_ck = None
w_plants = None
w_soil = None
w_comp = None
w_ready = None
w_gu = None
w_wood_ok = False


def update_tile_ready(at, sowing_outer, finishing):
    if w_plants[at] == 4:
        return
    q = w_q[at]
    if q:
        if w_plants[at] != w_ck[q[0]]:
            w_ready[at] = 0
        else:
            w_ready[at] = 99999
        return
    if WARM_CORE[at]:
        if finishing:
            w_ready[at] = 99999
        else:
            w_ready[at] = 0
        return
    if WARM_TREE[at] and sowing_outer:
        w_ready[at] = 0
    else:
        w_ready[at] = 99999


def take_q(at, other, kind, gu_est):
    global w_wood_ok
    if other < 0:
        return other != -3
    if kind == 3:
        if not w_wood_ok:
            if num_items(WOOD) < carrot_wood_reserve:
                return False
            w_wood_ok = True
        if num_items(HAY) < carrot_hay_reserve:
            return False
    if w_plants[other] == 4:
        if w_gu[other] > gu_est + 0.0:
            return False
        next_site = other
        while next_site >= 0:
            if next_site == at:
                return False
            if w_plants[next_site] != 4:
                break
            next_site = w_comp[next_site]
    q = w_q[other]
    was_empty = not q
    if not was_empty:
        q0 = q[0]
        if w_ck[q0] != kind:
            if w_plants[other] != 4 and gu_est + 0.3 < w_gu[q0]:
                for wc in q:
                    if w_ck[wc] != kind:
                        w_ready[wc] = 99999
                q.insert(0, at)
                if w_plants[other] != kind:
                    w_ready[other] = 0
                return True
            if w_gu[q0] > gu_est + 0.0:
                return False
    q.append(at)
    if was_empty and w_plants[other] != 4:
        if w_plants[other] != kind:
            w_ready[other] = 0
        else:
            w_ready[other] = 99999
    return True


def warmup(decode_goal, wx, wy, owner):
    global w_q
    global w_ck
    global w_plants
    global w_soil
    global w_comp
    global w_ready
    global w_gu
    global w_wood_ok
    w_wood_ok = False
    q_list = []
    for _ in range(32):
        q_list.append([])
    comp_kind = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    growing_until = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    plants = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    soil = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    companion = [-3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3]
    ready_at = [99999, 0, 99999, 0, 99999, 99999, 0, 99999, 0, 99999, 99999, 0, 99999, 0, 99999, 0, 99999, 0, 99999, 0, 99999, 0, 99999, 0, 0, 99999, 0, 99999, 0, 0, 99999, 0]
    w_q = q_list
    w_ck = comp_kind
    w_plants = plants
    w_soil = soil
    w_comp = companion
    w_ready = ready_at
    w_gu = growing_until
    cursor = 13
    for step in START_APPROACH:
        move(step)
    outer_live = 0
    outer_stopped = False
    finishing = False
    sowing_outer = True
    w_lvl = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    rem_base = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    last_t = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    fert_done = owner != 0
    for at in WAVE0_ORDER:
        for step in WARM_PATHS[cursor][at]:
            move(step)
        cursor = at
        q = q_list[at]
        if q:
            want = comp_kind[q[0]]
            if want == 2:
                plant(BUSH)
                plants[at] = 2
            elif want == 3:
                if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
                    till()
                    soil[at] = True
                    plant(CARROT)
                    plants[at] = 3
                else:
                    plant(BUSH)
                    plants[at] = 2
            cur_p = plants[at]
            for waiting_c in q:
                if comp_kind[waiting_c] == cur_p:
                    ready_at[waiting_c] = growing_until[waiting_c]
                else:
                    ready_at[waiting_c] = 99999
            ready_at[at] = 99999
            continue
        if num_items(HAY) < 131072:
            if can_harvest():
                harvest()
        if WARM_CORE[at]:
            w = get_water()
            if w < 0.9:
                w = hydrate_ramp(w)
                if w > 1.0:
                    w = 1.0
        else:
            w = 0
        plant(TREE)
        dur = 6.6 / (1 + 4 * w)
        gu_est = get_time() + dur
        sp2, k2 = decode_goal[get_companion()]
        while not take_q(at, sp2, k2, gu_est):
            harvest()
            plant(TREE)
            sp2, k2 = decode_goal[get_companion()]
        plants[at] = 4
        companion[at] = sp2
        comp_kind[at] = k2
        if not WARM_CORE[at]:
            outer_live += 1
        t_p = get_time()
        w_lvl[at] = w
        rem_base[at] = 6.6
        last_t[at] = t_p
        if not fert_done and WARM_CORE[at] and num_items(FERT):
            if use_item(FERT):
                fert_done = True
                rem_base[at] = 4.6
                gu = t_p + 4.6 / (1 + 4 * w)
            else:
                gu = t_p + dur
        else:
            gu = t_p + dur
        growing_until[at] = gu
        if sp2 < 0 or plants[sp2] == k2:
            ready_at[at] = gu
        else:
            ready_at[at] = 99999
    build_decodes(wx, wy)
    while True:
        if outer_stopped and not finishing:
            if not outer_live:
                finishing = True
                for ci in CORE_LIST:
                    update_tile_ready(ci, False, True)
        if finishing:
            p0 = 0
            best_p0_val = 999999
            for p_idx in range(11):
                ci_p = CORE_LIST[p_idx]
                if plants[ci_p] == 4:
                    pv = growing_until[ci_p]
                else:
                    pv = 0
                if pv < best_p0_val:
                    best_p0_val = pv
                    p0 = p_idx
            ready_handoff = True
            init_cwish = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            init_swish = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            for ci in CORE_LIST:
                if plants[ci] == 4:
                    sp = companion[ci]
                    if sp >= 0:
                        ck = comp_kind[ci]
                        if plants[sp] != ck:
                            ready_handoff = False
                            break
                        r_ci = (CORE_POS[ci] - p0) % 11
                        cp_sp = CORE_POS[sp]
                        if cp_sp >= 0:
                            if (cp_sp - p0) % 11 < r_ci:
                                if init_cwish[sp] and init_cwish[sp] != ck:
                                    ready_handoff = False
                                    break
                                init_cwish[sp] = ck
                        else:
                            for sid, ed in SUPP_SLOTS_OF[sp]:
                                if (ed - p0) % 11 < r_ci:
                                    if init_swish[sid] and init_swish[sid] != ck:
                                        ready_handoff = False
                                        break
                                    init_swish[sid] = ck
                            if not ready_handoff:
                                break
            if ready_handoff:
                for ci in CORE_LIST:
                    if soil[ci] and plants[ci] != 3:
                        ready_handoff = False
                        break
            if ready_handoff:
                for step in WARM_PATHS[cursor][CORE_LIST[p0]]:
                    move(step)
                resume_sweep(plants, soil, init_cwish, init_swish)
                if p0 > 0:
                    sweep_ramp_tail(p0)
                return
        near = WARM_NEAR[cursor]
        near_cw = WARM_NEAR_CORE[cursor]
        idle_w = -1
        chosen = -1
        while True:
            now = get_time()
            if not outer_stopped:
                if now >= 28:
                    outer_stopped = True
                    sowing_outer = False
                    for oi in OUTER_TREE_LIST:
                        update_tile_ready(oi, False, False)
                    break
            min_r = 99999
            for at in near:
                ra = ready_at[at]
                if ra <= now:
                    chosen = at
                    break
                if ra < min_r:
                    min_r = ra
            if chosen >= 0:
                break
            if min_r > now + 0.45:
                stock_w = num_items(WATER)
                if stock_w >= 6:
                    if stock_w < 10:
                        tw = 0.25
                    elif stock_w < 18:
                        tw = 0.50
                    elif stock_w < 32:
                        tw = 0.75
                    else:
                        tw = 0.9
                    best_wl = tw
                    for at in near_cw:
                        if plants[at] == 4 and w_lvl[at] < best_wl and growing_until[at] > now + 0.4:
                            best_wl = w_lvl[at]
                            idle_w = at
                    if idle_w >= 0:
                        break
        if chosen < 0:
            if idle_w >= 0:
                for step in WARM_PATHS[cursor][idle_w]:
                    move(step)
                cursor = idle_w
                w = get_water()
                now2 = get_time()
                rem = rem_base[idle_w] - (now2 - last_t[idle_w]) * (1 + 4 * w_lvl[idle_w])
                if rem < 0.2:
                    rem = 0.2
                if w < 0.9:
                    w = hydrate_ramp(w)
                    if w > 1.0:
                        w = 1.0
                w_lvl[idle_w] = w
                rem_base[idle_w] = rem
                last_t[idle_w] = now2
                gu = now2 + rem / (1 + 4 * w)
                growing_until[idle_w] = gu
                sp = companion[idle_w]
                if sp < 0 or plants[sp] == comp_kind[idle_w]:
                    ready_at[idle_w] = gu
            continue
        at = chosen
        for step in WARM_PATHS[cursor][at]:
            move(step)
        cursor = at
        kind = plants[at]
        q = q_list[at]
        if kind == 4:
            if can_harvest():
                harvest()
                if not WARM_CORE[at]:
                    outer_live -= 1
                sp = companion[at]
                plants[at] = 1
                companion[at] = -3
                comp_kind[at] = 0
                if sp >= 0:
                    q_list[sp].remove(at)
                    update_tile_ready(sp, sowing_outer, finishing)
                if q:
                    want = comp_kind[q[0]]
                    if want == 3:
                        if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
                            till()
                            soil[at] = True
                            plant(CARROT)
                            plants[at] = 3
                        else:
                            plant(BUSH)
                            plants[at] = 2
                    elif want == 2:
                        plant(BUSH)
                        plants[at] = 2
                    else:
                        plants[at] = 1
                    cur_p = plants[at]
                    for waiting_c in q:
                        if comp_kind[waiting_c] == cur_p:
                            ready_at[waiting_c] = growing_until[waiting_c]
                        else:
                            ready_at[waiting_c] = 99999
                    ready_at[at] = 99999
                elif (WARM_CORE[at] and not finishing) or (WARM_TREE[at] and not WARM_CORE[at] and sowing_outer):
                    if WARM_CORE[at]:
                        w = get_water()
                        if w < 0.9:
                            w = hydrate_ramp(w)
                            if w > 1.0:
                                w = 1.0
                    else:
                        w = 0
                    plant(TREE)
                    dur = 6.6 / (1 + 4 * w)
                    gu_est = get_time() + dur
                    sp2, k2 = decode_goal[get_companion()]
                    while not take_q(at, sp2, k2, gu_est):
                        harvest()
                        plant(TREE)
                        sp2, k2 = decode_goal[get_companion()]
                    plants[at] = 4
                    companion[at] = sp2
                    comp_kind[at] = k2
                    if not WARM_CORE[at]:
                        outer_live += 1
                    t_p = get_time()
                    w_lvl[at] = w
                    rem_base[at] = 6.6
                    last_t[at] = t_p
                    gu = t_p + dur
                    growing_until[at] = gu
                    if sp2 < 0 or plants[sp2] == k2:
                        ready_at[at] = gu
                    else:
                        ready_at[at] = 99999
                else:
                    ready_at[at] = 99999
            else:
                if WARM_CORE[at]:
                    w = get_water()
                    if w < 0.9:
                        w = hydrate_ramp(w)
                        if w > 1.0:
                            w = 1.0
                    w_lvl[at] = w
                    last_t[at] = get_time()
                    rem_base[at] = 0.18 * (1 + 4 * w)
                gu = get_time() + 0.18
                growing_until[at] = gu
                ready_at[at] = gu
        elif q:
            want = comp_kind[q[0]]
            if kind != want:
                if want == 3:
                    if num_items(HAY) >= carrot_hay_reserve and num_items(WOOD) >= carrot_wood_reserve:
                        if not soil[at]:
                            till()
                            soil[at] = True
                        elif kind:
                            harvest()
                        plant(CARROT)
                        plants[at] = 3
                    else:
                        if soil[at] and WARM_CORE[at]:
                            till()
                            soil[at] = False
                        elif kind > 1:
                            harvest()
                        if kind != 2:
                            plant(BUSH)
                        plants[at] = 2
                elif want == 1:
                    if soil[at]:
                        till()
                        soil[at] = False
                    elif kind > 1:
                        harvest()
                    plants[at] = 1
                else:
                    if kind == 5:
                        plants[at] = 2
                    else:
                        if soil[at] and WARM_CORE[at]:
                            till()
                            soil[at] = False
                        elif kind > 1:
                            harvest()
                        plant(BUSH)
                        plants[at] = 2
            cur_p = plants[at]
            for waiting_c in q:
                if comp_kind[waiting_c] == cur_p:
                    ready_at[waiting_c] = growing_until[waiting_c]
                else:
                    ready_at[waiting_c] = 99999
            ready_at[at] = 99999
        elif (WARM_CORE[at] and not finishing) or (WARM_TREE[at] and not WARM_CORE[at] and sowing_outer):
            if soil[at]:
                till()
                soil[at] = False
            elif kind > 1:
                harvest()
            elif num_items(HAY) < 131072:
                if can_harvest():
                    harvest()
            if WARM_CORE[at]:
                w = get_water()
                if w < 0.9:
                    w = hydrate_ramp(w)
                    if w > 1.0:
                        w = 1.0
            else:
                w = 0
            plant(TREE)
            dur = 6.6 / (1 + 4 * w)
            gu_est = get_time() + dur
            sp2, k2 = decode_goal[get_companion()]
            while not take_q(at, sp2, k2, gu_est):
                harvest()
                plant(TREE)
                sp2, k2 = decode_goal[get_companion()]
            plants[at] = 4
            companion[at] = sp2
            comp_kind[at] = k2
            if not WARM_CORE[at]:
                outer_live += 1
            t_p = get_time()
            w_lvl[at] = w
            rem_base[at] = 6.6
            last_t[at] = t_p
            if not fert_done and WARM_CORE[at] and num_items(FERT):
                if use_item(FERT):
                    fert_done = True
                    rem_base[at] = 4.6
                    gu = t_p + 4.6 / (1 + 4 * w)
                else:
                    gu = t_p + dur
            else:
                gu = t_p + dur
            growing_until[at] = gu
            if sp2 < 0 or plants[sp2] == k2:
                ready_at[at] = gu
            else:
                ready_at[at] = 99999
        else:
            ready_at[at] = 99999


def resume_sweep(plants, soil, init_cwish, init_swish):
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global entity_13
    global growing_13
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global entity_21
    global growing_21
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global entity_26
    global growing_26
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global entity_28
    global growing_28
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global entity_15
    global growing_15
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global entity_8
    global growing_8
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global entity_3
    global growing_3
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global entity_6
    global growing_6
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global entity_11
    global growing_11
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global entity_24
    global growing_24
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global entity_19
    global growing_19
    global entity_1
    global soil_1
    global entity_2
    global soil_2
    global entity_4
    global soil_4
    global entity_5
    global soil_5
    global entity_7
    global soil_7
    global entity_9
    global soil_9
    global entity_12
    global soil_12
    global entity_14
    global soil_14
    global entity_17
    global soil_17
    global entity_18
    global soil_18
    global entity_20
    global soil_20
    global entity_22
    global soil_22
    global entity_23
    global soil_23
    global entity_25
    global soil_25
    global entity_27
    global soil_27
    global entity_29
    global soil_29
    global entity_31
    global soil_31
    global swish_0
    global sblk_0_1
    global sblk_0_2
    global sblk_0_3
    global sdir_0
    global swish_1
    global sblk_1_1
    global sblk_1_2
    global sblk_1_3
    global sdir_1
    global swish_2
    global sblk_2_1
    global sblk_2_2
    global sblk_2_3
    global sdir_2
    global swish_3
    global sblk_3_1
    global sblk_3_2
    global sblk_3_3
    global sdir_3
    global swish_4
    global sblk_4_1
    global sblk_4_2
    global sblk_4_3
    global swish_5
    global sblk_5_1
    global sblk_5_2
    global sblk_5_3
    global swish_6
    global sblk_6_1
    global sblk_6_2
    global sblk_6_3
    global sdir_6
    global swish_7
    global sblk_7_1
    global sblk_7_2
    global sblk_7_3
    global swish_8
    global sblk_8_1
    global sblk_8_2
    global sblk_8_3
    global swish_9
    global sblk_9_1
    global sblk_9_2
    global sblk_9_3
    global swish_10
    global sblk_10_1
    global sblk_10_2
    global sblk_10_3
    global swish_11
    global sblk_11_1
    global sblk_11_2
    global sblk_11_3
    global sdir_11
    global swish_12
    global sblk_12_1
    global sblk_12_2
    global sblk_12_3
    global swish_13
    global sblk_13_1
    global sblk_13_2
    global sblk_13_3
    global swish_14
    global sblk_14_1
    global sblk_14_2
    global sblk_14_3
    global swish_15
    global sblk_15_1
    global sblk_15_2
    global sblk_15_3
    global swish_16
    global sblk_16_1
    global sblk_16_2
    global sblk_16_3
    global swish_17
    global sblk_17_1
    global sblk_17_2
    global sblk_17_3
    global sdir_17
    global swish_18
    global sblk_18_1
    global sblk_18_2
    global sblk_18_3
    global sdir_18
    global swish_19
    global sblk_19_1
    global sblk_19_2
    global sblk_19_3
    global sdir_19
    global swish_20
    global sblk_20_1
    global sblk_20_2
    global sblk_20_3
    global swish_21
    global sblk_21_1
    global sblk_21_2
    global sblk_21_3
    global swish_22
    global sblk_22_1
    global sblk_22_2
    global sblk_22_3
    global sdir_22
    global swish_23
    global sblk_23_1
    global sblk_23_2
    global sblk_23_3
    global sdir_23
    w = init_cwish[13]
    wish_13 = w
    blocked_13_1 = (w != 0) and (w != 1)
    blocked_13_2 = (w != 0) and (w != 2)
    if plants[13] == 4:
        growing_13 = 1
        entity_13 = 1
    else:
        growing_13 = 0
        entity_13 = plants[13]
    w = init_cwish[21]
    wish_21 = w
    blocked_21_1 = (w != 0) and (w != 1)
    blocked_21_2 = (w != 0) and (w != 2)
    if plants[21] == 4:
        growing_21 = 1
        entity_21 = 1
    else:
        growing_21 = 0
        entity_21 = plants[21]
    w = init_cwish[26]
    wish_26 = w
    blocked_26_1 = (w != 0) and (w != 1)
    blocked_26_2 = (w != 0) and (w != 2)
    if plants[26] == 4:
        growing_26 = 1
        entity_26 = 1
    else:
        growing_26 = 0
        entity_26 = plants[26]
    w = init_cwish[28]
    wish_28 = w
    blocked_28_1 = (w != 0) and (w != 1)
    blocked_28_2 = (w != 0) and (w != 2)
    if plants[28] == 4:
        growing_28 = 1
        entity_28 = 1
    else:
        growing_28 = 0
        entity_28 = plants[28]
    w = init_cwish[15]
    wish_15 = w
    blocked_15_1 = (w != 0) and (w != 1)
    blocked_15_2 = (w != 0) and (w != 2)
    if plants[15] == 4:
        growing_15 = 1
        entity_15 = 1
    else:
        growing_15 = 0
        entity_15 = plants[15]
    w = init_cwish[8]
    wish_8 = w
    blocked_8_1 = (w != 0) and (w != 1)
    blocked_8_2 = (w != 0) and (w != 2)
    if plants[8] == 4:
        growing_8 = 1
        entity_8 = 1
    else:
        growing_8 = 0
        entity_8 = plants[8]
    w = init_cwish[3]
    wish_3 = w
    blocked_3_1 = (w != 0) and (w != 1)
    blocked_3_2 = (w != 0) and (w != 2)
    if plants[3] == 4:
        growing_3 = 1
        entity_3 = 1
    else:
        growing_3 = 0
        entity_3 = plants[3]
    w = init_cwish[6]
    wish_6 = w
    blocked_6_1 = (w != 0) and (w != 1)
    blocked_6_2 = (w != 0) and (w != 2)
    if plants[6] == 4:
        growing_6 = 1
        entity_6 = 1
    else:
        growing_6 = 0
        entity_6 = plants[6]
    w = init_cwish[11]
    wish_11 = w
    blocked_11_1 = (w != 0) and (w != 1)
    blocked_11_2 = (w != 0) and (w != 2)
    if plants[11] == 4:
        growing_11 = 1
        entity_11 = 1
    else:
        growing_11 = 0
        entity_11 = plants[11]
    w = init_cwish[24]
    wish_24 = w
    blocked_24_1 = (w != 0) and (w != 1)
    blocked_24_2 = (w != 0) and (w != 2)
    if plants[24] == 4:
        growing_24 = 1
        entity_24 = 1
    else:
        growing_24 = 0
        entity_24 = plants[24]
    w = init_cwish[19]
    wish_19 = w
    blocked_19_1 = (w != 0) and (w != 1)
    blocked_19_2 = (w != 0) and (w != 2)
    if plants[19] == 4:
        growing_19 = 1
        entity_19 = 1
    else:
        growing_19 = 0
        entity_19 = plants[19]
    entity_1 = plants[1]
    soil_1 = soil[1]
    entity_2 = plants[2]
    soil_2 = soil[2]
    entity_4 = plants[4]
    soil_4 = soil[4]
    entity_5 = plants[5]
    soil_5 = soil[5]
    entity_7 = plants[7]
    soil_7 = soil[7]
    entity_9 = plants[9]
    soil_9 = soil[9]
    entity_12 = plants[12]
    soil_12 = soil[12]
    entity_14 = plants[14]
    soil_14 = soil[14]
    entity_17 = plants[17]
    soil_17 = soil[17]
    entity_18 = plants[18]
    soil_18 = soil[18]
    entity_20 = plants[20]
    soil_20 = soil[20]
    entity_22 = plants[22]
    soil_22 = soil[22]
    entity_23 = plants[23]
    soil_23 = soil[23]
    entity_25 = plants[25]
    soil_25 = soil[25]
    entity_27 = plants[27]
    soil_27 = soil[27]
    entity_29 = plants[29]
    soil_29 = soil[29]
    entity_31 = plants[31]
    soil_31 = soil[31]
    w = init_swish[0]
    swish_0 = w
    sblk_0_1 = (w != 0) and (w != 1)
    sblk_0_2 = (w != 0) and (w != 2)
    sblk_0_3 = (w != 0) and (w != 3)
    sdir_0 = False
    w = init_swish[1]
    swish_1 = w
    sblk_1_1 = (w != 0) and (w != 1)
    sblk_1_2 = (w != 0) and (w != 2)
    sblk_1_3 = (w != 0) and (w != 3)
    sdir_1 = False
    w = init_swish[2]
    swish_2 = w
    sblk_2_1 = (w != 0) and (w != 1)
    sblk_2_2 = (w != 0) and (w != 2)
    sblk_2_3 = (w != 0) and (w != 3)
    sdir_2 = False
    w = init_swish[3]
    swish_3 = w
    sblk_3_1 = (w != 0) and (w != 1)
    sblk_3_2 = (w != 0) and (w != 2)
    sblk_3_3 = (w != 0) and (w != 3)
    sdir_3 = False
    w = init_swish[4]
    swish_4 = w
    sblk_4_1 = (w != 0) and (w != 1)
    sblk_4_2 = (w != 0) and (w != 2)
    sblk_4_3 = (w != 0) and (w != 3)
    w = init_swish[5]
    swish_5 = w
    sblk_5_1 = (w != 0) and (w != 1)
    sblk_5_2 = (w != 0) and (w != 2)
    sblk_5_3 = (w != 0) and (w != 3)
    w = init_swish[6]
    swish_6 = w
    sblk_6_1 = (w != 0) and (w != 1)
    sblk_6_2 = (w != 0) and (w != 2)
    sblk_6_3 = (w != 0) and (w != 3)
    sdir_6 = False
    w = init_swish[7]
    swish_7 = w
    sblk_7_1 = (w != 0) and (w != 1)
    sblk_7_2 = (w != 0) and (w != 2)
    sblk_7_3 = (w != 0) and (w != 3)
    w = init_swish[8]
    swish_8 = w
    sblk_8_1 = (w != 0) and (w != 1)
    sblk_8_2 = (w != 0) and (w != 2)
    sblk_8_3 = (w != 0) and (w != 3)
    w = init_swish[9]
    swish_9 = w
    sblk_9_1 = (w != 0) and (w != 1)
    sblk_9_2 = (w != 0) and (w != 2)
    sblk_9_3 = (w != 0) and (w != 3)
    w = init_swish[10]
    swish_10 = w
    sblk_10_1 = (w != 0) and (w != 1)
    sblk_10_2 = (w != 0) and (w != 2)
    sblk_10_3 = (w != 0) and (w != 3)
    w = init_swish[11]
    swish_11 = w
    sblk_11_1 = (w != 0) and (w != 1)
    sblk_11_2 = (w != 0) and (w != 2)
    sblk_11_3 = (w != 0) and (w != 3)
    sdir_11 = False
    w = init_swish[12]
    swish_12 = w
    sblk_12_1 = (w != 0) and (w != 1)
    sblk_12_2 = (w != 0) and (w != 2)
    sblk_12_3 = (w != 0) and (w != 3)
    w = init_swish[13]
    swish_13 = w
    sblk_13_1 = (w != 0) and (w != 1)
    sblk_13_2 = (w != 0) and (w != 2)
    sblk_13_3 = (w != 0) and (w != 3)
    w = init_swish[14]
    swish_14 = w
    sblk_14_1 = (w != 0) and (w != 1)
    sblk_14_2 = (w != 0) and (w != 2)
    sblk_14_3 = (w != 0) and (w != 3)
    w = init_swish[15]
    swish_15 = w
    sblk_15_1 = (w != 0) and (w != 1)
    sblk_15_2 = (w != 0) and (w != 2)
    sblk_15_3 = (w != 0) and (w != 3)
    w = init_swish[16]
    swish_16 = w
    sblk_16_1 = (w != 0) and (w != 1)
    sblk_16_2 = (w != 0) and (w != 2)
    sblk_16_3 = (w != 0) and (w != 3)
    w = init_swish[17]
    swish_17 = w
    sblk_17_1 = (w != 0) and (w != 1)
    sblk_17_2 = (w != 0) and (w != 2)
    sblk_17_3 = (w != 0) and (w != 3)
    sdir_17 = False
    w = init_swish[18]
    swish_18 = w
    sblk_18_1 = (w != 0) and (w != 1)
    sblk_18_2 = (w != 0) and (w != 2)
    sblk_18_3 = (w != 0) and (w != 3)
    sdir_18 = False
    w = init_swish[19]
    swish_19 = w
    sblk_19_1 = (w != 0) and (w != 1)
    sblk_19_2 = (w != 0) and (w != 2)
    sblk_19_3 = (w != 0) and (w != 3)
    sdir_19 = False
    w = init_swish[20]
    swish_20 = w
    sblk_20_1 = (w != 0) and (w != 1)
    sblk_20_2 = (w != 0) and (w != 2)
    sblk_20_3 = (w != 0) and (w != 3)
    w = init_swish[21]
    swish_21 = w
    sblk_21_1 = (w != 0) and (w != 1)
    sblk_21_2 = (w != 0) and (w != 2)
    sblk_21_3 = (w != 0) and (w != 3)
    w = init_swish[22]
    swish_22 = w
    sblk_22_1 = (w != 0) and (w != 1)
    sblk_22_2 = (w != 0) and (w != 2)
    sblk_22_3 = (w != 0) and (w != 3)
    sdir_22 = False
    w = init_swish[23]
    swish_23 = w
    sblk_23_1 = (w != 0) and (w != 1)
    sblk_23_2 = (w != 0) and (w != 2)
    sblk_23_3 = (w != 0) and (w != 3)
    sdir_23 = False


def build_warm_decode(x, y):
    x_5 = (x + (-5)) % 32
    x_6 = (x + (-4)) % 32
    x_7 = (x + (-3)) % 32
    x_8 = (x + (-2)) % 32
    x_9 = (x + (-1)) % 32
    x_10 = (x + (0)) % 32
    x_11 = (x + (1)) % 32
    x_12 = (x + (2)) % 32
    x_13 = (x + (3)) % 32
    x_14 = (x + (4)) % 32
    x_15 = (x + (5)) % 32
    x_16 = (x + (6)) % 32
    y_4 = (y + (-6)) % 32
    y_5 = (y + (-5)) % 32
    y_6 = (y + (-4)) % 32
    y_7 = (y + (-3)) % 32
    y_8 = (y + (-2)) % 32
    y_9 = (y + (-1)) % 32
    y_10 = (y + (0)) % 32
    y_11 = (y + (1)) % 32
    y_12 = (y + (2)) % 32
    y_13 = (y + (3)) % 32
    y_14 = (y + (4)) % 32
    y_15 = (y + (5)) % 32
    y_16 = (y + (6)) % 32
    p_0 = (x_5, y_8)
    p_1 = (x_5, y_10)
    p_2 = (x_6, y_7)
    p_3 = (x_6, y_8)
    p_4 = (x_6, y_9)
    p_5 = (x_6, y_10)
    p_6 = (x_6, y_11)
    p_7 = (x_7, y_6)
    p_8 = (x_7, y_7)
    p_9 = (x_7, y_8)
    p_10 = (x_7, y_9)
    p_11 = (x_7, y_10)
    p_12 = (x_7, y_11)
    p_13 = (x_7, y_12)
    p_14 = (x_8, y_5)
    p_15 = (x_8, y_6)
    p_16 = (x_8, y_7)
    p_17 = (x_8, y_8)
    p_18 = (x_8, y_9)
    p_19 = (x_8, y_10)
    p_20 = (x_8, y_11)
    p_21 = (x_8, y_12)
    p_22 = (x_8, y_13)
    p_23 = (x_9, y_6)
    p_24 = (x_9, y_7)
    p_25 = (x_9, y_8)
    p_26 = (x_9, y_9)
    p_27 = (x_9, y_10)
    p_28 = (x_9, y_11)
    p_29 = (x_9, y_12)
    p_30 = (x_9, y_13)
    p_31 = (x_9, y_14)
    p_32 = (x_10, y_5)
    p_33 = (x_10, y_6)
    p_34 = (x_10, y_7)
    p_35 = (x_10, y_8)
    p_36 = (x_10, y_9)
    p_37 = (x_10, y_10)
    p_38 = (x_10, y_11)
    p_39 = (x_10, y_12)
    p_40 = (x_10, y_13)
    p_41 = (x_10, y_14)
    p_42 = (x_10, y_15)
    p_43 = (x_11, y_4)
    p_44 = (x_11, y_5)
    p_45 = (x_11, y_6)
    p_46 = (x_11, y_7)
    p_47 = (x_11, y_8)
    p_48 = (x_11, y_9)
    p_49 = (x_11, y_10)
    p_50 = (x_11, y_11)
    p_51 = (x_11, y_12)
    p_52 = (x_11, y_13)
    p_53 = (x_11, y_14)
    p_54 = (x_11, y_15)
    p_55 = (x_11, y_16)
    p_56 = (x_12, y_5)
    p_57 = (x_12, y_6)
    p_58 = (x_12, y_7)
    p_59 = (x_12, y_8)
    p_60 = (x_12, y_9)
    p_61 = (x_12, y_10)
    p_62 = (x_12, y_11)
    p_63 = (x_12, y_12)
    p_64 = (x_12, y_13)
    p_65 = (x_12, y_14)
    p_66 = (x_12, y_15)
    p_67 = (x_13, y_6)
    p_68 = (x_13, y_7)
    p_69 = (x_13, y_8)
    p_70 = (x_13, y_9)
    p_71 = (x_13, y_10)
    p_72 = (x_13, y_11)
    p_73 = (x_13, y_12)
    p_74 = (x_13, y_13)
    p_75 = (x_13, y_14)
    p_76 = (x_14, y_7)
    p_77 = (x_14, y_8)
    p_78 = (x_14, y_9)
    p_79 = (x_14, y_10)
    p_80 = (x_14, y_11)
    p_81 = (x_14, y_12)
    p_82 = (x_14, y_13)
    p_83 = (x_15, y_8)
    p_84 = (x_15, y_9)
    p_85 = (x_15, y_10)
    p_86 = (x_15, y_11)
    p_87 = (x_15, y_12)
    p_88 = (x_16, y_9)
    p_89 = (x_16, y_11)
    return {
        (Entities.Grass, p_0): (-3, 1),
        (Entities.Bush, p_0): (-3, 2),
        (Entities.Carrot, p_0): (-3, 3),
        (Entities.Grass, p_1): (-3, 1),
        (Entities.Bush, p_1): (-3, 2),
        (Entities.Carrot, p_1): (-3, 3),
        (Entities.Grass, p_2): (-3, 1),
        (Entities.Bush, p_2): (-3, 2),
        (Entities.Carrot, p_2): (-3, 3),
        (Entities.Grass, p_3): (-3, 1),
        (Entities.Bush, p_3): (-3, 2),
        (Entities.Carrot, p_3): (-3, 3),
        (Entities.Grass, p_4): (-3, 1),
        (Entities.Bush, p_4): (-3, 2),
        (Entities.Carrot, p_4): (-3, 3),
        (Entities.Grass, p_5): (-3, 1),
        (Entities.Bush, p_5): (-3, 2),
        (Entities.Carrot, p_5): (-3, 3),
        (Entities.Grass, p_6): (-2, 1),
        (Entities.Bush, p_6): (-3, 2),
        (Entities.Carrot, p_6): (-3, 3),
        (Entities.Grass, p_7): (-3, 1),
        (Entities.Bush, p_7): (-3, 2),
        (Entities.Carrot, p_7): (-3, 3),
        (Entities.Grass, p_8): (-3, 1),
        (Entities.Bush, p_8): (-3, 2),
        (Entities.Carrot, p_8): (-3, 3),
        (Entities.Grass, p_9): (-2, 1),
        (Entities.Bush, p_9): (-3, 2),
        (Entities.Carrot, p_9): (-3, 3),
        (Entities.Grass, p_10): (-3, 1),
        (Entities.Bush, p_10): (-3, 2),
        (Entities.Carrot, p_10): (-3, 3),
        (Entities.Grass, p_11): (-1, 1),
        (Entities.Bush, p_11): (-3, 2),
        (Entities.Carrot, p_11): (-3, 3),
        (Entities.Grass, p_12): (-3, 1),
        (Entities.Bush, p_12): (-3, 2),
        (Entities.Carrot, p_12): (-3, 3),
        (Entities.Grass, p_13): (-3, 1),
        (Entities.Bush, p_13): (-3, 2),
        (Entities.Carrot, p_13): (-3, 3),
        (Entities.Grass, p_14): (-3, 1),
        (Entities.Bush, p_14): (-3, 2),
        (Entities.Carrot, p_14): (-3, 3),
        (Entities.Grass, p_15): (-3, 1),
        (Entities.Bush, p_15): (-3, 2),
        (Entities.Carrot, p_15): (-3, 3),
        (Entities.Grass, p_16): (-2, 1),
        (Entities.Bush, p_16): (-3, 2),
        (Entities.Carrot, p_16): (-3, 3),
        (Entities.Grass, p_17): (1, 1),
        (Entities.Bush, p_17): (1, 2),
        (Entities.Carrot, p_17): (1, 3),
        (Entities.Grass, p_18): (2, 1),
        (Entities.Bush, p_18): (2, 2),
        (Entities.Carrot, p_18): (2, 3),
        (Entities.Grass, p_19): (3, 1),
        (Entities.Bush, p_19): (3, 2),
        (Entities.Carrot, p_19): (-3, 3),
        (Entities.Grass, p_20): (4, 1),
        (Entities.Bush, p_20): (4, 2),
        (Entities.Carrot, p_20): (4, 3),
        (Entities.Grass, p_21): (-3, 1),
        (Entities.Bush, p_21): (-3, 2),
        (Entities.Carrot, p_21): (-3, 3),
        (Entities.Grass, p_22): (-3, 1),
        (Entities.Bush, p_22): (-3, 2),
        (Entities.Carrot, p_22): (-3, 3),
        (Entities.Grass, p_23): (-3, 1),
        (Entities.Bush, p_23): (-3, 2),
        (Entities.Carrot, p_23): (-3, 3),
        (Entities.Grass, p_24): (-3, 1),
        (Entities.Bush, p_24): (-3, 2),
        (Entities.Carrot, p_24): (-3, 3),
        (Entities.Grass, p_25): (5, 1),
        (Entities.Bush, p_25): (5, 2),
        (Entities.Carrot, p_25): (5, 3),
        (Entities.Grass, p_26): (6, 1),
        (Entities.Bush, p_26): (6, 2),
        (Entities.Carrot, p_26): (-3, 3),
        (Entities.Grass, p_27): (7, 1),
        (Entities.Bush, p_27): (7, 2),
        (Entities.Carrot, p_27): (7, 3),
        (Entities.Grass, p_28): (8, 1),
        (Entities.Bush, p_28): (8, 2),
        (Entities.Carrot, p_28): (-3, 3),
        (Entities.Grass, p_29): (9, 1),
        (Entities.Bush, p_29): (9, 2),
        (Entities.Carrot, p_29): (9, 3),
        (Entities.Grass, p_30): (-3, 1),
        (Entities.Bush, p_30): (-3, 2),
        (Entities.Carrot, p_30): (-3, 3),
        (Entities.Grass, p_31): (-2, 1),
        (Entities.Bush, p_31): (-3, 2),
        (Entities.Carrot, p_31): (-3, 3),
        (Entities.Grass, p_32): (-3, 1),
        (Entities.Bush, p_32): (-3, 2),
        (Entities.Carrot, p_32): (-3, 3),
        (Entities.Grass, p_33): (-3, 1),
        (Entities.Bush, p_33): (-3, 2),
        (Entities.Carrot, p_33): (-3, 3),
        (Entities.Grass, p_34): (-1, 1),
        (Entities.Bush, p_34): (-3, 2),
        (Entities.Carrot, p_34): (-3, 3),
        (Entities.Grass, p_35): (11, 1),
        (Entities.Bush, p_35): (11, 2),
        (Entities.Carrot, p_35): (-3, 3),
        (Entities.Grass, p_36): (12, 1),
        (Entities.Bush, p_36): (12, 2),
        (Entities.Carrot, p_36): (12, 3),
        (Entities.Grass, p_37): (13, 1),
        (Entities.Bush, p_37): (13, 2),
        (Entities.Carrot, p_37): (-3, 3),
        (Entities.Grass, p_38): (14, 1),
        (Entities.Bush, p_38): (14, 2),
        (Entities.Carrot, p_38): (14, 3),
        (Entities.Grass, p_39): (15, 1),
        (Entities.Bush, p_39): (15, 2),
        (Entities.Carrot, p_39): (-3, 3),
        (Entities.Grass, p_40): (-1, 1),
        (Entities.Bush, p_40): (-3, 2),
        (Entities.Carrot, p_40): (-3, 3),
        (Entities.Grass, p_41): (-3, 1),
        (Entities.Bush, p_41): (-3, 2),
        (Entities.Carrot, p_41): (-3, 3),
        (Entities.Grass, p_42): (-3, 1),
        (Entities.Bush, p_42): (-3, 2),
        (Entities.Carrot, p_42): (-3, 3),
        (Entities.Grass, p_43): (-2, 1),
        (Entities.Bush, p_43): (-3, 2),
        (Entities.Carrot, p_43): (-3, 3),
        (Entities.Grass, p_44): (-3, 1),
        (Entities.Bush, p_44): (-3, 2),
        (Entities.Carrot, p_44): (-3, 3),
        (Entities.Grass, p_45): (-2, 1),
        (Entities.Bush, p_45): (-3, 2),
        (Entities.Carrot, p_45): (-3, 3),
        (Entities.Grass, p_46): (17, 1),
        (Entities.Bush, p_46): (17, 2),
        (Entities.Carrot, p_46): (17, 3),
        (Entities.Grass, p_47): (18, 1),
        (Entities.Bush, p_47): (18, 2),
        (Entities.Carrot, p_47): (18, 3),
        (Entities.Grass, p_48): (19, 1),
        (Entities.Bush, p_48): (19, 2),
        (Entities.Carrot, p_48): (-3, 3),
        (Entities.Grass, p_49): (20, 1),
        (Entities.Bush, p_49): (20, 2),
        (Entities.Carrot, p_49): (20, 3),
        (Entities.Grass, p_50): (21, 1),
        (Entities.Bush, p_50): (21, 2),
        (Entities.Carrot, p_50): (-3, 3),
        (Entities.Grass, p_51): (22, 1),
        (Entities.Bush, p_51): (22, 2),
        (Entities.Carrot, p_51): (22, 3),
        (Entities.Grass, p_52): (23, 1),
        (Entities.Bush, p_52): (23, 2),
        (Entities.Carrot, p_52): (23, 3),
        (Entities.Grass, p_53): (-3, 1),
        (Entities.Bush, p_53): (-3, 2),
        (Entities.Carrot, p_53): (-3, 3),
        (Entities.Grass, p_54): (-3, 1),
        (Entities.Bush, p_54): (-3, 2),
        (Entities.Carrot, p_54): (-3, 3),
        (Entities.Grass, p_55): (-3, 1),
        (Entities.Bush, p_55): (-3, 2),
        (Entities.Carrot, p_55): (-3, 3),
        (Entities.Grass, p_56): (-3, 1),
        (Entities.Bush, p_56): (-3, 2),
        (Entities.Carrot, p_56): (-3, 3),
        (Entities.Grass, p_57): (-3, 1),
        (Entities.Bush, p_57): (-3, 2),
        (Entities.Carrot, p_57): (-3, 3),
        (Entities.Grass, p_58): (-3, 1),
        (Entities.Bush, p_58): (-3, 2),
        (Entities.Carrot, p_58): (-3, 3),
        (Entities.Grass, p_59): (24, 1),
        (Entities.Bush, p_59): (24, 2),
        (Entities.Carrot, p_59): (-3, 3),
        (Entities.Grass, p_60): (25, 1),
        (Entities.Bush, p_60): (25, 2),
        (Entities.Carrot, p_60): (25, 3),
        (Entities.Grass, p_61): (26, 1),
        (Entities.Bush, p_61): (26, 2),
        (Entities.Carrot, p_61): (-3, 3),
        (Entities.Grass, p_62): (27, 1),
        (Entities.Bush, p_62): (27, 2),
        (Entities.Carrot, p_62): (27, 3),
        (Entities.Grass, p_63): (28, 1),
        (Entities.Bush, p_63): (28, 2),
        (Entities.Carrot, p_63): (-3, 3),
        (Entities.Grass, p_64): (-2, 1),
        (Entities.Bush, p_64): (-3, 2),
        (Entities.Carrot, p_64): (-3, 3),
        (Entities.Grass, p_65): (-3, 1),
        (Entities.Bush, p_65): (-3, 2),
        (Entities.Carrot, p_65): (-3, 3),
        (Entities.Grass, p_66): (-3, 1),
        (Entities.Bush, p_66): (-3, 2),
        (Entities.Carrot, p_66): (-3, 3),
        (Entities.Grass, p_67): (-3, 1),
        (Entities.Bush, p_67): (-3, 2),
        (Entities.Carrot, p_67): (-3, 3),
        (Entities.Grass, p_68): (-3, 1),
        (Entities.Bush, p_68): (-3, 2),
        (Entities.Carrot, p_68): (-3, 3),
        (Entities.Grass, p_69): (-3, 1),
        (Entities.Bush, p_69): (-3, 2),
        (Entities.Carrot, p_69): (-3, 3),
        (Entities.Grass, p_70): (29, 1),
        (Entities.Bush, p_70): (29, 2),
        (Entities.Carrot, p_70): (29, 3),
        (Entities.Grass, p_71): (-1, 1),
        (Entities.Bush, p_71): (-3, 2),
        (Entities.Carrot, p_71): (-3, 3),
        (Entities.Grass, p_72): (31, 1),
        (Entities.Bush, p_72): (31, 2),
        (Entities.Carrot, p_72): (31, 3),
        (Entities.Grass, p_73): (-2, 1),
        (Entities.Bush, p_73): (-3, 2),
        (Entities.Carrot, p_73): (-3, 3),
        (Entities.Grass, p_74): (-3, 1),
        (Entities.Bush, p_74): (-3, 2),
        (Entities.Carrot, p_74): (-3, 3),
        (Entities.Grass, p_75): (-3, 1),
        (Entities.Bush, p_75): (-3, 2),
        (Entities.Carrot, p_75): (-3, 3),
        (Entities.Grass, p_76): (-3, 1),
        (Entities.Bush, p_76): (-3, 2),
        (Entities.Carrot, p_76): (-3, 3),
        (Entities.Grass, p_77): (-3, 1),
        (Entities.Bush, p_77): (-3, 2),
        (Entities.Carrot, p_77): (-3, 3),
        (Entities.Grass, p_78): (-2, 1),
        (Entities.Bush, p_78): (-3, 2),
        (Entities.Carrot, p_78): (-3, 3),
        (Entities.Grass, p_79): (-3, 1),
        (Entities.Bush, p_79): (-3, 2),
        (Entities.Carrot, p_79): (-3, 3),
        (Entities.Grass, p_80): (-3, 1),
        (Entities.Bush, p_80): (-3, 2),
        (Entities.Carrot, p_80): (-3, 3),
        (Entities.Grass, p_81): (-3, 1),
        (Entities.Bush, p_81): (-3, 2),
        (Entities.Carrot, p_81): (-3, 3),
        (Entities.Grass, p_82): (-3, 1),
        (Entities.Bush, p_82): (-3, 2),
        (Entities.Carrot, p_82): (-3, 3),
        (Entities.Grass, p_83): (-3, 1),
        (Entities.Bush, p_83): (-3, 2),
        (Entities.Carrot, p_83): (-3, 3),
        (Entities.Grass, p_84): (-3, 1),
        (Entities.Bush, p_84): (-3, 2),
        (Entities.Carrot, p_84): (-3, 3),
        (Entities.Grass, p_85): (-3, 1),
        (Entities.Bush, p_85): (-3, 2),
        (Entities.Carrot, p_85): (-3, 3),
        (Entities.Grass, p_86): (-3, 1),
        (Entities.Bush, p_86): (-3, 2),
        (Entities.Carrot, p_86): (-3, 3),
        (Entities.Grass, p_87): (-3, 1),
        (Entities.Bush, p_87): (-3, 2),
        (Entities.Carrot, p_87): (-3, 3),
        (Entities.Grass, p_88): (-2, 1),
        (Entities.Bush, p_88): (-3, 2),
        (Entities.Carrot, p_88): (-3, 3),
        (Entities.Grass, p_89): (-3, 1),
        (Entities.Bush, p_89): (-3, 2),
        (Entities.Carrot, p_89): (-3, 3),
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
    (path_0, path_47, path_46, path_1, path_40, path_36, path_35, path_2, path_30, path_31, path_28, path_27, path_26, path_3, path_21, path_22, path_23, path_20, path_19, path_18, path_4, path_14, path_15, path_16, path_13, path_12, path_5, path_9, path_10, path_8, path_6, path_7),
    (path_66, path_0, path_52, path_53, path_54, path_1, path_40, path_41, path_42, path_43, path_35, path_2, path_30, path_31, path_32, path_33, path_34, path_26, path_3, path_21, path_22, path_23, path_24, path_25, path_4, path_14, path_15, path_16, path_17, path_9, path_10, path_11),
    (path_65, path_58, path_0, path_52, path_53, path_46, path_1, path_40, path_41, path_42, path_36, path_35, path_2, path_30, path_31, path_32, path_33, path_27, path_26, path_3, path_21, path_22, path_23, path_24, path_18, path_4, path_14, path_15, path_16, path_5, path_9, path_10),
    (path_64, path_59, path_58, path_0, path_52, path_47, path_46, path_1, path_40, path_41, path_37, path_36, path_35, path_2, path_30, path_31, path_32, path_28, path_27, path_26, path_3, path_21, path_22, path_23, path_19, path_18, path_4, path_14, path_15, path_12, path_5, path_9),
    (path_71, path_60, path_59, path_58, path_0, path_48, path_47, path_46, path_1, path_40, path_38, path_37, path_36, path_35, path_2, path_30, path_31, path_29, path_28, path_27, path_26, path_3, path_21, path_22, path_20, path_19, path_18, path_4, path_14, path_13, path_12, path_5),
    (path_79, path_64, path_65, path_66, path_67, path_0, path_52, path_53, path_54, path_55, path_46, path_1, path_40, path_41, path_42, path_43, path_44, path_35, path_2, path_30, path_31, path_32, path_33, path_34, path_3, path_21, path_22, path_23, path_24, path_14, path_15, path_16),
    (path_78, path_71, path_64, path_65, path_66, path_58, path_0, path_52, path_53, path_54, path_47, path_46, path_1, path_40, path_41, path_42, path_43, path_36, path_35, path_2, path_30, path_31, path_32, path_33, path_26, path_3, path_21, path_22, path_23, path_4, path_14, path_15),
    (path_77, path_72, path_71, path_64, path_65, path_59, path_58, path_0, path_52, path_53, path_48, path_47, path_46, path_1, path_40, path_41, path_42, path_37, path_36, path_35, path_2, path_30, path_31, path_32, path_27, path_26, path_3, path_21, path_22, path_18, path_4, path_14),
    (path_83, path_73, path_72, path_71, path_64, path_60, path_59, path_58, path_0, path_52, path_49, path_48, path_47, path_46, path_1, path_40, path_41, path_38, path_37, path_36, path_35, path_2, path_30, path_31, path_28, path_27, path_26, path_3, path_21, path_19, path_18, path_4),
    (path_84, path_74, path_73, path_72, path_71, path_61, path_60, path_59, path_58, path_0, path_50, path_49, path_48, path_47, path_46, path_1, path_40, path_39, path_38, path_37, path_36, path_35, path_2, path_30, path_29, path_28, path_27, path_26, path_3, path_20, path_19, path_18),
    (path_91, path_78, path_79, path_80, path_81, path_65, path_66, path_67, path_68, path_69, path_0, path_52, path_53, path_54, path_55, path_56, path_57, path_1, path_40, path_41, path_42, path_43, path_44, path_45, path_30, path_31, path_32, path_33, path_34, path_22, path_23, path_24),
    (path_90, path_77, path_78, path_79, path_80, path_64, path_65, path_66, path_67, path_68, path_58, path_0, path_52, path_53, path_54, path_55, path_56, path_46, path_1, path_40, path_41, path_42, path_43, path_44, path_2, path_30, path_31, path_32, path_33, path_21, path_22, path_23),
    (path_89, path_83, path_77, path_78, path_79, path_71, path_64, path_65, path_66, path_67, path_59, path_58, path_0, path_52, path_53, path_54, path_55, path_47, path_46, path_1, path_40, path_41, path_42, path_43, path_35, path_2, path_30, path_31, path_32, path_3, path_21, path_22),
    (path_88, path_84, path_83, path_77, path_78, path_72, path_71, path_64, path_65, path_66, path_60, path_59, path_58, path_0, path_52, path_53, path_54, path_48, path_47, path_46, path_1, path_40, path_41, path_42, path_36, path_35, path_2, path_30, path_31, path_26, path_3, path_21),
    (path_93, path_85, path_84, path_83, path_77, path_73, path_72, path_71, path_64, path_65, path_61, path_60, path_59, path_58, path_0, path_52, path_53, path_49, path_48, path_47, path_46, path_1, path_40, path_41, path_37, path_36, path_35, path_2, path_30, path_27, path_26, path_3),
    (path_94, path_86, path_85, path_84, path_83, path_74, path_73, path_72, path_71, path_64, path_62, path_61, path_60, path_59, path_58, path_0, path_52, path_50, path_49, path_48, path_47, path_46, path_1, path_40, path_38, path_37, path_36, path_35, path_2, path_28, path_27, path_26),
    (path_95, path_87, path_86, path_85, path_84, path_75, path_74, path_73, path_72, path_71, path_63, path_62, path_61, path_60, path_59, path_58, path_0, path_51, path_50, path_49, path_48, path_47, path_46, path_1, path_39, path_38, path_37, path_36, path_35, path_29, path_28, path_27),
    (path_101, path_89, path_90, path_91, path_92, path_78, path_79, path_80, path_81, path_82, path_64, path_65, path_66, path_67, path_68, path_69, path_70, path_0, path_52, path_53, path_54, path_55, path_56, path_57, path_40, path_41, path_42, path_43, path_44, path_31, path_32, path_33),
    (path_100, path_88, path_89, path_90, path_91, path_77, path_78, path_79, path_80, path_81, path_71, path_64, path_65, path_66, path_67, path_68, path_69, path_58, path_0, path_52, path_53, path_54, path_55, path_56, path_1, path_40, path_41, path_42, path_43, path_30, path_31, path_32),
    (path_99, path_93, path_88, path_89, path_90, path_83, path_77, path_78, path_79, path_80, path_72, path_71, path_64, path_65, path_66, path_67, path_68, path_59, path_58, path_0, path_52, path_53, path_54, path_55, path_46, path_1, path_40, path_41, path_42, path_2, path_30, path_31),
    (path_98, path_94, path_93, path_88, path_89, path_84, path_83, path_77, path_78, path_79, path_73, path_72, path_71, path_64, path_65, path_66, path_67, path_60, path_59, path_58, path_0, path_52, path_53, path_54, path_47, path_46, path_1, path_40, path_41, path_35, path_2, path_30),
    (path_102, path_95, path_94, path_93, path_88, path_85, path_84, path_83, path_77, path_78, path_74, path_73, path_72, path_71, path_64, path_65, path_66, path_61, path_60, path_59, path_58, path_0, path_52, path_53, path_48, path_47, path_46, path_1, path_40, path_36, path_35, path_2),
    (path_103, path_96, path_95, path_94, path_93, path_86, path_85, path_84, path_83, path_77, path_75, path_74, path_73, path_72, path_71, path_64, path_65, path_62, path_61, path_60, path_59, path_58, path_0, path_52, path_49, path_48, path_47, path_46, path_1, path_37, path_36, path_35),
    (path_104, path_97, path_96, path_95, path_94, path_87, path_86, path_85, path_84, path_83, path_76, path_75, path_74, path_73, path_72, path_71, path_64, path_63, path_62, path_61, path_60, path_59, path_58, path_0, path_50, path_49, path_48, path_47, path_46, path_38, path_37, path_36),
    (path_108, path_98, path_99, path_100, path_101, path_88, path_89, path_90, path_91, path_92, path_83, path_77, path_78, path_79, path_80, path_81, path_82, path_71, path_64, path_65, path_66, path_67, path_68, path_69, path_0, path_52, path_53, path_54, path_55, path_40, path_41, path_42),
    (path_107, path_102, path_98, path_99, path_100, path_93, path_88, path_89, path_90, path_91, path_84, path_83, path_77, path_78, path_79, path_80, path_81, path_72, path_71, path_64, path_65, path_66, path_67, path_68, path_58, path_0, path_52, path_53, path_54, path_1, path_40, path_41),
    (path_106, path_103, path_102, path_98, path_99, path_94, path_93, path_88, path_89, path_90, path_85, path_84, path_83, path_77, path_78, path_79, path_80, path_73, path_72, path_71, path_64, path_65, path_66, path_67, path_59, path_58, path_0, path_52, path_53, path_46, path_1, path_40),
    (path_109, path_104, path_103, path_102, path_98, path_95, path_94, path_93, path_88, path_89, path_86, path_85, path_84, path_83, path_77, path_78, path_79, path_74, path_73, path_72, path_71, path_64, path_65, path_66, path_60, path_59, path_58, path_0, path_52, path_47, path_46, path_1),
    (path_110, path_105, path_104, path_103, path_102, path_96, path_95, path_94, path_93, path_88, path_87, path_86, path_85, path_84, path_83, path_77, path_78, path_75, path_74, path_73, path_72, path_71, path_64, path_65, path_61, path_60, path_59, path_58, path_0, path_48, path_47, path_46),
    (path_113, path_109, path_106, path_107, path_108, path_102, path_98, path_99, path_100, path_101, path_94, path_93, path_88, path_89, path_90, path_91, path_92, path_84, path_83, path_77, path_78, path_79, path_80, path_81, path_71, path_64, path_65, path_66, path_67, path_0, path_52, path_53),
    (path_112, path_110, path_109, path_106, path_107, path_103, path_102, path_98, path_99, path_100, path_95, path_94, path_93, path_88, path_89, path_90, path_91, path_85, path_84, path_83, path_77, path_78, path_79, path_80, path_72, path_71, path_64, path_65, path_66, path_58, path_0, path_52),
    (path_114, path_111, path_110, path_109, path_106, path_104, path_103, path_102, path_98, path_99, path_96, path_95, path_94, path_93, path_88, path_89, path_90, path_86, path_85, path_84, path_83, path_77, path_78, path_79, path_73, path_72, path_71, path_64, path_65, path_59, path_58, path_0),
)
WARM_NEAR = (
    (3, 2, 4, 7, 1, 6, 8, 13, 5, 9, 12, 14, 20, 11, 15, 19, 21, 26, 18, 22, 25, 27, 17, 23, 24, 28, 29, 31),
    (1, 2, 5, 3, 6, 11, 4, 7, 12, 18, 8, 13, 17, 19, 24, 9, 14, 20, 25, 15, 21, 26, 29, 22, 27, 23, 28, 31),
    (2, 1, 3, 6, 4, 5, 7, 12, 8, 11, 13, 19, 9, 14, 18, 20, 25, 15, 17, 21, 24, 26, 29, 22, 27, 23, 28, 31),
    (3, 2, 4, 7, 1, 6, 8, 13, 5, 9, 12, 14, 20, 11, 15, 19, 21, 26, 18, 22, 25, 27, 17, 23, 24, 28, 29, 31),
    (4, 3, 8, 2, 7, 9, 14, 1, 6, 13, 15, 21, 5, 12, 20, 22, 27, 11, 19, 23, 26, 28, 31, 18, 25, 17, 24, 29),
    (5, 1, 6, 11, 2, 7, 12, 18, 3, 8, 13, 17, 19, 24, 4, 9, 14, 20, 25, 15, 21, 26, 29, 22, 27, 23, 28, 31),
    (6, 2, 5, 7, 12, 1, 3, 8, 11, 13, 19, 4, 9, 14, 18, 20, 25, 15, 17, 21, 24, 26, 29, 22, 27, 23, 28, 31),
    (7, 3, 6, 8, 13, 2, 4, 5, 9, 12, 14, 20, 1, 11, 15, 19, 21, 26, 18, 22, 25, 27, 17, 23, 24, 28, 29, 31),
    (8, 4, 7, 9, 14, 3, 6, 13, 15, 21, 2, 5, 12, 20, 22, 27, 1, 11, 19, 23, 26, 28, 31, 18, 25, 17, 24, 29),
    (9, 8, 15, 4, 7, 14, 22, 3, 6, 13, 21, 23, 28, 2, 5, 12, 20, 27, 1, 11, 19, 26, 31, 18, 25, 17, 24, 29),
    (11, 17, 5, 12, 18, 1, 6, 13, 19, 24, 2, 7, 14, 20, 25, 3, 8, 15, 21, 26, 29, 4, 9, 22, 27, 23, 28, 31),
    (11, 5, 12, 18, 1, 6, 13, 17, 19, 24, 2, 7, 14, 20, 25, 3, 8, 15, 21, 26, 29, 4, 9, 22, 27, 23, 28, 31),
    (12, 6, 11, 13, 19, 2, 5, 7, 14, 18, 20, 25, 1, 3, 8, 15, 17, 21, 24, 26, 29, 4, 9, 22, 27, 23, 28, 31),
    (13, 7, 12, 14, 20, 3, 6, 8, 11, 15, 19, 21, 26, 2, 4, 5, 9, 18, 22, 25, 27, 1, 17, 23, 24, 28, 29, 31),
    (14, 8, 13, 15, 21, 4, 7, 9, 12, 20, 22, 27, 3, 6, 11, 19, 23, 26, 28, 31, 2, 5, 18, 25, 1, 17, 24, 29),
    (15, 9, 14, 22, 8, 13, 21, 23, 28, 4, 7, 12, 20, 27, 3, 6, 11, 19, 26, 31, 2, 5, 18, 25, 1, 17, 24, 29),
    (15, 23, 9, 14, 22, 8, 13, 21, 28, 4, 7, 12, 20, 27, 3, 6, 11, 19, 26, 31, 2, 5, 18, 25, 1, 17, 24, 29),
    (17, 18, 11, 19, 24, 5, 12, 20, 25, 1, 6, 13, 21, 26, 29, 2, 7, 14, 22, 27, 3, 8, 15, 23, 28, 31, 4, 9),
    (18, 11, 17, 19, 24, 5, 12, 20, 25, 1, 6, 13, 21, 26, 29, 2, 7, 14, 22, 27, 3, 8, 15, 23, 28, 31, 4, 9),
    (19, 12, 18, 20, 25, 6, 11, 13, 17, 21, 24, 26, 29, 2, 5, 7, 14, 22, 27, 1, 3, 8, 15, 23, 28, 31, 4, 9),
    (20, 13, 19, 21, 26, 7, 12, 14, 18, 22, 25, 27, 3, 6, 8, 11, 15, 17, 23, 24, 28, 29, 31, 2, 4, 5, 9, 1),
    (21, 14, 20, 22, 27, 8, 13, 15, 19, 23, 26, 28, 31, 4, 7, 9, 12, 18, 25, 3, 6, 11, 17, 24, 29, 2, 5, 1),
    (22, 15, 21, 23, 28, 9, 14, 20, 27, 8, 13, 19, 26, 31, 4, 7, 12, 18, 25, 3, 6, 11, 17, 24, 29, 2, 5, 1),
    (23, 22, 15, 21, 28, 9, 14, 20, 27, 8, 13, 19, 26, 31, 4, 7, 12, 18, 25, 3, 6, 11, 17, 24, 29, 2, 5, 1),
    (24, 18, 25, 11, 17, 19, 26, 29, 5, 12, 20, 27, 1, 6, 13, 21, 28, 31, 2, 7, 14, 22, 3, 8, 15, 23, 4, 9),
    (25, 19, 24, 26, 29, 12, 18, 20, 27, 6, 11, 13, 17, 21, 28, 31, 2, 5, 7, 14, 22, 1, 3, 8, 15, 23, 4, 9),
    (26, 20, 25, 27, 13, 19, 21, 24, 28, 29, 31, 7, 12, 14, 18, 22, 3, 6, 8, 11, 15, 17, 23, 2, 4, 5, 9, 1),
    (27, 21, 26, 28, 31, 14, 20, 22, 25, 8, 13, 15, 19, 23, 24, 29, 4, 7, 9, 12, 18, 3, 6, 11, 17, 2, 5, 1),
    (28, 22, 27, 15, 21, 23, 26, 31, 9, 14, 20, 25, 8, 13, 19, 24, 29, 4, 7, 12, 18, 3, 6, 11, 17, 2, 5, 1),
    (29, 25, 19, 24, 26, 31, 12, 18, 20, 27, 6, 11, 13, 17, 21, 28, 2, 5, 7, 14, 22, 1, 3, 8, 15, 23, 4, 9),
    (26, 29, 31, 20, 25, 27, 13, 19, 21, 24, 28, 7, 12, 14, 18, 22, 3, 6, 8, 11, 15, 17, 23, 2, 4, 5, 9, 1),
    (31, 27, 21, 26, 28, 29, 14, 20, 22, 25, 8, 13, 15, 19, 23, 24, 4, 7, 9, 12, 18, 3, 6, 11, 17, 2, 5, 1),
)
WARM_NEAR_CORE = (
    (3, 6, 8, 13, 11, 15, 19, 21, 26, 24, 28),
    (3, 6, 11, 8, 13, 19, 24, 15, 21, 26, 28),
    (3, 6, 8, 11, 13, 19, 15, 21, 24, 26, 28),
    (3, 6, 8, 13, 11, 15, 19, 21, 26, 24, 28),
    (3, 8, 6, 13, 15, 21, 11, 19, 26, 28, 24),
    (6, 11, 3, 8, 13, 19, 24, 15, 21, 26, 28),
    (6, 3, 8, 11, 13, 19, 15, 21, 24, 26, 28),
    (3, 6, 8, 13, 11, 15, 19, 21, 26, 24, 28),
    (8, 3, 6, 13, 15, 21, 11, 19, 26, 28, 24),
    (8, 15, 3, 6, 13, 21, 28, 11, 19, 26, 24),
    (11, 6, 13, 19, 24, 3, 8, 15, 21, 26, 28),
    (11, 6, 13, 19, 24, 3, 8, 15, 21, 26, 28),
    (6, 11, 13, 19, 3, 8, 15, 21, 24, 26, 28),
    (13, 3, 6, 8, 11, 15, 19, 21, 26, 24, 28),
    (8, 13, 15, 21, 3, 6, 11, 19, 26, 28, 24),
    (15, 8, 13, 21, 28, 3, 6, 11, 19, 26, 24),
    (15, 8, 13, 21, 28, 3, 6, 11, 19, 26, 24),
    (11, 19, 24, 6, 13, 21, 26, 3, 8, 15, 28),
    (11, 19, 24, 6, 13, 21, 26, 3, 8, 15, 28),
    (19, 6, 11, 13, 21, 24, 26, 3, 8, 15, 28),
    (13, 19, 21, 26, 3, 6, 8, 11, 15, 24, 28),
    (21, 8, 13, 15, 19, 26, 28, 3, 6, 11, 24),
    (15, 21, 28, 8, 13, 19, 26, 3, 6, 11, 24),
    (15, 21, 28, 8, 13, 19, 26, 3, 6, 11, 24),
    (24, 11, 19, 26, 6, 13, 21, 28, 3, 8, 15),
    (19, 24, 26, 6, 11, 13, 21, 28, 3, 8, 15),
    (26, 13, 19, 21, 24, 28, 3, 6, 8, 11, 15),
    (21, 26, 28, 8, 13, 15, 19, 24, 3, 6, 11),
    (28, 15, 21, 26, 8, 13, 19, 24, 3, 6, 11),
    (19, 24, 26, 6, 11, 13, 21, 28, 3, 8, 15),
    (26, 13, 19, 21, 24, 28, 3, 6, 8, 11, 15),
    (21, 26, 28, 8, 13, 15, 19, 24, 3, 6, 11),
)
WARM_CORE = (False, False, False, True, False, False, True, False, True, False, False, True, False, True, False, True, False, False, False, True, False, True, False, False, True, False, True, False, True, False, False, False)
WARM_TREE = (False, True, False, True, False, False, True, False, True, False, False, True, False, True, False, True, False, True, False, True, False, True, False, True, True, False, True, False, True, True, False, True)
CORE_LIST = (13, 21, 26, 28, 15, 8, 3, 6, 11, 24, 19)
OUTER_TREE_LIST = (1, 17, 23, 29, 31)
OUTER_SUPP_LIST = (1, 2, 4, 5, 7, 9, 12, 14, 17, 18, 20, 22, 23, 25, 27, 29, 31)
CORE_POS = (-1, -1, -1, 6, -1, -1, 7, -1, 5, -1, -1, 8, -1, 0, -1, 4, -1, -1, -1, 10, -1, 1, -1, -1, 9, -1, 2, -1, 3, -1, -1, -1)
SUPP_SLOTS_OF = ((), ((0, 6),), ((1, 6),), (), ((2, 5),), ((3, 7),), (), ((4, 5), (5, 6)), (), ((6, 4),), (), (), ((7, 7), (8, 10)), (), ((9, 0), (10, 4)), (), (), ((11, 8),), ((12, 8), (13, 9)), (), ((14, 0), (15, 1), (16, 10)), (), ((17, 3),), ((18, 3),), (), ((19, 9),), (), ((20, 1), (21, 2)), (), ((22, 9),), (), ((23, 2),))
START_APPROACH = ()
WAVE0_ORDER = (13, 21, 26, 28, 15, 8, 3, 6, 11, 24, 19, 17, 1, 29, 31, 23)


ORIGINS = ((0, 0), (2, 6), (4, 28), (6, 2), (26, 30), (28, 4), (30, 26), (2, 22), (10, 30), (22, 2), (30, 10), (0, 16), (4, 12), (8, 8), (8, 24), (12, 4), (16, 0), (20, 28), (24, 8), (24, 24), (28, 20), (6, 18), (14, 26), (18, 6), (26, 14), (10, 14), (12, 20), (14, 10), (18, 22), (20, 12), (22, 18), (16, 16))
APPROACH = (
    (),
    (East, East, North, North, North, North, North, North, ),
    (East, East, East, East, South, South, South, South, ),
    (East, East, East, East, East, East, North, North, ),
    (West, West, West, West, West, West, South, South, ),
    (West, West, West, West, North, North, North, North, ),
    (West, West, South, South, South, South, South, South, ),
    (East, East, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, East, East, East, South, South, ),
    (West, West, West, West, West, West, West, West, West, West, North, North, ),
    (West, West, North, North, North, North, North, North, North, North, North, North, ),
    (South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, North, North, North, North, North, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, East, East, North, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, East, East, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, East, East, East, East, East, North, North, North, North, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, South, South, South, South, ),
    (West, West, West, West, West, West, West, West, North, North, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, West, West, South, South, South, South, South, South, South, South, ),
    (West, West, West, West, South, South, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, South, South, South, South, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, East, East, East, East, East, East, East, South, South, South, South, South, South, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, West, West, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, North, North, North, North, North, North, North, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, East, East, East, East, North, North, North, North, North, North, North, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, East, East, East, East, East, East, South, South, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, East, East, East, East, East, East, East, North, North, North, North, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, West, West, South, South, South, South, South, South, South, South, South, South, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, North, North, North, North, North, North, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, West, West, West, West, South, South, South, South, South, South, South, South, South, South, South, South, South, South, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, ),
)


decode_0 = None
decode_1 = None
decode_2 = None
decode_3 = None
decode_4 = None
decode_5 = None
decode_6 = None
decode_7 = None
carrot_hay_reserve = 0
carrot_wood_reserve = 0
hay_low = True
entity_13 = 1
wish_13 = 0
blocked_13_1 = False
blocked_13_2 = False
growing_13 = 0
entity_21 = 1
wish_21 = 0
blocked_21_1 = False
blocked_21_2 = False
growing_21 = 0
entity_26 = 1
wish_26 = 0
blocked_26_1 = False
blocked_26_2 = False
growing_26 = 0
entity_28 = 1
wish_28 = 0
blocked_28_1 = False
blocked_28_2 = False
growing_28 = 0
entity_15 = 1
wish_15 = 0
blocked_15_1 = False
blocked_15_2 = False
growing_15 = 0
entity_8 = 1
wish_8 = 0
blocked_8_1 = False
blocked_8_2 = False
growing_8 = 0
entity_3 = 1
wish_3 = 0
blocked_3_1 = False
blocked_3_2 = False
growing_3 = 0
entity_6 = 1
wish_6 = 0
blocked_6_1 = False
blocked_6_2 = False
growing_6 = 0
entity_11 = 1
wish_11 = 0
blocked_11_1 = False
blocked_11_2 = False
growing_11 = 0
entity_24 = 1
wish_24 = 0
blocked_24_1 = False
blocked_24_2 = False
growing_24 = 0
entity_19 = 1
wish_19 = 0
blocked_19_1 = False
blocked_19_2 = False
growing_19 = 0
entity_1 = 1
soil_1 = False
entity_2 = 1
soil_2 = False
entity_4 = 1
soil_4 = False
entity_5 = 1
soil_5 = False
entity_7 = 1
soil_7 = False
entity_9 = 1
soil_9 = False
entity_12 = 1
soil_12 = False
entity_14 = 1
soil_14 = False
entity_17 = 1
soil_17 = False
entity_18 = 1
soil_18 = False
entity_20 = 1
soil_20 = False
entity_22 = 1
soil_22 = False
entity_23 = 1
soil_23 = False
entity_25 = 1
soil_25 = False
entity_27 = 1
soil_27 = False
entity_29 = 1
soil_29 = False
entity_31 = 1
soil_31 = False
swish_0 = 0
sblk_0_1 = False
sblk_0_2 = False
sblk_0_3 = False
sdir_0 = False
swish_1 = 0
sblk_1_1 = False
sblk_1_2 = False
sblk_1_3 = False
sdir_1 = False
swish_2 = 0
sblk_2_1 = False
sblk_2_2 = False
sblk_2_3 = False
sdir_2 = False
swish_3 = 0
sblk_3_1 = False
sblk_3_2 = False
sblk_3_3 = False
sdir_3 = False
swish_4 = 0
sblk_4_1 = False
sblk_4_2 = False
sblk_4_3 = False
swish_5 = 0
sblk_5_1 = False
sblk_5_2 = False
sblk_5_3 = False
swish_6 = 0
sblk_6_1 = False
sblk_6_2 = False
sblk_6_3 = False
sdir_6 = False
swish_7 = 0
sblk_7_1 = False
sblk_7_2 = False
sblk_7_3 = False
swish_8 = 0
sblk_8_1 = False
sblk_8_2 = False
sblk_8_3 = False
swish_9 = 0
sblk_9_1 = False
sblk_9_2 = False
sblk_9_3 = False
swish_10 = 0
sblk_10_1 = False
sblk_10_2 = False
sblk_10_3 = False
swish_11 = 0
sblk_11_1 = False
sblk_11_2 = False
sblk_11_3 = False
sdir_11 = False
swish_12 = 0
sblk_12_1 = False
sblk_12_2 = False
sblk_12_3 = False
swish_13 = 0
sblk_13_1 = False
sblk_13_2 = False
sblk_13_3 = False
swish_14 = 0
sblk_14_1 = False
sblk_14_2 = False
sblk_14_3 = False
swish_15 = 0
sblk_15_1 = False
sblk_15_2 = False
sblk_15_3 = False
swish_16 = 0
sblk_16_1 = False
sblk_16_2 = False
sblk_16_3 = False
swish_17 = 0
sblk_17_1 = False
sblk_17_2 = False
sblk_17_3 = False
sdir_17 = False
swish_18 = 0
sblk_18_1 = False
sblk_18_2 = False
sblk_18_3 = False
sdir_18 = False
swish_19 = 0
sblk_19_1 = False
sblk_19_2 = False
sblk_19_3 = False
sdir_19 = False
swish_20 = 0
sblk_20_1 = False
sblk_20_2 = False
sblk_20_3 = False
swish_21 = 0
sblk_21_1 = False
sblk_21_2 = False
sblk_21_3 = False
swish_22 = 0
sblk_22_1 = False
sblk_22_2 = False
sblk_22_3 = False
sdir_22 = False
swish_23 = 0
sblk_23_1 = False
sblk_23_2 = False
sblk_23_3 = False
sdir_23 = False


if __name__ == "__main__":
    lb_wood()
