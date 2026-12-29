from __builtins__ import *
# 完整轮时间：2:28.168（2026-12-23 v11 Rust 自适应随机 49 轮均值；C# 4/4 胜 -2.098s；待实机）。
# 生成自：leaderboard/research/lb_dynamite_single/dynamite_single_gen.py
# 生成配置：leaderboard/research/lb_dynamite_single/lb_dynamite_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

def lb_dynamite_single():
    global depth
    global rem_m
    global rm_val
    global rem_safe
    global all_safe
    global board_done
    global cur
    global active
    global R8
    global STEP_FNS
    global MS_FNS
    global MM_FNS
    global CLR_FNS
    global SUB_FNS
    global GU_FNS
    global EX_FNS
    global CLUE_FNS
    global RS_FNS
    global ST_FNS
    global AV_FNS
    global NEAR_TAB
    global OP_FNS
    dec55 = [None]
    for _ in range(55):
        dec55.append((dec55[-1], 0))
    dec8 = [None]
    for k in range(8):
        dec8.append((dec8[-1], k))
    R8 = dec8[8]
    dec9 = [None]
    for k in range(9):
        dec9.append((dec9[-1], k))
    R9 = dec9[9]
    d8 = (
        (0, 1, 2, 3, 4, 3, 2, 1),
        (1, 0, 1, 2, 3, 4, 3, 2),
        (2, 1, 0, 1, 2, 3, 4, 3),
        (3, 2, 1, 0, 1, 2, 3, 4),
        (4, 3, 2, 1, 0, 1, 2, 3),
        (3, 4, 3, 2, 1, 0, 1, 2),
        (2, 3, 4, 3, 2, 1, 0, 1),
        (1, 2, 3, 4, 3, 2, 1, 0),
    )
    cx_tab = (
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
    )
    cy_tab = (
        0, 0, 0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1, 1, 1,
        2, 2, 2, 2, 2, 2, 2, 2,
        3, 3, 3, 3, 3, 3, 3, 3,
        4, 4, 4, 4, 4, 4, 4, 4,
        5, 5, 5, 5, 5, 5, 5, 5,
        6, 6, 6, 6, 6, 6, 6, 6,
        7, 7, 7, 7, 7, 7, 7, 7,
    )
    NEAR_TAB = (
        (1, 8, 9), (0, 2, 8, 9, 10), (1, 3, 9, 10, 11), (2, 4, 10, 11, 12), (3, 5, 11, 12, 13), (4, 6, 12, 13, 14), (5, 7, 13, 14, 15), (6, 14, 15),
        (0, 1, 9, 16, 17), (0, 1, 2, 8, 10, 16, 17, 18), (1, 2, 3, 9, 11, 17, 18, 19), (2, 3, 4, 10, 12, 18, 19, 20), (3, 4, 5, 11, 13, 19, 20, 21), (4, 5, 6, 12, 14, 20, 21, 22), (5, 6, 7, 13, 15, 21, 22, 23), (6, 7, 14, 22, 23),
        (8, 9, 17, 24, 25), (8, 9, 10, 16, 18, 24, 25, 26), (9, 10, 11, 17, 19, 25, 26, 27), (10, 11, 12, 18, 20, 26, 27, 28), (11, 12, 13, 19, 21, 27, 28, 29), (12, 13, 14, 20, 22, 28, 29, 30), (13, 14, 15, 21, 23, 29, 30, 31), (14, 15, 22, 30, 31),
        (16, 17, 25, 32, 33), (16, 17, 18, 24, 26, 32, 33, 34), (17, 18, 19, 25, 27, 33, 34, 35), (18, 19, 20, 26, 28, 34, 35, 36), (19, 20, 21, 27, 29, 35, 36, 37), (20, 21, 22, 28, 30, 36, 37, 38), (21, 22, 23, 29, 31, 37, 38, 39), (22, 23, 30, 38, 39),
        (24, 25, 33, 40, 41), (24, 25, 26, 32, 34, 40, 41, 42), (25, 26, 27, 33, 35, 41, 42, 43), (26, 27, 28, 34, 36, 42, 43, 44), (27, 28, 29, 35, 37, 43, 44, 45), (28, 29, 30, 36, 38, 44, 45, 46), (29, 30, 31, 37, 39, 45, 46, 47), (30, 31, 38, 46, 47),
        (32, 33, 41, 48, 49), (32, 33, 34, 40, 42, 48, 49, 50), (33, 34, 35, 41, 43, 49, 50, 51), (34, 35, 36, 42, 44, 50, 51, 52), (35, 36, 37, 43, 45, 51, 52, 53), (36, 37, 38, 44, 46, 52, 53, 54), (37, 38, 39, 45, 47, 53, 54, 55), (38, 39, 46, 54, 55),
        (40, 41, 49, 56, 57), (40, 41, 42, 48, 50, 56, 57, 58), (41, 42, 43, 49, 51, 57, 58, 59), (42, 43, 44, 50, 52, 58, 59, 60), (43, 44, 45, 51, 53, 59, 60, 61), (44, 45, 46, 52, 54, 60, 61, 62), (45, 46, 47, 53, 55, 61, 62, 63), (46, 47, 54, 62, 63),
        (48, 49, 57), (48, 49, 50, 56, 58), (49, 50, 51, 57, 59), (50, 51, 52, 58, 60), (51, 52, 53, 59, 61), (52, 53, 54, 60, 62), (53, 54, 55, 61, 63), (54, 55, 62),
    )
    p_fns = (
        (fm_0_0, fm_0_1, fm_0_2, fm_0_3, fm_0_4, fm_0_5, fm_0_6, fm_0_7),
        (fm_1_0, fm_1_1, fm_1_2, fm_1_3, fm_1_4, fm_1_5, fm_1_6, fm_1_7),
        (fm_2_0, fm_2_1, fm_2_2, fm_2_3, fm_2_4, fm_2_5, fm_2_6, fm_2_7),
        (fm_3_0, fm_3_1, fm_3_2, fm_3_3, fm_3_4, fm_3_5, fm_3_6, fm_3_7),
        (fm_4_0, fm_4_1, fm_4_2, fm_4_3, fm_4_4, fm_4_5, fm_4_6, fm_4_7),
        (fm_5_0, fm_5_1, fm_5_2, fm_5_3, fm_5_4, fm_5_5, fm_5_6, fm_5_7),
        (fm_6_0, fm_6_1, fm_6_2, fm_6_3, fm_6_4, fm_6_5, fm_6_6, fm_6_7),
        (fm_7_0, fm_7_1, fm_7_2, fm_7_3, fm_7_4, fm_7_5, fm_7_6, fm_7_7),
    )
    dive_lo = (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    dive_mid = (1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    dive_hi = (1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    tail9_dirs = (East, North, West, West, South, South, East, East)
    STEP_FNS = (step_0, step_1, step_2, step_3, step_4, step_5, step_6, step_7, step_8, step_9, step_10, step_11, step_12, step_13, step_14, step_15, step_16, step_17, step_18, step_19, step_20, step_21, step_22, step_23, step_24, step_25, step_26, step_27, step_28, step_29, step_30, step_31, step_32, step_33, step_34, step_35, step_36, step_37, step_38, step_39, step_40, step_41, step_42, step_43, step_44, step_45, step_46, step_47, step_48, step_49, step_50, step_51, step_52, step_53, step_54, step_55, step_56, step_57, step_58, step_59, step_60, step_61, step_62, step_63)
    MS_FNS = (ms_0, ms_1, ms_2, ms_3, ms_4, ms_5, ms_6, ms_7, ms_8, ms_9, ms_10, ms_11, ms_12, ms_13, ms_14, ms_15, ms_16, ms_17, ms_18, ms_19, ms_20, ms_21, ms_22, ms_23, ms_24, ms_25, ms_26, ms_27, ms_28, ms_29, ms_30, ms_31, ms_32, ms_33, ms_34, ms_35, ms_36, ms_37, ms_38, ms_39, ms_40, ms_41, ms_42, ms_43, ms_44, ms_45, ms_46, ms_47, ms_48, ms_49, ms_50, ms_51, ms_52, ms_53, ms_54, ms_55, ms_56, ms_57, ms_58, ms_59, ms_60, ms_61, ms_62, ms_63)
    MM_FNS = (mm_0, mm_1, mm_2, mm_3, mm_4, mm_5, mm_6, mm_7, mm_8, mm_9, mm_10, mm_11, mm_12, mm_13, mm_14, mm_15, mm_16, mm_17, mm_18, mm_19, mm_20, mm_21, mm_22, mm_23, mm_24, mm_25, mm_26, mm_27, mm_28, mm_29, mm_30, mm_31, mm_32, mm_33, mm_34, mm_35, mm_36, mm_37, mm_38, mm_39, mm_40, mm_41, mm_42, mm_43, mm_44, mm_45, mm_46, mm_47, mm_48, mm_49, mm_50, mm_51, mm_52, mm_53, mm_54, mm_55, mm_56, mm_57, mm_58, mm_59, mm_60, mm_61, mm_62, mm_63)
    CLR_FNS = (clr_0, clr_1, clr_2, clr_3, clr_4, clr_5, clr_6, clr_7, clr_8, clr_9, clr_10, clr_11, clr_12, clr_13, clr_14, clr_15, clr_16, clr_17, clr_18, clr_19, clr_20, clr_21, clr_22, clr_23, clr_24, clr_25, clr_26, clr_27, clr_28, clr_29, clr_30, clr_31, clr_32, clr_33, clr_34, clr_35, clr_36, clr_37, clr_38, clr_39, clr_40, clr_41, clr_42, clr_43, clr_44, clr_45, clr_46, clr_47, clr_48, clr_49, clr_50, clr_51, clr_52, clr_53, clr_54, clr_55, clr_56, clr_57, clr_58, clr_59, clr_60, clr_61, clr_62, clr_63)
    SUB_FNS = (sub_0, sub_1, sub_2, sub_3, sub_4, sub_5, sub_6, sub_7, sub_8, sub_9, sub_10, sub_11, sub_12, sub_13, sub_14, sub_15, sub_16, sub_17, sub_18, sub_19, sub_20, sub_21, sub_22, sub_23, sub_24, sub_25, sub_26, sub_27, sub_28, sub_29, sub_30, sub_31, sub_32, sub_33, sub_34, sub_35, sub_36, sub_37, sub_38, sub_39, sub_40, sub_41, sub_42, sub_43, sub_44, sub_45, sub_46, sub_47, sub_48, sub_49, sub_50, sub_51, sub_52, sub_53, sub_54, sub_55, sub_56, sub_57, sub_58, sub_59, sub_60, sub_61, sub_62, sub_63)
    GU_FNS = (gu_0, gu_1, gu_2, gu_3, gu_4, gu_5, gu_6, gu_7, gu_8, gu_9, gu_10, gu_11, gu_12, gu_13, gu_14, gu_15, gu_16, gu_17, gu_18, gu_19, gu_20, gu_21, gu_22, gu_23, gu_24, gu_25, gu_26, gu_27, gu_28, gu_29, gu_30, gu_31, gu_32, gu_33, gu_34, gu_35, gu_36, gu_37, gu_38, gu_39, gu_40, gu_41, gu_42, gu_43, gu_44, gu_45, gu_46, gu_47, gu_48, gu_49, gu_50, gu_51, gu_52, gu_53, gu_54, gu_55, gu_56, gu_57, gu_58, gu_59, gu_60, gu_61, gu_62, gu_63)
    EX_FNS = (set_ex_0, set_ex_1, set_ex_2, set_ex_3, set_ex_4, set_ex_5, set_ex_6, set_ex_7, set_ex_8, set_ex_9, set_ex_10, set_ex_11, set_ex_12, set_ex_13, set_ex_14, set_ex_15, set_ex_16, set_ex_17, set_ex_18, set_ex_19, set_ex_20, set_ex_21, set_ex_22, set_ex_23, set_ex_24, set_ex_25, set_ex_26, set_ex_27, set_ex_28, set_ex_29, set_ex_30, set_ex_31, set_ex_32, set_ex_33, set_ex_34, set_ex_35, set_ex_36, set_ex_37, set_ex_38, set_ex_39, set_ex_40, set_ex_41, set_ex_42, set_ex_43, set_ex_44, set_ex_45, set_ex_46, set_ex_47, set_ex_48, set_ex_49, set_ex_50, set_ex_51, set_ex_52, set_ex_53, set_ex_54, set_ex_55, set_ex_56, set_ex_57, set_ex_58, set_ex_59, set_ex_60, set_ex_61, set_ex_62, set_ex_63)
    CLUE_FNS = (set_clue_0, set_clue_1, set_clue_2, set_clue_3, set_clue_4, set_clue_5, set_clue_6, set_clue_7, set_clue_8, set_clue_9, set_clue_10, set_clue_11, set_clue_12, set_clue_13, set_clue_14, set_clue_15, set_clue_16, set_clue_17, set_clue_18, set_clue_19, set_clue_20, set_clue_21, set_clue_22, set_clue_23, set_clue_24, set_clue_25, set_clue_26, set_clue_27, set_clue_28, set_clue_29, set_clue_30, set_clue_31, set_clue_32, set_clue_33, set_clue_34, set_clue_35, set_clue_36, set_clue_37, set_clue_38, set_clue_39, set_clue_40, set_clue_41, set_clue_42, set_clue_43, set_clue_44, set_clue_45, set_clue_46, set_clue_47, set_clue_48, set_clue_49, set_clue_50, set_clue_51, set_clue_52, set_clue_53, set_clue_54, set_clue_55, set_clue_56, set_clue_57, set_clue_58, set_clue_59, set_clue_60, set_clue_61, set_clue_62, set_clue_63)
    RS_FNS = (get_rs_0, get_rs_1, get_rs_2, get_rs_3, get_rs_4, get_rs_5, get_rs_6, get_rs_7, get_rs_8, get_rs_9, get_rs_10, get_rs_11, get_rs_12, get_rs_13, get_rs_14, get_rs_15, get_rs_16, get_rs_17, get_rs_18, get_rs_19, get_rs_20, get_rs_21, get_rs_22, get_rs_23, get_rs_24, get_rs_25, get_rs_26, get_rs_27, get_rs_28, get_rs_29, get_rs_30, get_rs_31, get_rs_32, get_rs_33, get_rs_34, get_rs_35, get_rs_36, get_rs_37, get_rs_38, get_rs_39, get_rs_40, get_rs_41, get_rs_42, get_rs_43, get_rs_44, get_rs_45, get_rs_46, get_rs_47, get_rs_48, get_rs_49, get_rs_50, get_rs_51, get_rs_52, get_rs_53, get_rs_54, get_rs_55, get_rs_56, get_rs_57, get_rs_58, get_rs_59, get_rs_60, get_rs_61, get_rs_62, get_rs_63)
    ST_FNS = (get_st_0, get_st_1, get_st_2, get_st_3, get_st_4, get_st_5, get_st_6, get_st_7, get_st_8, get_st_9, get_st_10, get_st_11, get_st_12, get_st_13, get_st_14, get_st_15, get_st_16, get_st_17, get_st_18, get_st_19, get_st_20, get_st_21, get_st_22, get_st_23, get_st_24, get_st_25, get_st_26, get_st_27, get_st_28, get_st_29, get_st_30, get_st_31, get_st_32, get_st_33, get_st_34, get_st_35, get_st_36, get_st_37, get_st_38, get_st_39, get_st_40, get_st_41, get_st_42, get_st_43, get_st_44, get_st_45, get_st_46, get_st_47, get_st_48, get_st_49, get_st_50, get_st_51, get_st_52, get_st_53, get_st_54, get_st_55, get_st_56, get_st_57, get_st_58, get_st_59, get_st_60, get_st_61, get_st_62, get_st_63)
    AV_FNS = (get_av_0, get_av_1, get_av_2, get_av_3, get_av_4, get_av_5, get_av_6, get_av_7, get_av_8, get_av_9, get_av_10, get_av_11, get_av_12, get_av_13, get_av_14, get_av_15, get_av_16, get_av_17, get_av_18, get_av_19, get_av_20, get_av_21, get_av_22, get_av_23, get_av_24, get_av_25, get_av_26, get_av_27, get_av_28, get_av_29, get_av_30, get_av_31, get_av_32, get_av_33, get_av_34, get_av_35, get_av_36, get_av_37, get_av_38, get_av_39, get_av_40, get_av_41, get_av_42, get_av_43, get_av_44, get_av_45, get_av_46, get_av_47, get_av_48, get_av_49, get_av_50, get_av_51, get_av_52, get_av_53, get_av_54, get_av_55, get_av_56, get_av_57, get_av_58, get_av_59, get_av_60, get_av_61, get_av_62, get_av_63)
    OP_FNS = (0, 0, 0, 0, 0, 0, 0, 0, 0, op_9, op_10, op_11, op_12, op_13, op_14, 0, 0, op_17, op_18, op_19, op_20, op_21, op_22, 0, 0, op_25, op_26, op_27, op_28, op_29, op_30, 0, 0, op_33, op_34, op_35, op_36, op_37, op_38, 0, 0, op_41, op_42, op_43, op_44, op_45, op_46, 0, 0, op_49, op_50, op_51, op_52, op_53, op_54, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    ex_a = []
    f_p = []
    mark = []
    for _ in range(64):
        ex_a.append(0)
        f_p.append(0.0)
        mark.append(0)
    tag = 0

    prev_z = 0
    has_board = False

    for cycle in range(512):
        dyn = num_items(Items.Dynamite)
        if dyn >= 100000:
            return
        found = False
        if not has_board or dyn < 20:
            clear()
            move(East)
            move(North)
            cur_x = 1
            cur_y = 1
            for _ in range(20):
                if get_ground_type() == Grounds.Dynamite:
                    found = True
                    break
                if not dig():
                    break
        else:
            cur_x = cx_tab[cur]
            cur_y = cy_tab[cur]
            if not cur_x:
                move(East)
                cur_x = 1
            elif cur_x == 7:
                move(West)
                cur_x = 6
            if not cur_y:
                move(North)
                cur_y = 1
            elif cur_y == 7:
                move(South)
                cur_y = 6
            ref_z = prev_z
            rk = (-ref_z) % 16
            if rk <= 3:
                d_row = dive_lo
            elif rk == 4:
                d_row = dive_mid
            else:
                d_row = dive_hi
            cz = get_pos_z()
            for _ in range(44):
                if get_ground_type() == Grounds.Dynamite:
                    found = True
                    break
                if d_row[ref_z - cz]:
                    use_item(Items.Dynamite)
                    dyn -= 1
                    nz = get_pos_z()
                    if cz - nz >= 5:
                        ref_z = nz + 5
                        rk = (-ref_z) % 16
                        if rk <= 3:
                            d_row = dive_lo
                        elif rk == 4:
                            d_row = dive_mid
                        else:
                            d_row = dive_hi
                    cz = nz
                    continue
                if not dig():
                    break
                cz -= 1
            if not found:
                clear()
                move(East)
                move(North)
                cur_x = 1
                cur_y = 1
                for _ in range(20):
                    if get_ground_type() == Grounds.Dynamite:
                        found = True
                        break
                    if not dig():
                        break
        if not found:
            return

        if dyn >= 97500:
            need = 100000 - num_items(Items.Dynamite)
            if need <= 0:
                return
            if need <= 16:
                dig()
                return
            if need <= 144:
                if cur_x:
                    if cur_x < 7:
                        if cur_y:
                            if cur_y < 7:
                                dig()
                                rem_t = (need - 1) // 16
                                for ti in range(rem_t):
                                    move(tail9_dirs[ti])
                                    dig()
                                return
        else:
            need = 100000 - dyn
        rem_safe = dec55[55]
        if need <= 880:
            rem_safe = dec55[(need + 15) // 16]
        is_tail = need <= 2176

        start_cell = cur_x + cur_y * 8
        depth = get_pos_z()
        prev_z = depth
        has_board = True
        reset_board()
        rem_m = R9
        rm_val = 9
        all_safe = 0
        board_done = 0
        active = []
        OP_FNS[start_cell]()

        for _ in range(256):
            if board_done:
                break
            if is_tail:
                if rm_val <= 6:
                    rem_n = 100000 - num_items(Items.Dynamite)
                    if rem_n <= 0:
                        return
                    if rem_n <= 1296:
                        us = count_surr_av()
                        if 16 * us * us >= rem_n:
                            dig()
                            return

            cx = cx_tab[cur]
            cy = cy_tab[cur]
            dxr = d8[cx]
            dyr = d8[cy]
            nxt, bs = pick_best_safe(dxr, dyr)
            if nxt >= 0:
                p_fns[cx_tab[nxt] - cx][cy_tab[nxt] - cy]()
                if bs >= 10:
                    dig_to_depth()
                    EX_FNS[nxt]()
                cur = nxt
                STEP_FNS[nxt]()
                continue

            if active:
                if run_sub():
                    continue
            na = len(active)

            unks = snap_unk_ex(ex_a)
            unk_n = len(unks)
            if not unk_n:
                break
            act_rm = []
            act_sl = []
            u_lists = []
            for cl in active:
                r_c, s_c = RS_FNS[cl]()
                act_rm.append(r_c)
                act_sl.append(s_c)
                u_lists.append(GU_FNS[cl]())

            guess = -1
            guess_p = 1.0
            facts = []
            if na:
                if rm_val <= 2:
                    if na <= 24:
                        guess, facts, guess_p = solve_few_mines(unks, act_rm, u_lists, rm_val, cur, cx_tab, cy_tab, d8, ex_a, 0.08)
            if not facts:
                if guess < 0:
                    tag += 1
                    tf = tag
                    f_vars = []
                    max_r = 0
                    for ia in range(na):
                        ra = act_rm[ia]
                        if ra > max_r:
                            max_r = ra
                        ratio = ra / (ra + act_sl[ia])
                        for nb in u_lists[ia]:
                            if mark[nb] != tf:
                                mark[nb] = tf
                                f_vars.append(nb)
                                f_p[nb] = ratio
                            elif ratio > f_p[nb]:
                                f_p[nb] = ratio
                    nf_v = len(f_vars)
                    outside = unk_n - nf_v
                    if na:
                        if nf_v <= 11:
                            if not outside or unk_n <= 13:
                                guess, facts, guess_p = endgame_csp(f_vars, outside, unks, mark, tf, act_rm, u_lists, rm_val, cur, cx_tab, cy_tab, d8, ex_a, 0.08, 96)
                    if not facts:
                        if guess < 0:
                            best_p_lo = 1.999
                            best_p_hi = 2.001
                            best_d = 999
                            for c in f_vars:
                                e_c = ex_a[c]
                                rp = f_p[c]
                                p = rp
                                if not e_c:
                                    p += 0.08
                                if p <= best_p_hi:
                                    d = dxr[cx_tab[c]] + dyr[cy_tab[c]]
                                    if not e_c:
                                        d += 4
                                    if p < best_p_lo:
                                        best_p_lo = p - 0.001
                                        best_p_hi = p + 0.001
                                        best_d = d
                                        guess = c
                                        guess_p = rp
                                    elif d < best_d:
                                        best_p_lo = p - 0.001
                                        best_p_hi = p + 0.001
                                        best_d = d
                                        guess = c
                                        guess_p = rp
                            if outside > 0:
                                est_m = rm_val - max_r
                                if est_m < 0:
                                    est_m = 0
                                g_p = est_m / outside
                                if g_p <= best_p_hi:
                                    for c in unks:
                                        if mark[c] != tf:
                                            e_c = ex_a[c]
                                            p = g_p
                                            if not e_c:
                                                p += 0.08
                                            if p <= best_p_hi:
                                                d = dxr[cx_tab[c]] + dyr[cy_tab[c]]
                                                if not e_c:
                                                    d += 4
                                                if p < best_p_lo:
                                                    best_p_lo = p - 0.001
                                                    best_p_hi = p + 0.001
                                                    best_d = d
                                                    guess = c
                                                    guess_p = g_p
                                                elif d < best_d:
                                                    best_p_lo = p - 0.001
                                                    best_p_hi = p + 0.001
                                                    best_d = d
                                                    guess = c
                                                    guess_p = g_p

            if facts:
                for c, cv in facts:
                    if all_safe:
                        break
                    if ST_FNS[c]() > 0:
                        if cv == 1:
                            MS_FNS[c]()
                        else:
                            MM_FNS[c]()
                continue

            if guess < 0:
                dig()
                break

            p_fns[cx_tab[guess] - cx][cy_tab[guess] - cy]()
            cur = guess
            if not ex_a[guess]:
                dig_to_depth()
                EX_FNS[guess]()
            dig()
            number = measure()
            if number == None:
                number = retry_dig()
                if number == None:
                    if get_entity_type() == Entities.Dynamite:
                        for _ in range(300):
                            if get_entity_type() != Entities.Dynamite:
                                break
                    break
            rem_safe, _ = rem_safe
            if not rem_safe:
                break
            MS_FNS[guess]()
            CLR_FNS[guess]()
            if not all_safe:
                recover_open(guess, number)

depth = 0
rem_m = None
rm_val = 9
rem_safe = None
all_safe = 0
board_done = 0
cur = 0
R8 = None
active = []
STEP_FNS = ()
MS_FNS = ()
MM_FNS = ()
CLR_FNS = ()
SUB_FNS = ()
GU_FNS = ()
EX_FNS = ()
CLUE_FNS = ()
RS_FNS = ()
ST_FNS = ()
AV_FNS = ()
NEAR_TAB = ()
OP_FNS = ()
st0 = 1
st1 = 1
st2 = 1
st3 = 1
st4 = 1
st5 = 1
st6 = 1
st7 = 1
st8 = 1
st9 = 1
st10 = 1
st11 = 1
st12 = 1
st13 = 1
st14 = 1
st15 = 1
st16 = 1
st17 = 1
st18 = 1
st19 = 1
st20 = 1
st21 = 1
st22 = 1
st23 = 1
st24 = 1
st25 = 1
st26 = 1
st27 = 1
st28 = 1
st29 = 1
st30 = 1
st31 = 1
st32 = 1
st33 = 1
st34 = 1
st35 = 1
st36 = 1
st37 = 1
st38 = 1
st39 = 1
st40 = 1
st41 = 1
st42 = 1
st43 = 1
st44 = 1
st45 = 1
st46 = 1
st47 = 1
st48 = 1
st49 = 1
st50 = 1
st51 = 1
st52 = 1
st53 = 1
st54 = 1
st55 = 1
st56 = 1
st57 = 1
st58 = 1
st59 = 1
st60 = 1
st61 = 1
st62 = 1
st63 = 1
un0 = 1
un1 = 1
un2 = 1
un3 = 1
un4 = 1
un5 = 1
un6 = 1
un7 = 1
un8 = 1
un9 = 1
un10 = 1
un11 = 1
un12 = 1
un13 = 1
un14 = 1
un15 = 1
un16 = 1
un17 = 1
un18 = 1
un19 = 1
un20 = 1
un21 = 1
un22 = 1
un23 = 1
un24 = 1
un25 = 1
un26 = 1
un27 = 1
un28 = 1
un29 = 1
un30 = 1
un31 = 1
un32 = 1
un33 = 1
un34 = 1
un35 = 1
un36 = 1
un37 = 1
un38 = 1
un39 = 1
un40 = 1
un41 = 1
un42 = 1
un43 = 1
un44 = 1
un45 = 1
un46 = 1
un47 = 1
un48 = 1
un49 = 1
un50 = 1
un51 = 1
un52 = 1
un53 = 1
un54 = 1
un55 = 1
un56 = 1
un57 = 1
un58 = 1
un59 = 1
un60 = 1
un61 = 1
un62 = 1
un63 = 1
sf0 = 0
sf1 = 0
sf2 = 0
sf3 = 0
sf4 = 0
sf5 = 0
sf6 = 0
sf7 = 0
sf8 = 0
sf9 = 0
sf10 = 0
sf11 = 0
sf12 = 0
sf13 = 0
sf14 = 0
sf15 = 0
sf16 = 0
sf17 = 0
sf18 = 0
sf19 = 0
sf20 = 0
sf21 = 0
sf22 = 0
sf23 = 0
sf24 = 0
sf25 = 0
sf26 = 0
sf27 = 0
sf28 = 0
sf29 = 0
sf30 = 0
sf31 = 0
sf32 = 0
sf33 = 0
sf34 = 0
sf35 = 0
sf36 = 0
sf37 = 0
sf38 = 0
sf39 = 0
sf40 = 0
sf41 = 0
sf42 = 0
sf43 = 0
sf44 = 0
sf45 = 0
sf46 = 0
sf47 = 0
sf48 = 0
sf49 = 0
sf50 = 0
sf51 = 0
sf52 = 0
sf53 = 0
sf54 = 0
sf55 = 0
sf56 = 0
sf57 = 0
sf58 = 0
sf59 = 0
sf60 = 0
sf61 = 0
sf62 = 0
sf63 = 0
ex0 = 0
ex1 = 0
ex2 = 0
ex3 = 0
ex4 = 0
ex5 = 0
ex6 = 0
ex7 = 0
ex8 = 0
ex9 = 0
ex10 = 0
ex11 = 0
ex12 = 0
ex13 = 0
ex14 = 0
ex15 = 0
ex16 = 0
ex17 = 0
ex18 = 0
ex19 = 0
ex20 = 0
ex21 = 0
ex22 = 0
ex23 = 0
ex24 = 0
ex25 = 0
ex26 = 0
ex27 = 0
ex28 = 0
ex29 = 0
ex30 = 0
ex31 = 0
ex32 = 0
ex33 = 0
ex34 = 0
ex35 = 0
ex36 = 0
ex37 = 0
ex38 = 0
ex39 = 0
ex40 = 0
ex41 = 0
ex42 = 0
ex43 = 0
ex44 = 0
ex45 = 0
ex46 = 0
ex47 = 0
ex48 = 0
ex49 = 0
ex50 = 0
ex51 = 0
ex52 = 0
ex53 = 0
ex54 = 0
ex55 = 0
ex56 = 0
ex57 = 0
ex58 = 0
ex59 = 0
ex60 = 0
ex61 = 0
ex62 = 0
ex63 = 0
rm0 = 0
rm1 = 0
rm2 = 0
rm3 = 0
rm4 = 0
rm5 = 0
rm6 = 0
rm7 = 0
rm8 = 0
rm9 = 0
rm10 = 0
rm11 = 0
rm12 = 0
rm13 = 0
rm14 = 0
rm15 = 0
rm16 = 0
rm17 = 0
rm18 = 0
rm19 = 0
rm20 = 0
rm21 = 0
rm22 = 0
rm23 = 0
rm24 = 0
rm25 = 0
rm26 = 0
rm27 = 0
rm28 = 0
rm29 = 0
rm30 = 0
rm31 = 0
rm32 = 0
rm33 = 0
rm34 = 0
rm35 = 0
rm36 = 0
rm37 = 0
rm38 = 0
rm39 = 0
rm40 = 0
rm41 = 0
rm42 = 0
rm43 = 0
rm44 = 0
rm45 = 0
rm46 = 0
rm47 = 0
rm48 = 0
rm49 = 0
rm50 = 0
rm51 = 0
rm52 = 0
rm53 = 0
rm54 = 0
rm55 = 0
rm56 = 0
rm57 = 0
rm58 = 0
rm59 = 0
rm60 = 0
rm61 = 0
rm62 = 0
rm63 = 0
sl0 = 0
sl1 = 0
sl2 = 0
sl3 = 0
sl4 = 0
sl5 = 0
sl6 = 0
sl7 = 0
sl8 = 0
sl9 = 0
sl10 = 0
sl11 = 0
sl12 = 0
sl13 = 0
sl14 = 0
sl15 = 0
sl16 = 0
sl17 = 0
sl18 = 0
sl19 = 0
sl20 = 0
sl21 = 0
sl22 = 0
sl23 = 0
sl24 = 0
sl25 = 0
sl26 = 0
sl27 = 0
sl28 = 0
sl29 = 0
sl30 = 0
sl31 = 0
sl32 = 0
sl33 = 0
sl34 = 0
sl35 = 0
sl36 = 0
sl37 = 0
sl38 = 0
sl39 = 0
sl40 = 0
sl41 = 0
sl42 = 0
sl43 = 0
sl44 = 0
sl45 = 0
sl46 = 0
sl47 = 0
sl48 = 0
sl49 = 0
sl50 = 0
sl51 = 0
sl52 = 0
sl53 = 0
sl54 = 0
sl55 = 0
sl56 = 0
sl57 = 0
sl58 = 0
sl59 = 0
sl60 = 0
sl61 = 0
sl62 = 0
sl63 = 0
av0 = 1
av1 = 1
av2 = 1
av3 = 1
av4 = 1
av5 = 1
av6 = 1
av7 = 1
av8 = 1
av9 = 1
av10 = 1
av11 = 1
av12 = 1
av13 = 1
av14 = 1
av15 = 1
av16 = 1
av17 = 1
av18 = 1
av19 = 1
av20 = 1
av21 = 1
av22 = 1
av23 = 1
av24 = 1
av25 = 1
av26 = 1
av27 = 1
av28 = 1
av29 = 1
av30 = 1
av31 = 1
av32 = 1
av33 = 1
av34 = 1
av35 = 1
av36 = 1
av37 = 1
av38 = 1
av39 = 1
av40 = 1
av41 = 1
av42 = 1
av43 = 1
av44 = 1
av45 = 1
av46 = 1
av47 = 1
av48 = 1
av49 = 1
av50 = 1
av51 = 1
av52 = 1
av53 = 1
av54 = 1
av55 = 1
av56 = 1
av57 = 1
av58 = 1
av59 = 1
av60 = 1
av61 = 1
av62 = 1
av63 = 1
w0 = 0
w1 = 0
w2 = 0
w3 = 0
w4 = 0
w5 = 0
w6 = 0
w7 = 0
w8 = 0
w9 = 0
w10 = 0
w11 = 0
w12 = 0
w13 = 0
w14 = 0
w15 = 0
w16 = 0
w17 = 0
w18 = 0
w19 = 0
w20 = 0
w21 = 0
w22 = 0
w23 = 0
w24 = 0
w25 = 0
w26 = 0
w27 = 0
w28 = 0
w29 = 0
w30 = 0
w31 = 0
w32 = 0
w33 = 0
w34 = 0
w35 = 0
w36 = 0
w37 = 0
w38 = 0
w39 = 0
w40 = 0
w41 = 0
w42 = 0
w43 = 0
w44 = 0
w45 = 0
w46 = 0
w47 = 0
w48 = 0
w49 = 0
w50 = 0
w51 = 0
w52 = 0
w53 = 0
w54 = 0
w55 = 0
w56 = 0
w57 = 0
w58 = 0
w59 = 0
w60 = 0
w61 = 0
w62 = 0
w63 = 0
ra0 = None
rs0 = None
ia0 = 8
is0 = 8
ra1 = None
rs1 = None
ia1 = 8
is1 = 8
ra2 = None
rs2 = None
ia2 = 8
is2 = 8
ra3 = None
rs3 = None
ia3 = 8
is3 = 8
ra4 = None
rs4 = None
ia4 = 8
is4 = 8
ra5 = None
rs5 = None
ia5 = 8
is5 = 8
ra6 = None
rs6 = None
ia6 = 8
is6 = 8
ra7 = None
rs7 = None
ia7 = 8
is7 = 8

def finish(c):
    global cur
    global board_done
    cur = c
    board_done = 1

def stop(c):
    global cur
    cur = c

def count_surr_st():
    us = 0
    for mc in range(64):
        if ST_FNS[mc]() < 0:
            ok = 1
            for nb in NEAR_TAB[mc]:
                if ST_FNS[nb]() > 0:
                    ok = 0
                    break
            us += ok
    return us

def count_surr_av():
    us = 0
    for mc in range(64):
        if ST_FNS[mc]() < 0:
            ok = 1
            for nb in NEAR_TAB[mc]:
                if AV_FNS[nb]():
                    ok = 0
                    break
            us += ok
    return us

def j2_0():
    move(West)
    move(South)
def j2_1():
    move(East)
    move(South)
def j2_2():
    move(West)
    move(North)
def j2_3():
    move(East)
    move(North)
def j2_4():
    move(South)
    move(South)
def j2_5():
    move(West)
    move(West)
def j2_6():
    move(East)
    move(East)
def j2_7():
    move(North)
    move(North)

def fm_0_0():
    return
def fm_0_1():
    move(North)
def fm_0_2():
    move(North)
    move(North)
def fm_0_3():
    move(North)
    move(North)
    move(North)
def fm_0_4():
    move(North)
    move(North)
    move(North)
    move(North)
def fm_0_5():
    move(South)
    move(South)
    move(South)
def fm_0_6():
    move(South)
    move(South)
def fm_0_7():
    move(South)
def fm_1_0():
    move(East)
def fm_1_1():
    move(East)
    move(North)
def fm_1_2():
    move(East)
    move(North)
    move(North)
def fm_1_3():
    move(East)
    move(North)
    move(North)
    move(North)
def fm_1_4():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
def fm_1_5():
    move(East)
    move(South)
    move(South)
    move(South)
def fm_1_6():
    move(East)
    move(South)
    move(South)
def fm_1_7():
    move(East)
    move(South)
def fm_2_0():
    move(East)
    move(East)
def fm_2_1():
    move(East)
    move(East)
    move(North)
def fm_2_2():
    move(East)
    move(East)
    move(North)
    move(North)
def fm_2_3():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
def fm_2_4():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
def fm_2_5():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
def fm_2_6():
    move(East)
    move(East)
    move(South)
    move(South)
def fm_2_7():
    move(East)
    move(East)
    move(South)
def fm_3_0():
    move(East)
    move(East)
    move(East)
def fm_3_1():
    move(East)
    move(East)
    move(East)
    move(North)
def fm_3_2():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
def fm_3_3():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
def fm_3_4():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
def fm_3_5():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
def fm_3_6():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
def fm_3_7():
    move(East)
    move(East)
    move(East)
    move(South)
def fm_4_0():
    move(East)
    move(East)
    move(East)
    move(East)
def fm_4_1():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
def fm_4_2():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
def fm_4_3():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
def fm_4_4():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
def fm_4_5():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
def fm_4_6():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
def fm_4_7():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
def fm_5_0():
    move(West)
    move(West)
    move(West)
def fm_5_1():
    move(West)
    move(West)
    move(West)
    move(North)
def fm_5_2():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
def fm_5_3():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
def fm_5_4():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
def fm_5_5():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
def fm_5_6():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
def fm_5_7():
    move(West)
    move(West)
    move(West)
    move(South)
def fm_6_0():
    move(West)
    move(West)
def fm_6_1():
    move(West)
    move(West)
    move(North)
def fm_6_2():
    move(West)
    move(West)
    move(North)
    move(North)
def fm_6_3():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
def fm_6_4():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
def fm_6_5():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
def fm_6_6():
    move(West)
    move(West)
    move(South)
    move(South)
def fm_6_7():
    move(West)
    move(West)
    move(South)
def fm_7_0():
    move(West)
def fm_7_1():
    move(West)
    move(North)
def fm_7_2():
    move(West)
    move(North)
    move(North)
def fm_7_3():
    move(West)
    move(North)
    move(North)
    move(North)
def fm_7_4():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
def fm_7_5():
    move(West)
    move(South)
    move(South)
    move(South)
def fm_7_6():
    move(West)
    move(South)
    move(South)
def fm_7_7():
    move(West)
    move(South)

def dig_to_depth():
    while get_pos_z() > depth:
        dig()

def retry_dig():
    if get_pos_z() >= depth:
        while get_pos_z() > depth:
            dig()
        dig()
        return measure()
    return None

def on_all_safe():
    global all_safe
    all_safe = 1
    mark_all_unk_safe()

def run_sub():
    idx = len(active) - 1
    while idx >= 0:
        res = SUB_FNS[active[idx]]()
        if res:
            if res > 0:
                return 1
            last = active.pop()
            if idx < len(active):
                active[idx] = last
        idx -= 1
    return 0

def reset_board():
    global st0
    global st1
    global st2
    global st3
    global st4
    global st5
    global st6
    global st7
    global st8
    global st9
    global st10
    global st11
    global st12
    global st13
    global st14
    global st15
    global st16
    global st17
    global st18
    global st19
    global st20
    global st21
    global st22
    global st23
    global st24
    global st25
    global st26
    global st27
    global st28
    global st29
    global st30
    global st31
    global st32
    global st33
    global st34
    global st35
    global st36
    global st37
    global st38
    global st39
    global st40
    global st41
    global st42
    global st43
    global st44
    global st45
    global st46
    global st47
    global st48
    global st49
    global st50
    global st51
    global st52
    global st53
    global st54
    global st55
    global st56
    global st57
    global st58
    global st59
    global st60
    global st61
    global st62
    global st63
    global un0
    global un1
    global un2
    global un3
    global un4
    global un5
    global un6
    global un7
    global un8
    global un9
    global un10
    global un11
    global un12
    global un13
    global un14
    global un15
    global un16
    global un17
    global un18
    global un19
    global un20
    global un21
    global un22
    global un23
    global un24
    global un25
    global un26
    global un27
    global un28
    global un29
    global un30
    global un31
    global un32
    global un33
    global un34
    global un35
    global un36
    global un37
    global un38
    global un39
    global un40
    global un41
    global un42
    global un43
    global un44
    global un45
    global un46
    global un47
    global un48
    global un49
    global un50
    global un51
    global un52
    global un53
    global un54
    global un55
    global un56
    global un57
    global un58
    global un59
    global un60
    global un61
    global un62
    global un63
    global sf0
    global sf1
    global sf2
    global sf3
    global sf4
    global sf5
    global sf6
    global sf7
    global sf8
    global sf9
    global sf10
    global sf11
    global sf12
    global sf13
    global sf14
    global sf15
    global sf16
    global sf17
    global sf18
    global sf19
    global sf20
    global sf21
    global sf22
    global sf23
    global sf24
    global sf25
    global sf26
    global sf27
    global sf28
    global sf29
    global sf30
    global sf31
    global sf32
    global sf33
    global sf34
    global sf35
    global sf36
    global sf37
    global sf38
    global sf39
    global sf40
    global sf41
    global sf42
    global sf43
    global sf44
    global sf45
    global sf46
    global sf47
    global sf48
    global sf49
    global sf50
    global sf51
    global sf52
    global sf53
    global sf54
    global sf55
    global sf56
    global sf57
    global sf58
    global sf59
    global sf60
    global sf61
    global sf62
    global sf63
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global ex7
    global ex8
    global ex9
    global ex10
    global ex11
    global ex12
    global ex13
    global ex14
    global ex15
    global ex16
    global ex17
    global ex18
    global ex19
    global ex20
    global ex21
    global ex22
    global ex23
    global ex24
    global ex25
    global ex26
    global ex27
    global ex28
    global ex29
    global ex30
    global ex31
    global ex32
    global ex33
    global ex34
    global ex35
    global ex36
    global ex37
    global ex38
    global ex39
    global ex40
    global ex41
    global ex42
    global ex43
    global ex44
    global ex45
    global ex46
    global ex47
    global ex48
    global ex49
    global ex50
    global ex51
    global ex52
    global ex53
    global ex54
    global ex55
    global ex56
    global ex57
    global ex58
    global ex59
    global ex60
    global ex61
    global ex62
    global ex63
    global rm0
    global rm1
    global rm2
    global rm3
    global rm4
    global rm5
    global rm6
    global rm7
    global rm8
    global rm9
    global rm10
    global rm11
    global rm12
    global rm13
    global rm14
    global rm15
    global rm16
    global rm17
    global rm18
    global rm19
    global rm20
    global rm21
    global rm22
    global rm23
    global rm24
    global rm25
    global rm26
    global rm27
    global rm28
    global rm29
    global rm30
    global rm31
    global rm32
    global rm33
    global rm34
    global rm35
    global rm36
    global rm37
    global rm38
    global rm39
    global rm40
    global rm41
    global rm42
    global rm43
    global rm44
    global rm45
    global rm46
    global rm47
    global rm48
    global rm49
    global rm50
    global rm51
    global rm52
    global rm53
    global rm54
    global rm55
    global rm56
    global rm57
    global rm58
    global rm59
    global rm60
    global rm61
    global rm62
    global rm63
    global sl0
    global sl1
    global sl2
    global sl3
    global sl4
    global sl5
    global sl6
    global sl7
    global sl8
    global sl9
    global sl10
    global sl11
    global sl12
    global sl13
    global sl14
    global sl15
    global sl16
    global sl17
    global sl18
    global sl19
    global sl20
    global sl21
    global sl22
    global sl23
    global sl24
    global sl25
    global sl26
    global sl27
    global sl28
    global sl29
    global sl30
    global sl31
    global sl32
    global sl33
    global sl34
    global sl35
    global sl36
    global sl37
    global sl38
    global sl39
    global sl40
    global sl41
    global sl42
    global sl43
    global sl44
    global sl45
    global sl46
    global sl47
    global sl48
    global sl49
    global sl50
    global sl51
    global sl52
    global sl53
    global sl54
    global sl55
    global sl56
    global sl57
    global sl58
    global sl59
    global sl60
    global sl61
    global sl62
    global sl63
    global av0
    global av1
    global av2
    global av3
    global av4
    global av5
    global av6
    global av7
    global av8
    global av9
    global av10
    global av11
    global av12
    global av13
    global av14
    global av15
    global av16
    global av17
    global av18
    global av19
    global av20
    global av21
    global av22
    global av23
    global av24
    global av25
    global av26
    global av27
    global av28
    global av29
    global av30
    global av31
    global av32
    global av33
    global av34
    global av35
    global av36
    global av37
    global av38
    global av39
    global av40
    global av41
    global av42
    global av43
    global av44
    global av45
    global av46
    global av47
    global av48
    global av49
    global av50
    global av51
    global av52
    global av53
    global av54
    global av55
    global av56
    global av57
    global av58
    global av59
    global av60
    global av61
    global av62
    global av63
    global w0
    global w1
    global w2
    global w3
    global w4
    global w5
    global w6
    global w7
    global w8
    global w9
    global w10
    global w11
    global w12
    global w13
    global w14
    global w15
    global w16
    global w17
    global w18
    global w19
    global w20
    global w21
    global w22
    global w23
    global w24
    global w25
    global w26
    global w27
    global w28
    global w29
    global w30
    global w31
    global w32
    global w33
    global w34
    global w35
    global w36
    global w37
    global w38
    global w39
    global w40
    global w41
    global w42
    global w43
    global w44
    global w45
    global w46
    global w47
    global w48
    global w49
    global w50
    global w51
    global w52
    global w53
    global w54
    global w55
    global w56
    global w57
    global w58
    global w59
    global w60
    global w61
    global w62
    global w63
    global ra0
    global rs0
    global ia0
    global is0
    global ra1
    global rs1
    global ia1
    global is1
    global ra2
    global rs2
    global ia2
    global is2
    global ra3
    global rs3
    global ia3
    global is3
    global ra4
    global rs4
    global ia4
    global is4
    global ra5
    global rs5
    global ia5
    global is5
    global ra6
    global rs6
    global ia6
    global is6
    global ra7
    global rs7
    global ia7
    global is7
    global ms_0
    global ms_1
    global ms_2
    global ms_3
    global ms_4
    global ms_5
    global ms_6
    global ms_7
    global ms_8
    global ms_9
    global ms_10
    global ms_11
    global ms_12
    global ms_13
    global ms_14
    global ms_15
    global ms_16
    global ms_17
    global ms_18
    global ms_19
    global ms_20
    global ms_21
    global ms_22
    global ms_23
    global ms_24
    global ms_25
    global ms_26
    global ms_27
    global ms_28
    global ms_29
    global ms_30
    global ms_31
    global ms_32
    global ms_33
    global ms_34
    global ms_35
    global ms_36
    global ms_37
    global ms_38
    global ms_39
    global ms_40
    global ms_41
    global ms_42
    global ms_43
    global ms_44
    global ms_45
    global ms_46
    global ms_47
    global ms_48
    global ms_49
    global ms_50
    global ms_51
    global ms_52
    global ms_53
    global ms_54
    global ms_55
    global ms_56
    global ms_57
    global ms_58
    global ms_59
    global ms_60
    global ms_61
    global ms_62
    global ms_63
    global MS_FNS
    st0 = 1
    st1 = 1
    st2 = 1
    st3 = 1
    st4 = 1
    st5 = 1
    st6 = 1
    st7 = 1
    st8 = 1
    st9 = 1
    st10 = 1
    st11 = 1
    st12 = 1
    st13 = 1
    st14 = 1
    st15 = 1
    st16 = 1
    st17 = 1
    st18 = 1
    st19 = 1
    st20 = 1
    st21 = 1
    st22 = 1
    st23 = 1
    st24 = 1
    st25 = 1
    st26 = 1
    st27 = 1
    st28 = 1
    st29 = 1
    st30 = 1
    st31 = 1
    st32 = 1
    st33 = 1
    st34 = 1
    st35 = 1
    st36 = 1
    st37 = 1
    st38 = 1
    st39 = 1
    st40 = 1
    st41 = 1
    st42 = 1
    st43 = 1
    st44 = 1
    st45 = 1
    st46 = 1
    st47 = 1
    st48 = 1
    st49 = 1
    st50 = 1
    st51 = 1
    st52 = 1
    st53 = 1
    st54 = 1
    st55 = 1
    st56 = 1
    st57 = 1
    st58 = 1
    st59 = 1
    st60 = 1
    st61 = 1
    st62 = 1
    st63 = 1
    un0 = 1
    un1 = 1
    un2 = 1
    un3 = 1
    un4 = 1
    un5 = 1
    un6 = 1
    un7 = 1
    un8 = 1
    un9 = 1
    un10 = 1
    un11 = 1
    un12 = 1
    un13 = 1
    un14 = 1
    un15 = 1
    un16 = 1
    un17 = 1
    un18 = 1
    un19 = 1
    un20 = 1
    un21 = 1
    un22 = 1
    un23 = 1
    un24 = 1
    un25 = 1
    un26 = 1
    un27 = 1
    un28 = 1
    un29 = 1
    un30 = 1
    un31 = 1
    un32 = 1
    un33 = 1
    un34 = 1
    un35 = 1
    un36 = 1
    un37 = 1
    un38 = 1
    un39 = 1
    un40 = 1
    un41 = 1
    un42 = 1
    un43 = 1
    un44 = 1
    un45 = 1
    un46 = 1
    un47 = 1
    un48 = 1
    un49 = 1
    un50 = 1
    un51 = 1
    un52 = 1
    un53 = 1
    un54 = 1
    un55 = 1
    un56 = 1
    un57 = 1
    un58 = 1
    un59 = 1
    un60 = 1
    un61 = 1
    un62 = 1
    un63 = 1
    sf0 = 0
    sf1 = 0
    sf2 = 0
    sf3 = 0
    sf4 = 0
    sf5 = 0
    sf6 = 0
    sf7 = 0
    sf8 = 0
    sf9 = 0
    sf10 = 0
    sf11 = 0
    sf12 = 0
    sf13 = 0
    sf14 = 0
    sf15 = 0
    sf16 = 0
    sf17 = 0
    sf18 = 0
    sf19 = 0
    sf20 = 0
    sf21 = 0
    sf22 = 0
    sf23 = 0
    sf24 = 0
    sf25 = 0
    sf26 = 0
    sf27 = 0
    sf28 = 0
    sf29 = 0
    sf30 = 0
    sf31 = 0
    sf32 = 0
    sf33 = 0
    sf34 = 0
    sf35 = 0
    sf36 = 0
    sf37 = 0
    sf38 = 0
    sf39 = 0
    sf40 = 0
    sf41 = 0
    sf42 = 0
    sf43 = 0
    sf44 = 0
    sf45 = 0
    sf46 = 0
    sf47 = 0
    sf48 = 0
    sf49 = 0
    sf50 = 0
    sf51 = 0
    sf52 = 0
    sf53 = 0
    sf54 = 0
    sf55 = 0
    sf56 = 0
    sf57 = 0
    sf58 = 0
    sf59 = 0
    sf60 = 0
    sf61 = 0
    sf62 = 0
    sf63 = 0
    ex0 = 0
    ex1 = 0
    ex2 = 0
    ex3 = 0
    ex4 = 0
    ex5 = 0
    ex6 = 0
    ex7 = 0
    ex8 = 0
    ex9 = 0
    ex10 = 0
    ex11 = 0
    ex12 = 0
    ex13 = 0
    ex14 = 0
    ex15 = 0
    ex16 = 0
    ex17 = 0
    ex18 = 0
    ex19 = 0
    ex20 = 0
    ex21 = 0
    ex22 = 0
    ex23 = 0
    ex24 = 0
    ex25 = 0
    ex26 = 0
    ex27 = 0
    ex28 = 0
    ex29 = 0
    ex30 = 0
    ex31 = 0
    ex32 = 0
    ex33 = 0
    ex34 = 0
    ex35 = 0
    ex36 = 0
    ex37 = 0
    ex38 = 0
    ex39 = 0
    ex40 = 0
    ex41 = 0
    ex42 = 0
    ex43 = 0
    ex44 = 0
    ex45 = 0
    ex46 = 0
    ex47 = 0
    ex48 = 0
    ex49 = 0
    ex50 = 0
    ex51 = 0
    ex52 = 0
    ex53 = 0
    ex54 = 0
    ex55 = 0
    ex56 = 0
    ex57 = 0
    ex58 = 0
    ex59 = 0
    ex60 = 0
    ex61 = 0
    ex62 = 0
    ex63 = 0
    rm0 = 0
    rm1 = 0
    rm2 = 0
    rm3 = 0
    rm4 = 0
    rm5 = 0
    rm6 = 0
    rm7 = 0
    rm8 = 0
    rm9 = 0
    rm10 = 0
    rm11 = 0
    rm12 = 0
    rm13 = 0
    rm14 = 0
    rm15 = 0
    rm16 = 0
    rm17 = 0
    rm18 = 0
    rm19 = 0
    rm20 = 0
    rm21 = 0
    rm22 = 0
    rm23 = 0
    rm24 = 0
    rm25 = 0
    rm26 = 0
    rm27 = 0
    rm28 = 0
    rm29 = 0
    rm30 = 0
    rm31 = 0
    rm32 = 0
    rm33 = 0
    rm34 = 0
    rm35 = 0
    rm36 = 0
    rm37 = 0
    rm38 = 0
    rm39 = 0
    rm40 = 0
    rm41 = 0
    rm42 = 0
    rm43 = 0
    rm44 = 0
    rm45 = 0
    rm46 = 0
    rm47 = 0
    rm48 = 0
    rm49 = 0
    rm50 = 0
    rm51 = 0
    rm52 = 0
    rm53 = 0
    rm54 = 0
    rm55 = 0
    rm56 = 0
    rm57 = 0
    rm58 = 0
    rm59 = 0
    rm60 = 0
    rm61 = 0
    rm62 = 0
    rm63 = 0
    sl0 = 0
    sl1 = 0
    sl2 = 0
    sl3 = 0
    sl4 = 0
    sl5 = 0
    sl6 = 0
    sl7 = 0
    sl8 = 0
    sl9 = 0
    sl10 = 0
    sl11 = 0
    sl12 = 0
    sl13 = 0
    sl14 = 0
    sl15 = 0
    sl16 = 0
    sl17 = 0
    sl18 = 0
    sl19 = 0
    sl20 = 0
    sl21 = 0
    sl22 = 0
    sl23 = 0
    sl24 = 0
    sl25 = 0
    sl26 = 0
    sl27 = 0
    sl28 = 0
    sl29 = 0
    sl30 = 0
    sl31 = 0
    sl32 = 0
    sl33 = 0
    sl34 = 0
    sl35 = 0
    sl36 = 0
    sl37 = 0
    sl38 = 0
    sl39 = 0
    sl40 = 0
    sl41 = 0
    sl42 = 0
    sl43 = 0
    sl44 = 0
    sl45 = 0
    sl46 = 0
    sl47 = 0
    sl48 = 0
    sl49 = 0
    sl50 = 0
    sl51 = 0
    sl52 = 0
    sl53 = 0
    sl54 = 0
    sl55 = 0
    sl56 = 0
    sl57 = 0
    sl58 = 0
    sl59 = 0
    sl60 = 0
    sl61 = 0
    sl62 = 0
    sl63 = 0
    av0 = 1
    av1 = 1
    av2 = 1
    av3 = 1
    av4 = 1
    av5 = 1
    av6 = 1
    av7 = 1
    av8 = 1
    av9 = 1
    av10 = 1
    av11 = 1
    av12 = 1
    av13 = 1
    av14 = 1
    av15 = 1
    av16 = 1
    av17 = 1
    av18 = 1
    av19 = 1
    av20 = 1
    av21 = 1
    av22 = 1
    av23 = 1
    av24 = 1
    av25 = 1
    av26 = 1
    av27 = 1
    av28 = 1
    av29 = 1
    av30 = 1
    av31 = 1
    av32 = 1
    av33 = 1
    av34 = 1
    av35 = 1
    av36 = 1
    av37 = 1
    av38 = 1
    av39 = 1
    av40 = 1
    av41 = 1
    av42 = 1
    av43 = 1
    av44 = 1
    av45 = 1
    av46 = 1
    av47 = 1
    av48 = 1
    av49 = 1
    av50 = 1
    av51 = 1
    av52 = 1
    av53 = 1
    av54 = 1
    av55 = 1
    av56 = 1
    av57 = 1
    av58 = 1
    av59 = 1
    av60 = 1
    av61 = 1
    av62 = 1
    av63 = 1
    w0 = 0
    w1 = 0
    w2 = 0
    w3 = 0
    w4 = 0
    w5 = 0
    w6 = 0
    w7 = 0
    w8 = 0
    w9 = 0
    w10 = 0
    w11 = 0
    w12 = 0
    w13 = 0
    w14 = 0
    w15 = 0
    w16 = 0
    w17 = 0
    w18 = 0
    w19 = 0
    w20 = 0
    w21 = 0
    w22 = 0
    w23 = 0
    w24 = 0
    w25 = 0
    w26 = 0
    w27 = 0
    w28 = 0
    w29 = 0
    w30 = 0
    w31 = 0
    w32 = 0
    w33 = 0
    w34 = 0
    w35 = 0
    w36 = 0
    w37 = 0
    w38 = 0
    w39 = 0
    w40 = 0
    w41 = 0
    w42 = 0
    w43 = 0
    w44 = 0
    w45 = 0
    w46 = 0
    w47 = 0
    w48 = 0
    w49 = 0
    w50 = 0
    w51 = 0
    w52 = 0
    w53 = 0
    w54 = 0
    w55 = 0
    w56 = 0
    w57 = 0
    w58 = 0
    w59 = 0
    w60 = 0
    w61 = 0
    w62 = 0
    w63 = 0
    ra0 = R8
    rs0 = R8
    ia0 = 8
    is0 = 8
    ra1 = R8
    rs1 = R8
    ia1 = 8
    is1 = 8
    ra2 = R8
    rs2 = R8
    ia2 = 8
    is2 = 8
    ra3 = R8
    rs3 = R8
    ia3 = 8
    is3 = 8
    ra4 = R8
    rs4 = R8
    ia4 = 8
    is4 = 8
    ra5 = R8
    rs5 = R8
    ia5 = 8
    is5 = 8
    ra6 = R8
    rs6 = R8
    ia6 = 8
    is6 = 8
    ra7 = R8
    rs7 = R8
    ia7 = 8
    is7 = 8
    def ms_0():
        global ms_0
        global st0
        global un0
        global sf0
        global ra0
        global ia0
        global sl1
        global sl8
        global sl9
        global rm1
        global rm8
        global rm9
        def ms_0():
            return
        st0 = 0
        un0 = 0
        sf0 = 1
        ra0, ia0 = ra0
        if w0:
            if not all_safe:
                if sl1:
                    sl1 -= 1
                    if not sl1:
                        if rm1:
                            rm1 = 0
                            mmn_1()
                            if all_safe:
                                return
                if sl8:
                    sl8 -= 1
                    if not sl8:
                        if rm8:
                            rm8 = 0
                            mmn_8()
                            if all_safe:
                                return
                if sl9:
                    sl9 -= 1
                    if not sl9:
                        if rm9:
                            rm9 = 0
                            mmn_9()
                            if all_safe:
                                return
    def ms_1():
        global ms_1
        global st1
        global un1
        global sf1
        global ra0
        global ia0
        global sl0
        global sl2
        global sl8
        global sl9
        global sl10
        global rm0
        global rm2
        global rm8
        global rm9
        global rm10
        def ms_1():
            return
        st1 = 0
        un1 = 0
        sf1 = 1
        ra0, ia0 = ra0
        if w1:
            if not all_safe:
                if sl0:
                    sl0 -= 1
                    if not sl0:
                        if rm0:
                            rm0 = 0
                            mmn_0()
                            if all_safe:
                                return
                if sl2:
                    sl2 -= 1
                    if not sl2:
                        if rm2:
                            rm2 = 0
                            mmn_2()
                            if all_safe:
                                return
                if sl8:
                    sl8 -= 1
                    if not sl8:
                        if rm8:
                            rm8 = 0
                            mmn_8()
                            if all_safe:
                                return
                if sl9:
                    sl9 -= 1
                    if not sl9:
                        if rm9:
                            rm9 = 0
                            mmn_9()
                            if all_safe:
                                return
                if sl10:
                    sl10 -= 1
                    if not sl10:
                        if rm10:
                            rm10 = 0
                            mmn_10()
                            if all_safe:
                                return
    def ms_2():
        global ms_2
        global st2
        global un2
        global sf2
        global ra0
        global ia0
        global sl1
        global sl3
        global sl9
        global sl10
        global sl11
        global rm1
        global rm3
        global rm9
        global rm10
        global rm11
        def ms_2():
            return
        st2 = 0
        un2 = 0
        sf2 = 1
        ra0, ia0 = ra0
        if w2:
            if not all_safe:
                if sl1:
                    sl1 -= 1
                    if not sl1:
                        if rm1:
                            rm1 = 0
                            mmn_1()
                            if all_safe:
                                return
                if sl3:
                    sl3 -= 1
                    if not sl3:
                        if rm3:
                            rm3 = 0
                            mmn_3()
                            if all_safe:
                                return
                if sl9:
                    sl9 -= 1
                    if not sl9:
                        if rm9:
                            rm9 = 0
                            mmn_9()
                            if all_safe:
                                return
                if sl10:
                    sl10 -= 1
                    if not sl10:
                        if rm10:
                            rm10 = 0
                            mmn_10()
                            if all_safe:
                                return
                if sl11:
                    sl11 -= 1
                    if not sl11:
                        if rm11:
                            rm11 = 0
                            mmn_11()
                            if all_safe:
                                return
    def ms_3():
        global ms_3
        global st3
        global un3
        global sf3
        global ra0
        global ia0
        global sl2
        global sl4
        global sl10
        global sl11
        global sl12
        global rm2
        global rm4
        global rm10
        global rm11
        global rm12
        def ms_3():
            return
        st3 = 0
        un3 = 0
        sf3 = 1
        ra0, ia0 = ra0
        if w3:
            if not all_safe:
                if sl2:
                    sl2 -= 1
                    if not sl2:
                        if rm2:
                            rm2 = 0
                            mmn_2()
                            if all_safe:
                                return
                if sl4:
                    sl4 -= 1
                    if not sl4:
                        if rm4:
                            rm4 = 0
                            mmn_4()
                            if all_safe:
                                return
                if sl10:
                    sl10 -= 1
                    if not sl10:
                        if rm10:
                            rm10 = 0
                            mmn_10()
                            if all_safe:
                                return
                if sl11:
                    sl11 -= 1
                    if not sl11:
                        if rm11:
                            rm11 = 0
                            mmn_11()
                            if all_safe:
                                return
                if sl12:
                    sl12 -= 1
                    if not sl12:
                        if rm12:
                            rm12 = 0
                            mmn_12()
                            if all_safe:
                                return
    def ms_4():
        global ms_4
        global st4
        global un4
        global sf4
        global ra0
        global ia0
        global sl3
        global sl5
        global sl11
        global sl12
        global sl13
        global rm3
        global rm5
        global rm11
        global rm12
        global rm13
        def ms_4():
            return
        st4 = 0
        un4 = 0
        sf4 = 1
        ra0, ia0 = ra0
        if w4:
            if not all_safe:
                if sl3:
                    sl3 -= 1
                    if not sl3:
                        if rm3:
                            rm3 = 0
                            mmn_3()
                            if all_safe:
                                return
                if sl5:
                    sl5 -= 1
                    if not sl5:
                        if rm5:
                            rm5 = 0
                            mmn_5()
                            if all_safe:
                                return
                if sl11:
                    sl11 -= 1
                    if not sl11:
                        if rm11:
                            rm11 = 0
                            mmn_11()
                            if all_safe:
                                return
                if sl12:
                    sl12 -= 1
                    if not sl12:
                        if rm12:
                            rm12 = 0
                            mmn_12()
                            if all_safe:
                                return
                if sl13:
                    sl13 -= 1
                    if not sl13:
                        if rm13:
                            rm13 = 0
                            mmn_13()
                            if all_safe:
                                return
    def ms_5():
        global ms_5
        global st5
        global un5
        global sf5
        global ra0
        global ia0
        global sl4
        global sl6
        global sl12
        global sl13
        global sl14
        global rm4
        global rm6
        global rm12
        global rm13
        global rm14
        def ms_5():
            return
        st5 = 0
        un5 = 0
        sf5 = 1
        ra0, ia0 = ra0
        if w5:
            if not all_safe:
                if sl4:
                    sl4 -= 1
                    if not sl4:
                        if rm4:
                            rm4 = 0
                            mmn_4()
                            if all_safe:
                                return
                if sl6:
                    sl6 -= 1
                    if not sl6:
                        if rm6:
                            rm6 = 0
                            mmn_6()
                            if all_safe:
                                return
                if sl12:
                    sl12 -= 1
                    if not sl12:
                        if rm12:
                            rm12 = 0
                            mmn_12()
                            if all_safe:
                                return
                if sl13:
                    sl13 -= 1
                    if not sl13:
                        if rm13:
                            rm13 = 0
                            mmn_13()
                            if all_safe:
                                return
                if sl14:
                    sl14 -= 1
                    if not sl14:
                        if rm14:
                            rm14 = 0
                            mmn_14()
                            if all_safe:
                                return
    def ms_6():
        global ms_6
        global st6
        global un6
        global sf6
        global ra0
        global ia0
        global sl5
        global sl7
        global sl13
        global sl14
        global sl15
        global rm5
        global rm7
        global rm13
        global rm14
        global rm15
        def ms_6():
            return
        st6 = 0
        un6 = 0
        sf6 = 1
        ra0, ia0 = ra0
        if w6:
            if not all_safe:
                if sl5:
                    sl5 -= 1
                    if not sl5:
                        if rm5:
                            rm5 = 0
                            mmn_5()
                            if all_safe:
                                return
                if sl7:
                    sl7 -= 1
                    if not sl7:
                        if rm7:
                            rm7 = 0
                            mmn_7()
                            if all_safe:
                                return
                if sl13:
                    sl13 -= 1
                    if not sl13:
                        if rm13:
                            rm13 = 0
                            mmn_13()
                            if all_safe:
                                return
                if sl14:
                    sl14 -= 1
                    if not sl14:
                        if rm14:
                            rm14 = 0
                            mmn_14()
                            if all_safe:
                                return
                if sl15:
                    sl15 -= 1
                    if not sl15:
                        if rm15:
                            rm15 = 0
                            mmn_15()
                            if all_safe:
                                return
    def ms_7():
        global ms_7
        global st7
        global un7
        global sf7
        global ra0
        global ia0
        global sl6
        global sl14
        global sl15
        global rm6
        global rm14
        global rm15
        def ms_7():
            return
        st7 = 0
        un7 = 0
        sf7 = 1
        ra0, ia0 = ra0
        if w7:
            if not all_safe:
                if sl6:
                    sl6 -= 1
                    if not sl6:
                        if rm6:
                            rm6 = 0
                            mmn_6()
                            if all_safe:
                                return
                if sl14:
                    sl14 -= 1
                    if not sl14:
                        if rm14:
                            rm14 = 0
                            mmn_14()
                            if all_safe:
                                return
                if sl15:
                    sl15 -= 1
                    if not sl15:
                        if rm15:
                            rm15 = 0
                            mmn_15()
                            if all_safe:
                                return
    def ms_8():
        global ms_8
        global st8
        global un8
        global sf8
        global ra1
        global ia1
        global sl0
        global sl1
        global sl9
        global sl16
        global sl17
        global rm0
        global rm1
        global rm9
        global rm16
        global rm17
        def ms_8():
            return
        st8 = 0
        un8 = 0
        sf8 = 1
        ra1, ia1 = ra1
        if w8:
            if not all_safe:
                if sl0:
                    sl0 -= 1
                    if not sl0:
                        if rm0:
                            rm0 = 0
                            mmn_0()
                            if all_safe:
                                return
                if sl1:
                    sl1 -= 1
                    if not sl1:
                        if rm1:
                            rm1 = 0
                            mmn_1()
                            if all_safe:
                                return
                if sl9:
                    sl9 -= 1
                    if not sl9:
                        if rm9:
                            rm9 = 0
                            mmn_9()
                            if all_safe:
                                return
                if sl16:
                    sl16 -= 1
                    if not sl16:
                        if rm16:
                            rm16 = 0
                            mmn_16()
                            if all_safe:
                                return
                if sl17:
                    sl17 -= 1
                    if not sl17:
                        if rm17:
                            rm17 = 0
                            mmn_17()
                            if all_safe:
                                return
    def ms_9():
        global ms_9
        global st9
        global un9
        global sf9
        global ra1
        global ia1
        global sl0
        global sl1
        global sl2
        global sl8
        global sl10
        global sl16
        global sl17
        global sl18
        global rm0
        global rm1
        global rm2
        global rm8
        global rm10
        global rm16
        global rm17
        global rm18
        def ms_9():
            return
        st9 = 0
        un9 = 0
        sf9 = 1
        ra1, ia1 = ra1
        if w9:
            if not all_safe:
                if sl0:
                    sl0 -= 1
                    if not sl0:
                        if rm0:
                            rm0 = 0
                            mmn_0()
                            if all_safe:
                                return
                if sl1:
                    sl1 -= 1
                    if not sl1:
                        if rm1:
                            rm1 = 0
                            mmn_1()
                            if all_safe:
                                return
                if sl2:
                    sl2 -= 1
                    if not sl2:
                        if rm2:
                            rm2 = 0
                            mmn_2()
                            if all_safe:
                                return
                if sl8:
                    sl8 -= 1
                    if not sl8:
                        if rm8:
                            rm8 = 0
                            mmn_8()
                            if all_safe:
                                return
                if sl10:
                    sl10 -= 1
                    if not sl10:
                        if rm10:
                            rm10 = 0
                            mmn_10()
                            if all_safe:
                                return
                if sl16:
                    sl16 -= 1
                    if not sl16:
                        if rm16:
                            rm16 = 0
                            mmn_16()
                            if all_safe:
                                return
                if sl17:
                    sl17 -= 1
                    if not sl17:
                        if rm17:
                            rm17 = 0
                            mmn_17()
                            if all_safe:
                                return
                if sl18:
                    sl18 -= 1
                    if not sl18:
                        if rm18:
                            rm18 = 0
                            mmn_18()
                            if all_safe:
                                return
    def ms_10():
        global ms_10
        global st10
        global un10
        global sf10
        global ra1
        global ia1
        global sl1
        global sl2
        global sl3
        global sl9
        global sl11
        global sl17
        global sl18
        global sl19
        global rm1
        global rm2
        global rm3
        global rm9
        global rm11
        global rm17
        global rm18
        global rm19
        def ms_10():
            return
        st10 = 0
        un10 = 0
        sf10 = 1
        ra1, ia1 = ra1
        if w10:
            if not all_safe:
                if sl1:
                    sl1 -= 1
                    if not sl1:
                        if rm1:
                            rm1 = 0
                            mmn_1()
                            if all_safe:
                                return
                if sl2:
                    sl2 -= 1
                    if not sl2:
                        if rm2:
                            rm2 = 0
                            mmn_2()
                            if all_safe:
                                return
                if sl3:
                    sl3 -= 1
                    if not sl3:
                        if rm3:
                            rm3 = 0
                            mmn_3()
                            if all_safe:
                                return
                if sl9:
                    sl9 -= 1
                    if not sl9:
                        if rm9:
                            rm9 = 0
                            mmn_9()
                            if all_safe:
                                return
                if sl11:
                    sl11 -= 1
                    if not sl11:
                        if rm11:
                            rm11 = 0
                            mmn_11()
                            if all_safe:
                                return
                if sl17:
                    sl17 -= 1
                    if not sl17:
                        if rm17:
                            rm17 = 0
                            mmn_17()
                            if all_safe:
                                return
                if sl18:
                    sl18 -= 1
                    if not sl18:
                        if rm18:
                            rm18 = 0
                            mmn_18()
                            if all_safe:
                                return
                if sl19:
                    sl19 -= 1
                    if not sl19:
                        if rm19:
                            rm19 = 0
                            mmn_19()
                            if all_safe:
                                return
    def ms_11():
        global ms_11
        global st11
        global un11
        global sf11
        global ra1
        global ia1
        global sl2
        global sl3
        global sl4
        global sl10
        global sl12
        global sl18
        global sl19
        global sl20
        global rm2
        global rm3
        global rm4
        global rm10
        global rm12
        global rm18
        global rm19
        global rm20
        def ms_11():
            return
        st11 = 0
        un11 = 0
        sf11 = 1
        ra1, ia1 = ra1
        if w11:
            if not all_safe:
                if sl2:
                    sl2 -= 1
                    if not sl2:
                        if rm2:
                            rm2 = 0
                            mmn_2()
                            if all_safe:
                                return
                if sl3:
                    sl3 -= 1
                    if not sl3:
                        if rm3:
                            rm3 = 0
                            mmn_3()
                            if all_safe:
                                return
                if sl4:
                    sl4 -= 1
                    if not sl4:
                        if rm4:
                            rm4 = 0
                            mmn_4()
                            if all_safe:
                                return
                if sl10:
                    sl10 -= 1
                    if not sl10:
                        if rm10:
                            rm10 = 0
                            mmn_10()
                            if all_safe:
                                return
                if sl12:
                    sl12 -= 1
                    if not sl12:
                        if rm12:
                            rm12 = 0
                            mmn_12()
                            if all_safe:
                                return
                if sl18:
                    sl18 -= 1
                    if not sl18:
                        if rm18:
                            rm18 = 0
                            mmn_18()
                            if all_safe:
                                return
                if sl19:
                    sl19 -= 1
                    if not sl19:
                        if rm19:
                            rm19 = 0
                            mmn_19()
                            if all_safe:
                                return
                if sl20:
                    sl20 -= 1
                    if not sl20:
                        if rm20:
                            rm20 = 0
                            mmn_20()
                            if all_safe:
                                return
    def ms_12():
        global ms_12
        global st12
        global un12
        global sf12
        global ra1
        global ia1
        global sl3
        global sl4
        global sl5
        global sl11
        global sl13
        global sl19
        global sl20
        global sl21
        global rm3
        global rm4
        global rm5
        global rm11
        global rm13
        global rm19
        global rm20
        global rm21
        def ms_12():
            return
        st12 = 0
        un12 = 0
        sf12 = 1
        ra1, ia1 = ra1
        if w12:
            if not all_safe:
                if sl3:
                    sl3 -= 1
                    if not sl3:
                        if rm3:
                            rm3 = 0
                            mmn_3()
                            if all_safe:
                                return
                if sl4:
                    sl4 -= 1
                    if not sl4:
                        if rm4:
                            rm4 = 0
                            mmn_4()
                            if all_safe:
                                return
                if sl5:
                    sl5 -= 1
                    if not sl5:
                        if rm5:
                            rm5 = 0
                            mmn_5()
                            if all_safe:
                                return
                if sl11:
                    sl11 -= 1
                    if not sl11:
                        if rm11:
                            rm11 = 0
                            mmn_11()
                            if all_safe:
                                return
                if sl13:
                    sl13 -= 1
                    if not sl13:
                        if rm13:
                            rm13 = 0
                            mmn_13()
                            if all_safe:
                                return
                if sl19:
                    sl19 -= 1
                    if not sl19:
                        if rm19:
                            rm19 = 0
                            mmn_19()
                            if all_safe:
                                return
                if sl20:
                    sl20 -= 1
                    if not sl20:
                        if rm20:
                            rm20 = 0
                            mmn_20()
                            if all_safe:
                                return
                if sl21:
                    sl21 -= 1
                    if not sl21:
                        if rm21:
                            rm21 = 0
                            mmn_21()
                            if all_safe:
                                return
    def ms_13():
        global ms_13
        global st13
        global un13
        global sf13
        global ra1
        global ia1
        global sl4
        global sl5
        global sl6
        global sl12
        global sl14
        global sl20
        global sl21
        global sl22
        global rm4
        global rm5
        global rm6
        global rm12
        global rm14
        global rm20
        global rm21
        global rm22
        def ms_13():
            return
        st13 = 0
        un13 = 0
        sf13 = 1
        ra1, ia1 = ra1
        if w13:
            if not all_safe:
                if sl4:
                    sl4 -= 1
                    if not sl4:
                        if rm4:
                            rm4 = 0
                            mmn_4()
                            if all_safe:
                                return
                if sl5:
                    sl5 -= 1
                    if not sl5:
                        if rm5:
                            rm5 = 0
                            mmn_5()
                            if all_safe:
                                return
                if sl6:
                    sl6 -= 1
                    if not sl6:
                        if rm6:
                            rm6 = 0
                            mmn_6()
                            if all_safe:
                                return
                if sl12:
                    sl12 -= 1
                    if not sl12:
                        if rm12:
                            rm12 = 0
                            mmn_12()
                            if all_safe:
                                return
                if sl14:
                    sl14 -= 1
                    if not sl14:
                        if rm14:
                            rm14 = 0
                            mmn_14()
                            if all_safe:
                                return
                if sl20:
                    sl20 -= 1
                    if not sl20:
                        if rm20:
                            rm20 = 0
                            mmn_20()
                            if all_safe:
                                return
                if sl21:
                    sl21 -= 1
                    if not sl21:
                        if rm21:
                            rm21 = 0
                            mmn_21()
                            if all_safe:
                                return
                if sl22:
                    sl22 -= 1
                    if not sl22:
                        if rm22:
                            rm22 = 0
                            mmn_22()
                            if all_safe:
                                return
    def ms_14():
        global ms_14
        global st14
        global un14
        global sf14
        global ra1
        global ia1
        global sl5
        global sl6
        global sl7
        global sl13
        global sl15
        global sl21
        global sl22
        global sl23
        global rm5
        global rm6
        global rm7
        global rm13
        global rm15
        global rm21
        global rm22
        global rm23
        def ms_14():
            return
        st14 = 0
        un14 = 0
        sf14 = 1
        ra1, ia1 = ra1
        if w14:
            if not all_safe:
                if sl5:
                    sl5 -= 1
                    if not sl5:
                        if rm5:
                            rm5 = 0
                            mmn_5()
                            if all_safe:
                                return
                if sl6:
                    sl6 -= 1
                    if not sl6:
                        if rm6:
                            rm6 = 0
                            mmn_6()
                            if all_safe:
                                return
                if sl7:
                    sl7 -= 1
                    if not sl7:
                        if rm7:
                            rm7 = 0
                            mmn_7()
                            if all_safe:
                                return
                if sl13:
                    sl13 -= 1
                    if not sl13:
                        if rm13:
                            rm13 = 0
                            mmn_13()
                            if all_safe:
                                return
                if sl15:
                    sl15 -= 1
                    if not sl15:
                        if rm15:
                            rm15 = 0
                            mmn_15()
                            if all_safe:
                                return
                if sl21:
                    sl21 -= 1
                    if not sl21:
                        if rm21:
                            rm21 = 0
                            mmn_21()
                            if all_safe:
                                return
                if sl22:
                    sl22 -= 1
                    if not sl22:
                        if rm22:
                            rm22 = 0
                            mmn_22()
                            if all_safe:
                                return
                if sl23:
                    sl23 -= 1
                    if not sl23:
                        if rm23:
                            rm23 = 0
                            mmn_23()
                            if all_safe:
                                return
    def ms_15():
        global ms_15
        global st15
        global un15
        global sf15
        global ra1
        global ia1
        global sl6
        global sl7
        global sl14
        global sl22
        global sl23
        global rm6
        global rm7
        global rm14
        global rm22
        global rm23
        def ms_15():
            return
        st15 = 0
        un15 = 0
        sf15 = 1
        ra1, ia1 = ra1
        if w15:
            if not all_safe:
                if sl6:
                    sl6 -= 1
                    if not sl6:
                        if rm6:
                            rm6 = 0
                            mmn_6()
                            if all_safe:
                                return
                if sl7:
                    sl7 -= 1
                    if not sl7:
                        if rm7:
                            rm7 = 0
                            mmn_7()
                            if all_safe:
                                return
                if sl14:
                    sl14 -= 1
                    if not sl14:
                        if rm14:
                            rm14 = 0
                            mmn_14()
                            if all_safe:
                                return
                if sl22:
                    sl22 -= 1
                    if not sl22:
                        if rm22:
                            rm22 = 0
                            mmn_22()
                            if all_safe:
                                return
                if sl23:
                    sl23 -= 1
                    if not sl23:
                        if rm23:
                            rm23 = 0
                            mmn_23()
                            if all_safe:
                                return
    def ms_16():
        global ms_16
        global st16
        global un16
        global sf16
        global ra2
        global ia2
        global sl8
        global sl9
        global sl17
        global sl24
        global sl25
        global rm8
        global rm9
        global rm17
        global rm24
        global rm25
        def ms_16():
            return
        st16 = 0
        un16 = 0
        sf16 = 1
        ra2, ia2 = ra2
        if w16:
            if not all_safe:
                if sl8:
                    sl8 -= 1
                    if not sl8:
                        if rm8:
                            rm8 = 0
                            mmn_8()
                            if all_safe:
                                return
                if sl9:
                    sl9 -= 1
                    if not sl9:
                        if rm9:
                            rm9 = 0
                            mmn_9()
                            if all_safe:
                                return
                if sl17:
                    sl17 -= 1
                    if not sl17:
                        if rm17:
                            rm17 = 0
                            mmn_17()
                            if all_safe:
                                return
                if sl24:
                    sl24 -= 1
                    if not sl24:
                        if rm24:
                            rm24 = 0
                            mmn_24()
                            if all_safe:
                                return
                if sl25:
                    sl25 -= 1
                    if not sl25:
                        if rm25:
                            rm25 = 0
                            mmn_25()
                            if all_safe:
                                return
    def ms_17():
        global ms_17
        global st17
        global un17
        global sf17
        global ra2
        global ia2
        global sl8
        global sl9
        global sl10
        global sl16
        global sl18
        global sl24
        global sl25
        global sl26
        global rm8
        global rm9
        global rm10
        global rm16
        global rm18
        global rm24
        global rm25
        global rm26
        def ms_17():
            return
        st17 = 0
        un17 = 0
        sf17 = 1
        ra2, ia2 = ra2
        if w17:
            if not all_safe:
                if sl8:
                    sl8 -= 1
                    if not sl8:
                        if rm8:
                            rm8 = 0
                            mmn_8()
                            if all_safe:
                                return
                if sl9:
                    sl9 -= 1
                    if not sl9:
                        if rm9:
                            rm9 = 0
                            mmn_9()
                            if all_safe:
                                return
                if sl10:
                    sl10 -= 1
                    if not sl10:
                        if rm10:
                            rm10 = 0
                            mmn_10()
                            if all_safe:
                                return
                if sl16:
                    sl16 -= 1
                    if not sl16:
                        if rm16:
                            rm16 = 0
                            mmn_16()
                            if all_safe:
                                return
                if sl18:
                    sl18 -= 1
                    if not sl18:
                        if rm18:
                            rm18 = 0
                            mmn_18()
                            if all_safe:
                                return
                if sl24:
                    sl24 -= 1
                    if not sl24:
                        if rm24:
                            rm24 = 0
                            mmn_24()
                            if all_safe:
                                return
                if sl25:
                    sl25 -= 1
                    if not sl25:
                        if rm25:
                            rm25 = 0
                            mmn_25()
                            if all_safe:
                                return
                if sl26:
                    sl26 -= 1
                    if not sl26:
                        if rm26:
                            rm26 = 0
                            mmn_26()
                            if all_safe:
                                return
    def ms_18():
        global ms_18
        global st18
        global un18
        global sf18
        global ra2
        global ia2
        global sl9
        global sl10
        global sl11
        global sl17
        global sl19
        global sl25
        global sl26
        global sl27
        global rm9
        global rm10
        global rm11
        global rm17
        global rm19
        global rm25
        global rm26
        global rm27
        def ms_18():
            return
        st18 = 0
        un18 = 0
        sf18 = 1
        ra2, ia2 = ra2
        if w18:
            if not all_safe:
                if sl9:
                    sl9 -= 1
                    if not sl9:
                        if rm9:
                            rm9 = 0
                            mmn_9()
                            if all_safe:
                                return
                if sl10:
                    sl10 -= 1
                    if not sl10:
                        if rm10:
                            rm10 = 0
                            mmn_10()
                            if all_safe:
                                return
                if sl11:
                    sl11 -= 1
                    if not sl11:
                        if rm11:
                            rm11 = 0
                            mmn_11()
                            if all_safe:
                                return
                if sl17:
                    sl17 -= 1
                    if not sl17:
                        if rm17:
                            rm17 = 0
                            mmn_17()
                            if all_safe:
                                return
                if sl19:
                    sl19 -= 1
                    if not sl19:
                        if rm19:
                            rm19 = 0
                            mmn_19()
                            if all_safe:
                                return
                if sl25:
                    sl25 -= 1
                    if not sl25:
                        if rm25:
                            rm25 = 0
                            mmn_25()
                            if all_safe:
                                return
                if sl26:
                    sl26 -= 1
                    if not sl26:
                        if rm26:
                            rm26 = 0
                            mmn_26()
                            if all_safe:
                                return
                if sl27:
                    sl27 -= 1
                    if not sl27:
                        if rm27:
                            rm27 = 0
                            mmn_27()
                            if all_safe:
                                return
    def ms_19():
        global ms_19
        global st19
        global un19
        global sf19
        global ra2
        global ia2
        global sl10
        global sl11
        global sl12
        global sl18
        global sl20
        global sl26
        global sl27
        global sl28
        global rm10
        global rm11
        global rm12
        global rm18
        global rm20
        global rm26
        global rm27
        global rm28
        def ms_19():
            return
        st19 = 0
        un19 = 0
        sf19 = 1
        ra2, ia2 = ra2
        if w19:
            if not all_safe:
                if sl10:
                    sl10 -= 1
                    if not sl10:
                        if rm10:
                            rm10 = 0
                            mmn_10()
                            if all_safe:
                                return
                if sl11:
                    sl11 -= 1
                    if not sl11:
                        if rm11:
                            rm11 = 0
                            mmn_11()
                            if all_safe:
                                return
                if sl12:
                    sl12 -= 1
                    if not sl12:
                        if rm12:
                            rm12 = 0
                            mmn_12()
                            if all_safe:
                                return
                if sl18:
                    sl18 -= 1
                    if not sl18:
                        if rm18:
                            rm18 = 0
                            mmn_18()
                            if all_safe:
                                return
                if sl20:
                    sl20 -= 1
                    if not sl20:
                        if rm20:
                            rm20 = 0
                            mmn_20()
                            if all_safe:
                                return
                if sl26:
                    sl26 -= 1
                    if not sl26:
                        if rm26:
                            rm26 = 0
                            mmn_26()
                            if all_safe:
                                return
                if sl27:
                    sl27 -= 1
                    if not sl27:
                        if rm27:
                            rm27 = 0
                            mmn_27()
                            if all_safe:
                                return
                if sl28:
                    sl28 -= 1
                    if not sl28:
                        if rm28:
                            rm28 = 0
                            mmn_28()
                            if all_safe:
                                return
    def ms_20():
        global ms_20
        global st20
        global un20
        global sf20
        global ra2
        global ia2
        global sl11
        global sl12
        global sl13
        global sl19
        global sl21
        global sl27
        global sl28
        global sl29
        global rm11
        global rm12
        global rm13
        global rm19
        global rm21
        global rm27
        global rm28
        global rm29
        def ms_20():
            return
        st20 = 0
        un20 = 0
        sf20 = 1
        ra2, ia2 = ra2
        if w20:
            if not all_safe:
                if sl11:
                    sl11 -= 1
                    if not sl11:
                        if rm11:
                            rm11 = 0
                            mmn_11()
                            if all_safe:
                                return
                if sl12:
                    sl12 -= 1
                    if not sl12:
                        if rm12:
                            rm12 = 0
                            mmn_12()
                            if all_safe:
                                return
                if sl13:
                    sl13 -= 1
                    if not sl13:
                        if rm13:
                            rm13 = 0
                            mmn_13()
                            if all_safe:
                                return
                if sl19:
                    sl19 -= 1
                    if not sl19:
                        if rm19:
                            rm19 = 0
                            mmn_19()
                            if all_safe:
                                return
                if sl21:
                    sl21 -= 1
                    if not sl21:
                        if rm21:
                            rm21 = 0
                            mmn_21()
                            if all_safe:
                                return
                if sl27:
                    sl27 -= 1
                    if not sl27:
                        if rm27:
                            rm27 = 0
                            mmn_27()
                            if all_safe:
                                return
                if sl28:
                    sl28 -= 1
                    if not sl28:
                        if rm28:
                            rm28 = 0
                            mmn_28()
                            if all_safe:
                                return
                if sl29:
                    sl29 -= 1
                    if not sl29:
                        if rm29:
                            rm29 = 0
                            mmn_29()
                            if all_safe:
                                return
    def ms_21():
        global ms_21
        global st21
        global un21
        global sf21
        global ra2
        global ia2
        global sl12
        global sl13
        global sl14
        global sl20
        global sl22
        global sl28
        global sl29
        global sl30
        global rm12
        global rm13
        global rm14
        global rm20
        global rm22
        global rm28
        global rm29
        global rm30
        def ms_21():
            return
        st21 = 0
        un21 = 0
        sf21 = 1
        ra2, ia2 = ra2
        if w21:
            if not all_safe:
                if sl12:
                    sl12 -= 1
                    if not sl12:
                        if rm12:
                            rm12 = 0
                            mmn_12()
                            if all_safe:
                                return
                if sl13:
                    sl13 -= 1
                    if not sl13:
                        if rm13:
                            rm13 = 0
                            mmn_13()
                            if all_safe:
                                return
                if sl14:
                    sl14 -= 1
                    if not sl14:
                        if rm14:
                            rm14 = 0
                            mmn_14()
                            if all_safe:
                                return
                if sl20:
                    sl20 -= 1
                    if not sl20:
                        if rm20:
                            rm20 = 0
                            mmn_20()
                            if all_safe:
                                return
                if sl22:
                    sl22 -= 1
                    if not sl22:
                        if rm22:
                            rm22 = 0
                            mmn_22()
                            if all_safe:
                                return
                if sl28:
                    sl28 -= 1
                    if not sl28:
                        if rm28:
                            rm28 = 0
                            mmn_28()
                            if all_safe:
                                return
                if sl29:
                    sl29 -= 1
                    if not sl29:
                        if rm29:
                            rm29 = 0
                            mmn_29()
                            if all_safe:
                                return
                if sl30:
                    sl30 -= 1
                    if not sl30:
                        if rm30:
                            rm30 = 0
                            mmn_30()
                            if all_safe:
                                return
    def ms_22():
        global ms_22
        global st22
        global un22
        global sf22
        global ra2
        global ia2
        global sl13
        global sl14
        global sl15
        global sl21
        global sl23
        global sl29
        global sl30
        global sl31
        global rm13
        global rm14
        global rm15
        global rm21
        global rm23
        global rm29
        global rm30
        global rm31
        def ms_22():
            return
        st22 = 0
        un22 = 0
        sf22 = 1
        ra2, ia2 = ra2
        if w22:
            if not all_safe:
                if sl13:
                    sl13 -= 1
                    if not sl13:
                        if rm13:
                            rm13 = 0
                            mmn_13()
                            if all_safe:
                                return
                if sl14:
                    sl14 -= 1
                    if not sl14:
                        if rm14:
                            rm14 = 0
                            mmn_14()
                            if all_safe:
                                return
                if sl15:
                    sl15 -= 1
                    if not sl15:
                        if rm15:
                            rm15 = 0
                            mmn_15()
                            if all_safe:
                                return
                if sl21:
                    sl21 -= 1
                    if not sl21:
                        if rm21:
                            rm21 = 0
                            mmn_21()
                            if all_safe:
                                return
                if sl23:
                    sl23 -= 1
                    if not sl23:
                        if rm23:
                            rm23 = 0
                            mmn_23()
                            if all_safe:
                                return
                if sl29:
                    sl29 -= 1
                    if not sl29:
                        if rm29:
                            rm29 = 0
                            mmn_29()
                            if all_safe:
                                return
                if sl30:
                    sl30 -= 1
                    if not sl30:
                        if rm30:
                            rm30 = 0
                            mmn_30()
                            if all_safe:
                                return
                if sl31:
                    sl31 -= 1
                    if not sl31:
                        if rm31:
                            rm31 = 0
                            mmn_31()
                            if all_safe:
                                return
    def ms_23():
        global ms_23
        global st23
        global un23
        global sf23
        global ra2
        global ia2
        global sl14
        global sl15
        global sl22
        global sl30
        global sl31
        global rm14
        global rm15
        global rm22
        global rm30
        global rm31
        def ms_23():
            return
        st23 = 0
        un23 = 0
        sf23 = 1
        ra2, ia2 = ra2
        if w23:
            if not all_safe:
                if sl14:
                    sl14 -= 1
                    if not sl14:
                        if rm14:
                            rm14 = 0
                            mmn_14()
                            if all_safe:
                                return
                if sl15:
                    sl15 -= 1
                    if not sl15:
                        if rm15:
                            rm15 = 0
                            mmn_15()
                            if all_safe:
                                return
                if sl22:
                    sl22 -= 1
                    if not sl22:
                        if rm22:
                            rm22 = 0
                            mmn_22()
                            if all_safe:
                                return
                if sl30:
                    sl30 -= 1
                    if not sl30:
                        if rm30:
                            rm30 = 0
                            mmn_30()
                            if all_safe:
                                return
                if sl31:
                    sl31 -= 1
                    if not sl31:
                        if rm31:
                            rm31 = 0
                            mmn_31()
                            if all_safe:
                                return
    def ms_24():
        global ms_24
        global st24
        global un24
        global sf24
        global ra3
        global ia3
        global sl16
        global sl17
        global sl25
        global sl32
        global sl33
        global rm16
        global rm17
        global rm25
        global rm32
        global rm33
        def ms_24():
            return
        st24 = 0
        un24 = 0
        sf24 = 1
        ra3, ia3 = ra3
        if w24:
            if not all_safe:
                if sl16:
                    sl16 -= 1
                    if not sl16:
                        if rm16:
                            rm16 = 0
                            mmn_16()
                            if all_safe:
                                return
                if sl17:
                    sl17 -= 1
                    if not sl17:
                        if rm17:
                            rm17 = 0
                            mmn_17()
                            if all_safe:
                                return
                if sl25:
                    sl25 -= 1
                    if not sl25:
                        if rm25:
                            rm25 = 0
                            mmn_25()
                            if all_safe:
                                return
                if sl32:
                    sl32 -= 1
                    if not sl32:
                        if rm32:
                            rm32 = 0
                            mmn_32()
                            if all_safe:
                                return
                if sl33:
                    sl33 -= 1
                    if not sl33:
                        if rm33:
                            rm33 = 0
                            mmn_33()
                            if all_safe:
                                return
    def ms_25():
        global ms_25
        global st25
        global un25
        global sf25
        global ra3
        global ia3
        global sl16
        global sl17
        global sl18
        global sl24
        global sl26
        global sl32
        global sl33
        global sl34
        global rm16
        global rm17
        global rm18
        global rm24
        global rm26
        global rm32
        global rm33
        global rm34
        def ms_25():
            return
        st25 = 0
        un25 = 0
        sf25 = 1
        ra3, ia3 = ra3
        if w25:
            if not all_safe:
                if sl16:
                    sl16 -= 1
                    if not sl16:
                        if rm16:
                            rm16 = 0
                            mmn_16()
                            if all_safe:
                                return
                if sl17:
                    sl17 -= 1
                    if not sl17:
                        if rm17:
                            rm17 = 0
                            mmn_17()
                            if all_safe:
                                return
                if sl18:
                    sl18 -= 1
                    if not sl18:
                        if rm18:
                            rm18 = 0
                            mmn_18()
                            if all_safe:
                                return
                if sl24:
                    sl24 -= 1
                    if not sl24:
                        if rm24:
                            rm24 = 0
                            mmn_24()
                            if all_safe:
                                return
                if sl26:
                    sl26 -= 1
                    if not sl26:
                        if rm26:
                            rm26 = 0
                            mmn_26()
                            if all_safe:
                                return
                if sl32:
                    sl32 -= 1
                    if not sl32:
                        if rm32:
                            rm32 = 0
                            mmn_32()
                            if all_safe:
                                return
                if sl33:
                    sl33 -= 1
                    if not sl33:
                        if rm33:
                            rm33 = 0
                            mmn_33()
                            if all_safe:
                                return
                if sl34:
                    sl34 -= 1
                    if not sl34:
                        if rm34:
                            rm34 = 0
                            mmn_34()
                            if all_safe:
                                return
    def ms_26():
        global ms_26
        global st26
        global un26
        global sf26
        global ra3
        global ia3
        global sl17
        global sl18
        global sl19
        global sl25
        global sl27
        global sl33
        global sl34
        global sl35
        global rm17
        global rm18
        global rm19
        global rm25
        global rm27
        global rm33
        global rm34
        global rm35
        def ms_26():
            return
        st26 = 0
        un26 = 0
        sf26 = 1
        ra3, ia3 = ra3
        if w26:
            if not all_safe:
                if sl17:
                    sl17 -= 1
                    if not sl17:
                        if rm17:
                            rm17 = 0
                            mmn_17()
                            if all_safe:
                                return
                if sl18:
                    sl18 -= 1
                    if not sl18:
                        if rm18:
                            rm18 = 0
                            mmn_18()
                            if all_safe:
                                return
                if sl19:
                    sl19 -= 1
                    if not sl19:
                        if rm19:
                            rm19 = 0
                            mmn_19()
                            if all_safe:
                                return
                if sl25:
                    sl25 -= 1
                    if not sl25:
                        if rm25:
                            rm25 = 0
                            mmn_25()
                            if all_safe:
                                return
                if sl27:
                    sl27 -= 1
                    if not sl27:
                        if rm27:
                            rm27 = 0
                            mmn_27()
                            if all_safe:
                                return
                if sl33:
                    sl33 -= 1
                    if not sl33:
                        if rm33:
                            rm33 = 0
                            mmn_33()
                            if all_safe:
                                return
                if sl34:
                    sl34 -= 1
                    if not sl34:
                        if rm34:
                            rm34 = 0
                            mmn_34()
                            if all_safe:
                                return
                if sl35:
                    sl35 -= 1
                    if not sl35:
                        if rm35:
                            rm35 = 0
                            mmn_35()
                            if all_safe:
                                return
    def ms_27():
        global ms_27
        global st27
        global un27
        global sf27
        global ra3
        global ia3
        global sl18
        global sl19
        global sl20
        global sl26
        global sl28
        global sl34
        global sl35
        global sl36
        global rm18
        global rm19
        global rm20
        global rm26
        global rm28
        global rm34
        global rm35
        global rm36
        def ms_27():
            return
        st27 = 0
        un27 = 0
        sf27 = 1
        ra3, ia3 = ra3
        if w27:
            if not all_safe:
                if sl18:
                    sl18 -= 1
                    if not sl18:
                        if rm18:
                            rm18 = 0
                            mmn_18()
                            if all_safe:
                                return
                if sl19:
                    sl19 -= 1
                    if not sl19:
                        if rm19:
                            rm19 = 0
                            mmn_19()
                            if all_safe:
                                return
                if sl20:
                    sl20 -= 1
                    if not sl20:
                        if rm20:
                            rm20 = 0
                            mmn_20()
                            if all_safe:
                                return
                if sl26:
                    sl26 -= 1
                    if not sl26:
                        if rm26:
                            rm26 = 0
                            mmn_26()
                            if all_safe:
                                return
                if sl28:
                    sl28 -= 1
                    if not sl28:
                        if rm28:
                            rm28 = 0
                            mmn_28()
                            if all_safe:
                                return
                if sl34:
                    sl34 -= 1
                    if not sl34:
                        if rm34:
                            rm34 = 0
                            mmn_34()
                            if all_safe:
                                return
                if sl35:
                    sl35 -= 1
                    if not sl35:
                        if rm35:
                            rm35 = 0
                            mmn_35()
                            if all_safe:
                                return
                if sl36:
                    sl36 -= 1
                    if not sl36:
                        if rm36:
                            rm36 = 0
                            mmn_36()
                            if all_safe:
                                return
    def ms_28():
        global ms_28
        global st28
        global un28
        global sf28
        global ra3
        global ia3
        global sl19
        global sl20
        global sl21
        global sl27
        global sl29
        global sl35
        global sl36
        global sl37
        global rm19
        global rm20
        global rm21
        global rm27
        global rm29
        global rm35
        global rm36
        global rm37
        def ms_28():
            return
        st28 = 0
        un28 = 0
        sf28 = 1
        ra3, ia3 = ra3
        if w28:
            if not all_safe:
                if sl19:
                    sl19 -= 1
                    if not sl19:
                        if rm19:
                            rm19 = 0
                            mmn_19()
                            if all_safe:
                                return
                if sl20:
                    sl20 -= 1
                    if not sl20:
                        if rm20:
                            rm20 = 0
                            mmn_20()
                            if all_safe:
                                return
                if sl21:
                    sl21 -= 1
                    if not sl21:
                        if rm21:
                            rm21 = 0
                            mmn_21()
                            if all_safe:
                                return
                if sl27:
                    sl27 -= 1
                    if not sl27:
                        if rm27:
                            rm27 = 0
                            mmn_27()
                            if all_safe:
                                return
                if sl29:
                    sl29 -= 1
                    if not sl29:
                        if rm29:
                            rm29 = 0
                            mmn_29()
                            if all_safe:
                                return
                if sl35:
                    sl35 -= 1
                    if not sl35:
                        if rm35:
                            rm35 = 0
                            mmn_35()
                            if all_safe:
                                return
                if sl36:
                    sl36 -= 1
                    if not sl36:
                        if rm36:
                            rm36 = 0
                            mmn_36()
                            if all_safe:
                                return
                if sl37:
                    sl37 -= 1
                    if not sl37:
                        if rm37:
                            rm37 = 0
                            mmn_37()
                            if all_safe:
                                return
    def ms_29():
        global ms_29
        global st29
        global un29
        global sf29
        global ra3
        global ia3
        global sl20
        global sl21
        global sl22
        global sl28
        global sl30
        global sl36
        global sl37
        global sl38
        global rm20
        global rm21
        global rm22
        global rm28
        global rm30
        global rm36
        global rm37
        global rm38
        def ms_29():
            return
        st29 = 0
        un29 = 0
        sf29 = 1
        ra3, ia3 = ra3
        if w29:
            if not all_safe:
                if sl20:
                    sl20 -= 1
                    if not sl20:
                        if rm20:
                            rm20 = 0
                            mmn_20()
                            if all_safe:
                                return
                if sl21:
                    sl21 -= 1
                    if not sl21:
                        if rm21:
                            rm21 = 0
                            mmn_21()
                            if all_safe:
                                return
                if sl22:
                    sl22 -= 1
                    if not sl22:
                        if rm22:
                            rm22 = 0
                            mmn_22()
                            if all_safe:
                                return
                if sl28:
                    sl28 -= 1
                    if not sl28:
                        if rm28:
                            rm28 = 0
                            mmn_28()
                            if all_safe:
                                return
                if sl30:
                    sl30 -= 1
                    if not sl30:
                        if rm30:
                            rm30 = 0
                            mmn_30()
                            if all_safe:
                                return
                if sl36:
                    sl36 -= 1
                    if not sl36:
                        if rm36:
                            rm36 = 0
                            mmn_36()
                            if all_safe:
                                return
                if sl37:
                    sl37 -= 1
                    if not sl37:
                        if rm37:
                            rm37 = 0
                            mmn_37()
                            if all_safe:
                                return
                if sl38:
                    sl38 -= 1
                    if not sl38:
                        if rm38:
                            rm38 = 0
                            mmn_38()
                            if all_safe:
                                return
    def ms_30():
        global ms_30
        global st30
        global un30
        global sf30
        global ra3
        global ia3
        global sl21
        global sl22
        global sl23
        global sl29
        global sl31
        global sl37
        global sl38
        global sl39
        global rm21
        global rm22
        global rm23
        global rm29
        global rm31
        global rm37
        global rm38
        global rm39
        def ms_30():
            return
        st30 = 0
        un30 = 0
        sf30 = 1
        ra3, ia3 = ra3
        if w30:
            if not all_safe:
                if sl21:
                    sl21 -= 1
                    if not sl21:
                        if rm21:
                            rm21 = 0
                            mmn_21()
                            if all_safe:
                                return
                if sl22:
                    sl22 -= 1
                    if not sl22:
                        if rm22:
                            rm22 = 0
                            mmn_22()
                            if all_safe:
                                return
                if sl23:
                    sl23 -= 1
                    if not sl23:
                        if rm23:
                            rm23 = 0
                            mmn_23()
                            if all_safe:
                                return
                if sl29:
                    sl29 -= 1
                    if not sl29:
                        if rm29:
                            rm29 = 0
                            mmn_29()
                            if all_safe:
                                return
                if sl31:
                    sl31 -= 1
                    if not sl31:
                        if rm31:
                            rm31 = 0
                            mmn_31()
                            if all_safe:
                                return
                if sl37:
                    sl37 -= 1
                    if not sl37:
                        if rm37:
                            rm37 = 0
                            mmn_37()
                            if all_safe:
                                return
                if sl38:
                    sl38 -= 1
                    if not sl38:
                        if rm38:
                            rm38 = 0
                            mmn_38()
                            if all_safe:
                                return
                if sl39:
                    sl39 -= 1
                    if not sl39:
                        if rm39:
                            rm39 = 0
                            mmn_39()
                            if all_safe:
                                return
    def ms_31():
        global ms_31
        global st31
        global un31
        global sf31
        global ra3
        global ia3
        global sl22
        global sl23
        global sl30
        global sl38
        global sl39
        global rm22
        global rm23
        global rm30
        global rm38
        global rm39
        def ms_31():
            return
        st31 = 0
        un31 = 0
        sf31 = 1
        ra3, ia3 = ra3
        if w31:
            if not all_safe:
                if sl22:
                    sl22 -= 1
                    if not sl22:
                        if rm22:
                            rm22 = 0
                            mmn_22()
                            if all_safe:
                                return
                if sl23:
                    sl23 -= 1
                    if not sl23:
                        if rm23:
                            rm23 = 0
                            mmn_23()
                            if all_safe:
                                return
                if sl30:
                    sl30 -= 1
                    if not sl30:
                        if rm30:
                            rm30 = 0
                            mmn_30()
                            if all_safe:
                                return
                if sl38:
                    sl38 -= 1
                    if not sl38:
                        if rm38:
                            rm38 = 0
                            mmn_38()
                            if all_safe:
                                return
                if sl39:
                    sl39 -= 1
                    if not sl39:
                        if rm39:
                            rm39 = 0
                            mmn_39()
                            if all_safe:
                                return
    def ms_32():
        global ms_32
        global st32
        global un32
        global sf32
        global ra4
        global ia4
        global sl24
        global sl25
        global sl33
        global sl40
        global sl41
        global rm24
        global rm25
        global rm33
        global rm40
        global rm41
        def ms_32():
            return
        st32 = 0
        un32 = 0
        sf32 = 1
        ra4, ia4 = ra4
        if w32:
            if not all_safe:
                if sl24:
                    sl24 -= 1
                    if not sl24:
                        if rm24:
                            rm24 = 0
                            mmn_24()
                            if all_safe:
                                return
                if sl25:
                    sl25 -= 1
                    if not sl25:
                        if rm25:
                            rm25 = 0
                            mmn_25()
                            if all_safe:
                                return
                if sl33:
                    sl33 -= 1
                    if not sl33:
                        if rm33:
                            rm33 = 0
                            mmn_33()
                            if all_safe:
                                return
                if sl40:
                    sl40 -= 1
                    if not sl40:
                        if rm40:
                            rm40 = 0
                            mmn_40()
                            if all_safe:
                                return
                if sl41:
                    sl41 -= 1
                    if not sl41:
                        if rm41:
                            rm41 = 0
                            mmn_41()
                            if all_safe:
                                return
    def ms_33():
        global ms_33
        global st33
        global un33
        global sf33
        global ra4
        global ia4
        global sl24
        global sl25
        global sl26
        global sl32
        global sl34
        global sl40
        global sl41
        global sl42
        global rm24
        global rm25
        global rm26
        global rm32
        global rm34
        global rm40
        global rm41
        global rm42
        def ms_33():
            return
        st33 = 0
        un33 = 0
        sf33 = 1
        ra4, ia4 = ra4
        if w33:
            if not all_safe:
                if sl24:
                    sl24 -= 1
                    if not sl24:
                        if rm24:
                            rm24 = 0
                            mmn_24()
                            if all_safe:
                                return
                if sl25:
                    sl25 -= 1
                    if not sl25:
                        if rm25:
                            rm25 = 0
                            mmn_25()
                            if all_safe:
                                return
                if sl26:
                    sl26 -= 1
                    if not sl26:
                        if rm26:
                            rm26 = 0
                            mmn_26()
                            if all_safe:
                                return
                if sl32:
                    sl32 -= 1
                    if not sl32:
                        if rm32:
                            rm32 = 0
                            mmn_32()
                            if all_safe:
                                return
                if sl34:
                    sl34 -= 1
                    if not sl34:
                        if rm34:
                            rm34 = 0
                            mmn_34()
                            if all_safe:
                                return
                if sl40:
                    sl40 -= 1
                    if not sl40:
                        if rm40:
                            rm40 = 0
                            mmn_40()
                            if all_safe:
                                return
                if sl41:
                    sl41 -= 1
                    if not sl41:
                        if rm41:
                            rm41 = 0
                            mmn_41()
                            if all_safe:
                                return
                if sl42:
                    sl42 -= 1
                    if not sl42:
                        if rm42:
                            rm42 = 0
                            mmn_42()
                            if all_safe:
                                return
    def ms_34():
        global ms_34
        global st34
        global un34
        global sf34
        global ra4
        global ia4
        global sl25
        global sl26
        global sl27
        global sl33
        global sl35
        global sl41
        global sl42
        global sl43
        global rm25
        global rm26
        global rm27
        global rm33
        global rm35
        global rm41
        global rm42
        global rm43
        def ms_34():
            return
        st34 = 0
        un34 = 0
        sf34 = 1
        ra4, ia4 = ra4
        if w34:
            if not all_safe:
                if sl25:
                    sl25 -= 1
                    if not sl25:
                        if rm25:
                            rm25 = 0
                            mmn_25()
                            if all_safe:
                                return
                if sl26:
                    sl26 -= 1
                    if not sl26:
                        if rm26:
                            rm26 = 0
                            mmn_26()
                            if all_safe:
                                return
                if sl27:
                    sl27 -= 1
                    if not sl27:
                        if rm27:
                            rm27 = 0
                            mmn_27()
                            if all_safe:
                                return
                if sl33:
                    sl33 -= 1
                    if not sl33:
                        if rm33:
                            rm33 = 0
                            mmn_33()
                            if all_safe:
                                return
                if sl35:
                    sl35 -= 1
                    if not sl35:
                        if rm35:
                            rm35 = 0
                            mmn_35()
                            if all_safe:
                                return
                if sl41:
                    sl41 -= 1
                    if not sl41:
                        if rm41:
                            rm41 = 0
                            mmn_41()
                            if all_safe:
                                return
                if sl42:
                    sl42 -= 1
                    if not sl42:
                        if rm42:
                            rm42 = 0
                            mmn_42()
                            if all_safe:
                                return
                if sl43:
                    sl43 -= 1
                    if not sl43:
                        if rm43:
                            rm43 = 0
                            mmn_43()
                            if all_safe:
                                return
    def ms_35():
        global ms_35
        global st35
        global un35
        global sf35
        global ra4
        global ia4
        global sl26
        global sl27
        global sl28
        global sl34
        global sl36
        global sl42
        global sl43
        global sl44
        global rm26
        global rm27
        global rm28
        global rm34
        global rm36
        global rm42
        global rm43
        global rm44
        def ms_35():
            return
        st35 = 0
        un35 = 0
        sf35 = 1
        ra4, ia4 = ra4
        if w35:
            if not all_safe:
                if sl26:
                    sl26 -= 1
                    if not sl26:
                        if rm26:
                            rm26 = 0
                            mmn_26()
                            if all_safe:
                                return
                if sl27:
                    sl27 -= 1
                    if not sl27:
                        if rm27:
                            rm27 = 0
                            mmn_27()
                            if all_safe:
                                return
                if sl28:
                    sl28 -= 1
                    if not sl28:
                        if rm28:
                            rm28 = 0
                            mmn_28()
                            if all_safe:
                                return
                if sl34:
                    sl34 -= 1
                    if not sl34:
                        if rm34:
                            rm34 = 0
                            mmn_34()
                            if all_safe:
                                return
                if sl36:
                    sl36 -= 1
                    if not sl36:
                        if rm36:
                            rm36 = 0
                            mmn_36()
                            if all_safe:
                                return
                if sl42:
                    sl42 -= 1
                    if not sl42:
                        if rm42:
                            rm42 = 0
                            mmn_42()
                            if all_safe:
                                return
                if sl43:
                    sl43 -= 1
                    if not sl43:
                        if rm43:
                            rm43 = 0
                            mmn_43()
                            if all_safe:
                                return
                if sl44:
                    sl44 -= 1
                    if not sl44:
                        if rm44:
                            rm44 = 0
                            mmn_44()
                            if all_safe:
                                return
    def ms_36():
        global ms_36
        global st36
        global un36
        global sf36
        global ra4
        global ia4
        global sl27
        global sl28
        global sl29
        global sl35
        global sl37
        global sl43
        global sl44
        global sl45
        global rm27
        global rm28
        global rm29
        global rm35
        global rm37
        global rm43
        global rm44
        global rm45
        def ms_36():
            return
        st36 = 0
        un36 = 0
        sf36 = 1
        ra4, ia4 = ra4
        if w36:
            if not all_safe:
                if sl27:
                    sl27 -= 1
                    if not sl27:
                        if rm27:
                            rm27 = 0
                            mmn_27()
                            if all_safe:
                                return
                if sl28:
                    sl28 -= 1
                    if not sl28:
                        if rm28:
                            rm28 = 0
                            mmn_28()
                            if all_safe:
                                return
                if sl29:
                    sl29 -= 1
                    if not sl29:
                        if rm29:
                            rm29 = 0
                            mmn_29()
                            if all_safe:
                                return
                if sl35:
                    sl35 -= 1
                    if not sl35:
                        if rm35:
                            rm35 = 0
                            mmn_35()
                            if all_safe:
                                return
                if sl37:
                    sl37 -= 1
                    if not sl37:
                        if rm37:
                            rm37 = 0
                            mmn_37()
                            if all_safe:
                                return
                if sl43:
                    sl43 -= 1
                    if not sl43:
                        if rm43:
                            rm43 = 0
                            mmn_43()
                            if all_safe:
                                return
                if sl44:
                    sl44 -= 1
                    if not sl44:
                        if rm44:
                            rm44 = 0
                            mmn_44()
                            if all_safe:
                                return
                if sl45:
                    sl45 -= 1
                    if not sl45:
                        if rm45:
                            rm45 = 0
                            mmn_45()
                            if all_safe:
                                return
    def ms_37():
        global ms_37
        global st37
        global un37
        global sf37
        global ra4
        global ia4
        global sl28
        global sl29
        global sl30
        global sl36
        global sl38
        global sl44
        global sl45
        global sl46
        global rm28
        global rm29
        global rm30
        global rm36
        global rm38
        global rm44
        global rm45
        global rm46
        def ms_37():
            return
        st37 = 0
        un37 = 0
        sf37 = 1
        ra4, ia4 = ra4
        if w37:
            if not all_safe:
                if sl28:
                    sl28 -= 1
                    if not sl28:
                        if rm28:
                            rm28 = 0
                            mmn_28()
                            if all_safe:
                                return
                if sl29:
                    sl29 -= 1
                    if not sl29:
                        if rm29:
                            rm29 = 0
                            mmn_29()
                            if all_safe:
                                return
                if sl30:
                    sl30 -= 1
                    if not sl30:
                        if rm30:
                            rm30 = 0
                            mmn_30()
                            if all_safe:
                                return
                if sl36:
                    sl36 -= 1
                    if not sl36:
                        if rm36:
                            rm36 = 0
                            mmn_36()
                            if all_safe:
                                return
                if sl38:
                    sl38 -= 1
                    if not sl38:
                        if rm38:
                            rm38 = 0
                            mmn_38()
                            if all_safe:
                                return
                if sl44:
                    sl44 -= 1
                    if not sl44:
                        if rm44:
                            rm44 = 0
                            mmn_44()
                            if all_safe:
                                return
                if sl45:
                    sl45 -= 1
                    if not sl45:
                        if rm45:
                            rm45 = 0
                            mmn_45()
                            if all_safe:
                                return
                if sl46:
                    sl46 -= 1
                    if not sl46:
                        if rm46:
                            rm46 = 0
                            mmn_46()
                            if all_safe:
                                return
    def ms_38():
        global ms_38
        global st38
        global un38
        global sf38
        global ra4
        global ia4
        global sl29
        global sl30
        global sl31
        global sl37
        global sl39
        global sl45
        global sl46
        global sl47
        global rm29
        global rm30
        global rm31
        global rm37
        global rm39
        global rm45
        global rm46
        global rm47
        def ms_38():
            return
        st38 = 0
        un38 = 0
        sf38 = 1
        ra4, ia4 = ra4
        if w38:
            if not all_safe:
                if sl29:
                    sl29 -= 1
                    if not sl29:
                        if rm29:
                            rm29 = 0
                            mmn_29()
                            if all_safe:
                                return
                if sl30:
                    sl30 -= 1
                    if not sl30:
                        if rm30:
                            rm30 = 0
                            mmn_30()
                            if all_safe:
                                return
                if sl31:
                    sl31 -= 1
                    if not sl31:
                        if rm31:
                            rm31 = 0
                            mmn_31()
                            if all_safe:
                                return
                if sl37:
                    sl37 -= 1
                    if not sl37:
                        if rm37:
                            rm37 = 0
                            mmn_37()
                            if all_safe:
                                return
                if sl39:
                    sl39 -= 1
                    if not sl39:
                        if rm39:
                            rm39 = 0
                            mmn_39()
                            if all_safe:
                                return
                if sl45:
                    sl45 -= 1
                    if not sl45:
                        if rm45:
                            rm45 = 0
                            mmn_45()
                            if all_safe:
                                return
                if sl46:
                    sl46 -= 1
                    if not sl46:
                        if rm46:
                            rm46 = 0
                            mmn_46()
                            if all_safe:
                                return
                if sl47:
                    sl47 -= 1
                    if not sl47:
                        if rm47:
                            rm47 = 0
                            mmn_47()
                            if all_safe:
                                return
    def ms_39():
        global ms_39
        global st39
        global un39
        global sf39
        global ra4
        global ia4
        global sl30
        global sl31
        global sl38
        global sl46
        global sl47
        global rm30
        global rm31
        global rm38
        global rm46
        global rm47
        def ms_39():
            return
        st39 = 0
        un39 = 0
        sf39 = 1
        ra4, ia4 = ra4
        if w39:
            if not all_safe:
                if sl30:
                    sl30 -= 1
                    if not sl30:
                        if rm30:
                            rm30 = 0
                            mmn_30()
                            if all_safe:
                                return
                if sl31:
                    sl31 -= 1
                    if not sl31:
                        if rm31:
                            rm31 = 0
                            mmn_31()
                            if all_safe:
                                return
                if sl38:
                    sl38 -= 1
                    if not sl38:
                        if rm38:
                            rm38 = 0
                            mmn_38()
                            if all_safe:
                                return
                if sl46:
                    sl46 -= 1
                    if not sl46:
                        if rm46:
                            rm46 = 0
                            mmn_46()
                            if all_safe:
                                return
                if sl47:
                    sl47 -= 1
                    if not sl47:
                        if rm47:
                            rm47 = 0
                            mmn_47()
                            if all_safe:
                                return
    def ms_40():
        global ms_40
        global st40
        global un40
        global sf40
        global ra5
        global ia5
        global sl32
        global sl33
        global sl41
        global sl48
        global sl49
        global rm32
        global rm33
        global rm41
        global rm48
        global rm49
        def ms_40():
            return
        st40 = 0
        un40 = 0
        sf40 = 1
        ra5, ia5 = ra5
        if w40:
            if not all_safe:
                if sl32:
                    sl32 -= 1
                    if not sl32:
                        if rm32:
                            rm32 = 0
                            mmn_32()
                            if all_safe:
                                return
                if sl33:
                    sl33 -= 1
                    if not sl33:
                        if rm33:
                            rm33 = 0
                            mmn_33()
                            if all_safe:
                                return
                if sl41:
                    sl41 -= 1
                    if not sl41:
                        if rm41:
                            rm41 = 0
                            mmn_41()
                            if all_safe:
                                return
                if sl48:
                    sl48 -= 1
                    if not sl48:
                        if rm48:
                            rm48 = 0
                            mmn_48()
                            if all_safe:
                                return
                if sl49:
                    sl49 -= 1
                    if not sl49:
                        if rm49:
                            rm49 = 0
                            mmn_49()
                            if all_safe:
                                return
    def ms_41():
        global ms_41
        global st41
        global un41
        global sf41
        global ra5
        global ia5
        global sl32
        global sl33
        global sl34
        global sl40
        global sl42
        global sl48
        global sl49
        global sl50
        global rm32
        global rm33
        global rm34
        global rm40
        global rm42
        global rm48
        global rm49
        global rm50
        def ms_41():
            return
        st41 = 0
        un41 = 0
        sf41 = 1
        ra5, ia5 = ra5
        if w41:
            if not all_safe:
                if sl32:
                    sl32 -= 1
                    if not sl32:
                        if rm32:
                            rm32 = 0
                            mmn_32()
                            if all_safe:
                                return
                if sl33:
                    sl33 -= 1
                    if not sl33:
                        if rm33:
                            rm33 = 0
                            mmn_33()
                            if all_safe:
                                return
                if sl34:
                    sl34 -= 1
                    if not sl34:
                        if rm34:
                            rm34 = 0
                            mmn_34()
                            if all_safe:
                                return
                if sl40:
                    sl40 -= 1
                    if not sl40:
                        if rm40:
                            rm40 = 0
                            mmn_40()
                            if all_safe:
                                return
                if sl42:
                    sl42 -= 1
                    if not sl42:
                        if rm42:
                            rm42 = 0
                            mmn_42()
                            if all_safe:
                                return
                if sl48:
                    sl48 -= 1
                    if not sl48:
                        if rm48:
                            rm48 = 0
                            mmn_48()
                            if all_safe:
                                return
                if sl49:
                    sl49 -= 1
                    if not sl49:
                        if rm49:
                            rm49 = 0
                            mmn_49()
                            if all_safe:
                                return
                if sl50:
                    sl50 -= 1
                    if not sl50:
                        if rm50:
                            rm50 = 0
                            mmn_50()
                            if all_safe:
                                return
    def ms_42():
        global ms_42
        global st42
        global un42
        global sf42
        global ra5
        global ia5
        global sl33
        global sl34
        global sl35
        global sl41
        global sl43
        global sl49
        global sl50
        global sl51
        global rm33
        global rm34
        global rm35
        global rm41
        global rm43
        global rm49
        global rm50
        global rm51
        def ms_42():
            return
        st42 = 0
        un42 = 0
        sf42 = 1
        ra5, ia5 = ra5
        if w42:
            if not all_safe:
                if sl33:
                    sl33 -= 1
                    if not sl33:
                        if rm33:
                            rm33 = 0
                            mmn_33()
                            if all_safe:
                                return
                if sl34:
                    sl34 -= 1
                    if not sl34:
                        if rm34:
                            rm34 = 0
                            mmn_34()
                            if all_safe:
                                return
                if sl35:
                    sl35 -= 1
                    if not sl35:
                        if rm35:
                            rm35 = 0
                            mmn_35()
                            if all_safe:
                                return
                if sl41:
                    sl41 -= 1
                    if not sl41:
                        if rm41:
                            rm41 = 0
                            mmn_41()
                            if all_safe:
                                return
                if sl43:
                    sl43 -= 1
                    if not sl43:
                        if rm43:
                            rm43 = 0
                            mmn_43()
                            if all_safe:
                                return
                if sl49:
                    sl49 -= 1
                    if not sl49:
                        if rm49:
                            rm49 = 0
                            mmn_49()
                            if all_safe:
                                return
                if sl50:
                    sl50 -= 1
                    if not sl50:
                        if rm50:
                            rm50 = 0
                            mmn_50()
                            if all_safe:
                                return
                if sl51:
                    sl51 -= 1
                    if not sl51:
                        if rm51:
                            rm51 = 0
                            mmn_51()
                            if all_safe:
                                return
    def ms_43():
        global ms_43
        global st43
        global un43
        global sf43
        global ra5
        global ia5
        global sl34
        global sl35
        global sl36
        global sl42
        global sl44
        global sl50
        global sl51
        global sl52
        global rm34
        global rm35
        global rm36
        global rm42
        global rm44
        global rm50
        global rm51
        global rm52
        def ms_43():
            return
        st43 = 0
        un43 = 0
        sf43 = 1
        ra5, ia5 = ra5
        if w43:
            if not all_safe:
                if sl34:
                    sl34 -= 1
                    if not sl34:
                        if rm34:
                            rm34 = 0
                            mmn_34()
                            if all_safe:
                                return
                if sl35:
                    sl35 -= 1
                    if not sl35:
                        if rm35:
                            rm35 = 0
                            mmn_35()
                            if all_safe:
                                return
                if sl36:
                    sl36 -= 1
                    if not sl36:
                        if rm36:
                            rm36 = 0
                            mmn_36()
                            if all_safe:
                                return
                if sl42:
                    sl42 -= 1
                    if not sl42:
                        if rm42:
                            rm42 = 0
                            mmn_42()
                            if all_safe:
                                return
                if sl44:
                    sl44 -= 1
                    if not sl44:
                        if rm44:
                            rm44 = 0
                            mmn_44()
                            if all_safe:
                                return
                if sl50:
                    sl50 -= 1
                    if not sl50:
                        if rm50:
                            rm50 = 0
                            mmn_50()
                            if all_safe:
                                return
                if sl51:
                    sl51 -= 1
                    if not sl51:
                        if rm51:
                            rm51 = 0
                            mmn_51()
                            if all_safe:
                                return
                if sl52:
                    sl52 -= 1
                    if not sl52:
                        if rm52:
                            rm52 = 0
                            mmn_52()
                            if all_safe:
                                return
    def ms_44():
        global ms_44
        global st44
        global un44
        global sf44
        global ra5
        global ia5
        global sl35
        global sl36
        global sl37
        global sl43
        global sl45
        global sl51
        global sl52
        global sl53
        global rm35
        global rm36
        global rm37
        global rm43
        global rm45
        global rm51
        global rm52
        global rm53
        def ms_44():
            return
        st44 = 0
        un44 = 0
        sf44 = 1
        ra5, ia5 = ra5
        if w44:
            if not all_safe:
                if sl35:
                    sl35 -= 1
                    if not sl35:
                        if rm35:
                            rm35 = 0
                            mmn_35()
                            if all_safe:
                                return
                if sl36:
                    sl36 -= 1
                    if not sl36:
                        if rm36:
                            rm36 = 0
                            mmn_36()
                            if all_safe:
                                return
                if sl37:
                    sl37 -= 1
                    if not sl37:
                        if rm37:
                            rm37 = 0
                            mmn_37()
                            if all_safe:
                                return
                if sl43:
                    sl43 -= 1
                    if not sl43:
                        if rm43:
                            rm43 = 0
                            mmn_43()
                            if all_safe:
                                return
                if sl45:
                    sl45 -= 1
                    if not sl45:
                        if rm45:
                            rm45 = 0
                            mmn_45()
                            if all_safe:
                                return
                if sl51:
                    sl51 -= 1
                    if not sl51:
                        if rm51:
                            rm51 = 0
                            mmn_51()
                            if all_safe:
                                return
                if sl52:
                    sl52 -= 1
                    if not sl52:
                        if rm52:
                            rm52 = 0
                            mmn_52()
                            if all_safe:
                                return
                if sl53:
                    sl53 -= 1
                    if not sl53:
                        if rm53:
                            rm53 = 0
                            mmn_53()
                            if all_safe:
                                return
    def ms_45():
        global ms_45
        global st45
        global un45
        global sf45
        global ra5
        global ia5
        global sl36
        global sl37
        global sl38
        global sl44
        global sl46
        global sl52
        global sl53
        global sl54
        global rm36
        global rm37
        global rm38
        global rm44
        global rm46
        global rm52
        global rm53
        global rm54
        def ms_45():
            return
        st45 = 0
        un45 = 0
        sf45 = 1
        ra5, ia5 = ra5
        if w45:
            if not all_safe:
                if sl36:
                    sl36 -= 1
                    if not sl36:
                        if rm36:
                            rm36 = 0
                            mmn_36()
                            if all_safe:
                                return
                if sl37:
                    sl37 -= 1
                    if not sl37:
                        if rm37:
                            rm37 = 0
                            mmn_37()
                            if all_safe:
                                return
                if sl38:
                    sl38 -= 1
                    if not sl38:
                        if rm38:
                            rm38 = 0
                            mmn_38()
                            if all_safe:
                                return
                if sl44:
                    sl44 -= 1
                    if not sl44:
                        if rm44:
                            rm44 = 0
                            mmn_44()
                            if all_safe:
                                return
                if sl46:
                    sl46 -= 1
                    if not sl46:
                        if rm46:
                            rm46 = 0
                            mmn_46()
                            if all_safe:
                                return
                if sl52:
                    sl52 -= 1
                    if not sl52:
                        if rm52:
                            rm52 = 0
                            mmn_52()
                            if all_safe:
                                return
                if sl53:
                    sl53 -= 1
                    if not sl53:
                        if rm53:
                            rm53 = 0
                            mmn_53()
                            if all_safe:
                                return
                if sl54:
                    sl54 -= 1
                    if not sl54:
                        if rm54:
                            rm54 = 0
                            mmn_54()
                            if all_safe:
                                return
    def ms_46():
        global ms_46
        global st46
        global un46
        global sf46
        global ra5
        global ia5
        global sl37
        global sl38
        global sl39
        global sl45
        global sl47
        global sl53
        global sl54
        global sl55
        global rm37
        global rm38
        global rm39
        global rm45
        global rm47
        global rm53
        global rm54
        global rm55
        def ms_46():
            return
        st46 = 0
        un46 = 0
        sf46 = 1
        ra5, ia5 = ra5
        if w46:
            if not all_safe:
                if sl37:
                    sl37 -= 1
                    if not sl37:
                        if rm37:
                            rm37 = 0
                            mmn_37()
                            if all_safe:
                                return
                if sl38:
                    sl38 -= 1
                    if not sl38:
                        if rm38:
                            rm38 = 0
                            mmn_38()
                            if all_safe:
                                return
                if sl39:
                    sl39 -= 1
                    if not sl39:
                        if rm39:
                            rm39 = 0
                            mmn_39()
                            if all_safe:
                                return
                if sl45:
                    sl45 -= 1
                    if not sl45:
                        if rm45:
                            rm45 = 0
                            mmn_45()
                            if all_safe:
                                return
                if sl47:
                    sl47 -= 1
                    if not sl47:
                        if rm47:
                            rm47 = 0
                            mmn_47()
                            if all_safe:
                                return
                if sl53:
                    sl53 -= 1
                    if not sl53:
                        if rm53:
                            rm53 = 0
                            mmn_53()
                            if all_safe:
                                return
                if sl54:
                    sl54 -= 1
                    if not sl54:
                        if rm54:
                            rm54 = 0
                            mmn_54()
                            if all_safe:
                                return
                if sl55:
                    sl55 -= 1
                    if not sl55:
                        if rm55:
                            rm55 = 0
                            mmn_55()
                            if all_safe:
                                return
    def ms_47():
        global ms_47
        global st47
        global un47
        global sf47
        global ra5
        global ia5
        global sl38
        global sl39
        global sl46
        global sl54
        global sl55
        global rm38
        global rm39
        global rm46
        global rm54
        global rm55
        def ms_47():
            return
        st47 = 0
        un47 = 0
        sf47 = 1
        ra5, ia5 = ra5
        if w47:
            if not all_safe:
                if sl38:
                    sl38 -= 1
                    if not sl38:
                        if rm38:
                            rm38 = 0
                            mmn_38()
                            if all_safe:
                                return
                if sl39:
                    sl39 -= 1
                    if not sl39:
                        if rm39:
                            rm39 = 0
                            mmn_39()
                            if all_safe:
                                return
                if sl46:
                    sl46 -= 1
                    if not sl46:
                        if rm46:
                            rm46 = 0
                            mmn_46()
                            if all_safe:
                                return
                if sl54:
                    sl54 -= 1
                    if not sl54:
                        if rm54:
                            rm54 = 0
                            mmn_54()
                            if all_safe:
                                return
                if sl55:
                    sl55 -= 1
                    if not sl55:
                        if rm55:
                            rm55 = 0
                            mmn_55()
                            if all_safe:
                                return
    def ms_48():
        global ms_48
        global st48
        global un48
        global sf48
        global ra6
        global ia6
        global sl40
        global sl41
        global sl49
        global sl56
        global sl57
        global rm40
        global rm41
        global rm49
        global rm56
        global rm57
        def ms_48():
            return
        st48 = 0
        un48 = 0
        sf48 = 1
        ra6, ia6 = ra6
        if w48:
            if not all_safe:
                if sl40:
                    sl40 -= 1
                    if not sl40:
                        if rm40:
                            rm40 = 0
                            mmn_40()
                            if all_safe:
                                return
                if sl41:
                    sl41 -= 1
                    if not sl41:
                        if rm41:
                            rm41 = 0
                            mmn_41()
                            if all_safe:
                                return
                if sl49:
                    sl49 -= 1
                    if not sl49:
                        if rm49:
                            rm49 = 0
                            mmn_49()
                            if all_safe:
                                return
                if sl56:
                    sl56 -= 1
                    if not sl56:
                        if rm56:
                            rm56 = 0
                            mmn_56()
                            if all_safe:
                                return
                if sl57:
                    sl57 -= 1
                    if not sl57:
                        if rm57:
                            rm57 = 0
                            mmn_57()
                            if all_safe:
                                return
    def ms_49():
        global ms_49
        global st49
        global un49
        global sf49
        global ra6
        global ia6
        global sl40
        global sl41
        global sl42
        global sl48
        global sl50
        global sl56
        global sl57
        global sl58
        global rm40
        global rm41
        global rm42
        global rm48
        global rm50
        global rm56
        global rm57
        global rm58
        def ms_49():
            return
        st49 = 0
        un49 = 0
        sf49 = 1
        ra6, ia6 = ra6
        if w49:
            if not all_safe:
                if sl40:
                    sl40 -= 1
                    if not sl40:
                        if rm40:
                            rm40 = 0
                            mmn_40()
                            if all_safe:
                                return
                if sl41:
                    sl41 -= 1
                    if not sl41:
                        if rm41:
                            rm41 = 0
                            mmn_41()
                            if all_safe:
                                return
                if sl42:
                    sl42 -= 1
                    if not sl42:
                        if rm42:
                            rm42 = 0
                            mmn_42()
                            if all_safe:
                                return
                if sl48:
                    sl48 -= 1
                    if not sl48:
                        if rm48:
                            rm48 = 0
                            mmn_48()
                            if all_safe:
                                return
                if sl50:
                    sl50 -= 1
                    if not sl50:
                        if rm50:
                            rm50 = 0
                            mmn_50()
                            if all_safe:
                                return
                if sl56:
                    sl56 -= 1
                    if not sl56:
                        if rm56:
                            rm56 = 0
                            mmn_56()
                            if all_safe:
                                return
                if sl57:
                    sl57 -= 1
                    if not sl57:
                        if rm57:
                            rm57 = 0
                            mmn_57()
                            if all_safe:
                                return
                if sl58:
                    sl58 -= 1
                    if not sl58:
                        if rm58:
                            rm58 = 0
                            mmn_58()
                            if all_safe:
                                return
    def ms_50():
        global ms_50
        global st50
        global un50
        global sf50
        global ra6
        global ia6
        global sl41
        global sl42
        global sl43
        global sl49
        global sl51
        global sl57
        global sl58
        global sl59
        global rm41
        global rm42
        global rm43
        global rm49
        global rm51
        global rm57
        global rm58
        global rm59
        def ms_50():
            return
        st50 = 0
        un50 = 0
        sf50 = 1
        ra6, ia6 = ra6
        if w50:
            if not all_safe:
                if sl41:
                    sl41 -= 1
                    if not sl41:
                        if rm41:
                            rm41 = 0
                            mmn_41()
                            if all_safe:
                                return
                if sl42:
                    sl42 -= 1
                    if not sl42:
                        if rm42:
                            rm42 = 0
                            mmn_42()
                            if all_safe:
                                return
                if sl43:
                    sl43 -= 1
                    if not sl43:
                        if rm43:
                            rm43 = 0
                            mmn_43()
                            if all_safe:
                                return
                if sl49:
                    sl49 -= 1
                    if not sl49:
                        if rm49:
                            rm49 = 0
                            mmn_49()
                            if all_safe:
                                return
                if sl51:
                    sl51 -= 1
                    if not sl51:
                        if rm51:
                            rm51 = 0
                            mmn_51()
                            if all_safe:
                                return
                if sl57:
                    sl57 -= 1
                    if not sl57:
                        if rm57:
                            rm57 = 0
                            mmn_57()
                            if all_safe:
                                return
                if sl58:
                    sl58 -= 1
                    if not sl58:
                        if rm58:
                            rm58 = 0
                            mmn_58()
                            if all_safe:
                                return
                if sl59:
                    sl59 -= 1
                    if not sl59:
                        if rm59:
                            rm59 = 0
                            mmn_59()
                            if all_safe:
                                return
    def ms_51():
        global ms_51
        global st51
        global un51
        global sf51
        global ra6
        global ia6
        global sl42
        global sl43
        global sl44
        global sl50
        global sl52
        global sl58
        global sl59
        global sl60
        global rm42
        global rm43
        global rm44
        global rm50
        global rm52
        global rm58
        global rm59
        global rm60
        def ms_51():
            return
        st51 = 0
        un51 = 0
        sf51 = 1
        ra6, ia6 = ra6
        if w51:
            if not all_safe:
                if sl42:
                    sl42 -= 1
                    if not sl42:
                        if rm42:
                            rm42 = 0
                            mmn_42()
                            if all_safe:
                                return
                if sl43:
                    sl43 -= 1
                    if not sl43:
                        if rm43:
                            rm43 = 0
                            mmn_43()
                            if all_safe:
                                return
                if sl44:
                    sl44 -= 1
                    if not sl44:
                        if rm44:
                            rm44 = 0
                            mmn_44()
                            if all_safe:
                                return
                if sl50:
                    sl50 -= 1
                    if not sl50:
                        if rm50:
                            rm50 = 0
                            mmn_50()
                            if all_safe:
                                return
                if sl52:
                    sl52 -= 1
                    if not sl52:
                        if rm52:
                            rm52 = 0
                            mmn_52()
                            if all_safe:
                                return
                if sl58:
                    sl58 -= 1
                    if not sl58:
                        if rm58:
                            rm58 = 0
                            mmn_58()
                            if all_safe:
                                return
                if sl59:
                    sl59 -= 1
                    if not sl59:
                        if rm59:
                            rm59 = 0
                            mmn_59()
                            if all_safe:
                                return
                if sl60:
                    sl60 -= 1
                    if not sl60:
                        if rm60:
                            rm60 = 0
                            mmn_60()
                            if all_safe:
                                return
    def ms_52():
        global ms_52
        global st52
        global un52
        global sf52
        global ra6
        global ia6
        global sl43
        global sl44
        global sl45
        global sl51
        global sl53
        global sl59
        global sl60
        global sl61
        global rm43
        global rm44
        global rm45
        global rm51
        global rm53
        global rm59
        global rm60
        global rm61
        def ms_52():
            return
        st52 = 0
        un52 = 0
        sf52 = 1
        ra6, ia6 = ra6
        if w52:
            if not all_safe:
                if sl43:
                    sl43 -= 1
                    if not sl43:
                        if rm43:
                            rm43 = 0
                            mmn_43()
                            if all_safe:
                                return
                if sl44:
                    sl44 -= 1
                    if not sl44:
                        if rm44:
                            rm44 = 0
                            mmn_44()
                            if all_safe:
                                return
                if sl45:
                    sl45 -= 1
                    if not sl45:
                        if rm45:
                            rm45 = 0
                            mmn_45()
                            if all_safe:
                                return
                if sl51:
                    sl51 -= 1
                    if not sl51:
                        if rm51:
                            rm51 = 0
                            mmn_51()
                            if all_safe:
                                return
                if sl53:
                    sl53 -= 1
                    if not sl53:
                        if rm53:
                            rm53 = 0
                            mmn_53()
                            if all_safe:
                                return
                if sl59:
                    sl59 -= 1
                    if not sl59:
                        if rm59:
                            rm59 = 0
                            mmn_59()
                            if all_safe:
                                return
                if sl60:
                    sl60 -= 1
                    if not sl60:
                        if rm60:
                            rm60 = 0
                            mmn_60()
                            if all_safe:
                                return
                if sl61:
                    sl61 -= 1
                    if not sl61:
                        if rm61:
                            rm61 = 0
                            mmn_61()
                            if all_safe:
                                return
    def ms_53():
        global ms_53
        global st53
        global un53
        global sf53
        global ra6
        global ia6
        global sl44
        global sl45
        global sl46
        global sl52
        global sl54
        global sl60
        global sl61
        global sl62
        global rm44
        global rm45
        global rm46
        global rm52
        global rm54
        global rm60
        global rm61
        global rm62
        def ms_53():
            return
        st53 = 0
        un53 = 0
        sf53 = 1
        ra6, ia6 = ra6
        if w53:
            if not all_safe:
                if sl44:
                    sl44 -= 1
                    if not sl44:
                        if rm44:
                            rm44 = 0
                            mmn_44()
                            if all_safe:
                                return
                if sl45:
                    sl45 -= 1
                    if not sl45:
                        if rm45:
                            rm45 = 0
                            mmn_45()
                            if all_safe:
                                return
                if sl46:
                    sl46 -= 1
                    if not sl46:
                        if rm46:
                            rm46 = 0
                            mmn_46()
                            if all_safe:
                                return
                if sl52:
                    sl52 -= 1
                    if not sl52:
                        if rm52:
                            rm52 = 0
                            mmn_52()
                            if all_safe:
                                return
                if sl54:
                    sl54 -= 1
                    if not sl54:
                        if rm54:
                            rm54 = 0
                            mmn_54()
                            if all_safe:
                                return
                if sl60:
                    sl60 -= 1
                    if not sl60:
                        if rm60:
                            rm60 = 0
                            mmn_60()
                            if all_safe:
                                return
                if sl61:
                    sl61 -= 1
                    if not sl61:
                        if rm61:
                            rm61 = 0
                            mmn_61()
                            if all_safe:
                                return
                if sl62:
                    sl62 -= 1
                    if not sl62:
                        if rm62:
                            rm62 = 0
                            mmn_62()
                            if all_safe:
                                return
    def ms_54():
        global ms_54
        global st54
        global un54
        global sf54
        global ra6
        global ia6
        global sl45
        global sl46
        global sl47
        global sl53
        global sl55
        global sl61
        global sl62
        global sl63
        global rm45
        global rm46
        global rm47
        global rm53
        global rm55
        global rm61
        global rm62
        global rm63
        def ms_54():
            return
        st54 = 0
        un54 = 0
        sf54 = 1
        ra6, ia6 = ra6
        if w54:
            if not all_safe:
                if sl45:
                    sl45 -= 1
                    if not sl45:
                        if rm45:
                            rm45 = 0
                            mmn_45()
                            if all_safe:
                                return
                if sl46:
                    sl46 -= 1
                    if not sl46:
                        if rm46:
                            rm46 = 0
                            mmn_46()
                            if all_safe:
                                return
                if sl47:
                    sl47 -= 1
                    if not sl47:
                        if rm47:
                            rm47 = 0
                            mmn_47()
                            if all_safe:
                                return
                if sl53:
                    sl53 -= 1
                    if not sl53:
                        if rm53:
                            rm53 = 0
                            mmn_53()
                            if all_safe:
                                return
                if sl55:
                    sl55 -= 1
                    if not sl55:
                        if rm55:
                            rm55 = 0
                            mmn_55()
                            if all_safe:
                                return
                if sl61:
                    sl61 -= 1
                    if not sl61:
                        if rm61:
                            rm61 = 0
                            mmn_61()
                            if all_safe:
                                return
                if sl62:
                    sl62 -= 1
                    if not sl62:
                        if rm62:
                            rm62 = 0
                            mmn_62()
                            if all_safe:
                                return
                if sl63:
                    sl63 -= 1
                    if not sl63:
                        if rm63:
                            rm63 = 0
                            mmn_63()
                            if all_safe:
                                return
    def ms_55():
        global ms_55
        global st55
        global un55
        global sf55
        global ra6
        global ia6
        global sl46
        global sl47
        global sl54
        global sl62
        global sl63
        global rm46
        global rm47
        global rm54
        global rm62
        global rm63
        def ms_55():
            return
        st55 = 0
        un55 = 0
        sf55 = 1
        ra6, ia6 = ra6
        if w55:
            if not all_safe:
                if sl46:
                    sl46 -= 1
                    if not sl46:
                        if rm46:
                            rm46 = 0
                            mmn_46()
                            if all_safe:
                                return
                if sl47:
                    sl47 -= 1
                    if not sl47:
                        if rm47:
                            rm47 = 0
                            mmn_47()
                            if all_safe:
                                return
                if sl54:
                    sl54 -= 1
                    if not sl54:
                        if rm54:
                            rm54 = 0
                            mmn_54()
                            if all_safe:
                                return
                if sl62:
                    sl62 -= 1
                    if not sl62:
                        if rm62:
                            rm62 = 0
                            mmn_62()
                            if all_safe:
                                return
                if sl63:
                    sl63 -= 1
                    if not sl63:
                        if rm63:
                            rm63 = 0
                            mmn_63()
                            if all_safe:
                                return
    def ms_56():
        global ms_56
        global st56
        global un56
        global sf56
        global ra7
        global ia7
        global sl48
        global sl49
        global sl57
        global rm48
        global rm49
        global rm57
        def ms_56():
            return
        st56 = 0
        un56 = 0
        sf56 = 1
        ra7, ia7 = ra7
        if w56:
            if not all_safe:
                if sl48:
                    sl48 -= 1
                    if not sl48:
                        if rm48:
                            rm48 = 0
                            mmn_48()
                            if all_safe:
                                return
                if sl49:
                    sl49 -= 1
                    if not sl49:
                        if rm49:
                            rm49 = 0
                            mmn_49()
                            if all_safe:
                                return
                if sl57:
                    sl57 -= 1
                    if not sl57:
                        if rm57:
                            rm57 = 0
                            mmn_57()
                            if all_safe:
                                return
    def ms_57():
        global ms_57
        global st57
        global un57
        global sf57
        global ra7
        global ia7
        global sl48
        global sl49
        global sl50
        global sl56
        global sl58
        global rm48
        global rm49
        global rm50
        global rm56
        global rm58
        def ms_57():
            return
        st57 = 0
        un57 = 0
        sf57 = 1
        ra7, ia7 = ra7
        if w57:
            if not all_safe:
                if sl48:
                    sl48 -= 1
                    if not sl48:
                        if rm48:
                            rm48 = 0
                            mmn_48()
                            if all_safe:
                                return
                if sl49:
                    sl49 -= 1
                    if not sl49:
                        if rm49:
                            rm49 = 0
                            mmn_49()
                            if all_safe:
                                return
                if sl50:
                    sl50 -= 1
                    if not sl50:
                        if rm50:
                            rm50 = 0
                            mmn_50()
                            if all_safe:
                                return
                if sl56:
                    sl56 -= 1
                    if not sl56:
                        if rm56:
                            rm56 = 0
                            mmn_56()
                            if all_safe:
                                return
                if sl58:
                    sl58 -= 1
                    if not sl58:
                        if rm58:
                            rm58 = 0
                            mmn_58()
                            if all_safe:
                                return
    def ms_58():
        global ms_58
        global st58
        global un58
        global sf58
        global ra7
        global ia7
        global sl49
        global sl50
        global sl51
        global sl57
        global sl59
        global rm49
        global rm50
        global rm51
        global rm57
        global rm59
        def ms_58():
            return
        st58 = 0
        un58 = 0
        sf58 = 1
        ra7, ia7 = ra7
        if w58:
            if not all_safe:
                if sl49:
                    sl49 -= 1
                    if not sl49:
                        if rm49:
                            rm49 = 0
                            mmn_49()
                            if all_safe:
                                return
                if sl50:
                    sl50 -= 1
                    if not sl50:
                        if rm50:
                            rm50 = 0
                            mmn_50()
                            if all_safe:
                                return
                if sl51:
                    sl51 -= 1
                    if not sl51:
                        if rm51:
                            rm51 = 0
                            mmn_51()
                            if all_safe:
                                return
                if sl57:
                    sl57 -= 1
                    if not sl57:
                        if rm57:
                            rm57 = 0
                            mmn_57()
                            if all_safe:
                                return
                if sl59:
                    sl59 -= 1
                    if not sl59:
                        if rm59:
                            rm59 = 0
                            mmn_59()
                            if all_safe:
                                return
    def ms_59():
        global ms_59
        global st59
        global un59
        global sf59
        global ra7
        global ia7
        global sl50
        global sl51
        global sl52
        global sl58
        global sl60
        global rm50
        global rm51
        global rm52
        global rm58
        global rm60
        def ms_59():
            return
        st59 = 0
        un59 = 0
        sf59 = 1
        ra7, ia7 = ra7
        if w59:
            if not all_safe:
                if sl50:
                    sl50 -= 1
                    if not sl50:
                        if rm50:
                            rm50 = 0
                            mmn_50()
                            if all_safe:
                                return
                if sl51:
                    sl51 -= 1
                    if not sl51:
                        if rm51:
                            rm51 = 0
                            mmn_51()
                            if all_safe:
                                return
                if sl52:
                    sl52 -= 1
                    if not sl52:
                        if rm52:
                            rm52 = 0
                            mmn_52()
                            if all_safe:
                                return
                if sl58:
                    sl58 -= 1
                    if not sl58:
                        if rm58:
                            rm58 = 0
                            mmn_58()
                            if all_safe:
                                return
                if sl60:
                    sl60 -= 1
                    if not sl60:
                        if rm60:
                            rm60 = 0
                            mmn_60()
                            if all_safe:
                                return
    def ms_60():
        global ms_60
        global st60
        global un60
        global sf60
        global ra7
        global ia7
        global sl51
        global sl52
        global sl53
        global sl59
        global sl61
        global rm51
        global rm52
        global rm53
        global rm59
        global rm61
        def ms_60():
            return
        st60 = 0
        un60 = 0
        sf60 = 1
        ra7, ia7 = ra7
        if w60:
            if not all_safe:
                if sl51:
                    sl51 -= 1
                    if not sl51:
                        if rm51:
                            rm51 = 0
                            mmn_51()
                            if all_safe:
                                return
                if sl52:
                    sl52 -= 1
                    if not sl52:
                        if rm52:
                            rm52 = 0
                            mmn_52()
                            if all_safe:
                                return
                if sl53:
                    sl53 -= 1
                    if not sl53:
                        if rm53:
                            rm53 = 0
                            mmn_53()
                            if all_safe:
                                return
                if sl59:
                    sl59 -= 1
                    if not sl59:
                        if rm59:
                            rm59 = 0
                            mmn_59()
                            if all_safe:
                                return
                if sl61:
                    sl61 -= 1
                    if not sl61:
                        if rm61:
                            rm61 = 0
                            mmn_61()
                            if all_safe:
                                return
    def ms_61():
        global ms_61
        global st61
        global un61
        global sf61
        global ra7
        global ia7
        global sl52
        global sl53
        global sl54
        global sl60
        global sl62
        global rm52
        global rm53
        global rm54
        global rm60
        global rm62
        def ms_61():
            return
        st61 = 0
        un61 = 0
        sf61 = 1
        ra7, ia7 = ra7
        if w61:
            if not all_safe:
                if sl52:
                    sl52 -= 1
                    if not sl52:
                        if rm52:
                            rm52 = 0
                            mmn_52()
                            if all_safe:
                                return
                if sl53:
                    sl53 -= 1
                    if not sl53:
                        if rm53:
                            rm53 = 0
                            mmn_53()
                            if all_safe:
                                return
                if sl54:
                    sl54 -= 1
                    if not sl54:
                        if rm54:
                            rm54 = 0
                            mmn_54()
                            if all_safe:
                                return
                if sl60:
                    sl60 -= 1
                    if not sl60:
                        if rm60:
                            rm60 = 0
                            mmn_60()
                            if all_safe:
                                return
                if sl62:
                    sl62 -= 1
                    if not sl62:
                        if rm62:
                            rm62 = 0
                            mmn_62()
                            if all_safe:
                                return
    def ms_62():
        global ms_62
        global st62
        global un62
        global sf62
        global ra7
        global ia7
        global sl53
        global sl54
        global sl55
        global sl61
        global sl63
        global rm53
        global rm54
        global rm55
        global rm61
        global rm63
        def ms_62():
            return
        st62 = 0
        un62 = 0
        sf62 = 1
        ra7, ia7 = ra7
        if w62:
            if not all_safe:
                if sl53:
                    sl53 -= 1
                    if not sl53:
                        if rm53:
                            rm53 = 0
                            mmn_53()
                            if all_safe:
                                return
                if sl54:
                    sl54 -= 1
                    if not sl54:
                        if rm54:
                            rm54 = 0
                            mmn_54()
                            if all_safe:
                                return
                if sl55:
                    sl55 -= 1
                    if not sl55:
                        if rm55:
                            rm55 = 0
                            mmn_55()
                            if all_safe:
                                return
                if sl61:
                    sl61 -= 1
                    if not sl61:
                        if rm61:
                            rm61 = 0
                            mmn_61()
                            if all_safe:
                                return
                if sl63:
                    sl63 -= 1
                    if not sl63:
                        if rm63:
                            rm63 = 0
                            mmn_63()
                            if all_safe:
                                return
    def ms_63():
        global ms_63
        global st63
        global un63
        global sf63
        global ra7
        global ia7
        global sl54
        global sl55
        global sl62
        global rm54
        global rm55
        global rm62
        def ms_63():
            return
        st63 = 0
        un63 = 0
        sf63 = 1
        ra7, ia7 = ra7
        if w63:
            if not all_safe:
                if sl54:
                    sl54 -= 1
                    if not sl54:
                        if rm54:
                            rm54 = 0
                            mmn_54()
                            if all_safe:
                                return
                if sl55:
                    sl55 -= 1
                    if not sl55:
                        if rm55:
                            rm55 = 0
                            mmn_55()
                            if all_safe:
                                return
                if sl62:
                    sl62 -= 1
                    if not sl62:
                        if rm62:
                            rm62 = 0
                            mmn_62()
                            if all_safe:
                                return
    MS_FNS = (ms_0, ms_1, ms_2, ms_3, ms_4, ms_5, ms_6, ms_7, ms_8, ms_9, ms_10, ms_11, ms_12, ms_13, ms_14, ms_15, ms_16, ms_17, ms_18, ms_19, ms_20, ms_21, ms_22, ms_23, ms_24, ms_25, ms_26, ms_27, ms_28, ms_29, ms_30, ms_31, ms_32, ms_33, ms_34, ms_35, ms_36, ms_37, ms_38, ms_39, ms_40, ms_41, ms_42, ms_43, ms_44, ms_45, ms_46, ms_47, ms_48, ms_49, ms_50, ms_51, ms_52, ms_53, ms_54, ms_55, ms_56, ms_57, ms_58, ms_59, ms_60, ms_61, ms_62, ms_63)

def mark_all_unk_safe():
    ms_0()
    ms_1()
    ms_2()
    ms_3()
    ms_4()
    ms_5()
    ms_6()
    ms_7()
    ms_8()
    ms_9()
    ms_10()
    ms_11()
    ms_12()
    ms_13()
    ms_14()
    ms_15()
    ms_16()
    ms_17()
    ms_18()
    ms_19()
    ms_20()
    ms_21()
    ms_22()
    ms_23()
    ms_24()
    ms_25()
    ms_26()
    ms_27()
    ms_28()
    ms_29()
    ms_30()
    ms_31()
    ms_32()
    ms_33()
    ms_34()
    ms_35()
    ms_36()
    ms_37()
    ms_38()
    ms_39()
    ms_40()
    ms_41()
    ms_42()
    ms_43()
    ms_44()
    ms_45()
    ms_46()
    ms_47()
    ms_48()
    ms_49()
    ms_50()
    ms_51()
    ms_52()
    ms_53()
    ms_54()
    ms_55()
    ms_56()
    ms_57()
    ms_58()
    ms_59()
    ms_60()
    ms_61()
    ms_62()
    ms_63()

def snap_unk_ex(ex_a):
    unks = []
    if un0:
        unks.append(0)
        ex_a[0] = ex0
    if un1:
        unks.append(1)
        ex_a[1] = ex1
    if un2:
        unks.append(2)
        ex_a[2] = ex2
    if un3:
        unks.append(3)
        ex_a[3] = ex3
    if un4:
        unks.append(4)
        ex_a[4] = ex4
    if un5:
        unks.append(5)
        ex_a[5] = ex5
    if un6:
        unks.append(6)
        ex_a[6] = ex6
    if un7:
        unks.append(7)
        ex_a[7] = ex7
    if un8:
        unks.append(8)
        ex_a[8] = ex8
    if un9:
        unks.append(9)
        ex_a[9] = ex9
    if un10:
        unks.append(10)
        ex_a[10] = ex10
    if un11:
        unks.append(11)
        ex_a[11] = ex11
    if un12:
        unks.append(12)
        ex_a[12] = ex12
    if un13:
        unks.append(13)
        ex_a[13] = ex13
    if un14:
        unks.append(14)
        ex_a[14] = ex14
    if un15:
        unks.append(15)
        ex_a[15] = ex15
    if un16:
        unks.append(16)
        ex_a[16] = ex16
    if un17:
        unks.append(17)
        ex_a[17] = ex17
    if un18:
        unks.append(18)
        ex_a[18] = ex18
    if un19:
        unks.append(19)
        ex_a[19] = ex19
    if un20:
        unks.append(20)
        ex_a[20] = ex20
    if un21:
        unks.append(21)
        ex_a[21] = ex21
    if un22:
        unks.append(22)
        ex_a[22] = ex22
    if un23:
        unks.append(23)
        ex_a[23] = ex23
    if un24:
        unks.append(24)
        ex_a[24] = ex24
    if un25:
        unks.append(25)
        ex_a[25] = ex25
    if un26:
        unks.append(26)
        ex_a[26] = ex26
    if un27:
        unks.append(27)
        ex_a[27] = ex27
    if un28:
        unks.append(28)
        ex_a[28] = ex28
    if un29:
        unks.append(29)
        ex_a[29] = ex29
    if un30:
        unks.append(30)
        ex_a[30] = ex30
    if un31:
        unks.append(31)
        ex_a[31] = ex31
    if un32:
        unks.append(32)
        ex_a[32] = ex32
    if un33:
        unks.append(33)
        ex_a[33] = ex33
    if un34:
        unks.append(34)
        ex_a[34] = ex34
    if un35:
        unks.append(35)
        ex_a[35] = ex35
    if un36:
        unks.append(36)
        ex_a[36] = ex36
    if un37:
        unks.append(37)
        ex_a[37] = ex37
    if un38:
        unks.append(38)
        ex_a[38] = ex38
    if un39:
        unks.append(39)
        ex_a[39] = ex39
    if un40:
        unks.append(40)
        ex_a[40] = ex40
    if un41:
        unks.append(41)
        ex_a[41] = ex41
    if un42:
        unks.append(42)
        ex_a[42] = ex42
    if un43:
        unks.append(43)
        ex_a[43] = ex43
    if un44:
        unks.append(44)
        ex_a[44] = ex44
    if un45:
        unks.append(45)
        ex_a[45] = ex45
    if un46:
        unks.append(46)
        ex_a[46] = ex46
    if un47:
        unks.append(47)
        ex_a[47] = ex47
    if un48:
        unks.append(48)
        ex_a[48] = ex48
    if un49:
        unks.append(49)
        ex_a[49] = ex49
    if un50:
        unks.append(50)
        ex_a[50] = ex50
    if un51:
        unks.append(51)
        ex_a[51] = ex51
    if un52:
        unks.append(52)
        ex_a[52] = ex52
    if un53:
        unks.append(53)
        ex_a[53] = ex53
    if un54:
        unks.append(54)
        ex_a[54] = ex54
    if un55:
        unks.append(55)
        ex_a[55] = ex55
    if un56:
        unks.append(56)
        ex_a[56] = ex56
    if un57:
        unks.append(57)
        ex_a[57] = ex57
    if un58:
        unks.append(58)
        ex_a[58] = ex58
    if un59:
        unks.append(59)
        ex_a[59] = ex59
    if un60:
        unks.append(60)
        ex_a[60] = ex60
    if un61:
        unks.append(61)
        ex_a[61] = ex61
    if un62:
        unks.append(62)
        ex_a[62] = ex62
    if un63:
        unks.append(63)
        ex_a[63] = ex63
    return unks

def pick_best_safe(dxr, dyr):
    best_c = -1
    best_s = 999
    best_d = 9
    if ia0 != is0:
        sy = dyr[0]
        if sf0:
            s = dxr[0] + sy
            if not ex0:
                s += 10
            if s <= best_s:
                d = av1 + av8
                if s < best_s:
                    best_s = s
                    best_d = d
                    best_c = 0
                elif d < best_d:
                    best_d = d
                    best_c = 0
        if sf7:
            s = dxr[7] + sy
            if not ex7:
                s += 10
            if s <= best_s:
                d = av15 + av6
                if s < best_s:
                    best_s = s
                    best_d = d
                    best_c = 7
                elif d < best_d:
                    best_d = d
                    best_c = 7
        if sf1:
            s = dxr[1] + sy
            if not ex1:
                s += 10
            if s <= best_s:
                d = av0 + av2 + av9
                if s < best_s:
                    best_s = s
                    best_d = d
                    best_c = 1
                elif d < best_d:
                    best_d = d
                    best_c = 1
        if sf6:
            s = dxr[6] + sy
            if not ex6:
                s += 10
            if s <= best_s:
                d = av7 + av14 + av5
                if s < best_s:
                    best_s = s
                    best_d = d
                    best_c = 6
                elif d < best_d:
                    best_d = d
                    best_c = 6
        if sf2:
            s = dxr[2] + sy
            if not ex2:
                s += 10
            if s <= best_s:
                d = av1 + av3 + av10
                if s < best_s:
                    best_s = s
                    best_d = d
                    best_c = 2
                elif d < best_d:
                    best_d = d
                    best_c = 2
        if sf5:
            s = dxr[5] + sy
            if not ex5:
                s += 10
            if s <= best_s:
                d = av6 + av13 + av4
                if s < best_s:
                    best_s = s
                    best_d = d
                    best_c = 5
                elif d < best_d:
                    best_d = d
                    best_c = 5
        if sf3:
            s = dxr[3] + sy
            if not ex3:
                s += 10
            if s <= best_s:
                d = av2 + av4 + av11
                if s < best_s:
                    best_s = s
                    best_d = d
                    best_c = 3
                elif d < best_d:
                    best_d = d
                    best_c = 3
        if sf4:
            s = dxr[4] + sy
            if not ex4:
                s += 10
            if s <= best_s:
                d = av5 + av3 + av12
                if s < best_s:
                    best_s = s
                    best_d = d
                    best_c = 4
                elif d < best_d:
                    best_d = d
                    best_c = 4
    if ia7 != is7:
        sy = dyr[7]
        if sy <= best_s:
            if sf56:
                s = dxr[0] + sy
                if not ex56:
                    s += 10
                if s <= best_s:
                    d = av48 + av57
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 56
                    elif d < best_d:
                        best_d = d
                        best_c = 56
            if sf63:
                s = dxr[7] + sy
                if not ex63:
                    s += 10
                if s <= best_s:
                    d = av62 + av55
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 63
                    elif d < best_d:
                        best_d = d
                        best_c = 63
            if sf57:
                s = dxr[1] + sy
                if not ex57:
                    s += 10
                if s <= best_s:
                    d = av56 + av49 + av58
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 57
                    elif d < best_d:
                        best_d = d
                        best_c = 57
            if sf62:
                s = dxr[6] + sy
                if not ex62:
                    s += 10
                if s <= best_s:
                    d = av63 + av61 + av54
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 62
                    elif d < best_d:
                        best_d = d
                        best_c = 62
            if sf58:
                s = dxr[2] + sy
                if not ex58:
                    s += 10
                if s <= best_s:
                    d = av57 + av50 + av59
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 58
                    elif d < best_d:
                        best_d = d
                        best_c = 58
            if sf61:
                s = dxr[5] + sy
                if not ex61:
                    s += 10
                if s <= best_s:
                    d = av62 + av60 + av53
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 61
                    elif d < best_d:
                        best_d = d
                        best_c = 61
            if sf59:
                s = dxr[3] + sy
                if not ex59:
                    s += 10
                if s <= best_s:
                    d = av58 + av60 + av51
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 59
                    elif d < best_d:
                        best_d = d
                        best_c = 59
            if sf60:
                s = dxr[4] + sy
                if not ex60:
                    s += 10
                if s <= best_s:
                    d = av61 + av59 + av52
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 60
                    elif d < best_d:
                        best_d = d
                        best_c = 60
    if ia1 != is1:
        sy = dyr[1]
        if sy <= best_s:
            if sf8:
                s = dxr[0] + sy
                if not ex8:
                    s += 10
                if s <= best_s:
                    d = av0 + av9 + av16
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 8
                    elif d < best_d:
                        best_d = d
                        best_c = 8
            if sf15:
                s = dxr[7] + sy
                if not ex15:
                    s += 10
                if s <= best_s:
                    d = av7 + av23 + av14
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 15
                    elif d < best_d:
                        best_d = d
                        best_c = 15
            if sf9:
                s = dxr[1] + sy
                if not ex9:
                    s += 10
                if s <= best_s:
                    d = av1 + av8 + av10 + av17
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 9
                    elif d < best_d:
                        best_d = d
                        best_c = 9
            if sf14:
                s = dxr[6] + sy
                if not ex14:
                    s += 10
                if s <= best_s:
                    d = av15 + av6 + av22 + av13
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 14
                    elif d < best_d:
                        best_d = d
                        best_c = 14
            if sf10:
                s = dxr[2] + sy
                if not ex10:
                    s += 10
                if s <= best_s:
                    d = av2 + av9 + av11 + av18
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 10
                    elif d < best_d:
                        best_d = d
                        best_c = 10
            if sf13:
                s = dxr[5] + sy
                if not ex13:
                    s += 10
                if s <= best_s:
                    d = av14 + av5 + av21 + av12
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 13
                    elif d < best_d:
                        best_d = d
                        best_c = 13
            if sf11:
                s = dxr[3] + sy
                if not ex11:
                    s += 10
                if s <= best_s:
                    d = av3 + av10 + av12 + av19
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 11
                    elif d < best_d:
                        best_d = d
                        best_c = 11
            if sf12:
                s = dxr[4] + sy
                if not ex12:
                    s += 10
                if s <= best_s:
                    d = av13 + av4 + av11 + av20
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 12
                    elif d < best_d:
                        best_d = d
                        best_c = 12
    if ia6 != is6:
        sy = dyr[6]
        if sy <= best_s:
            if sf48:
                s = dxr[0] + sy
                if not ex48:
                    s += 10
                if s <= best_s:
                    d = av56 + av40 + av49
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 48
                    elif d < best_d:
                        best_d = d
                        best_c = 48
            if sf55:
                s = dxr[7] + sy
                if not ex55:
                    s += 10
                if s <= best_s:
                    d = av63 + av54 + av47
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 55
                    elif d < best_d:
                        best_d = d
                        best_c = 55
            if sf49:
                s = dxr[1] + sy
                if not ex49:
                    s += 10
                if s <= best_s:
                    d = av48 + av57 + av41 + av50
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 49
                    elif d < best_d:
                        best_d = d
                        best_c = 49
            if sf54:
                s = dxr[6] + sy
                if not ex54:
                    s += 10
                if s <= best_s:
                    d = av62 + av55 + av53 + av46
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 54
                    elif d < best_d:
                        best_d = d
                        best_c = 54
            if sf50:
                s = dxr[2] + sy
                if not ex50:
                    s += 10
                if s <= best_s:
                    d = av49 + av58 + av42 + av51
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 50
                    elif d < best_d:
                        best_d = d
                        best_c = 50
            if sf53:
                s = dxr[5] + sy
                if not ex53:
                    s += 10
                if s <= best_s:
                    d = av61 + av54 + av52 + av45
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 53
                    elif d < best_d:
                        best_d = d
                        best_c = 53
            if sf51:
                s = dxr[3] + sy
                if not ex51:
                    s += 10
                if s <= best_s:
                    d = av50 + av59 + av52 + av43
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 51
                    elif d < best_d:
                        best_d = d
                        best_c = 51
            if sf52:
                s = dxr[4] + sy
                if not ex52:
                    s += 10
                if s <= best_s:
                    d = av60 + av53 + av51 + av44
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 52
                    elif d < best_d:
                        best_d = d
                        best_c = 52
    if ia2 != is2:
        sy = dyr[2]
        if sy <= best_s:
            if sf16:
                s = dxr[0] + sy
                if not ex16:
                    s += 10
                if s <= best_s:
                    d = av8 + av17 + av24
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 16
                    elif d < best_d:
                        best_d = d
                        best_c = 16
            if sf23:
                s = dxr[7] + sy
                if not ex23:
                    s += 10
                if s <= best_s:
                    d = av15 + av31 + av22
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 23
                    elif d < best_d:
                        best_d = d
                        best_c = 23
            if sf17:
                s = dxr[1] + sy
                if not ex17:
                    s += 10
                if s <= best_s:
                    d = av9 + av16 + av18 + av25
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 17
                    elif d < best_d:
                        best_d = d
                        best_c = 17
            if sf22:
                s = dxr[6] + sy
                if not ex22:
                    s += 10
                if s <= best_s:
                    d = av23 + av14 + av30 + av21
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 22
                    elif d < best_d:
                        best_d = d
                        best_c = 22
            if sf18:
                s = dxr[2] + sy
                if not ex18:
                    s += 10
                if s <= best_s:
                    d = av10 + av17 + av19 + av26
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 18
                    elif d < best_d:
                        best_d = d
                        best_c = 18
            if sf21:
                s = dxr[5] + sy
                if not ex21:
                    s += 10
                if s <= best_s:
                    d = av22 + av13 + av29 + av20
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 21
                    elif d < best_d:
                        best_d = d
                        best_c = 21
            if sf19:
                s = dxr[3] + sy
                if not ex19:
                    s += 10
                if s <= best_s:
                    d = av11 + av18 + av20 + av27
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 19
                    elif d < best_d:
                        best_d = d
                        best_c = 19
            if sf20:
                s = dxr[4] + sy
                if not ex20:
                    s += 10
                if s <= best_s:
                    d = av21 + av12 + av19 + av28
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 20
                    elif d < best_d:
                        best_d = d
                        best_c = 20
    if ia5 != is5:
        sy = dyr[5]
        if sy <= best_s:
            if sf40:
                s = dxr[0] + sy
                if not ex40:
                    s += 10
                if s <= best_s:
                    d = av48 + av32 + av41
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 40
                    elif d < best_d:
                        best_d = d
                        best_c = 40
            if sf47:
                s = dxr[7] + sy
                if not ex47:
                    s += 10
                if s <= best_s:
                    d = av55 + av46 + av39
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 47
                    elif d < best_d:
                        best_d = d
                        best_c = 47
            if sf41:
                s = dxr[1] + sy
                if not ex41:
                    s += 10
                if s <= best_s:
                    d = av40 + av49 + av33 + av42
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 41
                    elif d < best_d:
                        best_d = d
                        best_c = 41
            if sf46:
                s = dxr[6] + sy
                if not ex46:
                    s += 10
                if s <= best_s:
                    d = av54 + av47 + av45 + av38
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 46
                    elif d < best_d:
                        best_d = d
                        best_c = 46
            if sf42:
                s = dxr[2] + sy
                if not ex42:
                    s += 10
                if s <= best_s:
                    d = av41 + av50 + av34 + av43
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 42
                    elif d < best_d:
                        best_d = d
                        best_c = 42
            if sf45:
                s = dxr[5] + sy
                if not ex45:
                    s += 10
                if s <= best_s:
                    d = av53 + av46 + av44 + av37
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 45
                    elif d < best_d:
                        best_d = d
                        best_c = 45
            if sf43:
                s = dxr[3] + sy
                if not ex43:
                    s += 10
                if s <= best_s:
                    d = av42 + av51 + av44 + av35
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 43
                    elif d < best_d:
                        best_d = d
                        best_c = 43
            if sf44:
                s = dxr[4] + sy
                if not ex44:
                    s += 10
                if s <= best_s:
                    d = av52 + av45 + av43 + av36
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 44
                    elif d < best_d:
                        best_d = d
                        best_c = 44
    if ia3 != is3:
        sy = dyr[3]
        if sy <= best_s:
            if sf24:
                s = dxr[0] + sy
                if not ex24:
                    s += 10
                if s <= best_s:
                    d = av16 + av32 + av25
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 24
                    elif d < best_d:
                        best_d = d
                        best_c = 24
            if sf31:
                s = dxr[7] + sy
                if not ex31:
                    s += 10
                if s <= best_s:
                    d = av23 + av39 + av30
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 31
                    elif d < best_d:
                        best_d = d
                        best_c = 31
            if sf25:
                s = dxr[1] + sy
                if not ex25:
                    s += 10
                if s <= best_s:
                    d = av17 + av24 + av33 + av26
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 25
                    elif d < best_d:
                        best_d = d
                        best_c = 25
            if sf30:
                s = dxr[6] + sy
                if not ex30:
                    s += 10
                if s <= best_s:
                    d = av31 + av22 + av38 + av29
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 30
                    elif d < best_d:
                        best_d = d
                        best_c = 30
            if sf26:
                s = dxr[2] + sy
                if not ex26:
                    s += 10
                if s <= best_s:
                    d = av18 + av25 + av34 + av27
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 26
                    elif d < best_d:
                        best_d = d
                        best_c = 26
            if sf29:
                s = dxr[5] + sy
                if not ex29:
                    s += 10
                if s <= best_s:
                    d = av30 + av21 + av37 + av28
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 29
                    elif d < best_d:
                        best_d = d
                        best_c = 29
            if sf27:
                s = dxr[3] + sy
                if not ex27:
                    s += 10
                if s <= best_s:
                    d = av19 + av26 + av35 + av28
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 27
                    elif d < best_d:
                        best_d = d
                        best_c = 27
            if sf28:
                s = dxr[4] + sy
                if not ex28:
                    s += 10
                if s <= best_s:
                    d = av29 + av20 + av36 + av27
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 28
                    elif d < best_d:
                        best_d = d
                        best_c = 28
    if ia4 != is4:
        sy = dyr[4]
        if sy <= best_s:
            if sf32:
                s = dxr[0] + sy
                if not ex32:
                    s += 10
                if s <= best_s:
                    d = av40 + av24 + av33
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 32
                    elif d < best_d:
                        best_d = d
                        best_c = 32
            if sf39:
                s = dxr[7] + sy
                if not ex39:
                    s += 10
                if s <= best_s:
                    d = av47 + av31 + av38
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 39
                    elif d < best_d:
                        best_d = d
                        best_c = 39
            if sf33:
                s = dxr[1] + sy
                if not ex33:
                    s += 10
                if s <= best_s:
                    d = av32 + av41 + av25 + av34
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 33
                    elif d < best_d:
                        best_d = d
                        best_c = 33
            if sf38:
                s = dxr[6] + sy
                if not ex38:
                    s += 10
                if s <= best_s:
                    d = av46 + av39 + av30 + av37
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 38
                    elif d < best_d:
                        best_d = d
                        best_c = 38
            if sf34:
                s = dxr[2] + sy
                if not ex34:
                    s += 10
                if s <= best_s:
                    d = av33 + av42 + av26 + av35
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 34
                    elif d < best_d:
                        best_d = d
                        best_c = 34
            if sf37:
                s = dxr[5] + sy
                if not ex37:
                    s += 10
                if s <= best_s:
                    d = av45 + av38 + av29 + av36
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 37
                    elif d < best_d:
                        best_d = d
                        best_c = 37
            if sf35:
                s = dxr[3] + sy
                if not ex35:
                    s += 10
                if s <= best_s:
                    d = av34 + av43 + av36 + av27
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 35
                    elif d < best_d:
                        best_d = d
                        best_c = 35
            if sf36:
                s = dxr[4] + sy
                if not ex36:
                    s += 10
                if s <= best_s:
                    d = av44 + av37 + av35 + av28
                    if s < best_s:
                        best_s = s
                        best_d = d
                        best_c = 36
                    elif d < best_d:
                        best_d = d
                        best_c = 36
    return (best_c, best_s)

def sd(ca, cb, sh, ra, sa, rb, sb):
    if sh == sa + rb:
        if ra > rb or sb > sa:
            apply_sd(ca, cb)
            return 1
    if sh == sb + ra:
        if rb > ra or sa > sb:
            apply_sd(cb, ca)
            return 1
    return 0

def apply_sd(mc, sc):
    ua = GU_FNS[mc]()
    ub = GU_FNS[sc]()
    for c in ua:
        if c not in ub:
            if ST_FNS[c]() > 0:
                MM_FNS[c]()
                if all_safe:
                    return
    for c in ub:
        if c not in ua:
            if ST_FNS[c]() > 0:
                MS_FNS[c]()
                if all_safe:
                    return

def recover_open(i, num):
    nbs = NEAR_TAB[i]
    if not num:
        for nb in nbs:
            EX_FNS[nb]()
            if ST_FNS[nb]() > 0:
                MS_FNS[nb]()
        return
    rx = i % 8
    if rx:
        EX_FNS[i - 1]()
    if rx < 7:
        EX_FNS[i + 1]()
    if i >= 8:
        EX_FNS[i - 8]()
    if i < 56:
        EX_FNS[i + 8]()
    u = 0
    m = 0
    for nb in nbs:
        v = ST_FNS[nb]()
        if v > 0:
            u += 1
        elif v < 0:
            m += 1
    if u:
        r = num - m
        if not r:
            for nb in nbs:
                if ST_FNS[nb]() > 0:
                    MS_FNS[nb]()
        elif r == u:
            for nb in nbs:
                if ST_FNS[nb]() > 0:
                    MM_FNS[nb]()
                    if all_safe:
                        return
        else:
            CLUE_FNS[i](r, u - r)
            active.append(i)

def gu_0():
    u = []
    if un1:
        u.append(1)
    if un8:
        u.append(8)
    if un9:
        u.append(9)
    return u
def gu_1():
    u = []
    if un0:
        u.append(0)
    if un2:
        u.append(2)
    if un8:
        u.append(8)
    if un9:
        u.append(9)
    if un10:
        u.append(10)
    return u
def gu_2():
    u = []
    if un1:
        u.append(1)
    if un3:
        u.append(3)
    if un9:
        u.append(9)
    if un10:
        u.append(10)
    if un11:
        u.append(11)
    return u
def gu_3():
    u = []
    if un2:
        u.append(2)
    if un4:
        u.append(4)
    if un10:
        u.append(10)
    if un11:
        u.append(11)
    if un12:
        u.append(12)
    return u
def gu_4():
    u = []
    if un3:
        u.append(3)
    if un5:
        u.append(5)
    if un11:
        u.append(11)
    if un12:
        u.append(12)
    if un13:
        u.append(13)
    return u
def gu_5():
    u = []
    if un4:
        u.append(4)
    if un6:
        u.append(6)
    if un12:
        u.append(12)
    if un13:
        u.append(13)
    if un14:
        u.append(14)
    return u
def gu_6():
    u = []
    if un5:
        u.append(5)
    if un7:
        u.append(7)
    if un13:
        u.append(13)
    if un14:
        u.append(14)
    if un15:
        u.append(15)
    return u
def gu_7():
    u = []
    if un6:
        u.append(6)
    if un14:
        u.append(14)
    if un15:
        u.append(15)
    return u
def gu_8():
    u = []
    if un0:
        u.append(0)
    if un1:
        u.append(1)
    if un9:
        u.append(9)
    if un16:
        u.append(16)
    if un17:
        u.append(17)
    return u
def gu_9():
    u = []
    if un0:
        u.append(0)
    if un1:
        u.append(1)
    if un2:
        u.append(2)
    if un8:
        u.append(8)
    if un10:
        u.append(10)
    if un16:
        u.append(16)
    if un17:
        u.append(17)
    if un18:
        u.append(18)
    return u
def gu_10():
    u = []
    if un1:
        u.append(1)
    if un2:
        u.append(2)
    if un3:
        u.append(3)
    if un9:
        u.append(9)
    if un11:
        u.append(11)
    if un17:
        u.append(17)
    if un18:
        u.append(18)
    if un19:
        u.append(19)
    return u
def gu_11():
    u = []
    if un2:
        u.append(2)
    if un3:
        u.append(3)
    if un4:
        u.append(4)
    if un10:
        u.append(10)
    if un12:
        u.append(12)
    if un18:
        u.append(18)
    if un19:
        u.append(19)
    if un20:
        u.append(20)
    return u
def gu_12():
    u = []
    if un3:
        u.append(3)
    if un4:
        u.append(4)
    if un5:
        u.append(5)
    if un11:
        u.append(11)
    if un13:
        u.append(13)
    if un19:
        u.append(19)
    if un20:
        u.append(20)
    if un21:
        u.append(21)
    return u
def gu_13():
    u = []
    if un4:
        u.append(4)
    if un5:
        u.append(5)
    if un6:
        u.append(6)
    if un12:
        u.append(12)
    if un14:
        u.append(14)
    if un20:
        u.append(20)
    if un21:
        u.append(21)
    if un22:
        u.append(22)
    return u
def gu_14():
    u = []
    if un5:
        u.append(5)
    if un6:
        u.append(6)
    if un7:
        u.append(7)
    if un13:
        u.append(13)
    if un15:
        u.append(15)
    if un21:
        u.append(21)
    if un22:
        u.append(22)
    if un23:
        u.append(23)
    return u
def gu_15():
    u = []
    if un6:
        u.append(6)
    if un7:
        u.append(7)
    if un14:
        u.append(14)
    if un22:
        u.append(22)
    if un23:
        u.append(23)
    return u
def gu_16():
    u = []
    if un8:
        u.append(8)
    if un9:
        u.append(9)
    if un17:
        u.append(17)
    if un24:
        u.append(24)
    if un25:
        u.append(25)
    return u
def gu_17():
    u = []
    if un8:
        u.append(8)
    if un9:
        u.append(9)
    if un10:
        u.append(10)
    if un16:
        u.append(16)
    if un18:
        u.append(18)
    if un24:
        u.append(24)
    if un25:
        u.append(25)
    if un26:
        u.append(26)
    return u
def gu_18():
    u = []
    if un9:
        u.append(9)
    if un10:
        u.append(10)
    if un11:
        u.append(11)
    if un17:
        u.append(17)
    if un19:
        u.append(19)
    if un25:
        u.append(25)
    if un26:
        u.append(26)
    if un27:
        u.append(27)
    return u
def gu_19():
    u = []
    if un10:
        u.append(10)
    if un11:
        u.append(11)
    if un12:
        u.append(12)
    if un18:
        u.append(18)
    if un20:
        u.append(20)
    if un26:
        u.append(26)
    if un27:
        u.append(27)
    if un28:
        u.append(28)
    return u
def gu_20():
    u = []
    if un11:
        u.append(11)
    if un12:
        u.append(12)
    if un13:
        u.append(13)
    if un19:
        u.append(19)
    if un21:
        u.append(21)
    if un27:
        u.append(27)
    if un28:
        u.append(28)
    if un29:
        u.append(29)
    return u
def gu_21():
    u = []
    if un12:
        u.append(12)
    if un13:
        u.append(13)
    if un14:
        u.append(14)
    if un20:
        u.append(20)
    if un22:
        u.append(22)
    if un28:
        u.append(28)
    if un29:
        u.append(29)
    if un30:
        u.append(30)
    return u
def gu_22():
    u = []
    if un13:
        u.append(13)
    if un14:
        u.append(14)
    if un15:
        u.append(15)
    if un21:
        u.append(21)
    if un23:
        u.append(23)
    if un29:
        u.append(29)
    if un30:
        u.append(30)
    if un31:
        u.append(31)
    return u
def gu_23():
    u = []
    if un14:
        u.append(14)
    if un15:
        u.append(15)
    if un22:
        u.append(22)
    if un30:
        u.append(30)
    if un31:
        u.append(31)
    return u
def gu_24():
    u = []
    if un16:
        u.append(16)
    if un17:
        u.append(17)
    if un25:
        u.append(25)
    if un32:
        u.append(32)
    if un33:
        u.append(33)
    return u
def gu_25():
    u = []
    if un16:
        u.append(16)
    if un17:
        u.append(17)
    if un18:
        u.append(18)
    if un24:
        u.append(24)
    if un26:
        u.append(26)
    if un32:
        u.append(32)
    if un33:
        u.append(33)
    if un34:
        u.append(34)
    return u
def gu_26():
    u = []
    if un17:
        u.append(17)
    if un18:
        u.append(18)
    if un19:
        u.append(19)
    if un25:
        u.append(25)
    if un27:
        u.append(27)
    if un33:
        u.append(33)
    if un34:
        u.append(34)
    if un35:
        u.append(35)
    return u
def gu_27():
    u = []
    if un18:
        u.append(18)
    if un19:
        u.append(19)
    if un20:
        u.append(20)
    if un26:
        u.append(26)
    if un28:
        u.append(28)
    if un34:
        u.append(34)
    if un35:
        u.append(35)
    if un36:
        u.append(36)
    return u
def gu_28():
    u = []
    if un19:
        u.append(19)
    if un20:
        u.append(20)
    if un21:
        u.append(21)
    if un27:
        u.append(27)
    if un29:
        u.append(29)
    if un35:
        u.append(35)
    if un36:
        u.append(36)
    if un37:
        u.append(37)
    return u
def gu_29():
    u = []
    if un20:
        u.append(20)
    if un21:
        u.append(21)
    if un22:
        u.append(22)
    if un28:
        u.append(28)
    if un30:
        u.append(30)
    if un36:
        u.append(36)
    if un37:
        u.append(37)
    if un38:
        u.append(38)
    return u
def gu_30():
    u = []
    if un21:
        u.append(21)
    if un22:
        u.append(22)
    if un23:
        u.append(23)
    if un29:
        u.append(29)
    if un31:
        u.append(31)
    if un37:
        u.append(37)
    if un38:
        u.append(38)
    if un39:
        u.append(39)
    return u
def gu_31():
    u = []
    if un22:
        u.append(22)
    if un23:
        u.append(23)
    if un30:
        u.append(30)
    if un38:
        u.append(38)
    if un39:
        u.append(39)
    return u
def gu_32():
    u = []
    if un24:
        u.append(24)
    if un25:
        u.append(25)
    if un33:
        u.append(33)
    if un40:
        u.append(40)
    if un41:
        u.append(41)
    return u
def gu_33():
    u = []
    if un24:
        u.append(24)
    if un25:
        u.append(25)
    if un26:
        u.append(26)
    if un32:
        u.append(32)
    if un34:
        u.append(34)
    if un40:
        u.append(40)
    if un41:
        u.append(41)
    if un42:
        u.append(42)
    return u
def gu_34():
    u = []
    if un25:
        u.append(25)
    if un26:
        u.append(26)
    if un27:
        u.append(27)
    if un33:
        u.append(33)
    if un35:
        u.append(35)
    if un41:
        u.append(41)
    if un42:
        u.append(42)
    if un43:
        u.append(43)
    return u
def gu_35():
    u = []
    if un26:
        u.append(26)
    if un27:
        u.append(27)
    if un28:
        u.append(28)
    if un34:
        u.append(34)
    if un36:
        u.append(36)
    if un42:
        u.append(42)
    if un43:
        u.append(43)
    if un44:
        u.append(44)
    return u
def gu_36():
    u = []
    if un27:
        u.append(27)
    if un28:
        u.append(28)
    if un29:
        u.append(29)
    if un35:
        u.append(35)
    if un37:
        u.append(37)
    if un43:
        u.append(43)
    if un44:
        u.append(44)
    if un45:
        u.append(45)
    return u
def gu_37():
    u = []
    if un28:
        u.append(28)
    if un29:
        u.append(29)
    if un30:
        u.append(30)
    if un36:
        u.append(36)
    if un38:
        u.append(38)
    if un44:
        u.append(44)
    if un45:
        u.append(45)
    if un46:
        u.append(46)
    return u
def gu_38():
    u = []
    if un29:
        u.append(29)
    if un30:
        u.append(30)
    if un31:
        u.append(31)
    if un37:
        u.append(37)
    if un39:
        u.append(39)
    if un45:
        u.append(45)
    if un46:
        u.append(46)
    if un47:
        u.append(47)
    return u
def gu_39():
    u = []
    if un30:
        u.append(30)
    if un31:
        u.append(31)
    if un38:
        u.append(38)
    if un46:
        u.append(46)
    if un47:
        u.append(47)
    return u
def gu_40():
    u = []
    if un32:
        u.append(32)
    if un33:
        u.append(33)
    if un41:
        u.append(41)
    if un48:
        u.append(48)
    if un49:
        u.append(49)
    return u
def gu_41():
    u = []
    if un32:
        u.append(32)
    if un33:
        u.append(33)
    if un34:
        u.append(34)
    if un40:
        u.append(40)
    if un42:
        u.append(42)
    if un48:
        u.append(48)
    if un49:
        u.append(49)
    if un50:
        u.append(50)
    return u
def gu_42():
    u = []
    if un33:
        u.append(33)
    if un34:
        u.append(34)
    if un35:
        u.append(35)
    if un41:
        u.append(41)
    if un43:
        u.append(43)
    if un49:
        u.append(49)
    if un50:
        u.append(50)
    if un51:
        u.append(51)
    return u
def gu_43():
    u = []
    if un34:
        u.append(34)
    if un35:
        u.append(35)
    if un36:
        u.append(36)
    if un42:
        u.append(42)
    if un44:
        u.append(44)
    if un50:
        u.append(50)
    if un51:
        u.append(51)
    if un52:
        u.append(52)
    return u
def gu_44():
    u = []
    if un35:
        u.append(35)
    if un36:
        u.append(36)
    if un37:
        u.append(37)
    if un43:
        u.append(43)
    if un45:
        u.append(45)
    if un51:
        u.append(51)
    if un52:
        u.append(52)
    if un53:
        u.append(53)
    return u
def gu_45():
    u = []
    if un36:
        u.append(36)
    if un37:
        u.append(37)
    if un38:
        u.append(38)
    if un44:
        u.append(44)
    if un46:
        u.append(46)
    if un52:
        u.append(52)
    if un53:
        u.append(53)
    if un54:
        u.append(54)
    return u
def gu_46():
    u = []
    if un37:
        u.append(37)
    if un38:
        u.append(38)
    if un39:
        u.append(39)
    if un45:
        u.append(45)
    if un47:
        u.append(47)
    if un53:
        u.append(53)
    if un54:
        u.append(54)
    if un55:
        u.append(55)
    return u
def gu_47():
    u = []
    if un38:
        u.append(38)
    if un39:
        u.append(39)
    if un46:
        u.append(46)
    if un54:
        u.append(54)
    if un55:
        u.append(55)
    return u
def gu_48():
    u = []
    if un40:
        u.append(40)
    if un41:
        u.append(41)
    if un49:
        u.append(49)
    if un56:
        u.append(56)
    if un57:
        u.append(57)
    return u
def gu_49():
    u = []
    if un40:
        u.append(40)
    if un41:
        u.append(41)
    if un42:
        u.append(42)
    if un48:
        u.append(48)
    if un50:
        u.append(50)
    if un56:
        u.append(56)
    if un57:
        u.append(57)
    if un58:
        u.append(58)
    return u
def gu_50():
    u = []
    if un41:
        u.append(41)
    if un42:
        u.append(42)
    if un43:
        u.append(43)
    if un49:
        u.append(49)
    if un51:
        u.append(51)
    if un57:
        u.append(57)
    if un58:
        u.append(58)
    if un59:
        u.append(59)
    return u
def gu_51():
    u = []
    if un42:
        u.append(42)
    if un43:
        u.append(43)
    if un44:
        u.append(44)
    if un50:
        u.append(50)
    if un52:
        u.append(52)
    if un58:
        u.append(58)
    if un59:
        u.append(59)
    if un60:
        u.append(60)
    return u
def gu_52():
    u = []
    if un43:
        u.append(43)
    if un44:
        u.append(44)
    if un45:
        u.append(45)
    if un51:
        u.append(51)
    if un53:
        u.append(53)
    if un59:
        u.append(59)
    if un60:
        u.append(60)
    if un61:
        u.append(61)
    return u
def gu_53():
    u = []
    if un44:
        u.append(44)
    if un45:
        u.append(45)
    if un46:
        u.append(46)
    if un52:
        u.append(52)
    if un54:
        u.append(54)
    if un60:
        u.append(60)
    if un61:
        u.append(61)
    if un62:
        u.append(62)
    return u
def gu_54():
    u = []
    if un45:
        u.append(45)
    if un46:
        u.append(46)
    if un47:
        u.append(47)
    if un53:
        u.append(53)
    if un55:
        u.append(55)
    if un61:
        u.append(61)
    if un62:
        u.append(62)
    if un63:
        u.append(63)
    return u
def gu_55():
    u = []
    if un46:
        u.append(46)
    if un47:
        u.append(47)
    if un54:
        u.append(54)
    if un62:
        u.append(62)
    if un63:
        u.append(63)
    return u
def gu_56():
    u = []
    if un48:
        u.append(48)
    if un49:
        u.append(49)
    if un57:
        u.append(57)
    return u
def gu_57():
    u = []
    if un48:
        u.append(48)
    if un49:
        u.append(49)
    if un50:
        u.append(50)
    if un56:
        u.append(56)
    if un58:
        u.append(58)
    return u
def gu_58():
    u = []
    if un49:
        u.append(49)
    if un50:
        u.append(50)
    if un51:
        u.append(51)
    if un57:
        u.append(57)
    if un59:
        u.append(59)
    return u
def gu_59():
    u = []
    if un50:
        u.append(50)
    if un51:
        u.append(51)
    if un52:
        u.append(52)
    if un58:
        u.append(58)
    if un60:
        u.append(60)
    return u
def gu_60():
    u = []
    if un51:
        u.append(51)
    if un52:
        u.append(52)
    if un53:
        u.append(53)
    if un59:
        u.append(59)
    if un61:
        u.append(61)
    return u
def gu_61():
    u = []
    if un52:
        u.append(52)
    if un53:
        u.append(53)
    if un54:
        u.append(54)
    if un60:
        u.append(60)
    if un62:
        u.append(62)
    return u
def gu_62():
    u = []
    if un53:
        u.append(53)
    if un54:
        u.append(54)
    if un55:
        u.append(55)
    if un61:
        u.append(61)
    if un63:
        u.append(63)
    return u
def gu_63():
    u = []
    if un54:
        u.append(54)
    if un55:
        u.append(55)
    if un62:
        u.append(62)
    return u

def clr_0():
    global sf0
    global av0
    global rs0
    global is0
    sf0 = 0
    av0 = 0
    rs0, is0 = rs0
def clr_1():
    global sf1
    global av1
    global rs0
    global is0
    sf1 = 0
    av1 = 0
    rs0, is0 = rs0
def clr_2():
    global sf2
    global av2
    global rs0
    global is0
    sf2 = 0
    av2 = 0
    rs0, is0 = rs0
def clr_3():
    global sf3
    global av3
    global rs0
    global is0
    sf3 = 0
    av3 = 0
    rs0, is0 = rs0
def clr_4():
    global sf4
    global av4
    global rs0
    global is0
    sf4 = 0
    av4 = 0
    rs0, is0 = rs0
def clr_5():
    global sf5
    global av5
    global rs0
    global is0
    sf5 = 0
    av5 = 0
    rs0, is0 = rs0
def clr_6():
    global sf6
    global av6
    global rs0
    global is0
    sf6 = 0
    av6 = 0
    rs0, is0 = rs0
def clr_7():
    global sf7
    global av7
    global rs0
    global is0
    sf7 = 0
    av7 = 0
    rs0, is0 = rs0
def clr_8():
    global sf8
    global av8
    global rs1
    global is1
    sf8 = 0
    av8 = 0
    rs1, is1 = rs1
def clr_9():
    global sf9
    global av9
    global rs1
    global is1
    sf9 = 0
    av9 = 0
    rs1, is1 = rs1
def clr_10():
    global sf10
    global av10
    global rs1
    global is1
    sf10 = 0
    av10 = 0
    rs1, is1 = rs1
def clr_11():
    global sf11
    global av11
    global rs1
    global is1
    sf11 = 0
    av11 = 0
    rs1, is1 = rs1
def clr_12():
    global sf12
    global av12
    global rs1
    global is1
    sf12 = 0
    av12 = 0
    rs1, is1 = rs1
def clr_13():
    global sf13
    global av13
    global rs1
    global is1
    sf13 = 0
    av13 = 0
    rs1, is1 = rs1
def clr_14():
    global sf14
    global av14
    global rs1
    global is1
    sf14 = 0
    av14 = 0
    rs1, is1 = rs1
def clr_15():
    global sf15
    global av15
    global rs1
    global is1
    sf15 = 0
    av15 = 0
    rs1, is1 = rs1
def clr_16():
    global sf16
    global av16
    global rs2
    global is2
    sf16 = 0
    av16 = 0
    rs2, is2 = rs2
def clr_17():
    global sf17
    global av17
    global rs2
    global is2
    sf17 = 0
    av17 = 0
    rs2, is2 = rs2
def clr_18():
    global sf18
    global av18
    global rs2
    global is2
    sf18 = 0
    av18 = 0
    rs2, is2 = rs2
def clr_19():
    global sf19
    global av19
    global rs2
    global is2
    sf19 = 0
    av19 = 0
    rs2, is2 = rs2
def clr_20():
    global sf20
    global av20
    global rs2
    global is2
    sf20 = 0
    av20 = 0
    rs2, is2 = rs2
def clr_21():
    global sf21
    global av21
    global rs2
    global is2
    sf21 = 0
    av21 = 0
    rs2, is2 = rs2
def clr_22():
    global sf22
    global av22
    global rs2
    global is2
    sf22 = 0
    av22 = 0
    rs2, is2 = rs2
def clr_23():
    global sf23
    global av23
    global rs2
    global is2
    sf23 = 0
    av23 = 0
    rs2, is2 = rs2
def clr_24():
    global sf24
    global av24
    global rs3
    global is3
    sf24 = 0
    av24 = 0
    rs3, is3 = rs3
def clr_25():
    global sf25
    global av25
    global rs3
    global is3
    sf25 = 0
    av25 = 0
    rs3, is3 = rs3
def clr_26():
    global sf26
    global av26
    global rs3
    global is3
    sf26 = 0
    av26 = 0
    rs3, is3 = rs3
def clr_27():
    global sf27
    global av27
    global rs3
    global is3
    sf27 = 0
    av27 = 0
    rs3, is3 = rs3
def clr_28():
    global sf28
    global av28
    global rs3
    global is3
    sf28 = 0
    av28 = 0
    rs3, is3 = rs3
def clr_29():
    global sf29
    global av29
    global rs3
    global is3
    sf29 = 0
    av29 = 0
    rs3, is3 = rs3
def clr_30():
    global sf30
    global av30
    global rs3
    global is3
    sf30 = 0
    av30 = 0
    rs3, is3 = rs3
def clr_31():
    global sf31
    global av31
    global rs3
    global is3
    sf31 = 0
    av31 = 0
    rs3, is3 = rs3
def clr_32():
    global sf32
    global av32
    global rs4
    global is4
    sf32 = 0
    av32 = 0
    rs4, is4 = rs4
def clr_33():
    global sf33
    global av33
    global rs4
    global is4
    sf33 = 0
    av33 = 0
    rs4, is4 = rs4
def clr_34():
    global sf34
    global av34
    global rs4
    global is4
    sf34 = 0
    av34 = 0
    rs4, is4 = rs4
def clr_35():
    global sf35
    global av35
    global rs4
    global is4
    sf35 = 0
    av35 = 0
    rs4, is4 = rs4
def clr_36():
    global sf36
    global av36
    global rs4
    global is4
    sf36 = 0
    av36 = 0
    rs4, is4 = rs4
def clr_37():
    global sf37
    global av37
    global rs4
    global is4
    sf37 = 0
    av37 = 0
    rs4, is4 = rs4
def clr_38():
    global sf38
    global av38
    global rs4
    global is4
    sf38 = 0
    av38 = 0
    rs4, is4 = rs4
def clr_39():
    global sf39
    global av39
    global rs4
    global is4
    sf39 = 0
    av39 = 0
    rs4, is4 = rs4
def clr_40():
    global sf40
    global av40
    global rs5
    global is5
    sf40 = 0
    av40 = 0
    rs5, is5 = rs5
def clr_41():
    global sf41
    global av41
    global rs5
    global is5
    sf41 = 0
    av41 = 0
    rs5, is5 = rs5
def clr_42():
    global sf42
    global av42
    global rs5
    global is5
    sf42 = 0
    av42 = 0
    rs5, is5 = rs5
def clr_43():
    global sf43
    global av43
    global rs5
    global is5
    sf43 = 0
    av43 = 0
    rs5, is5 = rs5
def clr_44():
    global sf44
    global av44
    global rs5
    global is5
    sf44 = 0
    av44 = 0
    rs5, is5 = rs5
def clr_45():
    global sf45
    global av45
    global rs5
    global is5
    sf45 = 0
    av45 = 0
    rs5, is5 = rs5
def clr_46():
    global sf46
    global av46
    global rs5
    global is5
    sf46 = 0
    av46 = 0
    rs5, is5 = rs5
def clr_47():
    global sf47
    global av47
    global rs5
    global is5
    sf47 = 0
    av47 = 0
    rs5, is5 = rs5
def clr_48():
    global sf48
    global av48
    global rs6
    global is6
    sf48 = 0
    av48 = 0
    rs6, is6 = rs6
def clr_49():
    global sf49
    global av49
    global rs6
    global is6
    sf49 = 0
    av49 = 0
    rs6, is6 = rs6
def clr_50():
    global sf50
    global av50
    global rs6
    global is6
    sf50 = 0
    av50 = 0
    rs6, is6 = rs6
def clr_51():
    global sf51
    global av51
    global rs6
    global is6
    sf51 = 0
    av51 = 0
    rs6, is6 = rs6
def clr_52():
    global sf52
    global av52
    global rs6
    global is6
    sf52 = 0
    av52 = 0
    rs6, is6 = rs6
def clr_53():
    global sf53
    global av53
    global rs6
    global is6
    sf53 = 0
    av53 = 0
    rs6, is6 = rs6
def clr_54():
    global sf54
    global av54
    global rs6
    global is6
    sf54 = 0
    av54 = 0
    rs6, is6 = rs6
def clr_55():
    global sf55
    global av55
    global rs6
    global is6
    sf55 = 0
    av55 = 0
    rs6, is6 = rs6
def clr_56():
    global sf56
    global av56
    global rs7
    global is7
    sf56 = 0
    av56 = 0
    rs7, is7 = rs7
def clr_57():
    global sf57
    global av57
    global rs7
    global is7
    sf57 = 0
    av57 = 0
    rs7, is7 = rs7
def clr_58():
    global sf58
    global av58
    global rs7
    global is7
    sf58 = 0
    av58 = 0
    rs7, is7 = rs7
def clr_59():
    global sf59
    global av59
    global rs7
    global is7
    sf59 = 0
    av59 = 0
    rs7, is7 = rs7
def clr_60():
    global sf60
    global av60
    global rs7
    global is7
    sf60 = 0
    av60 = 0
    rs7, is7 = rs7
def clr_61():
    global sf61
    global av61
    global rs7
    global is7
    sf61 = 0
    av61 = 0
    rs7, is7 = rs7
def clr_62():
    global sf62
    global av62
    global rs7
    global is7
    sf62 = 0
    av62 = 0
    rs7, is7 = rs7
def clr_63():
    global sf63
    global av63
    global rs7
    global is7
    sf63 = 0
    av63 = 0
    rs7, is7 = rs7

def set_ex_0():
    global ex0
    ex0 = 1
def set_ex_1():
    global ex1
    ex1 = 1
def set_ex_2():
    global ex2
    ex2 = 1
def set_ex_3():
    global ex3
    ex3 = 1
def set_ex_4():
    global ex4
    ex4 = 1
def set_ex_5():
    global ex5
    ex5 = 1
def set_ex_6():
    global ex6
    ex6 = 1
def set_ex_7():
    global ex7
    ex7 = 1
def set_ex_8():
    global ex8
    ex8 = 1
def set_ex_9():
    global ex9
    ex9 = 1
def set_ex_10():
    global ex10
    ex10 = 1
def set_ex_11():
    global ex11
    ex11 = 1
def set_ex_12():
    global ex12
    ex12 = 1
def set_ex_13():
    global ex13
    ex13 = 1
def set_ex_14():
    global ex14
    ex14 = 1
def set_ex_15():
    global ex15
    ex15 = 1
def set_ex_16():
    global ex16
    ex16 = 1
def set_ex_17():
    global ex17
    ex17 = 1
def set_ex_18():
    global ex18
    ex18 = 1
def set_ex_19():
    global ex19
    ex19 = 1
def set_ex_20():
    global ex20
    ex20 = 1
def set_ex_21():
    global ex21
    ex21 = 1
def set_ex_22():
    global ex22
    ex22 = 1
def set_ex_23():
    global ex23
    ex23 = 1
def set_ex_24():
    global ex24
    ex24 = 1
def set_ex_25():
    global ex25
    ex25 = 1
def set_ex_26():
    global ex26
    ex26 = 1
def set_ex_27():
    global ex27
    ex27 = 1
def set_ex_28():
    global ex28
    ex28 = 1
def set_ex_29():
    global ex29
    ex29 = 1
def set_ex_30():
    global ex30
    ex30 = 1
def set_ex_31():
    global ex31
    ex31 = 1
def set_ex_32():
    global ex32
    ex32 = 1
def set_ex_33():
    global ex33
    ex33 = 1
def set_ex_34():
    global ex34
    ex34 = 1
def set_ex_35():
    global ex35
    ex35 = 1
def set_ex_36():
    global ex36
    ex36 = 1
def set_ex_37():
    global ex37
    ex37 = 1
def set_ex_38():
    global ex38
    ex38 = 1
def set_ex_39():
    global ex39
    ex39 = 1
def set_ex_40():
    global ex40
    ex40 = 1
def set_ex_41():
    global ex41
    ex41 = 1
def set_ex_42():
    global ex42
    ex42 = 1
def set_ex_43():
    global ex43
    ex43 = 1
def set_ex_44():
    global ex44
    ex44 = 1
def set_ex_45():
    global ex45
    ex45 = 1
def set_ex_46():
    global ex46
    ex46 = 1
def set_ex_47():
    global ex47
    ex47 = 1
def set_ex_48():
    global ex48
    ex48 = 1
def set_ex_49():
    global ex49
    ex49 = 1
def set_ex_50():
    global ex50
    ex50 = 1
def set_ex_51():
    global ex51
    ex51 = 1
def set_ex_52():
    global ex52
    ex52 = 1
def set_ex_53():
    global ex53
    ex53 = 1
def set_ex_54():
    global ex54
    ex54 = 1
def set_ex_55():
    global ex55
    ex55 = 1
def set_ex_56():
    global ex56
    ex56 = 1
def set_ex_57():
    global ex57
    ex57 = 1
def set_ex_58():
    global ex58
    ex58 = 1
def set_ex_59():
    global ex59
    ex59 = 1
def set_ex_60():
    global ex60
    ex60 = 1
def set_ex_61():
    global ex61
    ex61 = 1
def set_ex_62():
    global ex62
    ex62 = 1
def set_ex_63():
    global ex63
    ex63 = 1

def set_clue_0(r, s):
    global rm0
    global sl0
    global w1
    global w8
    global w9
    rm0 = r
    sl0 = s
    w1 = 1
    w8 = 1
    w9 = 1
def set_clue_1(r, s):
    global rm1
    global sl1
    global w0
    global w2
    global w8
    global w9
    global w10
    rm1 = r
    sl1 = s
    w0 = 1
    w2 = 1
    w8 = 1
    w9 = 1
    w10 = 1
def set_clue_2(r, s):
    global rm2
    global sl2
    global w1
    global w3
    global w9
    global w10
    global w11
    rm2 = r
    sl2 = s
    w1 = 1
    w3 = 1
    w9 = 1
    w10 = 1
    w11 = 1
def set_clue_3(r, s):
    global rm3
    global sl3
    global w2
    global w4
    global w10
    global w11
    global w12
    rm3 = r
    sl3 = s
    w2 = 1
    w4 = 1
    w10 = 1
    w11 = 1
    w12 = 1
def set_clue_4(r, s):
    global rm4
    global sl4
    global w3
    global w5
    global w11
    global w12
    global w13
    rm4 = r
    sl4 = s
    w3 = 1
    w5 = 1
    w11 = 1
    w12 = 1
    w13 = 1
def set_clue_5(r, s):
    global rm5
    global sl5
    global w4
    global w6
    global w12
    global w13
    global w14
    rm5 = r
    sl5 = s
    w4 = 1
    w6 = 1
    w12 = 1
    w13 = 1
    w14 = 1
def set_clue_6(r, s):
    global rm6
    global sl6
    global w5
    global w7
    global w13
    global w14
    global w15
    rm6 = r
    sl6 = s
    w5 = 1
    w7 = 1
    w13 = 1
    w14 = 1
    w15 = 1
def set_clue_7(r, s):
    global rm7
    global sl7
    global w6
    global w14
    global w15
    rm7 = r
    sl7 = s
    w6 = 1
    w14 = 1
    w15 = 1
def set_clue_8(r, s):
    global rm8
    global sl8
    global w0
    global w1
    global w9
    global w16
    global w17
    rm8 = r
    sl8 = s
    w0 = 1
    w1 = 1
    w9 = 1
    w16 = 1
    w17 = 1
def set_clue_9(r, s):
    global rm9
    global sl9
    global w0
    global w1
    global w2
    global w8
    global w10
    global w16
    global w17
    global w18
    rm9 = r
    sl9 = s
    w0 = 1
    w1 = 1
    w2 = 1
    w8 = 1
    w10 = 1
    w16 = 1
    w17 = 1
    w18 = 1
def set_clue_10(r, s):
    global rm10
    global sl10
    global w1
    global w2
    global w3
    global w9
    global w11
    global w17
    global w18
    global w19
    rm10 = r
    sl10 = s
    w1 = 1
    w2 = 1
    w3 = 1
    w9 = 1
    w11 = 1
    w17 = 1
    w18 = 1
    w19 = 1
def set_clue_11(r, s):
    global rm11
    global sl11
    global w2
    global w3
    global w4
    global w10
    global w12
    global w18
    global w19
    global w20
    rm11 = r
    sl11 = s
    w2 = 1
    w3 = 1
    w4 = 1
    w10 = 1
    w12 = 1
    w18 = 1
    w19 = 1
    w20 = 1
def set_clue_12(r, s):
    global rm12
    global sl12
    global w3
    global w4
    global w5
    global w11
    global w13
    global w19
    global w20
    global w21
    rm12 = r
    sl12 = s
    w3 = 1
    w4 = 1
    w5 = 1
    w11 = 1
    w13 = 1
    w19 = 1
    w20 = 1
    w21 = 1
def set_clue_13(r, s):
    global rm13
    global sl13
    global w4
    global w5
    global w6
    global w12
    global w14
    global w20
    global w21
    global w22
    rm13 = r
    sl13 = s
    w4 = 1
    w5 = 1
    w6 = 1
    w12 = 1
    w14 = 1
    w20 = 1
    w21 = 1
    w22 = 1
def set_clue_14(r, s):
    global rm14
    global sl14
    global w5
    global w6
    global w7
    global w13
    global w15
    global w21
    global w22
    global w23
    rm14 = r
    sl14 = s
    w5 = 1
    w6 = 1
    w7 = 1
    w13 = 1
    w15 = 1
    w21 = 1
    w22 = 1
    w23 = 1
def set_clue_15(r, s):
    global rm15
    global sl15
    global w6
    global w7
    global w14
    global w22
    global w23
    rm15 = r
    sl15 = s
    w6 = 1
    w7 = 1
    w14 = 1
    w22 = 1
    w23 = 1
def set_clue_16(r, s):
    global rm16
    global sl16
    global w8
    global w9
    global w17
    global w24
    global w25
    rm16 = r
    sl16 = s
    w8 = 1
    w9 = 1
    w17 = 1
    w24 = 1
    w25 = 1
def set_clue_17(r, s):
    global rm17
    global sl17
    global w8
    global w9
    global w10
    global w16
    global w18
    global w24
    global w25
    global w26
    rm17 = r
    sl17 = s
    w8 = 1
    w9 = 1
    w10 = 1
    w16 = 1
    w18 = 1
    w24 = 1
    w25 = 1
    w26 = 1
def set_clue_18(r, s):
    global rm18
    global sl18
    global w9
    global w10
    global w11
    global w17
    global w19
    global w25
    global w26
    global w27
    rm18 = r
    sl18 = s
    w9 = 1
    w10 = 1
    w11 = 1
    w17 = 1
    w19 = 1
    w25 = 1
    w26 = 1
    w27 = 1
def set_clue_19(r, s):
    global rm19
    global sl19
    global w10
    global w11
    global w12
    global w18
    global w20
    global w26
    global w27
    global w28
    rm19 = r
    sl19 = s
    w10 = 1
    w11 = 1
    w12 = 1
    w18 = 1
    w20 = 1
    w26 = 1
    w27 = 1
    w28 = 1
def set_clue_20(r, s):
    global rm20
    global sl20
    global w11
    global w12
    global w13
    global w19
    global w21
    global w27
    global w28
    global w29
    rm20 = r
    sl20 = s
    w11 = 1
    w12 = 1
    w13 = 1
    w19 = 1
    w21 = 1
    w27 = 1
    w28 = 1
    w29 = 1
def set_clue_21(r, s):
    global rm21
    global sl21
    global w12
    global w13
    global w14
    global w20
    global w22
    global w28
    global w29
    global w30
    rm21 = r
    sl21 = s
    w12 = 1
    w13 = 1
    w14 = 1
    w20 = 1
    w22 = 1
    w28 = 1
    w29 = 1
    w30 = 1
def set_clue_22(r, s):
    global rm22
    global sl22
    global w13
    global w14
    global w15
    global w21
    global w23
    global w29
    global w30
    global w31
    rm22 = r
    sl22 = s
    w13 = 1
    w14 = 1
    w15 = 1
    w21 = 1
    w23 = 1
    w29 = 1
    w30 = 1
    w31 = 1
def set_clue_23(r, s):
    global rm23
    global sl23
    global w14
    global w15
    global w22
    global w30
    global w31
    rm23 = r
    sl23 = s
    w14 = 1
    w15 = 1
    w22 = 1
    w30 = 1
    w31 = 1
def set_clue_24(r, s):
    global rm24
    global sl24
    global w16
    global w17
    global w25
    global w32
    global w33
    rm24 = r
    sl24 = s
    w16 = 1
    w17 = 1
    w25 = 1
    w32 = 1
    w33 = 1
def set_clue_25(r, s):
    global rm25
    global sl25
    global w16
    global w17
    global w18
    global w24
    global w26
    global w32
    global w33
    global w34
    rm25 = r
    sl25 = s
    w16 = 1
    w17 = 1
    w18 = 1
    w24 = 1
    w26 = 1
    w32 = 1
    w33 = 1
    w34 = 1
def set_clue_26(r, s):
    global rm26
    global sl26
    global w17
    global w18
    global w19
    global w25
    global w27
    global w33
    global w34
    global w35
    rm26 = r
    sl26 = s
    w17 = 1
    w18 = 1
    w19 = 1
    w25 = 1
    w27 = 1
    w33 = 1
    w34 = 1
    w35 = 1
def set_clue_27(r, s):
    global rm27
    global sl27
    global w18
    global w19
    global w20
    global w26
    global w28
    global w34
    global w35
    global w36
    rm27 = r
    sl27 = s
    w18 = 1
    w19 = 1
    w20 = 1
    w26 = 1
    w28 = 1
    w34 = 1
    w35 = 1
    w36 = 1
def set_clue_28(r, s):
    global rm28
    global sl28
    global w19
    global w20
    global w21
    global w27
    global w29
    global w35
    global w36
    global w37
    rm28 = r
    sl28 = s
    w19 = 1
    w20 = 1
    w21 = 1
    w27 = 1
    w29 = 1
    w35 = 1
    w36 = 1
    w37 = 1
def set_clue_29(r, s):
    global rm29
    global sl29
    global w20
    global w21
    global w22
    global w28
    global w30
    global w36
    global w37
    global w38
    rm29 = r
    sl29 = s
    w20 = 1
    w21 = 1
    w22 = 1
    w28 = 1
    w30 = 1
    w36 = 1
    w37 = 1
    w38 = 1
def set_clue_30(r, s):
    global rm30
    global sl30
    global w21
    global w22
    global w23
    global w29
    global w31
    global w37
    global w38
    global w39
    rm30 = r
    sl30 = s
    w21 = 1
    w22 = 1
    w23 = 1
    w29 = 1
    w31 = 1
    w37 = 1
    w38 = 1
    w39 = 1
def set_clue_31(r, s):
    global rm31
    global sl31
    global w22
    global w23
    global w30
    global w38
    global w39
    rm31 = r
    sl31 = s
    w22 = 1
    w23 = 1
    w30 = 1
    w38 = 1
    w39 = 1
def set_clue_32(r, s):
    global rm32
    global sl32
    global w24
    global w25
    global w33
    global w40
    global w41
    rm32 = r
    sl32 = s
    w24 = 1
    w25 = 1
    w33 = 1
    w40 = 1
    w41 = 1
def set_clue_33(r, s):
    global rm33
    global sl33
    global w24
    global w25
    global w26
    global w32
    global w34
    global w40
    global w41
    global w42
    rm33 = r
    sl33 = s
    w24 = 1
    w25 = 1
    w26 = 1
    w32 = 1
    w34 = 1
    w40 = 1
    w41 = 1
    w42 = 1
def set_clue_34(r, s):
    global rm34
    global sl34
    global w25
    global w26
    global w27
    global w33
    global w35
    global w41
    global w42
    global w43
    rm34 = r
    sl34 = s
    w25 = 1
    w26 = 1
    w27 = 1
    w33 = 1
    w35 = 1
    w41 = 1
    w42 = 1
    w43 = 1
def set_clue_35(r, s):
    global rm35
    global sl35
    global w26
    global w27
    global w28
    global w34
    global w36
    global w42
    global w43
    global w44
    rm35 = r
    sl35 = s
    w26 = 1
    w27 = 1
    w28 = 1
    w34 = 1
    w36 = 1
    w42 = 1
    w43 = 1
    w44 = 1
def set_clue_36(r, s):
    global rm36
    global sl36
    global w27
    global w28
    global w29
    global w35
    global w37
    global w43
    global w44
    global w45
    rm36 = r
    sl36 = s
    w27 = 1
    w28 = 1
    w29 = 1
    w35 = 1
    w37 = 1
    w43 = 1
    w44 = 1
    w45 = 1
def set_clue_37(r, s):
    global rm37
    global sl37
    global w28
    global w29
    global w30
    global w36
    global w38
    global w44
    global w45
    global w46
    rm37 = r
    sl37 = s
    w28 = 1
    w29 = 1
    w30 = 1
    w36 = 1
    w38 = 1
    w44 = 1
    w45 = 1
    w46 = 1
def set_clue_38(r, s):
    global rm38
    global sl38
    global w29
    global w30
    global w31
    global w37
    global w39
    global w45
    global w46
    global w47
    rm38 = r
    sl38 = s
    w29 = 1
    w30 = 1
    w31 = 1
    w37 = 1
    w39 = 1
    w45 = 1
    w46 = 1
    w47 = 1
def set_clue_39(r, s):
    global rm39
    global sl39
    global w30
    global w31
    global w38
    global w46
    global w47
    rm39 = r
    sl39 = s
    w30 = 1
    w31 = 1
    w38 = 1
    w46 = 1
    w47 = 1
def set_clue_40(r, s):
    global rm40
    global sl40
    global w32
    global w33
    global w41
    global w48
    global w49
    rm40 = r
    sl40 = s
    w32 = 1
    w33 = 1
    w41 = 1
    w48 = 1
    w49 = 1
def set_clue_41(r, s):
    global rm41
    global sl41
    global w32
    global w33
    global w34
    global w40
    global w42
    global w48
    global w49
    global w50
    rm41 = r
    sl41 = s
    w32 = 1
    w33 = 1
    w34 = 1
    w40 = 1
    w42 = 1
    w48 = 1
    w49 = 1
    w50 = 1
def set_clue_42(r, s):
    global rm42
    global sl42
    global w33
    global w34
    global w35
    global w41
    global w43
    global w49
    global w50
    global w51
    rm42 = r
    sl42 = s
    w33 = 1
    w34 = 1
    w35 = 1
    w41 = 1
    w43 = 1
    w49 = 1
    w50 = 1
    w51 = 1
def set_clue_43(r, s):
    global rm43
    global sl43
    global w34
    global w35
    global w36
    global w42
    global w44
    global w50
    global w51
    global w52
    rm43 = r
    sl43 = s
    w34 = 1
    w35 = 1
    w36 = 1
    w42 = 1
    w44 = 1
    w50 = 1
    w51 = 1
    w52 = 1
def set_clue_44(r, s):
    global rm44
    global sl44
    global w35
    global w36
    global w37
    global w43
    global w45
    global w51
    global w52
    global w53
    rm44 = r
    sl44 = s
    w35 = 1
    w36 = 1
    w37 = 1
    w43 = 1
    w45 = 1
    w51 = 1
    w52 = 1
    w53 = 1
def set_clue_45(r, s):
    global rm45
    global sl45
    global w36
    global w37
    global w38
    global w44
    global w46
    global w52
    global w53
    global w54
    rm45 = r
    sl45 = s
    w36 = 1
    w37 = 1
    w38 = 1
    w44 = 1
    w46 = 1
    w52 = 1
    w53 = 1
    w54 = 1
def set_clue_46(r, s):
    global rm46
    global sl46
    global w37
    global w38
    global w39
    global w45
    global w47
    global w53
    global w54
    global w55
    rm46 = r
    sl46 = s
    w37 = 1
    w38 = 1
    w39 = 1
    w45 = 1
    w47 = 1
    w53 = 1
    w54 = 1
    w55 = 1
def set_clue_47(r, s):
    global rm47
    global sl47
    global w38
    global w39
    global w46
    global w54
    global w55
    rm47 = r
    sl47 = s
    w38 = 1
    w39 = 1
    w46 = 1
    w54 = 1
    w55 = 1
def set_clue_48(r, s):
    global rm48
    global sl48
    global w40
    global w41
    global w49
    global w56
    global w57
    rm48 = r
    sl48 = s
    w40 = 1
    w41 = 1
    w49 = 1
    w56 = 1
    w57 = 1
def set_clue_49(r, s):
    global rm49
    global sl49
    global w40
    global w41
    global w42
    global w48
    global w50
    global w56
    global w57
    global w58
    rm49 = r
    sl49 = s
    w40 = 1
    w41 = 1
    w42 = 1
    w48 = 1
    w50 = 1
    w56 = 1
    w57 = 1
    w58 = 1
def set_clue_50(r, s):
    global rm50
    global sl50
    global w41
    global w42
    global w43
    global w49
    global w51
    global w57
    global w58
    global w59
    rm50 = r
    sl50 = s
    w41 = 1
    w42 = 1
    w43 = 1
    w49 = 1
    w51 = 1
    w57 = 1
    w58 = 1
    w59 = 1
def set_clue_51(r, s):
    global rm51
    global sl51
    global w42
    global w43
    global w44
    global w50
    global w52
    global w58
    global w59
    global w60
    rm51 = r
    sl51 = s
    w42 = 1
    w43 = 1
    w44 = 1
    w50 = 1
    w52 = 1
    w58 = 1
    w59 = 1
    w60 = 1
def set_clue_52(r, s):
    global rm52
    global sl52
    global w43
    global w44
    global w45
    global w51
    global w53
    global w59
    global w60
    global w61
    rm52 = r
    sl52 = s
    w43 = 1
    w44 = 1
    w45 = 1
    w51 = 1
    w53 = 1
    w59 = 1
    w60 = 1
    w61 = 1
def set_clue_53(r, s):
    global rm53
    global sl53
    global w44
    global w45
    global w46
    global w52
    global w54
    global w60
    global w61
    global w62
    rm53 = r
    sl53 = s
    w44 = 1
    w45 = 1
    w46 = 1
    w52 = 1
    w54 = 1
    w60 = 1
    w61 = 1
    w62 = 1
def set_clue_54(r, s):
    global rm54
    global sl54
    global w45
    global w46
    global w47
    global w53
    global w55
    global w61
    global w62
    global w63
    rm54 = r
    sl54 = s
    w45 = 1
    w46 = 1
    w47 = 1
    w53 = 1
    w55 = 1
    w61 = 1
    w62 = 1
    w63 = 1
def set_clue_55(r, s):
    global rm55
    global sl55
    global w46
    global w47
    global w54
    global w62
    global w63
    rm55 = r
    sl55 = s
    w46 = 1
    w47 = 1
    w54 = 1
    w62 = 1
    w63 = 1
def set_clue_56(r, s):
    global rm56
    global sl56
    global w48
    global w49
    global w57
    rm56 = r
    sl56 = s
    w48 = 1
    w49 = 1
    w57 = 1
def set_clue_57(r, s):
    global rm57
    global sl57
    global w48
    global w49
    global w50
    global w56
    global w58
    rm57 = r
    sl57 = s
    w48 = 1
    w49 = 1
    w50 = 1
    w56 = 1
    w58 = 1
def set_clue_58(r, s):
    global rm58
    global sl58
    global w49
    global w50
    global w51
    global w57
    global w59
    rm58 = r
    sl58 = s
    w49 = 1
    w50 = 1
    w51 = 1
    w57 = 1
    w59 = 1
def set_clue_59(r, s):
    global rm59
    global sl59
    global w50
    global w51
    global w52
    global w58
    global w60
    rm59 = r
    sl59 = s
    w50 = 1
    w51 = 1
    w52 = 1
    w58 = 1
    w60 = 1
def set_clue_60(r, s):
    global rm60
    global sl60
    global w51
    global w52
    global w53
    global w59
    global w61
    rm60 = r
    sl60 = s
    w51 = 1
    w52 = 1
    w53 = 1
    w59 = 1
    w61 = 1
def set_clue_61(r, s):
    global rm61
    global sl61
    global w52
    global w53
    global w54
    global w60
    global w62
    rm61 = r
    sl61 = s
    w52 = 1
    w53 = 1
    w54 = 1
    w60 = 1
    w62 = 1
def set_clue_62(r, s):
    global rm62
    global sl62
    global w53
    global w54
    global w55
    global w61
    global w63
    rm62 = r
    sl62 = s
    w53 = 1
    w54 = 1
    w55 = 1
    w61 = 1
    w63 = 1
def set_clue_63(r, s):
    global rm63
    global sl63
    global w54
    global w55
    global w62
    rm63 = r
    sl63 = s
    w54 = 1
    w55 = 1
    w62 = 1

def get_rs_0():
    return (rm0, sl0)
def get_rs_1():
    return (rm1, sl1)
def get_rs_2():
    return (rm2, sl2)
def get_rs_3():
    return (rm3, sl3)
def get_rs_4():
    return (rm4, sl4)
def get_rs_5():
    return (rm5, sl5)
def get_rs_6():
    return (rm6, sl6)
def get_rs_7():
    return (rm7, sl7)
def get_rs_8():
    return (rm8, sl8)
def get_rs_9():
    return (rm9, sl9)
def get_rs_10():
    return (rm10, sl10)
def get_rs_11():
    return (rm11, sl11)
def get_rs_12():
    return (rm12, sl12)
def get_rs_13():
    return (rm13, sl13)
def get_rs_14():
    return (rm14, sl14)
def get_rs_15():
    return (rm15, sl15)
def get_rs_16():
    return (rm16, sl16)
def get_rs_17():
    return (rm17, sl17)
def get_rs_18():
    return (rm18, sl18)
def get_rs_19():
    return (rm19, sl19)
def get_rs_20():
    return (rm20, sl20)
def get_rs_21():
    return (rm21, sl21)
def get_rs_22():
    return (rm22, sl22)
def get_rs_23():
    return (rm23, sl23)
def get_rs_24():
    return (rm24, sl24)
def get_rs_25():
    return (rm25, sl25)
def get_rs_26():
    return (rm26, sl26)
def get_rs_27():
    return (rm27, sl27)
def get_rs_28():
    return (rm28, sl28)
def get_rs_29():
    return (rm29, sl29)
def get_rs_30():
    return (rm30, sl30)
def get_rs_31():
    return (rm31, sl31)
def get_rs_32():
    return (rm32, sl32)
def get_rs_33():
    return (rm33, sl33)
def get_rs_34():
    return (rm34, sl34)
def get_rs_35():
    return (rm35, sl35)
def get_rs_36():
    return (rm36, sl36)
def get_rs_37():
    return (rm37, sl37)
def get_rs_38():
    return (rm38, sl38)
def get_rs_39():
    return (rm39, sl39)
def get_rs_40():
    return (rm40, sl40)
def get_rs_41():
    return (rm41, sl41)
def get_rs_42():
    return (rm42, sl42)
def get_rs_43():
    return (rm43, sl43)
def get_rs_44():
    return (rm44, sl44)
def get_rs_45():
    return (rm45, sl45)
def get_rs_46():
    return (rm46, sl46)
def get_rs_47():
    return (rm47, sl47)
def get_rs_48():
    return (rm48, sl48)
def get_rs_49():
    return (rm49, sl49)
def get_rs_50():
    return (rm50, sl50)
def get_rs_51():
    return (rm51, sl51)
def get_rs_52():
    return (rm52, sl52)
def get_rs_53():
    return (rm53, sl53)
def get_rs_54():
    return (rm54, sl54)
def get_rs_55():
    return (rm55, sl55)
def get_rs_56():
    return (rm56, sl56)
def get_rs_57():
    return (rm57, sl57)
def get_rs_58():
    return (rm58, sl58)
def get_rs_59():
    return (rm59, sl59)
def get_rs_60():
    return (rm60, sl60)
def get_rs_61():
    return (rm61, sl61)
def get_rs_62():
    return (rm62, sl62)
def get_rs_63():
    return (rm63, sl63)

def get_st_0():
    return st0
def get_st_1():
    return st1
def get_st_2():
    return st2
def get_st_3():
    return st3
def get_st_4():
    return st4
def get_st_5():
    return st5
def get_st_6():
    return st6
def get_st_7():
    return st7
def get_st_8():
    return st8
def get_st_9():
    return st9
def get_st_10():
    return st10
def get_st_11():
    return st11
def get_st_12():
    return st12
def get_st_13():
    return st13
def get_st_14():
    return st14
def get_st_15():
    return st15
def get_st_16():
    return st16
def get_st_17():
    return st17
def get_st_18():
    return st18
def get_st_19():
    return st19
def get_st_20():
    return st20
def get_st_21():
    return st21
def get_st_22():
    return st22
def get_st_23():
    return st23
def get_st_24():
    return st24
def get_st_25():
    return st25
def get_st_26():
    return st26
def get_st_27():
    return st27
def get_st_28():
    return st28
def get_st_29():
    return st29
def get_st_30():
    return st30
def get_st_31():
    return st31
def get_st_32():
    return st32
def get_st_33():
    return st33
def get_st_34():
    return st34
def get_st_35():
    return st35
def get_st_36():
    return st36
def get_st_37():
    return st37
def get_st_38():
    return st38
def get_st_39():
    return st39
def get_st_40():
    return st40
def get_st_41():
    return st41
def get_st_42():
    return st42
def get_st_43():
    return st43
def get_st_44():
    return st44
def get_st_45():
    return st45
def get_st_46():
    return st46
def get_st_47():
    return st47
def get_st_48():
    return st48
def get_st_49():
    return st49
def get_st_50():
    return st50
def get_st_51():
    return st51
def get_st_52():
    return st52
def get_st_53():
    return st53
def get_st_54():
    return st54
def get_st_55():
    return st55
def get_st_56():
    return st56
def get_st_57():
    return st57
def get_st_58():
    return st58
def get_st_59():
    return st59
def get_st_60():
    return st60
def get_st_61():
    return st61
def get_st_62():
    return st62
def get_st_63():
    return st63

def get_av_0():
    return av0
def get_av_1():
    return av1
def get_av_2():
    return av2
def get_av_3():
    return av3
def get_av_4():
    return av4
def get_av_5():
    return av5
def get_av_6():
    return av6
def get_av_7():
    return av7
def get_av_8():
    return av8
def get_av_9():
    return av9
def get_av_10():
    return av10
def get_av_11():
    return av11
def get_av_12():
    return av12
def get_av_13():
    return av13
def get_av_14():
    return av14
def get_av_15():
    return av15
def get_av_16():
    return av16
def get_av_17():
    return av17
def get_av_18():
    return av18
def get_av_19():
    return av19
def get_av_20():
    return av20
def get_av_21():
    return av21
def get_av_22():
    return av22
def get_av_23():
    return av23
def get_av_24():
    return av24
def get_av_25():
    return av25
def get_av_26():
    return av26
def get_av_27():
    return av27
def get_av_28():
    return av28
def get_av_29():
    return av29
def get_av_30():
    return av30
def get_av_31():
    return av31
def get_av_32():
    return av32
def get_av_33():
    return av33
def get_av_34():
    return av34
def get_av_35():
    return av35
def get_av_36():
    return av36
def get_av_37():
    return av37
def get_av_38():
    return av38
def get_av_39():
    return av39
def get_av_40():
    return av40
def get_av_41():
    return av41
def get_av_42():
    return av42
def get_av_43():
    return av43
def get_av_44():
    return av44
def get_av_45():
    return av45
def get_av_46():
    return av46
def get_av_47():
    return av47
def get_av_48():
    return av48
def get_av_49():
    return av49
def get_av_50():
    return av50
def get_av_51():
    return av51
def get_av_52():
    return av52
def get_av_53():
    return av53
def get_av_54():
    return av54
def get_av_55():
    return av55
def get_av_56():
    return av56
def get_av_57():
    return av57
def get_av_58():
    return av58
def get_av_59():
    return av59
def get_av_60():
    return av60
def get_av_61():
    return av61
def get_av_62():
    return av62
def get_av_63():
    return av63

def sub_0():
    if not rm0:
        return -1
    if rm0 == 1 or sl0 == 1:
        if rm1:
            if un8:
                if un9:
                    if sd(0, 1, 2, rm0, sl0, rm1, sl1):
                        return 1
        if rm2:
            if un1:
                if un9:
                    if sd(0, 2, 2, rm0, sl0, rm2, sl2):
                        return 1
        if rm8:
            if un1:
                if un9:
                    if sd(0, 8, 2, rm0, sl0, rm8, sl8):
                        return 1
        if rm9:
            if un1:
                if un8:
                    if sd(0, 9, 2, rm0, sl0, rm9, sl9):
                        return 1
        if rm10:
            if un1:
                if un9:
                    if sd(0, 10, 2, rm0, sl0, rm10, sl10):
                        return 1
        if rm16:
            if un8:
                if un9:
                    if sd(0, 16, 2, rm0, sl0, rm16, sl16):
                        return 1
        if rm17:
            if un8:
                if un9:
                    if sd(0, 17, 2, rm0, sl0, rm17, sl17):
                        return 1
    return 0
def sub_1():
    if not rm1:
        return -1
    if rm9:
        sh = un0 + un2 + un8 + un10
        if sh >= 2:
            if sd(1, 9, sh, rm1, sl1, rm9, sl9):
                return 1
    if rm17:
        sh = un8 + un9 + un10
        if sh >= 2:
            if sd(1, 17, sh, rm1, sl1, rm17, sl17):
                return 1
    if rm1 == 1 or sl1 == 1:
        if rm2:
            if un9:
                if un10:
                    if sd(1, 2, 2, rm1, sl1, rm2, sl2):
                        return 1
        if rm3:
            if un2:
                if un10:
                    if sd(1, 3, 2, rm1, sl1, rm3, sl3):
                        return 1
        if rm8:
            if un0:
                if un9:
                    if sd(1, 8, 2, rm1, sl1, rm8, sl8):
                        return 1
        if rm10:
            if un2:
                if un9:
                    if sd(1, 10, 2, rm1, sl1, rm10, sl10):
                        return 1
        if rm11:
            if un2:
                if un10:
                    if sd(1, 11, 2, rm1, sl1, rm11, sl11):
                        return 1
        if rm16:
            if un8:
                if un9:
                    if sd(1, 16, 2, rm1, sl1, rm16, sl16):
                        return 1
        if rm18:
            if un9:
                if un10:
                    if sd(1, 18, 2, rm1, sl1, rm18, sl18):
                        return 1
    return 0
def sub_2():
    if not rm2:
        return -1
    if rm10:
        sh = un1 + un3 + un9 + un11
        if sh >= 2:
            if sd(2, 10, sh, rm2, sl2, rm10, sl10):
                return 1
    if rm18:
        sh = un9 + un10 + un11
        if sh >= 2:
            if sd(2, 18, sh, rm2, sl2, rm18, sl18):
                return 1
    if rm2 == 1 or sl2 == 1:
        if rm3:
            if un10:
                if un11:
                    if sd(2, 3, 2, rm2, sl2, rm3, sl3):
                        return 1
        if rm4:
            if un3:
                if un11:
                    if sd(2, 4, 2, rm2, sl2, rm4, sl4):
                        return 1
        if rm8:
            if un1:
                if un9:
                    if sd(2, 8, 2, rm2, sl2, rm8, sl8):
                        return 1
        if rm9:
            if un1:
                if un10:
                    if sd(2, 9, 2, rm2, sl2, rm9, sl9):
                        return 1
        if rm11:
            if un3:
                if un10:
                    if sd(2, 11, 2, rm2, sl2, rm11, sl11):
                        return 1
        if rm12:
            if un3:
                if un11:
                    if sd(2, 12, 2, rm2, sl2, rm12, sl12):
                        return 1
        if rm17:
            if un9:
                if un10:
                    if sd(2, 17, 2, rm2, sl2, rm17, sl17):
                        return 1
        if rm19:
            if un10:
                if un11:
                    if sd(2, 19, 2, rm2, sl2, rm19, sl19):
                        return 1
    return 0
def sub_3():
    if not rm3:
        return -1
    if rm11:
        sh = un2 + un4 + un10 + un12
        if sh >= 2:
            if sd(3, 11, sh, rm3, sl3, rm11, sl11):
                return 1
    if rm19:
        sh = un10 + un11 + un12
        if sh >= 2:
            if sd(3, 19, sh, rm3, sl3, rm19, sl19):
                return 1
    if rm3 == 1 or sl3 == 1:
        if rm4:
            if un11:
                if un12:
                    if sd(3, 4, 2, rm3, sl3, rm4, sl4):
                        return 1
        if rm5:
            if un4:
                if un12:
                    if sd(3, 5, 2, rm3, sl3, rm5, sl5):
                        return 1
        if rm9:
            if un2:
                if un10:
                    if sd(3, 9, 2, rm3, sl3, rm9, sl9):
                        return 1
        if rm10:
            if un2:
                if un11:
                    if sd(3, 10, 2, rm3, sl3, rm10, sl10):
                        return 1
        if rm12:
            if un4:
                if un11:
                    if sd(3, 12, 2, rm3, sl3, rm12, sl12):
                        return 1
        if rm13:
            if un4:
                if un12:
                    if sd(3, 13, 2, rm3, sl3, rm13, sl13):
                        return 1
        if rm18:
            if un10:
                if un11:
                    if sd(3, 18, 2, rm3, sl3, rm18, sl18):
                        return 1
        if rm20:
            if un11:
                if un12:
                    if sd(3, 20, 2, rm3, sl3, rm20, sl20):
                        return 1
    return 0
def sub_4():
    if not rm4:
        return -1
    if rm12:
        sh = un3 + un5 + un11 + un13
        if sh >= 2:
            if sd(4, 12, sh, rm4, sl4, rm12, sl12):
                return 1
    if rm20:
        sh = un11 + un12 + un13
        if sh >= 2:
            if sd(4, 20, sh, rm4, sl4, rm20, sl20):
                return 1
    if rm4 == 1 or sl4 == 1:
        if rm5:
            if un12:
                if un13:
                    if sd(4, 5, 2, rm4, sl4, rm5, sl5):
                        return 1
        if rm6:
            if un5:
                if un13:
                    if sd(4, 6, 2, rm4, sl4, rm6, sl6):
                        return 1
        if rm10:
            if un3:
                if un11:
                    if sd(4, 10, 2, rm4, sl4, rm10, sl10):
                        return 1
        if rm11:
            if un3:
                if un12:
                    if sd(4, 11, 2, rm4, sl4, rm11, sl11):
                        return 1
        if rm13:
            if un5:
                if un12:
                    if sd(4, 13, 2, rm4, sl4, rm13, sl13):
                        return 1
        if rm14:
            if un5:
                if un13:
                    if sd(4, 14, 2, rm4, sl4, rm14, sl14):
                        return 1
        if rm19:
            if un11:
                if un12:
                    if sd(4, 19, 2, rm4, sl4, rm19, sl19):
                        return 1
        if rm21:
            if un12:
                if un13:
                    if sd(4, 21, 2, rm4, sl4, rm21, sl21):
                        return 1
    return 0
def sub_5():
    if not rm5:
        return -1
    if rm13:
        sh = un4 + un6 + un12 + un14
        if sh >= 2:
            if sd(5, 13, sh, rm5, sl5, rm13, sl13):
                return 1
    if rm21:
        sh = un12 + un13 + un14
        if sh >= 2:
            if sd(5, 21, sh, rm5, sl5, rm21, sl21):
                return 1
    if rm5 == 1 or sl5 == 1:
        if rm6:
            if un13:
                if un14:
                    if sd(5, 6, 2, rm5, sl5, rm6, sl6):
                        return 1
        if rm7:
            if un6:
                if un14:
                    if sd(5, 7, 2, rm5, sl5, rm7, sl7):
                        return 1
        if rm11:
            if un4:
                if un12:
                    if sd(5, 11, 2, rm5, sl5, rm11, sl11):
                        return 1
        if rm12:
            if un4:
                if un13:
                    if sd(5, 12, 2, rm5, sl5, rm12, sl12):
                        return 1
        if rm14:
            if un6:
                if un13:
                    if sd(5, 14, 2, rm5, sl5, rm14, sl14):
                        return 1
        if rm15:
            if un6:
                if un14:
                    if sd(5, 15, 2, rm5, sl5, rm15, sl15):
                        return 1
        if rm20:
            if un12:
                if un13:
                    if sd(5, 20, 2, rm5, sl5, rm20, sl20):
                        return 1
        if rm22:
            if un13:
                if un14:
                    if sd(5, 22, 2, rm5, sl5, rm22, sl22):
                        return 1
    return 0
def sub_6():
    if not rm6:
        return -1
    if rm14:
        sh = un5 + un7 + un13 + un15
        if sh >= 2:
            if sd(6, 14, sh, rm6, sl6, rm14, sl14):
                return 1
    if rm22:
        sh = un13 + un14 + un15
        if sh >= 2:
            if sd(6, 22, sh, rm6, sl6, rm22, sl22):
                return 1
    if rm6 == 1 or sl6 == 1:
        if rm7:
            if un14:
                if un15:
                    if sd(6, 7, 2, rm6, sl6, rm7, sl7):
                        return 1
        if rm12:
            if un5:
                if un13:
                    if sd(6, 12, 2, rm6, sl6, rm12, sl12):
                        return 1
        if rm13:
            if un5:
                if un14:
                    if sd(6, 13, 2, rm6, sl6, rm13, sl13):
                        return 1
        if rm15:
            if un7:
                if un14:
                    if sd(6, 15, 2, rm6, sl6, rm15, sl15):
                        return 1
        if rm21:
            if un13:
                if un14:
                    if sd(6, 21, 2, rm6, sl6, rm21, sl21):
                        return 1
        if rm23:
            if un14:
                if un15:
                    if sd(6, 23, 2, rm6, sl6, rm23, sl23):
                        return 1
    return 0
def sub_7():
    if not rm7:
        return -1
    if rm7 == 1 or sl7 == 1:
        if rm13:
            if un6:
                if un14:
                    if sd(7, 13, 2, rm7, sl7, rm13, sl13):
                        return 1
        if rm14:
            if un6:
                if un15:
                    if sd(7, 14, 2, rm7, sl7, rm14, sl14):
                        return 1
        if rm15:
            if un6:
                if un14:
                    if sd(7, 15, 2, rm7, sl7, rm15, sl15):
                        return 1
        if rm22:
            if un14:
                if un15:
                    if sd(7, 22, 2, rm7, sl7, rm22, sl22):
                        return 1
        if rm23:
            if un14:
                if un15:
                    if sd(7, 23, 2, rm7, sl7, rm23, sl23):
                        return 1
    return 0
def sub_8():
    if not rm8:
        return -1
    if rm9:
        sh = un0 + un1 + un16 + un17
        if sh >= 2:
            if sd(8, 9, sh, rm8, sl8, rm9, sl9):
                return 1
    if rm10:
        sh = un1 + un9 + un17
        if sh >= 2:
            if sd(8, 10, sh, rm8, sl8, rm10, sl10):
                return 1
    if rm8 == 1 or sl8 == 1:
        if rm16:
            if un9:
                if un17:
                    if sd(8, 16, 2, rm8, sl8, rm16, sl16):
                        return 1
        if rm17:
            if un9:
                if un16:
                    if sd(8, 17, 2, rm8, sl8, rm17, sl17):
                        return 1
        if rm18:
            if un9:
                if un17:
                    if sd(8, 18, 2, rm8, sl8, rm18, sl18):
                        return 1
        if rm24:
            if un16:
                if un17:
                    if sd(8, 24, 2, rm8, sl8, rm24, sl24):
                        return 1
        if rm25:
            if un16:
                if un17:
                    if sd(8, 25, 2, rm8, sl8, rm25, sl25):
                        return 1
    return 0
def sub_9():
    if not rm9:
        return -1
    if rm10:
        sh = un1 + un2 + un17 + un18
        if sh >= 2:
            if sd(9, 10, sh, rm9, sl9, rm10, sl10):
                return 1
    if rm11:
        sh = un2 + un10 + un18
        if sh >= 2:
            if sd(9, 11, sh, rm9, sl9, rm11, sl11):
                return 1
    if rm17:
        sh = un8 + un10 + un16 + un18
        if sh >= 2:
            if sd(9, 17, sh, rm9, sl9, rm17, sl17):
                return 1
    if rm25:
        sh = un16 + un17 + un18
        if sh >= 2:
            if sd(9, 25, sh, rm9, sl9, rm25, sl25):
                return 1
    if rm9 == 1 or sl9 == 1:
        if rm16:
            if un8:
                if un17:
                    if sd(9, 16, 2, rm9, sl9, rm16, sl16):
                        return 1
        if rm18:
            if un10:
                if un17:
                    if sd(9, 18, 2, rm9, sl9, rm18, sl18):
                        return 1
        if rm19:
            if un10:
                if un18:
                    if sd(9, 19, 2, rm9, sl9, rm19, sl19):
                        return 1
        if rm24:
            if un16:
                if un17:
                    if sd(9, 24, 2, rm9, sl9, rm24, sl24):
                        return 1
        if rm26:
            if un17:
                if un18:
                    if sd(9, 26, 2, rm9, sl9, rm26, sl26):
                        return 1
    return 0
def sub_10():
    if not rm10:
        return -1
    if rm11:
        sh = un2 + un3 + un18 + un19
        if sh >= 2:
            if sd(10, 11, sh, rm10, sl10, rm11, sl11):
                return 1
    if rm12:
        sh = un3 + un11 + un19
        if sh >= 2:
            if sd(10, 12, sh, rm10, sl10, rm12, sl12):
                return 1
    if rm18:
        sh = un9 + un11 + un17 + un19
        if sh >= 2:
            if sd(10, 18, sh, rm10, sl10, rm18, sl18):
                return 1
    if rm26:
        sh = un17 + un18 + un19
        if sh >= 2:
            if sd(10, 26, sh, rm10, sl10, rm26, sl26):
                return 1
    if rm10 == 1 or sl10 == 1:
        if rm16:
            if un9:
                if un17:
                    if sd(10, 16, 2, rm10, sl10, rm16, sl16):
                        return 1
        if rm17:
            if un9:
                if un18:
                    if sd(10, 17, 2, rm10, sl10, rm17, sl17):
                        return 1
        if rm19:
            if un11:
                if un18:
                    if sd(10, 19, 2, rm10, sl10, rm19, sl19):
                        return 1
        if rm20:
            if un11:
                if un19:
                    if sd(10, 20, 2, rm10, sl10, rm20, sl20):
                        return 1
        if rm25:
            if un17:
                if un18:
                    if sd(10, 25, 2, rm10, sl10, rm25, sl25):
                        return 1
        if rm27:
            if un18:
                if un19:
                    if sd(10, 27, 2, rm10, sl10, rm27, sl27):
                        return 1
    return 0
def sub_11():
    if not rm11:
        return -1
    if rm12:
        sh = un3 + un4 + un19 + un20
        if sh >= 2:
            if sd(11, 12, sh, rm11, sl11, rm12, sl12):
                return 1
    if rm13:
        sh = un4 + un12 + un20
        if sh >= 2:
            if sd(11, 13, sh, rm11, sl11, rm13, sl13):
                return 1
    if rm19:
        sh = un10 + un12 + un18 + un20
        if sh >= 2:
            if sd(11, 19, sh, rm11, sl11, rm19, sl19):
                return 1
    if rm27:
        sh = un18 + un19 + un20
        if sh >= 2:
            if sd(11, 27, sh, rm11, sl11, rm27, sl27):
                return 1
    if rm11 == 1 or sl11 == 1:
        if rm17:
            if un10:
                if un18:
                    if sd(11, 17, 2, rm11, sl11, rm17, sl17):
                        return 1
        if rm18:
            if un10:
                if un19:
                    if sd(11, 18, 2, rm11, sl11, rm18, sl18):
                        return 1
        if rm20:
            if un12:
                if un19:
                    if sd(11, 20, 2, rm11, sl11, rm20, sl20):
                        return 1
        if rm21:
            if un12:
                if un20:
                    if sd(11, 21, 2, rm11, sl11, rm21, sl21):
                        return 1
        if rm26:
            if un18:
                if un19:
                    if sd(11, 26, 2, rm11, sl11, rm26, sl26):
                        return 1
        if rm28:
            if un19:
                if un20:
                    if sd(11, 28, 2, rm11, sl11, rm28, sl28):
                        return 1
    return 0
def sub_12():
    if not rm12:
        return -1
    if rm13:
        sh = un4 + un5 + un20 + un21
        if sh >= 2:
            if sd(12, 13, sh, rm12, sl12, rm13, sl13):
                return 1
    if rm14:
        sh = un5 + un13 + un21
        if sh >= 2:
            if sd(12, 14, sh, rm12, sl12, rm14, sl14):
                return 1
    if rm20:
        sh = un11 + un13 + un19 + un21
        if sh >= 2:
            if sd(12, 20, sh, rm12, sl12, rm20, sl20):
                return 1
    if rm28:
        sh = un19 + un20 + un21
        if sh >= 2:
            if sd(12, 28, sh, rm12, sl12, rm28, sl28):
                return 1
    if rm12 == 1 or sl12 == 1:
        if rm18:
            if un11:
                if un19:
                    if sd(12, 18, 2, rm12, sl12, rm18, sl18):
                        return 1
        if rm19:
            if un11:
                if un20:
                    if sd(12, 19, 2, rm12, sl12, rm19, sl19):
                        return 1
        if rm21:
            if un13:
                if un20:
                    if sd(12, 21, 2, rm12, sl12, rm21, sl21):
                        return 1
        if rm22:
            if un13:
                if un21:
                    if sd(12, 22, 2, rm12, sl12, rm22, sl22):
                        return 1
        if rm27:
            if un19:
                if un20:
                    if sd(12, 27, 2, rm12, sl12, rm27, sl27):
                        return 1
        if rm29:
            if un20:
                if un21:
                    if sd(12, 29, 2, rm12, sl12, rm29, sl29):
                        return 1
    return 0
def sub_13():
    if not rm13:
        return -1
    if rm14:
        sh = un5 + un6 + un21 + un22
        if sh >= 2:
            if sd(13, 14, sh, rm13, sl13, rm14, sl14):
                return 1
    if rm15:
        sh = un6 + un14 + un22
        if sh >= 2:
            if sd(13, 15, sh, rm13, sl13, rm15, sl15):
                return 1
    if rm21:
        sh = un12 + un14 + un20 + un22
        if sh >= 2:
            if sd(13, 21, sh, rm13, sl13, rm21, sl21):
                return 1
    if rm29:
        sh = un20 + un21 + un22
        if sh >= 2:
            if sd(13, 29, sh, rm13, sl13, rm29, sl29):
                return 1
    if rm13 == 1 or sl13 == 1:
        if rm19:
            if un12:
                if un20:
                    if sd(13, 19, 2, rm13, sl13, rm19, sl19):
                        return 1
        if rm20:
            if un12:
                if un21:
                    if sd(13, 20, 2, rm13, sl13, rm20, sl20):
                        return 1
        if rm22:
            if un14:
                if un21:
                    if sd(13, 22, 2, rm13, sl13, rm22, sl22):
                        return 1
        if rm23:
            if un14:
                if un22:
                    if sd(13, 23, 2, rm13, sl13, rm23, sl23):
                        return 1
        if rm28:
            if un20:
                if un21:
                    if sd(13, 28, 2, rm13, sl13, rm28, sl28):
                        return 1
        if rm30:
            if un21:
                if un22:
                    if sd(13, 30, 2, rm13, sl13, rm30, sl30):
                        return 1
    return 0
def sub_14():
    if not rm14:
        return -1
    if rm15:
        sh = un6 + un7 + un22 + un23
        if sh >= 2:
            if sd(14, 15, sh, rm14, sl14, rm15, sl15):
                return 1
    if rm22:
        sh = un13 + un15 + un21 + un23
        if sh >= 2:
            if sd(14, 22, sh, rm14, sl14, rm22, sl22):
                return 1
    if rm30:
        sh = un21 + un22 + un23
        if sh >= 2:
            if sd(14, 30, sh, rm14, sl14, rm30, sl30):
                return 1
    if rm14 == 1 or sl14 == 1:
        if rm20:
            if un13:
                if un21:
                    if sd(14, 20, 2, rm14, sl14, rm20, sl20):
                        return 1
        if rm21:
            if un13:
                if un22:
                    if sd(14, 21, 2, rm14, sl14, rm21, sl21):
                        return 1
        if rm23:
            if un15:
                if un22:
                    if sd(14, 23, 2, rm14, sl14, rm23, sl23):
                        return 1
        if rm29:
            if un21:
                if un22:
                    if sd(14, 29, 2, rm14, sl14, rm29, sl29):
                        return 1
        if rm31:
            if un22:
                if un23:
                    if sd(14, 31, 2, rm14, sl14, rm31, sl31):
                        return 1
    return 0
def sub_15():
    if not rm15:
        return -1
    if rm15 == 1 or sl15 == 1:
        if rm21:
            if un14:
                if un22:
                    if sd(15, 21, 2, rm15, sl15, rm21, sl21):
                        return 1
        if rm22:
            if un14:
                if un23:
                    if sd(15, 22, 2, rm15, sl15, rm22, sl22):
                        return 1
        if rm23:
            if un14:
                if un22:
                    if sd(15, 23, 2, rm15, sl15, rm23, sl23):
                        return 1
        if rm30:
            if un22:
                if un23:
                    if sd(15, 30, 2, rm15, sl15, rm30, sl30):
                        return 1
        if rm31:
            if un22:
                if un23:
                    if sd(15, 31, 2, rm15, sl15, rm31, sl31):
                        return 1
    return 0
def sub_16():
    if not rm16:
        return -1
    if rm17:
        sh = un8 + un9 + un24 + un25
        if sh >= 2:
            if sd(16, 17, sh, rm16, sl16, rm17, sl17):
                return 1
    if rm18:
        sh = un9 + un17 + un25
        if sh >= 2:
            if sd(16, 18, sh, rm16, sl16, rm18, sl18):
                return 1
    if rm16 == 1 or sl16 == 1:
        if rm24:
            if un17:
                if un25:
                    if sd(16, 24, 2, rm16, sl16, rm24, sl24):
                        return 1
        if rm25:
            if un17:
                if un24:
                    if sd(16, 25, 2, rm16, sl16, rm25, sl25):
                        return 1
        if rm26:
            if un17:
                if un25:
                    if sd(16, 26, 2, rm16, sl16, rm26, sl26):
                        return 1
        if rm32:
            if un24:
                if un25:
                    if sd(16, 32, 2, rm16, sl16, rm32, sl32):
                        return 1
        if rm33:
            if un24:
                if un25:
                    if sd(16, 33, 2, rm16, sl16, rm33, sl33):
                        return 1
    return 0
def sub_17():
    if not rm17:
        return -1
    if rm18:
        sh = un9 + un10 + un25 + un26
        if sh >= 2:
            if sd(17, 18, sh, rm17, sl17, rm18, sl18):
                return 1
    if rm19:
        sh = un10 + un18 + un26
        if sh >= 2:
            if sd(17, 19, sh, rm17, sl17, rm19, sl19):
                return 1
    if rm25:
        sh = un16 + un18 + un24 + un26
        if sh >= 2:
            if sd(17, 25, sh, rm17, sl17, rm25, sl25):
                return 1
    if rm33:
        sh = un24 + un25 + un26
        if sh >= 2:
            if sd(17, 33, sh, rm17, sl17, rm33, sl33):
                return 1
    if rm17 == 1 or sl17 == 1:
        if rm24:
            if un16:
                if un25:
                    if sd(17, 24, 2, rm17, sl17, rm24, sl24):
                        return 1
        if rm26:
            if un18:
                if un25:
                    if sd(17, 26, 2, rm17, sl17, rm26, sl26):
                        return 1
        if rm27:
            if un18:
                if un26:
                    if sd(17, 27, 2, rm17, sl17, rm27, sl27):
                        return 1
        if rm32:
            if un24:
                if un25:
                    if sd(17, 32, 2, rm17, sl17, rm32, sl32):
                        return 1
        if rm34:
            if un25:
                if un26:
                    if sd(17, 34, 2, rm17, sl17, rm34, sl34):
                        return 1
    return 0
def sub_18():
    if not rm18:
        return -1
    if rm19:
        sh = un10 + un11 + un26 + un27
        if sh >= 2:
            if sd(18, 19, sh, rm18, sl18, rm19, sl19):
                return 1
    if rm20:
        sh = un11 + un19 + un27
        if sh >= 2:
            if sd(18, 20, sh, rm18, sl18, rm20, sl20):
                return 1
    if rm26:
        sh = un17 + un19 + un25 + un27
        if sh >= 2:
            if sd(18, 26, sh, rm18, sl18, rm26, sl26):
                return 1
    if rm34:
        sh = un25 + un26 + un27
        if sh >= 2:
            if sd(18, 34, sh, rm18, sl18, rm34, sl34):
                return 1
    if rm18 == 1 or sl18 == 1:
        if rm24:
            if un17:
                if un25:
                    if sd(18, 24, 2, rm18, sl18, rm24, sl24):
                        return 1
        if rm25:
            if un17:
                if un26:
                    if sd(18, 25, 2, rm18, sl18, rm25, sl25):
                        return 1
        if rm27:
            if un19:
                if un26:
                    if sd(18, 27, 2, rm18, sl18, rm27, sl27):
                        return 1
        if rm28:
            if un19:
                if un27:
                    if sd(18, 28, 2, rm18, sl18, rm28, sl28):
                        return 1
        if rm33:
            if un25:
                if un26:
                    if sd(18, 33, 2, rm18, sl18, rm33, sl33):
                        return 1
        if rm35:
            if un26:
                if un27:
                    if sd(18, 35, 2, rm18, sl18, rm35, sl35):
                        return 1
    return 0
def sub_19():
    if not rm19:
        return -1
    if rm20:
        sh = un11 + un12 + un27 + un28
        if sh >= 2:
            if sd(19, 20, sh, rm19, sl19, rm20, sl20):
                return 1
    if rm21:
        sh = un12 + un20 + un28
        if sh >= 2:
            if sd(19, 21, sh, rm19, sl19, rm21, sl21):
                return 1
    if rm27:
        sh = un18 + un20 + un26 + un28
        if sh >= 2:
            if sd(19, 27, sh, rm19, sl19, rm27, sl27):
                return 1
    if rm35:
        sh = un26 + un27 + un28
        if sh >= 2:
            if sd(19, 35, sh, rm19, sl19, rm35, sl35):
                return 1
    if rm19 == 1 or sl19 == 1:
        if rm25:
            if un18:
                if un26:
                    if sd(19, 25, 2, rm19, sl19, rm25, sl25):
                        return 1
        if rm26:
            if un18:
                if un27:
                    if sd(19, 26, 2, rm19, sl19, rm26, sl26):
                        return 1
        if rm28:
            if un20:
                if un27:
                    if sd(19, 28, 2, rm19, sl19, rm28, sl28):
                        return 1
        if rm29:
            if un20:
                if un28:
                    if sd(19, 29, 2, rm19, sl19, rm29, sl29):
                        return 1
        if rm34:
            if un26:
                if un27:
                    if sd(19, 34, 2, rm19, sl19, rm34, sl34):
                        return 1
        if rm36:
            if un27:
                if un28:
                    if sd(19, 36, 2, rm19, sl19, rm36, sl36):
                        return 1
    return 0
def sub_20():
    if not rm20:
        return -1
    if rm21:
        sh = un12 + un13 + un28 + un29
        if sh >= 2:
            if sd(20, 21, sh, rm20, sl20, rm21, sl21):
                return 1
    if rm22:
        sh = un13 + un21 + un29
        if sh >= 2:
            if sd(20, 22, sh, rm20, sl20, rm22, sl22):
                return 1
    if rm28:
        sh = un19 + un21 + un27 + un29
        if sh >= 2:
            if sd(20, 28, sh, rm20, sl20, rm28, sl28):
                return 1
    if rm36:
        sh = un27 + un28 + un29
        if sh >= 2:
            if sd(20, 36, sh, rm20, sl20, rm36, sl36):
                return 1
    if rm20 == 1 or sl20 == 1:
        if rm26:
            if un19:
                if un27:
                    if sd(20, 26, 2, rm20, sl20, rm26, sl26):
                        return 1
        if rm27:
            if un19:
                if un28:
                    if sd(20, 27, 2, rm20, sl20, rm27, sl27):
                        return 1
        if rm29:
            if un21:
                if un28:
                    if sd(20, 29, 2, rm20, sl20, rm29, sl29):
                        return 1
        if rm30:
            if un21:
                if un29:
                    if sd(20, 30, 2, rm20, sl20, rm30, sl30):
                        return 1
        if rm35:
            if un27:
                if un28:
                    if sd(20, 35, 2, rm20, sl20, rm35, sl35):
                        return 1
        if rm37:
            if un28:
                if un29:
                    if sd(20, 37, 2, rm20, sl20, rm37, sl37):
                        return 1
    return 0
def sub_21():
    if not rm21:
        return -1
    if rm22:
        sh = un13 + un14 + un29 + un30
        if sh >= 2:
            if sd(21, 22, sh, rm21, sl21, rm22, sl22):
                return 1
    if rm23:
        sh = un14 + un22 + un30
        if sh >= 2:
            if sd(21, 23, sh, rm21, sl21, rm23, sl23):
                return 1
    if rm29:
        sh = un20 + un22 + un28 + un30
        if sh >= 2:
            if sd(21, 29, sh, rm21, sl21, rm29, sl29):
                return 1
    if rm37:
        sh = un28 + un29 + un30
        if sh >= 2:
            if sd(21, 37, sh, rm21, sl21, rm37, sl37):
                return 1
    if rm21 == 1 or sl21 == 1:
        if rm27:
            if un20:
                if un28:
                    if sd(21, 27, 2, rm21, sl21, rm27, sl27):
                        return 1
        if rm28:
            if un20:
                if un29:
                    if sd(21, 28, 2, rm21, sl21, rm28, sl28):
                        return 1
        if rm30:
            if un22:
                if un29:
                    if sd(21, 30, 2, rm21, sl21, rm30, sl30):
                        return 1
        if rm31:
            if un22:
                if un30:
                    if sd(21, 31, 2, rm21, sl21, rm31, sl31):
                        return 1
        if rm36:
            if un28:
                if un29:
                    if sd(21, 36, 2, rm21, sl21, rm36, sl36):
                        return 1
        if rm38:
            if un29:
                if un30:
                    if sd(21, 38, 2, rm21, sl21, rm38, sl38):
                        return 1
    return 0
def sub_22():
    if not rm22:
        return -1
    if rm23:
        sh = un14 + un15 + un30 + un31
        if sh >= 2:
            if sd(22, 23, sh, rm22, sl22, rm23, sl23):
                return 1
    if rm30:
        sh = un21 + un23 + un29 + un31
        if sh >= 2:
            if sd(22, 30, sh, rm22, sl22, rm30, sl30):
                return 1
    if rm38:
        sh = un29 + un30 + un31
        if sh >= 2:
            if sd(22, 38, sh, rm22, sl22, rm38, sl38):
                return 1
    if rm22 == 1 or sl22 == 1:
        if rm28:
            if un21:
                if un29:
                    if sd(22, 28, 2, rm22, sl22, rm28, sl28):
                        return 1
        if rm29:
            if un21:
                if un30:
                    if sd(22, 29, 2, rm22, sl22, rm29, sl29):
                        return 1
        if rm31:
            if un23:
                if un30:
                    if sd(22, 31, 2, rm22, sl22, rm31, sl31):
                        return 1
        if rm37:
            if un29:
                if un30:
                    if sd(22, 37, 2, rm22, sl22, rm37, sl37):
                        return 1
        if rm39:
            if un30:
                if un31:
                    if sd(22, 39, 2, rm22, sl22, rm39, sl39):
                        return 1
    return 0
def sub_23():
    if not rm23:
        return -1
    if rm23 == 1 or sl23 == 1:
        if rm29:
            if un22:
                if un30:
                    if sd(23, 29, 2, rm23, sl23, rm29, sl29):
                        return 1
        if rm30:
            if un22:
                if un31:
                    if sd(23, 30, 2, rm23, sl23, rm30, sl30):
                        return 1
        if rm31:
            if un22:
                if un30:
                    if sd(23, 31, 2, rm23, sl23, rm31, sl31):
                        return 1
        if rm38:
            if un30:
                if un31:
                    if sd(23, 38, 2, rm23, sl23, rm38, sl38):
                        return 1
        if rm39:
            if un30:
                if un31:
                    if sd(23, 39, 2, rm23, sl23, rm39, sl39):
                        return 1
    return 0
def sub_24():
    if not rm24:
        return -1
    if rm25:
        sh = un16 + un17 + un32 + un33
        if sh >= 2:
            if sd(24, 25, sh, rm24, sl24, rm25, sl25):
                return 1
    if rm26:
        sh = un17 + un25 + un33
        if sh >= 2:
            if sd(24, 26, sh, rm24, sl24, rm26, sl26):
                return 1
    if rm24 == 1 or sl24 == 1:
        if rm32:
            if un25:
                if un33:
                    if sd(24, 32, 2, rm24, sl24, rm32, sl32):
                        return 1
        if rm33:
            if un25:
                if un32:
                    if sd(24, 33, 2, rm24, sl24, rm33, sl33):
                        return 1
        if rm34:
            if un25:
                if un33:
                    if sd(24, 34, 2, rm24, sl24, rm34, sl34):
                        return 1
        if rm40:
            if un32:
                if un33:
                    if sd(24, 40, 2, rm24, sl24, rm40, sl40):
                        return 1
        if rm41:
            if un32:
                if un33:
                    if sd(24, 41, 2, rm24, sl24, rm41, sl41):
                        return 1
    return 0
def sub_25():
    if not rm25:
        return -1
    if rm26:
        sh = un17 + un18 + un33 + un34
        if sh >= 2:
            if sd(25, 26, sh, rm25, sl25, rm26, sl26):
                return 1
    if rm27:
        sh = un18 + un26 + un34
        if sh >= 2:
            if sd(25, 27, sh, rm25, sl25, rm27, sl27):
                return 1
    if rm33:
        sh = un24 + un26 + un32 + un34
        if sh >= 2:
            if sd(25, 33, sh, rm25, sl25, rm33, sl33):
                return 1
    if rm41:
        sh = un32 + un33 + un34
        if sh >= 2:
            if sd(25, 41, sh, rm25, sl25, rm41, sl41):
                return 1
    if rm25 == 1 or sl25 == 1:
        if rm32:
            if un24:
                if un33:
                    if sd(25, 32, 2, rm25, sl25, rm32, sl32):
                        return 1
        if rm34:
            if un26:
                if un33:
                    if sd(25, 34, 2, rm25, sl25, rm34, sl34):
                        return 1
        if rm35:
            if un26:
                if un34:
                    if sd(25, 35, 2, rm25, sl25, rm35, sl35):
                        return 1
        if rm40:
            if un32:
                if un33:
                    if sd(25, 40, 2, rm25, sl25, rm40, sl40):
                        return 1
        if rm42:
            if un33:
                if un34:
                    if sd(25, 42, 2, rm25, sl25, rm42, sl42):
                        return 1
    return 0
def sub_26():
    if not rm26:
        return -1
    if rm27:
        sh = un18 + un19 + un34 + un35
        if sh >= 2:
            if sd(26, 27, sh, rm26, sl26, rm27, sl27):
                return 1
    if rm28:
        sh = un19 + un27 + un35
        if sh >= 2:
            if sd(26, 28, sh, rm26, sl26, rm28, sl28):
                return 1
    if rm34:
        sh = un25 + un27 + un33 + un35
        if sh >= 2:
            if sd(26, 34, sh, rm26, sl26, rm34, sl34):
                return 1
    if rm42:
        sh = un33 + un34 + un35
        if sh >= 2:
            if sd(26, 42, sh, rm26, sl26, rm42, sl42):
                return 1
    if rm26 == 1 or sl26 == 1:
        if rm32:
            if un25:
                if un33:
                    if sd(26, 32, 2, rm26, sl26, rm32, sl32):
                        return 1
        if rm33:
            if un25:
                if un34:
                    if sd(26, 33, 2, rm26, sl26, rm33, sl33):
                        return 1
        if rm35:
            if un27:
                if un34:
                    if sd(26, 35, 2, rm26, sl26, rm35, sl35):
                        return 1
        if rm36:
            if un27:
                if un35:
                    if sd(26, 36, 2, rm26, sl26, rm36, sl36):
                        return 1
        if rm41:
            if un33:
                if un34:
                    if sd(26, 41, 2, rm26, sl26, rm41, sl41):
                        return 1
        if rm43:
            if un34:
                if un35:
                    if sd(26, 43, 2, rm26, sl26, rm43, sl43):
                        return 1
    return 0
def sub_27():
    if not rm27:
        return -1
    if rm28:
        sh = un19 + un20 + un35 + un36
        if sh >= 2:
            if sd(27, 28, sh, rm27, sl27, rm28, sl28):
                return 1
    if rm29:
        sh = un20 + un28 + un36
        if sh >= 2:
            if sd(27, 29, sh, rm27, sl27, rm29, sl29):
                return 1
    if rm35:
        sh = un26 + un28 + un34 + un36
        if sh >= 2:
            if sd(27, 35, sh, rm27, sl27, rm35, sl35):
                return 1
    if rm43:
        sh = un34 + un35 + un36
        if sh >= 2:
            if sd(27, 43, sh, rm27, sl27, rm43, sl43):
                return 1
    if rm27 == 1 or sl27 == 1:
        if rm33:
            if un26:
                if un34:
                    if sd(27, 33, 2, rm27, sl27, rm33, sl33):
                        return 1
        if rm34:
            if un26:
                if un35:
                    if sd(27, 34, 2, rm27, sl27, rm34, sl34):
                        return 1
        if rm36:
            if un28:
                if un35:
                    if sd(27, 36, 2, rm27, sl27, rm36, sl36):
                        return 1
        if rm37:
            if un28:
                if un36:
                    if sd(27, 37, 2, rm27, sl27, rm37, sl37):
                        return 1
        if rm42:
            if un34:
                if un35:
                    if sd(27, 42, 2, rm27, sl27, rm42, sl42):
                        return 1
        if rm44:
            if un35:
                if un36:
                    if sd(27, 44, 2, rm27, sl27, rm44, sl44):
                        return 1
    return 0
def sub_28():
    if not rm28:
        return -1
    if rm29:
        sh = un20 + un21 + un36 + un37
        if sh >= 2:
            if sd(28, 29, sh, rm28, sl28, rm29, sl29):
                return 1
    if rm30:
        sh = un21 + un29 + un37
        if sh >= 2:
            if sd(28, 30, sh, rm28, sl28, rm30, sl30):
                return 1
    if rm36:
        sh = un27 + un29 + un35 + un37
        if sh >= 2:
            if sd(28, 36, sh, rm28, sl28, rm36, sl36):
                return 1
    if rm44:
        sh = un35 + un36 + un37
        if sh >= 2:
            if sd(28, 44, sh, rm28, sl28, rm44, sl44):
                return 1
    if rm28 == 1 or sl28 == 1:
        if rm34:
            if un27:
                if un35:
                    if sd(28, 34, 2, rm28, sl28, rm34, sl34):
                        return 1
        if rm35:
            if un27:
                if un36:
                    if sd(28, 35, 2, rm28, sl28, rm35, sl35):
                        return 1
        if rm37:
            if un29:
                if un36:
                    if sd(28, 37, 2, rm28, sl28, rm37, sl37):
                        return 1
        if rm38:
            if un29:
                if un37:
                    if sd(28, 38, 2, rm28, sl28, rm38, sl38):
                        return 1
        if rm43:
            if un35:
                if un36:
                    if sd(28, 43, 2, rm28, sl28, rm43, sl43):
                        return 1
        if rm45:
            if un36:
                if un37:
                    if sd(28, 45, 2, rm28, sl28, rm45, sl45):
                        return 1
    return 0
def sub_29():
    if not rm29:
        return -1
    if rm30:
        sh = un21 + un22 + un37 + un38
        if sh >= 2:
            if sd(29, 30, sh, rm29, sl29, rm30, sl30):
                return 1
    if rm31:
        sh = un22 + un30 + un38
        if sh >= 2:
            if sd(29, 31, sh, rm29, sl29, rm31, sl31):
                return 1
    if rm37:
        sh = un28 + un30 + un36 + un38
        if sh >= 2:
            if sd(29, 37, sh, rm29, sl29, rm37, sl37):
                return 1
    if rm45:
        sh = un36 + un37 + un38
        if sh >= 2:
            if sd(29, 45, sh, rm29, sl29, rm45, sl45):
                return 1
    if rm29 == 1 or sl29 == 1:
        if rm35:
            if un28:
                if un36:
                    if sd(29, 35, 2, rm29, sl29, rm35, sl35):
                        return 1
        if rm36:
            if un28:
                if un37:
                    if sd(29, 36, 2, rm29, sl29, rm36, sl36):
                        return 1
        if rm38:
            if un30:
                if un37:
                    if sd(29, 38, 2, rm29, sl29, rm38, sl38):
                        return 1
        if rm39:
            if un30:
                if un38:
                    if sd(29, 39, 2, rm29, sl29, rm39, sl39):
                        return 1
        if rm44:
            if un36:
                if un37:
                    if sd(29, 44, 2, rm29, sl29, rm44, sl44):
                        return 1
        if rm46:
            if un37:
                if un38:
                    if sd(29, 46, 2, rm29, sl29, rm46, sl46):
                        return 1
    return 0
def sub_30():
    if not rm30:
        return -1
    if rm31:
        sh = un22 + un23 + un38 + un39
        if sh >= 2:
            if sd(30, 31, sh, rm30, sl30, rm31, sl31):
                return 1
    if rm38:
        sh = un29 + un31 + un37 + un39
        if sh >= 2:
            if sd(30, 38, sh, rm30, sl30, rm38, sl38):
                return 1
    if rm46:
        sh = un37 + un38 + un39
        if sh >= 2:
            if sd(30, 46, sh, rm30, sl30, rm46, sl46):
                return 1
    if rm30 == 1 or sl30 == 1:
        if rm36:
            if un29:
                if un37:
                    if sd(30, 36, 2, rm30, sl30, rm36, sl36):
                        return 1
        if rm37:
            if un29:
                if un38:
                    if sd(30, 37, 2, rm30, sl30, rm37, sl37):
                        return 1
        if rm39:
            if un31:
                if un38:
                    if sd(30, 39, 2, rm30, sl30, rm39, sl39):
                        return 1
        if rm45:
            if un37:
                if un38:
                    if sd(30, 45, 2, rm30, sl30, rm45, sl45):
                        return 1
        if rm47:
            if un38:
                if un39:
                    if sd(30, 47, 2, rm30, sl30, rm47, sl47):
                        return 1
    return 0
def sub_31():
    if not rm31:
        return -1
    if rm31 == 1 or sl31 == 1:
        if rm37:
            if un30:
                if un38:
                    if sd(31, 37, 2, rm31, sl31, rm37, sl37):
                        return 1
        if rm38:
            if un30:
                if un39:
                    if sd(31, 38, 2, rm31, sl31, rm38, sl38):
                        return 1
        if rm39:
            if un30:
                if un38:
                    if sd(31, 39, 2, rm31, sl31, rm39, sl39):
                        return 1
        if rm46:
            if un38:
                if un39:
                    if sd(31, 46, 2, rm31, sl31, rm46, sl46):
                        return 1
        if rm47:
            if un38:
                if un39:
                    if sd(31, 47, 2, rm31, sl31, rm47, sl47):
                        return 1
    return 0
def sub_32():
    if not rm32:
        return -1
    if rm33:
        sh = un24 + un25 + un40 + un41
        if sh >= 2:
            if sd(32, 33, sh, rm32, sl32, rm33, sl33):
                return 1
    if rm34:
        sh = un25 + un33 + un41
        if sh >= 2:
            if sd(32, 34, sh, rm32, sl32, rm34, sl34):
                return 1
    if rm32 == 1 or sl32 == 1:
        if rm40:
            if un33:
                if un41:
                    if sd(32, 40, 2, rm32, sl32, rm40, sl40):
                        return 1
        if rm41:
            if un33:
                if un40:
                    if sd(32, 41, 2, rm32, sl32, rm41, sl41):
                        return 1
        if rm42:
            if un33:
                if un41:
                    if sd(32, 42, 2, rm32, sl32, rm42, sl42):
                        return 1
        if rm48:
            if un40:
                if un41:
                    if sd(32, 48, 2, rm32, sl32, rm48, sl48):
                        return 1
        if rm49:
            if un40:
                if un41:
                    if sd(32, 49, 2, rm32, sl32, rm49, sl49):
                        return 1
    return 0
def sub_33():
    if not rm33:
        return -1
    if rm34:
        sh = un25 + un26 + un41 + un42
        if sh >= 2:
            if sd(33, 34, sh, rm33, sl33, rm34, sl34):
                return 1
    if rm35:
        sh = un26 + un34 + un42
        if sh >= 2:
            if sd(33, 35, sh, rm33, sl33, rm35, sl35):
                return 1
    if rm41:
        sh = un32 + un34 + un40 + un42
        if sh >= 2:
            if sd(33, 41, sh, rm33, sl33, rm41, sl41):
                return 1
    if rm49:
        sh = un40 + un41 + un42
        if sh >= 2:
            if sd(33, 49, sh, rm33, sl33, rm49, sl49):
                return 1
    if rm33 == 1 or sl33 == 1:
        if rm40:
            if un32:
                if un41:
                    if sd(33, 40, 2, rm33, sl33, rm40, sl40):
                        return 1
        if rm42:
            if un34:
                if un41:
                    if sd(33, 42, 2, rm33, sl33, rm42, sl42):
                        return 1
        if rm43:
            if un34:
                if un42:
                    if sd(33, 43, 2, rm33, sl33, rm43, sl43):
                        return 1
        if rm48:
            if un40:
                if un41:
                    if sd(33, 48, 2, rm33, sl33, rm48, sl48):
                        return 1
        if rm50:
            if un41:
                if un42:
                    if sd(33, 50, 2, rm33, sl33, rm50, sl50):
                        return 1
    return 0
def sub_34():
    if not rm34:
        return -1
    if rm35:
        sh = un26 + un27 + un42 + un43
        if sh >= 2:
            if sd(34, 35, sh, rm34, sl34, rm35, sl35):
                return 1
    if rm36:
        sh = un27 + un35 + un43
        if sh >= 2:
            if sd(34, 36, sh, rm34, sl34, rm36, sl36):
                return 1
    if rm42:
        sh = un33 + un35 + un41 + un43
        if sh >= 2:
            if sd(34, 42, sh, rm34, sl34, rm42, sl42):
                return 1
    if rm50:
        sh = un41 + un42 + un43
        if sh >= 2:
            if sd(34, 50, sh, rm34, sl34, rm50, sl50):
                return 1
    if rm34 == 1 or sl34 == 1:
        if rm40:
            if un33:
                if un41:
                    if sd(34, 40, 2, rm34, sl34, rm40, sl40):
                        return 1
        if rm41:
            if un33:
                if un42:
                    if sd(34, 41, 2, rm34, sl34, rm41, sl41):
                        return 1
        if rm43:
            if un35:
                if un42:
                    if sd(34, 43, 2, rm34, sl34, rm43, sl43):
                        return 1
        if rm44:
            if un35:
                if un43:
                    if sd(34, 44, 2, rm34, sl34, rm44, sl44):
                        return 1
        if rm49:
            if un41:
                if un42:
                    if sd(34, 49, 2, rm34, sl34, rm49, sl49):
                        return 1
        if rm51:
            if un42:
                if un43:
                    if sd(34, 51, 2, rm34, sl34, rm51, sl51):
                        return 1
    return 0
def sub_35():
    if not rm35:
        return -1
    if rm36:
        sh = un27 + un28 + un43 + un44
        if sh >= 2:
            if sd(35, 36, sh, rm35, sl35, rm36, sl36):
                return 1
    if rm37:
        sh = un28 + un36 + un44
        if sh >= 2:
            if sd(35, 37, sh, rm35, sl35, rm37, sl37):
                return 1
    if rm43:
        sh = un34 + un36 + un42 + un44
        if sh >= 2:
            if sd(35, 43, sh, rm35, sl35, rm43, sl43):
                return 1
    if rm51:
        sh = un42 + un43 + un44
        if sh >= 2:
            if sd(35, 51, sh, rm35, sl35, rm51, sl51):
                return 1
    if rm35 == 1 or sl35 == 1:
        if rm41:
            if un34:
                if un42:
                    if sd(35, 41, 2, rm35, sl35, rm41, sl41):
                        return 1
        if rm42:
            if un34:
                if un43:
                    if sd(35, 42, 2, rm35, sl35, rm42, sl42):
                        return 1
        if rm44:
            if un36:
                if un43:
                    if sd(35, 44, 2, rm35, sl35, rm44, sl44):
                        return 1
        if rm45:
            if un36:
                if un44:
                    if sd(35, 45, 2, rm35, sl35, rm45, sl45):
                        return 1
        if rm50:
            if un42:
                if un43:
                    if sd(35, 50, 2, rm35, sl35, rm50, sl50):
                        return 1
        if rm52:
            if un43:
                if un44:
                    if sd(35, 52, 2, rm35, sl35, rm52, sl52):
                        return 1
    return 0
def sub_36():
    if not rm36:
        return -1
    if rm37:
        sh = un28 + un29 + un44 + un45
        if sh >= 2:
            if sd(36, 37, sh, rm36, sl36, rm37, sl37):
                return 1
    if rm38:
        sh = un29 + un37 + un45
        if sh >= 2:
            if sd(36, 38, sh, rm36, sl36, rm38, sl38):
                return 1
    if rm44:
        sh = un35 + un37 + un43 + un45
        if sh >= 2:
            if sd(36, 44, sh, rm36, sl36, rm44, sl44):
                return 1
    if rm52:
        sh = un43 + un44 + un45
        if sh >= 2:
            if sd(36, 52, sh, rm36, sl36, rm52, sl52):
                return 1
    if rm36 == 1 or sl36 == 1:
        if rm42:
            if un35:
                if un43:
                    if sd(36, 42, 2, rm36, sl36, rm42, sl42):
                        return 1
        if rm43:
            if un35:
                if un44:
                    if sd(36, 43, 2, rm36, sl36, rm43, sl43):
                        return 1
        if rm45:
            if un37:
                if un44:
                    if sd(36, 45, 2, rm36, sl36, rm45, sl45):
                        return 1
        if rm46:
            if un37:
                if un45:
                    if sd(36, 46, 2, rm36, sl36, rm46, sl46):
                        return 1
        if rm51:
            if un43:
                if un44:
                    if sd(36, 51, 2, rm36, sl36, rm51, sl51):
                        return 1
        if rm53:
            if un44:
                if un45:
                    if sd(36, 53, 2, rm36, sl36, rm53, sl53):
                        return 1
    return 0
def sub_37():
    if not rm37:
        return -1
    if rm38:
        sh = un29 + un30 + un45 + un46
        if sh >= 2:
            if sd(37, 38, sh, rm37, sl37, rm38, sl38):
                return 1
    if rm39:
        sh = un30 + un38 + un46
        if sh >= 2:
            if sd(37, 39, sh, rm37, sl37, rm39, sl39):
                return 1
    if rm45:
        sh = un36 + un38 + un44 + un46
        if sh >= 2:
            if sd(37, 45, sh, rm37, sl37, rm45, sl45):
                return 1
    if rm53:
        sh = un44 + un45 + un46
        if sh >= 2:
            if sd(37, 53, sh, rm37, sl37, rm53, sl53):
                return 1
    if rm37 == 1 or sl37 == 1:
        if rm43:
            if un36:
                if un44:
                    if sd(37, 43, 2, rm37, sl37, rm43, sl43):
                        return 1
        if rm44:
            if un36:
                if un45:
                    if sd(37, 44, 2, rm37, sl37, rm44, sl44):
                        return 1
        if rm46:
            if un38:
                if un45:
                    if sd(37, 46, 2, rm37, sl37, rm46, sl46):
                        return 1
        if rm47:
            if un38:
                if un46:
                    if sd(37, 47, 2, rm37, sl37, rm47, sl47):
                        return 1
        if rm52:
            if un44:
                if un45:
                    if sd(37, 52, 2, rm37, sl37, rm52, sl52):
                        return 1
        if rm54:
            if un45:
                if un46:
                    if sd(37, 54, 2, rm37, sl37, rm54, sl54):
                        return 1
    return 0
def sub_38():
    if not rm38:
        return -1
    if rm39:
        sh = un30 + un31 + un46 + un47
        if sh >= 2:
            if sd(38, 39, sh, rm38, sl38, rm39, sl39):
                return 1
    if rm46:
        sh = un37 + un39 + un45 + un47
        if sh >= 2:
            if sd(38, 46, sh, rm38, sl38, rm46, sl46):
                return 1
    if rm54:
        sh = un45 + un46 + un47
        if sh >= 2:
            if sd(38, 54, sh, rm38, sl38, rm54, sl54):
                return 1
    if rm38 == 1 or sl38 == 1:
        if rm44:
            if un37:
                if un45:
                    if sd(38, 44, 2, rm38, sl38, rm44, sl44):
                        return 1
        if rm45:
            if un37:
                if un46:
                    if sd(38, 45, 2, rm38, sl38, rm45, sl45):
                        return 1
        if rm47:
            if un39:
                if un46:
                    if sd(38, 47, 2, rm38, sl38, rm47, sl47):
                        return 1
        if rm53:
            if un45:
                if un46:
                    if sd(38, 53, 2, rm38, sl38, rm53, sl53):
                        return 1
        if rm55:
            if un46:
                if un47:
                    if sd(38, 55, 2, rm38, sl38, rm55, sl55):
                        return 1
    return 0
def sub_39():
    if not rm39:
        return -1
    if rm39 == 1 or sl39 == 1:
        if rm45:
            if un38:
                if un46:
                    if sd(39, 45, 2, rm39, sl39, rm45, sl45):
                        return 1
        if rm46:
            if un38:
                if un47:
                    if sd(39, 46, 2, rm39, sl39, rm46, sl46):
                        return 1
        if rm47:
            if un38:
                if un46:
                    if sd(39, 47, 2, rm39, sl39, rm47, sl47):
                        return 1
        if rm54:
            if un46:
                if un47:
                    if sd(39, 54, 2, rm39, sl39, rm54, sl54):
                        return 1
        if rm55:
            if un46:
                if un47:
                    if sd(39, 55, 2, rm39, sl39, rm55, sl55):
                        return 1
    return 0
def sub_40():
    if not rm40:
        return -1
    if rm41:
        sh = un32 + un33 + un48 + un49
        if sh >= 2:
            if sd(40, 41, sh, rm40, sl40, rm41, sl41):
                return 1
    if rm42:
        sh = un33 + un41 + un49
        if sh >= 2:
            if sd(40, 42, sh, rm40, sl40, rm42, sl42):
                return 1
    if rm40 == 1 or sl40 == 1:
        if rm48:
            if un41:
                if un49:
                    if sd(40, 48, 2, rm40, sl40, rm48, sl48):
                        return 1
        if rm49:
            if un41:
                if un48:
                    if sd(40, 49, 2, rm40, sl40, rm49, sl49):
                        return 1
        if rm50:
            if un41:
                if un49:
                    if sd(40, 50, 2, rm40, sl40, rm50, sl50):
                        return 1
        if rm56:
            if un48:
                if un49:
                    if sd(40, 56, 2, rm40, sl40, rm56, sl56):
                        return 1
        if rm57:
            if un48:
                if un49:
                    if sd(40, 57, 2, rm40, sl40, rm57, sl57):
                        return 1
    return 0
def sub_41():
    if not rm41:
        return -1
    if rm42:
        sh = un33 + un34 + un49 + un50
        if sh >= 2:
            if sd(41, 42, sh, rm41, sl41, rm42, sl42):
                return 1
    if rm43:
        sh = un34 + un42 + un50
        if sh >= 2:
            if sd(41, 43, sh, rm41, sl41, rm43, sl43):
                return 1
    if rm49:
        sh = un40 + un42 + un48 + un50
        if sh >= 2:
            if sd(41, 49, sh, rm41, sl41, rm49, sl49):
                return 1
    if rm57:
        sh = un48 + un49 + un50
        if sh >= 2:
            if sd(41, 57, sh, rm41, sl41, rm57, sl57):
                return 1
    if rm41 == 1 or sl41 == 1:
        if rm48:
            if un40:
                if un49:
                    if sd(41, 48, 2, rm41, sl41, rm48, sl48):
                        return 1
        if rm50:
            if un42:
                if un49:
                    if sd(41, 50, 2, rm41, sl41, rm50, sl50):
                        return 1
        if rm51:
            if un42:
                if un50:
                    if sd(41, 51, 2, rm41, sl41, rm51, sl51):
                        return 1
        if rm56:
            if un48:
                if un49:
                    if sd(41, 56, 2, rm41, sl41, rm56, sl56):
                        return 1
        if rm58:
            if un49:
                if un50:
                    if sd(41, 58, 2, rm41, sl41, rm58, sl58):
                        return 1
    return 0
def sub_42():
    if not rm42:
        return -1
    if rm43:
        sh = un34 + un35 + un50 + un51
        if sh >= 2:
            if sd(42, 43, sh, rm42, sl42, rm43, sl43):
                return 1
    if rm44:
        sh = un35 + un43 + un51
        if sh >= 2:
            if sd(42, 44, sh, rm42, sl42, rm44, sl44):
                return 1
    if rm50:
        sh = un41 + un43 + un49 + un51
        if sh >= 2:
            if sd(42, 50, sh, rm42, sl42, rm50, sl50):
                return 1
    if rm58:
        sh = un49 + un50 + un51
        if sh >= 2:
            if sd(42, 58, sh, rm42, sl42, rm58, sl58):
                return 1
    if rm42 == 1 or sl42 == 1:
        if rm48:
            if un41:
                if un49:
                    if sd(42, 48, 2, rm42, sl42, rm48, sl48):
                        return 1
        if rm49:
            if un41:
                if un50:
                    if sd(42, 49, 2, rm42, sl42, rm49, sl49):
                        return 1
        if rm51:
            if un43:
                if un50:
                    if sd(42, 51, 2, rm42, sl42, rm51, sl51):
                        return 1
        if rm52:
            if un43:
                if un51:
                    if sd(42, 52, 2, rm42, sl42, rm52, sl52):
                        return 1
        if rm57:
            if un49:
                if un50:
                    if sd(42, 57, 2, rm42, sl42, rm57, sl57):
                        return 1
        if rm59:
            if un50:
                if un51:
                    if sd(42, 59, 2, rm42, sl42, rm59, sl59):
                        return 1
    return 0
def sub_43():
    if not rm43:
        return -1
    if rm44:
        sh = un35 + un36 + un51 + un52
        if sh >= 2:
            if sd(43, 44, sh, rm43, sl43, rm44, sl44):
                return 1
    if rm45:
        sh = un36 + un44 + un52
        if sh >= 2:
            if sd(43, 45, sh, rm43, sl43, rm45, sl45):
                return 1
    if rm51:
        sh = un42 + un44 + un50 + un52
        if sh >= 2:
            if sd(43, 51, sh, rm43, sl43, rm51, sl51):
                return 1
    if rm59:
        sh = un50 + un51 + un52
        if sh >= 2:
            if sd(43, 59, sh, rm43, sl43, rm59, sl59):
                return 1
    if rm43 == 1 or sl43 == 1:
        if rm49:
            if un42:
                if un50:
                    if sd(43, 49, 2, rm43, sl43, rm49, sl49):
                        return 1
        if rm50:
            if un42:
                if un51:
                    if sd(43, 50, 2, rm43, sl43, rm50, sl50):
                        return 1
        if rm52:
            if un44:
                if un51:
                    if sd(43, 52, 2, rm43, sl43, rm52, sl52):
                        return 1
        if rm53:
            if un44:
                if un52:
                    if sd(43, 53, 2, rm43, sl43, rm53, sl53):
                        return 1
        if rm58:
            if un50:
                if un51:
                    if sd(43, 58, 2, rm43, sl43, rm58, sl58):
                        return 1
        if rm60:
            if un51:
                if un52:
                    if sd(43, 60, 2, rm43, sl43, rm60, sl60):
                        return 1
    return 0
def sub_44():
    if not rm44:
        return -1
    if rm45:
        sh = un36 + un37 + un52 + un53
        if sh >= 2:
            if sd(44, 45, sh, rm44, sl44, rm45, sl45):
                return 1
    if rm46:
        sh = un37 + un45 + un53
        if sh >= 2:
            if sd(44, 46, sh, rm44, sl44, rm46, sl46):
                return 1
    if rm52:
        sh = un43 + un45 + un51 + un53
        if sh >= 2:
            if sd(44, 52, sh, rm44, sl44, rm52, sl52):
                return 1
    if rm60:
        sh = un51 + un52 + un53
        if sh >= 2:
            if sd(44, 60, sh, rm44, sl44, rm60, sl60):
                return 1
    if rm44 == 1 or sl44 == 1:
        if rm50:
            if un43:
                if un51:
                    if sd(44, 50, 2, rm44, sl44, rm50, sl50):
                        return 1
        if rm51:
            if un43:
                if un52:
                    if sd(44, 51, 2, rm44, sl44, rm51, sl51):
                        return 1
        if rm53:
            if un45:
                if un52:
                    if sd(44, 53, 2, rm44, sl44, rm53, sl53):
                        return 1
        if rm54:
            if un45:
                if un53:
                    if sd(44, 54, 2, rm44, sl44, rm54, sl54):
                        return 1
        if rm59:
            if un51:
                if un52:
                    if sd(44, 59, 2, rm44, sl44, rm59, sl59):
                        return 1
        if rm61:
            if un52:
                if un53:
                    if sd(44, 61, 2, rm44, sl44, rm61, sl61):
                        return 1
    return 0
def sub_45():
    if not rm45:
        return -1
    if rm46:
        sh = un37 + un38 + un53 + un54
        if sh >= 2:
            if sd(45, 46, sh, rm45, sl45, rm46, sl46):
                return 1
    if rm47:
        sh = un38 + un46 + un54
        if sh >= 2:
            if sd(45, 47, sh, rm45, sl45, rm47, sl47):
                return 1
    if rm53:
        sh = un44 + un46 + un52 + un54
        if sh >= 2:
            if sd(45, 53, sh, rm45, sl45, rm53, sl53):
                return 1
    if rm61:
        sh = un52 + un53 + un54
        if sh >= 2:
            if sd(45, 61, sh, rm45, sl45, rm61, sl61):
                return 1
    if rm45 == 1 or sl45 == 1:
        if rm51:
            if un44:
                if un52:
                    if sd(45, 51, 2, rm45, sl45, rm51, sl51):
                        return 1
        if rm52:
            if un44:
                if un53:
                    if sd(45, 52, 2, rm45, sl45, rm52, sl52):
                        return 1
        if rm54:
            if un46:
                if un53:
                    if sd(45, 54, 2, rm45, sl45, rm54, sl54):
                        return 1
        if rm55:
            if un46:
                if un54:
                    if sd(45, 55, 2, rm45, sl45, rm55, sl55):
                        return 1
        if rm60:
            if un52:
                if un53:
                    if sd(45, 60, 2, rm45, sl45, rm60, sl60):
                        return 1
        if rm62:
            if un53:
                if un54:
                    if sd(45, 62, 2, rm45, sl45, rm62, sl62):
                        return 1
    return 0
def sub_46():
    if not rm46:
        return -1
    if rm47:
        sh = un38 + un39 + un54 + un55
        if sh >= 2:
            if sd(46, 47, sh, rm46, sl46, rm47, sl47):
                return 1
    if rm54:
        sh = un45 + un47 + un53 + un55
        if sh >= 2:
            if sd(46, 54, sh, rm46, sl46, rm54, sl54):
                return 1
    if rm62:
        sh = un53 + un54 + un55
        if sh >= 2:
            if sd(46, 62, sh, rm46, sl46, rm62, sl62):
                return 1
    if rm46 == 1 or sl46 == 1:
        if rm52:
            if un45:
                if un53:
                    if sd(46, 52, 2, rm46, sl46, rm52, sl52):
                        return 1
        if rm53:
            if un45:
                if un54:
                    if sd(46, 53, 2, rm46, sl46, rm53, sl53):
                        return 1
        if rm55:
            if un47:
                if un54:
                    if sd(46, 55, 2, rm46, sl46, rm55, sl55):
                        return 1
        if rm61:
            if un53:
                if un54:
                    if sd(46, 61, 2, rm46, sl46, rm61, sl61):
                        return 1
        if rm63:
            if un54:
                if un55:
                    if sd(46, 63, 2, rm46, sl46, rm63, sl63):
                        return 1
    return 0
def sub_47():
    if not rm47:
        return -1
    if rm47 == 1 or sl47 == 1:
        if rm53:
            if un46:
                if un54:
                    if sd(47, 53, 2, rm47, sl47, rm53, sl53):
                        return 1
        if rm54:
            if un46:
                if un55:
                    if sd(47, 54, 2, rm47, sl47, rm54, sl54):
                        return 1
        if rm55:
            if un46:
                if un54:
                    if sd(47, 55, 2, rm47, sl47, rm55, sl55):
                        return 1
        if rm62:
            if un54:
                if un55:
                    if sd(47, 62, 2, rm47, sl47, rm62, sl62):
                        return 1
        if rm63:
            if un54:
                if un55:
                    if sd(47, 63, 2, rm47, sl47, rm63, sl63):
                        return 1
    return 0
def sub_48():
    if not rm48:
        return -1
    if rm49:
        sh = un40 + un41 + un56 + un57
        if sh >= 2:
            if sd(48, 49, sh, rm48, sl48, rm49, sl49):
                return 1
    if rm50:
        sh = un41 + un49 + un57
        if sh >= 2:
            if sd(48, 50, sh, rm48, sl48, rm50, sl50):
                return 1
    if rm48 == 1 or sl48 == 1:
        if rm56:
            if un49:
                if un57:
                    if sd(48, 56, 2, rm48, sl48, rm56, sl56):
                        return 1
        if rm57:
            if un49:
                if un56:
                    if sd(48, 57, 2, rm48, sl48, rm57, sl57):
                        return 1
        if rm58:
            if un49:
                if un57:
                    if sd(48, 58, 2, rm48, sl48, rm58, sl58):
                        return 1
    return 0
def sub_49():
    if not rm49:
        return -1
    if rm50:
        sh = un41 + un42 + un57 + un58
        if sh >= 2:
            if sd(49, 50, sh, rm49, sl49, rm50, sl50):
                return 1
    if rm51:
        sh = un42 + un50 + un58
        if sh >= 2:
            if sd(49, 51, sh, rm49, sl49, rm51, sl51):
                return 1
    if rm57:
        sh = un48 + un50 + un56 + un58
        if sh >= 2:
            if sd(49, 57, sh, rm49, sl49, rm57, sl57):
                return 1
    if rm49 == 1 or sl49 == 1:
        if rm56:
            if un48:
                if un57:
                    if sd(49, 56, 2, rm49, sl49, rm56, sl56):
                        return 1
        if rm58:
            if un50:
                if un57:
                    if sd(49, 58, 2, rm49, sl49, rm58, sl58):
                        return 1
        if rm59:
            if un50:
                if un58:
                    if sd(49, 59, 2, rm49, sl49, rm59, sl59):
                        return 1
    return 0
def sub_50():
    if not rm50:
        return -1
    if rm51:
        sh = un42 + un43 + un58 + un59
        if sh >= 2:
            if sd(50, 51, sh, rm50, sl50, rm51, sl51):
                return 1
    if rm52:
        sh = un43 + un51 + un59
        if sh >= 2:
            if sd(50, 52, sh, rm50, sl50, rm52, sl52):
                return 1
    if rm58:
        sh = un49 + un51 + un57 + un59
        if sh >= 2:
            if sd(50, 58, sh, rm50, sl50, rm58, sl58):
                return 1
    if rm50 == 1 or sl50 == 1:
        if rm56:
            if un49:
                if un57:
                    if sd(50, 56, 2, rm50, sl50, rm56, sl56):
                        return 1
        if rm57:
            if un49:
                if un58:
                    if sd(50, 57, 2, rm50, sl50, rm57, sl57):
                        return 1
        if rm59:
            if un51:
                if un58:
                    if sd(50, 59, 2, rm50, sl50, rm59, sl59):
                        return 1
        if rm60:
            if un51:
                if un59:
                    if sd(50, 60, 2, rm50, sl50, rm60, sl60):
                        return 1
    return 0
def sub_51():
    if not rm51:
        return -1
    if rm52:
        sh = un43 + un44 + un59 + un60
        if sh >= 2:
            if sd(51, 52, sh, rm51, sl51, rm52, sl52):
                return 1
    if rm53:
        sh = un44 + un52 + un60
        if sh >= 2:
            if sd(51, 53, sh, rm51, sl51, rm53, sl53):
                return 1
    if rm59:
        sh = un50 + un52 + un58 + un60
        if sh >= 2:
            if sd(51, 59, sh, rm51, sl51, rm59, sl59):
                return 1
    if rm51 == 1 or sl51 == 1:
        if rm57:
            if un50:
                if un58:
                    if sd(51, 57, 2, rm51, sl51, rm57, sl57):
                        return 1
        if rm58:
            if un50:
                if un59:
                    if sd(51, 58, 2, rm51, sl51, rm58, sl58):
                        return 1
        if rm60:
            if un52:
                if un59:
                    if sd(51, 60, 2, rm51, sl51, rm60, sl60):
                        return 1
        if rm61:
            if un52:
                if un60:
                    if sd(51, 61, 2, rm51, sl51, rm61, sl61):
                        return 1
    return 0
def sub_52():
    if not rm52:
        return -1
    if rm53:
        sh = un44 + un45 + un60 + un61
        if sh >= 2:
            if sd(52, 53, sh, rm52, sl52, rm53, sl53):
                return 1
    if rm54:
        sh = un45 + un53 + un61
        if sh >= 2:
            if sd(52, 54, sh, rm52, sl52, rm54, sl54):
                return 1
    if rm60:
        sh = un51 + un53 + un59 + un61
        if sh >= 2:
            if sd(52, 60, sh, rm52, sl52, rm60, sl60):
                return 1
    if rm52 == 1 or sl52 == 1:
        if rm58:
            if un51:
                if un59:
                    if sd(52, 58, 2, rm52, sl52, rm58, sl58):
                        return 1
        if rm59:
            if un51:
                if un60:
                    if sd(52, 59, 2, rm52, sl52, rm59, sl59):
                        return 1
        if rm61:
            if un53:
                if un60:
                    if sd(52, 61, 2, rm52, sl52, rm61, sl61):
                        return 1
        if rm62:
            if un53:
                if un61:
                    if sd(52, 62, 2, rm52, sl52, rm62, sl62):
                        return 1
    return 0
def sub_53():
    if not rm53:
        return -1
    if rm54:
        sh = un45 + un46 + un61 + un62
        if sh >= 2:
            if sd(53, 54, sh, rm53, sl53, rm54, sl54):
                return 1
    if rm55:
        sh = un46 + un54 + un62
        if sh >= 2:
            if sd(53, 55, sh, rm53, sl53, rm55, sl55):
                return 1
    if rm61:
        sh = un52 + un54 + un60 + un62
        if sh >= 2:
            if sd(53, 61, sh, rm53, sl53, rm61, sl61):
                return 1
    if rm53 == 1 or sl53 == 1:
        if rm59:
            if un52:
                if un60:
                    if sd(53, 59, 2, rm53, sl53, rm59, sl59):
                        return 1
        if rm60:
            if un52:
                if un61:
                    if sd(53, 60, 2, rm53, sl53, rm60, sl60):
                        return 1
        if rm62:
            if un54:
                if un61:
                    if sd(53, 62, 2, rm53, sl53, rm62, sl62):
                        return 1
        if rm63:
            if un54:
                if un62:
                    if sd(53, 63, 2, rm53, sl53, rm63, sl63):
                        return 1
    return 0
def sub_54():
    if not rm54:
        return -1
    if rm55:
        sh = un46 + un47 + un62 + un63
        if sh >= 2:
            if sd(54, 55, sh, rm54, sl54, rm55, sl55):
                return 1
    if rm62:
        sh = un53 + un55 + un61 + un63
        if sh >= 2:
            if sd(54, 62, sh, rm54, sl54, rm62, sl62):
                return 1
    if rm54 == 1 or sl54 == 1:
        if rm60:
            if un53:
                if un61:
                    if sd(54, 60, 2, rm54, sl54, rm60, sl60):
                        return 1
        if rm61:
            if un53:
                if un62:
                    if sd(54, 61, 2, rm54, sl54, rm61, sl61):
                        return 1
        if rm63:
            if un55:
                if un62:
                    if sd(54, 63, 2, rm54, sl54, rm63, sl63):
                        return 1
    return 0
def sub_55():
    if not rm55:
        return -1
    if rm55 == 1 or sl55 == 1:
        if rm61:
            if un54:
                if un62:
                    if sd(55, 61, 2, rm55, sl55, rm61, sl61):
                        return 1
        if rm62:
            if un54:
                if un63:
                    if sd(55, 62, 2, rm55, sl55, rm62, sl62):
                        return 1
        if rm63:
            if un54:
                if un62:
                    if sd(55, 63, 2, rm55, sl55, rm63, sl63):
                        return 1
    return 0
def sub_56():
    if not rm56:
        return -1
    if rm56 == 1 or sl56 == 1:
        if rm57:
            if un48:
                if un49:
                    if sd(56, 57, 2, rm56, sl56, rm57, sl57):
                        return 1
        if rm58:
            if un49:
                if un57:
                    if sd(56, 58, 2, rm56, sl56, rm58, sl58):
                        return 1
    return 0
def sub_57():
    if not rm57:
        return -1
    if rm57 == 1 or sl57 == 1:
        if rm58:
            if un49:
                if un50:
                    if sd(57, 58, 2, rm57, sl57, rm58, sl58):
                        return 1
        if rm59:
            if un50:
                if un58:
                    if sd(57, 59, 2, rm57, sl57, rm59, sl59):
                        return 1
    return 0
def sub_58():
    if not rm58:
        return -1
    if rm58 == 1 or sl58 == 1:
        if rm59:
            if un50:
                if un51:
                    if sd(58, 59, 2, rm58, sl58, rm59, sl59):
                        return 1
        if rm60:
            if un51:
                if un59:
                    if sd(58, 60, 2, rm58, sl58, rm60, sl60):
                        return 1
    return 0
def sub_59():
    if not rm59:
        return -1
    if rm59 == 1 or sl59 == 1:
        if rm60:
            if un51:
                if un52:
                    if sd(59, 60, 2, rm59, sl59, rm60, sl60):
                        return 1
        if rm61:
            if un52:
                if un60:
                    if sd(59, 61, 2, rm59, sl59, rm61, sl61):
                        return 1
    return 0
def sub_60():
    if not rm60:
        return -1
    if rm60 == 1 or sl60 == 1:
        if rm61:
            if un52:
                if un53:
                    if sd(60, 61, 2, rm60, sl60, rm61, sl61):
                        return 1
        if rm62:
            if un53:
                if un61:
                    if sd(60, 62, 2, rm60, sl60, rm62, sl62):
                        return 1
    return 0
def sub_61():
    if not rm61:
        return -1
    if rm61 == 1 or sl61 == 1:
        if rm62:
            if un53:
                if un54:
                    if sd(61, 62, 2, rm61, sl61, rm62, sl62):
                        return 1
        if rm63:
            if un54:
                if un62:
                    if sd(61, 63, 2, rm61, sl61, rm63, sl63):
                        return 1
    return 0
def sub_62():
    if not rm62:
        return -1
    if rm62 == 1 or sl62 == 1:
        if rm63:
            if un54:
                if un55:
                    if sd(62, 63, 2, rm62, sl62, rm63, sl63):
                        return 1
    return 0
def sub_63():
    if not rm63:
        return -1
    return 0

def msn_0():
    ms_1()
    ms_8()
    ms_9()
def msn_1():
    ms_0()
    ms_2()
    ms_8()
    ms_9()
    ms_10()
def msn_2():
    ms_1()
    ms_3()
    ms_9()
    ms_10()
    ms_11()
def msn_3():
    ms_2()
    ms_4()
    ms_10()
    ms_11()
    ms_12()
def msn_4():
    ms_3()
    ms_5()
    ms_11()
    ms_12()
    ms_13()
def msn_5():
    ms_4()
    ms_6()
    ms_12()
    ms_13()
    ms_14()
def msn_6():
    ms_5()
    ms_7()
    ms_13()
    ms_14()
    ms_15()
def msn_7():
    ms_6()
    ms_14()
    ms_15()
def msn_8():
    ms_0()
    ms_1()
    ms_9()
    ms_16()
    ms_17()
def msn_9():
    ms_0()
    ms_1()
    ms_2()
    ms_8()
    ms_10()
    ms_16()
    ms_17()
    ms_18()
def msn_10():
    ms_1()
    ms_2()
    ms_3()
    ms_9()
    ms_11()
    ms_17()
    ms_18()
    ms_19()
def msn_11():
    ms_2()
    ms_3()
    ms_4()
    ms_10()
    ms_12()
    ms_18()
    ms_19()
    ms_20()
def msn_12():
    ms_3()
    ms_4()
    ms_5()
    ms_11()
    ms_13()
    ms_19()
    ms_20()
    ms_21()
def msn_13():
    ms_4()
    ms_5()
    ms_6()
    ms_12()
    ms_14()
    ms_20()
    ms_21()
    ms_22()
def msn_14():
    ms_5()
    ms_6()
    ms_7()
    ms_13()
    ms_15()
    ms_21()
    ms_22()
    ms_23()
def msn_15():
    ms_6()
    ms_7()
    ms_14()
    ms_22()
    ms_23()
def msn_16():
    ms_8()
    ms_9()
    ms_17()
    ms_24()
    ms_25()
def msn_17():
    ms_8()
    ms_9()
    ms_10()
    ms_16()
    ms_18()
    ms_24()
    ms_25()
    ms_26()
def msn_18():
    ms_9()
    ms_10()
    ms_11()
    ms_17()
    ms_19()
    ms_25()
    ms_26()
    ms_27()
def msn_19():
    ms_10()
    ms_11()
    ms_12()
    ms_18()
    ms_20()
    ms_26()
    ms_27()
    ms_28()
def msn_20():
    ms_11()
    ms_12()
    ms_13()
    ms_19()
    ms_21()
    ms_27()
    ms_28()
    ms_29()
def msn_21():
    ms_12()
    ms_13()
    ms_14()
    ms_20()
    ms_22()
    ms_28()
    ms_29()
    ms_30()
def msn_22():
    ms_13()
    ms_14()
    ms_15()
    ms_21()
    ms_23()
    ms_29()
    ms_30()
    ms_31()
def msn_23():
    ms_14()
    ms_15()
    ms_22()
    ms_30()
    ms_31()
def msn_24():
    ms_16()
    ms_17()
    ms_25()
    ms_32()
    ms_33()
def msn_25():
    ms_16()
    ms_17()
    ms_18()
    ms_24()
    ms_26()
    ms_32()
    ms_33()
    ms_34()
def msn_26():
    ms_17()
    ms_18()
    ms_19()
    ms_25()
    ms_27()
    ms_33()
    ms_34()
    ms_35()
def msn_27():
    ms_18()
    ms_19()
    ms_20()
    ms_26()
    ms_28()
    ms_34()
    ms_35()
    ms_36()
def msn_28():
    ms_19()
    ms_20()
    ms_21()
    ms_27()
    ms_29()
    ms_35()
    ms_36()
    ms_37()
def msn_29():
    ms_20()
    ms_21()
    ms_22()
    ms_28()
    ms_30()
    ms_36()
    ms_37()
    ms_38()
def msn_30():
    ms_21()
    ms_22()
    ms_23()
    ms_29()
    ms_31()
    ms_37()
    ms_38()
    ms_39()
def msn_31():
    ms_22()
    ms_23()
    ms_30()
    ms_38()
    ms_39()
def msn_32():
    ms_24()
    ms_25()
    ms_33()
    ms_40()
    ms_41()
def msn_33():
    ms_24()
    ms_25()
    ms_26()
    ms_32()
    ms_34()
    ms_40()
    ms_41()
    ms_42()
def msn_34():
    ms_25()
    ms_26()
    ms_27()
    ms_33()
    ms_35()
    ms_41()
    ms_42()
    ms_43()
def msn_35():
    ms_26()
    ms_27()
    ms_28()
    ms_34()
    ms_36()
    ms_42()
    ms_43()
    ms_44()
def msn_36():
    ms_27()
    ms_28()
    ms_29()
    ms_35()
    ms_37()
    ms_43()
    ms_44()
    ms_45()
def msn_37():
    ms_28()
    ms_29()
    ms_30()
    ms_36()
    ms_38()
    ms_44()
    ms_45()
    ms_46()
def msn_38():
    ms_29()
    ms_30()
    ms_31()
    ms_37()
    ms_39()
    ms_45()
    ms_46()
    ms_47()
def msn_39():
    ms_30()
    ms_31()
    ms_38()
    ms_46()
    ms_47()
def msn_40():
    ms_32()
    ms_33()
    ms_41()
    ms_48()
    ms_49()
def msn_41():
    ms_32()
    ms_33()
    ms_34()
    ms_40()
    ms_42()
    ms_48()
    ms_49()
    ms_50()
def msn_42():
    ms_33()
    ms_34()
    ms_35()
    ms_41()
    ms_43()
    ms_49()
    ms_50()
    ms_51()
def msn_43():
    ms_34()
    ms_35()
    ms_36()
    ms_42()
    ms_44()
    ms_50()
    ms_51()
    ms_52()
def msn_44():
    ms_35()
    ms_36()
    ms_37()
    ms_43()
    ms_45()
    ms_51()
    ms_52()
    ms_53()
def msn_45():
    ms_36()
    ms_37()
    ms_38()
    ms_44()
    ms_46()
    ms_52()
    ms_53()
    ms_54()
def msn_46():
    ms_37()
    ms_38()
    ms_39()
    ms_45()
    ms_47()
    ms_53()
    ms_54()
    ms_55()
def msn_47():
    ms_38()
    ms_39()
    ms_46()
    ms_54()
    ms_55()
def msn_48():
    ms_40()
    ms_41()
    ms_49()
    ms_56()
    ms_57()
def msn_49():
    ms_40()
    ms_41()
    ms_42()
    ms_48()
    ms_50()
    ms_56()
    ms_57()
    ms_58()
def msn_50():
    ms_41()
    ms_42()
    ms_43()
    ms_49()
    ms_51()
    ms_57()
    ms_58()
    ms_59()
def msn_51():
    ms_42()
    ms_43()
    ms_44()
    ms_50()
    ms_52()
    ms_58()
    ms_59()
    ms_60()
def msn_52():
    ms_43()
    ms_44()
    ms_45()
    ms_51()
    ms_53()
    ms_59()
    ms_60()
    ms_61()
def msn_53():
    ms_44()
    ms_45()
    ms_46()
    ms_52()
    ms_54()
    ms_60()
    ms_61()
    ms_62()
def msn_54():
    ms_45()
    ms_46()
    ms_47()
    ms_53()
    ms_55()
    ms_61()
    ms_62()
    ms_63()
def msn_55():
    ms_46()
    ms_47()
    ms_54()
    ms_62()
    ms_63()
def msn_56():
    ms_48()
    ms_49()
    ms_57()
def msn_57():
    ms_48()
    ms_49()
    ms_50()
    ms_56()
    ms_58()
def msn_58():
    ms_49()
    ms_50()
    ms_51()
    ms_57()
    ms_59()
def msn_59():
    ms_50()
    ms_51()
    ms_52()
    ms_58()
    ms_60()
def msn_60():
    ms_51()
    ms_52()
    ms_53()
    ms_59()
    ms_61()
def msn_61():
    ms_52()
    ms_53()
    ms_54()
    ms_60()
    ms_62()
def msn_62():
    ms_53()
    ms_54()
    ms_55()
    ms_61()
    ms_63()
def msn_63():
    ms_54()
    ms_55()
    ms_62()

def mmn_0():
    if un1:
        mm_1()
    if un8:
        mm_8()
    if un9:
        mm_9()
def mmn_1():
    if un0:
        mm_0()
    if un2:
        mm_2()
    if un8:
        mm_8()
    if un9:
        mm_9()
    if un10:
        mm_10()
def mmn_2():
    if un1:
        mm_1()
    if un3:
        mm_3()
    if un9:
        mm_9()
    if un10:
        mm_10()
    if un11:
        mm_11()
def mmn_3():
    if un2:
        mm_2()
    if un4:
        mm_4()
    if un10:
        mm_10()
    if un11:
        mm_11()
    if un12:
        mm_12()
def mmn_4():
    if un3:
        mm_3()
    if un5:
        mm_5()
    if un11:
        mm_11()
    if un12:
        mm_12()
    if un13:
        mm_13()
def mmn_5():
    if un4:
        mm_4()
    if un6:
        mm_6()
    if un12:
        mm_12()
    if un13:
        mm_13()
    if un14:
        mm_14()
def mmn_6():
    if un5:
        mm_5()
    if un7:
        mm_7()
    if un13:
        mm_13()
    if un14:
        mm_14()
    if un15:
        mm_15()
def mmn_7():
    if un6:
        mm_6()
    if un14:
        mm_14()
    if un15:
        mm_15()
def mmn_8():
    if un0:
        mm_0()
    if un1:
        mm_1()
    if un9:
        mm_9()
    if un16:
        mm_16()
    if un17:
        mm_17()
def mmn_9():
    if un0:
        mm_0()
    if un1:
        mm_1()
    if un2:
        mm_2()
    if un8:
        mm_8()
    if un10:
        mm_10()
    if un16:
        mm_16()
    if un17:
        mm_17()
    if un18:
        mm_18()
def mmn_10():
    if un1:
        mm_1()
    if un2:
        mm_2()
    if un3:
        mm_3()
    if un9:
        mm_9()
    if un11:
        mm_11()
    if un17:
        mm_17()
    if un18:
        mm_18()
    if un19:
        mm_19()
def mmn_11():
    if un2:
        mm_2()
    if un3:
        mm_3()
    if un4:
        mm_4()
    if un10:
        mm_10()
    if un12:
        mm_12()
    if un18:
        mm_18()
    if un19:
        mm_19()
    if un20:
        mm_20()
def mmn_12():
    if un3:
        mm_3()
    if un4:
        mm_4()
    if un5:
        mm_5()
    if un11:
        mm_11()
    if un13:
        mm_13()
    if un19:
        mm_19()
    if un20:
        mm_20()
    if un21:
        mm_21()
def mmn_13():
    if un4:
        mm_4()
    if un5:
        mm_5()
    if un6:
        mm_6()
    if un12:
        mm_12()
    if un14:
        mm_14()
    if un20:
        mm_20()
    if un21:
        mm_21()
    if un22:
        mm_22()
def mmn_14():
    if un5:
        mm_5()
    if un6:
        mm_6()
    if un7:
        mm_7()
    if un13:
        mm_13()
    if un15:
        mm_15()
    if un21:
        mm_21()
    if un22:
        mm_22()
    if un23:
        mm_23()
def mmn_15():
    if un6:
        mm_6()
    if un7:
        mm_7()
    if un14:
        mm_14()
    if un22:
        mm_22()
    if un23:
        mm_23()
def mmn_16():
    if un8:
        mm_8()
    if un9:
        mm_9()
    if un17:
        mm_17()
    if un24:
        mm_24()
    if un25:
        mm_25()
def mmn_17():
    if un8:
        mm_8()
    if un9:
        mm_9()
    if un10:
        mm_10()
    if un16:
        mm_16()
    if un18:
        mm_18()
    if un24:
        mm_24()
    if un25:
        mm_25()
    if un26:
        mm_26()
def mmn_18():
    if un9:
        mm_9()
    if un10:
        mm_10()
    if un11:
        mm_11()
    if un17:
        mm_17()
    if un19:
        mm_19()
    if un25:
        mm_25()
    if un26:
        mm_26()
    if un27:
        mm_27()
def mmn_19():
    if un10:
        mm_10()
    if un11:
        mm_11()
    if un12:
        mm_12()
    if un18:
        mm_18()
    if un20:
        mm_20()
    if un26:
        mm_26()
    if un27:
        mm_27()
    if un28:
        mm_28()
def mmn_20():
    if un11:
        mm_11()
    if un12:
        mm_12()
    if un13:
        mm_13()
    if un19:
        mm_19()
    if un21:
        mm_21()
    if un27:
        mm_27()
    if un28:
        mm_28()
    if un29:
        mm_29()
def mmn_21():
    if un12:
        mm_12()
    if un13:
        mm_13()
    if un14:
        mm_14()
    if un20:
        mm_20()
    if un22:
        mm_22()
    if un28:
        mm_28()
    if un29:
        mm_29()
    if un30:
        mm_30()
def mmn_22():
    if un13:
        mm_13()
    if un14:
        mm_14()
    if un15:
        mm_15()
    if un21:
        mm_21()
    if un23:
        mm_23()
    if un29:
        mm_29()
    if un30:
        mm_30()
    if un31:
        mm_31()
def mmn_23():
    if un14:
        mm_14()
    if un15:
        mm_15()
    if un22:
        mm_22()
    if un30:
        mm_30()
    if un31:
        mm_31()
def mmn_24():
    if un16:
        mm_16()
    if un17:
        mm_17()
    if un25:
        mm_25()
    if un32:
        mm_32()
    if un33:
        mm_33()
def mmn_25():
    if un16:
        mm_16()
    if un17:
        mm_17()
    if un18:
        mm_18()
    if un24:
        mm_24()
    if un26:
        mm_26()
    if un32:
        mm_32()
    if un33:
        mm_33()
    if un34:
        mm_34()
def mmn_26():
    if un17:
        mm_17()
    if un18:
        mm_18()
    if un19:
        mm_19()
    if un25:
        mm_25()
    if un27:
        mm_27()
    if un33:
        mm_33()
    if un34:
        mm_34()
    if un35:
        mm_35()
def mmn_27():
    if un18:
        mm_18()
    if un19:
        mm_19()
    if un20:
        mm_20()
    if un26:
        mm_26()
    if un28:
        mm_28()
    if un34:
        mm_34()
    if un35:
        mm_35()
    if un36:
        mm_36()
def mmn_28():
    if un19:
        mm_19()
    if un20:
        mm_20()
    if un21:
        mm_21()
    if un27:
        mm_27()
    if un29:
        mm_29()
    if un35:
        mm_35()
    if un36:
        mm_36()
    if un37:
        mm_37()
def mmn_29():
    if un20:
        mm_20()
    if un21:
        mm_21()
    if un22:
        mm_22()
    if un28:
        mm_28()
    if un30:
        mm_30()
    if un36:
        mm_36()
    if un37:
        mm_37()
    if un38:
        mm_38()
def mmn_30():
    if un21:
        mm_21()
    if un22:
        mm_22()
    if un23:
        mm_23()
    if un29:
        mm_29()
    if un31:
        mm_31()
    if un37:
        mm_37()
    if un38:
        mm_38()
    if un39:
        mm_39()
def mmn_31():
    if un22:
        mm_22()
    if un23:
        mm_23()
    if un30:
        mm_30()
    if un38:
        mm_38()
    if un39:
        mm_39()
def mmn_32():
    if un24:
        mm_24()
    if un25:
        mm_25()
    if un33:
        mm_33()
    if un40:
        mm_40()
    if un41:
        mm_41()
def mmn_33():
    if un24:
        mm_24()
    if un25:
        mm_25()
    if un26:
        mm_26()
    if un32:
        mm_32()
    if un34:
        mm_34()
    if un40:
        mm_40()
    if un41:
        mm_41()
    if un42:
        mm_42()
def mmn_34():
    if un25:
        mm_25()
    if un26:
        mm_26()
    if un27:
        mm_27()
    if un33:
        mm_33()
    if un35:
        mm_35()
    if un41:
        mm_41()
    if un42:
        mm_42()
    if un43:
        mm_43()
def mmn_35():
    if un26:
        mm_26()
    if un27:
        mm_27()
    if un28:
        mm_28()
    if un34:
        mm_34()
    if un36:
        mm_36()
    if un42:
        mm_42()
    if un43:
        mm_43()
    if un44:
        mm_44()
def mmn_36():
    if un27:
        mm_27()
    if un28:
        mm_28()
    if un29:
        mm_29()
    if un35:
        mm_35()
    if un37:
        mm_37()
    if un43:
        mm_43()
    if un44:
        mm_44()
    if un45:
        mm_45()
def mmn_37():
    if un28:
        mm_28()
    if un29:
        mm_29()
    if un30:
        mm_30()
    if un36:
        mm_36()
    if un38:
        mm_38()
    if un44:
        mm_44()
    if un45:
        mm_45()
    if un46:
        mm_46()
def mmn_38():
    if un29:
        mm_29()
    if un30:
        mm_30()
    if un31:
        mm_31()
    if un37:
        mm_37()
    if un39:
        mm_39()
    if un45:
        mm_45()
    if un46:
        mm_46()
    if un47:
        mm_47()
def mmn_39():
    if un30:
        mm_30()
    if un31:
        mm_31()
    if un38:
        mm_38()
    if un46:
        mm_46()
    if un47:
        mm_47()
def mmn_40():
    if un32:
        mm_32()
    if un33:
        mm_33()
    if un41:
        mm_41()
    if un48:
        mm_48()
    if un49:
        mm_49()
def mmn_41():
    if un32:
        mm_32()
    if un33:
        mm_33()
    if un34:
        mm_34()
    if un40:
        mm_40()
    if un42:
        mm_42()
    if un48:
        mm_48()
    if un49:
        mm_49()
    if un50:
        mm_50()
def mmn_42():
    if un33:
        mm_33()
    if un34:
        mm_34()
    if un35:
        mm_35()
    if un41:
        mm_41()
    if un43:
        mm_43()
    if un49:
        mm_49()
    if un50:
        mm_50()
    if un51:
        mm_51()
def mmn_43():
    if un34:
        mm_34()
    if un35:
        mm_35()
    if un36:
        mm_36()
    if un42:
        mm_42()
    if un44:
        mm_44()
    if un50:
        mm_50()
    if un51:
        mm_51()
    if un52:
        mm_52()
def mmn_44():
    if un35:
        mm_35()
    if un36:
        mm_36()
    if un37:
        mm_37()
    if un43:
        mm_43()
    if un45:
        mm_45()
    if un51:
        mm_51()
    if un52:
        mm_52()
    if un53:
        mm_53()
def mmn_45():
    if un36:
        mm_36()
    if un37:
        mm_37()
    if un38:
        mm_38()
    if un44:
        mm_44()
    if un46:
        mm_46()
    if un52:
        mm_52()
    if un53:
        mm_53()
    if un54:
        mm_54()
def mmn_46():
    if un37:
        mm_37()
    if un38:
        mm_38()
    if un39:
        mm_39()
    if un45:
        mm_45()
    if un47:
        mm_47()
    if un53:
        mm_53()
    if un54:
        mm_54()
    if un55:
        mm_55()
def mmn_47():
    if un38:
        mm_38()
    if un39:
        mm_39()
    if un46:
        mm_46()
    if un54:
        mm_54()
    if un55:
        mm_55()
def mmn_48():
    if un40:
        mm_40()
    if un41:
        mm_41()
    if un49:
        mm_49()
    if un56:
        mm_56()
    if un57:
        mm_57()
def mmn_49():
    if un40:
        mm_40()
    if un41:
        mm_41()
    if un42:
        mm_42()
    if un48:
        mm_48()
    if un50:
        mm_50()
    if un56:
        mm_56()
    if un57:
        mm_57()
    if un58:
        mm_58()
def mmn_50():
    if un41:
        mm_41()
    if un42:
        mm_42()
    if un43:
        mm_43()
    if un49:
        mm_49()
    if un51:
        mm_51()
    if un57:
        mm_57()
    if un58:
        mm_58()
    if un59:
        mm_59()
def mmn_51():
    if un42:
        mm_42()
    if un43:
        mm_43()
    if un44:
        mm_44()
    if un50:
        mm_50()
    if un52:
        mm_52()
    if un58:
        mm_58()
    if un59:
        mm_59()
    if un60:
        mm_60()
def mmn_52():
    if un43:
        mm_43()
    if un44:
        mm_44()
    if un45:
        mm_45()
    if un51:
        mm_51()
    if un53:
        mm_53()
    if un59:
        mm_59()
    if un60:
        mm_60()
    if un61:
        mm_61()
def mmn_53():
    if un44:
        mm_44()
    if un45:
        mm_45()
    if un46:
        mm_46()
    if un52:
        mm_52()
    if un54:
        mm_54()
    if un60:
        mm_60()
    if un61:
        mm_61()
    if un62:
        mm_62()
def mmn_54():
    if un45:
        mm_45()
    if un46:
        mm_46()
    if un47:
        mm_47()
    if un53:
        mm_53()
    if un55:
        mm_55()
    if un61:
        mm_61()
    if un62:
        mm_62()
    if un63:
        mm_63()
def mmn_55():
    if un46:
        mm_46()
    if un47:
        mm_47()
    if un54:
        mm_54()
    if un62:
        mm_62()
    if un63:
        mm_63()
def mmn_56():
    if un48:
        mm_48()
    if un49:
        mm_49()
    if un57:
        mm_57()
def mmn_57():
    if un48:
        mm_48()
    if un49:
        mm_49()
    if un50:
        mm_50()
    if un56:
        mm_56()
    if un58:
        mm_58()
def mmn_58():
    if un49:
        mm_49()
    if un50:
        mm_50()
    if un51:
        mm_51()
    if un57:
        mm_57()
    if un59:
        mm_59()
def mmn_59():
    if un50:
        mm_50()
    if un51:
        mm_51()
    if un52:
        mm_52()
    if un58:
        mm_58()
    if un60:
        mm_60()
def mmn_60():
    if un51:
        mm_51()
    if un52:
        mm_52()
    if un53:
        mm_53()
    if un59:
        mm_59()
    if un61:
        mm_61()
def mmn_61():
    if un52:
        mm_52()
    if un53:
        mm_53()
    if un54:
        mm_54()
    if un60:
        mm_60()
    if un62:
        mm_62()
def mmn_62():
    if un53:
        mm_53()
    if un54:
        mm_54()
    if un55:
        mm_55()
    if un61:
        mm_61()
    if un63:
        mm_63()
def mmn_63():
    if un54:
        mm_54()
    if un55:
        mm_55()
    if un62:
        mm_62()

def ms_0():
    return
def ms_1():
    return
def ms_2():
    return
def ms_3():
    return
def ms_4():
    return
def ms_5():
    return
def ms_6():
    return
def ms_7():
    return
def ms_8():
    return
def ms_9():
    return
def ms_10():
    return
def ms_11():
    return
def ms_12():
    return
def ms_13():
    return
def ms_14():
    return
def ms_15():
    return
def ms_16():
    return
def ms_17():
    return
def ms_18():
    return
def ms_19():
    return
def ms_20():
    return
def ms_21():
    return
def ms_22():
    return
def ms_23():
    return
def ms_24():
    return
def ms_25():
    return
def ms_26():
    return
def ms_27():
    return
def ms_28():
    return
def ms_29():
    return
def ms_30():
    return
def ms_31():
    return
def ms_32():
    return
def ms_33():
    return
def ms_34():
    return
def ms_35():
    return
def ms_36():
    return
def ms_37():
    return
def ms_38():
    return
def ms_39():
    return
def ms_40():
    return
def ms_41():
    return
def ms_42():
    return
def ms_43():
    return
def ms_44():
    return
def ms_45():
    return
def ms_46():
    return
def ms_47():
    return
def ms_48():
    return
def ms_49():
    return
def ms_50():
    return
def ms_51():
    return
def ms_52():
    return
def ms_53():
    return
def ms_54():
    return
def ms_55():
    return
def ms_56():
    return
def ms_57():
    return
def ms_58():
    return
def ms_59():
    return
def ms_60():
    return
def ms_61():
    return
def ms_62():
    return
def ms_63():
    return

def mm_0():
    global st0
    global un0
    global av0
    global rem_m
    global rm_val
    global rm1
    global rm8
    global rm9
    global sl1
    global sl8
    global sl9
    global ms_0
    def ms_0():
        return
    st0 = -16
    un0 = 0
    av0 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w0:
        if rm1:
            rm1 -= 1
            if not rm1:
                if sl1:
                    sl1 = 0
                    msn_1()
                    if all_safe:
                        return
        if rm8:
            rm8 -= 1
            if not rm8:
                if sl8:
                    sl8 = 0
                    msn_8()
                    if all_safe:
                        return
        if rm9:
            rm9 -= 1
            if not rm9:
                if sl9:
                    sl9 = 0
                    msn_9()
                    if all_safe:
                        return
def mm_1():
    global st1
    global un1
    global av1
    global rem_m
    global rm_val
    global rm0
    global rm2
    global rm8
    global rm9
    global rm10
    global sl0
    global sl2
    global sl8
    global sl9
    global sl10
    global ms_1
    def ms_1():
        return
    st1 = -16
    un1 = 0
    av1 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w1:
        if rm0:
            rm0 -= 1
            if not rm0:
                if sl0:
                    sl0 = 0
                    msn_0()
                    if all_safe:
                        return
        if rm2:
            rm2 -= 1
            if not rm2:
                if sl2:
                    sl2 = 0
                    msn_2()
                    if all_safe:
                        return
        if rm8:
            rm8 -= 1
            if not rm8:
                if sl8:
                    sl8 = 0
                    msn_8()
                    if all_safe:
                        return
        if rm9:
            rm9 -= 1
            if not rm9:
                if sl9:
                    sl9 = 0
                    msn_9()
                    if all_safe:
                        return
        if rm10:
            rm10 -= 1
            if not rm10:
                if sl10:
                    sl10 = 0
                    msn_10()
                    if all_safe:
                        return
def mm_2():
    global st2
    global un2
    global av2
    global rem_m
    global rm_val
    global rm1
    global rm3
    global rm9
    global rm10
    global rm11
    global sl1
    global sl3
    global sl9
    global sl10
    global sl11
    global ms_2
    def ms_2():
        return
    st2 = -16
    un2 = 0
    av2 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w2:
        if rm1:
            rm1 -= 1
            if not rm1:
                if sl1:
                    sl1 = 0
                    msn_1()
                    if all_safe:
                        return
        if rm3:
            rm3 -= 1
            if not rm3:
                if sl3:
                    sl3 = 0
                    msn_3()
                    if all_safe:
                        return
        if rm9:
            rm9 -= 1
            if not rm9:
                if sl9:
                    sl9 = 0
                    msn_9()
                    if all_safe:
                        return
        if rm10:
            rm10 -= 1
            if not rm10:
                if sl10:
                    sl10 = 0
                    msn_10()
                    if all_safe:
                        return
        if rm11:
            rm11 -= 1
            if not rm11:
                if sl11:
                    sl11 = 0
                    msn_11()
                    if all_safe:
                        return
def mm_3():
    global st3
    global un3
    global av3
    global rem_m
    global rm_val
    global rm2
    global rm4
    global rm10
    global rm11
    global rm12
    global sl2
    global sl4
    global sl10
    global sl11
    global sl12
    global ms_3
    def ms_3():
        return
    st3 = -16
    un3 = 0
    av3 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w3:
        if rm2:
            rm2 -= 1
            if not rm2:
                if sl2:
                    sl2 = 0
                    msn_2()
                    if all_safe:
                        return
        if rm4:
            rm4 -= 1
            if not rm4:
                if sl4:
                    sl4 = 0
                    msn_4()
                    if all_safe:
                        return
        if rm10:
            rm10 -= 1
            if not rm10:
                if sl10:
                    sl10 = 0
                    msn_10()
                    if all_safe:
                        return
        if rm11:
            rm11 -= 1
            if not rm11:
                if sl11:
                    sl11 = 0
                    msn_11()
                    if all_safe:
                        return
        if rm12:
            rm12 -= 1
            if not rm12:
                if sl12:
                    sl12 = 0
                    msn_12()
                    if all_safe:
                        return
def mm_4():
    global st4
    global un4
    global av4
    global rem_m
    global rm_val
    global rm3
    global rm5
    global rm11
    global rm12
    global rm13
    global sl3
    global sl5
    global sl11
    global sl12
    global sl13
    global ms_4
    def ms_4():
        return
    st4 = -16
    un4 = 0
    av4 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w4:
        if rm3:
            rm3 -= 1
            if not rm3:
                if sl3:
                    sl3 = 0
                    msn_3()
                    if all_safe:
                        return
        if rm5:
            rm5 -= 1
            if not rm5:
                if sl5:
                    sl5 = 0
                    msn_5()
                    if all_safe:
                        return
        if rm11:
            rm11 -= 1
            if not rm11:
                if sl11:
                    sl11 = 0
                    msn_11()
                    if all_safe:
                        return
        if rm12:
            rm12 -= 1
            if not rm12:
                if sl12:
                    sl12 = 0
                    msn_12()
                    if all_safe:
                        return
        if rm13:
            rm13 -= 1
            if not rm13:
                if sl13:
                    sl13 = 0
                    msn_13()
                    if all_safe:
                        return
def mm_5():
    global st5
    global un5
    global av5
    global rem_m
    global rm_val
    global rm4
    global rm6
    global rm12
    global rm13
    global rm14
    global sl4
    global sl6
    global sl12
    global sl13
    global sl14
    global ms_5
    def ms_5():
        return
    st5 = -16
    un5 = 0
    av5 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w5:
        if rm4:
            rm4 -= 1
            if not rm4:
                if sl4:
                    sl4 = 0
                    msn_4()
                    if all_safe:
                        return
        if rm6:
            rm6 -= 1
            if not rm6:
                if sl6:
                    sl6 = 0
                    msn_6()
                    if all_safe:
                        return
        if rm12:
            rm12 -= 1
            if not rm12:
                if sl12:
                    sl12 = 0
                    msn_12()
                    if all_safe:
                        return
        if rm13:
            rm13 -= 1
            if not rm13:
                if sl13:
                    sl13 = 0
                    msn_13()
                    if all_safe:
                        return
        if rm14:
            rm14 -= 1
            if not rm14:
                if sl14:
                    sl14 = 0
                    msn_14()
                    if all_safe:
                        return
def mm_6():
    global st6
    global un6
    global av6
    global rem_m
    global rm_val
    global rm5
    global rm7
    global rm13
    global rm14
    global rm15
    global sl5
    global sl7
    global sl13
    global sl14
    global sl15
    global ms_6
    def ms_6():
        return
    st6 = -16
    un6 = 0
    av6 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w6:
        if rm5:
            rm5 -= 1
            if not rm5:
                if sl5:
                    sl5 = 0
                    msn_5()
                    if all_safe:
                        return
        if rm7:
            rm7 -= 1
            if not rm7:
                if sl7:
                    sl7 = 0
                    msn_7()
                    if all_safe:
                        return
        if rm13:
            rm13 -= 1
            if not rm13:
                if sl13:
                    sl13 = 0
                    msn_13()
                    if all_safe:
                        return
        if rm14:
            rm14 -= 1
            if not rm14:
                if sl14:
                    sl14 = 0
                    msn_14()
                    if all_safe:
                        return
        if rm15:
            rm15 -= 1
            if not rm15:
                if sl15:
                    sl15 = 0
                    msn_15()
                    if all_safe:
                        return
def mm_7():
    global st7
    global un7
    global av7
    global rem_m
    global rm_val
    global rm6
    global rm14
    global rm15
    global sl6
    global sl14
    global sl15
    global ms_7
    def ms_7():
        return
    st7 = -16
    un7 = 0
    av7 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w7:
        if rm6:
            rm6 -= 1
            if not rm6:
                if sl6:
                    sl6 = 0
                    msn_6()
                    if all_safe:
                        return
        if rm14:
            rm14 -= 1
            if not rm14:
                if sl14:
                    sl14 = 0
                    msn_14()
                    if all_safe:
                        return
        if rm15:
            rm15 -= 1
            if not rm15:
                if sl15:
                    sl15 = 0
                    msn_15()
                    if all_safe:
                        return
def mm_8():
    global st8
    global un8
    global av8
    global rem_m
    global rm_val
    global rm0
    global rm1
    global rm9
    global rm16
    global rm17
    global sl0
    global sl1
    global sl9
    global sl16
    global sl17
    global ms_8
    def ms_8():
        return
    st8 = -16
    un8 = 0
    av8 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w8:
        if rm0:
            rm0 -= 1
            if not rm0:
                if sl0:
                    sl0 = 0
                    msn_0()
                    if all_safe:
                        return
        if rm1:
            rm1 -= 1
            if not rm1:
                if sl1:
                    sl1 = 0
                    msn_1()
                    if all_safe:
                        return
        if rm9:
            rm9 -= 1
            if not rm9:
                if sl9:
                    sl9 = 0
                    msn_9()
                    if all_safe:
                        return
        if rm16:
            rm16 -= 1
            if not rm16:
                if sl16:
                    sl16 = 0
                    msn_16()
                    if all_safe:
                        return
        if rm17:
            rm17 -= 1
            if not rm17:
                if sl17:
                    sl17 = 0
                    msn_17()
                    if all_safe:
                        return
def mm_9():
    global st9
    global un9
    global av9
    global rem_m
    global rm_val
    global rm0
    global rm1
    global rm2
    global rm8
    global rm10
    global rm16
    global rm17
    global rm18
    global sl0
    global sl1
    global sl2
    global sl8
    global sl10
    global sl16
    global sl17
    global sl18
    global ms_9
    def ms_9():
        return
    st9 = -16
    un9 = 0
    av9 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w9:
        if rm0:
            rm0 -= 1
            if not rm0:
                if sl0:
                    sl0 = 0
                    msn_0()
                    if all_safe:
                        return
        if rm1:
            rm1 -= 1
            if not rm1:
                if sl1:
                    sl1 = 0
                    msn_1()
                    if all_safe:
                        return
        if rm2:
            rm2 -= 1
            if not rm2:
                if sl2:
                    sl2 = 0
                    msn_2()
                    if all_safe:
                        return
        if rm8:
            rm8 -= 1
            if not rm8:
                if sl8:
                    sl8 = 0
                    msn_8()
                    if all_safe:
                        return
        if rm10:
            rm10 -= 1
            if not rm10:
                if sl10:
                    sl10 = 0
                    msn_10()
                    if all_safe:
                        return
        if rm16:
            rm16 -= 1
            if not rm16:
                if sl16:
                    sl16 = 0
                    msn_16()
                    if all_safe:
                        return
        if rm17:
            rm17 -= 1
            if not rm17:
                if sl17:
                    sl17 = 0
                    msn_17()
                    if all_safe:
                        return
        if rm18:
            rm18 -= 1
            if not rm18:
                if sl18:
                    sl18 = 0
                    msn_18()
                    if all_safe:
                        return
def mm_10():
    global st10
    global un10
    global av10
    global rem_m
    global rm_val
    global rm1
    global rm2
    global rm3
    global rm9
    global rm11
    global rm17
    global rm18
    global rm19
    global sl1
    global sl2
    global sl3
    global sl9
    global sl11
    global sl17
    global sl18
    global sl19
    global ms_10
    def ms_10():
        return
    st10 = -16
    un10 = 0
    av10 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w10:
        if rm1:
            rm1 -= 1
            if not rm1:
                if sl1:
                    sl1 = 0
                    msn_1()
                    if all_safe:
                        return
        if rm2:
            rm2 -= 1
            if not rm2:
                if sl2:
                    sl2 = 0
                    msn_2()
                    if all_safe:
                        return
        if rm3:
            rm3 -= 1
            if not rm3:
                if sl3:
                    sl3 = 0
                    msn_3()
                    if all_safe:
                        return
        if rm9:
            rm9 -= 1
            if not rm9:
                if sl9:
                    sl9 = 0
                    msn_9()
                    if all_safe:
                        return
        if rm11:
            rm11 -= 1
            if not rm11:
                if sl11:
                    sl11 = 0
                    msn_11()
                    if all_safe:
                        return
        if rm17:
            rm17 -= 1
            if not rm17:
                if sl17:
                    sl17 = 0
                    msn_17()
                    if all_safe:
                        return
        if rm18:
            rm18 -= 1
            if not rm18:
                if sl18:
                    sl18 = 0
                    msn_18()
                    if all_safe:
                        return
        if rm19:
            rm19 -= 1
            if not rm19:
                if sl19:
                    sl19 = 0
                    msn_19()
                    if all_safe:
                        return
def mm_11():
    global st11
    global un11
    global av11
    global rem_m
    global rm_val
    global rm2
    global rm3
    global rm4
    global rm10
    global rm12
    global rm18
    global rm19
    global rm20
    global sl2
    global sl3
    global sl4
    global sl10
    global sl12
    global sl18
    global sl19
    global sl20
    global ms_11
    def ms_11():
        return
    st11 = -16
    un11 = 0
    av11 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w11:
        if rm2:
            rm2 -= 1
            if not rm2:
                if sl2:
                    sl2 = 0
                    msn_2()
                    if all_safe:
                        return
        if rm3:
            rm3 -= 1
            if not rm3:
                if sl3:
                    sl3 = 0
                    msn_3()
                    if all_safe:
                        return
        if rm4:
            rm4 -= 1
            if not rm4:
                if sl4:
                    sl4 = 0
                    msn_4()
                    if all_safe:
                        return
        if rm10:
            rm10 -= 1
            if not rm10:
                if sl10:
                    sl10 = 0
                    msn_10()
                    if all_safe:
                        return
        if rm12:
            rm12 -= 1
            if not rm12:
                if sl12:
                    sl12 = 0
                    msn_12()
                    if all_safe:
                        return
        if rm18:
            rm18 -= 1
            if not rm18:
                if sl18:
                    sl18 = 0
                    msn_18()
                    if all_safe:
                        return
        if rm19:
            rm19 -= 1
            if not rm19:
                if sl19:
                    sl19 = 0
                    msn_19()
                    if all_safe:
                        return
        if rm20:
            rm20 -= 1
            if not rm20:
                if sl20:
                    sl20 = 0
                    msn_20()
                    if all_safe:
                        return
def mm_12():
    global st12
    global un12
    global av12
    global rem_m
    global rm_val
    global rm3
    global rm4
    global rm5
    global rm11
    global rm13
    global rm19
    global rm20
    global rm21
    global sl3
    global sl4
    global sl5
    global sl11
    global sl13
    global sl19
    global sl20
    global sl21
    global ms_12
    def ms_12():
        return
    st12 = -16
    un12 = 0
    av12 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w12:
        if rm3:
            rm3 -= 1
            if not rm3:
                if sl3:
                    sl3 = 0
                    msn_3()
                    if all_safe:
                        return
        if rm4:
            rm4 -= 1
            if not rm4:
                if sl4:
                    sl4 = 0
                    msn_4()
                    if all_safe:
                        return
        if rm5:
            rm5 -= 1
            if not rm5:
                if sl5:
                    sl5 = 0
                    msn_5()
                    if all_safe:
                        return
        if rm11:
            rm11 -= 1
            if not rm11:
                if sl11:
                    sl11 = 0
                    msn_11()
                    if all_safe:
                        return
        if rm13:
            rm13 -= 1
            if not rm13:
                if sl13:
                    sl13 = 0
                    msn_13()
                    if all_safe:
                        return
        if rm19:
            rm19 -= 1
            if not rm19:
                if sl19:
                    sl19 = 0
                    msn_19()
                    if all_safe:
                        return
        if rm20:
            rm20 -= 1
            if not rm20:
                if sl20:
                    sl20 = 0
                    msn_20()
                    if all_safe:
                        return
        if rm21:
            rm21 -= 1
            if not rm21:
                if sl21:
                    sl21 = 0
                    msn_21()
                    if all_safe:
                        return
def mm_13():
    global st13
    global un13
    global av13
    global rem_m
    global rm_val
    global rm4
    global rm5
    global rm6
    global rm12
    global rm14
    global rm20
    global rm21
    global rm22
    global sl4
    global sl5
    global sl6
    global sl12
    global sl14
    global sl20
    global sl21
    global sl22
    global ms_13
    def ms_13():
        return
    st13 = -16
    un13 = 0
    av13 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w13:
        if rm4:
            rm4 -= 1
            if not rm4:
                if sl4:
                    sl4 = 0
                    msn_4()
                    if all_safe:
                        return
        if rm5:
            rm5 -= 1
            if not rm5:
                if sl5:
                    sl5 = 0
                    msn_5()
                    if all_safe:
                        return
        if rm6:
            rm6 -= 1
            if not rm6:
                if sl6:
                    sl6 = 0
                    msn_6()
                    if all_safe:
                        return
        if rm12:
            rm12 -= 1
            if not rm12:
                if sl12:
                    sl12 = 0
                    msn_12()
                    if all_safe:
                        return
        if rm14:
            rm14 -= 1
            if not rm14:
                if sl14:
                    sl14 = 0
                    msn_14()
                    if all_safe:
                        return
        if rm20:
            rm20 -= 1
            if not rm20:
                if sl20:
                    sl20 = 0
                    msn_20()
                    if all_safe:
                        return
        if rm21:
            rm21 -= 1
            if not rm21:
                if sl21:
                    sl21 = 0
                    msn_21()
                    if all_safe:
                        return
        if rm22:
            rm22 -= 1
            if not rm22:
                if sl22:
                    sl22 = 0
                    msn_22()
                    if all_safe:
                        return
def mm_14():
    global st14
    global un14
    global av14
    global rem_m
    global rm_val
    global rm5
    global rm6
    global rm7
    global rm13
    global rm15
    global rm21
    global rm22
    global rm23
    global sl5
    global sl6
    global sl7
    global sl13
    global sl15
    global sl21
    global sl22
    global sl23
    global ms_14
    def ms_14():
        return
    st14 = -16
    un14 = 0
    av14 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w14:
        if rm5:
            rm5 -= 1
            if not rm5:
                if sl5:
                    sl5 = 0
                    msn_5()
                    if all_safe:
                        return
        if rm6:
            rm6 -= 1
            if not rm6:
                if sl6:
                    sl6 = 0
                    msn_6()
                    if all_safe:
                        return
        if rm7:
            rm7 -= 1
            if not rm7:
                if sl7:
                    sl7 = 0
                    msn_7()
                    if all_safe:
                        return
        if rm13:
            rm13 -= 1
            if not rm13:
                if sl13:
                    sl13 = 0
                    msn_13()
                    if all_safe:
                        return
        if rm15:
            rm15 -= 1
            if not rm15:
                if sl15:
                    sl15 = 0
                    msn_15()
                    if all_safe:
                        return
        if rm21:
            rm21 -= 1
            if not rm21:
                if sl21:
                    sl21 = 0
                    msn_21()
                    if all_safe:
                        return
        if rm22:
            rm22 -= 1
            if not rm22:
                if sl22:
                    sl22 = 0
                    msn_22()
                    if all_safe:
                        return
        if rm23:
            rm23 -= 1
            if not rm23:
                if sl23:
                    sl23 = 0
                    msn_23()
                    if all_safe:
                        return
def mm_15():
    global st15
    global un15
    global av15
    global rem_m
    global rm_val
    global rm6
    global rm7
    global rm14
    global rm22
    global rm23
    global sl6
    global sl7
    global sl14
    global sl22
    global sl23
    global ms_15
    def ms_15():
        return
    st15 = -16
    un15 = 0
    av15 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w15:
        if rm6:
            rm6 -= 1
            if not rm6:
                if sl6:
                    sl6 = 0
                    msn_6()
                    if all_safe:
                        return
        if rm7:
            rm7 -= 1
            if not rm7:
                if sl7:
                    sl7 = 0
                    msn_7()
                    if all_safe:
                        return
        if rm14:
            rm14 -= 1
            if not rm14:
                if sl14:
                    sl14 = 0
                    msn_14()
                    if all_safe:
                        return
        if rm22:
            rm22 -= 1
            if not rm22:
                if sl22:
                    sl22 = 0
                    msn_22()
                    if all_safe:
                        return
        if rm23:
            rm23 -= 1
            if not rm23:
                if sl23:
                    sl23 = 0
                    msn_23()
                    if all_safe:
                        return
def mm_16():
    global st16
    global un16
    global av16
    global rem_m
    global rm_val
    global rm8
    global rm9
    global rm17
    global rm24
    global rm25
    global sl8
    global sl9
    global sl17
    global sl24
    global sl25
    global ms_16
    def ms_16():
        return
    st16 = -16
    un16 = 0
    av16 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w16:
        if rm8:
            rm8 -= 1
            if not rm8:
                if sl8:
                    sl8 = 0
                    msn_8()
                    if all_safe:
                        return
        if rm9:
            rm9 -= 1
            if not rm9:
                if sl9:
                    sl9 = 0
                    msn_9()
                    if all_safe:
                        return
        if rm17:
            rm17 -= 1
            if not rm17:
                if sl17:
                    sl17 = 0
                    msn_17()
                    if all_safe:
                        return
        if rm24:
            rm24 -= 1
            if not rm24:
                if sl24:
                    sl24 = 0
                    msn_24()
                    if all_safe:
                        return
        if rm25:
            rm25 -= 1
            if not rm25:
                if sl25:
                    sl25 = 0
                    msn_25()
                    if all_safe:
                        return
def mm_17():
    global st17
    global un17
    global av17
    global rem_m
    global rm_val
    global rm8
    global rm9
    global rm10
    global rm16
    global rm18
    global rm24
    global rm25
    global rm26
    global sl8
    global sl9
    global sl10
    global sl16
    global sl18
    global sl24
    global sl25
    global sl26
    global ms_17
    def ms_17():
        return
    st17 = -16
    un17 = 0
    av17 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w17:
        if rm8:
            rm8 -= 1
            if not rm8:
                if sl8:
                    sl8 = 0
                    msn_8()
                    if all_safe:
                        return
        if rm9:
            rm9 -= 1
            if not rm9:
                if sl9:
                    sl9 = 0
                    msn_9()
                    if all_safe:
                        return
        if rm10:
            rm10 -= 1
            if not rm10:
                if sl10:
                    sl10 = 0
                    msn_10()
                    if all_safe:
                        return
        if rm16:
            rm16 -= 1
            if not rm16:
                if sl16:
                    sl16 = 0
                    msn_16()
                    if all_safe:
                        return
        if rm18:
            rm18 -= 1
            if not rm18:
                if sl18:
                    sl18 = 0
                    msn_18()
                    if all_safe:
                        return
        if rm24:
            rm24 -= 1
            if not rm24:
                if sl24:
                    sl24 = 0
                    msn_24()
                    if all_safe:
                        return
        if rm25:
            rm25 -= 1
            if not rm25:
                if sl25:
                    sl25 = 0
                    msn_25()
                    if all_safe:
                        return
        if rm26:
            rm26 -= 1
            if not rm26:
                if sl26:
                    sl26 = 0
                    msn_26()
                    if all_safe:
                        return
def mm_18():
    global st18
    global un18
    global av18
    global rem_m
    global rm_val
    global rm9
    global rm10
    global rm11
    global rm17
    global rm19
    global rm25
    global rm26
    global rm27
    global sl9
    global sl10
    global sl11
    global sl17
    global sl19
    global sl25
    global sl26
    global sl27
    global ms_18
    def ms_18():
        return
    st18 = -16
    un18 = 0
    av18 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w18:
        if rm9:
            rm9 -= 1
            if not rm9:
                if sl9:
                    sl9 = 0
                    msn_9()
                    if all_safe:
                        return
        if rm10:
            rm10 -= 1
            if not rm10:
                if sl10:
                    sl10 = 0
                    msn_10()
                    if all_safe:
                        return
        if rm11:
            rm11 -= 1
            if not rm11:
                if sl11:
                    sl11 = 0
                    msn_11()
                    if all_safe:
                        return
        if rm17:
            rm17 -= 1
            if not rm17:
                if sl17:
                    sl17 = 0
                    msn_17()
                    if all_safe:
                        return
        if rm19:
            rm19 -= 1
            if not rm19:
                if sl19:
                    sl19 = 0
                    msn_19()
                    if all_safe:
                        return
        if rm25:
            rm25 -= 1
            if not rm25:
                if sl25:
                    sl25 = 0
                    msn_25()
                    if all_safe:
                        return
        if rm26:
            rm26 -= 1
            if not rm26:
                if sl26:
                    sl26 = 0
                    msn_26()
                    if all_safe:
                        return
        if rm27:
            rm27 -= 1
            if not rm27:
                if sl27:
                    sl27 = 0
                    msn_27()
                    if all_safe:
                        return
def mm_19():
    global st19
    global un19
    global av19
    global rem_m
    global rm_val
    global rm10
    global rm11
    global rm12
    global rm18
    global rm20
    global rm26
    global rm27
    global rm28
    global sl10
    global sl11
    global sl12
    global sl18
    global sl20
    global sl26
    global sl27
    global sl28
    global ms_19
    def ms_19():
        return
    st19 = -16
    un19 = 0
    av19 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w19:
        if rm10:
            rm10 -= 1
            if not rm10:
                if sl10:
                    sl10 = 0
                    msn_10()
                    if all_safe:
                        return
        if rm11:
            rm11 -= 1
            if not rm11:
                if sl11:
                    sl11 = 0
                    msn_11()
                    if all_safe:
                        return
        if rm12:
            rm12 -= 1
            if not rm12:
                if sl12:
                    sl12 = 0
                    msn_12()
                    if all_safe:
                        return
        if rm18:
            rm18 -= 1
            if not rm18:
                if sl18:
                    sl18 = 0
                    msn_18()
                    if all_safe:
                        return
        if rm20:
            rm20 -= 1
            if not rm20:
                if sl20:
                    sl20 = 0
                    msn_20()
                    if all_safe:
                        return
        if rm26:
            rm26 -= 1
            if not rm26:
                if sl26:
                    sl26 = 0
                    msn_26()
                    if all_safe:
                        return
        if rm27:
            rm27 -= 1
            if not rm27:
                if sl27:
                    sl27 = 0
                    msn_27()
                    if all_safe:
                        return
        if rm28:
            rm28 -= 1
            if not rm28:
                if sl28:
                    sl28 = 0
                    msn_28()
                    if all_safe:
                        return
def mm_20():
    global st20
    global un20
    global av20
    global rem_m
    global rm_val
    global rm11
    global rm12
    global rm13
    global rm19
    global rm21
    global rm27
    global rm28
    global rm29
    global sl11
    global sl12
    global sl13
    global sl19
    global sl21
    global sl27
    global sl28
    global sl29
    global ms_20
    def ms_20():
        return
    st20 = -16
    un20 = 0
    av20 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w20:
        if rm11:
            rm11 -= 1
            if not rm11:
                if sl11:
                    sl11 = 0
                    msn_11()
                    if all_safe:
                        return
        if rm12:
            rm12 -= 1
            if not rm12:
                if sl12:
                    sl12 = 0
                    msn_12()
                    if all_safe:
                        return
        if rm13:
            rm13 -= 1
            if not rm13:
                if sl13:
                    sl13 = 0
                    msn_13()
                    if all_safe:
                        return
        if rm19:
            rm19 -= 1
            if not rm19:
                if sl19:
                    sl19 = 0
                    msn_19()
                    if all_safe:
                        return
        if rm21:
            rm21 -= 1
            if not rm21:
                if sl21:
                    sl21 = 0
                    msn_21()
                    if all_safe:
                        return
        if rm27:
            rm27 -= 1
            if not rm27:
                if sl27:
                    sl27 = 0
                    msn_27()
                    if all_safe:
                        return
        if rm28:
            rm28 -= 1
            if not rm28:
                if sl28:
                    sl28 = 0
                    msn_28()
                    if all_safe:
                        return
        if rm29:
            rm29 -= 1
            if not rm29:
                if sl29:
                    sl29 = 0
                    msn_29()
                    if all_safe:
                        return
def mm_21():
    global st21
    global un21
    global av21
    global rem_m
    global rm_val
    global rm12
    global rm13
    global rm14
    global rm20
    global rm22
    global rm28
    global rm29
    global rm30
    global sl12
    global sl13
    global sl14
    global sl20
    global sl22
    global sl28
    global sl29
    global sl30
    global ms_21
    def ms_21():
        return
    st21 = -16
    un21 = 0
    av21 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w21:
        if rm12:
            rm12 -= 1
            if not rm12:
                if sl12:
                    sl12 = 0
                    msn_12()
                    if all_safe:
                        return
        if rm13:
            rm13 -= 1
            if not rm13:
                if sl13:
                    sl13 = 0
                    msn_13()
                    if all_safe:
                        return
        if rm14:
            rm14 -= 1
            if not rm14:
                if sl14:
                    sl14 = 0
                    msn_14()
                    if all_safe:
                        return
        if rm20:
            rm20 -= 1
            if not rm20:
                if sl20:
                    sl20 = 0
                    msn_20()
                    if all_safe:
                        return
        if rm22:
            rm22 -= 1
            if not rm22:
                if sl22:
                    sl22 = 0
                    msn_22()
                    if all_safe:
                        return
        if rm28:
            rm28 -= 1
            if not rm28:
                if sl28:
                    sl28 = 0
                    msn_28()
                    if all_safe:
                        return
        if rm29:
            rm29 -= 1
            if not rm29:
                if sl29:
                    sl29 = 0
                    msn_29()
                    if all_safe:
                        return
        if rm30:
            rm30 -= 1
            if not rm30:
                if sl30:
                    sl30 = 0
                    msn_30()
                    if all_safe:
                        return
def mm_22():
    global st22
    global un22
    global av22
    global rem_m
    global rm_val
    global rm13
    global rm14
    global rm15
    global rm21
    global rm23
    global rm29
    global rm30
    global rm31
    global sl13
    global sl14
    global sl15
    global sl21
    global sl23
    global sl29
    global sl30
    global sl31
    global ms_22
    def ms_22():
        return
    st22 = -16
    un22 = 0
    av22 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w22:
        if rm13:
            rm13 -= 1
            if not rm13:
                if sl13:
                    sl13 = 0
                    msn_13()
                    if all_safe:
                        return
        if rm14:
            rm14 -= 1
            if not rm14:
                if sl14:
                    sl14 = 0
                    msn_14()
                    if all_safe:
                        return
        if rm15:
            rm15 -= 1
            if not rm15:
                if sl15:
                    sl15 = 0
                    msn_15()
                    if all_safe:
                        return
        if rm21:
            rm21 -= 1
            if not rm21:
                if sl21:
                    sl21 = 0
                    msn_21()
                    if all_safe:
                        return
        if rm23:
            rm23 -= 1
            if not rm23:
                if sl23:
                    sl23 = 0
                    msn_23()
                    if all_safe:
                        return
        if rm29:
            rm29 -= 1
            if not rm29:
                if sl29:
                    sl29 = 0
                    msn_29()
                    if all_safe:
                        return
        if rm30:
            rm30 -= 1
            if not rm30:
                if sl30:
                    sl30 = 0
                    msn_30()
                    if all_safe:
                        return
        if rm31:
            rm31 -= 1
            if not rm31:
                if sl31:
                    sl31 = 0
                    msn_31()
                    if all_safe:
                        return
def mm_23():
    global st23
    global un23
    global av23
    global rem_m
    global rm_val
    global rm14
    global rm15
    global rm22
    global rm30
    global rm31
    global sl14
    global sl15
    global sl22
    global sl30
    global sl31
    global ms_23
    def ms_23():
        return
    st23 = -16
    un23 = 0
    av23 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w23:
        if rm14:
            rm14 -= 1
            if not rm14:
                if sl14:
                    sl14 = 0
                    msn_14()
                    if all_safe:
                        return
        if rm15:
            rm15 -= 1
            if not rm15:
                if sl15:
                    sl15 = 0
                    msn_15()
                    if all_safe:
                        return
        if rm22:
            rm22 -= 1
            if not rm22:
                if sl22:
                    sl22 = 0
                    msn_22()
                    if all_safe:
                        return
        if rm30:
            rm30 -= 1
            if not rm30:
                if sl30:
                    sl30 = 0
                    msn_30()
                    if all_safe:
                        return
        if rm31:
            rm31 -= 1
            if not rm31:
                if sl31:
                    sl31 = 0
                    msn_31()
                    if all_safe:
                        return
def mm_24():
    global st24
    global un24
    global av24
    global rem_m
    global rm_val
    global rm16
    global rm17
    global rm25
    global rm32
    global rm33
    global sl16
    global sl17
    global sl25
    global sl32
    global sl33
    global ms_24
    def ms_24():
        return
    st24 = -16
    un24 = 0
    av24 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w24:
        if rm16:
            rm16 -= 1
            if not rm16:
                if sl16:
                    sl16 = 0
                    msn_16()
                    if all_safe:
                        return
        if rm17:
            rm17 -= 1
            if not rm17:
                if sl17:
                    sl17 = 0
                    msn_17()
                    if all_safe:
                        return
        if rm25:
            rm25 -= 1
            if not rm25:
                if sl25:
                    sl25 = 0
                    msn_25()
                    if all_safe:
                        return
        if rm32:
            rm32 -= 1
            if not rm32:
                if sl32:
                    sl32 = 0
                    msn_32()
                    if all_safe:
                        return
        if rm33:
            rm33 -= 1
            if not rm33:
                if sl33:
                    sl33 = 0
                    msn_33()
                    if all_safe:
                        return
def mm_25():
    global st25
    global un25
    global av25
    global rem_m
    global rm_val
    global rm16
    global rm17
    global rm18
    global rm24
    global rm26
    global rm32
    global rm33
    global rm34
    global sl16
    global sl17
    global sl18
    global sl24
    global sl26
    global sl32
    global sl33
    global sl34
    global ms_25
    def ms_25():
        return
    st25 = -16
    un25 = 0
    av25 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w25:
        if rm16:
            rm16 -= 1
            if not rm16:
                if sl16:
                    sl16 = 0
                    msn_16()
                    if all_safe:
                        return
        if rm17:
            rm17 -= 1
            if not rm17:
                if sl17:
                    sl17 = 0
                    msn_17()
                    if all_safe:
                        return
        if rm18:
            rm18 -= 1
            if not rm18:
                if sl18:
                    sl18 = 0
                    msn_18()
                    if all_safe:
                        return
        if rm24:
            rm24 -= 1
            if not rm24:
                if sl24:
                    sl24 = 0
                    msn_24()
                    if all_safe:
                        return
        if rm26:
            rm26 -= 1
            if not rm26:
                if sl26:
                    sl26 = 0
                    msn_26()
                    if all_safe:
                        return
        if rm32:
            rm32 -= 1
            if not rm32:
                if sl32:
                    sl32 = 0
                    msn_32()
                    if all_safe:
                        return
        if rm33:
            rm33 -= 1
            if not rm33:
                if sl33:
                    sl33 = 0
                    msn_33()
                    if all_safe:
                        return
        if rm34:
            rm34 -= 1
            if not rm34:
                if sl34:
                    sl34 = 0
                    msn_34()
                    if all_safe:
                        return
def mm_26():
    global st26
    global un26
    global av26
    global rem_m
    global rm_val
    global rm17
    global rm18
    global rm19
    global rm25
    global rm27
    global rm33
    global rm34
    global rm35
    global sl17
    global sl18
    global sl19
    global sl25
    global sl27
    global sl33
    global sl34
    global sl35
    global ms_26
    def ms_26():
        return
    st26 = -16
    un26 = 0
    av26 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w26:
        if rm17:
            rm17 -= 1
            if not rm17:
                if sl17:
                    sl17 = 0
                    msn_17()
                    if all_safe:
                        return
        if rm18:
            rm18 -= 1
            if not rm18:
                if sl18:
                    sl18 = 0
                    msn_18()
                    if all_safe:
                        return
        if rm19:
            rm19 -= 1
            if not rm19:
                if sl19:
                    sl19 = 0
                    msn_19()
                    if all_safe:
                        return
        if rm25:
            rm25 -= 1
            if not rm25:
                if sl25:
                    sl25 = 0
                    msn_25()
                    if all_safe:
                        return
        if rm27:
            rm27 -= 1
            if not rm27:
                if sl27:
                    sl27 = 0
                    msn_27()
                    if all_safe:
                        return
        if rm33:
            rm33 -= 1
            if not rm33:
                if sl33:
                    sl33 = 0
                    msn_33()
                    if all_safe:
                        return
        if rm34:
            rm34 -= 1
            if not rm34:
                if sl34:
                    sl34 = 0
                    msn_34()
                    if all_safe:
                        return
        if rm35:
            rm35 -= 1
            if not rm35:
                if sl35:
                    sl35 = 0
                    msn_35()
                    if all_safe:
                        return
def mm_27():
    global st27
    global un27
    global av27
    global rem_m
    global rm_val
    global rm18
    global rm19
    global rm20
    global rm26
    global rm28
    global rm34
    global rm35
    global rm36
    global sl18
    global sl19
    global sl20
    global sl26
    global sl28
    global sl34
    global sl35
    global sl36
    global ms_27
    def ms_27():
        return
    st27 = -16
    un27 = 0
    av27 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w27:
        if rm18:
            rm18 -= 1
            if not rm18:
                if sl18:
                    sl18 = 0
                    msn_18()
                    if all_safe:
                        return
        if rm19:
            rm19 -= 1
            if not rm19:
                if sl19:
                    sl19 = 0
                    msn_19()
                    if all_safe:
                        return
        if rm20:
            rm20 -= 1
            if not rm20:
                if sl20:
                    sl20 = 0
                    msn_20()
                    if all_safe:
                        return
        if rm26:
            rm26 -= 1
            if not rm26:
                if sl26:
                    sl26 = 0
                    msn_26()
                    if all_safe:
                        return
        if rm28:
            rm28 -= 1
            if not rm28:
                if sl28:
                    sl28 = 0
                    msn_28()
                    if all_safe:
                        return
        if rm34:
            rm34 -= 1
            if not rm34:
                if sl34:
                    sl34 = 0
                    msn_34()
                    if all_safe:
                        return
        if rm35:
            rm35 -= 1
            if not rm35:
                if sl35:
                    sl35 = 0
                    msn_35()
                    if all_safe:
                        return
        if rm36:
            rm36 -= 1
            if not rm36:
                if sl36:
                    sl36 = 0
                    msn_36()
                    if all_safe:
                        return
def mm_28():
    global st28
    global un28
    global av28
    global rem_m
    global rm_val
    global rm19
    global rm20
    global rm21
    global rm27
    global rm29
    global rm35
    global rm36
    global rm37
    global sl19
    global sl20
    global sl21
    global sl27
    global sl29
    global sl35
    global sl36
    global sl37
    global ms_28
    def ms_28():
        return
    st28 = -16
    un28 = 0
    av28 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w28:
        if rm19:
            rm19 -= 1
            if not rm19:
                if sl19:
                    sl19 = 0
                    msn_19()
                    if all_safe:
                        return
        if rm20:
            rm20 -= 1
            if not rm20:
                if sl20:
                    sl20 = 0
                    msn_20()
                    if all_safe:
                        return
        if rm21:
            rm21 -= 1
            if not rm21:
                if sl21:
                    sl21 = 0
                    msn_21()
                    if all_safe:
                        return
        if rm27:
            rm27 -= 1
            if not rm27:
                if sl27:
                    sl27 = 0
                    msn_27()
                    if all_safe:
                        return
        if rm29:
            rm29 -= 1
            if not rm29:
                if sl29:
                    sl29 = 0
                    msn_29()
                    if all_safe:
                        return
        if rm35:
            rm35 -= 1
            if not rm35:
                if sl35:
                    sl35 = 0
                    msn_35()
                    if all_safe:
                        return
        if rm36:
            rm36 -= 1
            if not rm36:
                if sl36:
                    sl36 = 0
                    msn_36()
                    if all_safe:
                        return
        if rm37:
            rm37 -= 1
            if not rm37:
                if sl37:
                    sl37 = 0
                    msn_37()
                    if all_safe:
                        return
def mm_29():
    global st29
    global un29
    global av29
    global rem_m
    global rm_val
    global rm20
    global rm21
    global rm22
    global rm28
    global rm30
    global rm36
    global rm37
    global rm38
    global sl20
    global sl21
    global sl22
    global sl28
    global sl30
    global sl36
    global sl37
    global sl38
    global ms_29
    def ms_29():
        return
    st29 = -16
    un29 = 0
    av29 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w29:
        if rm20:
            rm20 -= 1
            if not rm20:
                if sl20:
                    sl20 = 0
                    msn_20()
                    if all_safe:
                        return
        if rm21:
            rm21 -= 1
            if not rm21:
                if sl21:
                    sl21 = 0
                    msn_21()
                    if all_safe:
                        return
        if rm22:
            rm22 -= 1
            if not rm22:
                if sl22:
                    sl22 = 0
                    msn_22()
                    if all_safe:
                        return
        if rm28:
            rm28 -= 1
            if not rm28:
                if sl28:
                    sl28 = 0
                    msn_28()
                    if all_safe:
                        return
        if rm30:
            rm30 -= 1
            if not rm30:
                if sl30:
                    sl30 = 0
                    msn_30()
                    if all_safe:
                        return
        if rm36:
            rm36 -= 1
            if not rm36:
                if sl36:
                    sl36 = 0
                    msn_36()
                    if all_safe:
                        return
        if rm37:
            rm37 -= 1
            if not rm37:
                if sl37:
                    sl37 = 0
                    msn_37()
                    if all_safe:
                        return
        if rm38:
            rm38 -= 1
            if not rm38:
                if sl38:
                    sl38 = 0
                    msn_38()
                    if all_safe:
                        return
def mm_30():
    global st30
    global un30
    global av30
    global rem_m
    global rm_val
    global rm21
    global rm22
    global rm23
    global rm29
    global rm31
    global rm37
    global rm38
    global rm39
    global sl21
    global sl22
    global sl23
    global sl29
    global sl31
    global sl37
    global sl38
    global sl39
    global ms_30
    def ms_30():
        return
    st30 = -16
    un30 = 0
    av30 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w30:
        if rm21:
            rm21 -= 1
            if not rm21:
                if sl21:
                    sl21 = 0
                    msn_21()
                    if all_safe:
                        return
        if rm22:
            rm22 -= 1
            if not rm22:
                if sl22:
                    sl22 = 0
                    msn_22()
                    if all_safe:
                        return
        if rm23:
            rm23 -= 1
            if not rm23:
                if sl23:
                    sl23 = 0
                    msn_23()
                    if all_safe:
                        return
        if rm29:
            rm29 -= 1
            if not rm29:
                if sl29:
                    sl29 = 0
                    msn_29()
                    if all_safe:
                        return
        if rm31:
            rm31 -= 1
            if not rm31:
                if sl31:
                    sl31 = 0
                    msn_31()
                    if all_safe:
                        return
        if rm37:
            rm37 -= 1
            if not rm37:
                if sl37:
                    sl37 = 0
                    msn_37()
                    if all_safe:
                        return
        if rm38:
            rm38 -= 1
            if not rm38:
                if sl38:
                    sl38 = 0
                    msn_38()
                    if all_safe:
                        return
        if rm39:
            rm39 -= 1
            if not rm39:
                if sl39:
                    sl39 = 0
                    msn_39()
                    if all_safe:
                        return
def mm_31():
    global st31
    global un31
    global av31
    global rem_m
    global rm_val
    global rm22
    global rm23
    global rm30
    global rm38
    global rm39
    global sl22
    global sl23
    global sl30
    global sl38
    global sl39
    global ms_31
    def ms_31():
        return
    st31 = -16
    un31 = 0
    av31 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w31:
        if rm22:
            rm22 -= 1
            if not rm22:
                if sl22:
                    sl22 = 0
                    msn_22()
                    if all_safe:
                        return
        if rm23:
            rm23 -= 1
            if not rm23:
                if sl23:
                    sl23 = 0
                    msn_23()
                    if all_safe:
                        return
        if rm30:
            rm30 -= 1
            if not rm30:
                if sl30:
                    sl30 = 0
                    msn_30()
                    if all_safe:
                        return
        if rm38:
            rm38 -= 1
            if not rm38:
                if sl38:
                    sl38 = 0
                    msn_38()
                    if all_safe:
                        return
        if rm39:
            rm39 -= 1
            if not rm39:
                if sl39:
                    sl39 = 0
                    msn_39()
                    if all_safe:
                        return
def mm_32():
    global st32
    global un32
    global av32
    global rem_m
    global rm_val
    global rm24
    global rm25
    global rm33
    global rm40
    global rm41
    global sl24
    global sl25
    global sl33
    global sl40
    global sl41
    global ms_32
    def ms_32():
        return
    st32 = -16
    un32 = 0
    av32 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w32:
        if rm24:
            rm24 -= 1
            if not rm24:
                if sl24:
                    sl24 = 0
                    msn_24()
                    if all_safe:
                        return
        if rm25:
            rm25 -= 1
            if not rm25:
                if sl25:
                    sl25 = 0
                    msn_25()
                    if all_safe:
                        return
        if rm33:
            rm33 -= 1
            if not rm33:
                if sl33:
                    sl33 = 0
                    msn_33()
                    if all_safe:
                        return
        if rm40:
            rm40 -= 1
            if not rm40:
                if sl40:
                    sl40 = 0
                    msn_40()
                    if all_safe:
                        return
        if rm41:
            rm41 -= 1
            if not rm41:
                if sl41:
                    sl41 = 0
                    msn_41()
                    if all_safe:
                        return
def mm_33():
    global st33
    global un33
    global av33
    global rem_m
    global rm_val
    global rm24
    global rm25
    global rm26
    global rm32
    global rm34
    global rm40
    global rm41
    global rm42
    global sl24
    global sl25
    global sl26
    global sl32
    global sl34
    global sl40
    global sl41
    global sl42
    global ms_33
    def ms_33():
        return
    st33 = -16
    un33 = 0
    av33 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w33:
        if rm24:
            rm24 -= 1
            if not rm24:
                if sl24:
                    sl24 = 0
                    msn_24()
                    if all_safe:
                        return
        if rm25:
            rm25 -= 1
            if not rm25:
                if sl25:
                    sl25 = 0
                    msn_25()
                    if all_safe:
                        return
        if rm26:
            rm26 -= 1
            if not rm26:
                if sl26:
                    sl26 = 0
                    msn_26()
                    if all_safe:
                        return
        if rm32:
            rm32 -= 1
            if not rm32:
                if sl32:
                    sl32 = 0
                    msn_32()
                    if all_safe:
                        return
        if rm34:
            rm34 -= 1
            if not rm34:
                if sl34:
                    sl34 = 0
                    msn_34()
                    if all_safe:
                        return
        if rm40:
            rm40 -= 1
            if not rm40:
                if sl40:
                    sl40 = 0
                    msn_40()
                    if all_safe:
                        return
        if rm41:
            rm41 -= 1
            if not rm41:
                if sl41:
                    sl41 = 0
                    msn_41()
                    if all_safe:
                        return
        if rm42:
            rm42 -= 1
            if not rm42:
                if sl42:
                    sl42 = 0
                    msn_42()
                    if all_safe:
                        return
def mm_34():
    global st34
    global un34
    global av34
    global rem_m
    global rm_val
    global rm25
    global rm26
    global rm27
    global rm33
    global rm35
    global rm41
    global rm42
    global rm43
    global sl25
    global sl26
    global sl27
    global sl33
    global sl35
    global sl41
    global sl42
    global sl43
    global ms_34
    def ms_34():
        return
    st34 = -16
    un34 = 0
    av34 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w34:
        if rm25:
            rm25 -= 1
            if not rm25:
                if sl25:
                    sl25 = 0
                    msn_25()
                    if all_safe:
                        return
        if rm26:
            rm26 -= 1
            if not rm26:
                if sl26:
                    sl26 = 0
                    msn_26()
                    if all_safe:
                        return
        if rm27:
            rm27 -= 1
            if not rm27:
                if sl27:
                    sl27 = 0
                    msn_27()
                    if all_safe:
                        return
        if rm33:
            rm33 -= 1
            if not rm33:
                if sl33:
                    sl33 = 0
                    msn_33()
                    if all_safe:
                        return
        if rm35:
            rm35 -= 1
            if not rm35:
                if sl35:
                    sl35 = 0
                    msn_35()
                    if all_safe:
                        return
        if rm41:
            rm41 -= 1
            if not rm41:
                if sl41:
                    sl41 = 0
                    msn_41()
                    if all_safe:
                        return
        if rm42:
            rm42 -= 1
            if not rm42:
                if sl42:
                    sl42 = 0
                    msn_42()
                    if all_safe:
                        return
        if rm43:
            rm43 -= 1
            if not rm43:
                if sl43:
                    sl43 = 0
                    msn_43()
                    if all_safe:
                        return
def mm_35():
    global st35
    global un35
    global av35
    global rem_m
    global rm_val
    global rm26
    global rm27
    global rm28
    global rm34
    global rm36
    global rm42
    global rm43
    global rm44
    global sl26
    global sl27
    global sl28
    global sl34
    global sl36
    global sl42
    global sl43
    global sl44
    global ms_35
    def ms_35():
        return
    st35 = -16
    un35 = 0
    av35 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w35:
        if rm26:
            rm26 -= 1
            if not rm26:
                if sl26:
                    sl26 = 0
                    msn_26()
                    if all_safe:
                        return
        if rm27:
            rm27 -= 1
            if not rm27:
                if sl27:
                    sl27 = 0
                    msn_27()
                    if all_safe:
                        return
        if rm28:
            rm28 -= 1
            if not rm28:
                if sl28:
                    sl28 = 0
                    msn_28()
                    if all_safe:
                        return
        if rm34:
            rm34 -= 1
            if not rm34:
                if sl34:
                    sl34 = 0
                    msn_34()
                    if all_safe:
                        return
        if rm36:
            rm36 -= 1
            if not rm36:
                if sl36:
                    sl36 = 0
                    msn_36()
                    if all_safe:
                        return
        if rm42:
            rm42 -= 1
            if not rm42:
                if sl42:
                    sl42 = 0
                    msn_42()
                    if all_safe:
                        return
        if rm43:
            rm43 -= 1
            if not rm43:
                if sl43:
                    sl43 = 0
                    msn_43()
                    if all_safe:
                        return
        if rm44:
            rm44 -= 1
            if not rm44:
                if sl44:
                    sl44 = 0
                    msn_44()
                    if all_safe:
                        return
def mm_36():
    global st36
    global un36
    global av36
    global rem_m
    global rm_val
    global rm27
    global rm28
    global rm29
    global rm35
    global rm37
    global rm43
    global rm44
    global rm45
    global sl27
    global sl28
    global sl29
    global sl35
    global sl37
    global sl43
    global sl44
    global sl45
    global ms_36
    def ms_36():
        return
    st36 = -16
    un36 = 0
    av36 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w36:
        if rm27:
            rm27 -= 1
            if not rm27:
                if sl27:
                    sl27 = 0
                    msn_27()
                    if all_safe:
                        return
        if rm28:
            rm28 -= 1
            if not rm28:
                if sl28:
                    sl28 = 0
                    msn_28()
                    if all_safe:
                        return
        if rm29:
            rm29 -= 1
            if not rm29:
                if sl29:
                    sl29 = 0
                    msn_29()
                    if all_safe:
                        return
        if rm35:
            rm35 -= 1
            if not rm35:
                if sl35:
                    sl35 = 0
                    msn_35()
                    if all_safe:
                        return
        if rm37:
            rm37 -= 1
            if not rm37:
                if sl37:
                    sl37 = 0
                    msn_37()
                    if all_safe:
                        return
        if rm43:
            rm43 -= 1
            if not rm43:
                if sl43:
                    sl43 = 0
                    msn_43()
                    if all_safe:
                        return
        if rm44:
            rm44 -= 1
            if not rm44:
                if sl44:
                    sl44 = 0
                    msn_44()
                    if all_safe:
                        return
        if rm45:
            rm45 -= 1
            if not rm45:
                if sl45:
                    sl45 = 0
                    msn_45()
                    if all_safe:
                        return
def mm_37():
    global st37
    global un37
    global av37
    global rem_m
    global rm_val
    global rm28
    global rm29
    global rm30
    global rm36
    global rm38
    global rm44
    global rm45
    global rm46
    global sl28
    global sl29
    global sl30
    global sl36
    global sl38
    global sl44
    global sl45
    global sl46
    global ms_37
    def ms_37():
        return
    st37 = -16
    un37 = 0
    av37 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w37:
        if rm28:
            rm28 -= 1
            if not rm28:
                if sl28:
                    sl28 = 0
                    msn_28()
                    if all_safe:
                        return
        if rm29:
            rm29 -= 1
            if not rm29:
                if sl29:
                    sl29 = 0
                    msn_29()
                    if all_safe:
                        return
        if rm30:
            rm30 -= 1
            if not rm30:
                if sl30:
                    sl30 = 0
                    msn_30()
                    if all_safe:
                        return
        if rm36:
            rm36 -= 1
            if not rm36:
                if sl36:
                    sl36 = 0
                    msn_36()
                    if all_safe:
                        return
        if rm38:
            rm38 -= 1
            if not rm38:
                if sl38:
                    sl38 = 0
                    msn_38()
                    if all_safe:
                        return
        if rm44:
            rm44 -= 1
            if not rm44:
                if sl44:
                    sl44 = 0
                    msn_44()
                    if all_safe:
                        return
        if rm45:
            rm45 -= 1
            if not rm45:
                if sl45:
                    sl45 = 0
                    msn_45()
                    if all_safe:
                        return
        if rm46:
            rm46 -= 1
            if not rm46:
                if sl46:
                    sl46 = 0
                    msn_46()
                    if all_safe:
                        return
def mm_38():
    global st38
    global un38
    global av38
    global rem_m
    global rm_val
    global rm29
    global rm30
    global rm31
    global rm37
    global rm39
    global rm45
    global rm46
    global rm47
    global sl29
    global sl30
    global sl31
    global sl37
    global sl39
    global sl45
    global sl46
    global sl47
    global ms_38
    def ms_38():
        return
    st38 = -16
    un38 = 0
    av38 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w38:
        if rm29:
            rm29 -= 1
            if not rm29:
                if sl29:
                    sl29 = 0
                    msn_29()
                    if all_safe:
                        return
        if rm30:
            rm30 -= 1
            if not rm30:
                if sl30:
                    sl30 = 0
                    msn_30()
                    if all_safe:
                        return
        if rm31:
            rm31 -= 1
            if not rm31:
                if sl31:
                    sl31 = 0
                    msn_31()
                    if all_safe:
                        return
        if rm37:
            rm37 -= 1
            if not rm37:
                if sl37:
                    sl37 = 0
                    msn_37()
                    if all_safe:
                        return
        if rm39:
            rm39 -= 1
            if not rm39:
                if sl39:
                    sl39 = 0
                    msn_39()
                    if all_safe:
                        return
        if rm45:
            rm45 -= 1
            if not rm45:
                if sl45:
                    sl45 = 0
                    msn_45()
                    if all_safe:
                        return
        if rm46:
            rm46 -= 1
            if not rm46:
                if sl46:
                    sl46 = 0
                    msn_46()
                    if all_safe:
                        return
        if rm47:
            rm47 -= 1
            if not rm47:
                if sl47:
                    sl47 = 0
                    msn_47()
                    if all_safe:
                        return
def mm_39():
    global st39
    global un39
    global av39
    global rem_m
    global rm_val
    global rm30
    global rm31
    global rm38
    global rm46
    global rm47
    global sl30
    global sl31
    global sl38
    global sl46
    global sl47
    global ms_39
    def ms_39():
        return
    st39 = -16
    un39 = 0
    av39 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w39:
        if rm30:
            rm30 -= 1
            if not rm30:
                if sl30:
                    sl30 = 0
                    msn_30()
                    if all_safe:
                        return
        if rm31:
            rm31 -= 1
            if not rm31:
                if sl31:
                    sl31 = 0
                    msn_31()
                    if all_safe:
                        return
        if rm38:
            rm38 -= 1
            if not rm38:
                if sl38:
                    sl38 = 0
                    msn_38()
                    if all_safe:
                        return
        if rm46:
            rm46 -= 1
            if not rm46:
                if sl46:
                    sl46 = 0
                    msn_46()
                    if all_safe:
                        return
        if rm47:
            rm47 -= 1
            if not rm47:
                if sl47:
                    sl47 = 0
                    msn_47()
                    if all_safe:
                        return
def mm_40():
    global st40
    global un40
    global av40
    global rem_m
    global rm_val
    global rm32
    global rm33
    global rm41
    global rm48
    global rm49
    global sl32
    global sl33
    global sl41
    global sl48
    global sl49
    global ms_40
    def ms_40():
        return
    st40 = -16
    un40 = 0
    av40 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w40:
        if rm32:
            rm32 -= 1
            if not rm32:
                if sl32:
                    sl32 = 0
                    msn_32()
                    if all_safe:
                        return
        if rm33:
            rm33 -= 1
            if not rm33:
                if sl33:
                    sl33 = 0
                    msn_33()
                    if all_safe:
                        return
        if rm41:
            rm41 -= 1
            if not rm41:
                if sl41:
                    sl41 = 0
                    msn_41()
                    if all_safe:
                        return
        if rm48:
            rm48 -= 1
            if not rm48:
                if sl48:
                    sl48 = 0
                    msn_48()
                    if all_safe:
                        return
        if rm49:
            rm49 -= 1
            if not rm49:
                if sl49:
                    sl49 = 0
                    msn_49()
                    if all_safe:
                        return
def mm_41():
    global st41
    global un41
    global av41
    global rem_m
    global rm_val
    global rm32
    global rm33
    global rm34
    global rm40
    global rm42
    global rm48
    global rm49
    global rm50
    global sl32
    global sl33
    global sl34
    global sl40
    global sl42
    global sl48
    global sl49
    global sl50
    global ms_41
    def ms_41():
        return
    st41 = -16
    un41 = 0
    av41 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w41:
        if rm32:
            rm32 -= 1
            if not rm32:
                if sl32:
                    sl32 = 0
                    msn_32()
                    if all_safe:
                        return
        if rm33:
            rm33 -= 1
            if not rm33:
                if sl33:
                    sl33 = 0
                    msn_33()
                    if all_safe:
                        return
        if rm34:
            rm34 -= 1
            if not rm34:
                if sl34:
                    sl34 = 0
                    msn_34()
                    if all_safe:
                        return
        if rm40:
            rm40 -= 1
            if not rm40:
                if sl40:
                    sl40 = 0
                    msn_40()
                    if all_safe:
                        return
        if rm42:
            rm42 -= 1
            if not rm42:
                if sl42:
                    sl42 = 0
                    msn_42()
                    if all_safe:
                        return
        if rm48:
            rm48 -= 1
            if not rm48:
                if sl48:
                    sl48 = 0
                    msn_48()
                    if all_safe:
                        return
        if rm49:
            rm49 -= 1
            if not rm49:
                if sl49:
                    sl49 = 0
                    msn_49()
                    if all_safe:
                        return
        if rm50:
            rm50 -= 1
            if not rm50:
                if sl50:
                    sl50 = 0
                    msn_50()
                    if all_safe:
                        return
def mm_42():
    global st42
    global un42
    global av42
    global rem_m
    global rm_val
    global rm33
    global rm34
    global rm35
    global rm41
    global rm43
    global rm49
    global rm50
    global rm51
    global sl33
    global sl34
    global sl35
    global sl41
    global sl43
    global sl49
    global sl50
    global sl51
    global ms_42
    def ms_42():
        return
    st42 = -16
    un42 = 0
    av42 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w42:
        if rm33:
            rm33 -= 1
            if not rm33:
                if sl33:
                    sl33 = 0
                    msn_33()
                    if all_safe:
                        return
        if rm34:
            rm34 -= 1
            if not rm34:
                if sl34:
                    sl34 = 0
                    msn_34()
                    if all_safe:
                        return
        if rm35:
            rm35 -= 1
            if not rm35:
                if sl35:
                    sl35 = 0
                    msn_35()
                    if all_safe:
                        return
        if rm41:
            rm41 -= 1
            if not rm41:
                if sl41:
                    sl41 = 0
                    msn_41()
                    if all_safe:
                        return
        if rm43:
            rm43 -= 1
            if not rm43:
                if sl43:
                    sl43 = 0
                    msn_43()
                    if all_safe:
                        return
        if rm49:
            rm49 -= 1
            if not rm49:
                if sl49:
                    sl49 = 0
                    msn_49()
                    if all_safe:
                        return
        if rm50:
            rm50 -= 1
            if not rm50:
                if sl50:
                    sl50 = 0
                    msn_50()
                    if all_safe:
                        return
        if rm51:
            rm51 -= 1
            if not rm51:
                if sl51:
                    sl51 = 0
                    msn_51()
                    if all_safe:
                        return
def mm_43():
    global st43
    global un43
    global av43
    global rem_m
    global rm_val
    global rm34
    global rm35
    global rm36
    global rm42
    global rm44
    global rm50
    global rm51
    global rm52
    global sl34
    global sl35
    global sl36
    global sl42
    global sl44
    global sl50
    global sl51
    global sl52
    global ms_43
    def ms_43():
        return
    st43 = -16
    un43 = 0
    av43 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w43:
        if rm34:
            rm34 -= 1
            if not rm34:
                if sl34:
                    sl34 = 0
                    msn_34()
                    if all_safe:
                        return
        if rm35:
            rm35 -= 1
            if not rm35:
                if sl35:
                    sl35 = 0
                    msn_35()
                    if all_safe:
                        return
        if rm36:
            rm36 -= 1
            if not rm36:
                if sl36:
                    sl36 = 0
                    msn_36()
                    if all_safe:
                        return
        if rm42:
            rm42 -= 1
            if not rm42:
                if sl42:
                    sl42 = 0
                    msn_42()
                    if all_safe:
                        return
        if rm44:
            rm44 -= 1
            if not rm44:
                if sl44:
                    sl44 = 0
                    msn_44()
                    if all_safe:
                        return
        if rm50:
            rm50 -= 1
            if not rm50:
                if sl50:
                    sl50 = 0
                    msn_50()
                    if all_safe:
                        return
        if rm51:
            rm51 -= 1
            if not rm51:
                if sl51:
                    sl51 = 0
                    msn_51()
                    if all_safe:
                        return
        if rm52:
            rm52 -= 1
            if not rm52:
                if sl52:
                    sl52 = 0
                    msn_52()
                    if all_safe:
                        return
def mm_44():
    global st44
    global un44
    global av44
    global rem_m
    global rm_val
    global rm35
    global rm36
    global rm37
    global rm43
    global rm45
    global rm51
    global rm52
    global rm53
    global sl35
    global sl36
    global sl37
    global sl43
    global sl45
    global sl51
    global sl52
    global sl53
    global ms_44
    def ms_44():
        return
    st44 = -16
    un44 = 0
    av44 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w44:
        if rm35:
            rm35 -= 1
            if not rm35:
                if sl35:
                    sl35 = 0
                    msn_35()
                    if all_safe:
                        return
        if rm36:
            rm36 -= 1
            if not rm36:
                if sl36:
                    sl36 = 0
                    msn_36()
                    if all_safe:
                        return
        if rm37:
            rm37 -= 1
            if not rm37:
                if sl37:
                    sl37 = 0
                    msn_37()
                    if all_safe:
                        return
        if rm43:
            rm43 -= 1
            if not rm43:
                if sl43:
                    sl43 = 0
                    msn_43()
                    if all_safe:
                        return
        if rm45:
            rm45 -= 1
            if not rm45:
                if sl45:
                    sl45 = 0
                    msn_45()
                    if all_safe:
                        return
        if rm51:
            rm51 -= 1
            if not rm51:
                if sl51:
                    sl51 = 0
                    msn_51()
                    if all_safe:
                        return
        if rm52:
            rm52 -= 1
            if not rm52:
                if sl52:
                    sl52 = 0
                    msn_52()
                    if all_safe:
                        return
        if rm53:
            rm53 -= 1
            if not rm53:
                if sl53:
                    sl53 = 0
                    msn_53()
                    if all_safe:
                        return
def mm_45():
    global st45
    global un45
    global av45
    global rem_m
    global rm_val
    global rm36
    global rm37
    global rm38
    global rm44
    global rm46
    global rm52
    global rm53
    global rm54
    global sl36
    global sl37
    global sl38
    global sl44
    global sl46
    global sl52
    global sl53
    global sl54
    global ms_45
    def ms_45():
        return
    st45 = -16
    un45 = 0
    av45 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w45:
        if rm36:
            rm36 -= 1
            if not rm36:
                if sl36:
                    sl36 = 0
                    msn_36()
                    if all_safe:
                        return
        if rm37:
            rm37 -= 1
            if not rm37:
                if sl37:
                    sl37 = 0
                    msn_37()
                    if all_safe:
                        return
        if rm38:
            rm38 -= 1
            if not rm38:
                if sl38:
                    sl38 = 0
                    msn_38()
                    if all_safe:
                        return
        if rm44:
            rm44 -= 1
            if not rm44:
                if sl44:
                    sl44 = 0
                    msn_44()
                    if all_safe:
                        return
        if rm46:
            rm46 -= 1
            if not rm46:
                if sl46:
                    sl46 = 0
                    msn_46()
                    if all_safe:
                        return
        if rm52:
            rm52 -= 1
            if not rm52:
                if sl52:
                    sl52 = 0
                    msn_52()
                    if all_safe:
                        return
        if rm53:
            rm53 -= 1
            if not rm53:
                if sl53:
                    sl53 = 0
                    msn_53()
                    if all_safe:
                        return
        if rm54:
            rm54 -= 1
            if not rm54:
                if sl54:
                    sl54 = 0
                    msn_54()
                    if all_safe:
                        return
def mm_46():
    global st46
    global un46
    global av46
    global rem_m
    global rm_val
    global rm37
    global rm38
    global rm39
    global rm45
    global rm47
    global rm53
    global rm54
    global rm55
    global sl37
    global sl38
    global sl39
    global sl45
    global sl47
    global sl53
    global sl54
    global sl55
    global ms_46
    def ms_46():
        return
    st46 = -16
    un46 = 0
    av46 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w46:
        if rm37:
            rm37 -= 1
            if not rm37:
                if sl37:
                    sl37 = 0
                    msn_37()
                    if all_safe:
                        return
        if rm38:
            rm38 -= 1
            if not rm38:
                if sl38:
                    sl38 = 0
                    msn_38()
                    if all_safe:
                        return
        if rm39:
            rm39 -= 1
            if not rm39:
                if sl39:
                    sl39 = 0
                    msn_39()
                    if all_safe:
                        return
        if rm45:
            rm45 -= 1
            if not rm45:
                if sl45:
                    sl45 = 0
                    msn_45()
                    if all_safe:
                        return
        if rm47:
            rm47 -= 1
            if not rm47:
                if sl47:
                    sl47 = 0
                    msn_47()
                    if all_safe:
                        return
        if rm53:
            rm53 -= 1
            if not rm53:
                if sl53:
                    sl53 = 0
                    msn_53()
                    if all_safe:
                        return
        if rm54:
            rm54 -= 1
            if not rm54:
                if sl54:
                    sl54 = 0
                    msn_54()
                    if all_safe:
                        return
        if rm55:
            rm55 -= 1
            if not rm55:
                if sl55:
                    sl55 = 0
                    msn_55()
                    if all_safe:
                        return
def mm_47():
    global st47
    global un47
    global av47
    global rem_m
    global rm_val
    global rm38
    global rm39
    global rm46
    global rm54
    global rm55
    global sl38
    global sl39
    global sl46
    global sl54
    global sl55
    global ms_47
    def ms_47():
        return
    st47 = -16
    un47 = 0
    av47 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w47:
        if rm38:
            rm38 -= 1
            if not rm38:
                if sl38:
                    sl38 = 0
                    msn_38()
                    if all_safe:
                        return
        if rm39:
            rm39 -= 1
            if not rm39:
                if sl39:
                    sl39 = 0
                    msn_39()
                    if all_safe:
                        return
        if rm46:
            rm46 -= 1
            if not rm46:
                if sl46:
                    sl46 = 0
                    msn_46()
                    if all_safe:
                        return
        if rm54:
            rm54 -= 1
            if not rm54:
                if sl54:
                    sl54 = 0
                    msn_54()
                    if all_safe:
                        return
        if rm55:
            rm55 -= 1
            if not rm55:
                if sl55:
                    sl55 = 0
                    msn_55()
                    if all_safe:
                        return
def mm_48():
    global st48
    global un48
    global av48
    global rem_m
    global rm_val
    global rm40
    global rm41
    global rm49
    global rm56
    global rm57
    global sl40
    global sl41
    global sl49
    global sl56
    global sl57
    global ms_48
    def ms_48():
        return
    st48 = -16
    un48 = 0
    av48 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w48:
        if rm40:
            rm40 -= 1
            if not rm40:
                if sl40:
                    sl40 = 0
                    msn_40()
                    if all_safe:
                        return
        if rm41:
            rm41 -= 1
            if not rm41:
                if sl41:
                    sl41 = 0
                    msn_41()
                    if all_safe:
                        return
        if rm49:
            rm49 -= 1
            if not rm49:
                if sl49:
                    sl49 = 0
                    msn_49()
                    if all_safe:
                        return
        if rm56:
            rm56 -= 1
            if not rm56:
                if sl56:
                    sl56 = 0
                    msn_56()
                    if all_safe:
                        return
        if rm57:
            rm57 -= 1
            if not rm57:
                if sl57:
                    sl57 = 0
                    msn_57()
                    if all_safe:
                        return
def mm_49():
    global st49
    global un49
    global av49
    global rem_m
    global rm_val
    global rm40
    global rm41
    global rm42
    global rm48
    global rm50
    global rm56
    global rm57
    global rm58
    global sl40
    global sl41
    global sl42
    global sl48
    global sl50
    global sl56
    global sl57
    global sl58
    global ms_49
    def ms_49():
        return
    st49 = -16
    un49 = 0
    av49 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w49:
        if rm40:
            rm40 -= 1
            if not rm40:
                if sl40:
                    sl40 = 0
                    msn_40()
                    if all_safe:
                        return
        if rm41:
            rm41 -= 1
            if not rm41:
                if sl41:
                    sl41 = 0
                    msn_41()
                    if all_safe:
                        return
        if rm42:
            rm42 -= 1
            if not rm42:
                if sl42:
                    sl42 = 0
                    msn_42()
                    if all_safe:
                        return
        if rm48:
            rm48 -= 1
            if not rm48:
                if sl48:
                    sl48 = 0
                    msn_48()
                    if all_safe:
                        return
        if rm50:
            rm50 -= 1
            if not rm50:
                if sl50:
                    sl50 = 0
                    msn_50()
                    if all_safe:
                        return
        if rm56:
            rm56 -= 1
            if not rm56:
                if sl56:
                    sl56 = 0
                    msn_56()
                    if all_safe:
                        return
        if rm57:
            rm57 -= 1
            if not rm57:
                if sl57:
                    sl57 = 0
                    msn_57()
                    if all_safe:
                        return
        if rm58:
            rm58 -= 1
            if not rm58:
                if sl58:
                    sl58 = 0
                    msn_58()
                    if all_safe:
                        return
def mm_50():
    global st50
    global un50
    global av50
    global rem_m
    global rm_val
    global rm41
    global rm42
    global rm43
    global rm49
    global rm51
    global rm57
    global rm58
    global rm59
    global sl41
    global sl42
    global sl43
    global sl49
    global sl51
    global sl57
    global sl58
    global sl59
    global ms_50
    def ms_50():
        return
    st50 = -16
    un50 = 0
    av50 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w50:
        if rm41:
            rm41 -= 1
            if not rm41:
                if sl41:
                    sl41 = 0
                    msn_41()
                    if all_safe:
                        return
        if rm42:
            rm42 -= 1
            if not rm42:
                if sl42:
                    sl42 = 0
                    msn_42()
                    if all_safe:
                        return
        if rm43:
            rm43 -= 1
            if not rm43:
                if sl43:
                    sl43 = 0
                    msn_43()
                    if all_safe:
                        return
        if rm49:
            rm49 -= 1
            if not rm49:
                if sl49:
                    sl49 = 0
                    msn_49()
                    if all_safe:
                        return
        if rm51:
            rm51 -= 1
            if not rm51:
                if sl51:
                    sl51 = 0
                    msn_51()
                    if all_safe:
                        return
        if rm57:
            rm57 -= 1
            if not rm57:
                if sl57:
                    sl57 = 0
                    msn_57()
                    if all_safe:
                        return
        if rm58:
            rm58 -= 1
            if not rm58:
                if sl58:
                    sl58 = 0
                    msn_58()
                    if all_safe:
                        return
        if rm59:
            rm59 -= 1
            if not rm59:
                if sl59:
                    sl59 = 0
                    msn_59()
                    if all_safe:
                        return
def mm_51():
    global st51
    global un51
    global av51
    global rem_m
    global rm_val
    global rm42
    global rm43
    global rm44
    global rm50
    global rm52
    global rm58
    global rm59
    global rm60
    global sl42
    global sl43
    global sl44
    global sl50
    global sl52
    global sl58
    global sl59
    global sl60
    global ms_51
    def ms_51():
        return
    st51 = -16
    un51 = 0
    av51 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w51:
        if rm42:
            rm42 -= 1
            if not rm42:
                if sl42:
                    sl42 = 0
                    msn_42()
                    if all_safe:
                        return
        if rm43:
            rm43 -= 1
            if not rm43:
                if sl43:
                    sl43 = 0
                    msn_43()
                    if all_safe:
                        return
        if rm44:
            rm44 -= 1
            if not rm44:
                if sl44:
                    sl44 = 0
                    msn_44()
                    if all_safe:
                        return
        if rm50:
            rm50 -= 1
            if not rm50:
                if sl50:
                    sl50 = 0
                    msn_50()
                    if all_safe:
                        return
        if rm52:
            rm52 -= 1
            if not rm52:
                if sl52:
                    sl52 = 0
                    msn_52()
                    if all_safe:
                        return
        if rm58:
            rm58 -= 1
            if not rm58:
                if sl58:
                    sl58 = 0
                    msn_58()
                    if all_safe:
                        return
        if rm59:
            rm59 -= 1
            if not rm59:
                if sl59:
                    sl59 = 0
                    msn_59()
                    if all_safe:
                        return
        if rm60:
            rm60 -= 1
            if not rm60:
                if sl60:
                    sl60 = 0
                    msn_60()
                    if all_safe:
                        return
def mm_52():
    global st52
    global un52
    global av52
    global rem_m
    global rm_val
    global rm43
    global rm44
    global rm45
    global rm51
    global rm53
    global rm59
    global rm60
    global rm61
    global sl43
    global sl44
    global sl45
    global sl51
    global sl53
    global sl59
    global sl60
    global sl61
    global ms_52
    def ms_52():
        return
    st52 = -16
    un52 = 0
    av52 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w52:
        if rm43:
            rm43 -= 1
            if not rm43:
                if sl43:
                    sl43 = 0
                    msn_43()
                    if all_safe:
                        return
        if rm44:
            rm44 -= 1
            if not rm44:
                if sl44:
                    sl44 = 0
                    msn_44()
                    if all_safe:
                        return
        if rm45:
            rm45 -= 1
            if not rm45:
                if sl45:
                    sl45 = 0
                    msn_45()
                    if all_safe:
                        return
        if rm51:
            rm51 -= 1
            if not rm51:
                if sl51:
                    sl51 = 0
                    msn_51()
                    if all_safe:
                        return
        if rm53:
            rm53 -= 1
            if not rm53:
                if sl53:
                    sl53 = 0
                    msn_53()
                    if all_safe:
                        return
        if rm59:
            rm59 -= 1
            if not rm59:
                if sl59:
                    sl59 = 0
                    msn_59()
                    if all_safe:
                        return
        if rm60:
            rm60 -= 1
            if not rm60:
                if sl60:
                    sl60 = 0
                    msn_60()
                    if all_safe:
                        return
        if rm61:
            rm61 -= 1
            if not rm61:
                if sl61:
                    sl61 = 0
                    msn_61()
                    if all_safe:
                        return
def mm_53():
    global st53
    global un53
    global av53
    global rem_m
    global rm_val
    global rm44
    global rm45
    global rm46
    global rm52
    global rm54
    global rm60
    global rm61
    global rm62
    global sl44
    global sl45
    global sl46
    global sl52
    global sl54
    global sl60
    global sl61
    global sl62
    global ms_53
    def ms_53():
        return
    st53 = -16
    un53 = 0
    av53 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w53:
        if rm44:
            rm44 -= 1
            if not rm44:
                if sl44:
                    sl44 = 0
                    msn_44()
                    if all_safe:
                        return
        if rm45:
            rm45 -= 1
            if not rm45:
                if sl45:
                    sl45 = 0
                    msn_45()
                    if all_safe:
                        return
        if rm46:
            rm46 -= 1
            if not rm46:
                if sl46:
                    sl46 = 0
                    msn_46()
                    if all_safe:
                        return
        if rm52:
            rm52 -= 1
            if not rm52:
                if sl52:
                    sl52 = 0
                    msn_52()
                    if all_safe:
                        return
        if rm54:
            rm54 -= 1
            if not rm54:
                if sl54:
                    sl54 = 0
                    msn_54()
                    if all_safe:
                        return
        if rm60:
            rm60 -= 1
            if not rm60:
                if sl60:
                    sl60 = 0
                    msn_60()
                    if all_safe:
                        return
        if rm61:
            rm61 -= 1
            if not rm61:
                if sl61:
                    sl61 = 0
                    msn_61()
                    if all_safe:
                        return
        if rm62:
            rm62 -= 1
            if not rm62:
                if sl62:
                    sl62 = 0
                    msn_62()
                    if all_safe:
                        return
def mm_54():
    global st54
    global un54
    global av54
    global rem_m
    global rm_val
    global rm45
    global rm46
    global rm47
    global rm53
    global rm55
    global rm61
    global rm62
    global rm63
    global sl45
    global sl46
    global sl47
    global sl53
    global sl55
    global sl61
    global sl62
    global sl63
    global ms_54
    def ms_54():
        return
    st54 = -16
    un54 = 0
    av54 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w54:
        if rm45:
            rm45 -= 1
            if not rm45:
                if sl45:
                    sl45 = 0
                    msn_45()
                    if all_safe:
                        return
        if rm46:
            rm46 -= 1
            if not rm46:
                if sl46:
                    sl46 = 0
                    msn_46()
                    if all_safe:
                        return
        if rm47:
            rm47 -= 1
            if not rm47:
                if sl47:
                    sl47 = 0
                    msn_47()
                    if all_safe:
                        return
        if rm53:
            rm53 -= 1
            if not rm53:
                if sl53:
                    sl53 = 0
                    msn_53()
                    if all_safe:
                        return
        if rm55:
            rm55 -= 1
            if not rm55:
                if sl55:
                    sl55 = 0
                    msn_55()
                    if all_safe:
                        return
        if rm61:
            rm61 -= 1
            if not rm61:
                if sl61:
                    sl61 = 0
                    msn_61()
                    if all_safe:
                        return
        if rm62:
            rm62 -= 1
            if not rm62:
                if sl62:
                    sl62 = 0
                    msn_62()
                    if all_safe:
                        return
        if rm63:
            rm63 -= 1
            if not rm63:
                if sl63:
                    sl63 = 0
                    msn_63()
                    if all_safe:
                        return
def mm_55():
    global st55
    global un55
    global av55
    global rem_m
    global rm_val
    global rm46
    global rm47
    global rm54
    global rm62
    global rm63
    global sl46
    global sl47
    global sl54
    global sl62
    global sl63
    global ms_55
    def ms_55():
        return
    st55 = -16
    un55 = 0
    av55 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w55:
        if rm46:
            rm46 -= 1
            if not rm46:
                if sl46:
                    sl46 = 0
                    msn_46()
                    if all_safe:
                        return
        if rm47:
            rm47 -= 1
            if not rm47:
                if sl47:
                    sl47 = 0
                    msn_47()
                    if all_safe:
                        return
        if rm54:
            rm54 -= 1
            if not rm54:
                if sl54:
                    sl54 = 0
                    msn_54()
                    if all_safe:
                        return
        if rm62:
            rm62 -= 1
            if not rm62:
                if sl62:
                    sl62 = 0
                    msn_62()
                    if all_safe:
                        return
        if rm63:
            rm63 -= 1
            if not rm63:
                if sl63:
                    sl63 = 0
                    msn_63()
                    if all_safe:
                        return
def mm_56():
    global st56
    global un56
    global av56
    global rem_m
    global rm_val
    global rm48
    global rm49
    global rm57
    global sl48
    global sl49
    global sl57
    global ms_56
    def ms_56():
        return
    st56 = -16
    un56 = 0
    av56 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w56:
        if rm48:
            rm48 -= 1
            if not rm48:
                if sl48:
                    sl48 = 0
                    msn_48()
                    if all_safe:
                        return
        if rm49:
            rm49 -= 1
            if not rm49:
                if sl49:
                    sl49 = 0
                    msn_49()
                    if all_safe:
                        return
        if rm57:
            rm57 -= 1
            if not rm57:
                if sl57:
                    sl57 = 0
                    msn_57()
                    if all_safe:
                        return
def mm_57():
    global st57
    global un57
    global av57
    global rem_m
    global rm_val
    global rm48
    global rm49
    global rm50
    global rm56
    global rm58
    global sl48
    global sl49
    global sl50
    global sl56
    global sl58
    global ms_57
    def ms_57():
        return
    st57 = -16
    un57 = 0
    av57 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w57:
        if rm48:
            rm48 -= 1
            if not rm48:
                if sl48:
                    sl48 = 0
                    msn_48()
                    if all_safe:
                        return
        if rm49:
            rm49 -= 1
            if not rm49:
                if sl49:
                    sl49 = 0
                    msn_49()
                    if all_safe:
                        return
        if rm50:
            rm50 -= 1
            if not rm50:
                if sl50:
                    sl50 = 0
                    msn_50()
                    if all_safe:
                        return
        if rm56:
            rm56 -= 1
            if not rm56:
                if sl56:
                    sl56 = 0
                    msn_56()
                    if all_safe:
                        return
        if rm58:
            rm58 -= 1
            if not rm58:
                if sl58:
                    sl58 = 0
                    msn_58()
                    if all_safe:
                        return
def mm_58():
    global st58
    global un58
    global av58
    global rem_m
    global rm_val
    global rm49
    global rm50
    global rm51
    global rm57
    global rm59
    global sl49
    global sl50
    global sl51
    global sl57
    global sl59
    global ms_58
    def ms_58():
        return
    st58 = -16
    un58 = 0
    av58 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w58:
        if rm49:
            rm49 -= 1
            if not rm49:
                if sl49:
                    sl49 = 0
                    msn_49()
                    if all_safe:
                        return
        if rm50:
            rm50 -= 1
            if not rm50:
                if sl50:
                    sl50 = 0
                    msn_50()
                    if all_safe:
                        return
        if rm51:
            rm51 -= 1
            if not rm51:
                if sl51:
                    sl51 = 0
                    msn_51()
                    if all_safe:
                        return
        if rm57:
            rm57 -= 1
            if not rm57:
                if sl57:
                    sl57 = 0
                    msn_57()
                    if all_safe:
                        return
        if rm59:
            rm59 -= 1
            if not rm59:
                if sl59:
                    sl59 = 0
                    msn_59()
                    if all_safe:
                        return
def mm_59():
    global st59
    global un59
    global av59
    global rem_m
    global rm_val
    global rm50
    global rm51
    global rm52
    global rm58
    global rm60
    global sl50
    global sl51
    global sl52
    global sl58
    global sl60
    global ms_59
    def ms_59():
        return
    st59 = -16
    un59 = 0
    av59 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w59:
        if rm50:
            rm50 -= 1
            if not rm50:
                if sl50:
                    sl50 = 0
                    msn_50()
                    if all_safe:
                        return
        if rm51:
            rm51 -= 1
            if not rm51:
                if sl51:
                    sl51 = 0
                    msn_51()
                    if all_safe:
                        return
        if rm52:
            rm52 -= 1
            if not rm52:
                if sl52:
                    sl52 = 0
                    msn_52()
                    if all_safe:
                        return
        if rm58:
            rm58 -= 1
            if not rm58:
                if sl58:
                    sl58 = 0
                    msn_58()
                    if all_safe:
                        return
        if rm60:
            rm60 -= 1
            if not rm60:
                if sl60:
                    sl60 = 0
                    msn_60()
                    if all_safe:
                        return
def mm_60():
    global st60
    global un60
    global av60
    global rem_m
    global rm_val
    global rm51
    global rm52
    global rm53
    global rm59
    global rm61
    global sl51
    global sl52
    global sl53
    global sl59
    global sl61
    global ms_60
    def ms_60():
        return
    st60 = -16
    un60 = 0
    av60 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w60:
        if rm51:
            rm51 -= 1
            if not rm51:
                if sl51:
                    sl51 = 0
                    msn_51()
                    if all_safe:
                        return
        if rm52:
            rm52 -= 1
            if not rm52:
                if sl52:
                    sl52 = 0
                    msn_52()
                    if all_safe:
                        return
        if rm53:
            rm53 -= 1
            if not rm53:
                if sl53:
                    sl53 = 0
                    msn_53()
                    if all_safe:
                        return
        if rm59:
            rm59 -= 1
            if not rm59:
                if sl59:
                    sl59 = 0
                    msn_59()
                    if all_safe:
                        return
        if rm61:
            rm61 -= 1
            if not rm61:
                if sl61:
                    sl61 = 0
                    msn_61()
                    if all_safe:
                        return
def mm_61():
    global st61
    global un61
    global av61
    global rem_m
    global rm_val
    global rm52
    global rm53
    global rm54
    global rm60
    global rm62
    global sl52
    global sl53
    global sl54
    global sl60
    global sl62
    global ms_61
    def ms_61():
        return
    st61 = -16
    un61 = 0
    av61 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w61:
        if rm52:
            rm52 -= 1
            if not rm52:
                if sl52:
                    sl52 = 0
                    msn_52()
                    if all_safe:
                        return
        if rm53:
            rm53 -= 1
            if not rm53:
                if sl53:
                    sl53 = 0
                    msn_53()
                    if all_safe:
                        return
        if rm54:
            rm54 -= 1
            if not rm54:
                if sl54:
                    sl54 = 0
                    msn_54()
                    if all_safe:
                        return
        if rm60:
            rm60 -= 1
            if not rm60:
                if sl60:
                    sl60 = 0
                    msn_60()
                    if all_safe:
                        return
        if rm62:
            rm62 -= 1
            if not rm62:
                if sl62:
                    sl62 = 0
                    msn_62()
                    if all_safe:
                        return
def mm_62():
    global st62
    global un62
    global av62
    global rem_m
    global rm_val
    global rm53
    global rm54
    global rm55
    global rm61
    global rm63
    global sl53
    global sl54
    global sl55
    global sl61
    global sl63
    global ms_62
    def ms_62():
        return
    st62 = -16
    un62 = 0
    av62 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w62:
        if rm53:
            rm53 -= 1
            if not rm53:
                if sl53:
                    sl53 = 0
                    msn_53()
                    if all_safe:
                        return
        if rm54:
            rm54 -= 1
            if not rm54:
                if sl54:
                    sl54 = 0
                    msn_54()
                    if all_safe:
                        return
        if rm55:
            rm55 -= 1
            if not rm55:
                if sl55:
                    sl55 = 0
                    msn_55()
                    if all_safe:
                        return
        if rm61:
            rm61 -= 1
            if not rm61:
                if sl61:
                    sl61 = 0
                    msn_61()
                    if all_safe:
                        return
        if rm63:
            rm63 -= 1
            if not rm63:
                if sl63:
                    sl63 = 0
                    msn_63()
                    if all_safe:
                        return
def mm_63():
    global st63
    global un63
    global av63
    global rem_m
    global rm_val
    global rm54
    global rm55
    global rm62
    global sl54
    global sl55
    global sl62
    global ms_63
    def ms_63():
        return
    st63 = -16
    un63 = 0
    av63 = 0
    rem_m, rm_val = rem_m
    if not rm_val:
        on_all_safe()
        return
    if w63:
        if rm54:
            rm54 -= 1
            if not rm54:
                if sl54:
                    sl54 = 0
                    msn_54()
                    if all_safe:
                        return
        if rm55:
            rm55 -= 1
            if not rm55:
                if sl55:
                    sl55 = 0
                    msn_55()
                    if all_safe:
                        return
        if rm62:
            rm62 -= 1
            if not rm62:
                if sl62:
                    sl62 = 0
                    msn_62()
                    if all_safe:
                        return

def clue_1():
    global ex0
    global ex2
    global ex8
    global ex9
    global ex10
    ex0 = 1
    ex2 = 1
    ex9 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st0 + st2 + st8 + st9 + st10
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_1()
                elif r == u:
                    mmn_1()
                else:
                    set_clue_1(r, u - r)
                    active.append(1)
        else:
            ex8 = 1
            ex10 = 1
            msn_1()
def clue_2():
    global ex1
    global ex3
    global ex9
    global ex10
    global ex11
    ex1 = 1
    ex3 = 1
    ex10 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st1 + st3 + st9 + st10 + st11
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_2()
                elif r == u:
                    mmn_2()
                else:
                    set_clue_2(r, u - r)
                    active.append(2)
        else:
            ex9 = 1
            ex11 = 1
            msn_2()
def clue_3():
    global ex2
    global ex4
    global ex10
    global ex11
    global ex12
    ex2 = 1
    ex4 = 1
    ex11 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st2 + st4 + st10 + st11 + st12
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_3()
                elif r == u:
                    mmn_3()
                else:
                    set_clue_3(r, u - r)
                    active.append(3)
        else:
            ex10 = 1
            ex12 = 1
            msn_3()
def clue_4():
    global ex3
    global ex5
    global ex11
    global ex12
    global ex13
    ex5 = 1
    ex3 = 1
    ex12 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st3 + st5 + st11 + st12 + st13
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_4()
                elif r == u:
                    mmn_4()
                else:
                    set_clue_4(r, u - r)
                    active.append(4)
        else:
            ex11 = 1
            ex13 = 1
            msn_4()
def clue_5():
    global ex4
    global ex6
    global ex12
    global ex13
    global ex14
    ex6 = 1
    ex13 = 1
    ex4 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st4 + st6 + st12 + st13 + st14
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_5()
                elif r == u:
                    mmn_5()
                else:
                    set_clue_5(r, u - r)
                    active.append(5)
        else:
            ex12 = 1
            ex14 = 1
            msn_5()
def clue_6():
    global ex5
    global ex7
    global ex13
    global ex14
    global ex15
    ex7 = 1
    ex14 = 1
    ex5 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st5 + st7 + st13 + st14 + st15
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_6()
                elif r == u:
                    mmn_6()
                else:
                    set_clue_6(r, u - r)
                    active.append(6)
        else:
            ex13 = 1
            ex15 = 1
            msn_6()
def clue_8():
    global ex0
    global ex1
    global ex9
    global ex16
    global ex17
    ex0 = 1
    ex9 = 1
    ex16 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st0 + st1 + st9 + st16 + st17
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_8()
                elif r == u:
                    mmn_8()
                else:
                    set_clue_8(r, u - r)
                    active.append(8)
        else:
            ex1 = 1
            ex17 = 1
            msn_8()
def clue_9():
    global ex0
    global ex1
    global ex2
    global ex8
    global ex10
    global ex16
    global ex17
    global ex18
    ex1 = 1
    ex8 = 1
    ex10 = 1
    ex17 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st0 + st1 + st2 + st8 + st10 + st16 + st17 + st18
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_9()
                elif r == u:
                    mmn_9()
                else:
                    set_clue_9(r, u - r)
                    active.append(9)
        else:
            ex0 = 1
            ex2 = 1
            ex16 = 1
            ex18 = 1
            msn_9()
def clue_10():
    global ex1
    global ex2
    global ex3
    global ex9
    global ex11
    global ex17
    global ex18
    global ex19
    ex2 = 1
    ex9 = 1
    ex11 = 1
    ex18 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st1 + st2 + st3 + st9 + st11 + st17 + st18 + st19
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_10()
                elif r == u:
                    mmn_10()
                else:
                    set_clue_10(r, u - r)
                    active.append(10)
        else:
            ex1 = 1
            ex3 = 1
            ex17 = 1
            ex19 = 1
            msn_10()
def clue_11():
    global ex2
    global ex3
    global ex4
    global ex10
    global ex12
    global ex18
    global ex19
    global ex20
    ex3 = 1
    ex10 = 1
    ex12 = 1
    ex19 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st2 + st3 + st4 + st10 + st12 + st18 + st19 + st20
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_11()
                elif r == u:
                    mmn_11()
                else:
                    set_clue_11(r, u - r)
                    active.append(11)
        else:
            ex2 = 1
            ex4 = 1
            ex18 = 1
            ex20 = 1
            msn_11()
def clue_12():
    global ex3
    global ex4
    global ex5
    global ex11
    global ex13
    global ex19
    global ex20
    global ex21
    ex13 = 1
    ex4 = 1
    ex11 = 1
    ex20 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st3 + st4 + st5 + st11 + st13 + st19 + st20 + st21
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_12()
                elif r == u:
                    mmn_12()
                else:
                    set_clue_12(r, u - r)
                    active.append(12)
        else:
            ex3 = 1
            ex5 = 1
            ex19 = 1
            ex21 = 1
            msn_12()
def clue_13():
    global ex4
    global ex5
    global ex6
    global ex12
    global ex14
    global ex20
    global ex21
    global ex22
    ex14 = 1
    ex5 = 1
    ex21 = 1
    ex12 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st4 + st5 + st6 + st12 + st14 + st20 + st21 + st22
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_13()
                elif r == u:
                    mmn_13()
                else:
                    set_clue_13(r, u - r)
                    active.append(13)
        else:
            ex4 = 1
            ex6 = 1
            ex20 = 1
            ex22 = 1
            msn_13()
def clue_14():
    global ex5
    global ex6
    global ex7
    global ex13
    global ex15
    global ex21
    global ex22
    global ex23
    ex15 = 1
    ex6 = 1
    ex22 = 1
    ex13 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st5 + st6 + st7 + st13 + st15 + st21 + st22 + st23
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_14()
                elif r == u:
                    mmn_14()
                else:
                    set_clue_14(r, u - r)
                    active.append(14)
        else:
            ex5 = 1
            ex7 = 1
            ex21 = 1
            ex23 = 1
            msn_14()
def clue_15():
    global ex6
    global ex7
    global ex14
    global ex22
    global ex23
    ex7 = 1
    ex23 = 1
    ex14 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st6 + st7 + st14 + st22 + st23
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_15()
                elif r == u:
                    mmn_15()
                else:
                    set_clue_15(r, u - r)
                    active.append(15)
        else:
            ex6 = 1
            ex22 = 1
            msn_15()
def clue_16():
    global ex8
    global ex9
    global ex17
    global ex24
    global ex25
    ex8 = 1
    ex17 = 1
    ex24 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st8 + st9 + st17 + st24 + st25
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_16()
                elif r == u:
                    mmn_16()
                else:
                    set_clue_16(r, u - r)
                    active.append(16)
        else:
            ex9 = 1
            ex25 = 1
            msn_16()
def clue_17():
    global ex8
    global ex9
    global ex10
    global ex16
    global ex18
    global ex24
    global ex25
    global ex26
    ex9 = 1
    ex16 = 1
    ex18 = 1
    ex25 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st8 + st9 + st10 + st16 + st18 + st24 + st25 + st26
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_17()
                elif r == u:
                    mmn_17()
                else:
                    set_clue_17(r, u - r)
                    active.append(17)
        else:
            ex8 = 1
            ex10 = 1
            ex24 = 1
            ex26 = 1
            msn_17()
def clue_18():
    global ex9
    global ex10
    global ex11
    global ex17
    global ex19
    global ex25
    global ex26
    global ex27
    ex10 = 1
    ex17 = 1
    ex19 = 1
    ex26 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st9 + st10 + st11 + st17 + st19 + st25 + st26 + st27
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_18()
                elif r == u:
                    mmn_18()
                else:
                    set_clue_18(r, u - r)
                    active.append(18)
        else:
            ex9 = 1
            ex11 = 1
            ex25 = 1
            ex27 = 1
            msn_18()
def clue_19():
    global ex10
    global ex11
    global ex12
    global ex18
    global ex20
    global ex26
    global ex27
    global ex28
    ex11 = 1
    ex18 = 1
    ex20 = 1
    ex27 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st10 + st11 + st12 + st18 + st20 + st26 + st27 + st28
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_19()
                elif r == u:
                    mmn_19()
                else:
                    set_clue_19(r, u - r)
                    active.append(19)
        else:
            ex10 = 1
            ex12 = 1
            ex26 = 1
            ex28 = 1
            msn_19()
def clue_20():
    global ex11
    global ex12
    global ex13
    global ex19
    global ex21
    global ex27
    global ex28
    global ex29
    ex21 = 1
    ex12 = 1
    ex19 = 1
    ex28 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st11 + st12 + st13 + st19 + st21 + st27 + st28 + st29
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_20()
                elif r == u:
                    mmn_20()
                else:
                    set_clue_20(r, u - r)
                    active.append(20)
        else:
            ex11 = 1
            ex13 = 1
            ex27 = 1
            ex29 = 1
            msn_20()
def clue_21():
    global ex12
    global ex13
    global ex14
    global ex20
    global ex22
    global ex28
    global ex29
    global ex30
    ex22 = 1
    ex13 = 1
    ex29 = 1
    ex20 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st12 + st13 + st14 + st20 + st22 + st28 + st29 + st30
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_21()
                elif r == u:
                    mmn_21()
                else:
                    set_clue_21(r, u - r)
                    active.append(21)
        else:
            ex12 = 1
            ex14 = 1
            ex28 = 1
            ex30 = 1
            msn_21()
def clue_22():
    global ex13
    global ex14
    global ex15
    global ex21
    global ex23
    global ex29
    global ex30
    global ex31
    ex23 = 1
    ex14 = 1
    ex30 = 1
    ex21 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st13 + st14 + st15 + st21 + st23 + st29 + st30 + st31
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_22()
                elif r == u:
                    mmn_22()
                else:
                    set_clue_22(r, u - r)
                    active.append(22)
        else:
            ex13 = 1
            ex15 = 1
            ex29 = 1
            ex31 = 1
            msn_22()
def clue_23():
    global ex14
    global ex15
    global ex22
    global ex30
    global ex31
    ex15 = 1
    ex31 = 1
    ex22 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st14 + st15 + st22 + st30 + st31
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_23()
                elif r == u:
                    mmn_23()
                else:
                    set_clue_23(r, u - r)
                    active.append(23)
        else:
            ex14 = 1
            ex30 = 1
            msn_23()
def clue_24():
    global ex16
    global ex17
    global ex25
    global ex32
    global ex33
    ex16 = 1
    ex32 = 1
    ex25 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st16 + st17 + st25 + st32 + st33
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_24()
                elif r == u:
                    mmn_24()
                else:
                    set_clue_24(r, u - r)
                    active.append(24)
        else:
            ex17 = 1
            ex33 = 1
            msn_24()
def clue_25():
    global ex16
    global ex17
    global ex18
    global ex24
    global ex26
    global ex32
    global ex33
    global ex34
    ex17 = 1
    ex24 = 1
    ex33 = 1
    ex26 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st16 + st17 + st18 + st24 + st26 + st32 + st33 + st34
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_25()
                elif r == u:
                    mmn_25()
                else:
                    set_clue_25(r, u - r)
                    active.append(25)
        else:
            ex16 = 1
            ex18 = 1
            ex32 = 1
            ex34 = 1
            msn_25()
def clue_26():
    global ex17
    global ex18
    global ex19
    global ex25
    global ex27
    global ex33
    global ex34
    global ex35
    ex18 = 1
    ex25 = 1
    ex34 = 1
    ex27 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st17 + st18 + st19 + st25 + st27 + st33 + st34 + st35
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_26()
                elif r == u:
                    mmn_26()
                else:
                    set_clue_26(r, u - r)
                    active.append(26)
        else:
            ex17 = 1
            ex19 = 1
            ex33 = 1
            ex35 = 1
            msn_26()
def clue_27():
    global ex18
    global ex19
    global ex20
    global ex26
    global ex28
    global ex34
    global ex35
    global ex36
    ex19 = 1
    ex26 = 1
    ex35 = 1
    ex28 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st18 + st19 + st20 + st26 + st28 + st34 + st35 + st36
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_27()
                elif r == u:
                    mmn_27()
                else:
                    set_clue_27(r, u - r)
                    active.append(27)
        else:
            ex18 = 1
            ex20 = 1
            ex34 = 1
            ex36 = 1
            msn_27()
def clue_28():
    global ex19
    global ex20
    global ex21
    global ex27
    global ex29
    global ex35
    global ex36
    global ex37
    ex29 = 1
    ex20 = 1
    ex36 = 1
    ex27 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st19 + st20 + st21 + st27 + st29 + st35 + st36 + st37
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_28()
                elif r == u:
                    mmn_28()
                else:
                    set_clue_28(r, u - r)
                    active.append(28)
        else:
            ex19 = 1
            ex21 = 1
            ex35 = 1
            ex37 = 1
            msn_28()
def clue_29():
    global ex20
    global ex21
    global ex22
    global ex28
    global ex30
    global ex36
    global ex37
    global ex38
    ex30 = 1
    ex21 = 1
    ex37 = 1
    ex28 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st20 + st21 + st22 + st28 + st30 + st36 + st37 + st38
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_29()
                elif r == u:
                    mmn_29()
                else:
                    set_clue_29(r, u - r)
                    active.append(29)
        else:
            ex20 = 1
            ex22 = 1
            ex36 = 1
            ex38 = 1
            msn_29()
def clue_30():
    global ex21
    global ex22
    global ex23
    global ex29
    global ex31
    global ex37
    global ex38
    global ex39
    ex31 = 1
    ex22 = 1
    ex38 = 1
    ex29 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st21 + st22 + st23 + st29 + st31 + st37 + st38 + st39
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_30()
                elif r == u:
                    mmn_30()
                else:
                    set_clue_30(r, u - r)
                    active.append(30)
        else:
            ex21 = 1
            ex23 = 1
            ex37 = 1
            ex39 = 1
            msn_30()
def clue_31():
    global ex22
    global ex23
    global ex30
    global ex38
    global ex39
    ex23 = 1
    ex39 = 1
    ex30 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st22 + st23 + st30 + st38 + st39
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_31()
                elif r == u:
                    mmn_31()
                else:
                    set_clue_31(r, u - r)
                    active.append(31)
        else:
            ex22 = 1
            ex38 = 1
            msn_31()
def clue_32():
    global ex24
    global ex25
    global ex33
    global ex40
    global ex41
    ex40 = 1
    ex24 = 1
    ex33 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st24 + st25 + st33 + st40 + st41
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_32()
                elif r == u:
                    mmn_32()
                else:
                    set_clue_32(r, u - r)
                    active.append(32)
        else:
            ex25 = 1
            ex41 = 1
            msn_32()
def clue_33():
    global ex24
    global ex25
    global ex26
    global ex32
    global ex34
    global ex40
    global ex41
    global ex42
    ex32 = 1
    ex41 = 1
    ex25 = 1
    ex34 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st24 + st25 + st26 + st32 + st34 + st40 + st41 + st42
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_33()
                elif r == u:
                    mmn_33()
                else:
                    set_clue_33(r, u - r)
                    active.append(33)
        else:
            ex24 = 1
            ex26 = 1
            ex40 = 1
            ex42 = 1
            msn_33()
def clue_34():
    global ex25
    global ex26
    global ex27
    global ex33
    global ex35
    global ex41
    global ex42
    global ex43
    ex33 = 1
    ex42 = 1
    ex26 = 1
    ex35 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st25 + st26 + st27 + st33 + st35 + st41 + st42 + st43
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_34()
                elif r == u:
                    mmn_34()
                else:
                    set_clue_34(r, u - r)
                    active.append(34)
        else:
            ex25 = 1
            ex27 = 1
            ex41 = 1
            ex43 = 1
            msn_34()
def clue_35():
    global ex26
    global ex27
    global ex28
    global ex34
    global ex36
    global ex42
    global ex43
    global ex44
    ex34 = 1
    ex43 = 1
    ex36 = 1
    ex27 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st26 + st27 + st28 + st34 + st36 + st42 + st43 + st44
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_35()
                elif r == u:
                    mmn_35()
                else:
                    set_clue_35(r, u - r)
                    active.append(35)
        else:
            ex26 = 1
            ex28 = 1
            ex42 = 1
            ex44 = 1
            msn_35()
def clue_36():
    global ex27
    global ex28
    global ex29
    global ex35
    global ex37
    global ex43
    global ex44
    global ex45
    ex44 = 1
    ex37 = 1
    ex35 = 1
    ex28 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st27 + st28 + st29 + st35 + st37 + st43 + st44 + st45
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_36()
                elif r == u:
                    mmn_36()
                else:
                    set_clue_36(r, u - r)
                    active.append(36)
        else:
            ex27 = 1
            ex29 = 1
            ex43 = 1
            ex45 = 1
            msn_36()
def clue_37():
    global ex28
    global ex29
    global ex30
    global ex36
    global ex38
    global ex44
    global ex45
    global ex46
    ex45 = 1
    ex38 = 1
    ex29 = 1
    ex36 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st28 + st29 + st30 + st36 + st38 + st44 + st45 + st46
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_37()
                elif r == u:
                    mmn_37()
                else:
                    set_clue_37(r, u - r)
                    active.append(37)
        else:
            ex28 = 1
            ex30 = 1
            ex44 = 1
            ex46 = 1
            msn_37()
def clue_38():
    global ex29
    global ex30
    global ex31
    global ex37
    global ex39
    global ex45
    global ex46
    global ex47
    ex46 = 1
    ex39 = 1
    ex30 = 1
    ex37 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st29 + st30 + st31 + st37 + st39 + st45 + st46 + st47
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_38()
                elif r == u:
                    mmn_38()
                else:
                    set_clue_38(r, u - r)
                    active.append(38)
        else:
            ex29 = 1
            ex31 = 1
            ex45 = 1
            ex47 = 1
            msn_38()
def clue_39():
    global ex30
    global ex31
    global ex38
    global ex46
    global ex47
    ex47 = 1
    ex31 = 1
    ex38 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st30 + st31 + st38 + st46 + st47
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_39()
                elif r == u:
                    mmn_39()
                else:
                    set_clue_39(r, u - r)
                    active.append(39)
        else:
            ex30 = 1
            ex46 = 1
            msn_39()
def clue_40():
    global ex32
    global ex33
    global ex41
    global ex48
    global ex49
    ex48 = 1
    ex32 = 1
    ex41 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st32 + st33 + st41 + st48 + st49
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_40()
                elif r == u:
                    mmn_40()
                else:
                    set_clue_40(r, u - r)
                    active.append(40)
        else:
            ex33 = 1
            ex49 = 1
            msn_40()
def clue_41():
    global ex32
    global ex33
    global ex34
    global ex40
    global ex42
    global ex48
    global ex49
    global ex50
    ex40 = 1
    ex49 = 1
    ex33 = 1
    ex42 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st32 + st33 + st34 + st40 + st42 + st48 + st49 + st50
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_41()
                elif r == u:
                    mmn_41()
                else:
                    set_clue_41(r, u - r)
                    active.append(41)
        else:
            ex32 = 1
            ex34 = 1
            ex48 = 1
            ex50 = 1
            msn_41()
def clue_42():
    global ex33
    global ex34
    global ex35
    global ex41
    global ex43
    global ex49
    global ex50
    global ex51
    ex41 = 1
    ex50 = 1
    ex34 = 1
    ex43 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st33 + st34 + st35 + st41 + st43 + st49 + st50 + st51
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_42()
                elif r == u:
                    mmn_42()
                else:
                    set_clue_42(r, u - r)
                    active.append(42)
        else:
            ex33 = 1
            ex35 = 1
            ex49 = 1
            ex51 = 1
            msn_42()
def clue_43():
    global ex34
    global ex35
    global ex36
    global ex42
    global ex44
    global ex50
    global ex51
    global ex52
    ex42 = 1
    ex51 = 1
    ex44 = 1
    ex35 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st34 + st35 + st36 + st42 + st44 + st50 + st51 + st52
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_43()
                elif r == u:
                    mmn_43()
                else:
                    set_clue_43(r, u - r)
                    active.append(43)
        else:
            ex34 = 1
            ex36 = 1
            ex50 = 1
            ex52 = 1
            msn_43()
def clue_44():
    global ex35
    global ex36
    global ex37
    global ex43
    global ex45
    global ex51
    global ex52
    global ex53
    ex52 = 1
    ex45 = 1
    ex43 = 1
    ex36 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st35 + st36 + st37 + st43 + st45 + st51 + st52 + st53
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_44()
                elif r == u:
                    mmn_44()
                else:
                    set_clue_44(r, u - r)
                    active.append(44)
        else:
            ex35 = 1
            ex37 = 1
            ex51 = 1
            ex53 = 1
            msn_44()
def clue_45():
    global ex36
    global ex37
    global ex38
    global ex44
    global ex46
    global ex52
    global ex53
    global ex54
    ex53 = 1
    ex46 = 1
    ex44 = 1
    ex37 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st36 + st37 + st38 + st44 + st46 + st52 + st53 + st54
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_45()
                elif r == u:
                    mmn_45()
                else:
                    set_clue_45(r, u - r)
                    active.append(45)
        else:
            ex36 = 1
            ex38 = 1
            ex52 = 1
            ex54 = 1
            msn_45()
def clue_46():
    global ex37
    global ex38
    global ex39
    global ex45
    global ex47
    global ex53
    global ex54
    global ex55
    ex54 = 1
    ex47 = 1
    ex45 = 1
    ex38 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st37 + st38 + st39 + st45 + st47 + st53 + st54 + st55
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_46()
                elif r == u:
                    mmn_46()
                else:
                    set_clue_46(r, u - r)
                    active.append(46)
        else:
            ex37 = 1
            ex39 = 1
            ex53 = 1
            ex55 = 1
            msn_46()
def clue_47():
    global ex38
    global ex39
    global ex46
    global ex54
    global ex55
    ex55 = 1
    ex46 = 1
    ex39 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st38 + st39 + st46 + st54 + st55
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_47()
                elif r == u:
                    mmn_47()
                else:
                    set_clue_47(r, u - r)
                    active.append(47)
        else:
            ex38 = 1
            ex54 = 1
            msn_47()
def clue_48():
    global ex40
    global ex41
    global ex49
    global ex56
    global ex57
    ex56 = 1
    ex40 = 1
    ex49 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st40 + st41 + st49 + st56 + st57
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_48()
                elif r == u:
                    mmn_48()
                else:
                    set_clue_48(r, u - r)
                    active.append(48)
        else:
            ex41 = 1
            ex57 = 1
            msn_48()
def clue_49():
    global ex40
    global ex41
    global ex42
    global ex48
    global ex50
    global ex56
    global ex57
    global ex58
    ex48 = 1
    ex57 = 1
    ex41 = 1
    ex50 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st40 + st41 + st42 + st48 + st50 + st56 + st57 + st58
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_49()
                elif r == u:
                    mmn_49()
                else:
                    set_clue_49(r, u - r)
                    active.append(49)
        else:
            ex40 = 1
            ex42 = 1
            ex56 = 1
            ex58 = 1
            msn_49()
def clue_50():
    global ex41
    global ex42
    global ex43
    global ex49
    global ex51
    global ex57
    global ex58
    global ex59
    ex49 = 1
    ex58 = 1
    ex42 = 1
    ex51 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st41 + st42 + st43 + st49 + st51 + st57 + st58 + st59
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_50()
                elif r == u:
                    mmn_50()
                else:
                    set_clue_50(r, u - r)
                    active.append(50)
        else:
            ex41 = 1
            ex43 = 1
            ex57 = 1
            ex59 = 1
            msn_50()
def clue_51():
    global ex42
    global ex43
    global ex44
    global ex50
    global ex52
    global ex58
    global ex59
    global ex60
    ex50 = 1
    ex59 = 1
    ex52 = 1
    ex43 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st42 + st43 + st44 + st50 + st52 + st58 + st59 + st60
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_51()
                elif r == u:
                    mmn_51()
                else:
                    set_clue_51(r, u - r)
                    active.append(51)
        else:
            ex42 = 1
            ex44 = 1
            ex58 = 1
            ex60 = 1
            msn_51()
def clue_52():
    global ex43
    global ex44
    global ex45
    global ex51
    global ex53
    global ex59
    global ex60
    global ex61
    ex60 = 1
    ex53 = 1
    ex51 = 1
    ex44 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st43 + st44 + st45 + st51 + st53 + st59 + st60 + st61
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_52()
                elif r == u:
                    mmn_52()
                else:
                    set_clue_52(r, u - r)
                    active.append(52)
        else:
            ex43 = 1
            ex45 = 1
            ex59 = 1
            ex61 = 1
            msn_52()
def clue_53():
    global ex44
    global ex45
    global ex46
    global ex52
    global ex54
    global ex60
    global ex61
    global ex62
    ex61 = 1
    ex54 = 1
    ex52 = 1
    ex45 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st44 + st45 + st46 + st52 + st54 + st60 + st61 + st62
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_53()
                elif r == u:
                    mmn_53()
                else:
                    set_clue_53(r, u - r)
                    active.append(53)
        else:
            ex44 = 1
            ex46 = 1
            ex60 = 1
            ex62 = 1
            msn_53()
def clue_54():
    global ex45
    global ex46
    global ex47
    global ex53
    global ex55
    global ex61
    global ex62
    global ex63
    ex62 = 1
    ex55 = 1
    ex53 = 1
    ex46 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st45 + st46 + st47 + st53 + st55 + st61 + st62 + st63
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_54()
                elif r == u:
                    mmn_54()
                else:
                    set_clue_54(r, u - r)
                    active.append(54)
        else:
            ex45 = 1
            ex47 = 1
            ex61 = 1
            ex63 = 1
            msn_54()
def clue_55():
    global ex46
    global ex47
    global ex54
    global ex62
    global ex63
    ex63 = 1
    ex54 = 1
    ex47 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st46 + st47 + st54 + st62 + st63
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_55()
                elif r == u:
                    mmn_55()
                else:
                    set_clue_55(r, u - r)
                    active.append(55)
        else:
            ex46 = 1
            ex62 = 1
            msn_55()
def clue_57():
    global ex48
    global ex49
    global ex50
    global ex56
    global ex58
    ex56 = 1
    ex49 = 1
    ex58 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st48 + st49 + st50 + st56 + st58
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_57()
                elif r == u:
                    mmn_57()
                else:
                    set_clue_57(r, u - r)
                    active.append(57)
        else:
            ex48 = 1
            ex50 = 1
            msn_57()
def clue_58():
    global ex49
    global ex50
    global ex51
    global ex57
    global ex59
    ex57 = 1
    ex50 = 1
    ex59 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st49 + st50 + st51 + st57 + st59
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_58()
                elif r == u:
                    mmn_58()
                else:
                    set_clue_58(r, u - r)
                    active.append(58)
        else:
            ex49 = 1
            ex51 = 1
            msn_58()
def clue_59():
    global ex50
    global ex51
    global ex52
    global ex58
    global ex60
    ex58 = 1
    ex60 = 1
    ex51 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st50 + st51 + st52 + st58 + st60
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_59()
                elif r == u:
                    mmn_59()
                else:
                    set_clue_59(r, u - r)
                    active.append(59)
        else:
            ex50 = 1
            ex52 = 1
            msn_59()
def clue_60():
    global ex51
    global ex52
    global ex53
    global ex59
    global ex61
    ex61 = 1
    ex59 = 1
    ex52 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st51 + st52 + st53 + st59 + st61
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_60()
                elif r == u:
                    mmn_60()
                else:
                    set_clue_60(r, u - r)
                    active.append(60)
        else:
            ex51 = 1
            ex53 = 1
            msn_60()
def clue_61():
    global ex52
    global ex53
    global ex54
    global ex60
    global ex62
    ex62 = 1
    ex60 = 1
    ex53 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st52 + st53 + st54 + st60 + st62
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_61()
                elif r == u:
                    mmn_61()
                else:
                    set_clue_61(r, u - r)
                    active.append(61)
        else:
            ex52 = 1
            ex54 = 1
            msn_61()
def clue_62():
    global ex53
    global ex54
    global ex55
    global ex61
    global ex63
    ex63 = 1
    ex61 = 1
    ex54 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st53 + st54 + st55 + st61 + st63
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_62()
                elif r == u:
                    mmn_62()
                else:
                    set_clue_62(r, u - r)
                    active.append(62)
        else:
            ex53 = 1
            ex55 = 1
            msn_62()

def dec_rem8():
    global rem_safe
    rem_safe, _ = rem_safe
    rem_safe, _ = rem_safe
    rem_safe, _ = rem_safe
    rem_safe, _ = rem_safe
    rem_safe, _ = rem_safe
    rem_safe, _ = rem_safe
    rem_safe, _ = rem_safe
    rem_safe, _ = rem_safe

def op_9():
    dig()
    ms_9()
    clr_9()
    msn_9()
    clr_1()
    clr_0()
    clr_8()
    clr_16()
    clr_17()
    clr_18()
    clr_10()
    dec_rem8()
    move(South)
    dig()
    move(West)
    dig()
    move(North)
    dig()
    move(North)
    dig()
    clue_16()
    move(East)
    dig()
    clue_17()
    move(East)
    dig()
    clue_18()
    move(South)
    dig()
    clue_10()
    move(South)
    step_2()
def op_10():
    dig()
    ms_10()
    clr_10()
    msn_10()
    clr_2()
    clr_1()
    clr_9()
    clr_17()
    clr_18()
    clr_19()
    clr_11()
    dec_rem8()
    move(South)
    dig()
    move(West)
    dig()
    clue_1()
    move(North)
    dig()
    clue_9()
    move(North)
    dig()
    clue_17()
    move(East)
    dig()
    clue_18()
    move(East)
    dig()
    clue_19()
    move(South)
    dig()
    clue_11()
    move(South)
    step_3()
def op_11():
    dig()
    ms_11()
    clr_11()
    msn_11()
    clr_3()
    clr_2()
    clr_10()
    clr_18()
    clr_19()
    clr_20()
    clr_12()
    dec_rem8()
    move(South)
    dig()
    move(West)
    dig()
    clue_2()
    move(North)
    dig()
    clue_10()
    move(North)
    dig()
    clue_18()
    move(East)
    dig()
    clue_19()
    move(East)
    dig()
    clue_20()
    move(South)
    dig()
    clue_12()
    move(South)
    step_4()
def op_12():
    dig()
    ms_12()
    clr_12()
    msn_12()
    clr_13()
    clr_5()
    clr_4()
    clr_3()
    clr_11()
    clr_19()
    clr_20()
    dec_rem8()
    move(East)
    dig()
    clue_13()
    move(South)
    dig()
    clue_5()
    move(West)
    dig()
    move(West)
    dig()
    clue_3()
    move(North)
    dig()
    clue_11()
    move(North)
    dig()
    clue_19()
    move(East)
    dig()
    clue_20()
    move(East)
    step_21()
def op_13():
    dig()
    ms_13()
    clr_13()
    msn_13()
    clr_14()
    clr_6()
    clr_5()
    clr_4()
    clr_12()
    clr_20()
    clr_21()
    dec_rem8()
    move(East)
    dig()
    clue_14()
    move(South)
    dig()
    clue_6()
    move(West)
    dig()
    move(West)
    dig()
    clue_4()
    move(North)
    dig()
    clue_12()
    move(North)
    dig()
    clue_20()
    move(East)
    dig()
    clue_21()
    move(East)
    step_22()
def op_14():
    dig()
    ms_14()
    clr_14()
    msn_14()
    clr_15()
    clr_7()
    clr_6()
    clr_5()
    clr_13()
    clr_21()
    clr_22()
    dec_rem8()
    move(East)
    dig()
    move(South)
    dig()
    move(West)
    dig()
    move(West)
    dig()
    clue_5()
    move(North)
    dig()
    clue_13()
    move(North)
    dig()
    clue_21()
    move(East)
    dig()
    clue_22()
    move(East)
    step_23()
def op_17():
    dig()
    ms_17()
    clr_17()
    msn_17()
    clr_9()
    clr_8()
    clr_16()
    clr_24()
    clr_25()
    clr_26()
    clr_18()
    dec_rem8()
    move(South)
    dig()
    clue_9()
    move(West)
    dig()
    clue_8()
    move(North)
    dig()
    move(North)
    dig()
    clue_24()
    move(East)
    dig()
    clue_25()
    move(East)
    dig()
    clue_26()
    move(South)
    dig()
    clue_18()
    move(South)
    step_10()
def op_18():
    dig()
    ms_18()
    clr_18()
    msn_18()
    clr_10()
    clr_9()
    clr_17()
    clr_25()
    clr_26()
    clr_27()
    clr_19()
    dec_rem8()
    move(South)
    dig()
    clue_10()
    move(West)
    dig()
    clue_9()
    move(North)
    dig()
    clue_17()
    move(North)
    dig()
    clue_25()
    move(East)
    dig()
    clue_26()
    move(East)
    dig()
    clue_27()
    move(South)
    dig()
    clue_19()
    move(South)
    step_11()
def op_19():
    dig()
    ms_19()
    clr_19()
    msn_19()
    clr_11()
    clr_10()
    clr_18()
    clr_26()
    clr_27()
    clr_28()
    clr_20()
    dec_rem8()
    move(South)
    dig()
    clue_11()
    move(West)
    dig()
    clue_10()
    move(North)
    dig()
    clue_18()
    move(North)
    dig()
    clue_26()
    move(East)
    dig()
    clue_27()
    move(East)
    dig()
    clue_28()
    move(South)
    dig()
    clue_20()
    move(South)
    step_12()
def op_20():
    dig()
    ms_20()
    clr_20()
    msn_20()
    clr_21()
    clr_13()
    clr_12()
    clr_11()
    clr_19()
    clr_27()
    clr_28()
    dec_rem8()
    move(East)
    dig()
    clue_21()
    move(South)
    dig()
    clue_13()
    move(West)
    dig()
    clue_12()
    move(West)
    dig()
    clue_11()
    move(North)
    dig()
    clue_19()
    move(North)
    dig()
    clue_27()
    move(East)
    dig()
    clue_28()
    move(East)
    step_29()
def op_21():
    dig()
    ms_21()
    clr_21()
    msn_21()
    clr_22()
    clr_14()
    clr_13()
    clr_12()
    clr_20()
    clr_28()
    clr_29()
    dec_rem8()
    move(East)
    dig()
    clue_22()
    move(South)
    dig()
    clue_14()
    move(West)
    dig()
    clue_13()
    move(West)
    dig()
    clue_12()
    move(North)
    dig()
    clue_20()
    move(North)
    dig()
    clue_28()
    move(East)
    dig()
    clue_29()
    move(East)
    step_30()
def op_22():
    dig()
    ms_22()
    clr_22()
    msn_22()
    clr_23()
    clr_15()
    clr_14()
    clr_13()
    clr_21()
    clr_29()
    clr_30()
    dec_rem8()
    move(East)
    dig()
    move(South)
    dig()
    clue_15()
    move(West)
    dig()
    clue_14()
    move(West)
    dig()
    clue_13()
    move(North)
    dig()
    clue_21()
    move(North)
    dig()
    clue_29()
    move(East)
    dig()
    clue_30()
    move(East)
    step_31()
def op_25():
    dig()
    ms_25()
    clr_25()
    msn_25()
    clr_17()
    clr_16()
    clr_24()
    clr_32()
    clr_33()
    clr_34()
    clr_26()
    dec_rem8()
    move(South)
    dig()
    clue_17()
    move(West)
    dig()
    clue_16()
    move(North)
    dig()
    move(North)
    dig()
    clue_32()
    move(East)
    dig()
    clue_33()
    move(East)
    dig()
    clue_34()
    move(South)
    dig()
    clue_26()
    move(South)
    step_18()
def op_26():
    dig()
    ms_26()
    clr_26()
    msn_26()
    clr_18()
    clr_17()
    clr_25()
    clr_33()
    clr_34()
    clr_35()
    clr_27()
    dec_rem8()
    move(South)
    dig()
    clue_18()
    move(West)
    dig()
    clue_17()
    move(North)
    dig()
    clue_25()
    move(North)
    dig()
    clue_33()
    move(East)
    dig()
    clue_34()
    move(East)
    dig()
    clue_35()
    move(South)
    dig()
    clue_27()
    move(South)
    step_19()
def op_27():
    dig()
    ms_27()
    clr_27()
    msn_27()
    clr_19()
    clr_18()
    clr_26()
    clr_34()
    clr_35()
    clr_36()
    clr_28()
    dec_rem8()
    move(South)
    dig()
    clue_19()
    move(West)
    dig()
    clue_18()
    move(North)
    dig()
    clue_26()
    move(North)
    dig()
    clue_34()
    move(East)
    dig()
    clue_35()
    move(East)
    dig()
    clue_36()
    move(South)
    dig()
    clue_28()
    move(South)
    step_20()
def op_28():
    dig()
    ms_28()
    clr_28()
    msn_28()
    clr_29()
    clr_21()
    clr_20()
    clr_19()
    clr_27()
    clr_35()
    clr_36()
    dec_rem8()
    move(East)
    dig()
    clue_29()
    move(South)
    dig()
    clue_21()
    move(West)
    dig()
    clue_20()
    move(West)
    dig()
    clue_19()
    move(North)
    dig()
    clue_27()
    move(North)
    dig()
    clue_35()
    move(East)
    dig()
    clue_36()
    move(East)
    step_37()
def op_29():
    dig()
    ms_29()
    clr_29()
    msn_29()
    clr_30()
    clr_22()
    clr_21()
    clr_20()
    clr_28()
    clr_36()
    clr_37()
    dec_rem8()
    move(East)
    dig()
    clue_30()
    move(South)
    dig()
    clue_22()
    move(West)
    dig()
    clue_21()
    move(West)
    dig()
    clue_20()
    move(North)
    dig()
    clue_28()
    move(North)
    dig()
    clue_36()
    move(East)
    dig()
    clue_37()
    move(East)
    step_38()
def op_30():
    dig()
    ms_30()
    clr_30()
    msn_30()
    clr_31()
    clr_23()
    clr_22()
    clr_21()
    clr_29()
    clr_37()
    clr_38()
    dec_rem8()
    move(East)
    dig()
    move(South)
    dig()
    clue_23()
    move(West)
    dig()
    clue_22()
    move(West)
    dig()
    clue_21()
    move(North)
    dig()
    clue_29()
    move(North)
    dig()
    clue_37()
    move(East)
    dig()
    clue_38()
    move(East)
    step_39()
def op_33():
    dig()
    ms_33()
    clr_33()
    msn_33()
    clr_32()
    clr_40()
    clr_41()
    clr_42()
    clr_34()
    clr_26()
    clr_25()
    dec_rem8()
    move(West)
    dig()
    move(North)
    dig()
    clue_40()
    move(East)
    dig()
    clue_41()
    move(East)
    dig()
    clue_42()
    move(South)
    dig()
    clue_34()
    move(South)
    dig()
    clue_26()
    move(West)
    dig()
    clue_25()
    move(West)
    step_24()
def op_34():
    dig()
    ms_34()
    clr_34()
    msn_34()
    clr_33()
    clr_41()
    clr_42()
    clr_43()
    clr_35()
    clr_27()
    clr_26()
    dec_rem8()
    move(West)
    dig()
    clue_33()
    move(North)
    dig()
    clue_41()
    move(East)
    dig()
    clue_42()
    move(East)
    dig()
    clue_43()
    move(South)
    dig()
    clue_35()
    move(South)
    dig()
    clue_27()
    move(West)
    dig()
    clue_26()
    move(West)
    step_25()
def op_35():
    dig()
    ms_35()
    clr_35()
    msn_35()
    clr_34()
    clr_42()
    clr_43()
    clr_44()
    clr_36()
    clr_28()
    clr_27()
    dec_rem8()
    move(West)
    dig()
    clue_34()
    move(North)
    dig()
    clue_42()
    move(East)
    dig()
    clue_43()
    move(East)
    dig()
    clue_44()
    move(South)
    dig()
    clue_36()
    move(South)
    dig()
    clue_28()
    move(West)
    dig()
    clue_27()
    move(West)
    step_26()
def op_36():
    dig()
    ms_36()
    clr_36()
    msn_36()
    clr_44()
    clr_45()
    clr_37()
    clr_29()
    clr_28()
    clr_27()
    clr_35()
    dec_rem8()
    move(North)
    dig()
    clue_44()
    move(East)
    dig()
    clue_45()
    move(South)
    dig()
    clue_37()
    move(South)
    dig()
    clue_29()
    move(West)
    dig()
    clue_28()
    move(West)
    dig()
    clue_27()
    move(North)
    dig()
    clue_35()
    move(North)
    step_43()
def op_37():
    dig()
    ms_37()
    clr_37()
    msn_37()
    clr_45()
    clr_46()
    clr_38()
    clr_30()
    clr_29()
    clr_28()
    clr_36()
    dec_rem8()
    move(North)
    dig()
    clue_45()
    move(East)
    dig()
    clue_46()
    move(South)
    dig()
    clue_38()
    move(South)
    dig()
    clue_30()
    move(West)
    dig()
    clue_29()
    move(West)
    dig()
    clue_28()
    move(North)
    dig()
    clue_36()
    move(North)
    step_44()
def op_38():
    dig()
    ms_38()
    clr_38()
    msn_38()
    clr_46()
    clr_47()
    clr_39()
    clr_31()
    clr_30()
    clr_29()
    clr_37()
    dec_rem8()
    move(North)
    dig()
    clue_46()
    move(East)
    dig()
    clue_47()
    move(South)
    dig()
    move(South)
    dig()
    clue_31()
    move(West)
    dig()
    clue_30()
    move(West)
    dig()
    clue_29()
    move(North)
    dig()
    clue_37()
    move(North)
    step_45()
def op_41():
    dig()
    ms_41()
    clr_41()
    msn_41()
    clr_40()
    clr_48()
    clr_49()
    clr_50()
    clr_42()
    clr_34()
    clr_33()
    dec_rem8()
    move(West)
    dig()
    move(North)
    dig()
    clue_48()
    move(East)
    dig()
    clue_49()
    move(East)
    dig()
    clue_50()
    move(South)
    dig()
    clue_42()
    move(South)
    dig()
    clue_34()
    move(West)
    dig()
    clue_33()
    move(West)
    step_32()
def op_42():
    dig()
    ms_42()
    clr_42()
    msn_42()
    clr_41()
    clr_49()
    clr_50()
    clr_51()
    clr_43()
    clr_35()
    clr_34()
    dec_rem8()
    move(West)
    dig()
    clue_41()
    move(North)
    dig()
    clue_49()
    move(East)
    dig()
    clue_50()
    move(East)
    dig()
    clue_51()
    move(South)
    dig()
    clue_43()
    move(South)
    dig()
    clue_35()
    move(West)
    dig()
    clue_34()
    move(West)
    step_33()
def op_43():
    dig()
    ms_43()
    clr_43()
    msn_43()
    clr_42()
    clr_50()
    clr_51()
    clr_52()
    clr_44()
    clr_36()
    clr_35()
    dec_rem8()
    move(West)
    dig()
    clue_42()
    move(North)
    dig()
    clue_50()
    move(East)
    dig()
    clue_51()
    move(East)
    dig()
    clue_52()
    move(South)
    dig()
    clue_44()
    move(South)
    dig()
    clue_36()
    move(West)
    dig()
    clue_35()
    move(West)
    step_34()
def op_44():
    dig()
    ms_44()
    clr_44()
    msn_44()
    clr_52()
    clr_53()
    clr_45()
    clr_37()
    clr_36()
    clr_35()
    clr_43()
    dec_rem8()
    move(North)
    dig()
    clue_52()
    move(East)
    dig()
    clue_53()
    move(South)
    dig()
    clue_45()
    move(South)
    dig()
    clue_37()
    move(West)
    dig()
    clue_36()
    move(West)
    dig()
    clue_35()
    move(North)
    dig()
    clue_43()
    move(North)
    step_51()
def op_45():
    dig()
    ms_45()
    clr_45()
    msn_45()
    clr_53()
    clr_54()
    clr_46()
    clr_38()
    clr_37()
    clr_36()
    clr_44()
    dec_rem8()
    move(North)
    dig()
    clue_53()
    move(East)
    dig()
    clue_54()
    move(South)
    dig()
    clue_46()
    move(South)
    dig()
    clue_38()
    move(West)
    dig()
    clue_37()
    move(West)
    dig()
    clue_36()
    move(North)
    dig()
    clue_44()
    move(North)
    step_52()
def op_46():
    dig()
    ms_46()
    clr_46()
    msn_46()
    clr_54()
    clr_55()
    clr_47()
    clr_39()
    clr_38()
    clr_37()
    clr_45()
    dec_rem8()
    move(North)
    dig()
    clue_54()
    move(East)
    dig()
    clue_55()
    move(South)
    dig()
    move(South)
    dig()
    clue_39()
    move(West)
    dig()
    clue_38()
    move(West)
    dig()
    clue_37()
    move(North)
    dig()
    clue_45()
    move(North)
    step_53()
def op_49():
    dig()
    ms_49()
    clr_49()
    msn_49()
    clr_48()
    clr_56()
    clr_57()
    clr_58()
    clr_50()
    clr_42()
    clr_41()
    dec_rem8()
    move(West)
    dig()
    move(North)
    dig()
    move(East)
    dig()
    move(East)
    dig()
    clue_58()
    move(South)
    dig()
    clue_50()
    move(South)
    dig()
    clue_42()
    move(West)
    dig()
    clue_41()
    move(West)
    step_40()
def op_50():
    dig()
    ms_50()
    clr_50()
    msn_50()
    clr_49()
    clr_57()
    clr_58()
    clr_59()
    clr_51()
    clr_43()
    clr_42()
    dec_rem8()
    move(West)
    dig()
    clue_49()
    move(North)
    dig()
    clue_57()
    move(East)
    dig()
    move(East)
    dig()
    clue_59()
    move(South)
    dig()
    clue_51()
    move(South)
    dig()
    clue_43()
    move(West)
    dig()
    clue_42()
    move(West)
    step_41()
def op_51():
    dig()
    ms_51()
    clr_51()
    msn_51()
    clr_50()
    clr_58()
    clr_59()
    clr_60()
    clr_52()
    clr_44()
    clr_43()
    dec_rem8()
    move(West)
    dig()
    clue_50()
    move(North)
    dig()
    clue_58()
    move(East)
    dig()
    move(East)
    dig()
    clue_60()
    move(South)
    dig()
    clue_52()
    move(South)
    dig()
    clue_44()
    move(West)
    dig()
    clue_43()
    move(West)
    step_42()
def op_52():
    dig()
    ms_52()
    clr_52()
    msn_52()
    clr_60()
    clr_61()
    clr_53()
    clr_45()
    clr_44()
    clr_43()
    clr_51()
    dec_rem8()
    move(North)
    dig()
    move(East)
    dig()
    clue_61()
    move(South)
    dig()
    clue_53()
    move(South)
    dig()
    clue_45()
    move(West)
    dig()
    clue_44()
    move(West)
    dig()
    clue_43()
    move(North)
    dig()
    clue_51()
    move(North)
    step_59()
def op_53():
    dig()
    ms_53()
    clr_53()
    msn_53()
    clr_61()
    clr_62()
    clr_54()
    clr_46()
    clr_45()
    clr_44()
    clr_52()
    dec_rem8()
    move(North)
    dig()
    move(East)
    dig()
    clue_62()
    move(South)
    dig()
    clue_54()
    move(South)
    dig()
    clue_46()
    move(West)
    dig()
    clue_45()
    move(West)
    dig()
    clue_44()
    move(North)
    dig()
    clue_52()
    move(North)
    step_60()
def op_54():
    dig()
    ms_54()
    clr_54()
    msn_54()
    clr_62()
    clr_63()
    clr_55()
    clr_47()
    clr_46()
    clr_45()
    clr_53()
    dec_rem8()
    move(North)
    dig()
    move(East)
    dig()
    move(South)
    dig()
    move(South)
    dig()
    clue_47()
    move(West)
    dig()
    clue_46()
    move(West)
    dig()
    clue_45()
    move(North)
    dig()
    clue_53()
    move(North)
    step_61()

def step_0():
    global sf0
    global av0
    global rs0
    global is0
    global rem_safe
    global ex1
    global ex8
    global ex9
    sf0 = 0
    av0 = 0
    rs0, is0 = rs0
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(0)
        return
    ex1 = 1
    ex8 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st1 + st8 + st9
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_0()
                elif r == u:
                    mmn_0()
                else:
                    set_clue_0(r, u - r)
                    active.append(0)
        else:
            ex9 = 1
            msn_0()
    bd = 9
    if sf1:
        bd = av2 + av9
        if not bd:
            move(East)
            step_1()
            return
        md = East
        nf = step_1
    if sf8:
        d = av9 + av16
        if d < bd:
            if not d:
                move(North)
                step_8()
                return
            bd = d
            md = North
            nf = step_8
    if sf56:
        if ex56:
            d = av48 + av57
            if d < bd:
                bd = d
                md = South
                nf = step_56
    if sf7:
        if ex7:
            if bd == 9:
                move(West)
                step_7()
                return
            if av15 + av6 < bd:
                move(West)
                step_7()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf63:
        if ex63:
            j2_0()
            step_63()
            return
    if sf57:
        if ex57:
            j2_1()
            step_57()
            return
    if sf15:
        if ex15:
            j2_2()
            step_15()
            return
    if sf9:
        if ex9:
            j2_3()
            step_9()
            return
    if sf48:
        if ex48:
            j2_4()
            step_48()
            return
    if sf6:
        if ex6:
            j2_5()
            step_6()
            return
    if sf2:
        if ex2:
            j2_6()
            step_2()
            return
    if sf16:
        if ex16:
            j2_7()
            step_16()
            return
    stop(0)
def step_1():
    global sf1
    global av1
    global rs0
    global is0
    global rem_safe
    sf1 = 0
    av1 = 0
    rs0, is0 = rs0
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(1)
        return
    clue_1()
    bd = 9
    if sf0:
        bd = av8
        if not bd:
            move(West)
            step_0()
            return
        md = West
        nf = step_0
    if sf2:
        d = av3 + av10
        if d < bd:
            if not d:
                move(East)
                step_2()
                return
            bd = d
            md = East
            nf = step_2
    if sf9:
        d = av8 + av10 + av17
        if d < bd:
            if not d:
                move(North)
                step_9()
                return
            bd = d
            md = North
            nf = step_9
    if sf57:
        if ex57:
            if bd == 9:
                move(South)
                step_57()
                return
            if av56 + av49 + av58 < bd:
                move(South)
                step_57()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf56:
        if ex56:
            j2_0()
            step_56()
            return
    if sf8:
        if ex8:
            j2_2()
            step_8()
            return
    if sf58:
        if ex58:
            j2_1()
            step_58()
            return
    if sf10:
        if ex10:
            j2_3()
            step_10()
            return
    if sf7:
        if ex7:
            j2_5()
            step_7()
            return
    if sf49:
        if ex49:
            j2_4()
            step_49()
            return
    if sf3:
        if ex3:
            j2_6()
            step_3()
            return
    if sf17:
        if ex17:
            j2_7()
            step_17()
            return
    stop(1)
def step_2():
    global sf2
    global av2
    global rs0
    global is0
    global rem_safe
    sf2 = 0
    av2 = 0
    rs0, is0 = rs0
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(2)
        return
    clue_2()
    bd = 9
    if sf1:
        bd = av0 + av9
        if not bd:
            move(West)
            step_1()
            return
        md = West
        nf = step_1
    if sf3:
        d = av4 + av11
        if d < bd:
            if not d:
                move(East)
                step_3()
                return
            bd = d
            md = East
            nf = step_3
    if sf10:
        d = av9 + av11 + av18
        if d < bd:
            if not d:
                move(North)
                step_10()
                return
            bd = d
            md = North
            nf = step_10
    if sf58:
        if ex58:
            if bd == 9:
                move(South)
                step_58()
                return
            if av57 + av50 + av59 < bd:
                move(South)
                step_58()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf57:
        if ex57:
            j2_0()
            step_57()
            return
    if sf9:
        if ex9:
            j2_2()
            step_9()
            return
    if sf59:
        if ex59:
            j2_1()
            step_59()
            return
    if sf11:
        if ex11:
            j2_3()
            step_11()
            return
    if sf0:
        if ex0:
            j2_5()
            step_0()
            return
    if sf50:
        if ex50:
            j2_4()
            step_50()
            return
    if sf4:
        if ex4:
            j2_6()
            step_4()
            return
    if sf18:
        if ex18:
            j2_7()
            step_18()
            return
    stop(2)
def step_3():
    global sf3
    global av3
    global rs0
    global is0
    global rem_safe
    sf3 = 0
    av3 = 0
    rs0, is0 = rs0
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(3)
        return
    clue_3()
    bd = 9
    if sf2:
        bd = av1 + av10
        if not bd:
            move(West)
            step_2()
            return
        md = West
        nf = step_2
    if sf4:
        d = av5 + av12
        if d < bd:
            if not d:
                move(East)
                step_4()
                return
            bd = d
            md = East
            nf = step_4
    if sf11:
        d = av10 + av12 + av19
        if d < bd:
            if not d:
                move(North)
                step_11()
                return
            bd = d
            md = North
            nf = step_11
    if sf59:
        if ex59:
            if bd == 9:
                move(South)
                step_59()
                return
            if av58 + av60 + av51 < bd:
                move(South)
                step_59()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf58:
        if ex58:
            j2_0()
            step_58()
            return
    if sf60:
        if ex60:
            j2_1()
            step_60()
            return
    if sf10:
        if ex10:
            j2_2()
            step_10()
            return
    if sf12:
        if ex12:
            j2_3()
            step_12()
            return
    if sf1:
        if ex1:
            j2_5()
            step_1()
            return
    if sf5:
        if ex5:
            j2_6()
            step_5()
            return
    if sf51:
        if ex51:
            j2_4()
            step_51()
            return
    if sf19:
        if ex19:
            j2_7()
            step_19()
            return
    stop(3)
def step_4():
    global sf4
    global av4
    global rs0
    global is0
    global rem_safe
    sf4 = 0
    av4 = 0
    rs0, is0 = rs0
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(4)
        return
    clue_4()
    bd = 9
    if sf5:
        bd = av6 + av13
        if not bd:
            move(East)
            step_5()
            return
        md = East
        nf = step_5
    if sf3:
        d = av2 + av11
        if d < bd:
            if not d:
                move(West)
                step_3()
                return
            bd = d
            md = West
            nf = step_3
    if sf12:
        d = av13 + av11 + av20
        if d < bd:
            if not d:
                move(North)
                step_12()
                return
            bd = d
            md = North
            nf = step_12
    if sf60:
        if ex60:
            if bd == 9:
                move(South)
                step_60()
                return
            if av61 + av59 + av52 < bd:
                move(South)
                step_60()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf61:
        if ex61:
            j2_1()
            step_61()
            return
    if sf59:
        if ex59:
            j2_0()
            step_59()
            return
    if sf13:
        if ex13:
            j2_3()
            step_13()
            return
    if sf11:
        if ex11:
            j2_2()
            step_11()
            return
    if sf6:
        if ex6:
            j2_6()
            step_6()
            return
    if sf2:
        if ex2:
            j2_5()
            step_2()
            return
    if sf52:
        if ex52:
            j2_4()
            step_52()
            return
    if sf20:
        if ex20:
            j2_7()
            step_20()
            return
    stop(4)
def step_5():
    global sf5
    global av5
    global rs0
    global is0
    global rem_safe
    sf5 = 0
    av5 = 0
    rs0, is0 = rs0
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(5)
        return
    clue_5()
    bd = 9
    if sf6:
        bd = av7 + av14
        if not bd:
            move(East)
            step_6()
            return
        md = East
        nf = step_6
    if sf13:
        d = av14 + av21 + av12
        if d < bd:
            if not d:
                move(North)
                step_13()
                return
            bd = d
            md = North
            nf = step_13
    if sf4:
        d = av3 + av12
        if d < bd:
            if not d:
                move(West)
                step_4()
                return
            bd = d
            md = West
            nf = step_4
    if sf61:
        if ex61:
            if bd == 9:
                move(South)
                step_61()
                return
            if av62 + av60 + av53 < bd:
                move(South)
                step_61()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf62:
        if ex62:
            j2_1()
            step_62()
            return
    if sf14:
        if ex14:
            j2_3()
            step_14()
            return
    if sf60:
        if ex60:
            j2_0()
            step_60()
            return
    if sf12:
        if ex12:
            j2_2()
            step_12()
            return
    if sf7:
        if ex7:
            j2_6()
            step_7()
            return
    if sf53:
        if ex53:
            j2_4()
            step_53()
            return
    if sf3:
        if ex3:
            j2_5()
            step_3()
            return
    if sf21:
        if ex21:
            j2_7()
            step_21()
            return
    stop(5)
def step_6():
    global sf6
    global av6
    global rs0
    global is0
    global rem_safe
    sf6 = 0
    av6 = 0
    rs0, is0 = rs0
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(6)
        return
    clue_6()
    bd = 9
    if sf7:
        bd = av15
        if not bd:
            move(East)
            step_7()
            return
        md = East
        nf = step_7
    if sf14:
        d = av15 + av22 + av13
        if d < bd:
            if not d:
                move(North)
                step_14()
                return
            bd = d
            md = North
            nf = step_14
    if sf5:
        d = av13 + av4
        if d < bd:
            if not d:
                move(West)
                step_5()
                return
            bd = d
            md = West
            nf = step_5
    if sf62:
        if ex62:
            if bd == 9:
                move(South)
                step_62()
                return
            if av63 + av61 + av54 < bd:
                move(South)
                step_62()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf63:
        if ex63:
            j2_1()
            step_63()
            return
    if sf15:
        if ex15:
            j2_3()
            step_15()
            return
    if sf61:
        if ex61:
            j2_0()
            step_61()
            return
    if sf13:
        if ex13:
            j2_2()
            step_13()
            return
    if sf0:
        if ex0:
            j2_6()
            step_0()
            return
    if sf54:
        if ex54:
            j2_4()
            step_54()
            return
    if sf22:
        if ex22:
            j2_7()
            step_22()
            return
    if sf4:
        if ex4:
            j2_5()
            step_4()
            return
    stop(6)
def step_7():
    global sf7
    global av7
    global rs0
    global is0
    global rem_safe
    global ex6
    global ex14
    global ex15
    sf7 = 0
    av7 = 0
    rs0, is0 = rs0
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(7)
        return
    ex15 = 1
    ex6 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st6 + st14 + st15
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_7()
                elif r == u:
                    mmn_7()
                else:
                    set_clue_7(r, u - r)
                    active.append(7)
        else:
            ex14 = 1
            msn_7()
    bd = 9
    if sf15:
        bd = av23 + av14
        if not bd:
            move(North)
            step_15()
            return
        md = North
        nf = step_15
    if sf6:
        d = av14 + av5
        if d < bd:
            if not d:
                move(West)
                step_6()
                return
            bd = d
            md = West
            nf = step_6
    if sf63:
        if ex63:
            d = av62 + av55
            if d < bd:
                bd = d
                md = South
                nf = step_63
    if sf0:
        if ex0:
            if bd == 9:
                move(East)
                step_0()
                return
            if av1 + av8 < bd:
                move(East)
                step_0()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf56:
        if ex56:
            j2_1()
            step_56()
            return
    if sf62:
        if ex62:
            j2_0()
            step_62()
            return
    if sf8:
        if ex8:
            j2_3()
            step_8()
            return
    if sf14:
        if ex14:
            j2_2()
            step_14()
            return
    if sf55:
        if ex55:
            j2_4()
            step_55()
            return
    if sf1:
        if ex1:
            j2_6()
            step_1()
            return
    if sf23:
        if ex23:
            j2_7()
            step_23()
            return
    if sf5:
        if ex5:
            j2_5()
            step_5()
            return
    stop(7)
def step_8():
    global sf8
    global av8
    global rs1
    global is1
    global rem_safe
    sf8 = 0
    av8 = 0
    rs1, is1 = rs1
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(8)
        return
    clue_8()
    bd = 9
    if sf0:
        bd = av1
        if not bd:
            move(South)
            step_0()
            return
        md = South
        nf = step_0
    if sf9:
        d = av1 + av10 + av17
        if d < bd:
            if not d:
                move(East)
                step_9()
                return
            bd = d
            md = East
            nf = step_9
    if sf16:
        d = av17 + av24
        if d < bd:
            if not d:
                move(North)
                step_16()
                return
            bd = d
            md = North
            nf = step_16
    if sf15:
        if ex15:
            if bd == 9:
                move(West)
                step_15()
                return
            if av7 + av23 + av14 < bd:
                move(West)
                step_15()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf7:
        if ex7:
            j2_0()
            step_7()
            return
    if sf1:
        if ex1:
            j2_1()
            step_1()
            return
    if sf23:
        if ex23:
            j2_2()
            step_23()
            return
    if sf17:
        if ex17:
            j2_3()
            step_17()
            return
    if sf56:
        if ex56:
            j2_4()
            step_56()
            return
    if sf14:
        if ex14:
            j2_5()
            step_14()
            return
    if sf10:
        if ex10:
            j2_6()
            step_10()
            return
    if sf24:
        if ex24:
            j2_7()
            step_24()
            return
    stop(8)
def step_9():
    global sf9
    global av9
    global rs1
    global is1
    global rem_safe
    sf9 = 0
    av9 = 0
    rs1, is1 = rs1
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(9)
        return
    clue_9()
    bd = 9
    if sf1:
        bd = av0 + av2
        if not bd:
            move(South)
            step_1()
            return
        md = South
        nf = step_1
    if sf8:
        d = av0 + av16
        if d < bd:
            if not d:
                move(West)
                step_8()
                return
            bd = d
            md = West
            nf = step_8
    if sf10:
        d = av2 + av11 + av18
        if d < bd:
            if not d:
                move(East)
                step_10()
                return
            bd = d
            md = East
            nf = step_10
    if sf17:
        if bd == 9:
            move(North)
            step_17()
            return
        if av16 + av18 + av25 < bd:
            move(North)
            step_17()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf0:
        if ex0:
            j2_0()
            step_0()
            return
    if sf2:
        if ex2:
            j2_1()
            step_2()
            return
    if sf16:
        if ex16:
            j2_2()
            step_16()
            return
    if sf18:
        if ex18:
            j2_3()
            step_18()
            return
    if sf57:
        if ex57:
            j2_4()
            step_57()
            return
    if sf15:
        if ex15:
            j2_5()
            step_15()
            return
    if sf11:
        if ex11:
            j2_6()
            step_11()
            return
    if sf25:
        if ex25:
            j2_7()
            step_25()
            return
    stop(9)
def step_10():
    global sf10
    global av10
    global rs1
    global is1
    global rem_safe
    sf10 = 0
    av10 = 0
    rs1, is1 = rs1
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(10)
        return
    clue_10()
    bd = 9
    if sf2:
        bd = av1 + av3
        if not bd:
            move(South)
            step_2()
            return
        md = South
        nf = step_2
    if sf9:
        d = av1 + av8 + av17
        if d < bd:
            if not d:
                move(West)
                step_9()
                return
            bd = d
            md = West
            nf = step_9
    if sf11:
        d = av3 + av12 + av19
        if d < bd:
            if not d:
                move(East)
                step_11()
                return
            bd = d
            md = East
            nf = step_11
    if sf18:
        if bd == 9:
            move(North)
            step_18()
            return
        if av17 + av19 + av26 < bd:
            move(North)
            step_18()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf1:
        if ex1:
            j2_0()
            step_1()
            return
    if sf3:
        if ex3:
            j2_1()
            step_3()
            return
    if sf17:
        if ex17:
            j2_2()
            step_17()
            return
    if sf19:
        if ex19:
            j2_3()
            step_19()
            return
    if sf8:
        if ex8:
            j2_5()
            step_8()
            return
    if sf58:
        if ex58:
            j2_4()
            step_58()
            return
    if sf12:
        if ex12:
            j2_6()
            step_12()
            return
    if sf26:
        if ex26:
            j2_7()
            step_26()
            return
    stop(10)
def step_11():
    global sf11
    global av11
    global rs1
    global is1
    global rem_safe
    sf11 = 0
    av11 = 0
    rs1, is1 = rs1
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(11)
        return
    clue_11()
    bd = 9
    if sf3:
        bd = av2 + av4
        if not bd:
            move(South)
            step_3()
            return
        md = South
        nf = step_3
    if sf10:
        d = av2 + av9 + av18
        if d < bd:
            if not d:
                move(West)
                step_10()
                return
            bd = d
            md = West
            nf = step_10
    if sf12:
        d = av13 + av4 + av20
        if d < bd:
            if not d:
                move(East)
                step_12()
                return
            bd = d
            md = East
            nf = step_12
    if sf19:
        if bd == 9:
            move(North)
            step_19()
            return
        if av18 + av20 + av27 < bd:
            move(North)
            step_19()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf2:
        if ex2:
            j2_0()
            step_2()
            return
    if sf4:
        if ex4:
            j2_1()
            step_4()
            return
    if sf18:
        if ex18:
            j2_2()
            step_18()
            return
    if sf20:
        if ex20:
            j2_3()
            step_20()
            return
    if sf9:
        if ex9:
            j2_5()
            step_9()
            return
    if sf59:
        if ex59:
            j2_4()
            step_59()
            return
    if sf13:
        if ex13:
            j2_6()
            step_13()
            return
    if sf27:
        if ex27:
            j2_7()
            step_27()
            return
    stop(11)
def step_12():
    global sf12
    global av12
    global rs1
    global is1
    global rem_safe
    sf12 = 0
    av12 = 0
    rs1, is1 = rs1
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(12)
        return
    clue_12()
    bd = 9
    if sf13:
        bd = av14 + av5 + av21
        if not bd:
            move(East)
            step_13()
            return
        md = East
        nf = step_13
    if sf4:
        d = av5 + av3
        if d < bd:
            if not d:
                move(South)
                step_4()
                return
            bd = d
            md = South
            nf = step_4
    if sf11:
        d = av3 + av10 + av19
        if d < bd:
            if not d:
                move(West)
                step_11()
                return
            bd = d
            md = West
            nf = step_11
    if sf20:
        if bd == 9:
            move(North)
            step_20()
            return
        if av21 + av19 + av28 < bd:
            move(North)
            step_20()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf5:
        if ex5:
            j2_1()
            step_5()
            return
    if sf3:
        if ex3:
            j2_0()
            step_3()
            return
    if sf21:
        if ex21:
            j2_3()
            step_21()
            return
    if sf19:
        if ex19:
            j2_2()
            step_19()
            return
    if sf14:
        if ex14:
            j2_6()
            step_14()
            return
    if sf60:
        if ex60:
            j2_4()
            step_60()
            return
    if sf10:
        if ex10:
            j2_5()
            step_10()
            return
    if sf28:
        if ex28:
            j2_7()
            step_28()
            return
    stop(12)
def step_13():
    global sf13
    global av13
    global rs1
    global is1
    global rem_safe
    sf13 = 0
    av13 = 0
    rs1, is1 = rs1
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(13)
        return
    clue_13()
    bd = 9
    if sf14:
        bd = av15 + av6 + av22
        if not bd:
            move(East)
            step_14()
            return
        md = East
        nf = step_14
    if sf5:
        d = av6 + av4
        if d < bd:
            if not d:
                move(South)
                step_5()
                return
            bd = d
            md = South
            nf = step_5
    if sf21:
        d = av22 + av29 + av20
        if d < bd:
            if not d:
                move(North)
                step_21()
                return
            bd = d
            md = North
            nf = step_21
    if sf12:
        if bd == 9:
            move(West)
            step_12()
            return
        if av4 + av11 + av20 < bd:
            move(West)
            step_12()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf6:
        if ex6:
            j2_1()
            step_6()
            return
    if sf22:
        if ex22:
            j2_3()
            step_22()
            return
    if sf4:
        if ex4:
            j2_0()
            step_4()
            return
    if sf20:
        if ex20:
            j2_2()
            step_20()
            return
    if sf15:
        if ex15:
            j2_6()
            step_15()
            return
    if sf61:
        if ex61:
            j2_4()
            step_61()
            return
    if sf11:
        if ex11:
            j2_5()
            step_11()
            return
    if sf29:
        if ex29:
            j2_7()
            step_29()
            return
    stop(13)
def step_14():
    global sf14
    global av14
    global rs1
    global is1
    global rem_safe
    sf14 = 0
    av14 = 0
    rs1, is1 = rs1
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(14)
        return
    clue_14()
    bd = 9
    if sf15:
        bd = av7 + av23
        if not bd:
            move(East)
            step_15()
            return
        md = East
        nf = step_15
    if sf6:
        d = av7 + av5
        if d < bd:
            if not d:
                move(South)
                step_6()
                return
            bd = d
            md = South
            nf = step_6
    if sf22:
        d = av23 + av30 + av21
        if d < bd:
            if not d:
                move(North)
                step_22()
                return
            bd = d
            md = North
            nf = step_22
    if sf13:
        if bd == 9:
            move(West)
            step_13()
            return
        if av5 + av21 + av12 < bd:
            move(West)
            step_13()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf7:
        if ex7:
            j2_1()
            step_7()
            return
    if sf23:
        if ex23:
            j2_3()
            step_23()
            return
    if sf5:
        if ex5:
            j2_0()
            step_5()
            return
    if sf21:
        if ex21:
            j2_2()
            step_21()
            return
    if sf62:
        if ex62:
            j2_4()
            step_62()
            return
    if sf8:
        if ex8:
            j2_6()
            step_8()
            return
    if sf30:
        if ex30:
            j2_7()
            step_30()
            return
    if sf12:
        if ex12:
            j2_5()
            step_12()
            return
    stop(14)
def step_15():
    global sf15
    global av15
    global rs1
    global is1
    global rem_safe
    sf15 = 0
    av15 = 0
    rs1, is1 = rs1
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(15)
        return
    clue_15()
    bd = 9
    if sf7:
        bd = av6
        if not bd:
            move(South)
            step_7()
            return
        md = South
        nf = step_7
    if sf23:
        d = av31 + av22
        if d < bd:
            if not d:
                move(North)
                step_23()
                return
            bd = d
            md = North
            nf = step_23
    if sf14:
        d = av6 + av22 + av13
        if d < bd:
            if not d:
                move(West)
                step_14()
                return
            bd = d
            md = West
            nf = step_14
    if sf8:
        if ex8:
            if bd == 9:
                move(East)
                step_8()
                return
            if av0 + av9 + av16 < bd:
                move(East)
                step_8()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf0:
        if ex0:
            j2_1()
            step_0()
            return
    if sf6:
        if ex6:
            j2_0()
            step_6()
            return
    if sf16:
        if ex16:
            j2_3()
            step_16()
            return
    if sf22:
        if ex22:
            j2_2()
            step_22()
            return
    if sf63:
        if ex63:
            j2_4()
            step_63()
            return
    if sf9:
        if ex9:
            j2_6()
            step_9()
            return
    if sf31:
        if ex31:
            j2_7()
            step_31()
            return
    if sf13:
        if ex13:
            j2_5()
            step_13()
            return
    stop(15)
def step_16():
    global sf16
    global av16
    global rs2
    global is2
    global rem_safe
    sf16 = 0
    av16 = 0
    rs2, is2 = rs2
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(16)
        return
    clue_16()
    bd = 9
    if sf8:
        bd = av0 + av9
        if not bd:
            move(South)
            step_8()
            return
        md = South
        nf = step_8
    if sf17:
        d = av9 + av18 + av25
        if d < bd:
            if not d:
                move(East)
                step_17()
                return
            bd = d
            md = East
            nf = step_17
    if sf24:
        d = av32 + av25
        if d < bd:
            if not d:
                move(North)
                step_24()
                return
            bd = d
            md = North
            nf = step_24
    if sf23:
        if ex23:
            if bd == 9:
                move(West)
                step_23()
                return
            if av15 + av31 + av22 < bd:
                move(West)
                step_23()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf15:
        if ex15:
            j2_0()
            step_15()
            return
    if sf9:
        if ex9:
            j2_1()
            step_9()
            return
    if sf31:
        if ex31:
            j2_2()
            step_31()
            return
    if sf25:
        if ex25:
            j2_3()
            step_25()
            return
    if sf0:
        if ex0:
            j2_4()
            step_0()
            return
    if sf32:
        if ex32:
            j2_7()
            step_32()
            return
    if sf22:
        if ex22:
            j2_5()
            step_22()
            return
    if sf18:
        if ex18:
            j2_6()
            step_18()
            return
    stop(16)
def step_17():
    global sf17
    global av17
    global rs2
    global is2
    global rem_safe
    sf17 = 0
    av17 = 0
    rs2, is2 = rs2
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(17)
        return
    clue_17()
    bd = 9
    if sf9:
        bd = av1 + av8 + av10
        if not bd:
            move(South)
            step_9()
            return
        md = South
        nf = step_9
    if sf16:
        d = av8 + av24
        if d < bd:
            if not d:
                move(West)
                step_16()
                return
            bd = d
            md = West
            nf = step_16
    if sf18:
        d = av10 + av19 + av26
        if d < bd:
            if not d:
                move(East)
                step_18()
                return
            bd = d
            md = East
            nf = step_18
    if sf25:
        if bd == 9:
            move(North)
            step_25()
            return
        if av24 + av33 + av26 < bd:
            move(North)
            step_25()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf8:
        if ex8:
            j2_0()
            step_8()
            return
    if sf10:
        if ex10:
            j2_1()
            step_10()
            return
    if sf24:
        if ex24:
            j2_2()
            step_24()
            return
    if sf26:
        if ex26:
            j2_3()
            step_26()
            return
    if sf1:
        if ex1:
            j2_4()
            step_1()
            return
    if sf23:
        if ex23:
            j2_5()
            step_23()
            return
    if sf33:
        if ex33:
            j2_7()
            step_33()
            return
    if sf19:
        if ex19:
            j2_6()
            step_19()
            return
    stop(17)
def step_18():
    global sf18
    global av18
    global rs2
    global is2
    global rem_safe
    sf18 = 0
    av18 = 0
    rs2, is2 = rs2
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(18)
        return
    clue_18()
    bd = 9
    if sf10:
        bd = av2 + av9 + av11
        if not bd:
            move(South)
            step_10()
            return
        md = South
        nf = step_10
    if sf17:
        d = av9 + av16 + av25
        if d < bd:
            if not d:
                move(West)
                step_17()
                return
            bd = d
            md = West
            nf = step_17
    if sf19:
        d = av11 + av20 + av27
        if d < bd:
            if not d:
                move(East)
                step_19()
                return
            bd = d
            md = East
            nf = step_19
    if sf26:
        if bd == 9:
            move(North)
            step_26()
            return
        if av25 + av34 + av27 < bd:
            move(North)
            step_26()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf9:
        if ex9:
            j2_0()
            step_9()
            return
    if sf11:
        if ex11:
            j2_1()
            step_11()
            return
    if sf25:
        if ex25:
            j2_2()
            step_25()
            return
    if sf27:
        if ex27:
            j2_3()
            step_27()
            return
    if sf2:
        if ex2:
            j2_4()
            step_2()
            return
    if sf16:
        if ex16:
            j2_5()
            step_16()
            return
    if sf34:
        if ex34:
            j2_7()
            step_34()
            return
    if sf20:
        if ex20:
            j2_6()
            step_20()
            return
    stop(18)
def step_19():
    global sf19
    global av19
    global rs2
    global is2
    global rem_safe
    sf19 = 0
    av19 = 0
    rs2, is2 = rs2
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(19)
        return
    clue_19()
    bd = 9
    if sf11:
        bd = av3 + av10 + av12
        if not bd:
            move(South)
            step_11()
            return
        md = South
        nf = step_11
    if sf18:
        d = av10 + av17 + av26
        if d < bd:
            if not d:
                move(West)
                step_18()
                return
            bd = d
            md = West
            nf = step_18
    if sf20:
        d = av21 + av12 + av28
        if d < bd:
            if not d:
                move(East)
                step_20()
                return
            bd = d
            md = East
            nf = step_20
    if sf27:
        if bd == 9:
            move(North)
            step_27()
            return
        if av26 + av35 + av28 < bd:
            move(North)
            step_27()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf10:
        if ex10:
            j2_0()
            step_10()
            return
    if sf12:
        if ex12:
            j2_1()
            step_12()
            return
    if sf26:
        if ex26:
            j2_2()
            step_26()
            return
    if sf28:
        if ex28:
            j2_3()
            step_28()
            return
    if sf3:
        if ex3:
            j2_4()
            step_3()
            return
    if sf17:
        if ex17:
            j2_5()
            step_17()
            return
    if sf21:
        if ex21:
            j2_6()
            step_21()
            return
    if sf35:
        if ex35:
            j2_7()
            step_35()
            return
    stop(19)
def step_20():
    global sf20
    global av20
    global rs2
    global is2
    global rem_safe
    sf20 = 0
    av20 = 0
    rs2, is2 = rs2
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(20)
        return
    clue_20()
    bd = 9
    if sf21:
        bd = av22 + av13 + av29
        if not bd:
            move(East)
            step_21()
            return
        md = East
        nf = step_21
    if sf12:
        d = av13 + av4 + av11
        if d < bd:
            if not d:
                move(South)
                step_12()
                return
            bd = d
            md = South
            nf = step_12
    if sf19:
        d = av11 + av18 + av27
        if d < bd:
            if not d:
                move(West)
                step_19()
                return
            bd = d
            md = West
            nf = step_19
    if sf28:
        if bd == 9:
            move(North)
            step_28()
            return
        if av29 + av36 + av27 < bd:
            move(North)
            step_28()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf13:
        if ex13:
            j2_1()
            step_13()
            return
    if sf11:
        if ex11:
            j2_0()
            step_11()
            return
    if sf29:
        if ex29:
            j2_3()
            step_29()
            return
    if sf27:
        if ex27:
            j2_2()
            step_27()
            return
    if sf22:
        if ex22:
            j2_6()
            step_22()
            return
    if sf4:
        if ex4:
            j2_4()
            step_4()
            return
    if sf18:
        if ex18:
            j2_5()
            step_18()
            return
    if sf36:
        if ex36:
            j2_7()
            step_36()
            return
    stop(20)
def step_21():
    global sf21
    global av21
    global rs2
    global is2
    global rem_safe
    sf21 = 0
    av21 = 0
    rs2, is2 = rs2
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(21)
        return
    clue_21()
    bd = 9
    if sf22:
        bd = av23 + av14 + av30
        if not bd:
            move(East)
            step_22()
            return
        md = East
        nf = step_22
    if sf13:
        d = av14 + av5 + av12
        if d < bd:
            if not d:
                move(South)
                step_13()
                return
            bd = d
            md = South
            nf = step_13
    if sf29:
        d = av30 + av37 + av28
        if d < bd:
            if not d:
                move(North)
                step_29()
                return
            bd = d
            md = North
            nf = step_29
    if sf20:
        if bd == 9:
            move(West)
            step_20()
            return
        if av12 + av19 + av28 < bd:
            move(West)
            step_20()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf14:
        if ex14:
            j2_1()
            step_14()
            return
    if sf30:
        if ex30:
            j2_3()
            step_30()
            return
    if sf12:
        if ex12:
            j2_0()
            step_12()
            return
    if sf28:
        if ex28:
            j2_2()
            step_28()
            return
    if sf23:
        if ex23:
            j2_6()
            step_23()
            return
    if sf5:
        if ex5:
            j2_4()
            step_5()
            return
    if sf37:
        if ex37:
            j2_7()
            step_37()
            return
    if sf19:
        if ex19:
            j2_5()
            step_19()
            return
    stop(21)
def step_22():
    global sf22
    global av22
    global rs2
    global is2
    global rem_safe
    sf22 = 0
    av22 = 0
    rs2, is2 = rs2
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(22)
        return
    clue_22()
    bd = 9
    if sf23:
        bd = av15 + av31
        if not bd:
            move(East)
            step_23()
            return
        md = East
        nf = step_23
    if sf14:
        d = av15 + av6 + av13
        if d < bd:
            if not d:
                move(South)
                step_14()
                return
            bd = d
            md = South
            nf = step_14
    if sf30:
        d = av31 + av38 + av29
        if d < bd:
            if not d:
                move(North)
                step_30()
                return
            bd = d
            md = North
            nf = step_30
    if sf21:
        if bd == 9:
            move(West)
            step_21()
            return
        if av13 + av29 + av20 < bd:
            move(West)
            step_21()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf15:
        if ex15:
            j2_1()
            step_15()
            return
    if sf31:
        if ex31:
            j2_3()
            step_31()
            return
    if sf13:
        if ex13:
            j2_0()
            step_13()
            return
    if sf29:
        if ex29:
            j2_2()
            step_29()
            return
    if sf6:
        if ex6:
            j2_4()
            step_6()
            return
    if sf16:
        if ex16:
            j2_6()
            step_16()
            return
    if sf38:
        if ex38:
            j2_7()
            step_38()
            return
    if sf20:
        if ex20:
            j2_5()
            step_20()
            return
    stop(22)
def step_23():
    global sf23
    global av23
    global rs2
    global is2
    global rem_safe
    sf23 = 0
    av23 = 0
    rs2, is2 = rs2
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(23)
        return
    clue_23()
    bd = 9
    if sf15:
        bd = av7 + av14
        if not bd:
            move(South)
            step_15()
            return
        md = South
        nf = step_15
    if sf31:
        d = av39 + av30
        if d < bd:
            if not d:
                move(North)
                step_31()
                return
            bd = d
            md = North
            nf = step_31
    if sf22:
        d = av14 + av30 + av21
        if d < bd:
            if not d:
                move(West)
                step_22()
                return
            bd = d
            md = West
            nf = step_22
    if sf16:
        if ex16:
            if bd == 9:
                move(East)
                step_16()
                return
            if av8 + av17 + av24 < bd:
                move(East)
                step_16()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf8:
        if ex8:
            j2_1()
            step_8()
            return
    if sf14:
        if ex14:
            j2_0()
            step_14()
            return
    if sf24:
        if ex24:
            j2_3()
            step_24()
            return
    if sf30:
        if ex30:
            j2_2()
            step_30()
            return
    if sf7:
        if ex7:
            j2_4()
            step_7()
            return
    if sf39:
        if ex39:
            j2_7()
            step_39()
            return
    if sf17:
        if ex17:
            j2_6()
            step_17()
            return
    if sf21:
        if ex21:
            j2_5()
            step_21()
            return
    stop(23)
def step_24():
    global sf24
    global av24
    global rs3
    global is3
    global rem_safe
    sf24 = 0
    av24 = 0
    rs3, is3 = rs3
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(24)
        return
    clue_24()
    bd = 9
    if sf16:
        bd = av8 + av17
        if not bd:
            move(South)
            step_16()
            return
        md = South
        nf = step_16
    if sf32:
        d = av40 + av33
        if d < bd:
            if not d:
                move(North)
                step_32()
                return
            bd = d
            md = North
            nf = step_32
    if sf25:
        d = av17 + av33 + av26
        if d < bd:
            if not d:
                move(East)
                step_25()
                return
            bd = d
            md = East
            nf = step_25
    if sf31:
        if ex31:
            if bd == 9:
                move(West)
                step_31()
                return
            if av23 + av39 + av30 < bd:
                move(West)
                step_31()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf23:
        if ex23:
            j2_0()
            step_23()
            return
    if sf39:
        if ex39:
            j2_2()
            step_39()
            return
    if sf17:
        if ex17:
            j2_1()
            step_17()
            return
    if sf33:
        if ex33:
            j2_3()
            step_33()
            return
    if sf8:
        if ex8:
            j2_4()
            step_8()
            return
    if sf40:
        if ex40:
            j2_7()
            step_40()
            return
    if sf30:
        if ex30:
            j2_5()
            step_30()
            return
    if sf26:
        if ex26:
            j2_6()
            step_26()
            return
    stop(24)
def step_25():
    global sf25
    global av25
    global rs3
    global is3
    global rem_safe
    sf25 = 0
    av25 = 0
    rs3, is3 = rs3
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(25)
        return
    clue_25()
    bd = 9
    if sf17:
        bd = av9 + av16 + av18
        if not bd:
            move(South)
            step_17()
            return
        md = South
        nf = step_17
    if sf24:
        d = av16 + av32
        if d < bd:
            if not d:
                move(West)
                step_24()
                return
            bd = d
            md = West
            nf = step_24
    if sf33:
        d = av32 + av41 + av34
        if d < bd:
            if not d:
                move(North)
                step_33()
                return
            bd = d
            md = North
            nf = step_33
    if sf26:
        if bd == 9:
            move(East)
            step_26()
            return
        if av18 + av34 + av27 < bd:
            move(East)
            step_26()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf16:
        if ex16:
            j2_0()
            step_16()
            return
    if sf32:
        if ex32:
            j2_2()
            step_32()
            return
    if sf18:
        if ex18:
            j2_1()
            step_18()
            return
    if sf34:
        if ex34:
            j2_3()
            step_34()
            return
    if sf9:
        if ex9:
            j2_4()
            step_9()
            return
    if sf41:
        if ex41:
            j2_7()
            step_41()
            return
    if sf31:
        if ex31:
            j2_5()
            step_31()
            return
    if sf27:
        if ex27:
            j2_6()
            step_27()
            return
    stop(25)
def step_26():
    global sf26
    global av26
    global rs3
    global is3
    global rem_safe
    sf26 = 0
    av26 = 0
    rs3, is3 = rs3
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(26)
        return
    clue_26()
    bd = 9
    if sf18:
        bd = av10 + av17 + av19
        if not bd:
            move(South)
            step_18()
            return
        md = South
        nf = step_18
    if sf25:
        d = av17 + av24 + av33
        if d < bd:
            if not d:
                move(West)
                step_25()
                return
            bd = d
            md = West
            nf = step_25
    if sf34:
        d = av33 + av42 + av35
        if d < bd:
            if not d:
                move(North)
                step_34()
                return
            bd = d
            md = North
            nf = step_34
    if sf27:
        if bd == 9:
            move(East)
            step_27()
            return
        if av19 + av35 + av28 < bd:
            move(East)
            step_27()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf17:
        if ex17:
            j2_0()
            step_17()
            return
    if sf33:
        if ex33:
            j2_2()
            step_33()
            return
    if sf19:
        if ex19:
            j2_1()
            step_19()
            return
    if sf35:
        if ex35:
            j2_3()
            step_35()
            return
    if sf10:
        if ex10:
            j2_4()
            step_10()
            return
    if sf24:
        if ex24:
            j2_5()
            step_24()
            return
    if sf42:
        if ex42:
            j2_7()
            step_42()
            return
    if sf28:
        if ex28:
            j2_6()
            step_28()
            return
    stop(26)
def step_27():
    global sf27
    global av27
    global rs3
    global is3
    global rem_safe
    sf27 = 0
    av27 = 0
    rs3, is3 = rs3
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(27)
        return
    clue_27()
    bd = 9
    if sf19:
        bd = av11 + av18 + av20
        if not bd:
            move(South)
            step_19()
            return
        md = South
        nf = step_19
    if sf26:
        d = av18 + av25 + av34
        if d < bd:
            if not d:
                move(West)
                step_26()
                return
            bd = d
            md = West
            nf = step_26
    if sf35:
        d = av34 + av43 + av36
        if d < bd:
            if not d:
                move(North)
                step_35()
                return
            bd = d
            md = North
            nf = step_35
    if sf28:
        if bd == 9:
            move(East)
            step_28()
            return
        if av29 + av20 + av36 < bd:
            move(East)
            step_28()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf18:
        if ex18:
            j2_0()
            step_18()
            return
    if sf34:
        if ex34:
            j2_2()
            step_34()
            return
    if sf20:
        if ex20:
            j2_1()
            step_20()
            return
    if sf36:
        if ex36:
            j2_3()
            step_36()
            return
    if sf11:
        if ex11:
            j2_4()
            step_11()
            return
    if sf25:
        if ex25:
            j2_5()
            step_25()
            return
    if sf43:
        if ex43:
            j2_7()
            step_43()
            return
    if sf29:
        if ex29:
            j2_6()
            step_29()
            return
    stop(27)
def step_28():
    global sf28
    global av28
    global rs3
    global is3
    global rem_safe
    sf28 = 0
    av28 = 0
    rs3, is3 = rs3
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(28)
        return
    clue_28()
    bd = 9
    if sf29:
        bd = av30 + av21 + av37
        if not bd:
            move(East)
            step_29()
            return
        md = East
        nf = step_29
    if sf20:
        d = av21 + av12 + av19
        if d < bd:
            if not d:
                move(South)
                step_20()
                return
            bd = d
            md = South
            nf = step_20
    if sf36:
        d = av44 + av37 + av35
        if d < bd:
            if not d:
                move(North)
                step_36()
                return
            bd = d
            md = North
            nf = step_36
    if sf27:
        if bd == 9:
            move(West)
            step_27()
            return
        if av19 + av26 + av35 < bd:
            move(West)
            step_27()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf21:
        if ex21:
            j2_1()
            step_21()
            return
    if sf37:
        if ex37:
            j2_3()
            step_37()
            return
    if sf19:
        if ex19:
            j2_0()
            step_19()
            return
    if sf35:
        if ex35:
            j2_2()
            step_35()
            return
    if sf30:
        if ex30:
            j2_6()
            step_30()
            return
    if sf12:
        if ex12:
            j2_4()
            step_12()
            return
    if sf44:
        if ex44:
            j2_7()
            step_44()
            return
    if sf26:
        if ex26:
            j2_5()
            step_26()
            return
    stop(28)
def step_29():
    global sf29
    global av29
    global rs3
    global is3
    global rem_safe
    sf29 = 0
    av29 = 0
    rs3, is3 = rs3
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(29)
        return
    clue_29()
    bd = 9
    if sf30:
        bd = av31 + av22 + av38
        if not bd:
            move(East)
            step_30()
            return
        md = East
        nf = step_30
    if sf21:
        d = av22 + av13 + av20
        if d < bd:
            if not d:
                move(South)
                step_21()
                return
            bd = d
            md = South
            nf = step_21
    if sf37:
        d = av45 + av38 + av36
        if d < bd:
            if not d:
                move(North)
                step_37()
                return
            bd = d
            md = North
            nf = step_37
    if sf28:
        if bd == 9:
            move(West)
            step_28()
            return
        if av20 + av36 + av27 < bd:
            move(West)
            step_28()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf22:
        if ex22:
            j2_1()
            step_22()
            return
    if sf38:
        if ex38:
            j2_3()
            step_38()
            return
    if sf20:
        if ex20:
            j2_0()
            step_20()
            return
    if sf36:
        if ex36:
            j2_2()
            step_36()
            return
    if sf31:
        if ex31:
            j2_6()
            step_31()
            return
    if sf13:
        if ex13:
            j2_4()
            step_13()
            return
    if sf45:
        if ex45:
            j2_7()
            step_45()
            return
    if sf27:
        if ex27:
            j2_5()
            step_27()
            return
    stop(29)
def step_30():
    global sf30
    global av30
    global rs3
    global is3
    global rem_safe
    sf30 = 0
    av30 = 0
    rs3, is3 = rs3
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(30)
        return
    clue_30()
    bd = 9
    if sf31:
        bd = av23 + av39
        if not bd:
            move(East)
            step_31()
            return
        md = East
        nf = step_31
    if sf22:
        d = av23 + av14 + av21
        if d < bd:
            if not d:
                move(South)
                step_22()
                return
            bd = d
            md = South
            nf = step_22
    if sf38:
        d = av46 + av39 + av37
        if d < bd:
            if not d:
                move(North)
                step_38()
                return
            bd = d
            md = North
            nf = step_38
    if sf29:
        if bd == 9:
            move(West)
            step_29()
            return
        if av21 + av37 + av28 < bd:
            move(West)
            step_29()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf23:
        if ex23:
            j2_1()
            step_23()
            return
    if sf39:
        if ex39:
            j2_3()
            step_39()
            return
    if sf21:
        if ex21:
            j2_0()
            step_21()
            return
    if sf37:
        if ex37:
            j2_2()
            step_37()
            return
    if sf14:
        if ex14:
            j2_4()
            step_14()
            return
    if sf46:
        if ex46:
            j2_7()
            step_46()
            return
    if sf24:
        if ex24:
            j2_6()
            step_24()
            return
    if sf28:
        if ex28:
            j2_5()
            step_28()
            return
    stop(30)
def step_31():
    global sf31
    global av31
    global rs3
    global is3
    global rem_safe
    sf31 = 0
    av31 = 0
    rs3, is3 = rs3
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(31)
        return
    clue_31()
    bd = 9
    if sf23:
        bd = av15 + av22
        if not bd:
            move(South)
            step_23()
            return
        md = South
        nf = step_23
    if sf39:
        d = av47 + av38
        if d < bd:
            if not d:
                move(North)
                step_39()
                return
            bd = d
            md = North
            nf = step_39
    if sf30:
        d = av22 + av38 + av29
        if d < bd:
            if not d:
                move(West)
                step_30()
                return
            bd = d
            md = West
            nf = step_30
    if sf24:
        if ex24:
            if bd == 9:
                move(East)
                step_24()
                return
            if av16 + av32 + av25 < bd:
                move(East)
                step_24()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf16:
        if ex16:
            j2_1()
            step_16()
            return
    if sf32:
        if ex32:
            j2_3()
            step_32()
            return
    if sf22:
        if ex22:
            j2_0()
            step_22()
            return
    if sf38:
        if ex38:
            j2_2()
            step_38()
            return
    if sf15:
        if ex15:
            j2_4()
            step_15()
            return
    if sf47:
        if ex47:
            j2_7()
            step_47()
            return
    if sf25:
        if ex25:
            j2_6()
            step_25()
            return
    if sf29:
        if ex29:
            j2_5()
            step_29()
            return
    stop(31)
def step_32():
    global sf32
    global av32
    global rs4
    global is4
    global rem_safe
    sf32 = 0
    av32 = 0
    rs4, is4 = rs4
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(32)
        return
    clue_32()
    bd = 9
    if sf40:
        bd = av48 + av41
        if not bd:
            move(North)
            step_40()
            return
        md = North
        nf = step_40
    if sf24:
        d = av16 + av25
        if d < bd:
            if not d:
                move(South)
                step_24()
                return
            bd = d
            md = South
            nf = step_24
    if sf33:
        d = av41 + av25 + av34
        if d < bd:
            if not d:
                move(East)
                step_33()
                return
            bd = d
            md = East
            nf = step_33
    if sf39:
        if ex39:
            if bd == 9:
                move(West)
                step_39()
                return
            if av47 + av31 + av38 < bd:
                move(West)
                step_39()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf47:
        if ex47:
            j2_2()
            step_47()
            return
    if sf41:
        if ex41:
            j2_3()
            step_41()
            return
    if sf31:
        if ex31:
            j2_0()
            step_31()
            return
    if sf25:
        if ex25:
            j2_1()
            step_25()
            return
    if sf48:
        if ex48:
            j2_7()
            step_48()
            return
    if sf16:
        if ex16:
            j2_4()
            step_16()
            return
    if sf38:
        if ex38:
            j2_5()
            step_38()
            return
    if sf34:
        if ex34:
            j2_6()
            step_34()
            return
    stop(32)
def step_33():
    global sf33
    global av33
    global rs4
    global is4
    global rem_safe
    sf33 = 0
    av33 = 0
    rs4, is4 = rs4
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(33)
        return
    clue_33()
    bd = 9
    if sf32:
        bd = av40 + av24
        if not bd:
            move(West)
            step_32()
            return
        md = West
        nf = step_32
    if sf41:
        d = av40 + av49 + av42
        if d < bd:
            if not d:
                move(North)
                step_41()
                return
            bd = d
            md = North
            nf = step_41
    if sf25:
        d = av17 + av24 + av26
        if d < bd:
            if not d:
                move(South)
                step_25()
                return
            bd = d
            md = South
            nf = step_25
    if sf34:
        if bd == 9:
            move(East)
            step_34()
            return
        if av42 + av26 + av35 < bd:
            move(East)
            step_34()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf40:
        if ex40:
            j2_2()
            step_40()
            return
    if sf24:
        if ex24:
            j2_0()
            step_24()
            return
    if sf42:
        if ex42:
            j2_3()
            step_42()
            return
    if sf26:
        if ex26:
            j2_1()
            step_26()
            return
    if sf49:
        if ex49:
            j2_7()
            step_49()
            return
    if sf39:
        if ex39:
            j2_5()
            step_39()
            return
    if sf17:
        if ex17:
            j2_4()
            step_17()
            return
    if sf35:
        if ex35:
            j2_6()
            step_35()
            return
    stop(33)
def step_34():
    global sf34
    global av34
    global rs4
    global is4
    global rem_safe
    sf34 = 0
    av34 = 0
    rs4, is4 = rs4
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(34)
        return
    clue_34()
    bd = 9
    if sf33:
        bd = av32 + av41 + av25
        if not bd:
            move(West)
            step_33()
            return
        md = West
        nf = step_33
    if sf42:
        d = av41 + av50 + av43
        if d < bd:
            if not d:
                move(North)
                step_42()
                return
            bd = d
            md = North
            nf = step_42
    if sf26:
        d = av18 + av25 + av27
        if d < bd:
            if not d:
                move(South)
                step_26()
                return
            bd = d
            md = South
            nf = step_26
    if sf35:
        if bd == 9:
            move(East)
            step_35()
            return
        if av43 + av36 + av27 < bd:
            move(East)
            step_35()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf41:
        if ex41:
            j2_2()
            step_41()
            return
    if sf25:
        if ex25:
            j2_0()
            step_25()
            return
    if sf43:
        if ex43:
            j2_3()
            step_43()
            return
    if sf27:
        if ex27:
            j2_1()
            step_27()
            return
    if sf32:
        if ex32:
            j2_5()
            step_32()
            return
    if sf50:
        if ex50:
            j2_7()
            step_50()
            return
    if sf18:
        if ex18:
            j2_4()
            step_18()
            return
    if sf36:
        if ex36:
            j2_6()
            step_36()
            return
    stop(34)
def step_35():
    global sf35
    global av35
    global rs4
    global is4
    global rem_safe
    sf35 = 0
    av35 = 0
    rs4, is4 = rs4
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(35)
        return
    clue_35()
    bd = 9
    if sf34:
        bd = av33 + av42 + av26
        if not bd:
            move(West)
            step_34()
            return
        md = West
        nf = step_34
    if sf43:
        d = av42 + av51 + av44
        if d < bd:
            if not d:
                move(North)
                step_43()
                return
            bd = d
            md = North
            nf = step_43
    if sf36:
        d = av44 + av37 + av28
        if d < bd:
            if not d:
                move(East)
                step_36()
                return
            bd = d
            md = East
            nf = step_36
    if sf27:
        if bd == 9:
            move(South)
            step_27()
            return
        if av19 + av26 + av28 < bd:
            move(South)
            step_27()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf42:
        if ex42:
            j2_2()
            step_42()
            return
    if sf44:
        if ex44:
            j2_3()
            step_44()
            return
    if sf26:
        if ex26:
            j2_0()
            step_26()
            return
    if sf28:
        if ex28:
            j2_1()
            step_28()
            return
    if sf33:
        if ex33:
            j2_5()
            step_33()
            return
    if sf51:
        if ex51:
            j2_7()
            step_51()
            return
    if sf37:
        if ex37:
            j2_6()
            step_37()
            return
    if sf19:
        if ex19:
            j2_4()
            step_19()
            return
    stop(35)
def step_36():
    global sf36
    global av36
    global rs4
    global is4
    global rem_safe
    sf36 = 0
    av36 = 0
    rs4, is4 = rs4
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(36)
        return
    clue_36()
    bd = 9
    if sf44:
        bd = av52 + av45 + av43
        if not bd:
            move(North)
            step_44()
            return
        md = North
        nf = step_44
    if sf37:
        d = av45 + av38 + av29
        if d < bd:
            if not d:
                move(East)
                step_37()
                return
            bd = d
            md = East
            nf = step_37
    if sf35:
        d = av34 + av43 + av27
        if d < bd:
            if not d:
                move(West)
                step_35()
                return
            bd = d
            md = West
            nf = step_35
    if sf28:
        if bd == 9:
            move(South)
            step_28()
            return
        if av29 + av20 + av27 < bd:
            move(South)
            step_28()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf45:
        if ex45:
            j2_3()
            step_45()
            return
    if sf43:
        if ex43:
            j2_2()
            step_43()
            return
    if sf29:
        if ex29:
            j2_1()
            step_29()
            return
    if sf27:
        if ex27:
            j2_0()
            step_27()
            return
    if sf52:
        if ex52:
            j2_7()
            step_52()
            return
    if sf38:
        if ex38:
            j2_6()
            step_38()
            return
    if sf34:
        if ex34:
            j2_5()
            step_34()
            return
    if sf20:
        if ex20:
            j2_4()
            step_20()
            return
    stop(36)
def step_37():
    global sf37
    global av37
    global rs4
    global is4
    global rem_safe
    sf37 = 0
    av37 = 0
    rs4, is4 = rs4
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(37)
        return
    clue_37()
    bd = 9
    if sf45:
        bd = av53 + av46 + av44
        if not bd:
            move(North)
            step_45()
            return
        md = North
        nf = step_45
    if sf38:
        d = av46 + av39 + av30
        if d < bd:
            if not d:
                move(East)
                step_38()
                return
            bd = d
            md = East
            nf = step_38
    if sf29:
        d = av30 + av21 + av28
        if d < bd:
            if not d:
                move(South)
                step_29()
                return
            bd = d
            md = South
            nf = step_29
    if sf36:
        if bd == 9:
            move(West)
            step_36()
            return
        if av44 + av35 + av28 < bd:
            move(West)
            step_36()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf46:
        if ex46:
            j2_3()
            step_46()
            return
    if sf30:
        if ex30:
            j2_1()
            step_30()
            return
    if sf44:
        if ex44:
            j2_2()
            step_44()
            return
    if sf28:
        if ex28:
            j2_0()
            step_28()
            return
    if sf53:
        if ex53:
            j2_7()
            step_53()
            return
    if sf39:
        if ex39:
            j2_6()
            step_39()
            return
    if sf21:
        if ex21:
            j2_4()
            step_21()
            return
    if sf35:
        if ex35:
            j2_5()
            step_35()
            return
    stop(37)
def step_38():
    global sf38
    global av38
    global rs4
    global is4
    global rem_safe
    sf38 = 0
    av38 = 0
    rs4, is4 = rs4
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(38)
        return
    clue_38()
    bd = 9
    if sf46:
        bd = av54 + av47 + av45
        if not bd:
            move(North)
            step_46()
            return
        md = North
        nf = step_46
    if sf39:
        d = av47 + av31
        if d < bd:
            if not d:
                move(East)
                step_39()
                return
            bd = d
            md = East
            nf = step_39
    if sf30:
        d = av31 + av22 + av29
        if d < bd:
            if not d:
                move(South)
                step_30()
                return
            bd = d
            md = South
            nf = step_30
    if sf37:
        if bd == 9:
            move(West)
            step_37()
            return
        if av45 + av29 + av36 < bd:
            move(West)
            step_37()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf47:
        if ex47:
            j2_3()
            step_47()
            return
    if sf31:
        if ex31:
            j2_1()
            step_31()
            return
    if sf45:
        if ex45:
            j2_2()
            step_45()
            return
    if sf29:
        if ex29:
            j2_0()
            step_29()
            return
    if sf54:
        if ex54:
            j2_7()
            step_54()
            return
    if sf32:
        if ex32:
            j2_6()
            step_32()
            return
    if sf22:
        if ex22:
            j2_4()
            step_22()
            return
    if sf36:
        if ex36:
            j2_5()
            step_36()
            return
    stop(38)
def step_39():
    global sf39
    global av39
    global rs4
    global is4
    global rem_safe
    sf39 = 0
    av39 = 0
    rs4, is4 = rs4
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(39)
        return
    clue_39()
    bd = 9
    if sf47:
        bd = av55 + av46
        if not bd:
            move(North)
            step_47()
            return
        md = North
        nf = step_47
    if sf31:
        d = av23 + av30
        if d < bd:
            if not d:
                move(South)
                step_31()
                return
            bd = d
            md = South
            nf = step_31
    if sf38:
        d = av46 + av30 + av37
        if d < bd:
            if not d:
                move(West)
                step_38()
                return
            bd = d
            md = West
            nf = step_38
    if sf32:
        if ex32:
            if bd == 9:
                move(East)
                step_32()
                return
            if av40 + av24 + av33 < bd:
                move(East)
                step_32()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf40:
        if ex40:
            j2_3()
            step_40()
            return
    if sf46:
        if ex46:
            j2_2()
            step_46()
            return
    if sf24:
        if ex24:
            j2_1()
            step_24()
            return
    if sf30:
        if ex30:
            j2_0()
            step_30()
            return
    if sf55:
        if ex55:
            j2_7()
            step_55()
            return
    if sf23:
        if ex23:
            j2_4()
            step_23()
            return
    if sf33:
        if ex33:
            j2_6()
            step_33()
            return
    if sf37:
        if ex37:
            j2_5()
            step_37()
            return
    stop(39)
def step_40():
    global sf40
    global av40
    global rs5
    global is5
    global rem_safe
    sf40 = 0
    av40 = 0
    rs5, is5 = rs5
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(40)
        return
    clue_40()
    bd = 9
    if sf48:
        bd = av56 + av49
        if not bd:
            move(North)
            step_48()
            return
        md = North
        nf = step_48
    if sf32:
        d = av24 + av33
        if d < bd:
            if not d:
                move(South)
                step_32()
                return
            bd = d
            md = South
            nf = step_32
    if sf41:
        d = av49 + av33 + av42
        if d < bd:
            if not d:
                move(East)
                step_41()
                return
            bd = d
            md = East
            nf = step_41
    if sf47:
        if ex47:
            if bd == 9:
                move(West)
                step_47()
                return
            if av55 + av46 + av39 < bd:
                move(West)
                step_47()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf55:
        if ex55:
            j2_2()
            step_55()
            return
    if sf49:
        if ex49:
            j2_3()
            step_49()
            return
    if sf39:
        if ex39:
            j2_0()
            step_39()
            return
    if sf33:
        if ex33:
            j2_1()
            step_33()
            return
    if sf56:
        if ex56:
            j2_7()
            step_56()
            return
    if sf46:
        if ex46:
            j2_5()
            step_46()
            return
    if sf24:
        if ex24:
            j2_4()
            step_24()
            return
    if sf42:
        if ex42:
            j2_6()
            step_42()
            return
    stop(40)
def step_41():
    global sf41
    global av41
    global rs5
    global is5
    global rem_safe
    sf41 = 0
    av41 = 0
    rs5, is5 = rs5
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(41)
        return
    clue_41()
    bd = 9
    if sf40:
        bd = av48 + av32
        if not bd:
            move(West)
            step_40()
            return
        md = West
        nf = step_40
    if sf49:
        d = av48 + av57 + av50
        if d < bd:
            if not d:
                move(North)
                step_49()
                return
            bd = d
            md = North
            nf = step_49
    if sf33:
        d = av32 + av25 + av34
        if d < bd:
            if not d:
                move(South)
                step_33()
                return
            bd = d
            md = South
            nf = step_33
    if sf42:
        if bd == 9:
            move(East)
            step_42()
            return
        if av50 + av34 + av43 < bd:
            move(East)
            step_42()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf48:
        if ex48:
            j2_2()
            step_48()
            return
    if sf32:
        if ex32:
            j2_0()
            step_32()
            return
    if sf50:
        if ex50:
            j2_3()
            step_50()
            return
    if sf34:
        if ex34:
            j2_1()
            step_34()
            return
    if sf57:
        if ex57:
            j2_7()
            step_57()
            return
    if sf47:
        if ex47:
            j2_5()
            step_47()
            return
    if sf25:
        if ex25:
            j2_4()
            step_25()
            return
    if sf43:
        if ex43:
            j2_6()
            step_43()
            return
    stop(41)
def step_42():
    global sf42
    global av42
    global rs5
    global is5
    global rem_safe
    sf42 = 0
    av42 = 0
    rs5, is5 = rs5
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(42)
        return
    clue_42()
    bd = 9
    if sf41:
        bd = av40 + av49 + av33
        if not bd:
            move(West)
            step_41()
            return
        md = West
        nf = step_41
    if sf50:
        d = av49 + av58 + av51
        if d < bd:
            if not d:
                move(North)
                step_50()
                return
            bd = d
            md = North
            nf = step_50
    if sf34:
        d = av33 + av26 + av35
        if d < bd:
            if not d:
                move(South)
                step_34()
                return
            bd = d
            md = South
            nf = step_34
    if sf43:
        if bd == 9:
            move(East)
            step_43()
            return
        if av51 + av44 + av35 < bd:
            move(East)
            step_43()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf49:
        if ex49:
            j2_2()
            step_49()
            return
    if sf33:
        if ex33:
            j2_0()
            step_33()
            return
    if sf51:
        if ex51:
            j2_3()
            step_51()
            return
    if sf35:
        if ex35:
            j2_1()
            step_35()
            return
    if sf40:
        if ex40:
            j2_5()
            step_40()
            return
    if sf58:
        if ex58:
            j2_7()
            step_58()
            return
    if sf44:
        if ex44:
            j2_6()
            step_44()
            return
    if sf26:
        if ex26:
            j2_4()
            step_26()
            return
    stop(42)
def step_43():
    global sf43
    global av43
    global rs5
    global is5
    global rem_safe
    sf43 = 0
    av43 = 0
    rs5, is5 = rs5
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(43)
        return
    clue_43()
    bd = 9
    if sf42:
        bd = av41 + av50 + av34
        if not bd:
            move(West)
            step_42()
            return
        md = West
        nf = step_42
    if sf51:
        d = av50 + av59 + av52
        if d < bd:
            if not d:
                move(North)
                step_51()
                return
            bd = d
            md = North
            nf = step_51
    if sf44:
        d = av52 + av45 + av36
        if d < bd:
            if not d:
                move(East)
                step_44()
                return
            bd = d
            md = East
            nf = step_44
    if sf35:
        if bd == 9:
            move(South)
            step_35()
            return
        if av34 + av36 + av27 < bd:
            move(South)
            step_35()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf50:
        if ex50:
            j2_2()
            step_50()
            return
    if sf52:
        if ex52:
            j2_3()
            step_52()
            return
    if sf34:
        if ex34:
            j2_0()
            step_34()
            return
    if sf36:
        if ex36:
            j2_1()
            step_36()
            return
    if sf41:
        if ex41:
            j2_5()
            step_41()
            return
    if sf59:
        if ex59:
            j2_7()
            step_59()
            return
    if sf45:
        if ex45:
            j2_6()
            step_45()
            return
    if sf27:
        if ex27:
            j2_4()
            step_27()
            return
    stop(43)
def step_44():
    global sf44
    global av44
    global rs5
    global is5
    global rem_safe
    sf44 = 0
    av44 = 0
    rs5, is5 = rs5
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(44)
        return
    clue_44()
    bd = 9
    if sf52:
        bd = av60 + av53 + av51
        if not bd:
            move(North)
            step_52()
            return
        md = North
        nf = step_52
    if sf45:
        d = av53 + av46 + av37
        if d < bd:
            if not d:
                move(East)
                step_45()
                return
            bd = d
            md = East
            nf = step_45
    if sf43:
        d = av42 + av51 + av35
        if d < bd:
            if not d:
                move(West)
                step_43()
                return
            bd = d
            md = West
            nf = step_43
    if sf36:
        if bd == 9:
            move(South)
            step_36()
            return
        if av37 + av35 + av28 < bd:
            move(South)
            step_36()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf53:
        if ex53:
            j2_3()
            step_53()
            return
    if sf51:
        if ex51:
            j2_2()
            step_51()
            return
    if sf37:
        if ex37:
            j2_1()
            step_37()
            return
    if sf35:
        if ex35:
            j2_0()
            step_35()
            return
    if sf60:
        if ex60:
            j2_7()
            step_60()
            return
    if sf46:
        if ex46:
            j2_6()
            step_46()
            return
    if sf42:
        if ex42:
            j2_5()
            step_42()
            return
    if sf28:
        if ex28:
            j2_4()
            step_28()
            return
    stop(44)
def step_45():
    global sf45
    global av45
    global rs5
    global is5
    global rem_safe
    sf45 = 0
    av45 = 0
    rs5, is5 = rs5
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(45)
        return
    clue_45()
    bd = 9
    if sf53:
        bd = av61 + av54 + av52
        if not bd:
            move(North)
            step_53()
            return
        md = North
        nf = step_53
    if sf46:
        d = av54 + av47 + av38
        if d < bd:
            if not d:
                move(East)
                step_46()
                return
            bd = d
            md = East
            nf = step_46
    if sf44:
        d = av52 + av43 + av36
        if d < bd:
            if not d:
                move(West)
                step_44()
                return
            bd = d
            md = West
            nf = step_44
    if sf37:
        if bd == 9:
            move(South)
            step_37()
            return
        if av38 + av29 + av36 < bd:
            move(South)
            step_37()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf54:
        if ex54:
            j2_3()
            step_54()
            return
    if sf52:
        if ex52:
            j2_2()
            step_52()
            return
    if sf38:
        if ex38:
            j2_1()
            step_38()
            return
    if sf36:
        if ex36:
            j2_0()
            step_36()
            return
    if sf61:
        if ex61:
            j2_7()
            step_61()
            return
    if sf47:
        if ex47:
            j2_6()
            step_47()
            return
    if sf43:
        if ex43:
            j2_5()
            step_43()
            return
    if sf29:
        if ex29:
            j2_4()
            step_29()
            return
    stop(45)
def step_46():
    global sf46
    global av46
    global rs5
    global is5
    global rem_safe
    sf46 = 0
    av46 = 0
    rs5, is5 = rs5
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(46)
        return
    clue_46()
    bd = 9
    if sf54:
        bd = av62 + av55 + av53
        if not bd:
            move(North)
            step_54()
            return
        md = North
        nf = step_54
    if sf47:
        d = av55 + av39
        if d < bd:
            if not d:
                move(East)
                step_47()
                return
            bd = d
            md = East
            nf = step_47
    if sf45:
        d = av53 + av44 + av37
        if d < bd:
            if not d:
                move(West)
                step_45()
                return
            bd = d
            md = West
            nf = step_45
    if sf38:
        if bd == 9:
            move(South)
            step_38()
            return
        if av39 + av30 + av37 < bd:
            move(South)
            step_38()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf55:
        if ex55:
            j2_3()
            step_55()
            return
    if sf53:
        if ex53:
            j2_2()
            step_53()
            return
    if sf39:
        if ex39:
            j2_1()
            step_39()
            return
    if sf37:
        if ex37:
            j2_0()
            step_37()
            return
    if sf62:
        if ex62:
            j2_7()
            step_62()
            return
    if sf40:
        if ex40:
            j2_6()
            step_40()
            return
    if sf30:
        if ex30:
            j2_4()
            step_30()
            return
    if sf44:
        if ex44:
            j2_5()
            step_44()
            return
    stop(46)
def step_47():
    global sf47
    global av47
    global rs5
    global is5
    global rem_safe
    sf47 = 0
    av47 = 0
    rs5, is5 = rs5
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(47)
        return
    clue_47()
    bd = 9
    if sf55:
        bd = av63 + av54
        if not bd:
            move(North)
            step_55()
            return
        md = North
        nf = step_55
    if sf46:
        d = av54 + av45 + av38
        if d < bd:
            if not d:
                move(West)
                step_46()
                return
            bd = d
            md = West
            nf = step_46
    if sf39:
        d = av31 + av38
        if d < bd:
            if not d:
                move(South)
                step_39()
                return
            bd = d
            md = South
            nf = step_39
    if sf40:
        if ex40:
            if bd == 9:
                move(East)
                step_40()
                return
            if av48 + av32 + av41 < bd:
                move(East)
                step_40()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf48:
        if ex48:
            j2_3()
            step_48()
            return
    if sf54:
        if ex54:
            j2_2()
            step_54()
            return
    if sf32:
        if ex32:
            j2_1()
            step_32()
            return
    if sf38:
        if ex38:
            j2_0()
            step_38()
            return
    if sf63:
        if ex63:
            j2_7()
            step_63()
            return
    if sf41:
        if ex41:
            j2_6()
            step_41()
            return
    if sf31:
        if ex31:
            j2_4()
            step_31()
            return
    if sf45:
        if ex45:
            j2_5()
            step_45()
            return
    stop(47)
def step_48():
    global sf48
    global av48
    global rs6
    global is6
    global rem_safe
    sf48 = 0
    av48 = 0
    rs6, is6 = rs6
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(48)
        return
    clue_48()
    bd = 9
    if sf56:
        bd = av57
        if not bd:
            move(North)
            step_56()
            return
        md = North
        nf = step_56
    if sf40:
        d = av32 + av41
        if d < bd:
            if not d:
                move(South)
                step_40()
                return
            bd = d
            md = South
            nf = step_40
    if sf49:
        d = av57 + av41 + av50
        if d < bd:
            if not d:
                move(East)
                step_49()
                return
            bd = d
            md = East
            nf = step_49
    if sf55:
        if ex55:
            if bd == 9:
                move(West)
                step_55()
                return
            if av63 + av54 + av47 < bd:
                move(West)
                step_55()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf63:
        if ex63:
            j2_2()
            step_63()
            return
    if sf57:
        if ex57:
            j2_3()
            step_57()
            return
    if sf47:
        if ex47:
            j2_0()
            step_47()
            return
    if sf41:
        if ex41:
            j2_1()
            step_41()
            return
    if sf0:
        if ex0:
            j2_7()
            step_0()
            return
    if sf54:
        if ex54:
            j2_5()
            step_54()
            return
    if sf32:
        if ex32:
            j2_4()
            step_32()
            return
    if sf50:
        if ex50:
            j2_6()
            step_50()
            return
    stop(48)
def step_49():
    global sf49
    global av49
    global rs6
    global is6
    global rem_safe
    sf49 = 0
    av49 = 0
    rs6, is6 = rs6
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(49)
        return
    clue_49()
    bd = 9
    if sf48:
        bd = av56 + av40
        if not bd:
            move(West)
            step_48()
            return
        md = West
        nf = step_48
    if sf57:
        d = av56 + av58
        if d < bd:
            if not d:
                move(North)
                step_57()
                return
            bd = d
            md = North
            nf = step_57
    if sf41:
        d = av40 + av33 + av42
        if d < bd:
            if not d:
                move(South)
                step_41()
                return
            bd = d
            md = South
            nf = step_41
    if sf50:
        if bd == 9:
            move(East)
            step_50()
            return
        if av58 + av42 + av51 < bd:
            move(East)
            step_50()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf56:
        if ex56:
            j2_2()
            step_56()
            return
    if sf40:
        if ex40:
            j2_0()
            step_40()
            return
    if sf58:
        if ex58:
            j2_3()
            step_58()
            return
    if sf42:
        if ex42:
            j2_1()
            step_42()
            return
    if sf55:
        if ex55:
            j2_5()
            step_55()
            return
    if sf1:
        if ex1:
            j2_7()
            step_1()
            return
    if sf33:
        if ex33:
            j2_4()
            step_33()
            return
    if sf51:
        if ex51:
            j2_6()
            step_51()
            return
    stop(49)
def step_50():
    global sf50
    global av50
    global rs6
    global is6
    global rem_safe
    sf50 = 0
    av50 = 0
    rs6, is6 = rs6
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(50)
        return
    clue_50()
    bd = 9
    if sf49:
        bd = av48 + av57 + av41
        if not bd:
            move(West)
            step_49()
            return
        md = West
        nf = step_49
    if sf58:
        d = av57 + av59
        if d < bd:
            if not d:
                move(North)
                step_58()
                return
            bd = d
            md = North
            nf = step_58
    if sf42:
        d = av41 + av34 + av43
        if d < bd:
            if not d:
                move(South)
                step_42()
                return
            bd = d
            md = South
            nf = step_42
    if sf51:
        if bd == 9:
            move(East)
            step_51()
            return
        if av59 + av52 + av43 < bd:
            move(East)
            step_51()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf57:
        if ex57:
            j2_2()
            step_57()
            return
    if sf41:
        if ex41:
            j2_0()
            step_41()
            return
    if sf59:
        if ex59:
            j2_3()
            step_59()
            return
    if sf43:
        if ex43:
            j2_1()
            step_43()
            return
    if sf48:
        if ex48:
            j2_5()
            step_48()
            return
    if sf2:
        if ex2:
            j2_7()
            step_2()
            return
    if sf52:
        if ex52:
            j2_6()
            step_52()
            return
    if sf34:
        if ex34:
            j2_4()
            step_34()
            return
    stop(50)
def step_51():
    global sf51
    global av51
    global rs6
    global is6
    global rem_safe
    sf51 = 0
    av51 = 0
    rs6, is6 = rs6
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(51)
        return
    clue_51()
    bd = 9
    if sf50:
        bd = av49 + av58 + av42
        if not bd:
            move(West)
            step_50()
            return
        md = West
        nf = step_50
    if sf59:
        d = av58 + av60
        if d < bd:
            if not d:
                move(North)
                step_59()
                return
            bd = d
            md = North
            nf = step_59
    if sf52:
        d = av60 + av53 + av44
        if d < bd:
            if not d:
                move(East)
                step_52()
                return
            bd = d
            md = East
            nf = step_52
    if sf43:
        if bd == 9:
            move(South)
            step_43()
            return
        if av42 + av44 + av35 < bd:
            move(South)
            step_43()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf58:
        if ex58:
            j2_2()
            step_58()
            return
    if sf60:
        if ex60:
            j2_3()
            step_60()
            return
    if sf42:
        if ex42:
            j2_0()
            step_42()
            return
    if sf44:
        if ex44:
            j2_1()
            step_44()
            return
    if sf49:
        if ex49:
            j2_5()
            step_49()
            return
    if sf53:
        if ex53:
            j2_6()
            step_53()
            return
    if sf3:
        if ex3:
            j2_7()
            step_3()
            return
    if sf35:
        if ex35:
            j2_4()
            step_35()
            return
    stop(51)
def step_52():
    global sf52
    global av52
    global rs6
    global is6
    global rem_safe
    sf52 = 0
    av52 = 0
    rs6, is6 = rs6
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(52)
        return
    clue_52()
    bd = 9
    if sf60:
        bd = av61 + av59
        if not bd:
            move(North)
            step_60()
            return
        md = North
        nf = step_60
    if sf53:
        d = av61 + av54 + av45
        if d < bd:
            if not d:
                move(East)
                step_53()
                return
            bd = d
            md = East
            nf = step_53
    if sf51:
        d = av50 + av59 + av43
        if d < bd:
            if not d:
                move(West)
                step_51()
                return
            bd = d
            md = West
            nf = step_51
    if sf44:
        if bd == 9:
            move(South)
            step_44()
            return
        if av45 + av43 + av36 < bd:
            move(South)
            step_44()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf61:
        if ex61:
            j2_3()
            step_61()
            return
    if sf59:
        if ex59:
            j2_2()
            step_59()
            return
    if sf45:
        if ex45:
            j2_1()
            step_45()
            return
    if sf43:
        if ex43:
            j2_0()
            step_43()
            return
    if sf54:
        if ex54:
            j2_6()
            step_54()
            return
    if sf50:
        if ex50:
            j2_5()
            step_50()
            return
    if sf4:
        if ex4:
            j2_7()
            step_4()
            return
    if sf36:
        if ex36:
            j2_4()
            step_36()
            return
    stop(52)
def step_53():
    global sf53
    global av53
    global rs6
    global is6
    global rem_safe
    sf53 = 0
    av53 = 0
    rs6, is6 = rs6
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(53)
        return
    clue_53()
    bd = 9
    if sf61:
        bd = av62 + av60
        if not bd:
            move(North)
            step_61()
            return
        md = North
        nf = step_61
    if sf54:
        d = av62 + av55 + av46
        if d < bd:
            if not d:
                move(East)
                step_54()
                return
            bd = d
            md = East
            nf = step_54
    if sf52:
        d = av60 + av51 + av44
        if d < bd:
            if not d:
                move(West)
                step_52()
                return
            bd = d
            md = West
            nf = step_52
    if sf45:
        if bd == 9:
            move(South)
            step_45()
            return
        if av46 + av44 + av37 < bd:
            move(South)
            step_45()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf62:
        if ex62:
            j2_3()
            step_62()
            return
    if sf60:
        if ex60:
            j2_2()
            step_60()
            return
    if sf46:
        if ex46:
            j2_1()
            step_46()
            return
    if sf44:
        if ex44:
            j2_0()
            step_44()
            return
    if sf55:
        if ex55:
            j2_6()
            step_55()
            return
    if sf5:
        if ex5:
            j2_7()
            step_5()
            return
    if sf51:
        if ex51:
            j2_5()
            step_51()
            return
    if sf37:
        if ex37:
            j2_4()
            step_37()
            return
    stop(53)
def step_54():
    global sf54
    global av54
    global rs6
    global is6
    global rem_safe
    sf54 = 0
    av54 = 0
    rs6, is6 = rs6
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(54)
        return
    clue_54()
    bd = 9
    if sf62:
        bd = av63 + av61
        if not bd:
            move(North)
            step_62()
            return
        md = North
        nf = step_62
    if sf55:
        d = av63 + av47
        if d < bd:
            if not d:
                move(East)
                step_55()
                return
            bd = d
            md = East
            nf = step_55
    if sf53:
        d = av61 + av52 + av45
        if d < bd:
            if not d:
                move(West)
                step_53()
                return
            bd = d
            md = West
            nf = step_53
    if sf46:
        if bd == 9:
            move(South)
            step_46()
            return
        if av47 + av45 + av38 < bd:
            move(South)
            step_46()
            return
    if bd < 9:
        move(md)
        nf()
        return
    if sf63:
        if ex63:
            j2_3()
            step_63()
            return
    if sf61:
        if ex61:
            j2_2()
            step_61()
            return
    if sf47:
        if ex47:
            j2_1()
            step_47()
            return
    if sf45:
        if ex45:
            j2_0()
            step_45()
            return
    if sf48:
        if ex48:
            j2_6()
            step_48()
            return
    if sf6:
        if ex6:
            j2_7()
            step_6()
            return
    if sf52:
        if ex52:
            j2_5()
            step_52()
            return
    if sf38:
        if ex38:
            j2_4()
            step_38()
            return
    stop(54)
def step_55():
    global sf55
    global av55
    global rs6
    global is6
    global rem_safe
    sf55 = 0
    av55 = 0
    rs6, is6 = rs6
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(55)
        return
    clue_55()
    bd = 9
    if sf63:
        bd = av62
        if not bd:
            move(North)
            step_63()
            return
        md = North
        nf = step_63
    if sf54:
        d = av62 + av53 + av46
        if d < bd:
            if not d:
                move(West)
                step_54()
                return
            bd = d
            md = West
            nf = step_54
    if sf47:
        d = av46 + av39
        if d < bd:
            if not d:
                move(South)
                step_47()
                return
            bd = d
            md = South
            nf = step_47
    if sf48:
        if ex48:
            if bd == 9:
                move(East)
                step_48()
                return
            if av56 + av40 + av49 < bd:
                move(East)
                step_48()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf56:
        if ex56:
            j2_3()
            step_56()
            return
    if sf62:
        if ex62:
            j2_2()
            step_62()
            return
    if sf40:
        if ex40:
            j2_1()
            step_40()
            return
    if sf46:
        if ex46:
            j2_0()
            step_46()
            return
    if sf7:
        if ex7:
            j2_7()
            step_7()
            return
    if sf49:
        if ex49:
            j2_6()
            step_49()
            return
    if sf53:
        if ex53:
            j2_5()
            step_53()
            return
    if sf39:
        if ex39:
            j2_4()
            step_39()
            return
    stop(55)
def step_56():
    global sf56
    global av56
    global rs7
    global is7
    global rem_safe
    global ex48
    global ex49
    global ex57
    sf56 = 0
    av56 = 0
    rs7, is7 = rs7
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(56)
        return
    ex48 = 1
    ex57 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st48 + st49 + st57
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_56()
                elif r == u:
                    mmn_56()
                else:
                    set_clue_56(r, u - r)
                    active.append(56)
        else:
            ex49 = 1
            msn_56()
    bd = 9
    if sf48:
        bd = av40 + av49
        if not bd:
            move(South)
            step_48()
            return
        md = South
        nf = step_48
    if sf57:
        d = av49 + av58
        if d < bd:
            if not d:
                move(East)
                step_57()
                return
            bd = d
            md = East
            nf = step_57
    if sf63:
        if ex63:
            d = av62 + av55
            if d < bd:
                bd = d
                md = West
                nf = step_63
    if sf0:
        if ex0:
            if bd == 9:
                move(North)
                step_0()
                return
            if av1 + av8 < bd:
                move(North)
                step_0()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf7:
        if ex7:
            j2_2()
            step_7()
            return
    if sf55:
        if ex55:
            j2_0()
            step_55()
            return
    if sf1:
        if ex1:
            j2_3()
            step_1()
            return
    if sf49:
        if ex49:
            j2_1()
            step_49()
            return
    if sf62:
        if ex62:
            j2_5()
            step_62()
            return
    if sf8:
        if ex8:
            j2_7()
            step_8()
            return
    if sf40:
        if ex40:
            j2_4()
            step_40()
            return
    if sf58:
        if ex58:
            j2_6()
            step_58()
            return
    stop(56)
def step_57():
    global sf57
    global av57
    global rs7
    global is7
    global rem_safe
    sf57 = 0
    av57 = 0
    rs7, is7 = rs7
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(57)
        return
    clue_57()
    bd = 9
    if sf56:
        bd = av48
        if not bd:
            move(West)
            step_56()
            return
        md = West
        nf = step_56
    if sf49:
        d = av48 + av41 + av50
        if d < bd:
            if not d:
                move(South)
                step_49()
                return
            bd = d
            md = South
            nf = step_49
    if sf58:
        d = av50 + av59
        if d < bd:
            if not d:
                move(East)
                step_58()
                return
            bd = d
            md = East
            nf = step_58
    if sf1:
        if ex1:
            if bd == 9:
                move(North)
                step_1()
                return
            if av0 + av2 + av9 < bd:
                move(North)
                step_1()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf0:
        if ex0:
            j2_2()
            step_0()
            return
    if sf48:
        if ex48:
            j2_0()
            step_48()
            return
    if sf2:
        if ex2:
            j2_3()
            step_2()
            return
    if sf50:
        if ex50:
            j2_1()
            step_50()
            return
    if sf63:
        if ex63:
            j2_5()
            step_63()
            return
    if sf9:
        if ex9:
            j2_7()
            step_9()
            return
    if sf41:
        if ex41:
            j2_4()
            step_41()
            return
    if sf59:
        if ex59:
            j2_6()
            step_59()
            return
    stop(57)
def step_58():
    global sf58
    global av58
    global rs7
    global is7
    global rem_safe
    sf58 = 0
    av58 = 0
    rs7, is7 = rs7
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(58)
        return
    clue_58()
    bd = 9
    if sf57:
        bd = av56 + av49
        if not bd:
            move(West)
            step_57()
            return
        md = West
        nf = step_57
    if sf50:
        d = av49 + av42 + av51
        if d < bd:
            if not d:
                move(South)
                step_50()
                return
            bd = d
            md = South
            nf = step_50
    if sf59:
        d = av60 + av51
        if d < bd:
            if not d:
                move(East)
                step_59()
                return
            bd = d
            md = East
            nf = step_59
    if sf2:
        if ex2:
            if bd == 9:
                move(North)
                step_2()
                return
            if av1 + av3 + av10 < bd:
                move(North)
                step_2()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf1:
        if ex1:
            j2_2()
            step_1()
            return
    if sf49:
        if ex49:
            j2_0()
            step_49()
            return
    if sf3:
        if ex3:
            j2_3()
            step_3()
            return
    if sf51:
        if ex51:
            j2_1()
            step_51()
            return
    if sf56:
        if ex56:
            j2_5()
            step_56()
            return
    if sf60:
        if ex60:
            j2_6()
            step_60()
            return
    if sf10:
        if ex10:
            j2_7()
            step_10()
            return
    if sf42:
        if ex42:
            j2_4()
            step_42()
            return
    stop(58)
def step_59():
    global sf59
    global av59
    global rs7
    global is7
    global rem_safe
    sf59 = 0
    av59 = 0
    rs7, is7 = rs7
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(59)
        return
    clue_59()
    bd = 9
    if sf58:
        bd = av57 + av50
        if not bd:
            move(West)
            step_58()
            return
        md = West
        nf = step_58
    if sf60:
        d = av61 + av52
        if d < bd:
            if not d:
                move(East)
                step_60()
                return
            bd = d
            md = East
            nf = step_60
    if sf51:
        d = av50 + av52 + av43
        if d < bd:
            if not d:
                move(South)
                step_51()
                return
            bd = d
            md = South
            nf = step_51
    if sf3:
        if ex3:
            if bd == 9:
                move(North)
                step_3()
                return
            if av2 + av4 + av11 < bd:
                move(North)
                step_3()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf2:
        if ex2:
            j2_2()
            step_2()
            return
    if sf50:
        if ex50:
            j2_0()
            step_50()
            return
    if sf4:
        if ex4:
            j2_3()
            step_4()
            return
    if sf52:
        if ex52:
            j2_1()
            step_52()
            return
    if sf57:
        if ex57:
            j2_5()
            step_57()
            return
    if sf61:
        if ex61:
            j2_6()
            step_61()
            return
    if sf11:
        if ex11:
            j2_7()
            step_11()
            return
    if sf43:
        if ex43:
            j2_4()
            step_43()
            return
    stop(59)
def step_60():
    global sf60
    global av60
    global rs7
    global is7
    global rem_safe
    sf60 = 0
    av60 = 0
    rs7, is7 = rs7
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(60)
        return
    clue_60()
    bd = 9
    if sf61:
        bd = av62 + av53
        if not bd:
            move(East)
            step_61()
            return
        md = East
        nf = step_61
    if sf59:
        d = av58 + av51
        if d < bd:
            if not d:
                move(West)
                step_59()
                return
            bd = d
            md = West
            nf = step_59
    if sf52:
        d = av53 + av51 + av44
        if d < bd:
            if not d:
                move(South)
                step_52()
                return
            bd = d
            md = South
            nf = step_52
    if sf4:
        if ex4:
            if bd == 9:
                move(North)
                step_4()
                return
            if av5 + av3 + av12 < bd:
                move(North)
                step_4()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf5:
        if ex5:
            j2_3()
            step_5()
            return
    if sf53:
        if ex53:
            j2_1()
            step_53()
            return
    if sf3:
        if ex3:
            j2_2()
            step_3()
            return
    if sf51:
        if ex51:
            j2_0()
            step_51()
            return
    if sf62:
        if ex62:
            j2_6()
            step_62()
            return
    if sf58:
        if ex58:
            j2_5()
            step_58()
            return
    if sf12:
        if ex12:
            j2_7()
            step_12()
            return
    if sf44:
        if ex44:
            j2_4()
            step_44()
            return
    stop(60)
def step_61():
    global sf61
    global av61
    global rs7
    global is7
    global rem_safe
    sf61 = 0
    av61 = 0
    rs7, is7 = rs7
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(61)
        return
    clue_61()
    bd = 9
    if sf62:
        bd = av63 + av54
        if not bd:
            move(East)
            step_62()
            return
        md = East
        nf = step_62
    if sf60:
        d = av59 + av52
        if d < bd:
            if not d:
                move(West)
                step_60()
                return
            bd = d
            md = West
            nf = step_60
    if sf53:
        d = av54 + av52 + av45
        if d < bd:
            if not d:
                move(South)
                step_53()
                return
            bd = d
            md = South
            nf = step_53
    if sf5:
        if ex5:
            if bd == 9:
                move(North)
                step_5()
                return
            if av6 + av13 + av4 < bd:
                move(North)
                step_5()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf6:
        if ex6:
            j2_3()
            step_6()
            return
    if sf54:
        if ex54:
            j2_1()
            step_54()
            return
    if sf4:
        if ex4:
            j2_2()
            step_4()
            return
    if sf52:
        if ex52:
            j2_0()
            step_52()
            return
    if sf63:
        if ex63:
            j2_6()
            step_63()
            return
    if sf59:
        if ex59:
            j2_5()
            step_59()
            return
    if sf13:
        if ex13:
            j2_7()
            step_13()
            return
    if sf45:
        if ex45:
            j2_4()
            step_45()
            return
    stop(61)
def step_62():
    global sf62
    global av62
    global rs7
    global is7
    global rem_safe
    sf62 = 0
    av62 = 0
    rs7, is7 = rs7
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(62)
        return
    clue_62()
    bd = 9
    if sf63:
        bd = av55
        if not bd:
            move(East)
            step_63()
            return
        md = East
        nf = step_63
    if sf61:
        d = av60 + av53
        if d < bd:
            if not d:
                move(West)
                step_61()
                return
            bd = d
            md = West
            nf = step_61
    if sf54:
        d = av55 + av53 + av46
        if d < bd:
            if not d:
                move(South)
                step_54()
                return
            bd = d
            md = South
            nf = step_54
    if sf6:
        if ex6:
            if bd == 9:
                move(North)
                step_6()
                return
            if av7 + av14 + av5 < bd:
                move(North)
                step_6()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf7:
        if ex7:
            j2_3()
            step_7()
            return
    if sf55:
        if ex55:
            j2_1()
            step_55()
            return
    if sf5:
        if ex5:
            j2_2()
            step_5()
            return
    if sf53:
        if ex53:
            j2_0()
            step_53()
            return
    if sf56:
        if ex56:
            j2_6()
            step_56()
            return
    if sf14:
        if ex14:
            j2_7()
            step_14()
            return
    if sf60:
        if ex60:
            j2_5()
            step_60()
            return
    if sf46:
        if ex46:
            j2_4()
            step_46()
            return
    stop(62)
def step_63():
    global sf63
    global av63
    global rs7
    global is7
    global rem_safe
    global ex54
    global ex55
    global ex62
    sf63 = 0
    av63 = 0
    rs7, is7 = rs7
    dig()
    rem_safe, _ = rem_safe
    if not rem_safe:
        finish(63)
        return
    ex62 = 1
    ex55 = 1
    if not all_safe:
        num = measure()
        if num:
            tot = st54 + st55 + st62
            u = tot % 16
            if u:
                r = num + tot // 16
                if not r:
                    msn_63()
                elif r == u:
                    mmn_63()
                else:
                    set_clue_63(r, u - r)
                    active.append(63)
        else:
            ex54 = 1
            msn_63()
    bd = 9
    if sf62:
        bd = av61 + av54
        if not bd:
            move(West)
            step_62()
            return
        md = West
        nf = step_62
    if sf55:
        d = av54 + av47
        if d < bd:
            if not d:
                move(South)
                step_55()
                return
            bd = d
            md = South
            nf = step_55
    if sf56:
        if ex56:
            d = av48 + av57
            if d < bd:
                bd = d
                md = East
                nf = step_56
    if sf7:
        if ex7:
            if bd == 9:
                move(North)
                step_7()
                return
            if av15 + av6 < bd:
                move(North)
                step_7()
                return
    if bd < 9:
        move(md)
        nf()
        return
    if sf0:
        if ex0:
            j2_3()
            step_0()
            return
    if sf48:
        if ex48:
            j2_1()
            step_48()
            return
    if sf6:
        if ex6:
            j2_2()
            step_6()
            return
    if sf54:
        if ex54:
            j2_0()
            step_54()
            return
    if sf57:
        if ex57:
            j2_6()
            step_57()
            return
    if sf15:
        if ex15:
            j2_7()
            step_15()
            return
    if sf61:
        if ex61:
            j2_5()
            step_61()
            return
    if sf47:
        if ex47:
            j2_4()
            step_47()
            return
    stop(63)

def solve_few_mines(unks, act_rm, u_lists, mines, cur, cx_tab, cy_tab, d8, ex_a, unex_p):
    signatures = {}
    for c in unks:
        signatures[c] = 0
    target = 0
    weight = 1
    for i in range(len(act_rm)):
        target += weight * act_rm[i]
        for c in u_lists[i]:
            signatures[c] += weight
        weight *= 3

    hits = {}
    total = 0
    if mines == 1:
        for c in unks:
            hit = 0
            if signatures[c] == target:
                hit = 1
            hits[c] = hit
            total += hit
    else:
        sizes = {}
        for c in unks:
            code = signatures[c]
            if code in sizes:
                sizes[code] += 1
            else:
                sizes[code] = 1
        for c in unks:
            code = signatures[c]
            match = target - code
            hit = 0
            if match in sizes:
                hit = sizes[match]
                if match == code:
                    hit -= 1
            hits[c] = hit
            total += hit
        total //= 2

    facts = []
    if not total:
        return unks[0], facts, 0.5
    dx = d8[cx_tab[cur]]
    dy = d8[cy_tab[cur]]
    best = -1
    best_p_lo = 1.999
    best_p_hi = 2.001
    best_rp = 1.0
    nearest = 20
    for c in unks:
        hit = hits[c]
        if not hit:
            facts.append((c, 1))
        elif hit == total:
            facts.append((c, -1))
        else:
            e_c = ex_a[c]
            rp = hit / total
            p = rp
            if not e_c:
                p += unex_p
            if p <= best_p_hi:
                distance = dx[cx_tab[c]] + dy[cy_tab[c]]
                if not e_c:
                    distance += 4
                if p < best_p_lo or distance < nearest:
                    best_p_lo = p - 0.001
                    best_p_hi = p + 0.001
                    best_rp = rp
                    nearest = distance
                    best = c
    return best, facts, best_rp


def endgame_csp(f_vars, outside, unks, mark, tf, act_rm, u_lists, rem_mines, cur, cx_tab, cy_tab, d8, ex_a, unex_p, max_b):
    n_vars = len(f_vars)
    deg = {}
    for v in f_vars:
        deg[v] = 0
    for ua in u_lists:
        for v in ua:
            deg[v] += 1
    ord_vars = []
    for v in f_vars:
        ord_vars.append(v)
    for i in range(1, n_vars):
        kv = ord_vars[i]
        kd = deg[kv]
        j = i - 1
        while j >= 0:
            if deg[ord_vars[j]] >= kd:
                break
            ord_vars[j + 1] = ord_vars[j]
            j -= 1
        ord_vars[j + 1] = kv
    var_idx = {}
    for idx in range(n_vars):
        var_idx[ord_vars[idx]] = idx
    v_cons = []
    for _ in range(n_vars):
        v_cons.append([])
    c_rem = []
    c_unk = []
    for ci in range(len(act_rm)):
        c_rem.append(act_rm[ci])
        ua = u_lists[ci]
        c_unk.append(len(ua))
        for v in ua:
            v_cons[var_idx[v]].append(ci)
    assign = []
    hits = []
    for _ in range(n_vars):
        assign.append(0)
        hits.append(0)
    min_fm = rem_mines - outside
    if min_fm < 0:
        min_fm = 0
    sol_count = [0]
    out_m_sum = [0]
    budget = [max_b]

    def dfs(i, m_used):
        if budget[0] <= 0:
            return
        budget[0] -= 1
        if m_used > rem_mines:
            return
        if m_used + (n_vars - i) < min_fm:
            return
        if i == n_vars:
            sol_count[0] += 1
            out_m_sum[0] += rem_mines - m_used
            for j in range(n_vars):
                if assign[j]:
                    hits[j] += 1
            return
        cons = v_cons[i]
        ok = True
        for ci in cons:
            c_unk[ci] -= 1
            if c_rem[ci] > c_unk[ci]:
                ok = False
        if ok:
            assign[i] = 0
            dfs(i + 1, m_used)
        ok = True
        for ci in cons:
            c_rem[ci] -= 1
            if c_rem[ci] < 0:
                ok = False
        if ok:
            assign[i] = 1
            dfs(i + 1, m_used + 1)
        for ci in cons:
            c_unk[ci] += 1
            c_rem[ci] += 1

    dfs(0, 0)
    sc = sol_count[0]
    facts = []
    if sc > 0:
        if budget[0] > 0:
            for j in range(n_vars):
                if not hits[j]:
                    facts.append((ord_vars[j], 1))
                elif hits[j] == sc:
                    facts.append((ord_vars[j], -1))
            if outside > 0:
                if not out_m_sum[0]:
                    for c in unks:
                        if mark[c] != tf:
                            facts.append((c, 1))
                elif out_m_sum[0] == sc * outside:
                    for c in unks:
                        if mark[c] != tf:
                            facts.append((c, -1))
            if facts:
                return -1, facts, 0.0
            if not outside:
                dxrow = d8[cx_tab[cur]]
                dyrow = d8[cy_tab[cur]]
                best_cell = -1
                best_p_lo = 1.999
                best_p_hi = 2.001
                best_rp = 1.0
                best_d = 999
                for j in range(n_vars):
                    c = ord_vars[j]
                    e_c = ex_a[c]
                    rp = hits[j] / sc
                    p = rp
                    if not e_c:
                        p += unex_p
                    if p <= best_p_hi:
                        d = dxrow[cx_tab[c]] + dyrow[cy_tab[c]]
                        if not e_c:
                            d += 4
                        if p < best_p_lo or d < best_d:
                            best_p_lo = p - 0.001
                            best_p_hi = p + 0.001
                            best_rp = rp
                            best_d = d
                            best_cell = c
                return best_cell, facts, best_rp
    return -1, facts, 1.0


if __name__ == "__main__":
    lb_dynamite_single()

