from __builtins__ import *
# 完整轮时间：4:00.363（Rust 随机 50 轮，SE 0.268s；原版 C# 随机 16 轮 4:00.374，SE 0.367s；留出 60 种子配对 -2.938s，2026-12-22）。
# 生成自：leaderboard/research/lb_wood_single/wood_single_gen.py + leaderboard/research/lb_wood_single/lb_wood_single.py
# 生成配置：leaderboard/research/lb_wood_single/lb_wood_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 8×8 边框折半多米诺（shift_x=1，8 格永久 k=0 核心）+ 分层无轮询浇水 + 首圈前向拒胡萝卜 + 布尔状态机与精确尾段配额。


def lb_wood_single():
    global wet_due_49
    global wet_due_41
    global wet_due_34
    global wet_due_26
    global wet_due_19
    global wet_due_11
    global wet_due_51
    global wet_due_43
    global wet_due_36
    global wet_due_28
    global wet_due_21
    global wet_due_13
    global wet_due_53
    global wet_due_45
    global wet_due_38
    global wet_due_30
    global wet_due_23
    global wet_due_15
    global wet_due_55
    global wet_due_47
    global wet_due_32
    global wet_due_24
    global wet_due_17
    global wet_due_9
    global c_hay
    global c_wood
    global tail_need
    cost = get_cost(Entities.Carrot)
    c_hay = cost[Items.Hay]
    c_wood = cost[Items.Wood]
    tail_need = 500000000
    lap_zero()
    if num_items(Items.Hay) < 8192:
        lap_hay()
    elif not growing_0:
        if not growing_56:
            lap_hay()
        else:
            lap_dry()
    else:
        lap_dry()
    lap = 2
    while num_items(Items.Wood) < 481649920:
        if not (lap % 9):
            lap += 1
            if num_items(Items.Hay) < 8192:
                wet_due_49 = True
                wet_due_41 = True
                wet_due_34 = True
                wet_due_26 = True
                wet_due_19 = True
                wet_due_11 = True
                wet_due_51 = True
                wet_due_43 = True
                wet_due_36 = True
                wet_due_28 = True
                wet_due_21 = True
                wet_due_13 = True
                wet_due_53 = True
                wet_due_45 = True
                wet_due_38 = True
                wet_due_30 = True
                wet_due_23 = True
                wet_due_15 = True
                wet_due_55 = True
                wet_due_47 = True
                wet_due_32 = True
                wet_due_24 = True
                wet_due_17 = True
                wet_due_9 = True
                lap_hay()
            else:
                lap_wet()
        elif lap == 25:
            lap += 1
            lap_wet_k0()
        else:
            lap += 1
            if num_items(Items.Hay) < 8192:
                lap_hay()
            else:
                lap_dry()
    while True:
        if not (lap % 9):
            wet_due_49 = True
            wet_due_41 = True
            wet_due_34 = True
            wet_due_26 = True
            wet_due_19 = True
            wet_due_11 = True
            wet_due_51 = True
            wet_due_43 = True
            wet_due_36 = True
            wet_due_28 = True
            wet_due_21 = True
            wet_due_13 = True
            wet_due_53 = True
            wet_due_45 = True
            wet_due_38 = True
            wet_due_30 = True
            wet_due_23 = True
            wet_due_15 = True
            wet_due_55 = True
            wet_due_47 = True
            wet_due_32 = True
            wet_due_24 = True
            wet_due_17 = True
            wet_due_9 = True
        lap += 1
        if lap_tail():
            return


def plan_finish():
    global tail_need
    wood = num_items(Items.Wood)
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
    if growing_17:
        live += 1
    if growing_19:
        live += 1
    if growing_21:
        live += 1
    if growing_23:
        live += 1
    if growing_24:
        live += 1
    if growing_26:
        live += 1
    if growing_28:
        live += 1
    if growing_30:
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
    if growing_49:
        live += 1
    if growing_51:
        live += 1
    if growing_53:
        live += 1
    if growing_55:
        live += 1
    if growing_56:
        live += 1
    if growing_58:
        live += 1
    if growing_60:
        live += 1
    if growing_62:
        live += 1
    tail_need = 500000000 - wood - live * 409600


def soak():
    while num_items(Items.Water) < 4:
        continue
    use_item(Items.Water, 4)


def lap_zero():
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    global dirty_57
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global dirty_48
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global dirty_42
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global dirty_33
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global dirty_27
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global dirty_10
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global dirty_3
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    global dirty_59
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global dirty_50
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global dirty_44
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global dirty_35
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global dirty_29
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global dirty_12
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    global dirty_61
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global dirty_52
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global dirty_46
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global dirty_37
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global dirty_31
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global dirty_14
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    global dirty_63
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global dirty_54
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global dirty_40
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global dirty_39
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global dirty_25
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global dirty_16
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global dirty_8
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global dirty_1
    visit_l0_0()
    move(West)
    visit_l0_56()
    if dirty_57:
        move(North)
        work_safe_57()
        if dirty_48:
            move(South)
            move(West)
            work_safe_48()
            move(North)
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
            move(West)
    else:
        blocked_57_1 = False
        blocked_57_2 = False
        blocked_57_3 = False
        dirty_57 = False
        move(West)
        if dirty_48:
            work_safe_48()
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
        move(North)
    visit_l0_49()
    move(West)
    visit_l0_41()
    if dirty_42:
        move(North)
        work_safe_42()
        if dirty_33:
            move(South)
            move(West)
            work_safe_33()
            move(North)
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
            move(West)
    else:
        blocked_42_1 = False
        blocked_42_2 = False
        blocked_42_3 = False
        dirty_42 = False
        move(West)
        if dirty_33:
            work_safe_33()
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
        move(North)
    visit_l0_34()
    move(West)
    visit_l0_26()
    if dirty_27:
        move(North)
        work_safe_27()
        if dirty_18:
            move(South)
            move(West)
            work_safe_18()
            move(North)
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
            move(West)
    else:
        blocked_27_1 = False
        blocked_27_2 = False
        blocked_27_3 = False
        dirty_27 = False
        move(West)
        if dirty_18:
            work_safe_18()
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
        move(North)
    visit_l0_19()
    move(West)
    visit_l0_11()
    if dirty_3:
        move(West)
        work_safe_3()
        if dirty_10:
            move(East)
            move(South)
            work_safe_10()
            move(West)
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
            move(South)
    else:
        blocked_3_1 = False
        blocked_3_2 = False
        blocked_3_3 = False
        dirty_3 = False
        move(South)
        if dirty_10:
            work_safe_10()
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
        move(West)
    visit_l0_2()
    move(West)
    visit_l0_58()
    if dirty_59:
        move(North)
        work_safe_59()
        if dirty_50:
            move(South)
            move(West)
            work_safe_50()
            move(North)
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
            move(West)
    else:
        blocked_59_1 = False
        blocked_59_2 = False
        blocked_59_3 = False
        dirty_59 = False
        move(West)
        if dirty_50:
            work_safe_50()
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
        move(North)
    visit_l0_51()
    move(West)
    visit_l0_43()
    if dirty_44:
        move(North)
        work_safe_44()
        if dirty_35:
            move(South)
            move(West)
            work_safe_35()
            move(North)
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
            move(West)
    else:
        blocked_44_1 = False
        blocked_44_2 = False
        blocked_44_3 = False
        dirty_44 = False
        move(West)
        if dirty_35:
            work_safe_35()
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
        move(North)
    visit_l0_36()
    move(West)
    visit_l0_28()
    if dirty_29:
        move(North)
        work_safe_29()
        if dirty_20:
            move(South)
            move(West)
            work_safe_20()
            move(North)
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
            move(West)
    else:
        blocked_29_1 = False
        blocked_29_2 = False
        blocked_29_3 = False
        dirty_29 = False
        move(West)
        if dirty_20:
            work_safe_20()
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
        move(North)
    visit_l0_21()
    move(West)
    visit_l0_13()
    if dirty_5:
        move(West)
        work_safe_5()
        if dirty_12:
            move(East)
            move(South)
            work_safe_12()
            move(West)
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
            move(South)
    else:
        blocked_5_1 = False
        blocked_5_2 = False
        blocked_5_3 = False
        dirty_5 = False
        move(South)
        if dirty_12:
            work_safe_12()
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
        move(West)
    visit_l0_4()
    move(West)
    visit_l0_60()
    if dirty_61:
        move(North)
        work_safe_61()
        if dirty_52:
            move(South)
            move(West)
            work_safe_52()
            move(North)
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
            move(West)
    else:
        blocked_61_1 = False
        blocked_61_2 = False
        blocked_61_3 = False
        dirty_61 = False
        move(West)
        if dirty_52:
            work_safe_52()
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
        move(North)
    visit_l0_53()
    move(West)
    visit_l0_45()
    if dirty_46:
        move(North)
        work_safe_46()
        if dirty_37:
            move(South)
            move(West)
            work_safe_37()
            move(North)
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
            move(West)
    else:
        blocked_46_1 = False
        blocked_46_2 = False
        blocked_46_3 = False
        dirty_46 = False
        move(West)
        if dirty_37:
            work_safe_37()
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
        move(North)
    visit_l0_38()
    move(West)
    visit_l0_30()
    if dirty_31:
        move(North)
        work_safe_31()
        if dirty_22:
            move(South)
            move(West)
            work_safe_22()
            move(North)
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
            move(West)
    else:
        blocked_31_1 = False
        blocked_31_2 = False
        blocked_31_3 = False
        dirty_31 = False
        move(West)
        if dirty_22:
            work_safe_22()
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
        move(North)
    visit_l0_23()
    move(West)
    visit_l0_15()
    if dirty_7:
        move(West)
        work_safe_7()
        if dirty_14:
            move(East)
            move(South)
            work_safe_14()
            move(West)
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
            move(South)
    else:
        blocked_7_1 = False
        blocked_7_2 = False
        blocked_7_3 = False
        dirty_7 = False
        move(South)
        if dirty_14:
            work_safe_14()
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
        move(West)
    visit_l0_6()
    move(West)
    visit_l0_62()
    if dirty_63:
        move(North)
        work_safe_63()
        if dirty_54:
            move(South)
            move(West)
            work_safe_54()
            move(North)
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
            move(West)
    else:
        blocked_63_1 = False
        blocked_63_2 = False
        blocked_63_3 = False
        dirty_63 = False
        move(West)
        if dirty_54:
            work_safe_54()
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
        move(North)
    visit_l0_55()
    move(West)
    visit_l0_47()
    if dirty_40:
        move(North)
        work_safe_40()
        if dirty_39:
            move(South)
            move(West)
            work_safe_39()
            move(North)
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
            move(West)
    else:
        blocked_40_1 = False
        blocked_40_2 = False
        blocked_40_3 = False
        dirty_40 = False
        move(West)
        if dirty_39:
            work_safe_39()
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
        move(North)
    visit_l0_32()
    move(West)
    visit_l0_24()
    if dirty_25:
        move(North)
        work_safe_25()
        if dirty_16:
            move(South)
            move(West)
            work_safe_16()
            move(North)
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
            move(West)
    else:
        blocked_25_1 = False
        blocked_25_2 = False
        blocked_25_3 = False
        dirty_25 = False
        move(West)
        if dirty_16:
            work_safe_16()
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
        move(North)
    visit_l0_17()
    move(West)
    visit_l0_9()
    if dirty_1:
        move(West)
        work_safe_1()
        if dirty_8:
            move(East)
            move(South)
            work_safe_8()
            move(West)
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
            move(South)
    else:
        blocked_1_1 = False
        blocked_1_2 = False
        blocked_1_3 = False
        dirty_1 = False
        move(South)
        if dirty_8:
            work_safe_8()
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
        move(West)


def lap_dry():
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    global dirty_57
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global dirty_48
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global dirty_42
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global dirty_33
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global dirty_27
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global dirty_10
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global dirty_3
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    global dirty_59
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global dirty_50
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global dirty_44
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global dirty_35
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global dirty_29
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global dirty_12
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    global dirty_61
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global dirty_52
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global dirty_46
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global dirty_37
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global dirty_31
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global dirty_14
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    global dirty_63
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global dirty_54
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global dirty_40
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global dirty_39
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global dirty_25
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global dirty_16
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global dirty_8
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global dirty_1
    visit_dry_0()
    move(West)
    visit_dry_56()
    if dirty_57:
        move(North)
        work_fast_57()
        if dirty_48:
            move(South)
            move(West)
            work_fast_48()
            move(North)
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
            move(West)
    else:
        blocked_57_1 = False
        blocked_57_2 = False
        blocked_57_3 = False
        dirty_57 = False
        move(West)
        if dirty_48:
            work_fast_48()
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
        move(North)
    visit_dry_49()
    move(West)
    visit_dry_41()
    if dirty_42:
        move(North)
        work_fast_42()
        if dirty_33:
            move(South)
            move(West)
            work_fast_33()
            move(North)
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
            move(West)
    else:
        blocked_42_1 = False
        blocked_42_2 = False
        blocked_42_3 = False
        dirty_42 = False
        move(West)
        if dirty_33:
            work_fast_33()
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
        move(North)
    visit_dry_34()
    move(West)
    visit_dry_26()
    if dirty_27:
        move(North)
        work_fast_27()
        if dirty_18:
            move(South)
            move(West)
            work_fast_18()
            move(North)
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
            move(West)
    else:
        blocked_27_1 = False
        blocked_27_2 = False
        blocked_27_3 = False
        dirty_27 = False
        move(West)
        if dirty_18:
            work_fast_18()
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
        move(North)
    visit_dry_19()
    move(West)
    visit_dry_11()
    if dirty_3:
        move(West)
        work_fast_3()
        if dirty_10:
            move(East)
            move(South)
            work_fast_10()
            move(West)
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
            move(South)
    else:
        blocked_3_1 = False
        blocked_3_2 = False
        blocked_3_3 = False
        dirty_3 = False
        move(South)
        if dirty_10:
            work_fast_10()
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
        move(West)
    visit_dry_2()
    move(West)
    visit_dry_58()
    if dirty_59:
        move(North)
        work_fast_59()
        if dirty_50:
            move(South)
            move(West)
            work_fast_50()
            move(North)
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
            move(West)
    else:
        blocked_59_1 = False
        blocked_59_2 = False
        blocked_59_3 = False
        dirty_59 = False
        move(West)
        if dirty_50:
            work_fast_50()
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
        move(North)
    visit_dry_51()
    move(West)
    visit_dry_43()
    if dirty_44:
        move(North)
        work_fast_44()
        if dirty_35:
            move(South)
            move(West)
            work_fast_35()
            move(North)
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
            move(West)
    else:
        blocked_44_1 = False
        blocked_44_2 = False
        blocked_44_3 = False
        dirty_44 = False
        move(West)
        if dirty_35:
            work_fast_35()
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
        move(North)
    visit_dry_36()
    move(West)
    visit_dry_28()
    if dirty_29:
        move(North)
        work_fast_29()
        if dirty_20:
            move(South)
            move(West)
            work_fast_20()
            move(North)
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
            move(West)
    else:
        blocked_29_1 = False
        blocked_29_2 = False
        blocked_29_3 = False
        dirty_29 = False
        move(West)
        if dirty_20:
            work_fast_20()
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
        move(North)
    visit_dry_21()
    move(West)
    visit_dry_13()
    if dirty_5:
        move(West)
        work_fast_5()
        if dirty_12:
            move(East)
            move(South)
            work_fast_12()
            move(West)
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
            move(South)
    else:
        blocked_5_1 = False
        blocked_5_2 = False
        blocked_5_3 = False
        dirty_5 = False
        move(South)
        if dirty_12:
            work_fast_12()
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
        move(West)
    visit_dry_4()
    move(West)
    visit_dry_60()
    if dirty_61:
        move(North)
        work_fast_61()
        if dirty_52:
            move(South)
            move(West)
            work_fast_52()
            move(North)
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
            move(West)
    else:
        blocked_61_1 = False
        blocked_61_2 = False
        blocked_61_3 = False
        dirty_61 = False
        move(West)
        if dirty_52:
            work_fast_52()
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
        move(North)
    visit_dry_53()
    move(West)
    visit_dry_45()
    if dirty_46:
        move(North)
        work_fast_46()
        if dirty_37:
            move(South)
            move(West)
            work_fast_37()
            move(North)
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
            move(West)
    else:
        blocked_46_1 = False
        blocked_46_2 = False
        blocked_46_3 = False
        dirty_46 = False
        move(West)
        if dirty_37:
            work_fast_37()
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
        move(North)
    visit_dry_38()
    move(West)
    visit_dry_30()
    if dirty_31:
        move(North)
        work_fast_31()
        if dirty_22:
            move(South)
            move(West)
            work_fast_22()
            move(North)
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
            move(West)
    else:
        blocked_31_1 = False
        blocked_31_2 = False
        blocked_31_3 = False
        dirty_31 = False
        move(West)
        if dirty_22:
            work_fast_22()
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
        move(North)
    visit_dry_23()
    move(West)
    visit_dry_15()
    if dirty_7:
        move(West)
        work_fast_7()
        if dirty_14:
            move(East)
            move(South)
            work_fast_14()
            move(West)
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
            move(South)
    else:
        blocked_7_1 = False
        blocked_7_2 = False
        blocked_7_3 = False
        dirty_7 = False
        move(South)
        if dirty_14:
            work_fast_14()
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
        move(West)
    visit_dry_6()
    move(West)
    visit_dry_62()
    if dirty_63:
        move(North)
        work_fast_63()
        if dirty_54:
            move(South)
            move(West)
            work_fast_54()
            move(North)
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
            move(West)
    else:
        blocked_63_1 = False
        blocked_63_2 = False
        blocked_63_3 = False
        dirty_63 = False
        move(West)
        if dirty_54:
            work_fast_54()
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
        move(North)
    visit_dry_55()
    move(West)
    visit_dry_47()
    if dirty_40:
        move(North)
        work_fast_40()
        if dirty_39:
            move(South)
            move(West)
            work_fast_39()
            move(North)
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
            move(West)
    else:
        blocked_40_1 = False
        blocked_40_2 = False
        blocked_40_3 = False
        dirty_40 = False
        move(West)
        if dirty_39:
            work_fast_39()
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
        move(North)
    visit_dry_32()
    move(West)
    visit_dry_24()
    if dirty_25:
        move(North)
        work_fast_25()
        if dirty_16:
            move(South)
            move(West)
            work_fast_16()
            move(North)
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
            move(West)
    else:
        blocked_25_1 = False
        blocked_25_2 = False
        blocked_25_3 = False
        dirty_25 = False
        move(West)
        if dirty_16:
            work_fast_16()
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
        move(North)
    visit_dry_17()
    move(West)
    visit_dry_9()
    if dirty_1:
        move(West)
        work_fast_1()
        if dirty_8:
            move(East)
            move(South)
            work_fast_8()
            move(West)
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
            move(South)
    else:
        blocked_1_1 = False
        blocked_1_2 = False
        blocked_1_3 = False
        dirty_1 = False
        move(South)
        if dirty_8:
            work_fast_8()
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
        move(West)


def lap_wet():
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    global dirty_57
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global dirty_48
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global dirty_42
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global dirty_33
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global dirty_27
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global dirty_10
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global dirty_3
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    global dirty_59
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global dirty_50
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global dirty_44
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global dirty_35
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global dirty_29
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global dirty_12
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    global dirty_61
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global dirty_52
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global dirty_46
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global dirty_37
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global dirty_31
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global dirty_14
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    global dirty_63
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global dirty_54
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global dirty_40
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global dirty_39
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global dirty_25
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global dirty_16
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global dirty_8
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global dirty_1
    visit_dry_0()
    move(West)
    visit_dry_56()
    if dirty_57:
        move(North)
        work_fast_57()
        if dirty_48:
            move(South)
            move(West)
            work_fast_48()
            move(North)
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
            move(West)
    else:
        blocked_57_1 = False
        blocked_57_2 = False
        blocked_57_3 = False
        dirty_57 = False
        move(West)
        if dirty_48:
            work_fast_48()
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
        move(North)
    visit_wet_49()
    move(West)
    visit_wet_41()
    if dirty_42:
        move(North)
        work_fast_42()
        if dirty_33:
            move(South)
            move(West)
            work_fast_33()
            move(North)
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
            move(West)
    else:
        blocked_42_1 = False
        blocked_42_2 = False
        blocked_42_3 = False
        dirty_42 = False
        move(West)
        if dirty_33:
            work_fast_33()
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
        move(North)
    visit_wet_34()
    move(West)
    visit_wet_26()
    if dirty_27:
        move(North)
        work_fast_27()
        if dirty_18:
            move(South)
            move(West)
            work_fast_18()
            move(North)
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
            move(West)
    else:
        blocked_27_1 = False
        blocked_27_2 = False
        blocked_27_3 = False
        dirty_27 = False
        move(West)
        if dirty_18:
            work_fast_18()
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
        move(North)
    visit_wet_19()
    move(West)
    visit_wet_11()
    if dirty_3:
        move(West)
        work_fast_3()
        if dirty_10:
            move(East)
            move(South)
            work_fast_10()
            move(West)
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
            move(South)
    else:
        blocked_3_1 = False
        blocked_3_2 = False
        blocked_3_3 = False
        dirty_3 = False
        move(South)
        if dirty_10:
            work_fast_10()
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
        move(West)
    visit_dry_2()
    move(West)
    visit_dry_58()
    if dirty_59:
        move(North)
        work_fast_59()
        if dirty_50:
            move(South)
            move(West)
            work_fast_50()
            move(North)
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
            move(West)
    else:
        blocked_59_1 = False
        blocked_59_2 = False
        blocked_59_3 = False
        dirty_59 = False
        move(West)
        if dirty_50:
            work_fast_50()
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
        move(North)
    visit_wet_51()
    move(West)
    visit_wet_43()
    if dirty_44:
        move(North)
        work_fast_44()
        if dirty_35:
            move(South)
            move(West)
            work_fast_35()
            move(North)
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
            move(West)
    else:
        blocked_44_1 = False
        blocked_44_2 = False
        blocked_44_3 = False
        dirty_44 = False
        move(West)
        if dirty_35:
            work_fast_35()
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
        move(North)
    visit_wet_36()
    move(West)
    visit_wet_28()
    if dirty_29:
        move(North)
        work_fast_29()
        if dirty_20:
            move(South)
            move(West)
            work_fast_20()
            move(North)
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
            move(West)
    else:
        blocked_29_1 = False
        blocked_29_2 = False
        blocked_29_3 = False
        dirty_29 = False
        move(West)
        if dirty_20:
            work_fast_20()
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
        move(North)
    visit_wet_21()
    move(West)
    visit_wet_13()
    if dirty_5:
        move(West)
        work_fast_5()
        if dirty_12:
            move(East)
            move(South)
            work_fast_12()
            move(West)
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
            move(South)
    else:
        blocked_5_1 = False
        blocked_5_2 = False
        blocked_5_3 = False
        dirty_5 = False
        move(South)
        if dirty_12:
            work_fast_12()
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
        move(West)
    visit_dry_4()
    move(West)
    visit_dry_60()
    if dirty_61:
        move(North)
        work_fast_61()
        if dirty_52:
            move(South)
            move(West)
            work_fast_52()
            move(North)
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
            move(West)
    else:
        blocked_61_1 = False
        blocked_61_2 = False
        blocked_61_3 = False
        dirty_61 = False
        move(West)
        if dirty_52:
            work_fast_52()
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
        move(North)
    visit_wet_53()
    move(West)
    visit_wet_45()
    if dirty_46:
        move(North)
        work_fast_46()
        if dirty_37:
            move(South)
            move(West)
            work_fast_37()
            move(North)
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
            move(West)
    else:
        blocked_46_1 = False
        blocked_46_2 = False
        blocked_46_3 = False
        dirty_46 = False
        move(West)
        if dirty_37:
            work_fast_37()
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
        move(North)
    visit_wet_38()
    move(West)
    visit_wet_30()
    if dirty_31:
        move(North)
        work_fast_31()
        if dirty_22:
            move(South)
            move(West)
            work_fast_22()
            move(North)
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
            move(West)
    else:
        blocked_31_1 = False
        blocked_31_2 = False
        blocked_31_3 = False
        dirty_31 = False
        move(West)
        if dirty_22:
            work_fast_22()
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
        move(North)
    visit_wet_23()
    move(West)
    visit_wet_15()
    if dirty_7:
        move(West)
        work_fast_7()
        if dirty_14:
            move(East)
            move(South)
            work_fast_14()
            move(West)
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
            move(South)
    else:
        blocked_7_1 = False
        blocked_7_2 = False
        blocked_7_3 = False
        dirty_7 = False
        move(South)
        if dirty_14:
            work_fast_14()
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
        move(West)
    visit_dry_6()
    move(West)
    visit_dry_62()
    if dirty_63:
        move(North)
        work_fast_63()
        if dirty_54:
            move(South)
            move(West)
            work_fast_54()
            move(North)
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
            move(West)
    else:
        blocked_63_1 = False
        blocked_63_2 = False
        blocked_63_3 = False
        dirty_63 = False
        move(West)
        if dirty_54:
            work_fast_54()
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
        move(North)
    visit_wet_55()
    move(West)
    visit_wet_47()
    if dirty_40:
        move(North)
        work_fast_40()
        if dirty_39:
            move(South)
            move(West)
            work_fast_39()
            move(North)
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
            move(West)
    else:
        blocked_40_1 = False
        blocked_40_2 = False
        blocked_40_3 = False
        dirty_40 = False
        move(West)
        if dirty_39:
            work_fast_39()
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
        move(North)
    visit_wet_32()
    move(West)
    visit_wet_24()
    if dirty_25:
        move(North)
        work_fast_25()
        if dirty_16:
            move(South)
            move(West)
            work_fast_16()
            move(North)
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
            move(West)
    else:
        blocked_25_1 = False
        blocked_25_2 = False
        blocked_25_3 = False
        dirty_25 = False
        move(West)
        if dirty_16:
            work_fast_16()
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
        move(North)
    visit_wet_17()
    move(West)
    visit_wet_9()
    if dirty_1:
        move(West)
        work_fast_1()
        if dirty_8:
            move(East)
            move(South)
            work_fast_8()
            move(West)
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
            move(South)
    else:
        blocked_1_1 = False
        blocked_1_2 = False
        blocked_1_3 = False
        dirty_1 = False
        move(South)
        if dirty_8:
            work_fast_8()
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
        move(West)


def lap_wet_k0():
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    global dirty_57
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global dirty_48
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global dirty_42
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global dirty_33
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global dirty_27
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global dirty_10
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global dirty_3
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    global dirty_59
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global dirty_50
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global dirty_44
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global dirty_35
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global dirty_29
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global dirty_12
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    global dirty_61
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global dirty_52
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global dirty_46
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global dirty_37
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global dirty_31
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global dirty_14
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    global dirty_63
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global dirty_54
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global dirty_40
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global dirty_39
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global dirty_25
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global dirty_16
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global dirty_8
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global dirty_1
    visit_wet_k0_0()
    move(West)
    visit_wet_k0_56()
    if dirty_57:
        move(North)
        work_fast_57()
        if dirty_48:
            move(South)
            move(West)
            work_fast_48()
            move(North)
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
            move(West)
    else:
        blocked_57_1 = False
        blocked_57_2 = False
        blocked_57_3 = False
        dirty_57 = False
        move(West)
        if dirty_48:
            work_fast_48()
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
        move(North)
    visit_dry_49()
    move(West)
    visit_dry_41()
    if dirty_42:
        move(North)
        work_fast_42()
        if dirty_33:
            move(South)
            move(West)
            work_fast_33()
            move(North)
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
            move(West)
    else:
        blocked_42_1 = False
        blocked_42_2 = False
        blocked_42_3 = False
        dirty_42 = False
        move(West)
        if dirty_33:
            work_fast_33()
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
        move(North)
    visit_dry_34()
    move(West)
    visit_dry_26()
    if dirty_27:
        move(North)
        work_fast_27()
        if dirty_18:
            move(South)
            move(West)
            work_fast_18()
            move(North)
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
            move(West)
    else:
        blocked_27_1 = False
        blocked_27_2 = False
        blocked_27_3 = False
        dirty_27 = False
        move(West)
        if dirty_18:
            work_fast_18()
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
        move(North)
    visit_dry_19()
    move(West)
    visit_dry_11()
    if dirty_3:
        move(West)
        work_fast_3()
        if dirty_10:
            move(East)
            move(South)
            work_fast_10()
            move(West)
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
            move(South)
    else:
        blocked_3_1 = False
        blocked_3_2 = False
        blocked_3_3 = False
        dirty_3 = False
        move(South)
        if dirty_10:
            work_fast_10()
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
        move(West)
    visit_wet_k0_2()
    move(West)
    visit_wet_k0_58()
    if dirty_59:
        move(North)
        work_fast_59()
        if dirty_50:
            move(South)
            move(West)
            work_fast_50()
            move(North)
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
            move(West)
    else:
        blocked_59_1 = False
        blocked_59_2 = False
        blocked_59_3 = False
        dirty_59 = False
        move(West)
        if dirty_50:
            work_fast_50()
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
        move(North)
    visit_dry_51()
    move(West)
    visit_dry_43()
    if dirty_44:
        move(North)
        work_fast_44()
        if dirty_35:
            move(South)
            move(West)
            work_fast_35()
            move(North)
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
            move(West)
    else:
        blocked_44_1 = False
        blocked_44_2 = False
        blocked_44_3 = False
        dirty_44 = False
        move(West)
        if dirty_35:
            work_fast_35()
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
        move(North)
    visit_dry_36()
    move(West)
    visit_dry_28()
    if dirty_29:
        move(North)
        work_fast_29()
        if dirty_20:
            move(South)
            move(West)
            work_fast_20()
            move(North)
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
            move(West)
    else:
        blocked_29_1 = False
        blocked_29_2 = False
        blocked_29_3 = False
        dirty_29 = False
        move(West)
        if dirty_20:
            work_fast_20()
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
        move(North)
    visit_dry_21()
    move(West)
    visit_dry_13()
    if dirty_5:
        move(West)
        work_fast_5()
        if dirty_12:
            move(East)
            move(South)
            work_fast_12()
            move(West)
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
            move(South)
    else:
        blocked_5_1 = False
        blocked_5_2 = False
        blocked_5_3 = False
        dirty_5 = False
        move(South)
        if dirty_12:
            work_fast_12()
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
        move(West)
    visit_wet_k0_4()
    move(West)
    visit_wet_k0_60()
    if dirty_61:
        move(North)
        work_fast_61()
        if dirty_52:
            move(South)
            move(West)
            work_fast_52()
            move(North)
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
            move(West)
    else:
        blocked_61_1 = False
        blocked_61_2 = False
        blocked_61_3 = False
        dirty_61 = False
        move(West)
        if dirty_52:
            work_fast_52()
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
        move(North)
    visit_dry_53()
    move(West)
    visit_dry_45()
    if dirty_46:
        move(North)
        work_fast_46()
        if dirty_37:
            move(South)
            move(West)
            work_fast_37()
            move(North)
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
            move(West)
    else:
        blocked_46_1 = False
        blocked_46_2 = False
        blocked_46_3 = False
        dirty_46 = False
        move(West)
        if dirty_37:
            work_fast_37()
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
        move(North)
    visit_dry_38()
    move(West)
    visit_dry_30()
    if dirty_31:
        move(North)
        work_fast_31()
        if dirty_22:
            move(South)
            move(West)
            work_fast_22()
            move(North)
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
            move(West)
    else:
        blocked_31_1 = False
        blocked_31_2 = False
        blocked_31_3 = False
        dirty_31 = False
        move(West)
        if dirty_22:
            work_fast_22()
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
        move(North)
    visit_dry_23()
    move(West)
    visit_dry_15()
    if dirty_7:
        move(West)
        work_fast_7()
        if dirty_14:
            move(East)
            move(South)
            work_fast_14()
            move(West)
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
            move(South)
    else:
        blocked_7_1 = False
        blocked_7_2 = False
        blocked_7_3 = False
        dirty_7 = False
        move(South)
        if dirty_14:
            work_fast_14()
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
        move(West)
    visit_wet_k0_6()
    move(West)
    visit_wet_k0_62()
    if dirty_63:
        move(North)
        work_fast_63()
        if dirty_54:
            move(South)
            move(West)
            work_fast_54()
            move(North)
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
            move(West)
    else:
        blocked_63_1 = False
        blocked_63_2 = False
        blocked_63_3 = False
        dirty_63 = False
        move(West)
        if dirty_54:
            work_fast_54()
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
        move(North)
    visit_dry_55()
    move(West)
    visit_dry_47()
    if dirty_40:
        move(North)
        work_fast_40()
        if dirty_39:
            move(South)
            move(West)
            work_fast_39()
            move(North)
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
            move(West)
    else:
        blocked_40_1 = False
        blocked_40_2 = False
        blocked_40_3 = False
        dirty_40 = False
        move(West)
        if dirty_39:
            work_fast_39()
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
        move(North)
    visit_dry_32()
    move(West)
    visit_dry_24()
    if dirty_25:
        move(North)
        work_fast_25()
        if dirty_16:
            move(South)
            move(West)
            work_fast_16()
            move(North)
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
            move(West)
    else:
        blocked_25_1 = False
        blocked_25_2 = False
        blocked_25_3 = False
        dirty_25 = False
        move(West)
        if dirty_16:
            work_fast_16()
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
        move(North)
    visit_dry_17()
    move(West)
    visit_dry_9()
    if dirty_1:
        move(West)
        work_fast_1()
        if dirty_8:
            move(East)
            move(South)
            work_fast_8()
            move(West)
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
            move(South)
    else:
        blocked_1_1 = False
        blocked_1_2 = False
        blocked_1_3 = False
        dirty_1 = False
        move(South)
        if dirty_8:
            work_fast_8()
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
        move(West)


def lap_hay():
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    global dirty_57
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global dirty_48
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global dirty_42
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global dirty_33
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global dirty_27
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global dirty_10
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global dirty_3
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    global dirty_59
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global dirty_50
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global dirty_44
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global dirty_35
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global dirty_29
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global dirty_12
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    global dirty_61
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global dirty_52
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global dirty_46
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global dirty_37
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global dirty_31
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global dirty_14
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    global dirty_63
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global dirty_54
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global dirty_40
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global dirty_39
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global dirty_25
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global dirty_16
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global dirty_8
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global dirty_1
    visit_hay_0()
    move(West)
    visit_hay_56()
    if dirty_57:
        move(North)
        work_safe_57()
        if dirty_48:
            move(South)
            move(West)
            work_safe_48()
            move(North)
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
            move(West)
    else:
        blocked_57_1 = False
        blocked_57_2 = False
        blocked_57_3 = False
        dirty_57 = False
        move(West)
        if dirty_48:
            work_safe_48()
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
        move(North)
    visit_hay_49()
    move(West)
    visit_hay_41()
    if dirty_42:
        move(North)
        work_safe_42()
        if dirty_33:
            move(South)
            move(West)
            work_safe_33()
            move(North)
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
            move(West)
    else:
        blocked_42_1 = False
        blocked_42_2 = False
        blocked_42_3 = False
        dirty_42 = False
        move(West)
        if dirty_33:
            work_safe_33()
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
        move(North)
    visit_hay_34()
    move(West)
    visit_hay_26()
    if dirty_27:
        move(North)
        work_safe_27()
        if dirty_18:
            move(South)
            move(West)
            work_safe_18()
            move(North)
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
            move(West)
    else:
        blocked_27_1 = False
        blocked_27_2 = False
        blocked_27_3 = False
        dirty_27 = False
        move(West)
        if dirty_18:
            work_safe_18()
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
        move(North)
    visit_hay_19()
    move(West)
    visit_hay_11()
    if dirty_3:
        move(West)
        work_safe_3()
        if dirty_10:
            move(East)
            move(South)
            work_safe_10()
            move(West)
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
            move(South)
    else:
        blocked_3_1 = False
        blocked_3_2 = False
        blocked_3_3 = False
        dirty_3 = False
        move(South)
        if dirty_10:
            work_safe_10()
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
        move(West)
    visit_hay_2()
    move(West)
    visit_hay_58()
    if dirty_59:
        move(North)
        work_safe_59()
        if dirty_50:
            move(South)
            move(West)
            work_safe_50()
            move(North)
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
            move(West)
    else:
        blocked_59_1 = False
        blocked_59_2 = False
        blocked_59_3 = False
        dirty_59 = False
        move(West)
        if dirty_50:
            work_safe_50()
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
        move(North)
    visit_hay_51()
    move(West)
    visit_hay_43()
    if dirty_44:
        move(North)
        work_safe_44()
        if dirty_35:
            move(South)
            move(West)
            work_safe_35()
            move(North)
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
            move(West)
    else:
        blocked_44_1 = False
        blocked_44_2 = False
        blocked_44_3 = False
        dirty_44 = False
        move(West)
        if dirty_35:
            work_safe_35()
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
        move(North)
    visit_hay_36()
    move(West)
    visit_hay_28()
    if dirty_29:
        move(North)
        work_safe_29()
        if dirty_20:
            move(South)
            move(West)
            work_safe_20()
            move(North)
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
            move(West)
    else:
        blocked_29_1 = False
        blocked_29_2 = False
        blocked_29_3 = False
        dirty_29 = False
        move(West)
        if dirty_20:
            work_safe_20()
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
        move(North)
    visit_hay_21()
    move(West)
    visit_hay_13()
    if dirty_5:
        move(West)
        work_safe_5()
        if dirty_12:
            move(East)
            move(South)
            work_safe_12()
            move(West)
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
            move(South)
    else:
        blocked_5_1 = False
        blocked_5_2 = False
        blocked_5_3 = False
        dirty_5 = False
        move(South)
        if dirty_12:
            work_safe_12()
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
        move(West)
    visit_hay_4()
    move(West)
    visit_hay_60()
    if dirty_61:
        move(North)
        work_safe_61()
        if dirty_52:
            move(South)
            move(West)
            work_safe_52()
            move(North)
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
            move(West)
    else:
        blocked_61_1 = False
        blocked_61_2 = False
        blocked_61_3 = False
        dirty_61 = False
        move(West)
        if dirty_52:
            work_safe_52()
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
        move(North)
    visit_hay_53()
    move(West)
    visit_hay_45()
    if dirty_46:
        move(North)
        work_safe_46()
        if dirty_37:
            move(South)
            move(West)
            work_safe_37()
            move(North)
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
            move(West)
    else:
        blocked_46_1 = False
        blocked_46_2 = False
        blocked_46_3 = False
        dirty_46 = False
        move(West)
        if dirty_37:
            work_safe_37()
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
        move(North)
    visit_hay_38()
    move(West)
    visit_hay_30()
    if dirty_31:
        move(North)
        work_safe_31()
        if dirty_22:
            move(South)
            move(West)
            work_safe_22()
            move(North)
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
            move(West)
    else:
        blocked_31_1 = False
        blocked_31_2 = False
        blocked_31_3 = False
        dirty_31 = False
        move(West)
        if dirty_22:
            work_safe_22()
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
        move(North)
    visit_hay_23()
    move(West)
    visit_hay_15()
    if dirty_7:
        move(West)
        work_safe_7()
        if dirty_14:
            move(East)
            move(South)
            work_safe_14()
            move(West)
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
            move(South)
    else:
        blocked_7_1 = False
        blocked_7_2 = False
        blocked_7_3 = False
        dirty_7 = False
        move(South)
        if dirty_14:
            work_safe_14()
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
        move(West)
    visit_hay_6()
    move(West)
    visit_hay_62()
    if dirty_63:
        move(North)
        work_safe_63()
        if dirty_54:
            move(South)
            move(West)
            work_safe_54()
            move(North)
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
            move(West)
    else:
        blocked_63_1 = False
        blocked_63_2 = False
        blocked_63_3 = False
        dirty_63 = False
        move(West)
        if dirty_54:
            work_safe_54()
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
        move(North)
    visit_hay_55()
    move(West)
    visit_hay_47()
    if dirty_40:
        move(North)
        work_safe_40()
        if dirty_39:
            move(South)
            move(West)
            work_safe_39()
            move(North)
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
            move(West)
    else:
        blocked_40_1 = False
        blocked_40_2 = False
        blocked_40_3 = False
        dirty_40 = False
        move(West)
        if dirty_39:
            work_safe_39()
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
        move(North)
    visit_hay_32()
    move(West)
    visit_hay_24()
    if dirty_25:
        move(North)
        work_safe_25()
        if dirty_16:
            move(South)
            move(West)
            work_safe_16()
            move(North)
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
            move(West)
    else:
        blocked_25_1 = False
        blocked_25_2 = False
        blocked_25_3 = False
        dirty_25 = False
        move(West)
        if dirty_16:
            work_safe_16()
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
        move(North)
    visit_hay_17()
    move(West)
    visit_hay_9()
    if dirty_1:
        move(West)
        work_safe_1()
        if dirty_8:
            move(East)
            move(South)
            work_safe_8()
            move(West)
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
            move(South)
    else:
        blocked_1_1 = False
        blocked_1_2 = False
        blocked_1_3 = False
        dirty_1 = False
        move(South)
        if dirty_8:
            work_safe_8()
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
        move(West)


