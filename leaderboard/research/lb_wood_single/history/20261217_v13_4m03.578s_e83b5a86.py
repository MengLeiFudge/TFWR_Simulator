from __builtins__ import *
# 完整轮时间：4:03.578（原版 C# 游戏随机，40 轮，SE 0.350s，24 种子配对 -1.080s 23/24 胜，2026-12-17）。
# 生成自：leaderboard/research/lb_wood_single/wood_single_gen.py + leaderboard/research/lb_wood_single/lb_wood_single.py
# 生成配置：leaderboard/research/lb_wood_single/lb_wood_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 实体码：1 草，2 灌木，3 胡萝卜。生产树由 growing 单独记录。


def lb_wood_single():
    global wet_due_0
    global wish_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global dirty_1
    global wet_due_2
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global dirty_3
    global wet_due_4
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    global wet_due_6
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    global wet_due_8
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global blocked_9_3
    global dirty_9
    global wet_due_10
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global blocked_11_3
    global dirty_11
    global wet_due_12
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global blocked_13_3
    global dirty_13
    global wet_due_14
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global blocked_15_3
    global dirty_15
    global wish_16
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global dirty_16
    global wet_due_17
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    global wet_due_19
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    global wet_due_21
    global wish_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    global wet_due_23
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    global dirty_24
    global wet_due_25
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global blocked_26_3
    global dirty_26
    global wet_due_27
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global blocked_28_3
    global dirty_28
    global wet_due_29
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    global dirty_30
    global wet_due_31
    global wet_due_32
    global wish_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global dirty_33
    global wet_due_34
    global wish_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global dirty_35
    global wet_due_36
    global wish_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global dirty_37
    global wet_due_38
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global dirty_39
    global wet_due_40
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global blocked_41_3
    global dirty_41
    global wet_due_42
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global blocked_43_3
    global dirty_43
    global wet_due_44
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global blocked_45_3
    global dirty_45
    global wet_due_46
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global blocked_47_3
    global dirty_47
    global wish_48
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global dirty_48
    global wet_due_49
    global wish_50
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global dirty_50
    global wet_due_51
    global wish_52
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global dirty_52
    global wet_due_53
    global wish_54
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global dirty_54
    global wet_due_55
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    global dirty_56
    global wet_due_57
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global blocked_58_3
    global dirty_58
    global wet_due_59
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global blocked_60_3
    global dirty_60
    global wet_due_61
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global blocked_62_3
    global dirty_62
    global wet_due_63
    global c_hay
    global c_wood
    global finish_sweep
    cost = get_cost(Entities.Carrot)
    c_hay = cost[Items.Hay]
    c_wood = cost[Items.Wood]
    lap = 0
    finish_sweep = False
    while num_items(Items.Wood) < 481649920:
        if not (lap % 9):
            wet_due_0 = True
            wet_due_8 = True
            wet_due_17 = True
            wet_due_25 = True
            wet_due_34 = True
            wet_due_42 = True
            wet_due_51 = True
            wet_due_59 = True
            wet_due_2 = True
            wet_due_10 = True
            wet_due_19 = True
            wet_due_27 = True
            wet_due_36 = True
            wet_due_44 = True
            wet_due_53 = True
            wet_due_61 = True
            wet_due_4 = True
            wet_due_12 = True
            wet_due_21 = True
            wet_due_29 = True
            wet_due_38 = True
            wet_due_46 = True
            wet_due_55 = True
            wet_due_63 = True
            wet_due_6 = True
            wet_due_14 = True
            wet_due_23 = True
            wet_due_31 = True
            wet_due_32 = True
            wet_due_40 = True
            wet_due_49 = True
            wet_due_57 = True
        lap += 1
        visit_fast_0()
        move(East)
        visit_fast_8()
        if dirty_9:
            move(North)
            visit_9()
            if dirty_16:
                move(South)
                move(East)
                visit_16()
                move(North)
            else:
                wish_16 = 0
                blocked_16_1 = False
                blocked_16_2 = False
                blocked_16_3 = False
                dirty_16 = False
                move(East)
        else:
            wish_9 = 0
            blocked_9_1 = False
            blocked_9_2 = False
            blocked_9_3 = False
            dirty_9 = False
            move(East)
            visit_16()
            move(North)
        visit_fast_17()
        move(East)
        visit_fast_25()
        if dirty_26:
            move(North)
            visit_26()
            if dirty_33:
                move(South)
                move(East)
                visit_33()
                move(North)
            else:
                wish_33 = 0
                blocked_33_1 = False
                blocked_33_2 = False
                blocked_33_3 = False
                dirty_33 = False
                move(East)
        else:
            wish_26 = 0
            blocked_26_1 = False
            blocked_26_2 = False
            blocked_26_3 = False
            dirty_26 = False
            move(East)
            visit_33()
            move(North)
        visit_fast_34()
        move(East)
        visit_fast_42()
        if dirty_43:
            move(North)
            visit_43()
            if dirty_50:
                move(South)
                move(East)
                visit_50()
                move(North)
            else:
                wish_50 = 0
                blocked_50_1 = False
                blocked_50_2 = False
                blocked_50_3 = False
                dirty_50 = False
                move(East)
        else:
            wish_43 = 0
            blocked_43_1 = False
            blocked_43_2 = False
            blocked_43_3 = False
            dirty_43 = False
            move(East)
            visit_50()
            move(North)
        visit_fast_51()
        move(East)
        visit_fast_59()
        if dirty_3:
            move(East)
            visit_3()
            if dirty_58:
                move(West)
                move(South)
                visit_58()
                move(East)
            else:
                wish_58 = 0
                blocked_58_1 = False
                blocked_58_2 = False
                blocked_58_3 = False
                dirty_58 = False
                move(South)
        else:
            wish_3 = 0
            blocked_3_1 = False
            blocked_3_2 = False
            blocked_3_3 = False
            dirty_3 = False
            move(South)
            visit_58()
            move(East)
        visit_fast_2()
        move(East)
        visit_fast_10()
        if dirty_11:
            move(North)
            visit_11()
            if dirty_18:
                move(South)
                move(East)
                visit_18()
                move(North)
            else:
                wish_18 = 0
                blocked_18_1 = False
                blocked_18_2 = False
                blocked_18_3 = False
                dirty_18 = False
                move(East)
        else:
            wish_11 = 0
            blocked_11_1 = False
            blocked_11_2 = False
            blocked_11_3 = False
            dirty_11 = False
            move(East)
            visit_18()
            move(North)
        visit_fast_19()
        move(East)
        visit_fast_27()
        if dirty_28:
            move(North)
            visit_28()
            if dirty_35:
                move(South)
                move(East)
                visit_35()
                move(North)
            else:
                wish_35 = 0
                blocked_35_1 = False
                blocked_35_2 = False
                blocked_35_3 = False
                dirty_35 = False
                move(East)
        else:
            wish_28 = 0
            blocked_28_1 = False
            blocked_28_2 = False
            blocked_28_3 = False
            dirty_28 = False
            move(East)
            visit_35()
            move(North)
        visit_fast_36()
        move(East)
        visit_fast_44()
        if dirty_45:
            move(North)
            visit_45()
            if dirty_52:
                move(South)
                move(East)
                visit_52()
                move(North)
            else:
                wish_52 = 0
                blocked_52_1 = False
                blocked_52_2 = False
                blocked_52_3 = False
                dirty_52 = False
                move(East)
        else:
            wish_45 = 0
            blocked_45_1 = False
            blocked_45_2 = False
            blocked_45_3 = False
            dirty_45 = False
            move(East)
            visit_52()
            move(North)
        visit_fast_53()
        move(East)
        visit_fast_61()
        if dirty_5:
            move(East)
            visit_5()
            if dirty_60:
                move(West)
                move(South)
                visit_60()
                move(East)
            else:
                wish_60 = 0
                blocked_60_1 = False
                blocked_60_2 = False
                blocked_60_3 = False
                dirty_60 = False
                move(South)
        else:
            wish_5 = 0
            blocked_5_1 = False
            blocked_5_2 = False
            blocked_5_3 = False
            dirty_5 = False
            move(South)
            visit_60()
            move(East)
        visit_fast_4()
        move(East)
        visit_fast_12()
        if dirty_13:
            move(North)
            visit_13()
            if dirty_20:
                move(South)
                move(East)
                visit_20()
                move(North)
            else:
                wish_20 = 0
                blocked_20_1 = False
                blocked_20_2 = False
                blocked_20_3 = False
                dirty_20 = False
                move(East)
        else:
            wish_13 = 0
            blocked_13_1 = False
            blocked_13_2 = False
            blocked_13_3 = False
            dirty_13 = False
            move(East)
            visit_20()
            move(North)
        visit_fast_21()
        move(East)
        visit_fast_29()
        if dirty_30:
            move(North)
            visit_30()
            if dirty_37:
                move(South)
                move(East)
                visit_37()
                move(North)
            else:
                wish_37 = 0
                blocked_37_1 = False
                blocked_37_2 = False
                blocked_37_3 = False
                dirty_37 = False
                move(East)
        else:
            wish_30 = 0
            blocked_30_1 = False
            blocked_30_2 = False
            blocked_30_3 = False
            dirty_30 = False
            move(East)
            visit_37()
            move(North)
        visit_fast_38()
        move(East)
        visit_fast_46()
        if dirty_47:
            move(North)
            visit_47()
            if dirty_54:
                move(South)
                move(East)
                visit_54()
                move(North)
            else:
                wish_54 = 0
                blocked_54_1 = False
                blocked_54_2 = False
                blocked_54_3 = False
                dirty_54 = False
                move(East)
        else:
            wish_47 = 0
            blocked_47_1 = False
            blocked_47_2 = False
            blocked_47_3 = False
            dirty_47 = False
            move(East)
            visit_54()
            move(North)
        visit_fast_55()
        move(East)
        visit_fast_63()
        if dirty_7:
            move(East)
            visit_7()
            if dirty_62:
                move(West)
                move(South)
                visit_62()
                move(East)
            else:
                wish_62 = 0
                blocked_62_1 = False
                blocked_62_2 = False
                blocked_62_3 = False
                dirty_62 = False
                move(South)
        else:
            wish_7 = 0
            blocked_7_1 = False
            blocked_7_2 = False
            blocked_7_3 = False
            dirty_7 = False
            move(South)
            visit_62()
            move(East)
        visit_fast_6()
        move(East)
        visit_fast_14()
        if dirty_15:
            move(North)
            visit_15()
            if dirty_22:
                move(South)
                move(East)
                visit_22()
                move(North)
            else:
                wish_22 = 0
                blocked_22_1 = False
                blocked_22_2 = False
                blocked_22_3 = False
                dirty_22 = False
                move(East)
        else:
            wish_15 = 0
            blocked_15_1 = False
            blocked_15_2 = False
            blocked_15_3 = False
            dirty_15 = False
            move(East)
            visit_22()
            move(North)
        visit_fast_23()
        move(East)
        visit_fast_31()
        if dirty_24:
            move(North)
            visit_24()
            if dirty_39:
                move(South)
                move(East)
                visit_39()
                move(North)
            else:
                wish_39 = 0
                blocked_39_1 = False
                blocked_39_2 = False
                blocked_39_3 = False
                dirty_39 = False
                move(East)
        else:
            wish_24 = 0
            blocked_24_1 = False
            blocked_24_2 = False
            blocked_24_3 = False
            dirty_24 = False
            move(East)
            visit_39()
            move(North)
        visit_fast_32()
        move(East)
        visit_fast_40()
        if dirty_41:
            move(North)
            visit_41()
            if dirty_48:
                move(South)
                move(East)
                visit_48()
                move(North)
            else:
                wish_48 = 0
                blocked_48_1 = False
                blocked_48_2 = False
                blocked_48_3 = False
                dirty_48 = False
                move(East)
        else:
            wish_41 = 0
            blocked_41_1 = False
            blocked_41_2 = False
            blocked_41_3 = False
            dirty_41 = False
            move(East)
            visit_48()
            move(North)
        visit_fast_49()
        move(East)
        visit_fast_57()
        if dirty_1:
            move(East)
            visit_1()
            if dirty_56:
                move(West)
                move(South)
                visit_56()
                move(East)
            else:
                wish_56 = 0
                blocked_56_1 = False
                blocked_56_2 = False
                blocked_56_3 = False
                dirty_56 = False
                move(South)
        else:
            wish_1 = 0
            blocked_1_1 = False
            blocked_1_2 = False
            blocked_1_3 = False
            dirty_1 = False
            move(South)
            visit_56()
            move(East)
    while True:
        if not (lap % 9):
            wet_due_0 = True
            wet_due_8 = True
            wet_due_17 = True
            wet_due_25 = True
            wet_due_34 = True
            wet_due_42 = True
            wet_due_51 = True
            wet_due_59 = True
            wet_due_2 = True
            wet_due_10 = True
            wet_due_19 = True
            wet_due_27 = True
            wet_due_36 = True
            wet_due_44 = True
            wet_due_53 = True
            wet_due_61 = True
            wet_due_4 = True
            wet_due_12 = True
            wet_due_21 = True
            wet_due_29 = True
            wet_due_38 = True
            wet_due_46 = True
            wet_due_55 = True
            wet_due_63 = True
            wet_due_6 = True
            wet_due_14 = True
            wet_due_23 = True
            wet_due_31 = True
            wet_due_32 = True
            wet_due_40 = True
            wet_due_49 = True
            wet_due_57 = True
        lap += 1
        plan_finish()
        if visit_0():
            return
        move(East)
        if visit_8():
            return
        if dirty_9:
            move(North)
            visit_9()
            if dirty_16:
                move(South)
                move(East)
                visit_16()
                move(North)
            else:
                wish_16 = 0
                blocked_16_1 = False
                blocked_16_2 = False
                blocked_16_3 = False
                dirty_16 = False
                move(East)
        else:
            wish_9 = 0
            blocked_9_1 = False
            blocked_9_2 = False
            blocked_9_3 = False
            dirty_9 = False
            move(East)
            visit_16()
            move(North)
        if visit_17():
            return
        move(East)
        if visit_25():
            return
        if dirty_26:
            move(North)
            visit_26()
            if dirty_33:
                move(South)
                move(East)
                visit_33()
                move(North)
            else:
                wish_33 = 0
                blocked_33_1 = False
                blocked_33_2 = False
                blocked_33_3 = False
                dirty_33 = False
                move(East)
        else:
            wish_26 = 0
            blocked_26_1 = False
            blocked_26_2 = False
            blocked_26_3 = False
            dirty_26 = False
            move(East)
            visit_33()
            move(North)
        if visit_34():
            return
        move(East)
        if visit_42():
            return
        if dirty_43:
            move(North)
            visit_43()
            if dirty_50:
                move(South)
                move(East)
                visit_50()
                move(North)
            else:
                wish_50 = 0
                blocked_50_1 = False
                blocked_50_2 = False
                blocked_50_3 = False
                dirty_50 = False
                move(East)
        else:
            wish_43 = 0
            blocked_43_1 = False
            blocked_43_2 = False
            blocked_43_3 = False
            dirty_43 = False
            move(East)
            visit_50()
            move(North)
        if visit_51():
            return
        move(East)
        if visit_59():
            return
        if dirty_3:
            move(East)
            visit_3()
            if dirty_58:
                move(West)
                move(South)
                visit_58()
                move(East)
            else:
                wish_58 = 0
                blocked_58_1 = False
                blocked_58_2 = False
                blocked_58_3 = False
                dirty_58 = False
                move(South)
        else:
            wish_3 = 0
            blocked_3_1 = False
            blocked_3_2 = False
            blocked_3_3 = False
            dirty_3 = False
            move(South)
            visit_58()
            move(East)
        if visit_2():
            return
        move(East)
        if visit_10():
            return
        if dirty_11:
            move(North)
            visit_11()
            if dirty_18:
                move(South)
                move(East)
                visit_18()
                move(North)
            else:
                wish_18 = 0
                blocked_18_1 = False
                blocked_18_2 = False
                blocked_18_3 = False
                dirty_18 = False
                move(East)
        else:
            wish_11 = 0
            blocked_11_1 = False
            blocked_11_2 = False
            blocked_11_3 = False
            dirty_11 = False
            move(East)
            visit_18()
            move(North)
        if visit_19():
            return
        move(East)
        if visit_27():
            return
        if dirty_28:
            move(North)
            visit_28()
            if dirty_35:
                move(South)
                move(East)
                visit_35()
                move(North)
            else:
                wish_35 = 0
                blocked_35_1 = False
                blocked_35_2 = False
                blocked_35_3 = False
                dirty_35 = False
                move(East)
        else:
            wish_28 = 0
            blocked_28_1 = False
            blocked_28_2 = False
            blocked_28_3 = False
            dirty_28 = False
            move(East)
            visit_35()
            move(North)
        if num_items(Items.Wood) >= 493500000:
            plan_finish()
        if visit_36():
            return
        move(East)
        if visit_44():
            return
        if dirty_45:
            move(North)
            visit_45()
            if dirty_52:
                move(South)
                move(East)
                visit_52()
                move(North)
            else:
                wish_52 = 0
                blocked_52_1 = False
                blocked_52_2 = False
                blocked_52_3 = False
                dirty_52 = False
                move(East)
        else:
            wish_45 = 0
            blocked_45_1 = False
            blocked_45_2 = False
            blocked_45_3 = False
            dirty_45 = False
            move(East)
            visit_52()
            move(North)
        if visit_53():
            return
        move(East)
        if visit_61():
            return
        if dirty_5:
            move(East)
            visit_5()
            if dirty_60:
                move(West)
                move(South)
                visit_60()
                move(East)
            else:
                wish_60 = 0
                blocked_60_1 = False
                blocked_60_2 = False
                blocked_60_3 = False
                dirty_60 = False
                move(South)
        else:
            wish_5 = 0
            blocked_5_1 = False
            blocked_5_2 = False
            blocked_5_3 = False
            dirty_5 = False
            move(South)
            visit_60()
            move(East)
        if visit_4():
            return
        move(East)
        if visit_12():
            return
        if dirty_13:
            move(North)
            visit_13()
            if dirty_20:
                move(South)
                move(East)
                visit_20()
                move(North)
            else:
                wish_20 = 0
                blocked_20_1 = False
                blocked_20_2 = False
                blocked_20_3 = False
                dirty_20 = False
                move(East)
        else:
            wish_13 = 0
            blocked_13_1 = False
            blocked_13_2 = False
            blocked_13_3 = False
            dirty_13 = False
            move(East)
            visit_20()
            move(North)
        if visit_21():
            return
        move(East)
        if visit_29():
            return
        if dirty_30:
            move(North)
            visit_30()
            if dirty_37:
                move(South)
                move(East)
                visit_37()
                move(North)
            else:
                wish_37 = 0
                blocked_37_1 = False
                blocked_37_2 = False
                blocked_37_3 = False
                dirty_37 = False
                move(East)
        else:
            wish_30 = 0
            blocked_30_1 = False
            blocked_30_2 = False
            blocked_30_3 = False
            dirty_30 = False
            move(East)
            visit_37()
            move(North)
        if visit_38():
            return
        move(East)
        if visit_46():
            return
        if dirty_47:
            move(North)
            visit_47()
            if dirty_54:
                move(South)
                move(East)
                visit_54()
                move(North)
            else:
                wish_54 = 0
                blocked_54_1 = False
                blocked_54_2 = False
                blocked_54_3 = False
                dirty_54 = False
                move(East)
        else:
            wish_47 = 0
            blocked_47_1 = False
            blocked_47_2 = False
            blocked_47_3 = False
            dirty_47 = False
            move(East)
            visit_54()
            move(North)
        if visit_55():
            return
        move(East)
        if visit_63():
            return
        if dirty_7:
            move(East)
            visit_7()
            if dirty_62:
                move(West)
                move(South)
                visit_62()
                move(East)
            else:
                wish_62 = 0
                blocked_62_1 = False
                blocked_62_2 = False
                blocked_62_3 = False
                dirty_62 = False
                move(South)
        else:
            wish_7 = 0
            blocked_7_1 = False
            blocked_7_2 = False
            blocked_7_3 = False
            dirty_7 = False
            move(South)
            visit_62()
            move(East)
        if num_items(Items.Wood) >= 493500000:
            plan_finish()
        if visit_6():
            return
        move(East)
        if visit_14():
            return
        if dirty_15:
            move(North)
            visit_15()
            if dirty_22:
                move(South)
                move(East)
                visit_22()
                move(North)
            else:
                wish_22 = 0
                blocked_22_1 = False
                blocked_22_2 = False
                blocked_22_3 = False
                dirty_22 = False
                move(East)
        else:
            wish_15 = 0
            blocked_15_1 = False
            blocked_15_2 = False
            blocked_15_3 = False
            dirty_15 = False
            move(East)
            visit_22()
            move(North)
        if visit_23():
            return
        move(East)
        if visit_31():
            return
        if dirty_24:
            move(North)
            visit_24()
            if dirty_39:
                move(South)
                move(East)
                visit_39()
                move(North)
            else:
                wish_39 = 0
                blocked_39_1 = False
                blocked_39_2 = False
                blocked_39_3 = False
                dirty_39 = False
                move(East)
        else:
            wish_24 = 0
            blocked_24_1 = False
            blocked_24_2 = False
            blocked_24_3 = False
            dirty_24 = False
            move(East)
            visit_39()
            move(North)
        if visit_32():
            return
        move(East)
        if visit_40():
            return
        if dirty_41:
            move(North)
            visit_41()
            if dirty_48:
                move(South)
                move(East)
                visit_48()
                move(North)
            else:
                wish_48 = 0
                blocked_48_1 = False
                blocked_48_2 = False
                blocked_48_3 = False
                dirty_48 = False
                move(East)
        else:
            wish_41 = 0
            blocked_41_1 = False
            blocked_41_2 = False
            blocked_41_3 = False
            dirty_41 = False
            move(East)
            visit_48()
            move(North)
        if visit_49():
            return
        move(East)
        if visit_57():
            return
        if dirty_1:
            move(East)
            visit_1()
            if dirty_56:
                move(West)
                move(South)
                visit_56()
                move(East)
            else:
                wish_56 = 0
                blocked_56_1 = False
                blocked_56_2 = False
                blocked_56_3 = False
                dirty_56 = False
                move(South)
        else:
            wish_1 = 0
            blocked_1_1 = False
            blocked_1_2 = False
            blocked_1_3 = False
            dirty_1 = False
            move(South)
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
    if growing_8:
        live += 1
    if growing_10:
        live += 1
    if growing_12:
        live += 1
    if growing_14:
        live += 1
    if growing_17:
        live += 1
    if growing_19:
        live += 1
    if growing_21:
        live += 1
    if growing_23:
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
    if growing_40:
        live += 1
    if growing_42:
        live += 1
    if growing_44:
        live += 1
    if growing_46:
        live += 1
    if growing_49:
        live += 1
    if growing_51:
        live += 1
    if growing_53:
        live += 1
    if growing_55:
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


