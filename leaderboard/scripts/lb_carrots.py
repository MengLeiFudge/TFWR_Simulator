from __builtins__ import *
# 完整轮时间：3:02.258（2026-12-17 原版 C# 游戏随机 30/30 轮均值 182.258s，SD 0.375s，95% CI [182.117, 182.398]s，0 警告；固定 seed 1–12 配对 12/12 全胜，均省 5.836s）。
# 生成自：leaderboard/research/lb_carrots/carrots_multi_gen.py + leaderboard/research/lb_carrots/lb_carrots.py
# 生成配置：leaderboard/research/lb_carrots/lb_carrots.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。
# Wave 5: 28-tile ready_at q_list open (t=36s, est=6.0, retry=0.2)
#   + two-regime bulk water (ramp 12L -> inlined fast 38L ceil=0.75) + clear()
#   + defer_outer_untill=False, order_fwd_near=False


def lb_carrots():
    launch(0)


def launch(owner):
    for direction in APPROACH[owner]:
        move(direction)
    for child in CHILDREN[owner]:
        spawn_drone(launch, child)
    x, y = ORIGINS[owner]
    produce(x, y)


def produce(x, y):
    global decode
    decode = build_decode(x, y)
    warmup(build_warm_decode(x, y))
    for _ in range(12):
        sweep_ramp()
    sweep_fast(38)
    while not sweep_end():
        continue


def hydrate_ramp(water):
    stock = num_items(Items.Water)
    if stock < 12:
        if stock >= 9 and water < 0.25:
            use_item(Items.Water, 1)
            return water + 0.25
    elif stock < 24:
        if water < 0.50:
            use_item(Items.Water, 1)
            return water + 0.25
    elif stock < 48:
        if water < 0.75:
            use_item(Items.Water, 1)
            return water + 0.25
    elif stock < 84:
        use_item(Items.Water, 1)
        return water + 0.25
    else:
        if water < 0.25:
            use_item(Items.Water, 4)
            return 1.0
        elif water < 0.50:
            use_item(Items.Water, 3)
            return 1.0
        elif water < 0.75:
            use_item(Items.Water, 2)
            return 1.0
        else:
            use_item(Items.Water, 1)
            return 1.0
    return water


def hydrate_steady(water):
    stock = num_items(Items.Water)
    if stock >= 84:
        if water < 0.25:
            use_item(Items.Water, 4)
        elif water < 0.50:
            use_item(Items.Water, 3)
        elif water < 0.75:
            use_item(Items.Water, 2)
        else:
            use_item(Items.Water, 1)
    elif stock >= 48:
        use_item(Items.Water, 1)
    elif stock >= 24:
        if water < 0.75:
            use_item(Items.Water, 1)
    elif stock >= 12:
        if water < 0.50:
            use_item(Items.Water, 1)
    elif stock >= 9 and water < 0.25:
        use_item(Items.Water, 1)


def reject():
    return 0


def reuse_grass():
    return 1


def cross_grass():
    return 1