def lap_tail():
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    global dirty_57
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global dirty_48
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global dirty_42
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global dirty_33
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global dirty_27
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global dirty_18
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global dirty_10
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global dirty_3
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    global dirty_59
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global dirty_50
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global dirty_44
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global dirty_35
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global dirty_29
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global dirty_20
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global dirty_12
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global dirty_5
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    global dirty_61
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global dirty_52
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global dirty_46
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global dirty_37
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global dirty_31
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global dirty_22
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global dirty_14
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global dirty_7
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    global dirty_63
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global dirty_54
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global dirty_40
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global dirty_39
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global dirty_25
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global dirty_16
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global dirty_8
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global dirty_1
    plan_finish()
    if visit_tail_0():
        return True
    move(West)
    if visit_tail_56():
        return True
    if dirty_57:
        move(North)
        work_safe_57()
        if dirty_48:
            move(South)
            move(West)
            work_safe_48()
            move(North)
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
            move(West)
    else:
        blocked_57_1 = False
        blocked_57_2 = False
        blocked_57_3 = False
        dirty_57 = False
        move(West)
        if dirty_48:
            work_safe_48()
        else:
            blocked_48_1 = False
            blocked_48_2 = False
            blocked_48_3 = False
            dirty_48 = False
        move(North)
    if visit_tail_49():
        return True
    move(West)
    if visit_tail_41():
        return True
    if dirty_42:
        move(North)
        work_safe_42()
        if dirty_33:
            move(South)
            move(West)
            work_safe_33()
            move(North)
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
            move(West)
    else:
        blocked_42_1 = False
        blocked_42_2 = False
        blocked_42_3 = False
        dirty_42 = False
        move(West)
        if dirty_33:
            work_safe_33()
        else:
            blocked_33_1 = False
            blocked_33_2 = False
            blocked_33_3 = False
            dirty_33 = False
        move(North)
    if visit_tail_34():
        return True
    move(West)
    if visit_tail_26():
        return True
    if dirty_27:
        move(North)
        work_safe_27()
        if dirty_18:
            move(South)
            move(West)
            work_safe_18()
            move(North)
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
            move(West)
    else:
        blocked_27_1 = False
        blocked_27_2 = False
        blocked_27_3 = False
        dirty_27 = False
        move(West)
        if dirty_18:
            work_safe_18()
        else:
            blocked_18_1 = False
            blocked_18_2 = False
            blocked_18_3 = False
            dirty_18 = False
        move(North)
    if visit_tail_19():
        return True
    move(West)
    if visit_tail_11():
        return True
    if dirty_3:
        move(West)
        work_safe_3()
        if dirty_10:
            move(East)
            move(South)
            work_safe_10()
            move(West)
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
            move(South)
    else:
        blocked_3_1 = False
        blocked_3_2 = False
        blocked_3_3 = False
        dirty_3 = False
        move(South)
        if dirty_10:
            work_safe_10()
        else:
            blocked_10_1 = False
            blocked_10_2 = False
            blocked_10_3 = False
            dirty_10 = False
        move(West)
    if visit_tail_2():
        return True
    move(West)
    if visit_tail_58():
        return True
    if dirty_59:
        move(North)
        work_safe_59()
        if dirty_50:
            move(South)
            move(West)
            work_safe_50()
            move(North)
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
            move(West)
    else:
        blocked_59_1 = False
        blocked_59_2 = False
        blocked_59_3 = False
        dirty_59 = False
        move(West)
        if dirty_50:
            work_safe_50()
        else:
            blocked_50_1 = False
            blocked_50_2 = False
            blocked_50_3 = False
            dirty_50 = False
        move(North)
    if visit_tail_51():
        return True
    move(West)
    if visit_tail_43():
        return True
    if dirty_44:
        move(North)
        work_safe_44()
        if dirty_35:
            move(South)
            move(West)
            work_safe_35()
            move(North)
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
            move(West)
    else:
        blocked_44_1 = False
        blocked_44_2 = False
        blocked_44_3 = False
        dirty_44 = False
        move(West)
        if dirty_35:
            work_safe_35()
        else:
            blocked_35_1 = False
            blocked_35_2 = False
            blocked_35_3 = False
            dirty_35 = False
        move(North)
    if visit_tail_36():
        return True
    move(West)
    if visit_tail_28():
        return True
    if dirty_29:
        move(North)
        work_safe_29()
        if dirty_20:
            move(South)
            move(West)
            work_safe_20()
            move(North)
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
            move(West)
    else:
        blocked_29_1 = False
        blocked_29_2 = False
        blocked_29_3 = False
        dirty_29 = False
        move(West)
        if dirty_20:
            work_safe_20()
        else:
            blocked_20_1 = False
            blocked_20_2 = False
            blocked_20_3 = False
            dirty_20 = False
        move(North)
    if visit_tail_21():
        return True
    move(West)
    if visit_tail_13():
        return True
    if dirty_5:
        move(West)
        work_safe_5()
        if dirty_12:
            move(East)
            move(South)
            work_safe_12()
            move(West)
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
            move(South)
    else:
        blocked_5_1 = False
        blocked_5_2 = False
        blocked_5_3 = False
        dirty_5 = False
        move(South)
        if dirty_12:
            work_safe_12()
        else:
            blocked_12_1 = False
            blocked_12_2 = False
            blocked_12_3 = False
            dirty_12 = False
        move(West)
    if visit_tail_4():
        return True
    move(West)
    if visit_tail_60():
        return True
    if dirty_61:
        move(North)
        work_safe_61()
        if dirty_52:
            move(South)
            move(West)
            work_safe_52()
            move(North)
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
            move(West)
    else:
        blocked_61_1 = False
        blocked_61_2 = False
        blocked_61_3 = False
        dirty_61 = False
        move(West)
        if dirty_52:
            work_safe_52()
        else:
            blocked_52_1 = False
            blocked_52_2 = False
            blocked_52_3 = False
            dirty_52 = False
        move(North)
    if visit_tail_53():
        return True
    move(West)
    if visit_tail_45():
        return True
    if dirty_46:
        move(North)
        work_safe_46()
        if dirty_37:
            move(South)
            move(West)
            work_safe_37()
            move(North)
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
            move(West)
    else:
        blocked_46_1 = False
        blocked_46_2 = False
        blocked_46_3 = False
        dirty_46 = False
        move(West)
        if dirty_37:
            work_safe_37()
        else:
            blocked_37_1 = False
            blocked_37_2 = False
            blocked_37_3 = False
            dirty_37 = False
        move(North)
    if visit_tail_38():
        return True
    move(West)
    if visit_tail_30():
        return True
    if dirty_31:
        move(North)
        work_safe_31()
        if dirty_22:
            move(South)
            move(West)
            work_safe_22()
            move(North)
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
            move(West)
    else:
        blocked_31_1 = False
        blocked_31_2 = False
        blocked_31_3 = False
        dirty_31 = False
        move(West)
        if dirty_22:
            work_safe_22()
        else:
            blocked_22_1 = False
            blocked_22_2 = False
            blocked_22_3 = False
            dirty_22 = False
        move(North)
    if visit_tail_23():
        return True
    move(West)
    if visit_tail_15():
        return True
    if dirty_7:
        move(West)
        work_safe_7()
        if dirty_14:
            move(East)
            move(South)
            work_safe_14()
            move(West)
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
            move(South)
    else:
        blocked_7_1 = False
        blocked_7_2 = False
        blocked_7_3 = False
        dirty_7 = False
        move(South)
        if dirty_14:
            work_safe_14()
        else:
            blocked_14_1 = False
            blocked_14_2 = False
            blocked_14_3 = False
            dirty_14 = False
        move(West)
    if visit_tail_6():
        return True
    move(West)
    if visit_tail_62():
        return True
    if dirty_63:
        move(North)
        work_safe_63()
        if dirty_54:
            move(South)
            move(West)
            work_safe_54()
            move(North)
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
            move(West)
    else:
        blocked_63_1 = False
        blocked_63_2 = False
        blocked_63_3 = False
        dirty_63 = False
        move(West)
        if dirty_54:
            work_safe_54()
        else:
            blocked_54_1 = False
            blocked_54_2 = False
            blocked_54_3 = False
            dirty_54 = False
        move(North)
    if visit_tail_55():
        return True
    move(West)
    if visit_tail_47():
        return True
    if dirty_40:
        move(North)
        work_safe_40()
        if dirty_39:
            move(South)
            move(West)
            work_safe_39()
            move(North)
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
            move(West)
    else:
        blocked_40_1 = False
        blocked_40_2 = False
        blocked_40_3 = False
        dirty_40 = False
        move(West)
        if dirty_39:
            work_safe_39()
        else:
            blocked_39_1 = False
            blocked_39_2 = False
            blocked_39_3 = False
            dirty_39 = False
        move(North)
    if visit_tail_32():
        return True
    move(West)
    if visit_tail_24():
        return True
    if dirty_25:
        move(North)
        work_safe_25()
        if dirty_16:
            move(South)
            move(West)
            work_safe_16()
            move(North)
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
            move(West)
    else:
        blocked_25_1 = False
        blocked_25_2 = False
        blocked_25_3 = False
        dirty_25 = False
        move(West)
        if dirty_16:
            work_safe_16()
        else:
            blocked_16_1 = False
            blocked_16_2 = False
            blocked_16_3 = False
            dirty_16 = False
        move(North)
    if visit_tail_17():
        return True
    move(West)
    if visit_tail_9():
        return True
    if dirty_1:
        move(West)
        work_safe_1()
        if dirty_8:
            move(East)
            move(South)
            work_safe_8()
            move(West)
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
            move(South)
    else:
        blocked_1_1 = False
        blocked_1_2 = False
        blocked_1_3 = False
        dirty_1 = False
        move(South)
        if dirty_8:
            work_safe_8()
        else:
            blocked_8_1 = False
            blocked_8_2 = False
            blocked_8_3 = False
            dirty_8 = False
        move(West)
    return False


def visit_l0_0():
    global bush_0
    global wish_0
    global blocked_0_1
    global blocked_0_2
    global growing_0
    if wish_0:
        want_bush = blocked_0_1
        wish_0 = False
        blocked_0_1 = False
        blocked_0_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_0 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](0):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_0 = True


def visit_dry_0():
    global bush_0
    global wish_0
    global blocked_0_1
    global blocked_0_2
    global growing_0
    if growing_0:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_0:
            want_bush = blocked_0_1
            wish_0 = False
            blocked_0_1 = False
            blocked_0_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_0 = True
            else:
                bush_0 = False
            growing_0 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_0 = False
        growing_0 = True
        return
    if wish_0:
        want_bush = blocked_0_1
        wish_0 = False
        blocked_0_1 = False
        blocked_0_2 = False
        if want_bush:
            if not bush_0:
                plant(Entities.Bush)
                bush_0 = True
        elif bush_0:
            harvest()
            bush_0 = False
        return
    if bush_0:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_0 = False
    growing_0 = True


def visit_wet_k0_0():
    global bush_0
    global wish_0
    global blocked_0_1
    global blocked_0_2
    global growing_0
    if growing_0:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_0:
            want_bush = blocked_0_1
            wish_0 = False
            blocked_0_1 = False
            blocked_0_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_0 = True
            else:
                bush_0 = False
            growing_0 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_0 = False
        growing_0 = True
        return
    if wish_0:
        want_bush = blocked_0_1
        wish_0 = False
        blocked_0_1 = False
        blocked_0_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_0:
                plant(Entities.Bush)
                bush_0 = True
        elif bush_0:
            harvest()
            bush_0 = False
        return
    if bush_0:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_0 = False
    growing_0 = True


def visit_hay_0():
    global bush_0
    global wish_0
    global blocked_0_1
    global blocked_0_2
    global growing_0
    if growing_0:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_0:
            want_bush = blocked_0_1
            wish_0 = False
            blocked_0_1 = False
            blocked_0_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_0 = True
            else:
                bush_0 = False
            growing_0 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_0 = False
        growing_0 = True
        return
    if wish_0:
        want_bush = blocked_0_1
        wish_0 = False
        blocked_0_1 = False
        blocked_0_2 = False
        if want_bush:
            if not bush_0:
                plant(Entities.Bush)
                bush_0 = True
        elif bush_0:
            harvest()
            bush_0 = False
        return
    if bush_0:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_0 = False
    growing_0 = True


def visit_tail_0():
    global bush_0
    global wish_0
    global blocked_0_1
    global blocked_0_2
    global growing_0
    global tail_need
    if growing_0:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_0:
            want_bush = blocked_0_1
            wish_0 = False
            blocked_0_1 = False
            blocked_0_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_0 = True
            else:
                bush_0 = False
            growing_0 = False
            return False
        if tail_need <= 0:
            growing_0 = False
            bush_0 = False
            return False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_0 = False
        growing_0 = True
        tail_need -= 409600
        return False
    if wish_0:
        want_bush = blocked_0_1
        wish_0 = False
        blocked_0_1 = False
        blocked_0_2 = False
        if want_bush:
            if not bush_0:
                plant(Entities.Bush)
                bush_0 = True
        elif bush_0:
            harvest()
            bush_0 = False
        return False
    if bush_0:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_0 = False
        return False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_0 = False
    growing_0 = True
    tail_need -= 409600
    return False


def work_fast_1():
    global not_1_1
    global not_1_2
    global not_1_3
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global soil_1
    global dirty_1
    b2 = blocked_1_2
    b1 = blocked_1_1
    blocked_1_1 = False
    blocked_1_2 = False
    blocked_1_3 = False
    dirty_1 = False
    if not b2:
        if soil_1:
            harvest()
        plant(Entities.Bush)
        not_1_1 = True
        not_1_2 = False
        not_1_3 = True
        return
    if not b1:
        if soil_1:
            till()
            soil_1 = False
        else:
            harvest()
        not_1_1 = False
        not_1_2 = True
        not_1_3 = True
        return
    if soil_1:
        harvest()
    else:
        till()
        soil_1 = True
    plant(Entities.Carrot)
    not_1_1 = True
    not_1_2 = True
    not_1_3 = False


def work_safe_1():
    global not_1_1
    global not_1_2
    global not_1_3
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    global soil_1
    global dirty_1
    b2 = blocked_1_2
    b1 = blocked_1_1
    blocked_1_1 = False
    blocked_1_2 = False
    blocked_1_3 = False
    dirty_1 = False
    if not b2:
        if soil_1:
            harvest()
        plant(Entities.Bush)
        not_1_1 = True
        not_1_2 = False
        not_1_3 = True
        return
    if not b1:
        if soil_1:
            till()
            soil_1 = False
        else:
            harvest()
        not_1_1 = False
        not_1_2 = True
        not_1_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_1:
                harvest()
            else:
                till()
                soil_1 = True
            plant(Entities.Carrot)
            not_1_1 = True
            not_1_2 = True
            not_1_3 = False
            return
    if not_1_2:
        if soil_1:
            harvest()
        plant(Entities.Bush)
        not_1_1 = True
        not_1_2 = False
        not_1_3 = True


def visit_l0_2():
    global bush_2
    global wish_2
    global blocked_2_1
    global blocked_2_2
    global growing_2
    if wish_2:
        want_bush = blocked_2_1
        wish_2 = False
        blocked_2_1 = False
        blocked_2_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_2 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](4):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_2 = True


def visit_dry_2():
    global bush_2
    global wish_2
    global blocked_2_1
    global blocked_2_2
    global growing_2
    if growing_2:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_2:
            want_bush = blocked_2_1
            wish_2 = False
            blocked_2_1 = False
            blocked_2_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_2 = True
            else:
                bush_2 = False
            growing_2 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_2 = False
        growing_2 = True
        return
    if wish_2:
        want_bush = blocked_2_1
        wish_2 = False
        blocked_2_1 = False
        blocked_2_2 = False
        if want_bush:
            if not bush_2:
                plant(Entities.Bush)
                bush_2 = True
        elif bush_2:
            harvest()
            bush_2 = False
        return
    if bush_2:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_2 = False
    growing_2 = True


def visit_wet_k0_2():
    global bush_2
    global wish_2
    global blocked_2_1
    global blocked_2_2
    global growing_2
    if growing_2:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_2:
            want_bush = blocked_2_1
            wish_2 = False
            blocked_2_1 = False
            blocked_2_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_2 = True
            else:
                bush_2 = False
            growing_2 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_2 = False
        growing_2 = True
        return
    if wish_2:
        want_bush = blocked_2_1
        wish_2 = False
        blocked_2_1 = False
        blocked_2_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_2:
                plant(Entities.Bush)
                bush_2 = True
        elif bush_2:
            harvest()
            bush_2 = False
        return
    if bush_2:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_2 = False
    growing_2 = True


def visit_hay_2():
    global bush_2
    global wish_2
    global blocked_2_1
    global blocked_2_2
    global growing_2
    if growing_2:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_2:
            want_bush = blocked_2_1
            wish_2 = False
            blocked_2_1 = False
            blocked_2_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_2 = True
            else:
                bush_2 = False
            growing_2 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_2 = False
        growing_2 = True
        return
    if wish_2:
        want_bush = blocked_2_1
        wish_2 = False
        blocked_2_1 = False
        blocked_2_2 = False
        if want_bush:
            if not bush_2:
                plant(Entities.Bush)
                bush_2 = True
        elif bush_2:
            harvest()
            bush_2 = False
        return
    if bush_2:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_2 = False
    growing_2 = True


def visit_tail_2():
    global bush_2
    global wish_2
    global blocked_2_1
    global blocked_2_2
    global growing_2
    global tail_need
    if growing_2:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_2:
            want_bush = blocked_2_1
            wish_2 = False
            blocked_2_1 = False
            blocked_2_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_2 = True
            else:
                bush_2 = False
            growing_2 = False
            return False
        if tail_need <= 0:
            growing_2 = False
            bush_2 = False
            return False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_2 = False
        growing_2 = True
        tail_need -= 409600
        return False
    if wish_2:
        want_bush = blocked_2_1
        wish_2 = False
        blocked_2_1 = False
        blocked_2_2 = False
        if want_bush:
            if not bush_2:
                plant(Entities.Bush)
                bush_2 = True
        elif bush_2:
            harvest()
            bush_2 = False
        return False
    if bush_2:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_2 = False
        return False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_2 = False
    growing_2 = True
    tail_need -= 409600
    return False


def work_fast_3():
    global not_3_1
    global not_3_2
    global not_3_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global soil_3
    global dirty_3
    b2 = blocked_3_2
    b1 = blocked_3_1
    blocked_3_1 = False
    blocked_3_2 = False
    blocked_3_3 = False
    dirty_3 = False
    if not b2:
        if soil_3:
            harvest()
        plant(Entities.Bush)
        not_3_1 = True
        not_3_2 = False
        not_3_3 = True
        return
    if not b1:
        if soil_3:
            till()
            soil_3 = False
        else:
            harvest()
        not_3_1 = False
        not_3_2 = True
        not_3_3 = True
        return
    if soil_3:
        harvest()
    else:
        till()
        soil_3 = True
    plant(Entities.Carrot)
    not_3_1 = True
    not_3_2 = True
    not_3_3 = False


def work_safe_3():
    global not_3_1
    global not_3_2
    global not_3_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    global soil_3
    global dirty_3
    b2 = blocked_3_2
    b1 = blocked_3_1
    blocked_3_1 = False
    blocked_3_2 = False
    blocked_3_3 = False
    dirty_3 = False
    if not b2:
        if soil_3:
            harvest()
        plant(Entities.Bush)
        not_3_1 = True
        not_3_2 = False
        not_3_3 = True
        return
    if not b1:
        if soil_3:
            till()
            soil_3 = False
        else:
            harvest()
        not_3_1 = False
        not_3_2 = True
        not_3_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_3:
                harvest()
            else:
                till()
                soil_3 = True
            plant(Entities.Carrot)
            not_3_1 = True
            not_3_2 = True
            not_3_3 = False
            return
    if not_3_2:
        if soil_3:
            harvest()
        plant(Entities.Bush)
        not_3_1 = True
        not_3_2 = False
        not_3_3 = True


def visit_l0_4():
    global bush_4
    global wish_4
    global blocked_4_1
    global blocked_4_2
    global growing_4
    if wish_4:
        want_bush = blocked_4_1
        wish_4 = False
        blocked_4_1 = False
        blocked_4_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_4 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](8):
        harvest()
        plant(Entities.Tree)
    growing_4 = True


def visit_dry_4():
    global bush_4
    global wish_4
    global blocked_4_1
    global blocked_4_2
    global growing_4
    if growing_4:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_4:
            want_bush = blocked_4_1
            wish_4 = False
            blocked_4_1 = False
            blocked_4_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_4 = True
            else:
                bush_4 = False
            growing_4 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_4 = False
        growing_4 = True
        return
    if wish_4:
        want_bush = blocked_4_1
        wish_4 = False
        blocked_4_1 = False
        blocked_4_2 = False
        if want_bush:
            if not bush_4:
                plant(Entities.Bush)
                bush_4 = True
        elif bush_4:
            harvest()
            bush_4 = False
        return
    if bush_4:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_4 = False
    growing_4 = True


def visit_wet_k0_4():
    global bush_4
    global wish_4
    global blocked_4_1
    global blocked_4_2
    global growing_4
    if growing_4:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_4:
            want_bush = blocked_4_1
            wish_4 = False
            blocked_4_1 = False
            blocked_4_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_4 = True
            else:
                bush_4 = False
            growing_4 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_4 = False
        growing_4 = True
        return
    if wish_4:
        want_bush = blocked_4_1
        wish_4 = False
        blocked_4_1 = False
        blocked_4_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_4:
                plant(Entities.Bush)
                bush_4 = True
        elif bush_4:
            harvest()
            bush_4 = False
        return
    if bush_4:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_4 = False
    growing_4 = True


def visit_hay_4():
    global bush_4
    global wish_4
    global blocked_4_1
    global blocked_4_2
    global growing_4
    if growing_4:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_4:
            want_bush = blocked_4_1
            wish_4 = False
            blocked_4_1 = False
            blocked_4_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_4 = True
            else:
                bush_4 = False
            growing_4 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_4 = False
        growing_4 = True
        return
    if wish_4:
        want_bush = blocked_4_1
        wish_4 = False
        blocked_4_1 = False
        blocked_4_2 = False
        if want_bush:
            if not bush_4:
                plant(Entities.Bush)
                bush_4 = True
        elif bush_4:
            harvest()
            bush_4 = False
        return
    if bush_4:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_4 = False
    growing_4 = True


def visit_tail_4():
    global bush_4
    global wish_4
    global blocked_4_1
    global blocked_4_2
    global growing_4
    global tail_need
    if growing_4:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_4:
            want_bush = blocked_4_1
            wish_4 = False
            blocked_4_1 = False
            blocked_4_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_4 = True
            else:
                bush_4 = False
            growing_4 = False
            return False
        if tail_need <= 0:
            growing_4 = False
            bush_4 = False
            return False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_4 = False
        growing_4 = True
        tail_need -= 409600
        return False
    if wish_4:
        want_bush = blocked_4_1
        wish_4 = False
        blocked_4_1 = False
        blocked_4_2 = False
        if want_bush:
            if not bush_4:
                plant(Entities.Bush)
                bush_4 = True
        elif bush_4:
            harvest()
            bush_4 = False
        return False
    if bush_4:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_4 = False
        return False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_4 = False
    growing_4 = True
    tail_need -= 409600
    return False


def work_fast_5():
    global not_5_1
    global not_5_2
    global not_5_3
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global soil_5
    global dirty_5
    b2 = blocked_5_2
    b1 = blocked_5_1
    blocked_5_1 = False
    blocked_5_2 = False
    blocked_5_3 = False
    dirty_5 = False
    if not b2:
        if soil_5:
            harvest()
        plant(Entities.Bush)
        not_5_1 = True
        not_5_2 = False
        not_5_3 = True
        return
    if not b1:
        if soil_5:
            till()
            soil_5 = False
        else:
            harvest()
        not_5_1 = False
        not_5_2 = True
        not_5_3 = True
        return
    if soil_5:
        harvest()
    else:
        till()
        soil_5 = True
    plant(Entities.Carrot)
    not_5_1 = True
    not_5_2 = True
    not_5_3 = False


def work_safe_5():
    global not_5_1
    global not_5_2
    global not_5_3
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    global soil_5
    global dirty_5
    b2 = blocked_5_2
    b1 = blocked_5_1
    blocked_5_1 = False
    blocked_5_2 = False
    blocked_5_3 = False
    dirty_5 = False
    if not b2:
        if soil_5:
            harvest()
        plant(Entities.Bush)
        not_5_1 = True
        not_5_2 = False
        not_5_3 = True
        return
    if not b1:
        if soil_5:
            till()
            soil_5 = False
        else:
            harvest()
        not_5_1 = False
        not_5_2 = True
        not_5_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_5:
                harvest()
            else:
                till()
                soil_5 = True
            plant(Entities.Carrot)
            not_5_1 = True
            not_5_2 = True
            not_5_3 = False
            return
    if not_5_2:
        if soil_5:
            harvest()
        plant(Entities.Bush)
        not_5_1 = True
        not_5_2 = False
        not_5_3 = True


def visit_l0_6():
    global bush_6
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global growing_6
    if wish_6:
        want_bush = blocked_6_1
        wish_6 = False
        blocked_6_1 = False
        blocked_6_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_6 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](12):
        harvest()
        plant(Entities.Tree)
    growing_6 = True


def visit_dry_6():
    global bush_6
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global growing_6
    if growing_6:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_6:
            want_bush = blocked_6_1
            wish_6 = False
            blocked_6_1 = False
            blocked_6_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_6 = True
            else:
                bush_6 = False
            growing_6 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_6 = False
        growing_6 = True
        return
    if wish_6:
        want_bush = blocked_6_1
        wish_6 = False
        blocked_6_1 = False
        blocked_6_2 = False
        if want_bush:
            if not bush_6:
                plant(Entities.Bush)
                bush_6 = True
        elif bush_6:
            harvest()
            bush_6 = False
        return
    if bush_6:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_6 = False
    growing_6 = True


def visit_wet_k0_6():
    global bush_6
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global growing_6
    if growing_6:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_6:
            want_bush = blocked_6_1
            wish_6 = False
            blocked_6_1 = False
            blocked_6_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_6 = True
            else:
                bush_6 = False
            growing_6 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_6 = False
        growing_6 = True
        return
    if wish_6:
        want_bush = blocked_6_1
        wish_6 = False
        blocked_6_1 = False
        blocked_6_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_6:
                plant(Entities.Bush)
                bush_6 = True
        elif bush_6:
            harvest()
            bush_6 = False
        return
    if bush_6:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_6 = False
    growing_6 = True


def visit_hay_6():
    global bush_6
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global growing_6
    if growing_6:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_6:
            want_bush = blocked_6_1
            wish_6 = False
            blocked_6_1 = False
            blocked_6_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_6 = True
            else:
                bush_6 = False
            growing_6 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_6 = False
        growing_6 = True
        return
    if wish_6:
        want_bush = blocked_6_1
        wish_6 = False
        blocked_6_1 = False
        blocked_6_2 = False
        if want_bush:
            if not bush_6:
                plant(Entities.Bush)
                bush_6 = True
        elif bush_6:
            harvest()
            bush_6 = False
        return
    if bush_6:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_6 = False
    growing_6 = True


def visit_tail_6():
    global bush_6
    global wish_6
    global blocked_6_1
    global blocked_6_2
    global growing_6
    global tail_need
    if growing_6:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_6:
            want_bush = blocked_6_1
            wish_6 = False
            blocked_6_1 = False
            blocked_6_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_6 = True
            else:
                bush_6 = False
            growing_6 = False
            return False
        if tail_need <= 0:
            growing_6 = False
            bush_6 = False
            return False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_6 = False
        growing_6 = True
        tail_need -= 409600
        return False
    if wish_6:
        want_bush = blocked_6_1
        wish_6 = False
        blocked_6_1 = False
        blocked_6_2 = False
        if want_bush:
            if not bush_6:
                plant(Entities.Bush)
                bush_6 = True
        elif bush_6:
            harvest()
            bush_6 = False
        return False
    if bush_6:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_6 = False
        return False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_6 = False
    growing_6 = True
    tail_need -= 409600
    return False


def work_fast_7():
    global not_7_1
    global not_7_2
    global not_7_3
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global soil_7
    global dirty_7
    b2 = blocked_7_2
    b1 = blocked_7_1
    blocked_7_1 = False
    blocked_7_2 = False
    blocked_7_3 = False
    dirty_7 = False
    if not b2:
        if soil_7:
            harvest()
        plant(Entities.Bush)
        not_7_1 = True
        not_7_2 = False
        not_7_3 = True
        return
    if not b1:
        if soil_7:
            till()
            soil_7 = False
        else:
            harvest()
        not_7_1 = False
        not_7_2 = True
        not_7_3 = True
        return
    if soil_7:
        harvest()
    else:
        till()
        soil_7 = True
    plant(Entities.Carrot)
    not_7_1 = True
    not_7_2 = True
    not_7_3 = False


def work_safe_7():
    global not_7_1
    global not_7_2
    global not_7_3
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    global soil_7
    global dirty_7
    b2 = blocked_7_2
    b1 = blocked_7_1
    blocked_7_1 = False
    blocked_7_2 = False
    blocked_7_3 = False
    dirty_7 = False
    if not b2:
        if soil_7:
            harvest()
        plant(Entities.Bush)
        not_7_1 = True
        not_7_2 = False
        not_7_3 = True
        return
    if not b1:
        if soil_7:
            till()
            soil_7 = False
        else:
            harvest()
        not_7_1 = False
        not_7_2 = True
        not_7_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_7:
                harvest()
            else:
                till()
                soil_7 = True
            plant(Entities.Carrot)
            not_7_1 = True
            not_7_2 = True
            not_7_3 = False
            return
    if not_7_2:
        if soil_7:
            harvest()
        plant(Entities.Bush)
        not_7_1 = True
        not_7_2 = False
        not_7_3 = True


def work_fast_8():
    global not_8_1
    global not_8_2
    global not_8_3
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global soil_8
    global dirty_8
    b2 = blocked_8_2
    b1 = blocked_8_1
    blocked_8_1 = False
    blocked_8_2 = False
    blocked_8_3 = False
    dirty_8 = False
    if not b2:
        if soil_8:
            harvest()
        plant(Entities.Bush)
        not_8_1 = True
        not_8_2 = False
        not_8_3 = True
        return
    if not b1:
        if soil_8:
            till()
            soil_8 = False
        else:
            harvest()
        not_8_1 = False
        not_8_2 = True
        not_8_3 = True
        return
    if soil_8:
        harvest()
    else:
        till()
        soil_8 = True
    plant(Entities.Carrot)
    not_8_1 = True
    not_8_2 = True
    not_8_3 = False


def work_safe_8():
    global not_8_1
    global not_8_2
    global not_8_3
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    global soil_8
    global dirty_8
    b2 = blocked_8_2
    b1 = blocked_8_1
    blocked_8_1 = False
    blocked_8_2 = False
    blocked_8_3 = False
    dirty_8 = False
    if not b2:
        if soil_8:
            harvest()
        plant(Entities.Bush)
        not_8_1 = True
        not_8_2 = False
        not_8_3 = True
        return
    if not b1:
        if soil_8:
            till()
            soil_8 = False
        else:
            harvest()
        not_8_1 = False
        not_8_2 = True
        not_8_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_8:
                harvest()
            else:
                till()
                soil_8 = True
            plant(Entities.Carrot)
            not_8_1 = True
            not_8_2 = True
            not_8_3 = False
            return
    if not_8_2:
        if soil_8:
            harvest()
        plant(Entities.Bush)
        not_8_1 = True
        not_8_2 = False
        not_8_3 = True


def visit_l0_9():
    global bush_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global growing_9
    if wish_9:
        want_bush = blocked_9_1
        wish_9 = False
        blocked_9_1 = False
        blocked_9_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_9 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](15):
        harvest()
        plant(Entities.Tree)
    growing_9 = True


def visit_dry_9():
    global bush_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global growing_9
    if growing_9:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_9:
            want_bush = blocked_9_1
            wish_9 = False
            blocked_9_1 = False
            blocked_9_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_9 = True
            else:
                bush_9 = False
            growing_9 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_9 = False
        growing_9 = True
        return
    if wish_9:
        want_bush = blocked_9_1
        wish_9 = False
        blocked_9_1 = False
        blocked_9_2 = False
        if want_bush:
            if not bush_9:
                plant(Entities.Bush)
                bush_9 = True
        elif bush_9:
            harvest()
            bush_9 = False
        return
    if bush_9:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_9 = False
    growing_9 = True


def visit_wet_9():
    global bush_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global growing_9
    if growing_9:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_9:
            want_bush = blocked_9_1
            wish_9 = False
            blocked_9_1 = False
            blocked_9_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_9 = True
            else:
                bush_9 = False
            growing_9 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_9 = False
        growing_9 = True
        return
    if wish_9:
        want_bush = blocked_9_1
        wish_9 = False
        blocked_9_1 = False
        blocked_9_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_9:
                plant(Entities.Bush)
                bush_9 = True
        elif bush_9:
            harvest()
            bush_9 = False
        return
    if bush_9:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_9 = False
    growing_9 = True


def visit_hay_9():
    global bush_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global growing_9
    global wet_due_9
    if growing_9:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_9:
            want_bush = blocked_9_1
            wish_9 = False
            blocked_9_1 = False
            blocked_9_2 = False
            if wet_due_9:
                use_item(Items.Water, 4)
                wet_due_9 = False
            if want_bush:
                plant(Entities.Bush)
                bush_9 = True
            else:
                bush_9 = False
            growing_9 = False
            return
        if wet_due_9:
            use_item(Items.Water, 4)
            wet_due_9 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_9 = False
        growing_9 = True
        return
    if wish_9:
        want_bush = blocked_9_1
        wish_9 = False
        blocked_9_1 = False
        blocked_9_2 = False
        if wet_due_9:
            use_item(Items.Water, 4)
            wet_due_9 = False
        if want_bush:
            if not bush_9:
                plant(Entities.Bush)
                bush_9 = True
        elif bush_9:
            harvest()
            bush_9 = False
        return
    if bush_9:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_9:
        use_item(Items.Water, 4)
        wet_due_9 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_9 = False
    growing_9 = True