def soak():
    while num_items(Items.Water) < 4:
        continue
    use_item(Items.Water, 4)


def visit_fast_0():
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
                continue
        harvest()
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
        return
    if wet_due_0:
        soak()
        wet_due_0 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_0 = 1
    growing_0 = True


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
                continue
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
        soak()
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
    global dirty_1
    c = wish_1
    needs_work = dirty_1
    wish_1 = 0
    blocked_1_1 = False
    blocked_1_2 = False
    blocked_1_3 = False
    dirty_1 = False
    if needs_work:
        e = entity_1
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


def visit_fast_2():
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
                continue
        harvest()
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
        return
    if wet_due_2:
        soak()
        wet_due_2 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_2 = 1
    growing_2 = True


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
                continue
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
        soak()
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
    global dirty_3
    c = wish_3
    needs_work = dirty_3
    wish_3 = 0
    blocked_3_1 = False
    blocked_3_2 = False
    blocked_3_3 = False
    dirty_3 = False
    if needs_work:
        e = entity_3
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


def visit_fast_4():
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
                continue
        harvest()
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
        return
    if wet_due_4:
        soak()
        wet_due_4 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_4 = 1
    growing_4 = True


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
                continue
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
        soak()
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
    global dirty_5
    c = wish_5
    needs_work = dirty_5
    wish_5 = 0
    blocked_5_1 = False
    blocked_5_2 = False
    blocked_5_3 = False
    dirty_5 = False
    if needs_work:
        e = entity_5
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


