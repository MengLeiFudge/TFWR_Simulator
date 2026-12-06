from __builtins__ import *
# 完整轮时间：4:12.347（原版游戏随机 29/29 轮，自适应 95% CI ±1.655 秒，实机待验证）。
# 生成自：leaderboard/research/lb_wood_single/wood_single_gen.py + leaderboard/research/lb_wood_single/lb_wood_single.py
# 生成配置：leaderboard/research/lb_wood_single/lb_wood_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 实体码：1 草，2 灌木，3 胡萝卜。生产树由 growing 单独记录。


def lb_wood_single():
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global wish_10
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global blocked_23_3
    global wish_31
    global blocked_31_1
    global blocked_31_2
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global blocked_21_3
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global blocked_19_3
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global blocked_17_3
    global wish_16
    global blocked_16_1
    global blocked_16_2
    global wish_40
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global wish_42
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global wish_44
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global blocked_55_3
    global wish_63
    global blocked_63_1
    global blocked_63_2
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global blocked_53_3
    global wish_52
    global blocked_52_1
    global blocked_52_2
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global blocked_51_3
    global wish_50
    global blocked_50_1
    global blocked_50_2
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global blocked_49_3
    global wish_48
    global blocked_48_1
    global blocked_48_2
    global wet_due_0
    global wet_due_2
    global wet_due_4
    global wet_due_6
    global wet_due_9
    global wet_due_11
    global wet_due_13
    global wet_due_15
    global wet_due_16
    global wet_due_18
    global wet_due_20
    global wet_due_22
    global wet_due_25
    global wet_due_27
    global wet_due_29
    global wet_due_31
    global wet_due_32
    global wet_due_34
    global wet_due_36
    global wet_due_38
    global wet_due_41
    global wet_due_43
    global wet_due_45
    global wet_due_47
    global wet_due_48
    global wet_due_50
    global wet_due_52
    global wet_due_54
    global wet_due_57
    global wet_due_59
    global wet_due_61
    global wet_due_63
    global c_hay
    global c_wood
    global finish_sweep
    cost = get_cost(Entities.Carrot)
    c_hay = cost[Items.Hay]
    c_wood = cost[Items.Wood]
    lap = 0
    finish_sweep = False
    while True:
        if lap == 20:
            wet_due_0 = True
            wet_due_2 = True
            wet_due_4 = True
            wet_due_6 = True
            wet_due_9 = True
            wet_due_11 = True
            wet_due_13 = True
            wet_due_15 = True
            wet_due_16 = True
            wet_due_18 = True
            wet_due_20 = True
            wet_due_22 = True
            wet_due_25 = True
            wet_due_27 = True
            wet_due_29 = True
            wet_due_31 = True
            wet_due_32 = True
            wet_due_34 = True
            wet_due_36 = True
            wet_due_38 = True
            wet_due_41 = True
            wet_due_43 = True
            wet_due_45 = True
            wet_due_47 = True
            wet_due_48 = True
            wet_due_50 = True
            wet_due_52 = True
            wet_due_54 = True
            wet_due_57 = True
            wet_due_59 = True
            wet_due_61 = True
            wet_due_63 = True
        lap += 1
        plan_finish()
        if visit_0():
            return
        if (not wish_8 or wish_8 == entity_8) and wish_9 and wish_9 == entity_9 and not growing_9:
            wish_9 = 0
            blocked_9_1 = False
            blocked_9_2 = False
            wish_8 = 0
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            move(North)
        else:
            move(East)
            visit_8()
            move(North)
            if visit_9():
                return
            move(West)
        visit_1()
        move(North)
        if visit_2():
            return
        if (not wish_10 or wish_10 == entity_10) and wish_11 and wish_11 == entity_11 and not growing_11:
            wish_11 = 0
            blocked_11_1 = False
            blocked_11_2 = False
            wish_10 = 0
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            move(North)
        else:
            move(East)
            visit_10()
            move(North)
            if visit_11():
                return
            move(West)
        visit_3()
        move(North)
        if visit_4():
            return
        if (not wish_12 or wish_12 == entity_12) and wish_13 and wish_13 == entity_13 and not growing_13:
            wish_13 = 0
            blocked_13_1 = False
            blocked_13_2 = False
            wish_12 = 0
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            move(North)
        else:
            move(East)
            visit_12()
            move(North)
            if visit_13():
                return
            move(West)
        visit_5()
        move(North)
        if visit_6():
            return
        if (not wish_7 or wish_7 == entity_7) and wish_15 and wish_15 == entity_15 and not growing_15:
            wish_15 = 0
            blocked_15_1 = False
            blocked_15_2 = False
            wish_7 = 0
            blocked_7_1 = False
            blocked_7_2 = False
            blocked_7_3 = False
            move(East)
        else:
            move(North)
            visit_7()
            move(East)
            if visit_15():
                return
            move(South)
        visit_14()
        move(East)
        if visit_22():
            return
        if (not wish_23 or wish_23 == entity_23) and wish_31 and wish_31 == entity_31 and not growing_31:
            wish_31 = 0
            blocked_31_1 = False
            blocked_31_2 = False
            wish_23 = 0
            blocked_23_1 = False
            blocked_23_2 = False
            blocked_23_3 = False
            move(East)
        else:
            move(North)
            visit_23()
            move(East)
            if visit_31():
                return
            move(South)
        visit_30()
        move(South)
        if visit_29():
            return
        if (not wish_21 or wish_21 == entity_21) and wish_20 and wish_20 == entity_20 and not growing_20:
            wish_20 = 0
            blocked_20_1 = False
            blocked_20_2 = False
            wish_21 = 0
            blocked_21_1 = False
            blocked_21_2 = False
            blocked_21_3 = False
            move(South)
        else:
            move(West)
            visit_21()
            move(South)
            if visit_20():
                return
            move(East)
        visit_28()
        move(South)
        if num_items(Items.Wood) >= 493500000:
            plan_finish()
        if visit_27():
            return
        if (not wish_19 or wish_19 == entity_19) and wish_18 and wish_18 == entity_18 and not growing_18:
            wish_18 = 0
            blocked_18_1 = False
            blocked_18_2 = False
            wish_19 = 0
            blocked_19_1 = False
            blocked_19_2 = False
            blocked_19_3 = False
            move(South)
        else:
            move(West)
            visit_19()
            move(South)
            if visit_18():
                return
            move(East)
        visit_26()
        move(South)
        if visit_25():
            return
        if (not wish_17 or wish_17 == entity_17) and wish_16 and wish_16 == entity_16 and not growing_16:
            wish_16 = 0
            blocked_16_1 = False
            blocked_16_2 = False
            wish_17 = 0
            blocked_17_1 = False
            blocked_17_2 = False
            blocked_17_3 = False
            move(South)
        else:
            move(West)
            visit_17()
            move(South)
            if visit_16():
                return
            move(East)
        visit_24()
        move(East)
        if visit_32():
            return
        if (not wish_40 or wish_40 == entity_40) and wish_41 and wish_41 == entity_41 and not growing_41:
            wish_41 = 0
            blocked_41_1 = False
            blocked_41_2 = False
            wish_40 = 0
            blocked_40_1 = False
            blocked_40_2 = False
            blocked_40_3 = False
            move(North)
        else:
            move(East)
            visit_40()
            move(North)
            if visit_41():
                return
            move(West)
        visit_33()
        move(North)
        if visit_34():
            return
        if (not wish_42 or wish_42 == entity_42) and wish_43 and wish_43 == entity_43 and not growing_43:
            wish_43 = 0
            blocked_43_1 = False
            blocked_43_2 = False
            wish_42 = 0
            blocked_42_1 = False
            blocked_42_2 = False
            blocked_42_3 = False
            move(North)
        else:
            move(East)
            visit_42()
            move(North)
            if visit_43():
                return
            move(West)
        visit_35()
        move(North)
        if visit_36():
            return
        if (not wish_44 or wish_44 == entity_44) and wish_45 and wish_45 == entity_45 and not growing_45:
            wish_45 = 0
            blocked_45_1 = False
            blocked_45_2 = False
            wish_44 = 0
            blocked_44_1 = False
            blocked_44_2 = False
            blocked_44_3 = False
            move(North)
        else:
            move(East)
            visit_44()
            move(North)
            if visit_45():
                return
            move(West)
        visit_37()
        move(North)
        if visit_38():
            return
        if (not wish_39 or wish_39 == entity_39) and wish_47 and wish_47 == entity_47 and not growing_47:
            wish_47 = 0
            blocked_47_1 = False
            blocked_47_2 = False
            wish_39 = 0
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            move(East)
        else:
            move(North)
            visit_39()
            move(East)
            if visit_47():
                return
            move(South)
        visit_46()
        move(East)
        if num_items(Items.Wood) >= 493500000:
            plan_finish()
        if visit_54():
            return
        if (not wish_55 or wish_55 == entity_55) and wish_63 and wish_63 == entity_63 and not growing_63:
            wish_63 = 0
            blocked_63_1 = False
            blocked_63_2 = False
            wish_55 = 0
            blocked_55_1 = False
            blocked_55_2 = False
            blocked_55_3 = False
            move(East)
        else:
            move(North)
            visit_55()
            move(East)
            if visit_63():
                return
            move(South)
        visit_62()
        move(South)
        if visit_61():
            return
        if (not wish_53 or wish_53 == entity_53) and wish_52 and wish_52 == entity_52 and not growing_52:
            wish_52 = 0
            blocked_52_1 = False
            blocked_52_2 = False
            wish_53 = 0
            blocked_53_1 = False
            blocked_53_2 = False
            blocked_53_3 = False
            move(South)
        else:
            move(West)
            visit_53()
            move(South)
            if visit_52():
                return
            move(East)
        visit_60()
        move(South)
        if visit_59():
            return
        if (not wish_51 or wish_51 == entity_51) and wish_50 and wish_50 == entity_50 and not growing_50:
            wish_50 = 0
            blocked_50_1 = False
            blocked_50_2 = False
            wish_51 = 0
            blocked_51_1 = False
            blocked_51_2 = False
            blocked_51_3 = False
            move(South)
        else:
            move(West)
            visit_51()
            move(South)
            if visit_50():
                return
            move(East)
        visit_58()
        move(South)
        if visit_57():
            return
        if (not wish_49 or wish_49 == entity_49) and wish_48 and wish_48 == entity_48 and not growing_48:
            wish_48 = 0
            blocked_48_1 = False
            blocked_48_2 = False
            wish_49 = 0
            blocked_49_1 = False
            blocked_49_2 = False
            blocked_49_3 = False
            move(South)
        else:
            move(West)
            visit_49()
            move(South)
            if visit_48():
                return
            move(East)
        visit_56()
        move(East)