def visit_tail_9():
    global bush_9
    global wish_9
    global blocked_9_1
    global blocked_9_2
    global growing_9
    global wet_due_9
    global tail_need
    if growing_9:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_9:
            want_bush = blocked_9_1
            wish_9 = False
            blocked_9_1 = False
            blocked_9_2 = False
            if wet_due_9:
                use_item(Items.Water, 4)
                wet_due_9 = False
            if want_bush:
                plant(Entities.Bush)
                bush_9 = True
            else:
                bush_9 = False
            growing_9 = False
            return False
        if tail_need <= 0:
            growing_9 = False
            bush_9 = False
            return False
        if wet_due_9:
            use_item(Items.Water, 4)
            wet_due_9 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_9 = False
        growing_9 = True
        tail_need -= 409600
        return False
    if wish_9:
        want_bush = blocked_9_1
        wish_9 = False
        blocked_9_1 = False
        blocked_9_2 = False
        if wet_due_9:
            use_item(Items.Water, 4)
            wet_due_9 = False
        if want_bush:
            if not bush_9:
                plant(Entities.Bush)
                bush_9 = True
        elif bush_9:
            harvest()
            bush_9 = False
        return False
    if bush_9:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_9 = False
        return False
    if wet_due_9:
        use_item(Items.Water, 4)
        wet_due_9 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_9 = False
    growing_9 = True
    tail_need -= 409600
    return False


def work_fast_10():
    global not_10_1
    global not_10_2
    global not_10_3
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global soil_10
    global dirty_10
    b2 = blocked_10_2
    b1 = blocked_10_1
    blocked_10_1 = False
    blocked_10_2 = False
    blocked_10_3 = False
    dirty_10 = False
    if not b2:
        if soil_10:
            harvest()
        plant(Entities.Bush)
        not_10_1 = True
        not_10_2 = False
        not_10_3 = True
        return
    if not b1:
        if soil_10:
            till()
            soil_10 = False
        else:
            harvest()
        not_10_1 = False
        not_10_2 = True
        not_10_3 = True
        return
    if soil_10:
        harvest()
    else:
        till()
        soil_10 = True
    plant(Entities.Carrot)
    not_10_1 = True
    not_10_2 = True
    not_10_3 = False


def work_safe_10():
    global not_10_1
    global not_10_2
    global not_10_3
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    global soil_10
    global dirty_10
    b2 = blocked_10_2
    b1 = blocked_10_1
    blocked_10_1 = False
    blocked_10_2 = False
    blocked_10_3 = False
    dirty_10 = False
    if not b2:
        if soil_10:
            harvest()
        plant(Entities.Bush)
        not_10_1 = True
        not_10_2 = False
        not_10_3 = True
        return
    if not b1:
        if soil_10:
            till()
            soil_10 = False
        else:
            harvest()
        not_10_1 = False
        not_10_2 = True
        not_10_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_10:
                harvest()
            else:
                till()
                soil_10 = True
            plant(Entities.Carrot)
            not_10_1 = True
            not_10_2 = True
            not_10_3 = False
            return
    if not_10_2:
        if soil_10:
            harvest()
        plant(Entities.Bush)
        not_10_1 = True
        not_10_2 = False
        not_10_3 = True


def visit_l0_11():
    global bush_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global growing_11
    if wish_11:
        want_bush = blocked_11_1
        wish_11 = False
        blocked_11_1 = False
        blocked_11_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_11 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](3):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_11 = True


def visit_dry_11():
    global bush_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global growing_11
    if growing_11:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_11:
            want_bush = blocked_11_1
            wish_11 = False
            blocked_11_1 = False
            blocked_11_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_11 = True
            else:
                bush_11 = False
            growing_11 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_11 = False
        growing_11 = True
        return
    if wish_11:
        want_bush = blocked_11_1
        wish_11 = False
        blocked_11_1 = False
        blocked_11_2 = False
        if want_bush:
            if not bush_11:
                plant(Entities.Bush)
                bush_11 = True
        elif bush_11:
            harvest()
            bush_11 = False
        return
    if bush_11:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_11 = False
    growing_11 = True


def visit_wet_11():
    global bush_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global growing_11
    if growing_11:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_11:
            want_bush = blocked_11_1
            wish_11 = False
            blocked_11_1 = False
            blocked_11_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_11 = True
            else:
                bush_11 = False
            growing_11 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_11 = False
        growing_11 = True
        return
    if wish_11:
        want_bush = blocked_11_1
        wish_11 = False
        blocked_11_1 = False
        blocked_11_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_11:
                plant(Entities.Bush)
                bush_11 = True
        elif bush_11:
            harvest()
            bush_11 = False
        return
    if bush_11:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_11 = False
    growing_11 = True


def visit_hay_11():
    global bush_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global growing_11
    global wet_due_11
    if growing_11:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_11:
            want_bush = blocked_11_1
            wish_11 = False
            blocked_11_1 = False
            blocked_11_2 = False
            if wet_due_11:
                use_item(Items.Water, 4)
                wet_due_11 = False
            if want_bush:
                plant(Entities.Bush)
                bush_11 = True
            else:
                bush_11 = False
            growing_11 = False
            return
        if wet_due_11:
            use_item(Items.Water, 4)
            wet_due_11 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_11 = False
        growing_11 = True
        return
    if wish_11:
        want_bush = blocked_11_1
        wish_11 = False
        blocked_11_1 = False
        blocked_11_2 = False
        if wet_due_11:
            use_item(Items.Water, 4)
            wet_due_11 = False
        if want_bush:
            if not bush_11:
                plant(Entities.Bush)
                bush_11 = True
        elif bush_11:
            harvest()
            bush_11 = False
        return
    if bush_11:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_11:
        use_item(Items.Water, 4)
        wet_due_11 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_11 = False
    growing_11 = True


def visit_tail_11():
    global bush_11
    global wish_11
    global blocked_11_1
    global blocked_11_2
    global growing_11
    global wet_due_11
    global tail_need
    if growing_11:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_11:
            want_bush = blocked_11_1
            wish_11 = False
            blocked_11_1 = False
            blocked_11_2 = False
            if wet_due_11:
                use_item(Items.Water, 4)
                wet_due_11 = False
            if want_bush:
                plant(Entities.Bush)
                bush_11 = True
            else:
                bush_11 = False
            growing_11 = False
            return False
        if tail_need <= 0:
            growing_11 = False
            bush_11 = False
            return False
        if wet_due_11:
            use_item(Items.Water, 4)
            wet_due_11 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_11 = False
        growing_11 = True
        tail_need -= 409600
        return False
    if wish_11:
        want_bush = blocked_11_1
        wish_11 = False
        blocked_11_1 = False
        blocked_11_2 = False
        if wet_due_11:
            use_item(Items.Water, 4)
            wet_due_11 = False
        if want_bush:
            if not bush_11:
                plant(Entities.Bush)
                bush_11 = True
        elif bush_11:
            harvest()
            bush_11 = False
        return False
    if bush_11:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_11 = False
        return False
    if wet_due_11:
        use_item(Items.Water, 4)
        wet_due_11 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_11 = False
    growing_11 = True
    tail_need -= 409600
    return False


def work_fast_12():
    global not_12_1
    global not_12_2
    global not_12_3
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global soil_12
    global dirty_12
    b2 = blocked_12_2
    b1 = blocked_12_1
    blocked_12_1 = False
    blocked_12_2 = False
    blocked_12_3 = False
    dirty_12 = False
    if not b2:
        if soil_12:
            harvest()
        plant(Entities.Bush)
        not_12_1 = True
        not_12_2 = False
        not_12_3 = True
        return
    if not b1:
        if soil_12:
            till()
            soil_12 = False
        else:
            harvest()
        not_12_1 = False
        not_12_2 = True
        not_12_3 = True
        return
    if soil_12:
        harvest()
    else:
        till()
        soil_12 = True
    plant(Entities.Carrot)
    not_12_1 = True
    not_12_2 = True
    not_12_3 = False


def work_safe_12():
    global not_12_1
    global not_12_2
    global not_12_3
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    global soil_12
    global dirty_12
    b2 = blocked_12_2
    b1 = blocked_12_1
    blocked_12_1 = False
    blocked_12_2 = False
    blocked_12_3 = False
    dirty_12 = False
    if not b2:
        if soil_12:
            harvest()
        plant(Entities.Bush)
        not_12_1 = True
        not_12_2 = False
        not_12_3 = True
        return
    if not b1:
        if soil_12:
            till()
            soil_12 = False
        else:
            harvest()
        not_12_1 = False
        not_12_2 = True
        not_12_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_12:
                harvest()
            else:
                till()
                soil_12 = True
            plant(Entities.Carrot)
            not_12_1 = True
            not_12_2 = True
            not_12_3 = False
            return
    if not_12_2:
        if soil_12:
            harvest()
        plant(Entities.Bush)
        not_12_1 = True
        not_12_2 = False
        not_12_3 = True


def visit_l0_13():
    global bush_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global growing_13
    if wish_13:
        want_bush = blocked_13_1
        wish_13 = False
        blocked_13_1 = False
        blocked_13_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_13 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](7):
        harvest()
        plant(Entities.Tree)
    growing_13 = True


def visit_dry_13():
    global bush_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global growing_13
    if growing_13:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_13:
            want_bush = blocked_13_1
            wish_13 = False
            blocked_13_1 = False
            blocked_13_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_13 = True
            else:
                bush_13 = False
            growing_13 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_13 = False
        growing_13 = True
        return
    if wish_13:
        want_bush = blocked_13_1
        wish_13 = False
        blocked_13_1 = False
        blocked_13_2 = False
        if want_bush:
            if not bush_13:
                plant(Entities.Bush)
                bush_13 = True
        elif bush_13:
            harvest()
            bush_13 = False
        return
    if bush_13:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_13 = False
    growing_13 = True


def visit_wet_13():
    global bush_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global growing_13
    if growing_13:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_13:
            want_bush = blocked_13_1
            wish_13 = False
            blocked_13_1 = False
            blocked_13_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_13 = True
            else:
                bush_13 = False
            growing_13 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_13 = False
        growing_13 = True
        return
    if wish_13:
        want_bush = blocked_13_1
        wish_13 = False
        blocked_13_1 = False
        blocked_13_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_13:
                plant(Entities.Bush)
                bush_13 = True
        elif bush_13:
            harvest()
            bush_13 = False
        return
    if bush_13:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_13 = False
    growing_13 = True


def visit_hay_13():
    global bush_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global growing_13
    global wet_due_13
    if growing_13:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_13:
            want_bush = blocked_13_1
            wish_13 = False
            blocked_13_1 = False
            blocked_13_2 = False
            if wet_due_13:
                use_item(Items.Water, 4)
                wet_due_13 = False
            if want_bush:
                plant(Entities.Bush)
                bush_13 = True
            else:
                bush_13 = False
            growing_13 = False
            return
        if wet_due_13:
            use_item(Items.Water, 4)
            wet_due_13 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_13 = False
        growing_13 = True
        return
    if wish_13:
        want_bush = blocked_13_1
        wish_13 = False
        blocked_13_1 = False
        blocked_13_2 = False
        if wet_due_13:
            use_item(Items.Water, 4)
            wet_due_13 = False
        if want_bush:
            if not bush_13:
                plant(Entities.Bush)
                bush_13 = True
        elif bush_13:
            harvest()
            bush_13 = False
        return
    if bush_13:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_13:
        use_item(Items.Water, 4)
        wet_due_13 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_13 = False
    growing_13 = True


def visit_tail_13():
    global bush_13
    global wish_13
    global blocked_13_1
    global blocked_13_2
    global growing_13
    global wet_due_13
    global tail_need
    if growing_13:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_13:
            want_bush = blocked_13_1
            wish_13 = False
            blocked_13_1 = False
            blocked_13_2 = False
            if wet_due_13:
                use_item(Items.Water, 4)
                wet_due_13 = False
            if want_bush:
                plant(Entities.Bush)
                bush_13 = True
            else:
                bush_13 = False
            growing_13 = False
            return False
        if tail_need <= 0:
            growing_13 = False
            bush_13 = False
            return False
        if wet_due_13:
            use_item(Items.Water, 4)
            wet_due_13 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_13 = False
        growing_13 = True
        tail_need -= 409600
        return False
    if wish_13:
        want_bush = blocked_13_1
        wish_13 = False
        blocked_13_1 = False
        blocked_13_2 = False
        if wet_due_13:
            use_item(Items.Water, 4)
            wet_due_13 = False
        if want_bush:
            if not bush_13:
                plant(Entities.Bush)
                bush_13 = True
        elif bush_13:
            harvest()
            bush_13 = False
        return False
    if bush_13:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_13 = False
        return False
    if wet_due_13:
        use_item(Items.Water, 4)
        wet_due_13 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_13 = False
    growing_13 = True
    tail_need -= 409600
    return False


def work_fast_14():
    global not_14_1
    global not_14_2
    global not_14_3
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global soil_14
    global dirty_14
    b2 = blocked_14_2
    b1 = blocked_14_1
    blocked_14_1 = False
    blocked_14_2 = False
    blocked_14_3 = False
    dirty_14 = False
    if not b2:
        if soil_14:
            harvest()
        plant(Entities.Bush)
        not_14_1 = True
        not_14_2 = False
        not_14_3 = True
        return
    if not b1:
        if soil_14:
            till()
            soil_14 = False
        else:
            harvest()
        not_14_1 = False
        not_14_2 = True
        not_14_3 = True
        return
    if soil_14:
        harvest()
    else:
        till()
        soil_14 = True
    plant(Entities.Carrot)
    not_14_1 = True
    not_14_2 = True
    not_14_3 = False


def work_safe_14():
    global not_14_1
    global not_14_2
    global not_14_3
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    global soil_14
    global dirty_14
    b2 = blocked_14_2
    b1 = blocked_14_1
    blocked_14_1 = False
    blocked_14_2 = False
    blocked_14_3 = False
    dirty_14 = False
    if not b2:
        if soil_14:
            harvest()
        plant(Entities.Bush)
        not_14_1 = True
        not_14_2 = False
        not_14_3 = True
        return
    if not b1:
        if soil_14:
            till()
            soil_14 = False
        else:
            harvest()
        not_14_1 = False
        not_14_2 = True
        not_14_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_14:
                harvest()
            else:
                till()
                soil_14 = True
            plant(Entities.Carrot)
            not_14_1 = True
            not_14_2 = True
            not_14_3 = False
            return
    if not_14_2:
        if soil_14:
            harvest()
        plant(Entities.Bush)
        not_14_1 = True
        not_14_2 = False
        not_14_3 = True


def visit_l0_15():
    global bush_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global growing_15
    if wish_15:
        want_bush = blocked_15_1
        wish_15 = False
        blocked_15_1 = False
        blocked_15_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_15 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](11):
        harvest()
        plant(Entities.Tree)
    growing_15 = True


def visit_dry_15():
    global bush_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global growing_15
    if growing_15:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_15:
            want_bush = blocked_15_1
            wish_15 = False
            blocked_15_1 = False
            blocked_15_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_15 = True
            else:
                bush_15 = False
            growing_15 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_15 = False
        growing_15 = True
        return
    if wish_15:
        want_bush = blocked_15_1
        wish_15 = False
        blocked_15_1 = False
        blocked_15_2 = False
        if want_bush:
            if not bush_15:
                plant(Entities.Bush)
                bush_15 = True
        elif bush_15:
            harvest()
            bush_15 = False
        return
    if bush_15:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_15 = False
    growing_15 = True


def visit_wet_15():
    global bush_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global growing_15
    if growing_15:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_15:
            want_bush = blocked_15_1
            wish_15 = False
            blocked_15_1 = False
            blocked_15_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_15 = True
            else:
                bush_15 = False
            growing_15 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_15 = False
        growing_15 = True
        return
    if wish_15:
        want_bush = blocked_15_1
        wish_15 = False
        blocked_15_1 = False
        blocked_15_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_15:
                plant(Entities.Bush)
                bush_15 = True
        elif bush_15:
            harvest()
            bush_15 = False
        return
    if bush_15:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_15 = False
    growing_15 = True


def visit_hay_15():
    global bush_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global growing_15
    global wet_due_15
    if growing_15:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_15:
            want_bush = blocked_15_1
            wish_15 = False
            blocked_15_1 = False
            blocked_15_2 = False
            if wet_due_15:
                use_item(Items.Water, 4)
                wet_due_15 = False
            if want_bush:
                plant(Entities.Bush)
                bush_15 = True
            else:
                bush_15 = False
            growing_15 = False
            return
        if wet_due_15:
            use_item(Items.Water, 4)
            wet_due_15 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_15 = False
        growing_15 = True
        return
    if wish_15:
        want_bush = blocked_15_1
        wish_15 = False
        blocked_15_1 = False
        blocked_15_2 = False
        if wet_due_15:
            use_item(Items.Water, 4)
            wet_due_15 = False
        if want_bush:
            if not bush_15:
                plant(Entities.Bush)
                bush_15 = True
        elif bush_15:
            harvest()
            bush_15 = False
        return
    if bush_15:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_15:
        use_item(Items.Water, 4)
        wet_due_15 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_15 = False
    growing_15 = True


def visit_tail_15():
    global bush_15
    global wish_15
    global blocked_15_1
    global blocked_15_2
    global growing_15
    global wet_due_15
    global tail_need
    if growing_15:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_15:
            want_bush = blocked_15_1
            wish_15 = False
            blocked_15_1 = False
            blocked_15_2 = False
            if wet_due_15:
                use_item(Items.Water, 4)
                wet_due_15 = False
            if want_bush:
                plant(Entities.Bush)
                bush_15 = True
            else:
                bush_15 = False
            growing_15 = False
            return False
        if tail_need <= 0:
            growing_15 = False
            bush_15 = False
            return False
        if wet_due_15:
            use_item(Items.Water, 4)
            wet_due_15 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_15 = False
        growing_15 = True
        tail_need -= 409600
        return False
    if wish_15:
        want_bush = blocked_15_1
        wish_15 = False
        blocked_15_1 = False
        blocked_15_2 = False
        if wet_due_15:
            use_item(Items.Water, 4)
            wet_due_15 = False
        if want_bush:
            if not bush_15:
                plant(Entities.Bush)
                bush_15 = True
        elif bush_15:
            harvest()
            bush_15 = False
        return False
    if bush_15:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_15 = False
        return False
    if wet_due_15:
        use_item(Items.Water, 4)
        wet_due_15 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_15 = False
    growing_15 = True
    tail_need -= 409600
    return False


def work_fast_16():
    global not_16_1
    global not_16_2
    global not_16_3
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global soil_16
    global dirty_16
    b2 = blocked_16_2
    b1 = blocked_16_1
    blocked_16_1 = False
    blocked_16_2 = False
    blocked_16_3 = False
    dirty_16 = False
    if not b2:
        if soil_16:
            harvest()
        plant(Entities.Bush)
        not_16_1 = True
        not_16_2 = False
        not_16_3 = True
        return
    if not b1:
        if soil_16:
            till()
            soil_16 = False
        else:
            harvest()
        not_16_1 = False
        not_16_2 = True
        not_16_3 = True
        return
    if soil_16:
        harvest()
    else:
        till()
        soil_16 = True
    plant(Entities.Carrot)
    not_16_1 = True
    not_16_2 = True
    not_16_3 = False


def work_safe_16():
    global not_16_1
    global not_16_2
    global not_16_3
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    global soil_16
    global dirty_16
    b2 = blocked_16_2
    b1 = blocked_16_1
    blocked_16_1 = False
    blocked_16_2 = False
    blocked_16_3 = False
    dirty_16 = False
    if not b2:
        if soil_16:
            harvest()
        plant(Entities.Bush)
        not_16_1 = True
        not_16_2 = False
        not_16_3 = True
        return
    if not b1:
        if soil_16:
            till()
            soil_16 = False
        else:
            harvest()
        not_16_1 = False
        not_16_2 = True
        not_16_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_16:
                harvest()
            else:
                till()
                soil_16 = True
            plant(Entities.Carrot)
            not_16_1 = True
            not_16_2 = True
            not_16_3 = False
            return
    if not_16_2:
        if soil_16:
            harvest()
        plant(Entities.Bush)
        not_16_1 = True
        not_16_2 = False
        not_16_3 = True


def visit_l0_17():
    global bush_17
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global growing_17
    if wish_17:
        want_bush = blocked_17_1
        wish_17 = False
        blocked_17_1 = False
        blocked_17_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_17 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](15):
        harvest()
        plant(Entities.Tree)
    growing_17 = True


def visit_dry_17():
    global bush_17
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global growing_17
    if growing_17:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_17:
            want_bush = blocked_17_1
            wish_17 = False
            blocked_17_1 = False
            blocked_17_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_17 = True
            else:
                bush_17 = False
            growing_17 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_17 = False
        growing_17 = True
        return
    if wish_17:
        want_bush = blocked_17_1
        wish_17 = False
        blocked_17_1 = False
        blocked_17_2 = False
        if want_bush:
            if not bush_17:
                plant(Entities.Bush)
                bush_17 = True
        elif bush_17:
            harvest()
            bush_17 = False
        return
    if bush_17:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_17 = False
    growing_17 = True


def visit_wet_17():
    global bush_17
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global growing_17
    if growing_17:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_17:
            want_bush = blocked_17_1
            wish_17 = False
            blocked_17_1 = False
            blocked_17_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_17 = True
            else:
                bush_17 = False
            growing_17 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_17 = False
        growing_17 = True
        return
    if wish_17:
        want_bush = blocked_17_1
        wish_17 = False
        blocked_17_1 = False
        blocked_17_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_17:
                plant(Entities.Bush)
                bush_17 = True
        elif bush_17:
            harvest()
            bush_17 = False
        return
    if bush_17:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_17 = False
    growing_17 = True


def visit_hay_17():
    global bush_17
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global growing_17
    global wet_due_17
    if growing_17:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_17:
            want_bush = blocked_17_1
            wish_17 = False
            blocked_17_1 = False
            blocked_17_2 = False
            if wet_due_17:
                use_item(Items.Water, 4)
                wet_due_17 = False
            if want_bush:
                plant(Entities.Bush)
                bush_17 = True
            else:
                bush_17 = False
            growing_17 = False
            return
        if wet_due_17:
            use_item(Items.Water, 4)
            wet_due_17 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_17 = False
        growing_17 = True
        return
    if wish_17:
        want_bush = blocked_17_1
        wish_17 = False
        blocked_17_1 = False
        blocked_17_2 = False
        if wet_due_17:
            use_item(Items.Water, 4)
            wet_due_17 = False
        if want_bush:
            if not bush_17:
                plant(Entities.Bush)
                bush_17 = True
        elif bush_17:
            harvest()
            bush_17 = False
        return
    if bush_17:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_17:
        use_item(Items.Water, 4)
        wet_due_17 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_17 = False
    growing_17 = True


def visit_tail_17():
    global bush_17
    global wish_17
    global blocked_17_1
    global blocked_17_2
    global growing_17
    global wet_due_17
    global tail_need
    if growing_17:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_17:
            want_bush = blocked_17_1
            wish_17 = False
            blocked_17_1 = False
            blocked_17_2 = False
            if wet_due_17:
                use_item(Items.Water, 4)
                wet_due_17 = False
            if want_bush:
                plant(Entities.Bush)
                bush_17 = True
            else:
                bush_17 = False
            growing_17 = False
            return False
        if tail_need <= 0:
            growing_17 = False
            bush_17 = False
            return False
        if wet_due_17:
            use_item(Items.Water, 4)
            wet_due_17 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_17 = False
        growing_17 = True
        tail_need -= 409600
        return False
    if wish_17:
        want_bush = blocked_17_1
        wish_17 = False
        blocked_17_1 = False
        blocked_17_2 = False
        if wet_due_17:
            use_item(Items.Water, 4)
            wet_due_17 = False
        if want_bush:
            if not bush_17:
                plant(Entities.Bush)
                bush_17 = True
        elif bush_17:
            harvest()
            bush_17 = False
        return False
    if bush_17:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_17 = False
        return False
    if wet_due_17:
        use_item(Items.Water, 4)
        wet_due_17 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_17 = False
    growing_17 = True
    tail_need -= 409600
    return False


def work_fast_18():
    global not_18_1
    global not_18_2
    global not_18_3
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global soil_18
    global dirty_18
    b2 = blocked_18_2
    b1 = blocked_18_1
    blocked_18_1 = False
    blocked_18_2 = False
    blocked_18_3 = False
    dirty_18 = False
    if not b2:
        if soil_18:
            harvest()
        plant(Entities.Bush)
        not_18_1 = True
        not_18_2 = False
        not_18_3 = True
        return
    if not b1:
        if soil_18:
            till()
            soil_18 = False
        else:
            harvest()
        not_18_1 = False
        not_18_2 = True
        not_18_3 = True
        return
    if soil_18:
        harvest()
    else:
        till()
        soil_18 = True
    plant(Entities.Carrot)
    not_18_1 = True
    not_18_2 = True
    not_18_3 = False


def work_safe_18():
    global not_18_1
    global not_18_2
    global not_18_3
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    global soil_18
    global dirty_18
    b2 = blocked_18_2
    b1 = blocked_18_1
    blocked_18_1 = False
    blocked_18_2 = False
    blocked_18_3 = False
    dirty_18 = False
    if not b2:
        if soil_18:
            harvest()
        plant(Entities.Bush)
        not_18_1 = True
        not_18_2 = False
        not_18_3 = True
        return
    if not b1:
        if soil_18:
            till()
            soil_18 = False
        else:
            harvest()
        not_18_1 = False
        not_18_2 = True
        not_18_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_18:
                harvest()
            else:
                till()
                soil_18 = True
            plant(Entities.Carrot)
            not_18_1 = True
            not_18_2 = True
            not_18_3 = False
            return
    if not_18_2:
        if soil_18:
            harvest()
        plant(Entities.Bush)
        not_18_1 = True
        not_18_2 = False
        not_18_3 = True


def visit_l0_19():
    global bush_19
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global growing_19
    if wish_19:
        want_bush = blocked_19_1
        wish_19 = False
        blocked_19_1 = False
        blocked_19_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_19 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](3):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_19 = True


def visit_dry_19():
    global bush_19
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global growing_19
    if growing_19:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_19:
            want_bush = blocked_19_1
            wish_19 = False
            blocked_19_1 = False
            blocked_19_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_19 = True
            else:
                bush_19 = False
            growing_19 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_19 = False
        growing_19 = True
        return
    if wish_19:
        want_bush = blocked_19_1
        wish_19 = False
        blocked_19_1 = False
        blocked_19_2 = False
        if want_bush:
            if not bush_19:
                plant(Entities.Bush)
                bush_19 = True
        elif bush_19:
            harvest()
            bush_19 = False
        return
    if bush_19:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_19 = False
    growing_19 = True


def visit_wet_19():
    global bush_19
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global growing_19
    if growing_19:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_19:
            want_bush = blocked_19_1
            wish_19 = False
            blocked_19_1 = False
            blocked_19_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_19 = True
            else:
                bush_19 = False
            growing_19 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_19 = False
        growing_19 = True
        return
    if wish_19:
        want_bush = blocked_19_1
        wish_19 = False
        blocked_19_1 = False
        blocked_19_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_19:
                plant(Entities.Bush)
                bush_19 = True
        elif bush_19:
            harvest()
            bush_19 = False
        return
    if bush_19:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_19 = False
    growing_19 = True


def visit_hay_19():
    global bush_19
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global growing_19
    global wet_due_19
    if growing_19:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_19:
            want_bush = blocked_19_1
            wish_19 = False
            blocked_19_1 = False
            blocked_19_2 = False
            if wet_due_19:
                use_item(Items.Water, 4)
                wet_due_19 = False
            if want_bush:
                plant(Entities.Bush)
                bush_19 = True
            else:
                bush_19 = False
            growing_19 = False
            return
        if wet_due_19:
            use_item(Items.Water, 4)
            wet_due_19 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_19 = False
        growing_19 = True
        return
    if wish_19:
        want_bush = blocked_19_1
        wish_19 = False
        blocked_19_1 = False
        blocked_19_2 = False
        if wet_due_19:
            use_item(Items.Water, 4)
            wet_due_19 = False
        if want_bush:
            if not bush_19:
                plant(Entities.Bush)
                bush_19 = True
        elif bush_19:
            harvest()
            bush_19 = False
        return
    if bush_19:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_19:
        use_item(Items.Water, 4)
        wet_due_19 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_19 = False
    growing_19 = True


def visit_tail_19():
    global bush_19
    global wish_19
    global blocked_19_1
    global blocked_19_2
    global growing_19
    global wet_due_19
    global tail_need
    if growing_19:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_19:
            want_bush = blocked_19_1
            wish_19 = False
            blocked_19_1 = False
            blocked_19_2 = False
            if wet_due_19:
                use_item(Items.Water, 4)
                wet_due_19 = False
            if want_bush:
                plant(Entities.Bush)
                bush_19 = True
            else:
                bush_19 = False
            growing_19 = False
            return False
        if tail_need <= 0:
            growing_19 = False
            bush_19 = False
            return False
        if wet_due_19:
            use_item(Items.Water, 4)
            wet_due_19 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_19 = False
        growing_19 = True
        tail_need -= 409600
        return False
    if wish_19:
        want_bush = blocked_19_1
        wish_19 = False
        blocked_19_1 = False
        blocked_19_2 = False
        if wet_due_19:
            use_item(Items.Water, 4)
            wet_due_19 = False
        if want_bush:
            if not bush_19:
                plant(Entities.Bush)
                bush_19 = True
        elif bush_19:
            harvest()
            bush_19 = False
        return False
    if bush_19:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_19 = False
        return False
    if wet_due_19:
        use_item(Items.Water, 4)
        wet_due_19 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_19 = False
    growing_19 = True
    tail_need -= 409600
    return False


def work_fast_20():
    global not_20_1
    global not_20_2
    global not_20_3
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global soil_20
    global dirty_20
    b2 = blocked_20_2
    b1 = blocked_20_1
    blocked_20_1 = False
    blocked_20_2 = False
    blocked_20_3 = False
    dirty_20 = False
    if not b2:
        if soil_20:
            harvest()
        plant(Entities.Bush)
        not_20_1 = True
        not_20_2 = False
        not_20_3 = True
        return
    if not b1:
        if soil_20:
            till()
            soil_20 = False
        else:
            harvest()
        not_20_1 = False
        not_20_2 = True
        not_20_3 = True
        return
    if soil_20:
        harvest()
    else:
        till()
        soil_20 = True
    plant(Entities.Carrot)
    not_20_1 = True
    not_20_2 = True
    not_20_3 = False


def work_safe_20():
    global not_20_1
    global not_20_2
    global not_20_3
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    global soil_20
    global dirty_20
    b2 = blocked_20_2
    b1 = blocked_20_1
    blocked_20_1 = False
    blocked_20_2 = False
    blocked_20_3 = False
    dirty_20 = False
    if not b2:
        if soil_20:
            harvest()
        plant(Entities.Bush)
        not_20_1 = True
        not_20_2 = False
        not_20_3 = True
        return
    if not b1:
        if soil_20:
            till()
            soil_20 = False
        else:
            harvest()
        not_20_1 = False
        not_20_2 = True
        not_20_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_20:
                harvest()
            else:
                till()
                soil_20 = True
            plant(Entities.Carrot)
            not_20_1 = True
            not_20_2 = True
            not_20_3 = False
            return
    if not_20_2:
        if soil_20:
            harvest()
        plant(Entities.Bush)
        not_20_1 = True
        not_20_2 = False
        not_20_3 = True


def visit_l0_21():
    global bush_21
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global growing_21
    if wish_21:
        want_bush = blocked_21_1
        wish_21 = False
        blocked_21_1 = False
        blocked_21_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_21 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](7):
        harvest()
        plant(Entities.Tree)
    growing_21 = True


def visit_dry_21():
    global bush_21
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global growing_21
    if growing_21:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_21:
            want_bush = blocked_21_1
            wish_21 = False
            blocked_21_1 = False
            blocked_21_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_21 = True
            else:
                bush_21 = False
            growing_21 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_21 = False
        growing_21 = True
        return
    if wish_21:
        want_bush = blocked_21_1
        wish_21 = False
        blocked_21_1 = False
        blocked_21_2 = False
        if want_bush:
            if not bush_21:
                plant(Entities.Bush)
                bush_21 = True
        elif bush_21:
            harvest()
            bush_21 = False
        return
    if bush_21:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_21 = False
    growing_21 = True


def visit_wet_21():
    global bush_21
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global growing_21
    if growing_21:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_21:
            want_bush = blocked_21_1
            wish_21 = False
            blocked_21_1 = False
            blocked_21_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_21 = True
            else:
                bush_21 = False
            growing_21 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_21 = False
        growing_21 = True
        return
    if wish_21:
        want_bush = blocked_21_1
        wish_21 = False
        blocked_21_1 = False
        blocked_21_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_21:
                plant(Entities.Bush)
                bush_21 = True
        elif bush_21:
            harvest()
            bush_21 = False
        return
    if bush_21:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_21 = False
    growing_21 = True


def visit_hay_21():
    global bush_21
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global growing_21
    global wet_due_21
    if growing_21:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_21:
            want_bush = blocked_21_1
            wish_21 = False
            blocked_21_1 = False
            blocked_21_2 = False
            if wet_due_21:
                use_item(Items.Water, 4)
                wet_due_21 = False
            if want_bush:
                plant(Entities.Bush)
                bush_21 = True
            else:
                bush_21 = False
            growing_21 = False
            return
        if wet_due_21:
            use_item(Items.Water, 4)
            wet_due_21 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_21 = False
        growing_21 = True
        return
    if wish_21:
        want_bush = blocked_21_1
        wish_21 = False
        blocked_21_1 = False
        blocked_21_2 = False
        if wet_due_21:
            use_item(Items.Water, 4)
            wet_due_21 = False
        if want_bush:
            if not bush_21:
                plant(Entities.Bush)
                bush_21 = True
        elif bush_21:
            harvest()
            bush_21 = False
        return
    if bush_21:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_21:
        use_item(Items.Water, 4)
        wet_due_21 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_21 = False
    growing_21 = True


def visit_tail_21():
    global bush_21
    global wish_21
    global blocked_21_1
    global blocked_21_2
    global growing_21
    global wet_due_21
    global tail_need
    if growing_21:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_21:
            want_bush = blocked_21_1
            wish_21 = False
            blocked_21_1 = False
            blocked_21_2 = False
            if wet_due_21:
                use_item(Items.Water, 4)
                wet_due_21 = False
            if want_bush:
                plant(Entities.Bush)
                bush_21 = True
            else:
                bush_21 = False
            growing_21 = False
            return False
        if tail_need <= 0:
            growing_21 = False
            bush_21 = False
            return False
        if wet_due_21:
            use_item(Items.Water, 4)
            wet_due_21 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_21 = False
        growing_21 = True
        tail_need -= 409600
        return False
    if wish_21:
        want_bush = blocked_21_1
        wish_21 = False
        blocked_21_1 = False
        blocked_21_2 = False
        if wet_due_21:
            use_item(Items.Water, 4)
            wet_due_21 = False
        if want_bush:
            if not bush_21:
                plant(Entities.Bush)
                bush_21 = True
        elif bush_21:
            harvest()
            bush_21 = False
        return False
    if bush_21:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_21 = False
        return False
    if wet_due_21:
        use_item(Items.Water, 4)
        wet_due_21 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_21 = False
    growing_21 = True
    tail_need -= 409600
    return False


def work_fast_22():
    global not_22_1
    global not_22_2
    global not_22_3
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global soil_22
    global dirty_22
    b2 = blocked_22_2
    b1 = blocked_22_1
    blocked_22_1 = False
    blocked_22_2 = False
    blocked_22_3 = False
    dirty_22 = False
    if not b2:
        if soil_22:
            harvest()
        plant(Entities.Bush)
        not_22_1 = True
        not_22_2 = False
        not_22_3 = True
        return
    if not b1:
        if soil_22:
            till()
            soil_22 = False
        else:
            harvest()
        not_22_1 = False
        not_22_2 = True
        not_22_3 = True
        return
    if soil_22:
        harvest()
    else:
        till()
        soil_22 = True
    plant(Entities.Carrot)
    not_22_1 = True
    not_22_2 = True
    not_22_3 = False


def work_safe_22():
    global not_22_1
    global not_22_2
    global not_22_3
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    global soil_22
    global dirty_22
    b2 = blocked_22_2
    b1 = blocked_22_1
    blocked_22_1 = False
    blocked_22_2 = False
    blocked_22_3 = False
    dirty_22 = False
    if not b2:
        if soil_22:
            harvest()
        plant(Entities.Bush)
        not_22_1 = True
        not_22_2 = False
        not_22_3 = True
        return
    if not b1:
        if soil_22:
            till()
            soil_22 = False
        else:
            harvest()
        not_22_1 = False
        not_22_2 = True
        not_22_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_22:
                harvest()
            else:
                till()
                soil_22 = True
            plant(Entities.Carrot)
            not_22_1 = True
            not_22_2 = True
            not_22_3 = False
            return
    if not_22_2:
        if soil_22:
            harvest()
        plant(Entities.Bush)
        not_22_1 = True
        not_22_2 = False
        not_22_3 = True


def visit_l0_23():
    global bush_23
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global growing_23
    if wish_23:
        want_bush = blocked_23_1
        wish_23 = False
        blocked_23_1 = False
        blocked_23_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_23 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](11):
        harvest()
        plant(Entities.Tree)
    growing_23 = True