def visit_fast_6():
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
                continue
        harvest()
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
        return
    if wet_due_6:
        soak()
        wet_due_6 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_6 = 1
    growing_6 = True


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
                continue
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
        soak()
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
    global dirty_7
    c = wish_7
    needs_work = dirty_7
    wish_7 = 0
    blocked_7_1 = False
    blocked_7_2 = False
    blocked_7_3 = False
    dirty_7 = False
    if needs_work:
        e = entity_7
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


def visit_fast_8():
    global entity_8
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global growing_8
    global wet_due_8
    c = wish_8
    e = entity_8
    if growing_8:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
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
        growing_8 = False
        return
    if wet_due_8:
        soak()
        wet_due_8 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_8 = 1
    growing_8 = True


def visit_8():
    global entity_8
    global wish_8
    global blocked_8_1
    global blocked_8_2
    global growing_8
    global wet_due_8
    c = wish_8
    e = entity_8
    if growing_8:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_8 = 0
        blocked_8_1 = False
        blocked_8_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_8 = c
        growing_8 = False
        return False
    if finish_sweep:
        growing_8 = False
        entity_8 = e
        return False
    if wet_due_8:
        soak()
        wet_due_8 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_8 = 1
    growing_8 = True
    return False


def visit_9():
    global entity_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global blocked_9_3
    global soil_9
    global dirty_9
    c = wish_9
    needs_work = dirty_9
    wish_9 = 0
    blocked_9_1 = False
    blocked_9_2 = False
    blocked_9_3 = False
    dirty_9 = False
    if needs_work:
        e = entity_9
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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


def visit_fast_10():
    global entity_10
    global wish_10
    global blocked_10_1
    global blocked_10_2
    global growing_10
    global wet_due_10
    c = wish_10
    e = entity_10
    if growing_10:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_10 = 0
        blocked_10_1 = False
        blocked_10_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_10 = c
        growing_10 = False
        return
    if wet_due_10:
        soak()
        wet_due_10 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_10 = 1
    growing_10 = True


def visit_10():
    global entity_10
    global wish_10
    global blocked_10_1
    global blocked_10_2
    global growing_10
    global wet_due_10
    c = wish_10
    e = entity_10
    if growing_10:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_10 = 0
        blocked_10_1 = False
        blocked_10_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_10 = c
        growing_10 = False
        return False
    if finish_sweep:
        growing_10 = False
        entity_10 = e
        return False
    if wet_due_10:
        soak()
        wet_due_10 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_10 = 1
    growing_10 = True
    return False


def visit_11():
    global entity_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global blocked_11_3
    global soil_11
    global dirty_11
    c = wish_11
    needs_work = dirty_11
    wish_11 = 0
    blocked_11_1 = False
    blocked_11_2 = False
    blocked_11_3 = False
    dirty_11 = False
    if needs_work:
        e = entity_11
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_11:
                    till()
                    soil_11 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_11 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_11:
            till()
            soil_11 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_11 = c


def visit_fast_12():
    global entity_12
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global growing_12
    global wet_due_12
    c = wish_12
    e = entity_12
    if growing_12:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_12 = 0
        blocked_12_1 = False
        blocked_12_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_12 = c
        growing_12 = False
        return
    if wet_due_12:
        soak()
        wet_due_12 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_12 = 1
    growing_12 = True


def visit_12():
    global entity_12
    global wish_12
    global blocked_12_1
    global blocked_12_2
    global growing_12
    global wet_due_12
    c = wish_12
    e = entity_12
    if growing_12:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_12 = 0
        blocked_12_1 = False
        blocked_12_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_12 = c
        growing_12 = False
        return False
    if finish_sweep:
        growing_12 = False
        entity_12 = e
        return False
    if wet_due_12:
        soak()
        wet_due_12 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_12 = 1
    growing_12 = True
    return False


def visit_13():
    global entity_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global blocked_13_3
    global soil_13
    global dirty_13
    c = wish_13
    needs_work = dirty_13
    wish_13 = 0
    blocked_13_1 = False
    blocked_13_2 = False
    blocked_13_3 = False
    dirty_13 = False
    if needs_work:
        e = entity_13
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_13:
                    till()
                    soil_13 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_13 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_13:
            till()
            soil_13 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_13 = c


def visit_fast_14():
    global entity_14
    global wish_14
    global blocked_14_1
    global blocked_14_2
    global growing_14
    global wet_due_14
    c = wish_14
    e = entity_14
    if growing_14:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_14 = 0
        blocked_14_1 = False
        blocked_14_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_14 = c
        growing_14 = False
        return
    if wet_due_14:
        soak()
        wet_due_14 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_14 = 1
    growing_14 = True


def visit_14():
    global entity_14
    global wish_14
    global blocked_14_1
    global blocked_14_2
    global growing_14
    global wet_due_14
    c = wish_14
    e = entity_14
    if growing_14:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_14 = 0
        blocked_14_1 = False
        blocked_14_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_14 = c
        growing_14 = False
        return False
    if finish_sweep:
        growing_14 = False
        entity_14 = e
        return False
    if wet_due_14:
        soak()
        wet_due_14 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_14 = 1
    growing_14 = True
    return False


def visit_15():
    global entity_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global blocked_15_3
    global soil_15
    global dirty_15
    c = wish_15
    needs_work = dirty_15
    wish_15 = 0
    blocked_15_1 = False
    blocked_15_2 = False
    blocked_15_3 = False
    dirty_15 = False
    if needs_work:
        e = entity_15
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_15:
                    till()
                    soil_15 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_15 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_15:
            till()
            soil_15 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_15 = c


def visit_16():
    global entity_16
    global wish_16
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global soil_16
    global dirty_16
    c = wish_16
    needs_work = dirty_16
    wish_16 = 0
    blocked_16_1 = False
    blocked_16_2 = False
    blocked_16_3 = False
    dirty_16 = False
    if needs_work:
        e = entity_16
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_16:
                    till()
                    soil_16 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_16 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_16:
            till()
            soil_16 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_16 = c


def visit_fast_17():
    global entity_17
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global growing_17
    global wet_due_17
    c = wish_17
    e = entity_17
    if growing_17:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_17 = 0
        blocked_17_1 = False
        blocked_17_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_17 = c
        growing_17 = False
        return
    if wet_due_17:
        soak()
        wet_due_17 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_17 = 1
    growing_17 = True


def visit_17():
    global entity_17
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global growing_17
    global wet_due_17
    c = wish_17
    e = entity_17
    if growing_17:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_17 = 0
        blocked_17_1 = False
        blocked_17_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_17 = c
        growing_17 = False
        return False
    if finish_sweep:
        growing_17 = False
        entity_17 = e
        return False
    if wet_due_17:
        soak()
        wet_due_17 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_17 = 1
    growing_17 = True
    return False


def visit_18():
    global entity_18
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global soil_18
    global dirty_18
    c = wish_18
    needs_work = dirty_18
    wish_18 = 0
    blocked_18_1 = False
    blocked_18_2 = False
    blocked_18_3 = False
    dirty_18 = False
    if needs_work:
        e = entity_18
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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


def visit_fast_19():
    global entity_19
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global growing_19
    global wet_due_19
    c = wish_19
    e = entity_19
    if growing_19:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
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
        growing_19 = False
        return
    if wet_due_19:
        soak()
        wet_due_19 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_19 = 1
    growing_19 = True


def visit_19():
    global entity_19
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global growing_19
    global wet_due_19
    c = wish_19
    e = entity_19
    if growing_19:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_19 = 0
        blocked_19_1 = False
        blocked_19_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_19 = c
        growing_19 = False
        return False
    if finish_sweep:
        growing_19 = False
        entity_19 = e
        return False
    if wet_due_19:
        soak()
        wet_due_19 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_19 = 1
    growing_19 = True
    return False


def visit_20():
    global entity_20
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global soil_20
    global dirty_20
    c = wish_20
    needs_work = dirty_20
    wish_20 = 0
    blocked_20_1 = False
    blocked_20_2 = False
    blocked_20_3 = False
    dirty_20 = False
    if needs_work:
        e = entity_20
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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


def visit_fast_21():
    global entity_21
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global growing_21
    global wet_due_21
    c = wish_21
    e = entity_21
    if growing_21:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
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
        growing_21 = False
        return
    if wet_due_21:
        soak()
        wet_due_21 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_21 = 1
    growing_21 = True


def visit_21():
    global entity_21
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global growing_21
    global wet_due_21
    c = wish_21
    e = entity_21
    if growing_21:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_21 = 0
        blocked_21_1 = False
        blocked_21_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_21 = c
        growing_21 = False
        return False
    if finish_sweep:
        growing_21 = False
        entity_21 = e
        return False
    if wet_due_21:
        soak()
        wet_due_21 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_21 = 1
    growing_21 = True
    return False


def visit_22():
    global entity_22
    global wish_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global soil_22
    global dirty_22
    c = wish_22
    needs_work = dirty_22
    wish_22 = 0
    blocked_22_1 = False
    blocked_22_2 = False
    blocked_22_3 = False
    dirty_22 = False
    if needs_work:
        e = entity_22
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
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


def visit_fast_23():
    global entity_23
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global growing_23
    global wet_due_23
    c = wish_23
    e = entity_23
    if growing_23:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_23 = 0
        blocked_23_1 = False
        blocked_23_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_23 = c
        growing_23 = False
        return
    if wet_due_23:
        soak()
        wet_due_23 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_23 = 1
    growing_23 = True


def visit_23():
    global entity_23
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global growing_23
    global wet_due_23
    c = wish_23
    e = entity_23
    if growing_23:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_23 = 0
        blocked_23_1 = False
        blocked_23_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_23 = c
        growing_23 = False
        return False
    if finish_sweep:
        growing_23 = False
        entity_23 = e
        return False
    if wet_due_23:
        soak()
        wet_due_23 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_23 = 1
    growing_23 = True
    return False


def visit_24():
    global entity_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    global soil_24
    global dirty_24
    c = wish_24
    needs_work = dirty_24
    wish_24 = 0
    blocked_24_1 = False
    blocked_24_2 = False
    blocked_24_3 = False
    dirty_24 = False
    if needs_work:
        e = entity_24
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


def visit_fast_25():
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
                continue
        harvest()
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
        return
    if wet_due_25:
        soak()
        wet_due_25 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_25 = 1
    growing_25 = True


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
                continue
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
        soak()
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
    global dirty_26
    c = wish_26
    needs_work = dirty_26
    wish_26 = 0
    blocked_26_1 = False
    blocked_26_2 = False
    blocked_26_3 = False
    dirty_26 = False
    if needs_work:
        e = entity_26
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


def visit_fast_27():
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
                continue
        harvest()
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
        return
    if wet_due_27:
        soak()
        wet_due_27 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_27 = 1
    growing_27 = True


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
                continue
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
        soak()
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
    global dirty_28
    c = wish_28
    needs_work = dirty_28
    wish_28 = 0
    blocked_28_1 = False
    blocked_28_2 = False
    blocked_28_3 = False
    dirty_28 = False
    if needs_work:
        e = entity_28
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


def visit_fast_29():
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
                continue
        harvest()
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
        return
    if wet_due_29:
        soak()
        wet_due_29 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_29 = 1
    growing_29 = True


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
                continue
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
        soak()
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
    global dirty_30
    c = wish_30
    needs_work = dirty_30
    wish_30 = 0
    blocked_30_1 = False
    blocked_30_2 = False
    blocked_30_3 = False
    dirty_30 = False
    if needs_work:
        e = entity_30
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