def plan_finish():
    global finish_sweep
    wood = num_items(Items.Wood)
    if wood < 493500000:
        return
    live = 0
    if growing_0:
        live += 1
    if growing_2:
        live += 1
    if growing_4:
        live += 1
    if growing_6:
        live += 1
    if growing_9:
        live += 1
    if growing_11:
        live += 1
    if growing_13:
        live += 1
    if growing_15:
        live += 1
    if growing_16:
        live += 1
    if growing_18:
        live += 1
    if growing_20:
        live += 1
    if growing_22:
        live += 1
    if growing_25:
        live += 1
    if growing_27:
        live += 1
    if growing_29:
        live += 1
    if growing_31:
        live += 1
    if growing_32:
        live += 1
    if growing_34:
        live += 1
    if growing_36:
        live += 1
    if growing_38:
        live += 1
    if growing_41:
        live += 1
    if growing_43:
        live += 1
    if growing_45:
        live += 1
    if growing_47:
        live += 1
    if growing_48:
        live += 1
    if growing_50:
        live += 1
    if growing_52:
        live += 1
    if growing_54:
        live += 1
    if growing_57:
        live += 1
    if growing_59:
        live += 1
    if growing_61:
        live += 1
    if growing_63:
        live += 1
    finish_sweep = wood + live * 409600 >= 500409600


def visit_0():
    global entity_0
    global wish_0
    global blocked_0_1
    global blocked_0_2
    global growing_0
    global wet_due_0
    c = wish_0
    e = entity_0
    if growing_0:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_0 = 0
        blocked_0_1 = False
        blocked_0_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_0 = c
        growing_0 = False
        return False
    if finish_sweep:
        growing_0 = False
        entity_0 = e
        return False
    if wet_due_0:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_0 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_0 = 1
    growing_0 = True
    return False


def visit_1():
    global entity_1
    global wish_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global soil_1
    c = wish_1
    if c:
        wish_1 = 0
        blocked_1_1 = False
        blocked_1_2 = False
        blocked_1_3 = False
        e = entity_1
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_1:
                    till()
                    soil_1 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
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
                plant(Entities.Bush)
        entity_1 = c


def visit_2():
    global entity_2
    global wish_2
    global blocked_2_1
    global blocked_2_2
    global growing_2
    global wet_due_2
    c = wish_2
    e = entity_2
    if growing_2:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_2 = 0
        blocked_2_1 = False
        blocked_2_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_2 = c
        growing_2 = False
        return False
    if finish_sweep:
        growing_2 = False
        entity_2 = e
        return False
    if wet_due_2:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_2 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_2 = 1
    growing_2 = True
    return False


def visit_3():
    global entity_3
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global soil_3
    c = wish_3
    if c:
        wish_3 = 0
        blocked_3_1 = False
        blocked_3_2 = False
        blocked_3_3 = False
        e = entity_3
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_3:
                    till()
                    soil_3 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_3 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_3:
            till()
            soil_3 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_3 = c


def visit_4():
    global entity_4
    global wish_4
    global blocked_4_1
    global blocked_4_2
    global growing_4
    global wet_due_4
    c = wish_4
    e = entity_4
    if growing_4:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_4 = 0
        blocked_4_1 = False
        blocked_4_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_4 = c
        growing_4 = False
        return False
    if finish_sweep:
        growing_4 = False
        entity_4 = e
        return False
    if wet_due_4:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_4 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_4 = 1
    growing_4 = True
    return False


def visit_5():
    global entity_5
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global soil_5
    c = wish_5
    if c:
        wish_5 = 0
        blocked_5_1 = False
        blocked_5_2 = False
        blocked_5_3 = False
        e = entity_5
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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
    global entity_6
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global growing_6
    global wet_due_6
    c = wish_6
    e = entity_6
    if growing_6:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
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
        growing_6 = False
        return False
    if finish_sweep:
        growing_6 = False
        entity_6 = e
        return False
    if wet_due_6:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_6 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_6 = 1
    growing_6 = True
    return False


def visit_7():
    global entity_7
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global soil_7
    c = wish_7
    if c:
        wish_7 = 0
        blocked_7_1 = False
        blocked_7_2 = False
        blocked_7_3 = False
        e = entity_7
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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
    global entity_8
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global soil_8
    c = wish_8
    if c:
        wish_8 = 0
        blocked_8_1 = False
        blocked_8_2 = False
        blocked_8_3 = False
        e = entity_8
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_8:
                    till()
                    soil_8 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_8 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_8:
            till()
            soil_8 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_8 = c


def visit_9():
    global entity_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global growing_9
    global wet_due_9
    c = wish_9
    e = entity_9
    if growing_9:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_9 = 0
        blocked_9_1 = False
        blocked_9_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_9 = c
        growing_9 = False
        return False
    if finish_sweep:
        growing_9 = False
        entity_9 = e
        return False
    if wet_due_9:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_9 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_9 = 1
    growing_9 = True
    return False


def visit_10():
    global entity_10
    global wish_10
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global soil_10
    c = wish_10
    if c:
        wish_10 = 0
        blocked_10_1 = False
        blocked_10_2 = False
        blocked_10_3 = False
        e = entity_10
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_10:
                    till()
                    soil_10 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_10 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_10:
            till()
            soil_10 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_10 = c


def visit_11():
    global entity_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global growing_11
    global wet_due_11
    c = wish_11
    e = entity_11
    if growing_11:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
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
        growing_11 = False
        return False
    if finish_sweep:
        growing_11 = False
        entity_11 = e
        return False
    if wet_due_11:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_11 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_11 = 1
    growing_11 = True
    return False


def visit_12():
    global entity_12
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global soil_12
    c = wish_12
    if c:
        wish_12 = 0
        blocked_12_1 = False
        blocked_12_2 = False
        blocked_12_3 = False
        e = entity_12
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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
    global entity_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global growing_13
    global wet_due_13
    c = wish_13
    e = entity_13
    if growing_13:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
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
        growing_13 = False
        return False
    if finish_sweep:
        growing_13 = False
        entity_13 = e
        return False
    if wet_due_13:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_13 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_13 = 1
    growing_13 = True
    return False


def visit_14():
    global entity_14
    global wish_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global soil_14
    c = wish_14
    if c:
        wish_14 = 0
        blocked_14_1 = False
        blocked_14_2 = False
        blocked_14_3 = False
        e = entity_14
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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
    global entity_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global growing_15
    global wet_due_15
    c = wish_15
    e = entity_15
    if growing_15:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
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
        growing_15 = False
        return False
    if finish_sweep:
        growing_15 = False
        entity_15 = e
        return False
    if wet_due_15:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_15 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_15 = 1
    growing_15 = True
    return False


def visit_16():
    global entity_16
    global wish_16
    global blocked_16_1
    global blocked_16_2
    global growing_16
    global wet_due_16
    c = wish_16
    e = entity_16
    if growing_16:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_16 = 0
        blocked_16_1 = False
        blocked_16_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_16 = c
        growing_16 = False
        return False
    if finish_sweep:
        growing_16 = False
        entity_16 = e
        return False
    if wet_due_16:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_16 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_16 = 1
    growing_16 = True
    return False


def visit_17():
    global entity_17
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global blocked_17_3
    global soil_17
    c = wish_17
    if c:
        wish_17 = 0
        blocked_17_1 = False
        blocked_17_2 = False
        blocked_17_3 = False
        e = entity_17
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_17:
                    till()
                    soil_17 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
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
                plant(Entities.Bush)
        entity_17 = c


def visit_18():
    global entity_18
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global growing_18
    global wet_due_18
    c = wish_18
    e = entity_18
    if growing_18:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_18 = 0
        blocked_18_1 = False
        blocked_18_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_18 = c
        growing_18 = False
        return False
    if finish_sweep:
        growing_18 = False
        entity_18 = e
        return False
    if wet_due_18:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_18 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_18 = 1
    growing_18 = True
    return False


def visit_19():
    global entity_19
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global blocked_19_3
    global soil_19
    c = wish_19
    if c:
        wish_19 = 0
        blocked_19_1 = False
        blocked_19_2 = False
        blocked_19_3 = False
        e = entity_19
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_19:
                    till()
                    soil_19 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_19 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_19:
            till()
            soil_19 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_19 = c


def visit_20():
    global entity_20
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global growing_20
    global wet_due_20
    c = wish_20
    e = entity_20
    if growing_20:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_20 = 0
        blocked_20_1 = False
        blocked_20_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_20 = c
        growing_20 = False
        return False
    if finish_sweep:
        growing_20 = False
        entity_20 = e
        return False
    if wet_due_20:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_20 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_20 = 1
    growing_20 = True
    return False


def visit_21():
    global entity_21
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global blocked_21_3
    global soil_21
    c = wish_21
    if c:
        wish_21 = 0
        blocked_21_1 = False
        blocked_21_2 = False
        blocked_21_3 = False
        e = entity_21
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_21:
                    till()
                    soil_21 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_21 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_21:
            till()
            soil_21 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_21 = c


def visit_22():
    global entity_22
    global wish_22
    global blocked_22_1
    global blocked_22_2
    global growing_22
    global wet_due_22
    c = wish_22
    e = entity_22
    if growing_22:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_22 = 0
        blocked_22_1 = False
        blocked_22_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_22 = c
        growing_22 = False
        return False
    if finish_sweep:
        growing_22 = False
        entity_22 = e
        return False
    if wet_due_22:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_22 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_22 = 1
    growing_22 = True
    return False


def visit_23():
    global entity_23
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global blocked_23_3
    global soil_23
    c = wish_23
    if c:
        wish_23 = 0
        blocked_23_1 = False
        blocked_23_2 = False
        blocked_23_3 = False
        e = entity_23
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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
    global entity_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    global soil_24
    c = wish_24
    if c:
        wish_24 = 0
        blocked_24_1 = False
        blocked_24_2 = False
        blocked_24_3 = False
        e = entity_24
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_24:
                    till()
                    soil_24 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_24 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_24:
            till()
            soil_24 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_24 = c


def visit_25():
    global entity_25
    global wish_25
    global blocked_25_1
    global blocked_25_2
    global growing_25
    global wet_due_25
    c = wish_25
    e = entity_25
    if growing_25:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_25 = 0
        blocked_25_1 = False
        blocked_25_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_25 = c
        growing_25 = False
        return False
    if finish_sweep:
        growing_25 = False
        entity_25 = e
        return False
    if wet_due_25:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_25 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_25 = 1
    growing_25 = True
    return False


def visit_26():
    global entity_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global blocked_26_3
    global soil_26
    c = wish_26
    if c:
        wish_26 = 0
        blocked_26_1 = False
        blocked_26_2 = False
        blocked_26_3 = False
        e = entity_26
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_26:
                    till()
                    soil_26 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_26 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_26:
            till()
            soil_26 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_26 = c


