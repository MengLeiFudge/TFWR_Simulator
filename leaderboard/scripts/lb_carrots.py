from __builtins__ import *
# 完整轮时间：3:01.066（2026-12-24 v17 multi_p0_handoff+hol1.5+defer_untill+tiers4_8_14_20+sc72_nwbF+t32_rl9 Rust 无偏随机 40/40 轮均值 181.066s，SD 0.318s，95% CI [180.964, 181.168]s，0 警告 0 掉倍；Rust 40 种子配对均省 -0.410s，32/40 胜；C# 4 种子 181.323s，-0.455s，4/4 胜；Python AST 35,215 / 原生 AST ~26,269）。
# 生成自：leaderboard/research/lb_carrots/carrots_multi_gen.py + leaderboard/research/lb_carrots/lb_carrots.py
# 生成配置：leaderboard/research/lb_carrots/lb_carrots.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


GRASS = Entities.Grass
BUSH = Entities.Bush
TREE = Entities.Tree
CARROT = Entities.Carrot
WATER = Items.Water
FERT = Items.Fertilizer
WEIRD = Items.Weird_Substance
CARROT_ITEM = Items.Carrot


def lb_carrots():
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
    produce(x, y)


def produce(x, y):
    build_decodes(x, y)
    warmup(build_warm_decode(x, y))
    for _ in range(9):
        sweep_ramp()
    sweep_fast(58)
    while not sweep_end():
        continue


def hydrate_ramp(water):
    stock = num_items(WATER)
    if stock < 8:
        if stock >= 4:
            if water < 0.25:
                use_item(WATER, 1)
                return water + 0.25
    elif stock < 14:
        if water < 0.50:
            use_item(WATER, 1)
            return water + 0.25
    elif stock < 20:
        if water < 0.75:
            use_item(WATER, 1)
            return water + 0.25
    else:
        if water < 0.25:
            use_item(WATER, 4)
            return 1.0
        elif water < 0.5:
            use_item(WATER, 3)
            return 1.0
        elif water < 0.75:
            use_item(WATER, 2)
            return 1.0
        else:
            use_item(WATER, 1)
            return 1.0
    return water


def hydrate_steady(water):
    stock = num_items(WATER)
    if stock >= 20:
        if water < 0.25:
            use_item(WATER, 4)
        elif water < 0.5:
            use_item(WATER, 3)
        elif water < 0.75:
            use_item(WATER, 2)
        else:
            use_item(WATER, 1)
    elif stock >= 14:
        if water < 0.75:
            use_item(WATER, 1)
    elif stock >= 8:
        if water < 0.50:
            use_item(WATER, 1)
    elif stock >= 4:
        if water < 0.25:
            use_item(WATER, 1)


def reject():
    return 0


def reuse_grass():
    return 1


def sweep_ramp():
    global swish_0
    global sdir_0
    global swish_1
    global sdir_1
    global swish_2
    global sdir_2
    global swish_3
    global sdir_3
    global swish_4
    global sdir_4
    global swish_5
    global sdir_5
    global swish_6
    global sdir_6
    global swish_7
    global sdir_7
    global swish_8
    global sdir_8
    global swish_9
    global sdir_9
    global swish_10
    global sdir_10
    global swish_11
    global sdir_11
    global swish_12
    global sdir_12
    global swish_13
    global sdir_13
    vr_17()
    move(West)
    vr_16()
    move(North)
    vr_10()
    if sdir_10:
        move(North)
        visit_s_26(swish_10)
        swish_10 = None
        sdir_10 = False
        if sdir_9:
            move(West)
            visit_s_25(swish_9)
            swish_9 = None
            sdir_9 = False
            move(South)
        else:
            swish_9 = None
            move(West)
            move(South)
    else:
        swish_10 = None
        if sdir_9:
            move(West)
            move(North)
            visit_s_25(swish_9)
            swish_9 = None
            sdir_9 = False
            move(South)
        else:
            swish_9 = None
            move(West)
    vr_9()
    if sdir_3:
        move(West)
        visit_s_8(swish_3)
        swish_3 = None
        sdir_3 = False
        move(East)
        move(South)
    else:
        swish_3 = None
        move(South)
    vr_31()
    if sdir_13:
        move(West)
        visit_s_30(swish_13)
        swish_13 = None
        sdir_13 = False
        if sdir_5:
            move(South)
            visit_s_14(swish_5)
            swish_5 = None
            sdir_5 = False
            if sdir_7:
                move(East)
                move(South)
                visit_s_21(swish_7)
                swish_7 = None
                sdir_7 = False
                move(North)
            else:
                swish_7 = None
                move(East)
        else:
            swish_5 = None
            if sdir_7:
                move(East)
                move(South)
                move(South)
                visit_s_21(swish_7)
                swish_7 = None
                sdir_7 = False
                move(North)
            else:
                swish_7 = None
                move(East)
                move(South)
    else:
        swish_13 = None
        if sdir_5:
            move(West)
            move(South)
            visit_s_14(swish_5)
            swish_5 = None
            sdir_5 = False
            if sdir_7:
                move(East)
                move(South)
                visit_s_21(swish_7)
                swish_7 = None
                sdir_7 = False
                move(North)
            else:
                swish_7 = None
                move(East)
        else:
            swish_5 = None
            if sdir_7:
                move(South)
                move(South)
                visit_s_21(swish_7)
                swish_7 = None
                sdir_7 = False
                move(North)
            else:
                swish_7 = None
                move(South)
    vr_15()
    move(East)
    vr_0()
    move(South)
    vr_22()
    if sdir_1:
        move(South)
        visit_s_6(swish_1)
        swish_1 = None
        sdir_1 = False
        if sdir_2:
            move(East)
            visit_s_7(swish_2)
            swish_2 = None
            sdir_2 = False
            move(North)
        else:
            swish_2 = None
            move(East)
            move(North)
    else:
        swish_1 = None
        if sdir_2:
            move(East)
            move(South)
            visit_s_7(swish_2)
            swish_2 = None
            sdir_2 = False
            move(North)
        else:
            swish_2 = None
            move(East)
    vr_23()
    move(North)
    vr_1()
    if sdir_8:
        move(East)
        move(South)
        visit_s_24(swish_8)
        swish_8 = None
        sdir_8 = False
        move(North)
    else:
        swish_8 = None
        move(East)
    vr_2()
    if sdir_0:
        move(East)
        visit_s_3(swish_0)
        swish_0 = None
        sdir_0 = False
        if sdir_6:
            move(North)
            visit_s_19(swish_6)
            swish_6 = None
            sdir_6 = False
            move(West)
        else:
            swish_6 = None
            move(West)
            move(North)
    else:
        swish_0 = None
        if sdir_6:
            move(East)
            move(North)
            visit_s_19(swish_6)
            swish_6 = None
            sdir_6 = False
            move(West)
        else:
            swish_6 = None
            move(North)
    vr_18()
    if sdir_4:
        move(East)
        move(North)
        visit_s_13(swish_4)
        swish_4 = None
        sdir_4 = False
        move(West)
    else:
        swish_4 = None
        move(North)
    vr_12()
    if sdir_12:
        move(North)
        visit_s_28(swish_12)
        swish_12 = None
        sdir_12 = False
        if sdir_11:
            move(West)
            visit_s_27(swish_11)
            swish_11 = None
            sdir_11 = False
            move(South)
        else:
            swish_11 = None
            move(West)
            move(South)
    else:
        swish_12 = None
        if sdir_11:
            move(West)
            move(North)
            visit_s_27(swish_11)
            swish_11 = None
            sdir_11 = False
            move(South)
        else:
            swish_11 = None
            move(West)
    vr_11()
    move(South)


def sweep_ramp_tail(p0):
    global swish_0
    global sdir_0
    global swish_1
    global sdir_1
    global swish_2
    global sdir_2
    global swish_3
    global sdir_3
    global swish_4
    global sdir_4
    global swish_5
    global sdir_5
    global swish_6
    global sdir_6
    global swish_7
    global sdir_7
    global swish_8
    global sdir_8
    global swish_9
    global sdir_9
    global swish_10
    global sdir_10
    global swish_11
    global sdir_11
    global swish_12
    global sdir_12
    global swish_13
    global sdir_13
    if p0 <= 0:
        vr_17()
        move(West)
    if p0 <= 1:
        vr_16()
        move(North)
    if p0 <= 2:
        vr_10()
        if sdir_10:
            move(North)
            visit_s_26(swish_10)
            swish_10 = None
            sdir_10 = False
            if sdir_9:
                move(West)
                visit_s_25(swish_9)
                swish_9 = None
                sdir_9 = False
                move(South)
            else:
                swish_9 = None
                move(West)
                move(South)
        else:
            swish_10 = None
            if sdir_9:
                move(West)
                move(North)
                visit_s_25(swish_9)
                swish_9 = None
                sdir_9 = False
                move(South)
            else:
                swish_9 = None
                move(West)
    if p0 <= 3:
        vr_9()
        if sdir_3:
            move(West)
            visit_s_8(swish_3)
            swish_3 = None
            sdir_3 = False
            move(East)
            move(South)
        else:
            swish_3 = None
            move(South)
    if p0 <= 4:
        vr_31()
        if sdir_13:
            move(West)
            visit_s_30(swish_13)
            swish_13 = None
            sdir_13 = False
            if sdir_5:
                move(South)
                visit_s_14(swish_5)
                swish_5 = None
                sdir_5 = False
                if sdir_7:
                    move(East)
                    move(South)
                    visit_s_21(swish_7)
                    swish_7 = None
                    sdir_7 = False
                    move(North)
                else:
                    swish_7 = None
                    move(East)
            else:
                swish_5 = None
                if sdir_7:
                    move(East)
                    move(South)
                    move(South)
                    visit_s_21(swish_7)
                    swish_7 = None
                    sdir_7 = False
                    move(North)
                else:
                    swish_7 = None
                    move(East)
                    move(South)
        else:
            swish_13 = None
            if sdir_5:
                move(West)
                move(South)
                visit_s_14(swish_5)
                swish_5 = None
                sdir_5 = False
                if sdir_7:
                    move(East)
                    move(South)
                    visit_s_21(swish_7)
                    swish_7 = None
                    sdir_7 = False
                    move(North)
                else:
                    swish_7 = None
                    move(East)
            else:
                swish_5 = None
                if sdir_7:
                    move(South)
                    move(South)
                    visit_s_21(swish_7)
                    swish_7 = None
                    sdir_7 = False
                    move(North)
                else:
                    swish_7 = None
                    move(South)
    if p0 <= 5:
        vr_15()
        move(East)
    if p0 <= 6:
        vr_0()
        move(South)
    if p0 <= 7:
        vr_22()
        if sdir_1:
            move(South)
            visit_s_6(swish_1)
            swish_1 = None
            sdir_1 = False
            if sdir_2:
                move(East)
                visit_s_7(swish_2)
                swish_2 = None
                sdir_2 = False
                move(North)
            else:
                swish_2 = None
                move(East)
                move(North)
        else:
            swish_1 = None
            if sdir_2:
                move(East)
                move(South)
                visit_s_7(swish_2)
                swish_2 = None
                sdir_2 = False
                move(North)
            else:
                swish_2 = None
                move(East)
    if p0 <= 8:
        vr_23()
        move(North)
    if p0 <= 9:
        vr_1()
        if sdir_8:
            move(East)
            move(South)
            visit_s_24(swish_8)
            swish_8 = None
            sdir_8 = False
            move(North)
        else:
            swish_8 = None
            move(East)
    if p0 <= 10:
        vr_2()
        if sdir_0:
            move(East)
            visit_s_3(swish_0)
            swish_0 = None
            sdir_0 = False
            if sdir_6:
                move(North)
                visit_s_19(swish_6)
                swish_6 = None
                sdir_6 = False
                move(West)
            else:
                swish_6 = None
                move(West)
                move(North)
        else:
            swish_0 = None
            if sdir_6:
                move(East)
                move(North)
                visit_s_19(swish_6)
                swish_6 = None
                sdir_6 = False
                move(West)
            else:
                swish_6 = None
                move(North)
    if p0 <= 11:
        vr_18()
        if sdir_4:
            move(East)
            move(North)
            visit_s_13(swish_4)
            swish_4 = None
            sdir_4 = False
            move(West)
        else:
            swish_4 = None
            move(North)
    if p0 <= 12:
        vr_12()
        if sdir_12:
            move(North)
            visit_s_28(swish_12)
            swish_12 = None
            sdir_12 = False
            if sdir_11:
                move(West)
                visit_s_27(swish_11)
                swish_11 = None
                sdir_11 = False
                move(South)
            else:
                swish_11 = None
                move(West)
                move(South)
        else:
            swish_12 = None
            if sdir_11:
                move(West)
                move(North)
                visit_s_27(swish_11)
                swish_11 = None
                sdir_11 = False
                move(South)
            else:
                swish_11 = None
                move(West)
    if p0 <= 13:
        vr_11()
        move(South)