def visit_dry_23():
    global bush_23
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global growing_23
    if growing_23:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_23:
            want_bush = blocked_23_1
            wish_23 = False
            blocked_23_1 = False
            blocked_23_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_23 = True
            else:
                bush_23 = False
            growing_23 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_23 = False
        growing_23 = True
        return
    if wish_23:
        want_bush = blocked_23_1
        wish_23 = False
        blocked_23_1 = False
        blocked_23_2 = False
        if want_bush:
            if not bush_23:
                plant(Entities.Bush)
                bush_23 = True
        elif bush_23:
            harvest()
            bush_23 = False
        return
    if bush_23:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_23 = False
    growing_23 = True


def visit_wet_23():
    global bush_23
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global growing_23
    if growing_23:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_23:
            want_bush = blocked_23_1
            wish_23 = False
            blocked_23_1 = False
            blocked_23_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_23 = True
            else:
                bush_23 = False
            growing_23 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_23 = False
        growing_23 = True
        return
    if wish_23:
        want_bush = blocked_23_1
        wish_23 = False
        blocked_23_1 = False
        blocked_23_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_23:
                plant(Entities.Bush)
                bush_23 = True
        elif bush_23:
            harvest()
            bush_23 = False
        return
    if bush_23:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_23 = False
    growing_23 = True


def visit_hay_23():
    global bush_23
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global growing_23
    global wet_due_23
    if growing_23:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_23:
            want_bush = blocked_23_1
            wish_23 = False
            blocked_23_1 = False
            blocked_23_2 = False
            if wet_due_23:
                use_item(Items.Water, 4)
                wet_due_23 = False
            if want_bush:
                plant(Entities.Bush)
                bush_23 = True
            else:
                bush_23 = False
            growing_23 = False
            return
        if wet_due_23:
            use_item(Items.Water, 4)
            wet_due_23 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_23 = False
        growing_23 = True
        return
    if wish_23:
        want_bush = blocked_23_1
        wish_23 = False
        blocked_23_1 = False
        blocked_23_2 = False
        if wet_due_23:
            use_item(Items.Water, 4)
            wet_due_23 = False
        if want_bush:
            if not bush_23:
                plant(Entities.Bush)
                bush_23 = True
        elif bush_23:
            harvest()
            bush_23 = False
        return
    if bush_23:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_23:
        use_item(Items.Water, 4)
        wet_due_23 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_23 = False
    growing_23 = True


def visit_tail_23():
    global bush_23
    global wish_23
    global blocked_23_1
    global blocked_23_2
    global growing_23
    global wet_due_23
    global tail_need
    if growing_23:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_23:
            want_bush = blocked_23_1
            wish_23 = False
            blocked_23_1 = False
            blocked_23_2 = False
            if wet_due_23:
                use_item(Items.Water, 4)
                wet_due_23 = False
            if want_bush:
                plant(Entities.Bush)
                bush_23 = True
            else:
                bush_23 = False
            growing_23 = False
            return False
        if tail_need <= 0:
            growing_23 = False
            bush_23 = False
            return False
        if wet_due_23:
            use_item(Items.Water, 4)
            wet_due_23 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_23 = False
        growing_23 = True
        tail_need -= 409600
        return False
    if wish_23:
        want_bush = blocked_23_1
        wish_23 = False
        blocked_23_1 = False
        blocked_23_2 = False
        if wet_due_23:
            use_item(Items.Water, 4)
            wet_due_23 = False
        if want_bush:
            if not bush_23:
                plant(Entities.Bush)
                bush_23 = True
        elif bush_23:
            harvest()
            bush_23 = False
        return False
    if bush_23:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_23 = False
        return False
    if wet_due_23:
        use_item(Items.Water, 4)
        wet_due_23 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_23 = False
    growing_23 = True
    tail_need -= 409600
    return False


def visit_l0_24():
    global bush_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global growing_24
    if wish_24:
        want_bush = blocked_24_1
        wish_24 = False
        blocked_24_1 = False
        blocked_24_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_24 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](14):
        harvest()
        plant(Entities.Tree)
    growing_24 = True


def visit_dry_24():
    global bush_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global growing_24
    if growing_24:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_24:
            want_bush = blocked_24_1
            wish_24 = False
            blocked_24_1 = False
            blocked_24_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_24 = True
            else:
                bush_24 = False
            growing_24 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_24 = False
        growing_24 = True
        return
    if wish_24:
        want_bush = blocked_24_1
        wish_24 = False
        blocked_24_1 = False
        blocked_24_2 = False
        if want_bush:
            if not bush_24:
                plant(Entities.Bush)
                bush_24 = True
        elif bush_24:
            harvest()
            bush_24 = False
        return
    if bush_24:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_24 = False
    growing_24 = True


def visit_wet_24():
    global bush_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global growing_24
    if growing_24:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_24:
            want_bush = blocked_24_1
            wish_24 = False
            blocked_24_1 = False
            blocked_24_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_24 = True
            else:
                bush_24 = False
            growing_24 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_24 = False
        growing_24 = True
        return
    if wish_24:
        want_bush = blocked_24_1
        wish_24 = False
        blocked_24_1 = False
        blocked_24_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_24:
                plant(Entities.Bush)
                bush_24 = True
        elif bush_24:
            harvest()
            bush_24 = False
        return
    if bush_24:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_24 = False
    growing_24 = True


def visit_hay_24():
    global bush_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global growing_24
    global wet_due_24
    if growing_24:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_24:
            want_bush = blocked_24_1
            wish_24 = False
            blocked_24_1 = False
            blocked_24_2 = False
            if wet_due_24:
                use_item(Items.Water, 4)
                wet_due_24 = False
            if want_bush:
                plant(Entities.Bush)
                bush_24 = True
            else:
                bush_24 = False
            growing_24 = False
            return
        if wet_due_24:
            use_item(Items.Water, 4)
            wet_due_24 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_24 = False
        growing_24 = True
        return
    if wish_24:
        want_bush = blocked_24_1
        wish_24 = False
        blocked_24_1 = False
        blocked_24_2 = False
        if wet_due_24:
            use_item(Items.Water, 4)
            wet_due_24 = False
        if want_bush:
            if not bush_24:
                plant(Entities.Bush)
                bush_24 = True
        elif bush_24:
            harvest()
            bush_24 = False
        return
    if bush_24:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_24:
        use_item(Items.Water, 4)
        wet_due_24 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_24 = False
    growing_24 = True


def visit_tail_24():
    global bush_24
    global wish_24
    global blocked_24_1
    global blocked_24_2
    global growing_24
    global wet_due_24
    global tail_need
    if growing_24:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_24:
            want_bush = blocked_24_1
            wish_24 = False
            blocked_24_1 = False
            blocked_24_2 = False
            if wet_due_24:
                use_item(Items.Water, 4)
                wet_due_24 = False
            if want_bush:
                plant(Entities.Bush)
                bush_24 = True
            else:
                bush_24 = False
            growing_24 = False
            return False
        if tail_need <= 0:
            growing_24 = False
            bush_24 = False
            return False
        if wet_due_24:
            use_item(Items.Water, 4)
            wet_due_24 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_24 = False
        growing_24 = True
        tail_need -= 409600
        return False
    if wish_24:
        want_bush = blocked_24_1
        wish_24 = False
        blocked_24_1 = False
        blocked_24_2 = False
        if wet_due_24:
            use_item(Items.Water, 4)
            wet_due_24 = False
        if want_bush:
            if not bush_24:
                plant(Entities.Bush)
                bush_24 = True
        elif bush_24:
            harvest()
            bush_24 = False
        return False
    if bush_24:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_24 = False
        return False
    if wet_due_24:
        use_item(Items.Water, 4)
        wet_due_24 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_24 = False
    growing_24 = True
    tail_need -= 409600
    return False


def work_fast_25():
    global not_25_1
    global not_25_2
    global not_25_3
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global soil_25
    global dirty_25
    b2 = blocked_25_2
    b1 = blocked_25_1
    blocked_25_1 = False
    blocked_25_2 = False
    blocked_25_3 = False
    dirty_25 = False
    if not b2:
        if soil_25:
            harvest()
        plant(Entities.Bush)
        not_25_1 = True
        not_25_2 = False
        not_25_3 = True
        return
    if not b1:
        if soil_25:
            till()
            soil_25 = False
        else:
            harvest()
        not_25_1 = False
        not_25_2 = True
        not_25_3 = True
        return
    if soil_25:
        harvest()
    else:
        till()
        soil_25 = True
    plant(Entities.Carrot)
    not_25_1 = True
    not_25_2 = True
    not_25_3 = False


def work_safe_25():
    global not_25_1
    global not_25_2
    global not_25_3
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    global soil_25
    global dirty_25
    b2 = blocked_25_2
    b1 = blocked_25_1
    blocked_25_1 = False
    blocked_25_2 = False
    blocked_25_3 = False
    dirty_25 = False
    if not b2:
        if soil_25:
            harvest()
        plant(Entities.Bush)
        not_25_1 = True
        not_25_2 = False
        not_25_3 = True
        return
    if not b1:
        if soil_25:
            till()
            soil_25 = False
        else:
            harvest()
        not_25_1 = False
        not_25_2 = True
        not_25_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_25:
                harvest()
            else:
                till()
                soil_25 = True
            plant(Entities.Carrot)
            not_25_1 = True
            not_25_2 = True
            not_25_3 = False
            return
    if not_25_2:
        if soil_25:
            harvest()
        plant(Entities.Bush)
        not_25_1 = True
        not_25_2 = False
        not_25_3 = True


def visit_l0_26():
    global bush_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global growing_26
    if wish_26:
        want_bush = blocked_26_1
        wish_26 = False
        blocked_26_1 = False
        blocked_26_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_26 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](2):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_26 = True


def visit_dry_26():
    global bush_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global growing_26
    if growing_26:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_26:
            want_bush = blocked_26_1
            wish_26 = False
            blocked_26_1 = False
            blocked_26_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_26 = True
            else:
                bush_26 = False
            growing_26 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_26 = False
        growing_26 = True
        return
    if wish_26:
        want_bush = blocked_26_1
        wish_26 = False
        blocked_26_1 = False
        blocked_26_2 = False
        if want_bush:
            if not bush_26:
                plant(Entities.Bush)
                bush_26 = True
        elif bush_26:
            harvest()
            bush_26 = False
        return
    if bush_26:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_26 = False
    growing_26 = True


def visit_wet_26():
    global bush_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global growing_26
    if growing_26:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_26:
            want_bush = blocked_26_1
            wish_26 = False
            blocked_26_1 = False
            blocked_26_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_26 = True
            else:
                bush_26 = False
            growing_26 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_26 = False
        growing_26 = True
        return
    if wish_26:
        want_bush = blocked_26_1
        wish_26 = False
        blocked_26_1 = False
        blocked_26_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_26:
                plant(Entities.Bush)
                bush_26 = True
        elif bush_26:
            harvest()
            bush_26 = False
        return
    if bush_26:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_26 = False
    growing_26 = True


def visit_hay_26():
    global bush_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global growing_26
    global wet_due_26
    if growing_26:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_26:
            want_bush = blocked_26_1
            wish_26 = False
            blocked_26_1 = False
            blocked_26_2 = False
            if wet_due_26:
                use_item(Items.Water, 4)
                wet_due_26 = False
            if want_bush:
                plant(Entities.Bush)
                bush_26 = True
            else:
                bush_26 = False
            growing_26 = False
            return
        if wet_due_26:
            use_item(Items.Water, 4)
            wet_due_26 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_26 = False
        growing_26 = True
        return
    if wish_26:
        want_bush = blocked_26_1
        wish_26 = False
        blocked_26_1 = False
        blocked_26_2 = False
        if wet_due_26:
            use_item(Items.Water, 4)
            wet_due_26 = False
        if want_bush:
            if not bush_26:
                plant(Entities.Bush)
                bush_26 = True
        elif bush_26:
            harvest()
            bush_26 = False
        return
    if bush_26:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_26:
        use_item(Items.Water, 4)
        wet_due_26 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_26 = False
    growing_26 = True


def visit_tail_26():
    global bush_26
    global wish_26
    global blocked_26_1
    global blocked_26_2
    global growing_26
    global wet_due_26
    global tail_need
    if growing_26:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_26:
            want_bush = blocked_26_1
            wish_26 = False
            blocked_26_1 = False
            blocked_26_2 = False
            if wet_due_26:
                use_item(Items.Water, 4)
                wet_due_26 = False
            if want_bush:
                plant(Entities.Bush)
                bush_26 = True
            else:
                bush_26 = False
            growing_26 = False
            return False
        if tail_need <= 0:
            growing_26 = False
            bush_26 = False
            return False
        if wet_due_26:
            use_item(Items.Water, 4)
            wet_due_26 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_26 = False
        growing_26 = True
        tail_need -= 409600
        return False
    if wish_26:
        want_bush = blocked_26_1
        wish_26 = False
        blocked_26_1 = False
        blocked_26_2 = False
        if wet_due_26:
            use_item(Items.Water, 4)
            wet_due_26 = False
        if want_bush:
            if not bush_26:
                plant(Entities.Bush)
                bush_26 = True
        elif bush_26:
            harvest()
            bush_26 = False
        return False
    if bush_26:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_26 = False
        return False
    if wet_due_26:
        use_item(Items.Water, 4)
        wet_due_26 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_26 = False
    growing_26 = True
    tail_need -= 409600
    return False


def work_fast_27():
    global not_27_1
    global not_27_2
    global not_27_3
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global soil_27
    global dirty_27
    b2 = blocked_27_2
    b1 = blocked_27_1
    blocked_27_1 = False
    blocked_27_2 = False
    blocked_27_3 = False
    dirty_27 = False
    if not b2:
        if soil_27:
            harvest()
        plant(Entities.Bush)
        not_27_1 = True
        not_27_2 = False
        not_27_3 = True
        return
    if not b1:
        if soil_27:
            till()
            soil_27 = False
        else:
            harvest()
        not_27_1 = False
        not_27_2 = True
        not_27_3 = True
        return
    if soil_27:
        harvest()
    else:
        till()
        soil_27 = True
    plant(Entities.Carrot)
    not_27_1 = True
    not_27_2 = True
    not_27_3 = False


def work_safe_27():
    global not_27_1
    global not_27_2
    global not_27_3
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    global soil_27
    global dirty_27
    b2 = blocked_27_2
    b1 = blocked_27_1
    blocked_27_1 = False
    blocked_27_2 = False
    blocked_27_3 = False
    dirty_27 = False
    if not b2:
        if soil_27:
            harvest()
        plant(Entities.Bush)
        not_27_1 = True
        not_27_2 = False
        not_27_3 = True
        return
    if not b1:
        if soil_27:
            till()
            soil_27 = False
        else:
            harvest()
        not_27_1 = False
        not_27_2 = True
        not_27_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_27:
                harvest()
            else:
                till()
                soil_27 = True
            plant(Entities.Carrot)
            not_27_1 = True
            not_27_2 = True
            not_27_3 = False
            return
    if not_27_2:
        if soil_27:
            harvest()
        plant(Entities.Bush)
        not_27_1 = True
        not_27_2 = False
        not_27_3 = True


def visit_l0_28():
    global bush_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global growing_28
    if wish_28:
        want_bush = blocked_28_1
        wish_28 = False
        blocked_28_1 = False
        blocked_28_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_28 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](6):
        harvest()
        plant(Entities.Tree)
    growing_28 = True


def visit_dry_28():
    global bush_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global growing_28
    if growing_28:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_28:
            want_bush = blocked_28_1
            wish_28 = False
            blocked_28_1 = False
            blocked_28_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_28 = True
            else:
                bush_28 = False
            growing_28 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_28 = False
        growing_28 = True
        return
    if wish_28:
        want_bush = blocked_28_1
        wish_28 = False
        blocked_28_1 = False
        blocked_28_2 = False
        if want_bush:
            if not bush_28:
                plant(Entities.Bush)
                bush_28 = True
        elif bush_28:
            harvest()
            bush_28 = False
        return
    if bush_28:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_28 = False
    growing_28 = True


def visit_wet_28():
    global bush_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global growing_28
    if growing_28:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_28:
            want_bush = blocked_28_1
            wish_28 = False
            blocked_28_1 = False
            blocked_28_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_28 = True
            else:
                bush_28 = False
            growing_28 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_28 = False
        growing_28 = True
        return
    if wish_28:
        want_bush = blocked_28_1
        wish_28 = False
        blocked_28_1 = False
        blocked_28_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_28:
                plant(Entities.Bush)
                bush_28 = True
        elif bush_28:
            harvest()
            bush_28 = False
        return
    if bush_28:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_28 = False
    growing_28 = True


def visit_hay_28():
    global bush_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global growing_28
    global wet_due_28
    if growing_28:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_28:
            want_bush = blocked_28_1
            wish_28 = False
            blocked_28_1 = False
            blocked_28_2 = False
            if wet_due_28:
                use_item(Items.Water, 4)
                wet_due_28 = False
            if want_bush:
                plant(Entities.Bush)
                bush_28 = True
            else:
                bush_28 = False
            growing_28 = False
            return
        if wet_due_28:
            use_item(Items.Water, 4)
            wet_due_28 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_28 = False
        growing_28 = True
        return
    if wish_28:
        want_bush = blocked_28_1
        wish_28 = False
        blocked_28_1 = False
        blocked_28_2 = False
        if wet_due_28:
            use_item(Items.Water, 4)
            wet_due_28 = False
        if want_bush:
            if not bush_28:
                plant(Entities.Bush)
                bush_28 = True
        elif bush_28:
            harvest()
            bush_28 = False
        return
    if bush_28:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_28:
        use_item(Items.Water, 4)
        wet_due_28 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_28 = False
    growing_28 = True


def visit_tail_28():
    global bush_28
    global wish_28
    global blocked_28_1
    global blocked_28_2
    global growing_28
    global wet_due_28
    global tail_need
    if growing_28:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_28:
            want_bush = blocked_28_1
            wish_28 = False
            blocked_28_1 = False
            blocked_28_2 = False
            if wet_due_28:
                use_item(Items.Water, 4)
                wet_due_28 = False
            if want_bush:
                plant(Entities.Bush)
                bush_28 = True
            else:
                bush_28 = False
            growing_28 = False
            return False
        if tail_need <= 0:
            growing_28 = False
            bush_28 = False
            return False
        if wet_due_28:
            use_item(Items.Water, 4)
            wet_due_28 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_28 = False
        growing_28 = True
        tail_need -= 409600
        return False
    if wish_28:
        want_bush = blocked_28_1
        wish_28 = False
        blocked_28_1 = False
        blocked_28_2 = False
        if wet_due_28:
            use_item(Items.Water, 4)
            wet_due_28 = False
        if want_bush:
            if not bush_28:
                plant(Entities.Bush)
                bush_28 = True
        elif bush_28:
            harvest()
            bush_28 = False
        return False
    if bush_28:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_28 = False
        return False
    if wet_due_28:
        use_item(Items.Water, 4)
        wet_due_28 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_28 = False
    growing_28 = True
    tail_need -= 409600
    return False


def work_fast_29():
    global not_29_1
    global not_29_2
    global not_29_3
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global soil_29
    global dirty_29
    b2 = blocked_29_2
    b1 = blocked_29_1
    blocked_29_1 = False
    blocked_29_2 = False
    blocked_29_3 = False
    dirty_29 = False
    if not b2:
        if soil_29:
            harvest()
        plant(Entities.Bush)
        not_29_1 = True
        not_29_2 = False
        not_29_3 = True
        return
    if not b1:
        if soil_29:
            till()
            soil_29 = False
        else:
            harvest()
        not_29_1 = False
        not_29_2 = True
        not_29_3 = True
        return
    if soil_29:
        harvest()
    else:
        till()
        soil_29 = True
    plant(Entities.Carrot)
    not_29_1 = True
    not_29_2 = True
    not_29_3 = False


def work_safe_29():
    global not_29_1
    global not_29_2
    global not_29_3
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    global soil_29
    global dirty_29
    b2 = blocked_29_2
    b1 = blocked_29_1
    blocked_29_1 = False
    blocked_29_2 = False
    blocked_29_3 = False
    dirty_29 = False
    if not b2:
        if soil_29:
            harvest()
        plant(Entities.Bush)
        not_29_1 = True
        not_29_2 = False
        not_29_3 = True
        return
    if not b1:
        if soil_29:
            till()
            soil_29 = False
        else:
            harvest()
        not_29_1 = False
        not_29_2 = True
        not_29_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_29:
                harvest()
            else:
                till()
                soil_29 = True
            plant(Entities.Carrot)
            not_29_1 = True
            not_29_2 = True
            not_29_3 = False
            return
    if not_29_2:
        if soil_29:
            harvest()
        plant(Entities.Bush)
        not_29_1 = True
        not_29_2 = False
        not_29_3 = True


def visit_l0_30():
    global bush_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global growing_30
    if wish_30:
        want_bush = blocked_30_1
        wish_30 = False
        blocked_30_1 = False
        blocked_30_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_30 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](10):
        harvest()
        plant(Entities.Tree)
    growing_30 = True


def visit_dry_30():
    global bush_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global growing_30
    if growing_30:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_30:
            want_bush = blocked_30_1
            wish_30 = False
            blocked_30_1 = False
            blocked_30_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_30 = True
            else:
                bush_30 = False
            growing_30 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_30 = False
        growing_30 = True
        return
    if wish_30:
        want_bush = blocked_30_1
        wish_30 = False
        blocked_30_1 = False
        blocked_30_2 = False
        if want_bush:
            if not bush_30:
                plant(Entities.Bush)
                bush_30 = True
        elif bush_30:
            harvest()
            bush_30 = False
        return
    if bush_30:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_30 = False
    growing_30 = True


def visit_wet_30():
    global bush_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global growing_30
    if growing_30:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_30:
            want_bush = blocked_30_1
            wish_30 = False
            blocked_30_1 = False
            blocked_30_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_30 = True
            else:
                bush_30 = False
            growing_30 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_30 = False
        growing_30 = True
        return
    if wish_30:
        want_bush = blocked_30_1
        wish_30 = False
        blocked_30_1 = False
        blocked_30_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_30:
                plant(Entities.Bush)
                bush_30 = True
        elif bush_30:
            harvest()
            bush_30 = False
        return
    if bush_30:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_30 = False
    growing_30 = True


def visit_hay_30():
    global bush_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global growing_30
    global wet_due_30
    if growing_30:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_30:
            want_bush = blocked_30_1
            wish_30 = False
            blocked_30_1 = False
            blocked_30_2 = False
            if wet_due_30:
                use_item(Items.Water, 4)
                wet_due_30 = False
            if want_bush:
                plant(Entities.Bush)
                bush_30 = True
            else:
                bush_30 = False
            growing_30 = False
            return
        if wet_due_30:
            use_item(Items.Water, 4)
            wet_due_30 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_30 = False
        growing_30 = True
        return
    if wish_30:
        want_bush = blocked_30_1
        wish_30 = False
        blocked_30_1 = False
        blocked_30_2 = False
        if wet_due_30:
            use_item(Items.Water, 4)
            wet_due_30 = False
        if want_bush:
            if not bush_30:
                plant(Entities.Bush)
                bush_30 = True
        elif bush_30:
            harvest()
            bush_30 = False
        return
    if bush_30:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_30:
        use_item(Items.Water, 4)
        wet_due_30 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_30 = False
    growing_30 = True


def visit_tail_30():
    global bush_30
    global wish_30
    global blocked_30_1
    global blocked_30_2
    global growing_30
    global wet_due_30
    global tail_need
    if growing_30:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_30:
            want_bush = blocked_30_1
            wish_30 = False
            blocked_30_1 = False
            blocked_30_2 = False
            if wet_due_30:
                use_item(Items.Water, 4)
                wet_due_30 = False
            if want_bush:
                plant(Entities.Bush)
                bush_30 = True
            else:
                bush_30 = False
            growing_30 = False
            return False
        if tail_need <= 0:
            growing_30 = False
            bush_30 = False
            return False
        if wet_due_30:
            use_item(Items.Water, 4)
            wet_due_30 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_30 = False
        growing_30 = True
        tail_need -= 409600
        return False
    if wish_30:
        want_bush = blocked_30_1
        wish_30 = False
        blocked_30_1 = False
        blocked_30_2 = False
        if wet_due_30:
            use_item(Items.Water, 4)
            wet_due_30 = False
        if want_bush:
            if not bush_30:
                plant(Entities.Bush)
                bush_30 = True
        elif bush_30:
            harvest()
            bush_30 = False
        return False
    if bush_30:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_30 = False
        return False
    if wet_due_30:
        use_item(Items.Water, 4)
        wet_due_30 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_30 = False
    growing_30 = True
    tail_need -= 409600
    return False


def work_fast_31():
    global not_31_1
    global not_31_2
    global not_31_3
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global soil_31
    global dirty_31
    b2 = blocked_31_2
    b1 = blocked_31_1
    blocked_31_1 = False
    blocked_31_2 = False
    blocked_31_3 = False
    dirty_31 = False
    if not b2:
        if soil_31:
            harvest()
        plant(Entities.Bush)
        not_31_1 = True
        not_31_2 = False
        not_31_3 = True
        return
    if not b1:
        if soil_31:
            till()
            soil_31 = False
        else:
            harvest()
        not_31_1 = False
        not_31_2 = True
        not_31_3 = True
        return
    if soil_31:
        harvest()
    else:
        till()
        soil_31 = True
    plant(Entities.Carrot)
    not_31_1 = True
    not_31_2 = True
    not_31_3 = False


def work_safe_31():
    global not_31_1
    global not_31_2
    global not_31_3
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    global soil_31
    global dirty_31
    b2 = blocked_31_2
    b1 = blocked_31_1
    blocked_31_1 = False
    blocked_31_2 = False
    blocked_31_3 = False
    dirty_31 = False
    if not b2:
        if soil_31:
            harvest()
        plant(Entities.Bush)
        not_31_1 = True
        not_31_2 = False
        not_31_3 = True
        return
    if not b1:
        if soil_31:
            till()
            soil_31 = False
        else:
            harvest()
        not_31_1 = False
        not_31_2 = True
        not_31_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_31:
                harvest()
            else:
                till()
                soil_31 = True
            plant(Entities.Carrot)
            not_31_1 = True
            not_31_2 = True
            not_31_3 = False
            return
    if not_31_2:
        if soil_31:
            harvest()
        plant(Entities.Bush)
        not_31_1 = True
        not_31_2 = False
        not_31_3 = True


def visit_l0_32():
    global bush_32
    global wish_32
    global blocked_32_1
    global blocked_32_2
    global growing_32
    if wish_32:
        want_bush = blocked_32_1
        wish_32 = False
        blocked_32_1 = False
        blocked_32_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_32 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](14):
        harvest()
        plant(Entities.Tree)
    growing_32 = True


def visit_dry_32():
    global bush_32
    global wish_32
    global blocked_32_1
    global blocked_32_2
    global growing_32
    if growing_32:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_32:
            want_bush = blocked_32_1
            wish_32 = False
            blocked_32_1 = False
            blocked_32_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_32 = True
            else:
                bush_32 = False
            growing_32 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_32 = False
        growing_32 = True
        return
    if wish_32:
        want_bush = blocked_32_1
        wish_32 = False
        blocked_32_1 = False
        blocked_32_2 = False
        if want_bush:
            if not bush_32:
                plant(Entities.Bush)
                bush_32 = True
        elif bush_32:
            harvest()
            bush_32 = False
        return
    if bush_32:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_32 = False
    growing_32 = True


def visit_wet_32():
    global bush_32
    global wish_32
    global blocked_32_1
    global blocked_32_2
    global growing_32
    if growing_32:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_32:
            want_bush = blocked_32_1
            wish_32 = False
            blocked_32_1 = False
            blocked_32_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_32 = True
            else:
                bush_32 = False
            growing_32 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_32 = False
        growing_32 = True
        return
    if wish_32:
        want_bush = blocked_32_1
        wish_32 = False
        blocked_32_1 = False
        blocked_32_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_32:
                plant(Entities.Bush)
                bush_32 = True
        elif bush_32:
            harvest()
            bush_32 = False
        return
    if bush_32:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_32 = False
    growing_32 = True


def visit_hay_32():
    global bush_32
    global wish_32
    global blocked_32_1
    global blocked_32_2
    global growing_32
    global wet_due_32
    if growing_32:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_32:
            want_bush = blocked_32_1
            wish_32 = False
            blocked_32_1 = False
            blocked_32_2 = False
            if wet_due_32:
                use_item(Items.Water, 4)
                wet_due_32 = False
            if want_bush:
                plant(Entities.Bush)
                bush_32 = True
            else:
                bush_32 = False
            growing_32 = False
            return
        if wet_due_32:
            use_item(Items.Water, 4)
            wet_due_32 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_32 = False
        growing_32 = True
        return
    if wish_32:
        want_bush = blocked_32_1
        wish_32 = False
        blocked_32_1 = False
        blocked_32_2 = False
        if wet_due_32:
            use_item(Items.Water, 4)
            wet_due_32 = False
        if want_bush:
            if not bush_32:
                plant(Entities.Bush)
                bush_32 = True
        elif bush_32:
            harvest()
            bush_32 = False
        return
    if bush_32:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_32:
        use_item(Items.Water, 4)
        wet_due_32 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_32 = False
    growing_32 = True


def visit_tail_32():
    global bush_32
    global wish_32
    global blocked_32_1
    global blocked_32_2
    global growing_32
    global wet_due_32
    global tail_need
    if growing_32:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_32:
            want_bush = blocked_32_1
            wish_32 = False
            blocked_32_1 = False
            blocked_32_2 = False
            if wet_due_32:
                use_item(Items.Water, 4)
                wet_due_32 = False
            if want_bush:
                plant(Entities.Bush)
                bush_32 = True
            else:
                bush_32 = False
            growing_32 = False
            return False
        if tail_need <= 0:
            growing_32 = False
            bush_32 = False
            return False
        if wet_due_32:
            use_item(Items.Water, 4)
            wet_due_32 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_32 = False
        growing_32 = True
        tail_need -= 409600
        return False
    if wish_32:
        want_bush = blocked_32_1
        wish_32 = False
        blocked_32_1 = False
        blocked_32_2 = False
        if wet_due_32:
            use_item(Items.Water, 4)
            wet_due_32 = False
        if want_bush:
            if not bush_32:
                plant(Entities.Bush)
                bush_32 = True
        elif bush_32:
            harvest()
            bush_32 = False
        return False
    if bush_32:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_32 = False
        return False
    if wet_due_32:
        use_item(Items.Water, 4)
        wet_due_32 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_32 = False
    growing_32 = True
    tail_need -= 409600
    return False


def work_fast_33():
    global not_33_1
    global not_33_2
    global not_33_3
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global soil_33
    global dirty_33
    b2 = blocked_33_2
    b1 = blocked_33_1
    blocked_33_1 = False
    blocked_33_2 = False
    blocked_33_3 = False
    dirty_33 = False
    if not b2:
        if soil_33:
            harvest()
        plant(Entities.Bush)
        not_33_1 = True
        not_33_2 = False
        not_33_3 = True
        return
    if not b1:
        if soil_33:
            till()
            soil_33 = False
        else:
            harvest()
        not_33_1 = False
        not_33_2 = True
        not_33_3 = True
        return
    if soil_33:
        harvest()
    else:
        till()
        soil_33 = True
    plant(Entities.Carrot)
    not_33_1 = True
    not_33_2 = True
    not_33_3 = False


def work_safe_33():
    global not_33_1
    global not_33_2
    global not_33_3
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    global soil_33
    global dirty_33
    b2 = blocked_33_2
    b1 = blocked_33_1
    blocked_33_1 = False
    blocked_33_2 = False
    blocked_33_3 = False
    dirty_33 = False
    if not b2:
        if soil_33:
            harvest()
        plant(Entities.Bush)
        not_33_1 = True
        not_33_2 = False
        not_33_3 = True
        return
    if not b1:
        if soil_33:
            till()
            soil_33 = False
        else:
            harvest()
        not_33_1 = False
        not_33_2 = True
        not_33_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_33:
                harvest()
            else:
                till()
                soil_33 = True
            plant(Entities.Carrot)
            not_33_1 = True
            not_33_2 = True
            not_33_3 = False
            return
    if not_33_2:
        if soil_33:
            harvest()
        plant(Entities.Bush)
        not_33_1 = True
        not_33_2 = False
        not_33_3 = True


def visit_l0_34():
    global bush_34
    global wish_34
    global blocked_34_1
    global blocked_34_2
    global growing_34
    if wish_34:
        want_bush = blocked_34_1
        wish_34 = False
        blocked_34_1 = False
        blocked_34_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_34 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](2):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_34 = True


def visit_dry_34():
    global bush_34
    global wish_34
    global blocked_34_1
    global blocked_34_2
    global growing_34
    if growing_34:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_34:
            want_bush = blocked_34_1
            wish_34 = False
            blocked_34_1 = False
            blocked_34_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_34 = True
            else:
                bush_34 = False
            growing_34 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_34 = False
        growing_34 = True
        return
    if wish_34:
        want_bush = blocked_34_1
        wish_34 = False
        blocked_34_1 = False
        blocked_34_2 = False
        if want_bush:
            if not bush_34:
                plant(Entities.Bush)
                bush_34 = True
        elif bush_34:
            harvest()
            bush_34 = False
        return
    if bush_34:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_34 = False
    growing_34 = True


def visit_wet_34():
    global bush_34
    global wish_34
    global blocked_34_1
    global blocked_34_2
    global growing_34
    if growing_34:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_34:
            want_bush = blocked_34_1
            wish_34 = False
            blocked_34_1 = False
            blocked_34_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_34 = True
            else:
                bush_34 = False
            growing_34 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_34 = False
        growing_34 = True
        return
    if wish_34:
        want_bush = blocked_34_1
        wish_34 = False
        blocked_34_1 = False
        blocked_34_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_34:
                plant(Entities.Bush)
                bush_34 = True
        elif bush_34:
            harvest()
            bush_34 = False
        return
    if bush_34:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_34 = False
    growing_34 = True


def visit_hay_34():
    global bush_34
    global wish_34
    global blocked_34_1
    global blocked_34_2
    global growing_34
    global wet_due_34
    if growing_34:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_34:
            want_bush = blocked_34_1
            wish_34 = False
            blocked_34_1 = False
            blocked_34_2 = False
            if wet_due_34:
                use_item(Items.Water, 4)
                wet_due_34 = False
            if want_bush:
                plant(Entities.Bush)
                bush_34 = True
            else:
                bush_34 = False
            growing_34 = False
            return
        if wet_due_34:
            use_item(Items.Water, 4)
            wet_due_34 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_34 = False
        growing_34 = True
        return
    if wish_34:
        want_bush = blocked_34_1
        wish_34 = False
        blocked_34_1 = False
        blocked_34_2 = False
        if wet_due_34:
            use_item(Items.Water, 4)
            wet_due_34 = False
        if want_bush:
            if not bush_34:
                plant(Entities.Bush)
                bush_34 = True
        elif bush_34:
            harvest()
            bush_34 = False
        return
    if bush_34:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_34:
        use_item(Items.Water, 4)
        wet_due_34 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_34 = False
    growing_34 = True


def visit_tail_34():
    global bush_34
    global wish_34
    global blocked_34_1
    global blocked_34_2
    global growing_34
    global wet_due_34
    global tail_need
    if growing_34:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_34:
            want_bush = blocked_34_1
            wish_34 = False
            blocked_34_1 = False
            blocked_34_2 = False
            if wet_due_34:
                use_item(Items.Water, 4)
                wet_due_34 = False
            if want_bush:
                plant(Entities.Bush)
                bush_34 = True
            else:
                bush_34 = False
            growing_34 = False
            return False
        if tail_need <= 0:
            growing_34 = False
            bush_34 = False
            return False
        if wet_due_34:
            use_item(Items.Water, 4)
            wet_due_34 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_34 = False
        growing_34 = True
        tail_need -= 409600
        return False
    if wish_34:
        want_bush = blocked_34_1
        wish_34 = False
        blocked_34_1 = False
        blocked_34_2 = False
        if wet_due_34:
            use_item(Items.Water, 4)
            wet_due_34 = False
        if want_bush:
            if not bush_34:
                plant(Entities.Bush)
                bush_34 = True
        elif bush_34:
            harvest()
            bush_34 = False
        return False
    if bush_34:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_34 = False
        return False
    if wet_due_34:
        use_item(Items.Water, 4)
        wet_due_34 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_34 = False
    growing_34 = True
    tail_need -= 409600
    return False


def work_fast_35():
    global not_35_1
    global not_35_2
    global not_35_3
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global soil_35
    global dirty_35
    b2 = blocked_35_2
    b1 = blocked_35_1
    blocked_35_1 = False
    blocked_35_2 = False
    blocked_35_3 = False
    dirty_35 = False
    if not b2:
        if soil_35:
            harvest()
        plant(Entities.Bush)
        not_35_1 = True
        not_35_2 = False
        not_35_3 = True
        return
    if not b1:
        if soil_35:
            till()
            soil_35 = False
        else:
            harvest()
        not_35_1 = False
        not_35_2 = True
        not_35_3 = True
        return
    if soil_35:
        harvest()
    else:
        till()
        soil_35 = True
    plant(Entities.Carrot)
    not_35_1 = True
    not_35_2 = True
    not_35_3 = False


def work_safe_35():
    global not_35_1
    global not_35_2
    global not_35_3
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    global soil_35
    global dirty_35
    b2 = blocked_35_2
    b1 = blocked_35_1
    blocked_35_1 = False
    blocked_35_2 = False
    blocked_35_3 = False
    dirty_35 = False
    if not b2:
        if soil_35:
            harvest()
        plant(Entities.Bush)
        not_35_1 = True
        not_35_2 = False
        not_35_3 = True
        return
    if not b1:
        if soil_35:
            till()
            soil_35 = False
        else:
            harvest()
        not_35_1 = False
        not_35_2 = True
        not_35_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_35:
                harvest()
            else:
                till()
                soil_35 = True
            plant(Entities.Carrot)
            not_35_1 = True
            not_35_2 = True
            not_35_3 = False
            return
    if not_35_2:
        if soil_35:
            harvest()
        plant(Entities.Bush)
        not_35_1 = True
        not_35_2 = False
        not_35_3 = True