def visit_fast_31():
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
                continue
        harvest()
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
        return
    if wet_due_31:
        soak()
        wet_due_31 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_31 = 1
    growing_31 = True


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
                continue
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
        soak()
        wet_due_31 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_31 = 1
    growing_31 = True
    return False


def visit_fast_32():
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
                continue
        harvest()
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
        return
    if wet_due_32:
        soak()
        wet_due_32 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_32 = 1
    growing_32 = True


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
                continue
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
        soak()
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
    global dirty_33
    c = wish_33
    needs_work = dirty_33
    wish_33 = 0
    blocked_33_1 = False
    blocked_33_2 = False
    blocked_33_3 = False
    dirty_33 = False
    if needs_work:
        e = entity_33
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


def visit_fast_34():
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
                continue
        harvest()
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
        return
    if wet_due_34:
        soak()
        wet_due_34 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_34 = 1
    growing_34 = True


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
                continue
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
        soak()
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
    global dirty_35
    c = wish_35
    needs_work = dirty_35
    wish_35 = 0
    blocked_35_1 = False
    blocked_35_2 = False
    blocked_35_3 = False
    dirty_35 = False
    if needs_work:
        e = entity_35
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


def visit_fast_36():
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
                continue
        harvest()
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
        return
    if wet_due_36:
        soak()
        wet_due_36 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_36 = 1
    growing_36 = True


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
                continue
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
        soak()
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
    global dirty_37
    c = wish_37
    needs_work = dirty_37
    wish_37 = 0
    blocked_37_1 = False
    blocked_37_2 = False
    blocked_37_3 = False
    dirty_37 = False
    if needs_work:
        e = entity_37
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


def visit_fast_38():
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
                continue
        harvest()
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
        return
    if wet_due_38:
        soak()
        wet_due_38 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_38 = 1
    growing_38 = True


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
                continue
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
        soak()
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
    global dirty_39
    c = wish_39
    needs_work = dirty_39
    wish_39 = 0
    blocked_39_1 = False
    blocked_39_2 = False
    blocked_39_3 = False
    dirty_39 = False
    if needs_work:
        e = entity_39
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


def visit_fast_40():
    global entity_40
    global wish_40
    global blocked_40_1
    global blocked_40_2
    global growing_40
    global wet_due_40
    c = wish_40
    e = entity_40
    if growing_40:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_40 = 0
        blocked_40_1 = False
        blocked_40_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_40 = c
        growing_40 = False
        return
    if wet_due_40:
        soak()
        wet_due_40 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_40 = 1
    growing_40 = True


def visit_40():
    global entity_40
    global wish_40
    global blocked_40_1
    global blocked_40_2
    global growing_40
    global wet_due_40
    c = wish_40
    e = entity_40
    if growing_40:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_40 = 0
        blocked_40_1 = False
        blocked_40_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_40 = c
        growing_40 = False
        return False
    if finish_sweep:
        growing_40 = False
        entity_40 = e
        return False
    if wet_due_40:
        soak()
        wet_due_40 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_40 = 1
    growing_40 = True
    return False


def visit_41():
    global entity_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global blocked_41_3
    global soil_41
    global dirty_41
    c = wish_41
    needs_work = dirty_41
    wish_41 = 0
    blocked_41_1 = False
    blocked_41_2 = False
    blocked_41_3 = False
    dirty_41 = False
    if needs_work:
        e = entity_41
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_41:
                    till()
                    soil_41 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_41 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_41:
            till()
            soil_41 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_41 = c


def visit_fast_42():
    global entity_42
    global wish_42
    global blocked_42_1
    global blocked_42_2
    global growing_42
    global wet_due_42
    c = wish_42
    e = entity_42
    if growing_42:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_42 = 0
        blocked_42_1 = False
        blocked_42_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_42 = c
        growing_42 = False
        return
    if wet_due_42:
        soak()
        wet_due_42 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_42 = 1
    growing_42 = True


def visit_42():
    global entity_42
    global wish_42
    global blocked_42_1
    global blocked_42_2
    global growing_42
    global wet_due_42
    c = wish_42
    e = entity_42
    if growing_42:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_42 = 0
        blocked_42_1 = False
        blocked_42_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_42 = c
        growing_42 = False
        return False
    if finish_sweep:
        growing_42 = False
        entity_42 = e
        return False
    if wet_due_42:
        soak()
        wet_due_42 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_42 = 1
    growing_42 = True
    return False


def visit_43():
    global entity_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global blocked_43_3
    global soil_43
    global dirty_43
    c = wish_43
    needs_work = dirty_43
    wish_43 = 0
    blocked_43_1 = False
    blocked_43_2 = False
    blocked_43_3 = False
    dirty_43 = False
    if needs_work:
        e = entity_43
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_43:
                    till()
                    soil_43 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_43 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_43:
            till()
            soil_43 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_43 = c


def visit_fast_44():
    global entity_44
    global wish_44
    global blocked_44_1
    global blocked_44_2
    global growing_44
    global wet_due_44
    c = wish_44
    e = entity_44
    if growing_44:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_44 = 0
        blocked_44_1 = False
        blocked_44_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_44 = c
        growing_44 = False
        return
    if wet_due_44:
        soak()
        wet_due_44 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_44 = 1
    growing_44 = True


def visit_44():
    global entity_44
    global wish_44
    global blocked_44_1
    global blocked_44_2
    global growing_44
    global wet_due_44
    c = wish_44
    e = entity_44
    if growing_44:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_44 = 0
        blocked_44_1 = False
        blocked_44_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_44 = c
        growing_44 = False
        return False
    if finish_sweep:
        growing_44 = False
        entity_44 = e
        return False
    if wet_due_44:
        soak()
        wet_due_44 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_44 = 1
    growing_44 = True
    return False


def visit_45():
    global entity_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global blocked_45_3
    global soil_45
    global dirty_45
    c = wish_45
    needs_work = dirty_45
    wish_45 = 0
    blocked_45_1 = False
    blocked_45_2 = False
    blocked_45_3 = False
    dirty_45 = False
    if needs_work:
        e = entity_45
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_45:
                    till()
                    soil_45 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_45 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_45:
            till()
            soil_45 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_45 = c


def visit_fast_46():
    global entity_46
    global wish_46
    global blocked_46_1
    global blocked_46_2
    global growing_46
    global wet_due_46
    c = wish_46
    e = entity_46
    if growing_46:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_46 = 0
        blocked_46_1 = False
        blocked_46_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_46 = c
        growing_46 = False
        return
    if wet_due_46:
        soak()
        wet_due_46 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_46 = 1
    growing_46 = True


def visit_46():
    global entity_46
    global wish_46
    global blocked_46_1
    global blocked_46_2
    global growing_46
    global wet_due_46
    c = wish_46
    e = entity_46
    if growing_46:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_46 = 0
        blocked_46_1 = False
        blocked_46_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_46 = c
        growing_46 = False
        return False
    if finish_sweep:
        growing_46 = False
        entity_46 = e
        return False
    if wet_due_46:
        soak()
        wet_due_46 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_46 = 1
    growing_46 = True
    return False


def visit_47():
    global entity_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global blocked_47_3
    global soil_47
    global dirty_47
    c = wish_47
    needs_work = dirty_47
    wish_47 = 0
    blocked_47_1 = False
    blocked_47_2 = False
    blocked_47_3 = False
    dirty_47 = False
    if needs_work:
        e = entity_47
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_47:
                    till()
                    soil_47 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_47 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_47:
            till()
            soil_47 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_47 = c


def visit_48():
    global entity_48
    global wish_48
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global soil_48
    global dirty_48
    c = wish_48
    needs_work = dirty_48
    wish_48 = 0
    blocked_48_1 = False
    blocked_48_2 = False
    blocked_48_3 = False
    dirty_48 = False
    if needs_work:
        e = entity_48
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_48:
                    till()
                    soil_48 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_48 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_48:
            till()
            soil_48 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_48 = c


def visit_fast_49():
    global entity_49
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global growing_49
    global wet_due_49
    c = wish_49
    e = entity_49
    if growing_49:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_49 = 0
        blocked_49_1 = False
        blocked_49_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_49 = c
        growing_49 = False
        return
    if wet_due_49:
        soak()
        wet_due_49 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_49 = 1
    growing_49 = True


def visit_49():
    global entity_49
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global growing_49
    global wet_due_49
    c = wish_49
    e = entity_49
    if growing_49:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_49 = 0
        blocked_49_1 = False
        blocked_49_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_49 = c
        growing_49 = False
        return False
    if finish_sweep:
        growing_49 = False
        entity_49 = e
        return False
    if wet_due_49:
        soak()
        wet_due_49 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_49 = 1
    growing_49 = True
    return False


def visit_50():
    global entity_50
    global wish_50
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global soil_50
    global dirty_50
    c = wish_50
    needs_work = dirty_50
    wish_50 = 0
    blocked_50_1 = False
    blocked_50_2 = False
    blocked_50_3 = False
    dirty_50 = False
    if needs_work:
        e = entity_50
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_50:
                    till()
                    soil_50 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_50 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_50:
            till()
            soil_50 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_50 = c


def visit_fast_51():
    global entity_51
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global growing_51
    global wet_due_51
    c = wish_51
    e = entity_51
    if growing_51:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_51 = 0
        blocked_51_1 = False
        blocked_51_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_51 = c
        growing_51 = False
        return
    if wet_due_51:
        soak()
        wet_due_51 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_51 = 1
    growing_51 = True


def visit_51():
    global entity_51
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global growing_51
    global wet_due_51
    c = wish_51
    e = entity_51
    if growing_51:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_51 = 0
        blocked_51_1 = False
        blocked_51_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_51 = c
        growing_51 = False
        return False
    if finish_sweep:
        growing_51 = False
        entity_51 = e
        return False
    if wet_due_51:
        soak()
        wet_due_51 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_51 = 1
    growing_51 = True
    return False


def visit_52():
    global entity_52
    global wish_52
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global soil_52
    global dirty_52
    c = wish_52
    needs_work = dirty_52
    wish_52 = 0
    blocked_52_1 = False
    blocked_52_2 = False
    blocked_52_3 = False
    dirty_52 = False
    if needs_work:
        e = entity_52
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_52:
                    till()
                    soil_52 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_52 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_52:
            till()
            soil_52 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_52 = c


def visit_fast_53():
    global entity_53
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global growing_53
    global wet_due_53
    c = wish_53
    e = entity_53
    if growing_53:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_53 = 0
        blocked_53_1 = False
        blocked_53_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_53 = c
        growing_53 = False
        return
    if wet_due_53:
        soak()
        wet_due_53 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_53 = 1
    growing_53 = True


def visit_53():
    global entity_53
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global growing_53
    global wet_due_53
    c = wish_53
    e = entity_53
    if growing_53:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_53 = 0
        blocked_53_1 = False
        blocked_53_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_53 = c
        growing_53 = False
        return False
    if finish_sweep:
        growing_53 = False
        entity_53 = e
        return False
    if wet_due_53:
        soak()
        wet_due_53 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_53 = 1
    growing_53 = True
    return False


def visit_54():
    global entity_54
    global wish_54
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global soil_54
    global dirty_54
    c = wish_54
    needs_work = dirty_54
    wish_54 = 0
    blocked_54_1 = False
    blocked_54_2 = False
    blocked_54_3 = False
    dirty_54 = False
    if needs_work:
        e = entity_54
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil_54:
                    till()
                    soil_54 = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity_54 = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil_54:
            till()
            soil_54 = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity_54 = c


def visit_fast_55():
    global entity_55
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global growing_55
    global wet_due_55
    c = wish_55
    e = entity_55
    if growing_55:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        wish_55 = 0
        blocked_55_1 = False
        blocked_55_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_55 = c
        growing_55 = False
        return
    if wet_due_55:
        soak()
        wet_due_55 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_55 = 1
    growing_55 = True