def visit_27():
    global entity_27
    global wish_27
    global blocked_27_1
    global blocked_27_2
    global growing_27
    global wet_due_27
    c = wish_27
    e = entity_27
    if growing_27:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_27 = 0
        blocked_27_1 = False
        blocked_27_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_27 = c
        growing_27 = False
        return False
    if finish_sweep:
        growing_27 = False
        entity_27 = e
        return False
    if wet_due_27:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_27 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_27 = 1
    growing_27 = True
    return False


def visit_28():
    global entity_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global blocked_28_3
    global soil_28
    c = wish_28
    if c:
        wish_28 = 0
        blocked_28_1 = False
        blocked_28_2 = False
        blocked_28_3 = False
        e = entity_28
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_28:
                    till()
                    soil_28 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_28 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_28:
            till()
            soil_28 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_28 = c


def visit_29():
    global entity_29
    global wish_29
    global blocked_29_1
    global blocked_29_2
    global growing_29
    global wet_due_29
    c = wish_29
    e = entity_29
    if growing_29:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_29 = 0
        blocked_29_1 = False
        blocked_29_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_29 = c
        growing_29 = False
        return False
    if finish_sweep:
        growing_29 = False
        entity_29 = e
        return False
    if wet_due_29:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_29 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_29 = 1
    growing_29 = True
    return False


def visit_30():
    global entity_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    global soil_30
    c = wish_30
    if c:
        wish_30 = 0
        blocked_30_1 = False
        blocked_30_2 = False
        blocked_30_3 = False
        e = entity_30
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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
    global entity_31
    global wish_31
    global blocked_31_1
    global blocked_31_2
    global growing_31
    global wet_due_31
    c = wish_31
    e = entity_31
    if growing_31:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_31 = 0
        blocked_31_1 = False
        blocked_31_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_31 = c
        growing_31 = False
        return False
    if finish_sweep:
        growing_31 = False
        entity_31 = e
        return False
    if wet_due_31:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_31 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_31 = 1
    growing_31 = True
    return False


def visit_32():
    global entity_32
    global wish_32
    global blocked_32_1
    global blocked_32_2
    global growing_32
    global wet_due_32
    c = wish_32
    e = entity_32
    if growing_32:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_32 = 0
        blocked_32_1 = False
        blocked_32_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_32 = c
        growing_32 = False
        return False
    if finish_sweep:
        growing_32 = False
        entity_32 = e
        return False
    if wet_due_32:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_32 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_32 = 1
    growing_32 = True
    return False


def visit_33():
    global entity_33
    global wish_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global soil_33
    c = wish_33
    if c:
        wish_33 = 0
        blocked_33_1 = False
        blocked_33_2 = False
        blocked_33_3 = False
        e = entity_33
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_33:
                    till()
                    soil_33 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_33 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_33:
            till()
            soil_33 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_33 = c


def visit_34():
    global entity_34
    global wish_34
    global blocked_34_1
    global blocked_34_2
    global growing_34
    global wet_due_34
    c = wish_34
    e = entity_34
    if growing_34:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_34 = 0
        blocked_34_1 = False
        blocked_34_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_34 = c
        growing_34 = False
        return False
    if finish_sweep:
        growing_34 = False
        entity_34 = e
        return False
    if wet_due_34:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_34 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_34 = 1
    growing_34 = True
    return False


def visit_35():
    global entity_35
    global wish_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global soil_35
    c = wish_35
    if c:
        wish_35 = 0
        blocked_35_1 = False
        blocked_35_2 = False
        blocked_35_3 = False
        e = entity_35
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_35:
                    till()
                    soil_35 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_35 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_35:
            till()
            soil_35 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_35 = c


def visit_36():
    global entity_36
    global wish_36
    global blocked_36_1
    global blocked_36_2
    global growing_36
    global wet_due_36
    c = wish_36
    e = entity_36
    if growing_36:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_36 = 0
        blocked_36_1 = False
        blocked_36_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_36 = c
        growing_36 = False
        return False
    if finish_sweep:
        growing_36 = False
        entity_36 = e
        return False
    if wet_due_36:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_36 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_36 = 1
    growing_36 = True
    return False


def visit_37():
    global entity_37
    global wish_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global soil_37
    c = wish_37
    if c:
        wish_37 = 0
        blocked_37_1 = False
        blocked_37_2 = False
        blocked_37_3 = False
        e = entity_37
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_37:
                    till()
                    soil_37 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_37 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_37:
            till()
            soil_37 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_37 = c


def visit_38():
    global entity_38
    global wish_38
    global blocked_38_1
    global blocked_38_2
    global growing_38
    global wet_due_38
    c = wish_38
    e = entity_38
    if growing_38:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_38 = 0
        blocked_38_1 = False
        blocked_38_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_38 = c
        growing_38 = False
        return False
    if finish_sweep:
        growing_38 = False
        entity_38 = e
        return False
    if wet_due_38:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_38 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_38 = 1
    growing_38 = True
    return False


def visit_39():
    global entity_39
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global soil_39
    c = wish_39
    if c:
        wish_39 = 0
        blocked_39_1 = False
        blocked_39_2 = False
        blocked_39_3 = False
        e = entity_39
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_39:
                    till()
                    soil_39 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_39 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_39:
            till()
            soil_39 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_39 = c


def visit_40():
    global entity_40
    global wish_40
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global soil_40
    c = wish_40
    if c:
        wish_40 = 0
        blocked_40_1 = False
        blocked_40_2 = False
        blocked_40_3 = False
        e = entity_40
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_40:
                    till()
                    soil_40 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_40 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_40:
            till()
            soil_40 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_40 = c


def visit_41():
    global entity_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global growing_41
    global wet_due_41
    c = wish_41
    e = entity_41
    if growing_41:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_41 = 0
        blocked_41_1 = False
        blocked_41_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_41 = c
        growing_41 = False
        return False
    if finish_sweep:
        growing_41 = False
        entity_41 = e
        return False
    if wet_due_41:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_41 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_41 = 1
    growing_41 = True
    return False


def visit_42():
    global entity_42
    global wish_42
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global soil_42
    c = wish_42
    if c:
        wish_42 = 0
        blocked_42_1 = False
        blocked_42_2 = False
        blocked_42_3 = False
        e = entity_42
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_42:
                    till()
                    soil_42 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_42 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_42:
            till()
            soil_42 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_42 = c


def visit_43():
    global entity_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global growing_43
    global wet_due_43
    c = wish_43
    e = entity_43
    if growing_43:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_43 = 0
        blocked_43_1 = False
        blocked_43_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_43 = c
        growing_43 = False
        return False
    if finish_sweep:
        growing_43 = False
        entity_43 = e
        return False
    if wet_due_43:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_43 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_43 = 1
    growing_43 = True
    return False


def visit_44():
    global entity_44
    global wish_44
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global soil_44
    c = wish_44
    if c:
        wish_44 = 0
        blocked_44_1 = False
        blocked_44_2 = False
        blocked_44_3 = False
        e = entity_44
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_44:
                    till()
                    soil_44 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_44 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_44:
            till()
            soil_44 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_44 = c


def visit_45():
    global entity_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global growing_45
    global wet_due_45
    c = wish_45
    e = entity_45
    if growing_45:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_45 = 0
        blocked_45_1 = False
        blocked_45_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_45 = c
        growing_45 = False
        return False
    if finish_sweep:
        growing_45 = False
        entity_45 = e
        return False
    if wet_due_45:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_45 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_45 = 1
    growing_45 = True
    return False


def visit_46():
    global entity_46
    global wish_46
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global soil_46
    c = wish_46
    if c:
        wish_46 = 0
        blocked_46_1 = False
        blocked_46_2 = False
        blocked_46_3 = False
        e = entity_46
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_46:
                    till()
                    soil_46 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_46 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_46:
            till()
            soil_46 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_46 = c


def visit_47():
    global entity_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global growing_47
    global wet_due_47
    c = wish_47
    e = entity_47
    if growing_47:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_47 = 0
        blocked_47_1 = False
        blocked_47_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_47 = c
        growing_47 = False
        return False
    if finish_sweep:
        growing_47 = False
        entity_47 = e
        return False
    if wet_due_47:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_47 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_47 = 1
    growing_47 = True
    return False


def visit_48():
    global entity_48
    global wish_48
    global blocked_48_1
    global blocked_48_2
    global growing_48
    global wet_due_48
    c = wish_48
    e = entity_48
    if growing_48:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_48 = 0
        blocked_48_1 = False
        blocked_48_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_48 = c
        growing_48 = False
        return False
    if finish_sweep:
        growing_48 = False
        entity_48 = e
        return False
    if wet_due_48:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_48 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_48 = 1
    growing_48 = True
    return False


def visit_49():
    global entity_49
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global blocked_49_3
    global soil_49
    c = wish_49
    if c:
        wish_49 = 0
        blocked_49_1 = False
        blocked_49_2 = False
        blocked_49_3 = False
        e = entity_49
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_49:
                    till()
                    soil_49 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_49 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_49:
            till()
            soil_49 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_49 = c


def visit_50():
    global entity_50
    global wish_50
    global blocked_50_1
    global blocked_50_2
    global growing_50
    global wet_due_50
    c = wish_50
    e = entity_50
    if growing_50:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_50 = 0
        blocked_50_1 = False
        blocked_50_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_50 = c
        growing_50 = False
        return False
    if finish_sweep:
        growing_50 = False
        entity_50 = e
        return False
    if wet_due_50:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_50 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_50 = 1
    growing_50 = True
    return False


def visit_51():
    global entity_51
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global blocked_51_3
    global soil_51
    c = wish_51
    if c:
        wish_51 = 0
        blocked_51_1 = False
        blocked_51_2 = False
        blocked_51_3 = False
        e = entity_51
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_51:
                    till()
                    soil_51 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_51 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_51:
            till()
            soil_51 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_51 = c


def visit_52():
    global entity_52
    global wish_52
    global blocked_52_1
    global blocked_52_2
    global growing_52
    global wet_due_52
    c = wish_52
    e = entity_52
    if growing_52:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_52 = 0
        blocked_52_1 = False
        blocked_52_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_52 = c
        growing_52 = False
        return False
    if finish_sweep:
        growing_52 = False
        entity_52 = e
        return False
    if wet_due_52:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_52 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_52 = 1
    growing_52 = True
    return False


def visit_53():
    global entity_53
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global blocked_53_3
    global soil_53
    c = wish_53
    if c:
        wish_53 = 0
        blocked_53_1 = False
        blocked_53_2 = False
        blocked_53_3 = False
        e = entity_53
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_53:
                    till()
                    soil_53 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_53 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_53:
            till()
            soil_53 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_53 = c