def sweep_ramp():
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
    vr_17()
    move(West)
    vr_16()
    move(North)
    vr_10()
    if dirty_26:
        move(North)
        visit_s_26()
        if dirty_25:
            move(West)
            visit_s_25()
            move(South)
            vr_9()
        else:
            wish_25 = None
            move(West)
            move(South)
            vr_9()
    else:
        wish_26 = None
        if dirty_25:
            move(West)
            move(North)
            visit_s_25()
            move(South)
            vr_9()
        else:
            wish_25 = None
            move(West)
            vr_9()
    if dirty_8:
        move(West)
        visit_s_8()
        move(East)
        move(South)
        vr_31()
    else:
        wish_8 = None
        move(South)
        vr_31()
    if dirty_30:
        move(West)
        visit_s_30()
        if dirty_14:
            move(South)
            visit_s_14()
            if dirty_21:
                move(East)
                move(South)
                visit_s_21()
                move(North)
                vr_15()
            else:
                wish_21 = None
                move(East)
                vr_15()
        else:
            wish_14 = None
            if dirty_21:
                move(East)
                move(South)
                move(South)
                visit_s_21()
                move(North)
                vr_15()
            else:
                wish_21 = None
                move(East)
                move(South)
                vr_15()
    else:
        wish_30 = None
        if dirty_14:
            move(West)
            move(South)
            visit_s_14()
            if dirty_21:
                move(East)
                move(South)
                visit_s_21()
                move(North)
                vr_15()
            else:
                wish_21 = None
                move(East)
                vr_15()
        else:
            wish_14 = None
            if dirty_21:
                move(South)
                move(South)
                visit_s_21()
                move(North)
                vr_15()
            else:
                wish_21 = None
                move(South)
                vr_15()
    move(East)
    vr_0()
    move(South)
    vr_22()
    if dirty_6:
        move(South)
        visit_s_6()
        if dirty_7:
            move(East)
            visit_s_7()
            move(North)
            vr_23()
        else:
            wish_7 = None
            move(East)
            move(North)
            vr_23()
    else:
        wish_6 = None
        if dirty_7:
            move(East)
            move(South)
            visit_s_7()
            move(North)
            vr_23()
        else:
            wish_7 = None
            move(East)
            vr_23()
    move(North)
    vr_1()
    if dirty_24:
        move(East)
        move(South)
        visit_s_24()
        move(North)
        vr_2()
    else:
        wish_24 = None
        move(East)
        vr_2()
    if dirty_3:
        move(East)
        visit_s_3()
        if dirty_19:
            move(North)
            visit_s_19()
            move(West)
            vr_18()
        else:
            wish_19 = None
            move(West)
            move(North)
            vr_18()
    else:
        wish_3 = None
        if dirty_19:
            move(East)
            move(North)
            visit_s_19()
            move(West)
            vr_18()
        else:
            wish_19 = None
            move(North)
            vr_18()
    if dirty_13:
        move(East)
        move(North)
        visit_s_13()
        if dirty_28:
            move(West)
            move(North)
            visit_s_28()
            move(South)
            vr_12()
        else:
            wish_28 = None
            move(West)
            vr_12()
    else:
        wish_13 = None
        if dirty_28:
            move(North)
            move(North)
            visit_s_28()
            move(South)
            vr_12()
        else:
            wish_28 = None
            move(North)
            vr_12()
    move(West)
    vr_11()
    if dirty_27:
        move(North)
        visit_s_27()
        move(South)
        move(South)
    else:
        wish_27 = None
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
    global wish_26
    global wish_25
    global wish_9
    global entity_9
    global growing_9
    global wish_8
    global wish_31
    global entity_31
    global growing_31
    global wish_30
    global wish_14
    global wish_21
    global wish_15
    global entity_15
    global growing_15
    global wish_0
    global entity_0
    global growing_0
    global wish_22
    global entity_22
    global growing_22
    global wish_6
    global wish_7
    global wish_23
    global entity_23
    global growing_23
    global wish_1
    global entity_1
    global growing_1
    global wish_24
    global wish_2
    global entity_2
    global growing_2
    global wish_3
    global wish_19
    global wish_18
    global entity_18
    global growing_18
    global wish_13
    global wish_28
    global wish_12
    global entity_12
    global growing_12
    global wish_11
    global entity_11
    global growing_11
    global wish_27
    for _ in range(laps):
        if growing_17:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_17 = 1
                entity_17 = None
        move(West)
        if growing_16:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_16 = 1
                entity_16 = None
        move(North)
        if growing_10:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_10 = 1
                entity_10 = None
        if dirty_26:
            move(North)
            visit_s_26()
            if dirty_25:
                move(West)
                visit_s_25()
                move(South)
            else:
                wish_25 = None
                move(West)
                move(South)
        else:
            wish_26 = None
            if dirty_25:
                move(West)
                move(North)
                visit_s_25()
                move(South)
            else:
                wish_25 = None
                move(West)
        if growing_9:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_9 = 1
                entity_9 = None
        if dirty_8:
            move(West)
            visit_s_8()
            move(East)
            move(South)
        else:
            wish_8 = None
            move(South)
        if growing_31:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_31 = 1
                entity_31 = None
        if dirty_30:
            move(West)
            visit_s_30()
            if dirty_14:
                move(South)
                visit_s_14()
                if dirty_21:
                    move(East)
                    move(South)
                    visit_s_21()
                    move(North)
                else:
                    wish_21 = None
                    move(East)
            else:
                wish_14 = None
                if dirty_21:
                    move(East)
                    move(South)
                    move(South)
                    visit_s_21()
                    move(North)
                else:
                    wish_21 = None
                    move(East)
                    move(South)
        else:
            wish_30 = None
            if dirty_14:
                move(West)
                move(South)
                visit_s_14()
                if dirty_21:
                    move(East)
                    move(South)
                    visit_s_21()
                    move(North)
                else:
                    wish_21 = None
                    move(East)
            else:
                wish_14 = None
                if dirty_21:
                    move(South)
                    move(South)
                    visit_s_21()
                    move(North)
                else:
                    wish_21 = None
                    move(South)
        if growing_15:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_15 = 1
                entity_15 = None
        move(East)
        if growing_0:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_0 = 1
                entity_0 = None
        move(South)
        if growing_22:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_22 = 1
                entity_22 = None
        if dirty_6:
            move(South)
            visit_s_6()
            if dirty_7:
                move(East)
                visit_s_7()
                move(North)
            else:
                wish_7 = None
                move(East)
                move(North)
        else:
            wish_6 = None
            if dirty_7:
                move(East)
                move(South)
                visit_s_7()
                move(North)
            else:
                wish_7 = None
                move(East)
        if growing_23:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_23 = 1
                entity_23 = None
        move(North)
        if growing_1:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_1 = 1
                entity_1 = None
        if dirty_24:
            move(East)
            move(South)
            visit_s_24()
            move(North)
        else:
            wish_24 = None
            move(East)
        if growing_2:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_2 = 1
                entity_2 = None
        if dirty_3:
            move(East)
            visit_s_3()
            if dirty_19:
                move(North)
                visit_s_19()
                move(West)
            else:
                wish_19 = None
                move(West)
                move(North)
        else:
            wish_3 = None
            if dirty_19:
                move(East)
                move(North)
                visit_s_19()
                move(West)
            else:
                wish_19 = None
                move(North)
        if growing_18:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_18 = 1
                entity_18 = None
        if dirty_13:
            move(East)
            move(North)
            visit_s_13()
            if dirty_28:
                move(West)
                move(North)
                visit_s_28()
                move(South)
            else:
                wish_28 = None
                move(West)
        else:
            wish_13 = None
            if dirty_28:
                move(North)
                move(North)
                visit_s_28()
                move(South)
            else:
                wish_28 = None
                move(North)
        if growing_12:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_12 = 1
                entity_12 = None
        move(West)
        if growing_11:
            if not can_harvest():
                w = get_water()
                if w < 0.90:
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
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
                if w < 0.75:
                    hydrate_steady(w)
                plant(CARROT)
                while not decode[get_companion()]():
                    harvest()
                    plant(CARROT)
                growing_11 = 1
                entity_11 = None
        if dirty_27:
            move(North)
            visit_s_27()
            move(South)
            move(South)
        else:
            wish_27 = None
            move(South)