def visit_55():
    global entity_55
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global growing_55
    global wet_due_55
    c = wish_55
    e = entity_55
    if growing_55:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        wish_55 = 0
        blocked_55_1 = False
        blocked_55_2 = False
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity_55 = c
        growing_55 = False
        return False
    if finish_sweep:
        growing_55 = False
        entity_55 = e
        return False
    if wet_due_55:
        soak()
        wet_due_55 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_55 = 1
    growing_55 = True
    return False


def visit_56():
    global entity_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    global soil_56
    global dirty_56
    c = wish_56
    needs_work = dirty_56
    wish_56 = 0
    blocked_56_1 = False
    blocked_56_2 = False
    blocked_56_3 = False
    dirty_56 = False
    if needs_work:
        e = entity_56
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


def visit_fast_57():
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
                continue
        harvest()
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
        return
    if wet_due_57:
        soak()
        wet_due_57 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_57 = 1
    growing_57 = True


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
                continue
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
        soak()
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
    global dirty_58
    c = wish_58
    needs_work = dirty_58
    wish_58 = 0
    blocked_58_1 = False
    blocked_58_2 = False
    blocked_58_3 = False
    dirty_58 = False
    if needs_work:
        e = entity_58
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


def visit_fast_59():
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
                continue
        harvest()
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
        return
    if wet_due_59:
        soak()
        wet_due_59 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_59 = 1
    growing_59 = True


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
                continue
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
        soak()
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
    global dirty_60
    c = wish_60
    needs_work = dirty_60
    wish_60 = 0
    blocked_60_1 = False
    blocked_60_2 = False
    blocked_60_3 = False
    dirty_60 = False
    if needs_work:
        e = entity_60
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


def visit_fast_61():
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
                continue
        harvest()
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
        return
    if wet_due_61:
        soak()
        wet_due_61 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_61 = 1
    growing_61 = True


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
                continue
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
        soak()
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
    global dirty_62
    c = wish_62
    needs_work = dirty_62
    wish_62 = 0
    blocked_62_1 = False
    blocked_62_2 = False
    blocked_62_3 = False
    dirty_62 = False
    if needs_work:
        e = entity_62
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


def visit_fast_63():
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
                continue
        harvest()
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
        return
    if wet_due_63:
        soak()
        wet_due_63 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_63 = 1
    growing_63 = True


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
                continue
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
        soak()
        wet_due_63 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity_63 = 1
    growing_63 = True
    return False


def reject_core_carrot():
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
    global dirty_1
    global wish_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_1:
        return True
    wish_1 = 1
    dirty_1 = entity_1 != 1
    blocked_1_2 = True
    blocked_1_3 = True
    return False


def reject_1_2():
    global dirty_1
    global wish_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_2:
        return True
    wish_1 = 2
    dirty_1 = entity_1 != 2
    blocked_1_1 = True
    blocked_1_3 = True
    return False


def reject_1_3():
    global dirty_1
    global wish_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_3:
        return True
    if dirty_56 and not dirty_1 and entity_1 != 3:
        return True
    wish_1 = 3
    dirty_1 = entity_1 != 3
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
    global dirty_3
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_1:
        return True
    wish_3 = 1
    dirty_3 = entity_3 != 1
    blocked_3_2 = True
    blocked_3_3 = True
    return False


def reject_3_2():
    global dirty_3
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_2:
        return True
    wish_3 = 2
    dirty_3 = entity_3 != 2
    blocked_3_1 = True
    blocked_3_3 = True
    return False


def reject_3_3():
    global dirty_3
    global wish_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_3:
        return True
    if dirty_58 and not dirty_3 and entity_3 != 3:
        return True
    wish_3 = 3
    dirty_3 = entity_3 != 3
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
    global dirty_5
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_1:
        return True
    wish_5 = 1
    dirty_5 = entity_5 != 1
    blocked_5_2 = True
    blocked_5_3 = True
    return False


def reject_5_2():
    global dirty_5
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_2:
        return True
    wish_5 = 2
    dirty_5 = entity_5 != 2
    blocked_5_1 = True
    blocked_5_3 = True
    return False


def reject_5_3():
    global dirty_5
    global wish_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_3:
        return True
    if dirty_60 and not dirty_5 and entity_5 != 3:
        return True
    wish_5 = 3
    dirty_5 = entity_5 != 3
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
    global dirty_7
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_1:
        return True
    wish_7 = 1
    dirty_7 = entity_7 != 1
    blocked_7_2 = True
    blocked_7_3 = True
    return False


def reject_7_2():
    global dirty_7
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_2:
        return True
    wish_7 = 2
    dirty_7 = entity_7 != 2
    blocked_7_1 = True
    blocked_7_3 = True
    return False


def reject_7_3():
    global dirty_7
    global wish_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_3:
        return True
    if dirty_62 and not dirty_7 and entity_7 != 3:
        return True
    wish_7 = 3
    dirty_7 = entity_7 != 3
    blocked_7_1 = True
    blocked_7_2 = True
    return False


def reject_8_1():
    global wish_8
    global blocked_8_1
    global blocked_8_2
    if blocked_8_1:
        return True
    wish_8 = 1
    blocked_8_2 = True
    return False


def reject_8_2():
    global wish_8
    global blocked_8_1
    global blocked_8_2
    if blocked_8_2:
        return True
    wish_8 = 2
    blocked_8_1 = True
    return False


def reject_9_1():
    global dirty_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global blocked_9_3
    if blocked_9_1:
        return True
    wish_9 = 1
    dirty_9 = entity_9 != 1
    blocked_9_2 = True
    blocked_9_3 = True
    return False


def reject_9_2():
    global dirty_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global blocked_9_3
    if blocked_9_2:
        return True
    wish_9 = 2
    dirty_9 = entity_9 != 2
    blocked_9_1 = True
    blocked_9_3 = True
    return False


def reject_9_3():
    global dirty_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global blocked_9_3
    if blocked_9_3:
        return True
    if dirty_16 and not dirty_9 and entity_9 != 3:
        return True
    wish_9 = 3
    dirty_9 = entity_9 != 3
    blocked_9_1 = True
    blocked_9_2 = True
    return False


def reject_10_1():
    global wish_10
    global blocked_10_1
    global blocked_10_2
    if blocked_10_1:
        return True
    wish_10 = 1
    blocked_10_2 = True
    return False


def reject_10_2():
    global wish_10
    global blocked_10_1
    global blocked_10_2
    if blocked_10_2:
        return True
    wish_10 = 2
    blocked_10_1 = True
    return False


def reject_11_1():
    global dirty_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global blocked_11_3
    if blocked_11_1:
        return True
    wish_11 = 1
    dirty_11 = entity_11 != 1
    blocked_11_2 = True
    blocked_11_3 = True
    return False


def reject_11_2():
    global dirty_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global blocked_11_3
    if blocked_11_2:
        return True
    wish_11 = 2
    dirty_11 = entity_11 != 2
    blocked_11_1 = True
    blocked_11_3 = True
    return False


def reject_11_3():
    global dirty_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global blocked_11_3
    if blocked_11_3:
        return True
    if dirty_18 and not dirty_11 and entity_11 != 3:
        return True
    wish_11 = 3
    dirty_11 = entity_11 != 3
    blocked_11_1 = True
    blocked_11_2 = True
    return False


def reject_12_1():
    global wish_12
    global blocked_12_1
    global blocked_12_2
    if blocked_12_1:
        return True
    wish_12 = 1
    blocked_12_2 = True
    return False


def reject_12_2():
    global wish_12
    global blocked_12_1
    global blocked_12_2
    if blocked_12_2:
        return True
    wish_12 = 2
    blocked_12_1 = True
    return False


def reject_13_1():
    global dirty_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global blocked_13_3
    if blocked_13_1:
        return True
    wish_13 = 1
    dirty_13 = entity_13 != 1
    blocked_13_2 = True
    blocked_13_3 = True
    return False


def reject_13_2():
    global dirty_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global blocked_13_3
    if blocked_13_2:
        return True
    wish_13 = 2
    dirty_13 = entity_13 != 2
    blocked_13_1 = True
    blocked_13_3 = True
    return False


def reject_13_3():
    global dirty_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global blocked_13_3
    if blocked_13_3:
        return True
    if dirty_20 and not dirty_13 and entity_13 != 3:
        return True
    wish_13 = 3
    dirty_13 = entity_13 != 3
    blocked_13_1 = True
    blocked_13_2 = True
    return False


def reject_14_1():
    global wish_14
    global blocked_14_1
    global blocked_14_2
    if blocked_14_1:
        return True
    wish_14 = 1
    blocked_14_2 = True
    return False


def reject_14_2():
    global wish_14
    global blocked_14_1
    global blocked_14_2
    if blocked_14_2:
        return True
    wish_14 = 2
    blocked_14_1 = True
    return False


def reject_15_1():
    global dirty_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global blocked_15_3
    if blocked_15_1:
        return True
    wish_15 = 1
    dirty_15 = entity_15 != 1
    blocked_15_2 = True
    blocked_15_3 = True
    return False


def reject_15_2():
    global dirty_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global blocked_15_3
    if blocked_15_2:
        return True
    wish_15 = 2
    dirty_15 = entity_15 != 2
    blocked_15_1 = True
    blocked_15_3 = True
    return False


def reject_15_3():
    global dirty_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global blocked_15_3
    if blocked_15_3:
        return True
    if dirty_22 and not dirty_15 and entity_15 != 3:
        return True
    wish_15 = 3
    dirty_15 = entity_15 != 3
    blocked_15_1 = True
    blocked_15_2 = True
    return False


def reject_16_1():
    global dirty_16
    global wish_16
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    if blocked_16_1:
        return True
    wish_16 = 1
    dirty_16 = entity_16 != 1
    blocked_16_2 = True
    blocked_16_3 = True
    return False


def reject_16_2():
    global dirty_16
    global wish_16
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    if blocked_16_2:
        return True
    wish_16 = 2
    dirty_16 = entity_16 != 2
    blocked_16_1 = True
    blocked_16_3 = True
    return False


def reject_16_3():
    global dirty_16
    global wish_16
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    if blocked_16_3:
        return True
    if dirty_9 and not dirty_16 and entity_16 != 3:
        return True
    wish_16 = 3
    dirty_16 = entity_16 != 3
    blocked_16_1 = True
    blocked_16_2 = True
    return False


def reject_17_1():
    global wish_17
    global blocked_17_1
    global blocked_17_2
    if blocked_17_1:
        return True
    wish_17 = 1
    blocked_17_2 = True
    return False


def reject_17_2():
    global wish_17
    global blocked_17_1
    global blocked_17_2
    if blocked_17_2:
        return True
    wish_17 = 2
    blocked_17_1 = True
    return False


def reject_18_1():
    global dirty_18
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    if blocked_18_1:
        return True
    wish_18 = 1
    dirty_18 = entity_18 != 1
    blocked_18_2 = True
    blocked_18_3 = True
    return False


def reject_18_2():
    global dirty_18
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    if blocked_18_2:
        return True
    wish_18 = 2
    dirty_18 = entity_18 != 2
    blocked_18_1 = True
    blocked_18_3 = True
    return False


def reject_18_3():
    global dirty_18
    global wish_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    if blocked_18_3:
        return True
    if dirty_11 and not dirty_18 and entity_18 != 3:
        return True
    wish_18 = 3
    dirty_18 = entity_18 != 3
    blocked_18_1 = True
    blocked_18_2 = True
    return False


def reject_19_1():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    if blocked_19_1:
        return True
    wish_19 = 1
    blocked_19_2 = True
    return False


def reject_19_2():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    if blocked_19_2:
        return True
    wish_19 = 2
    blocked_19_1 = True
    return False


def reject_20_1():
    global dirty_20
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    if blocked_20_1:
        return True
    wish_20 = 1
    dirty_20 = entity_20 != 1
    blocked_20_2 = True
    blocked_20_3 = True
    return False


def reject_20_2():
    global dirty_20
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    if blocked_20_2:
        return True
    wish_20 = 2
    dirty_20 = entity_20 != 2
    blocked_20_1 = True
    blocked_20_3 = True
    return False