def visit_54():
    global entity_54
    global wish_54
    global blocked_54_1
    global blocked_54_2
    global growing_54
    global wet_due_54
    c = wish_54
    e = entity_54
    if growing_54:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_54 = 0
        blocked_54_1 = False
        blocked_54_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_54 = c
        growing_54 = False
        return False
    if finish_sweep:
        growing_54 = False
        entity_54 = e
        return False
    if wet_due_54:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_54 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_54 = 1
    growing_54 = True
    return False


def visit_55():
    global entity_55
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global blocked_55_3
    global soil_55
    c = wish_55
    if c:
        wish_55 = 0
        blocked_55_1 = False
        blocked_55_2 = False
        blocked_55_3 = False
        e = entity_55
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_55:
                    till()
                    soil_55 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_55 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_55:
            till()
            soil_55 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_55 = c


def visit_56():
    global entity_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    global soil_56
    c = wish_56
    if c:
        wish_56 = 0
        blocked_56_1 = False
        blocked_56_2 = False
        blocked_56_3 = False
        e = entity_56
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_56:
                    till()
                    soil_56 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_56 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_56:
            till()
            soil_56 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_56 = c


def visit_57():
    global entity_57
    global wish_57
    global blocked_57_1
    global blocked_57_2
    global growing_57
    global wet_due_57
    c = wish_57
    e = entity_57
    if growing_57:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_57 = 0
        blocked_57_1 = False
        blocked_57_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_57 = c
        growing_57 = False
        return False
    if finish_sweep:
        growing_57 = False
        entity_57 = e
        return False
    if wet_due_57:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_57 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_57 = 1
    growing_57 = True
    return False


def visit_58():
    global entity_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global blocked_58_3
    global soil_58
    c = wish_58
    if c:
        wish_58 = 0
        blocked_58_1 = False
        blocked_58_2 = False
        blocked_58_3 = False
        e = entity_58
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_58:
                    till()
                    soil_58 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_58 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_58:
            till()
            soil_58 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_58 = c


def visit_59():
    global entity_59
    global wish_59
    global blocked_59_1
    global blocked_59_2
    global growing_59
    global wet_due_59
    c = wish_59
    e = entity_59
    if growing_59:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_59 = 0
        blocked_59_1 = False
        blocked_59_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_59 = c
        growing_59 = False
        return False
    if finish_sweep:
        growing_59 = False
        entity_59 = e
        return False
    if wet_due_59:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_59 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_59 = 1
    growing_59 = True
    return False


def visit_60():
    global entity_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global blocked_60_3
    global soil_60
    c = wish_60
    if c:
        wish_60 = 0
        blocked_60_1 = False
        blocked_60_2 = False
        blocked_60_3 = False
        e = entity_60
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_60:
                    till()
                    soil_60 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_60 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_60:
            till()
            soil_60 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_60 = c


def visit_61():
    global entity_61
    global wish_61
    global blocked_61_1
    global blocked_61_2
    global growing_61
    global wet_due_61
    c = wish_61
    e = entity_61
    if growing_61:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_61 = 0
        blocked_61_1 = False
        blocked_61_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_61 = c
        growing_61 = False
        return False
    if finish_sweep:
        growing_61 = False
        entity_61 = e
        return False
    if wet_due_61:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_61 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_61 = 1
    growing_61 = True
    return False


def visit_62():
    global entity_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global blocked_62_3
    global soil_62
    c = wish_62
    if c:
        wish_62 = 0
        blocked_62_1 = False
        blocked_62_2 = False
        blocked_62_3 = False
        e = entity_62
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_62:
                    till()
                    soil_62 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_62 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_62:
            till()
            soil_62 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_62 = c


def visit_63():
    global entity_63
    global wish_63
    global blocked_63_1
    global blocked_63_2
    global growing_63
    global wet_due_63
    c = wish_63
    e = entity_63
    if growing_63:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_63 = 0
        blocked_63_1 = False
        blocked_63_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_63 = c
        growing_63 = False
        return False
    if finish_sweep:
        growing_63 = False
        entity_63 = e
        return False
    if wet_due_63:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due_63 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_63 = 1
    growing_63 = True
    return False


def reject_even_carrot():
    return True


def reject_0_1():
    global wish_0
    global blocked_0_1
    global blocked_0_2
    if blocked_0_1:
        return True
    wish_0 = 1
    blocked_0_2 = True
    return False


def reject_0_2():
    global wish_0
    global blocked_0_1
    global blocked_0_2
    if blocked_0_2:
        return True
    wish_0 = 2
    blocked_0_1 = True
    return False


def reject_1_1():
    global wish_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_1:
        return True
    wish_1 = 1
    blocked_1_2 = True
    blocked_1_3 = True
    return False


def reject_1_2():
    global wish_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_2:
        return True
    wish_1 = 2
    blocked_1_1 = True
    blocked_1_3 = True
    return False


def reject_1_3():
    global wish_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_3:
        return True
    wish_1 = 3
    blocked_1_1 = True
    blocked_1_2 = True
    return False


def reject_2_1():
    global wish_2
    global blocked_2_1
    global blocked_2_2
    if blocked_2_1:
        return True
    wish_2 = 1
    blocked_2_2 = True
    return False


def reject_2_2():
    global wish_2
    global blocked_2_1
    global blocked_2_2
    if blocked_2_2:
        return True
    wish_2 = 2
    blocked_2_1 = True
    return False


def reject_3_1():
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_1:
        return True
    wish_3 = 1
    blocked_3_2 = True
    blocked_3_3 = True
    return False


def reject_3_2():
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_2:
        return True
    wish_3 = 2
    blocked_3_1 = True
    blocked_3_3 = True
    return False


def reject_3_3():
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_3:
        return True
    wish_3 = 3
    blocked_3_1 = True
    blocked_3_2 = True
    return False


def reject_4_1():
    global wish_4
    global blocked_4_1
    global blocked_4_2
    if blocked_4_1:
        return True
    wish_4 = 1
    blocked_4_2 = True
    return False


def reject_4_2():
    global wish_4
    global blocked_4_1
    global blocked_4_2
    if blocked_4_2:
        return True
    wish_4 = 2
    blocked_4_1 = True
    return False


def reject_5_1():
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_1:
        return True
    wish_5 = 1
    blocked_5_2 = True
    blocked_5_3 = True
    return False


def reject_5_2():
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_2:
        return True
    wish_5 = 2
    blocked_5_1 = True
    blocked_5_3 = True
    return False


def reject_5_3():
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_3:
        return True
    wish_5 = 3
    blocked_5_1 = True
    blocked_5_2 = True
    return False


def reject_6_1():
    global wish_6
    global blocked_6_1
    global blocked_6_2
    if blocked_6_1:
        return True
    wish_6 = 1
    blocked_6_2 = True
    return False


def reject_6_2():
    global wish_6
    global blocked_6_1
    global blocked_6_2
    if blocked_6_2:
        return True
    wish_6 = 2
    blocked_6_1 = True
    return False


def reject_7_1():
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_1:
        return True
    wish_7 = 1
    blocked_7_2 = True
    blocked_7_3 = True
    return False


def reject_7_2():
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_2:
        return True
    wish_7 = 2
    blocked_7_1 = True
    blocked_7_3 = True
    return False


def reject_7_3():
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_3:
        return True
    wish_7 = 3
    blocked_7_1 = True
    blocked_7_2 = True
    return False


def reject_8_1():
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    if blocked_8_1:
        return True
    wish_8 = 1
    blocked_8_2 = True
    blocked_8_3 = True
    return False


def reject_8_2():
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    if blocked_8_2:
        return True
    wish_8 = 2
    blocked_8_1 = True
    blocked_8_3 = True
    return False


def reject_8_3():
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    if blocked_8_3:
        return True
    wish_8 = 3
    blocked_8_1 = True
    blocked_8_2 = True
    return False


def reject_9_1():
    global wish_9
    global blocked_9_1
    global blocked_9_2
    if blocked_9_1:
        return True
    wish_9 = 1
    blocked_9_2 = True
    return False


def reject_9_2():
    global wish_9
    global blocked_9_1
    global blocked_9_2
    if blocked_9_2:
        return True
    wish_9 = 2
    blocked_9_1 = True
    return False


def reject_10_1():
    global wish_10
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    if blocked_10_1:
        return True
    wish_10 = 1
    blocked_10_2 = True
    blocked_10_3 = True
    return False


def reject_10_2():
    global wish_10
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    if blocked_10_2:
        return True
    wish_10 = 2
    blocked_10_1 = True
    blocked_10_3 = True
    return False


def reject_10_3():
    global wish_10
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    if blocked_10_3:
        return True
    wish_10 = 3
    blocked_10_1 = True
    blocked_10_2 = True
    return False


def reject_11_1():
    global wish_11
    global blocked_11_1
    global blocked_11_2
    if blocked_11_1:
        return True
    wish_11 = 1
    blocked_11_2 = True
    return False


def reject_11_2():
    global wish_11
    global blocked_11_1
    global blocked_11_2
    if blocked_11_2:
        return True
    wish_11 = 2
    blocked_11_1 = True
    return False


def reject_12_1():
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    if blocked_12_1:
        return True
    wish_12 = 1
    blocked_12_2 = True
    blocked_12_3 = True
    return False


def reject_12_2():
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    if blocked_12_2:
        return True
    wish_12 = 2
    blocked_12_1 = True
    blocked_12_3 = True
    return False


def reject_12_3():
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    if blocked_12_3:
        return True
    wish_12 = 3
    blocked_12_1 = True
    blocked_12_2 = True
    return False


def reject_13_1():
    global wish_13
    global blocked_13_1
    global blocked_13_2
    if blocked_13_1:
        return True
    wish_13 = 1
    blocked_13_2 = True
    return False


def reject_13_2():
    global wish_13
    global blocked_13_1
    global blocked_13_2
    if blocked_13_2:
        return True
    wish_13 = 2
    blocked_13_1 = True
    return False


def reject_14_1():
    global wish_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    if blocked_14_1:
        return True
    wish_14 = 1
    blocked_14_2 = True
    blocked_14_3 = True
    return False


def reject_14_2():
    global wish_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    if blocked_14_2:
        return True
    wish_14 = 2
    blocked_14_1 = True
    blocked_14_3 = True
    return False


def reject_14_3():
    global wish_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    if blocked_14_3:
        return True
    wish_14 = 3
    blocked_14_1 = True
    blocked_14_2 = True
    return False


def reject_15_1():
    global wish_15
    global blocked_15_1
    global blocked_15_2
    if blocked_15_1:
        return True
    wish_15 = 1
    blocked_15_2 = True
    return False