def sweep_fast(laps):
    global wish_17
    global entity_17
    global growing_17
    global wish_16
    global entity_16
    global growing_16
    global wish_10
    global entity_10
    global growing_10
    global wish_9
    global entity_9
    global growing_9
    global wish_31
    global entity_31
    global growing_31
    global wish_15
    global entity_15
    global growing_15
    global wish_0
    global entity_0
    global growing_0
    global wish_22
    global entity_22
    global growing_22
    global wish_23
    global entity_23
    global growing_23
    global wish_1
    global entity_1
    global growing_1
    global wish_2
    global entity_2
    global growing_2
    global wish_18
    global entity_18
    global growing_18
    global wish_12
    global entity_12
    global growing_12
    global wish_11
    global entity_11
    global growing_11
    global swish_0
    global sdir_0
    global swish_1
    global sdir_1
    global swish_2
    global sdir_2
    global swish_3
    global sdir_3
    global swish_4
    global sdir_4
    global swish_5
    global sdir_5
    global swish_6
    global sdir_6
    global swish_7
    global sdir_7
    global swish_8
    global sdir_8
    global swish_9
    global sdir_9
    global swish_10
    global sdir_10
    global swish_11
    global sdir_11
    global swish_12
    global sdir_12
    global swish_13
    global sdir_13
    for _ in range(laps):
        if growing_17:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_17
            if c:
                wish_17 = None
                plant(c)
                entity_17 = c
                growing_17 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_17
            e = entity_17
            if c:
                wish_17 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_17 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_17 = 1
                entity_17 = None
        move(West)
        if growing_16:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_16
            if c:
                wish_16 = None
                plant(c)
                entity_16 = c
                growing_16 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_16
            e = entity_16
            if c:
                wish_16 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_16 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_16 = 1
                entity_16 = None
        move(North)
        if growing_10:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_10
            if c:
                wish_10 = None
                plant(c)
                entity_10 = c
                growing_10 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_10
            e = entity_10
            if c:
                wish_10 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_10 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_10 = 1
                entity_10 = None
        if sdir_10:
            move(North)
            visit_s_26(swish_10)
            swish_10 = None
            sdir_10 = False
            if sdir_9:
                move(West)
                visit_s_25(swish_9)
                swish_9 = None
                sdir_9 = False
                move(South)
            else:
                swish_9 = None
                move(West)
                move(South)
        else:
            swish_10 = None
            if sdir_9:
                move(West)
                move(North)
                visit_s_25(swish_9)
                swish_9 = None
                sdir_9 = False
                move(South)
            else:
                swish_9 = None
                move(West)
        if growing_9:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_9
            if c:
                wish_9 = None
                plant(c)
                entity_9 = c
                growing_9 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_9
            e = entity_9
            if c:
                wish_9 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_9 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_9 = 1
                entity_9 = None
        if sdir_3:
            move(West)
            visit_s_8(swish_3)
            swish_3 = None
            sdir_3 = False
            move(East)
            move(South)
        else:
            swish_3 = None
            move(South)
        if growing_31:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_31
            if c:
                wish_31 = None
                plant(c)
                entity_31 = c
                growing_31 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_31
            e = entity_31
            if c:
                wish_31 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_31 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_31 = 1
                entity_31 = None
        if sdir_13:
            move(West)
            visit_s_30(swish_13)
            swish_13 = None
            sdir_13 = False
            if sdir_5:
                move(South)
                visit_s_14(swish_5)
                swish_5 = None
                sdir_5 = False
                if sdir_7:
                    move(East)
                    move(South)
                    visit_s_21(swish_7)
                    swish_7 = None
                    sdir_7 = False
                    move(North)
                else:
                    swish_7 = None
                    move(East)
            else:
                swish_5 = None
                if sdir_7:
                    move(East)
                    move(South)
                    move(South)
                    visit_s_21(swish_7)
                    swish_7 = None
                    sdir_7 = False
                    move(North)
                else:
                    swish_7 = None
                    move(East)
                    move(South)
        else:
            swish_13 = None
            if sdir_5:
                move(West)
                move(South)
                visit_s_14(swish_5)
                swish_5 = None
                sdir_5 = False
                if sdir_7:
                    move(East)
                    move(South)
                    visit_s_21(swish_7)
                    swish_7 = None
                    sdir_7 = False
                    move(North)
                else:
                    swish_7 = None
                    move(East)
            else:
                swish_5 = None
                if sdir_7:
                    move(South)
                    move(South)
                    visit_s_21(swish_7)
                    swish_7 = None
                    sdir_7 = False
                    move(North)
                else:
                    swish_7 = None
                    move(South)
        if growing_15:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_15
            if c:
                wish_15 = None
                plant(c)
                entity_15 = c
                growing_15 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_15
            e = entity_15
            if c:
                wish_15 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_15 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_15 = 1
                entity_15 = None
        move(East)
        if growing_0:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_0
            if c:
                wish_0 = None
                plant(c)
                entity_0 = c
                growing_0 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_0
            e = entity_0
            if c:
                wish_0 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_0 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_0 = 1
                entity_0 = None
        move(South)
        if growing_22:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_22
            if c:
                wish_22 = None
                plant(c)
                entity_22 = c
                growing_22 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_22
            e = entity_22
            if c:
                wish_22 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_22 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_22 = 1
                entity_22 = None
        if sdir_1:
            move(South)
            visit_s_6(swish_1)
            swish_1 = None
            sdir_1 = False
            if sdir_2:
                move(East)
                visit_s_7(swish_2)
                swish_2 = None
                sdir_2 = False
                move(North)
            else:
                swish_2 = None
                move(East)
                move(North)
        else:
            swish_1 = None
            if sdir_2:
                move(East)
                move(South)
                visit_s_7(swish_2)
                swish_2 = None
                sdir_2 = False
                move(North)
            else:
                swish_2 = None
                move(East)
        if growing_23:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_23
            if c:
                wish_23 = None
                plant(c)
                entity_23 = c
                growing_23 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_23
            e = entity_23
            if c:
                wish_23 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_23 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_23 = 1
                entity_23 = None
        move(North)
        if growing_1:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_1
            if c:
                wish_1 = None
                plant(c)
                entity_1 = c
                growing_1 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_1
            e = entity_1
            if c:
                wish_1 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_1 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_1 = 1
                entity_1 = None
        if sdir_8:
            move(East)
            move(South)
            visit_s_24(swish_8)
            swish_8 = None
            sdir_8 = False
            move(North)
        else:
            swish_8 = None
            move(East)
        if growing_2:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_2
            if c:
                wish_2 = None
                plant(c)
                entity_2 = c
                growing_2 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_2
            e = entity_2
            if c:
                wish_2 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_2 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_2 = 1
                entity_2 = None
        if sdir_0:
            move(East)
            visit_s_3(swish_0)
            swish_0 = None
            sdir_0 = False
            if sdir_6:
                move(North)
                visit_s_19(swish_6)
                swish_6 = None
                sdir_6 = False
                move(West)
            else:
                swish_6 = None
                move(West)
                move(North)
        else:
            swish_0 = None
            if sdir_6:
                move(East)
                move(North)
                visit_s_19(swish_6)
                swish_6 = None
                sdir_6 = False
                move(West)
            else:
                swish_6 = None
                move(North)
        if growing_18:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_18
            if c:
                wish_18 = None
                plant(c)
                entity_18 = c
                growing_18 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_18
            e = entity_18
            if c:
                wish_18 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_18 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_18 = 1
                entity_18 = None
        if sdir_4:
            move(East)
            move(North)
            visit_s_13(swish_4)
            swish_4 = None
            sdir_4 = False
            move(West)
        else:
            swish_4 = None
            move(North)
        if growing_12:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_12
            if c:
                wish_12 = None
                plant(c)
                entity_12 = c
                growing_12 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_12
            e = entity_12
            if c:
                wish_12 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_12 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_12 = 1
                entity_12 = None
        if sdir_12:
            move(North)
            visit_s_28(swish_12)
            swish_12 = None
            sdir_12 = False
            if sdir_11:
                move(West)
                visit_s_27(swish_11)
                swish_11 = None
                sdir_11 = False
                move(South)
            else:
                swish_11 = None
                move(West)
                move(South)
        else:
            swish_12 = None
            if sdir_11:
                move(West)
                move(North)
                visit_s_27(swish_11)
                swish_11 = None
                sdir_11 = False
                move(South)
            else:
                swish_11 = None
                move(West)
        if growing_11:
            if not can_harvest():
                w = get_water()
                if w < 0.9:
                    hydrate_steady(w)
                while not can_harvest():
                    continue
            harvest()
            c = wish_11
            if c:
                wish_11 = None
                plant(c)
                entity_11 = c
                growing_11 = 0
            else:
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
        else:
            c = wish_11
            e = entity_11
            if c:
                wish_11 = None
                if e != c:
                    if e != GRASS:
                        harvest()
                    plant(c)
                    entity_11 = c
            else:
                if e != GRASS:
                    harvest()
                w = get_water()
                if w < 0.72:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode_0[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_11 = 1
                entity_11 = None
        move(South)


def sweep_end():
    global swish_0
    global sdir_0
    global swish_1
    global sdir_1
    global swish_2
    global sdir_2
    global swish_3
    global sdir_3
    global swish_4
    global sdir_4
    global swish_5
    global sdir_5
    global swish_6
    global sdir_6
    global swish_7
    global sdir_7
    global swish_8
    global sdir_8
    global swish_9
    global sdir_9
    global swish_10
    global sdir_10
    global swish_11
    global sdir_11
    global swish_12
    global sdir_12
    global swish_13
    global sdir_13
    if ve_17():
        return True
    move(West)
    if ve_16():
        return True
    move(North)
    if ve_10():
        return True
    if sdir_10:
        move(North)
        visit_s_26(swish_10)
        swish_10 = None
        sdir_10 = False
        if sdir_9:
            move(West)
            visit_s_25(swish_9)
            swish_9 = None
            sdir_9 = False
            move(South)
        else:
            swish_9 = None
            move(West)
            move(South)
    else:
        swish_10 = None
        if sdir_9:
            move(West)
            move(North)
            visit_s_25(swish_9)
            swish_9 = None
            sdir_9 = False
            move(South)
        else:
            swish_9 = None
            move(West)
    if ve_9():
        return True
    if sdir_3:
        move(West)
        visit_s_8(swish_3)
        swish_3 = None
        sdir_3 = False
        move(East)
        move(South)
    else:
        swish_3 = None
        move(South)
    if ve_31():
        return True
    if sdir_13:
        move(West)
        visit_s_30(swish_13)
        swish_13 = None
        sdir_13 = False
        if sdir_5:
            move(South)
            visit_s_14(swish_5)
            swish_5 = None
            sdir_5 = False
            if sdir_7:
                move(East)
                move(South)
                visit_s_21(swish_7)
                swish_7 = None
                sdir_7 = False
                move(North)
            else:
                swish_7 = None
                move(East)
        else:
            swish_5 = None
            if sdir_7:
                move(East)
                move(South)
                move(South)
                visit_s_21(swish_7)
                swish_7 = None
                sdir_7 = False
                move(North)
            else:
                swish_7 = None
                move(East)
                move(South)
    else:
        swish_13 = None
        if sdir_5:
            move(West)
            move(South)
            visit_s_14(swish_5)
            swish_5 = None
            sdir_5 = False
            if sdir_7:
                move(East)
                move(South)
                visit_s_21(swish_7)
                swish_7 = None
                sdir_7 = False
                move(North)
            else:
                swish_7 = None
                move(East)
        else:
            swish_5 = None
            if sdir_7:
                move(South)
                move(South)
                visit_s_21(swish_7)
                swish_7 = None
                sdir_7 = False
                move(North)
            else:
                swish_7 = None
                move(South)
    if ve_15():
        return True
    move(East)
    if ve_0():
        return True
    move(South)
    if ve_22():
        return True
    if sdir_1:
        move(South)
        visit_s_6(swish_1)
        swish_1 = None
        sdir_1 = False
        if sdir_2:
            move(East)
            visit_s_7(swish_2)
            swish_2 = None
            sdir_2 = False
            move(North)
        else:
            swish_2 = None
            move(East)
            move(North)
    else:
        swish_1 = None
        if sdir_2:
            move(East)
            move(South)
            visit_s_7(swish_2)
            swish_2 = None
            sdir_2 = False
            move(North)
        else:
            swish_2 = None
            move(East)
    if ve_23():
        return True
    move(North)
    if ve_1():
        return True
    if sdir_8:
        move(East)
        move(South)
        visit_s_24(swish_8)
        swish_8 = None
        sdir_8 = False
        move(North)
    else:
        swish_8 = None
        move(East)
    if ve_2():
        return True
    if sdir_0:
        move(East)
        visit_s_3(swish_0)
        swish_0 = None
        sdir_0 = False
        if sdir_6:
            move(North)
            visit_s_19(swish_6)
            swish_6 = None
            sdir_6 = False
            move(West)
        else:
            swish_6 = None
            move(West)
            move(North)
    else:
        swish_0 = None
        if sdir_6:
            move(East)
            move(North)
            visit_s_19(swish_6)
            swish_6 = None
            sdir_6 = False
            move(West)
        else:
            swish_6 = None
            move(North)
    if ve_18():
        return True
    if sdir_4:
        move(East)
        move(North)
        visit_s_13(swish_4)
        swish_4 = None
        sdir_4 = False
        move(West)
    else:
        swish_4 = None
        move(North)
    if ve_12():
        return True
    if sdir_12:
        move(North)
        visit_s_28(swish_12)
        swish_12 = None
        sdir_12 = False
        if sdir_11:
            move(West)
            visit_s_27(swish_11)
            swish_11 = None
            sdir_11 = False
            move(South)
        else:
            swish_11 = None
            move(West)
            move(South)
    else:
        swish_12 = None
        if sdir_11:
            move(West)
            move(North)
            visit_s_27(swish_11)
            swish_11 = None
            sdir_11 = False
            move(South)
        else:
            swish_11 = None
            move(West)
    if ve_11():
        return True
    move(South)
    return False


def build_decodes(x, y):
    global decode_0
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
    p_0 = (x_6, y_10)
    p_1 = (x_6, y_11)
    p_2 = (x_6, y_12)
    p_3 = (x_7, y_9)
    p_4 = (x_7, y_10)
    p_5 = (x_7, y_11)
    p_6 = (x_7, y_12)
    p_7 = (x_7, y_13)
    p_8 = (x_8, y_8)
    p_9 = (x_8, y_9)
    p_10 = (x_8, y_10)
    p_11 = (x_8, y_11)
    p_12 = (x_8, y_12)
    p_13 = (x_8, y_13)
    p_14 = (x_8, y_14)
    p_15 = (x_9, y_7)
    p_16 = (x_9, y_8)
    p_17 = (x_9, y_9)
    p_18 = (x_9, y_10)
    p_19 = (x_9, y_11)
    p_20 = (x_9, y_12)
    p_21 = (x_9, y_13)
    p_22 = (x_9, y_14)
    p_23 = (x_9, y_15)
    p_24 = (x_10, y_6)
    p_25 = (x_10, y_7)
    p_26 = (x_10, y_8)
    p_27 = (x_10, y_9)
    p_28 = (x_10, y_10)
    p_29 = (x_10, y_11)
    p_30 = (x_10, y_12)
    p_31 = (x_10, y_13)
    p_32 = (x_10, y_14)
    p_33 = (x_10, y_15)
    p_34 = (x_11, y_6)
    p_35 = (x_11, y_7)
    p_36 = (x_11, y_8)
    p_37 = (x_11, y_9)
    p_38 = (x_11, y_10)
    p_39 = (x_11, y_11)
    p_40 = (x_11, y_12)
    p_41 = (x_11, y_13)
    p_42 = (x_11, y_14)
    p_43 = (x_11, y_15)
    p_44 = (x_12, y_7)
    p_45 = (x_12, y_8)
    p_46 = (x_12, y_9)
    p_47 = (x_12, y_10)
    p_48 = (x_12, y_11)
    p_49 = (x_12, y_12)
    p_50 = (x_12, y_13)
    p_51 = (x_12, y_14)
    p_52 = (x_12, y_15)
    p_53 = (x_13, y_8)
    p_54 = (x_13, y_9)
    p_55 = (x_13, y_10)
    p_56 = (x_13, y_11)
    p_57 = (x_13, y_12)
    p_58 = (x_13, y_13)
    p_59 = (x_13, y_14)
    p_60 = (x_14, y_9)
    p_61 = (x_14, y_10)
    p_62 = (x_14, y_11)
    p_63 = (x_14, y_12)
    p_64 = (x_14, y_13)
    p_65 = (x_15, y_10)
    p_66 = (x_15, y_11)
    p_67 = (x_15, y_12)
    decode_0 = {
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
        (Entities.Grass, p_8): reuse_grass,
        (Entities.Bush, p_8): reject,
        (Entities.Tree, p_8): reject,
        (Entities.Grass, p_9): reuse_grass,
        (Entities.Bush, p_9): reject,
        (Entities.Tree, p_9): reject,
        (Entities.Grass, p_10): claim_s_5_grass,
        (Entities.Bush, p_10): claim_s_5_bush,
        (Entities.Tree, p_10): claim_s_5_tree,
        (Entities.Grass, p_11): claim_s_13_grass,
        (Entities.Bush, p_11): claim_s_13_bush,
        (Entities.Tree, p_11): claim_s_13_tree,
        (Entities.Grass, p_12): claim_s_3_grass,
        (Entities.Bush, p_12): claim_s_3_bush,
        (Entities.Tree, p_12): claim_s_3_tree,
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
        (Entities.Grass, p_17): claim_s_7_grass,
        (Entities.Bush, p_17): claim_s_7_bush,
        (Entities.Tree, p_17): claim_s_7_tree,
        (Entities.Grass, p_18): claim_c_15_grass,
        (Entities.Bush, p_18): claim_c_15_bush,
        (Entities.Tree, p_18): claim_c_15_tree,
        (Entities.Grass, p_19): claim_c_31_grass,
        (Entities.Bush, p_19): claim_c_31_bush,
        (Entities.Tree, p_19): claim_c_31_tree,
        (Entities.Grass, p_20): claim_c_9_grass,
        (Entities.Bush, p_20): claim_c_9_bush,
        (Entities.Tree, p_20): claim_c_9_tree,
        (Entities.Grass, p_21): claim_s_9_grass,
        (Entities.Bush, p_21): claim_s_9_bush,
        (Entities.Tree, p_21): claim_s_9_tree,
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
        (Entities.Grass, p_26): claim_s_1_grass,
        (Entities.Bush, p_26): claim_s_1_bush,
        (Entities.Tree, p_26): claim_s_1_tree,
        (Entities.Grass, p_27): claim_c_22_grass,
        (Entities.Bush, p_27): claim_c_22_bush,
        (Entities.Tree, p_27): claim_c_22_tree,
        (Entities.Grass, p_28): claim_c_0_grass,
        (Entities.Bush, p_28): claim_c_0_bush,
        (Entities.Tree, p_28): claim_c_0_tree,
        (Entities.Grass, p_29): claim_c_16_grass,
        (Entities.Bush, p_29): claim_c_16_bush,
        (Entities.Tree, p_29): claim_c_16_tree,
        (Entities.Grass, p_30): claim_c_10_grass,
        (Entities.Bush, p_30): claim_c_10_bush,
        (Entities.Tree, p_30): claim_c_10_tree,
        (Entities.Grass, p_31): claim_s_10_grass,
        (Entities.Bush, p_31): claim_s_10_bush,
        (Entities.Tree, p_31): claim_s_10_tree,
        (Entities.Grass, p_32): reuse_grass,
        (Entities.Bush, p_32): reject,
        (Entities.Tree, p_32): reject,
        (Entities.Grass, p_33): reuse_grass,
        (Entities.Bush, p_33): reject,
        (Entities.Tree, p_33): reject,
        (Entities.Grass, p_34): reject,
        (Entities.Bush, p_34): reject,
        (Entities.Tree, p_34): reject,
        (Entities.Grass, p_35): reuse_grass,
        (Entities.Bush, p_35): reject,
        (Entities.Tree, p_35): reject,
        (Entities.Grass, p_36): claim_s_2_grass,
        (Entities.Bush, p_36): claim_s_2_bush,
        (Entities.Tree, p_36): claim_s_2_tree,
        (Entities.Grass, p_37): claim_c_23_grass,
        (Entities.Bush, p_37): claim_c_23_bush,
        (Entities.Tree, p_37): claim_c_23_tree,
        (Entities.Grass, p_38): claim_c_1_grass,
        (Entities.Bush, p_38): claim_c_1_bush,
        (Entities.Tree, p_38): claim_c_1_tree,
        (Entities.Grass, p_39): claim_c_17_grass,
        (Entities.Bush, p_39): claim_c_17_bush,
        (Entities.Tree, p_39): claim_c_17_tree,
        (Entities.Grass, p_40): claim_c_11_grass,
        (Entities.Bush, p_40): claim_c_11_bush,
        (Entities.Tree, p_40): claim_c_11_tree,
        (Entities.Grass, p_41): claim_s_11_grass,
        (Entities.Bush, p_41): claim_s_11_bush,
        (Entities.Tree, p_41): claim_s_11_tree,
        (Entities.Grass, p_42): reuse_grass,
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
        (Entities.Grass, p_46): claim_s_8_grass,
        (Entities.Bush, p_46): claim_s_8_bush,
        (Entities.Tree, p_46): claim_s_8_tree,
        (Entities.Grass, p_47): claim_c_2_grass,
        (Entities.Bush, p_47): claim_c_2_bush,
        (Entities.Tree, p_47): claim_c_2_tree,
        (Entities.Grass, p_48): claim_c_18_grass,
        (Entities.Bush, p_48): claim_c_18_bush,
        (Entities.Tree, p_48): claim_c_18_tree,
        (Entities.Grass, p_49): claim_c_12_grass,
        (Entities.Bush, p_49): claim_c_12_bush,
        (Entities.Tree, p_49): claim_c_12_tree,
        (Entities.Grass, p_50): claim_s_12_grass,
        (Entities.Bush, p_50): claim_s_12_bush,
        (Entities.Tree, p_50): claim_s_12_tree,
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
        (Entities.Grass, p_55): claim_s_0_grass,
        (Entities.Bush, p_55): claim_s_0_bush,
        (Entities.Tree, p_55): claim_s_0_tree,
        (Entities.Grass, p_56): claim_s_6_grass,
        (Entities.Bush, p_56): claim_s_6_bush,
        (Entities.Tree, p_56): claim_s_6_tree,
        (Entities.Grass, p_57): claim_s_4_grass,
        (Entities.Bush, p_57): claim_s_4_bush,
        (Entities.Tree, p_57): claim_s_4_tree,
        (Entities.Grass, p_58): reuse_grass,
        (Entities.Bush, p_58): reject,
        (Entities.Tree, p_58): reject,
        (Entities.Grass, p_59): reject,
        (Entities.Bush, p_59): reject,
        (Entities.Tree, p_59): reject,
        (Entities.Grass, p_60): reject,
        (Entities.Bush, p_60): reject,
        (Entities.Tree, p_60): reject,
        (Entities.Grass, p_61): reuse_grass,
        (Entities.Bush, p_61): reject,
        (Entities.Tree, p_61): reject,
        (Entities.Grass, p_62): reuse_grass,
        (Entities.Bush, p_62): reject,
        (Entities.Tree, p_62): reject,
        (Entities.Grass, p_63): reject,
        (Entities.Bush, p_63): reject,
        (Entities.Tree, p_63): reject,
        (Entities.Grass, p_64): reject,
        (Entities.Bush, p_64): reject,
        (Entities.Tree, p_64): reject,
        (Entities.Grass, p_65): reuse_grass,
        (Entities.Bush, p_65): reject,
        (Entities.Tree, p_65): reject,
        (Entities.Grass, p_66): reject,
        (Entities.Bush, p_66): reject,
        (Entities.Tree, p_66): reject,
        (Entities.Grass, p_67): reject,
        (Entities.Bush, p_67): reject,
        (Entities.Tree, p_67): reject,
    }


def vr_17():
    global wish_17
    global entity_17
    global growing_17
    global soil_17
    e = entity_17
    if growing_17:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_17:
        till()
        soil_17 = True
        e = None
    c = wish_17
    if c:
        wish_17 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_17 = c
        growing_17 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_17 = 1
    entity_17 = None


def ve_17():
    global wish_17
    global entity_17
    global growing_17
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_17:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_17
        if c:
            wish_17 = None
            plant(c)
            entity_17 = c
            growing_17 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_17
        e = entity_17
        if c:
            wish_17 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_17 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_17 = 1
            entity_17 = None
            return False


def vr_16():
    global wish_16
    global entity_16
    global growing_16
    global soil_16
    e = entity_16
    if growing_16:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_16:
        till()
        soil_16 = True
        e = None
    c = wish_16
    if c:
        wish_16 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_16 = c
        growing_16 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_16 = 1
    entity_16 = None


def ve_16():
    global wish_16
    global entity_16
    global growing_16
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_16:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_16
        if c:
            wish_16 = None
            plant(c)
            entity_16 = c
            growing_16 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_16
        e = entity_16
        if c:
            wish_16 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_16 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_16 = 1
            entity_16 = None
            return False


def vr_10():
    global wish_10
    global entity_10
    global growing_10
    global soil_10
    e = entity_10
    if growing_10:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_10:
        till()
        soil_10 = True
        e = None
    c = wish_10
    if c:
        wish_10 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_10 = c
        growing_10 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_10 = 1
    entity_10 = None


def ve_10():
    global wish_10
    global entity_10
    global growing_10
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_10:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_10
        if c:
            wish_10 = None
            plant(c)
            entity_10 = c
            growing_10 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_10
        e = entity_10
        if c:
            wish_10 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_10 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_10 = 1
            entity_10 = None
            return False


def vr_9():
    global wish_9
    global entity_9
    global growing_9
    global soil_9
    e = entity_9
    if growing_9:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_9:
        till()
        soil_9 = True
        e = None
    c = wish_9
    if c:
        wish_9 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_9 = c
        growing_9 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_9 = 1
    entity_9 = None


def ve_9():
    global wish_9
    global entity_9
    global growing_9
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_9:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_9
        if c:
            wish_9 = None
            plant(c)
            entity_9 = c
            growing_9 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_9
        e = entity_9
        if c:
            wish_9 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_9 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_9 = 1
            entity_9 = None
            return False


def vr_31():
    global wish_31
    global entity_31
    global growing_31
    global soil_31
    e = entity_31
    if growing_31:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_31:
        till()
        soil_31 = True
        e = None
    c = wish_31
    if c:
        wish_31 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_31 = c
        growing_31 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_31 = 1
    entity_31 = None


def ve_31():
    global wish_31
    global entity_31
    global growing_31
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_31:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_31
        if c:
            wish_31 = None
            plant(c)
            entity_31 = c
            growing_31 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_31
        e = entity_31
        if c:
            wish_31 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_31 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_31 = 1
            entity_31 = None
            return False


def vr_15():
    global wish_15
    global entity_15
    global growing_15
    global soil_15
    e = entity_15
    if growing_15:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_15:
        till()
        soil_15 = True
        e = None
    c = wish_15
    if c:
        wish_15 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_15 = c
        growing_15 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_15 = 1
    entity_15 = None


def ve_15():
    global wish_15
    global entity_15
    global growing_15
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_15:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_15
        if c:
            wish_15 = None
            plant(c)
            entity_15 = c
            growing_15 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_15
        e = entity_15
        if c:
            wish_15 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_15 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_15 = 1
            entity_15 = None
            return False


def vr_0():
    global wish_0
    global entity_0
    global growing_0
    global soil_0
    e = entity_0
    if growing_0:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_0:
        till()
        soil_0 = True
        e = None
    c = wish_0
    if c:
        wish_0 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_0 = c
        growing_0 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_0 = 1
    entity_0 = None


def ve_0():
    global wish_0
    global entity_0
    global growing_0
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_0:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_0
        if c:
            wish_0 = None
            plant(c)
            entity_0 = c
            growing_0 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_0
        e = entity_0
        if c:
            wish_0 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_0 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_0 = 1
            entity_0 = None
            return False


def vr_22():
    global wish_22
    global entity_22
    global growing_22
    global soil_22
    e = entity_22
    if growing_22:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_22:
        till()
        soil_22 = True
        e = None
    c = wish_22
    if c:
        wish_22 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_22 = c
        growing_22 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_22 = 1
    entity_22 = None


def ve_22():
    global wish_22
    global entity_22
    global growing_22
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_22:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_22
        if c:
            wish_22 = None
            plant(c)
            entity_22 = c
            growing_22 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_22
        e = entity_22
        if c:
            wish_22 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_22 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_22 = 1
            entity_22 = None
            return False


def vr_23():
    global wish_23
    global entity_23
    global growing_23
    global soil_23
    e = entity_23
    if growing_23:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_23:
        till()
        soil_23 = True
        e = None
    c = wish_23
    if c:
        wish_23 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_23 = c
        growing_23 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_23 = 1
    entity_23 = None


def ve_23():
    global wish_23
    global entity_23
    global growing_23
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_23:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_23
        if c:
            wish_23 = None
            plant(c)
            entity_23 = c
            growing_23 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_23
        e = entity_23
        if c:
            wish_23 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_23 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_23 = 1
            entity_23 = None
            return False


def vr_1():
    global wish_1
    global entity_1
    global growing_1
    global soil_1
    e = entity_1
    if growing_1:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_1:
        till()
        soil_1 = True
        e = None
    c = wish_1
    if c:
        wish_1 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_1 = c
        growing_1 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_1 = 1
    entity_1 = None


def ve_1():
    global wish_1
    global entity_1
    global growing_1
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_1:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_1
        if c:
            wish_1 = None
            plant(c)
            entity_1 = c
            growing_1 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_1
        e = entity_1
        if c:
            wish_1 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_1 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_1 = 1
            entity_1 = None
            return False


def vr_2():
    global wish_2
    global entity_2
    global growing_2
    global soil_2
    e = entity_2
    if growing_2:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_2:
        till()
        soil_2 = True
        e = None
    c = wish_2
    if c:
        wish_2 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_2 = c
        growing_2 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_2 = 1
    entity_2 = None


def ve_2():
    global wish_2
    global entity_2
    global growing_2
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_2:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_2
        if c:
            wish_2 = None
            plant(c)
            entity_2 = c
            growing_2 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_2
        e = entity_2
        if c:
            wish_2 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_2 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_2 = 1
            entity_2 = None
            return False


def vr_18():
    global wish_18
    global entity_18
    global growing_18
    global soil_18
    e = entity_18
    if growing_18:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_18:
        till()
        soil_18 = True
        e = None
    c = wish_18
    if c:
        wish_18 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_18 = c
        growing_18 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_18 = 1
    entity_18 = None


def ve_18():
    global wish_18
    global entity_18
    global growing_18
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_18:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_18
        if c:
            wish_18 = None
            plant(c)
            entity_18 = c
            growing_18 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_18
        e = entity_18
        if c:
            wish_18 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_18 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_18 = 1
            entity_18 = None
            return False


def vr_12():
    global wish_12
    global entity_12
    global growing_12
    global soil_12
    e = entity_12
    if growing_12:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_12:
        till()
        soil_12 = True
        e = None
    c = wish_12
    if c:
        wish_12 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_12 = c
        growing_12 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_12 = 1
    entity_12 = None


def ve_12():
    global wish_12
    global entity_12
    global growing_12
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_12:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_12
        if c:
            wish_12 = None
            plant(c)
            entity_12 = c
            growing_12 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_12
        e = entity_12
        if c:
            wish_12 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_12 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_12 = 1
            entity_12 = None
            return False


def vr_11():
    global wish_11
    global entity_11
    global growing_11
    global soil_11
    e = entity_11
    if growing_11:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_ramp(w)
            while not can_harvest():
                continue
        harvest()
        e = None
    elif not soil_11:
        till()
        soil_11 = True
        e = None
    c = wish_11
    if c:
        wish_11 = None
        if e != c:
            if e:
                if e != GRASS:
                    harvest()
            plant(c)
        entity_11 = c
        growing_11 = 0
        return
    if e:
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.9:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode_0[get_companion()]():
        harvest()
        plant(CARROT)
    growing_11 = 1
    entity_11 = None


def ve_11():
    global wish_11
    global entity_11
    global growing_11
    if num_items(CARROT_ITEM) >= 2000000000:
        clear()
        return True
    if growing_11:
        if not can_harvest():
            w = get_water()
            if w < 0.9:
                hydrate_steady(w)
            while not can_harvest():
                continue
        harvest()
        c = wish_11
        if c:
            wish_11 = None
            plant(c)
            entity_11 = c
            growing_11 = 0
            return False
        else:
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            return False
    else:
        c = wish_11
        e = entity_11
        if c:
            wish_11 = None
            if e != c:
                if e != GRASS:
                    harvest()
                plant(c)
                entity_11 = c
            return False
        else:
            if e != GRASS:
                harvest()
            w = get_water()
            if w < 0.72:
                hydrate_steady(w)
            plant(CARROT)
            while not decode_0[get_companion()]():
                harvest()
                plant(CARROT)
            growing_11 = 1
            entity_11 = None
            return False


def visit_s_3(c):
    global entity_3
    global soil_3
    e = entity_3
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_3:
            till()
            soil_3 = False
    else:
        plant(c)
    entity_3 = c


def visit_s_6(c):
    global entity_6
    global soil_6
    e = entity_6
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_6:
            till()
            soil_6 = False
    else:
        plant(c)
    entity_6 = c


def visit_s_7(c):
    global entity_7
    global soil_7
    e = entity_7
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_7:
            till()
            soil_7 = False
    else:
        plant(c)
    entity_7 = c


def visit_s_8(c):
    global entity_8
    global soil_8
    e = entity_8
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_8:
            till()
            soil_8 = False
    else:
        plant(c)
    entity_8 = c


def visit_s_13(c):
    global entity_13
    global soil_13
    e = entity_13
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_13:
            till()
            soil_13 = False
    else:
        plant(c)
    entity_13 = c


def visit_s_14(c):
    global entity_14
    global soil_14
    e = entity_14
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_14:
            till()
            soil_14 = False
    else:
        plant(c)
    entity_14 = c


def visit_s_19(c):
    global entity_19
    global soil_19
    e = entity_19
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_19:
            till()
            soil_19 = False
    else:
        plant(c)
    entity_19 = c


def visit_s_21(c):
    global entity_21
    global soil_21
    e = entity_21
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_21:
            till()
            soil_21 = False
    else:
        plant(c)
    entity_21 = c


def visit_s_24(c):
    global entity_24
    global soil_24
    e = entity_24
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_24:
            till()
            soil_24 = False
    else:
        plant(c)
    entity_24 = c


def visit_s_25(c):
    global entity_25
    global soil_25
    e = entity_25
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_25:
            till()
            soil_25 = False
    else:
        plant(c)
    entity_25 = c


def visit_s_26(c):
    global entity_26
    global soil_26
    e = entity_26
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_26:
            till()
            soil_26 = False
    else:
        plant(c)
    entity_26 = c


def visit_s_27(c):
    global entity_27
    global soil_27
    e = entity_27
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_27:
            till()
            soil_27 = False
    else:
        plant(c)
    entity_27 = c


def visit_s_28(c):
    global entity_28
    global soil_28
    e = entity_28
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_28:
            till()
            soil_28 = False
    else:
        plant(c)
    entity_28 = c


def visit_s_30(c):
    global entity_30
    global soil_30
    e = entity_30
    if e:
        if e != GRASS:
            harvest()
    if c == GRASS:
        if soil_30:
            till()
            soil_30 = False
    else:
        plant(c)
    entity_30 = c


def claim_c_17_grass():
    global wish_17
    if wish_17:
        return wish_17 == GRASS
    wish_17 = GRASS
    return 1


def claim_c_17_bush():
    global wish_17
    if wish_17:
        return wish_17 == BUSH
    wish_17 = BUSH
    return 1


def claim_c_17_tree():
    global wish_17
    if wish_17:
        return wish_17 == TREE
    wish_17 = TREE
    return 1


def claim_c_16_grass():
    global wish_16
    if wish_16:
        return wish_16 == GRASS
    wish_16 = GRASS
    return 1


def claim_c_16_bush():
    global wish_16
    if wish_16:
        return wish_16 == BUSH
    wish_16 = BUSH
    return 1


def claim_c_16_tree():
    global wish_16
    if wish_16:
        return wish_16 == TREE
    wish_16 = TREE
    return 1


def claim_c_10_grass():
    global wish_10
    if wish_10:
        return wish_10 == GRASS
    wish_10 = GRASS
    return 1


def claim_c_10_bush():
    global wish_10
    if wish_10:
        return wish_10 == BUSH
    wish_10 = BUSH
    return 1


def claim_c_10_tree():
    global wish_10
    if wish_10:
        return wish_10 == TREE
    wish_10 = TREE
    return 1


def claim_c_9_grass():
    global wish_9
    if wish_9:
        return wish_9 == GRASS
    wish_9 = GRASS
    return 1


def claim_c_9_bush():
    global wish_9
    if wish_9:
        return wish_9 == BUSH
    wish_9 = BUSH
    return 1


def claim_c_9_tree():
    global wish_9
    if wish_9:
        return wish_9 == TREE
    wish_9 = TREE
    return 1


def claim_c_31_grass():
    global wish_31
    if wish_31:
        return wish_31 == GRASS
    wish_31 = GRASS
    return 1


def claim_c_31_bush():
    global wish_31
    if wish_31:
        return wish_31 == BUSH
    wish_31 = BUSH
    return 1


def claim_c_31_tree():
    global wish_31
    if wish_31:
        return wish_31 == TREE
    wish_31 = TREE
    return 1


def claim_c_15_grass():
    global wish_15
    if wish_15:
        return wish_15 == GRASS
    wish_15 = GRASS
    return 1


def claim_c_15_bush():
    global wish_15
    if wish_15:
        return wish_15 == BUSH
    wish_15 = BUSH
    return 1


def claim_c_15_tree():
    global wish_15
    if wish_15:
        return wish_15 == TREE
    wish_15 = TREE
    return 1


def claim_c_0_grass():
    global wish_0
    if wish_0:
        return wish_0 == GRASS
    wish_0 = GRASS
    return 1


def claim_c_0_bush():
    global wish_0
    if wish_0:
        return wish_0 == BUSH
    wish_0 = BUSH
    return 1


def claim_c_0_tree():
    global wish_0
    if wish_0:
        return wish_0 == TREE
    wish_0 = TREE
    return 1


def claim_c_22_grass():
    global wish_22
    if wish_22:
        return wish_22 == GRASS
    wish_22 = GRASS
    return 1


def claim_c_22_bush():
    global wish_22
    if wish_22:
        return wish_22 == BUSH
    wish_22 = BUSH
    return 1


def claim_c_22_tree():
    global wish_22
    if wish_22:
        return wish_22 == TREE
    wish_22 = TREE
    return 1


def claim_c_23_grass():
    global wish_23
    if wish_23:
        return wish_23 == GRASS
    wish_23 = GRASS
    return 1


def claim_c_23_bush():
    global wish_23
    if wish_23:
        return wish_23 == BUSH
    wish_23 = BUSH
    return 1


def claim_c_23_tree():
    global wish_23
    if wish_23:
        return wish_23 == TREE
    wish_23 = TREE
    return 1


def claim_c_1_grass():
    global wish_1
    if wish_1:
        return wish_1 == GRASS
    wish_1 = GRASS
    return 1


def claim_c_1_bush():
    global wish_1
    if wish_1:
        return wish_1 == BUSH
    wish_1 = BUSH
    return 1


def claim_c_1_tree():
    global wish_1
    if wish_1:
        return wish_1 == TREE
    wish_1 = TREE
    return 1


def claim_c_2_grass():
    global wish_2
    if wish_2:
        return wish_2 == GRASS
    wish_2 = GRASS
    return 1


def claim_c_2_bush():
    global wish_2
    if wish_2:
        return wish_2 == BUSH
    wish_2 = BUSH
    return 1


def claim_c_2_tree():
    global wish_2
    if wish_2:
        return wish_2 == TREE
    wish_2 = TREE
    return 1


def claim_c_18_grass():
    global wish_18
    if wish_18:
        return wish_18 == GRASS
    wish_18 = GRASS
    return 1


def claim_c_18_bush():
    global wish_18
    if wish_18:
        return wish_18 == BUSH
    wish_18 = BUSH
    return 1


def claim_c_18_tree():
    global wish_18
    if wish_18:
        return wish_18 == TREE
    wish_18 = TREE
    return 1


def claim_c_12_grass():
    global wish_12
    if wish_12:
        return wish_12 == GRASS
    wish_12 = GRASS
    return 1


def claim_c_12_bush():
    global wish_12
    if wish_12:
        return wish_12 == BUSH
    wish_12 = BUSH
    return 1


def claim_c_12_tree():
    global wish_12
    if wish_12:
        return wish_12 == TREE
    wish_12 = TREE
    return 1


def claim_c_11_grass():
    global wish_11
    if wish_11:
        return wish_11 == GRASS
    wish_11 = GRASS
    return 1


def claim_c_11_bush():
    global wish_11
    if wish_11:
        return wish_11 == BUSH
    wish_11 = BUSH
    return 1


def claim_c_11_tree():
    global wish_11
    if wish_11:
        return wish_11 == TREE
    wish_11 = TREE
    return 1


def claim_s_0_grass():
    global swish_0
    global sdir_0
    if swish_0:
        return swish_0 == GRASS
    swish_0 = GRASS
    sdir_0 = entity_3 != GRASS
    return 1


def claim_s_0_bush():
    global swish_0
    global sdir_0
    if swish_0:
        return swish_0 == BUSH
    swish_0 = BUSH
    sdir_0 = entity_3 != BUSH
    return 1


def claim_s_0_tree():
    global swish_0
    global sdir_0
    if swish_0:
        return swish_0 == TREE
    swish_0 = TREE
    sdir_0 = entity_3 != TREE
    return 1


def claim_s_1_grass():
    global swish_1
    global sdir_1
    if swish_1:
        return swish_1 == GRASS
    swish_1 = GRASS
    sdir_1 = entity_6 != GRASS
    return 1


def claim_s_1_bush():
    global swish_1
    global sdir_1
    if swish_1:
        return swish_1 == BUSH
    swish_1 = BUSH
    sdir_1 = entity_6 != BUSH
    return 1


def claim_s_1_tree():
    global swish_1
    global sdir_1
    if swish_1:
        return swish_1 == TREE
    swish_1 = TREE
    sdir_1 = entity_6 != TREE
    return 1


def claim_s_2_grass():
    global swish_2
    global sdir_2
    if swish_2:
        return swish_2 == GRASS
    swish_2 = GRASS
    sdir_2 = entity_7 != GRASS
    return 1


def claim_s_2_bush():
    global swish_2
    global sdir_2
    if swish_2:
        return swish_2 == BUSH
    swish_2 = BUSH
    sdir_2 = entity_7 != BUSH
    return 1


def claim_s_2_tree():
    global swish_2
    global sdir_2
    if swish_2:
        return swish_2 == TREE
    swish_2 = TREE
    sdir_2 = entity_7 != TREE
    return 1


def claim_s_3_grass():
    global swish_3
    global sdir_3
    if swish_3:
        return swish_3 == GRASS
    swish_3 = GRASS
    sdir_3 = entity_8 != GRASS
    return 1


def claim_s_3_bush():
    global swish_3
    global sdir_3
    if swish_3:
        return swish_3 == BUSH
    swish_3 = BUSH
    sdir_3 = entity_8 != BUSH
    return 1


def claim_s_3_tree():
    global swish_3
    global sdir_3
    if swish_3:
        return swish_3 == TREE
    swish_3 = TREE
    sdir_3 = entity_8 != TREE
    return 1


def claim_s_4_grass():
    global swish_4
    global sdir_4
    if swish_4:
        return swish_4 == GRASS
    swish_4 = GRASS
    sdir_4 = entity_13 != GRASS
    return 1


def claim_s_4_bush():
    global swish_4
    global sdir_4
    if swish_4:
        return swish_4 == BUSH
    swish_4 = BUSH
    sdir_4 = entity_13 != BUSH
    return 1


def claim_s_4_tree():
    global swish_4
    global sdir_4
    if swish_4:
        return swish_4 == TREE
    swish_4 = TREE
    sdir_4 = entity_13 != TREE
    return 1


def claim_s_5_grass():
    global swish_5
    global sdir_5
    if swish_5:
        return swish_5 == GRASS
    swish_5 = GRASS
    sdir_5 = entity_14 != GRASS
    return 1


def claim_s_5_bush():
    global swish_5
    global sdir_5
    if swish_5:
        return swish_5 == BUSH
    swish_5 = BUSH
    sdir_5 = entity_14 != BUSH
    return 1


def claim_s_5_tree():
    global swish_5
    global sdir_5
    if swish_5:
        return swish_5 == TREE
    swish_5 = TREE
    sdir_5 = entity_14 != TREE
    return 1


def claim_s_6_grass():
    global swish_6
    global sdir_6
    if swish_6:
        return swish_6 == GRASS
    swish_6 = GRASS
    sdir_6 = entity_19 != GRASS
    return 1


def claim_s_6_bush():
    global swish_6
    global sdir_6
    if swish_6:
        return swish_6 == BUSH
    swish_6 = BUSH
    sdir_6 = entity_19 != BUSH
    return 1


def claim_s_6_tree():
    global swish_6
    global sdir_6
    if swish_6:
        return swish_6 == TREE
    swish_6 = TREE
    sdir_6 = entity_19 != TREE
    return 1


def claim_s_7_grass():
    global swish_7
    global sdir_7
    if swish_7:
        return swish_7 == GRASS
    swish_7 = GRASS
    sdir_7 = entity_21 != GRASS
    return 1


def claim_s_7_bush():
    global swish_7
    global sdir_7
    if swish_7:
        return swish_7 == BUSH
    swish_7 = BUSH
    sdir_7 = entity_21 != BUSH
    return 1


def claim_s_7_tree():
    global swish_7
    global sdir_7
    if swish_7:
        return swish_7 == TREE
    swish_7 = TREE
    sdir_7 = entity_21 != TREE
    return 1


def claim_s_8_grass():
    global swish_8
    global sdir_8
    if swish_8:
        return swish_8 == GRASS
    swish_8 = GRASS
    sdir_8 = entity_24 != GRASS
    return 1


def claim_s_8_bush():
    global swish_8
    global sdir_8
    if swish_8:
        return swish_8 == BUSH
    swish_8 = BUSH
    sdir_8 = entity_24 != BUSH
    return 1


def claim_s_8_tree():
    global swish_8
    global sdir_8
    if swish_8:
        return swish_8 == TREE
    swish_8 = TREE
    sdir_8 = entity_24 != TREE
    return 1


def claim_s_9_grass():
    global swish_9
    global sdir_9
    if swish_9:
        return swish_9 == GRASS
    swish_9 = GRASS
    sdir_9 = entity_25 != GRASS
    return 1


def claim_s_9_bush():
    global swish_9
    global sdir_9
    if swish_9:
        return swish_9 == BUSH
    swish_9 = BUSH
    sdir_9 = entity_25 != BUSH
    return 1


def claim_s_9_tree():
    global swish_9
    global sdir_9
    if swish_9:
        return swish_9 == TREE
    swish_9 = TREE
    sdir_9 = entity_25 != TREE
    return 1


def claim_s_10_grass():
    global swish_10
    global sdir_10
    if swish_10:
        return swish_10 == GRASS
    swish_10 = GRASS
    sdir_10 = entity_26 != GRASS
    return 1


def claim_s_10_bush():
    global swish_10
    global sdir_10
    if swish_10:
        return swish_10 == BUSH
    swish_10 = BUSH
    sdir_10 = entity_26 != BUSH
    return 1


def claim_s_10_tree():
    global swish_10
    global sdir_10
    if swish_10:
        return swish_10 == TREE
    swish_10 = TREE
    sdir_10 = entity_26 != TREE
    return 1


def claim_s_11_grass():
    global swish_11
    global sdir_11
    if swish_11:
        return swish_11 == GRASS
    swish_11 = GRASS
    sdir_11 = entity_27 != GRASS
    return 1


def claim_s_11_bush():
    global swish_11
    global sdir_11
    if swish_11:
        return swish_11 == BUSH
    swish_11 = BUSH
    sdir_11 = entity_27 != BUSH
    return 1


def claim_s_11_tree():
    global swish_11
    global sdir_11
    if swish_11:
        return swish_11 == TREE
    swish_11 = TREE
    sdir_11 = entity_27 != TREE
    return 1


def claim_s_12_grass():
    global swish_12
    global sdir_12
    if swish_12:
        return swish_12 == GRASS
    swish_12 = GRASS
    sdir_12 = entity_28 != GRASS
    return 1


def claim_s_12_bush():
    global swish_12
    global sdir_12
    if swish_12:
        return swish_12 == BUSH
    swish_12 = BUSH
    sdir_12 = entity_28 != BUSH
    return 1


def claim_s_12_tree():
    global swish_12
    global sdir_12
    if swish_12:
        return swish_12 == TREE
    swish_12 = TREE
    sdir_12 = entity_28 != TREE
    return 1


def claim_s_13_grass():
    global swish_13
    global sdir_13
    if swish_13:
        return swish_13 == GRASS
    swish_13 = GRASS
    sdir_13 = entity_30 != GRASS
    return 1


def claim_s_13_bush():
    global swish_13
    global sdir_13
    if swish_13:
        return swish_13 == BUSH
    swish_13 = BUSH
    sdir_13 = entity_30 != BUSH
    return 1


def claim_s_13_tree():
    global swish_13
    global sdir_13
    if swish_13:
        return swish_13 == TREE
    swish_13 = TREE
    sdir_13 = entity_30 != TREE
    return 1


w_q = None
w_ck = None
w_plants = None
w_soil = None
w_comp = None
w_ready = None
w_gu = None


def update_tile_ready(at, sowing_outer, finishing):
    if w_plants[at] == CARROT:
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
    if WARM_OUTER[at]:
        if sowing_outer:
            w_ready[at] = 0
            return
    w_ready[at] = 99999


def take_q(at, other, kind, gu_est):
    if other < 0:
        return other != -3
    if w_plants[other] == CARROT:
        if w_gu[other] > gu_est + 1.5:
            return False
        next_site = other
        while next_site >= 0:
            if next_site == at:
                return False
            if w_plants[next_site] != CARROT:
                break
            next_site = w_comp[next_site]
    q = w_q[other]
    was_empty = not q
    if not was_empty:
        q0 = q[0]
        if w_ck[q0] != kind:
            if w_plants[other] != CARROT:
                if gu_est + 0.3 < w_gu[q0]:
                    for wc in q:
                        if w_ck[wc] != kind:
                            w_ready[wc] = 99999
                    q.insert(0, at)
                    if w_plants[other] != kind:
                        w_ready[other] = 0
                    return True
            if w_gu[q0] > gu_est + 1.5:
                return False
    q.append(at)
    if was_empty:
        if w_plants[other] != CARROT:
            if w_plants[other] != kind:
                w_ready[other] = 0
            else:
                w_ready[other] = 99999
    return True


def warmup(decode_goal):
    global w_q
    global w_ck
    global w_plants
    global w_soil
    global w_comp
    global w_ready
    global w_gu
    q_list = []
    for _ in range(32):
        q_list.append([])
    comp_kind = list(INIT_NONE)
    growing_until = list(INIT_ZERO)
    plants = list(INIT_GRASS)
    soil = list(INIT_FALSE)
    companion = list(INIT_UNSET)
    ready_at = list(INIT_READY)
    w_q = q_list
    w_ck = comp_kind
    w_plants = plants
    w_soil = soil
    w_comp = companion
    w_ready = ready_at
    w_gu = growing_until
    cursor = 17
    outer_live = 0
    outer_soil = 0
    outer_stopped = False
    finishing = False
    sowing_outer = True
    while True:
        if outer_stopped:
            if not finishing:
                if not outer_live:
                    finishing = True
                    for ci in CORE_LIST:
                        update_tile_ready(ci, False, True)
        if finishing:
            all_supp_ok = True
            for ci in CORE_LIST:
                if plants[ci] == CARROT:
                    sp = companion[ci]
                    if sp >= 0:
                        if plants[sp] != comp_kind[ci]:
                            all_supp_ok = False
                            break
            if all_supp_ok:
                best_p0 = -1
                best_p0_val = 999999
                best_cwish = None
                best_swish = None
                for p0 in range(14):
                    ci_p = CORE_LIST[p0]
                    if plants[ci_p] == CARROT:
                        pv = growing_until[ci_p]
                    else:
                        pv = 0
                    if pv >= best_p0_val:
                        continue
                    ok_p0 = True
                    init_cwish = list(INIT_NONE)
                    init_swish = list(INIT_SWISH)
                    for ci in CORE_LIST:
                        if plants[ci] == CARROT:
                            sp = companion[ci]
                            if sp >= 0:
                                ck = comp_kind[ci]
                                r_ci = (CORE_POS[ci] - p0) % 14
                                cp_sp = CORE_POS[sp]
                                if cp_sp >= 0:
                                    if (cp_sp - p0) % 14 < r_ci:
                                        if init_cwish[sp]:
                                            if init_cwish[sp] != ck:
                                                ok_p0 = False
                                                break
                                        init_cwish[sp] = ck
                                else:
                                    for sid, ed in SUPP_SLOTS_OF[sp]:
                                        if (ed - p0) % 14 < r_ci:
                                            if init_swish[sid]:
                                                if init_swish[sid] != ck:
                                                    ok_p0 = False
                                                    break
                                            init_swish[sid] = ck
                                    if not ok_p0:
                                        break
                    if ok_p0:
                        best_p0 = p0
                        best_p0_val = pv
                        best_cwish = init_cwish
                        best_swish = init_swish
                if best_p0 >= 0:
                    for step in WARM_PATHS[cursor][CORE_LIST[best_p0]]:
                        move(step)
                    resume_sweep(plants, soil, best_cwish, best_swish)
                    if best_p0 > 0:
                        sweep_ramp_tail(best_p0)
                    return
        near = WARM_NEAR[cursor]
        chosen = -1
        while True:
            now = get_time()
            if not outer_stopped:
                if now >= 32:
                    outer_stopped = True
                    sowing_outer = False
                    for oi in OUTER_LIST:
                        update_tile_ready(oi, False, False)
                    break
            for at in near:
                if ready_at[at] <= now:
                    chosen = at
                    break
            if chosen >= 0:
                break
        if chosen < 0:
            continue
        at = chosen
        for step in WARM_PATHS[cursor][at]:
            move(step)
        cursor = at
        kind = plants[at]
        q = q_list[at]
        if kind == CARROT:
            if can_harvest():
                harvest()
                if not WARM_CORE[at]:
                    outer_live -= 1
                sp = companion[at]
                plants[at] = None
                companion[at] = -3
                comp_kind[at] = None
                if sp >= 0:
                    q_list[sp].remove(at)
                    update_tile_ready(sp, sowing_outer, finishing)
                if q:
                    want = comp_kind[q[0]]
                    if want == GRASS:
                        if WARM_CORE[at]:
                            plant(GRASS)
                        elif soil[at]:
                            till()
                            soil[at] = False
                            outer_soil -= 1
                    else:
                        plant(want)
                    plants[at] = want
                    for waiting_c in q:
                        if comp_kind[waiting_c] == want:
                            ready_at[waiting_c] = growing_until[waiting_c]
                        else:
                            ready_at[waiting_c] = 99999
                    ready_at[at] = 99999
                elif (WARM_CORE[at] and not finishing) or (WARM_OUTER[at] and sowing_outer):
                    if WARM_CORE[at]:
                        w = get_water()
                        if w < 0.9:
                            w = hydrate_ramp(w)
                            if w > 1.0:
                                w = 1.0
                    else:
                        w = 0
                    plant(CARROT)
                    dur = 5.7 / (1 + 4 * w)
                    gu_est = get_time() + dur
                    sp2, k2 = decode_goal[get_companion()]
                    while not take_q(at, sp2, k2, gu_est):
                        harvest()
                        plant(CARROT)
                        sp2, k2 = decode_goal[get_companion()]
                    plants[at] = CARROT
                    companion[at] = sp2
                    comp_kind[at] = k2
                    if not WARM_CORE[at]:
                        outer_live += 1
                    gu = get_time() + dur
                    growing_until[at] = gu
                    if sp2 < 0:
                        ready_at[at] = gu
                    elif plants[sp2] == k2:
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
                gu = get_time() + 0.16
                growing_until[at] = gu
                ready_at[at] = gu
        elif q:
            want = comp_kind[q[0]]
            if kind != want:
                if WARM_CORE[at] and not soil[at]:
                    till()
                    soil[at] = True
                    kind = None
                elif kind and kind != GRASS:
                    harvest()
                    if soil[at]:
                        kind = None
                    else:
                        kind = GRASS
                if want == GRASS:
                    if soil[at]:
                        if WARM_CORE[at]:
                            plant(GRASS)
                        else:
                            till()
                            soil[at] = False
                            outer_soil -= 1
                else:
                    plant(want)
                plants[at] = want
            for waiting_c in q:
                if comp_kind[waiting_c] == want:
                    ready_at[waiting_c] = growing_until[waiting_c]
                else:
                    ready_at[waiting_c] = 99999
            ready_at[at] = 99999
        elif (WARM_CORE[at] and not finishing) or (WARM_OUTER[at] and sowing_outer):
            if not soil[at]:
                till()
                soil[at] = True
                if not WARM_CORE[at]:
                    outer_soil += 1
            elif kind and kind != GRASS:
                harvest()
            if WARM_CORE[at]:
                w = get_water()
                if w < 0.9:
                    w = hydrate_ramp(w)
                    if w > 1.0:
                        w = 1.0
            else:
                w = 0
            plant(CARROT)
            dur = 5.7 / (1 + 4 * w)
            gu_est = get_time() + dur
            sp2, k2 = decode_goal[get_companion()]
            while not take_q(at, sp2, k2, gu_est):
                harvest()
                plant(CARROT)
                sp2, k2 = decode_goal[get_companion()]
            plants[at] = CARROT
            companion[at] = sp2
            comp_kind[at] = k2
            if not WARM_CORE[at]:
                outer_live += 1
            gu = get_time() + dur
            growing_until[at] = gu
            if sp2 < 0:
                ready_at[at] = gu
            elif plants[sp2] == k2:
                ready_at[at] = gu
            else:
                ready_at[at] = 99999
        else:
            ready_at[at] = 99999


def resume_sweep(plants, soil, init_cwish, init_swish):
    global entity_17
    global wish_17
    global growing_17
    global soil_17
    global entity_16
    global wish_16
    global growing_16
    global soil_16
    global entity_10
    global wish_10
    global growing_10
    global soil_10
    global entity_9
    global wish_9
    global growing_9
    global soil_9
    global entity_31
    global wish_31
    global growing_31
    global soil_31
    global entity_15
    global wish_15
    global growing_15
    global soil_15
    global entity_0
    global wish_0
    global growing_0
    global soil_0
    global entity_22
    global wish_22
    global growing_22
    global soil_22
    global entity_23
    global wish_23
    global growing_23
    global soil_23
    global entity_1
    global wish_1
    global growing_1
    global soil_1
    global entity_2
    global wish_2
    global growing_2
    global soil_2
    global entity_18
    global wish_18
    global growing_18
    global soil_18
    global entity_12
    global wish_12
    global growing_12
    global soil_12
    global entity_11
    global wish_11
    global growing_11
    global soil_11
    global entity_3
    global soil_3
    global entity_6
    global soil_6
    global entity_7
    global soil_7
    global entity_8
    global soil_8
    global entity_13
    global soil_13
    global entity_14
    global soil_14
    global entity_19
    global soil_19
    global entity_21
    global soil_21
    global entity_24
    global soil_24
    global entity_25
    global soil_25
    global entity_26
    global soil_26
    global entity_27
    global soil_27
    global entity_28
    global soil_28
    global entity_30
    global soil_30
    global swish_0
    global sdir_0
    global swish_1
    global sdir_1
    global swish_2
    global sdir_2
    global swish_3
    global sdir_3
    global swish_4
    global sdir_4
    global swish_5
    global sdir_5
    global swish_6
    global sdir_6
    global swish_7
    global sdir_7
    global swish_8
    global sdir_8
    global swish_9
    global sdir_9
    global swish_10
    global sdir_10
    global swish_11
    global sdir_11
    global swish_12
    global sdir_12
    global swish_13
    global sdir_13
    wish_17 = init_cwish[17]
    soil_17 = soil[17]
    if plants[17] == CARROT:
        growing_17 = 1
        entity_17 = None
    else:
        growing_17 = 0
        entity_17 = plants[17]
    wish_16 = init_cwish[16]
    soil_16 = soil[16]
    if plants[16] == CARROT:
        growing_16 = 1
        entity_16 = None
    else:
        growing_16 = 0
        entity_16 = plants[16]
    wish_10 = init_cwish[10]
    soil_10 = soil[10]
    if plants[10] == CARROT:
        growing_10 = 1
        entity_10 = None
    else:
        growing_10 = 0
        entity_10 = plants[10]
    wish_9 = init_cwish[9]
    soil_9 = soil[9]
    if plants[9] == CARROT:
        growing_9 = 1
        entity_9 = None
    else:
        growing_9 = 0
        entity_9 = plants[9]
    wish_31 = init_cwish[31]
    soil_31 = soil[31]
    if plants[31] == CARROT:
        growing_31 = 1
        entity_31 = None
    else:
        growing_31 = 0
        entity_31 = plants[31]
    wish_15 = init_cwish[15]
    soil_15 = soil[15]
    if plants[15] == CARROT:
        growing_15 = 1
        entity_15 = None
    else:
        growing_15 = 0
        entity_15 = plants[15]
    wish_0 = init_cwish[0]
    soil_0 = soil[0]
    if plants[0] == CARROT:
        growing_0 = 1
        entity_0 = None
    else:
        growing_0 = 0
        entity_0 = plants[0]
    wish_22 = init_cwish[22]
    soil_22 = soil[22]
    if plants[22] == CARROT:
        growing_22 = 1
        entity_22 = None
    else:
        growing_22 = 0
        entity_22 = plants[22]
    wish_23 = init_cwish[23]
    soil_23 = soil[23]
    if plants[23] == CARROT:
        growing_23 = 1
        entity_23 = None
    else:
        growing_23 = 0
        entity_23 = plants[23]
    wish_1 = init_cwish[1]
    soil_1 = soil[1]
    if plants[1] == CARROT:
        growing_1 = 1
        entity_1 = None
    else:
        growing_1 = 0
        entity_1 = plants[1]
    wish_2 = init_cwish[2]
    soil_2 = soil[2]
    if plants[2] == CARROT:
        growing_2 = 1
        entity_2 = None
    else:
        growing_2 = 0
        entity_2 = plants[2]
    wish_18 = init_cwish[18]
    soil_18 = soil[18]
    if plants[18] == CARROT:
        growing_18 = 1
        entity_18 = None
    else:
        growing_18 = 0
        entity_18 = plants[18]
    wish_12 = init_cwish[12]
    soil_12 = soil[12]
    if plants[12] == CARROT:
        growing_12 = 1
        entity_12 = None
    else:
        growing_12 = 0
        entity_12 = plants[12]
    wish_11 = init_cwish[11]
    soil_11 = soil[11]
    if plants[11] == CARROT:
        growing_11 = 1
        entity_11 = None
    else:
        growing_11 = 0
        entity_11 = plants[11]
    entity_3 = plants[3]
    soil_3 = soil[3]
    entity_6 = plants[6]
    soil_6 = soil[6]
    entity_7 = plants[7]
    soil_7 = soil[7]
    entity_8 = plants[8]
    soil_8 = soil[8]
    entity_13 = plants[13]
    soil_13 = soil[13]
    entity_14 = plants[14]
    soil_14 = soil[14]
    entity_19 = plants[19]
    soil_19 = soil[19]
    entity_21 = plants[21]
    soil_21 = soil[21]
    entity_24 = plants[24]
    soil_24 = soil[24]
    entity_25 = plants[25]
    soil_25 = soil[25]
    entity_26 = plants[26]
    soil_26 = soil[26]
    entity_27 = plants[27]
    soil_27 = soil[27]
    entity_28 = plants[28]
    soil_28 = soil[28]
    entity_30 = plants[30]
    soil_30 = soil[30]
    swish_0 = init_swish[0]
    sdir_0 = False
    swish_1 = init_swish[1]
    sdir_1 = False
    swish_2 = init_swish[2]
    sdir_2 = False
    swish_3 = init_swish[3]
    sdir_3 = False
    swish_4 = init_swish[4]
    sdir_4 = False
    swish_5 = init_swish[5]
    sdir_5 = False
    swish_6 = init_swish[6]
    sdir_6 = False
    swish_7 = init_swish[7]
    sdir_7 = False
    swish_8 = init_swish[8]
    sdir_8 = False
    swish_9 = init_swish[9]
    sdir_9 = False
    swish_10 = init_swish[10]
    sdir_10 = False
    swish_11 = init_swish[11]
    sdir_11 = False
    swish_12 = init_swish[12]
    sdir_12 = False
    swish_13 = init_swish[13]
    sdir_13 = False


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
    p_0 = (x_5, y_10)
    p_1 = (x_5, y_11)
    p_2 = (x_5, y_12)
    p_3 = (x_6, y_9)
    p_4 = (x_6, y_10)
    p_5 = (x_6, y_11)
    p_6 = (x_6, y_12)
    p_7 = (x_6, y_13)
    p_8 = (x_7, y_8)
    p_9 = (x_7, y_9)
    p_10 = (x_7, y_10)
    p_11 = (x_7, y_11)
    p_12 = (x_7, y_12)
    p_13 = (x_7, y_13)
    p_14 = (x_7, y_14)
    p_15 = (x_8, y_7)
    p_16 = (x_8, y_8)
    p_17 = (x_8, y_9)
    p_18 = (x_8, y_10)
    p_19 = (x_8, y_11)
    p_20 = (x_8, y_12)
    p_21 = (x_8, y_13)
    p_22 = (x_8, y_14)
    p_23 = (x_8, y_15)
    p_24 = (x_9, y_6)
    p_25 = (x_9, y_7)
    p_26 = (x_9, y_8)
    p_27 = (x_9, y_9)
    p_28 = (x_9, y_10)
    p_29 = (x_9, y_11)
    p_30 = (x_9, y_12)
    p_31 = (x_9, y_13)
    p_32 = (x_9, y_14)
    p_33 = (x_9, y_15)
    p_34 = (x_9, y_16)
    p_35 = (x_10, y_5)
    p_36 = (x_10, y_6)
    p_37 = (x_10, y_7)
    p_38 = (x_10, y_8)
    p_39 = (x_10, y_9)
    p_40 = (x_10, y_10)
    p_41 = (x_10, y_11)
    p_42 = (x_10, y_12)
    p_43 = (x_10, y_13)
    p_44 = (x_10, y_14)
    p_45 = (x_10, y_15)
    p_46 = (x_10, y_16)
    p_47 = (x_11, y_5)
    p_48 = (x_11, y_6)
    p_49 = (x_11, y_7)
    p_50 = (x_11, y_8)
    p_51 = (x_11, y_9)
    p_52 = (x_11, y_10)
    p_53 = (x_11, y_11)
    p_54 = (x_11, y_12)
    p_55 = (x_11, y_13)
    p_56 = (x_11, y_14)
    p_57 = (x_11, y_15)
    p_58 = (x_11, y_16)
    p_59 = (x_12, y_6)
    p_60 = (x_12, y_7)
    p_61 = (x_12, y_8)
    p_62 = (x_12, y_9)
    p_63 = (x_12, y_10)
    p_64 = (x_12, y_11)
    p_65 = (x_12, y_12)
    p_66 = (x_12, y_13)
    p_67 = (x_12, y_14)
    p_68 = (x_12, y_15)
    p_69 = (x_12, y_16)
    p_70 = (x_13, y_7)
    p_71 = (x_13, y_8)
    p_72 = (x_13, y_9)
    p_73 = (x_13, y_10)
    p_74 = (x_13, y_11)
    p_75 = (x_13, y_12)
    p_76 = (x_13, y_13)
    p_77 = (x_13, y_14)
    p_78 = (x_13, y_15)
    p_79 = (x_14, y_8)
    p_80 = (x_14, y_9)
    p_81 = (x_14, y_10)
    p_82 = (x_14, y_11)
    p_83 = (x_14, y_12)
    p_84 = (x_14, y_13)
    p_85 = (x_14, y_14)
    p_86 = (x_15, y_9)
    p_87 = (x_15, y_10)
    p_88 = (x_15, y_11)
    p_89 = (x_15, y_12)
    p_90 = (x_15, y_13)
    p_91 = (x_16, y_10)
    p_92 = (x_16, y_11)
    p_93 = (x_16, y_12)
    return {
        (Entities.Grass, p_0): (-3, GRASS),
        (Entities.Bush, p_0): (-3, BUSH),
        (Entities.Tree, p_0): (-3, TREE),
        (Entities.Grass, p_1): (-3, GRASS),
        (Entities.Bush, p_1): (-3, BUSH),
        (Entities.Tree, p_1): (-3, TREE),
        (Entities.Grass, p_2): (-2, GRASS),
        (Entities.Bush, p_2): (-3, BUSH),
        (Entities.Tree, p_2): (-3, TREE),
        (Entities.Grass, p_3): (-3, GRASS),
        (Entities.Bush, p_3): (-3, BUSH),
        (Entities.Tree, p_3): (-3, TREE),
        (Entities.Grass, p_4): (-3, GRASS),
        (Entities.Bush, p_4): (-3, BUSH),
        (Entities.Tree, p_4): (-3, TREE),
        (Entities.Grass, p_5): (-3, GRASS),
        (Entities.Bush, p_5): (-3, BUSH),
        (Entities.Tree, p_5): (-3, TREE),
        (Entities.Grass, p_6): (-3, GRASS),
        (Entities.Bush, p_6): (-3, BUSH),
        (Entities.Tree, p_6): (-3, TREE),
        (Entities.Grass, p_7): (-3, GRASS),
        (Entities.Bush, p_7): (-3, BUSH),
        (Entities.Tree, p_7): (-3, TREE),
        (Entities.Grass, p_8): (-3, GRASS),
        (Entities.Bush, p_8): (-3, BUSH),
        (Entities.Tree, p_8): (-3, TREE),
        (Entities.Grass, p_9): (-3, GRASS),
        (Entities.Bush, p_9): (-3, BUSH),
        (Entities.Tree, p_9): (-3, TREE),
        (Entities.Grass, p_10): (-3, GRASS),
        (Entities.Bush, p_10): (-3, BUSH),
        (Entities.Tree, p_10): (-3, TREE),
        (Entities.Grass, p_11): (-1, GRASS),
        (Entities.Bush, p_11): (-3, BUSH),
        (Entities.Tree, p_11): (-3, TREE),
        (Entities.Grass, p_12): (-3, GRASS),
        (Entities.Bush, p_12): (-3, BUSH),
        (Entities.Tree, p_12): (-3, TREE),
        (Entities.Grass, p_13): (-3, GRASS),
        (Entities.Bush, p_13): (-3, BUSH),
        (Entities.Tree, p_13): (-3, TREE),
        (Entities.Grass, p_14): (-3, GRASS),
        (Entities.Bush, p_14): (-3, BUSH),
        (Entities.Tree, p_14): (-3, TREE),
        (Entities.Grass, p_15): (-3, GRASS),
        (Entities.Bush, p_15): (-3, BUSH),
        (Entities.Tree, p_15): (-3, TREE),
        (Entities.Grass, p_16): (-2, GRASS),
        (Entities.Bush, p_16): (-3, BUSH),
        (Entities.Tree, p_16): (-3, TREE),
        (Entities.Grass, p_17): (-1, GRASS),
        (Entities.Bush, p_17): (-3, BUSH),
        (Entities.Tree, p_17): (-3, TREE),
        (Entities.Grass, p_18): (14, GRASS),
        (Entities.Bush, p_18): (14, BUSH),
        (Entities.Tree, p_18): (14, TREE),
        (Entities.Grass, p_19): (30, GRASS),
        (Entities.Bush, p_19): (30, BUSH),
        (Entities.Tree, p_19): (30, TREE),
        (Entities.Grass, p_20): (8, GRASS),
        (Entities.Bush, p_20): (8, BUSH),
        (Entities.Tree, p_20): (8, TREE),
        (Entities.Grass, p_21): (-3, GRASS),
        (Entities.Bush, p_21): (-3, BUSH),
        (Entities.Tree, p_21): (-3, TREE),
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
        (Entities.Grass, p_26): (-1, GRASS),
        (Entities.Bush, p_26): (-3, BUSH),
        (Entities.Tree, p_26): (-3, TREE),
        (Entities.Grass, p_27): (21, GRASS),
        (Entities.Bush, p_27): (21, BUSH),
        (Entities.Tree, p_27): (21, TREE),
        (Entities.Grass, p_28): (15, GRASS),
        (Entities.Bush, p_28): (15, BUSH),
        (Entities.Tree, p_28): (15, TREE),
        (Entities.Grass, p_29): (31, GRASS),
        (Entities.Bush, p_29): (31, BUSH),
        (Entities.Tree, p_29): (31, TREE),
        (Entities.Grass, p_30): (9, GRASS),
        (Entities.Bush, p_30): (9, BUSH),
        (Entities.Tree, p_30): (9, TREE),
        (Entities.Grass, p_31): (25, GRASS),
        (Entities.Bush, p_31): (25, BUSH),
        (Entities.Tree, p_31): (25, TREE),
        (Entities.Grass, p_32): (-3, GRASS),
        (Entities.Bush, p_32): (-3, BUSH),
        (Entities.Tree, p_32): (-3, TREE),
        (Entities.Grass, p_33): (-3, GRASS),
        (Entities.Bush, p_33): (-3, BUSH),
        (Entities.Tree, p_33): (-3, TREE),
        (Entities.Grass, p_34): (-3, GRASS),
        (Entities.Bush, p_34): (-3, BUSH),
        (Entities.Tree, p_34): (-3, TREE),
        (Entities.Grass, p_35): (-3, GRASS),
        (Entities.Bush, p_35): (-3, BUSH),
        (Entities.Tree, p_35): (-3, TREE),
        (Entities.Grass, p_36): (-3, GRASS),
        (Entities.Bush, p_36): (-3, BUSH),
        (Entities.Tree, p_36): (-3, TREE),
        (Entities.Grass, p_37): (-3, GRASS),
        (Entities.Bush, p_37): (-3, BUSH),
        (Entities.Tree, p_37): (-3, TREE),
        (Entities.Grass, p_38): (6, GRASS),
        (Entities.Bush, p_38): (6, BUSH),
        (Entities.Tree, p_38): (6, TREE),
        (Entities.Grass, p_39): (22, GRASS),
        (Entities.Bush, p_39): (22, BUSH),
        (Entities.Tree, p_39): (22, TREE),
        (Entities.Grass, p_40): (0, GRASS),
        (Entities.Bush, p_40): (0, BUSH),
        (Entities.Tree, p_40): (0, TREE),
        (Entities.Grass, p_41): (16, GRASS),
        (Entities.Bush, p_41): (16, BUSH),
        (Entities.Tree, p_41): (16, TREE),
        (Entities.Grass, p_42): (10, GRASS),
        (Entities.Bush, p_42): (10, BUSH),
        (Entities.Tree, p_42): (10, TREE),
        (Entities.Grass, p_43): (26, GRASS),
        (Entities.Bush, p_43): (26, BUSH),
        (Entities.Tree, p_43): (26, TREE),
        (Entities.Grass, p_44): (-1, GRASS),
        (Entities.Bush, p_44): (-3, BUSH),
        (Entities.Tree, p_44): (-3, TREE),
        (Entities.Grass, p_45): (-2, GRASS),
        (Entities.Bush, p_45): (-3, BUSH),
        (Entities.Tree, p_45): (-3, TREE),
        (Entities.Grass, p_46): (-3, GRASS),
        (Entities.Bush, p_46): (-3, BUSH),
        (Entities.Tree, p_46): (-3, TREE),
        (Entities.Grass, p_47): (-3, GRASS),
        (Entities.Bush, p_47): (-3, BUSH),
        (Entities.Tree, p_47): (-3, TREE),
        (Entities.Grass, p_48): (-3, GRASS),
        (Entities.Bush, p_48): (-3, BUSH),
        (Entities.Tree, p_48): (-3, TREE),
        (Entities.Grass, p_49): (-2, GRASS),
        (Entities.Bush, p_49): (-3, BUSH),
        (Entities.Tree, p_49): (-3, TREE),
        (Entities.Grass, p_50): (7, GRASS),
        (Entities.Bush, p_50): (7, BUSH),
        (Entities.Tree, p_50): (7, TREE),
        (Entities.Grass, p_51): (23, GRASS),
        (Entities.Bush, p_51): (23, BUSH),
        (Entities.Tree, p_51): (23, TREE),
        (Entities.Grass, p_52): (1, GRASS),
        (Entities.Bush, p_52): (1, BUSH),
        (Entities.Tree, p_52): (1, TREE),
        (Entities.Grass, p_53): (17, GRASS),
        (Entities.Bush, p_53): (17, BUSH),
        (Entities.Tree, p_53): (17, TREE),
        (Entities.Grass, p_54): (11, GRASS),
        (Entities.Bush, p_54): (11, BUSH),
        (Entities.Tree, p_54): (11, TREE),
        (Entities.Grass, p_55): (27, GRASS),
        (Entities.Bush, p_55): (27, BUSH),
        (Entities.Tree, p_55): (27, TREE),
        (Entities.Grass, p_56): (-2, GRASS),
        (Entities.Bush, p_56): (-3, BUSH),
        (Entities.Tree, p_56): (-3, TREE),
        (Entities.Grass, p_57): (-3, GRASS),
        (Entities.Bush, p_57): (-3, BUSH),
        (Entities.Tree, p_57): (-3, TREE),
        (Entities.Grass, p_58): (-3, GRASS),
        (Entities.Bush, p_58): (-3, BUSH),
        (Entities.Tree, p_58): (-3, TREE),
        (Entities.Grass, p_59): (-3, GRASS),
        (Entities.Bush, p_59): (-3, BUSH),
        (Entities.Tree, p_59): (-3, TREE),
        (Entities.Grass, p_60): (-3, GRASS),
        (Entities.Bush, p_60): (-3, BUSH),
        (Entities.Tree, p_60): (-3, TREE),
        (Entities.Grass, p_61): (-3, GRASS),
        (Entities.Bush, p_61): (-3, BUSH),
        (Entities.Tree, p_61): (-3, TREE),
        (Entities.Grass, p_62): (24, GRASS),
        (Entities.Bush, p_62): (24, BUSH),
        (Entities.Tree, p_62): (24, TREE),
        (Entities.Grass, p_63): (2, GRASS),
        (Entities.Bush, p_63): (2, BUSH),
        (Entities.Tree, p_63): (2, TREE),
        (Entities.Grass, p_64): (18, GRASS),
        (Entities.Bush, p_64): (18, BUSH),
        (Entities.Tree, p_64): (18, TREE),
        (Entities.Grass, p_65): (12, GRASS),
        (Entities.Bush, p_65): (12, BUSH),
        (Entities.Tree, p_65): (12, TREE),
        (Entities.Grass, p_66): (28, GRASS),
        (Entities.Bush, p_66): (28, BUSH),
        (Entities.Tree, p_66): (28, TREE),
        (Entities.Grass, p_67): (-3, GRASS),
        (Entities.Bush, p_67): (-3, BUSH),
        (Entities.Tree, p_67): (-3, TREE),
        (Entities.Grass, p_68): (-3, GRASS),
        (Entities.Bush, p_68): (-3, BUSH),
        (Entities.Tree, p_68): (-3, TREE),
        (Entities.Grass, p_69): (-3, GRASS),
        (Entities.Bush, p_69): (-3, BUSH),
        (Entities.Tree, p_69): (-3, TREE),
        (Entities.Grass, p_70): (-3, GRASS),
        (Entities.Bush, p_70): (-3, BUSH),
        (Entities.Tree, p_70): (-3, TREE),
        (Entities.Grass, p_71): (-3, GRASS),
        (Entities.Bush, p_71): (-3, BUSH),
        (Entities.Tree, p_71): (-3, TREE),
        (Entities.Grass, p_72): (-3, GRASS),
        (Entities.Bush, p_72): (-3, BUSH),
        (Entities.Tree, p_72): (-3, TREE),
        (Entities.Grass, p_73): (3, GRASS),
        (Entities.Bush, p_73): (3, BUSH),
        (Entities.Tree, p_73): (3, TREE),
        (Entities.Grass, p_74): (19, GRASS),
        (Entities.Bush, p_74): (19, BUSH),
        (Entities.Tree, p_74): (19, TREE),
        (Entities.Grass, p_75): (13, GRASS),
        (Entities.Bush, p_75): (13, BUSH),
        (Entities.Tree, p_75): (13, TREE),
        (Entities.Grass, p_76): (-2, GRASS),
        (Entities.Bush, p_76): (-3, BUSH),
        (Entities.Tree, p_76): (-3, TREE),
        (Entities.Grass, p_77): (-3, GRASS),
        (Entities.Bush, p_77): (-3, BUSH),
        (Entities.Tree, p_77): (-3, TREE),
        (Entities.Grass, p_78): (-3, GRASS),
        (Entities.Bush, p_78): (-3, BUSH),
        (Entities.Tree, p_78): (-3, TREE),
        (Entities.Grass, p_79): (-3, GRASS),
        (Entities.Bush, p_79): (-3, BUSH),
        (Entities.Tree, p_79): (-3, TREE),
        (Entities.Grass, p_80): (-3, GRASS),
        (Entities.Bush, p_80): (-3, BUSH),
        (Entities.Tree, p_80): (-3, TREE),
        (Entities.Grass, p_81): (-2, GRASS),
        (Entities.Bush, p_81): (-3, BUSH),
        (Entities.Tree, p_81): (-3, TREE),
        (Entities.Grass, p_82): (-2, GRASS),
        (Entities.Bush, p_82): (-3, BUSH),
        (Entities.Tree, p_82): (-3, TREE),
        (Entities.Grass, p_83): (-3, GRASS),
        (Entities.Bush, p_83): (-3, BUSH),
        (Entities.Tree, p_83): (-3, TREE),
        (Entities.Grass, p_84): (-3, GRASS),
        (Entities.Bush, p_84): (-3, BUSH),
        (Entities.Tree, p_84): (-3, TREE),
        (Entities.Grass, p_85): (-3, GRASS),
        (Entities.Bush, p_85): (-3, BUSH),
        (Entities.Tree, p_85): (-3, TREE),
        (Entities.Grass, p_86): (-3, GRASS),
        (Entities.Bush, p_86): (-3, BUSH),
        (Entities.Tree, p_86): (-3, TREE),
        (Entities.Grass, p_87): (-2, GRASS),
        (Entities.Bush, p_87): (-3, BUSH),
        (Entities.Tree, p_87): (-3, TREE),
        (Entities.Grass, p_88): (-3, GRASS),
        (Entities.Bush, p_88): (-3, BUSH),
        (Entities.Tree, p_88): (-3, TREE),
        (Entities.Grass, p_89): (-3, GRASS),
        (Entities.Bush, p_89): (-3, BUSH),
        (Entities.Tree, p_89): (-3, TREE),
        (Entities.Grass, p_90): (-3, GRASS),
        (Entities.Bush, p_90): (-3, BUSH),
        (Entities.Tree, p_90): (-3, TREE),
        (Entities.Grass, p_91): (-3, GRASS),
        (Entities.Bush, p_91): (-3, BUSH),
        (Entities.Tree, p_91): (-3, TREE),
        (Entities.Grass, p_92): (-3, GRASS),
        (Entities.Bush, p_92): (-3, BUSH),
        (Entities.Tree, p_92): (-3, TREE),
        (Entities.Grass, p_93): (-3, GRASS),
        (Entities.Bush, p_93): (-3, BUSH),
        (Entities.Tree, p_93): (-3, TREE),
    }


INIT_NONE = (None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None)
INIT_ZERO = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
INIT_GRASS = (GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS)
INIT_FALSE = (False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False)
INIT_UNSET = (-3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3)
INIT_READY = (0, 0, 0, 0, 99999, 99999, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 99999, 0, 0, 0, 0, 0, 0, 0, 0, 99999, 0, 0)
INIT_SWISH = (None, None, None, None, None, None, None, None, None, None, None, None, None, None)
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
    (0, 22, 1, 16, 15, 6, 23, 2, 17, 10, 31, 14, 21, 7, 24, 3, 18, 11, 26, 9, 30, 19, 12, 27, 25, 8, 13, 28),
    (1, 2, 17, 0, 23, 24, 3, 18, 11, 16, 15, 22, 7, 19, 12, 27, 10, 31, 14, 21, 6, 13, 28, 26, 9, 30, 25, 8),
    (2, 3, 18, 1, 24, 19, 12, 17, 0, 23, 13, 28, 11, 16, 15, 22, 7, 27, 10, 31, 14, 21, 6, 26, 9, 30, 25, 8),
    (3, 19, 2, 18, 13, 1, 24, 12, 17, 0, 23, 28, 11, 16, 15, 22, 7, 27, 10, 31, 14, 21, 6, 26, 9, 30, 25, 8),
    (26, 10, 25, 27, 16, 9, 28, 11, 17, 8, 31, 0, 12, 30, 15, 22, 1, 18, 13, 14, 21, 6, 23, 2, 19, 7, 24, 3),
    (21, 6, 15, 22, 7, 31, 14, 0, 23, 16, 9, 30, 1, 24, 17, 10, 25, 8, 2, 26, 3, 18, 11, 19, 12, 27, 13, 28),
    (6, 7, 22, 23, 21, 0, 1, 24, 16, 15, 2, 17, 10, 31, 14, 3, 18, 11, 26, 9, 30, 19, 12, 27, 25, 8, 13, 28),
    (7, 23, 6, 1, 24, 22, 2, 17, 21, 0, 3, 18, 11, 16, 15, 19, 12, 27, 10, 31, 14, 13, 28, 26, 9, 30, 25, 8),
    (8, 30, 9, 31, 14, 10, 25, 15, 11, 16, 26, 21, 0, 12, 27, 17, 22, 1, 18, 13, 28, 6, 23, 2, 19, 7, 24, 3),
    (9, 8, 31, 10, 25, 30, 15, 11, 16, 26, 14, 21, 0, 12, 27, 17, 22, 1, 18, 13, 28, 6, 23, 2, 19, 7, 24, 3),
    (10, 26, 9, 11, 16, 25, 8, 31, 0, 12, 27, 17, 30, 15, 22, 1, 18, 13, 28, 14, 21, 6, 23, 2, 19, 7, 24, 3),
    (11, 17, 10, 12, 27, 16, 26, 9, 1, 18, 13, 28, 25, 8, 31, 0, 23, 2, 19, 30, 15, 22, 7, 24, 3, 14, 21, 6),
    (12, 28, 11, 18, 13, 27, 17, 10, 2, 19, 16, 26, 9, 1, 24, 3, 25, 8, 31, 0, 23, 30, 15, 22, 7, 14, 21, 6),
    (13, 12, 19, 28, 11, 3, 18, 27, 17, 10, 2, 16, 26, 9, 1, 24, 25, 8, 31, 0, 23, 30, 15, 22, 7, 14, 21, 6),
    (14, 15, 30, 21, 0, 8, 31, 22, 1, 16, 9, 6, 23, 2, 17, 10, 25, 7, 24, 3, 18, 11, 26, 19, 12, 27, 13, 28),
    (15, 0, 31, 14, 21, 22, 1, 16, 9, 30, 6, 23, 2, 17, 10, 25, 8, 7, 24, 3, 18, 11, 26, 19, 12, 27, 13, 28),
    (16, 10, 31, 0, 17, 26, 9, 30, 15, 22, 1, 18, 11, 25, 8, 14, 21, 6, 23, 2, 19, 12, 27, 7, 24, 3, 13, 28),
    (17, 16, 1, 18, 11, 10, 31, 0, 23, 2, 19, 12, 27, 26, 9, 30, 15, 22, 7, 24, 3, 13, 28, 25, 8, 14, 21, 6),
    (18, 12, 17, 2, 19, 13, 28, 11, 16, 1, 24, 3, 27, 10, 31, 0, 23, 26, 9, 30, 15, 22, 7, 25, 8, 14, 21, 6),
    (19, 18, 13, 3, 12, 17, 2, 28, 11, 16, 1, 24, 27, 10, 31, 0, 23, 26, 9, 30, 15, 22, 7, 25, 8, 14, 21, 6),
    (14, 21, 30, 15, 22, 8, 31, 0, 6, 23, 16, 9, 7, 1, 24, 17, 10, 25, 2, 26, 3, 18, 11, 19, 12, 27, 13, 28),
    (21, 15, 22, 0, 6, 23, 31, 14, 7, 1, 24, 16, 9, 30, 2, 17, 10, 25, 8, 3, 18, 11, 26, 19, 12, 27, 13, 28),
    (22, 6, 23, 21, 0, 7, 1, 24, 16, 15, 2, 17, 10, 31, 14, 3, 18, 11, 26, 9, 30, 19, 12, 27, 25, 8, 13, 28),
    (23, 1, 24, 22, 7, 2, 17, 21, 0, 6, 3, 18, 11, 16, 15, 19, 12, 27, 10, 31, 14, 13, 28, 26, 9, 30, 25, 8),
    (24, 2, 23, 3, 18, 22, 7, 1, 19, 12, 17, 21, 0, 6, 13, 28, 11, 16, 15, 27, 10, 31, 14, 26, 9, 30, 25, 8),
    (25, 9, 26, 8, 31, 27, 10, 30, 15, 28, 11, 16, 14, 21, 0, 12, 17, 22, 1, 18, 13, 6, 23, 2, 19, 7, 24, 3),
    (26, 25, 27, 10, 9, 28, 11, 16, 8, 31, 0, 12, 17, 30, 15, 22, 1, 18, 13, 14, 21, 6, 23, 2, 19, 7, 24, 3),
    (27, 11, 26, 28, 17, 10, 25, 12, 16, 9, 1, 18, 13, 8, 31, 0, 23, 2, 19, 30, 15, 22, 7, 24, 3, 14, 21, 6),
    (28, 27, 12, 11, 26, 18, 13, 17, 10, 25, 2, 19, 16, 9, 1, 24, 3, 8, 31, 0, 23, 30, 15, 22, 7, 14, 21, 6),
    (30, 8, 31, 14, 16, 9, 15, 17, 10, 25, 21, 0, 26, 22, 1, 18, 11, 6, 23, 2, 19, 12, 27, 7, 24, 3, 13, 28),
    (30, 14, 8, 31, 15, 16, 9, 21, 0, 17, 10, 25, 22, 1, 18, 11, 26, 6, 23, 2, 19, 12, 27, 7, 24, 3, 13, 28),
    (31, 30, 15, 16, 9, 14, 21, 0, 17, 10, 25, 8, 22, 1, 18, 11, 26, 6, 23, 2, 19, 12, 27, 7, 24, 3, 13, 28),
)
WARM_CORE = (True, True, True, False, False, False, False, False, False, True, True, True, True, False, False, True, True, True, True, False, False, False, True, True, False, False, False, False, False, False, False, True)
WARM_OUTER = (False, False, False, True, False, False, True, True, True, False, False, False, False, True, True, False, False, False, False, True, False, True, False, False, True, True, True, True, True, False, True, False)
CORE_LIST = (17, 16, 10, 9, 31, 15, 0, 22, 23, 1, 2, 18, 12, 11)
OUTER_LIST = (3, 6, 7, 8, 13, 14, 19, 21, 24, 25, 26, 27, 28, 30)
CORE_POS = (6, 9, 10, -1, -1, -1, -1, -1, -1, 3, 2, 13, 12, -1, -1, 5, 1, 0, 11, -1, -1, -1, 7, 8, -1, -1, -1, -1, -1, -1, -1, 4)
SUPP_SLOTS_OF = ((), (), (), ((0, 10),), (), (), ((1, 7),), ((2, 7),), ((3, 3),), (), (), (), (), ((4, 11),), ((5, 4),), (), (), (), (), ((6, 10),), (), ((7, 4),), (), (), ((8, 9),), ((9, 2),), ((10, 2),), ((11, 12),), ((12, 12),), (), ((13, 4),), ())
START_APPROACH = (East, North, )