def reject_20_3():
    global dirty_20
    global wish_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    if blocked_20_3:
        return True
    if dirty_13 and not dirty_20 and entity_20 != 3:
        return True
    wish_20 = 3
    dirty_20 = entity_20 != 3
    blocked_20_1 = True
    blocked_20_2 = True
    return False


def reject_21_1():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    if blocked_21_1:
        return True
    wish_21 = 1
    blocked_21_2 = True
    return False


def reject_21_2():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    if blocked_21_2:
        return True
    wish_21 = 2
    blocked_21_1 = True
    return False


def reject_22_1():
    global dirty_22
    global wish_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    if blocked_22_1:
        return True
    wish_22 = 1
    dirty_22 = entity_22 != 1
    blocked_22_2 = True
    blocked_22_3 = True
    return False


def reject_22_2():
    global dirty_22
    global wish_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    if blocked_22_2:
        return True
    wish_22 = 2
    dirty_22 = entity_22 != 2
    blocked_22_1 = True
    blocked_22_3 = True
    return False


def reject_22_3():
    global dirty_22
    global wish_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    if blocked_22_3:
        return True
    if dirty_15 and not dirty_22 and entity_22 != 3:
        return True
    wish_22 = 3
    dirty_22 = entity_22 != 3
    blocked_22_1 = True
    blocked_22_2 = True
    return False


def reject_23_1():
    global wish_23
    global blocked_23_1
    global blocked_23_2
    if blocked_23_1:
        return True
    wish_23 = 1
    blocked_23_2 = True
    return False


def reject_23_2():
    global wish_23
    global blocked_23_1
    global blocked_23_2
    if blocked_23_2:
        return True
    wish_23 = 2
    blocked_23_1 = True
    return False


def reject_24_1():
    global dirty_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    if blocked_24_1:
        return True
    wish_24 = 1
    dirty_24 = entity_24 != 1
    blocked_24_2 = True
    blocked_24_3 = True
    return False


def reject_24_2():
    global dirty_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    if blocked_24_2:
        return True
    wish_24 = 2
    dirty_24 = entity_24 != 2
    blocked_24_1 = True
    blocked_24_3 = True
    return False


def reject_24_3():
    global dirty_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global blocked_24_3
    if blocked_24_3:
        return True
    if dirty_39 and not dirty_24 and entity_24 != 3:
        return True
    wish_24 = 3
    dirty_24 = entity_24 != 3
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
    global dirty_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global blocked_26_3
    if blocked_26_1:
        return True
    wish_26 = 1
    dirty_26 = entity_26 != 1
    blocked_26_2 = True
    blocked_26_3 = True
    return False


def reject_26_2():
    global dirty_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global blocked_26_3
    if blocked_26_2:
        return True
    wish_26 = 2
    dirty_26 = entity_26 != 2
    blocked_26_1 = True
    blocked_26_3 = True
    return False


def reject_26_3():
    global dirty_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global blocked_26_3
    if blocked_26_3:
        return True
    if dirty_33 and not dirty_26 and entity_26 != 3:
        return True
    wish_26 = 3
    dirty_26 = entity_26 != 3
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
    global dirty_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global blocked_28_3
    if blocked_28_1:
        return True
    wish_28 = 1
    dirty_28 = entity_28 != 1
    blocked_28_2 = True
    blocked_28_3 = True
    return False


def reject_28_2():
    global dirty_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global blocked_28_3
    if blocked_28_2:
        return True
    wish_28 = 2
    dirty_28 = entity_28 != 2
    blocked_28_1 = True
    blocked_28_3 = True
    return False


def reject_28_3():
    global dirty_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global blocked_28_3
    if blocked_28_3:
        return True
    if dirty_35 and not dirty_28 and entity_28 != 3:
        return True
    wish_28 = 3
    dirty_28 = entity_28 != 3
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
    global dirty_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    if blocked_30_1:
        return True
    wish_30 = 1
    dirty_30 = entity_30 != 1
    blocked_30_2 = True
    blocked_30_3 = True
    return False


def reject_30_2():
    global dirty_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    if blocked_30_2:
        return True
    wish_30 = 2
    dirty_30 = entity_30 != 2
    blocked_30_1 = True
    blocked_30_3 = True
    return False


def reject_30_3():
    global dirty_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global blocked_30_3
    if blocked_30_3:
        return True
    if dirty_37 and not dirty_30 and entity_30 != 3:
        return True
    wish_30 = 3
    dirty_30 = entity_30 != 3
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
    global dirty_33
    global wish_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_1:
        return True
    wish_33 = 1
    dirty_33 = entity_33 != 1
    blocked_33_2 = True
    blocked_33_3 = True
    return False


def reject_33_2():
    global dirty_33
    global wish_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_2:
        return True
    wish_33 = 2
    dirty_33 = entity_33 != 2
    blocked_33_1 = True
    blocked_33_3 = True
    return False


def reject_33_3():
    global dirty_33
    global wish_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_3:
        return True
    if dirty_26 and not dirty_33 and entity_33 != 3:
        return True
    wish_33 = 3
    dirty_33 = entity_33 != 3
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
    global dirty_35
    global wish_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_1:
        return True
    wish_35 = 1
    dirty_35 = entity_35 != 1
    blocked_35_2 = True
    blocked_35_3 = True
    return False


def reject_35_2():
    global dirty_35
    global wish_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_2:
        return True
    wish_35 = 2
    dirty_35 = entity_35 != 2
    blocked_35_1 = True
    blocked_35_3 = True
    return False


def reject_35_3():
    global dirty_35
    global wish_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_3:
        return True
    if dirty_28 and not dirty_35 and entity_35 != 3:
        return True
    wish_35 = 3
    dirty_35 = entity_35 != 3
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
    global dirty_37
    global wish_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_1:
        return True
    wish_37 = 1
    dirty_37 = entity_37 != 1
    blocked_37_2 = True
    blocked_37_3 = True
    return False


def reject_37_2():
    global dirty_37
    global wish_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_2:
        return True
    wish_37 = 2
    dirty_37 = entity_37 != 2
    blocked_37_1 = True
    blocked_37_3 = True
    return False


def reject_37_3():
    global dirty_37
    global wish_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_3:
        return True
    if dirty_30 and not dirty_37 and entity_37 != 3:
        return True
    wish_37 = 3
    dirty_37 = entity_37 != 3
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
    global dirty_39
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_1:
        return True
    wish_39 = 1
    dirty_39 = entity_39 != 1
    blocked_39_2 = True
    blocked_39_3 = True
    return False


def reject_39_2():
    global dirty_39
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_2:
        return True
    wish_39 = 2
    dirty_39 = entity_39 != 2
    blocked_39_1 = True
    blocked_39_3 = True
    return False


def reject_39_3():
    global dirty_39
    global wish_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_3:
        return True
    if dirty_24 and not dirty_39 and entity_39 != 3:
        return True
    wish_39 = 3
    dirty_39 = entity_39 != 3
    blocked_39_1 = True
    blocked_39_2 = True
    return False


def reject_40_1():
    global wish_40
    global blocked_40_1
    global blocked_40_2
    if blocked_40_1:
        return True
    wish_40 = 1
    blocked_40_2 = True
    return False


def reject_40_2():
    global wish_40
    global blocked_40_1
    global blocked_40_2
    if blocked_40_2:
        return True
    wish_40 = 2
    blocked_40_1 = True
    return False


def reject_41_1():
    global dirty_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global blocked_41_3
    if blocked_41_1:
        return True
    wish_41 = 1
    dirty_41 = entity_41 != 1
    blocked_41_2 = True
    blocked_41_3 = True
    return False


def reject_41_2():
    global dirty_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global blocked_41_3
    if blocked_41_2:
        return True
    wish_41 = 2
    dirty_41 = entity_41 != 2
    blocked_41_1 = True
    blocked_41_3 = True
    return False


def reject_41_3():
    global dirty_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global blocked_41_3
    if blocked_41_3:
        return True
    if dirty_48 and not dirty_41 and entity_41 != 3:
        return True
    wish_41 = 3
    dirty_41 = entity_41 != 3
    blocked_41_1 = True
    blocked_41_2 = True
    return False


def reject_42_1():
    global wish_42
    global blocked_42_1
    global blocked_42_2
    if blocked_42_1:
        return True
    wish_42 = 1
    blocked_42_2 = True
    return False


def reject_42_2():
    global wish_42
    global blocked_42_1
    global blocked_42_2
    if blocked_42_2:
        return True
    wish_42 = 2
    blocked_42_1 = True
    return False


def reject_43_1():
    global dirty_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global blocked_43_3
    if blocked_43_1:
        return True
    wish_43 = 1
    dirty_43 = entity_43 != 1
    blocked_43_2 = True
    blocked_43_3 = True
    return False


def reject_43_2():
    global dirty_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global blocked_43_3
    if blocked_43_2:
        return True
    wish_43 = 2
    dirty_43 = entity_43 != 2
    blocked_43_1 = True
    blocked_43_3 = True
    return False


def reject_43_3():
    global dirty_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global blocked_43_3
    if blocked_43_3:
        return True
    if dirty_50 and not dirty_43 and entity_43 != 3:
        return True
    wish_43 = 3
    dirty_43 = entity_43 != 3
    blocked_43_1 = True
    blocked_43_2 = True
    return False


def reject_44_1():
    global wish_44
    global blocked_44_1
    global blocked_44_2
    if blocked_44_1:
        return True
    wish_44 = 1
    blocked_44_2 = True
    return False


def reject_44_2():
    global wish_44
    global blocked_44_1
    global blocked_44_2
    if blocked_44_2:
        return True
    wish_44 = 2
    blocked_44_1 = True
    return False


def reject_45_1():
    global dirty_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global blocked_45_3
    if blocked_45_1:
        return True
    wish_45 = 1
    dirty_45 = entity_45 != 1
    blocked_45_2 = True
    blocked_45_3 = True
    return False


def reject_45_2():
    global dirty_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global blocked_45_3
    if blocked_45_2:
        return True
    wish_45 = 2
    dirty_45 = entity_45 != 2
    blocked_45_1 = True
    blocked_45_3 = True
    return False


def reject_45_3():
    global dirty_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global blocked_45_3
    if blocked_45_3:
        return True
    if dirty_52 and not dirty_45 and entity_45 != 3:
        return True
    wish_45 = 3
    dirty_45 = entity_45 != 3
    blocked_45_1 = True
    blocked_45_2 = True
    return False


def reject_46_1():
    global wish_46
    global blocked_46_1
    global blocked_46_2
    if blocked_46_1:
        return True
    wish_46 = 1
    blocked_46_2 = True
    return False


def reject_46_2():
    global wish_46
    global blocked_46_1
    global blocked_46_2
    if blocked_46_2:
        return True
    wish_46 = 2
    blocked_46_1 = True
    return False


def reject_47_1():
    global dirty_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global blocked_47_3
    if blocked_47_1:
        return True
    wish_47 = 1
    dirty_47 = entity_47 != 1
    blocked_47_2 = True
    blocked_47_3 = True
    return False


def reject_47_2():
    global dirty_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global blocked_47_3
    if blocked_47_2:
        return True
    wish_47 = 2
    dirty_47 = entity_47 != 2
    blocked_47_1 = True
    blocked_47_3 = True
    return False


def reject_47_3():
    global dirty_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global blocked_47_3
    if blocked_47_3:
        return True
    if dirty_54 and not dirty_47 and entity_47 != 3:
        return True
    wish_47 = 3
    dirty_47 = entity_47 != 3
    blocked_47_1 = True
    blocked_47_2 = True
    return False


def reject_48_1():
    global dirty_48
    global wish_48
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    if blocked_48_1:
        return True
    wish_48 = 1
    dirty_48 = entity_48 != 1
    blocked_48_2 = True
    blocked_48_3 = True
    return False


def reject_48_2():
    global dirty_48
    global wish_48
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    if blocked_48_2:
        return True
    wish_48 = 2
    dirty_48 = entity_48 != 2
    blocked_48_1 = True
    blocked_48_3 = True
    return False