def reject_15_2():
    global wish_15
    global blocked_15_1
    global blocked_15_2
    if blocked_15_2:
        return True
    wish_15 = 2
    blocked_15_1 = True
    return False


def reject_16_1():
    global wish_16
    global blocked_16_1
    global blocked_16_2
    if blocked_16_1:
        return True
    wish_16 = 1
    blocked_16_2 = True
    return False


def reject_16_2():
    global wish_16
    global blocked_16_1
    global blocked_16_2
    if blocked_16_2:
        return True
    wish_16 = 2
    blocked_16_1 = True
    return False


def reject_17_1():
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global blocked_17_3
    if blocked_17_1:
        return True
    wish_17 = 1
    blocked_17_2 = True
    blocked_17_3 = True
    return False


def reject_17_2():
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global blocked_17_3
    if blocked_17_2:
        return True
    wish_17 = 2
    blocked_17_1 = True
    blocked_17_3 = True
    return False


def reject_17_3():
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global blocked_17_3
    if blocked_17_3:
        return True
    wish_17 = 3
    blocked_17_1 = True
    blocked_17_2 = True
    return False


def reject_18_1():
    global wish_18
    global blocked_18_1
    global blocked_18_2
    if blocked_18_1:
        return True
    wish_18 = 1
    blocked_18_2 = True
    return False


def reject_18_2():
    global wish_18
    global blocked_18_1
    global blocked_18_2
    if blocked_18_2:
        return True
    wish_18 = 2
    blocked_18_1 = True
    return False


def reject_19_1():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global blocked_19_3
    if blocked_19_1:
        return True
    wish_19 = 1
    blocked_19_2 = True
    blocked_19_3 = True
    return False


def reject_19_2():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global blocked_19_3
    if blocked_19_2:
        return True
    wish_19 = 2
    blocked_19_1 = True
    blocked_19_3 = True
    return False


def reject_19_3():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global blocked_19_3
    if blocked_19_3:
        return True
    wish_19 = 3
    blocked_19_1 = True
    blocked_19_2 = True
    return False


def reject_20_1():
    global wish_20
    global blocked_20_1
    global blocked_20_2
    if blocked_20_1:
        return True
    wish_20 = 1
    blocked_20_2 = True
    return False


def reject_20_2():
    global wish_20
    global blocked_20_1
    global blocked_20_2
    if blocked_20_2:
        return True
    wish_20 = 2
    blocked_20_1 = True
    return False


def reject_21_1():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global blocked_21_3
    if blocked_21_1:
        return True
    wish_21 = 1
    blocked_21_2 = True
    blocked_21_3 = True
    return False


def reject_21_2():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global blocked_21_3
    if blocked_21_2:
        return True
    wish_21 = 2
    blocked_21_1 = True
    blocked_21_3 = True
    return False


def reject_21_3():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global blocked_21_3
    if blocked_21_3:
        return True
    wish_21 = 3
    blocked_21_1 = True
    blocked_21_2 = True
    return False


def reject_22_1():
    global wish_22
    global blocked_22_1
    global blocked_22_2
    if blocked_22_1:
        return True
    wish_22 = 1
    blocked_22_2 = True
    return False


def reject_22_2():
    global wish_22
    global blocked_22_1
    global blocked_22_2
    if blocked_22_2:
        return True
    wish_22 = 2
    blocked_22_1 = True
    return False


def reject_23_1():
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global blocked_23_3
    if blocked_23_1:
        return True
    wish_23 = 1
    blocked_23_2 = True
    blocked_23_3 = True
    return False


def reject_23_2():
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global blocked_23_3
    if blocked_23_2:
        return True
    wish_23 = 2
    blocked_23_1 = True
    blocked_23_3 = True
    return False


def reject_23_3():
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global blocked_23_3
    if blocked_23_3:
        return True
    wish_23 = 3
    blocked_23_1 = True
    blocked_23_2 = True
    return False


def reject_24_1():
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    if blocked_24_1:
        return True
    wish_24 = 1
    blocked_24_2 = True
    blocked_24_3 = True
    return False


def reject_24_2():
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    if blocked_24_2:
        return True
    wish_24 = 2
    blocked_24_1 = True
    blocked_24_3 = True
    return False


def reject_24_3():
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    if blocked_24_3:
        return True
    wish_24 = 3
    blocked_24_1 = True
    blocked_24_2 = True
    return False


def reject_25_1():
    global wish_25
    global blocked_25_1
    global blocked_25_2
    if blocked_25_1:
        return True
    wish_25 = 1
    blocked_25_2 = True
    return False


def reject_25_2():
    global wish_25
    global blocked_25_1
    global blocked_25_2
    if blocked_25_2:
        return True
    wish_25 = 2
    blocked_25_1 = True
    return False


def reject_26_1():
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global blocked_26_3
    if blocked_26_1:
        return True
    wish_26 = 1
    blocked_26_2 = True
    blocked_26_3 = True
    return False


def reject_26_2():
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global blocked_26_3
    if blocked_26_2:
        return True
    wish_26 = 2
    blocked_26_1 = True
    blocked_26_3 = True
    return False


def reject_26_3():
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global blocked_26_3
    if blocked_26_3:
        return True
    wish_26 = 3
    blocked_26_1 = True
    blocked_26_2 = True
    return False


def reject_27_1():
    global wish_27
    global blocked_27_1
    global blocked_27_2
    if blocked_27_1:
        return True
    wish_27 = 1
    blocked_27_2 = True
    return False


def reject_27_2():
    global wish_27
    global blocked_27_1
    global blocked_27_2
    if blocked_27_2:
        return True
    wish_27 = 2
    blocked_27_1 = True
    return False


def reject_28_1():
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global blocked_28_3
    if blocked_28_1:
        return True
    wish_28 = 1
    blocked_28_2 = True
    blocked_28_3 = True
    return False


def reject_28_2():
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global blocked_28_3
    if blocked_28_2:
        return True
    wish_28 = 2
    blocked_28_1 = True
    blocked_28_3 = True
    return False


def reject_28_3():
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global blocked_28_3
    if blocked_28_3:
        return True
    wish_28 = 3
    blocked_28_1 = True
    blocked_28_2 = True
    return False


def reject_29_1():
    global wish_29
    global blocked_29_1
    global blocked_29_2
    if blocked_29_1:
        return True
    wish_29 = 1
    blocked_29_2 = True
    return False


def reject_29_2():
    global wish_29
    global blocked_29_1
    global blocked_29_2
    if blocked_29_2:
        return True
    wish_29 = 2
    blocked_29_1 = True
    return False


def reject_30_1():
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    if blocked_30_1:
        return True
    wish_30 = 1
    blocked_30_2 = True
    blocked_30_3 = True
    return False


def reject_30_2():
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    if blocked_30_2:
        return True
    wish_30 = 2
    blocked_30_1 = True
    blocked_30_3 = True
    return False


def reject_30_3():
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    if blocked_30_3:
        return True
    wish_30 = 3
    blocked_30_1 = True
    blocked_30_2 = True
    return False


def reject_31_1():
    global wish_31
    global blocked_31_1
    global blocked_31_2
    if blocked_31_1:
        return True
    wish_31 = 1
    blocked_31_2 = True
    return False


def reject_31_2():
    global wish_31
    global blocked_31_1
    global blocked_31_2
    if blocked_31_2:
        return True
    wish_31 = 2
    blocked_31_1 = True
    return False


def reject_32_1():
    global wish_32
    global blocked_32_1
    global blocked_32_2
    if blocked_32_1:
        return True
    wish_32 = 1
    blocked_32_2 = True
    return False


def reject_32_2():
    global wish_32
    global blocked_32_1
    global blocked_32_2
    if blocked_32_2:
        return True
    wish_32 = 2
    blocked_32_1 = True
    return False


def reject_33_1():
    global wish_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_1:
        return True
    wish_33 = 1
    blocked_33_2 = True
    blocked_33_3 = True
    return False


def reject_33_2():
    global wish_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_2:
        return True
    wish_33 = 2
    blocked_33_1 = True
    blocked_33_3 = True
    return False


def reject_33_3():
    global wish_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_3:
        return True
    wish_33 = 3
    blocked_33_1 = True
    blocked_33_2 = True
    return False


def reject_34_1():
    global wish_34
    global blocked_34_1
    global blocked_34_2
    if blocked_34_1:
        return True
    wish_34 = 1
    blocked_34_2 = True
    return False


def reject_34_2():
    global wish_34
    global blocked_34_1
    global blocked_34_2
    if blocked_34_2:
        return True
    wish_34 = 2
    blocked_34_1 = True
    return False


def reject_35_1():
    global wish_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_1:
        return True
    wish_35 = 1
    blocked_35_2 = True
    blocked_35_3 = True
    return False


def reject_35_2():
    global wish_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_2:
        return True
    wish_35 = 2
    blocked_35_1 = True
    blocked_35_3 = True
    return False


def reject_35_3():
    global wish_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_3:
        return True
    wish_35 = 3
    blocked_35_1 = True
    blocked_35_2 = True
    return False


def reject_36_1():
    global wish_36
    global blocked_36_1
    global blocked_36_2
    if blocked_36_1:
        return True
    wish_36 = 1
    blocked_36_2 = True
    return False


def reject_36_2():
    global wish_36
    global blocked_36_1
    global blocked_36_2
    if blocked_36_2:
        return True
    wish_36 = 2
    blocked_36_1 = True
    return False


def reject_37_1():
    global wish_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_1:
        return True
    wish_37 = 1
    blocked_37_2 = True
    blocked_37_3 = True
    return False


def reject_37_2():
    global wish_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_2:
        return True
    wish_37 = 2
    blocked_37_1 = True
    blocked_37_3 = True
    return False


def reject_37_3():
    global wish_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_3:
        return True
    wish_37 = 3
    blocked_37_1 = True
    blocked_37_2 = True
    return False


def reject_38_1():
    global wish_38
    global blocked_38_1
    global blocked_38_2
    if blocked_38_1:
        return True
    wish_38 = 1
    blocked_38_2 = True
    return False


def reject_38_2():
    global wish_38
    global blocked_38_1
    global blocked_38_2
    if blocked_38_2:
        return True
    wish_38 = 2
    blocked_38_1 = True
    return False


def reject_39_1():
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_1:
        return True
    wish_39 = 1
    blocked_39_2 = True
    blocked_39_3 = True
    return False


def reject_39_2():
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_2:
        return True
    wish_39 = 2
    blocked_39_1 = True
    blocked_39_3 = True
    return False


def reject_39_3():
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_3:
        return True
    wish_39 = 3
    blocked_39_1 = True
    blocked_39_2 = True
    return False


def reject_40_1():
    global wish_40
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    if blocked_40_1:
        return True
    wish_40 = 1
    blocked_40_2 = True
    blocked_40_3 = True
    return False