def visit_l0_36():
    global bush_36
    global wish_36
    global blocked_36_1
    global blocked_36_2
    global growing_36
    if wish_36:
        want_bush = blocked_36_1
        wish_36 = False
        blocked_36_1 = False
        blocked_36_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_36 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](6):
        harvest()
        plant(Entities.Tree)
    growing_36 = True


def visit_dry_36():
    global bush_36
    global wish_36
    global blocked_36_1
    global blocked_36_2
    global growing_36
    if growing_36:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_36:
            want_bush = blocked_36_1
            wish_36 = False
            blocked_36_1 = False
            blocked_36_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_36 = True
            else:
                bush_36 = False
            growing_36 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_36 = False
        growing_36 = True
        return
    if wish_36:
        want_bush = blocked_36_1
        wish_36 = False
        blocked_36_1 = False
        blocked_36_2 = False
        if want_bush:
            if not bush_36:
                plant(Entities.Bush)
                bush_36 = True
        elif bush_36:
            harvest()
            bush_36 = False
        return
    if bush_36:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_36 = False
    growing_36 = True


def visit_wet_36():
    global bush_36
    global wish_36
    global blocked_36_1
    global blocked_36_2
    global growing_36
    if growing_36:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_36:
            want_bush = blocked_36_1
            wish_36 = False
            blocked_36_1 = False
            blocked_36_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_36 = True
            else:
                bush_36 = False
            growing_36 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_36 = False
        growing_36 = True
        return
    if wish_36:
        want_bush = blocked_36_1
        wish_36 = False
        blocked_36_1 = False
        blocked_36_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_36:
                plant(Entities.Bush)
                bush_36 = True
        elif bush_36:
            harvest()
            bush_36 = False
        return
    if bush_36:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_36 = False
    growing_36 = True


def visit_hay_36():
    global bush_36
    global wish_36
    global blocked_36_1
    global blocked_36_2
    global growing_36
    global wet_due_36
    if growing_36:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_36:
            want_bush = blocked_36_1
            wish_36 = False
            blocked_36_1 = False
            blocked_36_2 = False
            if wet_due_36:
                use_item(Items.Water, 4)
                wet_due_36 = False
            if want_bush:
                plant(Entities.Bush)
                bush_36 = True
            else:
                bush_36 = False
            growing_36 = False
            return
        if wet_due_36:
            use_item(Items.Water, 4)
            wet_due_36 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_36 = False
        growing_36 = True
        return
    if wish_36:
        want_bush = blocked_36_1
        wish_36 = False
        blocked_36_1 = False
        blocked_36_2 = False
        if wet_due_36:
            use_item(Items.Water, 4)
            wet_due_36 = False
        if want_bush:
            if not bush_36:
                plant(Entities.Bush)
                bush_36 = True
        elif bush_36:
            harvest()
            bush_36 = False
        return
    if bush_36:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_36:
        use_item(Items.Water, 4)
        wet_due_36 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_36 = False
    growing_36 = True


def visit_tail_36():
    global bush_36
    global wish_36
    global blocked_36_1
    global blocked_36_2
    global growing_36
    global wet_due_36
    global tail_need
    if growing_36:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_36:
            want_bush = blocked_36_1
            wish_36 = False
            blocked_36_1 = False
            blocked_36_2 = False
            if wet_due_36:
                use_item(Items.Water, 4)
                wet_due_36 = False
            if want_bush:
                plant(Entities.Bush)
                bush_36 = True
            else:
                bush_36 = False
            growing_36 = False
            return False
        if tail_need <= 0:
            growing_36 = False
            bush_36 = False
            return False
        if wet_due_36:
            use_item(Items.Water, 4)
            wet_due_36 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_36 = False
        growing_36 = True
        tail_need -= 409600
        return False
    if wish_36:
        want_bush = blocked_36_1
        wish_36 = False
        blocked_36_1 = False
        blocked_36_2 = False
        if wet_due_36:
            use_item(Items.Water, 4)
            wet_due_36 = False
        if want_bush:
            if not bush_36:
                plant(Entities.Bush)
                bush_36 = True
        elif bush_36:
            harvest()
            bush_36 = False
        return False
    if bush_36:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_36 = False
        return False
    if wet_due_36:
        use_item(Items.Water, 4)
        wet_due_36 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_36 = False
    growing_36 = True
    tail_need -= 409600
    return False


def work_fast_37():
    global not_37_1
    global not_37_2
    global not_37_3
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global soil_37
    global dirty_37
    b2 = blocked_37_2
    b1 = blocked_37_1
    blocked_37_1 = False
    blocked_37_2 = False
    blocked_37_3 = False
    dirty_37 = False
    if not b2:
        if soil_37:
            harvest()
        plant(Entities.Bush)
        not_37_1 = True
        not_37_2 = False
        not_37_3 = True
        return
    if not b1:
        if soil_37:
            till()
            soil_37 = False
        else:
            harvest()
        not_37_1 = False
        not_37_2 = True
        not_37_3 = True
        return
    if soil_37:
        harvest()
    else:
        till()
        soil_37 = True
    plant(Entities.Carrot)
    not_37_1 = True
    not_37_2 = True
    not_37_3 = False


def work_safe_37():
    global not_37_1
    global not_37_2
    global not_37_3
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    global soil_37
    global dirty_37
    b2 = blocked_37_2
    b1 = blocked_37_1
    blocked_37_1 = False
    blocked_37_2 = False
    blocked_37_3 = False
    dirty_37 = False
    if not b2:
        if soil_37:
            harvest()
        plant(Entities.Bush)
        not_37_1 = True
        not_37_2 = False
        not_37_3 = True
        return
    if not b1:
        if soil_37:
            till()
            soil_37 = False
        else:
            harvest()
        not_37_1 = False
        not_37_2 = True
        not_37_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_37:
                harvest()
            else:
                till()
                soil_37 = True
            plant(Entities.Carrot)
            not_37_1 = True
            not_37_2 = True
            not_37_3 = False
            return
    if not_37_2:
        if soil_37:
            harvest()
        plant(Entities.Bush)
        not_37_1 = True
        not_37_2 = False
        not_37_3 = True


def visit_l0_38():
    global bush_38
    global wish_38
    global blocked_38_1
    global blocked_38_2
    global growing_38
    if wish_38:
        want_bush = blocked_38_1
        wish_38 = False
        blocked_38_1 = False
        blocked_38_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_38 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](10):
        harvest()
        plant(Entities.Tree)
    growing_38 = True


def visit_dry_38():
    global bush_38
    global wish_38
    global blocked_38_1
    global blocked_38_2
    global growing_38
    if growing_38:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_38:
            want_bush = blocked_38_1
            wish_38 = False
            blocked_38_1 = False
            blocked_38_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_38 = True
            else:
                bush_38 = False
            growing_38 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_38 = False
        growing_38 = True
        return
    if wish_38:
        want_bush = blocked_38_1
        wish_38 = False
        blocked_38_1 = False
        blocked_38_2 = False
        if want_bush:
            if not bush_38:
                plant(Entities.Bush)
                bush_38 = True
        elif bush_38:
            harvest()
            bush_38 = False
        return
    if bush_38:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_38 = False
    growing_38 = True


def visit_wet_38():
    global bush_38
    global wish_38
    global blocked_38_1
    global blocked_38_2
    global growing_38
    if growing_38:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_38:
            want_bush = blocked_38_1
            wish_38 = False
            blocked_38_1 = False
            blocked_38_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_38 = True
            else:
                bush_38 = False
            growing_38 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_38 = False
        growing_38 = True
        return
    if wish_38:
        want_bush = blocked_38_1
        wish_38 = False
        blocked_38_1 = False
        blocked_38_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_38:
                plant(Entities.Bush)
                bush_38 = True
        elif bush_38:
            harvest()
            bush_38 = False
        return
    if bush_38:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_38 = False
    growing_38 = True


def visit_hay_38():
    global bush_38
    global wish_38
    global blocked_38_1
    global blocked_38_2
    global growing_38
    global wet_due_38
    if growing_38:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_38:
            want_bush = blocked_38_1
            wish_38 = False
            blocked_38_1 = False
            blocked_38_2 = False
            if wet_due_38:
                use_item(Items.Water, 4)
                wet_due_38 = False
            if want_bush:
                plant(Entities.Bush)
                bush_38 = True
            else:
                bush_38 = False
            growing_38 = False
            return
        if wet_due_38:
            use_item(Items.Water, 4)
            wet_due_38 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_38 = False
        growing_38 = True
        return
    if wish_38:
        want_bush = blocked_38_1
        wish_38 = False
        blocked_38_1 = False
        blocked_38_2 = False
        if wet_due_38:
            use_item(Items.Water, 4)
            wet_due_38 = False
        if want_bush:
            if not bush_38:
                plant(Entities.Bush)
                bush_38 = True
        elif bush_38:
            harvest()
            bush_38 = False
        return
    if bush_38:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_38:
        use_item(Items.Water, 4)
        wet_due_38 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_38 = False
    growing_38 = True


def visit_tail_38():
    global bush_38
    global wish_38
    global blocked_38_1
    global blocked_38_2
    global growing_38
    global wet_due_38
    global tail_need
    if growing_38:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_38:
            want_bush = blocked_38_1
            wish_38 = False
            blocked_38_1 = False
            blocked_38_2 = False
            if wet_due_38:
                use_item(Items.Water, 4)
                wet_due_38 = False
            if want_bush:
                plant(Entities.Bush)
                bush_38 = True
            else:
                bush_38 = False
            growing_38 = False
            return False
        if tail_need <= 0:
            growing_38 = False
            bush_38 = False
            return False
        if wet_due_38:
            use_item(Items.Water, 4)
            wet_due_38 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_38 = False
        growing_38 = True
        tail_need -= 409600
        return False
    if wish_38:
        want_bush = blocked_38_1
        wish_38 = False
        blocked_38_1 = False
        blocked_38_2 = False
        if wet_due_38:
            use_item(Items.Water, 4)
            wet_due_38 = False
        if want_bush:
            if not bush_38:
                plant(Entities.Bush)
                bush_38 = True
        elif bush_38:
            harvest()
            bush_38 = False
        return False
    if bush_38:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_38 = False
        return False
    if wet_due_38:
        use_item(Items.Water, 4)
        wet_due_38 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_38 = False
    growing_38 = True
    tail_need -= 409600
    return False


def work_fast_39():
    global not_39_1
    global not_39_2
    global not_39_3
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global soil_39
    global dirty_39
    b2 = blocked_39_2
    b1 = blocked_39_1
    blocked_39_1 = False
    blocked_39_2 = False
    blocked_39_3 = False
    dirty_39 = False
    if not b2:
        if soil_39:
            harvest()
        plant(Entities.Bush)
        not_39_1 = True
        not_39_2 = False
        not_39_3 = True
        return
    if not b1:
        if soil_39:
            till()
            soil_39 = False
        else:
            harvest()
        not_39_1 = False
        not_39_2 = True
        not_39_3 = True
        return
    if soil_39:
        harvest()
    else:
        till()
        soil_39 = True
    plant(Entities.Carrot)
    not_39_1 = True
    not_39_2 = True
    not_39_3 = False


def work_safe_39():
    global not_39_1
    global not_39_2
    global not_39_3
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    global soil_39
    global dirty_39
    b2 = blocked_39_2
    b1 = blocked_39_1
    blocked_39_1 = False
    blocked_39_2 = False
    blocked_39_3 = False
    dirty_39 = False
    if not b2:
        if soil_39:
            harvest()
        plant(Entities.Bush)
        not_39_1 = True
        not_39_2 = False
        not_39_3 = True
        return
    if not b1:
        if soil_39:
            till()
            soil_39 = False
        else:
            harvest()
        not_39_1 = False
        not_39_2 = True
        not_39_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_39:
                harvest()
            else:
                till()
                soil_39 = True
            plant(Entities.Carrot)
            not_39_1 = True
            not_39_2 = True
            not_39_3 = False
            return
    if not_39_2:
        if soil_39:
            harvest()
        plant(Entities.Bush)
        not_39_1 = True
        not_39_2 = False
        not_39_3 = True


def work_fast_40():
    global not_40_1
    global not_40_2
    global not_40_3
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global soil_40
    global dirty_40
    b2 = blocked_40_2
    b1 = blocked_40_1
    blocked_40_1 = False
    blocked_40_2 = False
    blocked_40_3 = False
    dirty_40 = False
    if not b2:
        if soil_40:
            harvest()
        plant(Entities.Bush)
        not_40_1 = True
        not_40_2 = False
        not_40_3 = True
        return
    if not b1:
        if soil_40:
            till()
            soil_40 = False
        else:
            harvest()
        not_40_1 = False
        not_40_2 = True
        not_40_3 = True
        return
    if soil_40:
        harvest()
    else:
        till()
        soil_40 = True
    plant(Entities.Carrot)
    not_40_1 = True
    not_40_2 = True
    not_40_3 = False


def work_safe_40():
    global not_40_1
    global not_40_2
    global not_40_3
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    global soil_40
    global dirty_40
    b2 = blocked_40_2
    b1 = blocked_40_1
    blocked_40_1 = False
    blocked_40_2 = False
    blocked_40_3 = False
    dirty_40 = False
    if not b2:
        if soil_40:
            harvest()
        plant(Entities.Bush)
        not_40_1 = True
        not_40_2 = False
        not_40_3 = True
        return
    if not b1:
        if soil_40:
            till()
            soil_40 = False
        else:
            harvest()
        not_40_1 = False
        not_40_2 = True
        not_40_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_40:
                harvest()
            else:
                till()
                soil_40 = True
            plant(Entities.Carrot)
            not_40_1 = True
            not_40_2 = True
            not_40_3 = False
            return
    if not_40_2:
        if soil_40:
            harvest()
        plant(Entities.Bush)
        not_40_1 = True
        not_40_2 = False
        not_40_3 = True


def visit_l0_41():
    global bush_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global growing_41
    if wish_41:
        want_bush = blocked_41_1
        wish_41 = False
        blocked_41_1 = False
        blocked_41_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_41 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](1):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_41 = True


def visit_dry_41():
    global bush_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global growing_41
    if growing_41:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_41:
            want_bush = blocked_41_1
            wish_41 = False
            blocked_41_1 = False
            blocked_41_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_41 = True
            else:
                bush_41 = False
            growing_41 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_41 = False
        growing_41 = True
        return
    if wish_41:
        want_bush = blocked_41_1
        wish_41 = False
        blocked_41_1 = False
        blocked_41_2 = False
        if want_bush:
            if not bush_41:
                plant(Entities.Bush)
                bush_41 = True
        elif bush_41:
            harvest()
            bush_41 = False
        return
    if bush_41:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_41 = False
    growing_41 = True


def visit_wet_41():
    global bush_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global growing_41
    if growing_41:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_41:
            want_bush = blocked_41_1
            wish_41 = False
            blocked_41_1 = False
            blocked_41_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_41 = True
            else:
                bush_41 = False
            growing_41 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_41 = False
        growing_41 = True
        return
    if wish_41:
        want_bush = blocked_41_1
        wish_41 = False
        blocked_41_1 = False
        blocked_41_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_41:
                plant(Entities.Bush)
                bush_41 = True
        elif bush_41:
            harvest()
            bush_41 = False
        return
    if bush_41:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_41 = False
    growing_41 = True


def visit_hay_41():
    global bush_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global growing_41
    global wet_due_41
    if growing_41:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_41:
            want_bush = blocked_41_1
            wish_41 = False
            blocked_41_1 = False
            blocked_41_2 = False
            if wet_due_41:
                use_item(Items.Water, 4)
                wet_due_41 = False
            if want_bush:
                plant(Entities.Bush)
                bush_41 = True
            else:
                bush_41 = False
            growing_41 = False
            return
        if wet_due_41:
            use_item(Items.Water, 4)
            wet_due_41 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_41 = False
        growing_41 = True
        return
    if wish_41:
        want_bush = blocked_41_1
        wish_41 = False
        blocked_41_1 = False
        blocked_41_2 = False
        if wet_due_41:
            use_item(Items.Water, 4)
            wet_due_41 = False
        if want_bush:
            if not bush_41:
                plant(Entities.Bush)
                bush_41 = True
        elif bush_41:
            harvest()
            bush_41 = False
        return
    if bush_41:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_41:
        use_item(Items.Water, 4)
        wet_due_41 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_41 = False
    growing_41 = True


def visit_tail_41():
    global bush_41
    global wish_41
    global blocked_41_1
    global blocked_41_2
    global growing_41
    global wet_due_41
    global tail_need
    if growing_41:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_41:
            want_bush = blocked_41_1
            wish_41 = False
            blocked_41_1 = False
            blocked_41_2 = False
            if wet_due_41:
                use_item(Items.Water, 4)
                wet_due_41 = False
            if want_bush:
                plant(Entities.Bush)
                bush_41 = True
            else:
                bush_41 = False
            growing_41 = False
            return False
        if tail_need <= 0:
            growing_41 = False
            bush_41 = False
            return False
        if wet_due_41:
            use_item(Items.Water, 4)
            wet_due_41 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_41 = False
        growing_41 = True
        tail_need -= 409600
        return False
    if wish_41:
        want_bush = blocked_41_1
        wish_41 = False
        blocked_41_1 = False
        blocked_41_2 = False
        if wet_due_41:
            use_item(Items.Water, 4)
            wet_due_41 = False
        if want_bush:
            if not bush_41:
                plant(Entities.Bush)
                bush_41 = True
        elif bush_41:
            harvest()
            bush_41 = False
        return False
    if bush_41:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_41 = False
        return False
    if wet_due_41:
        use_item(Items.Water, 4)
        wet_due_41 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_41 = False
    growing_41 = True
    tail_need -= 409600
    return False


def work_fast_42():
    global not_42_1
    global not_42_2
    global not_42_3
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global soil_42
    global dirty_42
    b2 = blocked_42_2
    b1 = blocked_42_1
    blocked_42_1 = False
    blocked_42_2 = False
    blocked_42_3 = False
    dirty_42 = False
    if not b2:
        if soil_42:
            harvest()
        plant(Entities.Bush)
        not_42_1 = True
        not_42_2 = False
        not_42_3 = True
        return
    if not b1:
        if soil_42:
            till()
            soil_42 = False
        else:
            harvest()
        not_42_1 = False
        not_42_2 = True
        not_42_3 = True
        return
    if soil_42:
        harvest()
    else:
        till()
        soil_42 = True
    plant(Entities.Carrot)
    not_42_1 = True
    not_42_2 = True
    not_42_3 = False


def work_safe_42():
    global not_42_1
    global not_42_2
    global not_42_3
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    global soil_42
    global dirty_42
    b2 = blocked_42_2
    b1 = blocked_42_1
    blocked_42_1 = False
    blocked_42_2 = False
    blocked_42_3 = False
    dirty_42 = False
    if not b2:
        if soil_42:
            harvest()
        plant(Entities.Bush)
        not_42_1 = True
        not_42_2 = False
        not_42_3 = True
        return
    if not b1:
        if soil_42:
            till()
            soil_42 = False
        else:
            harvest()
        not_42_1 = False
        not_42_2 = True
        not_42_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_42:
                harvest()
            else:
                till()
                soil_42 = True
            plant(Entities.Carrot)
            not_42_1 = True
            not_42_2 = True
            not_42_3 = False
            return
    if not_42_2:
        if soil_42:
            harvest()
        plant(Entities.Bush)
        not_42_1 = True
        not_42_2 = False
        not_42_3 = True


def visit_l0_43():
    global bush_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global growing_43
    if wish_43:
        want_bush = blocked_43_1
        wish_43 = False
        blocked_43_1 = False
        blocked_43_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_43 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](5):
        harvest()
        plant(Entities.Tree)
    growing_43 = True


def visit_dry_43():
    global bush_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global growing_43
    if growing_43:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_43:
            want_bush = blocked_43_1
            wish_43 = False
            blocked_43_1 = False
            blocked_43_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_43 = True
            else:
                bush_43 = False
            growing_43 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_43 = False
        growing_43 = True
        return
    if wish_43:
        want_bush = blocked_43_1
        wish_43 = False
        blocked_43_1 = False
        blocked_43_2 = False
        if want_bush:
            if not bush_43:
                plant(Entities.Bush)
                bush_43 = True
        elif bush_43:
            harvest()
            bush_43 = False
        return
    if bush_43:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_43 = False
    growing_43 = True


def visit_wet_43():
    global bush_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global growing_43
    if growing_43:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_43:
            want_bush = blocked_43_1
            wish_43 = False
            blocked_43_1 = False
            blocked_43_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_43 = True
            else:
                bush_43 = False
            growing_43 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_43 = False
        growing_43 = True
        return
    if wish_43:
        want_bush = blocked_43_1
        wish_43 = False
        blocked_43_1 = False
        blocked_43_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_43:
                plant(Entities.Bush)
                bush_43 = True
        elif bush_43:
            harvest()
            bush_43 = False
        return
    if bush_43:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_43 = False
    growing_43 = True


def visit_hay_43():
    global bush_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global growing_43
    global wet_due_43
    if growing_43:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_43:
            want_bush = blocked_43_1
            wish_43 = False
            blocked_43_1 = False
            blocked_43_2 = False
            if wet_due_43:
                use_item(Items.Water, 4)
                wet_due_43 = False
            if want_bush:
                plant(Entities.Bush)
                bush_43 = True
            else:
                bush_43 = False
            growing_43 = False
            return
        if wet_due_43:
            use_item(Items.Water, 4)
            wet_due_43 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_43 = False
        growing_43 = True
        return
    if wish_43:
        want_bush = blocked_43_1
        wish_43 = False
        blocked_43_1 = False
        blocked_43_2 = False
        if wet_due_43:
            use_item(Items.Water, 4)
            wet_due_43 = False
        if want_bush:
            if not bush_43:
                plant(Entities.Bush)
                bush_43 = True
        elif bush_43:
            harvest()
            bush_43 = False
        return
    if bush_43:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_43:
        use_item(Items.Water, 4)
        wet_due_43 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_43 = False
    growing_43 = True


def visit_tail_43():
    global bush_43
    global wish_43
    global blocked_43_1
    global blocked_43_2
    global growing_43
    global wet_due_43
    global tail_need
    if growing_43:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_43:
            want_bush = blocked_43_1
            wish_43 = False
            blocked_43_1 = False
            blocked_43_2 = False
            if wet_due_43:
                use_item(Items.Water, 4)
                wet_due_43 = False
            if want_bush:
                plant(Entities.Bush)
                bush_43 = True
            else:
                bush_43 = False
            growing_43 = False
            return False
        if tail_need <= 0:
            growing_43 = False
            bush_43 = False
            return False
        if wet_due_43:
            use_item(Items.Water, 4)
            wet_due_43 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_43 = False
        growing_43 = True
        tail_need -= 409600
        return False
    if wish_43:
        want_bush = blocked_43_1
        wish_43 = False
        blocked_43_1 = False
        blocked_43_2 = False
        if wet_due_43:
            use_item(Items.Water, 4)
            wet_due_43 = False
        if want_bush:
            if not bush_43:
                plant(Entities.Bush)
                bush_43 = True
        elif bush_43:
            harvest()
            bush_43 = False
        return False
    if bush_43:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_43 = False
        return False
    if wet_due_43:
        use_item(Items.Water, 4)
        wet_due_43 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_43 = False
    growing_43 = True
    tail_need -= 409600
    return False


def work_fast_44():
    global not_44_1
    global not_44_2
    global not_44_3
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global soil_44
    global dirty_44
    b2 = blocked_44_2
    b1 = blocked_44_1
    blocked_44_1 = False
    blocked_44_2 = False
    blocked_44_3 = False
    dirty_44 = False
    if not b2:
        if soil_44:
            harvest()
        plant(Entities.Bush)
        not_44_1 = True
        not_44_2 = False
        not_44_3 = True
        return
    if not b1:
        if soil_44:
            till()
            soil_44 = False
        else:
            harvest()
        not_44_1 = False
        not_44_2 = True
        not_44_3 = True
        return
    if soil_44:
        harvest()
    else:
        till()
        soil_44 = True
    plant(Entities.Carrot)
    not_44_1 = True
    not_44_2 = True
    not_44_3 = False


def work_safe_44():
    global not_44_1
    global not_44_2
    global not_44_3
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    global soil_44
    global dirty_44
    b2 = blocked_44_2
    b1 = blocked_44_1
    blocked_44_1 = False
    blocked_44_2 = False
    blocked_44_3 = False
    dirty_44 = False
    if not b2:
        if soil_44:
            harvest()
        plant(Entities.Bush)
        not_44_1 = True
        not_44_2 = False
        not_44_3 = True
        return
    if not b1:
        if soil_44:
            till()
            soil_44 = False
        else:
            harvest()
        not_44_1 = False
        not_44_2 = True
        not_44_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_44:
                harvest()
            else:
                till()
                soil_44 = True
            plant(Entities.Carrot)
            not_44_1 = True
            not_44_2 = True
            not_44_3 = False
            return
    if not_44_2:
        if soil_44:
            harvest()
        plant(Entities.Bush)
        not_44_1 = True
        not_44_2 = False
        not_44_3 = True


def visit_l0_45():
    global bush_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global growing_45
    if wish_45:
        want_bush = blocked_45_1
        wish_45 = False
        blocked_45_1 = False
        blocked_45_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_45 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](9):
        harvest()
        plant(Entities.Tree)
    growing_45 = True


def visit_dry_45():
    global bush_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global growing_45
    if growing_45:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_45:
            want_bush = blocked_45_1
            wish_45 = False
            blocked_45_1 = False
            blocked_45_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_45 = True
            else:
                bush_45 = False
            growing_45 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_45 = False
        growing_45 = True
        return
    if wish_45:
        want_bush = blocked_45_1
        wish_45 = False
        blocked_45_1 = False
        blocked_45_2 = False
        if want_bush:
            if not bush_45:
                plant(Entities.Bush)
                bush_45 = True
        elif bush_45:
            harvest()
            bush_45 = False
        return
    if bush_45:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_45 = False
    growing_45 = True


def visit_wet_45():
    global bush_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global growing_45
    if growing_45:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_45:
            want_bush = blocked_45_1
            wish_45 = False
            blocked_45_1 = False
            blocked_45_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_45 = True
            else:
                bush_45 = False
            growing_45 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_45 = False
        growing_45 = True
        return
    if wish_45:
        want_bush = blocked_45_1
        wish_45 = False
        blocked_45_1 = False
        blocked_45_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_45:
                plant(Entities.Bush)
                bush_45 = True
        elif bush_45:
            harvest()
            bush_45 = False
        return
    if bush_45:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_45 = False
    growing_45 = True


def visit_hay_45():
    global bush_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global growing_45
    global wet_due_45
    if growing_45:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_45:
            want_bush = blocked_45_1
            wish_45 = False
            blocked_45_1 = False
            blocked_45_2 = False
            if wet_due_45:
                use_item(Items.Water, 4)
                wet_due_45 = False
            if want_bush:
                plant(Entities.Bush)
                bush_45 = True
            else:
                bush_45 = False
            growing_45 = False
            return
        if wet_due_45:
            use_item(Items.Water, 4)
            wet_due_45 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_45 = False
        growing_45 = True
        return
    if wish_45:
        want_bush = blocked_45_1
        wish_45 = False
        blocked_45_1 = False
        blocked_45_2 = False
        if wet_due_45:
            use_item(Items.Water, 4)
            wet_due_45 = False
        if want_bush:
            if not bush_45:
                plant(Entities.Bush)
                bush_45 = True
        elif bush_45:
            harvest()
            bush_45 = False
        return
    if bush_45:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_45:
        use_item(Items.Water, 4)
        wet_due_45 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_45 = False
    growing_45 = True


def visit_tail_45():
    global bush_45
    global wish_45
    global blocked_45_1
    global blocked_45_2
    global growing_45
    global wet_due_45
    global tail_need
    if growing_45:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_45:
            want_bush = blocked_45_1
            wish_45 = False
            blocked_45_1 = False
            blocked_45_2 = False
            if wet_due_45:
                use_item(Items.Water, 4)
                wet_due_45 = False
            if want_bush:
                plant(Entities.Bush)
                bush_45 = True
            else:
                bush_45 = False
            growing_45 = False
            return False
        if tail_need <= 0:
            growing_45 = False
            bush_45 = False
            return False
        if wet_due_45:
            use_item(Items.Water, 4)
            wet_due_45 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_45 = False
        growing_45 = True
        tail_need -= 409600
        return False
    if wish_45:
        want_bush = blocked_45_1
        wish_45 = False
        blocked_45_1 = False
        blocked_45_2 = False
        if wet_due_45:
            use_item(Items.Water, 4)
            wet_due_45 = False
        if want_bush:
            if not bush_45:
                plant(Entities.Bush)
                bush_45 = True
        elif bush_45:
            harvest()
            bush_45 = False
        return False
    if bush_45:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_45 = False
        return False
    if wet_due_45:
        use_item(Items.Water, 4)
        wet_due_45 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_45 = False
    growing_45 = True
    tail_need -= 409600
    return False


def work_fast_46():
    global not_46_1
    global not_46_2
    global not_46_3
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global soil_46
    global dirty_46
    b2 = blocked_46_2
    b1 = blocked_46_1
    blocked_46_1 = False
    blocked_46_2 = False
    blocked_46_3 = False
    dirty_46 = False
    if not b2:
        if soil_46:
            harvest()
        plant(Entities.Bush)
        not_46_1 = True
        not_46_2 = False
        not_46_3 = True
        return
    if not b1:
        if soil_46:
            till()
            soil_46 = False
        else:
            harvest()
        not_46_1 = False
        not_46_2 = True
        not_46_3 = True
        return
    if soil_46:
        harvest()
    else:
        till()
        soil_46 = True
    plant(Entities.Carrot)
    not_46_1 = True
    not_46_2 = True
    not_46_3 = False


def work_safe_46():
    global not_46_1
    global not_46_2
    global not_46_3
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    global soil_46
    global dirty_46
    b2 = blocked_46_2
    b1 = blocked_46_1
    blocked_46_1 = False
    blocked_46_2 = False
    blocked_46_3 = False
    dirty_46 = False
    if not b2:
        if soil_46:
            harvest()
        plant(Entities.Bush)
        not_46_1 = True
        not_46_2 = False
        not_46_3 = True
        return
    if not b1:
        if soil_46:
            till()
            soil_46 = False
        else:
            harvest()
        not_46_1 = False
        not_46_2 = True
        not_46_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_46:
                harvest()
            else:
                till()
                soil_46 = True
            plant(Entities.Carrot)
            not_46_1 = True
            not_46_2 = True
            not_46_3 = False
            return
    if not_46_2:
        if soil_46:
            harvest()
        plant(Entities.Bush)
        not_46_1 = True
        not_46_2 = False
        not_46_3 = True


def visit_l0_47():
    global bush_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global growing_47
    if wish_47:
        want_bush = blocked_47_1
        wish_47 = False
        blocked_47_1 = False
        blocked_47_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_47 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](13):
        harvest()
        plant(Entities.Tree)
    growing_47 = True


def visit_dry_47():
    global bush_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global growing_47
    if growing_47:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_47:
            want_bush = blocked_47_1
            wish_47 = False
            blocked_47_1 = False
            blocked_47_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_47 = True
            else:
                bush_47 = False
            growing_47 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_47 = False
        growing_47 = True
        return
    if wish_47:
        want_bush = blocked_47_1
        wish_47 = False
        blocked_47_1 = False
        blocked_47_2 = False
        if want_bush:
            if not bush_47:
                plant(Entities.Bush)
                bush_47 = True
        elif bush_47:
            harvest()
            bush_47 = False
        return
    if bush_47:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_47 = False
    growing_47 = True


def visit_wet_47():
    global bush_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global growing_47
    if growing_47:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_47:
            want_bush = blocked_47_1
            wish_47 = False
            blocked_47_1 = False
            blocked_47_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_47 = True
            else:
                bush_47 = False
            growing_47 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_47 = False
        growing_47 = True
        return
    if wish_47:
        want_bush = blocked_47_1
        wish_47 = False
        blocked_47_1 = False
        blocked_47_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_47:
                plant(Entities.Bush)
                bush_47 = True
        elif bush_47:
            harvest()
            bush_47 = False
        return
    if bush_47:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_47 = False
    growing_47 = True


def visit_hay_47():
    global bush_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global growing_47
    global wet_due_47
    if growing_47:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_47:
            want_bush = blocked_47_1
            wish_47 = False
            blocked_47_1 = False
            blocked_47_2 = False
            if wet_due_47:
                use_item(Items.Water, 4)
                wet_due_47 = False
            if want_bush:
                plant(Entities.Bush)
                bush_47 = True
            else:
                bush_47 = False
            growing_47 = False
            return
        if wet_due_47:
            use_item(Items.Water, 4)
            wet_due_47 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_47 = False
        growing_47 = True
        return
    if wish_47:
        want_bush = blocked_47_1
        wish_47 = False
        blocked_47_1 = False
        blocked_47_2 = False
        if wet_due_47:
            use_item(Items.Water, 4)
            wet_due_47 = False
        if want_bush:
            if not bush_47:
                plant(Entities.Bush)
                bush_47 = True
        elif bush_47:
            harvest()
            bush_47 = False
        return
    if bush_47:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_47:
        use_item(Items.Water, 4)
        wet_due_47 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_47 = False
    growing_47 = True


def visit_tail_47():
    global bush_47
    global wish_47
    global blocked_47_1
    global blocked_47_2
    global growing_47
    global wet_due_47
    global tail_need
    if growing_47:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_47:
            want_bush = blocked_47_1
            wish_47 = False
            blocked_47_1 = False
            blocked_47_2 = False
            if wet_due_47:
                use_item(Items.Water, 4)
                wet_due_47 = False
            if want_bush:
                plant(Entities.Bush)
                bush_47 = True
            else:
                bush_47 = False
            growing_47 = False
            return False
        if tail_need <= 0:
            growing_47 = False
            bush_47 = False
            return False
        if wet_due_47:
            use_item(Items.Water, 4)
            wet_due_47 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_47 = False
        growing_47 = True
        tail_need -= 409600
        return False
    if wish_47:
        want_bush = blocked_47_1
        wish_47 = False
        blocked_47_1 = False
        blocked_47_2 = False
        if wet_due_47:
            use_item(Items.Water, 4)
            wet_due_47 = False
        if want_bush:
            if not bush_47:
                plant(Entities.Bush)
                bush_47 = True
        elif bush_47:
            harvest()
            bush_47 = False
        return False
    if bush_47:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_47 = False
        return False
    if wet_due_47:
        use_item(Items.Water, 4)
        wet_due_47 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_47 = False
    growing_47 = True
    tail_need -= 409600
    return False


def work_fast_48():
    global not_48_1
    global not_48_2
    global not_48_3
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global soil_48
    global dirty_48
    b2 = blocked_48_2
    b1 = blocked_48_1
    blocked_48_1 = False
    blocked_48_2 = False
    blocked_48_3 = False
    dirty_48 = False
    if not b2:
        if soil_48:
            harvest()
        plant(Entities.Bush)
        not_48_1 = True
        not_48_2 = False
        not_48_3 = True
        return
    if not b1:
        if soil_48:
            till()
            soil_48 = False
        else:
            harvest()
        not_48_1 = False
        not_48_2 = True
        not_48_3 = True
        return
    if soil_48:
        harvest()
    else:
        till()
        soil_48 = True
    plant(Entities.Carrot)
    not_48_1 = True
    not_48_2 = True
    not_48_3 = False


def work_safe_48():
    global not_48_1
    global not_48_2
    global not_48_3
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    global soil_48
    global dirty_48
    b2 = blocked_48_2
    b1 = blocked_48_1
    blocked_48_1 = False
    blocked_48_2 = False
    blocked_48_3 = False
    dirty_48 = False
    if not b2:
        if soil_48:
            harvest()
        plant(Entities.Bush)
        not_48_1 = True
        not_48_2 = False
        not_48_3 = True
        return
    if not b1:
        if soil_48:
            till()
            soil_48 = False
        else:
            harvest()
        not_48_1 = False
        not_48_2 = True
        not_48_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_48:
                harvest()
            else:
                till()
                soil_48 = True
            plant(Entities.Carrot)
            not_48_1 = True
            not_48_2 = True
            not_48_3 = False
            return
    if not_48_2:
        if soil_48:
            harvest()
        plant(Entities.Bush)
        not_48_1 = True
        not_48_2 = False
        not_48_3 = True


def visit_l0_49():
    global bush_49
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global growing_49
    if wish_49:
        want_bush = blocked_49_1
        wish_49 = False
        blocked_49_1 = False
        blocked_49_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_49 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](1):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_49 = True


def visit_dry_49():
    global bush_49
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global growing_49
    if growing_49:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_49:
            want_bush = blocked_49_1
            wish_49 = False
            blocked_49_1 = False
            blocked_49_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_49 = True
            else:
                bush_49 = False
            growing_49 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_49 = False
        growing_49 = True
        return
    if wish_49:
        want_bush = blocked_49_1
        wish_49 = False
        blocked_49_1 = False
        blocked_49_2 = False
        if want_bush:
            if not bush_49:
                plant(Entities.Bush)
                bush_49 = True
        elif bush_49:
            harvest()
            bush_49 = False
        return
    if bush_49:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_49 = False
    growing_49 = True