def reject_48_3():
    global dirty_48
    global wish_48
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    if blocked_48_3:
        return True
    if dirty_41 and not dirty_48 and entity_48 != 3:
        return True
    wish_48 = 3
    dirty_48 = entity_48 != 3
    blocked_48_1 = True
    blocked_48_2 = True
    return False


def reject_49_1():
    global wish_49
    global blocked_49_1
    global blocked_49_2
    if blocked_49_1:
        return True
    wish_49 = 1
    blocked_49_2 = True
    return False


def reject_49_2():
    global wish_49
    global blocked_49_1
    global blocked_49_2
    if blocked_49_2:
        return True
    wish_49 = 2
    blocked_49_1 = True
    return False


def reject_50_1():
    global dirty_50
    global wish_50
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    if blocked_50_1:
        return True
    wish_50 = 1
    dirty_50 = entity_50 != 1
    blocked_50_2 = True
    blocked_50_3 = True
    return False


def reject_50_2():
    global dirty_50
    global wish_50
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    if blocked_50_2:
        return True
    wish_50 = 2
    dirty_50 = entity_50 != 2
    blocked_50_1 = True
    blocked_50_3 = True
    return False


def reject_50_3():
    global dirty_50
    global wish_50
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    if blocked_50_3:
        return True
    if dirty_43 and not dirty_50 and entity_50 != 3:
        return True
    wish_50 = 3
    dirty_50 = entity_50 != 3
    blocked_50_1 = True
    blocked_50_2 = True
    return False


def reject_51_1():
    global wish_51
    global blocked_51_1
    global blocked_51_2
    if blocked_51_1:
        return True
    wish_51 = 1
    blocked_51_2 = True
    return False


def reject_51_2():
    global wish_51
    global blocked_51_1
    global blocked_51_2
    if blocked_51_2:
        return True
    wish_51 = 2
    blocked_51_1 = True
    return False


def reject_52_1():
    global dirty_52
    global wish_52
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    if blocked_52_1:
        return True
    wish_52 = 1
    dirty_52 = entity_52 != 1
    blocked_52_2 = True
    blocked_52_3 = True
    return False


def reject_52_2():
    global dirty_52
    global wish_52
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    if blocked_52_2:
        return True
    wish_52 = 2
    dirty_52 = entity_52 != 2
    blocked_52_1 = True
    blocked_52_3 = True
    return False


def reject_52_3():
    global dirty_52
    global wish_52
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    if blocked_52_3:
        return True
    if dirty_45 and not dirty_52 and entity_52 != 3:
        return True
    wish_52 = 3
    dirty_52 = entity_52 != 3
    blocked_52_1 = True
    blocked_52_2 = True
    return False


def reject_53_1():
    global wish_53
    global blocked_53_1
    global blocked_53_2
    if blocked_53_1:
        return True
    wish_53 = 1
    blocked_53_2 = True
    return False


def reject_53_2():
    global wish_53
    global blocked_53_1
    global blocked_53_2
    if blocked_53_2:
        return True
    wish_53 = 2
    blocked_53_1 = True
    return False


def reject_54_1():
    global dirty_54
    global wish_54
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    if blocked_54_1:
        return True
    wish_54 = 1
    dirty_54 = entity_54 != 1
    blocked_54_2 = True
    blocked_54_3 = True
    return False


def reject_54_2():
    global dirty_54
    global wish_54
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    if blocked_54_2:
        return True
    wish_54 = 2
    dirty_54 = entity_54 != 2
    blocked_54_1 = True
    blocked_54_3 = True
    return False


def reject_54_3():
    global dirty_54
    global wish_54
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    if blocked_54_3:
        return True
    if dirty_47 and not dirty_54 and entity_54 != 3:
        return True
    wish_54 = 3
    dirty_54 = entity_54 != 3
    blocked_54_1 = True
    blocked_54_2 = True
    return False


def reject_55_1():
    global wish_55
    global blocked_55_1
    global blocked_55_2
    if blocked_55_1:
        return True
    wish_55 = 1
    blocked_55_2 = True
    return False


def reject_55_2():
    global wish_55
    global blocked_55_1
    global blocked_55_2
    if blocked_55_2:
        return True
    wish_55 = 2
    blocked_55_1 = True
    return False


def reject_56_1():
    global dirty_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    if blocked_56_1:
        return True
    wish_56 = 1
    dirty_56 = entity_56 != 1
    blocked_56_2 = True
    blocked_56_3 = True
    return False


def reject_56_2():
    global dirty_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    if blocked_56_2:
        return True
    wish_56 = 2
    dirty_56 = entity_56 != 2
    blocked_56_1 = True
    blocked_56_3 = True
    return False


def reject_56_3():
    global dirty_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global blocked_56_3
    if blocked_56_3:
        return True
    if dirty_1 and not dirty_56 and entity_56 != 3:
        return True
    wish_56 = 3
    dirty_56 = entity_56 != 3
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
    global dirty_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global blocked_58_3
    if blocked_58_1:
        return True
    wish_58 = 1
    dirty_58 = entity_58 != 1
    blocked_58_2 = True
    blocked_58_3 = True
    return False


def reject_58_2():
    global dirty_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global blocked_58_3
    if blocked_58_2:
        return True
    wish_58 = 2
    dirty_58 = entity_58 != 2
    blocked_58_1 = True
    blocked_58_3 = True
    return False


def reject_58_3():
    global dirty_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global blocked_58_3
    if blocked_58_3:
        return True
    if dirty_3 and not dirty_58 and entity_58 != 3:
        return True
    wish_58 = 3
    dirty_58 = entity_58 != 3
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
    global dirty_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global blocked_60_3
    if blocked_60_1:
        return True
    wish_60 = 1
    dirty_60 = entity_60 != 1
    blocked_60_2 = True
    blocked_60_3 = True
    return False


def reject_60_2():
    global dirty_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global blocked_60_3
    if blocked_60_2:
        return True
    wish_60 = 2
    dirty_60 = entity_60 != 2
    blocked_60_1 = True
    blocked_60_3 = True
    return False


def reject_60_3():
    global dirty_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global blocked_60_3
    if blocked_60_3:
        return True
    if dirty_5 and not dirty_60 and entity_60 != 3:
        return True
    wish_60 = 3
    dirty_60 = entity_60 != 3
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
    global dirty_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global blocked_62_3
    if blocked_62_1:
        return True
    wish_62 = 1
    dirty_62 = entity_62 != 1
    blocked_62_2 = True
    blocked_62_3 = True
    return False


def reject_62_2():
    global dirty_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global blocked_62_3
    if blocked_62_2:
        return True
    wish_62 = 2
    dirty_62 = entity_62 != 2
    blocked_62_1 = True
    blocked_62_3 = True
    return False