ORIGINS = ((0, 0), (2, 6), (4, 28), (6, 2), (26, 30), (28, 4), (30, 26), (2, 22), (10, 30), (22, 2), (30, 10), (0, 16), (4, 12), (8, 8), (8, 24), (12, 4), (16, 0), (20, 28), (24, 8), (24, 24), (28, 20), (6, 18), (14, 26), (18, 6), (26, 14), (10, 14), (12, 20), (14, 10), (18, 22), (20, 12), (22, 18), (16, 16))
APPROACH = (
    (East, North, ),
    (East, East, East, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, South, South, South, ),
    (East, East, East, East, East, East, East, North, North, North, ),
    (West, West, West, West, West, South, ),
    (West, West, West, North, North, North, North, North, ),
    (West, South, South, South, South, South, ),
    (East, East, East, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, East, East, East, East, South, ),
    (West, West, West, West, West, West, West, West, West, North, North, North, ),
    (West, North, North, North, North, North, North, North, North, North, North, North, ),
    (East, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, North, North, North, North, North, North, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, East, East, East, North, North, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, East, East, East, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, East, East, East, East, East, East, North, North, North, North, North, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North, ),
    (West, West, West, West, West, West, West, West, West, West, West, South, South, South, ),
    (West, West, West, West, West, West, West, North, North, North, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, West, South, South, South, South, South, South, South, ),
    (West, West, West, South, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, South, South, South, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South, South, South, South, South, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, West, North, North, North, North, North, North, North, ),
    (West, West, West, West, West, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, East, East, East, East, East, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, ),
    (East, East, East, East, East, East, East, East, East, East, East, East, East, South, South, South, South, South, South, South, South, South, South, South, ),
    (East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North, North, North, North, North, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, West, South, South, South, South, South, South, South, South, South, ),
    (West, West, West, West, West, West, West, West, West, West, West, North, North, North, North, North, North, North, North, North, North, North, North, North, ),
    (West, West, West, West, West, West, West, West, West, South, South, South, South, South, South, South, South, South, South, South, South, South, ),
    (West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, ),
)