def sweep_end():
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
    if ve_17():
        return True
    move(West)
    if ve_16():
        return True
    move(North)
    if ve_10():
        return True
    if dirty_26:
        move(North)
        visit_s_26()
        if dirty_25:
            move(West)
            visit_s_25()
            move(South)
            if ve_9():
                return True
        else:
            wish_25 = None
            move(West)
            move(South)
            if ve_9():
                return True
    else:
        wish_26 = None
        if dirty_25:
            move(West)
            move(North)
            visit_s_25()
            move(South)
            if ve_9():
                return True
        else:
            wish_25 = None
            move(West)
            if ve_9():
                return True
    if dirty_8:
        move(West)
        visit_s_8()
        move(East)
        move(South)
        if ve_31():
            return True
    else:
        wish_8 = None
        move(South)
        if ve_31():
            return True
    if dirty_30:
        move(West)
        visit_s_30()
        if dirty_14:
            move(South)
            visit_s_14()
            if dirty_21:
                move(East)
                move(South)
                visit_s_21()
                move(North)
                if ve_15():
                    return True
            else:
                wish_21 = None
                move(East)
                if ve_15():
                    return True
        else:
            wish_14 = None
            if dirty_21:
                move(East)
                move(South)
                move(South)
                visit_s_21()
                move(North)
                if ve_15():
                    return True
            else:
                wish_21 = None
                move(East)
                move(South)
                if ve_15():
                    return True
    else:
        wish_30 = None
        if dirty_14:
            move(West)
            move(South)
            visit_s_14()
            if dirty_21:
                move(East)
                move(South)
                visit_s_21()
                move(North)
                if ve_15():
                    return True
            else:
                wish_21 = None
                move(East)
                if ve_15():
                    return True
        else:
            wish_14 = None
            if dirty_21:
                move(South)
                move(South)
                visit_s_21()
                move(North)
                if ve_15():
                    return True
            else:
                wish_21 = None
                move(South)
                if ve_15():
                    return True
    move(East)
    if ve_0():
        return True
    move(South)
    if ve_22():
        return True
    if dirty_6:
        move(South)
        visit_s_6()
        if dirty_7:
            move(East)
            visit_s_7()
            move(North)
            if ve_23():
                return True
        else:
            wish_7 = None
            move(East)
            move(North)
            if ve_23():
                return True
    else:
        wish_6 = None
        if dirty_7:
            move(East)
            move(South)
            visit_s_7()
            move(North)
            if ve_23():
                return True
        else:
            wish_7 = None
            move(East)
            if ve_23():
                return True
    move(North)
    if ve_1():
        return True
    if dirty_24:
        move(East)
        move(South)
        visit_s_24()
        move(North)
        if ve_2():
            return True
    else:
        wish_24 = None
        move(East)
        if ve_2():
            return True
    if dirty_3:
        move(East)
        visit_s_3()
        if dirty_19:
            move(North)
            visit_s_19()
            move(West)
            if ve_18():
                return True
        else:
            wish_19 = None
            move(West)
            move(North)
            if ve_18():
                return True
    else:
        wish_3 = None
        if dirty_19:
            move(East)
            move(North)
            visit_s_19()
            move(West)
            if ve_18():
                return True
        else:
            wish_19 = None
            move(North)
            if ve_18():
                return True
    if dirty_13:
        move(East)
        move(North)
        visit_s_13()
        if dirty_28:
            move(West)
            move(North)
            visit_s_28()
            move(South)
            if ve_12():
                return True
        else:
            wish_28 = None
            move(West)
            if ve_12():
                return True
    else:
        wish_13 = None
        if dirty_28:
            move(North)
            move(North)
            visit_s_28()
            move(South)
            if ve_12():
                return True
        else:
            wish_28 = None
            move(North)
            if ve_12():
                return True
    move(West)
    if ve_11():
        return True
    if dirty_27:
        move(North)
        visit_s_27()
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