def reject_62_3():
    global dirty_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global blocked_62_3
    if blocked_62_3:
        return True
    if dirty_7 and not dirty_62 and entity_62 != 3:
        return True
    wish_62 = 3
    dirty_62 = entity_62 != 3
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
    (Entities.Carrot, (0, 0)): reject_core_carrot,
    (Entities.Grass, (0, 1)): reject_1_1,
    (Entities.Bush, (0, 1)): reject_1_2,
    (Entities.Carrot, (0, 1)): reject_1_3,
    (Entities.Grass, (0, 2)): reject_2_1,
    (Entities.Bush, (0, 2)): reject_2_2,
    (Entities.Carrot, (0, 2)): reject_core_carrot,
    (Entities.Grass, (0, 3)): reject_3_1,
    (Entities.Bush, (0, 3)): reject_3_2,
    (Entities.Carrot, (0, 3)): reject_3_3,
    (Entities.Grass, (0, 4)): reject_4_1,
    (Entities.Bush, (0, 4)): reject_4_2,
    (Entities.Carrot, (0, 4)): reject_core_carrot,
    (Entities.Grass, (0, 5)): reject_5_1,
    (Entities.Bush, (0, 5)): reject_5_2,
    (Entities.Carrot, (0, 5)): reject_5_3,
    (Entities.Grass, (0, 6)): reject_6_1,
    (Entities.Bush, (0, 6)): reject_6_2,
    (Entities.Carrot, (0, 6)): reject_core_carrot,
    (Entities.Grass, (0, 7)): reject_7_1,
    (Entities.Bush, (0, 7)): reject_7_2,
    (Entities.Carrot, (0, 7)): reject_7_3,
    (Entities.Grass, (1, 0)): reject_8_1,
    (Entities.Bush, (1, 0)): reject_8_2,
    (Entities.Carrot, (1, 0)): reject_core_carrot,
    (Entities.Grass, (1, 1)): reject_9_1,
    (Entities.Bush, (1, 1)): reject_9_2,
    (Entities.Carrot, (1, 1)): reject_9_3,
    (Entities.Grass, (1, 2)): reject_10_1,
    (Entities.Bush, (1, 2)): reject_10_2,
    (Entities.Carrot, (1, 2)): reject_core_carrot,
    (Entities.Grass, (1, 3)): reject_11_1,
    (Entities.Bush, (1, 3)): reject_11_2,
    (Entities.Carrot, (1, 3)): reject_11_3,
    (Entities.Grass, (1, 4)): reject_12_1,
    (Entities.Bush, (1, 4)): reject_12_2,
    (Entities.Carrot, (1, 4)): reject_core_carrot,
    (Entities.Grass, (1, 5)): reject_13_1,
    (Entities.Bush, (1, 5)): reject_13_2,
    (Entities.Carrot, (1, 5)): reject_13_3,
    (Entities.Grass, (1, 6)): reject_14_1,
    (Entities.Bush, (1, 6)): reject_14_2,
    (Entities.Carrot, (1, 6)): reject_core_carrot,
    (Entities.Grass, (1, 7)): reject_15_1,
    (Entities.Bush, (1, 7)): reject_15_2,
    (Entities.Carrot, (1, 7)): reject_15_3,
    (Entities.Grass, (2, 0)): reject_16_1,
    (Entities.Bush, (2, 0)): reject_16_2,
    (Entities.Carrot, (2, 0)): reject_16_3,
    (Entities.Grass, (2, 1)): reject_17_1,
    (Entities.Bush, (2, 1)): reject_17_2,
    (Entities.Carrot, (2, 1)): reject_core_carrot,
    (Entities.Grass, (2, 2)): reject_18_1,
    (Entities.Bush, (2, 2)): reject_18_2,
    (Entities.Carrot, (2, 2)): reject_18_3,
    (Entities.Grass, (2, 3)): reject_19_1,
    (Entities.Bush, (2, 3)): reject_19_2,
    (Entities.Carrot, (2, 3)): reject_core_carrot,
    (Entities.Grass, (2, 4)): reject_20_1,
    (Entities.Bush, (2, 4)): reject_20_2,
    (Entities.Carrot, (2, 4)): reject_20_3,
    (Entities.Grass, (2, 5)): reject_21_1,
    (Entities.Bush, (2, 5)): reject_21_2,
    (Entities.Carrot, (2, 5)): reject_core_carrot,
    (Entities.Grass, (2, 6)): reject_22_1,
    (Entities.Bush, (2, 6)): reject_22_2,
    (Entities.Carrot, (2, 6)): reject_22_3,
    (Entities.Grass, (2, 7)): reject_23_1,
    (Entities.Bush, (2, 7)): reject_23_2,
    (Entities.Carrot, (2, 7)): reject_core_carrot,
    (Entities.Grass, (3, 0)): reject_24_1,
    (Entities.Bush, (3, 0)): reject_24_2,
    (Entities.Carrot, (3, 0)): reject_24_3,
    (Entities.Grass, (3, 1)): reject_25_1,
    (Entities.Bush, (3, 1)): reject_25_2,
    (Entities.Carrot, (3, 1)): reject_core_carrot,
    (Entities.Grass, (3, 2)): reject_26_1,
    (Entities.Bush, (3, 2)): reject_26_2,
    (Entities.Carrot, (3, 2)): reject_26_3,
    (Entities.Grass, (3, 3)): reject_27_1,
    (Entities.Bush, (3, 3)): reject_27_2,
    (Entities.Carrot, (3, 3)): reject_core_carrot,
    (Entities.Grass, (3, 4)): reject_28_1,
    (Entities.Bush, (3, 4)): reject_28_2,
    (Entities.Carrot, (3, 4)): reject_28_3,
    (Entities.Grass, (3, 5)): reject_29_1,
    (Entities.Bush, (3, 5)): reject_29_2,
    (Entities.Carrot, (3, 5)): reject_core_carrot,
    (Entities.Grass, (3, 6)): reject_30_1,
    (Entities.Bush, (3, 6)): reject_30_2,
    (Entities.Carrot, (3, 6)): reject_30_3,
    (Entities.Grass, (3, 7)): reject_31_1,
    (Entities.Bush, (3, 7)): reject_31_2,
    (Entities.Carrot, (3, 7)): reject_core_carrot,
    (Entities.Grass, (4, 0)): reject_32_1,
    (Entities.Bush, (4, 0)): reject_32_2,
    (Entities.Carrot, (4, 0)): reject_core_carrot,
    (Entities.Grass, (4, 1)): reject_33_1,
    (Entities.Bush, (4, 1)): reject_33_2,
    (Entities.Carrot, (4, 1)): reject_33_3,
    (Entities.Grass, (4, 2)): reject_34_1,
    (Entities.Bush, (4, 2)): reject_34_2,
    (Entities.Carrot, (4, 2)): reject_core_carrot,
    (Entities.Grass, (4, 3)): reject_35_1,
    (Entities.Bush, (4, 3)): reject_35_2,
    (Entities.Carrot, (4, 3)): reject_35_3,
    (Entities.Grass, (4, 4)): reject_36_1,
    (Entities.Bush, (4, 4)): reject_36_2,
    (Entities.Carrot, (4, 4)): reject_core_carrot,
    (Entities.Grass, (4, 5)): reject_37_1,
    (Entities.Bush, (4, 5)): reject_37_2,
    (Entities.Carrot, (4, 5)): reject_37_3,
    (Entities.Grass, (4, 6)): reject_38_1,
    (Entities.Bush, (4, 6)): reject_38_2,
    (Entities.Carrot, (4, 6)): reject_core_carrot,
    (Entities.Grass, (4, 7)): reject_39_1,
    (Entities.Bush, (4, 7)): reject_39_2,
    (Entities.Carrot, (4, 7)): reject_39_3,
    (Entities.Grass, (5, 0)): reject_40_1,
    (Entities.Bush, (5, 0)): reject_40_2,
    (Entities.Carrot, (5, 0)): reject_core_carrot,
    (Entities.Grass, (5, 1)): reject_41_1,
    (Entities.Bush, (5, 1)): reject_41_2,
    (Entities.Carrot, (5, 1)): reject_41_3,
    (Entities.Grass, (5, 2)): reject_42_1,
    (Entities.Bush, (5, 2)): reject_42_2,
    (Entities.Carrot, (5, 2)): reject_core_carrot,
    (Entities.Grass, (5, 3)): reject_43_1,
    (Entities.Bush, (5, 3)): reject_43_2,
    (Entities.Carrot, (5, 3)): reject_43_3,
    (Entities.Grass, (5, 4)): reject_44_1,
    (Entities.Bush, (5, 4)): reject_44_2,
    (Entities.Carrot, (5, 4)): reject_core_carrot,
    (Entities.Grass, (5, 5)): reject_45_1,
    (Entities.Bush, (5, 5)): reject_45_2,
    (Entities.Carrot, (5, 5)): reject_45_3,
    (Entities.Grass, (5, 6)): reject_46_1,
    (Entities.Bush, (5, 6)): reject_46_2,
    (Entities.Carrot, (5, 6)): reject_core_carrot,
    (Entities.Grass, (5, 7)): reject_47_1,
    (Entities.Bush, (5, 7)): reject_47_2,
    (Entities.Carrot, (5, 7)): reject_47_3,
    (Entities.Grass, (6, 0)): reject_48_1,
    (Entities.Bush, (6, 0)): reject_48_2,
    (Entities.Carrot, (6, 0)): reject_48_3,
    (Entities.Grass, (6, 1)): reject_49_1,
    (Entities.Bush, (6, 1)): reject_49_2,
    (Entities.Carrot, (6, 1)): reject_core_carrot,
    (Entities.Grass, (6, 2)): reject_50_1,
    (Entities.Bush, (6, 2)): reject_50_2,
    (Entities.Carrot, (6, 2)): reject_50_3,
    (Entities.Grass, (6, 3)): reject_51_1,
    (Entities.Bush, (6, 3)): reject_51_2,
    (Entities.Carrot, (6, 3)): reject_core_carrot,
    (Entities.Grass, (6, 4)): reject_52_1,
    (Entities.Bush, (6, 4)): reject_52_2,
    (Entities.Carrot, (6, 4)): reject_52_3,
    (Entities.Grass, (6, 5)): reject_53_1,
    (Entities.Bush, (6, 5)): reject_53_2,
    (Entities.Carrot, (6, 5)): reject_core_carrot,
    (Entities.Grass, (6, 6)): reject_54_1,
    (Entities.Bush, (6, 6)): reject_54_2,
    (Entities.Carrot, (6, 6)): reject_54_3,
    (Entities.Grass, (6, 7)): reject_55_1,
    (Entities.Bush, (6, 7)): reject_55_2,
    (Entities.Carrot, (6, 7)): reject_core_carrot,
    (Entities.Grass, (7, 0)): reject_56_1,
    (Entities.Bush, (7, 0)): reject_56_2,
    (Entities.Carrot, (7, 0)): reject_56_3,
    (Entities.Grass, (7, 1)): reject_57_1,
    (Entities.Bush, (7, 1)): reject_57_2,
    (Entities.Carrot, (7, 1)): reject_core_carrot,
    (Entities.Grass, (7, 2)): reject_58_1,
    (Entities.Bush, (7, 2)): reject_58_2,
    (Entities.Carrot, (7, 2)): reject_58_3,
    (Entities.Grass, (7, 3)): reject_59_1,
    (Entities.Bush, (7, 3)): reject_59_2,
    (Entities.Carrot, (7, 3)): reject_core_carrot,
    (Entities.Grass, (7, 4)): reject_60_1,
    (Entities.Bush, (7, 4)): reject_60_2,
    (Entities.Carrot, (7, 4)): reject_60_3,
    (Entities.Grass, (7, 5)): reject_61_1,
    (Entities.Bush, (7, 5)): reject_61_2,
    (Entities.Carrot, (7, 5)): reject_core_carrot,
    (Entities.Grass, (7, 6)): reject_62_1,
    (Entities.Bush, (7, 6)): reject_62_2,
    (Entities.Carrot, (7, 6)): reject_62_3,
    (Entities.Grass, (7, 7)): reject_63_1,
    (Entities.Bush, (7, 7)): reject_63_2,
    (Entities.Carrot, (7, 7)): reject_core_carrot,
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
dirty_1 = False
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
dirty_3 = False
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
dirty_5 = False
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
dirty_7 = False
soil_7 = False
entity_8 = 1
wish_8 = 0
blocked_8_1 = False
blocked_8_2 = False
growing_8 = False
wet_due_8 = True
entity_9 = 1
wish_9 = 0
blocked_9_1 = False
blocked_9_2 = False
blocked_9_3 = False
dirty_9 = False
soil_9 = False
entity_10 = 1
wish_10 = 0
blocked_10_1 = False
blocked_10_2 = False
growing_10 = False
wet_due_10 = True
entity_11 = 1
wish_11 = 0
blocked_11_1 = False
blocked_11_2 = False
blocked_11_3 = False
dirty_11 = False
soil_11 = False
entity_12 = 1
wish_12 = 0
blocked_12_1 = False
blocked_12_2 = False
growing_12 = False
wet_due_12 = True
entity_13 = 1
wish_13 = 0
blocked_13_1 = False
blocked_13_2 = False
blocked_13_3 = False
dirty_13 = False
soil_13 = False
entity_14 = 1
wish_14 = 0
blocked_14_1 = False
blocked_14_2 = False
growing_14 = False
wet_due_14 = True
entity_15 = 1
wish_15 = 0
blocked_15_1 = False
blocked_15_2 = False
blocked_15_3 = False
dirty_15 = False
soil_15 = False
entity_16 = 1
wish_16 = 0
blocked_16_1 = False
blocked_16_2 = False
blocked_16_3 = False
dirty_16 = False
soil_16 = False
entity_17 = 1
wish_17 = 0
blocked_17_1 = False
blocked_17_2 = False
growing_17 = False
wet_due_17 = True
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
growing_19 = False
wet_due_19 = True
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
growing_21 = False
wet_due_21 = True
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
growing_23 = False
wet_due_23 = True
entity_24 = 1
wish_24 = 0
blocked_24_1 = False
blocked_24_2 = False
blocked_24_3 = False
dirty_24 = False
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
dirty_26 = False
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
dirty_28 = False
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
dirty_30 = False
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
dirty_33 = False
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
dirty_35 = False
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
dirty_37 = False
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
dirty_39 = False
soil_39 = False
entity_40 = 1
wish_40 = 0
blocked_40_1 = False
blocked_40_2 = False
growing_40 = False
wet_due_40 = True
entity_41 = 1
wish_41 = 0
blocked_41_1 = False
blocked_41_2 = False
blocked_41_3 = False
dirty_41 = False
soil_41 = False
entity_42 = 1
wish_42 = 0
blocked_42_1 = False
blocked_42_2 = False
growing_42 = False
wet_due_42 = True
entity_43 = 1
wish_43 = 0
blocked_43_1 = False
blocked_43_2 = False
blocked_43_3 = False
dirty_43 = False
soil_43 = False
entity_44 = 1
wish_44 = 0
blocked_44_1 = False
blocked_44_2 = False
growing_44 = False
wet_due_44 = True
entity_45 = 1
wish_45 = 0
blocked_45_1 = False
blocked_45_2 = False
blocked_45_3 = False
dirty_45 = False
soil_45 = False
entity_46 = 1
wish_46 = 0
blocked_46_1 = False
blocked_46_2 = False
growing_46 = False
wet_due_46 = True
entity_47 = 1
wish_47 = 0
blocked_47_1 = False
blocked_47_2 = False
blocked_47_3 = False
dirty_47 = False
soil_47 = False
entity_48 = 1
wish_48 = 0
blocked_48_1 = False
blocked_48_2 = False
blocked_48_3 = False
dirty_48 = False
soil_48 = False
entity_49 = 1
wish_49 = 0
blocked_49_1 = False
blocked_49_2 = False
growing_49 = False
wet_due_49 = True
entity_50 = 1
wish_50 = 0
blocked_50_1 = False
blocked_50_2 = False
blocked_50_3 = False
dirty_50 = False
soil_50 = False
entity_51 = 1
wish_51 = 0
blocked_51_1 = False
blocked_51_2 = False
growing_51 = False
wet_due_51 = True
entity_52 = 1
wish_52 = 0
blocked_52_1 = False
blocked_52_2 = False
blocked_52_3 = False
dirty_52 = False
soil_52 = False
entity_53 = 1
wish_53 = 0
blocked_53_1 = False
blocked_53_2 = False
growing_53 = False
wet_due_53 = True
entity_54 = 1
wish_54 = 0
blocked_54_1 = False
blocked_54_2 = False
blocked_54_3 = False
dirty_54 = False
soil_54 = False
entity_55 = 1
wish_55 = 0
blocked_55_1 = False
blocked_55_2 = False
growing_55 = False
wet_due_55 = True
entity_56 = 1
wish_56 = 0
blocked_56_1 = False
blocked_56_2 = False
blocked_56_3 = False
dirty_56 = False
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
dirty_58 = False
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
dirty_60 = False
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
dirty_62 = False
soil_62 = False
entity_63 = 1
wish_63 = 0
blocked_63_1 = False
blocked_63_2 = False
growing_63 = False
wet_due_63 = True


if __name__ == "__main__":
    lb_wood_single()