decode_0 = None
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
wish_9 = None
entity_9 = GRASS
growing_9 = 0
soil_9 = False
wish_31 = None
entity_31 = GRASS
growing_31 = 0
soil_31 = False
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
wish_23 = None
entity_23 = GRASS
growing_23 = 0
soil_23 = False
wish_1 = None
entity_1 = GRASS
growing_1 = 0
soil_1 = False
wish_2 = None
entity_2 = GRASS
growing_2 = 0
soil_2 = False
wish_18 = None
entity_18 = GRASS
growing_18 = 0
soil_18 = False
wish_12 = None
entity_12 = GRASS
growing_12 = 0
soil_12 = False
wish_11 = None
entity_11 = GRASS
growing_11 = 0
soil_11 = False
entity_3 = GRASS
soil_3 = False
entity_6 = GRASS
soil_6 = False
entity_7 = GRASS
soil_7 = False
entity_8 = GRASS
soil_8 = False
entity_13 = GRASS
soil_13 = False
entity_14 = GRASS
soil_14 = False
entity_19 = GRASS
soil_19 = False
entity_21 = GRASS
soil_21 = False
entity_24 = GRASS
soil_24 = False
entity_25 = GRASS
soil_25 = False
entity_26 = GRASS
soil_26 = False
entity_27 = GRASS
soil_27 = False
entity_28 = GRASS
soil_28 = False
entity_30 = GRASS
soil_30 = False
swish_0 = None
sdir_0 = False
swish_1 = None
sdir_1 = False
swish_2 = None
sdir_2 = False
swish_3 = None
sdir_3 = False
swish_4 = None
sdir_4 = False
swish_5 = None
sdir_5 = False
swish_6 = None
sdir_6 = False
swish_7 = None
sdir_7 = False
swish_8 = None
sdir_8 = False
swish_9 = None
sdir_9 = False
swish_10 = None
sdir_10 = False
swish_11 = None
sdir_11 = False
swish_12 = None
sdir_12 = False
swish_13 = None
sdir_13 = False


if __name__ == "__main__":
    lb_carrots()