def vr_17():
    global wish_17
    global entity_17
    global growing_17
    global soil_17
    e = entity_17
    if growing_17:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_17 = c
        growing_17 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_17 = 1
    entity_17 = None


def ve_17():
    global wish_17
    global entity_17
    global growing_17
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_17:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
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
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_16 = c
        growing_16 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_16 = 1
    entity_16 = None


def ve_16():
    global wish_16
    global entity_16
    global growing_16
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_16:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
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
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_10 = c
        growing_10 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_10 = 1
    entity_10 = None


def ve_10():
    global wish_10
    global entity_10
    global growing_10
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_10:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_10 = 1
    entity_10 = None
    return False


def visit_s_26():
    global wish_26
    global entity_26
    global dirty_26
    c = wish_26
    wish_26 = None
    dirty_26 = False
    if entity_26 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_26 = c


def visit_s_25():
    global wish_25
    global entity_25
    global dirty_25
    c = wish_25
    wish_25 = None
    dirty_25 = False
    if entity_25 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_25 = c


def vr_9():
    global wish_9
    global entity_9
    global growing_9
    global soil_9
    e = entity_9
    if growing_9:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_9 = c
        growing_9 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_9 = 1
    entity_9 = None


def ve_9():
    global wish_9
    global entity_9
    global growing_9
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_9:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_9 = 1
    entity_9 = None
    return False


def visit_s_8():
    global wish_8
    global entity_8
    global dirty_8
    c = wish_8
    wish_8 = None
    dirty_8 = False
    if entity_8 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_8 = c


def vr_31():
    global wish_31
    global entity_31
    global growing_31
    global soil_31
    e = entity_31
    if growing_31:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_31 = c
        growing_31 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_31 = 1
    entity_31 = None


def ve_31():
    global wish_31
    global entity_31
    global growing_31
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_31:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_31 = 1
    entity_31 = None
    return False


def visit_s_30():
    global wish_30
    global entity_30
    global dirty_30
    c = wish_30
    wish_30 = None
    dirty_30 = False
    if entity_30 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_30 = c


def visit_s_14():
    global wish_14
    global entity_14
    global dirty_14
    c = wish_14
    wish_14 = None
    dirty_14 = False
    if entity_14 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_14 = c


def visit_s_21():
    global wish_21
    global entity_21
    global dirty_21
    c = wish_21
    wish_21 = None
    dirty_21 = False
    if entity_21 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_21 = c


def vr_15():
    global wish_15
    global entity_15
    global growing_15
    global soil_15
    e = entity_15
    if growing_15:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_15 = c
        growing_15 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_15 = 1
    entity_15 = None


def ve_15():
    global wish_15
    global entity_15
    global growing_15
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_15:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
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
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_0 = c
        growing_0 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_0 = 1
    entity_0 = None


def ve_0():
    global wish_0
    global entity_0
    global growing_0
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_0:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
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
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_22 = c
        growing_22 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_22 = 1
    entity_22 = None


def ve_22():
    global wish_22
    global entity_22
    global growing_22
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_22:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_22 = 1
    entity_22 = None
    return False


def visit_s_6():
    global wish_6
    global entity_6
    global dirty_6
    c = wish_6
    wish_6 = None
    dirty_6 = False
    if entity_6 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_6 = c


def visit_s_7():
    global wish_7
    global entity_7
    global dirty_7
    c = wish_7
    wish_7 = None
    dirty_7 = False
    if entity_7 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_7 = c


def vr_23():
    global wish_23
    global entity_23
    global growing_23
    global soil_23
    e = entity_23
    if growing_23:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_23 = c
        growing_23 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_23 = 1
    entity_23 = None


def ve_23():
    global wish_23
    global entity_23
    global growing_23
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_23:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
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
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_1 = c
        growing_1 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_1 = 1
    entity_1 = None


def ve_1():
    global wish_1
    global entity_1
    global growing_1
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_1:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_1 = 1
    entity_1 = None
    return False


def visit_s_24():
    global wish_24
    global entity_24
    global dirty_24
    c = wish_24
    wish_24 = None
    dirty_24 = False
    if entity_24 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_24 = c


def vr_2():
    global wish_2
    global entity_2
    global growing_2
    global soil_2
    e = entity_2
    if growing_2:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_2 = c
        growing_2 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_2 = 1
    entity_2 = None


def ve_2():
    global wish_2
    global entity_2
    global growing_2
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_2:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_2 = 1
    entity_2 = None
    return False


def visit_s_3():
    global wish_3
    global entity_3
    global dirty_3
    c = wish_3
    wish_3 = None
    dirty_3 = False
    if entity_3 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_3 = c


def visit_s_19():
    global wish_19
    global entity_19
    global dirty_19
    c = wish_19
    wish_19 = None
    dirty_19 = False
    if entity_19 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_19 = c


def vr_18():
    global wish_18
    global entity_18
    global growing_18
    global soil_18
    e = entity_18
    if growing_18:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_18 = c
        growing_18 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_18 = 1
    entity_18 = None