def reject_40_2():
    global wish_40
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    if blocked_40_2:
        return True
    wish_40 = 2
    blocked_40_1 = True
    blocked_40_3 = True
    return False


def reject_40_3():
    global wish_40
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    if blocked_40_3:
        return True
    wish_40 = 3
    blocked_40_1 = True
    blocked_40_2 = True
    return False


def reject_41_1():
    global wish_41
    global blocked_41_1
    global blocked_41_2
    if blocked_41_1:
        return True
    wish_41 = 1
    blocked_41_2 = True
    return False


def reject_41_2():
    global wish_41
    global blocked_41_1
    global blocked_41_2
    if blocked_41_2:
        return True
    wish_41 = 2
    blocked_41_1 = True
    return False


def reject_42_1():
    global wish_42
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    if blocked_42_1:
        return True
    wish_42 = 1
    blocked_42_2 = True
    blocked_42_3 = True
    return False


def reject_42_2():
    global wish_42
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    if blocked_42_2:
        return True
    wish_42 = 2
    blocked_42_1 = True
    blocked_42_3 = True
    return False


def reject_42_3():
    global wish_42
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    if blocked_42_3:
        return True
    wish_42 = 3
    blocked_42_1 = True
    blocked_42_2 = True
    return False


def reject_43_1():
    global wish_43
    global blocked_43_1
    global blocked_43_2
    if blocked_43_1:
        return True
    wish_43 = 1
    blocked_43_2 = True
    return False


def reject_43_2():
    global wish_43
    global blocked_43_1
    global blocked_43_2
    if blocked_43_2:
        return True
    wish_43 = 2
    blocked_43_1 = True
    return False


def reject_44_1():
    global wish_44
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    if blocked_44_1:
        return True
    wish_44 = 1
    blocked_44_2 = True
    blocked_44_3 = True
    return False


def reject_44_2():
    global wish_44
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    if blocked_44_2:
        return True
    wish_44 = 2
    blocked_44_1 = True
    blocked_44_3 = True
    return False


def reject_44_3():
    global wish_44
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    if blocked_44_3:
        return True
    wish_44 = 3
    blocked_44_1 = True
    blocked_44_2 = True
    return False


def reject_45_1():
    global wish_45
    global blocked_45_1
    global blocked_45_2
    if blocked_45_1:
        return True
    wish_45 = 1
    blocked_45_2 = True
    return False


def reject_45_2():
    global wish_45
    global blocked_45_1
    global blocked_45_2
    if blocked_45_2:
        return True
    wish_45 = 2
    blocked_45_1 = True
    return False


def reject_46_1():
    global wish_46
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    if blocked_46_1:
        return True
    wish_46 = 1
    blocked_46_2 = True
    blocked_46_3 = True
    return False


def reject_46_2():
    global wish_46
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    if blocked_46_2:
        return True
    wish_46 = 2
    blocked_46_1 = True
    blocked_46_3 = True
    return False


def reject_46_3():
    global wish_46
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    if blocked_46_3:
        return True
    wish_46 = 3
    blocked_46_1 = True
    blocked_46_2 = True
    return False


def reject_47_1():
    global wish_47
    global blocked_47_1
    global blocked_47_2
    if blocked_47_1:
        return True
    wish_47 = 1
    blocked_47_2 = True
    return False


def reject_47_2():
    global wish_47
    global blocked_47_1
    global blocked_47_2
    if blocked_47_2:
        return True
    wish_47 = 2
    blocked_47_1 = True
    return False


def reject_48_1():
    global wish_48
    global blocked_48_1
    global blocked_48_2
    if blocked_48_1:
        return True
    wish_48 = 1
    blocked_48_2 = True
    return False


def reject_48_2():
    global wish_48
    global blocked_48_1
    global blocked_48_2
    if blocked_48_2:
        return True
    wish_48 = 2
    blocked_48_1 = True
    return False


def reject_49_1():
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global blocked_49_3
    if blocked_49_1:
        return True
    wish_49 = 1
    blocked_49_2 = True
    blocked_49_3 = True
    return False


def reject_49_2():
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global blocked_49_3
    if blocked_49_2:
        return True
    wish_49 = 2
    blocked_49_1 = True
    blocked_49_3 = True
    return False


def reject_49_3():
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global blocked_49_3
    if blocked_49_3:
        return True
    wish_49 = 3
    blocked_49_1 = True
    blocked_49_2 = True
    return False


def reject_50_1():
    global wish_50
    global blocked_50_1
    global blocked_50_2
    if blocked_50_1:
        return True
    wish_50 = 1
    blocked_50_2 = True
    return False


def reject_50_2():
    global wish_50
    global blocked_50_1
    global blocked_50_2
    if blocked_50_2:
        return True
    wish_50 = 2
    blocked_50_1 = True
    return False


def reject_51_1():
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global blocked_51_3
    if blocked_51_1:
        return True
    wish_51 = 1
    blocked_51_2 = True
    blocked_51_3 = True
    return False


def reject_51_2():
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global blocked_51_3
    if blocked_51_2:
        return True
    wish_51 = 2
    blocked_51_1 = True
    blocked_51_3 = True
    return False


def reject_51_3():
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global blocked_51_3
    if blocked_51_3:
        return True
    wish_51 = 3
    blocked_51_1 = True
    blocked_51_2 = True
    return False


def reject_52_1():
    global wish_52
    global blocked_52_1
    global blocked_52_2
    if blocked_52_1:
        return True
    wish_52 = 1
    blocked_52_2 = True
    return False


def reject_52_2():
    global wish_52
    global blocked_52_1
    global blocked_52_2
    if blocked_52_2:
        return True
    wish_52 = 2
    blocked_52_1 = True
    return False


def reject_53_1():
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global blocked_53_3
    if blocked_53_1:
        return True
    wish_53 = 1
    blocked_53_2 = True
    blocked_53_3 = True
    return False


def reject_53_2():
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global blocked_53_3
    if blocked_53_2:
        return True
    wish_53 = 2
    blocked_53_1 = True
    blocked_53_3 = True
    return False


def reject_53_3():
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global blocked_53_3
    if blocked_53_3:
        return True
    wish_53 = 3
    blocked_53_1 = True
    blocked_53_2 = True
    return False


def reject_54_1():
    global wish_54
    global blocked_54_1
    global blocked_54_2
    if blocked_54_1:
        return True
    wish_54 = 1
    blocked_54_2 = True
    return False


def reject_54_2():
    global wish_54
    global blocked_54_1
    global blocked_54_2
    if blocked_54_2:
        return True
    wish_54 = 2
    blocked_54_1 = True
    return False


def reject_55_1():
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global blocked_55_3
    if blocked_55_1:
        return True
    wish_55 = 1
    blocked_55_2 = True
    blocked_55_3 = True
    return False


def reject_55_2():
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global blocked_55_3
    if blocked_55_2:
        return True
    wish_55 = 2
    blocked_55_1 = True
    blocked_55_3 = True
    return False


def reject_55_3():
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global blocked_55_3
    if blocked_55_3:
        return True
    wish_55 = 3
    blocked_55_1 = True
    blocked_55_2 = True
    return False


def reject_56_1():
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    if blocked_56_1:
        return True
    wish_56 = 1
    blocked_56_2 = True
    blocked_56_3 = True
    return False


def reject_56_2():
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    if blocked_56_2:
        return True
    wish_56 = 2
    blocked_56_1 = True
    blocked_56_3 = True
    return False


def reject_56_3():
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    if blocked_56_3:
        return True
    wish_56 = 3
    blocked_56_1 = True
    blocked_56_2 = True
    return False


def reject_57_1():
    global wish_57
    global blocked_57_1
    global blocked_57_2
    if blocked_57_1:
        return True
    wish_57 = 1
    blocked_57_2 = True
    return False


def reject_57_2():
    global wish_57
    global blocked_57_1
    global blocked_57_2
    if blocked_57_2:
        return True
    wish_57 = 2
    blocked_57_1 = True
    return False


def reject_58_1():
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global blocked_58_3
    if blocked_58_1:
        return True
    wish_58 = 1
    blocked_58_2 = True
    blocked_58_3 = True
    return False


def reject_58_2():
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global blocked_58_3
    if blocked_58_2:
        return True
    wish_58 = 2
    blocked_58_1 = True
    blocked_58_3 = True
    return False


def reject_58_3():
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global blocked_58_3
    if blocked_58_3:
        return True
    wish_58 = 3
    blocked_58_1 = True
    blocked_58_2 = True
    return False


def reject_59_1():
    global wish_59
    global blocked_59_1
    global blocked_59_2
    if blocked_59_1:
        return True
    wish_59 = 1
    blocked_59_2 = True
    return False


def reject_59_2():
    global wish_59
    global blocked_59_1
    global blocked_59_2
    if blocked_59_2:
        return True
    wish_59 = 2
    blocked_59_1 = True
    return False


def reject_60_1():
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global blocked_60_3
    if blocked_60_1:
        return True
    wish_60 = 1
    blocked_60_2 = True
    blocked_60_3 = True
    return False


def reject_60_2():
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global blocked_60_3
    if blocked_60_2:
        return True
    wish_60 = 2
    blocked_60_1 = True
    blocked_60_3 = True
    return False


def reject_60_3():
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global blocked_60_3
    if blocked_60_3:
        return True
    wish_60 = 3
    blocked_60_1 = True
    blocked_60_2 = True
    return False


def reject_61_1():
    global wish_61
    global blocked_61_1
    global blocked_61_2
    if blocked_61_1:
        return True
    wish_61 = 1
    blocked_61_2 = True
    return False


def reject_61_2():
    global wish_61
    global blocked_61_1
    global blocked_61_2
    if blocked_61_2:
        return True
    wish_61 = 2
    blocked_61_1 = True
    return False


def reject_62_1():
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global blocked_62_3
    if blocked_62_1:
        return True
    wish_62 = 1
    blocked_62_2 = True
    blocked_62_3 = True
    return False


def reject_62_2():
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global blocked_62_3
    if blocked_62_2:
        return True
    wish_62 = 2
    blocked_62_1 = True
    blocked_62_3 = True
    return False


def reject_62_3():
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global blocked_62_3
    if blocked_62_3:
        return True
    wish_62 = 3
    blocked_62_1 = True
    blocked_62_2 = True
    return False


def reject_63_1():
    global wish_63
    global blocked_63_1
    global blocked_63_2
    if blocked_63_1:
        return True
    wish_63 = 1
    blocked_63_2 = True
    return False


def reject_63_2():
    global wish_63
    global blocked_63_1
    global blocked_63_2
    if blocked_63_2:
        return True
    wish_63 = 2
    blocked_63_1 = True
    return False