def visit_wet_49():
    global bush_49
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global growing_49
    if growing_49:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_49:
            want_bush = blocked_49_1
            wish_49 = False
            blocked_49_1 = False
            blocked_49_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_49 = True
            else:
                bush_49 = False
            growing_49 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_49 = False
        growing_49 = True
        return
    if wish_49:
        want_bush = blocked_49_1
        wish_49 = False
        blocked_49_1 = False
        blocked_49_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_49:
                plant(Entities.Bush)
                bush_49 = True
        elif bush_49:
            harvest()
            bush_49 = False
        return
    if bush_49:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_49 = False
    growing_49 = True


def visit_hay_49():
    global bush_49
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global growing_49
    global wet_due_49
    if growing_49:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_49:
            want_bush = blocked_49_1
            wish_49 = False
            blocked_49_1 = False
            blocked_49_2 = False
            if wet_due_49:
                use_item(Items.Water, 4)
                wet_due_49 = False
            if want_bush:
                plant(Entities.Bush)
                bush_49 = True
            else:
                bush_49 = False
            growing_49 = False
            return
        if wet_due_49:
            use_item(Items.Water, 4)
            wet_due_49 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_49 = False
        growing_49 = True
        return
    if wish_49:
        want_bush = blocked_49_1
        wish_49 = False
        blocked_49_1 = False
        blocked_49_2 = False
        if wet_due_49:
            use_item(Items.Water, 4)
            wet_due_49 = False
        if want_bush:
            if not bush_49:
                plant(Entities.Bush)
                bush_49 = True
        elif bush_49:
            harvest()
            bush_49 = False
        return
    if bush_49:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_49:
        use_item(Items.Water, 4)
        wet_due_49 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_49 = False
    growing_49 = True


def visit_tail_49():
    global bush_49
    global wish_49
    global blocked_49_1
    global blocked_49_2
    global growing_49
    global wet_due_49
    global tail_need
    if growing_49:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_49:
            want_bush = blocked_49_1
            wish_49 = False
            blocked_49_1 = False
            blocked_49_2 = False
            if wet_due_49:
                use_item(Items.Water, 4)
                wet_due_49 = False
            if want_bush:
                plant(Entities.Bush)
                bush_49 = True
            else:
                bush_49 = False
            growing_49 = False
            return False
        if tail_need <= 0:
            growing_49 = False
            bush_49 = False
            return False
        if wet_due_49:
            use_item(Items.Water, 4)
            wet_due_49 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_49 = False
        growing_49 = True
        tail_need -= 409600
        return False
    if wish_49:
        want_bush = blocked_49_1
        wish_49 = False
        blocked_49_1 = False
        blocked_49_2 = False
        if wet_due_49:
            use_item(Items.Water, 4)
            wet_due_49 = False
        if want_bush:
            if not bush_49:
                plant(Entities.Bush)
                bush_49 = True
        elif bush_49:
            harvest()
            bush_49 = False
        return False
    if bush_49:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_49 = False
        return False
    if wet_due_49:
        use_item(Items.Water, 4)
        wet_due_49 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_49 = False
    growing_49 = True
    tail_need -= 409600
    return False


def work_fast_50():
    global not_50_1
    global not_50_2
    global not_50_3
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global soil_50
    global dirty_50
    b2 = blocked_50_2
    b1 = blocked_50_1
    blocked_50_1 = False
    blocked_50_2 = False
    blocked_50_3 = False
    dirty_50 = False
    if not b2:
        if soil_50:
            harvest()
        plant(Entities.Bush)
        not_50_1 = True
        not_50_2 = False
        not_50_3 = True
        return
    if not b1:
        if soil_50:
            till()
            soil_50 = False
        else:
            harvest()
        not_50_1 = False
        not_50_2 = True
        not_50_3 = True
        return
    if soil_50:
        harvest()
    else:
        till()
        soil_50 = True
    plant(Entities.Carrot)
    not_50_1 = True
    not_50_2 = True
    not_50_3 = False


def work_safe_50():
    global not_50_1
    global not_50_2
    global not_50_3
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    global soil_50
    global dirty_50
    b2 = blocked_50_2
    b1 = blocked_50_1
    blocked_50_1 = False
    blocked_50_2 = False
    blocked_50_3 = False
    dirty_50 = False
    if not b2:
        if soil_50:
            harvest()
        plant(Entities.Bush)
        not_50_1 = True
        not_50_2 = False
        not_50_3 = True
        return
    if not b1:
        if soil_50:
            till()
            soil_50 = False
        else:
            harvest()
        not_50_1 = False
        not_50_2 = True
        not_50_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_50:
                harvest()
            else:
                till()
                soil_50 = True
            plant(Entities.Carrot)
            not_50_1 = True
            not_50_2 = True
            not_50_3 = False
            return
    if not_50_2:
        if soil_50:
            harvest()
        plant(Entities.Bush)
        not_50_1 = True
        not_50_2 = False
        not_50_3 = True


def visit_l0_51():
    global bush_51
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global growing_51
    if wish_51:
        want_bush = blocked_51_1
        wish_51 = False
        blocked_51_1 = False
        blocked_51_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_51 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](5):
        harvest()
        plant(Entities.Tree)
    growing_51 = True


def visit_dry_51():
    global bush_51
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global growing_51
    if growing_51:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_51:
            want_bush = blocked_51_1
            wish_51 = False
            blocked_51_1 = False
            blocked_51_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_51 = True
            else:
                bush_51 = False
            growing_51 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_51 = False
        growing_51 = True
        return
    if wish_51:
        want_bush = blocked_51_1
        wish_51 = False
        blocked_51_1 = False
        blocked_51_2 = False
        if want_bush:
            if not bush_51:
                plant(Entities.Bush)
                bush_51 = True
        elif bush_51:
            harvest()
            bush_51 = False
        return
    if bush_51:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_51 = False
    growing_51 = True


def visit_wet_51():
    global bush_51
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global growing_51
    if growing_51:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_51:
            want_bush = blocked_51_1
            wish_51 = False
            blocked_51_1 = False
            blocked_51_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_51 = True
            else:
                bush_51 = False
            growing_51 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_51 = False
        growing_51 = True
        return
    if wish_51:
        want_bush = blocked_51_1
        wish_51 = False
        blocked_51_1 = False
        blocked_51_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_51:
                plant(Entities.Bush)
                bush_51 = True
        elif bush_51:
            harvest()
            bush_51 = False
        return
    if bush_51:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_51 = False
    growing_51 = True


def visit_hay_51():
    global bush_51
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global growing_51
    global wet_due_51
    if growing_51:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_51:
            want_bush = blocked_51_1
            wish_51 = False
            blocked_51_1 = False
            blocked_51_2 = False
            if wet_due_51:
                use_item(Items.Water, 4)
                wet_due_51 = False
            if want_bush:
                plant(Entities.Bush)
                bush_51 = True
            else:
                bush_51 = False
            growing_51 = False
            return
        if wet_due_51:
            use_item(Items.Water, 4)
            wet_due_51 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_51 = False
        growing_51 = True
        return
    if wish_51:
        want_bush = blocked_51_1
        wish_51 = False
        blocked_51_1 = False
        blocked_51_2 = False
        if wet_due_51:
            use_item(Items.Water, 4)
            wet_due_51 = False
        if want_bush:
            if not bush_51:
                plant(Entities.Bush)
                bush_51 = True
        elif bush_51:
            harvest()
            bush_51 = False
        return
    if bush_51:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_51:
        use_item(Items.Water, 4)
        wet_due_51 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_51 = False
    growing_51 = True


def visit_tail_51():
    global bush_51
    global wish_51
    global blocked_51_1
    global blocked_51_2
    global growing_51
    global wet_due_51
    global tail_need
    if growing_51:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_51:
            want_bush = blocked_51_1
            wish_51 = False
            blocked_51_1 = False
            blocked_51_2 = False
            if wet_due_51:
                use_item(Items.Water, 4)
                wet_due_51 = False
            if want_bush:
                plant(Entities.Bush)
                bush_51 = True
            else:
                bush_51 = False
            growing_51 = False
            return False
        if tail_need <= 0:
            growing_51 = False
            bush_51 = False
            return False
        if wet_due_51:
            use_item(Items.Water, 4)
            wet_due_51 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_51 = False
        growing_51 = True
        tail_need -= 409600
        return False
    if wish_51:
        want_bush = blocked_51_1
        wish_51 = False
        blocked_51_1 = False
        blocked_51_2 = False
        if wet_due_51:
            use_item(Items.Water, 4)
            wet_due_51 = False
        if want_bush:
            if not bush_51:
                plant(Entities.Bush)
                bush_51 = True
        elif bush_51:
            harvest()
            bush_51 = False
        return False
    if bush_51:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_51 = False
        return False
    if wet_due_51:
        use_item(Items.Water, 4)
        wet_due_51 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_51 = False
    growing_51 = True
    tail_need -= 409600
    return False


def work_fast_52():
    global not_52_1
    global not_52_2
    global not_52_3
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global soil_52
    global dirty_52
    b2 = blocked_52_2
    b1 = blocked_52_1
    blocked_52_1 = False
    blocked_52_2 = False
    blocked_52_3 = False
    dirty_52 = False
    if not b2:
        if soil_52:
            harvest()
        plant(Entities.Bush)
        not_52_1 = True
        not_52_2 = False
        not_52_3 = True
        return
    if not b1:
        if soil_52:
            till()
            soil_52 = False
        else:
            harvest()
        not_52_1 = False
        not_52_2 = True
        not_52_3 = True
        return
    if soil_52:
        harvest()
    else:
        till()
        soil_52 = True
    plant(Entities.Carrot)
    not_52_1 = True
    not_52_2 = True
    not_52_3 = False


def work_safe_52():
    global not_52_1
    global not_52_2
    global not_52_3
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    global soil_52
    global dirty_52
    b2 = blocked_52_2
    b1 = blocked_52_1
    blocked_52_1 = False
    blocked_52_2 = False
    blocked_52_3 = False
    dirty_52 = False
    if not b2:
        if soil_52:
            harvest()
        plant(Entities.Bush)
        not_52_1 = True
        not_52_2 = False
        not_52_3 = True
        return
    if not b1:
        if soil_52:
            till()
            soil_52 = False
        else:
            harvest()
        not_52_1 = False
        not_52_2 = True
        not_52_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_52:
                harvest()
            else:
                till()
                soil_52 = True
            plant(Entities.Carrot)
            not_52_1 = True
            not_52_2 = True
            not_52_3 = False
            return
    if not_52_2:
        if soil_52:
            harvest()
        plant(Entities.Bush)
        not_52_1 = True
        not_52_2 = False
        not_52_3 = True


def visit_l0_53():
    global bush_53
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global growing_53
    if wish_53:
        want_bush = blocked_53_1
        wish_53 = False
        blocked_53_1 = False
        blocked_53_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_53 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](9):
        harvest()
        plant(Entities.Tree)
    growing_53 = True


def visit_dry_53():
    global bush_53
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global growing_53
    if growing_53:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_53:
            want_bush = blocked_53_1
            wish_53 = False
            blocked_53_1 = False
            blocked_53_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_53 = True
            else:
                bush_53 = False
            growing_53 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_53 = False
        growing_53 = True
        return
    if wish_53:
        want_bush = blocked_53_1
        wish_53 = False
        blocked_53_1 = False
        blocked_53_2 = False
        if want_bush:
            if not bush_53:
                plant(Entities.Bush)
                bush_53 = True
        elif bush_53:
            harvest()
            bush_53 = False
        return
    if bush_53:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_53 = False
    growing_53 = True


def visit_wet_53():
    global bush_53
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global growing_53
    if growing_53:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_53:
            want_bush = blocked_53_1
            wish_53 = False
            blocked_53_1 = False
            blocked_53_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_53 = True
            else:
                bush_53 = False
            growing_53 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_53 = False
        growing_53 = True
        return
    if wish_53:
        want_bush = blocked_53_1
        wish_53 = False
        blocked_53_1 = False
        blocked_53_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_53:
                plant(Entities.Bush)
                bush_53 = True
        elif bush_53:
            harvest()
            bush_53 = False
        return
    if bush_53:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_53 = False
    growing_53 = True


def visit_hay_53():
    global bush_53
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global growing_53
    global wet_due_53
    if growing_53:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_53:
            want_bush = blocked_53_1
            wish_53 = False
            blocked_53_1 = False
            blocked_53_2 = False
            if wet_due_53:
                use_item(Items.Water, 4)
                wet_due_53 = False
            if want_bush:
                plant(Entities.Bush)
                bush_53 = True
            else:
                bush_53 = False
            growing_53 = False
            return
        if wet_due_53:
            use_item(Items.Water, 4)
            wet_due_53 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_53 = False
        growing_53 = True
        return
    if wish_53:
        want_bush = blocked_53_1
        wish_53 = False
        blocked_53_1 = False
        blocked_53_2 = False
        if wet_due_53:
            use_item(Items.Water, 4)
            wet_due_53 = False
        if want_bush:
            if not bush_53:
                plant(Entities.Bush)
                bush_53 = True
        elif bush_53:
            harvest()
            bush_53 = False
        return
    if bush_53:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_53:
        use_item(Items.Water, 4)
        wet_due_53 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_53 = False
    growing_53 = True


def visit_tail_53():
    global bush_53
    global wish_53
    global blocked_53_1
    global blocked_53_2
    global growing_53
    global wet_due_53
    global tail_need
    if growing_53:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_53:
            want_bush = blocked_53_1
            wish_53 = False
            blocked_53_1 = False
            blocked_53_2 = False
            if wet_due_53:
                use_item(Items.Water, 4)
                wet_due_53 = False
            if want_bush:
                plant(Entities.Bush)
                bush_53 = True
            else:
                bush_53 = False
            growing_53 = False
            return False
        if tail_need <= 0:
            growing_53 = False
            bush_53 = False
            return False
        if wet_due_53:
            use_item(Items.Water, 4)
            wet_due_53 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_53 = False
        growing_53 = True
        tail_need -= 409600
        return False
    if wish_53:
        want_bush = blocked_53_1
        wish_53 = False
        blocked_53_1 = False
        blocked_53_2 = False
        if wet_due_53:
            use_item(Items.Water, 4)
            wet_due_53 = False
        if want_bush:
            if not bush_53:
                plant(Entities.Bush)
                bush_53 = True
        elif bush_53:
            harvest()
            bush_53 = False
        return False
    if bush_53:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_53 = False
        return False
    if wet_due_53:
        use_item(Items.Water, 4)
        wet_due_53 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_53 = False
    growing_53 = True
    tail_need -= 409600
    return False


def work_fast_54():
    global not_54_1
    global not_54_2
    global not_54_3
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global soil_54
    global dirty_54
    b2 = blocked_54_2
    b1 = blocked_54_1
    blocked_54_1 = False
    blocked_54_2 = False
    blocked_54_3 = False
    dirty_54 = False
    if not b2:
        if soil_54:
            harvest()
        plant(Entities.Bush)
        not_54_1 = True
        not_54_2 = False
        not_54_3 = True
        return
    if not b1:
        if soil_54:
            till()
            soil_54 = False
        else:
            harvest()
        not_54_1 = False
        not_54_2 = True
        not_54_3 = True
        return
    if soil_54:
        harvest()
    else:
        till()
        soil_54 = True
    plant(Entities.Carrot)
    not_54_1 = True
    not_54_2 = True
    not_54_3 = False


def work_safe_54():
    global not_54_1
    global not_54_2
    global not_54_3
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    global soil_54
    global dirty_54
    b2 = blocked_54_2
    b1 = blocked_54_1
    blocked_54_1 = False
    blocked_54_2 = False
    blocked_54_3 = False
    dirty_54 = False
    if not b2:
        if soil_54:
            harvest()
        plant(Entities.Bush)
        not_54_1 = True
        not_54_2 = False
        not_54_3 = True
        return
    if not b1:
        if soil_54:
            till()
            soil_54 = False
        else:
            harvest()
        not_54_1 = False
        not_54_2 = True
        not_54_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_54:
                harvest()
            else:
                till()
                soil_54 = True
            plant(Entities.Carrot)
            not_54_1 = True
            not_54_2 = True
            not_54_3 = False
            return
    if not_54_2:
        if soil_54:
            harvest()
        plant(Entities.Bush)
        not_54_1 = True
        not_54_2 = False
        not_54_3 = True


def visit_l0_55():
    global bush_55
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global growing_55
    if wish_55:
        want_bush = blocked_55_1
        wish_55 = False
        blocked_55_1 = False
        blocked_55_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_55 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](13):
        harvest()
        plant(Entities.Tree)
    growing_55 = True


def visit_dry_55():
    global bush_55
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global growing_55
    if growing_55:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_55:
            want_bush = blocked_55_1
            wish_55 = False
            blocked_55_1 = False
            blocked_55_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_55 = True
            else:
                bush_55 = False
            growing_55 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_55 = False
        growing_55 = True
        return
    if wish_55:
        want_bush = blocked_55_1
        wish_55 = False
        blocked_55_1 = False
        blocked_55_2 = False
        if want_bush:
            if not bush_55:
                plant(Entities.Bush)
                bush_55 = True
        elif bush_55:
            harvest()
            bush_55 = False
        return
    if bush_55:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_55 = False
    growing_55 = True


def visit_wet_55():
    global bush_55
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global growing_55
    if growing_55:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_55:
            want_bush = blocked_55_1
            wish_55 = False
            blocked_55_1 = False
            blocked_55_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_55 = True
            else:
                bush_55 = False
            growing_55 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_55 = False
        growing_55 = True
        return
    if wish_55:
        want_bush = blocked_55_1
        wish_55 = False
        blocked_55_1 = False
        blocked_55_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_55:
                plant(Entities.Bush)
                bush_55 = True
        elif bush_55:
            harvest()
            bush_55 = False
        return
    if bush_55:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_55 = False
    growing_55 = True


def visit_hay_55():
    global bush_55
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global growing_55
    global wet_due_55
    if growing_55:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_55:
            want_bush = blocked_55_1
            wish_55 = False
            blocked_55_1 = False
            blocked_55_2 = False
            if wet_due_55:
                use_item(Items.Water, 4)
                wet_due_55 = False
            if want_bush:
                plant(Entities.Bush)
                bush_55 = True
            else:
                bush_55 = False
            growing_55 = False
            return
        if wet_due_55:
            use_item(Items.Water, 4)
            wet_due_55 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_55 = False
        growing_55 = True
        return
    if wish_55:
        want_bush = blocked_55_1
        wish_55 = False
        blocked_55_1 = False
        blocked_55_2 = False
        if wet_due_55:
            use_item(Items.Water, 4)
            wet_due_55 = False
        if want_bush:
            if not bush_55:
                plant(Entities.Bush)
                bush_55 = True
        elif bush_55:
            harvest()
            bush_55 = False
        return
    if bush_55:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if wet_due_55:
        use_item(Items.Water, 4)
        wet_due_55 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_55 = False
    growing_55 = True


def visit_tail_55():
    global bush_55
    global wish_55
    global blocked_55_1
    global blocked_55_2
    global growing_55
    global wet_due_55
    global tail_need
    if growing_55:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_55:
            want_bush = blocked_55_1
            wish_55 = False
            blocked_55_1 = False
            blocked_55_2 = False
            if wet_due_55:
                use_item(Items.Water, 4)
                wet_due_55 = False
            if want_bush:
                plant(Entities.Bush)
                bush_55 = True
            else:
                bush_55 = False
            growing_55 = False
            return False
        if tail_need <= 0:
            growing_55 = False
            bush_55 = False
            return False
        if wet_due_55:
            use_item(Items.Water, 4)
            wet_due_55 = False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_55 = False
        growing_55 = True
        tail_need -= 409600
        return False
    if wish_55:
        want_bush = blocked_55_1
        wish_55 = False
        blocked_55_1 = False
        blocked_55_2 = False
        if wet_due_55:
            use_item(Items.Water, 4)
            wet_due_55 = False
        if want_bush:
            if not bush_55:
                plant(Entities.Bush)
                bush_55 = True
        elif bush_55:
            harvest()
            bush_55 = False
        return False
    if bush_55:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_55 = False
        return False
    if wet_due_55:
        use_item(Items.Water, 4)
        wet_due_55 = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_55 = False
    growing_55 = True
    tail_need -= 409600
    return False


def visit_l0_56():
    global bush_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global growing_56
    if wish_56:
        want_bush = blocked_56_1
        wish_56 = False
        blocked_56_1 = False
        blocked_56_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_56 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](0):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_56 = True


def visit_dry_56():
    global bush_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global growing_56
    if growing_56:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_56:
            want_bush = blocked_56_1
            wish_56 = False
            blocked_56_1 = False
            blocked_56_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_56 = True
            else:
                bush_56 = False
            growing_56 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_56 = False
        growing_56 = True
        return
    if wish_56:
        want_bush = blocked_56_1
        wish_56 = False
        blocked_56_1 = False
        blocked_56_2 = False
        if want_bush:
            if not bush_56:
                plant(Entities.Bush)
                bush_56 = True
        elif bush_56:
            harvest()
            bush_56 = False
        return
    if bush_56:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_56 = False
    growing_56 = True


def visit_wet_k0_56():
    global bush_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global growing_56
    if growing_56:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_56:
            want_bush = blocked_56_1
            wish_56 = False
            blocked_56_1 = False
            blocked_56_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_56 = True
            else:
                bush_56 = False
            growing_56 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_56 = False
        growing_56 = True
        return
    if wish_56:
        want_bush = blocked_56_1
        wish_56 = False
        blocked_56_1 = False
        blocked_56_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_56:
                plant(Entities.Bush)
                bush_56 = True
        elif bush_56:
            harvest()
            bush_56 = False
        return
    if bush_56:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_56 = False
    growing_56 = True


def visit_hay_56():
    global bush_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global growing_56
    if growing_56:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_56:
            want_bush = blocked_56_1
            wish_56 = False
            blocked_56_1 = False
            blocked_56_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_56 = True
            else:
                bush_56 = False
            growing_56 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_56 = False
        growing_56 = True
        return
    if wish_56:
        want_bush = blocked_56_1
        wish_56 = False
        blocked_56_1 = False
        blocked_56_2 = False
        if want_bush:
            if not bush_56:
                plant(Entities.Bush)
                bush_56 = True
        elif bush_56:
            harvest()
            bush_56 = False
        return
    if bush_56:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_56 = False
    growing_56 = True


def visit_tail_56():
    global bush_56
    global wish_56
    global blocked_56_1
    global blocked_56_2
    global growing_56
    global tail_need
    if growing_56:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_56:
            want_bush = blocked_56_1
            wish_56 = False
            blocked_56_1 = False
            blocked_56_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_56 = True
            else:
                bush_56 = False
            growing_56 = False
            return False
        if tail_need <= 0:
            growing_56 = False
            bush_56 = False
            return False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_56 = False
        growing_56 = True
        tail_need -= 409600
        return False
    if wish_56:
        want_bush = blocked_56_1
        wish_56 = False
        blocked_56_1 = False
        blocked_56_2 = False
        if want_bush:
            if not bush_56:
                plant(Entities.Bush)
                bush_56 = True
        elif bush_56:
            harvest()
            bush_56 = False
        return False
    if bush_56:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_56 = False
        return False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_56 = False
    growing_56 = True
    tail_need -= 409600
    return False


def work_fast_57():
    global not_57_1
    global not_57_2
    global not_57_3
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    global soil_57
    global dirty_57
    b2 = blocked_57_2
    b1 = blocked_57_1
    blocked_57_1 = False
    blocked_57_2 = False
    blocked_57_3 = False
    dirty_57 = False
    if not b2:
        if soil_57:
            harvest()
        plant(Entities.Bush)
        not_57_1 = True
        not_57_2 = False
        not_57_3 = True
        return
    if not b1:
        if soil_57:
            till()
            soil_57 = False
        else:
            harvest()
        not_57_1 = False
        not_57_2 = True
        not_57_3 = True
        return
    if soil_57:
        harvest()
    else:
        till()
        soil_57 = True
    plant(Entities.Carrot)
    not_57_1 = True
    not_57_2 = True
    not_57_3 = False


def work_safe_57():
    global not_57_1
    global not_57_2
    global not_57_3
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    global soil_57
    global dirty_57
    b2 = blocked_57_2
    b1 = blocked_57_1
    blocked_57_1 = False
    blocked_57_2 = False
    blocked_57_3 = False
    dirty_57 = False
    if not b2:
        if soil_57:
            harvest()
        plant(Entities.Bush)
        not_57_1 = True
        not_57_2 = False
        not_57_3 = True
        return
    if not b1:
        if soil_57:
            till()
            soil_57 = False
        else:
            harvest()
        not_57_1 = False
        not_57_2 = True
        not_57_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_57:
                harvest()
            else:
                till()
                soil_57 = True
            plant(Entities.Carrot)
            not_57_1 = True
            not_57_2 = True
            not_57_3 = False
            return
    if not_57_2:
        if soil_57:
            harvest()
        plant(Entities.Bush)
        not_57_1 = True
        not_57_2 = False
        not_57_3 = True


def visit_l0_58():
    global bush_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global growing_58
    if wish_58:
        want_bush = blocked_58_1
        wish_58 = False
        blocked_58_1 = False
        blocked_58_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_58 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](4):
        harvest()
        plant(Entities.Tree)
    soak()
    growing_58 = True


def visit_dry_58():
    global bush_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global growing_58
    if growing_58:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_58:
            want_bush = blocked_58_1
            wish_58 = False
            blocked_58_1 = False
            blocked_58_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_58 = True
            else:
                bush_58 = False
            growing_58 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_58 = False
        growing_58 = True
        return
    if wish_58:
        want_bush = blocked_58_1
        wish_58 = False
        blocked_58_1 = False
        blocked_58_2 = False
        if want_bush:
            if not bush_58:
                plant(Entities.Bush)
                bush_58 = True
        elif bush_58:
            harvest()
            bush_58 = False
        return
    if bush_58:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_58 = False
    growing_58 = True


def visit_wet_k0_58():
    global bush_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global growing_58
    if growing_58:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_58:
            want_bush = blocked_58_1
            wish_58 = False
            blocked_58_1 = False
            blocked_58_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_58 = True
            else:
                bush_58 = False
            growing_58 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_58 = False
        growing_58 = True
        return
    if wish_58:
        want_bush = blocked_58_1
        wish_58 = False
        blocked_58_1 = False
        blocked_58_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_58:
                plant(Entities.Bush)
                bush_58 = True
        elif bush_58:
            harvest()
            bush_58 = False
        return
    if bush_58:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_58 = False
    growing_58 = True


def visit_hay_58():
    global bush_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global growing_58
    if growing_58:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_58:
            want_bush = blocked_58_1
            wish_58 = False
            blocked_58_1 = False
            blocked_58_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_58 = True
            else:
                bush_58 = False
            growing_58 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_58 = False
        growing_58 = True
        return
    if wish_58:
        want_bush = blocked_58_1
        wish_58 = False
        blocked_58_1 = False
        blocked_58_2 = False
        if want_bush:
            if not bush_58:
                plant(Entities.Bush)
                bush_58 = True
        elif bush_58:
            harvest()
            bush_58 = False
        return
    if bush_58:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_58 = False
    growing_58 = True


def visit_tail_58():
    global bush_58
    global wish_58
    global blocked_58_1
    global blocked_58_2
    global growing_58
    global tail_need
    if growing_58:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_58:
            want_bush = blocked_58_1
            wish_58 = False
            blocked_58_1 = False
            blocked_58_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_58 = True
            else:
                bush_58 = False
            growing_58 = False
            return False
        if tail_need <= 0:
            growing_58 = False
            bush_58 = False
            return False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_58 = False
        growing_58 = True
        tail_need -= 409600
        return False
    if wish_58:
        want_bush = blocked_58_1
        wish_58 = False
        blocked_58_1 = False
        blocked_58_2 = False
        if want_bush:
            if not bush_58:
                plant(Entities.Bush)
                bush_58 = True
        elif bush_58:
            harvest()
            bush_58 = False
        return False
    if bush_58:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_58 = False
        return False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_58 = False
    growing_58 = True
    tail_need -= 409600
    return False


def work_fast_59():
    global not_59_1
    global not_59_2
    global not_59_3
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    global soil_59
    global dirty_59
    b2 = blocked_59_2
    b1 = blocked_59_1
    blocked_59_1 = False
    blocked_59_2 = False
    blocked_59_3 = False
    dirty_59 = False
    if not b2:
        if soil_59:
            harvest()
        plant(Entities.Bush)
        not_59_1 = True
        not_59_2 = False
        not_59_3 = True
        return
    if not b1:
        if soil_59:
            till()
            soil_59 = False
        else:
            harvest()
        not_59_1 = False
        not_59_2 = True
        not_59_3 = True
        return
    if soil_59:
        harvest()
    else:
        till()
        soil_59 = True
    plant(Entities.Carrot)
    not_59_1 = True
    not_59_2 = True
    not_59_3 = False


def work_safe_59():
    global not_59_1
    global not_59_2
    global not_59_3
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    global soil_59
    global dirty_59
    b2 = blocked_59_2
    b1 = blocked_59_1
    blocked_59_1 = False
    blocked_59_2 = False
    blocked_59_3 = False
    dirty_59 = False
    if not b2:
        if soil_59:
            harvest()
        plant(Entities.Bush)
        not_59_1 = True
        not_59_2 = False
        not_59_3 = True
        return
    if not b1:
        if soil_59:
            till()
            soil_59 = False
        else:
            harvest()
        not_59_1 = False
        not_59_2 = True
        not_59_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_59:
                harvest()
            else:
                till()
                soil_59 = True
            plant(Entities.Carrot)
            not_59_1 = True
            not_59_2 = True
            not_59_3 = False
            return
    if not_59_2:
        if soil_59:
            harvest()
        plant(Entities.Bush)
        not_59_1 = True
        not_59_2 = False
        not_59_3 = True


def visit_l0_60():
    global bush_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global growing_60
    if wish_60:
        want_bush = blocked_60_1
        wish_60 = False
        blocked_60_1 = False
        blocked_60_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_60 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](8):
        harvest()
        plant(Entities.Tree)
    growing_60 = True


def visit_dry_60():
    global bush_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global growing_60
    if growing_60:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_60:
            want_bush = blocked_60_1
            wish_60 = False
            blocked_60_1 = False
            blocked_60_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_60 = True
            else:
                bush_60 = False
            growing_60 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_60 = False
        growing_60 = True
        return
    if wish_60:
        want_bush = blocked_60_1
        wish_60 = False
        blocked_60_1 = False
        blocked_60_2 = False
        if want_bush:
            if not bush_60:
                plant(Entities.Bush)
                bush_60 = True
        elif bush_60:
            harvest()
            bush_60 = False
        return
    if bush_60:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_60 = False
    growing_60 = True


def visit_wet_k0_60():
    global bush_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global growing_60
    if growing_60:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_60:
            want_bush = blocked_60_1
            wish_60 = False
            blocked_60_1 = False
            blocked_60_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_60 = True
            else:
                bush_60 = False
            growing_60 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_60 = False
        growing_60 = True
        return
    if wish_60:
        want_bush = blocked_60_1
        wish_60 = False
        blocked_60_1 = False
        blocked_60_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_60:
                plant(Entities.Bush)
                bush_60 = True
        elif bush_60:
            harvest()
            bush_60 = False
        return
    if bush_60:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_60 = False
    growing_60 = True


def visit_hay_60():
    global bush_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global growing_60
    if growing_60:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_60:
            want_bush = blocked_60_1
            wish_60 = False
            blocked_60_1 = False
            blocked_60_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_60 = True
            else:
                bush_60 = False
            growing_60 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_60 = False
        growing_60 = True
        return
    if wish_60:
        want_bush = blocked_60_1
        wish_60 = False
        blocked_60_1 = False
        blocked_60_2 = False
        if want_bush:
            if not bush_60:
                plant(Entities.Bush)
                bush_60 = True
        elif bush_60:
            harvest()
            bush_60 = False
        return
    if bush_60:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_60 = False
    growing_60 = True


def visit_tail_60():
    global bush_60
    global wish_60
    global blocked_60_1
    global blocked_60_2
    global growing_60
    global tail_need
    if growing_60:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_60:
            want_bush = blocked_60_1
            wish_60 = False
            blocked_60_1 = False
            blocked_60_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_60 = True
            else:
                bush_60 = False
            growing_60 = False
            return False
        if tail_need <= 0:
            growing_60 = False
            bush_60 = False
            return False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_60 = False
        growing_60 = True
        tail_need -= 409600
        return False
    if wish_60:
        want_bush = blocked_60_1
        wish_60 = False
        blocked_60_1 = False
        blocked_60_2 = False
        if want_bush:
            if not bush_60:
                plant(Entities.Bush)
                bush_60 = True
        elif bush_60:
            harvest()
            bush_60 = False
        return False
    if bush_60:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_60 = False
        return False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_60 = False
    growing_60 = True
    tail_need -= 409600
    return False


def work_fast_61():
    global not_61_1
    global not_61_2
    global not_61_3
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    global soil_61
    global dirty_61
    b2 = blocked_61_2
    b1 = blocked_61_1
    blocked_61_1 = False
    blocked_61_2 = False
    blocked_61_3 = False
    dirty_61 = False
    if not b2:
        if soil_61:
            harvest()
        plant(Entities.Bush)
        not_61_1 = True
        not_61_2 = False
        not_61_3 = True
        return
    if not b1:
        if soil_61:
            till()
            soil_61 = False
        else:
            harvest()
        not_61_1 = False
        not_61_2 = True
        not_61_3 = True
        return
    if soil_61:
        harvest()
    else:
        till()
        soil_61 = True
    plant(Entities.Carrot)
    not_61_1 = True
    not_61_2 = True
    not_61_3 = False


def work_safe_61():
    global not_61_1
    global not_61_2
    global not_61_3
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    global soil_61
    global dirty_61
    b2 = blocked_61_2
    b1 = blocked_61_1
    blocked_61_1 = False
    blocked_61_2 = False
    blocked_61_3 = False
    dirty_61 = False
    if not b2:
        if soil_61:
            harvest()
        plant(Entities.Bush)
        not_61_1 = True
        not_61_2 = False
        not_61_3 = True
        return
    if not b1:
        if soil_61:
            till()
            soil_61 = False
        else:
            harvest()
        not_61_1 = False
        not_61_2 = True
        not_61_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_61:
                harvest()
            else:
                till()
                soil_61 = True
            plant(Entities.Carrot)
            not_61_1 = True
            not_61_2 = True
            not_61_3 = False
            return
    if not_61_2:
        if soil_61:
            harvest()
        plant(Entities.Bush)
        not_61_1 = True
        not_61_2 = False
        not_61_3 = True


def visit_l0_62():
    global bush_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global growing_62
    if wish_62:
        want_bush = blocked_62_1
        wish_62 = False
        blocked_62_1 = False
        blocked_62_2 = False
        soak()
        if want_bush:
            plant(Entities.Bush)
            bush_62 = True
        return
    if num_items(Items.Hay) < 4096:
        harvest()
    soak()
    plant(Entities.Tree)
    while REJECT_WISH_L0[get_companion()](12):
        harvest()
        plant(Entities.Tree)
    growing_62 = True


def visit_dry_62():
    global bush_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global growing_62
    if growing_62:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_62:
            want_bush = blocked_62_1
            wish_62 = False
            blocked_62_1 = False
            blocked_62_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_62 = True
            else:
                bush_62 = False
            growing_62 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_62 = False
        growing_62 = True
        return
    if wish_62:
        want_bush = blocked_62_1
        wish_62 = False
        blocked_62_1 = False
        blocked_62_2 = False
        if want_bush:
            if not bush_62:
                plant(Entities.Bush)
                bush_62 = True
        elif bush_62:
            harvest()
            bush_62 = False
        return
    if bush_62:
        harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_62 = False
    growing_62 = True


def visit_wet_k0_62():
    global bush_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global growing_62
    if growing_62:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_62:
            want_bush = blocked_62_1
            wish_62 = False
            blocked_62_1 = False
            blocked_62_2 = False
            use_item(Items.Water, 4)
            if want_bush:
                plant(Entities.Bush)
                bush_62 = True
            else:
                bush_62 = False
            growing_62 = False
            return
        use_item(Items.Water, 4)
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_62 = False
        growing_62 = True
        return
    if wish_62:
        want_bush = blocked_62_1
        wish_62 = False
        blocked_62_1 = False
        blocked_62_2 = False
        use_item(Items.Water, 4)
        if want_bush:
            if not bush_62:
                plant(Entities.Bush)
                bush_62 = True
        elif bush_62:
            harvest()
            bush_62 = False
        return
    if bush_62:
        harvest()
    use_item(Items.Water, 4)
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_62 = False
    growing_62 = True


def visit_hay_62():
    global bush_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global growing_62
    if growing_62:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if wish_62:
            want_bush = blocked_62_1
            wish_62 = False
            blocked_62_1 = False
            blocked_62_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_62 = True
            else:
                bush_62 = False
            growing_62 = False
            return
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_62 = False
        growing_62 = True
        return
    if wish_62:
        want_bush = blocked_62_1
        wish_62 = False
        blocked_62_1 = False
        blocked_62_2 = False
        if want_bush:
            if not bush_62:
                plant(Entities.Bush)
                bush_62 = True
        elif bush_62:
            harvest()
            bush_62 = False
        return
    if bush_62:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_62 = False
    growing_62 = True