def ve_18():
    global wish_18
    global entity_18
    global growing_18
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_18:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_18 = 1
    entity_18 = None
    return False


def visit_s_13():
    global wish_13
    global entity_13
    global dirty_13
    c = wish_13
    wish_13 = None
    dirty_13 = False
    if entity_13 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_13 = c


def visit_s_28():
    global wish_28
    global entity_28
    global dirty_28
    c = wish_28
    wish_28 = None
    dirty_28 = False
    if entity_28 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
    entity_28 = c


def vr_12():
    global wish_12
    global entity_12
    global growing_12
    global soil_12
    e = entity_12
    if growing_12:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_12 = c
        growing_12 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_12 = 1
    entity_12 = None


def ve_12():
    global wish_12
    global entity_12
    global growing_12
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_12:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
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
            if w < 0.90:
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
            if e and e != GRASS:
                harvest()
            plant(c)
        entity_11 = c
        growing_11 = 0
        return
    if e and e != GRASS:
        harvest()
    w = get_water()
    if w < 0.90:
        hydrate_ramp(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_11 = 1
    entity_11 = None


def ve_11():
    global wish_11
    global entity_11
    global growing_11
    if num_items(Items.Carrot) >= 2000000000:
        clear()
        return True
    if growing_11:
        if not can_harvest():
            w = get_water()
            if w < 0.90:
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
        if e != GRASS:
            harvest()
    w = get_water()
    if w < 0.75:
        hydrate_steady(w)
    plant(CARROT)
    while not decode[get_companion()]():
        harvest()
        plant(CARROT)
    growing_11 = 1
    entity_11 = None
    return False


def visit_s_27():
    global wish_27
    global entity_27
    global dirty_27
    c = wish_27
    wish_27 = None
    dirty_27 = False
    if entity_27 != GRASS:
        harvest()
    if c != GRASS:
        plant(c)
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


CARROT = Entities.Carrot


w_q = None
w_ck = None
w_plants = None
w_soil = None
w_comp = None
w_ready = None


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
    if sowing_outer:
        w_ready[at] = 0
    elif w_soil[at]:
        w_ready[at] = 0
    else:
        w_ready[at] = 99999


def take_q(at, other, kind):
    if other < 0:
        return other != -3
    if w_plants[other] == CARROT:
        next_site = other
        while next_site >= 0:
            if next_site == at:
                return False
            if w_plants[next_site] != CARROT:
                break
            next_site = w_comp[next_site]
    q = w_q[other]
    was_empty = not q
    q.append(at)
    if was_empty and w_plants[other] != CARROT:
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
    q_list = []
    for _ in range(32):
        q_list.append([])
    comp_kind = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
    growing_until = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    plants = [GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS, GRASS]
    soil = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    companion = [-3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3, -3]
    ready_at = [0, 0, 0, 0, 99999, 99999, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 99999, 0, 0, 0, 0, 0, 0, 0, 0, 99999, 0, 0]
    w_q = q_list
    w_ck = comp_kind
    w_plants = plants
    w_soil = soil
    w_comp = companion
    w_ready = ready_at
    cursor = 17
    for step in START_APPROACH:
        move(step)
    outer_live = 0
    outer_soil = 0
    outer_stopped = False
    finishing = False
    sowing_outer = True
    while True:
        if outer_stopped and not finishing:
            if not outer_live and not outer_soil:
                finishing = True
                for ci in CORE_LIST:
                    update_tile_ready(ci, False, True)
        if finishing:
            ready_handoff = True
            init_wish = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
            for ci in CORE_LIST:
                if plants[ci] == CARROT:
                    sp = companion[ci]
                    if sp >= 0:
                        ck = comp_kind[ci]
                        if plants[sp] != ck:
                            ready_handoff = False
                            break
                        if ORD_POS[sp] < ORD_POS[ci]:
                            if init_wish[sp] and init_wish[sp] != ck:
                                ready_handoff = False
                                break
                            init_wish[sp] = ck
            if ready_handoff:
                for step in WARM_PATHS[cursor][17]:
                    move(step)
                resume_sweep(plants, soil, init_wish)
                return
        near = WARM_NEAR[cursor]
        chosen = -1
        while True:
            now = get_time()
            if not outer_stopped and now >= 36:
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
                elif (WARM_CORE[at] and not finishing) or (not WARM_CORE[at] and sowing_outer):
                    if WARM_CORE[at]:
                        w = get_water()
                        if w < 0.90:
                            w = hydrate_ramp(w)
                            if w > 1.0:
                                w = 1.0
                    else:
                        w = 0
                    plant(CARROT)
                    sp2, k2 = decode_goal[get_companion()]
                    while not take_q(at, sp2, k2):
                        harvest()
                        plant(CARROT)
                        sp2, k2 = decode_goal[get_companion()]
                    plants[at] = CARROT
                    companion[at] = sp2
                    comp_kind[at] = k2
                    if not WARM_CORE[at]:
                        outer_live += 1
                    gu = get_time() + 6.0 / (1 + 4 * w)
                    growing_until[at] = gu
                    if sp2 < 0 or plants[sp2] == k2:
                        ready_at[at] = gu
                    else:
                        ready_at[at] = 99999
                else:
                    if not WARM_CORE[at] and soil[at]:
                        till()
                        soil[at] = False
                        outer_soil -= 1
                        plants[at] = GRASS
                    ready_at[at] = 99999
            else:
                if WARM_CORE[at]:
                    w = get_water()
                    if w < 0.90:
                        hydrate_ramp(w)
                gu = get_time() + 0.2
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
        elif (WARM_CORE[at] and not finishing) or (not WARM_CORE[at] and sowing_outer):
            if not soil[at]:
                till()
                soil[at] = True
                if not WARM_CORE[at]:
                    outer_soil += 1
            elif kind and kind != GRASS:
                harvest()
            if WARM_CORE[at]:
                w = get_water()
                if w < 0.90:
                    w = hydrate_ramp(w)
                    if w > 1.0:
                        w = 1.0
            else:
                w = 0
            plant(CARROT)
            sp2, k2 = decode_goal[get_companion()]
            while not take_q(at, sp2, k2):
                harvest()
                plant(CARROT)
                sp2, k2 = decode_goal[get_companion()]
            plants[at] = CARROT
            companion[at] = sp2
            comp_kind[at] = k2
            if not WARM_CORE[at]:
                outer_live += 1
            gu = get_time() + 6.0 / (1 + 4 * w)
            growing_until[at] = gu
            if sp2 < 0 or plants[sp2] == k2:
                ready_at[at] = gu
            else:
                ready_at[at] = 99999
        else:
            if not WARM_CORE[at] and soil[at]:
                if kind and kind != GRASS:
                    harvest()
                till()
                soil[at] = False
                outer_soil -= 1
                plants[at] = GRASS
            ready_at[at] = 99999


def resume_sweep(plants, soil, init_wish):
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
    global entity_26
    global wish_26
    global dirty_26
    global entity_25
    global wish_25
    global dirty_25
    global entity_9
    global wish_9
    global growing_9
    global soil_9
    global entity_8
    global wish_8
    global dirty_8
    global entity_31
    global wish_31
    global growing_31
    global soil_31
    global entity_30
    global wish_30
    global dirty_30
    global entity_14
    global wish_14
    global dirty_14
    global entity_21
    global wish_21
    global dirty_21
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
    global entity_6
    global wish_6
    global dirty_6
    global entity_7
    global wish_7
    global dirty_7
    global entity_23
    global wish_23
    global growing_23
    global soil_23
    global entity_1
    global wish_1
    global growing_1
    global soil_1
    global entity_24
    global wish_24
    global dirty_24
    global entity_2
    global wish_2
    global growing_2
    global soil_2
    global entity_3
    global wish_3
    global dirty_3
    global entity_19
    global wish_19
    global dirty_19
    global entity_18
    global wish_18
    global growing_18
    global soil_18
    global entity_13
    global wish_13
    global dirty_13
    global entity_28
    global wish_28
    global dirty_28
    global entity_12
    global wish_12
    global growing_12
    global soil_12
    global entity_11
    global wish_11
    global growing_11
    global soil_11
    global entity_27
    global wish_27
    global dirty_27
    wish_17 = init_wish[17]
    soil_17 = soil[17]
    if plants[17] == CARROT:
        growing_17 = 1
        entity_17 = None
    else:
        growing_17 = 0
        entity_17 = plants[17]
    wish_16 = init_wish[16]
    soil_16 = soil[16]
    if plants[16] == CARROT:
        growing_16 = 1
        entity_16 = None
    else:
        growing_16 = 0
        entity_16 = plants[16]
    wish_10 = init_wish[10]
    soil_10 = soil[10]
    if plants[10] == CARROT:
        growing_10 = 1
        entity_10 = None
    else:
        growing_10 = 0
        entity_10 = plants[10]
    wish_26 = init_wish[26]
    entity_26 = plants[26]
    dirty_26 = False
    wish_25 = init_wish[25]
    entity_25 = plants[25]
    dirty_25 = False
    wish_9 = init_wish[9]
    soil_9 = soil[9]
    if plants[9] == CARROT:
        growing_9 = 1
        entity_9 = None
    else:
        growing_9 = 0
        entity_9 = plants[9]
    wish_8 = init_wish[8]
    entity_8 = plants[8]
    dirty_8 = False
    wish_31 = init_wish[31]
    soil_31 = soil[31]
    if plants[31] == CARROT:
        growing_31 = 1
        entity_31 = None
    else:
        growing_31 = 0
        entity_31 = plants[31]
    wish_30 = init_wish[30]
    entity_30 = plants[30]
    dirty_30 = False
    wish_14 = init_wish[14]
    entity_14 = plants[14]
    dirty_14 = False
    wish_21 = init_wish[21]
    entity_21 = plants[21]
    dirty_21 = False
    wish_15 = init_wish[15]
    soil_15 = soil[15]
    if plants[15] == CARROT:
        growing_15 = 1
        entity_15 = None
    else:
        growing_15 = 0
        entity_15 = plants[15]
    wish_0 = init_wish[0]
    soil_0 = soil[0]
    if plants[0] == CARROT:
        growing_0 = 1
        entity_0 = None
    else:
        growing_0 = 0
        entity_0 = plants[0]
    wish_22 = init_wish[22]
    soil_22 = soil[22]
    if plants[22] == CARROT:
        growing_22 = 1
        entity_22 = None
    else:
        growing_22 = 0
        entity_22 = plants[22]
    wish_6 = init_wish[6]
    entity_6 = plants[6]
    dirty_6 = False
    wish_7 = init_wish[7]
    entity_7 = plants[7]
    dirty_7 = False
    wish_23 = init_wish[23]
    soil_23 = soil[23]
    if plants[23] == CARROT:
        growing_23 = 1
        entity_23 = None
    else:
        growing_23 = 0
        entity_23 = plants[23]
    wish_1 = init_wish[1]
    soil_1 = soil[1]
    if plants[1] == CARROT:
        growing_1 = 1
        entity_1 = None
    else:
        growing_1 = 0
        entity_1 = plants[1]
    wish_24 = init_wish[24]
    entity_24 = plants[24]
    dirty_24 = False
    wish_2 = init_wish[2]
    soil_2 = soil[2]
    if plants[2] == CARROT:
        growing_2 = 1
        entity_2 = None
    else:
        growing_2 = 0
        entity_2 = plants[2]
    wish_3 = init_wish[3]
    entity_3 = plants[3]
    dirty_3 = False
    wish_19 = init_wish[19]
    entity_19 = plants[19]
    dirty_19 = False
    wish_18 = init_wish[18]
    soil_18 = soil[18]
    if plants[18] == CARROT:
        growing_18 = 1
        entity_18 = None
    else:
        growing_18 = 0
        entity_18 = plants[18]
    wish_13 = init_wish[13]
    entity_13 = plants[13]
    dirty_13 = False
    wish_28 = init_wish[28]
    entity_28 = plants[28]
    dirty_28 = False
    wish_12 = init_wish[12]
    soil_12 = soil[12]
    if plants[12] == CARROT:
        growing_12 = 1
        entity_12 = None
    else:
        growing_12 = 0
        entity_12 = plants[12]
    wish_11 = init_wish[11]
    soil_11 = soil[11]
    if plants[11] == CARROT:
        growing_11 = 1
        entity_11 = None
    else:
        growing_11 = 0
        entity_11 = plants[11]
    wish_27 = init_wish[27]
    entity_27 = plants[27]
    dirty_27 = False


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
    (0, 1, 15, 16, 22, 2, 6, 10, 14, 17, 21, 23, 31, 3, 7, 9, 11, 18, 24, 26, 30, 8, 12, 19, 25, 27, 13, 28),
    (1, 0, 2, 17, 23, 3, 7, 11, 15, 16, 18, 22, 24, 6, 10, 12, 14, 19, 21, 27, 31, 9, 13, 26, 28, 30, 8, 25),
    (2, 1, 3, 18, 24, 0, 12, 17, 19, 23, 7, 11, 13, 15, 16, 22, 28, 6, 10, 14, 21, 27, 31, 9, 26, 30, 8, 25),
    (3, 2, 19, 1, 13, 18, 24, 0, 12, 17, 23, 7, 11, 15, 16, 22, 28, 6, 10, 14, 21, 27, 31, 9, 26, 30, 8, 25),
    (26, 10, 25, 27, 9, 11, 16, 28, 0, 8, 12, 17, 31, 1, 13, 15, 18, 22, 30, 2, 6, 14, 19, 21, 23, 3, 7, 24),
    (6, 21, 7, 15, 22, 0, 14, 23, 31, 1, 9, 16, 24, 30, 2, 8, 10, 17, 25, 3, 11, 18, 26, 12, 19, 27, 13, 28),
    (6, 7, 22, 0, 21, 23, 1, 15, 16, 24, 2, 10, 14, 17, 31, 3, 9, 11, 18, 26, 30, 8, 12, 19, 25, 27, 13, 28),
    (7, 6, 23, 1, 22, 24, 0, 2, 17, 21, 3, 11, 15, 16, 18, 10, 12, 14, 19, 27, 31, 9, 13, 26, 28, 30, 8, 25),
    (8, 9, 30, 10, 14, 25, 31, 11, 15, 16, 26, 0, 12, 17, 21, 27, 1, 13, 18, 22, 28, 2, 6, 19, 23, 3, 7, 24),
    (9, 8, 10, 25, 31, 11, 15, 16, 26, 30, 0, 12, 14, 17, 21, 27, 1, 13, 18, 22, 28, 2, 6, 19, 23, 3, 7, 24),
    (10, 9, 11, 16, 26, 0, 8, 12, 17, 25, 27, 31, 1, 13, 15, 18, 22, 28, 30, 2, 6, 14, 19, 21, 23, 3, 7, 24),
    (11, 10, 12, 17, 27, 1, 9, 13, 16, 18, 26, 28, 0, 2, 8, 19, 23, 25, 31, 3, 7, 15, 22, 24, 30, 6, 14, 21),
    (12, 11, 13, 18, 28, 2, 10, 17, 19, 27, 1, 3, 9, 16, 24, 26, 0, 8, 23, 25, 31, 7, 15, 22, 30, 6, 14, 21),
    (13, 12, 19, 3, 11, 18, 28, 2, 10, 17, 27, 1, 9, 16, 24, 26, 0, 8, 23, 25, 31, 7, 15, 22, 30, 6, 14, 21),
    (14, 15, 30, 0, 8, 21, 31, 1, 9, 16, 22, 2, 6, 10, 17, 23, 25, 3, 7, 11, 18, 24, 26, 12, 19, 27, 13, 28),
    (15, 0, 14, 21, 31, 1, 9, 16, 22, 30, 2, 6, 8, 10, 17, 23, 25, 3, 7, 11, 18, 24, 26, 12, 19, 27, 13, 28),
    (16, 0, 10, 17, 31, 1, 9, 11, 15, 18, 22, 26, 30, 2, 6, 8, 12, 14, 19, 21, 23, 25, 27, 3, 7, 13, 24, 28),
    (17, 1, 11, 16, 18, 0, 2, 10, 12, 19, 23, 27, 31, 3, 7, 9, 13, 15, 22, 24, 26, 28, 30, 6, 8, 14, 21, 25),
    (18, 2, 12, 17, 19, 1, 3, 11, 13, 16, 24, 28, 0, 10, 23, 27, 31, 7, 9, 15, 22, 26, 30, 6, 8, 14, 21, 25),
    (19, 3, 13, 18, 2, 12, 17, 1, 11, 16, 24, 28, 0, 10, 23, 27, 31, 7, 9, 15, 22, 26, 30, 6, 8, 14, 21, 25),
    (14, 21, 15, 22, 30, 0, 6, 8, 23, 31, 1, 7, 9, 16, 24, 2, 10, 17, 25, 3, 11, 18, 26, 12, 19, 27, 13, 28),
    (21, 15, 22, 0, 6, 14, 23, 31, 1, 7, 9, 16, 24, 30, 2, 8, 10, 17, 25, 3, 11, 18, 26, 12, 19, 27, 13, 28),
    (22, 0, 6, 21, 23, 1, 7, 15, 16, 24, 2, 10, 14, 17, 31, 3, 9, 11, 18, 26, 30, 8, 12, 19, 25, 27, 13, 28),
    (23, 1, 7, 22, 24, 0, 2, 6, 17, 21, 3, 11, 15, 16, 18, 10, 12, 14, 19, 27, 31, 9, 13, 26, 28, 30, 8, 25),
    (24, 2, 23, 1, 3, 7, 18, 22, 0, 6, 12, 17, 19, 21, 11, 13, 15, 16, 28, 10, 14, 27, 31, 9, 26, 30, 8, 25),
    (25, 9, 26, 8, 10, 27, 31, 11, 15, 16, 28, 30, 0, 12, 14, 17, 21, 1, 13, 18, 22, 2, 6, 19, 23, 3, 7, 24),
    (26, 10, 25, 27, 9, 11, 16, 28, 0, 8, 12, 17, 31, 1, 13, 15, 18, 22, 30, 2, 6, 14, 19, 21, 23, 3, 7, 24),
    (27, 11, 26, 28, 10, 12, 17, 25, 1, 9, 13, 16, 18, 0, 2, 8, 19, 23, 31, 3, 7, 15, 22, 24, 30, 6, 14, 21),
    (28, 12, 27, 11, 13, 18, 26, 2, 10, 17, 19, 25, 1, 3, 9, 16, 24, 0, 8, 23, 31, 7, 15, 22, 30, 6, 14, 21),
    (30, 8, 14, 31, 9, 15, 16, 0, 10, 17, 21, 25, 1, 11, 18, 22, 26, 2, 6, 12, 19, 23, 27, 3, 7, 13, 24, 28),
    (30, 8, 14, 31, 9, 15, 16, 0, 10, 17, 21, 25, 1, 11, 18, 22, 26, 2, 6, 12, 19, 23, 27, 3, 7, 13, 24, 28),
    (31, 9, 15, 16, 30, 0, 8, 10, 14, 17, 21, 25, 1, 11, 18, 22, 26, 2, 6, 12, 19, 23, 27, 3, 7, 13, 24, 28),
)
WARM_CORE = (True, True, True, False, False, False, False, False, False, True, True, True, True, False, False, True, True, True, True, False, False, False, True, True, False, False, False, False, False, False, False, True)
CORE_LIST = (17, 16, 10, 9, 31, 15, 0, 22, 23, 1, 2, 18, 12, 11)
OUTER_LIST = (26, 25, 8, 30, 14, 21, 6, 7, 24, 3, 19, 13, 28, 27)
ORD_POS = (12, 17, 19, 20, 99, 99, 14, 15, 6, 5, 2, 26, 25, 23, 9, 11, 1, 0, 22, 21, 99, 10, 13, 16, 18, 4, 3, 27, 24, 99, 8, 7)
START_APPROACH = (East, North, )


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