REJECT_WISH = {
    (Entities.Grass, (0, 0)): reject_0_1,
    (Entities.Bush, (0, 0)): reject_0_2,
    (Entities.Carrot, (0, 0)): reject_even_carrot,
    (Entities.Grass, (0, 1)): reject_1_1,
    (Entities.Bush, (0, 1)): reject_1_2,
    (Entities.Carrot, (0, 1)): reject_1_3,
    (Entities.Grass, (0, 2)): reject_2_1,
    (Entities.Bush, (0, 2)): reject_2_2,
    (Entities.Carrot, (0, 2)): reject_even_carrot,
    (Entities.Grass, (0, 3)): reject_3_1,
    (Entities.Bush, (0, 3)): reject_3_2,
    (Entities.Carrot, (0, 3)): reject_3_3,
    (Entities.Grass, (0, 4)): reject_4_1,
    (Entities.Bush, (0, 4)): reject_4_2,
    (Entities.Carrot, (0, 4)): reject_even_carrot,
    (Entities.Grass, (0, 5)): reject_5_1,
    (Entities.Bush, (0, 5)): reject_5_2,
    (Entities.Carrot, (0, 5)): reject_5_3,
    (Entities.Grass, (0, 6)): reject_6_1,
    (Entities.Bush, (0, 6)): reject_6_2,
    (Entities.Carrot, (0, 6)): reject_even_carrot,
    (Entities.Grass, (0, 7)): reject_7_1,
    (Entities.Bush, (0, 7)): reject_7_2,
    (Entities.Carrot, (0, 7)): reject_7_3,
    (Entities.Grass, (1, 0)): reject_8_1,
    (Entities.Bush, (1, 0)): reject_8_2,
    (Entities.Carrot, (1, 0)): reject_8_3,
    (Entities.Grass, (1, 1)): reject_9_1,
    (Entities.Bush, (1, 1)): reject_9_2,
    (Entities.Carrot, (1, 1)): reject_even_carrot,
    (Entities.Grass, (1, 2)): reject_10_1,
    (Entities.Bush, (1, 2)): reject_10_2,
    (Entities.Carrot, (1, 2)): reject_10_3,
    (Entities.Grass, (1, 3)): reject_11_1,
    (Entities.Bush, (1, 3)): reject_11_2,
    (Entities.Carrot, (1, 3)): reject_even_carrot,
    (Entities.Grass, (1, 4)): reject_12_1,
    (Entities.Bush, (1, 4)): reject_12_2,
    (Entities.Carrot, (1, 4)): reject_12_3,
    (Entities.Grass, (1, 5)): reject_13_1,
    (Entities.Bush, (1, 5)): reject_13_2,
    (Entities.Carrot, (1, 5)): reject_even_carrot,
    (Entities.Grass, (1, 6)): reject_14_1,
    (Entities.Bush, (1, 6)): reject_14_2,
    (Entities.Carrot, (1, 6)): reject_14_3,
    (Entities.Grass, (1, 7)): reject_15_1,
    (Entities.Bush, (1, 7)): reject_15_2,
    (Entities.Carrot, (1, 7)): reject_even_carrot,
    (Entities.Grass, (2, 0)): reject_16_1,
    (Entities.Bush, (2, 0)): reject_16_2,
    (Entities.Carrot, (2, 0)): reject_even_carrot,
    (Entities.Grass, (2, 1)): reject_17_1,
    (Entities.Bush, (2, 1)): reject_17_2,
    (Entities.Carrot, (2, 1)): reject_17_3,
    (Entities.Grass, (2, 2)): reject_18_1,
    (Entities.Bush, (2, 2)): reject_18_2,
    (Entities.Carrot, (2, 2)): reject_even_carrot,
    (Entities.Grass, (2, 3)): reject_19_1,
    (Entities.Bush, (2, 3)): reject_19_2,
    (Entities.Carrot, (2, 3)): reject_19_3,
    (Entities.Grass, (2, 4)): reject_20_1,
    (Entities.Bush, (2, 4)): reject_20_2,
    (Entities.Carrot, (2, 4)): reject_even_carrot,
    (Entities.Grass, (2, 5)): reject_21_1,
    (Entities.Bush, (2, 5)): reject_21_2,
    (Entities.Carrot, (2, 5)): reject_21_3,
    (Entities.Grass, (2, 6)): reject_22_1,
    (Entities.Bush, (2, 6)): reject_22_2,
    (Entities.Carrot, (2, 6)): reject_even_carrot,
    (Entities.Grass, (2, 7)): reject_23_1,
    (Entities.Bush, (2, 7)): reject_23_2,
    (Entities.Carrot, (2, 7)): reject_23_3,
    (Entities.Grass, (3, 0)): reject_24_1,
    (Entities.Bush, (3, 0)): reject_24_2,
    (Entities.Carrot, (3, 0)): reject_24_3,
    (Entities.Grass, (3, 1)): reject_25_1,
    (Entities.Bush, (3, 1)): reject_25_2,
    (Entities.Carrot, (3, 1)): reject_even_carrot,
    (Entities.Grass, (3, 2)): reject_26_1,
    (Entities.Bush, (3, 2)): reject_26_2,
    (Entities.Carrot, (3, 2)): reject_26_3,
    (Entities.Grass, (3, 3)): reject_27_1,
    (Entities.Bush, (3, 3)): reject_27_2,
    (Entities.Carrot, (3, 3)): reject_even_carrot,
    (Entities.Grass, (3, 4)): reject_28_1,
    (Entities.Bush, (3, 4)): reject_28_2,
    (Entities.Carrot, (3, 4)): reject_28_3,
    (Entities.Grass, (3, 5)): reject_29_1,
    (Entities.Bush, (3, 5)): reject_29_2,
    (Entities.Carrot, (3, 5)): reject_even_carrot,
    (Entities.Grass, (3, 6)): reject_30_1,
    (Entities.Bush, (3, 6)): reject_30_2,
    (Entities.Carrot, (3, 6)): reject_30_3,
    (Entities.Grass, (3, 7)): reject_31_1,
    (Entities.Bush, (3, 7)): reject_31_2,
    (Entities.Carrot, (3, 7)): reject_even_carrot,
    (Entities.Grass, (4, 0)): reject_32_1,
    (Entities.Bush, (4, 0)): reject_32_2,
    (Entities.Carrot, (4, 0)): reject_even_carrot,
    (Entities.Grass, (4, 1)): reject_33_1,
    (Entities.Bush, (4, 1)): reject_33_2,
    (Entities.Carrot, (4, 1)): reject_33_3,
    (Entities.Grass, (4, 2)): reject_34_1,
    (Entities.Bush, (4, 2)): reject_34_2,
    (Entities.Carrot, (4, 2)): reject_even_carrot,
    (Entities.Grass, (4, 3)): reject_35_1,
    (Entities.Bush, (4, 3)): reject_35_2,
    (Entities.Carrot, (4, 3)): reject_35_3,
    (Entities.Grass, (4, 4)): reject_36_1,
    (Entities.Bush, (4, 4)): reject_36_2,
    (Entities.Carrot, (4, 4)): reject_even_carrot,
    (Entities.Grass, (4, 5)): reject_37_1,
    (Entities.Bush, (4, 5)): reject_37_2,
    (Entities.Carrot, (4, 5)): reject_37_3,
    (Entities.Grass, (4, 6)): reject_38_1,
    (Entities.Bush, (4, 6)): reject_38_2,
    (Entities.Carrot, (4, 6)): reject_even_carrot,
    (Entities.Grass, (4, 7)): reject_39_1,
    (Entities.Bush, (4, 7)): reject_39_2,
    (Entities.Carrot, (4, 7)): reject_39_3,
    (Entities.Grass, (5, 0)): reject_40_1,
    (Entities.Bush, (5, 0)): reject_40_2,
    (Entities.Carrot, (5, 0)): reject_40_3,
    (Entities.Grass, (5, 1)): reject_41_1,
    (Entities.Bush, (5, 1)): reject_41_2,
    (Entities.Carrot, (5, 1)): reject_even_carrot,
    (Entities.Grass, (5, 2)): reject_42_1,
    (Entities.Bush, (5, 2)): reject_42_2,
    (Entities.Carrot, (5, 2)): reject_42_3,
    (Entities.Grass, (5, 3)): reject_43_1,
    (Entities.Bush, (5, 3)): reject_43_2,
    (Entities.Carrot, (5, 3)): reject_even_carrot,
    (Entities.Grass, (5, 4)): reject_44_1,
    (Entities.Bush, (5, 4)): reject_44_2,
    (Entities.Carrot, (5, 4)): reject_44_3,
    (Entities.Grass, (5, 5)): reject_45_1,
    (Entities.Bush, (5, 5)): reject_45_2,
    (Entities.Carrot, (5, 5)): reject_even_carrot,
    (Entities.Grass, (5, 6)): reject_46_1,
    (Entities.Bush, (5, 6)): reject_46_2,
    (Entities.Carrot, (5, 6)): reject_46_3,
    (Entities.Grass, (5, 7)): reject_47_1,
    (Entities.Bush, (5, 7)): reject_47_2,
    (Entities.Carrot, (5, 7)): reject_even_carrot,
    (Entities.Grass, (6, 0)): reject_48_1,
    (Entities.Bush, (6, 0)): reject_48_2,
    (Entities.Carrot, (6, 0)): reject_even_carrot,
    (Entities.Grass, (6, 1)): reject_49_1,
    (Entities.Bush, (6, 1)): reject_49_2,
    (Entities.Carrot, (6, 1)): reject_49_3,
    (Entities.Grass, (6, 2)): reject_50_1,
    (Entities.Bush, (6, 2)): reject_50_2,
    (Entities.Carrot, (6, 2)): reject_even_carrot,
    (Entities.Grass, (6, 3)): reject_51_1,
    (Entities.Bush, (6, 3)): reject_51_2,
    (Entities.Carrot, (6, 3)): reject_51_3,
    (Entities.Grass, (6, 4)): reject_52_1,
    (Entities.Bush, (6, 4)): reject_52_2,
    (Entities.Carrot, (6, 4)): reject_even_carrot,
    (Entities.Grass, (6, 5)): reject_53_1,
    (Entities.Bush, (6, 5)): reject_53_2,
    (Entities.Carrot, (6, 5)): reject_53_3,
    (Entities.Grass, (6, 6)): reject_54_1,
    (Entities.Bush, (6, 6)): reject_54_2,
    (Entities.Carrot, (6, 6)): reject_even_carrot,
    (Entities.Grass, (6, 7)): reject_55_1,
    (Entities.Bush, (6, 7)): reject_55_2,
    (Entities.Carrot, (6, 7)): reject_55_3,
    (Entities.Grass, (7, 0)): reject_56_1,
    (Entities.Bush, (7, 0)): reject_56_2,
    (Entities.Carrot, (7, 0)): reject_56_3,
    (Entities.Grass, (7, 1)): reject_57_1,
    (Entities.Bush, (7, 1)): reject_57_2,
    (Entities.Carrot, (7, 1)): reject_even_carrot,
    (Entities.Grass, (7, 2)): reject_58_1,
    (Entities.Bush, (7, 2)): reject_58_2,
    (Entities.Carrot, (7, 2)): reject_58_3,
    (Entities.Grass, (7, 3)): reject_59_1,
    (Entities.Bush, (7, 3)): reject_59_2,
    (Entities.Carrot, (7, 3)): reject_even_carrot,
    (Entities.Grass, (7, 4)): reject_60_1,
    (Entities.Bush, (7, 4)): reject_60_2,
    (Entities.Carrot, (7, 4)): reject_60_3,
    (Entities.Grass, (7, 5)): reject_61_1,
    (Entities.Bush, (7, 5)): reject_61_2,
    (Entities.Carrot, (7, 5)): reject_even_carrot,
    (Entities.Grass, (7, 6)): reject_62_1,
    (Entities.Bush, (7, 6)): reject_62_2,
    (Entities.Carrot, (7, 6)): reject_62_3,
    (Entities.Grass, (7, 7)): reject_63_1,
    (Entities.Bush, (7, 7)): reject_63_2,
    (Entities.Carrot, (7, 7)): reject_even_carrot,
}