def visit_tail_62():
    global bush_62
    global wish_62
    global blocked_62_1
    global blocked_62_2
    global growing_62
    global tail_need
    if growing_62:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        if wish_62:
            want_bush = blocked_62_1
            wish_62 = False
            blocked_62_1 = False
            blocked_62_2 = False
            if want_bush:
                plant(Entities.Bush)
                bush_62 = True
            else:
                bush_62 = False
            growing_62 = False
            return False
        if tail_need <= 0:
            growing_62 = False
            bush_62 = False
            return False
        plant(Entities.Tree)
        while REJECT_WISH[get_companion()]():
            harvest()
            plant(Entities.Tree)
        bush_62 = False
        growing_62 = True
        tail_need -= 409600
        return False
    if wish_62:
        want_bush = blocked_62_1
        wish_62 = False
        blocked_62_1 = False
        blocked_62_2 = False
        if want_bush:
            if not bush_62:
                plant(Entities.Bush)
                bush_62 = True
        elif bush_62:
            harvest()
            bush_62 = False
        return False
    if bush_62:
        harvest()
    elif num_items(Items.Hay) < 4096:
        if can_harvest():
            harvest()
    if tail_need <= 0:
        bush_62 = False
        return False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    bush_62 = False
    growing_62 = True
    tail_need -= 409600
    return False


def work_fast_63():
    global not_63_1
    global not_63_2
    global not_63_3
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    global soil_63
    global dirty_63
    b2 = blocked_63_2
    b1 = blocked_63_1
    blocked_63_1 = False
    blocked_63_2 = False
    blocked_63_3 = False
    dirty_63 = False
    if not b2:
        if soil_63:
            harvest()
        plant(Entities.Bush)
        not_63_1 = True
        not_63_2 = False
        not_63_3 = True
        return
    if not b1:
        if soil_63:
            till()
            soil_63 = False
        else:
            harvest()
        not_63_1 = False
        not_63_2 = True
        not_63_3 = True
        return
    if soil_63:
        harvest()
    else:
        till()
        soil_63 = True
    plant(Entities.Carrot)
    not_63_1 = True
    not_63_2 = True
    not_63_3 = False


def work_safe_63():
    global not_63_1
    global not_63_2
    global not_63_3
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    global soil_63
    global dirty_63
    b2 = blocked_63_2
    b1 = blocked_63_1
    blocked_63_1 = False
    blocked_63_2 = False
    blocked_63_3 = False
    dirty_63 = False
    if not b2:
        if soil_63:
            harvest()
        plant(Entities.Bush)
        not_63_1 = True
        not_63_2 = False
        not_63_3 = True
        return
    if not b1:
        if soil_63:
            till()
            soil_63 = False
        else:
            harvest()
        not_63_1 = False
        not_63_2 = True
        not_63_3 = True
        return
    if num_items(Items.Hay) >= c_hay:
        if num_items(Items.Wood) >= c_wood:
            if soil_63:
                harvest()
            else:
                till()
                soil_63 = True
            plant(Entities.Carrot)
            not_63_1 = True
            not_63_2 = True
            not_63_3 = False
            return
    if not_63_2:
        if soil_63:
            harvest()
        plant(Entities.Bush)
        not_63_1 = True
        not_63_2 = False
        not_63_3 = True


def reject_core_carrot():
    return True


def reject_0_1():
    global wish_0
    global blocked_0_1
    global blocked_0_2
    if blocked_0_1:
        return True
    wish_0 = True
    blocked_0_2 = True
    return False


def reject_0_2():
    global wish_0
    global blocked_0_1
    global blocked_0_2
    if blocked_0_2:
        return True
    wish_0 = True
    blocked_0_1 = True
    return False


def reject_1_1():
    global dirty_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_1:
        return True
    dirty_1 = not_1_1
    blocked_1_2 = True
    blocked_1_3 = True
    return False


def reject_1_2():
    global dirty_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_2:
        return True
    dirty_1 = not_1_2
    blocked_1_1 = True
    blocked_1_3 = True
    return False


def reject_1_3():
    global dirty_1
    global blocked_1_1
    global blocked_1_2
    global blocked_1_3
    if blocked_1_3:
        return True
    if dirty_8:
        if not dirty_1:
            if not_1_3:
                return True
    dirty_1 = not_1_3
    blocked_1_1 = True
    blocked_1_2 = True
    return False


def reject_2_1():
    global wish_2
    global blocked_2_1
    global blocked_2_2
    if blocked_2_1:
        return True
    wish_2 = True
    blocked_2_2 = True
    return False


def reject_2_2():
    global wish_2
    global blocked_2_1
    global blocked_2_2
    if blocked_2_2:
        return True
    wish_2 = True
    blocked_2_1 = True
    return False


def reject_3_1():
    global dirty_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_1:
        return True
    dirty_3 = not_3_1
    blocked_3_2 = True
    blocked_3_3 = True
    return False


def reject_3_2():
    global dirty_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_2:
        return True
    dirty_3 = not_3_2
    blocked_3_1 = True
    blocked_3_3 = True
    return False


def reject_3_3():
    global dirty_3
    global blocked_3_1
    global blocked_3_2
    global blocked_3_3
    if blocked_3_3:
        return True
    if dirty_10:
        if not dirty_3:
            if not_3_3:
                return True
    dirty_3 = not_3_3
    blocked_3_1 = True
    blocked_3_2 = True
    return False


def reject_4_1():
    global wish_4
    global blocked_4_1
    global blocked_4_2
    if blocked_4_1:
        return True
    wish_4 = True
    blocked_4_2 = True
    return False


def reject_4_2():
    global wish_4
    global blocked_4_1
    global blocked_4_2
    if blocked_4_2:
        return True
    wish_4 = True
    blocked_4_1 = True
    return False


def reject_5_1():
    global dirty_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_1:
        return True
    dirty_5 = not_5_1
    blocked_5_2 = True
    blocked_5_3 = True
    return False


def reject_5_2():
    global dirty_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_2:
        return True
    dirty_5 = not_5_2
    blocked_5_1 = True
    blocked_5_3 = True
    return False


def reject_5_3():
    global dirty_5
    global blocked_5_1
    global blocked_5_2
    global blocked_5_3
    if blocked_5_3:
        return True
    if dirty_12:
        if not dirty_5:
            if not_5_3:
                return True
    dirty_5 = not_5_3
    blocked_5_1 = True
    blocked_5_2 = True
    return False


def reject_6_1():
    global wish_6
    global blocked_6_1
    global blocked_6_2
    if blocked_6_1:
        return True
    wish_6 = True
    blocked_6_2 = True
    return False


def reject_6_2():
    global wish_6
    global blocked_6_1
    global blocked_6_2
    if blocked_6_2:
        return True
    wish_6 = True
    blocked_6_1 = True
    return False


def reject_7_1():
    global dirty_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_1:
        return True
    dirty_7 = not_7_1
    blocked_7_2 = True
    blocked_7_3 = True
    return False


def reject_7_2():
    global dirty_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_2:
        return True
    dirty_7 = not_7_2
    blocked_7_1 = True
    blocked_7_3 = True
    return False


def reject_7_3():
    global dirty_7
    global blocked_7_1
    global blocked_7_2
    global blocked_7_3
    if blocked_7_3:
        return True
    if dirty_14:
        if not dirty_7:
            if not_7_3:
                return True
    dirty_7 = not_7_3
    blocked_7_1 = True
    blocked_7_2 = True
    return False


def reject_8_1():
    global dirty_8
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    if blocked_8_1:
        return True
    dirty_8 = not_8_1
    blocked_8_2 = True
    blocked_8_3 = True
    return False


def reject_8_2():
    global dirty_8
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    if blocked_8_2:
        return True
    dirty_8 = not_8_2
    blocked_8_1 = True
    blocked_8_3 = True
    return False


def reject_8_3():
    global dirty_8
    global blocked_8_1
    global blocked_8_2
    global blocked_8_3
    if blocked_8_3:
        return True
    if dirty_1:
        if not dirty_8:
            if not_8_3:
                return True
    dirty_8 = not_8_3
    blocked_8_1 = True
    blocked_8_2 = True
    return False


def reject_9_1():
    global wish_9
    global blocked_9_1
    global blocked_9_2
    if blocked_9_1:
        return True
    wish_9 = True
    blocked_9_2 = True
    return False


def reject_9_2():
    global wish_9
    global blocked_9_1
    global blocked_9_2
    if blocked_9_2:
        return True
    wish_9 = True
    blocked_9_1 = True
    return False


def reject_10_1():
    global dirty_10
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    if blocked_10_1:
        return True
    dirty_10 = not_10_1
    blocked_10_2 = True
    blocked_10_3 = True
    return False


def reject_10_2():
    global dirty_10
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    if blocked_10_2:
        return True
    dirty_10 = not_10_2
    blocked_10_1 = True
    blocked_10_3 = True
    return False


def reject_10_3():
    global dirty_10
    global blocked_10_1
    global blocked_10_2
    global blocked_10_3
    if blocked_10_3:
        return True
    if dirty_3:
        if not dirty_10:
            if not_10_3:
                return True
    dirty_10 = not_10_3
    blocked_10_1 = True
    blocked_10_2 = True
    return False


def reject_11_1():
    global wish_11
    global blocked_11_1
    global blocked_11_2
    if blocked_11_1:
        return True
    wish_11 = True
    blocked_11_2 = True
    return False


def reject_11_2():
    global wish_11
    global blocked_11_1
    global blocked_11_2
    if blocked_11_2:
        return True
    wish_11 = True
    blocked_11_1 = True
    return False


def reject_12_1():
    global dirty_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    if blocked_12_1:
        return True
    dirty_12 = not_12_1
    blocked_12_2 = True
    blocked_12_3 = True
    return False


def reject_12_2():
    global dirty_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    if blocked_12_2:
        return True
    dirty_12 = not_12_2
    blocked_12_1 = True
    blocked_12_3 = True
    return False


def reject_12_3():
    global dirty_12
    global blocked_12_1
    global blocked_12_2
    global blocked_12_3
    if blocked_12_3:
        return True
    if dirty_5:
        if not dirty_12:
            if not_12_3:
                return True
    dirty_12 = not_12_3
    blocked_12_1 = True
    blocked_12_2 = True
    return False


def reject_13_1():
    global wish_13
    global blocked_13_1
    global blocked_13_2
    if blocked_13_1:
        return True
    wish_13 = True
    blocked_13_2 = True
    return False


def reject_13_2():
    global wish_13
    global blocked_13_1
    global blocked_13_2
    if blocked_13_2:
        return True
    wish_13 = True
    blocked_13_1 = True
    return False


def reject_14_1():
    global dirty_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    if blocked_14_1:
        return True
    dirty_14 = not_14_1
    blocked_14_2 = True
    blocked_14_3 = True
    return False


def reject_14_2():
    global dirty_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    if blocked_14_2:
        return True
    dirty_14 = not_14_2
    blocked_14_1 = True
    blocked_14_3 = True
    return False


def reject_14_3():
    global dirty_14
    global blocked_14_1
    global blocked_14_2
    global blocked_14_3
    if blocked_14_3:
        return True
    if dirty_7:
        if not dirty_14:
            if not_14_3:
                return True
    dirty_14 = not_14_3
    blocked_14_1 = True
    blocked_14_2 = True
    return False


def reject_15_1():
    global wish_15
    global blocked_15_1
    global blocked_15_2
    if blocked_15_1:
        return True
    wish_15 = True
    blocked_15_2 = True
    return False


def reject_15_2():
    global wish_15
    global blocked_15_1
    global blocked_15_2
    if blocked_15_2:
        return True
    wish_15 = True
    blocked_15_1 = True
    return False


def reject_16_1():
    global dirty_16
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    if blocked_16_1:
        return True
    dirty_16 = not_16_1
    blocked_16_2 = True
    blocked_16_3 = True
    return False


def reject_16_2():
    global dirty_16
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    if blocked_16_2:
        return True
    dirty_16 = not_16_2
    blocked_16_1 = True
    blocked_16_3 = True
    return False


def reject_16_3():
    global dirty_16
    global blocked_16_1
    global blocked_16_2
    global blocked_16_3
    if blocked_16_3:
        return True
    if dirty_25:
        if not dirty_16:
            if not_16_3:
                return True
    dirty_16 = not_16_3
    blocked_16_1 = True
    blocked_16_2 = True
    return False


def reject_17_1():
    global wish_17
    global blocked_17_1
    global blocked_17_2
    if blocked_17_1:
        return True
    wish_17 = True
    blocked_17_2 = True
    return False


def reject_17_2():
    global wish_17
    global blocked_17_1
    global blocked_17_2
    if blocked_17_2:
        return True
    wish_17 = True
    blocked_17_1 = True
    return False


def reject_18_1():
    global dirty_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    if blocked_18_1:
        return True
    dirty_18 = not_18_1
    blocked_18_2 = True
    blocked_18_3 = True
    return False


def reject_18_2():
    global dirty_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    if blocked_18_2:
        return True
    dirty_18 = not_18_2
    blocked_18_1 = True
    blocked_18_3 = True
    return False


def reject_18_3():
    global dirty_18
    global blocked_18_1
    global blocked_18_2
    global blocked_18_3
    if blocked_18_3:
        return True
    if dirty_27:
        if not dirty_18:
            if not_18_3:
                return True
    dirty_18 = not_18_3
    blocked_18_1 = True
    blocked_18_2 = True
    return False


def reject_19_1():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    if blocked_19_1:
        return True
    wish_19 = True
    blocked_19_2 = True
    return False


def reject_19_2():
    global wish_19
    global blocked_19_1
    global blocked_19_2
    if blocked_19_2:
        return True
    wish_19 = True
    blocked_19_1 = True
    return False


def reject_20_1():
    global dirty_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    if blocked_20_1:
        return True
    dirty_20 = not_20_1
    blocked_20_2 = True
    blocked_20_3 = True
    return False


def reject_20_2():
    global dirty_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    if blocked_20_2:
        return True
    dirty_20 = not_20_2
    blocked_20_1 = True
    blocked_20_3 = True
    return False


def reject_20_3():
    global dirty_20
    global blocked_20_1
    global blocked_20_2
    global blocked_20_3
    if blocked_20_3:
        return True
    if dirty_29:
        if not dirty_20:
            if not_20_3:
                return True
    dirty_20 = not_20_3
    blocked_20_1 = True
    blocked_20_2 = True
    return False


def reject_21_1():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    if blocked_21_1:
        return True
    wish_21 = True
    blocked_21_2 = True
    return False


def reject_21_2():
    global wish_21
    global blocked_21_1
    global blocked_21_2
    if blocked_21_2:
        return True
    wish_21 = True
    blocked_21_1 = True
    return False


def reject_22_1():
    global dirty_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    if blocked_22_1:
        return True
    dirty_22 = not_22_1
    blocked_22_2 = True
    blocked_22_3 = True
    return False


def reject_22_2():
    global dirty_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    if blocked_22_2:
        return True
    dirty_22 = not_22_2
    blocked_22_1 = True
    blocked_22_3 = True
    return False


def reject_22_3():
    global dirty_22
    global blocked_22_1
    global blocked_22_2
    global blocked_22_3
    if blocked_22_3:
        return True
    if dirty_31:
        if not dirty_22:
            if not_22_3:
                return True
    dirty_22 = not_22_3
    blocked_22_1 = True
    blocked_22_2 = True
    return False


def reject_23_1():
    global wish_23
    global blocked_23_1
    global blocked_23_2
    if blocked_23_1:
        return True
    wish_23 = True
    blocked_23_2 = True
    return False


def reject_23_2():
    global wish_23
    global blocked_23_1
    global blocked_23_2
    if blocked_23_2:
        return True
    wish_23 = True
    blocked_23_1 = True
    return False


def reject_24_1():
    global wish_24
    global blocked_24_1
    global blocked_24_2
    if blocked_24_1:
        return True
    wish_24 = True
    blocked_24_2 = True
    return False


def reject_24_2():
    global wish_24
    global blocked_24_1
    global blocked_24_2
    if blocked_24_2:
        return True
    wish_24 = True
    blocked_24_1 = True
    return False


def reject_25_1():
    global dirty_25
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    if blocked_25_1:
        return True
    dirty_25 = not_25_1
    blocked_25_2 = True
    blocked_25_3 = True
    return False


def reject_25_2():
    global dirty_25
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    if blocked_25_2:
        return True
    dirty_25 = not_25_2
    blocked_25_1 = True
    blocked_25_3 = True
    return False


def reject_25_3():
    global dirty_25
    global blocked_25_1
    global blocked_25_2
    global blocked_25_3
    if blocked_25_3:
        return True
    if dirty_16:
        if not dirty_25:
            if not_25_3:
                return True
    dirty_25 = not_25_3
    blocked_25_1 = True
    blocked_25_2 = True
    return False


def reject_26_1():
    global wish_26
    global blocked_26_1
    global blocked_26_2
    if blocked_26_1:
        return True
    wish_26 = True
    blocked_26_2 = True
    return False


def reject_26_2():
    global wish_26
    global blocked_26_1
    global blocked_26_2
    if blocked_26_2:
        return True
    wish_26 = True
    blocked_26_1 = True
    return False


def reject_27_1():
    global dirty_27
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    if blocked_27_1:
        return True
    dirty_27 = not_27_1
    blocked_27_2 = True
    blocked_27_3 = True
    return False


def reject_27_2():
    global dirty_27
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    if blocked_27_2:
        return True
    dirty_27 = not_27_2
    blocked_27_1 = True
    blocked_27_3 = True
    return False


def reject_27_3():
    global dirty_27
    global blocked_27_1
    global blocked_27_2
    global blocked_27_3
    if blocked_27_3:
        return True
    if dirty_18:
        if not dirty_27:
            if not_27_3:
                return True
    dirty_27 = not_27_3
    blocked_27_1 = True
    blocked_27_2 = True
    return False


def reject_28_1():
    global wish_28
    global blocked_28_1
    global blocked_28_2
    if blocked_28_1:
        return True
    wish_28 = True
    blocked_28_2 = True
    return False


def reject_28_2():
    global wish_28
    global blocked_28_1
    global blocked_28_2
    if blocked_28_2:
        return True
    wish_28 = True
    blocked_28_1 = True
    return False


def reject_29_1():
    global dirty_29
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    if blocked_29_1:
        return True
    dirty_29 = not_29_1
    blocked_29_2 = True
    blocked_29_3 = True
    return False


def reject_29_2():
    global dirty_29
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    if blocked_29_2:
        return True
    dirty_29 = not_29_2
    blocked_29_1 = True
    blocked_29_3 = True
    return False


def reject_29_3():
    global dirty_29
    global blocked_29_1
    global blocked_29_2
    global blocked_29_3
    if blocked_29_3:
        return True
    if dirty_20:
        if not dirty_29:
            if not_29_3:
                return True
    dirty_29 = not_29_3
    blocked_29_1 = True
    blocked_29_2 = True
    return False


def reject_30_1():
    global wish_30
    global blocked_30_1
    global blocked_30_2
    if blocked_30_1:
        return True
    wish_30 = True
    blocked_30_2 = True
    return False


def reject_30_2():
    global wish_30
    global blocked_30_1
    global blocked_30_2
    if blocked_30_2:
        return True
    wish_30 = True
    blocked_30_1 = True
    return False


def reject_31_1():
    global dirty_31
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    if blocked_31_1:
        return True
    dirty_31 = not_31_1
    blocked_31_2 = True
    blocked_31_3 = True
    return False


def reject_31_2():
    global dirty_31
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    if blocked_31_2:
        return True
    dirty_31 = not_31_2
    blocked_31_1 = True
    blocked_31_3 = True
    return False


def reject_31_3():
    global dirty_31
    global blocked_31_1
    global blocked_31_2
    global blocked_31_3
    if blocked_31_3:
        return True
    if dirty_22:
        if not dirty_31:
            if not_31_3:
                return True
    dirty_31 = not_31_3
    blocked_31_1 = True
    blocked_31_2 = True
    return False


def reject_32_1():
    global wish_32
    global blocked_32_1
    global blocked_32_2
    if blocked_32_1:
        return True
    wish_32 = True
    blocked_32_2 = True
    return False


def reject_32_2():
    global wish_32
    global blocked_32_1
    global blocked_32_2
    if blocked_32_2:
        return True
    wish_32 = True
    blocked_32_1 = True
    return False


def reject_33_1():
    global dirty_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_1:
        return True
    dirty_33 = not_33_1
    blocked_33_2 = True
    blocked_33_3 = True
    return False


def reject_33_2():
    global dirty_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_2:
        return True
    dirty_33 = not_33_2
    blocked_33_1 = True
    blocked_33_3 = True
    return False


def reject_33_3():
    global dirty_33
    global blocked_33_1
    global blocked_33_2
    global blocked_33_3
    if blocked_33_3:
        return True
    if dirty_42:
        if not dirty_33:
            if not_33_3:
                return True
    dirty_33 = not_33_3
    blocked_33_1 = True
    blocked_33_2 = True
    return False


def reject_34_1():
    global wish_34
    global blocked_34_1
    global blocked_34_2
    if blocked_34_1:
        return True
    wish_34 = True
    blocked_34_2 = True
    return False


def reject_34_2():
    global wish_34
    global blocked_34_1
    global blocked_34_2
    if blocked_34_2:
        return True
    wish_34 = True
    blocked_34_1 = True
    return False


def reject_35_1():
    global dirty_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_1:
        return True
    dirty_35 = not_35_1
    blocked_35_2 = True
    blocked_35_3 = True
    return False


def reject_35_2():
    global dirty_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_2:
        return True
    dirty_35 = not_35_2
    blocked_35_1 = True
    blocked_35_3 = True
    return False


def reject_35_3():
    global dirty_35
    global blocked_35_1
    global blocked_35_2
    global blocked_35_3
    if blocked_35_3:
        return True
    if dirty_44:
        if not dirty_35:
            if not_35_3:
                return True
    dirty_35 = not_35_3
    blocked_35_1 = True
    blocked_35_2 = True
    return False


def reject_36_1():
    global wish_36
    global blocked_36_1
    global blocked_36_2
    if blocked_36_1:
        return True
    wish_36 = True
    blocked_36_2 = True
    return False


def reject_36_2():
    global wish_36
    global blocked_36_1
    global blocked_36_2
    if blocked_36_2:
        return True
    wish_36 = True
    blocked_36_1 = True
    return False


def reject_37_1():
    global dirty_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_1:
        return True
    dirty_37 = not_37_1
    blocked_37_2 = True
    blocked_37_3 = True
    return False


def reject_37_2():
    global dirty_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_2:
        return True
    dirty_37 = not_37_2
    blocked_37_1 = True
    blocked_37_3 = True
    return False


def reject_37_3():
    global dirty_37
    global blocked_37_1
    global blocked_37_2
    global blocked_37_3
    if blocked_37_3:
        return True
    if dirty_46:
        if not dirty_37:
            if not_37_3:
                return True
    dirty_37 = not_37_3
    blocked_37_1 = True
    blocked_37_2 = True
    return False


def reject_38_1():
    global wish_38
    global blocked_38_1
    global blocked_38_2
    if blocked_38_1:
        return True
    wish_38 = True
    blocked_38_2 = True
    return False


def reject_38_2():
    global wish_38
    global blocked_38_1
    global blocked_38_2
    if blocked_38_2:
        return True
    wish_38 = True
    blocked_38_1 = True
    return False


def reject_39_1():
    global dirty_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_1:
        return True
    dirty_39 = not_39_1
    blocked_39_2 = True
    blocked_39_3 = True
    return False


def reject_39_2():
    global dirty_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_2:
        return True
    dirty_39 = not_39_2
    blocked_39_1 = True
    blocked_39_3 = True
    return False


def reject_39_3():
    global dirty_39
    global blocked_39_1
    global blocked_39_2
    global blocked_39_3
    if blocked_39_3:
        return True
    if dirty_40:
        if not dirty_39:
            if not_39_3:
                return True
    dirty_39 = not_39_3
    blocked_39_1 = True
    blocked_39_2 = True
    return False


def reject_40_1():
    global dirty_40
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    if blocked_40_1:
        return True
    dirty_40 = not_40_1
    blocked_40_2 = True
    blocked_40_3 = True
    return False


def reject_40_2():
    global dirty_40
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    if blocked_40_2:
        return True
    dirty_40 = not_40_2
    blocked_40_1 = True
    blocked_40_3 = True
    return False


def reject_40_3():
    global dirty_40
    global blocked_40_1
    global blocked_40_2
    global blocked_40_3
    if blocked_40_3:
        return True
    if dirty_39:
        if not dirty_40:
            if not_40_3:
                return True
    dirty_40 = not_40_3
    blocked_40_1 = True
    blocked_40_2 = True
    return False


def reject_41_1():
    global wish_41
    global blocked_41_1
    global blocked_41_2
    if blocked_41_1:
        return True
    wish_41 = True
    blocked_41_2 = True
    return False


def reject_41_2():
    global wish_41
    global blocked_41_1
    global blocked_41_2
    if blocked_41_2:
        return True
    wish_41 = True
    blocked_41_1 = True
    return False


def reject_42_1():
    global dirty_42
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    if blocked_42_1:
        return True
    dirty_42 = not_42_1
    blocked_42_2 = True
    blocked_42_3 = True
    return False


def reject_42_2():
    global dirty_42
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    if blocked_42_2:
        return True
    dirty_42 = not_42_2
    blocked_42_1 = True
    blocked_42_3 = True
    return False


def reject_42_3():
    global dirty_42
    global blocked_42_1
    global blocked_42_2
    global blocked_42_3
    if blocked_42_3:
        return True
    if dirty_33:
        if not dirty_42:
            if not_42_3:
                return True
    dirty_42 = not_42_3
    blocked_42_1 = True
    blocked_42_2 = True
    return False


def reject_43_1():
    global wish_43
    global blocked_43_1
    global blocked_43_2
    if blocked_43_1:
        return True
    wish_43 = True
    blocked_43_2 = True
    return False


def reject_43_2():
    global wish_43
    global blocked_43_1
    global blocked_43_2
    if blocked_43_2:
        return True
    wish_43 = True
    blocked_43_1 = True
    return False


def reject_44_1():
    global dirty_44
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    if blocked_44_1:
        return True
    dirty_44 = not_44_1
    blocked_44_2 = True
    blocked_44_3 = True
    return False


def reject_44_2():
    global dirty_44
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    if blocked_44_2:
        return True
    dirty_44 = not_44_2
    blocked_44_1 = True
    blocked_44_3 = True
    return False


def reject_44_3():
    global dirty_44
    global blocked_44_1
    global blocked_44_2
    global blocked_44_3
    if blocked_44_3:
        return True
    if dirty_35:
        if not dirty_44:
            if not_44_3:
                return True
    dirty_44 = not_44_3
    blocked_44_1 = True
    blocked_44_2 = True
    return False


def reject_45_1():
    global wish_45
    global blocked_45_1
    global blocked_45_2
    if blocked_45_1:
        return True
    wish_45 = True
    blocked_45_2 = True
    return False


def reject_45_2():
    global wish_45
    global blocked_45_1
    global blocked_45_2
    if blocked_45_2:
        return True
    wish_45 = True
    blocked_45_1 = True
    return False


def reject_46_1():
    global dirty_46
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    if blocked_46_1:
        return True
    dirty_46 = not_46_1
    blocked_46_2 = True
    blocked_46_3 = True
    return False


def reject_46_2():
    global dirty_46
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    if blocked_46_2:
        return True
    dirty_46 = not_46_2
    blocked_46_1 = True
    blocked_46_3 = True
    return False


def reject_46_3():
    global dirty_46
    global blocked_46_1
    global blocked_46_2
    global blocked_46_3
    if blocked_46_3:
        return True
    if dirty_37:
        if not dirty_46:
            if not_46_3:
                return True
    dirty_46 = not_46_3
    blocked_46_1 = True
    blocked_46_2 = True
    return False


def reject_47_1():
    global wish_47
    global blocked_47_1
    global blocked_47_2
    if blocked_47_1:
        return True
    wish_47 = True
    blocked_47_2 = True
    return False


def reject_47_2():
    global wish_47
    global blocked_47_1
    global blocked_47_2
    if blocked_47_2:
        return True
    wish_47 = True
    blocked_47_1 = True
    return False


def reject_48_1():
    global dirty_48
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    if blocked_48_1:
        return True
    dirty_48 = not_48_1
    blocked_48_2 = True
    blocked_48_3 = True
    return False


def reject_48_2():
    global dirty_48
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    if blocked_48_2:
        return True
    dirty_48 = not_48_2
    blocked_48_1 = True
    blocked_48_3 = True
    return False


def reject_48_3():
    global dirty_48
    global blocked_48_1
    global blocked_48_2
    global blocked_48_3
    if blocked_48_3:
        return True
    if dirty_57:
        if not dirty_48:
            if not_48_3:
                return True
    dirty_48 = not_48_3
    blocked_48_1 = True
    blocked_48_2 = True
    return False


def reject_49_1():
    global wish_49
    global blocked_49_1
    global blocked_49_2
    if blocked_49_1:
        return True
    wish_49 = True
    blocked_49_2 = True
    return False


def reject_49_2():
    global wish_49
    global blocked_49_1
    global blocked_49_2
    if blocked_49_2:
        return True
    wish_49 = True
    blocked_49_1 = True
    return False


def reject_50_1():
    global dirty_50
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    if blocked_50_1:
        return True
    dirty_50 = not_50_1
    blocked_50_2 = True
    blocked_50_3 = True
    return False


def reject_50_2():
    global dirty_50
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    if blocked_50_2:
        return True
    dirty_50 = not_50_2
    blocked_50_1 = True
    blocked_50_3 = True
    return False


def reject_50_3():
    global dirty_50
    global blocked_50_1
    global blocked_50_2
    global blocked_50_3
    if blocked_50_3:
        return True
    if dirty_59:
        if not dirty_50:
            if not_50_3:
                return True
    dirty_50 = not_50_3
    blocked_50_1 = True
    blocked_50_2 = True
    return False


def reject_51_1():
    global wish_51
    global blocked_51_1
    global blocked_51_2
    if blocked_51_1:
        return True
    wish_51 = True
    blocked_51_2 = True
    return False


def reject_51_2():
    global wish_51
    global blocked_51_1
    global blocked_51_2
    if blocked_51_2:
        return True
    wish_51 = True
    blocked_51_1 = True
    return False


def reject_52_1():
    global dirty_52
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    if blocked_52_1:
        return True
    dirty_52 = not_52_1
    blocked_52_2 = True
    blocked_52_3 = True
    return False


def reject_52_2():
    global dirty_52
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    if blocked_52_2:
        return True
    dirty_52 = not_52_2
    blocked_52_1 = True
    blocked_52_3 = True
    return False


def reject_52_3():
    global dirty_52
    global blocked_52_1
    global blocked_52_2
    global blocked_52_3
    if blocked_52_3:
        return True
    if dirty_61:
        if not dirty_52:
            if not_52_3:
                return True
    dirty_52 = not_52_3
    blocked_52_1 = True
    blocked_52_2 = True
    return False


def reject_53_1():
    global wish_53
    global blocked_53_1
    global blocked_53_2
    if blocked_53_1:
        return True
    wish_53 = True
    blocked_53_2 = True
    return False


def reject_53_2():
    global wish_53
    global blocked_53_1
    global blocked_53_2
    if blocked_53_2:
        return True
    wish_53 = True
    blocked_53_1 = True
    return False


def reject_54_1():
    global dirty_54
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    if blocked_54_1:
        return True
    dirty_54 = not_54_1
    blocked_54_2 = True
    blocked_54_3 = True
    return False


def reject_54_2():
    global dirty_54
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    if blocked_54_2:
        return True
    dirty_54 = not_54_2
    blocked_54_1 = True
    blocked_54_3 = True
    return False


def reject_54_3():
    global dirty_54
    global blocked_54_1
    global blocked_54_2
    global blocked_54_3
    if blocked_54_3:
        return True
    if dirty_63:
        if not dirty_54:
            if not_54_3:
                return True
    dirty_54 = not_54_3
    blocked_54_1 = True
    blocked_54_2 = True
    return False


def reject_55_1():
    global wish_55
    global blocked_55_1
    global blocked_55_2
    if blocked_55_1:
        return True
    wish_55 = True
    blocked_55_2 = True
    return False


def reject_55_2():
    global wish_55
    global blocked_55_1
    global blocked_55_2
    if blocked_55_2:
        return True
    wish_55 = True
    blocked_55_1 = True
    return False


def reject_56_1():
    global wish_56
    global blocked_56_1
    global blocked_56_2
    if blocked_56_1:
        return True
    wish_56 = True
    blocked_56_2 = True
    return False


def reject_56_2():
    global wish_56
    global blocked_56_1
    global blocked_56_2
    if blocked_56_2:
        return True
    wish_56 = True
    blocked_56_1 = True
    return False


def reject_57_1():
    global dirty_57
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    if blocked_57_1:
        return True
    dirty_57 = not_57_1
    blocked_57_2 = True
    blocked_57_3 = True
    return False


def reject_57_2():
    global dirty_57
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    if blocked_57_2:
        return True
    dirty_57 = not_57_2
    blocked_57_1 = True
    blocked_57_3 = True
    return False


def reject_57_3():
    global dirty_57
    global blocked_57_1
    global blocked_57_2
    global blocked_57_3
    if blocked_57_3:
        return True
    if dirty_48:
        if not dirty_57:
            if not_57_3:
                return True
    dirty_57 = not_57_3
    blocked_57_1 = True
    blocked_57_2 = True
    return False


def reject_58_1():
    global wish_58
    global blocked_58_1
    global blocked_58_2
    if blocked_58_1:
        return True
    wish_58 = True
    blocked_58_2 = True
    return False


def reject_58_2():
    global wish_58
    global blocked_58_1
    global blocked_58_2
    if blocked_58_2:
        return True
    wish_58 = True
    blocked_58_1 = True
    return False


def reject_59_1():
    global dirty_59
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    if blocked_59_1:
        return True
    dirty_59 = not_59_1
    blocked_59_2 = True
    blocked_59_3 = True
    return False


def reject_59_2():
    global dirty_59
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    if blocked_59_2:
        return True
    dirty_59 = not_59_2
    blocked_59_1 = True
    blocked_59_3 = True
    return False


def reject_59_3():
    global dirty_59
    global blocked_59_1
    global blocked_59_2
    global blocked_59_3
    if blocked_59_3:
        return True
    if dirty_50:
        if not dirty_59:
            if not_59_3:
                return True
    dirty_59 = not_59_3
    blocked_59_1 = True
    blocked_59_2 = True
    return False


def reject_60_1():
    global wish_60
    global blocked_60_1
    global blocked_60_2
    if blocked_60_1:
        return True
    wish_60 = True
    blocked_60_2 = True
    return False


def reject_60_2():
    global wish_60
    global blocked_60_1
    global blocked_60_2
    if blocked_60_2:
        return True
    wish_60 = True
    blocked_60_1 = True
    return False


def reject_61_1():
    global dirty_61
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    if blocked_61_1:
        return True
    dirty_61 = not_61_1
    blocked_61_2 = True
    blocked_61_3 = True
    return False


def reject_61_2():
    global dirty_61
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    if blocked_61_2:
        return True
    dirty_61 = not_61_2
    blocked_61_1 = True
    blocked_61_3 = True
    return False


def reject_61_3():
    global dirty_61
    global blocked_61_1
    global blocked_61_2
    global blocked_61_3
    if blocked_61_3:
        return True
    if dirty_52:
        if not dirty_61:
            if not_61_3:
                return True
    dirty_61 = not_61_3
    blocked_61_1 = True
    blocked_61_2 = True
    return False


def reject_62_1():
    global wish_62
    global blocked_62_1
    global blocked_62_2
    if blocked_62_1:
        return True
    wish_62 = True
    blocked_62_2 = True
    return False


def reject_62_2():
    global wish_62
    global blocked_62_1
    global blocked_62_2
    if blocked_62_2:
        return True
    wish_62 = True
    blocked_62_1 = True
    return False


def reject_63_1():
    global dirty_63
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    if blocked_63_1:
        return True
    dirty_63 = not_63_1
    blocked_63_2 = True
    blocked_63_3 = True
    return False


def reject_63_2():
    global dirty_63
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    if blocked_63_2:
        return True
    dirty_63 = not_63_2
    blocked_63_1 = True
    blocked_63_3 = True
    return False