entity_0 = 1
wish_0 = 0
blocked_0_1 = False
blocked_0_2 = False
growing_0 = False
wet_due_0 = True
entity_1 = 1
wish_1 = 0
blocked_1_1 = False
blocked_1_2 = False
blocked_1_3 = False
soil_1 = False
entity_2 = 1
wish_2 = 0
blocked_2_1 = False
blocked_2_2 = False
growing_2 = False
wet_due_2 = True
entity_3 = 1
wish_3 = 0
blocked_3_1 = False
blocked_3_2 = False
blocked_3_3 = False
soil_3 = False
entity_4 = 1
wish_4 = 0
blocked_4_1 = False
blocked_4_2 = False
growing_4 = False
wet_due_4 = True
entity_5 = 1
wish_5 = 0
blocked_5_1 = False
blocked_5_2 = False
blocked_5_3 = False
soil_5 = False
entity_6 = 1
wish_6 = 0
blocked_6_1 = False
blocked_6_2 = False
growing_6 = False
wet_due_6 = True
entity_7 = 1
wish_7 = 0
blocked_7_1 = False
blocked_7_2 = False
blocked_7_3 = False
soil_7 = False
entity_8 = 1
wish_8 = 0
blocked_8_1 = False
blocked_8_2 = False
blocked_8_3 = False
soil_8 = False
entity_9 = 1
wish_9 = 0
blocked_9_1 = False
blocked_9_2 = False
growing_9 = False
wet_due_9 = True
entity_10 = 1
wish_10 = 0
blocked_10_1 = False
blocked_10_2 = False
blocked_10_3 = False
soil_10 = False
entity_11 = 1
wish_11 = 0
blocked_11_1 = False
blocked_11_2 = False
growing_11 = False
wet_due_11 = True
entity_12 = 1
wish_12 = 0
blocked_12_1 = False
blocked_12_2 = False
blocked_12_3 = False
soil_12 = False
entity_13 = 1
wish_13 = 0
blocked_13_1 = False
blocked_13_2 = False
growing_13 = False
wet_due_13 = True
entity_14 = 1
wish_14 = 0
blocked_14_1 = False
blocked_14_2 = False
blocked_14_3 = False
soil_14 = False
entity_15 = 1
wish_15 = 0
blocked_15_1 = False
blocked_15_2 = False
growing_15 = False
wet_due_15 = True
entity_16 = 1
wish_16 = 0
blocked_16_1 = False
blocked_16_2 = False
growing_16 = False
wet_due_16 = True
entity_17 = 1
wish_17 = 0
blocked_17_1 = False
blocked_17_2 = False
blocked_17_3 = False
soil_17 = False
entity_18 = 1
wish_18 = 0
blocked_18_1 = False
blocked_18_2 = False
growing_18 = False
wet_due_18 = True
entity_19 = 1
wish_19 = 0
blocked_19_1 = False
blocked_19_2 = False
blocked_19_3 = False
soil_19 = False
entity_20 = 1
wish_20 = 0
blocked_20_1 = False
blocked_20_2 = False
growing_20 = False
wet_due_20 = True
entity_21 = 1
wish_21 = 0
blocked_21_1 = False
blocked_21_2 = False
blocked_21_3 = False
soil_21 = False
entity_22 = 1
wish_22 = 0
blocked_22_1 = False
blocked_22_2 = False
growing_22 = False
wet_due_22 = True
entity_23 = 1
wish_23 = 0
blocked_23_1 = False
blocked_23_2 = False
blocked_23_3 = False
soil_23 = False
entity_24 = 1
wish_24 = 0
blocked_24_1 = False
blocked_24_2 = False
blocked_24_3 = False
soil_24 = False
entity_25 = 1
wish_25 = 0
blocked_25_1 = False
blocked_25_2 = False
growing_25 = False
wet_due_25 = True
entity_26 = 1
wish_26 = 0
blocked_26_1 = False
blocked_26_2 = False
blocked_26_3 = False
soil_26 = False
entity_27 = 1
wish_27 = 0
blocked_27_1 = False
blocked_27_2 = False
growing_27 = False
wet_due_27 = True
entity_28 = 1
wish_28 = 0
blocked_28_1 = False
blocked_28_2 = False
blocked_28_3 = False
soil_28 = False
entity_29 = 1
wish_29 = 0
blocked_29_1 = False
blocked_29_2 = False
growing_29 = False
wet_due_29 = True
entity_30 = 1
wish_30 = 0
blocked_30_1 = False
blocked_30_2 = False
blocked_30_3 = False
soil_30 = False
entity_31 = 1
wish_31 = 0
blocked_31_1 = False
blocked_31_2 = False
growing_31 = False
wet_due_31 = True
entity_32 = 1
wish_32 = 0
blocked_32_1 = False
blocked_32_2 = False
growing_32 = False
wet_due_32 = True
entity_33 = 1
wish_33 = 0
blocked_33_1 = False
blocked_33_2 = False
blocked_33_3 = False
soil_33 = False
entity_34 = 1
wish_34 = 0
blocked_34_1 = False
blocked_34_2 = False
growing_34 = False
wet_due_34 = True
entity_35 = 1
wish_35 = 0
blocked_35_1 = False
blocked_35_2 = False
blocked_35_3 = False
soil_35 = False
entity_36 = 1
wish_36 = 0
blocked_36_1 = False
blocked_36_2 = False
growing_36 = False
wet_due_36 = True
entity_37 = 1
wish_37 = 0
blocked_37_1 = False
blocked_37_2 = False
blocked_37_3 = False
soil_37 = False
entity_38 = 1
wish_38 = 0
blocked_38_1 = False
blocked_38_2 = False
growing_38 = False
wet_due_38 = True
entity_39 = 1
wish_39 = 0
blocked_39_1 = False
blocked_39_2 = False
blocked_39_3 = False
soil_39 = False
entity_40 = 1
wish_40 = 0
blocked_40_1 = False
blocked_40_2 = False
blocked_40_3 = False
soil_40 = False
entity_41 = 1
wish_41 = 0
blocked_41_1 = False
blocked_41_2 = False
growing_41 = False
wet_due_41 = True
entity_42 = 1
wish_42 = 0
blocked_42_1 = False
blocked_42_2 = False
blocked_42_3 = False
soil_42 = False
entity_43 = 1
wish_43 = 0
blocked_43_1 = False
blocked_43_2 = False
growing_43 = False
wet_due_43 = True
entity_44 = 1
wish_44 = 0
blocked_44_1 = False
blocked_44_2 = False
blocked_44_3 = False
soil_44 = False
entity_45 = 1
wish_45 = 0
blocked_45_1 = False
blocked_45_2 = False
growing_45 = False
wet_due_45 = True
entity_46 = 1
wish_46 = 0
blocked_46_1 = False
blocked_46_2 = False
blocked_46_3 = False
soil_46 = False
entity_47 = 1
wish_47 = 0
blocked_47_1 = False
blocked_47_2 = False
growing_47 = False
wet_due_47 = True
entity_48 = 1
wish_48 = 0
blocked_48_1 = False
blocked_48_2 = False
growing_48 = False
wet_due_48 = True
entity_49 = 1
wish_49 = 0
blocked_49_1 = False
blocked_49_2 = False
blocked_49_3 = False
soil_49 = False
entity_50 = 1
wish_50 = 0
blocked_50_1 = False
blocked_50_2 = False
growing_50 = False
wet_due_50 = True
entity_51 = 1
wish_51 = 0
blocked_51_1 = False
blocked_51_2 = False
blocked_51_3 = False
soil_51 = False
entity_52 = 1
wish_52 = 0
blocked_52_1 = False
blocked_52_2 = False
growing_52 = False
wet_due_52 = True
entity_53 = 1
wish_53 = 0
blocked_53_1 = False
blocked_53_2 = False
blocked_53_3 = False
soil_53 = False
entity_54 = 1
wish_54 = 0
blocked_54_1 = False
blocked_54_2 = False
growing_54 = False
wet_due_54 = True
entity_55 = 1
wish_55 = 0
blocked_55_1 = False
blocked_55_2 = False
blocked_55_3 = False
soil_55 = False
entity_56 = 1
wish_56 = 0
blocked_56_1 = False
blocked_56_2 = False
blocked_56_3 = False
soil_56 = False
entity_57 = 1
wish_57 = 0
blocked_57_1 = False
blocked_57_2 = False
growing_57 = False
wet_due_57 = True
entity_58 = 1
wish_58 = 0
blocked_58_1 = False
blocked_58_2 = False
blocked_58_3 = False
soil_58 = False
entity_59 = 1
wish_59 = 0
blocked_59_1 = False
blocked_59_2 = False
growing_59 = False
wet_due_59 = True
entity_60 = 1
wish_60 = 0
blocked_60_1 = False
blocked_60_2 = False
blocked_60_3 = False
soil_60 = False
entity_61 = 1
wish_61 = 0
blocked_61_1 = False
blocked_61_2 = False
growing_61 = False
wet_due_61 = True
entity_62 = 1
wish_62 = 0
blocked_62_1 = False
blocked_62_2 = False
blocked_62_3 = False
soil_62 = False
entity_63 = 1
wish_63 = 0
blocked_63_1 = False
blocked_63_2 = False
growing_63 = False
wet_due_63 = True


if __name__ == "__main__":
    lb_wood_single()