def reject_63_3():
    global dirty_63
    global blocked_63_1
    global blocked_63_2
    global blocked_63_3
    if blocked_63_3:
        return True
    if dirty_54:
        if not dirty_63:
            if not_63_3:
                return True
    dirty_63 = not_63_3
    blocked_63_1 = True
    blocked_63_2 = True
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
    (Entities.Carrot, (1, 0)): reject_8_3,
    (Entities.Grass, (1, 1)): reject_9_1,
    (Entities.Bush, (1, 1)): reject_9_2,
    (Entities.Carrot, (1, 1)): reject_core_carrot,
    (Entities.Grass, (1, 2)): reject_10_1,
    (Entities.Bush, (1, 2)): reject_10_2,
    (Entities.Carrot, (1, 2)): reject_10_3,
    (Entities.Grass, (1, 3)): reject_11_1,
    (Entities.Bush, (1, 3)): reject_11_2,
    (Entities.Carrot, (1, 3)): reject_core_carrot,
    (Entities.Grass, (1, 4)): reject_12_1,
    (Entities.Bush, (1, 4)): reject_12_2,
    (Entities.Carrot, (1, 4)): reject_12_3,
    (Entities.Grass, (1, 5)): reject_13_1,
    (Entities.Bush, (1, 5)): reject_13_2,
    (Entities.Carrot, (1, 5)): reject_core_carrot,
    (Entities.Grass, (1, 6)): reject_14_1,
    (Entities.Bush, (1, 6)): reject_14_2,
    (Entities.Carrot, (1, 6)): reject_14_3,
    (Entities.Grass, (1, 7)): reject_15_1,
    (Entities.Bush, (1, 7)): reject_15_2,
    (Entities.Carrot, (1, 7)): reject_core_carrot,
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
    (Entities.Carrot, (3, 0)): reject_core_carrot,
    (Entities.Grass, (3, 1)): reject_25_1,
    (Entities.Bush, (3, 1)): reject_25_2,
    (Entities.Carrot, (3, 1)): reject_25_3,
    (Entities.Grass, (3, 2)): reject_26_1,
    (Entities.Bush, (3, 2)): reject_26_2,
    (Entities.Carrot, (3, 2)): reject_core_carrot,
    (Entities.Grass, (3, 3)): reject_27_1,
    (Entities.Bush, (3, 3)): reject_27_2,
    (Entities.Carrot, (3, 3)): reject_27_3,
    (Entities.Grass, (3, 4)): reject_28_1,
    (Entities.Bush, (3, 4)): reject_28_2,
    (Entities.Carrot, (3, 4)): reject_core_carrot,
    (Entities.Grass, (3, 5)): reject_29_1,
    (Entities.Bush, (3, 5)): reject_29_2,
    (Entities.Carrot, (3, 5)): reject_29_3,
    (Entities.Grass, (3, 6)): reject_30_1,
    (Entities.Bush, (3, 6)): reject_30_2,
    (Entities.Carrot, (3, 6)): reject_core_carrot,
    (Entities.Grass, (3, 7)): reject_31_1,
    (Entities.Bush, (3, 7)): reject_31_2,
    (Entities.Carrot, (3, 7)): reject_31_3,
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
    (Entities.Carrot, (5, 0)): reject_40_3,
    (Entities.Grass, (5, 1)): reject_41_1,
    (Entities.Bush, (5, 1)): reject_41_2,
    (Entities.Carrot, (5, 1)): reject_core_carrot,
    (Entities.Grass, (5, 2)): reject_42_1,
    (Entities.Bush, (5, 2)): reject_42_2,
    (Entities.Carrot, (5, 2)): reject_42_3,
    (Entities.Grass, (5, 3)): reject_43_1,
    (Entities.Bush, (5, 3)): reject_43_2,
    (Entities.Carrot, (5, 3)): reject_core_carrot,
    (Entities.Grass, (5, 4)): reject_44_1,
    (Entities.Bush, (5, 4)): reject_44_2,
    (Entities.Carrot, (5, 4)): reject_44_3,
    (Entities.Grass, (5, 5)): reject_45_1,
    (Entities.Bush, (5, 5)): reject_45_2,
    (Entities.Carrot, (5, 5)): reject_core_carrot,
    (Entities.Grass, (5, 6)): reject_46_1,
    (Entities.Bush, (5, 6)): reject_46_2,
    (Entities.Carrot, (5, 6)): reject_46_3,
    (Entities.Grass, (5, 7)): reject_47_1,
    (Entities.Bush, (5, 7)): reject_47_2,
    (Entities.Carrot, (5, 7)): reject_core_carrot,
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
    (Entities.Carrot, (7, 0)): reject_core_carrot,
    (Entities.Grass, (7, 1)): reject_57_1,
    (Entities.Bush, (7, 1)): reject_57_2,
    (Entities.Carrot, (7, 1)): reject_57_3,
    (Entities.Grass, (7, 2)): reject_58_1,
    (Entities.Bush, (7, 2)): reject_58_2,
    (Entities.Carrot, (7, 2)): reject_core_carrot,
    (Entities.Grass, (7, 3)): reject_59_1,
    (Entities.Bush, (7, 3)): reject_59_2,
    (Entities.Carrot, (7, 3)): reject_59_3,
    (Entities.Grass, (7, 4)): reject_60_1,
    (Entities.Bush, (7, 4)): reject_60_2,
    (Entities.Carrot, (7, 4)): reject_core_carrot,
    (Entities.Grass, (7, 5)): reject_61_1,
    (Entities.Bush, (7, 5)): reject_61_2,
    (Entities.Carrot, (7, 5)): reject_61_3,
    (Entities.Grass, (7, 6)): reject_62_1,
    (Entities.Bush, (7, 6)): reject_62_2,
    (Entities.Carrot, (7, 6)): reject_core_carrot,
    (Entities.Grass, (7, 7)): reject_63_1,
    (Entities.Bush, (7, 7)): reject_63_2,
    (Entities.Carrot, (7, 7)): reject_63_3,
}


def reject_l0_always(st):
    return True


def reject_l0_0_1(st):
    return reject_0_1()


def reject_l0_0_2(st):
    return reject_0_2()


def reject_l0_1_1(st):
    return reject_1_1()


def reject_l0_1_2(st):
    return reject_1_2()


def reject_l0_1_3(st):
    if 15 >= st:
        return True
    return reject_1_3()


def reject_l0_2_1(st):
    return reject_2_1()


def reject_l0_2_2(st):
    return reject_2_2()


def reject_l0_3_1(st):
    return reject_3_1()


def reject_l0_3_2(st):
    return reject_3_2()


def reject_l0_3_3(st):
    if 3 >= st:
        return True
    return reject_3_3()


def reject_l0_4_1(st):
    return reject_4_1()


def reject_l0_4_2(st):
    return reject_4_2()


def reject_l0_5_1(st):
    return reject_5_1()


def reject_l0_5_2(st):
    return reject_5_2()


def reject_l0_5_3(st):
    if 7 >= st:
        return True
    return reject_5_3()


def reject_l0_6_1(st):
    return reject_6_1()


def reject_l0_6_2(st):
    return reject_6_2()


def reject_l0_7_1(st):
    return reject_7_1()


def reject_l0_7_2(st):
    return reject_7_2()


def reject_l0_7_3(st):
    if 11 >= st:
        return True
    return reject_7_3()


def reject_l0_8_1(st):
    return reject_8_1()


def reject_l0_8_2(st):
    return reject_8_2()


def reject_l0_8_3(st):
    if 15 >= st:
        return True
    return reject_8_3()


def reject_l0_9_1(st):
    return reject_9_1()


def reject_l0_9_2(st):
    return reject_9_2()


def reject_l0_10_1(st):
    return reject_10_1()


def reject_l0_10_2(st):
    return reject_10_2()


def reject_l0_10_3(st):
    if 3 >= st:
        return True
    return reject_10_3()


def reject_l0_11_1(st):
    return reject_11_1()


def reject_l0_11_2(st):
    return reject_11_2()


def reject_l0_12_1(st):
    return reject_12_1()


def reject_l0_12_2(st):
    return reject_12_2()


def reject_l0_12_3(st):
    if 7 >= st:
        return True
    return reject_12_3()


def reject_l0_13_1(st):
    return reject_13_1()


def reject_l0_13_2(st):
    return reject_13_2()


def reject_l0_14_1(st):
    return reject_14_1()


def reject_l0_14_2(st):
    return reject_14_2()


def reject_l0_14_3(st):
    if 11 >= st:
        return True
    return reject_14_3()


def reject_l0_15_1(st):
    return reject_15_1()


def reject_l0_15_2(st):
    return reject_15_2()


def reject_l0_16_1(st):
    return reject_16_1()


def reject_l0_16_2(st):
    return reject_16_2()


def reject_l0_16_3(st):
    if 14 >= st:
        return True
    return reject_16_3()


def reject_l0_17_1(st):
    return reject_17_1()


def reject_l0_17_2(st):
    return reject_17_2()


def reject_l0_18_1(st):
    return reject_18_1()


def reject_l0_18_2(st):
    return reject_18_2()


def reject_l0_18_3(st):
    if 2 >= st:
        return True
    return reject_18_3()


def reject_l0_19_1(st):
    return reject_19_1()


def reject_l0_19_2(st):
    return reject_19_2()


def reject_l0_20_1(st):
    return reject_20_1()


def reject_l0_20_2(st):
    return reject_20_2()


def reject_l0_20_3(st):
    if 6 >= st:
        return True
    return reject_20_3()


def reject_l0_21_1(st):
    return reject_21_1()


def reject_l0_21_2(st):
    return reject_21_2()


def reject_l0_22_1(st):
    return reject_22_1()


def reject_l0_22_2(st):
    return reject_22_2()


def reject_l0_22_3(st):
    if 10 >= st:
        return True
    return reject_22_3()


def reject_l0_23_1(st):
    return reject_23_1()


def reject_l0_23_2(st):
    return reject_23_2()


def reject_l0_24_1(st):
    return reject_24_1()


def reject_l0_24_2(st):
    return reject_24_2()


def reject_l0_25_1(st):
    return reject_25_1()


def reject_l0_25_2(st):
    return reject_25_2()


def reject_l0_25_3(st):
    if 14 >= st:
        return True
    return reject_25_3()


def reject_l0_26_1(st):
    return reject_26_1()


def reject_l0_26_2(st):
    return reject_26_2()


def reject_l0_27_1(st):
    return reject_27_1()


def reject_l0_27_2(st):
    return reject_27_2()


def reject_l0_27_3(st):
    if 2 >= st:
        return True
    return reject_27_3()


def reject_l0_28_1(st):
    return reject_28_1()


def reject_l0_28_2(st):
    return reject_28_2()


def reject_l0_29_1(st):
    return reject_29_1()


def reject_l0_29_2(st):
    return reject_29_2()


def reject_l0_29_3(st):
    if 6 >= st:
        return True
    return reject_29_3()


def reject_l0_30_1(st):
    return reject_30_1()


def reject_l0_30_2(st):
    return reject_30_2()


def reject_l0_31_1(st):
    return reject_31_1()


def reject_l0_31_2(st):
    return reject_31_2()


def reject_l0_31_3(st):
    if 10 >= st:
        return True
    return reject_31_3()


def reject_l0_32_1(st):
    return reject_32_1()


def reject_l0_32_2(st):
    return reject_32_2()


def reject_l0_33_1(st):
    return reject_33_1()


def reject_l0_33_2(st):
    return reject_33_2()


def reject_l0_33_3(st):
    if 1 >= st:
        return True
    return reject_33_3()


def reject_l0_34_1(st):
    return reject_34_1()


def reject_l0_34_2(st):
    return reject_34_2()


def reject_l0_35_1(st):
    return reject_35_1()


def reject_l0_35_2(st):
    return reject_35_2()


def reject_l0_35_3(st):
    if 5 >= st:
        return True
    return reject_35_3()


def reject_l0_36_1(st):
    return reject_36_1()


def reject_l0_36_2(st):
    return reject_36_2()


def reject_l0_37_1(st):
    return reject_37_1()


def reject_l0_37_2(st):
    return reject_37_2()


def reject_l0_37_3(st):
    if 9 >= st:
        return True
    return reject_37_3()


def reject_l0_38_1(st):
    return reject_38_1()


def reject_l0_38_2(st):
    return reject_38_2()


def reject_l0_39_1(st):
    return reject_39_1()


def reject_l0_39_2(st):
    return reject_39_2()


def reject_l0_39_3(st):
    if 13 >= st:
        return True
    return reject_39_3()


def reject_l0_40_1(st):
    return reject_40_1()


def reject_l0_40_2(st):
    return reject_40_2()


def reject_l0_40_3(st):
    if 13 >= st:
        return True
    return reject_40_3()


def reject_l0_41_1(st):
    return reject_41_1()


def reject_l0_41_2(st):
    return reject_41_2()


def reject_l0_42_1(st):
    return reject_42_1()


def reject_l0_42_2(st):
    return reject_42_2()


def reject_l0_42_3(st):
    if 1 >= st:
        return True
    return reject_42_3()


def reject_l0_43_1(st):
    return reject_43_1()


def reject_l0_43_2(st):
    return reject_43_2()


def reject_l0_44_1(st):
    return reject_44_1()


def reject_l0_44_2(st):
    return reject_44_2()


def reject_l0_44_3(st):
    if 5 >= st:
        return True
    return reject_44_3()


def reject_l0_45_1(st):
    return reject_45_1()


def reject_l0_45_2(st):
    return reject_45_2()


def reject_l0_46_1(st):
    return reject_46_1()


def reject_l0_46_2(st):
    return reject_46_2()


def reject_l0_46_3(st):
    if 9 >= st:
        return True
    return reject_46_3()


def reject_l0_47_1(st):
    return reject_47_1()


def reject_l0_47_2(st):
    return reject_47_2()


def reject_l0_48_1(st):
    return reject_48_1()


def reject_l0_48_2(st):
    return reject_48_2()


def reject_l0_48_3(st):
    if 0 >= st:
        return True
    return reject_48_3()


def reject_l0_49_1(st):
    return reject_49_1()


def reject_l0_49_2(st):
    return reject_49_2()


def reject_l0_50_1(st):
    return reject_50_1()


def reject_l0_50_2(st):
    return reject_50_2()


def reject_l0_50_3(st):
    if 4 >= st:
        return True
    return reject_50_3()


def reject_l0_51_1(st):
    return reject_51_1()


def reject_l0_51_2(st):
    return reject_51_2()


def reject_l0_52_1(st):
    return reject_52_1()


def reject_l0_52_2(st):
    return reject_52_2()


def reject_l0_52_3(st):
    if 8 >= st:
        return True
    return reject_52_3()


def reject_l0_53_1(st):
    return reject_53_1()


def reject_l0_53_2(st):
    return reject_53_2()


def reject_l0_54_1(st):
    return reject_54_1()


def reject_l0_54_2(st):
    return reject_54_2()


def reject_l0_54_3(st):
    if 12 >= st:
        return True
    return reject_54_3()


def reject_l0_55_1(st):
    return reject_55_1()


def reject_l0_55_2(st):
    return reject_55_2()


def reject_l0_56_1(st):
    return reject_56_1()


def reject_l0_56_2(st):
    return reject_56_2()


def reject_l0_57_1(st):
    return reject_57_1()


def reject_l0_57_2(st):
    return reject_57_2()


def reject_l0_57_3(st):
    if 0 >= st:
        return True
    return reject_57_3()


def reject_l0_58_1(st):
    return reject_58_1()


def reject_l0_58_2(st):
    return reject_58_2()


def reject_l0_59_1(st):
    return reject_59_1()


def reject_l0_59_2(st):
    return reject_59_2()


def reject_l0_59_3(st):
    if 4 >= st:
        return True
    return reject_59_3()


def reject_l0_60_1(st):
    return reject_60_1()


def reject_l0_60_2(st):
    return reject_60_2()


def reject_l0_61_1(st):
    return reject_61_1()


def reject_l0_61_2(st):
    return reject_61_2()


def reject_l0_61_3(st):
    if 8 >= st:
        return True
    return reject_61_3()


def reject_l0_62_1(st):
    return reject_62_1()


def reject_l0_62_2(st):
    return reject_62_2()


def reject_l0_63_1(st):
    return reject_63_1()


def reject_l0_63_2(st):
    return reject_63_2()


def reject_l0_63_3(st):
    if 12 >= st:
        return True
    return reject_63_3()


REJECT_WISH_L0 = {
    (Entities.Grass, (0, 0)): reject_l0_0_1,
    (Entities.Bush, (0, 0)): reject_l0_0_2,
    (Entities.Carrot, (0, 0)): reject_l0_always,
    (Entities.Grass, (0, 1)): reject_l0_1_1,
    (Entities.Bush, (0, 1)): reject_l0_1_2,
    (Entities.Carrot, (0, 1)): reject_l0_1_3,
    (Entities.Grass, (0, 2)): reject_l0_2_1,
    (Entities.Bush, (0, 2)): reject_l0_2_2,
    (Entities.Carrot, (0, 2)): reject_l0_always,
    (Entities.Grass, (0, 3)): reject_l0_3_1,
    (Entities.Bush, (0, 3)): reject_l0_3_2,
    (Entities.Carrot, (0, 3)): reject_l0_3_3,
    (Entities.Grass, (0, 4)): reject_l0_4_1,
    (Entities.Bush, (0, 4)): reject_l0_4_2,
    (Entities.Carrot, (0, 4)): reject_l0_always,
    (Entities.Grass, (0, 5)): reject_l0_5_1,
    (Entities.Bush, (0, 5)): reject_l0_5_2,
    (Entities.Carrot, (0, 5)): reject_l0_5_3,
    (Entities.Grass, (0, 6)): reject_l0_6_1,
    (Entities.Bush, (0, 6)): reject_l0_6_2,
    (Entities.Carrot, (0, 6)): reject_l0_always,
    (Entities.Grass, (0, 7)): reject_l0_7_1,
    (Entities.Bush, (0, 7)): reject_l0_7_2,
    (Entities.Carrot, (0, 7)): reject_l0_7_3,
    (Entities.Grass, (1, 0)): reject_l0_8_1,
    (Entities.Bush, (1, 0)): reject_l0_8_2,
    (Entities.Carrot, (1, 0)): reject_l0_8_3,
    (Entities.Grass, (1, 1)): reject_l0_9_1,
    (Entities.Bush, (1, 1)): reject_l0_9_2,
    (Entities.Carrot, (1, 1)): reject_l0_always,
    (Entities.Grass, (1, 2)): reject_l0_10_1,
    (Entities.Bush, (1, 2)): reject_l0_10_2,
    (Entities.Carrot, (1, 2)): reject_l0_10_3,
    (Entities.Grass, (1, 3)): reject_l0_11_1,
    (Entities.Bush, (1, 3)): reject_l0_11_2,
    (Entities.Carrot, (1, 3)): reject_l0_always,
    (Entities.Grass, (1, 4)): reject_l0_12_1,
    (Entities.Bush, (1, 4)): reject_l0_12_2,
    (Entities.Carrot, (1, 4)): reject_l0_12_3,
    (Entities.Grass, (1, 5)): reject_l0_13_1,
    (Entities.Bush, (1, 5)): reject_l0_13_2,
    (Entities.Carrot, (1, 5)): reject_l0_always,
    (Entities.Grass, (1, 6)): reject_l0_14_1,
    (Entities.Bush, (1, 6)): reject_l0_14_2,
    (Entities.Carrot, (1, 6)): reject_l0_14_3,
    (Entities.Grass, (1, 7)): reject_l0_15_1,
    (Entities.Bush, (1, 7)): reject_l0_15_2,
    (Entities.Carrot, (1, 7)): reject_l0_always,
    (Entities.Grass, (2, 0)): reject_l0_16_1,
    (Entities.Bush, (2, 0)): reject_l0_16_2,
    (Entities.Carrot, (2, 0)): reject_l0_16_3,
    (Entities.Grass, (2, 1)): reject_l0_17_1,
    (Entities.Bush, (2, 1)): reject_l0_17_2,
    (Entities.Carrot, (2, 1)): reject_l0_always,
    (Entities.Grass, (2, 2)): reject_l0_18_1,
    (Entities.Bush, (2, 2)): reject_l0_18_2,
    (Entities.Carrot, (2, 2)): reject_l0_18_3,
    (Entities.Grass, (2, 3)): reject_l0_19_1,
    (Entities.Bush, (2, 3)): reject_l0_19_2,
    (Entities.Carrot, (2, 3)): reject_l0_always,
    (Entities.Grass, (2, 4)): reject_l0_20_1,
    (Entities.Bush, (2, 4)): reject_l0_20_2,
    (Entities.Carrot, (2, 4)): reject_l0_20_3,
    (Entities.Grass, (2, 5)): reject_l0_21_1,
    (Entities.Bush, (2, 5)): reject_l0_21_2,
    (Entities.Carrot, (2, 5)): reject_l0_always,
    (Entities.Grass, (2, 6)): reject_l0_22_1,
    (Entities.Bush, (2, 6)): reject_l0_22_2,
    (Entities.Carrot, (2, 6)): reject_l0_22_3,
    (Entities.Grass, (2, 7)): reject_l0_23_1,
    (Entities.Bush, (2, 7)): reject_l0_23_2,
    (Entities.Carrot, (2, 7)): reject_l0_always,
    (Entities.Grass, (3, 0)): reject_l0_24_1,
    (Entities.Bush, (3, 0)): reject_l0_24_2,
    (Entities.Carrot, (3, 0)): reject_l0_always,
    (Entities.Grass, (3, 1)): reject_l0_25_1,
    (Entities.Bush, (3, 1)): reject_l0_25_2,
    (Entities.Carrot, (3, 1)): reject_l0_25_3,
    (Entities.Grass, (3, 2)): reject_l0_26_1,
    (Entities.Bush, (3, 2)): reject_l0_26_2,
    (Entities.Carrot, (3, 2)): reject_l0_always,
    (Entities.Grass, (3, 3)): reject_l0_27_1,
    (Entities.Bush, (3, 3)): reject_l0_27_2,
    (Entities.Carrot, (3, 3)): reject_l0_27_3,
    (Entities.Grass, (3, 4)): reject_l0_28_1,
    (Entities.Bush, (3, 4)): reject_l0_28_2,
    (Entities.Carrot, (3, 4)): reject_l0_always,
    (Entities.Grass, (3, 5)): reject_l0_29_1,
    (Entities.Bush, (3, 5)): reject_l0_29_2,
    (Entities.Carrot, (3, 5)): reject_l0_29_3,
    (Entities.Grass, (3, 6)): reject_l0_30_1,
    (Entities.Bush, (3, 6)): reject_l0_30_2,
    (Entities.Carrot, (3, 6)): reject_l0_always,
    (Entities.Grass, (3, 7)): reject_l0_31_1,
    (Entities.Bush, (3, 7)): reject_l0_31_2,
    (Entities.Carrot, (3, 7)): reject_l0_31_3,
    (Entities.Grass, (4, 0)): reject_l0_32_1,
    (Entities.Bush, (4, 0)): reject_l0_32_2,
    (Entities.Carrot, (4, 0)): reject_l0_always,
    (Entities.Grass, (4, 1)): reject_l0_33_1,
    (Entities.Bush, (4, 1)): reject_l0_33_2,
    (Entities.Carrot, (4, 1)): reject_l0_33_3,
    (Entities.Grass, (4, 2)): reject_l0_34_1,
    (Entities.Bush, (4, 2)): reject_l0_34_2,
    (Entities.Carrot, (4, 2)): reject_l0_always,
    (Entities.Grass, (4, 3)): reject_l0_35_1,
    (Entities.Bush, (4, 3)): reject_l0_35_2,
    (Entities.Carrot, (4, 3)): reject_l0_35_3,
    (Entities.Grass, (4, 4)): reject_l0_36_1,
    (Entities.Bush, (4, 4)): reject_l0_36_2,
    (Entities.Carrot, (4, 4)): reject_l0_always,
    (Entities.Grass, (4, 5)): reject_l0_37_1,
    (Entities.Bush, (4, 5)): reject_l0_37_2,
    (Entities.Carrot, (4, 5)): reject_l0_37_3,
    (Entities.Grass, (4, 6)): reject_l0_38_1,
    (Entities.Bush, (4, 6)): reject_l0_38_2,
    (Entities.Carrot, (4, 6)): reject_l0_always,
    (Entities.Grass, (4, 7)): reject_l0_39_1,
    (Entities.Bush, (4, 7)): reject_l0_39_2,
    (Entities.Carrot, (4, 7)): reject_l0_39_3,
    (Entities.Grass, (5, 0)): reject_l0_40_1,
    (Entities.Bush, (5, 0)): reject_l0_40_2,
    (Entities.Carrot, (5, 0)): reject_l0_40_3,
    (Entities.Grass, (5, 1)): reject_l0_41_1,
    (Entities.Bush, (5, 1)): reject_l0_41_2,
    (Entities.Carrot, (5, 1)): reject_l0_always,
    (Entities.Grass, (5, 2)): reject_l0_42_1,
    (Entities.Bush, (5, 2)): reject_l0_42_2,
    (Entities.Carrot, (5, 2)): reject_l0_42_3,
    (Entities.Grass, (5, 3)): reject_l0_43_1,
    (Entities.Bush, (5, 3)): reject_l0_43_2,
    (Entities.Carrot, (5, 3)): reject_l0_always,
    (Entities.Grass, (5, 4)): reject_l0_44_1,
    (Entities.Bush, (5, 4)): reject_l0_44_2,
    (Entities.Carrot, (5, 4)): reject_l0_44_3,
    (Entities.Grass, (5, 5)): reject_l0_45_1,
    (Entities.Bush, (5, 5)): reject_l0_45_2,
    (Entities.Carrot, (5, 5)): reject_l0_always,
    (Entities.Grass, (5, 6)): reject_l0_46_1,
    (Entities.Bush, (5, 6)): reject_l0_46_2,
    (Entities.Carrot, (5, 6)): reject_l0_46_3,
    (Entities.Grass, (5, 7)): reject_l0_47_1,
    (Entities.Bush, (5, 7)): reject_l0_47_2,
    (Entities.Carrot, (5, 7)): reject_l0_always,
    (Entities.Grass, (6, 0)): reject_l0_48_1,
    (Entities.Bush, (6, 0)): reject_l0_48_2,
    (Entities.Carrot, (6, 0)): reject_l0_48_3,
    (Entities.Grass, (6, 1)): reject_l0_49_1,
    (Entities.Bush, (6, 1)): reject_l0_49_2,
    (Entities.Carrot, (6, 1)): reject_l0_always,
    (Entities.Grass, (6, 2)): reject_l0_50_1,
    (Entities.Bush, (6, 2)): reject_l0_50_2,
    (Entities.Carrot, (6, 2)): reject_l0_50_3,
    (Entities.Grass, (6, 3)): reject_l0_51_1,
    (Entities.Bush, (6, 3)): reject_l0_51_2,
    (Entities.Carrot, (6, 3)): reject_l0_always,
    (Entities.Grass, (6, 4)): reject_l0_52_1,
    (Entities.Bush, (6, 4)): reject_l0_52_2,
    (Entities.Carrot, (6, 4)): reject_l0_52_3,
    (Entities.Grass, (6, 5)): reject_l0_53_1,
    (Entities.Bush, (6, 5)): reject_l0_53_2,
    (Entities.Carrot, (6, 5)): reject_l0_always,
    (Entities.Grass, (6, 6)): reject_l0_54_1,
    (Entities.Bush, (6, 6)): reject_l0_54_2,
    (Entities.Carrot, (6, 6)): reject_l0_54_3,
    (Entities.Grass, (6, 7)): reject_l0_55_1,
    (Entities.Bush, (6, 7)): reject_l0_55_2,
    (Entities.Carrot, (6, 7)): reject_l0_always,
    (Entities.Grass, (7, 0)): reject_l0_56_1,
    (Entities.Bush, (7, 0)): reject_l0_56_2,
    (Entities.Carrot, (7, 0)): reject_l0_always,
    (Entities.Grass, (7, 1)): reject_l0_57_1,
    (Entities.Bush, (7, 1)): reject_l0_57_2,
    (Entities.Carrot, (7, 1)): reject_l0_57_3,
    (Entities.Grass, (7, 2)): reject_l0_58_1,
    (Entities.Bush, (7, 2)): reject_l0_58_2,
    (Entities.Carrot, (7, 2)): reject_l0_always,
    (Entities.Grass, (7, 3)): reject_l0_59_1,
    (Entities.Bush, (7, 3)): reject_l0_59_2,
    (Entities.Carrot, (7, 3)): reject_l0_59_3,
    (Entities.Grass, (7, 4)): reject_l0_60_1,
    (Entities.Bush, (7, 4)): reject_l0_60_2,
    (Entities.Carrot, (7, 4)): reject_l0_always,
    (Entities.Grass, (7, 5)): reject_l0_61_1,
    (Entities.Bush, (7, 5)): reject_l0_61_2,
    (Entities.Carrot, (7, 5)): reject_l0_61_3,
    (Entities.Grass, (7, 6)): reject_l0_62_1,
    (Entities.Bush, (7, 6)): reject_l0_62_2,
    (Entities.Carrot, (7, 6)): reject_l0_always,
    (Entities.Grass, (7, 7)): reject_l0_63_1,
    (Entities.Bush, (7, 7)): reject_l0_63_2,
    (Entities.Carrot, (7, 7)): reject_l0_63_3,
}


wish_0 = False
blocked_0_1 = False
blocked_0_2 = False
bush_0 = False
growing_0 = False
blocked_1_1 = False
blocked_1_2 = False
blocked_1_3 = False
dirty_1 = False
not_1_1 = False
not_1_2 = True
not_1_3 = True
soil_1 = False
wish_2 = False
blocked_2_1 = False
blocked_2_2 = False
bush_2 = False
growing_2 = False
blocked_3_1 = False
blocked_3_2 = False
blocked_3_3 = False
dirty_3 = False
not_3_1 = False
not_3_2 = True
not_3_3 = True
soil_3 = False
wish_4 = False
blocked_4_1 = False
blocked_4_2 = False
bush_4 = False
growing_4 = False
blocked_5_1 = False
blocked_5_2 = False
blocked_5_3 = False
dirty_5 = False
not_5_1 = False
not_5_2 = True
not_5_3 = True
soil_5 = False
wish_6 = False
blocked_6_1 = False
blocked_6_2 = False
bush_6 = False
growing_6 = False
blocked_7_1 = False
blocked_7_2 = False
blocked_7_3 = False
dirty_7 = False
not_7_1 = False
not_7_2 = True
not_7_3 = True
soil_7 = False
blocked_8_1 = False
blocked_8_2 = False
blocked_8_3 = False
dirty_8 = False
not_8_1 = False
not_8_2 = True
not_8_3 = True
soil_8 = False
wish_9 = False
blocked_9_1 = False
blocked_9_2 = False
bush_9 = False
growing_9 = False
wet_due_9 = False
blocked_10_1 = False
blocked_10_2 = False
blocked_10_3 = False
dirty_10 = False
not_10_1 = False
not_10_2 = True
not_10_3 = True
soil_10 = False
wish_11 = False
blocked_11_1 = False
blocked_11_2 = False
bush_11 = False
growing_11 = False
wet_due_11 = False
blocked_12_1 = False
blocked_12_2 = False
blocked_12_3 = False
dirty_12 = False
not_12_1 = False
not_12_2 = True
not_12_3 = True
soil_12 = False
wish_13 = False
blocked_13_1 = False
blocked_13_2 = False
bush_13 = False
growing_13 = False
wet_due_13 = False
blocked_14_1 = False
blocked_14_2 = False
blocked_14_3 = False
dirty_14 = False
not_14_1 = False
not_14_2 = True
not_14_3 = True
soil_14 = False
wish_15 = False
blocked_15_1 = False
blocked_15_2 = False
bush_15 = False
growing_15 = False
wet_due_15 = False
blocked_16_1 = False
blocked_16_2 = False
blocked_16_3 = False
dirty_16 = False
not_16_1 = False
not_16_2 = True
not_16_3 = True
soil_16 = False
wish_17 = False
blocked_17_1 = False
blocked_17_2 = False
bush_17 = False
growing_17 = False
wet_due_17 = False
blocked_18_1 = False
blocked_18_2 = False
blocked_18_3 = False
dirty_18 = False
not_18_1 = False
not_18_2 = True
not_18_3 = True
soil_18 = False
wish_19 = False
blocked_19_1 = False
blocked_19_2 = False
bush_19 = False
growing_19 = False
wet_due_19 = False
blocked_20_1 = False
blocked_20_2 = False
blocked_20_3 = False
dirty_20 = False
not_20_1 = False
not_20_2 = True
not_20_3 = True
soil_20 = False
wish_21 = False
blocked_21_1 = False
blocked_21_2 = False
bush_21 = False
growing_21 = False
wet_due_21 = False
blocked_22_1 = False
blocked_22_2 = False
blocked_22_3 = False
dirty_22 = False
not_22_1 = False
not_22_2 = True
not_22_3 = True
soil_22 = False
wish_23 = False
blocked_23_1 = False
blocked_23_2 = False
bush_23 = False
growing_23 = False
wet_due_23 = False
wish_24 = False
blocked_24_1 = False
blocked_24_2 = False
bush_24 = False
growing_24 = False
wet_due_24 = False
blocked_25_1 = False
blocked_25_2 = False
blocked_25_3 = False
dirty_25 = False
not_25_1 = False
not_25_2 = True
not_25_3 = True
soil_25 = False
wish_26 = False
blocked_26_1 = False
blocked_26_2 = False
bush_26 = False
growing_26 = False
wet_due_26 = False
blocked_27_1 = False
blocked_27_2 = False
blocked_27_3 = False
dirty_27 = False
not_27_1 = False
not_27_2 = True
not_27_3 = True
soil_27 = False
wish_28 = False
blocked_28_1 = False
blocked_28_2 = False
bush_28 = False
growing_28 = False
wet_due_28 = False
blocked_29_1 = False
blocked_29_2 = False
blocked_29_3 = False
dirty_29 = False
not_29_1 = False
not_29_2 = True
not_29_3 = True
soil_29 = False
wish_30 = False
blocked_30_1 = False
blocked_30_2 = False
bush_30 = False
growing_30 = False
wet_due_30 = False
blocked_31_1 = False
blocked_31_2 = False
blocked_31_3 = False
dirty_31 = False
not_31_1 = False
not_31_2 = True
not_31_3 = True
soil_31 = False
wish_32 = False
blocked_32_1 = False
blocked_32_2 = False
bush_32 = False
growing_32 = False
wet_due_32 = False
blocked_33_1 = False
blocked_33_2 = False
blocked_33_3 = False
dirty_33 = False
not_33_1 = False
not_33_2 = True
not_33_3 = True
soil_33 = False
wish_34 = False
blocked_34_1 = False
blocked_34_2 = False
bush_34 = False
growing_34 = False
wet_due_34 = False
blocked_35_1 = False
blocked_35_2 = False
blocked_35_3 = False
dirty_35 = False
not_35_1 = False
not_35_2 = True
not_35_3 = True
soil_35 = False
wish_36 = False
blocked_36_1 = False
blocked_36_2 = False
bush_36 = False
growing_36 = False
wet_due_36 = False
blocked_37_1 = False
blocked_37_2 = False
blocked_37_3 = False
dirty_37 = False
not_37_1 = False
not_37_2 = True
not_37_3 = True
soil_37 = False
wish_38 = False
blocked_38_1 = False
blocked_38_2 = False
bush_38 = False
growing_38 = False
wet_due_38 = False
blocked_39_1 = False
blocked_39_2 = False
blocked_39_3 = False
dirty_39 = False
not_39_1 = False
not_39_2 = True
not_39_3 = True
soil_39 = False
blocked_40_1 = False
blocked_40_2 = False
blocked_40_3 = False
dirty_40 = False
not_40_1 = False
not_40_2 = True
not_40_3 = True
soil_40 = False
wish_41 = False
blocked_41_1 = False
blocked_41_2 = False
bush_41 = False
growing_41 = False
wet_due_41 = False
blocked_42_1 = False
blocked_42_2 = False
blocked_42_3 = False
dirty_42 = False
not_42_1 = False
not_42_2 = True
not_42_3 = True
soil_42 = False
wish_43 = False
blocked_43_1 = False
blocked_43_2 = False
bush_43 = False
growing_43 = False
wet_due_43 = False
blocked_44_1 = False
blocked_44_2 = False
blocked_44_3 = False
dirty_44 = False
not_44_1 = False
not_44_2 = True
not_44_3 = True
soil_44 = False
wish_45 = False
blocked_45_1 = False
blocked_45_2 = False
bush_45 = False
growing_45 = False
wet_due_45 = False
blocked_46_1 = False
blocked_46_2 = False
blocked_46_3 = False
dirty_46 = False
not_46_1 = False
not_46_2 = True
not_46_3 = True
soil_46 = False
wish_47 = False
blocked_47_1 = False
blocked_47_2 = False
bush_47 = False
growing_47 = False
wet_due_47 = False
blocked_48_1 = False
blocked_48_2 = False
blocked_48_3 = False
dirty_48 = False
not_48_1 = False
not_48_2 = True
not_48_3 = True
soil_48 = False
wish_49 = False
blocked_49_1 = False
blocked_49_2 = False
bush_49 = False
growing_49 = False
wet_due_49 = False
blocked_50_1 = False
blocked_50_2 = False
blocked_50_3 = False
dirty_50 = False
not_50_1 = False
not_50_2 = True
not_50_3 = True
soil_50 = False
wish_51 = False
blocked_51_1 = False
blocked_51_2 = False
bush_51 = False
growing_51 = False
wet_due_51 = False
blocked_52_1 = False
blocked_52_2 = False
blocked_52_3 = False
dirty_52 = False
not_52_1 = False
not_52_2 = True
not_52_3 = True
soil_52 = False
wish_53 = False
blocked_53_1 = False
blocked_53_2 = False
bush_53 = False
growing_53 = False
wet_due_53 = False
blocked_54_1 = False
blocked_54_2 = False
blocked_54_3 = False
dirty_54 = False
not_54_1 = False
not_54_2 = True
not_54_3 = True
soil_54 = False
wish_55 = False
blocked_55_1 = False
blocked_55_2 = False
bush_55 = False
growing_55 = False
wet_due_55 = False
wish_56 = False
blocked_56_1 = False
blocked_56_2 = False
bush_56 = False
growing_56 = False
blocked_57_1 = False
blocked_57_2 = False
blocked_57_3 = False
dirty_57 = False
not_57_1 = False
not_57_2 = True
not_57_3 = True
soil_57 = False
wish_58 = False
blocked_58_1 = False
blocked_58_2 = False
bush_58 = False
growing_58 = False
blocked_59_1 = False
blocked_59_2 = False
blocked_59_3 = False
dirty_59 = False
not_59_1 = False
not_59_2 = True
not_59_3 = True
soil_59 = False
wish_60 = False
blocked_60_1 = False
blocked_60_2 = False
bush_60 = False
growing_60 = False
blocked_61_1 = False
blocked_61_2 = False
blocked_61_3 = False
dirty_61 = False
not_61_1 = False
not_61_2 = True
not_61_3 = True
soil_61 = False
wish_62 = False
blocked_62_1 = False
blocked_62_2 = False
bush_62 = False
growing_62 = False
blocked_63_1 = False
blocked_63_2 = False
blocked_63_3 = False
dirty_63 = False
not_63_1 = False
not_63_2 = True
not_63_3 = True
soil_63 = False


if __name__ == "__main__":
    lb_wood_single()
