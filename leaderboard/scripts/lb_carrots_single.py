from __builtins__ import *
# 完整轮时间：3:47.491（2026-12-23 Rust 随机 32 轮；8×8 零桥接动态走廊多米诺 FSM，dev20 -3.77s / holdout20 -4.35s / C#4 -4.15s）。
# 生成自：leaderboard/research/lb_carrots_single/carrots_single_gen.py
# 生成配置：leaderboard/research/lb_carrots_single/lb_carrots_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

GRASS = Entities.Grass
BUSH = Entities.Bush
TREE = Entities.Tree
CARROT = Entities.Carrot
WATER = Items.Water
C_ITEM = Items.Carrot

def _harv():
    while not can_harvest():
        continue
    harvest()

def _set_fast():
    global _harv
    def _harv():
        harvest()

def _set_safe():
    global _harv
    def _harv():
        while not can_harvest():
            continue
        harvest()

def _pc():
    plant(CARROT)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(CARROT)

def _pct():
    if remaining <= 8:
        use_item(WATER, 4)
    plant(CARROT)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(CARROT)

def _w0():
    s = num_items(WATER)
    if s >= 4:
        use_item(WATER, 4)
    elif s:
        use_item(WATER, s)

def _vt_body(s, c):
    global remaining
    global to_harvest
    if s == 1:
        while not can_harvest():
            continue
        harvest()
        to_harvest -= 1
        if not to_harvest:
            return -1
        if c:
            plant(c)
            if c == GRASS:
                return 2
            if c == BUSH:
                return 3
            return 4
        if not remaining:
            return 7
        _pct()
        remaining -= 1
        return 1
    if c:
        if c == GRASS:
            if s == 3 or s == 4:
                till()
                return 0
            if s == 5 or s == 6:
                harvest()
                return 0
            if s == 7:
                plant(GRASS)
                return 2
            return s
        if c == BUSH:
            if s == 2 or s == 7:
                plant(BUSH)
                return 3
            if s == 4:
                harvest()
                plant(BUSH)
                return 3
            if s == 0:
                plant(BUSH)
                return 5
            if s == 6:
                harvest()
                plant(BUSH)
                return 5
            return s
        if s == 2 or s == 7:
            plant(TREE)
            return 4
        if s == 3:
            harvest()
            plant(TREE)
            return 4
        if s == 0:
            plant(TREE)
            return 6
        if s == 5:
            harvest()
            plant(TREE)
            return 6
        return s
    if not remaining:
        return s
    if s == 3 or s == 4:
        harvest()
    elif s == 0 or s == 5 or s == 6:
        till()
    _pct()
    remaining -= 1
    return 1

def lb_carrots_single():
    global remaining
    global to_harvest
    sweep_lap0()
    sweep_lap1()
    _set_fast()
    for _ in range(14):
        sweep()
    for _ in range(15):
        if num_items(C_ITEM) >= 89514240:
            break
        sweep()
    _set_safe()
    while num_items(C_ITEM) < 89514240:
        sweep()
    to_harvest = (100000000 - num_items(C_ITEM) + 81919) // 81920
    remaining = to_harvest - count_active()
    while remaining >= 64:
        sweep()
        to_harvest = (100000000 - num_items(C_ITEM) + 81919) // 81920
        remaining = to_harvest - count_active()
    while not sweep_tail():
        continue

def sweep():
    global v_2
    global rg_2
    global rb_2
    global rt_2
    global w_2
    global v_3
    global rg_3
    global rb_3
    global rt_3
    global w_3
    global v_6
    global rg_6
    global rb_6
    global rt_6
    global w_6
    global v_7
    global rg_7
    global rb_7
    global rt_7
    global w_7
    global v_10
    global rg_10
    global rb_10
    global rt_10
    global w_10
    global v_11
    global rg_11
    global rb_11
    global rt_11
    global w_11
    global v_14
    global rg_14
    global rb_14
    global rt_14
    global w_14
    global v_15
    global rg_15
    global rb_15
    global rt_15
    global w_15
    global v_18
    global rg_18
    global rb_18
    global rt_18
    global w_18
    global v_19
    global rg_19
    global rb_19
    global rt_19
    global w_19
    global v_22
    global rg_22
    global rb_22
    global rt_22
    global w_22
    global v_23
    global rg_23
    global rb_23
    global rt_23
    global w_23
    global v_26
    global rg_26
    global rb_26
    global rt_26
    global w_26
    global v_27
    global rg_27
    global rb_27
    global rt_27
    global w_27
    global v_30
    global rg_30
    global rb_30
    global rt_30
    global w_30
    global v_31
    global rg_31
    global rb_31
    global rt_31
    global w_31
    global v_34
    global rg_34
    global rb_34
    global rt_34
    global w_34
    global v_35
    global rg_35
    global rb_35
    global rt_35
    global w_35
    global v_38
    global rg_38
    global rb_38
    global rt_38
    global w_38
    global v_39
    global rg_39
    global rb_39
    global rt_39
    global w_39
    global v_42
    global rg_42
    global rb_42
    global rt_42
    global w_42
    global v_43
    global rg_43
    global rb_43
    global rt_43
    global w_43
    global v_46
    global rg_46
    global rb_46
    global rt_46
    global w_46
    global v_47
    global rg_47
    global rb_47
    global rt_47
    global w_47
    global v_50
    global rg_50
    global rb_50
    global rt_50
    global w_50
    global v_51
    global rg_51
    global rb_51
    global rt_51
    global w_51
    global v_54
    global rg_54
    global rb_54
    global rt_54
    global w_54
    global v_55
    global rg_55
    global rb_55
    global rt_55
    global w_55
    global v_58
    global rg_58
    global rb_58
    global rt_58
    global w_58
    global v_59
    global rg_59
    global rb_59
    global rt_59
    global w_59
    global v_62
    global rg_62
    global rb_62
    global rt_62
    global w_62
    global v_63
    global rg_63
    global rb_63
    global rt_63
    global w_63
    v_0()
    move(East)
    v_1()
    if act_2:
        move(East)
        v_2()
        if act_3:
            move(West)
            move(North)
            v_3()
            move(East)
        else:
            v_3 = dv_3
            rg_3 = False
            rb_3 = False
            rt_3 = False
            w_3 = None
            move(North)
    elif act_3:
        v_2 = dv_2
        rg_2 = False
        rb_2 = False
        rt_2 = False
        w_2 = None
        move(North)
        v_3()
        move(East)
    elif w_2:
        v_2 = dv_2
        rg_2 = False
        rb_2 = False
        rt_2 = False
        w_2 = None
        if w_3:
            v_3 = dv_3
            rg_3 = False
            rb_3 = False
            rt_3 = False
            w_3 = None
            move(East)
            move(North)
        else:
            move(North)
            v_3()
            move(East)
    elif st_3 == 2 and st_2 != 2 and not w_3:
        move(North)
        v_3()
        move(East)
    else:
        move(East)
        v_2()
        if act_3:
            move(West)
            move(North)
            v_3()
            move(East)
        else:
            v_3 = dv_3
            rg_3 = False
            rb_3 = False
            rt_3 = False
            w_3 = None
            move(North)
    v_4()
    move(East)
    v_5()
    if act_6:
        move(East)
        v_6()
        if act_7:
            move(West)
            move(North)
            v_7()
            move(East)
        else:
            v_7 = dv_7
            rg_7 = False
            rb_7 = False
            rt_7 = False
            w_7 = None
            move(North)
    elif act_7:
        v_6 = dv_6
        rg_6 = False
        rb_6 = False
        rt_6 = False
        w_6 = None
        move(North)
        v_7()
        move(East)
    elif w_6:
        v_6 = dv_6
        rg_6 = False
        rb_6 = False
        rt_6 = False
        w_6 = None
        if w_7:
            v_7 = dv_7
            rg_7 = False
            rb_7 = False
            rt_7 = False
            w_7 = None
            move(East)
            move(North)
        else:
            move(North)
            v_7()
            move(East)
    elif st_7 == 2 and st_6 != 2 and not w_7:
        move(North)
        v_7()
        move(East)
    else:
        move(East)
        v_6()
        if act_7:
            move(West)
            move(North)
            v_7()
            move(East)
        else:
            v_7 = dv_7
            rg_7 = False
            rb_7 = False
            rt_7 = False
            w_7 = None
            move(North)
    v_8()
    move(East)
    v_9()
    if act_10:
        move(East)
        v_10()
        if act_11:
            move(West)
            move(North)
            v_11()
            move(East)
        else:
            v_11 = dv_11
            rg_11 = False
            rb_11 = False
            rt_11 = False
            w_11 = None
            move(North)
    elif act_11:
        v_10 = dv_10
        rg_10 = False
        rb_10 = False
        rt_10 = False
        w_10 = None
        move(North)
        v_11()
        move(East)
    elif w_10:
        v_10 = dv_10
        rg_10 = False
        rb_10 = False
        rt_10 = False
        w_10 = None
        if w_11:
            v_11 = dv_11
            rg_11 = False
            rb_11 = False
            rt_11 = False
            w_11 = None
            move(East)
            move(North)
        else:
            move(North)
            v_11()
            move(East)
    elif st_11 == 2 and st_10 != 2 and not w_11:
        move(North)
        v_11()
        move(East)
    else:
        move(East)
        v_10()
        if act_11:
            move(West)
            move(North)
            v_11()
            move(East)
        else:
            v_11 = dv_11
            rg_11 = False
            rb_11 = False
            rt_11 = False
            w_11 = None
            move(North)
    v_12()
    move(East)
    v_13()
    if act_14:
        move(East)
        v_14()
        if act_15:
            move(West)
            move(South)
            v_15()
            move(East)
        else:
            v_15 = dv_15
            rg_15 = False
            rb_15 = False
            rt_15 = False
            w_15 = None
            move(South)
    elif act_15:
        v_14 = dv_14
        rg_14 = False
        rb_14 = False
        rt_14 = False
        w_14 = None
        move(South)
        v_15()
        move(East)
    elif w_14:
        v_14 = dv_14
        rg_14 = False
        rb_14 = False
        rt_14 = False
        w_14 = None
        if w_15:
            v_15 = dv_15
            rg_15 = False
            rb_15 = False
            rt_15 = False
            w_15 = None
            move(East)
            move(South)
        else:
            move(South)
            v_15()
            move(East)
    elif st_15 == 2 and st_14 != 2 and not w_15:
        move(South)
        v_15()
        move(East)
    else:
        move(East)
        v_14()
        if act_15:
            move(West)
            move(South)
            v_15()
            move(East)
        else:
            v_15 = dv_15
            rg_15 = False
            rb_15 = False
            rt_15 = False
            w_15 = None
            move(South)
    v_16()
    move(East)
    v_17()
    if act_18:
        move(East)
        v_18()
        if act_19:
            move(West)
            move(North)
            v_19()
            move(East)
        else:
            v_19 = dv_19
            rg_19 = False
            rb_19 = False
            rt_19 = False
            w_19 = None
            move(North)
    elif act_19:
        v_18 = dv_18
        rg_18 = False
        rb_18 = False
        rt_18 = False
        w_18 = None
        move(North)
        v_19()
        move(East)
    elif w_18:
        v_18 = dv_18
        rg_18 = False
        rb_18 = False
        rt_18 = False
        w_18 = None
        if w_19:
            v_19 = dv_19
            rg_19 = False
            rb_19 = False
            rt_19 = False
            w_19 = None
            move(East)
            move(North)
        else:
            move(North)
            v_19()
            move(East)
    elif st_19 == 2 and st_18 != 2 and not w_19:
        move(North)
        v_19()
        move(East)
    else:
        move(East)
        v_18()
        if act_19:
            move(West)
            move(North)
            v_19()
            move(East)
        else:
            v_19 = dv_19
            rg_19 = False
            rb_19 = False
            rt_19 = False
            w_19 = None
            move(North)
    v_20()
    move(East)
    v_21()
    if act_22:
        move(East)
        v_22()
        if act_23:
            move(West)
            move(North)
            v_23()
            move(East)
        else:
            v_23 = dv_23
            rg_23 = False
            rb_23 = False
            rt_23 = False
            w_23 = None
            move(North)
    elif act_23:
        v_22 = dv_22
        rg_22 = False
        rb_22 = False
        rt_22 = False
        w_22 = None
        move(North)
        v_23()
        move(East)
    elif w_22:
        v_22 = dv_22
        rg_22 = False
        rb_22 = False
        rt_22 = False
        w_22 = None
        if w_23:
            v_23 = dv_23
            rg_23 = False
            rb_23 = False
            rt_23 = False
            w_23 = None
            move(East)
            move(North)
        else:
            move(North)
            v_23()
            move(East)
    elif st_23 == 2 and st_22 != 2 and not w_23:
        move(North)
        v_23()
        move(East)
    else:
        move(East)
        v_22()
        if act_23:
            move(West)
            move(North)
            v_23()
            move(East)
        else:
            v_23 = dv_23
            rg_23 = False
            rb_23 = False
            rt_23 = False
            w_23 = None
            move(North)
    v_24()
    move(East)
    v_25()
    if act_26:
        move(East)
        v_26()
        if act_27:
            move(West)
            move(North)
            v_27()
            move(East)
        else:
            v_27 = dv_27
            rg_27 = False
            rb_27 = False
            rt_27 = False
            w_27 = None
            move(North)
    elif act_27:
        v_26 = dv_26
        rg_26 = False
        rb_26 = False
        rt_26 = False
        w_26 = None
        move(North)
        v_27()
        move(East)
    elif w_26:
        v_26 = dv_26
        rg_26 = False
        rb_26 = False
        rt_26 = False
        w_26 = None
        if w_27:
            v_27 = dv_27
            rg_27 = False
            rb_27 = False
            rt_27 = False
            w_27 = None
            move(East)
            move(North)
        else:
            move(North)
            v_27()
            move(East)
    elif st_27 == 2 and st_26 != 2 and not w_27:
        move(North)
        v_27()
        move(East)
    else:
        move(East)
        v_26()
        if act_27:
            move(West)
            move(North)
            v_27()
            move(East)
        else:
            v_27 = dv_27
            rg_27 = False
            rb_27 = False
            rt_27 = False
            w_27 = None
            move(North)
    v_28()
    move(East)
    v_29()
    if act_30:
        move(East)
        v_30()
        if act_31:
            move(West)
            move(South)
            v_31()
            move(East)
        else:
            v_31 = dv_31
            rg_31 = False
            rb_31 = False
            rt_31 = False
            w_31 = None
            move(South)
    elif act_31:
        v_30 = dv_30
        rg_30 = False
        rb_30 = False
        rt_30 = False
        w_30 = None
        move(South)
        v_31()
        move(East)
    elif w_30:
        v_30 = dv_30
        rg_30 = False
        rb_30 = False
        rt_30 = False
        w_30 = None
        if w_31:
            v_31 = dv_31
            rg_31 = False
            rb_31 = False
            rt_31 = False
            w_31 = None
            move(East)
            move(South)
        else:
            move(South)
            v_31()
            move(East)
    elif st_31 == 2 and st_30 != 2 and not w_31:
        move(South)
        v_31()
        move(East)
    else:
        move(East)
        v_30()
        if act_31:
            move(West)
            move(South)
            v_31()
            move(East)
        else:
            v_31 = dv_31
            rg_31 = False
            rb_31 = False
            rt_31 = False
            w_31 = None
            move(South)
    v_32()
    move(East)
    v_33()
    if act_34:
        move(East)
        v_34()
        if act_35:
            move(West)
            move(North)
            v_35()
            move(East)
        else:
            v_35 = dv_35
            rg_35 = False
            rb_35 = False
            rt_35 = False
            w_35 = None
            move(North)
    elif act_35:
        v_34 = dv_34
        rg_34 = False
        rb_34 = False
        rt_34 = False
        w_34 = None
        move(North)
        v_35()
        move(East)
    elif w_34:
        v_34 = dv_34
        rg_34 = False
        rb_34 = False
        rt_34 = False
        w_34 = None
        if w_35:
            v_35 = dv_35
            rg_35 = False
            rb_35 = False
            rt_35 = False
            w_35 = None
            move(East)
            move(North)
        else:
            move(North)
            v_35()
            move(East)
    elif st_35 == 2 and st_34 != 2 and not w_35:
        move(North)
        v_35()
        move(East)
    else:
        move(East)
        v_34()
        if act_35:
            move(West)
            move(North)
            v_35()
            move(East)
        else:
            v_35 = dv_35
            rg_35 = False
            rb_35 = False
            rt_35 = False
            w_35 = None
            move(North)
    v_36()
    move(East)
    v_37()
    if act_38:
        move(East)
        v_38()
        if act_39:
            move(West)
            move(North)
            v_39()
            move(East)
        else:
            v_39 = dv_39
            rg_39 = False
            rb_39 = False
            rt_39 = False
            w_39 = None
            move(North)
    elif act_39:
        v_38 = dv_38
        rg_38 = False
        rb_38 = False
        rt_38 = False
        w_38 = None
        move(North)
        v_39()
        move(East)
    elif w_38:
        v_38 = dv_38
        rg_38 = False
        rb_38 = False
        rt_38 = False
        w_38 = None
        if w_39:
            v_39 = dv_39
            rg_39 = False
            rb_39 = False
            rt_39 = False
            w_39 = None
            move(East)
            move(North)
        else:
            move(North)
            v_39()
            move(East)
    elif st_39 == 2 and st_38 != 2 and not w_39:
        move(North)
        v_39()
        move(East)
    else:
        move(East)
        v_38()
        if act_39:
            move(West)
            move(North)
            v_39()
            move(East)
        else:
            v_39 = dv_39
            rg_39 = False
            rb_39 = False
            rt_39 = False
            w_39 = None
            move(North)
    v_40()
    move(East)
    v_41()
    if act_42:
        move(East)
        v_42()
        if act_43:
            move(West)
            move(North)
            v_43()
            move(East)
        else:
            v_43 = dv_43
            rg_43 = False
            rb_43 = False
            rt_43 = False
            w_43 = None
            move(North)
    elif act_43:
        v_42 = dv_42
        rg_42 = False
        rb_42 = False
        rt_42 = False
        w_42 = None
        move(North)
        v_43()
        move(East)
    elif w_42:
        v_42 = dv_42
        rg_42 = False
        rb_42 = False
        rt_42 = False
        w_42 = None
        if w_43:
            v_43 = dv_43
            rg_43 = False
            rb_43 = False
            rt_43 = False
            w_43 = None
            move(East)
            move(North)
        else:
            move(North)
            v_43()
            move(East)
    elif st_43 == 2 and st_42 != 2 and not w_43:
        move(North)
        v_43()
        move(East)
    else:
        move(East)
        v_42()
        if act_43:
            move(West)
            move(North)
            v_43()
            move(East)
        else:
            v_43 = dv_43
            rg_43 = False
            rb_43 = False
            rt_43 = False
            w_43 = None
            move(North)
    v_44()
    move(East)
    v_45()
    if act_46:
        move(East)
        v_46()
        if act_47:
            move(West)
            move(South)
            v_47()
            move(East)
        else:
            v_47 = dv_47
            rg_47 = False
            rb_47 = False
            rt_47 = False
            w_47 = None
            move(South)
    elif act_47:
        v_46 = dv_46
        rg_46 = False
        rb_46 = False
        rt_46 = False
        w_46 = None
        move(South)
        v_47()
        move(East)
    elif w_46:
        v_46 = dv_46
        rg_46 = False
        rb_46 = False
        rt_46 = False
        w_46 = None
        if w_47:
            v_47 = dv_47
            rg_47 = False
            rb_47 = False
            rt_47 = False
            w_47 = None
            move(East)
            move(South)
        else:
            move(South)
            v_47()
            move(East)
    elif st_47 == 2 and st_46 != 2 and not w_47:
        move(South)
        v_47()
        move(East)
    else:
        move(East)
        v_46()
        if act_47:
            move(West)
            move(South)
            v_47()
            move(East)
        else:
            v_47 = dv_47
            rg_47 = False
            rb_47 = False
            rt_47 = False
            w_47 = None
            move(South)
    v_48()
    move(East)
    v_49()
    if act_50:
        move(East)
        v_50()
        if act_51:
            move(West)
            move(North)
            v_51()
            move(East)
        else:
            v_51 = dv_51
            rg_51 = False
            rb_51 = False
            rt_51 = False
            w_51 = None
            move(North)
    elif act_51:
        v_50 = dv_50
        rg_50 = False
        rb_50 = False
        rt_50 = False
        w_50 = None
        move(North)
        v_51()
        move(East)
    elif w_50:
        v_50 = dv_50
        rg_50 = False
        rb_50 = False
        rt_50 = False
        w_50 = None
        if w_51:
            v_51 = dv_51
            rg_51 = False
            rb_51 = False
            rt_51 = False
            w_51 = None
            move(East)
            move(North)
        else:
            move(North)
            v_51()
            move(East)
    elif st_51 == 2 and st_50 != 2 and not w_51:
        move(North)
        v_51()
        move(East)
    else:
        move(East)
        v_50()
        if act_51:
            move(West)
            move(North)
            v_51()
            move(East)
        else:
            v_51 = dv_51
            rg_51 = False
            rb_51 = False
            rt_51 = False
            w_51 = None
            move(North)
    v_52()
    move(East)
    v_53()
    if act_54:
        move(East)
        v_54()
        if act_55:
            move(West)
            move(North)
            v_55()
            move(East)
        else:
            v_55 = dv_55
            rg_55 = False
            rb_55 = False
            rt_55 = False
            w_55 = None
            move(North)
    elif act_55:
        v_54 = dv_54
        rg_54 = False
        rb_54 = False
        rt_54 = False
        w_54 = None
        move(North)
        v_55()
        move(East)
    elif w_54:
        v_54 = dv_54
        rg_54 = False
        rb_54 = False
        rt_54 = False
        w_54 = None
        if w_55:
            v_55 = dv_55
            rg_55 = False
            rb_55 = False
            rt_55 = False
            w_55 = None
            move(East)
            move(North)
        else:
            move(North)
            v_55()
            move(East)
    elif st_55 == 2 and st_54 != 2 and not w_55:
        move(North)
        v_55()
        move(East)
    else:
        move(East)
        v_54()
        if act_55:
            move(West)
            move(North)
            v_55()
            move(East)
        else:
            v_55 = dv_55
            rg_55 = False
            rb_55 = False
            rt_55 = False
            w_55 = None
            move(North)
    v_56()
    move(East)
    v_57()
    if act_58:
        move(East)
        v_58()
        if act_59:
            move(West)
            move(North)
            v_59()
            move(East)
        else:
            v_59 = dv_59
            rg_59 = False
            rb_59 = False
            rt_59 = False
            w_59 = None
            move(North)
    elif act_59:
        v_58 = dv_58
        rg_58 = False
        rb_58 = False
        rt_58 = False
        w_58 = None
        move(North)
        v_59()
        move(East)
    elif w_58:
        v_58 = dv_58
        rg_58 = False
        rb_58 = False
        rt_58 = False
        w_58 = None
        if w_59:
            v_59 = dv_59
            rg_59 = False
            rb_59 = False
            rt_59 = False
            w_59 = None
            move(East)
            move(North)
        else:
            move(North)
            v_59()
            move(East)
    elif st_59 == 2 and st_58 != 2 and not w_59:
        move(North)
        v_59()
        move(East)
    else:
        move(East)
        v_58()
        if act_59:
            move(West)
            move(North)
            v_59()
            move(East)
        else:
            v_59 = dv_59
            rg_59 = False
            rb_59 = False
            rt_59 = False
            w_59 = None
            move(North)
    v_60()
    move(East)
    v_61()
    if act_62:
        move(East)
        v_62()
        if act_63:
            move(West)
            move(South)
            v_63()
            move(East)
        else:
            v_63 = dv_63
            rg_63 = False
            rb_63 = False
            rt_63 = False
            w_63 = None
            move(South)
    elif act_63:
        v_62 = dv_62
        rg_62 = False
        rb_62 = False
        rt_62 = False
        w_62 = None
        move(South)
        v_63()
        move(East)
    elif w_62:
        v_62 = dv_62
        rg_62 = False
        rb_62 = False
        rt_62 = False
        w_62 = None
        if w_63:
            v_63 = dv_63
            rg_63 = False
            rb_63 = False
            rt_63 = False
            w_63 = None
            move(East)
            move(South)
        else:
            move(South)
            v_63()
            move(East)
    elif st_63 == 2 and st_62 != 2 and not w_63:
        move(South)
        v_63()
        move(East)
    else:
        move(East)
        v_62()
        if act_63:
            move(West)
            move(South)
            v_63()
            move(East)
        else:
            v_63 = dv_63
            rg_63 = False
            rb_63 = False
            rt_63 = False
            w_63 = None
            move(South)

def sweep_lap0():
    global wd_0
    global wd_1
    global wd_2
    global wd_3
    global wd_4
    global wd_5
    global wd_6
    global wd_7
    global wd_8
    global wd_9
    global wd_10
    global wd_11
    global wd_12
    global wd_13
    global wd_14
    global wd_15
    global wd_16
    global wd_17
    global wd_18
    global wd_19
    global wd_20
    global wd_21
    global wd_22
    global wd_23
    global wd_24
    global wd_25
    global wd_26
    global wd_27
    global wd_28
    global wd_29
    global wd_30
    global wd_31
    global wd_32
    global wd_33
    global wd_34
    global wd_35
    global wd_36
    global wd_37
    global wd_38
    global wd_39
    global wd_40
    global wd_41
    global wd_42
    global wd_43
    global wd_44
    global wd_45
    global wd_46
    global wd_47
    global wd_48
    global wd_49
    global wd_50
    global wd_51
    global wd_52
    global wd_53
    global wd_54
    global wd_55
    global wd_56
    global wd_57
    global wd_58
    global wd_59
    global wd_60
    global wd_61
    global wd_62
    global wd_63
    v_0()
    if st_0 == 1:
        _w0()
        wd_0 = True
    move(East)
    v_1()
    if st_1 == 1:
        _w0()
        wd_1 = True
    move(East)
    v_2()
    if st_2 == 1:
        _w0()
        wd_2 = True
    move(West)
    move(North)
    v_3()
    if st_3 == 1:
        _w0()
        wd_3 = True
    move(East)
    v_4()
    if st_4 == 1:
        _w0()
        wd_4 = True
    move(East)
    v_5()
    if st_5 == 1:
        _w0()
        wd_5 = True
    move(East)
    v_6()
    if st_6 == 1:
        _w0()
        wd_6 = True
    move(West)
    move(North)
    v_7()
    if st_7 == 1:
        _w0()
        wd_7 = True
    move(East)
    v_8()
    if st_8 == 1:
        _w0()
        wd_8 = True
    move(East)
    v_9()
    if st_9 == 1:
        _w0()
        wd_9 = True
    move(East)
    v_10()
    if st_10 == 1:
        _w0()
        wd_10 = True
    move(West)
    move(North)
    v_11()
    if st_11 == 1:
        _w0()
        wd_11 = True
    move(East)
    v_12()
    if st_12 == 1:
        _w0()
        wd_12 = True
    move(East)
    v_13()
    if st_13 == 1:
        _w0()
        wd_13 = True
    move(East)
    v_14()
    if st_14 == 1:
        _w0()
        wd_14 = True
    move(West)
    move(South)
    v_15()
    if st_15 == 1:
        _w0()
        wd_15 = True
    move(East)
    v_16()
    if st_16 == 1:
        _w0()
        wd_16 = True
    move(East)
    v_17()
    if st_17 == 1:
        _w0()
        wd_17 = True
    move(East)
    v_18()
    if st_18 == 1:
        _w0()
        wd_18 = True
    move(West)
    move(North)
    v_19()
    if st_19 == 1:
        _w0()
        wd_19 = True
    move(East)
    v_20()
    if st_20 == 1:
        _w0()
        wd_20 = True
    move(East)
    v_21()
    if st_21 == 1:
        _w0()
        wd_21 = True
    move(East)
    v_22()
    if st_22 == 1:
        _w0()
        wd_22 = True
    move(West)
    move(North)
    v_23()
    if st_23 == 1:
        _w0()
        wd_23 = True
    move(East)
    v_24()
    if st_24 == 1:
        _w0()
        wd_24 = True
    move(East)
    v_25()
    if st_25 == 1:
        _w0()
        wd_25 = True
    move(East)
    v_26()
    if st_26 == 1:
        _w0()
        wd_26 = True
    move(West)
    move(North)
    v_27()
    if st_27 == 1:
        _w0()
        wd_27 = True
    move(East)
    v_28()
    if st_28 == 1:
        _w0()
        wd_28 = True
    move(East)
    v_29()
    if st_29 == 1:
        _w0()
        wd_29 = True
    move(East)
    v_30()
    if st_30 == 1:
        _w0()
        wd_30 = True
    move(West)
    move(South)
    v_31()
    if st_31 == 1:
        _w0()
        wd_31 = True
    move(East)
    v_32()
    if st_32 == 1:
        _w0()
        wd_32 = True
    move(East)
    v_33()
    if st_33 == 1:
        _w0()
        wd_33 = True
    move(East)
    v_34()
    if st_34 == 1:
        _w0()
        wd_34 = True
    move(West)
    move(North)
    v_35()
    if st_35 == 1:
        _w0()
        wd_35 = True
    move(East)
    v_36()
    if st_36 == 1:
        _w0()
        wd_36 = True
    move(East)
    v_37()
    if st_37 == 1:
        _w0()
        wd_37 = True
    move(East)
    v_38()
    if st_38 == 1:
        _w0()
        wd_38 = True
    move(West)
    move(North)
    v_39()
    if st_39 == 1:
        _w0()
        wd_39 = True
    move(East)
    v_40()
    if st_40 == 1:
        _w0()
        wd_40 = True
    move(East)
    v_41()
    if st_41 == 1:
        _w0()
        wd_41 = True
    move(East)
    v_42()
    if st_42 == 1:
        _w0()
        wd_42 = True
    move(West)
    move(North)
    v_43()
    if st_43 == 1:
        _w0()
        wd_43 = True
    move(East)
    v_44()
    if st_44 == 1:
        _w0()
        wd_44 = True
    move(East)
    v_45()
    if st_45 == 1:
        _w0()
        wd_45 = True
    move(East)
    v_46()
    if st_46 == 1:
        _w0()
        wd_46 = True
    move(West)
    move(South)
    v_47()
    if st_47 == 1:
        _w0()
        wd_47 = True
    move(East)
    v_48()
    if st_48 == 1:
        _w0()
        wd_48 = True
    move(East)
    v_49()
    if st_49 == 1:
        _w0()
        wd_49 = True
    move(East)
    v_50()
    if st_50 == 1:
        _w0()
        wd_50 = True
    move(West)
    move(North)
    v_51()
    if st_51 == 1:
        _w0()
        wd_51 = True
    move(East)
    v_52()
    if st_52 == 1:
        _w0()
        wd_52 = True
    move(East)
    v_53()
    if st_53 == 1:
        _w0()
        wd_53 = True
    move(East)
    v_54()
    if st_54 == 1:
        _w0()
        wd_54 = True
    move(West)
    move(North)
    v_55()
    if st_55 == 1:
        _w0()
        wd_55 = True
    move(East)
    v_56()
    if st_56 == 1:
        _w0()
        wd_56 = True
    move(East)
    v_57()
    if st_57 == 1:
        _w0()
        wd_57 = True
    move(East)
    v_58()
    if st_58 == 1:
        _w0()
        wd_58 = True
    move(West)
    move(North)
    v_59()
    if st_59 == 1:
        _w0()
        wd_59 = True
    move(East)
    v_60()
    if st_60 == 1:
        _w0()
        wd_60 = True
    move(East)
    v_61()
    if st_61 == 1:
        _w0()
        wd_61 = True
    move(East)
    v_62()
    if st_62 == 1:
        _w0()
        wd_62 = True
    move(West)
    move(South)
    v_63()
    if st_63 == 1:
        _w0()
        wd_63 = True
    move(East)

def sweep_lap1():
    if not wd_0:
        use_item(WATER, 4)
    v_0()
    move(East)
    if not wd_1:
        use_item(WATER, 4)
    v_1()
    move(East)
    if not wd_2:
        use_item(WATER, 4)
    v_2()
    move(West)
    move(North)
    if not wd_3:
        use_item(WATER, 4)
    v_3()
    move(East)
    if not wd_4:
        use_item(WATER, 4)
    v_4()
    move(East)
    if not wd_5:
        use_item(WATER, 4)
    v_5()
    move(East)
    if not wd_6:
        use_item(WATER, 4)
    v_6()
    move(West)
    move(North)
    if not wd_7:
        use_item(WATER, 4)
    v_7()
    move(East)
    if not wd_8:
        use_item(WATER, 4)
    v_8()
    move(East)
    if not wd_9:
        use_item(WATER, 4)
    v_9()
    move(East)
    if not wd_10:
        use_item(WATER, 4)
    v_10()
    move(West)
    move(North)
    if not wd_11:
        use_item(WATER, 4)
    v_11()
    move(East)
    if not wd_12:
        use_item(WATER, 4)
    v_12()
    move(East)
    if not wd_13:
        use_item(WATER, 4)
    v_13()
    move(East)
    if not wd_14:
        use_item(WATER, 4)
    v_14()
    move(West)
    move(South)
    if not wd_15:
        use_item(WATER, 4)
    v_15()
    move(East)
    if not wd_16:
        use_item(WATER, 4)
    v_16()
    move(East)
    if not wd_17:
        use_item(WATER, 4)
    v_17()
    move(East)
    if not wd_18:
        use_item(WATER, 4)
    v_18()
    move(West)
    move(North)
    if not wd_19:
        use_item(WATER, 4)
    v_19()
    move(East)
    if not wd_20:
        use_item(WATER, 4)
    v_20()
    move(East)
    if not wd_21:
        use_item(WATER, 4)
    v_21()
    move(East)
    if not wd_22:
        use_item(WATER, 4)
    v_22()
    move(West)
    move(North)
    if not wd_23:
        use_item(WATER, 4)
    v_23()
    move(East)
    if not wd_24:
        use_item(WATER, 4)
    v_24()
    move(East)
    if not wd_25:
        use_item(WATER, 4)
    v_25()
    move(East)
    if not wd_26:
        use_item(WATER, 4)
    v_26()
    move(West)
    move(North)
    if not wd_27:
        use_item(WATER, 4)
    v_27()
    move(East)
    if not wd_28:
        use_item(WATER, 4)
    v_28()
    move(East)
    if not wd_29:
        use_item(WATER, 4)
    v_29()
    move(East)
    if not wd_30:
        use_item(WATER, 4)
    v_30()
    move(West)
    move(South)
    if not wd_31:
        use_item(WATER, 4)
    v_31()
    move(East)
    if not wd_32:
        use_item(WATER, 4)
    v_32()
    move(East)
    if not wd_33:
        use_item(WATER, 4)
    v_33()
    move(East)
    if not wd_34:
        use_item(WATER, 4)
    v_34()
    move(West)
    move(North)
    if not wd_35:
        use_item(WATER, 4)
    v_35()
    move(East)
    if not wd_36:
        use_item(WATER, 4)
    v_36()
    move(East)
    if not wd_37:
        use_item(WATER, 4)
    v_37()
    move(East)
    if not wd_38:
        use_item(WATER, 4)
    v_38()
    move(West)
    move(North)
    if not wd_39:
        use_item(WATER, 4)
    v_39()
    move(East)
    if not wd_40:
        use_item(WATER, 4)
    v_40()
    move(East)
    if not wd_41:
        use_item(WATER, 4)
    v_41()
    move(East)
    if not wd_42:
        use_item(WATER, 4)
    v_42()
    move(West)
    move(North)
    if not wd_43:
        use_item(WATER, 4)
    v_43()
    move(East)
    if not wd_44:
        use_item(WATER, 4)
    v_44()
    move(East)
    if not wd_45:
        use_item(WATER, 4)
    v_45()
    move(East)
    if not wd_46:
        use_item(WATER, 4)
    v_46()
    move(West)
    move(South)
    if not wd_47:
        use_item(WATER, 4)
    v_47()
    move(East)
    if not wd_48:
        use_item(WATER, 4)
    v_48()
    move(East)
    if not wd_49:
        use_item(WATER, 4)
    v_49()
    move(East)
    if not wd_50:
        use_item(WATER, 4)
    v_50()
    move(West)
    move(North)
    if not wd_51:
        use_item(WATER, 4)
    v_51()
    move(East)
    if not wd_52:
        use_item(WATER, 4)
    v_52()
    move(East)
    if not wd_53:
        use_item(WATER, 4)
    v_53()
    move(East)
    if not wd_54:
        use_item(WATER, 4)
    v_54()
    move(West)
    move(North)
    if not wd_55:
        use_item(WATER, 4)
    v_55()
    move(East)
    if not wd_56:
        use_item(WATER, 4)
    v_56()
    move(East)
    if not wd_57:
        use_item(WATER, 4)
    v_57()
    move(East)
    if not wd_58:
        use_item(WATER, 4)
    v_58()
    move(West)
    move(North)
    if not wd_59:
        use_item(WATER, 4)
    v_59()
    move(East)
    if not wd_60:
        use_item(WATER, 4)
    v_60()
    move(East)
    if not wd_61:
        use_item(WATER, 4)
    v_61()
    move(East)
    if not wd_62:
        use_item(WATER, 4)
    v_62()
    move(West)
    move(South)
    if not wd_63:
        use_item(WATER, 4)
    v_63()
    move(East)

def sweep_tail():
    global rg_2
    global rb_2
    global rt_2
    global w_2
    global rg_3
    global rb_3
    global rt_3
    global w_3
    global rg_6
    global rb_6
    global rt_6
    global w_6
    global rg_7
    global rb_7
    global rt_7
    global w_7
    global rg_10
    global rb_10
    global rt_10
    global w_10
    global rg_11
    global rb_11
    global rt_11
    global w_11
    global rg_14
    global rb_14
    global rt_14
    global w_14
    global rg_15
    global rb_15
    global rt_15
    global w_15
    global rg_18
    global rb_18
    global rt_18
    global w_18
    global rg_19
    global rb_19
    global rt_19
    global w_19
    global rg_22
    global rb_22
    global rt_22
    global w_22
    global rg_23
    global rb_23
    global rt_23
    global w_23
    global rg_26
    global rb_26
    global rt_26
    global w_26
    global rg_27
    global rb_27
    global rt_27
    global w_27
    global rg_30
    global rb_30
    global rt_30
    global w_30
    global rg_31
    global rb_31
    global rt_31
    global w_31
    global rg_34
    global rb_34
    global rt_34
    global w_34
    global rg_35
    global rb_35
    global rt_35
    global w_35
    global rg_38
    global rb_38
    global rt_38
    global w_38
    global rg_39
    global rb_39
    global rt_39
    global w_39
    global rg_42
    global rb_42
    global rt_42
    global w_42
    global rg_43
    global rb_43
    global rt_43
    global w_43
    global rg_46
    global rb_46
    global rt_46
    global w_46
    global rg_47
    global rb_47
    global rt_47
    global w_47
    global rg_50
    global rb_50
    global rt_50
    global w_50
    global rg_51
    global rb_51
    global rt_51
    global w_51
    global rg_54
    global rb_54
    global rt_54
    global w_54
    global rg_55
    global rb_55
    global rt_55
    global w_55
    global rg_58
    global rb_58
    global rt_58
    global w_58
    global rg_59
    global rb_59
    global rt_59
    global w_59
    global rg_62
    global rb_62
    global rt_62
    global w_62
    global rg_63
    global rb_63
    global rt_63
    global w_63
    if vt_0():
        return True
    move(East)
    if vt_1():
        return True
    if act_2:
        move(East)
        if vt_2():
            return True
        if act_3:
            move(West)
            move(North)
            if vt_3():
                return True
            move(East)
        else:
            rg_3 = False
            rb_3 = False
            rt_3 = False
            w_3 = None
            move(North)
    elif act_3:
        rg_2 = False
        rb_2 = False
        rt_2 = False
        w_2 = None
        move(North)
        if vt_3():
            return True
        move(East)
    elif remaining and not w_2:
        move(East)
        if vt_2():
            return True
        if act_3:
            move(West)
            move(North)
            if vt_3():
                return True
            move(East)
        else:
            rg_3 = False
            rb_3 = False
            rt_3 = False
            w_3 = None
            move(North)
    elif remaining and not w_3:
        rg_2 = False
        rb_2 = False
        rt_2 = False
        w_2 = None
        move(North)
        if vt_3():
            return True
        move(East)
    else:
        rg_2 = False
        rb_2 = False
        rt_2 = False
        w_2 = None
        rg_3 = False
        rb_3 = False
        rt_3 = False
        w_3 = None
        move(East)
        move(North)
    if vt_4():
        return True
    move(East)
    if vt_5():
        return True
    if act_6:
        move(East)
        if vt_6():
            return True
        if act_7:
            move(West)
            move(North)
            if vt_7():
                return True
            move(East)
        else:
            rg_7 = False
            rb_7 = False
            rt_7 = False
            w_7 = None
            move(North)
    elif act_7:
        rg_6 = False
        rb_6 = False
        rt_6 = False
        w_6 = None
        move(North)
        if vt_7():
            return True
        move(East)
    elif remaining and not w_6:
        move(East)
        if vt_6():
            return True
        if act_7:
            move(West)
            move(North)
            if vt_7():
                return True
            move(East)
        else:
            rg_7 = False
            rb_7 = False
            rt_7 = False
            w_7 = None
            move(North)
    elif remaining and not w_7:
        rg_6 = False
        rb_6 = False
        rt_6 = False
        w_6 = None
        move(North)
        if vt_7():
            return True
        move(East)
    else:
        rg_6 = False
        rb_6 = False
        rt_6 = False
        w_6 = None
        rg_7 = False
        rb_7 = False
        rt_7 = False
        w_7 = None
        move(East)
        move(North)
    if vt_8():
        return True
    move(East)
    if vt_9():
        return True
    if act_10:
        move(East)
        if vt_10():
            return True
        if act_11:
            move(West)
            move(North)
            if vt_11():
                return True
            move(East)
        else:
            rg_11 = False
            rb_11 = False
            rt_11 = False
            w_11 = None
            move(North)
    elif act_11:
        rg_10 = False
        rb_10 = False
        rt_10 = False
        w_10 = None
        move(North)
        if vt_11():
            return True
        move(East)
    elif remaining and not w_10:
        move(East)
        if vt_10():
            return True
        if act_11:
            move(West)
            move(North)
            if vt_11():
                return True
            move(East)
        else:
            rg_11 = False
            rb_11 = False
            rt_11 = False
            w_11 = None
            move(North)
    elif remaining and not w_11:
        rg_10 = False
        rb_10 = False
        rt_10 = False
        w_10 = None
        move(North)
        if vt_11():
            return True
        move(East)
    else:
        rg_10 = False
        rb_10 = False
        rt_10 = False
        w_10 = None
        rg_11 = False
        rb_11 = False
        rt_11 = False
        w_11 = None
        move(East)
        move(North)
    if vt_12():
        return True
    move(East)
    if vt_13():
        return True
    if act_14:
        move(East)
        if vt_14():
            return True
        if act_15:
            move(West)
            move(South)
            if vt_15():
                return True
            move(East)
        else:
            rg_15 = False
            rb_15 = False
            rt_15 = False
            w_15 = None
            move(South)
    elif act_15:
        rg_14 = False
        rb_14 = False
        rt_14 = False
        w_14 = None
        move(South)
        if vt_15():
            return True
        move(East)
    elif remaining and not w_14:
        move(East)
        if vt_14():
            return True
        if act_15:
            move(West)
            move(South)
            if vt_15():
                return True
            move(East)
        else:
            rg_15 = False
            rb_15 = False
            rt_15 = False
            w_15 = None
            move(South)
    elif remaining and not w_15:
        rg_14 = False
        rb_14 = False
        rt_14 = False
        w_14 = None
        move(South)
        if vt_15():
            return True
        move(East)
    else:
        rg_14 = False
        rb_14 = False
        rt_14 = False
        w_14 = None
        rg_15 = False
        rb_15 = False
        rt_15 = False
        w_15 = None
        move(East)
        move(South)
    if vt_16():
        return True
    move(East)
    if vt_17():
        return True
    if act_18:
        move(East)
        if vt_18():
            return True
        if act_19:
            move(West)
            move(North)
            if vt_19():
                return True
            move(East)
        else:
            rg_19 = False
            rb_19 = False
            rt_19 = False
            w_19 = None
            move(North)
    elif act_19:
        rg_18 = False
        rb_18 = False
        rt_18 = False
        w_18 = None
        move(North)
        if vt_19():
            return True
        move(East)
    elif remaining and not w_18:
        move(East)
        if vt_18():
            return True
        if act_19:
            move(West)
            move(North)
            if vt_19():
                return True
            move(East)
        else:
            rg_19 = False
            rb_19 = False
            rt_19 = False
            w_19 = None
            move(North)
    elif remaining and not w_19:
        rg_18 = False
        rb_18 = False
        rt_18 = False
        w_18 = None
        move(North)
        if vt_19():
            return True
        move(East)
    else:
        rg_18 = False
        rb_18 = False
        rt_18 = False
        w_18 = None
        rg_19 = False
        rb_19 = False
        rt_19 = False
        w_19 = None
        move(East)
        move(North)
    if vt_20():
        return True
    move(East)
    if vt_21():
        return True
    if act_22:
        move(East)
        if vt_22():
            return True
        if act_23:
            move(West)
            move(North)
            if vt_23():
                return True
            move(East)
        else:
            rg_23 = False
            rb_23 = False
            rt_23 = False
            w_23 = None
            move(North)
    elif act_23:
        rg_22 = False
        rb_22 = False
        rt_22 = False
        w_22 = None
        move(North)
        if vt_23():
            return True
        move(East)
    elif remaining and not w_22:
        move(East)
        if vt_22():
            return True
        if act_23:
            move(West)
            move(North)
            if vt_23():
                return True
            move(East)
        else:
            rg_23 = False
            rb_23 = False
            rt_23 = False
            w_23 = None
            move(North)
    elif remaining and not w_23:
        rg_22 = False
        rb_22 = False
        rt_22 = False
        w_22 = None
        move(North)
        if vt_23():
            return True
        move(East)
    else:
        rg_22 = False
        rb_22 = False
        rt_22 = False
        w_22 = None
        rg_23 = False
        rb_23 = False
        rt_23 = False
        w_23 = None
        move(East)
        move(North)
    if vt_24():
        return True
    move(East)
    if vt_25():
        return True
    if act_26:
        move(East)
        if vt_26():
            return True
        if act_27:
            move(West)
            move(North)
            if vt_27():
                return True
            move(East)
        else:
            rg_27 = False
            rb_27 = False
            rt_27 = False
            w_27 = None
            move(North)
    elif act_27:
        rg_26 = False
        rb_26 = False
        rt_26 = False
        w_26 = None
        move(North)
        if vt_27():
            return True
        move(East)
    elif remaining and not w_26:
        move(East)
        if vt_26():
            return True
        if act_27:
            move(West)
            move(North)
            if vt_27():
                return True
            move(East)
        else:
            rg_27 = False
            rb_27 = False
            rt_27 = False
            w_27 = None
            move(North)
    elif remaining and not w_27:
        rg_26 = False
        rb_26 = False
        rt_26 = False
        w_26 = None
        move(North)
        if vt_27():
            return True
        move(East)
    else:
        rg_26 = False
        rb_26 = False
        rt_26 = False
        w_26 = None
        rg_27 = False
        rb_27 = False
        rt_27 = False
        w_27 = None
        move(East)
        move(North)
    if vt_28():
        return True
    move(East)
    if vt_29():
        return True
    if act_30:
        move(East)
        if vt_30():
            return True
        if act_31:
            move(West)
            move(South)
            if vt_31():
                return True
            move(East)
        else:
            rg_31 = False
            rb_31 = False
            rt_31 = False
            w_31 = None
            move(South)
    elif act_31:
        rg_30 = False
        rb_30 = False
        rt_30 = False
        w_30 = None
        move(South)
        if vt_31():
            return True
        move(East)
    elif remaining and not w_30:
        move(East)
        if vt_30():
            return True
        if act_31:
            move(West)
            move(South)
            if vt_31():
                return True
            move(East)
        else:
            rg_31 = False
            rb_31 = False
            rt_31 = False
            w_31 = None
            move(South)
    elif remaining and not w_31:
        rg_30 = False
        rb_30 = False
        rt_30 = False
        w_30 = None
        move(South)
        if vt_31():
            return True
        move(East)
    else:
        rg_30 = False
        rb_30 = False
        rt_30 = False
        w_30 = None
        rg_31 = False
        rb_31 = False
        rt_31 = False
        w_31 = None
        move(East)
        move(South)
    if vt_32():
        return True
    move(East)
    if vt_33():
        return True
    if act_34:
        move(East)
        if vt_34():
            return True
        if act_35:
            move(West)
            move(North)
            if vt_35():
                return True
            move(East)
        else:
            rg_35 = False
            rb_35 = False
            rt_35 = False
            w_35 = None
            move(North)
    elif act_35:
        rg_34 = False
        rb_34 = False
        rt_34 = False
        w_34 = None
        move(North)
        if vt_35():
            return True
        move(East)
    elif remaining and not w_34:
        move(East)
        if vt_34():
            return True
        if act_35:
            move(West)
            move(North)
            if vt_35():
                return True
            move(East)
        else:
            rg_35 = False
            rb_35 = False
            rt_35 = False
            w_35 = None
            move(North)
    elif remaining and not w_35:
        rg_34 = False
        rb_34 = False
        rt_34 = False
        w_34 = None
        move(North)
        if vt_35():
            return True
        move(East)
    else:
        rg_34 = False
        rb_34 = False
        rt_34 = False
        w_34 = None
        rg_35 = False
        rb_35 = False
        rt_35 = False
        w_35 = None
        move(East)
        move(North)
    if vt_36():
        return True
    move(East)
    if vt_37():
        return True
    if act_38:
        move(East)
        if vt_38():
            return True
        if act_39:
            move(West)
            move(North)
            if vt_39():
                return True
            move(East)
        else:
            rg_39 = False
            rb_39 = False
            rt_39 = False
            w_39 = None
            move(North)
    elif act_39:
        rg_38 = False
        rb_38 = False
        rt_38 = False
        w_38 = None
        move(North)
        if vt_39():
            return True
        move(East)
    elif remaining and not w_38:
        move(East)
        if vt_38():
            return True
        if act_39:
            move(West)
            move(North)
            if vt_39():
                return True
            move(East)
        else:
            rg_39 = False
            rb_39 = False
            rt_39 = False
            w_39 = None
            move(North)
    elif remaining and not w_39:
        rg_38 = False
        rb_38 = False
        rt_38 = False
        w_38 = None
        move(North)
        if vt_39():
            return True
        move(East)
    else:
        rg_38 = False
        rb_38 = False
        rt_38 = False
        w_38 = None
        rg_39 = False
        rb_39 = False
        rt_39 = False
        w_39 = None
        move(East)
        move(North)
    if vt_40():
        return True
    move(East)
    if vt_41():
        return True
    if act_42:
        move(East)
        if vt_42():
            return True
        if act_43:
            move(West)
            move(North)
            if vt_43():
                return True
            move(East)
        else:
            rg_43 = False
            rb_43 = False
            rt_43 = False
            w_43 = None
            move(North)
    elif act_43:
        rg_42 = False
        rb_42 = False
        rt_42 = False
        w_42 = None
        move(North)
        if vt_43():
            return True
        move(East)
    elif remaining and not w_42:
        move(East)
        if vt_42():
            return True
        if act_43:
            move(West)
            move(North)
            if vt_43():
                return True
            move(East)
        else:
            rg_43 = False
            rb_43 = False
            rt_43 = False
            w_43 = None
            move(North)
    elif remaining and not w_43:
        rg_42 = False
        rb_42 = False
        rt_42 = False
        w_42 = None
        move(North)
        if vt_43():
            return True
        move(East)
    else:
        rg_42 = False
        rb_42 = False
        rt_42 = False
        w_42 = None
        rg_43 = False
        rb_43 = False
        rt_43 = False
        w_43 = None
        move(East)
        move(North)
    if vt_44():
        return True
    move(East)
    if vt_45():
        return True
    if act_46:
        move(East)
        if vt_46():
            return True
        if act_47:
            move(West)
            move(South)
            if vt_47():
                return True
            move(East)
        else:
            rg_47 = False
            rb_47 = False
            rt_47 = False
            w_47 = None
            move(South)
    elif act_47:
        rg_46 = False
        rb_46 = False
        rt_46 = False
        w_46 = None
        move(South)
        if vt_47():
            return True
        move(East)
    elif remaining and not w_46:
        move(East)
        if vt_46():
            return True
        if act_47:
            move(West)
            move(South)
            if vt_47():
                return True
            move(East)
        else:
            rg_47 = False
            rb_47 = False
            rt_47 = False
            w_47 = None
            move(South)
    elif remaining and not w_47:
        rg_46 = False
        rb_46 = False
        rt_46 = False
        w_46 = None
        move(South)
        if vt_47():
            return True
        move(East)
    else:
        rg_46 = False
        rb_46 = False
        rt_46 = False
        w_46 = None
        rg_47 = False
        rb_47 = False
        rt_47 = False
        w_47 = None
        move(East)
        move(South)
    if vt_48():
        return True
    move(East)
    if vt_49():
        return True
    if act_50:
        move(East)
        if vt_50():
            return True
        if act_51:
            move(West)
            move(North)
            if vt_51():
                return True
            move(East)
        else:
            rg_51 = False
            rb_51 = False
            rt_51 = False
            w_51 = None
            move(North)
    elif act_51:
        rg_50 = False
        rb_50 = False
        rt_50 = False
        w_50 = None
        move(North)
        if vt_51():
            return True
        move(East)
    elif remaining and not w_50:
        move(East)
        if vt_50():
            return True
        if act_51:
            move(West)
            move(North)
            if vt_51():
                return True
            move(East)
        else:
            rg_51 = False
            rb_51 = False
            rt_51 = False
            w_51 = None
            move(North)
    elif remaining and not w_51:
        rg_50 = False
        rb_50 = False
        rt_50 = False
        w_50 = None
        move(North)
        if vt_51():
            return True
        move(East)
    else:
        rg_50 = False
        rb_50 = False
        rt_50 = False
        w_50 = None
        rg_51 = False
        rb_51 = False
        rt_51 = False
        w_51 = None
        move(East)
        move(North)
    if vt_52():
        return True
    move(East)
    if vt_53():
        return True
    if act_54:
        move(East)
        if vt_54():
            return True
        if act_55:
            move(West)
            move(North)
            if vt_55():
                return True
            move(East)
        else:
            rg_55 = False
            rb_55 = False
            rt_55 = False
            w_55 = None
            move(North)
    elif act_55:
        rg_54 = False
        rb_54 = False
        rt_54 = False
        w_54 = None
        move(North)
        if vt_55():
            return True
        move(East)
    elif remaining and not w_54:
        move(East)
        if vt_54():
            return True
        if act_55:
            move(West)
            move(North)
            if vt_55():
                return True
            move(East)
        else:
            rg_55 = False
            rb_55 = False
            rt_55 = False
            w_55 = None
            move(North)
    elif remaining and not w_55:
        rg_54 = False
        rb_54 = False
        rt_54 = False
        w_54 = None
        move(North)
        if vt_55():
            return True
        move(East)
    else:
        rg_54 = False
        rb_54 = False
        rt_54 = False
        w_54 = None
        rg_55 = False
        rb_55 = False
        rt_55 = False
        w_55 = None
        move(East)
        move(North)
    if vt_56():
        return True
    move(East)
    if vt_57():
        return True
    if act_58:
        move(East)
        if vt_58():
            return True
        if act_59:
            move(West)
            move(North)
            if vt_59():
                return True
            move(East)
        else:
            rg_59 = False
            rb_59 = False
            rt_59 = False
            w_59 = None
            move(North)
    elif act_59:
        rg_58 = False
        rb_58 = False
        rt_58 = False
        w_58 = None
        move(North)
        if vt_59():
            return True
        move(East)
    elif remaining and not w_58:
        move(East)
        if vt_58():
            return True
        if act_59:
            move(West)
            move(North)
            if vt_59():
                return True
            move(East)
        else:
            rg_59 = False
            rb_59 = False
            rt_59 = False
            w_59 = None
            move(North)
    elif remaining and not w_59:
        rg_58 = False
        rb_58 = False
        rt_58 = False
        w_58 = None
        move(North)
        if vt_59():
            return True
        move(East)
    else:
        rg_58 = False
        rb_58 = False
        rt_58 = False
        w_58 = None
        rg_59 = False
        rb_59 = False
        rt_59 = False
        w_59 = None
        move(East)
        move(North)
    if vt_60():
        return True
    move(East)
    if vt_61():
        return True
    if act_62:
        move(East)
        if vt_62():
            return True
        if act_63:
            move(West)
            move(South)
            if vt_63():
                return True
            move(East)
        else:
            rg_63 = False
            rb_63 = False
            rt_63 = False
            w_63 = None
            move(South)
    elif act_63:
        rg_62 = False
        rb_62 = False
        rt_62 = False
        w_62 = None
        move(South)
        if vt_63():
            return True
        move(East)
    elif remaining and not w_62:
        move(East)
        if vt_62():
            return True
        if act_63:
            move(West)
            move(South)
            if vt_63():
                return True
            move(East)
        else:
            rg_63 = False
            rb_63 = False
            rt_63 = False
            w_63 = None
            move(South)
    elif remaining and not w_63:
        rg_62 = False
        rb_62 = False
        rt_62 = False
        w_62 = None
        move(South)
        if vt_63():
            return True
        move(East)
    else:
        rg_62 = False
        rb_62 = False
        rt_62 = False
        w_62 = None
        rg_63 = False
        rb_63 = False
        rt_63 = False
        w_63 = None
        move(East)
        move(South)
    return False

def g_n_0():
    _harv()
    _pc()

def g_g_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    _harv()
    plant(GRASS)
    v_0 = sg_n_0
    og_0 = noop_sg_0
    ob_0 = sg_b_0
    ot_0 = sg_t_0
    st_0 = 2
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def g_b_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    _harv()
    plant(BUSH)
    v_0 = sh_n_0
    og_0 = sh_g_0
    ob_0 = noop_sh_0
    ot_0 = sb_t_0
    st_0 = 3
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def g_t_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    _harv()
    plant(TREE)
    v_0 = sh_n_0
    og_0 = sh_g_0
    ob_0 = st_b_0
    ot_0 = noop_sh_0
    st_0 = 4
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def sg_n_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global st_0
    _pc()
    v_0 = g_n_0
    og_0 = g_g_0
    ob_0 = g_b_0
    ot_0 = g_t_0
    st_0 = 1

def noop_sg_0():
    global v_0
    global rg_0
    global rb_0
    global rt_0
    global w_0
    v_0 = sg_n_0
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def sg_b_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    plant(BUSH)
    v_0 = sh_n_0
    og_0 = sh_g_0
    ob_0 = noop_sh_0
    ot_0 = sb_t_0
    st_0 = 3
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def sg_t_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    plant(TREE)
    v_0 = sh_n_0
    og_0 = sh_g_0
    ob_0 = st_b_0
    ot_0 = noop_sh_0
    st_0 = 4
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def sh_n_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global st_0
    harvest()
    _pc()
    v_0 = g_n_0
    og_0 = g_g_0
    ob_0 = g_b_0
    ot_0 = g_t_0
    st_0 = 1

def sh_g_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    till()
    v_0 = gr_n_0
    og_0 = noop_gr_0
    ob_0 = gg_b_0
    ot_0 = gg_t_0
    st_0 = 0
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def noop_sh_0():
    global v_0
    global rg_0
    global rb_0
    global rt_0
    global w_0
    v_0 = sh_n_0
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def sb_t_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    harvest()
    plant(TREE)
    v_0 = sh_n_0
    og_0 = sh_g_0
    ob_0 = st_b_0
    ot_0 = noop_sh_0
    st_0 = 4
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def st_b_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    harvest()
    plant(BUSH)
    v_0 = sh_n_0
    og_0 = sh_g_0
    ob_0 = noop_sh_0
    ot_0 = sb_t_0
    st_0 = 3
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def gr_n_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global st_0
    till()
    _pc()
    v_0 = g_n_0
    og_0 = g_g_0
    ob_0 = g_b_0
    ot_0 = g_t_0
    st_0 = 1

def noop_gr_0():
    global v_0
    global rg_0
    global rb_0
    global rt_0
    global w_0
    v_0 = gr_n_0
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def gg_b_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    plant(BUSH)
    v_0 = gr_n_0
    og_0 = gh_g_0
    ob_0 = noop_gr_0
    ot_0 = gb_t_0
    st_0 = 5
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def gg_t_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    plant(TREE)
    v_0 = gr_n_0
    og_0 = gh_g_0
    ob_0 = gt_b_0
    ot_0 = noop_gr_0
    st_0 = 6
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def gh_g_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    harvest()
    v_0 = gr_n_0
    og_0 = noop_gr_0
    ob_0 = gg_b_0
    ot_0 = gg_t_0
    st_0 = 0
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def gb_t_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    harvest()
    plant(TREE)
    v_0 = gr_n_0
    og_0 = gh_g_0
    ob_0 = gt_b_0
    ot_0 = noop_gr_0
    st_0 = 6
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def gt_b_0():
    global v_0
    global og_0
    global ob_0
    global ot_0
    global rg_0
    global rb_0
    global rt_0
    global st_0
    global w_0
    harvest()
    plant(BUSH)
    v_0 = gr_n_0
    og_0 = gh_g_0
    ob_0 = noop_gr_0
    ot_0 = gb_t_0
    st_0 = 5
    rg_0 = False
    rb_0 = False
    rt_0 = False
    w_0 = None

def vt_0():
    global st_0
    global w_0
    global rg_0
    global rb_0
    global rt_0
    c = w_0
    if c:
        w_0 = None
        rg_0 = False
        rb_0 = False
        rt_0 = False
    ns = _vt_body(st_0, c)
    if ns < 0:
        return True
    st_0 = ns
    return False

def g_n_1():
    _harv()
    _pc()

def g_g_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    _harv()
    plant(GRASS)
    v_1 = sg_n_1
    og_1 = noop_sg_1
    ob_1 = sg_b_1
    ot_1 = sg_t_1
    st_1 = 2
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def g_b_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    _harv()
    plant(BUSH)
    v_1 = sh_n_1
    og_1 = sh_g_1
    ob_1 = noop_sh_1
    ot_1 = sb_t_1
    st_1 = 3
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def g_t_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    _harv()
    plant(TREE)
    v_1 = sh_n_1
    og_1 = sh_g_1
    ob_1 = st_b_1
    ot_1 = noop_sh_1
    st_1 = 4
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def sg_n_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global st_1
    _pc()
    v_1 = g_n_1
    og_1 = g_g_1
    ob_1 = g_b_1
    ot_1 = g_t_1
    st_1 = 1

def noop_sg_1():
    global v_1
    global rg_1
    global rb_1
    global rt_1
    global w_1
    v_1 = sg_n_1
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def sg_b_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    plant(BUSH)
    v_1 = sh_n_1
    og_1 = sh_g_1
    ob_1 = noop_sh_1
    ot_1 = sb_t_1
    st_1 = 3
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def sg_t_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    plant(TREE)
    v_1 = sh_n_1
    og_1 = sh_g_1
    ob_1 = st_b_1
    ot_1 = noop_sh_1
    st_1 = 4
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def sh_n_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global st_1
    harvest()
    _pc()
    v_1 = g_n_1
    og_1 = g_g_1
    ob_1 = g_b_1
    ot_1 = g_t_1
    st_1 = 1

def sh_g_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    till()
    v_1 = gr_n_1
    og_1 = noop_gr_1
    ob_1 = gg_b_1
    ot_1 = gg_t_1
    st_1 = 0
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def noop_sh_1():
    global v_1
    global rg_1
    global rb_1
    global rt_1
    global w_1
    v_1 = sh_n_1
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def sb_t_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    harvest()
    plant(TREE)
    v_1 = sh_n_1
    og_1 = sh_g_1
    ob_1 = st_b_1
    ot_1 = noop_sh_1
    st_1 = 4
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def st_b_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    harvest()
    plant(BUSH)
    v_1 = sh_n_1
    og_1 = sh_g_1
    ob_1 = noop_sh_1
    ot_1 = sb_t_1
    st_1 = 3
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def gr_n_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global st_1
    till()
    _pc()
    v_1 = g_n_1
    og_1 = g_g_1
    ob_1 = g_b_1
    ot_1 = g_t_1
    st_1 = 1

def noop_gr_1():
    global v_1
    global rg_1
    global rb_1
    global rt_1
    global w_1
    v_1 = gr_n_1
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def gg_b_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    plant(BUSH)
    v_1 = gr_n_1
    og_1 = gh_g_1
    ob_1 = noop_gr_1
    ot_1 = gb_t_1
    st_1 = 5
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def gg_t_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    plant(TREE)
    v_1 = gr_n_1
    og_1 = gh_g_1
    ob_1 = gt_b_1
    ot_1 = noop_gr_1
    st_1 = 6
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def gh_g_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    harvest()
    v_1 = gr_n_1
    og_1 = noop_gr_1
    ob_1 = gg_b_1
    ot_1 = gg_t_1
    st_1 = 0
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def gb_t_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    harvest()
    plant(TREE)
    v_1 = gr_n_1
    og_1 = gh_g_1
    ob_1 = gt_b_1
    ot_1 = noop_gr_1
    st_1 = 6
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def gt_b_1():
    global v_1
    global og_1
    global ob_1
    global ot_1
    global rg_1
    global rb_1
    global rt_1
    global st_1
    global w_1
    harvest()
    plant(BUSH)
    v_1 = gr_n_1
    og_1 = gh_g_1
    ob_1 = noop_gr_1
    ot_1 = gb_t_1
    st_1 = 5
    rg_1 = False
    rb_1 = False
    rt_1 = False
    w_1 = None

def vt_1():
    global st_1
    global w_1
    global rg_1
    global rb_1
    global rt_1
    c = w_1
    if c:
        w_1 = None
        rg_1 = False
        rb_1 = False
        rt_1 = False
    ns = _vt_body(st_1, c)
    if ns < 0:
        return True
    st_1 = ns
    return False

def g_n_2():
    _harv()
    _pc()

def g_g_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    _harv()
    plant(GRASS)
    v_2 = sg_n_2
    og_2 = noop_sg_2
    ob_2 = sg_b_2
    ot_2 = sg_t_2
    st_2 = 2
    dv_2 = sg_n_2
    act_2 = False
    ag_2 = False
    ab_2 = True
    at_2 = True
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def g_b_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    _harv()
    plant(BUSH)
    v_2 = sh_n_2
    og_2 = sh_g_2
    ob_2 = noop_sh_2
    ot_2 = sb_t_2
    st_2 = 3
    dv_2 = sh_n_2
    act_2 = False
    ag_2 = True
    ab_2 = False
    at_2 = True
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def g_t_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    _harv()
    plant(TREE)
    v_2 = sh_n_2
    og_2 = sh_g_2
    ob_2 = st_b_2
    ot_2 = noop_sh_2
    st_2 = 4
    dv_2 = sh_n_2
    act_2 = False
    ag_2 = True
    ab_2 = True
    at_2 = False
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def sg_n_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global st_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    _pc()
    v_2 = g_n_2
    og_2 = g_g_2
    ob_2 = g_b_2
    ot_2 = g_t_2
    st_2 = 1
    dv_2 = g_n_2
    act_2 = True
    ag_2 = True
    ab_2 = True
    at_2 = True

def noop_sg_2():
    global v_2
    global rg_2
    global rb_2
    global rt_2
    global w_2
    v_2 = sg_n_2
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def sg_b_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    plant(BUSH)
    v_2 = sh_n_2
    og_2 = sh_g_2
    ob_2 = noop_sh_2
    ot_2 = sb_t_2
    st_2 = 3
    dv_2 = sh_n_2
    act_2 = False
    ag_2 = True
    ab_2 = False
    at_2 = True
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def sg_t_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    plant(TREE)
    v_2 = sh_n_2
    og_2 = sh_g_2
    ob_2 = st_b_2
    ot_2 = noop_sh_2
    st_2 = 4
    dv_2 = sh_n_2
    act_2 = False
    ag_2 = True
    ab_2 = True
    at_2 = False
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def sh_n_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global st_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    harvest()
    _pc()
    v_2 = g_n_2
    og_2 = g_g_2
    ob_2 = g_b_2
    ot_2 = g_t_2
    st_2 = 1
    dv_2 = g_n_2
    act_2 = True
    ag_2 = True
    ab_2 = True
    at_2 = True

def sh_g_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    till()
    v_2 = gr_n_2
    og_2 = noop_gr_2
    ob_2 = gg_b_2
    ot_2 = gg_t_2
    st_2 = 0
    dv_2 = gr_n_2
    act_2 = False
    ag_2 = False
    ab_2 = True
    at_2 = True
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def noop_sh_2():
    global v_2
    global rg_2
    global rb_2
    global rt_2
    global w_2
    v_2 = sh_n_2
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def sb_t_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    harvest()
    plant(TREE)
    v_2 = sh_n_2
    og_2 = sh_g_2
    ob_2 = st_b_2
    ot_2 = noop_sh_2
    st_2 = 4
    dv_2 = sh_n_2
    act_2 = False
    ag_2 = True
    ab_2 = True
    at_2 = False
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def st_b_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    harvest()
    plant(BUSH)
    v_2 = sh_n_2
    og_2 = sh_g_2
    ob_2 = noop_sh_2
    ot_2 = sb_t_2
    st_2 = 3
    dv_2 = sh_n_2
    act_2 = False
    ag_2 = True
    ab_2 = False
    at_2 = True
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def gr_n_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global st_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    till()
    _pc()
    v_2 = g_n_2
    og_2 = g_g_2
    ob_2 = g_b_2
    ot_2 = g_t_2
    st_2 = 1
    dv_2 = g_n_2
    act_2 = True
    ag_2 = True
    ab_2 = True
    at_2 = True

def noop_gr_2():
    global v_2
    global rg_2
    global rb_2
    global rt_2
    global w_2
    v_2 = gr_n_2
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def gg_b_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    plant(BUSH)
    v_2 = gr_n_2
    og_2 = gh_g_2
    ob_2 = noop_gr_2
    ot_2 = gb_t_2
    st_2 = 5
    dv_2 = gr_n_2
    act_2 = False
    ag_2 = True
    ab_2 = False
    at_2 = True
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def gg_t_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    plant(TREE)
    v_2 = gr_n_2
    og_2 = gh_g_2
    ob_2 = gt_b_2
    ot_2 = noop_gr_2
    st_2 = 6
    dv_2 = gr_n_2
    act_2 = False
    ag_2 = True
    ab_2 = True
    at_2 = False
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def gh_g_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    harvest()
    v_2 = gr_n_2
    og_2 = noop_gr_2
    ob_2 = gg_b_2
    ot_2 = gg_t_2
    st_2 = 0
    dv_2 = gr_n_2
    act_2 = False
    ag_2 = False
    ab_2 = True
    at_2 = True
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def gb_t_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    harvest()
    plant(TREE)
    v_2 = gr_n_2
    og_2 = gh_g_2
    ob_2 = gt_b_2
    ot_2 = noop_gr_2
    st_2 = 6
    dv_2 = gr_n_2
    act_2 = False
    ag_2 = True
    ab_2 = True
    at_2 = False
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def gt_b_2():
    global v_2
    global og_2
    global ob_2
    global ot_2
    global rg_2
    global rb_2
    global rt_2
    global st_2
    global w_2
    global act_2
    global dv_2
    global ag_2
    global ab_2
    global at_2
    harvest()
    plant(BUSH)
    v_2 = gr_n_2
    og_2 = gh_g_2
    ob_2 = noop_gr_2
    ot_2 = gb_t_2
    st_2 = 5
    dv_2 = gr_n_2
    act_2 = False
    ag_2 = True
    ab_2 = False
    at_2 = True
    rg_2 = False
    rb_2 = False
    rt_2 = False
    w_2 = None

def vt_2():
    global st_2
    global w_2
    global rg_2
    global rb_2
    global rt_2
    global act_2
    global ag_2
    global ab_2
    global at_2
    c = w_2
    if c:
        w_2 = None
        rg_2 = False
        rb_2 = False
        rt_2 = False
    ns = _vt_body(st_2, c)
    if ns < 0:
        return True
    st_2 = ns
    if ns == 1:
        act_2 = True
        ag_2 = True
        ab_2 = True
        at_2 = True
    else:
        act_2 = False
        if ns == 0 or ns == 2:
            ag_2 = False
            ab_2 = True
            at_2 = True
        elif ns == 3 or ns == 5:
            ag_2 = True
            ab_2 = False
            at_2 = True
        elif ns == 4 or ns == 6:
            ag_2 = True
            ab_2 = True
            at_2 = False
        else:
            ag_2 = True
            ab_2 = True
            at_2 = True
    return False

def g_n_3():
    _harv()
    _pc()

def g_g_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    _harv()
    plant(GRASS)
    v_3 = sg_n_3
    og_3 = noop_sg_3
    ob_3 = sg_b_3
    ot_3 = sg_t_3
    st_3 = 2
    dv_3 = sg_n_3
    act_3 = False
    ag_3 = False
    ab_3 = True
    at_3 = True
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def g_b_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    _harv()
    plant(BUSH)
    v_3 = sh_n_3
    og_3 = sh_g_3
    ob_3 = noop_sh_3
    ot_3 = sb_t_3
    st_3 = 3
    dv_3 = sh_n_3
    act_3 = False
    ag_3 = True
    ab_3 = False
    at_3 = True
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def g_t_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    _harv()
    plant(TREE)
    v_3 = sh_n_3
    og_3 = sh_g_3
    ob_3 = st_b_3
    ot_3 = noop_sh_3
    st_3 = 4
    dv_3 = sh_n_3
    act_3 = False
    ag_3 = True
    ab_3 = True
    at_3 = False
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def sg_n_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global st_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    _pc()
    v_3 = g_n_3
    og_3 = g_g_3
    ob_3 = g_b_3
    ot_3 = g_t_3
    st_3 = 1
    dv_3 = g_n_3
    act_3 = True
    ag_3 = True
    ab_3 = True
    at_3 = True

def noop_sg_3():
    global v_3
    global rg_3
    global rb_3
    global rt_3
    global w_3
    v_3 = sg_n_3
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def sg_b_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    plant(BUSH)
    v_3 = sh_n_3
    og_3 = sh_g_3
    ob_3 = noop_sh_3
    ot_3 = sb_t_3
    st_3 = 3
    dv_3 = sh_n_3
    act_3 = False
    ag_3 = True
    ab_3 = False
    at_3 = True
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def sg_t_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    plant(TREE)
    v_3 = sh_n_3
    og_3 = sh_g_3
    ob_3 = st_b_3
    ot_3 = noop_sh_3
    st_3 = 4
    dv_3 = sh_n_3
    act_3 = False
    ag_3 = True
    ab_3 = True
    at_3 = False
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def sh_n_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global st_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    harvest()
    _pc()
    v_3 = g_n_3
    og_3 = g_g_3
    ob_3 = g_b_3
    ot_3 = g_t_3
    st_3 = 1
    dv_3 = g_n_3
    act_3 = True
    ag_3 = True
    ab_3 = True
    at_3 = True

def sh_g_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    till()
    v_3 = gr_n_3
    og_3 = noop_gr_3
    ob_3 = gg_b_3
    ot_3 = gg_t_3
    st_3 = 0
    dv_3 = gr_n_3
    act_3 = False
    ag_3 = False
    ab_3 = True
    at_3 = True
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def noop_sh_3():
    global v_3
    global rg_3
    global rb_3
    global rt_3
    global w_3
    v_3 = sh_n_3
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def sb_t_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    harvest()
    plant(TREE)
    v_3 = sh_n_3
    og_3 = sh_g_3
    ob_3 = st_b_3
    ot_3 = noop_sh_3
    st_3 = 4
    dv_3 = sh_n_3
    act_3 = False
    ag_3 = True
    ab_3 = True
    at_3 = False
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def st_b_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    harvest()
    plant(BUSH)
    v_3 = sh_n_3
    og_3 = sh_g_3
    ob_3 = noop_sh_3
    ot_3 = sb_t_3
    st_3 = 3
    dv_3 = sh_n_3
    act_3 = False
    ag_3 = True
    ab_3 = False
    at_3 = True
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def gr_n_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global st_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    till()
    _pc()
    v_3 = g_n_3
    og_3 = g_g_3
    ob_3 = g_b_3
    ot_3 = g_t_3
    st_3 = 1
    dv_3 = g_n_3
    act_3 = True
    ag_3 = True
    ab_3 = True
    at_3 = True

def noop_gr_3():
    global v_3
    global rg_3
    global rb_3
    global rt_3
    global w_3
    v_3 = gr_n_3
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def gg_b_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    plant(BUSH)
    v_3 = gr_n_3
    og_3 = gh_g_3
    ob_3 = noop_gr_3
    ot_3 = gb_t_3
    st_3 = 5
    dv_3 = gr_n_3
    act_3 = False
    ag_3 = True
    ab_3 = False
    at_3 = True
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def gg_t_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    plant(TREE)
    v_3 = gr_n_3
    og_3 = gh_g_3
    ob_3 = gt_b_3
    ot_3 = noop_gr_3
    st_3 = 6
    dv_3 = gr_n_3
    act_3 = False
    ag_3 = True
    ab_3 = True
    at_3 = False
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def gh_g_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    harvest()
    v_3 = gr_n_3
    og_3 = noop_gr_3
    ob_3 = gg_b_3
    ot_3 = gg_t_3
    st_3 = 0
    dv_3 = gr_n_3
    act_3 = False
    ag_3 = False
    ab_3 = True
    at_3 = True
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def gb_t_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    harvest()
    plant(TREE)
    v_3 = gr_n_3
    og_3 = gh_g_3
    ob_3 = gt_b_3
    ot_3 = noop_gr_3
    st_3 = 6
    dv_3 = gr_n_3
    act_3 = False
    ag_3 = True
    ab_3 = True
    at_3 = False
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def gt_b_3():
    global v_3
    global og_3
    global ob_3
    global ot_3
    global rg_3
    global rb_3
    global rt_3
    global st_3
    global w_3
    global act_3
    global dv_3
    global ag_3
    global ab_3
    global at_3
    harvest()
    plant(BUSH)
    v_3 = gr_n_3
    og_3 = gh_g_3
    ob_3 = noop_gr_3
    ot_3 = gb_t_3
    st_3 = 5
    dv_3 = gr_n_3
    act_3 = False
    ag_3 = True
    ab_3 = False
    at_3 = True
    rg_3 = False
    rb_3 = False
    rt_3 = False
    w_3 = None

def vt_3():
    global st_3
    global w_3
    global rg_3
    global rb_3
    global rt_3
    global act_3
    global ag_3
    global ab_3
    global at_3
    c = w_3
    if c:
        w_3 = None
        rg_3 = False
        rb_3 = False
        rt_3 = False
    ns = _vt_body(st_3, c)
    if ns < 0:
        return True
    st_3 = ns
    if ns == 1:
        act_3 = True
        ag_3 = True
        ab_3 = True
        at_3 = True
    else:
        act_3 = False
        if ns == 0 or ns == 2:
            ag_3 = False
            ab_3 = True
            at_3 = True
        elif ns == 3 or ns == 5:
            ag_3 = True
            ab_3 = False
            at_3 = True
        elif ns == 4 or ns == 6:
            ag_3 = True
            ab_3 = True
            at_3 = False
        else:
            ag_3 = True
            ab_3 = True
            at_3 = True
    return False

def g_n_4():
    _harv()
    _pc()

def g_g_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    _harv()
    plant(GRASS)
    v_4 = sg_n_4
    og_4 = noop_sg_4
    ob_4 = sg_b_4
    ot_4 = sg_t_4
    st_4 = 2
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def g_b_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    _harv()
    plant(BUSH)
    v_4 = sh_n_4
    og_4 = sh_g_4
    ob_4 = noop_sh_4
    ot_4 = sb_t_4
    st_4 = 3
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def g_t_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    _harv()
    plant(TREE)
    v_4 = sh_n_4
    og_4 = sh_g_4
    ob_4 = st_b_4
    ot_4 = noop_sh_4
    st_4 = 4
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def sg_n_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global st_4
    _pc()
    v_4 = g_n_4
    og_4 = g_g_4
    ob_4 = g_b_4
    ot_4 = g_t_4
    st_4 = 1

def noop_sg_4():
    global v_4
    global rg_4
    global rb_4
    global rt_4
    global w_4
    v_4 = sg_n_4
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def sg_b_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    plant(BUSH)
    v_4 = sh_n_4
    og_4 = sh_g_4
    ob_4 = noop_sh_4
    ot_4 = sb_t_4
    st_4 = 3
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def sg_t_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    plant(TREE)
    v_4 = sh_n_4
    og_4 = sh_g_4
    ob_4 = st_b_4
    ot_4 = noop_sh_4
    st_4 = 4
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def sh_n_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global st_4
    harvest()
    _pc()
    v_4 = g_n_4
    og_4 = g_g_4
    ob_4 = g_b_4
    ot_4 = g_t_4
    st_4 = 1

def sh_g_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    till()
    v_4 = gr_n_4
    og_4 = noop_gr_4
    ob_4 = gg_b_4
    ot_4 = gg_t_4
    st_4 = 0
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def noop_sh_4():
    global v_4
    global rg_4
    global rb_4
    global rt_4
    global w_4
    v_4 = sh_n_4
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def sb_t_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    harvest()
    plant(TREE)
    v_4 = sh_n_4
    og_4 = sh_g_4
    ob_4 = st_b_4
    ot_4 = noop_sh_4
    st_4 = 4
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def st_b_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    harvest()
    plant(BUSH)
    v_4 = sh_n_4
    og_4 = sh_g_4
    ob_4 = noop_sh_4
    ot_4 = sb_t_4
    st_4 = 3
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def gr_n_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global st_4
    till()
    _pc()
    v_4 = g_n_4
    og_4 = g_g_4
    ob_4 = g_b_4
    ot_4 = g_t_4
    st_4 = 1

def noop_gr_4():
    global v_4
    global rg_4
    global rb_4
    global rt_4
    global w_4
    v_4 = gr_n_4
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def gg_b_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    plant(BUSH)
    v_4 = gr_n_4
    og_4 = gh_g_4
    ob_4 = noop_gr_4
    ot_4 = gb_t_4
    st_4 = 5
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def gg_t_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    plant(TREE)
    v_4 = gr_n_4
    og_4 = gh_g_4
    ob_4 = gt_b_4
    ot_4 = noop_gr_4
    st_4 = 6
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def gh_g_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    harvest()
    v_4 = gr_n_4
    og_4 = noop_gr_4
    ob_4 = gg_b_4
    ot_4 = gg_t_4
    st_4 = 0
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def gb_t_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    harvest()
    plant(TREE)
    v_4 = gr_n_4
    og_4 = gh_g_4
    ob_4 = gt_b_4
    ot_4 = noop_gr_4
    st_4 = 6
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def gt_b_4():
    global v_4
    global og_4
    global ob_4
    global ot_4
    global rg_4
    global rb_4
    global rt_4
    global st_4
    global w_4
    harvest()
    plant(BUSH)
    v_4 = gr_n_4
    og_4 = gh_g_4
    ob_4 = noop_gr_4
    ot_4 = gb_t_4
    st_4 = 5
    rg_4 = False
    rb_4 = False
    rt_4 = False
    w_4 = None

def vt_4():
    global st_4
    global w_4
    global rg_4
    global rb_4
    global rt_4
    c = w_4
    if c:
        w_4 = None
        rg_4 = False
        rb_4 = False
        rt_4 = False
    ns = _vt_body(st_4, c)
    if ns < 0:
        return True
    st_4 = ns
    return False

def g_n_5():
    _harv()
    _pc()

def g_g_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    _harv()
    plant(GRASS)
    v_5 = sg_n_5
    og_5 = noop_sg_5
    ob_5 = sg_b_5
    ot_5 = sg_t_5
    st_5 = 2
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def g_b_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    _harv()
    plant(BUSH)
    v_5 = sh_n_5
    og_5 = sh_g_5
    ob_5 = noop_sh_5
    ot_5 = sb_t_5
    st_5 = 3
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def g_t_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    _harv()
    plant(TREE)
    v_5 = sh_n_5
    og_5 = sh_g_5
    ob_5 = st_b_5
    ot_5 = noop_sh_5
    st_5 = 4
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def sg_n_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global st_5
    _pc()
    v_5 = g_n_5
    og_5 = g_g_5
    ob_5 = g_b_5
    ot_5 = g_t_5
    st_5 = 1

def noop_sg_5():
    global v_5
    global rg_5
    global rb_5
    global rt_5
    global w_5
    v_5 = sg_n_5
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def sg_b_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    plant(BUSH)
    v_5 = sh_n_5
    og_5 = sh_g_5
    ob_5 = noop_sh_5
    ot_5 = sb_t_5
    st_5 = 3
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def sg_t_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    plant(TREE)
    v_5 = sh_n_5
    og_5 = sh_g_5
    ob_5 = st_b_5
    ot_5 = noop_sh_5
    st_5 = 4
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def sh_n_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global st_5
    harvest()
    _pc()
    v_5 = g_n_5
    og_5 = g_g_5
    ob_5 = g_b_5
    ot_5 = g_t_5
    st_5 = 1

def sh_g_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    till()
    v_5 = gr_n_5
    og_5 = noop_gr_5
    ob_5 = gg_b_5
    ot_5 = gg_t_5
    st_5 = 0
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def noop_sh_5():
    global v_5
    global rg_5
    global rb_5
    global rt_5
    global w_5
    v_5 = sh_n_5
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def sb_t_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    harvest()
    plant(TREE)
    v_5 = sh_n_5
    og_5 = sh_g_5
    ob_5 = st_b_5
    ot_5 = noop_sh_5
    st_5 = 4
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def st_b_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    harvest()
    plant(BUSH)
    v_5 = sh_n_5
    og_5 = sh_g_5
    ob_5 = noop_sh_5
    ot_5 = sb_t_5
    st_5 = 3
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def gr_n_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global st_5
    till()
    _pc()
    v_5 = g_n_5
    og_5 = g_g_5
    ob_5 = g_b_5
    ot_5 = g_t_5
    st_5 = 1

def noop_gr_5():
    global v_5
    global rg_5
    global rb_5
    global rt_5
    global w_5
    v_5 = gr_n_5
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def gg_b_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    plant(BUSH)
    v_5 = gr_n_5
    og_5 = gh_g_5
    ob_5 = noop_gr_5
    ot_5 = gb_t_5
    st_5 = 5
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def gg_t_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    plant(TREE)
    v_5 = gr_n_5
    og_5 = gh_g_5
    ob_5 = gt_b_5
    ot_5 = noop_gr_5
    st_5 = 6
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def gh_g_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    harvest()
    v_5 = gr_n_5
    og_5 = noop_gr_5
    ob_5 = gg_b_5
    ot_5 = gg_t_5
    st_5 = 0
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def gb_t_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    harvest()
    plant(TREE)
    v_5 = gr_n_5
    og_5 = gh_g_5
    ob_5 = gt_b_5
    ot_5 = noop_gr_5
    st_5 = 6
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def gt_b_5():
    global v_5
    global og_5
    global ob_5
    global ot_5
    global rg_5
    global rb_5
    global rt_5
    global st_5
    global w_5
    harvest()
    plant(BUSH)
    v_5 = gr_n_5
    og_5 = gh_g_5
    ob_5 = noop_gr_5
    ot_5 = gb_t_5
    st_5 = 5
    rg_5 = False
    rb_5 = False
    rt_5 = False
    w_5 = None

def vt_5():
    global st_5
    global w_5
    global rg_5
    global rb_5
    global rt_5
    c = w_5
    if c:
        w_5 = None
        rg_5 = False
        rb_5 = False
        rt_5 = False
    ns = _vt_body(st_5, c)
    if ns < 0:
        return True
    st_5 = ns
    return False

def g_n_6():
    _harv()
    _pc()

def g_g_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    _harv()
    plant(GRASS)
    v_6 = sg_n_6
    og_6 = noop_sg_6
    ob_6 = sg_b_6
    ot_6 = sg_t_6
    st_6 = 2
    dv_6 = sg_n_6
    act_6 = False
    ag_6 = False
    ab_6 = True
    at_6 = True
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def g_b_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    _harv()
    plant(BUSH)
    v_6 = sh_n_6
    og_6 = sh_g_6
    ob_6 = noop_sh_6
    ot_6 = sb_t_6
    st_6 = 3
    dv_6 = sh_n_6
    act_6 = False
    ag_6 = True
    ab_6 = False
    at_6 = True
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def g_t_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    _harv()
    plant(TREE)
    v_6 = sh_n_6
    og_6 = sh_g_6
    ob_6 = st_b_6
    ot_6 = noop_sh_6
    st_6 = 4
    dv_6 = sh_n_6
    act_6 = False
    ag_6 = True
    ab_6 = True
    at_6 = False
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def sg_n_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global st_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    _pc()
    v_6 = g_n_6
    og_6 = g_g_6
    ob_6 = g_b_6
    ot_6 = g_t_6
    st_6 = 1
    dv_6 = g_n_6
    act_6 = True
    ag_6 = True
    ab_6 = True
    at_6 = True

def noop_sg_6():
    global v_6
    global rg_6
    global rb_6
    global rt_6
    global w_6
    v_6 = sg_n_6
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def sg_b_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    plant(BUSH)
    v_6 = sh_n_6
    og_6 = sh_g_6
    ob_6 = noop_sh_6
    ot_6 = sb_t_6
    st_6 = 3
    dv_6 = sh_n_6
    act_6 = False
    ag_6 = True
    ab_6 = False
    at_6 = True
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def sg_t_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    plant(TREE)
    v_6 = sh_n_6
    og_6 = sh_g_6
    ob_6 = st_b_6
    ot_6 = noop_sh_6
    st_6 = 4
    dv_6 = sh_n_6
    act_6 = False
    ag_6 = True
    ab_6 = True
    at_6 = False
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def sh_n_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global st_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    harvest()
    _pc()
    v_6 = g_n_6
    og_6 = g_g_6
    ob_6 = g_b_6
    ot_6 = g_t_6
    st_6 = 1
    dv_6 = g_n_6
    act_6 = True
    ag_6 = True
    ab_6 = True
    at_6 = True

def sh_g_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    till()
    v_6 = gr_n_6
    og_6 = noop_gr_6
    ob_6 = gg_b_6
    ot_6 = gg_t_6
    st_6 = 0
    dv_6 = gr_n_6
    act_6 = False
    ag_6 = False
    ab_6 = True
    at_6 = True
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def noop_sh_6():
    global v_6
    global rg_6
    global rb_6
    global rt_6
    global w_6
    v_6 = sh_n_6
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def sb_t_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    harvest()
    plant(TREE)
    v_6 = sh_n_6
    og_6 = sh_g_6
    ob_6 = st_b_6
    ot_6 = noop_sh_6
    st_6 = 4
    dv_6 = sh_n_6
    act_6 = False
    ag_6 = True
    ab_6 = True
    at_6 = False
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def st_b_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    harvest()
    plant(BUSH)
    v_6 = sh_n_6
    og_6 = sh_g_6
    ob_6 = noop_sh_6
    ot_6 = sb_t_6
    st_6 = 3
    dv_6 = sh_n_6
    act_6 = False
    ag_6 = True
    ab_6 = False
    at_6 = True
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def gr_n_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global st_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    till()
    _pc()
    v_6 = g_n_6
    og_6 = g_g_6
    ob_6 = g_b_6
    ot_6 = g_t_6
    st_6 = 1
    dv_6 = g_n_6
    act_6 = True
    ag_6 = True
    ab_6 = True
    at_6 = True

def noop_gr_6():
    global v_6
    global rg_6
    global rb_6
    global rt_6
    global w_6
    v_6 = gr_n_6
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def gg_b_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    plant(BUSH)
    v_6 = gr_n_6
    og_6 = gh_g_6
    ob_6 = noop_gr_6
    ot_6 = gb_t_6
    st_6 = 5
    dv_6 = gr_n_6
    act_6 = False
    ag_6 = True
    ab_6 = False
    at_6 = True
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def gg_t_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    plant(TREE)
    v_6 = gr_n_6
    og_6 = gh_g_6
    ob_6 = gt_b_6
    ot_6 = noop_gr_6
    st_6 = 6
    dv_6 = gr_n_6
    act_6 = False
    ag_6 = True
    ab_6 = True
    at_6 = False
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def gh_g_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    harvest()
    v_6 = gr_n_6
    og_6 = noop_gr_6
    ob_6 = gg_b_6
    ot_6 = gg_t_6
    st_6 = 0
    dv_6 = gr_n_6
    act_6 = False
    ag_6 = False
    ab_6 = True
    at_6 = True
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def gb_t_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    harvest()
    plant(TREE)
    v_6 = gr_n_6
    og_6 = gh_g_6
    ob_6 = gt_b_6
    ot_6 = noop_gr_6
    st_6 = 6
    dv_6 = gr_n_6
    act_6 = False
    ag_6 = True
    ab_6 = True
    at_6 = False
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def gt_b_6():
    global v_6
    global og_6
    global ob_6
    global ot_6
    global rg_6
    global rb_6
    global rt_6
    global st_6
    global w_6
    global act_6
    global dv_6
    global ag_6
    global ab_6
    global at_6
    harvest()
    plant(BUSH)
    v_6 = gr_n_6
    og_6 = gh_g_6
    ob_6 = noop_gr_6
    ot_6 = gb_t_6
    st_6 = 5
    dv_6 = gr_n_6
    act_6 = False
    ag_6 = True
    ab_6 = False
    at_6 = True
    rg_6 = False
    rb_6 = False
    rt_6 = False
    w_6 = None

def vt_6():
    global st_6
    global w_6
    global rg_6
    global rb_6
    global rt_6
    global act_6
    global ag_6
    global ab_6
    global at_6
    c = w_6
    if c:
        w_6 = None
        rg_6 = False
        rb_6 = False
        rt_6 = False
    ns = _vt_body(st_6, c)
    if ns < 0:
        return True
    st_6 = ns
    if ns == 1:
        act_6 = True
        ag_6 = True
        ab_6 = True
        at_6 = True
    else:
        act_6 = False
        if ns == 0 or ns == 2:
            ag_6 = False
            ab_6 = True
            at_6 = True
        elif ns == 3 or ns == 5:
            ag_6 = True
            ab_6 = False
            at_6 = True
        elif ns == 4 or ns == 6:
            ag_6 = True
            ab_6 = True
            at_6 = False
        else:
            ag_6 = True
            ab_6 = True
            at_6 = True
    return False

def g_n_7():
    _harv()
    _pc()

def g_g_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    _harv()
    plant(GRASS)
    v_7 = sg_n_7
    og_7 = noop_sg_7
    ob_7 = sg_b_7
    ot_7 = sg_t_7
    st_7 = 2
    dv_7 = sg_n_7
    act_7 = False
    ag_7 = False
    ab_7 = True
    at_7 = True
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def g_b_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    _harv()
    plant(BUSH)
    v_7 = sh_n_7
    og_7 = sh_g_7
    ob_7 = noop_sh_7
    ot_7 = sb_t_7
    st_7 = 3
    dv_7 = sh_n_7
    act_7 = False
    ag_7 = True
    ab_7 = False
    at_7 = True
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def g_t_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    _harv()
    plant(TREE)
    v_7 = sh_n_7
    og_7 = sh_g_7
    ob_7 = st_b_7
    ot_7 = noop_sh_7
    st_7 = 4
    dv_7 = sh_n_7
    act_7 = False
    ag_7 = True
    ab_7 = True
    at_7 = False
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def sg_n_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global st_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    _pc()
    v_7 = g_n_7
    og_7 = g_g_7
    ob_7 = g_b_7
    ot_7 = g_t_7
    st_7 = 1
    dv_7 = g_n_7
    act_7 = True
    ag_7 = True
    ab_7 = True
    at_7 = True

def noop_sg_7():
    global v_7
    global rg_7
    global rb_7
    global rt_7
    global w_7
    v_7 = sg_n_7
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def sg_b_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    plant(BUSH)
    v_7 = sh_n_7
    og_7 = sh_g_7
    ob_7 = noop_sh_7
    ot_7 = sb_t_7
    st_7 = 3
    dv_7 = sh_n_7
    act_7 = False
    ag_7 = True
    ab_7 = False
    at_7 = True
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def sg_t_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    plant(TREE)
    v_7 = sh_n_7
    og_7 = sh_g_7
    ob_7 = st_b_7
    ot_7 = noop_sh_7
    st_7 = 4
    dv_7 = sh_n_7
    act_7 = False
    ag_7 = True
    ab_7 = True
    at_7 = False
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def sh_n_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global st_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    harvest()
    _pc()
    v_7 = g_n_7
    og_7 = g_g_7
    ob_7 = g_b_7
    ot_7 = g_t_7
    st_7 = 1
    dv_7 = g_n_7
    act_7 = True
    ag_7 = True
    ab_7 = True
    at_7 = True

def sh_g_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    till()
    v_7 = gr_n_7
    og_7 = noop_gr_7
    ob_7 = gg_b_7
    ot_7 = gg_t_7
    st_7 = 0
    dv_7 = gr_n_7
    act_7 = False
    ag_7 = False
    ab_7 = True
    at_7 = True
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def noop_sh_7():
    global v_7
    global rg_7
    global rb_7
    global rt_7
    global w_7
    v_7 = sh_n_7
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def sb_t_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    harvest()
    plant(TREE)
    v_7 = sh_n_7
    og_7 = sh_g_7
    ob_7 = st_b_7
    ot_7 = noop_sh_7
    st_7 = 4
    dv_7 = sh_n_7
    act_7 = False
    ag_7 = True
    ab_7 = True
    at_7 = False
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def st_b_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    harvest()
    plant(BUSH)
    v_7 = sh_n_7
    og_7 = sh_g_7
    ob_7 = noop_sh_7
    ot_7 = sb_t_7
    st_7 = 3
    dv_7 = sh_n_7
    act_7 = False
    ag_7 = True
    ab_7 = False
    at_7 = True
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def gr_n_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global st_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    till()
    _pc()
    v_7 = g_n_7
    og_7 = g_g_7
    ob_7 = g_b_7
    ot_7 = g_t_7
    st_7 = 1
    dv_7 = g_n_7
    act_7 = True
    ag_7 = True
    ab_7 = True
    at_7 = True

def noop_gr_7():
    global v_7
    global rg_7
    global rb_7
    global rt_7
    global w_7
    v_7 = gr_n_7
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def gg_b_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    plant(BUSH)
    v_7 = gr_n_7
    og_7 = gh_g_7
    ob_7 = noop_gr_7
    ot_7 = gb_t_7
    st_7 = 5
    dv_7 = gr_n_7
    act_7 = False
    ag_7 = True
    ab_7 = False
    at_7 = True
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def gg_t_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    plant(TREE)
    v_7 = gr_n_7
    og_7 = gh_g_7
    ob_7 = gt_b_7
    ot_7 = noop_gr_7
    st_7 = 6
    dv_7 = gr_n_7
    act_7 = False
    ag_7 = True
    ab_7 = True
    at_7 = False
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def gh_g_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    harvest()
    v_7 = gr_n_7
    og_7 = noop_gr_7
    ob_7 = gg_b_7
    ot_7 = gg_t_7
    st_7 = 0
    dv_7 = gr_n_7
    act_7 = False
    ag_7 = False
    ab_7 = True
    at_7 = True
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def gb_t_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    harvest()
    plant(TREE)
    v_7 = gr_n_7
    og_7 = gh_g_7
    ob_7 = gt_b_7
    ot_7 = noop_gr_7
    st_7 = 6
    dv_7 = gr_n_7
    act_7 = False
    ag_7 = True
    ab_7 = True
    at_7 = False
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def gt_b_7():
    global v_7
    global og_7
    global ob_7
    global ot_7
    global rg_7
    global rb_7
    global rt_7
    global st_7
    global w_7
    global act_7
    global dv_7
    global ag_7
    global ab_7
    global at_7
    harvest()
    plant(BUSH)
    v_7 = gr_n_7
    og_7 = gh_g_7
    ob_7 = noop_gr_7
    ot_7 = gb_t_7
    st_7 = 5
    dv_7 = gr_n_7
    act_7 = False
    ag_7 = True
    ab_7 = False
    at_7 = True
    rg_7 = False
    rb_7 = False
    rt_7 = False
    w_7 = None

def vt_7():
    global st_7
    global w_7
    global rg_7
    global rb_7
    global rt_7
    global act_7
    global ag_7
    global ab_7
    global at_7
    c = w_7
    if c:
        w_7 = None
        rg_7 = False
        rb_7 = False
        rt_7 = False
    ns = _vt_body(st_7, c)
    if ns < 0:
        return True
    st_7 = ns
    if ns == 1:
        act_7 = True
        ag_7 = True
        ab_7 = True
        at_7 = True
    else:
        act_7 = False
        if ns == 0 or ns == 2:
            ag_7 = False
            ab_7 = True
            at_7 = True
        elif ns == 3 or ns == 5:
            ag_7 = True
            ab_7 = False
            at_7 = True
        elif ns == 4 or ns == 6:
            ag_7 = True
            ab_7 = True
            at_7 = False
        else:
            ag_7 = True
            ab_7 = True
            at_7 = True
    return False

def g_n_8():
    _harv()
    _pc()

def g_g_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    _harv()
    plant(GRASS)
    v_8 = sg_n_8
    og_8 = noop_sg_8
    ob_8 = sg_b_8
    ot_8 = sg_t_8
    st_8 = 2
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def g_b_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    _harv()
    plant(BUSH)
    v_8 = sh_n_8
    og_8 = sh_g_8
    ob_8 = noop_sh_8
    ot_8 = sb_t_8
    st_8 = 3
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def g_t_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    _harv()
    plant(TREE)
    v_8 = sh_n_8
    og_8 = sh_g_8
    ob_8 = st_b_8
    ot_8 = noop_sh_8
    st_8 = 4
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def sg_n_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global st_8
    _pc()
    v_8 = g_n_8
    og_8 = g_g_8
    ob_8 = g_b_8
    ot_8 = g_t_8
    st_8 = 1

def noop_sg_8():
    global v_8
    global rg_8
    global rb_8
    global rt_8
    global w_8
    v_8 = sg_n_8
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def sg_b_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    plant(BUSH)
    v_8 = sh_n_8
    og_8 = sh_g_8
    ob_8 = noop_sh_8
    ot_8 = sb_t_8
    st_8 = 3
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def sg_t_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    plant(TREE)
    v_8 = sh_n_8
    og_8 = sh_g_8
    ob_8 = st_b_8
    ot_8 = noop_sh_8
    st_8 = 4
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def sh_n_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global st_8
    harvest()
    _pc()
    v_8 = g_n_8
    og_8 = g_g_8
    ob_8 = g_b_8
    ot_8 = g_t_8
    st_8 = 1

def sh_g_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    till()
    v_8 = gr_n_8
    og_8 = noop_gr_8
    ob_8 = gg_b_8
    ot_8 = gg_t_8
    st_8 = 0
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def noop_sh_8():
    global v_8
    global rg_8
    global rb_8
    global rt_8
    global w_8
    v_8 = sh_n_8
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def sb_t_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    harvest()
    plant(TREE)
    v_8 = sh_n_8
    og_8 = sh_g_8
    ob_8 = st_b_8
    ot_8 = noop_sh_8
    st_8 = 4
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def st_b_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    harvest()
    plant(BUSH)
    v_8 = sh_n_8
    og_8 = sh_g_8
    ob_8 = noop_sh_8
    ot_8 = sb_t_8
    st_8 = 3
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def gr_n_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global st_8
    till()
    _pc()
    v_8 = g_n_8
    og_8 = g_g_8
    ob_8 = g_b_8
    ot_8 = g_t_8
    st_8 = 1

def noop_gr_8():
    global v_8
    global rg_8
    global rb_8
    global rt_8
    global w_8
    v_8 = gr_n_8
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def gg_b_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    plant(BUSH)
    v_8 = gr_n_8
    og_8 = gh_g_8
    ob_8 = noop_gr_8
    ot_8 = gb_t_8
    st_8 = 5
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def gg_t_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    plant(TREE)
    v_8 = gr_n_8
    og_8 = gh_g_8
    ob_8 = gt_b_8
    ot_8 = noop_gr_8
    st_8 = 6
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def gh_g_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    harvest()
    v_8 = gr_n_8
    og_8 = noop_gr_8
    ob_8 = gg_b_8
    ot_8 = gg_t_8
    st_8 = 0
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def gb_t_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    harvest()
    plant(TREE)
    v_8 = gr_n_8
    og_8 = gh_g_8
    ob_8 = gt_b_8
    ot_8 = noop_gr_8
    st_8 = 6
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def gt_b_8():
    global v_8
    global og_8
    global ob_8
    global ot_8
    global rg_8
    global rb_8
    global rt_8
    global st_8
    global w_8
    harvest()
    plant(BUSH)
    v_8 = gr_n_8
    og_8 = gh_g_8
    ob_8 = noop_gr_8
    ot_8 = gb_t_8
    st_8 = 5
    rg_8 = False
    rb_8 = False
    rt_8 = False
    w_8 = None

def vt_8():
    global st_8
    global w_8
    global rg_8
    global rb_8
    global rt_8
    c = w_8
    if c:
        w_8 = None
        rg_8 = False
        rb_8 = False
        rt_8 = False
    ns = _vt_body(st_8, c)
    if ns < 0:
        return True
    st_8 = ns
    return False

def g_n_9():
    _harv()
    _pc()

def g_g_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    _harv()
    plant(GRASS)
    v_9 = sg_n_9
    og_9 = noop_sg_9
    ob_9 = sg_b_9
    ot_9 = sg_t_9
    st_9 = 2
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def g_b_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    _harv()
    plant(BUSH)
    v_9 = sh_n_9
    og_9 = sh_g_9
    ob_9 = noop_sh_9
    ot_9 = sb_t_9
    st_9 = 3
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def g_t_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    _harv()
    plant(TREE)
    v_9 = sh_n_9
    og_9 = sh_g_9
    ob_9 = st_b_9
    ot_9 = noop_sh_9
    st_9 = 4
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def sg_n_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global st_9
    _pc()
    v_9 = g_n_9
    og_9 = g_g_9
    ob_9 = g_b_9
    ot_9 = g_t_9
    st_9 = 1

def noop_sg_9():
    global v_9
    global rg_9
    global rb_9
    global rt_9
    global w_9
    v_9 = sg_n_9
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def sg_b_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    plant(BUSH)
    v_9 = sh_n_9
    og_9 = sh_g_9
    ob_9 = noop_sh_9
    ot_9 = sb_t_9
    st_9 = 3
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def sg_t_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    plant(TREE)
    v_9 = sh_n_9
    og_9 = sh_g_9
    ob_9 = st_b_9
    ot_9 = noop_sh_9
    st_9 = 4
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def sh_n_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global st_9
    harvest()
    _pc()
    v_9 = g_n_9
    og_9 = g_g_9
    ob_9 = g_b_9
    ot_9 = g_t_9
    st_9 = 1

def sh_g_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    till()
    v_9 = gr_n_9
    og_9 = noop_gr_9
    ob_9 = gg_b_9
    ot_9 = gg_t_9
    st_9 = 0
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def noop_sh_9():
    global v_9
    global rg_9
    global rb_9
    global rt_9
    global w_9
    v_9 = sh_n_9
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def sb_t_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    harvest()
    plant(TREE)
    v_9 = sh_n_9
    og_9 = sh_g_9
    ob_9 = st_b_9
    ot_9 = noop_sh_9
    st_9 = 4
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def st_b_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    harvest()
    plant(BUSH)
    v_9 = sh_n_9
    og_9 = sh_g_9
    ob_9 = noop_sh_9
    ot_9 = sb_t_9
    st_9 = 3
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def gr_n_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global st_9
    till()
    _pc()
    v_9 = g_n_9
    og_9 = g_g_9
    ob_9 = g_b_9
    ot_9 = g_t_9
    st_9 = 1

def noop_gr_9():
    global v_9
    global rg_9
    global rb_9
    global rt_9
    global w_9
    v_9 = gr_n_9
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def gg_b_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    plant(BUSH)
    v_9 = gr_n_9
    og_9 = gh_g_9
    ob_9 = noop_gr_9
    ot_9 = gb_t_9
    st_9 = 5
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def gg_t_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    plant(TREE)
    v_9 = gr_n_9
    og_9 = gh_g_9
    ob_9 = gt_b_9
    ot_9 = noop_gr_9
    st_9 = 6
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def gh_g_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    harvest()
    v_9 = gr_n_9
    og_9 = noop_gr_9
    ob_9 = gg_b_9
    ot_9 = gg_t_9
    st_9 = 0
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def gb_t_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    harvest()
    plant(TREE)
    v_9 = gr_n_9
    og_9 = gh_g_9
    ob_9 = gt_b_9
    ot_9 = noop_gr_9
    st_9 = 6
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def gt_b_9():
    global v_9
    global og_9
    global ob_9
    global ot_9
    global rg_9
    global rb_9
    global rt_9
    global st_9
    global w_9
    harvest()
    plant(BUSH)
    v_9 = gr_n_9
    og_9 = gh_g_9
    ob_9 = noop_gr_9
    ot_9 = gb_t_9
    st_9 = 5
    rg_9 = False
    rb_9 = False
    rt_9 = False
    w_9 = None

def vt_9():
    global st_9
    global w_9
    global rg_9
    global rb_9
    global rt_9
    c = w_9
    if c:
        w_9 = None
        rg_9 = False
        rb_9 = False
        rt_9 = False
    ns = _vt_body(st_9, c)
    if ns < 0:
        return True
    st_9 = ns
    return False

def g_n_10():
    _harv()
    _pc()

def g_g_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    _harv()
    plant(GRASS)
    v_10 = sg_n_10
    og_10 = noop_sg_10
    ob_10 = sg_b_10
    ot_10 = sg_t_10
    st_10 = 2
    dv_10 = sg_n_10
    act_10 = False
    ag_10 = False
    ab_10 = True
    at_10 = True
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def g_b_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    _harv()
    plant(BUSH)
    v_10 = sh_n_10
    og_10 = sh_g_10
    ob_10 = noop_sh_10
    ot_10 = sb_t_10
    st_10 = 3
    dv_10 = sh_n_10
    act_10 = False
    ag_10 = True
    ab_10 = False
    at_10 = True
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def g_t_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    _harv()
    plant(TREE)
    v_10 = sh_n_10
    og_10 = sh_g_10
    ob_10 = st_b_10
    ot_10 = noop_sh_10
    st_10 = 4
    dv_10 = sh_n_10
    act_10 = False
    ag_10 = True
    ab_10 = True
    at_10 = False
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def sg_n_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global st_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    _pc()
    v_10 = g_n_10
    og_10 = g_g_10
    ob_10 = g_b_10
    ot_10 = g_t_10
    st_10 = 1
    dv_10 = g_n_10
    act_10 = True
    ag_10 = True
    ab_10 = True
    at_10 = True

def noop_sg_10():
    global v_10
    global rg_10
    global rb_10
    global rt_10
    global w_10
    v_10 = sg_n_10
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def sg_b_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    plant(BUSH)
    v_10 = sh_n_10
    og_10 = sh_g_10
    ob_10 = noop_sh_10
    ot_10 = sb_t_10
    st_10 = 3
    dv_10 = sh_n_10
    act_10 = False
    ag_10 = True
    ab_10 = False
    at_10 = True
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def sg_t_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    plant(TREE)
    v_10 = sh_n_10
    og_10 = sh_g_10
    ob_10 = st_b_10
    ot_10 = noop_sh_10
    st_10 = 4
    dv_10 = sh_n_10
    act_10 = False
    ag_10 = True
    ab_10 = True
    at_10 = False
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def sh_n_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global st_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    harvest()
    _pc()
    v_10 = g_n_10
    og_10 = g_g_10
    ob_10 = g_b_10
    ot_10 = g_t_10
    st_10 = 1
    dv_10 = g_n_10
    act_10 = True
    ag_10 = True
    ab_10 = True
    at_10 = True

def sh_g_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    till()
    v_10 = gr_n_10
    og_10 = noop_gr_10
    ob_10 = gg_b_10
    ot_10 = gg_t_10
    st_10 = 0
    dv_10 = gr_n_10
    act_10 = False
    ag_10 = False
    ab_10 = True
    at_10 = True
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def noop_sh_10():
    global v_10
    global rg_10
    global rb_10
    global rt_10
    global w_10
    v_10 = sh_n_10
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def sb_t_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    harvest()
    plant(TREE)
    v_10 = sh_n_10
    og_10 = sh_g_10
    ob_10 = st_b_10
    ot_10 = noop_sh_10
    st_10 = 4
    dv_10 = sh_n_10
    act_10 = False
    ag_10 = True
    ab_10 = True
    at_10 = False
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def st_b_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    harvest()
    plant(BUSH)
    v_10 = sh_n_10
    og_10 = sh_g_10
    ob_10 = noop_sh_10
    ot_10 = sb_t_10
    st_10 = 3
    dv_10 = sh_n_10
    act_10 = False
    ag_10 = True
    ab_10 = False
    at_10 = True
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def gr_n_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global st_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    till()
    _pc()
    v_10 = g_n_10
    og_10 = g_g_10
    ob_10 = g_b_10
    ot_10 = g_t_10
    st_10 = 1
    dv_10 = g_n_10
    act_10 = True
    ag_10 = True
    ab_10 = True
    at_10 = True

def noop_gr_10():
    global v_10
    global rg_10
    global rb_10
    global rt_10
    global w_10
    v_10 = gr_n_10
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def gg_b_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    plant(BUSH)
    v_10 = gr_n_10
    og_10 = gh_g_10
    ob_10 = noop_gr_10
    ot_10 = gb_t_10
    st_10 = 5
    dv_10 = gr_n_10
    act_10 = False
    ag_10 = True
    ab_10 = False
    at_10 = True
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def gg_t_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    plant(TREE)
    v_10 = gr_n_10
    og_10 = gh_g_10
    ob_10 = gt_b_10
    ot_10 = noop_gr_10
    st_10 = 6
    dv_10 = gr_n_10
    act_10 = False
    ag_10 = True
    ab_10 = True
    at_10 = False
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def gh_g_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    harvest()
    v_10 = gr_n_10
    og_10 = noop_gr_10
    ob_10 = gg_b_10
    ot_10 = gg_t_10
    st_10 = 0
    dv_10 = gr_n_10
    act_10 = False
    ag_10 = False
    ab_10 = True
    at_10 = True
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def gb_t_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    harvest()
    plant(TREE)
    v_10 = gr_n_10
    og_10 = gh_g_10
    ob_10 = gt_b_10
    ot_10 = noop_gr_10
    st_10 = 6
    dv_10 = gr_n_10
    act_10 = False
    ag_10 = True
    ab_10 = True
    at_10 = False
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def gt_b_10():
    global v_10
    global og_10
    global ob_10
    global ot_10
    global rg_10
    global rb_10
    global rt_10
    global st_10
    global w_10
    global act_10
    global dv_10
    global ag_10
    global ab_10
    global at_10
    harvest()
    plant(BUSH)
    v_10 = gr_n_10
    og_10 = gh_g_10
    ob_10 = noop_gr_10
    ot_10 = gb_t_10
    st_10 = 5
    dv_10 = gr_n_10
    act_10 = False
    ag_10 = True
    ab_10 = False
    at_10 = True
    rg_10 = False
    rb_10 = False
    rt_10 = False
    w_10 = None

def vt_10():
    global st_10
    global w_10
    global rg_10
    global rb_10
    global rt_10
    global act_10
    global ag_10
    global ab_10
    global at_10
    c = w_10
    if c:
        w_10 = None
        rg_10 = False
        rb_10 = False
        rt_10 = False
    ns = _vt_body(st_10, c)
    if ns < 0:
        return True
    st_10 = ns
    if ns == 1:
        act_10 = True
        ag_10 = True
        ab_10 = True
        at_10 = True
    else:
        act_10 = False
        if ns == 0 or ns == 2:
            ag_10 = False
            ab_10 = True
            at_10 = True
        elif ns == 3 or ns == 5:
            ag_10 = True
            ab_10 = False
            at_10 = True
        elif ns == 4 or ns == 6:
            ag_10 = True
            ab_10 = True
            at_10 = False
        else:
            ag_10 = True
            ab_10 = True
            at_10 = True
    return False

def g_n_11():
    _harv()
    _pc()

def g_g_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    _harv()
    plant(GRASS)
    v_11 = sg_n_11
    og_11 = noop_sg_11
    ob_11 = sg_b_11
    ot_11 = sg_t_11
    st_11 = 2
    dv_11 = sg_n_11
    act_11 = False
    ag_11 = False
    ab_11 = True
    at_11 = True
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def g_b_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    _harv()
    plant(BUSH)
    v_11 = sh_n_11
    og_11 = sh_g_11
    ob_11 = noop_sh_11
    ot_11 = sb_t_11
    st_11 = 3
    dv_11 = sh_n_11
    act_11 = False
    ag_11 = True
    ab_11 = False
    at_11 = True
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def g_t_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    _harv()
    plant(TREE)
    v_11 = sh_n_11
    og_11 = sh_g_11
    ob_11 = st_b_11
    ot_11 = noop_sh_11
    st_11 = 4
    dv_11 = sh_n_11
    act_11 = False
    ag_11 = True
    ab_11 = True
    at_11 = False
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def sg_n_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global st_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    _pc()
    v_11 = g_n_11
    og_11 = g_g_11
    ob_11 = g_b_11
    ot_11 = g_t_11
    st_11 = 1
    dv_11 = g_n_11
    act_11 = True
    ag_11 = True
    ab_11 = True
    at_11 = True

def noop_sg_11():
    global v_11
    global rg_11
    global rb_11
    global rt_11
    global w_11
    v_11 = sg_n_11
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def sg_b_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    plant(BUSH)
    v_11 = sh_n_11
    og_11 = sh_g_11
    ob_11 = noop_sh_11
    ot_11 = sb_t_11
    st_11 = 3
    dv_11 = sh_n_11
    act_11 = False
    ag_11 = True
    ab_11 = False
    at_11 = True
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def sg_t_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    plant(TREE)
    v_11 = sh_n_11
    og_11 = sh_g_11
    ob_11 = st_b_11
    ot_11 = noop_sh_11
    st_11 = 4
    dv_11 = sh_n_11
    act_11 = False
    ag_11 = True
    ab_11 = True
    at_11 = False
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def sh_n_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global st_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    harvest()
    _pc()
    v_11 = g_n_11
    og_11 = g_g_11
    ob_11 = g_b_11
    ot_11 = g_t_11
    st_11 = 1
    dv_11 = g_n_11
    act_11 = True
    ag_11 = True
    ab_11 = True
    at_11 = True

def sh_g_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    till()
    v_11 = gr_n_11
    og_11 = noop_gr_11
    ob_11 = gg_b_11
    ot_11 = gg_t_11
    st_11 = 0
    dv_11 = gr_n_11
    act_11 = False
    ag_11 = False
    ab_11 = True
    at_11 = True
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def noop_sh_11():
    global v_11
    global rg_11
    global rb_11
    global rt_11
    global w_11
    v_11 = sh_n_11
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def sb_t_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    harvest()
    plant(TREE)
    v_11 = sh_n_11
    og_11 = sh_g_11
    ob_11 = st_b_11
    ot_11 = noop_sh_11
    st_11 = 4
    dv_11 = sh_n_11
    act_11 = False
    ag_11 = True
    ab_11 = True
    at_11 = False
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def st_b_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    harvest()
    plant(BUSH)
    v_11 = sh_n_11
    og_11 = sh_g_11
    ob_11 = noop_sh_11
    ot_11 = sb_t_11
    st_11 = 3
    dv_11 = sh_n_11
    act_11 = False
    ag_11 = True
    ab_11 = False
    at_11 = True
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def gr_n_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global st_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    till()
    _pc()
    v_11 = g_n_11
    og_11 = g_g_11
    ob_11 = g_b_11
    ot_11 = g_t_11
    st_11 = 1
    dv_11 = g_n_11
    act_11 = True
    ag_11 = True
    ab_11 = True
    at_11 = True

def noop_gr_11():
    global v_11
    global rg_11
    global rb_11
    global rt_11
    global w_11
    v_11 = gr_n_11
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def gg_b_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    plant(BUSH)
    v_11 = gr_n_11
    og_11 = gh_g_11
    ob_11 = noop_gr_11
    ot_11 = gb_t_11
    st_11 = 5
    dv_11 = gr_n_11
    act_11 = False
    ag_11 = True
    ab_11 = False
    at_11 = True
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def gg_t_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    plant(TREE)
    v_11 = gr_n_11
    og_11 = gh_g_11
    ob_11 = gt_b_11
    ot_11 = noop_gr_11
    st_11 = 6
    dv_11 = gr_n_11
    act_11 = False
    ag_11 = True
    ab_11 = True
    at_11 = False
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def gh_g_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    harvest()
    v_11 = gr_n_11
    og_11 = noop_gr_11
    ob_11 = gg_b_11
    ot_11 = gg_t_11
    st_11 = 0
    dv_11 = gr_n_11
    act_11 = False
    ag_11 = False
    ab_11 = True
    at_11 = True
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def gb_t_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    harvest()
    plant(TREE)
    v_11 = gr_n_11
    og_11 = gh_g_11
    ob_11 = gt_b_11
    ot_11 = noop_gr_11
    st_11 = 6
    dv_11 = gr_n_11
    act_11 = False
    ag_11 = True
    ab_11 = True
    at_11 = False
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def gt_b_11():
    global v_11
    global og_11
    global ob_11
    global ot_11
    global rg_11
    global rb_11
    global rt_11
    global st_11
    global w_11
    global act_11
    global dv_11
    global ag_11
    global ab_11
    global at_11
    harvest()
    plant(BUSH)
    v_11 = gr_n_11
    og_11 = gh_g_11
    ob_11 = noop_gr_11
    ot_11 = gb_t_11
    st_11 = 5
    dv_11 = gr_n_11
    act_11 = False
    ag_11 = True
    ab_11 = False
    at_11 = True
    rg_11 = False
    rb_11 = False
    rt_11 = False
    w_11 = None

def vt_11():
    global st_11
    global w_11
    global rg_11
    global rb_11
    global rt_11
    global act_11
    global ag_11
    global ab_11
    global at_11
    c = w_11
    if c:
        w_11 = None
        rg_11 = False
        rb_11 = False
        rt_11 = False
    ns = _vt_body(st_11, c)
    if ns < 0:
        return True
    st_11 = ns
    if ns == 1:
        act_11 = True
        ag_11 = True
        ab_11 = True
        at_11 = True
    else:
        act_11 = False
        if ns == 0 or ns == 2:
            ag_11 = False
            ab_11 = True
            at_11 = True
        elif ns == 3 or ns == 5:
            ag_11 = True
            ab_11 = False
            at_11 = True
        elif ns == 4 or ns == 6:
            ag_11 = True
            ab_11 = True
            at_11 = False
        else:
            ag_11 = True
            ab_11 = True
            at_11 = True
    return False

def g_n_12():
    _harv()
    _pc()

def g_g_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    _harv()
    plant(GRASS)
    v_12 = sg_n_12
    og_12 = noop_sg_12
    ob_12 = sg_b_12
    ot_12 = sg_t_12
    st_12 = 2
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def g_b_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    _harv()
    plant(BUSH)
    v_12 = sh_n_12
    og_12 = sh_g_12
    ob_12 = noop_sh_12
    ot_12 = sb_t_12
    st_12 = 3
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def g_t_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    _harv()
    plant(TREE)
    v_12 = sh_n_12
    og_12 = sh_g_12
    ob_12 = st_b_12
    ot_12 = noop_sh_12
    st_12 = 4
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def sg_n_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global st_12
    _pc()
    v_12 = g_n_12
    og_12 = g_g_12
    ob_12 = g_b_12
    ot_12 = g_t_12
    st_12 = 1

def noop_sg_12():
    global v_12
    global rg_12
    global rb_12
    global rt_12
    global w_12
    v_12 = sg_n_12
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def sg_b_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    plant(BUSH)
    v_12 = sh_n_12
    og_12 = sh_g_12
    ob_12 = noop_sh_12
    ot_12 = sb_t_12
    st_12 = 3
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def sg_t_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    plant(TREE)
    v_12 = sh_n_12
    og_12 = sh_g_12
    ob_12 = st_b_12
    ot_12 = noop_sh_12
    st_12 = 4
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def sh_n_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global st_12
    harvest()
    _pc()
    v_12 = g_n_12
    og_12 = g_g_12
    ob_12 = g_b_12
    ot_12 = g_t_12
    st_12 = 1

def sh_g_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    till()
    v_12 = gr_n_12
    og_12 = noop_gr_12
    ob_12 = gg_b_12
    ot_12 = gg_t_12
    st_12 = 0
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def noop_sh_12():
    global v_12
    global rg_12
    global rb_12
    global rt_12
    global w_12
    v_12 = sh_n_12
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def sb_t_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    harvest()
    plant(TREE)
    v_12 = sh_n_12
    og_12 = sh_g_12
    ob_12 = st_b_12
    ot_12 = noop_sh_12
    st_12 = 4
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def st_b_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    harvest()
    plant(BUSH)
    v_12 = sh_n_12
    og_12 = sh_g_12
    ob_12 = noop_sh_12
    ot_12 = sb_t_12
    st_12 = 3
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def gr_n_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global st_12
    till()
    _pc()
    v_12 = g_n_12
    og_12 = g_g_12
    ob_12 = g_b_12
    ot_12 = g_t_12
    st_12 = 1

def noop_gr_12():
    global v_12
    global rg_12
    global rb_12
    global rt_12
    global w_12
    v_12 = gr_n_12
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def gg_b_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    plant(BUSH)
    v_12 = gr_n_12
    og_12 = gh_g_12
    ob_12 = noop_gr_12
    ot_12 = gb_t_12
    st_12 = 5
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def gg_t_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    plant(TREE)
    v_12 = gr_n_12
    og_12 = gh_g_12
    ob_12 = gt_b_12
    ot_12 = noop_gr_12
    st_12 = 6
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def gh_g_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    harvest()
    v_12 = gr_n_12
    og_12 = noop_gr_12
    ob_12 = gg_b_12
    ot_12 = gg_t_12
    st_12 = 0
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def gb_t_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    harvest()
    plant(TREE)
    v_12 = gr_n_12
    og_12 = gh_g_12
    ob_12 = gt_b_12
    ot_12 = noop_gr_12
    st_12 = 6
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def gt_b_12():
    global v_12
    global og_12
    global ob_12
    global ot_12
    global rg_12
    global rb_12
    global rt_12
    global st_12
    global w_12
    harvest()
    plant(BUSH)
    v_12 = gr_n_12
    og_12 = gh_g_12
    ob_12 = noop_gr_12
    ot_12 = gb_t_12
    st_12 = 5
    rg_12 = False
    rb_12 = False
    rt_12 = False
    w_12 = None

def vt_12():
    global st_12
    global w_12
    global rg_12
    global rb_12
    global rt_12
    c = w_12
    if c:
        w_12 = None
        rg_12 = False
        rb_12 = False
        rt_12 = False
    ns = _vt_body(st_12, c)
    if ns < 0:
        return True
    st_12 = ns
    return False

def g_n_13():
    _harv()
    _pc()

def g_g_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    _harv()
    plant(GRASS)
    v_13 = sg_n_13
    og_13 = noop_sg_13
    ob_13 = sg_b_13
    ot_13 = sg_t_13
    st_13 = 2
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def g_b_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    _harv()
    plant(BUSH)
    v_13 = sh_n_13
    og_13 = sh_g_13
    ob_13 = noop_sh_13
    ot_13 = sb_t_13
    st_13 = 3
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def g_t_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    _harv()
    plant(TREE)
    v_13 = sh_n_13
    og_13 = sh_g_13
    ob_13 = st_b_13
    ot_13 = noop_sh_13
    st_13 = 4
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def sg_n_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global st_13
    _pc()
    v_13 = g_n_13
    og_13 = g_g_13
    ob_13 = g_b_13
    ot_13 = g_t_13
    st_13 = 1

def noop_sg_13():
    global v_13
    global rg_13
    global rb_13
    global rt_13
    global w_13
    v_13 = sg_n_13
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def sg_b_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    plant(BUSH)
    v_13 = sh_n_13
    og_13 = sh_g_13
    ob_13 = noop_sh_13
    ot_13 = sb_t_13
    st_13 = 3
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def sg_t_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    plant(TREE)
    v_13 = sh_n_13
    og_13 = sh_g_13
    ob_13 = st_b_13
    ot_13 = noop_sh_13
    st_13 = 4
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def sh_n_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global st_13
    harvest()
    _pc()
    v_13 = g_n_13
    og_13 = g_g_13
    ob_13 = g_b_13
    ot_13 = g_t_13
    st_13 = 1

def sh_g_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    till()
    v_13 = gr_n_13
    og_13 = noop_gr_13
    ob_13 = gg_b_13
    ot_13 = gg_t_13
    st_13 = 0
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def noop_sh_13():
    global v_13
    global rg_13
    global rb_13
    global rt_13
    global w_13
    v_13 = sh_n_13
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def sb_t_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    harvest()
    plant(TREE)
    v_13 = sh_n_13
    og_13 = sh_g_13
    ob_13 = st_b_13
    ot_13 = noop_sh_13
    st_13 = 4
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def st_b_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    harvest()
    plant(BUSH)
    v_13 = sh_n_13
    og_13 = sh_g_13
    ob_13 = noop_sh_13
    ot_13 = sb_t_13
    st_13 = 3
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def gr_n_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global st_13
    till()
    _pc()
    v_13 = g_n_13
    og_13 = g_g_13
    ob_13 = g_b_13
    ot_13 = g_t_13
    st_13 = 1

def noop_gr_13():
    global v_13
    global rg_13
    global rb_13
    global rt_13
    global w_13
    v_13 = gr_n_13
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def gg_b_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    plant(BUSH)
    v_13 = gr_n_13
    og_13 = gh_g_13
    ob_13 = noop_gr_13
    ot_13 = gb_t_13
    st_13 = 5
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def gg_t_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    plant(TREE)
    v_13 = gr_n_13
    og_13 = gh_g_13
    ob_13 = gt_b_13
    ot_13 = noop_gr_13
    st_13 = 6
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def gh_g_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    harvest()
    v_13 = gr_n_13
    og_13 = noop_gr_13
    ob_13 = gg_b_13
    ot_13 = gg_t_13
    st_13 = 0
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def gb_t_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    harvest()
    plant(TREE)
    v_13 = gr_n_13
    og_13 = gh_g_13
    ob_13 = gt_b_13
    ot_13 = noop_gr_13
    st_13 = 6
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def gt_b_13():
    global v_13
    global og_13
    global ob_13
    global ot_13
    global rg_13
    global rb_13
    global rt_13
    global st_13
    global w_13
    harvest()
    plant(BUSH)
    v_13 = gr_n_13
    og_13 = gh_g_13
    ob_13 = noop_gr_13
    ot_13 = gb_t_13
    st_13 = 5
    rg_13 = False
    rb_13 = False
    rt_13 = False
    w_13 = None

def vt_13():
    global st_13
    global w_13
    global rg_13
    global rb_13
    global rt_13
    c = w_13
    if c:
        w_13 = None
        rg_13 = False
        rb_13 = False
        rt_13 = False
    ns = _vt_body(st_13, c)
    if ns < 0:
        return True
    st_13 = ns
    return False

def g_n_14():
    _harv()
    _pc()

def g_g_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    _harv()
    plant(GRASS)
    v_14 = sg_n_14
    og_14 = noop_sg_14
    ob_14 = sg_b_14
    ot_14 = sg_t_14
    st_14 = 2
    dv_14 = sg_n_14
    act_14 = False
    ag_14 = False
    ab_14 = True
    at_14 = True
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def g_b_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    _harv()
    plant(BUSH)
    v_14 = sh_n_14
    og_14 = sh_g_14
    ob_14 = noop_sh_14
    ot_14 = sb_t_14
    st_14 = 3
    dv_14 = sh_n_14
    act_14 = False
    ag_14 = True
    ab_14 = False
    at_14 = True
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def g_t_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    _harv()
    plant(TREE)
    v_14 = sh_n_14
    og_14 = sh_g_14
    ob_14 = st_b_14
    ot_14 = noop_sh_14
    st_14 = 4
    dv_14 = sh_n_14
    act_14 = False
    ag_14 = True
    ab_14 = True
    at_14 = False
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def sg_n_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global st_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    _pc()
    v_14 = g_n_14
    og_14 = g_g_14
    ob_14 = g_b_14
    ot_14 = g_t_14
    st_14 = 1
    dv_14 = g_n_14
    act_14 = True
    ag_14 = True
    ab_14 = True
    at_14 = True

def noop_sg_14():
    global v_14
    global rg_14
    global rb_14
    global rt_14
    global w_14
    v_14 = sg_n_14
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def sg_b_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    plant(BUSH)
    v_14 = sh_n_14
    og_14 = sh_g_14
    ob_14 = noop_sh_14
    ot_14 = sb_t_14
    st_14 = 3
    dv_14 = sh_n_14
    act_14 = False
    ag_14 = True
    ab_14 = False
    at_14 = True
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def sg_t_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    plant(TREE)
    v_14 = sh_n_14
    og_14 = sh_g_14
    ob_14 = st_b_14
    ot_14 = noop_sh_14
    st_14 = 4
    dv_14 = sh_n_14
    act_14 = False
    ag_14 = True
    ab_14 = True
    at_14 = False
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def sh_n_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global st_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    harvest()
    _pc()
    v_14 = g_n_14
    og_14 = g_g_14
    ob_14 = g_b_14
    ot_14 = g_t_14
    st_14 = 1
    dv_14 = g_n_14
    act_14 = True
    ag_14 = True
    ab_14 = True
    at_14 = True

def sh_g_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    till()
    v_14 = gr_n_14
    og_14 = noop_gr_14
    ob_14 = gg_b_14
    ot_14 = gg_t_14
    st_14 = 0
    dv_14 = gr_n_14
    act_14 = False
    ag_14 = False
    ab_14 = True
    at_14 = True
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def noop_sh_14():
    global v_14
    global rg_14
    global rb_14
    global rt_14
    global w_14
    v_14 = sh_n_14
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def sb_t_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    harvest()
    plant(TREE)
    v_14 = sh_n_14
    og_14 = sh_g_14
    ob_14 = st_b_14
    ot_14 = noop_sh_14
    st_14 = 4
    dv_14 = sh_n_14
    act_14 = False
    ag_14 = True
    ab_14 = True
    at_14 = False
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def st_b_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    harvest()
    plant(BUSH)
    v_14 = sh_n_14
    og_14 = sh_g_14
    ob_14 = noop_sh_14
    ot_14 = sb_t_14
    st_14 = 3
    dv_14 = sh_n_14
    act_14 = False
    ag_14 = True
    ab_14 = False
    at_14 = True
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def gr_n_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global st_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    till()
    _pc()
    v_14 = g_n_14
    og_14 = g_g_14
    ob_14 = g_b_14
    ot_14 = g_t_14
    st_14 = 1
    dv_14 = g_n_14
    act_14 = True
    ag_14 = True
    ab_14 = True
    at_14 = True

def noop_gr_14():
    global v_14
    global rg_14
    global rb_14
    global rt_14
    global w_14
    v_14 = gr_n_14
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def gg_b_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    plant(BUSH)
    v_14 = gr_n_14
    og_14 = gh_g_14
    ob_14 = noop_gr_14
    ot_14 = gb_t_14
    st_14 = 5
    dv_14 = gr_n_14
    act_14 = False
    ag_14 = True
    ab_14 = False
    at_14 = True
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def gg_t_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    plant(TREE)
    v_14 = gr_n_14
    og_14 = gh_g_14
    ob_14 = gt_b_14
    ot_14 = noop_gr_14
    st_14 = 6
    dv_14 = gr_n_14
    act_14 = False
    ag_14 = True
    ab_14 = True
    at_14 = False
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def gh_g_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    harvest()
    v_14 = gr_n_14
    og_14 = noop_gr_14
    ob_14 = gg_b_14
    ot_14 = gg_t_14
    st_14 = 0
    dv_14 = gr_n_14
    act_14 = False
    ag_14 = False
    ab_14 = True
    at_14 = True
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def gb_t_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    harvest()
    plant(TREE)
    v_14 = gr_n_14
    og_14 = gh_g_14
    ob_14 = gt_b_14
    ot_14 = noop_gr_14
    st_14 = 6
    dv_14 = gr_n_14
    act_14 = False
    ag_14 = True
    ab_14 = True
    at_14 = False
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def gt_b_14():
    global v_14
    global og_14
    global ob_14
    global ot_14
    global rg_14
    global rb_14
    global rt_14
    global st_14
    global w_14
    global act_14
    global dv_14
    global ag_14
    global ab_14
    global at_14
    harvest()
    plant(BUSH)
    v_14 = gr_n_14
    og_14 = gh_g_14
    ob_14 = noop_gr_14
    ot_14 = gb_t_14
    st_14 = 5
    dv_14 = gr_n_14
    act_14 = False
    ag_14 = True
    ab_14 = False
    at_14 = True
    rg_14 = False
    rb_14 = False
    rt_14 = False
    w_14 = None

def vt_14():
    global st_14
    global w_14
    global rg_14
    global rb_14
    global rt_14
    global act_14
    global ag_14
    global ab_14
    global at_14
    c = w_14
    if c:
        w_14 = None
        rg_14 = False
        rb_14 = False
        rt_14 = False
    ns = _vt_body(st_14, c)
    if ns < 0:
        return True
    st_14 = ns
    if ns == 1:
        act_14 = True
        ag_14 = True
        ab_14 = True
        at_14 = True
    else:
        act_14 = False
        if ns == 0 or ns == 2:
            ag_14 = False
            ab_14 = True
            at_14 = True
        elif ns == 3 or ns == 5:
            ag_14 = True
            ab_14 = False
            at_14 = True
        elif ns == 4 or ns == 6:
            ag_14 = True
            ab_14 = True
            at_14 = False
        else:
            ag_14 = True
            ab_14 = True
            at_14 = True
    return False

def g_n_15():
    _harv()
    _pc()

def g_g_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    _harv()
    plant(GRASS)
    v_15 = sg_n_15
    og_15 = noop_sg_15
    ob_15 = sg_b_15
    ot_15 = sg_t_15
    st_15 = 2
    dv_15 = sg_n_15
    act_15 = False
    ag_15 = False
    ab_15 = True
    at_15 = True
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def g_b_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    _harv()
    plant(BUSH)
    v_15 = sh_n_15
    og_15 = sh_g_15
    ob_15 = noop_sh_15
    ot_15 = sb_t_15
    st_15 = 3
    dv_15 = sh_n_15
    act_15 = False
    ag_15 = True
    ab_15 = False
    at_15 = True
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def g_t_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    _harv()
    plant(TREE)
    v_15 = sh_n_15
    og_15 = sh_g_15
    ob_15 = st_b_15
    ot_15 = noop_sh_15
    st_15 = 4
    dv_15 = sh_n_15
    act_15 = False
    ag_15 = True
    ab_15 = True
    at_15 = False
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def sg_n_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global st_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    _pc()
    v_15 = g_n_15
    og_15 = g_g_15
    ob_15 = g_b_15
    ot_15 = g_t_15
    st_15 = 1
    dv_15 = g_n_15
    act_15 = True
    ag_15 = True
    ab_15 = True
    at_15 = True

def noop_sg_15():
    global v_15
    global rg_15
    global rb_15
    global rt_15
    global w_15
    v_15 = sg_n_15
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def sg_b_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    plant(BUSH)
    v_15 = sh_n_15
    og_15 = sh_g_15
    ob_15 = noop_sh_15
    ot_15 = sb_t_15
    st_15 = 3
    dv_15 = sh_n_15
    act_15 = False
    ag_15 = True
    ab_15 = False
    at_15 = True
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def sg_t_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    plant(TREE)
    v_15 = sh_n_15
    og_15 = sh_g_15
    ob_15 = st_b_15
    ot_15 = noop_sh_15
    st_15 = 4
    dv_15 = sh_n_15
    act_15 = False
    ag_15 = True
    ab_15 = True
    at_15 = False
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def sh_n_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global st_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    harvest()
    _pc()
    v_15 = g_n_15
    og_15 = g_g_15
    ob_15 = g_b_15
    ot_15 = g_t_15
    st_15 = 1
    dv_15 = g_n_15
    act_15 = True
    ag_15 = True
    ab_15 = True
    at_15 = True

def sh_g_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    till()
    v_15 = gr_n_15
    og_15 = noop_gr_15
    ob_15 = gg_b_15
    ot_15 = gg_t_15
    st_15 = 0
    dv_15 = gr_n_15
    act_15 = False
    ag_15 = False
    ab_15 = True
    at_15 = True
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def noop_sh_15():
    global v_15
    global rg_15
    global rb_15
    global rt_15
    global w_15
    v_15 = sh_n_15
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def sb_t_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    harvest()
    plant(TREE)
    v_15 = sh_n_15
    og_15 = sh_g_15
    ob_15 = st_b_15
    ot_15 = noop_sh_15
    st_15 = 4
    dv_15 = sh_n_15
    act_15 = False
    ag_15 = True
    ab_15 = True
    at_15 = False
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def st_b_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    harvest()
    plant(BUSH)
    v_15 = sh_n_15
    og_15 = sh_g_15
    ob_15 = noop_sh_15
    ot_15 = sb_t_15
    st_15 = 3
    dv_15 = sh_n_15
    act_15 = False
    ag_15 = True
    ab_15 = False
    at_15 = True
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def gr_n_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global st_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    till()
    _pc()
    v_15 = g_n_15
    og_15 = g_g_15
    ob_15 = g_b_15
    ot_15 = g_t_15
    st_15 = 1
    dv_15 = g_n_15
    act_15 = True
    ag_15 = True
    ab_15 = True
    at_15 = True

def noop_gr_15():
    global v_15
    global rg_15
    global rb_15
    global rt_15
    global w_15
    v_15 = gr_n_15
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def gg_b_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    plant(BUSH)
    v_15 = gr_n_15
    og_15 = gh_g_15
    ob_15 = noop_gr_15
    ot_15 = gb_t_15
    st_15 = 5
    dv_15 = gr_n_15
    act_15 = False
    ag_15 = True
    ab_15 = False
    at_15 = True
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def gg_t_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    plant(TREE)
    v_15 = gr_n_15
    og_15 = gh_g_15
    ob_15 = gt_b_15
    ot_15 = noop_gr_15
    st_15 = 6
    dv_15 = gr_n_15
    act_15 = False
    ag_15 = True
    ab_15 = True
    at_15 = False
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def gh_g_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    harvest()
    v_15 = gr_n_15
    og_15 = noop_gr_15
    ob_15 = gg_b_15
    ot_15 = gg_t_15
    st_15 = 0
    dv_15 = gr_n_15
    act_15 = False
    ag_15 = False
    ab_15 = True
    at_15 = True
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def gb_t_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    harvest()
    plant(TREE)
    v_15 = gr_n_15
    og_15 = gh_g_15
    ob_15 = gt_b_15
    ot_15 = noop_gr_15
    st_15 = 6
    dv_15 = gr_n_15
    act_15 = False
    ag_15 = True
    ab_15 = True
    at_15 = False
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def gt_b_15():
    global v_15
    global og_15
    global ob_15
    global ot_15
    global rg_15
    global rb_15
    global rt_15
    global st_15
    global w_15
    global act_15
    global dv_15
    global ag_15
    global ab_15
    global at_15
    harvest()
    plant(BUSH)
    v_15 = gr_n_15
    og_15 = gh_g_15
    ob_15 = noop_gr_15
    ot_15 = gb_t_15
    st_15 = 5
    dv_15 = gr_n_15
    act_15 = False
    ag_15 = True
    ab_15 = False
    at_15 = True
    rg_15 = False
    rb_15 = False
    rt_15 = False
    w_15 = None

def vt_15():
    global st_15
    global w_15
    global rg_15
    global rb_15
    global rt_15
    global act_15
    global ag_15
    global ab_15
    global at_15
    c = w_15
    if c:
        w_15 = None
        rg_15 = False
        rb_15 = False
        rt_15 = False
    ns = _vt_body(st_15, c)
    if ns < 0:
        return True
    st_15 = ns
    if ns == 1:
        act_15 = True
        ag_15 = True
        ab_15 = True
        at_15 = True
    else:
        act_15 = False
        if ns == 0 or ns == 2:
            ag_15 = False
            ab_15 = True
            at_15 = True
        elif ns == 3 or ns == 5:
            ag_15 = True
            ab_15 = False
            at_15 = True
        elif ns == 4 or ns == 6:
            ag_15 = True
            ab_15 = True
            at_15 = False
        else:
            ag_15 = True
            ab_15 = True
            at_15 = True
    return False

def g_n_16():
    _harv()
    _pc()

def g_g_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    _harv()
    plant(GRASS)
    v_16 = sg_n_16
    og_16 = noop_sg_16
    ob_16 = sg_b_16
    ot_16 = sg_t_16
    st_16 = 2
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def g_b_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    _harv()
    plant(BUSH)
    v_16 = sh_n_16
    og_16 = sh_g_16
    ob_16 = noop_sh_16
    ot_16 = sb_t_16
    st_16 = 3
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def g_t_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    _harv()
    plant(TREE)
    v_16 = sh_n_16
    og_16 = sh_g_16
    ob_16 = st_b_16
    ot_16 = noop_sh_16
    st_16 = 4
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def sg_n_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global st_16
    _pc()
    v_16 = g_n_16
    og_16 = g_g_16
    ob_16 = g_b_16
    ot_16 = g_t_16
    st_16 = 1

def noop_sg_16():
    global v_16
    global rg_16
    global rb_16
    global rt_16
    global w_16
    v_16 = sg_n_16
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def sg_b_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    plant(BUSH)
    v_16 = sh_n_16
    og_16 = sh_g_16
    ob_16 = noop_sh_16
    ot_16 = sb_t_16
    st_16 = 3
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def sg_t_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    plant(TREE)
    v_16 = sh_n_16
    og_16 = sh_g_16
    ob_16 = st_b_16
    ot_16 = noop_sh_16
    st_16 = 4
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def sh_n_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global st_16
    harvest()
    _pc()
    v_16 = g_n_16
    og_16 = g_g_16
    ob_16 = g_b_16
    ot_16 = g_t_16
    st_16 = 1

def sh_g_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    till()
    v_16 = gr_n_16
    og_16 = noop_gr_16
    ob_16 = gg_b_16
    ot_16 = gg_t_16
    st_16 = 0
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def noop_sh_16():
    global v_16
    global rg_16
    global rb_16
    global rt_16
    global w_16
    v_16 = sh_n_16
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def sb_t_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    harvest()
    plant(TREE)
    v_16 = sh_n_16
    og_16 = sh_g_16
    ob_16 = st_b_16
    ot_16 = noop_sh_16
    st_16 = 4
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def st_b_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    harvest()
    plant(BUSH)
    v_16 = sh_n_16
    og_16 = sh_g_16
    ob_16 = noop_sh_16
    ot_16 = sb_t_16
    st_16 = 3
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def gr_n_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global st_16
    till()
    _pc()
    v_16 = g_n_16
    og_16 = g_g_16
    ob_16 = g_b_16
    ot_16 = g_t_16
    st_16 = 1

def noop_gr_16():
    global v_16
    global rg_16
    global rb_16
    global rt_16
    global w_16
    v_16 = gr_n_16
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def gg_b_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    plant(BUSH)
    v_16 = gr_n_16
    og_16 = gh_g_16
    ob_16 = noop_gr_16
    ot_16 = gb_t_16
    st_16 = 5
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def gg_t_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    plant(TREE)
    v_16 = gr_n_16
    og_16 = gh_g_16
    ob_16 = gt_b_16
    ot_16 = noop_gr_16
    st_16 = 6
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def gh_g_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    harvest()
    v_16 = gr_n_16
    og_16 = noop_gr_16
    ob_16 = gg_b_16
    ot_16 = gg_t_16
    st_16 = 0
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def gb_t_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    harvest()
    plant(TREE)
    v_16 = gr_n_16
    og_16 = gh_g_16
    ob_16 = gt_b_16
    ot_16 = noop_gr_16
    st_16 = 6
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def gt_b_16():
    global v_16
    global og_16
    global ob_16
    global ot_16
    global rg_16
    global rb_16
    global rt_16
    global st_16
    global w_16
    harvest()
    plant(BUSH)
    v_16 = gr_n_16
    og_16 = gh_g_16
    ob_16 = noop_gr_16
    ot_16 = gb_t_16
    st_16 = 5
    rg_16 = False
    rb_16 = False
    rt_16 = False
    w_16 = None

def vt_16():
    global st_16
    global w_16
    global rg_16
    global rb_16
    global rt_16
    c = w_16
    if c:
        w_16 = None
        rg_16 = False
        rb_16 = False
        rt_16 = False
    ns = _vt_body(st_16, c)
    if ns < 0:
        return True
    st_16 = ns
    return False

def g_n_17():
    _harv()
    _pc()

def g_g_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    _harv()
    plant(GRASS)
    v_17 = sg_n_17
    og_17 = noop_sg_17
    ob_17 = sg_b_17
    ot_17 = sg_t_17
    st_17 = 2
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def g_b_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    _harv()
    plant(BUSH)
    v_17 = sh_n_17
    og_17 = sh_g_17
    ob_17 = noop_sh_17
    ot_17 = sb_t_17
    st_17 = 3
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def g_t_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    _harv()
    plant(TREE)
    v_17 = sh_n_17
    og_17 = sh_g_17
    ob_17 = st_b_17
    ot_17 = noop_sh_17
    st_17 = 4
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def sg_n_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global st_17
    _pc()
    v_17 = g_n_17
    og_17 = g_g_17
    ob_17 = g_b_17
    ot_17 = g_t_17
    st_17 = 1

def noop_sg_17():
    global v_17
    global rg_17
    global rb_17
    global rt_17
    global w_17
    v_17 = sg_n_17
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def sg_b_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    plant(BUSH)
    v_17 = sh_n_17
    og_17 = sh_g_17
    ob_17 = noop_sh_17
    ot_17 = sb_t_17
    st_17 = 3
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def sg_t_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    plant(TREE)
    v_17 = sh_n_17
    og_17 = sh_g_17
    ob_17 = st_b_17
    ot_17 = noop_sh_17
    st_17 = 4
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def sh_n_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global st_17
    harvest()
    _pc()
    v_17 = g_n_17
    og_17 = g_g_17
    ob_17 = g_b_17
    ot_17 = g_t_17
    st_17 = 1

def sh_g_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    till()
    v_17 = gr_n_17
    og_17 = noop_gr_17
    ob_17 = gg_b_17
    ot_17 = gg_t_17
    st_17 = 0
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def noop_sh_17():
    global v_17
    global rg_17
    global rb_17
    global rt_17
    global w_17
    v_17 = sh_n_17
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def sb_t_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    harvest()
    plant(TREE)
    v_17 = sh_n_17
    og_17 = sh_g_17
    ob_17 = st_b_17
    ot_17 = noop_sh_17
    st_17 = 4
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def st_b_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    harvest()
    plant(BUSH)
    v_17 = sh_n_17
    og_17 = sh_g_17
    ob_17 = noop_sh_17
    ot_17 = sb_t_17
    st_17 = 3
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def gr_n_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global st_17
    till()
    _pc()
    v_17 = g_n_17
    og_17 = g_g_17
    ob_17 = g_b_17
    ot_17 = g_t_17
    st_17 = 1

def noop_gr_17():
    global v_17
    global rg_17
    global rb_17
    global rt_17
    global w_17
    v_17 = gr_n_17
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def gg_b_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    plant(BUSH)
    v_17 = gr_n_17
    og_17 = gh_g_17
    ob_17 = noop_gr_17
    ot_17 = gb_t_17
    st_17 = 5
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def gg_t_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    plant(TREE)
    v_17 = gr_n_17
    og_17 = gh_g_17
    ob_17 = gt_b_17
    ot_17 = noop_gr_17
    st_17 = 6
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def gh_g_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    harvest()
    v_17 = gr_n_17
    og_17 = noop_gr_17
    ob_17 = gg_b_17
    ot_17 = gg_t_17
    st_17 = 0
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def gb_t_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    harvest()
    plant(TREE)
    v_17 = gr_n_17
    og_17 = gh_g_17
    ob_17 = gt_b_17
    ot_17 = noop_gr_17
    st_17 = 6
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def gt_b_17():
    global v_17
    global og_17
    global ob_17
    global ot_17
    global rg_17
    global rb_17
    global rt_17
    global st_17
    global w_17
    harvest()
    plant(BUSH)
    v_17 = gr_n_17
    og_17 = gh_g_17
    ob_17 = noop_gr_17
    ot_17 = gb_t_17
    st_17 = 5
    rg_17 = False
    rb_17 = False
    rt_17 = False
    w_17 = None

def vt_17():
    global st_17
    global w_17
    global rg_17
    global rb_17
    global rt_17
    c = w_17
    if c:
        w_17 = None
        rg_17 = False
        rb_17 = False
        rt_17 = False
    ns = _vt_body(st_17, c)
    if ns < 0:
        return True
    st_17 = ns
    return False

def g_n_18():
    _harv()
    _pc()

def g_g_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    _harv()
    plant(GRASS)
    v_18 = sg_n_18
    og_18 = noop_sg_18
    ob_18 = sg_b_18
    ot_18 = sg_t_18
    st_18 = 2
    dv_18 = sg_n_18
    act_18 = False
    ag_18 = False
    ab_18 = True
    at_18 = True
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def g_b_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    _harv()
    plant(BUSH)
    v_18 = sh_n_18
    og_18 = sh_g_18
    ob_18 = noop_sh_18
    ot_18 = sb_t_18
    st_18 = 3
    dv_18 = sh_n_18
    act_18 = False
    ag_18 = True
    ab_18 = False
    at_18 = True
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def g_t_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    _harv()
    plant(TREE)
    v_18 = sh_n_18
    og_18 = sh_g_18
    ob_18 = st_b_18
    ot_18 = noop_sh_18
    st_18 = 4
    dv_18 = sh_n_18
    act_18 = False
    ag_18 = True
    ab_18 = True
    at_18 = False
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def sg_n_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global st_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    _pc()
    v_18 = g_n_18
    og_18 = g_g_18
    ob_18 = g_b_18
    ot_18 = g_t_18
    st_18 = 1
    dv_18 = g_n_18
    act_18 = True
    ag_18 = True
    ab_18 = True
    at_18 = True

def noop_sg_18():
    global v_18
    global rg_18
    global rb_18
    global rt_18
    global w_18
    v_18 = sg_n_18
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def sg_b_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    plant(BUSH)
    v_18 = sh_n_18
    og_18 = sh_g_18
    ob_18 = noop_sh_18
    ot_18 = sb_t_18
    st_18 = 3
    dv_18 = sh_n_18
    act_18 = False
    ag_18 = True
    ab_18 = False
    at_18 = True
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def sg_t_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    plant(TREE)
    v_18 = sh_n_18
    og_18 = sh_g_18
    ob_18 = st_b_18
    ot_18 = noop_sh_18
    st_18 = 4
    dv_18 = sh_n_18
    act_18 = False
    ag_18 = True
    ab_18 = True
    at_18 = False
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def sh_n_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global st_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    harvest()
    _pc()
    v_18 = g_n_18
    og_18 = g_g_18
    ob_18 = g_b_18
    ot_18 = g_t_18
    st_18 = 1
    dv_18 = g_n_18
    act_18 = True
    ag_18 = True
    ab_18 = True
    at_18 = True

def sh_g_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    till()
    v_18 = gr_n_18
    og_18 = noop_gr_18
    ob_18 = gg_b_18
    ot_18 = gg_t_18
    st_18 = 0
    dv_18 = gr_n_18
    act_18 = False
    ag_18 = False
    ab_18 = True
    at_18 = True
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def noop_sh_18():
    global v_18
    global rg_18
    global rb_18
    global rt_18
    global w_18
    v_18 = sh_n_18
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def sb_t_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    harvest()
    plant(TREE)
    v_18 = sh_n_18
    og_18 = sh_g_18
    ob_18 = st_b_18
    ot_18 = noop_sh_18
    st_18 = 4
    dv_18 = sh_n_18
    act_18 = False
    ag_18 = True
    ab_18 = True
    at_18 = False
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def st_b_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    harvest()
    plant(BUSH)
    v_18 = sh_n_18
    og_18 = sh_g_18
    ob_18 = noop_sh_18
    ot_18 = sb_t_18
    st_18 = 3
    dv_18 = sh_n_18
    act_18 = False
    ag_18 = True
    ab_18 = False
    at_18 = True
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def gr_n_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global st_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    till()
    _pc()
    v_18 = g_n_18
    og_18 = g_g_18
    ob_18 = g_b_18
    ot_18 = g_t_18
    st_18 = 1
    dv_18 = g_n_18
    act_18 = True
    ag_18 = True
    ab_18 = True
    at_18 = True

def noop_gr_18():
    global v_18
    global rg_18
    global rb_18
    global rt_18
    global w_18
    v_18 = gr_n_18
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def gg_b_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    plant(BUSH)
    v_18 = gr_n_18
    og_18 = gh_g_18
    ob_18 = noop_gr_18
    ot_18 = gb_t_18
    st_18 = 5
    dv_18 = gr_n_18
    act_18 = False
    ag_18 = True
    ab_18 = False
    at_18 = True
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def gg_t_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    plant(TREE)
    v_18 = gr_n_18
    og_18 = gh_g_18
    ob_18 = gt_b_18
    ot_18 = noop_gr_18
    st_18 = 6
    dv_18 = gr_n_18
    act_18 = False
    ag_18 = True
    ab_18 = True
    at_18 = False
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def gh_g_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    harvest()
    v_18 = gr_n_18
    og_18 = noop_gr_18
    ob_18 = gg_b_18
    ot_18 = gg_t_18
    st_18 = 0
    dv_18 = gr_n_18
    act_18 = False
    ag_18 = False
    ab_18 = True
    at_18 = True
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def gb_t_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    harvest()
    plant(TREE)
    v_18 = gr_n_18
    og_18 = gh_g_18
    ob_18 = gt_b_18
    ot_18 = noop_gr_18
    st_18 = 6
    dv_18 = gr_n_18
    act_18 = False
    ag_18 = True
    ab_18 = True
    at_18 = False
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def gt_b_18():
    global v_18
    global og_18
    global ob_18
    global ot_18
    global rg_18
    global rb_18
    global rt_18
    global st_18
    global w_18
    global act_18
    global dv_18
    global ag_18
    global ab_18
    global at_18
    harvest()
    plant(BUSH)
    v_18 = gr_n_18
    og_18 = gh_g_18
    ob_18 = noop_gr_18
    ot_18 = gb_t_18
    st_18 = 5
    dv_18 = gr_n_18
    act_18 = False
    ag_18 = True
    ab_18 = False
    at_18 = True
    rg_18 = False
    rb_18 = False
    rt_18 = False
    w_18 = None

def vt_18():
    global st_18
    global w_18
    global rg_18
    global rb_18
    global rt_18
    global act_18
    global ag_18
    global ab_18
    global at_18
    c = w_18
    if c:
        w_18 = None
        rg_18 = False
        rb_18 = False
        rt_18 = False
    ns = _vt_body(st_18, c)
    if ns < 0:
        return True
    st_18 = ns
    if ns == 1:
        act_18 = True
        ag_18 = True
        ab_18 = True
        at_18 = True
    else:
        act_18 = False
        if ns == 0 or ns == 2:
            ag_18 = False
            ab_18 = True
            at_18 = True
        elif ns == 3 or ns == 5:
            ag_18 = True
            ab_18 = False
            at_18 = True
        elif ns == 4 or ns == 6:
            ag_18 = True
            ab_18 = True
            at_18 = False
        else:
            ag_18 = True
            ab_18 = True
            at_18 = True
    return False

def g_n_19():
    _harv()
    _pc()

def g_g_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    _harv()
    plant(GRASS)
    v_19 = sg_n_19
    og_19 = noop_sg_19
    ob_19 = sg_b_19
    ot_19 = sg_t_19
    st_19 = 2
    dv_19 = sg_n_19
    act_19 = False
    ag_19 = False
    ab_19 = True
    at_19 = True
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def g_b_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    _harv()
    plant(BUSH)
    v_19 = sh_n_19
    og_19 = sh_g_19
    ob_19 = noop_sh_19
    ot_19 = sb_t_19
    st_19 = 3
    dv_19 = sh_n_19
    act_19 = False
    ag_19 = True
    ab_19 = False
    at_19 = True
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def g_t_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    _harv()
    plant(TREE)
    v_19 = sh_n_19
    og_19 = sh_g_19
    ob_19 = st_b_19
    ot_19 = noop_sh_19
    st_19 = 4
    dv_19 = sh_n_19
    act_19 = False
    ag_19 = True
    ab_19 = True
    at_19 = False
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def sg_n_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global st_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    _pc()
    v_19 = g_n_19
    og_19 = g_g_19
    ob_19 = g_b_19
    ot_19 = g_t_19
    st_19 = 1
    dv_19 = g_n_19
    act_19 = True
    ag_19 = True
    ab_19 = True
    at_19 = True

def noop_sg_19():
    global v_19
    global rg_19
    global rb_19
    global rt_19
    global w_19
    v_19 = sg_n_19
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def sg_b_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    plant(BUSH)
    v_19 = sh_n_19
    og_19 = sh_g_19
    ob_19 = noop_sh_19
    ot_19 = sb_t_19
    st_19 = 3
    dv_19 = sh_n_19
    act_19 = False
    ag_19 = True
    ab_19 = False
    at_19 = True
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def sg_t_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    plant(TREE)
    v_19 = sh_n_19
    og_19 = sh_g_19
    ob_19 = st_b_19
    ot_19 = noop_sh_19
    st_19 = 4
    dv_19 = sh_n_19
    act_19 = False
    ag_19 = True
    ab_19 = True
    at_19 = False
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def sh_n_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global st_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    harvest()
    _pc()
    v_19 = g_n_19
    og_19 = g_g_19
    ob_19 = g_b_19
    ot_19 = g_t_19
    st_19 = 1
    dv_19 = g_n_19
    act_19 = True
    ag_19 = True
    ab_19 = True
    at_19 = True

def sh_g_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    till()
    v_19 = gr_n_19
    og_19 = noop_gr_19
    ob_19 = gg_b_19
    ot_19 = gg_t_19
    st_19 = 0
    dv_19 = gr_n_19
    act_19 = False
    ag_19 = False
    ab_19 = True
    at_19 = True
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def noop_sh_19():
    global v_19
    global rg_19
    global rb_19
    global rt_19
    global w_19
    v_19 = sh_n_19
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def sb_t_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    harvest()
    plant(TREE)
    v_19 = sh_n_19
    og_19 = sh_g_19
    ob_19 = st_b_19
    ot_19 = noop_sh_19
    st_19 = 4
    dv_19 = sh_n_19
    act_19 = False
    ag_19 = True
    ab_19 = True
    at_19 = False
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def st_b_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    harvest()
    plant(BUSH)
    v_19 = sh_n_19
    og_19 = sh_g_19
    ob_19 = noop_sh_19
    ot_19 = sb_t_19
    st_19 = 3
    dv_19 = sh_n_19
    act_19 = False
    ag_19 = True
    ab_19 = False
    at_19 = True
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def gr_n_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global st_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    till()
    _pc()
    v_19 = g_n_19
    og_19 = g_g_19
    ob_19 = g_b_19
    ot_19 = g_t_19
    st_19 = 1
    dv_19 = g_n_19
    act_19 = True
    ag_19 = True
    ab_19 = True
    at_19 = True

def noop_gr_19():
    global v_19
    global rg_19
    global rb_19
    global rt_19
    global w_19
    v_19 = gr_n_19
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def gg_b_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    plant(BUSH)
    v_19 = gr_n_19
    og_19 = gh_g_19
    ob_19 = noop_gr_19
    ot_19 = gb_t_19
    st_19 = 5
    dv_19 = gr_n_19
    act_19 = False
    ag_19 = True
    ab_19 = False
    at_19 = True
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def gg_t_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    plant(TREE)
    v_19 = gr_n_19
    og_19 = gh_g_19
    ob_19 = gt_b_19
    ot_19 = noop_gr_19
    st_19 = 6
    dv_19 = gr_n_19
    act_19 = False
    ag_19 = True
    ab_19 = True
    at_19 = False
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def gh_g_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    harvest()
    v_19 = gr_n_19
    og_19 = noop_gr_19
    ob_19 = gg_b_19
    ot_19 = gg_t_19
    st_19 = 0
    dv_19 = gr_n_19
    act_19 = False
    ag_19 = False
    ab_19 = True
    at_19 = True
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def gb_t_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    harvest()
    plant(TREE)
    v_19 = gr_n_19
    og_19 = gh_g_19
    ob_19 = gt_b_19
    ot_19 = noop_gr_19
    st_19 = 6
    dv_19 = gr_n_19
    act_19 = False
    ag_19 = True
    ab_19 = True
    at_19 = False
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def gt_b_19():
    global v_19
    global og_19
    global ob_19
    global ot_19
    global rg_19
    global rb_19
    global rt_19
    global st_19
    global w_19
    global act_19
    global dv_19
    global ag_19
    global ab_19
    global at_19
    harvest()
    plant(BUSH)
    v_19 = gr_n_19
    og_19 = gh_g_19
    ob_19 = noop_gr_19
    ot_19 = gb_t_19
    st_19 = 5
    dv_19 = gr_n_19
    act_19 = False
    ag_19 = True
    ab_19 = False
    at_19 = True
    rg_19 = False
    rb_19 = False
    rt_19 = False
    w_19 = None

def vt_19():
    global st_19
    global w_19
    global rg_19
    global rb_19
    global rt_19
    global act_19
    global ag_19
    global ab_19
    global at_19
    c = w_19
    if c:
        w_19 = None
        rg_19 = False
        rb_19 = False
        rt_19 = False
    ns = _vt_body(st_19, c)
    if ns < 0:
        return True
    st_19 = ns
    if ns == 1:
        act_19 = True
        ag_19 = True
        ab_19 = True
        at_19 = True
    else:
        act_19 = False
        if ns == 0 or ns == 2:
            ag_19 = False
            ab_19 = True
            at_19 = True
        elif ns == 3 or ns == 5:
            ag_19 = True
            ab_19 = False
            at_19 = True
        elif ns == 4 or ns == 6:
            ag_19 = True
            ab_19 = True
            at_19 = False
        else:
            ag_19 = True
            ab_19 = True
            at_19 = True
    return False

def g_n_20():
    _harv()
    _pc()

def g_g_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    _harv()
    plant(GRASS)
    v_20 = sg_n_20
    og_20 = noop_sg_20
    ob_20 = sg_b_20
    ot_20 = sg_t_20
    st_20 = 2
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def g_b_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    _harv()
    plant(BUSH)
    v_20 = sh_n_20
    og_20 = sh_g_20
    ob_20 = noop_sh_20
    ot_20 = sb_t_20
    st_20 = 3
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def g_t_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    _harv()
    plant(TREE)
    v_20 = sh_n_20
    og_20 = sh_g_20
    ob_20 = st_b_20
    ot_20 = noop_sh_20
    st_20 = 4
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def sg_n_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global st_20
    _pc()
    v_20 = g_n_20
    og_20 = g_g_20
    ob_20 = g_b_20
    ot_20 = g_t_20
    st_20 = 1

def noop_sg_20():
    global v_20
    global rg_20
    global rb_20
    global rt_20
    global w_20
    v_20 = sg_n_20
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def sg_b_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    plant(BUSH)
    v_20 = sh_n_20
    og_20 = sh_g_20
    ob_20 = noop_sh_20
    ot_20 = sb_t_20
    st_20 = 3
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def sg_t_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    plant(TREE)
    v_20 = sh_n_20
    og_20 = sh_g_20
    ob_20 = st_b_20
    ot_20 = noop_sh_20
    st_20 = 4
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def sh_n_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global st_20
    harvest()
    _pc()
    v_20 = g_n_20
    og_20 = g_g_20
    ob_20 = g_b_20
    ot_20 = g_t_20
    st_20 = 1

def sh_g_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    till()
    v_20 = gr_n_20
    og_20 = noop_gr_20
    ob_20 = gg_b_20
    ot_20 = gg_t_20
    st_20 = 0
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def noop_sh_20():
    global v_20
    global rg_20
    global rb_20
    global rt_20
    global w_20
    v_20 = sh_n_20
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def sb_t_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    harvest()
    plant(TREE)
    v_20 = sh_n_20
    og_20 = sh_g_20
    ob_20 = st_b_20
    ot_20 = noop_sh_20
    st_20 = 4
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def st_b_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    harvest()
    plant(BUSH)
    v_20 = sh_n_20
    og_20 = sh_g_20
    ob_20 = noop_sh_20
    ot_20 = sb_t_20
    st_20 = 3
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def gr_n_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global st_20
    till()
    _pc()
    v_20 = g_n_20
    og_20 = g_g_20
    ob_20 = g_b_20
    ot_20 = g_t_20
    st_20 = 1

def noop_gr_20():
    global v_20
    global rg_20
    global rb_20
    global rt_20
    global w_20
    v_20 = gr_n_20
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def gg_b_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    plant(BUSH)
    v_20 = gr_n_20
    og_20 = gh_g_20
    ob_20 = noop_gr_20
    ot_20 = gb_t_20
    st_20 = 5
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def gg_t_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    plant(TREE)
    v_20 = gr_n_20
    og_20 = gh_g_20
    ob_20 = gt_b_20
    ot_20 = noop_gr_20
    st_20 = 6
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def gh_g_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    harvest()
    v_20 = gr_n_20
    og_20 = noop_gr_20
    ob_20 = gg_b_20
    ot_20 = gg_t_20
    st_20 = 0
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def gb_t_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    harvest()
    plant(TREE)
    v_20 = gr_n_20
    og_20 = gh_g_20
    ob_20 = gt_b_20
    ot_20 = noop_gr_20
    st_20 = 6
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def gt_b_20():
    global v_20
    global og_20
    global ob_20
    global ot_20
    global rg_20
    global rb_20
    global rt_20
    global st_20
    global w_20
    harvest()
    plant(BUSH)
    v_20 = gr_n_20
    og_20 = gh_g_20
    ob_20 = noop_gr_20
    ot_20 = gb_t_20
    st_20 = 5
    rg_20 = False
    rb_20 = False
    rt_20 = False
    w_20 = None

def vt_20():
    global st_20
    global w_20
    global rg_20
    global rb_20
    global rt_20
    c = w_20
    if c:
        w_20 = None
        rg_20 = False
        rb_20 = False
        rt_20 = False
    ns = _vt_body(st_20, c)
    if ns < 0:
        return True
    st_20 = ns
    return False

def g_n_21():
    _harv()
    _pc()

def g_g_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    _harv()
    plant(GRASS)
    v_21 = sg_n_21
    og_21 = noop_sg_21
    ob_21 = sg_b_21
    ot_21 = sg_t_21
    st_21 = 2
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def g_b_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    _harv()
    plant(BUSH)
    v_21 = sh_n_21
    og_21 = sh_g_21
    ob_21 = noop_sh_21
    ot_21 = sb_t_21
    st_21 = 3
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def g_t_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    _harv()
    plant(TREE)
    v_21 = sh_n_21
    og_21 = sh_g_21
    ob_21 = st_b_21
    ot_21 = noop_sh_21
    st_21 = 4
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def sg_n_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global st_21
    _pc()
    v_21 = g_n_21
    og_21 = g_g_21
    ob_21 = g_b_21
    ot_21 = g_t_21
    st_21 = 1

def noop_sg_21():
    global v_21
    global rg_21
    global rb_21
    global rt_21
    global w_21
    v_21 = sg_n_21
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def sg_b_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    plant(BUSH)
    v_21 = sh_n_21
    og_21 = sh_g_21
    ob_21 = noop_sh_21
    ot_21 = sb_t_21
    st_21 = 3
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def sg_t_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    plant(TREE)
    v_21 = sh_n_21
    og_21 = sh_g_21
    ob_21 = st_b_21
    ot_21 = noop_sh_21
    st_21 = 4
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def sh_n_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global st_21
    harvest()
    _pc()
    v_21 = g_n_21
    og_21 = g_g_21
    ob_21 = g_b_21
    ot_21 = g_t_21
    st_21 = 1

def sh_g_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    till()
    v_21 = gr_n_21
    og_21 = noop_gr_21
    ob_21 = gg_b_21
    ot_21 = gg_t_21
    st_21 = 0
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def noop_sh_21():
    global v_21
    global rg_21
    global rb_21
    global rt_21
    global w_21
    v_21 = sh_n_21
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def sb_t_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    harvest()
    plant(TREE)
    v_21 = sh_n_21
    og_21 = sh_g_21
    ob_21 = st_b_21
    ot_21 = noop_sh_21
    st_21 = 4
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def st_b_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    harvest()
    plant(BUSH)
    v_21 = sh_n_21
    og_21 = sh_g_21
    ob_21 = noop_sh_21
    ot_21 = sb_t_21
    st_21 = 3
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def gr_n_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global st_21
    till()
    _pc()
    v_21 = g_n_21
    og_21 = g_g_21
    ob_21 = g_b_21
    ot_21 = g_t_21
    st_21 = 1

def noop_gr_21():
    global v_21
    global rg_21
    global rb_21
    global rt_21
    global w_21
    v_21 = gr_n_21
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def gg_b_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    plant(BUSH)
    v_21 = gr_n_21
    og_21 = gh_g_21
    ob_21 = noop_gr_21
    ot_21 = gb_t_21
    st_21 = 5
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def gg_t_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    plant(TREE)
    v_21 = gr_n_21
    og_21 = gh_g_21
    ob_21 = gt_b_21
    ot_21 = noop_gr_21
    st_21 = 6
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def gh_g_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    harvest()
    v_21 = gr_n_21
    og_21 = noop_gr_21
    ob_21 = gg_b_21
    ot_21 = gg_t_21
    st_21 = 0
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def gb_t_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    harvest()
    plant(TREE)
    v_21 = gr_n_21
    og_21 = gh_g_21
    ob_21 = gt_b_21
    ot_21 = noop_gr_21
    st_21 = 6
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def gt_b_21():
    global v_21
    global og_21
    global ob_21
    global ot_21
    global rg_21
    global rb_21
    global rt_21
    global st_21
    global w_21
    harvest()
    plant(BUSH)
    v_21 = gr_n_21
    og_21 = gh_g_21
    ob_21 = noop_gr_21
    ot_21 = gb_t_21
    st_21 = 5
    rg_21 = False
    rb_21 = False
    rt_21 = False
    w_21 = None

def vt_21():
    global st_21
    global w_21
    global rg_21
    global rb_21
    global rt_21
    c = w_21
    if c:
        w_21 = None
        rg_21 = False
        rb_21 = False
        rt_21 = False
    ns = _vt_body(st_21, c)
    if ns < 0:
        return True
    st_21 = ns
    return False

def g_n_22():
    _harv()
    _pc()

def g_g_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    _harv()
    plant(GRASS)
    v_22 = sg_n_22
    og_22 = noop_sg_22
    ob_22 = sg_b_22
    ot_22 = sg_t_22
    st_22 = 2
    dv_22 = sg_n_22
    act_22 = False
    ag_22 = False
    ab_22 = True
    at_22 = True
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def g_b_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    _harv()
    plant(BUSH)
    v_22 = sh_n_22
    og_22 = sh_g_22
    ob_22 = noop_sh_22
    ot_22 = sb_t_22
    st_22 = 3
    dv_22 = sh_n_22
    act_22 = False
    ag_22 = True
    ab_22 = False
    at_22 = True
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def g_t_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    _harv()
    plant(TREE)
    v_22 = sh_n_22
    og_22 = sh_g_22
    ob_22 = st_b_22
    ot_22 = noop_sh_22
    st_22 = 4
    dv_22 = sh_n_22
    act_22 = False
    ag_22 = True
    ab_22 = True
    at_22 = False
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def sg_n_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global st_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    _pc()
    v_22 = g_n_22
    og_22 = g_g_22
    ob_22 = g_b_22
    ot_22 = g_t_22
    st_22 = 1
    dv_22 = g_n_22
    act_22 = True
    ag_22 = True
    ab_22 = True
    at_22 = True

def noop_sg_22():
    global v_22
    global rg_22
    global rb_22
    global rt_22
    global w_22
    v_22 = sg_n_22
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def sg_b_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    plant(BUSH)
    v_22 = sh_n_22
    og_22 = sh_g_22
    ob_22 = noop_sh_22
    ot_22 = sb_t_22
    st_22 = 3
    dv_22 = sh_n_22
    act_22 = False
    ag_22 = True
    ab_22 = False
    at_22 = True
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def sg_t_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    plant(TREE)
    v_22 = sh_n_22
    og_22 = sh_g_22
    ob_22 = st_b_22
    ot_22 = noop_sh_22
    st_22 = 4
    dv_22 = sh_n_22
    act_22 = False
    ag_22 = True
    ab_22 = True
    at_22 = False
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def sh_n_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global st_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    harvest()
    _pc()
    v_22 = g_n_22
    og_22 = g_g_22
    ob_22 = g_b_22
    ot_22 = g_t_22
    st_22 = 1
    dv_22 = g_n_22
    act_22 = True
    ag_22 = True
    ab_22 = True
    at_22 = True

def sh_g_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    till()
    v_22 = gr_n_22
    og_22 = noop_gr_22
    ob_22 = gg_b_22
    ot_22 = gg_t_22
    st_22 = 0
    dv_22 = gr_n_22
    act_22 = False
    ag_22 = False
    ab_22 = True
    at_22 = True
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def noop_sh_22():
    global v_22
    global rg_22
    global rb_22
    global rt_22
    global w_22
    v_22 = sh_n_22
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def sb_t_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    harvest()
    plant(TREE)
    v_22 = sh_n_22
    og_22 = sh_g_22
    ob_22 = st_b_22
    ot_22 = noop_sh_22
    st_22 = 4
    dv_22 = sh_n_22
    act_22 = False
    ag_22 = True
    ab_22 = True
    at_22 = False
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def st_b_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    harvest()
    plant(BUSH)
    v_22 = sh_n_22
    og_22 = sh_g_22
    ob_22 = noop_sh_22
    ot_22 = sb_t_22
    st_22 = 3
    dv_22 = sh_n_22
    act_22 = False
    ag_22 = True
    ab_22 = False
    at_22 = True
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def gr_n_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global st_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    till()
    _pc()
    v_22 = g_n_22
    og_22 = g_g_22
    ob_22 = g_b_22
    ot_22 = g_t_22
    st_22 = 1
    dv_22 = g_n_22
    act_22 = True
    ag_22 = True
    ab_22 = True
    at_22 = True

def noop_gr_22():
    global v_22
    global rg_22
    global rb_22
    global rt_22
    global w_22
    v_22 = gr_n_22
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def gg_b_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    plant(BUSH)
    v_22 = gr_n_22
    og_22 = gh_g_22
    ob_22 = noop_gr_22
    ot_22 = gb_t_22
    st_22 = 5
    dv_22 = gr_n_22
    act_22 = False
    ag_22 = True
    ab_22 = False
    at_22 = True
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def gg_t_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    plant(TREE)
    v_22 = gr_n_22
    og_22 = gh_g_22
    ob_22 = gt_b_22
    ot_22 = noop_gr_22
    st_22 = 6
    dv_22 = gr_n_22
    act_22 = False
    ag_22 = True
    ab_22 = True
    at_22 = False
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def gh_g_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    harvest()
    v_22 = gr_n_22
    og_22 = noop_gr_22
    ob_22 = gg_b_22
    ot_22 = gg_t_22
    st_22 = 0
    dv_22 = gr_n_22
    act_22 = False
    ag_22 = False
    ab_22 = True
    at_22 = True
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def gb_t_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    harvest()
    plant(TREE)
    v_22 = gr_n_22
    og_22 = gh_g_22
    ob_22 = gt_b_22
    ot_22 = noop_gr_22
    st_22 = 6
    dv_22 = gr_n_22
    act_22 = False
    ag_22 = True
    ab_22 = True
    at_22 = False
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def gt_b_22():
    global v_22
    global og_22
    global ob_22
    global ot_22
    global rg_22
    global rb_22
    global rt_22
    global st_22
    global w_22
    global act_22
    global dv_22
    global ag_22
    global ab_22
    global at_22
    harvest()
    plant(BUSH)
    v_22 = gr_n_22
    og_22 = gh_g_22
    ob_22 = noop_gr_22
    ot_22 = gb_t_22
    st_22 = 5
    dv_22 = gr_n_22
    act_22 = False
    ag_22 = True
    ab_22 = False
    at_22 = True
    rg_22 = False
    rb_22 = False
    rt_22 = False
    w_22 = None

def vt_22():
    global st_22
    global w_22
    global rg_22
    global rb_22
    global rt_22
    global act_22
    global ag_22
    global ab_22
    global at_22
    c = w_22
    if c:
        w_22 = None
        rg_22 = False
        rb_22 = False
        rt_22 = False
    ns = _vt_body(st_22, c)
    if ns < 0:
        return True
    st_22 = ns
    if ns == 1:
        act_22 = True
        ag_22 = True
        ab_22 = True
        at_22 = True
    else:
        act_22 = False
        if ns == 0 or ns == 2:
            ag_22 = False
            ab_22 = True
            at_22 = True
        elif ns == 3 or ns == 5:
            ag_22 = True
            ab_22 = False
            at_22 = True
        elif ns == 4 or ns == 6:
            ag_22 = True
            ab_22 = True
            at_22 = False
        else:
            ag_22 = True
            ab_22 = True
            at_22 = True
    return False

def g_n_23():
    _harv()
    _pc()

def g_g_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    _harv()
    plant(GRASS)
    v_23 = sg_n_23
    og_23 = noop_sg_23
    ob_23 = sg_b_23
    ot_23 = sg_t_23
    st_23 = 2
    dv_23 = sg_n_23
    act_23 = False
    ag_23 = False
    ab_23 = True
    at_23 = True
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def g_b_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    _harv()
    plant(BUSH)
    v_23 = sh_n_23
    og_23 = sh_g_23
    ob_23 = noop_sh_23
    ot_23 = sb_t_23
    st_23 = 3
    dv_23 = sh_n_23
    act_23 = False
    ag_23 = True
    ab_23 = False
    at_23 = True
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def g_t_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    _harv()
    plant(TREE)
    v_23 = sh_n_23
    og_23 = sh_g_23
    ob_23 = st_b_23
    ot_23 = noop_sh_23
    st_23 = 4
    dv_23 = sh_n_23
    act_23 = False
    ag_23 = True
    ab_23 = True
    at_23 = False
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def sg_n_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global st_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    _pc()
    v_23 = g_n_23
    og_23 = g_g_23
    ob_23 = g_b_23
    ot_23 = g_t_23
    st_23 = 1
    dv_23 = g_n_23
    act_23 = True
    ag_23 = True
    ab_23 = True
    at_23 = True

def noop_sg_23():
    global v_23
    global rg_23
    global rb_23
    global rt_23
    global w_23
    v_23 = sg_n_23
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def sg_b_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    plant(BUSH)
    v_23 = sh_n_23
    og_23 = sh_g_23
    ob_23 = noop_sh_23
    ot_23 = sb_t_23
    st_23 = 3
    dv_23 = sh_n_23
    act_23 = False
    ag_23 = True
    ab_23 = False
    at_23 = True
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def sg_t_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    plant(TREE)
    v_23 = sh_n_23
    og_23 = sh_g_23
    ob_23 = st_b_23
    ot_23 = noop_sh_23
    st_23 = 4
    dv_23 = sh_n_23
    act_23 = False
    ag_23 = True
    ab_23 = True
    at_23 = False
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def sh_n_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global st_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    harvest()
    _pc()
    v_23 = g_n_23
    og_23 = g_g_23
    ob_23 = g_b_23
    ot_23 = g_t_23
    st_23 = 1
    dv_23 = g_n_23
    act_23 = True
    ag_23 = True
    ab_23 = True
    at_23 = True

def sh_g_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    till()
    v_23 = gr_n_23
    og_23 = noop_gr_23
    ob_23 = gg_b_23
    ot_23 = gg_t_23
    st_23 = 0
    dv_23 = gr_n_23
    act_23 = False
    ag_23 = False
    ab_23 = True
    at_23 = True
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def noop_sh_23():
    global v_23
    global rg_23
    global rb_23
    global rt_23
    global w_23
    v_23 = sh_n_23
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def sb_t_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    harvest()
    plant(TREE)
    v_23 = sh_n_23
    og_23 = sh_g_23
    ob_23 = st_b_23
    ot_23 = noop_sh_23
    st_23 = 4
    dv_23 = sh_n_23
    act_23 = False
    ag_23 = True
    ab_23 = True
    at_23 = False
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def st_b_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    harvest()
    plant(BUSH)
    v_23 = sh_n_23
    og_23 = sh_g_23
    ob_23 = noop_sh_23
    ot_23 = sb_t_23
    st_23 = 3
    dv_23 = sh_n_23
    act_23 = False
    ag_23 = True
    ab_23 = False
    at_23 = True
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def gr_n_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global st_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    till()
    _pc()
    v_23 = g_n_23
    og_23 = g_g_23
    ob_23 = g_b_23
    ot_23 = g_t_23
    st_23 = 1
    dv_23 = g_n_23
    act_23 = True
    ag_23 = True
    ab_23 = True
    at_23 = True

def noop_gr_23():
    global v_23
    global rg_23
    global rb_23
    global rt_23
    global w_23
    v_23 = gr_n_23
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def gg_b_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    plant(BUSH)
    v_23 = gr_n_23
    og_23 = gh_g_23
    ob_23 = noop_gr_23
    ot_23 = gb_t_23
    st_23 = 5
    dv_23 = gr_n_23
    act_23 = False
    ag_23 = True
    ab_23 = False
    at_23 = True
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def gg_t_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    plant(TREE)
    v_23 = gr_n_23
    og_23 = gh_g_23
    ob_23 = gt_b_23
    ot_23 = noop_gr_23
    st_23 = 6
    dv_23 = gr_n_23
    act_23 = False
    ag_23 = True
    ab_23 = True
    at_23 = False
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def gh_g_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    harvest()
    v_23 = gr_n_23
    og_23 = noop_gr_23
    ob_23 = gg_b_23
    ot_23 = gg_t_23
    st_23 = 0
    dv_23 = gr_n_23
    act_23 = False
    ag_23 = False
    ab_23 = True
    at_23 = True
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def gb_t_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    harvest()
    plant(TREE)
    v_23 = gr_n_23
    og_23 = gh_g_23
    ob_23 = gt_b_23
    ot_23 = noop_gr_23
    st_23 = 6
    dv_23 = gr_n_23
    act_23 = False
    ag_23 = True
    ab_23 = True
    at_23 = False
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def gt_b_23():
    global v_23
    global og_23
    global ob_23
    global ot_23
    global rg_23
    global rb_23
    global rt_23
    global st_23
    global w_23
    global act_23
    global dv_23
    global ag_23
    global ab_23
    global at_23
    harvest()
    plant(BUSH)
    v_23 = gr_n_23
    og_23 = gh_g_23
    ob_23 = noop_gr_23
    ot_23 = gb_t_23
    st_23 = 5
    dv_23 = gr_n_23
    act_23 = False
    ag_23 = True
    ab_23 = False
    at_23 = True
    rg_23 = False
    rb_23 = False
    rt_23 = False
    w_23 = None

def vt_23():
    global st_23
    global w_23
    global rg_23
    global rb_23
    global rt_23
    global act_23
    global ag_23
    global ab_23
    global at_23
    c = w_23
    if c:
        w_23 = None
        rg_23 = False
        rb_23 = False
        rt_23 = False
    ns = _vt_body(st_23, c)
    if ns < 0:
        return True
    st_23 = ns
    if ns == 1:
        act_23 = True
        ag_23 = True
        ab_23 = True
        at_23 = True
    else:
        act_23 = False
        if ns == 0 or ns == 2:
            ag_23 = False
            ab_23 = True
            at_23 = True
        elif ns == 3 or ns == 5:
            ag_23 = True
            ab_23 = False
            at_23 = True
        elif ns == 4 or ns == 6:
            ag_23 = True
            ab_23 = True
            at_23 = False
        else:
            ag_23 = True
            ab_23 = True
            at_23 = True
    return False

def g_n_24():
    _harv()
    _pc()

def g_g_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    _harv()
    plant(GRASS)
    v_24 = sg_n_24
    og_24 = noop_sg_24
    ob_24 = sg_b_24
    ot_24 = sg_t_24
    st_24 = 2
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def g_b_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    _harv()
    plant(BUSH)
    v_24 = sh_n_24
    og_24 = sh_g_24
    ob_24 = noop_sh_24
    ot_24 = sb_t_24
    st_24 = 3
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def g_t_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    _harv()
    plant(TREE)
    v_24 = sh_n_24
    og_24 = sh_g_24
    ob_24 = st_b_24
    ot_24 = noop_sh_24
    st_24 = 4
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def sg_n_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global st_24
    _pc()
    v_24 = g_n_24
    og_24 = g_g_24
    ob_24 = g_b_24
    ot_24 = g_t_24
    st_24 = 1

def noop_sg_24():
    global v_24
    global rg_24
    global rb_24
    global rt_24
    global w_24
    v_24 = sg_n_24
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def sg_b_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    plant(BUSH)
    v_24 = sh_n_24
    og_24 = sh_g_24
    ob_24 = noop_sh_24
    ot_24 = sb_t_24
    st_24 = 3
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def sg_t_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    plant(TREE)
    v_24 = sh_n_24
    og_24 = sh_g_24
    ob_24 = st_b_24
    ot_24 = noop_sh_24
    st_24 = 4
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def sh_n_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global st_24
    harvest()
    _pc()
    v_24 = g_n_24
    og_24 = g_g_24
    ob_24 = g_b_24
    ot_24 = g_t_24
    st_24 = 1

def sh_g_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    till()
    v_24 = gr_n_24
    og_24 = noop_gr_24
    ob_24 = gg_b_24
    ot_24 = gg_t_24
    st_24 = 0
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def noop_sh_24():
    global v_24
    global rg_24
    global rb_24
    global rt_24
    global w_24
    v_24 = sh_n_24
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def sb_t_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    harvest()
    plant(TREE)
    v_24 = sh_n_24
    og_24 = sh_g_24
    ob_24 = st_b_24
    ot_24 = noop_sh_24
    st_24 = 4
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def st_b_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    harvest()
    plant(BUSH)
    v_24 = sh_n_24
    og_24 = sh_g_24
    ob_24 = noop_sh_24
    ot_24 = sb_t_24
    st_24 = 3
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def gr_n_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global st_24
    till()
    _pc()
    v_24 = g_n_24
    og_24 = g_g_24
    ob_24 = g_b_24
    ot_24 = g_t_24
    st_24 = 1

def noop_gr_24():
    global v_24
    global rg_24
    global rb_24
    global rt_24
    global w_24
    v_24 = gr_n_24
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def gg_b_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    plant(BUSH)
    v_24 = gr_n_24
    og_24 = gh_g_24
    ob_24 = noop_gr_24
    ot_24 = gb_t_24
    st_24 = 5
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def gg_t_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    plant(TREE)
    v_24 = gr_n_24
    og_24 = gh_g_24
    ob_24 = gt_b_24
    ot_24 = noop_gr_24
    st_24 = 6
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def gh_g_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    harvest()
    v_24 = gr_n_24
    og_24 = noop_gr_24
    ob_24 = gg_b_24
    ot_24 = gg_t_24
    st_24 = 0
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def gb_t_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    harvest()
    plant(TREE)
    v_24 = gr_n_24
    og_24 = gh_g_24
    ob_24 = gt_b_24
    ot_24 = noop_gr_24
    st_24 = 6
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def gt_b_24():
    global v_24
    global og_24
    global ob_24
    global ot_24
    global rg_24
    global rb_24
    global rt_24
    global st_24
    global w_24
    harvest()
    plant(BUSH)
    v_24 = gr_n_24
    og_24 = gh_g_24
    ob_24 = noop_gr_24
    ot_24 = gb_t_24
    st_24 = 5
    rg_24 = False
    rb_24 = False
    rt_24 = False
    w_24 = None

def vt_24():
    global st_24
    global w_24
    global rg_24
    global rb_24
    global rt_24
    c = w_24
    if c:
        w_24 = None
        rg_24 = False
        rb_24 = False
        rt_24 = False
    ns = _vt_body(st_24, c)
    if ns < 0:
        return True
    st_24 = ns
    return False

def g_n_25():
    _harv()
    _pc()

def g_g_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    _harv()
    plant(GRASS)
    v_25 = sg_n_25
    og_25 = noop_sg_25
    ob_25 = sg_b_25
    ot_25 = sg_t_25
    st_25 = 2
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def g_b_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    _harv()
    plant(BUSH)
    v_25 = sh_n_25
    og_25 = sh_g_25
    ob_25 = noop_sh_25
    ot_25 = sb_t_25
    st_25 = 3
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def g_t_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    _harv()
    plant(TREE)
    v_25 = sh_n_25
    og_25 = sh_g_25
    ob_25 = st_b_25
    ot_25 = noop_sh_25
    st_25 = 4
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def sg_n_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global st_25
    _pc()
    v_25 = g_n_25
    og_25 = g_g_25
    ob_25 = g_b_25
    ot_25 = g_t_25
    st_25 = 1

def noop_sg_25():
    global v_25
    global rg_25
    global rb_25
    global rt_25
    global w_25
    v_25 = sg_n_25
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def sg_b_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    plant(BUSH)
    v_25 = sh_n_25
    og_25 = sh_g_25
    ob_25 = noop_sh_25
    ot_25 = sb_t_25
    st_25 = 3
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def sg_t_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    plant(TREE)
    v_25 = sh_n_25
    og_25 = sh_g_25
    ob_25 = st_b_25
    ot_25 = noop_sh_25
    st_25 = 4
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def sh_n_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global st_25
    harvest()
    _pc()
    v_25 = g_n_25
    og_25 = g_g_25
    ob_25 = g_b_25
    ot_25 = g_t_25
    st_25 = 1

def sh_g_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    till()
    v_25 = gr_n_25
    og_25 = noop_gr_25
    ob_25 = gg_b_25
    ot_25 = gg_t_25
    st_25 = 0
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def noop_sh_25():
    global v_25
    global rg_25
    global rb_25
    global rt_25
    global w_25
    v_25 = sh_n_25
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def sb_t_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    harvest()
    plant(TREE)
    v_25 = sh_n_25
    og_25 = sh_g_25
    ob_25 = st_b_25
    ot_25 = noop_sh_25
    st_25 = 4
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def st_b_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    harvest()
    plant(BUSH)
    v_25 = sh_n_25
    og_25 = sh_g_25
    ob_25 = noop_sh_25
    ot_25 = sb_t_25
    st_25 = 3
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def gr_n_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global st_25
    till()
    _pc()
    v_25 = g_n_25
    og_25 = g_g_25
    ob_25 = g_b_25
    ot_25 = g_t_25
    st_25 = 1

def noop_gr_25():
    global v_25
    global rg_25
    global rb_25
    global rt_25
    global w_25
    v_25 = gr_n_25
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def gg_b_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    plant(BUSH)
    v_25 = gr_n_25
    og_25 = gh_g_25
    ob_25 = noop_gr_25
    ot_25 = gb_t_25
    st_25 = 5
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def gg_t_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    plant(TREE)
    v_25 = gr_n_25
    og_25 = gh_g_25
    ob_25 = gt_b_25
    ot_25 = noop_gr_25
    st_25 = 6
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def gh_g_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    harvest()
    v_25 = gr_n_25
    og_25 = noop_gr_25
    ob_25 = gg_b_25
    ot_25 = gg_t_25
    st_25 = 0
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def gb_t_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    harvest()
    plant(TREE)
    v_25 = gr_n_25
    og_25 = gh_g_25
    ob_25 = gt_b_25
    ot_25 = noop_gr_25
    st_25 = 6
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def gt_b_25():
    global v_25
    global og_25
    global ob_25
    global ot_25
    global rg_25
    global rb_25
    global rt_25
    global st_25
    global w_25
    harvest()
    plant(BUSH)
    v_25 = gr_n_25
    og_25 = gh_g_25
    ob_25 = noop_gr_25
    ot_25 = gb_t_25
    st_25 = 5
    rg_25 = False
    rb_25 = False
    rt_25 = False
    w_25 = None

def vt_25():
    global st_25
    global w_25
    global rg_25
    global rb_25
    global rt_25
    c = w_25
    if c:
        w_25 = None
        rg_25 = False
        rb_25 = False
        rt_25 = False
    ns = _vt_body(st_25, c)
    if ns < 0:
        return True
    st_25 = ns
    return False

def g_n_26():
    _harv()
    _pc()

def g_g_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    _harv()
    plant(GRASS)
    v_26 = sg_n_26
    og_26 = noop_sg_26
    ob_26 = sg_b_26
    ot_26 = sg_t_26
    st_26 = 2
    dv_26 = sg_n_26
    act_26 = False
    ag_26 = False
    ab_26 = True
    at_26 = True
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def g_b_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    _harv()
    plant(BUSH)
    v_26 = sh_n_26
    og_26 = sh_g_26
    ob_26 = noop_sh_26
    ot_26 = sb_t_26
    st_26 = 3
    dv_26 = sh_n_26
    act_26 = False
    ag_26 = True
    ab_26 = False
    at_26 = True
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def g_t_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    _harv()
    plant(TREE)
    v_26 = sh_n_26
    og_26 = sh_g_26
    ob_26 = st_b_26
    ot_26 = noop_sh_26
    st_26 = 4
    dv_26 = sh_n_26
    act_26 = False
    ag_26 = True
    ab_26 = True
    at_26 = False
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def sg_n_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global st_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    _pc()
    v_26 = g_n_26
    og_26 = g_g_26
    ob_26 = g_b_26
    ot_26 = g_t_26
    st_26 = 1
    dv_26 = g_n_26
    act_26 = True
    ag_26 = True
    ab_26 = True
    at_26 = True

def noop_sg_26():
    global v_26
    global rg_26
    global rb_26
    global rt_26
    global w_26
    v_26 = sg_n_26
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def sg_b_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    plant(BUSH)
    v_26 = sh_n_26
    og_26 = sh_g_26
    ob_26 = noop_sh_26
    ot_26 = sb_t_26
    st_26 = 3
    dv_26 = sh_n_26
    act_26 = False
    ag_26 = True
    ab_26 = False
    at_26 = True
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def sg_t_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    plant(TREE)
    v_26 = sh_n_26
    og_26 = sh_g_26
    ob_26 = st_b_26
    ot_26 = noop_sh_26
    st_26 = 4
    dv_26 = sh_n_26
    act_26 = False
    ag_26 = True
    ab_26 = True
    at_26 = False
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def sh_n_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global st_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    harvest()
    _pc()
    v_26 = g_n_26
    og_26 = g_g_26
    ob_26 = g_b_26
    ot_26 = g_t_26
    st_26 = 1
    dv_26 = g_n_26
    act_26 = True
    ag_26 = True
    ab_26 = True
    at_26 = True

def sh_g_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    till()
    v_26 = gr_n_26
    og_26 = noop_gr_26
    ob_26 = gg_b_26
    ot_26 = gg_t_26
    st_26 = 0
    dv_26 = gr_n_26
    act_26 = False
    ag_26 = False
    ab_26 = True
    at_26 = True
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def noop_sh_26():
    global v_26
    global rg_26
    global rb_26
    global rt_26
    global w_26
    v_26 = sh_n_26
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def sb_t_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    harvest()
    plant(TREE)
    v_26 = sh_n_26
    og_26 = sh_g_26
    ob_26 = st_b_26
    ot_26 = noop_sh_26
    st_26 = 4
    dv_26 = sh_n_26
    act_26 = False
    ag_26 = True
    ab_26 = True
    at_26 = False
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def st_b_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    harvest()
    plant(BUSH)
    v_26 = sh_n_26
    og_26 = sh_g_26
    ob_26 = noop_sh_26
    ot_26 = sb_t_26
    st_26 = 3
    dv_26 = sh_n_26
    act_26 = False
    ag_26 = True
    ab_26 = False
    at_26 = True
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def gr_n_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global st_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    till()
    _pc()
    v_26 = g_n_26
    og_26 = g_g_26
    ob_26 = g_b_26
    ot_26 = g_t_26
    st_26 = 1
    dv_26 = g_n_26
    act_26 = True
    ag_26 = True
    ab_26 = True
    at_26 = True

def noop_gr_26():
    global v_26
    global rg_26
    global rb_26
    global rt_26
    global w_26
    v_26 = gr_n_26
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def gg_b_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    plant(BUSH)
    v_26 = gr_n_26
    og_26 = gh_g_26
    ob_26 = noop_gr_26
    ot_26 = gb_t_26
    st_26 = 5
    dv_26 = gr_n_26
    act_26 = False
    ag_26 = True
    ab_26 = False
    at_26 = True
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def gg_t_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    plant(TREE)
    v_26 = gr_n_26
    og_26 = gh_g_26
    ob_26 = gt_b_26
    ot_26 = noop_gr_26
    st_26 = 6
    dv_26 = gr_n_26
    act_26 = False
    ag_26 = True
    ab_26 = True
    at_26 = False
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def gh_g_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    harvest()
    v_26 = gr_n_26
    og_26 = noop_gr_26
    ob_26 = gg_b_26
    ot_26 = gg_t_26
    st_26 = 0
    dv_26 = gr_n_26
    act_26 = False
    ag_26 = False
    ab_26 = True
    at_26 = True
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def gb_t_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    harvest()
    plant(TREE)
    v_26 = gr_n_26
    og_26 = gh_g_26
    ob_26 = gt_b_26
    ot_26 = noop_gr_26
    st_26 = 6
    dv_26 = gr_n_26
    act_26 = False
    ag_26 = True
    ab_26 = True
    at_26 = False
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def gt_b_26():
    global v_26
    global og_26
    global ob_26
    global ot_26
    global rg_26
    global rb_26
    global rt_26
    global st_26
    global w_26
    global act_26
    global dv_26
    global ag_26
    global ab_26
    global at_26
    harvest()
    plant(BUSH)
    v_26 = gr_n_26
    og_26 = gh_g_26
    ob_26 = noop_gr_26
    ot_26 = gb_t_26
    st_26 = 5
    dv_26 = gr_n_26
    act_26 = False
    ag_26 = True
    ab_26 = False
    at_26 = True
    rg_26 = False
    rb_26 = False
    rt_26 = False
    w_26 = None

def vt_26():
    global st_26
    global w_26
    global rg_26
    global rb_26
    global rt_26
    global act_26
    global ag_26
    global ab_26
    global at_26
    c = w_26
    if c:
        w_26 = None
        rg_26 = False
        rb_26 = False
        rt_26 = False
    ns = _vt_body(st_26, c)
    if ns < 0:
        return True
    st_26 = ns
    if ns == 1:
        act_26 = True
        ag_26 = True
        ab_26 = True
        at_26 = True
    else:
        act_26 = False
        if ns == 0 or ns == 2:
            ag_26 = False
            ab_26 = True
            at_26 = True
        elif ns == 3 or ns == 5:
            ag_26 = True
            ab_26 = False
            at_26 = True
        elif ns == 4 or ns == 6:
            ag_26 = True
            ab_26 = True
            at_26 = False
        else:
            ag_26 = True
            ab_26 = True
            at_26 = True
    return False

def g_n_27():
    _harv()
    _pc()

def g_g_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    _harv()
    plant(GRASS)
    v_27 = sg_n_27
    og_27 = noop_sg_27
    ob_27 = sg_b_27
    ot_27 = sg_t_27
    st_27 = 2
    dv_27 = sg_n_27
    act_27 = False
    ag_27 = False
    ab_27 = True
    at_27 = True
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def g_b_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    _harv()
    plant(BUSH)
    v_27 = sh_n_27
    og_27 = sh_g_27
    ob_27 = noop_sh_27
    ot_27 = sb_t_27
    st_27 = 3
    dv_27 = sh_n_27
    act_27 = False
    ag_27 = True
    ab_27 = False
    at_27 = True
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def g_t_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    _harv()
    plant(TREE)
    v_27 = sh_n_27
    og_27 = sh_g_27
    ob_27 = st_b_27
    ot_27 = noop_sh_27
    st_27 = 4
    dv_27 = sh_n_27
    act_27 = False
    ag_27 = True
    ab_27 = True
    at_27 = False
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def sg_n_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global st_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    _pc()
    v_27 = g_n_27
    og_27 = g_g_27
    ob_27 = g_b_27
    ot_27 = g_t_27
    st_27 = 1
    dv_27 = g_n_27
    act_27 = True
    ag_27 = True
    ab_27 = True
    at_27 = True

def noop_sg_27():
    global v_27
    global rg_27
    global rb_27
    global rt_27
    global w_27
    v_27 = sg_n_27
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def sg_b_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    plant(BUSH)
    v_27 = sh_n_27
    og_27 = sh_g_27
    ob_27 = noop_sh_27
    ot_27 = sb_t_27
    st_27 = 3
    dv_27 = sh_n_27
    act_27 = False
    ag_27 = True
    ab_27 = False
    at_27 = True
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def sg_t_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    plant(TREE)
    v_27 = sh_n_27
    og_27 = sh_g_27
    ob_27 = st_b_27
    ot_27 = noop_sh_27
    st_27 = 4
    dv_27 = sh_n_27
    act_27 = False
    ag_27 = True
    ab_27 = True
    at_27 = False
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def sh_n_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global st_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    harvest()
    _pc()
    v_27 = g_n_27
    og_27 = g_g_27
    ob_27 = g_b_27
    ot_27 = g_t_27
    st_27 = 1
    dv_27 = g_n_27
    act_27 = True
    ag_27 = True
    ab_27 = True
    at_27 = True

def sh_g_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    till()
    v_27 = gr_n_27
    og_27 = noop_gr_27
    ob_27 = gg_b_27
    ot_27 = gg_t_27
    st_27 = 0
    dv_27 = gr_n_27
    act_27 = False
    ag_27 = False
    ab_27 = True
    at_27 = True
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def noop_sh_27():
    global v_27
    global rg_27
    global rb_27
    global rt_27
    global w_27
    v_27 = sh_n_27
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def sb_t_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    harvest()
    plant(TREE)
    v_27 = sh_n_27
    og_27 = sh_g_27
    ob_27 = st_b_27
    ot_27 = noop_sh_27
    st_27 = 4
    dv_27 = sh_n_27
    act_27 = False
    ag_27 = True
    ab_27 = True
    at_27 = False
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def st_b_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    harvest()
    plant(BUSH)
    v_27 = sh_n_27
    og_27 = sh_g_27
    ob_27 = noop_sh_27
    ot_27 = sb_t_27
    st_27 = 3
    dv_27 = sh_n_27
    act_27 = False
    ag_27 = True
    ab_27 = False
    at_27 = True
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def gr_n_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global st_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    till()
    _pc()
    v_27 = g_n_27
    og_27 = g_g_27
    ob_27 = g_b_27
    ot_27 = g_t_27
    st_27 = 1
    dv_27 = g_n_27
    act_27 = True
    ag_27 = True
    ab_27 = True
    at_27 = True

def noop_gr_27():
    global v_27
    global rg_27
    global rb_27
    global rt_27
    global w_27
    v_27 = gr_n_27
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def gg_b_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    plant(BUSH)
    v_27 = gr_n_27
    og_27 = gh_g_27
    ob_27 = noop_gr_27
    ot_27 = gb_t_27
    st_27 = 5
    dv_27 = gr_n_27
    act_27 = False
    ag_27 = True
    ab_27 = False
    at_27 = True
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def gg_t_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    plant(TREE)
    v_27 = gr_n_27
    og_27 = gh_g_27
    ob_27 = gt_b_27
    ot_27 = noop_gr_27
    st_27 = 6
    dv_27 = gr_n_27
    act_27 = False
    ag_27 = True
    ab_27 = True
    at_27 = False
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def gh_g_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    harvest()
    v_27 = gr_n_27
    og_27 = noop_gr_27
    ob_27 = gg_b_27
    ot_27 = gg_t_27
    st_27 = 0
    dv_27 = gr_n_27
    act_27 = False
    ag_27 = False
    ab_27 = True
    at_27 = True
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def gb_t_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    harvest()
    plant(TREE)
    v_27 = gr_n_27
    og_27 = gh_g_27
    ob_27 = gt_b_27
    ot_27 = noop_gr_27
    st_27 = 6
    dv_27 = gr_n_27
    act_27 = False
    ag_27 = True
    ab_27 = True
    at_27 = False
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def gt_b_27():
    global v_27
    global og_27
    global ob_27
    global ot_27
    global rg_27
    global rb_27
    global rt_27
    global st_27
    global w_27
    global act_27
    global dv_27
    global ag_27
    global ab_27
    global at_27
    harvest()
    plant(BUSH)
    v_27 = gr_n_27
    og_27 = gh_g_27
    ob_27 = noop_gr_27
    ot_27 = gb_t_27
    st_27 = 5
    dv_27 = gr_n_27
    act_27 = False
    ag_27 = True
    ab_27 = False
    at_27 = True
    rg_27 = False
    rb_27 = False
    rt_27 = False
    w_27 = None

def vt_27():
    global st_27
    global w_27
    global rg_27
    global rb_27
    global rt_27
    global act_27
    global ag_27
    global ab_27
    global at_27
    c = w_27
    if c:
        w_27 = None
        rg_27 = False
        rb_27 = False
        rt_27 = False
    ns = _vt_body(st_27, c)
    if ns < 0:
        return True
    st_27 = ns
    if ns == 1:
        act_27 = True
        ag_27 = True
        ab_27 = True
        at_27 = True
    else:
        act_27 = False
        if ns == 0 or ns == 2:
            ag_27 = False
            ab_27 = True
            at_27 = True
        elif ns == 3 or ns == 5:
            ag_27 = True
            ab_27 = False
            at_27 = True
        elif ns == 4 or ns == 6:
            ag_27 = True
            ab_27 = True
            at_27 = False
        else:
            ag_27 = True
            ab_27 = True
            at_27 = True
    return False

def g_n_28():
    _harv()
    _pc()

def g_g_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    _harv()
    plant(GRASS)
    v_28 = sg_n_28
    og_28 = noop_sg_28
    ob_28 = sg_b_28
    ot_28 = sg_t_28
    st_28 = 2
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def g_b_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    _harv()
    plant(BUSH)
    v_28 = sh_n_28
    og_28 = sh_g_28
    ob_28 = noop_sh_28
    ot_28 = sb_t_28
    st_28 = 3
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def g_t_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    _harv()
    plant(TREE)
    v_28 = sh_n_28
    og_28 = sh_g_28
    ob_28 = st_b_28
    ot_28 = noop_sh_28
    st_28 = 4
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def sg_n_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global st_28
    _pc()
    v_28 = g_n_28
    og_28 = g_g_28
    ob_28 = g_b_28
    ot_28 = g_t_28
    st_28 = 1

def noop_sg_28():
    global v_28
    global rg_28
    global rb_28
    global rt_28
    global w_28
    v_28 = sg_n_28
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def sg_b_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    plant(BUSH)
    v_28 = sh_n_28
    og_28 = sh_g_28
    ob_28 = noop_sh_28
    ot_28 = sb_t_28
    st_28 = 3
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def sg_t_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    plant(TREE)
    v_28 = sh_n_28
    og_28 = sh_g_28
    ob_28 = st_b_28
    ot_28 = noop_sh_28
    st_28 = 4
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def sh_n_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global st_28
    harvest()
    _pc()
    v_28 = g_n_28
    og_28 = g_g_28
    ob_28 = g_b_28
    ot_28 = g_t_28
    st_28 = 1

def sh_g_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    till()
    v_28 = gr_n_28
    og_28 = noop_gr_28
    ob_28 = gg_b_28
    ot_28 = gg_t_28
    st_28 = 0
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def noop_sh_28():
    global v_28
    global rg_28
    global rb_28
    global rt_28
    global w_28
    v_28 = sh_n_28
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def sb_t_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    harvest()
    plant(TREE)
    v_28 = sh_n_28
    og_28 = sh_g_28
    ob_28 = st_b_28
    ot_28 = noop_sh_28
    st_28 = 4
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def st_b_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    harvest()
    plant(BUSH)
    v_28 = sh_n_28
    og_28 = sh_g_28
    ob_28 = noop_sh_28
    ot_28 = sb_t_28
    st_28 = 3
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def gr_n_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global st_28
    till()
    _pc()
    v_28 = g_n_28
    og_28 = g_g_28
    ob_28 = g_b_28
    ot_28 = g_t_28
    st_28 = 1

def noop_gr_28():
    global v_28
    global rg_28
    global rb_28
    global rt_28
    global w_28
    v_28 = gr_n_28
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def gg_b_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    plant(BUSH)
    v_28 = gr_n_28
    og_28 = gh_g_28
    ob_28 = noop_gr_28
    ot_28 = gb_t_28
    st_28 = 5
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def gg_t_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    plant(TREE)
    v_28 = gr_n_28
    og_28 = gh_g_28
    ob_28 = gt_b_28
    ot_28 = noop_gr_28
    st_28 = 6
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def gh_g_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    harvest()
    v_28 = gr_n_28
    og_28 = noop_gr_28
    ob_28 = gg_b_28
    ot_28 = gg_t_28
    st_28 = 0
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def gb_t_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    harvest()
    plant(TREE)
    v_28 = gr_n_28
    og_28 = gh_g_28
    ob_28 = gt_b_28
    ot_28 = noop_gr_28
    st_28 = 6
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def gt_b_28():
    global v_28
    global og_28
    global ob_28
    global ot_28
    global rg_28
    global rb_28
    global rt_28
    global st_28
    global w_28
    harvest()
    plant(BUSH)
    v_28 = gr_n_28
    og_28 = gh_g_28
    ob_28 = noop_gr_28
    ot_28 = gb_t_28
    st_28 = 5
    rg_28 = False
    rb_28 = False
    rt_28 = False
    w_28 = None

def vt_28():
    global st_28
    global w_28
    global rg_28
    global rb_28
    global rt_28
    c = w_28
    if c:
        w_28 = None
        rg_28 = False
        rb_28 = False
        rt_28 = False
    ns = _vt_body(st_28, c)
    if ns < 0:
        return True
    st_28 = ns
    return False

def g_n_29():
    _harv()
    _pc()

def g_g_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    _harv()
    plant(GRASS)
    v_29 = sg_n_29
    og_29 = noop_sg_29
    ob_29 = sg_b_29
    ot_29 = sg_t_29
    st_29 = 2
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def g_b_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    _harv()
    plant(BUSH)
    v_29 = sh_n_29
    og_29 = sh_g_29
    ob_29 = noop_sh_29
    ot_29 = sb_t_29
    st_29 = 3
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def g_t_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    _harv()
    plant(TREE)
    v_29 = sh_n_29
    og_29 = sh_g_29
    ob_29 = st_b_29
    ot_29 = noop_sh_29
    st_29 = 4
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def sg_n_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global st_29
    _pc()
    v_29 = g_n_29
    og_29 = g_g_29
    ob_29 = g_b_29
    ot_29 = g_t_29
    st_29 = 1

def noop_sg_29():
    global v_29
    global rg_29
    global rb_29
    global rt_29
    global w_29
    v_29 = sg_n_29
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def sg_b_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    plant(BUSH)
    v_29 = sh_n_29
    og_29 = sh_g_29
    ob_29 = noop_sh_29
    ot_29 = sb_t_29
    st_29 = 3
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def sg_t_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    plant(TREE)
    v_29 = sh_n_29
    og_29 = sh_g_29
    ob_29 = st_b_29
    ot_29 = noop_sh_29
    st_29 = 4
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def sh_n_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global st_29
    harvest()
    _pc()
    v_29 = g_n_29
    og_29 = g_g_29
    ob_29 = g_b_29
    ot_29 = g_t_29
    st_29 = 1

def sh_g_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    till()
    v_29 = gr_n_29
    og_29 = noop_gr_29
    ob_29 = gg_b_29
    ot_29 = gg_t_29
    st_29 = 0
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def noop_sh_29():
    global v_29
    global rg_29
    global rb_29
    global rt_29
    global w_29
    v_29 = sh_n_29
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def sb_t_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    harvest()
    plant(TREE)
    v_29 = sh_n_29
    og_29 = sh_g_29
    ob_29 = st_b_29
    ot_29 = noop_sh_29
    st_29 = 4
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def st_b_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    harvest()
    plant(BUSH)
    v_29 = sh_n_29
    og_29 = sh_g_29
    ob_29 = noop_sh_29
    ot_29 = sb_t_29
    st_29 = 3
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def gr_n_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global st_29
    till()
    _pc()
    v_29 = g_n_29
    og_29 = g_g_29
    ob_29 = g_b_29
    ot_29 = g_t_29
    st_29 = 1

def noop_gr_29():
    global v_29
    global rg_29
    global rb_29
    global rt_29
    global w_29
    v_29 = gr_n_29
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def gg_b_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    plant(BUSH)
    v_29 = gr_n_29
    og_29 = gh_g_29
    ob_29 = noop_gr_29
    ot_29 = gb_t_29
    st_29 = 5
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def gg_t_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    plant(TREE)
    v_29 = gr_n_29
    og_29 = gh_g_29
    ob_29 = gt_b_29
    ot_29 = noop_gr_29
    st_29 = 6
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def gh_g_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    harvest()
    v_29 = gr_n_29
    og_29 = noop_gr_29
    ob_29 = gg_b_29
    ot_29 = gg_t_29
    st_29 = 0
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def gb_t_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    harvest()
    plant(TREE)
    v_29 = gr_n_29
    og_29 = gh_g_29
    ob_29 = gt_b_29
    ot_29 = noop_gr_29
    st_29 = 6
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def gt_b_29():
    global v_29
    global og_29
    global ob_29
    global ot_29
    global rg_29
    global rb_29
    global rt_29
    global st_29
    global w_29
    harvest()
    plant(BUSH)
    v_29 = gr_n_29
    og_29 = gh_g_29
    ob_29 = noop_gr_29
    ot_29 = gb_t_29
    st_29 = 5
    rg_29 = False
    rb_29 = False
    rt_29 = False
    w_29 = None

def vt_29():
    global st_29
    global w_29
    global rg_29
    global rb_29
    global rt_29
    c = w_29
    if c:
        w_29 = None
        rg_29 = False
        rb_29 = False
        rt_29 = False
    ns = _vt_body(st_29, c)
    if ns < 0:
        return True
    st_29 = ns
    return False

def g_n_30():
    _harv()
    _pc()

def g_g_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    _harv()
    plant(GRASS)
    v_30 = sg_n_30
    og_30 = noop_sg_30
    ob_30 = sg_b_30
    ot_30 = sg_t_30
    st_30 = 2
    dv_30 = sg_n_30
    act_30 = False
    ag_30 = False
    ab_30 = True
    at_30 = True
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def g_b_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    _harv()
    plant(BUSH)
    v_30 = sh_n_30
    og_30 = sh_g_30
    ob_30 = noop_sh_30
    ot_30 = sb_t_30
    st_30 = 3
    dv_30 = sh_n_30
    act_30 = False
    ag_30 = True
    ab_30 = False
    at_30 = True
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def g_t_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    _harv()
    plant(TREE)
    v_30 = sh_n_30
    og_30 = sh_g_30
    ob_30 = st_b_30
    ot_30 = noop_sh_30
    st_30 = 4
    dv_30 = sh_n_30
    act_30 = False
    ag_30 = True
    ab_30 = True
    at_30 = False
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def sg_n_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global st_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    _pc()
    v_30 = g_n_30
    og_30 = g_g_30
    ob_30 = g_b_30
    ot_30 = g_t_30
    st_30 = 1
    dv_30 = g_n_30
    act_30 = True
    ag_30 = True
    ab_30 = True
    at_30 = True

def noop_sg_30():
    global v_30
    global rg_30
    global rb_30
    global rt_30
    global w_30
    v_30 = sg_n_30
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def sg_b_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    plant(BUSH)
    v_30 = sh_n_30
    og_30 = sh_g_30
    ob_30 = noop_sh_30
    ot_30 = sb_t_30
    st_30 = 3
    dv_30 = sh_n_30
    act_30 = False
    ag_30 = True
    ab_30 = False
    at_30 = True
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def sg_t_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    plant(TREE)
    v_30 = sh_n_30
    og_30 = sh_g_30
    ob_30 = st_b_30
    ot_30 = noop_sh_30
    st_30 = 4
    dv_30 = sh_n_30
    act_30 = False
    ag_30 = True
    ab_30 = True
    at_30 = False
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def sh_n_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global st_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    harvest()
    _pc()
    v_30 = g_n_30
    og_30 = g_g_30
    ob_30 = g_b_30
    ot_30 = g_t_30
    st_30 = 1
    dv_30 = g_n_30
    act_30 = True
    ag_30 = True
    ab_30 = True
    at_30 = True

def sh_g_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    till()
    v_30 = gr_n_30
    og_30 = noop_gr_30
    ob_30 = gg_b_30
    ot_30 = gg_t_30
    st_30 = 0
    dv_30 = gr_n_30
    act_30 = False
    ag_30 = False
    ab_30 = True
    at_30 = True
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def noop_sh_30():
    global v_30
    global rg_30
    global rb_30
    global rt_30
    global w_30
    v_30 = sh_n_30
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def sb_t_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    harvest()
    plant(TREE)
    v_30 = sh_n_30
    og_30 = sh_g_30
    ob_30 = st_b_30
    ot_30 = noop_sh_30
    st_30 = 4
    dv_30 = sh_n_30
    act_30 = False
    ag_30 = True
    ab_30 = True
    at_30 = False
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def st_b_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    harvest()
    plant(BUSH)
    v_30 = sh_n_30
    og_30 = sh_g_30
    ob_30 = noop_sh_30
    ot_30 = sb_t_30
    st_30 = 3
    dv_30 = sh_n_30
    act_30 = False
    ag_30 = True
    ab_30 = False
    at_30 = True
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def gr_n_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global st_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    till()
    _pc()
    v_30 = g_n_30
    og_30 = g_g_30
    ob_30 = g_b_30
    ot_30 = g_t_30
    st_30 = 1
    dv_30 = g_n_30
    act_30 = True
    ag_30 = True
    ab_30 = True
    at_30 = True

def noop_gr_30():
    global v_30
    global rg_30
    global rb_30
    global rt_30
    global w_30
    v_30 = gr_n_30
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def gg_b_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    plant(BUSH)
    v_30 = gr_n_30
    og_30 = gh_g_30
    ob_30 = noop_gr_30
    ot_30 = gb_t_30
    st_30 = 5
    dv_30 = gr_n_30
    act_30 = False
    ag_30 = True
    ab_30 = False
    at_30 = True
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def gg_t_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    plant(TREE)
    v_30 = gr_n_30
    og_30 = gh_g_30
    ob_30 = gt_b_30
    ot_30 = noop_gr_30
    st_30 = 6
    dv_30 = gr_n_30
    act_30 = False
    ag_30 = True
    ab_30 = True
    at_30 = False
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def gh_g_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    harvest()
    v_30 = gr_n_30
    og_30 = noop_gr_30
    ob_30 = gg_b_30
    ot_30 = gg_t_30
    st_30 = 0
    dv_30 = gr_n_30
    act_30 = False
    ag_30 = False
    ab_30 = True
    at_30 = True
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def gb_t_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    harvest()
    plant(TREE)
    v_30 = gr_n_30
    og_30 = gh_g_30
    ob_30 = gt_b_30
    ot_30 = noop_gr_30
    st_30 = 6
    dv_30 = gr_n_30
    act_30 = False
    ag_30 = True
    ab_30 = True
    at_30 = False
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def gt_b_30():
    global v_30
    global og_30
    global ob_30
    global ot_30
    global rg_30
    global rb_30
    global rt_30
    global st_30
    global w_30
    global act_30
    global dv_30
    global ag_30
    global ab_30
    global at_30
    harvest()
    plant(BUSH)
    v_30 = gr_n_30
    og_30 = gh_g_30
    ob_30 = noop_gr_30
    ot_30 = gb_t_30
    st_30 = 5
    dv_30 = gr_n_30
    act_30 = False
    ag_30 = True
    ab_30 = False
    at_30 = True
    rg_30 = False
    rb_30 = False
    rt_30 = False
    w_30 = None

def vt_30():
    global st_30
    global w_30
    global rg_30
    global rb_30
    global rt_30
    global act_30
    global ag_30
    global ab_30
    global at_30
    c = w_30
    if c:
        w_30 = None
        rg_30 = False
        rb_30 = False
        rt_30 = False
    ns = _vt_body(st_30, c)
    if ns < 0:
        return True
    st_30 = ns
    if ns == 1:
        act_30 = True
        ag_30 = True
        ab_30 = True
        at_30 = True
    else:
        act_30 = False
        if ns == 0 or ns == 2:
            ag_30 = False
            ab_30 = True
            at_30 = True
        elif ns == 3 or ns == 5:
            ag_30 = True
            ab_30 = False
            at_30 = True
        elif ns == 4 or ns == 6:
            ag_30 = True
            ab_30 = True
            at_30 = False
        else:
            ag_30 = True
            ab_30 = True
            at_30 = True
    return False

def g_n_31():
    _harv()
    _pc()

def g_g_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    _harv()
    plant(GRASS)
    v_31 = sg_n_31
    og_31 = noop_sg_31
    ob_31 = sg_b_31
    ot_31 = sg_t_31
    st_31 = 2
    dv_31 = sg_n_31
    act_31 = False
    ag_31 = False
    ab_31 = True
    at_31 = True
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def g_b_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    _harv()
    plant(BUSH)
    v_31 = sh_n_31
    og_31 = sh_g_31
    ob_31 = noop_sh_31
    ot_31 = sb_t_31
    st_31 = 3
    dv_31 = sh_n_31
    act_31 = False
    ag_31 = True
    ab_31 = False
    at_31 = True
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def g_t_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    _harv()
    plant(TREE)
    v_31 = sh_n_31
    og_31 = sh_g_31
    ob_31 = st_b_31
    ot_31 = noop_sh_31
    st_31 = 4
    dv_31 = sh_n_31
    act_31 = False
    ag_31 = True
    ab_31 = True
    at_31 = False
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def sg_n_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global st_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    _pc()
    v_31 = g_n_31
    og_31 = g_g_31
    ob_31 = g_b_31
    ot_31 = g_t_31
    st_31 = 1
    dv_31 = g_n_31
    act_31 = True
    ag_31 = True
    ab_31 = True
    at_31 = True

def noop_sg_31():
    global v_31
    global rg_31
    global rb_31
    global rt_31
    global w_31
    v_31 = sg_n_31
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def sg_b_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    plant(BUSH)
    v_31 = sh_n_31
    og_31 = sh_g_31
    ob_31 = noop_sh_31
    ot_31 = sb_t_31
    st_31 = 3
    dv_31 = sh_n_31
    act_31 = False
    ag_31 = True
    ab_31 = False
    at_31 = True
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def sg_t_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    plant(TREE)
    v_31 = sh_n_31
    og_31 = sh_g_31
    ob_31 = st_b_31
    ot_31 = noop_sh_31
    st_31 = 4
    dv_31 = sh_n_31
    act_31 = False
    ag_31 = True
    ab_31 = True
    at_31 = False
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def sh_n_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global st_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    harvest()
    _pc()
    v_31 = g_n_31
    og_31 = g_g_31
    ob_31 = g_b_31
    ot_31 = g_t_31
    st_31 = 1
    dv_31 = g_n_31
    act_31 = True
    ag_31 = True
    ab_31 = True
    at_31 = True

def sh_g_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    till()
    v_31 = gr_n_31
    og_31 = noop_gr_31
    ob_31 = gg_b_31
    ot_31 = gg_t_31
    st_31 = 0
    dv_31 = gr_n_31
    act_31 = False
    ag_31 = False
    ab_31 = True
    at_31 = True
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def noop_sh_31():
    global v_31
    global rg_31
    global rb_31
    global rt_31
    global w_31
    v_31 = sh_n_31
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def sb_t_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    harvest()
    plant(TREE)
    v_31 = sh_n_31
    og_31 = sh_g_31
    ob_31 = st_b_31
    ot_31 = noop_sh_31
    st_31 = 4
    dv_31 = sh_n_31
    act_31 = False
    ag_31 = True
    ab_31 = True
    at_31 = False
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def st_b_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    harvest()
    plant(BUSH)
    v_31 = sh_n_31
    og_31 = sh_g_31
    ob_31 = noop_sh_31
    ot_31 = sb_t_31
    st_31 = 3
    dv_31 = sh_n_31
    act_31 = False
    ag_31 = True
    ab_31 = False
    at_31 = True
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def gr_n_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global st_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    till()
    _pc()
    v_31 = g_n_31
    og_31 = g_g_31
    ob_31 = g_b_31
    ot_31 = g_t_31
    st_31 = 1
    dv_31 = g_n_31
    act_31 = True
    ag_31 = True
    ab_31 = True
    at_31 = True

def noop_gr_31():
    global v_31
    global rg_31
    global rb_31
    global rt_31
    global w_31
    v_31 = gr_n_31
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def gg_b_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    plant(BUSH)
    v_31 = gr_n_31
    og_31 = gh_g_31
    ob_31 = noop_gr_31
    ot_31 = gb_t_31
    st_31 = 5
    dv_31 = gr_n_31
    act_31 = False
    ag_31 = True
    ab_31 = False
    at_31 = True
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def gg_t_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    plant(TREE)
    v_31 = gr_n_31
    og_31 = gh_g_31
    ob_31 = gt_b_31
    ot_31 = noop_gr_31
    st_31 = 6
    dv_31 = gr_n_31
    act_31 = False
    ag_31 = True
    ab_31 = True
    at_31 = False
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def gh_g_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    harvest()
    v_31 = gr_n_31
    og_31 = noop_gr_31
    ob_31 = gg_b_31
    ot_31 = gg_t_31
    st_31 = 0
    dv_31 = gr_n_31
    act_31 = False
    ag_31 = False
    ab_31 = True
    at_31 = True
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def gb_t_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    harvest()
    plant(TREE)
    v_31 = gr_n_31
    og_31 = gh_g_31
    ob_31 = gt_b_31
    ot_31 = noop_gr_31
    st_31 = 6
    dv_31 = gr_n_31
    act_31 = False
    ag_31 = True
    ab_31 = True
    at_31 = False
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def gt_b_31():
    global v_31
    global og_31
    global ob_31
    global ot_31
    global rg_31
    global rb_31
    global rt_31
    global st_31
    global w_31
    global act_31
    global dv_31
    global ag_31
    global ab_31
    global at_31
    harvest()
    plant(BUSH)
    v_31 = gr_n_31
    og_31 = gh_g_31
    ob_31 = noop_gr_31
    ot_31 = gb_t_31
    st_31 = 5
    dv_31 = gr_n_31
    act_31 = False
    ag_31 = True
    ab_31 = False
    at_31 = True
    rg_31 = False
    rb_31 = False
    rt_31 = False
    w_31 = None

def vt_31():
    global st_31
    global w_31
    global rg_31
    global rb_31
    global rt_31
    global act_31
    global ag_31
    global ab_31
    global at_31
    c = w_31
    if c:
        w_31 = None
        rg_31 = False
        rb_31 = False
        rt_31 = False
    ns = _vt_body(st_31, c)
    if ns < 0:
        return True
    st_31 = ns
    if ns == 1:
        act_31 = True
        ag_31 = True
        ab_31 = True
        at_31 = True
    else:
        act_31 = False
        if ns == 0 or ns == 2:
            ag_31 = False
            ab_31 = True
            at_31 = True
        elif ns == 3 or ns == 5:
            ag_31 = True
            ab_31 = False
            at_31 = True
        elif ns == 4 or ns == 6:
            ag_31 = True
            ab_31 = True
            at_31 = False
        else:
            ag_31 = True
            ab_31 = True
            at_31 = True
    return False

def g_n_32():
    _harv()
    _pc()

def g_g_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    _harv()
    plant(GRASS)
    v_32 = sg_n_32
    og_32 = noop_sg_32
    ob_32 = sg_b_32
    ot_32 = sg_t_32
    st_32 = 2
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def g_b_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    _harv()
    plant(BUSH)
    v_32 = sh_n_32
    og_32 = sh_g_32
    ob_32 = noop_sh_32
    ot_32 = sb_t_32
    st_32 = 3
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def g_t_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    _harv()
    plant(TREE)
    v_32 = sh_n_32
    og_32 = sh_g_32
    ob_32 = st_b_32
    ot_32 = noop_sh_32
    st_32 = 4
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def sg_n_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global st_32
    _pc()
    v_32 = g_n_32
    og_32 = g_g_32
    ob_32 = g_b_32
    ot_32 = g_t_32
    st_32 = 1

def noop_sg_32():
    global v_32
    global rg_32
    global rb_32
    global rt_32
    global w_32
    v_32 = sg_n_32
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def sg_b_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    plant(BUSH)
    v_32 = sh_n_32
    og_32 = sh_g_32
    ob_32 = noop_sh_32
    ot_32 = sb_t_32
    st_32 = 3
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def sg_t_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    plant(TREE)
    v_32 = sh_n_32
    og_32 = sh_g_32
    ob_32 = st_b_32
    ot_32 = noop_sh_32
    st_32 = 4
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def sh_n_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global st_32
    harvest()
    _pc()
    v_32 = g_n_32
    og_32 = g_g_32
    ob_32 = g_b_32
    ot_32 = g_t_32
    st_32 = 1

def sh_g_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    till()
    v_32 = gr_n_32
    og_32 = noop_gr_32
    ob_32 = gg_b_32
    ot_32 = gg_t_32
    st_32 = 0
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def noop_sh_32():
    global v_32
    global rg_32
    global rb_32
    global rt_32
    global w_32
    v_32 = sh_n_32
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def sb_t_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    harvest()
    plant(TREE)
    v_32 = sh_n_32
    og_32 = sh_g_32
    ob_32 = st_b_32
    ot_32 = noop_sh_32
    st_32 = 4
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def st_b_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    harvest()
    plant(BUSH)
    v_32 = sh_n_32
    og_32 = sh_g_32
    ob_32 = noop_sh_32
    ot_32 = sb_t_32
    st_32 = 3
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def gr_n_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global st_32
    till()
    _pc()
    v_32 = g_n_32
    og_32 = g_g_32
    ob_32 = g_b_32
    ot_32 = g_t_32
    st_32 = 1

def noop_gr_32():
    global v_32
    global rg_32
    global rb_32
    global rt_32
    global w_32
    v_32 = gr_n_32
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def gg_b_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    plant(BUSH)
    v_32 = gr_n_32
    og_32 = gh_g_32
    ob_32 = noop_gr_32
    ot_32 = gb_t_32
    st_32 = 5
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def gg_t_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    plant(TREE)
    v_32 = gr_n_32
    og_32 = gh_g_32
    ob_32 = gt_b_32
    ot_32 = noop_gr_32
    st_32 = 6
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def gh_g_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    harvest()
    v_32 = gr_n_32
    og_32 = noop_gr_32
    ob_32 = gg_b_32
    ot_32 = gg_t_32
    st_32 = 0
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def gb_t_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    harvest()
    plant(TREE)
    v_32 = gr_n_32
    og_32 = gh_g_32
    ob_32 = gt_b_32
    ot_32 = noop_gr_32
    st_32 = 6
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def gt_b_32():
    global v_32
    global og_32
    global ob_32
    global ot_32
    global rg_32
    global rb_32
    global rt_32
    global st_32
    global w_32
    harvest()
    plant(BUSH)
    v_32 = gr_n_32
    og_32 = gh_g_32
    ob_32 = noop_gr_32
    ot_32 = gb_t_32
    st_32 = 5
    rg_32 = False
    rb_32 = False
    rt_32 = False
    w_32 = None

def vt_32():
    global st_32
    global w_32
    global rg_32
    global rb_32
    global rt_32
    c = w_32
    if c:
        w_32 = None
        rg_32 = False
        rb_32 = False
        rt_32 = False
    ns = _vt_body(st_32, c)
    if ns < 0:
        return True
    st_32 = ns
    return False

def g_n_33():
    _harv()
    _pc()

def g_g_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    _harv()
    plant(GRASS)
    v_33 = sg_n_33
    og_33 = noop_sg_33
    ob_33 = sg_b_33
    ot_33 = sg_t_33
    st_33 = 2
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def g_b_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    _harv()
    plant(BUSH)
    v_33 = sh_n_33
    og_33 = sh_g_33
    ob_33 = noop_sh_33
    ot_33 = sb_t_33
    st_33 = 3
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def g_t_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    _harv()
    plant(TREE)
    v_33 = sh_n_33
    og_33 = sh_g_33
    ob_33 = st_b_33
    ot_33 = noop_sh_33
    st_33 = 4
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def sg_n_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global st_33
    _pc()
    v_33 = g_n_33
    og_33 = g_g_33
    ob_33 = g_b_33
    ot_33 = g_t_33
    st_33 = 1

def noop_sg_33():
    global v_33
    global rg_33
    global rb_33
    global rt_33
    global w_33
    v_33 = sg_n_33
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def sg_b_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    plant(BUSH)
    v_33 = sh_n_33
    og_33 = sh_g_33
    ob_33 = noop_sh_33
    ot_33 = sb_t_33
    st_33 = 3
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def sg_t_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    plant(TREE)
    v_33 = sh_n_33
    og_33 = sh_g_33
    ob_33 = st_b_33
    ot_33 = noop_sh_33
    st_33 = 4
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def sh_n_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global st_33
    harvest()
    _pc()
    v_33 = g_n_33
    og_33 = g_g_33
    ob_33 = g_b_33
    ot_33 = g_t_33
    st_33 = 1

def sh_g_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    till()
    v_33 = gr_n_33
    og_33 = noop_gr_33
    ob_33 = gg_b_33
    ot_33 = gg_t_33
    st_33 = 0
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def noop_sh_33():
    global v_33
    global rg_33
    global rb_33
    global rt_33
    global w_33
    v_33 = sh_n_33
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def sb_t_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    harvest()
    plant(TREE)
    v_33 = sh_n_33
    og_33 = sh_g_33
    ob_33 = st_b_33
    ot_33 = noop_sh_33
    st_33 = 4
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def st_b_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    harvest()
    plant(BUSH)
    v_33 = sh_n_33
    og_33 = sh_g_33
    ob_33 = noop_sh_33
    ot_33 = sb_t_33
    st_33 = 3
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def gr_n_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global st_33
    till()
    _pc()
    v_33 = g_n_33
    og_33 = g_g_33
    ob_33 = g_b_33
    ot_33 = g_t_33
    st_33 = 1

def noop_gr_33():
    global v_33
    global rg_33
    global rb_33
    global rt_33
    global w_33
    v_33 = gr_n_33
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def gg_b_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    plant(BUSH)
    v_33 = gr_n_33
    og_33 = gh_g_33
    ob_33 = noop_gr_33
    ot_33 = gb_t_33
    st_33 = 5
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def gg_t_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    plant(TREE)
    v_33 = gr_n_33
    og_33 = gh_g_33
    ob_33 = gt_b_33
    ot_33 = noop_gr_33
    st_33 = 6
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def gh_g_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    harvest()
    v_33 = gr_n_33
    og_33 = noop_gr_33
    ob_33 = gg_b_33
    ot_33 = gg_t_33
    st_33 = 0
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def gb_t_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    harvest()
    plant(TREE)
    v_33 = gr_n_33
    og_33 = gh_g_33
    ob_33 = gt_b_33
    ot_33 = noop_gr_33
    st_33 = 6
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def gt_b_33():
    global v_33
    global og_33
    global ob_33
    global ot_33
    global rg_33
    global rb_33
    global rt_33
    global st_33
    global w_33
    harvest()
    plant(BUSH)
    v_33 = gr_n_33
    og_33 = gh_g_33
    ob_33 = noop_gr_33
    ot_33 = gb_t_33
    st_33 = 5
    rg_33 = False
    rb_33 = False
    rt_33 = False
    w_33 = None

def vt_33():
    global st_33
    global w_33
    global rg_33
    global rb_33
    global rt_33
    c = w_33
    if c:
        w_33 = None
        rg_33 = False
        rb_33 = False
        rt_33 = False
    ns = _vt_body(st_33, c)
    if ns < 0:
        return True
    st_33 = ns
    return False

def g_n_34():
    _harv()
    _pc()

def g_g_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    _harv()
    plant(GRASS)
    v_34 = sg_n_34
    og_34 = noop_sg_34
    ob_34 = sg_b_34
    ot_34 = sg_t_34
    st_34 = 2
    dv_34 = sg_n_34
    act_34 = False
    ag_34 = False
    ab_34 = True
    at_34 = True
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def g_b_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    _harv()
    plant(BUSH)
    v_34 = sh_n_34
    og_34 = sh_g_34
    ob_34 = noop_sh_34
    ot_34 = sb_t_34
    st_34 = 3
    dv_34 = sh_n_34
    act_34 = False
    ag_34 = True
    ab_34 = False
    at_34 = True
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def g_t_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    _harv()
    plant(TREE)
    v_34 = sh_n_34
    og_34 = sh_g_34
    ob_34 = st_b_34
    ot_34 = noop_sh_34
    st_34 = 4
    dv_34 = sh_n_34
    act_34 = False
    ag_34 = True
    ab_34 = True
    at_34 = False
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def sg_n_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global st_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    _pc()
    v_34 = g_n_34
    og_34 = g_g_34
    ob_34 = g_b_34
    ot_34 = g_t_34
    st_34 = 1
    dv_34 = g_n_34
    act_34 = True
    ag_34 = True
    ab_34 = True
    at_34 = True

def noop_sg_34():
    global v_34
    global rg_34
    global rb_34
    global rt_34
    global w_34
    v_34 = sg_n_34
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def sg_b_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    plant(BUSH)
    v_34 = sh_n_34
    og_34 = sh_g_34
    ob_34 = noop_sh_34
    ot_34 = sb_t_34
    st_34 = 3
    dv_34 = sh_n_34
    act_34 = False
    ag_34 = True
    ab_34 = False
    at_34 = True
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def sg_t_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    plant(TREE)
    v_34 = sh_n_34
    og_34 = sh_g_34
    ob_34 = st_b_34
    ot_34 = noop_sh_34
    st_34 = 4
    dv_34 = sh_n_34
    act_34 = False
    ag_34 = True
    ab_34 = True
    at_34 = False
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def sh_n_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global st_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    harvest()
    _pc()
    v_34 = g_n_34
    og_34 = g_g_34
    ob_34 = g_b_34
    ot_34 = g_t_34
    st_34 = 1
    dv_34 = g_n_34
    act_34 = True
    ag_34 = True
    ab_34 = True
    at_34 = True

def sh_g_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    till()
    v_34 = gr_n_34
    og_34 = noop_gr_34
    ob_34 = gg_b_34
    ot_34 = gg_t_34
    st_34 = 0
    dv_34 = gr_n_34
    act_34 = False
    ag_34 = False
    ab_34 = True
    at_34 = True
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def noop_sh_34():
    global v_34
    global rg_34
    global rb_34
    global rt_34
    global w_34
    v_34 = sh_n_34
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def sb_t_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    harvest()
    plant(TREE)
    v_34 = sh_n_34
    og_34 = sh_g_34
    ob_34 = st_b_34
    ot_34 = noop_sh_34
    st_34 = 4
    dv_34 = sh_n_34
    act_34 = False
    ag_34 = True
    ab_34 = True
    at_34 = False
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def st_b_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    harvest()
    plant(BUSH)
    v_34 = sh_n_34
    og_34 = sh_g_34
    ob_34 = noop_sh_34
    ot_34 = sb_t_34
    st_34 = 3
    dv_34 = sh_n_34
    act_34 = False
    ag_34 = True
    ab_34 = False
    at_34 = True
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def gr_n_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global st_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    till()
    _pc()
    v_34 = g_n_34
    og_34 = g_g_34
    ob_34 = g_b_34
    ot_34 = g_t_34
    st_34 = 1
    dv_34 = g_n_34
    act_34 = True
    ag_34 = True
    ab_34 = True
    at_34 = True

def noop_gr_34():
    global v_34
    global rg_34
    global rb_34
    global rt_34
    global w_34
    v_34 = gr_n_34
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def gg_b_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    plant(BUSH)
    v_34 = gr_n_34
    og_34 = gh_g_34
    ob_34 = noop_gr_34
    ot_34 = gb_t_34
    st_34 = 5
    dv_34 = gr_n_34
    act_34 = False
    ag_34 = True
    ab_34 = False
    at_34 = True
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def gg_t_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    plant(TREE)
    v_34 = gr_n_34
    og_34 = gh_g_34
    ob_34 = gt_b_34
    ot_34 = noop_gr_34
    st_34 = 6
    dv_34 = gr_n_34
    act_34 = False
    ag_34 = True
    ab_34 = True
    at_34 = False
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def gh_g_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    harvest()
    v_34 = gr_n_34
    og_34 = noop_gr_34
    ob_34 = gg_b_34
    ot_34 = gg_t_34
    st_34 = 0
    dv_34 = gr_n_34
    act_34 = False
    ag_34 = False
    ab_34 = True
    at_34 = True
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def gb_t_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    harvest()
    plant(TREE)
    v_34 = gr_n_34
    og_34 = gh_g_34
    ob_34 = gt_b_34
    ot_34 = noop_gr_34
    st_34 = 6
    dv_34 = gr_n_34
    act_34 = False
    ag_34 = True
    ab_34 = True
    at_34 = False
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def gt_b_34():
    global v_34
    global og_34
    global ob_34
    global ot_34
    global rg_34
    global rb_34
    global rt_34
    global st_34
    global w_34
    global act_34
    global dv_34
    global ag_34
    global ab_34
    global at_34
    harvest()
    plant(BUSH)
    v_34 = gr_n_34
    og_34 = gh_g_34
    ob_34 = noop_gr_34
    ot_34 = gb_t_34
    st_34 = 5
    dv_34 = gr_n_34
    act_34 = False
    ag_34 = True
    ab_34 = False
    at_34 = True
    rg_34 = False
    rb_34 = False
    rt_34 = False
    w_34 = None

def vt_34():
    global st_34
    global w_34
    global rg_34
    global rb_34
    global rt_34
    global act_34
    global ag_34
    global ab_34
    global at_34
    c = w_34
    if c:
        w_34 = None
        rg_34 = False
        rb_34 = False
        rt_34 = False
    ns = _vt_body(st_34, c)
    if ns < 0:
        return True
    st_34 = ns
    if ns == 1:
        act_34 = True
        ag_34 = True
        ab_34 = True
        at_34 = True
    else:
        act_34 = False
        if ns == 0 or ns == 2:
            ag_34 = False
            ab_34 = True
            at_34 = True
        elif ns == 3 or ns == 5:
            ag_34 = True
            ab_34 = False
            at_34 = True
        elif ns == 4 or ns == 6:
            ag_34 = True
            ab_34 = True
            at_34 = False
        else:
            ag_34 = True
            ab_34 = True
            at_34 = True
    return False

def g_n_35():
    _harv()
    _pc()

def g_g_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    _harv()
    plant(GRASS)
    v_35 = sg_n_35
    og_35 = noop_sg_35
    ob_35 = sg_b_35
    ot_35 = sg_t_35
    st_35 = 2
    dv_35 = sg_n_35
    act_35 = False
    ag_35 = False
    ab_35 = True
    at_35 = True
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def g_b_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    _harv()
    plant(BUSH)
    v_35 = sh_n_35
    og_35 = sh_g_35
    ob_35 = noop_sh_35
    ot_35 = sb_t_35
    st_35 = 3
    dv_35 = sh_n_35
    act_35 = False
    ag_35 = True
    ab_35 = False
    at_35 = True
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def g_t_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    _harv()
    plant(TREE)
    v_35 = sh_n_35
    og_35 = sh_g_35
    ob_35 = st_b_35
    ot_35 = noop_sh_35
    st_35 = 4
    dv_35 = sh_n_35
    act_35 = False
    ag_35 = True
    ab_35 = True
    at_35 = False
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def sg_n_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global st_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    _pc()
    v_35 = g_n_35
    og_35 = g_g_35
    ob_35 = g_b_35
    ot_35 = g_t_35
    st_35 = 1
    dv_35 = g_n_35
    act_35 = True
    ag_35 = True
    ab_35 = True
    at_35 = True

def noop_sg_35():
    global v_35
    global rg_35
    global rb_35
    global rt_35
    global w_35
    v_35 = sg_n_35
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def sg_b_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    plant(BUSH)
    v_35 = sh_n_35
    og_35 = sh_g_35
    ob_35 = noop_sh_35
    ot_35 = sb_t_35
    st_35 = 3
    dv_35 = sh_n_35
    act_35 = False
    ag_35 = True
    ab_35 = False
    at_35 = True
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def sg_t_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    plant(TREE)
    v_35 = sh_n_35
    og_35 = sh_g_35
    ob_35 = st_b_35
    ot_35 = noop_sh_35
    st_35 = 4
    dv_35 = sh_n_35
    act_35 = False
    ag_35 = True
    ab_35 = True
    at_35 = False
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def sh_n_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global st_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    harvest()
    _pc()
    v_35 = g_n_35
    og_35 = g_g_35
    ob_35 = g_b_35
    ot_35 = g_t_35
    st_35 = 1
    dv_35 = g_n_35
    act_35 = True
    ag_35 = True
    ab_35 = True
    at_35 = True

def sh_g_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    till()
    v_35 = gr_n_35
    og_35 = noop_gr_35
    ob_35 = gg_b_35
    ot_35 = gg_t_35
    st_35 = 0
    dv_35 = gr_n_35
    act_35 = False
    ag_35 = False
    ab_35 = True
    at_35 = True
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def noop_sh_35():
    global v_35
    global rg_35
    global rb_35
    global rt_35
    global w_35
    v_35 = sh_n_35
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def sb_t_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    harvest()
    plant(TREE)
    v_35 = sh_n_35
    og_35 = sh_g_35
    ob_35 = st_b_35
    ot_35 = noop_sh_35
    st_35 = 4
    dv_35 = sh_n_35
    act_35 = False
    ag_35 = True
    ab_35 = True
    at_35 = False
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def st_b_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    harvest()
    plant(BUSH)
    v_35 = sh_n_35
    og_35 = sh_g_35
    ob_35 = noop_sh_35
    ot_35 = sb_t_35
    st_35 = 3
    dv_35 = sh_n_35
    act_35 = False
    ag_35 = True
    ab_35 = False
    at_35 = True
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def gr_n_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global st_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    till()
    _pc()
    v_35 = g_n_35
    og_35 = g_g_35
    ob_35 = g_b_35
    ot_35 = g_t_35
    st_35 = 1
    dv_35 = g_n_35
    act_35 = True
    ag_35 = True
    ab_35 = True
    at_35 = True

def noop_gr_35():
    global v_35
    global rg_35
    global rb_35
    global rt_35
    global w_35
    v_35 = gr_n_35
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def gg_b_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    plant(BUSH)
    v_35 = gr_n_35
    og_35 = gh_g_35
    ob_35 = noop_gr_35
    ot_35 = gb_t_35
    st_35 = 5
    dv_35 = gr_n_35
    act_35 = False
    ag_35 = True
    ab_35 = False
    at_35 = True
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def gg_t_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    plant(TREE)
    v_35 = gr_n_35
    og_35 = gh_g_35
    ob_35 = gt_b_35
    ot_35 = noop_gr_35
    st_35 = 6
    dv_35 = gr_n_35
    act_35 = False
    ag_35 = True
    ab_35 = True
    at_35 = False
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def gh_g_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    harvest()
    v_35 = gr_n_35
    og_35 = noop_gr_35
    ob_35 = gg_b_35
    ot_35 = gg_t_35
    st_35 = 0
    dv_35 = gr_n_35
    act_35 = False
    ag_35 = False
    ab_35 = True
    at_35 = True
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def gb_t_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    harvest()
    plant(TREE)
    v_35 = gr_n_35
    og_35 = gh_g_35
    ob_35 = gt_b_35
    ot_35 = noop_gr_35
    st_35 = 6
    dv_35 = gr_n_35
    act_35 = False
    ag_35 = True
    ab_35 = True
    at_35 = False
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def gt_b_35():
    global v_35
    global og_35
    global ob_35
    global ot_35
    global rg_35
    global rb_35
    global rt_35
    global st_35
    global w_35
    global act_35
    global dv_35
    global ag_35
    global ab_35
    global at_35
    harvest()
    plant(BUSH)
    v_35 = gr_n_35
    og_35 = gh_g_35
    ob_35 = noop_gr_35
    ot_35 = gb_t_35
    st_35 = 5
    dv_35 = gr_n_35
    act_35 = False
    ag_35 = True
    ab_35 = False
    at_35 = True
    rg_35 = False
    rb_35 = False
    rt_35 = False
    w_35 = None

def vt_35():
    global st_35
    global w_35
    global rg_35
    global rb_35
    global rt_35
    global act_35
    global ag_35
    global ab_35
    global at_35
    c = w_35
    if c:
        w_35 = None
        rg_35 = False
        rb_35 = False
        rt_35 = False
    ns = _vt_body(st_35, c)
    if ns < 0:
        return True
    st_35 = ns
    if ns == 1:
        act_35 = True
        ag_35 = True
        ab_35 = True
        at_35 = True
    else:
        act_35 = False
        if ns == 0 or ns == 2:
            ag_35 = False
            ab_35 = True
            at_35 = True
        elif ns == 3 or ns == 5:
            ag_35 = True
            ab_35 = False
            at_35 = True
        elif ns == 4 or ns == 6:
            ag_35 = True
            ab_35 = True
            at_35 = False
        else:
            ag_35 = True
            ab_35 = True
            at_35 = True
    return False

def g_n_36():
    _harv()
    _pc()

def g_g_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    _harv()
    plant(GRASS)
    v_36 = sg_n_36
    og_36 = noop_sg_36
    ob_36 = sg_b_36
    ot_36 = sg_t_36
    st_36 = 2
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def g_b_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    _harv()
    plant(BUSH)
    v_36 = sh_n_36
    og_36 = sh_g_36
    ob_36 = noop_sh_36
    ot_36 = sb_t_36
    st_36 = 3
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def g_t_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    _harv()
    plant(TREE)
    v_36 = sh_n_36
    og_36 = sh_g_36
    ob_36 = st_b_36
    ot_36 = noop_sh_36
    st_36 = 4
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def sg_n_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global st_36
    _pc()
    v_36 = g_n_36
    og_36 = g_g_36
    ob_36 = g_b_36
    ot_36 = g_t_36
    st_36 = 1

def noop_sg_36():
    global v_36
    global rg_36
    global rb_36
    global rt_36
    global w_36
    v_36 = sg_n_36
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def sg_b_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    plant(BUSH)
    v_36 = sh_n_36
    og_36 = sh_g_36
    ob_36 = noop_sh_36
    ot_36 = sb_t_36
    st_36 = 3
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def sg_t_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    plant(TREE)
    v_36 = sh_n_36
    og_36 = sh_g_36
    ob_36 = st_b_36
    ot_36 = noop_sh_36
    st_36 = 4
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def sh_n_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global st_36
    harvest()
    _pc()
    v_36 = g_n_36
    og_36 = g_g_36
    ob_36 = g_b_36
    ot_36 = g_t_36
    st_36 = 1

def sh_g_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    till()
    v_36 = gr_n_36
    og_36 = noop_gr_36
    ob_36 = gg_b_36
    ot_36 = gg_t_36
    st_36 = 0
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def noop_sh_36():
    global v_36
    global rg_36
    global rb_36
    global rt_36
    global w_36
    v_36 = sh_n_36
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def sb_t_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    harvest()
    plant(TREE)
    v_36 = sh_n_36
    og_36 = sh_g_36
    ob_36 = st_b_36
    ot_36 = noop_sh_36
    st_36 = 4
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def st_b_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    harvest()
    plant(BUSH)
    v_36 = sh_n_36
    og_36 = sh_g_36
    ob_36 = noop_sh_36
    ot_36 = sb_t_36
    st_36 = 3
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def gr_n_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global st_36
    till()
    _pc()
    v_36 = g_n_36
    og_36 = g_g_36
    ob_36 = g_b_36
    ot_36 = g_t_36
    st_36 = 1

def noop_gr_36():
    global v_36
    global rg_36
    global rb_36
    global rt_36
    global w_36
    v_36 = gr_n_36
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def gg_b_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    plant(BUSH)
    v_36 = gr_n_36
    og_36 = gh_g_36
    ob_36 = noop_gr_36
    ot_36 = gb_t_36
    st_36 = 5
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def gg_t_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    plant(TREE)
    v_36 = gr_n_36
    og_36 = gh_g_36
    ob_36 = gt_b_36
    ot_36 = noop_gr_36
    st_36 = 6
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def gh_g_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    harvest()
    v_36 = gr_n_36
    og_36 = noop_gr_36
    ob_36 = gg_b_36
    ot_36 = gg_t_36
    st_36 = 0
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def gb_t_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    harvest()
    plant(TREE)
    v_36 = gr_n_36
    og_36 = gh_g_36
    ob_36 = gt_b_36
    ot_36 = noop_gr_36
    st_36 = 6
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def gt_b_36():
    global v_36
    global og_36
    global ob_36
    global ot_36
    global rg_36
    global rb_36
    global rt_36
    global st_36
    global w_36
    harvest()
    plant(BUSH)
    v_36 = gr_n_36
    og_36 = gh_g_36
    ob_36 = noop_gr_36
    ot_36 = gb_t_36
    st_36 = 5
    rg_36 = False
    rb_36 = False
    rt_36 = False
    w_36 = None

def vt_36():
    global st_36
    global w_36
    global rg_36
    global rb_36
    global rt_36
    c = w_36
    if c:
        w_36 = None
        rg_36 = False
        rb_36 = False
        rt_36 = False
    ns = _vt_body(st_36, c)
    if ns < 0:
        return True
    st_36 = ns
    return False

def g_n_37():
    _harv()
    _pc()

def g_g_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    _harv()
    plant(GRASS)
    v_37 = sg_n_37
    og_37 = noop_sg_37
    ob_37 = sg_b_37
    ot_37 = sg_t_37
    st_37 = 2
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def g_b_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    _harv()
    plant(BUSH)
    v_37 = sh_n_37
    og_37 = sh_g_37
    ob_37 = noop_sh_37
    ot_37 = sb_t_37
    st_37 = 3
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def g_t_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    _harv()
    plant(TREE)
    v_37 = sh_n_37
    og_37 = sh_g_37
    ob_37 = st_b_37
    ot_37 = noop_sh_37
    st_37 = 4
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def sg_n_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global st_37
    _pc()
    v_37 = g_n_37
    og_37 = g_g_37
    ob_37 = g_b_37
    ot_37 = g_t_37
    st_37 = 1

def noop_sg_37():
    global v_37
    global rg_37
    global rb_37
    global rt_37
    global w_37
    v_37 = sg_n_37
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def sg_b_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    plant(BUSH)
    v_37 = sh_n_37
    og_37 = sh_g_37
    ob_37 = noop_sh_37
    ot_37 = sb_t_37
    st_37 = 3
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def sg_t_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    plant(TREE)
    v_37 = sh_n_37
    og_37 = sh_g_37
    ob_37 = st_b_37
    ot_37 = noop_sh_37
    st_37 = 4
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def sh_n_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global st_37
    harvest()
    _pc()
    v_37 = g_n_37
    og_37 = g_g_37
    ob_37 = g_b_37
    ot_37 = g_t_37
    st_37 = 1

def sh_g_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    till()
    v_37 = gr_n_37
    og_37 = noop_gr_37
    ob_37 = gg_b_37
    ot_37 = gg_t_37
    st_37 = 0
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def noop_sh_37():
    global v_37
    global rg_37
    global rb_37
    global rt_37
    global w_37
    v_37 = sh_n_37
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def sb_t_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    harvest()
    plant(TREE)
    v_37 = sh_n_37
    og_37 = sh_g_37
    ob_37 = st_b_37
    ot_37 = noop_sh_37
    st_37 = 4
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def st_b_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    harvest()
    plant(BUSH)
    v_37 = sh_n_37
    og_37 = sh_g_37
    ob_37 = noop_sh_37
    ot_37 = sb_t_37
    st_37 = 3
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def gr_n_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global st_37
    till()
    _pc()
    v_37 = g_n_37
    og_37 = g_g_37
    ob_37 = g_b_37
    ot_37 = g_t_37
    st_37 = 1

def noop_gr_37():
    global v_37
    global rg_37
    global rb_37
    global rt_37
    global w_37
    v_37 = gr_n_37
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def gg_b_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    plant(BUSH)
    v_37 = gr_n_37
    og_37 = gh_g_37
    ob_37 = noop_gr_37
    ot_37 = gb_t_37
    st_37 = 5
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def gg_t_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    plant(TREE)
    v_37 = gr_n_37
    og_37 = gh_g_37
    ob_37 = gt_b_37
    ot_37 = noop_gr_37
    st_37 = 6
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def gh_g_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    harvest()
    v_37 = gr_n_37
    og_37 = noop_gr_37
    ob_37 = gg_b_37
    ot_37 = gg_t_37
    st_37 = 0
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def gb_t_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    harvest()
    plant(TREE)
    v_37 = gr_n_37
    og_37 = gh_g_37
    ob_37 = gt_b_37
    ot_37 = noop_gr_37
    st_37 = 6
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def gt_b_37():
    global v_37
    global og_37
    global ob_37
    global ot_37
    global rg_37
    global rb_37
    global rt_37
    global st_37
    global w_37
    harvest()
    plant(BUSH)
    v_37 = gr_n_37
    og_37 = gh_g_37
    ob_37 = noop_gr_37
    ot_37 = gb_t_37
    st_37 = 5
    rg_37 = False
    rb_37 = False
    rt_37 = False
    w_37 = None

def vt_37():
    global st_37
    global w_37
    global rg_37
    global rb_37
    global rt_37
    c = w_37
    if c:
        w_37 = None
        rg_37 = False
        rb_37 = False
        rt_37 = False
    ns = _vt_body(st_37, c)
    if ns < 0:
        return True
    st_37 = ns
    return False

def g_n_38():
    _harv()
    _pc()

def g_g_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    _harv()
    plant(GRASS)
    v_38 = sg_n_38
    og_38 = noop_sg_38
    ob_38 = sg_b_38
    ot_38 = sg_t_38
    st_38 = 2
    dv_38 = sg_n_38
    act_38 = False
    ag_38 = False
    ab_38 = True
    at_38 = True
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def g_b_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    _harv()
    plant(BUSH)
    v_38 = sh_n_38
    og_38 = sh_g_38
    ob_38 = noop_sh_38
    ot_38 = sb_t_38
    st_38 = 3
    dv_38 = sh_n_38
    act_38 = False
    ag_38 = True
    ab_38 = False
    at_38 = True
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def g_t_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    _harv()
    plant(TREE)
    v_38 = sh_n_38
    og_38 = sh_g_38
    ob_38 = st_b_38
    ot_38 = noop_sh_38
    st_38 = 4
    dv_38 = sh_n_38
    act_38 = False
    ag_38 = True
    ab_38 = True
    at_38 = False
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def sg_n_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global st_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    _pc()
    v_38 = g_n_38
    og_38 = g_g_38
    ob_38 = g_b_38
    ot_38 = g_t_38
    st_38 = 1
    dv_38 = g_n_38
    act_38 = True
    ag_38 = True
    ab_38 = True
    at_38 = True

def noop_sg_38():
    global v_38
    global rg_38
    global rb_38
    global rt_38
    global w_38
    v_38 = sg_n_38
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def sg_b_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    plant(BUSH)
    v_38 = sh_n_38
    og_38 = sh_g_38
    ob_38 = noop_sh_38
    ot_38 = sb_t_38
    st_38 = 3
    dv_38 = sh_n_38
    act_38 = False
    ag_38 = True
    ab_38 = False
    at_38 = True
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def sg_t_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    plant(TREE)
    v_38 = sh_n_38
    og_38 = sh_g_38
    ob_38 = st_b_38
    ot_38 = noop_sh_38
    st_38 = 4
    dv_38 = sh_n_38
    act_38 = False
    ag_38 = True
    ab_38 = True
    at_38 = False
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def sh_n_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global st_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    harvest()
    _pc()
    v_38 = g_n_38
    og_38 = g_g_38
    ob_38 = g_b_38
    ot_38 = g_t_38
    st_38 = 1
    dv_38 = g_n_38
    act_38 = True
    ag_38 = True
    ab_38 = True
    at_38 = True

def sh_g_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    till()
    v_38 = gr_n_38
    og_38 = noop_gr_38
    ob_38 = gg_b_38
    ot_38 = gg_t_38
    st_38 = 0
    dv_38 = gr_n_38
    act_38 = False
    ag_38 = False
    ab_38 = True
    at_38 = True
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def noop_sh_38():
    global v_38
    global rg_38
    global rb_38
    global rt_38
    global w_38
    v_38 = sh_n_38
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def sb_t_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    harvest()
    plant(TREE)
    v_38 = sh_n_38
    og_38 = sh_g_38
    ob_38 = st_b_38
    ot_38 = noop_sh_38
    st_38 = 4
    dv_38 = sh_n_38
    act_38 = False
    ag_38 = True
    ab_38 = True
    at_38 = False
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def st_b_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    harvest()
    plant(BUSH)
    v_38 = sh_n_38
    og_38 = sh_g_38
    ob_38 = noop_sh_38
    ot_38 = sb_t_38
    st_38 = 3
    dv_38 = sh_n_38
    act_38 = False
    ag_38 = True
    ab_38 = False
    at_38 = True
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def gr_n_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global st_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    till()
    _pc()
    v_38 = g_n_38
    og_38 = g_g_38
    ob_38 = g_b_38
    ot_38 = g_t_38
    st_38 = 1
    dv_38 = g_n_38
    act_38 = True
    ag_38 = True
    ab_38 = True
    at_38 = True

def noop_gr_38():
    global v_38
    global rg_38
    global rb_38
    global rt_38
    global w_38
    v_38 = gr_n_38
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def gg_b_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    plant(BUSH)
    v_38 = gr_n_38
    og_38 = gh_g_38
    ob_38 = noop_gr_38
    ot_38 = gb_t_38
    st_38 = 5
    dv_38 = gr_n_38
    act_38 = False
    ag_38 = True
    ab_38 = False
    at_38 = True
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def gg_t_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    plant(TREE)
    v_38 = gr_n_38
    og_38 = gh_g_38
    ob_38 = gt_b_38
    ot_38 = noop_gr_38
    st_38 = 6
    dv_38 = gr_n_38
    act_38 = False
    ag_38 = True
    ab_38 = True
    at_38 = False
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def gh_g_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    harvest()
    v_38 = gr_n_38
    og_38 = noop_gr_38
    ob_38 = gg_b_38
    ot_38 = gg_t_38
    st_38 = 0
    dv_38 = gr_n_38
    act_38 = False
    ag_38 = False
    ab_38 = True
    at_38 = True
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def gb_t_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    harvest()
    plant(TREE)
    v_38 = gr_n_38
    og_38 = gh_g_38
    ob_38 = gt_b_38
    ot_38 = noop_gr_38
    st_38 = 6
    dv_38 = gr_n_38
    act_38 = False
    ag_38 = True
    ab_38 = True
    at_38 = False
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def gt_b_38():
    global v_38
    global og_38
    global ob_38
    global ot_38
    global rg_38
    global rb_38
    global rt_38
    global st_38
    global w_38
    global act_38
    global dv_38
    global ag_38
    global ab_38
    global at_38
    harvest()
    plant(BUSH)
    v_38 = gr_n_38
    og_38 = gh_g_38
    ob_38 = noop_gr_38
    ot_38 = gb_t_38
    st_38 = 5
    dv_38 = gr_n_38
    act_38 = False
    ag_38 = True
    ab_38 = False
    at_38 = True
    rg_38 = False
    rb_38 = False
    rt_38 = False
    w_38 = None

def vt_38():
    global st_38
    global w_38
    global rg_38
    global rb_38
    global rt_38
    global act_38
    global ag_38
    global ab_38
    global at_38
    c = w_38
    if c:
        w_38 = None
        rg_38 = False
        rb_38 = False
        rt_38 = False
    ns = _vt_body(st_38, c)
    if ns < 0:
        return True
    st_38 = ns
    if ns == 1:
        act_38 = True
        ag_38 = True
        ab_38 = True
        at_38 = True
    else:
        act_38 = False
        if ns == 0 or ns == 2:
            ag_38 = False
            ab_38 = True
            at_38 = True
        elif ns == 3 or ns == 5:
            ag_38 = True
            ab_38 = False
            at_38 = True
        elif ns == 4 or ns == 6:
            ag_38 = True
            ab_38 = True
            at_38 = False
        else:
            ag_38 = True
            ab_38 = True
            at_38 = True
    return False

def g_n_39():
    _harv()
    _pc()

def g_g_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    _harv()
    plant(GRASS)
    v_39 = sg_n_39
    og_39 = noop_sg_39
    ob_39 = sg_b_39
    ot_39 = sg_t_39
    st_39 = 2
    dv_39 = sg_n_39
    act_39 = False
    ag_39 = False
    ab_39 = True
    at_39 = True
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def g_b_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    _harv()
    plant(BUSH)
    v_39 = sh_n_39
    og_39 = sh_g_39
    ob_39 = noop_sh_39
    ot_39 = sb_t_39
    st_39 = 3
    dv_39 = sh_n_39
    act_39 = False
    ag_39 = True
    ab_39 = False
    at_39 = True
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def g_t_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    _harv()
    plant(TREE)
    v_39 = sh_n_39
    og_39 = sh_g_39
    ob_39 = st_b_39
    ot_39 = noop_sh_39
    st_39 = 4
    dv_39 = sh_n_39
    act_39 = False
    ag_39 = True
    ab_39 = True
    at_39 = False
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def sg_n_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global st_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    _pc()
    v_39 = g_n_39
    og_39 = g_g_39
    ob_39 = g_b_39
    ot_39 = g_t_39
    st_39 = 1
    dv_39 = g_n_39
    act_39 = True
    ag_39 = True
    ab_39 = True
    at_39 = True

def noop_sg_39():
    global v_39
    global rg_39
    global rb_39
    global rt_39
    global w_39
    v_39 = sg_n_39
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def sg_b_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    plant(BUSH)
    v_39 = sh_n_39
    og_39 = sh_g_39
    ob_39 = noop_sh_39
    ot_39 = sb_t_39
    st_39 = 3
    dv_39 = sh_n_39
    act_39 = False
    ag_39 = True
    ab_39 = False
    at_39 = True
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def sg_t_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    plant(TREE)
    v_39 = sh_n_39
    og_39 = sh_g_39
    ob_39 = st_b_39
    ot_39 = noop_sh_39
    st_39 = 4
    dv_39 = sh_n_39
    act_39 = False
    ag_39 = True
    ab_39 = True
    at_39 = False
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def sh_n_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global st_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    harvest()
    _pc()
    v_39 = g_n_39
    og_39 = g_g_39
    ob_39 = g_b_39
    ot_39 = g_t_39
    st_39 = 1
    dv_39 = g_n_39
    act_39 = True
    ag_39 = True
    ab_39 = True
    at_39 = True

def sh_g_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    till()
    v_39 = gr_n_39
    og_39 = noop_gr_39
    ob_39 = gg_b_39
    ot_39 = gg_t_39
    st_39 = 0
    dv_39 = gr_n_39
    act_39 = False
    ag_39 = False
    ab_39 = True
    at_39 = True
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def noop_sh_39():
    global v_39
    global rg_39
    global rb_39
    global rt_39
    global w_39
    v_39 = sh_n_39
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def sb_t_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    harvest()
    plant(TREE)
    v_39 = sh_n_39
    og_39 = sh_g_39
    ob_39 = st_b_39
    ot_39 = noop_sh_39
    st_39 = 4
    dv_39 = sh_n_39
    act_39 = False
    ag_39 = True
    ab_39 = True
    at_39 = False
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def st_b_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    harvest()
    plant(BUSH)
    v_39 = sh_n_39
    og_39 = sh_g_39
    ob_39 = noop_sh_39
    ot_39 = sb_t_39
    st_39 = 3
    dv_39 = sh_n_39
    act_39 = False
    ag_39 = True
    ab_39 = False
    at_39 = True
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def gr_n_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global st_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    till()
    _pc()
    v_39 = g_n_39
    og_39 = g_g_39
    ob_39 = g_b_39
    ot_39 = g_t_39
    st_39 = 1
    dv_39 = g_n_39
    act_39 = True
    ag_39 = True
    ab_39 = True
    at_39 = True

def noop_gr_39():
    global v_39
    global rg_39
    global rb_39
    global rt_39
    global w_39
    v_39 = gr_n_39
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def gg_b_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    plant(BUSH)
    v_39 = gr_n_39
    og_39 = gh_g_39
    ob_39 = noop_gr_39
    ot_39 = gb_t_39
    st_39 = 5
    dv_39 = gr_n_39
    act_39 = False
    ag_39 = True
    ab_39 = False
    at_39 = True
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def gg_t_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    plant(TREE)
    v_39 = gr_n_39
    og_39 = gh_g_39
    ob_39 = gt_b_39
    ot_39 = noop_gr_39
    st_39 = 6
    dv_39 = gr_n_39
    act_39 = False
    ag_39 = True
    ab_39 = True
    at_39 = False
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def gh_g_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    harvest()
    v_39 = gr_n_39
    og_39 = noop_gr_39
    ob_39 = gg_b_39
    ot_39 = gg_t_39
    st_39 = 0
    dv_39 = gr_n_39
    act_39 = False
    ag_39 = False
    ab_39 = True
    at_39 = True
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def gb_t_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    harvest()
    plant(TREE)
    v_39 = gr_n_39
    og_39 = gh_g_39
    ob_39 = gt_b_39
    ot_39 = noop_gr_39
    st_39 = 6
    dv_39 = gr_n_39
    act_39 = False
    ag_39 = True
    ab_39 = True
    at_39 = False
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def gt_b_39():
    global v_39
    global og_39
    global ob_39
    global ot_39
    global rg_39
    global rb_39
    global rt_39
    global st_39
    global w_39
    global act_39
    global dv_39
    global ag_39
    global ab_39
    global at_39
    harvest()
    plant(BUSH)
    v_39 = gr_n_39
    og_39 = gh_g_39
    ob_39 = noop_gr_39
    ot_39 = gb_t_39
    st_39 = 5
    dv_39 = gr_n_39
    act_39 = False
    ag_39 = True
    ab_39 = False
    at_39 = True
    rg_39 = False
    rb_39 = False
    rt_39 = False
    w_39 = None

def vt_39():
    global st_39
    global w_39
    global rg_39
    global rb_39
    global rt_39
    global act_39
    global ag_39
    global ab_39
    global at_39
    c = w_39
    if c:
        w_39 = None
        rg_39 = False
        rb_39 = False
        rt_39 = False
    ns = _vt_body(st_39, c)
    if ns < 0:
        return True
    st_39 = ns
    if ns == 1:
        act_39 = True
        ag_39 = True
        ab_39 = True
        at_39 = True
    else:
        act_39 = False
        if ns == 0 or ns == 2:
            ag_39 = False
            ab_39 = True
            at_39 = True
        elif ns == 3 or ns == 5:
            ag_39 = True
            ab_39 = False
            at_39 = True
        elif ns == 4 or ns == 6:
            ag_39 = True
            ab_39 = True
            at_39 = False
        else:
            ag_39 = True
            ab_39 = True
            at_39 = True
    return False

def g_n_40():
    _harv()
    _pc()

def g_g_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    _harv()
    plant(GRASS)
    v_40 = sg_n_40
    og_40 = noop_sg_40
    ob_40 = sg_b_40
    ot_40 = sg_t_40
    st_40 = 2
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def g_b_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    _harv()
    plant(BUSH)
    v_40 = sh_n_40
    og_40 = sh_g_40
    ob_40 = noop_sh_40
    ot_40 = sb_t_40
    st_40 = 3
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def g_t_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    _harv()
    plant(TREE)
    v_40 = sh_n_40
    og_40 = sh_g_40
    ob_40 = st_b_40
    ot_40 = noop_sh_40
    st_40 = 4
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def sg_n_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global st_40
    _pc()
    v_40 = g_n_40
    og_40 = g_g_40
    ob_40 = g_b_40
    ot_40 = g_t_40
    st_40 = 1

def noop_sg_40():
    global v_40
    global rg_40
    global rb_40
    global rt_40
    global w_40
    v_40 = sg_n_40
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def sg_b_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    plant(BUSH)
    v_40 = sh_n_40
    og_40 = sh_g_40
    ob_40 = noop_sh_40
    ot_40 = sb_t_40
    st_40 = 3
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def sg_t_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    plant(TREE)
    v_40 = sh_n_40
    og_40 = sh_g_40
    ob_40 = st_b_40
    ot_40 = noop_sh_40
    st_40 = 4
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def sh_n_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global st_40
    harvest()
    _pc()
    v_40 = g_n_40
    og_40 = g_g_40
    ob_40 = g_b_40
    ot_40 = g_t_40
    st_40 = 1

def sh_g_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    till()
    v_40 = gr_n_40
    og_40 = noop_gr_40
    ob_40 = gg_b_40
    ot_40 = gg_t_40
    st_40 = 0
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def noop_sh_40():
    global v_40
    global rg_40
    global rb_40
    global rt_40
    global w_40
    v_40 = sh_n_40
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def sb_t_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    harvest()
    plant(TREE)
    v_40 = sh_n_40
    og_40 = sh_g_40
    ob_40 = st_b_40
    ot_40 = noop_sh_40
    st_40 = 4
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def st_b_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    harvest()
    plant(BUSH)
    v_40 = sh_n_40
    og_40 = sh_g_40
    ob_40 = noop_sh_40
    ot_40 = sb_t_40
    st_40 = 3
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def gr_n_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global st_40
    till()
    _pc()
    v_40 = g_n_40
    og_40 = g_g_40
    ob_40 = g_b_40
    ot_40 = g_t_40
    st_40 = 1

def noop_gr_40():
    global v_40
    global rg_40
    global rb_40
    global rt_40
    global w_40
    v_40 = gr_n_40
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def gg_b_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    plant(BUSH)
    v_40 = gr_n_40
    og_40 = gh_g_40
    ob_40 = noop_gr_40
    ot_40 = gb_t_40
    st_40 = 5
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def gg_t_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    plant(TREE)
    v_40 = gr_n_40
    og_40 = gh_g_40
    ob_40 = gt_b_40
    ot_40 = noop_gr_40
    st_40 = 6
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def gh_g_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    harvest()
    v_40 = gr_n_40
    og_40 = noop_gr_40
    ob_40 = gg_b_40
    ot_40 = gg_t_40
    st_40 = 0
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def gb_t_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    harvest()
    plant(TREE)
    v_40 = gr_n_40
    og_40 = gh_g_40
    ob_40 = gt_b_40
    ot_40 = noop_gr_40
    st_40 = 6
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def gt_b_40():
    global v_40
    global og_40
    global ob_40
    global ot_40
    global rg_40
    global rb_40
    global rt_40
    global st_40
    global w_40
    harvest()
    plant(BUSH)
    v_40 = gr_n_40
    og_40 = gh_g_40
    ob_40 = noop_gr_40
    ot_40 = gb_t_40
    st_40 = 5
    rg_40 = False
    rb_40 = False
    rt_40 = False
    w_40 = None

def vt_40():
    global st_40
    global w_40
    global rg_40
    global rb_40
    global rt_40
    c = w_40
    if c:
        w_40 = None
        rg_40 = False
        rb_40 = False
        rt_40 = False
    ns = _vt_body(st_40, c)
    if ns < 0:
        return True
    st_40 = ns
    return False

def g_n_41():
    _harv()
    _pc()

def g_g_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    _harv()
    plant(GRASS)
    v_41 = sg_n_41
    og_41 = noop_sg_41
    ob_41 = sg_b_41
    ot_41 = sg_t_41
    st_41 = 2
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def g_b_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    _harv()
    plant(BUSH)
    v_41 = sh_n_41
    og_41 = sh_g_41
    ob_41 = noop_sh_41
    ot_41 = sb_t_41
    st_41 = 3
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def g_t_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    _harv()
    plant(TREE)
    v_41 = sh_n_41
    og_41 = sh_g_41
    ob_41 = st_b_41
    ot_41 = noop_sh_41
    st_41 = 4
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def sg_n_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global st_41
    _pc()
    v_41 = g_n_41
    og_41 = g_g_41
    ob_41 = g_b_41
    ot_41 = g_t_41
    st_41 = 1

def noop_sg_41():
    global v_41
    global rg_41
    global rb_41
    global rt_41
    global w_41
    v_41 = sg_n_41
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def sg_b_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    plant(BUSH)
    v_41 = sh_n_41
    og_41 = sh_g_41
    ob_41 = noop_sh_41
    ot_41 = sb_t_41
    st_41 = 3
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def sg_t_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    plant(TREE)
    v_41 = sh_n_41
    og_41 = sh_g_41
    ob_41 = st_b_41
    ot_41 = noop_sh_41
    st_41 = 4
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def sh_n_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global st_41
    harvest()
    _pc()
    v_41 = g_n_41
    og_41 = g_g_41
    ob_41 = g_b_41
    ot_41 = g_t_41
    st_41 = 1

def sh_g_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    till()
    v_41 = gr_n_41
    og_41 = noop_gr_41
    ob_41 = gg_b_41
    ot_41 = gg_t_41
    st_41 = 0
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def noop_sh_41():
    global v_41
    global rg_41
    global rb_41
    global rt_41
    global w_41
    v_41 = sh_n_41
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def sb_t_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    harvest()
    plant(TREE)
    v_41 = sh_n_41
    og_41 = sh_g_41
    ob_41 = st_b_41
    ot_41 = noop_sh_41
    st_41 = 4
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def st_b_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    harvest()
    plant(BUSH)
    v_41 = sh_n_41
    og_41 = sh_g_41
    ob_41 = noop_sh_41
    ot_41 = sb_t_41
    st_41 = 3
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def gr_n_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global st_41
    till()
    _pc()
    v_41 = g_n_41
    og_41 = g_g_41
    ob_41 = g_b_41
    ot_41 = g_t_41
    st_41 = 1

def noop_gr_41():
    global v_41
    global rg_41
    global rb_41
    global rt_41
    global w_41
    v_41 = gr_n_41
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def gg_b_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    plant(BUSH)
    v_41 = gr_n_41
    og_41 = gh_g_41
    ob_41 = noop_gr_41
    ot_41 = gb_t_41
    st_41 = 5
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def gg_t_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    plant(TREE)
    v_41 = gr_n_41
    og_41 = gh_g_41
    ob_41 = gt_b_41
    ot_41 = noop_gr_41
    st_41 = 6
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def gh_g_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    harvest()
    v_41 = gr_n_41
    og_41 = noop_gr_41
    ob_41 = gg_b_41
    ot_41 = gg_t_41
    st_41 = 0
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def gb_t_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    harvest()
    plant(TREE)
    v_41 = gr_n_41
    og_41 = gh_g_41
    ob_41 = gt_b_41
    ot_41 = noop_gr_41
    st_41 = 6
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def gt_b_41():
    global v_41
    global og_41
    global ob_41
    global ot_41
    global rg_41
    global rb_41
    global rt_41
    global st_41
    global w_41
    harvest()
    plant(BUSH)
    v_41 = gr_n_41
    og_41 = gh_g_41
    ob_41 = noop_gr_41
    ot_41 = gb_t_41
    st_41 = 5
    rg_41 = False
    rb_41 = False
    rt_41 = False
    w_41 = None

def vt_41():
    global st_41
    global w_41
    global rg_41
    global rb_41
    global rt_41
    c = w_41
    if c:
        w_41 = None
        rg_41 = False
        rb_41 = False
        rt_41 = False
    ns = _vt_body(st_41, c)
    if ns < 0:
        return True
    st_41 = ns
    return False

def g_n_42():
    _harv()
    _pc()

def g_g_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    _harv()
    plant(GRASS)
    v_42 = sg_n_42
    og_42 = noop_sg_42
    ob_42 = sg_b_42
    ot_42 = sg_t_42
    st_42 = 2
    dv_42 = sg_n_42
    act_42 = False
    ag_42 = False
    ab_42 = True
    at_42 = True
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def g_b_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    _harv()
    plant(BUSH)
    v_42 = sh_n_42
    og_42 = sh_g_42
    ob_42 = noop_sh_42
    ot_42 = sb_t_42
    st_42 = 3
    dv_42 = sh_n_42
    act_42 = False
    ag_42 = True
    ab_42 = False
    at_42 = True
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def g_t_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    _harv()
    plant(TREE)
    v_42 = sh_n_42
    og_42 = sh_g_42
    ob_42 = st_b_42
    ot_42 = noop_sh_42
    st_42 = 4
    dv_42 = sh_n_42
    act_42 = False
    ag_42 = True
    ab_42 = True
    at_42 = False
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def sg_n_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global st_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    _pc()
    v_42 = g_n_42
    og_42 = g_g_42
    ob_42 = g_b_42
    ot_42 = g_t_42
    st_42 = 1
    dv_42 = g_n_42
    act_42 = True
    ag_42 = True
    ab_42 = True
    at_42 = True

def noop_sg_42():
    global v_42
    global rg_42
    global rb_42
    global rt_42
    global w_42
    v_42 = sg_n_42
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def sg_b_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    plant(BUSH)
    v_42 = sh_n_42
    og_42 = sh_g_42
    ob_42 = noop_sh_42
    ot_42 = sb_t_42
    st_42 = 3
    dv_42 = sh_n_42
    act_42 = False
    ag_42 = True
    ab_42 = False
    at_42 = True
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def sg_t_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    plant(TREE)
    v_42 = sh_n_42
    og_42 = sh_g_42
    ob_42 = st_b_42
    ot_42 = noop_sh_42
    st_42 = 4
    dv_42 = sh_n_42
    act_42 = False
    ag_42 = True
    ab_42 = True
    at_42 = False
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def sh_n_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global st_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    harvest()
    _pc()
    v_42 = g_n_42
    og_42 = g_g_42
    ob_42 = g_b_42
    ot_42 = g_t_42
    st_42 = 1
    dv_42 = g_n_42
    act_42 = True
    ag_42 = True
    ab_42 = True
    at_42 = True

def sh_g_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    till()
    v_42 = gr_n_42
    og_42 = noop_gr_42
    ob_42 = gg_b_42
    ot_42 = gg_t_42
    st_42 = 0
    dv_42 = gr_n_42
    act_42 = False
    ag_42 = False
    ab_42 = True
    at_42 = True
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def noop_sh_42():
    global v_42
    global rg_42
    global rb_42
    global rt_42
    global w_42
    v_42 = sh_n_42
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def sb_t_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    harvest()
    plant(TREE)
    v_42 = sh_n_42
    og_42 = sh_g_42
    ob_42 = st_b_42
    ot_42 = noop_sh_42
    st_42 = 4
    dv_42 = sh_n_42
    act_42 = False
    ag_42 = True
    ab_42 = True
    at_42 = False
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def st_b_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    harvest()
    plant(BUSH)
    v_42 = sh_n_42
    og_42 = sh_g_42
    ob_42 = noop_sh_42
    ot_42 = sb_t_42
    st_42 = 3
    dv_42 = sh_n_42
    act_42 = False
    ag_42 = True
    ab_42 = False
    at_42 = True
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def gr_n_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global st_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    till()
    _pc()
    v_42 = g_n_42
    og_42 = g_g_42
    ob_42 = g_b_42
    ot_42 = g_t_42
    st_42 = 1
    dv_42 = g_n_42
    act_42 = True
    ag_42 = True
    ab_42 = True
    at_42 = True

def noop_gr_42():
    global v_42
    global rg_42
    global rb_42
    global rt_42
    global w_42
    v_42 = gr_n_42
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def gg_b_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    plant(BUSH)
    v_42 = gr_n_42
    og_42 = gh_g_42
    ob_42 = noop_gr_42
    ot_42 = gb_t_42
    st_42 = 5
    dv_42 = gr_n_42
    act_42 = False
    ag_42 = True
    ab_42 = False
    at_42 = True
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def gg_t_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    plant(TREE)
    v_42 = gr_n_42
    og_42 = gh_g_42
    ob_42 = gt_b_42
    ot_42 = noop_gr_42
    st_42 = 6
    dv_42 = gr_n_42
    act_42 = False
    ag_42 = True
    ab_42 = True
    at_42 = False
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def gh_g_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    harvest()
    v_42 = gr_n_42
    og_42 = noop_gr_42
    ob_42 = gg_b_42
    ot_42 = gg_t_42
    st_42 = 0
    dv_42 = gr_n_42
    act_42 = False
    ag_42 = False
    ab_42 = True
    at_42 = True
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def gb_t_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    harvest()
    plant(TREE)
    v_42 = gr_n_42
    og_42 = gh_g_42
    ob_42 = gt_b_42
    ot_42 = noop_gr_42
    st_42 = 6
    dv_42 = gr_n_42
    act_42 = False
    ag_42 = True
    ab_42 = True
    at_42 = False
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def gt_b_42():
    global v_42
    global og_42
    global ob_42
    global ot_42
    global rg_42
    global rb_42
    global rt_42
    global st_42
    global w_42
    global act_42
    global dv_42
    global ag_42
    global ab_42
    global at_42
    harvest()
    plant(BUSH)
    v_42 = gr_n_42
    og_42 = gh_g_42
    ob_42 = noop_gr_42
    ot_42 = gb_t_42
    st_42 = 5
    dv_42 = gr_n_42
    act_42 = False
    ag_42 = True
    ab_42 = False
    at_42 = True
    rg_42 = False
    rb_42 = False
    rt_42 = False
    w_42 = None

def vt_42():
    global st_42
    global w_42
    global rg_42
    global rb_42
    global rt_42
    global act_42
    global ag_42
    global ab_42
    global at_42
    c = w_42
    if c:
        w_42 = None
        rg_42 = False
        rb_42 = False
        rt_42 = False
    ns = _vt_body(st_42, c)
    if ns < 0:
        return True
    st_42 = ns
    if ns == 1:
        act_42 = True
        ag_42 = True
        ab_42 = True
        at_42 = True
    else:
        act_42 = False
        if ns == 0 or ns == 2:
            ag_42 = False
            ab_42 = True
            at_42 = True
        elif ns == 3 or ns == 5:
            ag_42 = True
            ab_42 = False
            at_42 = True
        elif ns == 4 or ns == 6:
            ag_42 = True
            ab_42 = True
            at_42 = False
        else:
            ag_42 = True
            ab_42 = True
            at_42 = True
    return False

def g_n_43():
    _harv()
    _pc()

def g_g_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    _harv()
    plant(GRASS)
    v_43 = sg_n_43
    og_43 = noop_sg_43
    ob_43 = sg_b_43
    ot_43 = sg_t_43
    st_43 = 2
    dv_43 = sg_n_43
    act_43 = False
    ag_43 = False
    ab_43 = True
    at_43 = True
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def g_b_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    _harv()
    plant(BUSH)
    v_43 = sh_n_43
    og_43 = sh_g_43
    ob_43 = noop_sh_43
    ot_43 = sb_t_43
    st_43 = 3
    dv_43 = sh_n_43
    act_43 = False
    ag_43 = True
    ab_43 = False
    at_43 = True
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def g_t_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    _harv()
    plant(TREE)
    v_43 = sh_n_43
    og_43 = sh_g_43
    ob_43 = st_b_43
    ot_43 = noop_sh_43
    st_43 = 4
    dv_43 = sh_n_43
    act_43 = False
    ag_43 = True
    ab_43 = True
    at_43 = False
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def sg_n_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global st_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    _pc()
    v_43 = g_n_43
    og_43 = g_g_43
    ob_43 = g_b_43
    ot_43 = g_t_43
    st_43 = 1
    dv_43 = g_n_43
    act_43 = True
    ag_43 = True
    ab_43 = True
    at_43 = True

def noop_sg_43():
    global v_43
    global rg_43
    global rb_43
    global rt_43
    global w_43
    v_43 = sg_n_43
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def sg_b_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    plant(BUSH)
    v_43 = sh_n_43
    og_43 = sh_g_43
    ob_43 = noop_sh_43
    ot_43 = sb_t_43
    st_43 = 3
    dv_43 = sh_n_43
    act_43 = False
    ag_43 = True
    ab_43 = False
    at_43 = True
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def sg_t_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    plant(TREE)
    v_43 = sh_n_43
    og_43 = sh_g_43
    ob_43 = st_b_43
    ot_43 = noop_sh_43
    st_43 = 4
    dv_43 = sh_n_43
    act_43 = False
    ag_43 = True
    ab_43 = True
    at_43 = False
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def sh_n_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global st_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    harvest()
    _pc()
    v_43 = g_n_43
    og_43 = g_g_43
    ob_43 = g_b_43
    ot_43 = g_t_43
    st_43 = 1
    dv_43 = g_n_43
    act_43 = True
    ag_43 = True
    ab_43 = True
    at_43 = True

def sh_g_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    till()
    v_43 = gr_n_43
    og_43 = noop_gr_43
    ob_43 = gg_b_43
    ot_43 = gg_t_43
    st_43 = 0
    dv_43 = gr_n_43
    act_43 = False
    ag_43 = False
    ab_43 = True
    at_43 = True
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def noop_sh_43():
    global v_43
    global rg_43
    global rb_43
    global rt_43
    global w_43
    v_43 = sh_n_43
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def sb_t_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    harvest()
    plant(TREE)
    v_43 = sh_n_43
    og_43 = sh_g_43
    ob_43 = st_b_43
    ot_43 = noop_sh_43
    st_43 = 4
    dv_43 = sh_n_43
    act_43 = False
    ag_43 = True
    ab_43 = True
    at_43 = False
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def st_b_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    harvest()
    plant(BUSH)
    v_43 = sh_n_43
    og_43 = sh_g_43
    ob_43 = noop_sh_43
    ot_43 = sb_t_43
    st_43 = 3
    dv_43 = sh_n_43
    act_43 = False
    ag_43 = True
    ab_43 = False
    at_43 = True
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def gr_n_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global st_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    till()
    _pc()
    v_43 = g_n_43
    og_43 = g_g_43
    ob_43 = g_b_43
    ot_43 = g_t_43
    st_43 = 1
    dv_43 = g_n_43
    act_43 = True
    ag_43 = True
    ab_43 = True
    at_43 = True

def noop_gr_43():
    global v_43
    global rg_43
    global rb_43
    global rt_43
    global w_43
    v_43 = gr_n_43
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def gg_b_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    plant(BUSH)
    v_43 = gr_n_43
    og_43 = gh_g_43
    ob_43 = noop_gr_43
    ot_43 = gb_t_43
    st_43 = 5
    dv_43 = gr_n_43
    act_43 = False
    ag_43 = True
    ab_43 = False
    at_43 = True
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def gg_t_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    plant(TREE)
    v_43 = gr_n_43
    og_43 = gh_g_43
    ob_43 = gt_b_43
    ot_43 = noop_gr_43
    st_43 = 6
    dv_43 = gr_n_43
    act_43 = False
    ag_43 = True
    ab_43 = True
    at_43 = False
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def gh_g_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    harvest()
    v_43 = gr_n_43
    og_43 = noop_gr_43
    ob_43 = gg_b_43
    ot_43 = gg_t_43
    st_43 = 0
    dv_43 = gr_n_43
    act_43 = False
    ag_43 = False
    ab_43 = True
    at_43 = True
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def gb_t_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    harvest()
    plant(TREE)
    v_43 = gr_n_43
    og_43 = gh_g_43
    ob_43 = gt_b_43
    ot_43 = noop_gr_43
    st_43 = 6
    dv_43 = gr_n_43
    act_43 = False
    ag_43 = True
    ab_43 = True
    at_43 = False
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def gt_b_43():
    global v_43
    global og_43
    global ob_43
    global ot_43
    global rg_43
    global rb_43
    global rt_43
    global st_43
    global w_43
    global act_43
    global dv_43
    global ag_43
    global ab_43
    global at_43
    harvest()
    plant(BUSH)
    v_43 = gr_n_43
    og_43 = gh_g_43
    ob_43 = noop_gr_43
    ot_43 = gb_t_43
    st_43 = 5
    dv_43 = gr_n_43
    act_43 = False
    ag_43 = True
    ab_43 = False
    at_43 = True
    rg_43 = False
    rb_43 = False
    rt_43 = False
    w_43 = None

def vt_43():
    global st_43
    global w_43
    global rg_43
    global rb_43
    global rt_43
    global act_43
    global ag_43
    global ab_43
    global at_43
    c = w_43
    if c:
        w_43 = None
        rg_43 = False
        rb_43 = False
        rt_43 = False
    ns = _vt_body(st_43, c)
    if ns < 0:
        return True
    st_43 = ns
    if ns == 1:
        act_43 = True
        ag_43 = True
        ab_43 = True
        at_43 = True
    else:
        act_43 = False
        if ns == 0 or ns == 2:
            ag_43 = False
            ab_43 = True
            at_43 = True
        elif ns == 3 or ns == 5:
            ag_43 = True
            ab_43 = False
            at_43 = True
        elif ns == 4 or ns == 6:
            ag_43 = True
            ab_43 = True
            at_43 = False
        else:
            ag_43 = True
            ab_43 = True
            at_43 = True
    return False

def g_n_44():
    _harv()
    _pc()

def g_g_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    _harv()
    plant(GRASS)
    v_44 = sg_n_44
    og_44 = noop_sg_44
    ob_44 = sg_b_44
    ot_44 = sg_t_44
    st_44 = 2
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def g_b_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    _harv()
    plant(BUSH)
    v_44 = sh_n_44
    og_44 = sh_g_44
    ob_44 = noop_sh_44
    ot_44 = sb_t_44
    st_44 = 3
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def g_t_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    _harv()
    plant(TREE)
    v_44 = sh_n_44
    og_44 = sh_g_44
    ob_44 = st_b_44
    ot_44 = noop_sh_44
    st_44 = 4
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def sg_n_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global st_44
    _pc()
    v_44 = g_n_44
    og_44 = g_g_44
    ob_44 = g_b_44
    ot_44 = g_t_44
    st_44 = 1

def noop_sg_44():
    global v_44
    global rg_44
    global rb_44
    global rt_44
    global w_44
    v_44 = sg_n_44
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def sg_b_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    plant(BUSH)
    v_44 = sh_n_44
    og_44 = sh_g_44
    ob_44 = noop_sh_44
    ot_44 = sb_t_44
    st_44 = 3
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def sg_t_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    plant(TREE)
    v_44 = sh_n_44
    og_44 = sh_g_44
    ob_44 = st_b_44
    ot_44 = noop_sh_44
    st_44 = 4
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def sh_n_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global st_44
    harvest()
    _pc()
    v_44 = g_n_44
    og_44 = g_g_44
    ob_44 = g_b_44
    ot_44 = g_t_44
    st_44 = 1

def sh_g_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    till()
    v_44 = gr_n_44
    og_44 = noop_gr_44
    ob_44 = gg_b_44
    ot_44 = gg_t_44
    st_44 = 0
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def noop_sh_44():
    global v_44
    global rg_44
    global rb_44
    global rt_44
    global w_44
    v_44 = sh_n_44
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def sb_t_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    harvest()
    plant(TREE)
    v_44 = sh_n_44
    og_44 = sh_g_44
    ob_44 = st_b_44
    ot_44 = noop_sh_44
    st_44 = 4
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def st_b_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    harvest()
    plant(BUSH)
    v_44 = sh_n_44
    og_44 = sh_g_44
    ob_44 = noop_sh_44
    ot_44 = sb_t_44
    st_44 = 3
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def gr_n_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global st_44
    till()
    _pc()
    v_44 = g_n_44
    og_44 = g_g_44
    ob_44 = g_b_44
    ot_44 = g_t_44
    st_44 = 1

def noop_gr_44():
    global v_44
    global rg_44
    global rb_44
    global rt_44
    global w_44
    v_44 = gr_n_44
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def gg_b_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    plant(BUSH)
    v_44 = gr_n_44
    og_44 = gh_g_44
    ob_44 = noop_gr_44
    ot_44 = gb_t_44
    st_44 = 5
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def gg_t_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    plant(TREE)
    v_44 = gr_n_44
    og_44 = gh_g_44
    ob_44 = gt_b_44
    ot_44 = noop_gr_44
    st_44 = 6
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def gh_g_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    harvest()
    v_44 = gr_n_44
    og_44 = noop_gr_44
    ob_44 = gg_b_44
    ot_44 = gg_t_44
    st_44 = 0
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def gb_t_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    harvest()
    plant(TREE)
    v_44 = gr_n_44
    og_44 = gh_g_44
    ob_44 = gt_b_44
    ot_44 = noop_gr_44
    st_44 = 6
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def gt_b_44():
    global v_44
    global og_44
    global ob_44
    global ot_44
    global rg_44
    global rb_44
    global rt_44
    global st_44
    global w_44
    harvest()
    plant(BUSH)
    v_44 = gr_n_44
    og_44 = gh_g_44
    ob_44 = noop_gr_44
    ot_44 = gb_t_44
    st_44 = 5
    rg_44 = False
    rb_44 = False
    rt_44 = False
    w_44 = None

def vt_44():
    global st_44
    global w_44
    global rg_44
    global rb_44
    global rt_44
    c = w_44
    if c:
        w_44 = None
        rg_44 = False
        rb_44 = False
        rt_44 = False
    ns = _vt_body(st_44, c)
    if ns < 0:
        return True
    st_44 = ns
    return False

def g_n_45():
    _harv()
    _pc()

def g_g_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    _harv()
    plant(GRASS)
    v_45 = sg_n_45
    og_45 = noop_sg_45
    ob_45 = sg_b_45
    ot_45 = sg_t_45
    st_45 = 2
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def g_b_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    _harv()
    plant(BUSH)
    v_45 = sh_n_45
    og_45 = sh_g_45
    ob_45 = noop_sh_45
    ot_45 = sb_t_45
    st_45 = 3
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def g_t_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    _harv()
    plant(TREE)
    v_45 = sh_n_45
    og_45 = sh_g_45
    ob_45 = st_b_45
    ot_45 = noop_sh_45
    st_45 = 4
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def sg_n_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global st_45
    _pc()
    v_45 = g_n_45
    og_45 = g_g_45
    ob_45 = g_b_45
    ot_45 = g_t_45
    st_45 = 1

def noop_sg_45():
    global v_45
    global rg_45
    global rb_45
    global rt_45
    global w_45
    v_45 = sg_n_45
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def sg_b_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    plant(BUSH)
    v_45 = sh_n_45
    og_45 = sh_g_45
    ob_45 = noop_sh_45
    ot_45 = sb_t_45
    st_45 = 3
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def sg_t_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    plant(TREE)
    v_45 = sh_n_45
    og_45 = sh_g_45
    ob_45 = st_b_45
    ot_45 = noop_sh_45
    st_45 = 4
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def sh_n_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global st_45
    harvest()
    _pc()
    v_45 = g_n_45
    og_45 = g_g_45
    ob_45 = g_b_45
    ot_45 = g_t_45
    st_45 = 1

def sh_g_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    till()
    v_45 = gr_n_45
    og_45 = noop_gr_45
    ob_45 = gg_b_45
    ot_45 = gg_t_45
    st_45 = 0
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def noop_sh_45():
    global v_45
    global rg_45
    global rb_45
    global rt_45
    global w_45
    v_45 = sh_n_45
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def sb_t_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    harvest()
    plant(TREE)
    v_45 = sh_n_45
    og_45 = sh_g_45
    ob_45 = st_b_45
    ot_45 = noop_sh_45
    st_45 = 4
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def st_b_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    harvest()
    plant(BUSH)
    v_45 = sh_n_45
    og_45 = sh_g_45
    ob_45 = noop_sh_45
    ot_45 = sb_t_45
    st_45 = 3
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def gr_n_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global st_45
    till()
    _pc()
    v_45 = g_n_45
    og_45 = g_g_45
    ob_45 = g_b_45
    ot_45 = g_t_45
    st_45 = 1

def noop_gr_45():
    global v_45
    global rg_45
    global rb_45
    global rt_45
    global w_45
    v_45 = gr_n_45
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def gg_b_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    plant(BUSH)
    v_45 = gr_n_45
    og_45 = gh_g_45
    ob_45 = noop_gr_45
    ot_45 = gb_t_45
    st_45 = 5
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def gg_t_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    plant(TREE)
    v_45 = gr_n_45
    og_45 = gh_g_45
    ob_45 = gt_b_45
    ot_45 = noop_gr_45
    st_45 = 6
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def gh_g_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    harvest()
    v_45 = gr_n_45
    og_45 = noop_gr_45
    ob_45 = gg_b_45
    ot_45 = gg_t_45
    st_45 = 0
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def gb_t_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    harvest()
    plant(TREE)
    v_45 = gr_n_45
    og_45 = gh_g_45
    ob_45 = gt_b_45
    ot_45 = noop_gr_45
    st_45 = 6
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def gt_b_45():
    global v_45
    global og_45
    global ob_45
    global ot_45
    global rg_45
    global rb_45
    global rt_45
    global st_45
    global w_45
    harvest()
    plant(BUSH)
    v_45 = gr_n_45
    og_45 = gh_g_45
    ob_45 = noop_gr_45
    ot_45 = gb_t_45
    st_45 = 5
    rg_45 = False
    rb_45 = False
    rt_45 = False
    w_45 = None

def vt_45():
    global st_45
    global w_45
    global rg_45
    global rb_45
    global rt_45
    c = w_45
    if c:
        w_45 = None
        rg_45 = False
        rb_45 = False
        rt_45 = False
    ns = _vt_body(st_45, c)
    if ns < 0:
        return True
    st_45 = ns
    return False

def g_n_46():
    _harv()
    _pc()

def g_g_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    _harv()
    plant(GRASS)
    v_46 = sg_n_46
    og_46 = noop_sg_46
    ob_46 = sg_b_46
    ot_46 = sg_t_46
    st_46 = 2
    dv_46 = sg_n_46
    act_46 = False
    ag_46 = False
    ab_46 = True
    at_46 = True
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def g_b_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    _harv()
    plant(BUSH)
    v_46 = sh_n_46
    og_46 = sh_g_46
    ob_46 = noop_sh_46
    ot_46 = sb_t_46
    st_46 = 3
    dv_46 = sh_n_46
    act_46 = False
    ag_46 = True
    ab_46 = False
    at_46 = True
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def g_t_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    _harv()
    plant(TREE)
    v_46 = sh_n_46
    og_46 = sh_g_46
    ob_46 = st_b_46
    ot_46 = noop_sh_46
    st_46 = 4
    dv_46 = sh_n_46
    act_46 = False
    ag_46 = True
    ab_46 = True
    at_46 = False
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def sg_n_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global st_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    _pc()
    v_46 = g_n_46
    og_46 = g_g_46
    ob_46 = g_b_46
    ot_46 = g_t_46
    st_46 = 1
    dv_46 = g_n_46
    act_46 = True
    ag_46 = True
    ab_46 = True
    at_46 = True

def noop_sg_46():
    global v_46
    global rg_46
    global rb_46
    global rt_46
    global w_46
    v_46 = sg_n_46
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def sg_b_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    plant(BUSH)
    v_46 = sh_n_46
    og_46 = sh_g_46
    ob_46 = noop_sh_46
    ot_46 = sb_t_46
    st_46 = 3
    dv_46 = sh_n_46
    act_46 = False
    ag_46 = True
    ab_46 = False
    at_46 = True
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def sg_t_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    plant(TREE)
    v_46 = sh_n_46
    og_46 = sh_g_46
    ob_46 = st_b_46
    ot_46 = noop_sh_46
    st_46 = 4
    dv_46 = sh_n_46
    act_46 = False
    ag_46 = True
    ab_46 = True
    at_46 = False
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def sh_n_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global st_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    harvest()
    _pc()
    v_46 = g_n_46
    og_46 = g_g_46
    ob_46 = g_b_46
    ot_46 = g_t_46
    st_46 = 1
    dv_46 = g_n_46
    act_46 = True
    ag_46 = True
    ab_46 = True
    at_46 = True

def sh_g_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    till()
    v_46 = gr_n_46
    og_46 = noop_gr_46
    ob_46 = gg_b_46
    ot_46 = gg_t_46
    st_46 = 0
    dv_46 = gr_n_46
    act_46 = False
    ag_46 = False
    ab_46 = True
    at_46 = True
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def noop_sh_46():
    global v_46
    global rg_46
    global rb_46
    global rt_46
    global w_46
    v_46 = sh_n_46
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def sb_t_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    harvest()
    plant(TREE)
    v_46 = sh_n_46
    og_46 = sh_g_46
    ob_46 = st_b_46
    ot_46 = noop_sh_46
    st_46 = 4
    dv_46 = sh_n_46
    act_46 = False
    ag_46 = True
    ab_46 = True
    at_46 = False
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def st_b_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    harvest()
    plant(BUSH)
    v_46 = sh_n_46
    og_46 = sh_g_46
    ob_46 = noop_sh_46
    ot_46 = sb_t_46
    st_46 = 3
    dv_46 = sh_n_46
    act_46 = False
    ag_46 = True
    ab_46 = False
    at_46 = True
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def gr_n_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global st_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    till()
    _pc()
    v_46 = g_n_46
    og_46 = g_g_46
    ob_46 = g_b_46
    ot_46 = g_t_46
    st_46 = 1
    dv_46 = g_n_46
    act_46 = True
    ag_46 = True
    ab_46 = True
    at_46 = True

def noop_gr_46():
    global v_46
    global rg_46
    global rb_46
    global rt_46
    global w_46
    v_46 = gr_n_46
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def gg_b_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    plant(BUSH)
    v_46 = gr_n_46
    og_46 = gh_g_46
    ob_46 = noop_gr_46
    ot_46 = gb_t_46
    st_46 = 5
    dv_46 = gr_n_46
    act_46 = False
    ag_46 = True
    ab_46 = False
    at_46 = True
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def gg_t_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    plant(TREE)
    v_46 = gr_n_46
    og_46 = gh_g_46
    ob_46 = gt_b_46
    ot_46 = noop_gr_46
    st_46 = 6
    dv_46 = gr_n_46
    act_46 = False
    ag_46 = True
    ab_46 = True
    at_46 = False
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def gh_g_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    harvest()
    v_46 = gr_n_46
    og_46 = noop_gr_46
    ob_46 = gg_b_46
    ot_46 = gg_t_46
    st_46 = 0
    dv_46 = gr_n_46
    act_46 = False
    ag_46 = False
    ab_46 = True
    at_46 = True
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def gb_t_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    harvest()
    plant(TREE)
    v_46 = gr_n_46
    og_46 = gh_g_46
    ob_46 = gt_b_46
    ot_46 = noop_gr_46
    st_46 = 6
    dv_46 = gr_n_46
    act_46 = False
    ag_46 = True
    ab_46 = True
    at_46 = False
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def gt_b_46():
    global v_46
    global og_46
    global ob_46
    global ot_46
    global rg_46
    global rb_46
    global rt_46
    global st_46
    global w_46
    global act_46
    global dv_46
    global ag_46
    global ab_46
    global at_46
    harvest()
    plant(BUSH)
    v_46 = gr_n_46
    og_46 = gh_g_46
    ob_46 = noop_gr_46
    ot_46 = gb_t_46
    st_46 = 5
    dv_46 = gr_n_46
    act_46 = False
    ag_46 = True
    ab_46 = False
    at_46 = True
    rg_46 = False
    rb_46 = False
    rt_46 = False
    w_46 = None

def vt_46():
    global st_46
    global w_46
    global rg_46
    global rb_46
    global rt_46
    global act_46
    global ag_46
    global ab_46
    global at_46
    c = w_46
    if c:
        w_46 = None
        rg_46 = False
        rb_46 = False
        rt_46 = False
    ns = _vt_body(st_46, c)
    if ns < 0:
        return True
    st_46 = ns
    if ns == 1:
        act_46 = True
        ag_46 = True
        ab_46 = True
        at_46 = True
    else:
        act_46 = False
        if ns == 0 or ns == 2:
            ag_46 = False
            ab_46 = True
            at_46 = True
        elif ns == 3 or ns == 5:
            ag_46 = True
            ab_46 = False
            at_46 = True
        elif ns == 4 or ns == 6:
            ag_46 = True
            ab_46 = True
            at_46 = False
        else:
            ag_46 = True
            ab_46 = True
            at_46 = True
    return False

def g_n_47():
    _harv()
    _pc()

def g_g_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    _harv()
    plant(GRASS)
    v_47 = sg_n_47
    og_47 = noop_sg_47
    ob_47 = sg_b_47
    ot_47 = sg_t_47
    st_47 = 2
    dv_47 = sg_n_47
    act_47 = False
    ag_47 = False
    ab_47 = True
    at_47 = True
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def g_b_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    _harv()
    plant(BUSH)
    v_47 = sh_n_47
    og_47 = sh_g_47
    ob_47 = noop_sh_47
    ot_47 = sb_t_47
    st_47 = 3
    dv_47 = sh_n_47
    act_47 = False
    ag_47 = True
    ab_47 = False
    at_47 = True
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def g_t_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    _harv()
    plant(TREE)
    v_47 = sh_n_47
    og_47 = sh_g_47
    ob_47 = st_b_47
    ot_47 = noop_sh_47
    st_47 = 4
    dv_47 = sh_n_47
    act_47 = False
    ag_47 = True
    ab_47 = True
    at_47 = False
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def sg_n_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global st_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    _pc()
    v_47 = g_n_47
    og_47 = g_g_47
    ob_47 = g_b_47
    ot_47 = g_t_47
    st_47 = 1
    dv_47 = g_n_47
    act_47 = True
    ag_47 = True
    ab_47 = True
    at_47 = True

def noop_sg_47():
    global v_47
    global rg_47
    global rb_47
    global rt_47
    global w_47
    v_47 = sg_n_47
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def sg_b_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    plant(BUSH)
    v_47 = sh_n_47
    og_47 = sh_g_47
    ob_47 = noop_sh_47
    ot_47 = sb_t_47
    st_47 = 3
    dv_47 = sh_n_47
    act_47 = False
    ag_47 = True
    ab_47 = False
    at_47 = True
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def sg_t_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    plant(TREE)
    v_47 = sh_n_47
    og_47 = sh_g_47
    ob_47 = st_b_47
    ot_47 = noop_sh_47
    st_47 = 4
    dv_47 = sh_n_47
    act_47 = False
    ag_47 = True
    ab_47 = True
    at_47 = False
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def sh_n_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global st_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    harvest()
    _pc()
    v_47 = g_n_47
    og_47 = g_g_47
    ob_47 = g_b_47
    ot_47 = g_t_47
    st_47 = 1
    dv_47 = g_n_47
    act_47 = True
    ag_47 = True
    ab_47 = True
    at_47 = True

def sh_g_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    till()
    v_47 = gr_n_47
    og_47 = noop_gr_47
    ob_47 = gg_b_47
    ot_47 = gg_t_47
    st_47 = 0
    dv_47 = gr_n_47
    act_47 = False
    ag_47 = False
    ab_47 = True
    at_47 = True
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def noop_sh_47():
    global v_47
    global rg_47
    global rb_47
    global rt_47
    global w_47
    v_47 = sh_n_47
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def sb_t_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    harvest()
    plant(TREE)
    v_47 = sh_n_47
    og_47 = sh_g_47
    ob_47 = st_b_47
    ot_47 = noop_sh_47
    st_47 = 4
    dv_47 = sh_n_47
    act_47 = False
    ag_47 = True
    ab_47 = True
    at_47 = False
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def st_b_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    harvest()
    plant(BUSH)
    v_47 = sh_n_47
    og_47 = sh_g_47
    ob_47 = noop_sh_47
    ot_47 = sb_t_47
    st_47 = 3
    dv_47 = sh_n_47
    act_47 = False
    ag_47 = True
    ab_47 = False
    at_47 = True
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def gr_n_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global st_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    till()
    _pc()
    v_47 = g_n_47
    og_47 = g_g_47
    ob_47 = g_b_47
    ot_47 = g_t_47
    st_47 = 1
    dv_47 = g_n_47
    act_47 = True
    ag_47 = True
    ab_47 = True
    at_47 = True

def noop_gr_47():
    global v_47
    global rg_47
    global rb_47
    global rt_47
    global w_47
    v_47 = gr_n_47
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def gg_b_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    plant(BUSH)
    v_47 = gr_n_47
    og_47 = gh_g_47
    ob_47 = noop_gr_47
    ot_47 = gb_t_47
    st_47 = 5
    dv_47 = gr_n_47
    act_47 = False
    ag_47 = True
    ab_47 = False
    at_47 = True
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def gg_t_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    plant(TREE)
    v_47 = gr_n_47
    og_47 = gh_g_47
    ob_47 = gt_b_47
    ot_47 = noop_gr_47
    st_47 = 6
    dv_47 = gr_n_47
    act_47 = False
    ag_47 = True
    ab_47 = True
    at_47 = False
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def gh_g_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    harvest()
    v_47 = gr_n_47
    og_47 = noop_gr_47
    ob_47 = gg_b_47
    ot_47 = gg_t_47
    st_47 = 0
    dv_47 = gr_n_47
    act_47 = False
    ag_47 = False
    ab_47 = True
    at_47 = True
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def gb_t_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    harvest()
    plant(TREE)
    v_47 = gr_n_47
    og_47 = gh_g_47
    ob_47 = gt_b_47
    ot_47 = noop_gr_47
    st_47 = 6
    dv_47 = gr_n_47
    act_47 = False
    ag_47 = True
    ab_47 = True
    at_47 = False
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def gt_b_47():
    global v_47
    global og_47
    global ob_47
    global ot_47
    global rg_47
    global rb_47
    global rt_47
    global st_47
    global w_47
    global act_47
    global dv_47
    global ag_47
    global ab_47
    global at_47
    harvest()
    plant(BUSH)
    v_47 = gr_n_47
    og_47 = gh_g_47
    ob_47 = noop_gr_47
    ot_47 = gb_t_47
    st_47 = 5
    dv_47 = gr_n_47
    act_47 = False
    ag_47 = True
    ab_47 = False
    at_47 = True
    rg_47 = False
    rb_47 = False
    rt_47 = False
    w_47 = None

def vt_47():
    global st_47
    global w_47
    global rg_47
    global rb_47
    global rt_47
    global act_47
    global ag_47
    global ab_47
    global at_47
    c = w_47
    if c:
        w_47 = None
        rg_47 = False
        rb_47 = False
        rt_47 = False
    ns = _vt_body(st_47, c)
    if ns < 0:
        return True
    st_47 = ns
    if ns == 1:
        act_47 = True
        ag_47 = True
        ab_47 = True
        at_47 = True
    else:
        act_47 = False
        if ns == 0 or ns == 2:
            ag_47 = False
            ab_47 = True
            at_47 = True
        elif ns == 3 or ns == 5:
            ag_47 = True
            ab_47 = False
            at_47 = True
        elif ns == 4 or ns == 6:
            ag_47 = True
            ab_47 = True
            at_47 = False
        else:
            ag_47 = True
            ab_47 = True
            at_47 = True
    return False

def g_n_48():
    _harv()
    _pc()

def g_g_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    _harv()
    plant(GRASS)
    v_48 = sg_n_48
    og_48 = noop_sg_48
    ob_48 = sg_b_48
    ot_48 = sg_t_48
    st_48 = 2
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def g_b_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    _harv()
    plant(BUSH)
    v_48 = sh_n_48
    og_48 = sh_g_48
    ob_48 = noop_sh_48
    ot_48 = sb_t_48
    st_48 = 3
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def g_t_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    _harv()
    plant(TREE)
    v_48 = sh_n_48
    og_48 = sh_g_48
    ob_48 = st_b_48
    ot_48 = noop_sh_48
    st_48 = 4
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def sg_n_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global st_48
    _pc()
    v_48 = g_n_48
    og_48 = g_g_48
    ob_48 = g_b_48
    ot_48 = g_t_48
    st_48 = 1

def noop_sg_48():
    global v_48
    global rg_48
    global rb_48
    global rt_48
    global w_48
    v_48 = sg_n_48
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def sg_b_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    plant(BUSH)
    v_48 = sh_n_48
    og_48 = sh_g_48
    ob_48 = noop_sh_48
    ot_48 = sb_t_48
    st_48 = 3
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def sg_t_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    plant(TREE)
    v_48 = sh_n_48
    og_48 = sh_g_48
    ob_48 = st_b_48
    ot_48 = noop_sh_48
    st_48 = 4
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def sh_n_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global st_48
    harvest()
    _pc()
    v_48 = g_n_48
    og_48 = g_g_48
    ob_48 = g_b_48
    ot_48 = g_t_48
    st_48 = 1

def sh_g_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    till()
    v_48 = gr_n_48
    og_48 = noop_gr_48
    ob_48 = gg_b_48
    ot_48 = gg_t_48
    st_48 = 0
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def noop_sh_48():
    global v_48
    global rg_48
    global rb_48
    global rt_48
    global w_48
    v_48 = sh_n_48
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def sb_t_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    harvest()
    plant(TREE)
    v_48 = sh_n_48
    og_48 = sh_g_48
    ob_48 = st_b_48
    ot_48 = noop_sh_48
    st_48 = 4
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def st_b_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    harvest()
    plant(BUSH)
    v_48 = sh_n_48
    og_48 = sh_g_48
    ob_48 = noop_sh_48
    ot_48 = sb_t_48
    st_48 = 3
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def gr_n_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global st_48
    till()
    _pc()
    v_48 = g_n_48
    og_48 = g_g_48
    ob_48 = g_b_48
    ot_48 = g_t_48
    st_48 = 1

def noop_gr_48():
    global v_48
    global rg_48
    global rb_48
    global rt_48
    global w_48
    v_48 = gr_n_48
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def gg_b_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    plant(BUSH)
    v_48 = gr_n_48
    og_48 = gh_g_48
    ob_48 = noop_gr_48
    ot_48 = gb_t_48
    st_48 = 5
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def gg_t_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    plant(TREE)
    v_48 = gr_n_48
    og_48 = gh_g_48
    ob_48 = gt_b_48
    ot_48 = noop_gr_48
    st_48 = 6
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def gh_g_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    harvest()
    v_48 = gr_n_48
    og_48 = noop_gr_48
    ob_48 = gg_b_48
    ot_48 = gg_t_48
    st_48 = 0
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def gb_t_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    harvest()
    plant(TREE)
    v_48 = gr_n_48
    og_48 = gh_g_48
    ob_48 = gt_b_48
    ot_48 = noop_gr_48
    st_48 = 6
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def gt_b_48():
    global v_48
    global og_48
    global ob_48
    global ot_48
    global rg_48
    global rb_48
    global rt_48
    global st_48
    global w_48
    harvest()
    plant(BUSH)
    v_48 = gr_n_48
    og_48 = gh_g_48
    ob_48 = noop_gr_48
    ot_48 = gb_t_48
    st_48 = 5
    rg_48 = False
    rb_48 = False
    rt_48 = False
    w_48 = None

def vt_48():
    global st_48
    global w_48
    global rg_48
    global rb_48
    global rt_48
    c = w_48
    if c:
        w_48 = None
        rg_48 = False
        rb_48 = False
        rt_48 = False
    ns = _vt_body(st_48, c)
    if ns < 0:
        return True
    st_48 = ns
    return False

def g_n_49():
    _harv()
    _pc()

def g_g_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    _harv()
    plant(GRASS)
    v_49 = sg_n_49
    og_49 = noop_sg_49
    ob_49 = sg_b_49
    ot_49 = sg_t_49
    st_49 = 2
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def g_b_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    _harv()
    plant(BUSH)
    v_49 = sh_n_49
    og_49 = sh_g_49
    ob_49 = noop_sh_49
    ot_49 = sb_t_49
    st_49 = 3
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def g_t_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    _harv()
    plant(TREE)
    v_49 = sh_n_49
    og_49 = sh_g_49
    ob_49 = st_b_49
    ot_49 = noop_sh_49
    st_49 = 4
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def sg_n_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global st_49
    _pc()
    v_49 = g_n_49
    og_49 = g_g_49
    ob_49 = g_b_49
    ot_49 = g_t_49
    st_49 = 1

def noop_sg_49():
    global v_49
    global rg_49
    global rb_49
    global rt_49
    global w_49
    v_49 = sg_n_49
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def sg_b_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    plant(BUSH)
    v_49 = sh_n_49
    og_49 = sh_g_49
    ob_49 = noop_sh_49
    ot_49 = sb_t_49
    st_49 = 3
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def sg_t_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    plant(TREE)
    v_49 = sh_n_49
    og_49 = sh_g_49
    ob_49 = st_b_49
    ot_49 = noop_sh_49
    st_49 = 4
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def sh_n_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global st_49
    harvest()
    _pc()
    v_49 = g_n_49
    og_49 = g_g_49
    ob_49 = g_b_49
    ot_49 = g_t_49
    st_49 = 1

def sh_g_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    till()
    v_49 = gr_n_49
    og_49 = noop_gr_49
    ob_49 = gg_b_49
    ot_49 = gg_t_49
    st_49 = 0
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def noop_sh_49():
    global v_49
    global rg_49
    global rb_49
    global rt_49
    global w_49
    v_49 = sh_n_49
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def sb_t_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    harvest()
    plant(TREE)
    v_49 = sh_n_49
    og_49 = sh_g_49
    ob_49 = st_b_49
    ot_49 = noop_sh_49
    st_49 = 4
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def st_b_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    harvest()
    plant(BUSH)
    v_49 = sh_n_49
    og_49 = sh_g_49
    ob_49 = noop_sh_49
    ot_49 = sb_t_49
    st_49 = 3
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def gr_n_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global st_49
    till()
    _pc()
    v_49 = g_n_49
    og_49 = g_g_49
    ob_49 = g_b_49
    ot_49 = g_t_49
    st_49 = 1

def noop_gr_49():
    global v_49
    global rg_49
    global rb_49
    global rt_49
    global w_49
    v_49 = gr_n_49
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def gg_b_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    plant(BUSH)
    v_49 = gr_n_49
    og_49 = gh_g_49
    ob_49 = noop_gr_49
    ot_49 = gb_t_49
    st_49 = 5
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def gg_t_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    plant(TREE)
    v_49 = gr_n_49
    og_49 = gh_g_49
    ob_49 = gt_b_49
    ot_49 = noop_gr_49
    st_49 = 6
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def gh_g_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    harvest()
    v_49 = gr_n_49
    og_49 = noop_gr_49
    ob_49 = gg_b_49
    ot_49 = gg_t_49
    st_49 = 0
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def gb_t_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    harvest()
    plant(TREE)
    v_49 = gr_n_49
    og_49 = gh_g_49
    ob_49 = gt_b_49
    ot_49 = noop_gr_49
    st_49 = 6
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def gt_b_49():
    global v_49
    global og_49
    global ob_49
    global ot_49
    global rg_49
    global rb_49
    global rt_49
    global st_49
    global w_49
    harvest()
    plant(BUSH)
    v_49 = gr_n_49
    og_49 = gh_g_49
    ob_49 = noop_gr_49
    ot_49 = gb_t_49
    st_49 = 5
    rg_49 = False
    rb_49 = False
    rt_49 = False
    w_49 = None

def vt_49():
    global st_49
    global w_49
    global rg_49
    global rb_49
    global rt_49
    c = w_49
    if c:
        w_49 = None
        rg_49 = False
        rb_49 = False
        rt_49 = False
    ns = _vt_body(st_49, c)
    if ns < 0:
        return True
    st_49 = ns
    return False

def g_n_50():
    _harv()
    _pc()

def g_g_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    _harv()
    plant(GRASS)
    v_50 = sg_n_50
    og_50 = noop_sg_50
    ob_50 = sg_b_50
    ot_50 = sg_t_50
    st_50 = 2
    dv_50 = sg_n_50
    act_50 = False
    ag_50 = False
    ab_50 = True
    at_50 = True
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def g_b_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    _harv()
    plant(BUSH)
    v_50 = sh_n_50
    og_50 = sh_g_50
    ob_50 = noop_sh_50
    ot_50 = sb_t_50
    st_50 = 3
    dv_50 = sh_n_50
    act_50 = False
    ag_50 = True
    ab_50 = False
    at_50 = True
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def g_t_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    _harv()
    plant(TREE)
    v_50 = sh_n_50
    og_50 = sh_g_50
    ob_50 = st_b_50
    ot_50 = noop_sh_50
    st_50 = 4
    dv_50 = sh_n_50
    act_50 = False
    ag_50 = True
    ab_50 = True
    at_50 = False
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def sg_n_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global st_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    _pc()
    v_50 = g_n_50
    og_50 = g_g_50
    ob_50 = g_b_50
    ot_50 = g_t_50
    st_50 = 1
    dv_50 = g_n_50
    act_50 = True
    ag_50 = True
    ab_50 = True
    at_50 = True

def noop_sg_50():
    global v_50
    global rg_50
    global rb_50
    global rt_50
    global w_50
    v_50 = sg_n_50
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def sg_b_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    plant(BUSH)
    v_50 = sh_n_50
    og_50 = sh_g_50
    ob_50 = noop_sh_50
    ot_50 = sb_t_50
    st_50 = 3
    dv_50 = sh_n_50
    act_50 = False
    ag_50 = True
    ab_50 = False
    at_50 = True
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def sg_t_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    plant(TREE)
    v_50 = sh_n_50
    og_50 = sh_g_50
    ob_50 = st_b_50
    ot_50 = noop_sh_50
    st_50 = 4
    dv_50 = sh_n_50
    act_50 = False
    ag_50 = True
    ab_50 = True
    at_50 = False
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def sh_n_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global st_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    harvest()
    _pc()
    v_50 = g_n_50
    og_50 = g_g_50
    ob_50 = g_b_50
    ot_50 = g_t_50
    st_50 = 1
    dv_50 = g_n_50
    act_50 = True
    ag_50 = True
    ab_50 = True
    at_50 = True

def sh_g_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    till()
    v_50 = gr_n_50
    og_50 = noop_gr_50
    ob_50 = gg_b_50
    ot_50 = gg_t_50
    st_50 = 0
    dv_50 = gr_n_50
    act_50 = False
    ag_50 = False
    ab_50 = True
    at_50 = True
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def noop_sh_50():
    global v_50
    global rg_50
    global rb_50
    global rt_50
    global w_50
    v_50 = sh_n_50
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def sb_t_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    harvest()
    plant(TREE)
    v_50 = sh_n_50
    og_50 = sh_g_50
    ob_50 = st_b_50
    ot_50 = noop_sh_50
    st_50 = 4
    dv_50 = sh_n_50
    act_50 = False
    ag_50 = True
    ab_50 = True
    at_50 = False
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def st_b_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    harvest()
    plant(BUSH)
    v_50 = sh_n_50
    og_50 = sh_g_50
    ob_50 = noop_sh_50
    ot_50 = sb_t_50
    st_50 = 3
    dv_50 = sh_n_50
    act_50 = False
    ag_50 = True
    ab_50 = False
    at_50 = True
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def gr_n_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global st_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    till()
    _pc()
    v_50 = g_n_50
    og_50 = g_g_50
    ob_50 = g_b_50
    ot_50 = g_t_50
    st_50 = 1
    dv_50 = g_n_50
    act_50 = True
    ag_50 = True
    ab_50 = True
    at_50 = True

def noop_gr_50():
    global v_50
    global rg_50
    global rb_50
    global rt_50
    global w_50
    v_50 = gr_n_50
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def gg_b_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    plant(BUSH)
    v_50 = gr_n_50
    og_50 = gh_g_50
    ob_50 = noop_gr_50
    ot_50 = gb_t_50
    st_50 = 5
    dv_50 = gr_n_50
    act_50 = False
    ag_50 = True
    ab_50 = False
    at_50 = True
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def gg_t_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    plant(TREE)
    v_50 = gr_n_50
    og_50 = gh_g_50
    ob_50 = gt_b_50
    ot_50 = noop_gr_50
    st_50 = 6
    dv_50 = gr_n_50
    act_50 = False
    ag_50 = True
    ab_50 = True
    at_50 = False
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def gh_g_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    harvest()
    v_50 = gr_n_50
    og_50 = noop_gr_50
    ob_50 = gg_b_50
    ot_50 = gg_t_50
    st_50 = 0
    dv_50 = gr_n_50
    act_50 = False
    ag_50 = False
    ab_50 = True
    at_50 = True
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def gb_t_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    harvest()
    plant(TREE)
    v_50 = gr_n_50
    og_50 = gh_g_50
    ob_50 = gt_b_50
    ot_50 = noop_gr_50
    st_50 = 6
    dv_50 = gr_n_50
    act_50 = False
    ag_50 = True
    ab_50 = True
    at_50 = False
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def gt_b_50():
    global v_50
    global og_50
    global ob_50
    global ot_50
    global rg_50
    global rb_50
    global rt_50
    global st_50
    global w_50
    global act_50
    global dv_50
    global ag_50
    global ab_50
    global at_50
    harvest()
    plant(BUSH)
    v_50 = gr_n_50
    og_50 = gh_g_50
    ob_50 = noop_gr_50
    ot_50 = gb_t_50
    st_50 = 5
    dv_50 = gr_n_50
    act_50 = False
    ag_50 = True
    ab_50 = False
    at_50 = True
    rg_50 = False
    rb_50 = False
    rt_50 = False
    w_50 = None

def vt_50():
    global st_50
    global w_50
    global rg_50
    global rb_50
    global rt_50
    global act_50
    global ag_50
    global ab_50
    global at_50
    c = w_50
    if c:
        w_50 = None
        rg_50 = False
        rb_50 = False
        rt_50 = False
    ns = _vt_body(st_50, c)
    if ns < 0:
        return True
    st_50 = ns
    if ns == 1:
        act_50 = True
        ag_50 = True
        ab_50 = True
        at_50 = True
    else:
        act_50 = False
        if ns == 0 or ns == 2:
            ag_50 = False
            ab_50 = True
            at_50 = True
        elif ns == 3 or ns == 5:
            ag_50 = True
            ab_50 = False
            at_50 = True
        elif ns == 4 or ns == 6:
            ag_50 = True
            ab_50 = True
            at_50 = False
        else:
            ag_50 = True
            ab_50 = True
            at_50 = True
    return False

def g_n_51():
    _harv()
    _pc()

def g_g_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    _harv()
    plant(GRASS)
    v_51 = sg_n_51
    og_51 = noop_sg_51
    ob_51 = sg_b_51
    ot_51 = sg_t_51
    st_51 = 2
    dv_51 = sg_n_51
    act_51 = False
    ag_51 = False
    ab_51 = True
    at_51 = True
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def g_b_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    _harv()
    plant(BUSH)
    v_51 = sh_n_51
    og_51 = sh_g_51
    ob_51 = noop_sh_51
    ot_51 = sb_t_51
    st_51 = 3
    dv_51 = sh_n_51
    act_51 = False
    ag_51 = True
    ab_51 = False
    at_51 = True
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def g_t_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    _harv()
    plant(TREE)
    v_51 = sh_n_51
    og_51 = sh_g_51
    ob_51 = st_b_51
    ot_51 = noop_sh_51
    st_51 = 4
    dv_51 = sh_n_51
    act_51 = False
    ag_51 = True
    ab_51 = True
    at_51 = False
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def sg_n_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global st_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    _pc()
    v_51 = g_n_51
    og_51 = g_g_51
    ob_51 = g_b_51
    ot_51 = g_t_51
    st_51 = 1
    dv_51 = g_n_51
    act_51 = True
    ag_51 = True
    ab_51 = True
    at_51 = True

def noop_sg_51():
    global v_51
    global rg_51
    global rb_51
    global rt_51
    global w_51
    v_51 = sg_n_51
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def sg_b_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    plant(BUSH)
    v_51 = sh_n_51
    og_51 = sh_g_51
    ob_51 = noop_sh_51
    ot_51 = sb_t_51
    st_51 = 3
    dv_51 = sh_n_51
    act_51 = False
    ag_51 = True
    ab_51 = False
    at_51 = True
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def sg_t_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    plant(TREE)
    v_51 = sh_n_51
    og_51 = sh_g_51
    ob_51 = st_b_51
    ot_51 = noop_sh_51
    st_51 = 4
    dv_51 = sh_n_51
    act_51 = False
    ag_51 = True
    ab_51 = True
    at_51 = False
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def sh_n_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global st_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    harvest()
    _pc()
    v_51 = g_n_51
    og_51 = g_g_51
    ob_51 = g_b_51
    ot_51 = g_t_51
    st_51 = 1
    dv_51 = g_n_51
    act_51 = True
    ag_51 = True
    ab_51 = True
    at_51 = True

def sh_g_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    till()
    v_51 = gr_n_51
    og_51 = noop_gr_51
    ob_51 = gg_b_51
    ot_51 = gg_t_51
    st_51 = 0
    dv_51 = gr_n_51
    act_51 = False
    ag_51 = False
    ab_51 = True
    at_51 = True
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def noop_sh_51():
    global v_51
    global rg_51
    global rb_51
    global rt_51
    global w_51
    v_51 = sh_n_51
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def sb_t_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    harvest()
    plant(TREE)
    v_51 = sh_n_51
    og_51 = sh_g_51
    ob_51 = st_b_51
    ot_51 = noop_sh_51
    st_51 = 4
    dv_51 = sh_n_51
    act_51 = False
    ag_51 = True
    ab_51 = True
    at_51 = False
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def st_b_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    harvest()
    plant(BUSH)
    v_51 = sh_n_51
    og_51 = sh_g_51
    ob_51 = noop_sh_51
    ot_51 = sb_t_51
    st_51 = 3
    dv_51 = sh_n_51
    act_51 = False
    ag_51 = True
    ab_51 = False
    at_51 = True
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def gr_n_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global st_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    till()
    _pc()
    v_51 = g_n_51
    og_51 = g_g_51
    ob_51 = g_b_51
    ot_51 = g_t_51
    st_51 = 1
    dv_51 = g_n_51
    act_51 = True
    ag_51 = True
    ab_51 = True
    at_51 = True

def noop_gr_51():
    global v_51
    global rg_51
    global rb_51
    global rt_51
    global w_51
    v_51 = gr_n_51
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def gg_b_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    plant(BUSH)
    v_51 = gr_n_51
    og_51 = gh_g_51
    ob_51 = noop_gr_51
    ot_51 = gb_t_51
    st_51 = 5
    dv_51 = gr_n_51
    act_51 = False
    ag_51 = True
    ab_51 = False
    at_51 = True
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def gg_t_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    plant(TREE)
    v_51 = gr_n_51
    og_51 = gh_g_51
    ob_51 = gt_b_51
    ot_51 = noop_gr_51
    st_51 = 6
    dv_51 = gr_n_51
    act_51 = False
    ag_51 = True
    ab_51 = True
    at_51 = False
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def gh_g_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    harvest()
    v_51 = gr_n_51
    og_51 = noop_gr_51
    ob_51 = gg_b_51
    ot_51 = gg_t_51
    st_51 = 0
    dv_51 = gr_n_51
    act_51 = False
    ag_51 = False
    ab_51 = True
    at_51 = True
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def gb_t_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    harvest()
    plant(TREE)
    v_51 = gr_n_51
    og_51 = gh_g_51
    ob_51 = gt_b_51
    ot_51 = noop_gr_51
    st_51 = 6
    dv_51 = gr_n_51
    act_51 = False
    ag_51 = True
    ab_51 = True
    at_51 = False
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def gt_b_51():
    global v_51
    global og_51
    global ob_51
    global ot_51
    global rg_51
    global rb_51
    global rt_51
    global st_51
    global w_51
    global act_51
    global dv_51
    global ag_51
    global ab_51
    global at_51
    harvest()
    plant(BUSH)
    v_51 = gr_n_51
    og_51 = gh_g_51
    ob_51 = noop_gr_51
    ot_51 = gb_t_51
    st_51 = 5
    dv_51 = gr_n_51
    act_51 = False
    ag_51 = True
    ab_51 = False
    at_51 = True
    rg_51 = False
    rb_51 = False
    rt_51 = False
    w_51 = None

def vt_51():
    global st_51
    global w_51
    global rg_51
    global rb_51
    global rt_51
    global act_51
    global ag_51
    global ab_51
    global at_51
    c = w_51
    if c:
        w_51 = None
        rg_51 = False
        rb_51 = False
        rt_51 = False
    ns = _vt_body(st_51, c)
    if ns < 0:
        return True
    st_51 = ns
    if ns == 1:
        act_51 = True
        ag_51 = True
        ab_51 = True
        at_51 = True
    else:
        act_51 = False
        if ns == 0 or ns == 2:
            ag_51 = False
            ab_51 = True
            at_51 = True
        elif ns == 3 or ns == 5:
            ag_51 = True
            ab_51 = False
            at_51 = True
        elif ns == 4 or ns == 6:
            ag_51 = True
            ab_51 = True
            at_51 = False
        else:
            ag_51 = True
            ab_51 = True
            at_51 = True
    return False

def g_n_52():
    _harv()
    _pc()

def g_g_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    _harv()
    plant(GRASS)
    v_52 = sg_n_52
    og_52 = noop_sg_52
    ob_52 = sg_b_52
    ot_52 = sg_t_52
    st_52 = 2
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def g_b_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    _harv()
    plant(BUSH)
    v_52 = sh_n_52
    og_52 = sh_g_52
    ob_52 = noop_sh_52
    ot_52 = sb_t_52
    st_52 = 3
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def g_t_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    _harv()
    plant(TREE)
    v_52 = sh_n_52
    og_52 = sh_g_52
    ob_52 = st_b_52
    ot_52 = noop_sh_52
    st_52 = 4
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def sg_n_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global st_52
    _pc()
    v_52 = g_n_52
    og_52 = g_g_52
    ob_52 = g_b_52
    ot_52 = g_t_52
    st_52 = 1

def noop_sg_52():
    global v_52
    global rg_52
    global rb_52
    global rt_52
    global w_52
    v_52 = sg_n_52
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def sg_b_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    plant(BUSH)
    v_52 = sh_n_52
    og_52 = sh_g_52
    ob_52 = noop_sh_52
    ot_52 = sb_t_52
    st_52 = 3
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def sg_t_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    plant(TREE)
    v_52 = sh_n_52
    og_52 = sh_g_52
    ob_52 = st_b_52
    ot_52 = noop_sh_52
    st_52 = 4
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def sh_n_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global st_52
    harvest()
    _pc()
    v_52 = g_n_52
    og_52 = g_g_52
    ob_52 = g_b_52
    ot_52 = g_t_52
    st_52 = 1

def sh_g_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    till()
    v_52 = gr_n_52
    og_52 = noop_gr_52
    ob_52 = gg_b_52
    ot_52 = gg_t_52
    st_52 = 0
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def noop_sh_52():
    global v_52
    global rg_52
    global rb_52
    global rt_52
    global w_52
    v_52 = sh_n_52
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def sb_t_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    harvest()
    plant(TREE)
    v_52 = sh_n_52
    og_52 = sh_g_52
    ob_52 = st_b_52
    ot_52 = noop_sh_52
    st_52 = 4
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def st_b_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    harvest()
    plant(BUSH)
    v_52 = sh_n_52
    og_52 = sh_g_52
    ob_52 = noop_sh_52
    ot_52 = sb_t_52
    st_52 = 3
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def gr_n_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global st_52
    till()
    _pc()
    v_52 = g_n_52
    og_52 = g_g_52
    ob_52 = g_b_52
    ot_52 = g_t_52
    st_52 = 1

def noop_gr_52():
    global v_52
    global rg_52
    global rb_52
    global rt_52
    global w_52
    v_52 = gr_n_52
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def gg_b_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    plant(BUSH)
    v_52 = gr_n_52
    og_52 = gh_g_52
    ob_52 = noop_gr_52
    ot_52 = gb_t_52
    st_52 = 5
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def gg_t_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    plant(TREE)
    v_52 = gr_n_52
    og_52 = gh_g_52
    ob_52 = gt_b_52
    ot_52 = noop_gr_52
    st_52 = 6
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def gh_g_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    harvest()
    v_52 = gr_n_52
    og_52 = noop_gr_52
    ob_52 = gg_b_52
    ot_52 = gg_t_52
    st_52 = 0
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def gb_t_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    harvest()
    plant(TREE)
    v_52 = gr_n_52
    og_52 = gh_g_52
    ob_52 = gt_b_52
    ot_52 = noop_gr_52
    st_52 = 6
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def gt_b_52():
    global v_52
    global og_52
    global ob_52
    global ot_52
    global rg_52
    global rb_52
    global rt_52
    global st_52
    global w_52
    harvest()
    plant(BUSH)
    v_52 = gr_n_52
    og_52 = gh_g_52
    ob_52 = noop_gr_52
    ot_52 = gb_t_52
    st_52 = 5
    rg_52 = False
    rb_52 = False
    rt_52 = False
    w_52 = None

def vt_52():
    global st_52
    global w_52
    global rg_52
    global rb_52
    global rt_52
    c = w_52
    if c:
        w_52 = None
        rg_52 = False
        rb_52 = False
        rt_52 = False
    ns = _vt_body(st_52, c)
    if ns < 0:
        return True
    st_52 = ns
    return False

def g_n_53():
    _harv()
    _pc()

def g_g_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    _harv()
    plant(GRASS)
    v_53 = sg_n_53
    og_53 = noop_sg_53
    ob_53 = sg_b_53
    ot_53 = sg_t_53
    st_53 = 2
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def g_b_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    _harv()
    plant(BUSH)
    v_53 = sh_n_53
    og_53 = sh_g_53
    ob_53 = noop_sh_53
    ot_53 = sb_t_53
    st_53 = 3
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def g_t_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    _harv()
    plant(TREE)
    v_53 = sh_n_53
    og_53 = sh_g_53
    ob_53 = st_b_53
    ot_53 = noop_sh_53
    st_53 = 4
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def sg_n_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global st_53
    _pc()
    v_53 = g_n_53
    og_53 = g_g_53
    ob_53 = g_b_53
    ot_53 = g_t_53
    st_53 = 1

def noop_sg_53():
    global v_53
    global rg_53
    global rb_53
    global rt_53
    global w_53
    v_53 = sg_n_53
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def sg_b_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    plant(BUSH)
    v_53 = sh_n_53
    og_53 = sh_g_53
    ob_53 = noop_sh_53
    ot_53 = sb_t_53
    st_53 = 3
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def sg_t_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    plant(TREE)
    v_53 = sh_n_53
    og_53 = sh_g_53
    ob_53 = st_b_53
    ot_53 = noop_sh_53
    st_53 = 4
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def sh_n_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global st_53
    harvest()
    _pc()
    v_53 = g_n_53
    og_53 = g_g_53
    ob_53 = g_b_53
    ot_53 = g_t_53
    st_53 = 1

def sh_g_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    till()
    v_53 = gr_n_53
    og_53 = noop_gr_53
    ob_53 = gg_b_53
    ot_53 = gg_t_53
    st_53 = 0
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def noop_sh_53():
    global v_53
    global rg_53
    global rb_53
    global rt_53
    global w_53
    v_53 = sh_n_53
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def sb_t_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    harvest()
    plant(TREE)
    v_53 = sh_n_53
    og_53 = sh_g_53
    ob_53 = st_b_53
    ot_53 = noop_sh_53
    st_53 = 4
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def st_b_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    harvest()
    plant(BUSH)
    v_53 = sh_n_53
    og_53 = sh_g_53
    ob_53 = noop_sh_53
    ot_53 = sb_t_53
    st_53 = 3
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def gr_n_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global st_53
    till()
    _pc()
    v_53 = g_n_53
    og_53 = g_g_53
    ob_53 = g_b_53
    ot_53 = g_t_53
    st_53 = 1

def noop_gr_53():
    global v_53
    global rg_53
    global rb_53
    global rt_53
    global w_53
    v_53 = gr_n_53
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def gg_b_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    plant(BUSH)
    v_53 = gr_n_53
    og_53 = gh_g_53
    ob_53 = noop_gr_53
    ot_53 = gb_t_53
    st_53 = 5
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def gg_t_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    plant(TREE)
    v_53 = gr_n_53
    og_53 = gh_g_53
    ob_53 = gt_b_53
    ot_53 = noop_gr_53
    st_53 = 6
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def gh_g_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    harvest()
    v_53 = gr_n_53
    og_53 = noop_gr_53
    ob_53 = gg_b_53
    ot_53 = gg_t_53
    st_53 = 0
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def gb_t_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    harvest()
    plant(TREE)
    v_53 = gr_n_53
    og_53 = gh_g_53
    ob_53 = gt_b_53
    ot_53 = noop_gr_53
    st_53 = 6
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def gt_b_53():
    global v_53
    global og_53
    global ob_53
    global ot_53
    global rg_53
    global rb_53
    global rt_53
    global st_53
    global w_53
    harvest()
    plant(BUSH)
    v_53 = gr_n_53
    og_53 = gh_g_53
    ob_53 = noop_gr_53
    ot_53 = gb_t_53
    st_53 = 5
    rg_53 = False
    rb_53 = False
    rt_53 = False
    w_53 = None

def vt_53():
    global st_53
    global w_53
    global rg_53
    global rb_53
    global rt_53
    c = w_53
    if c:
        w_53 = None
        rg_53 = False
        rb_53 = False
        rt_53 = False
    ns = _vt_body(st_53, c)
    if ns < 0:
        return True
    st_53 = ns
    return False

def g_n_54():
    _harv()
    _pc()

def g_g_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    _harv()
    plant(GRASS)
    v_54 = sg_n_54
    og_54 = noop_sg_54
    ob_54 = sg_b_54
    ot_54 = sg_t_54
    st_54 = 2
    dv_54 = sg_n_54
    act_54 = False
    ag_54 = False
    ab_54 = True
    at_54 = True
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def g_b_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    _harv()
    plant(BUSH)
    v_54 = sh_n_54
    og_54 = sh_g_54
    ob_54 = noop_sh_54
    ot_54 = sb_t_54
    st_54 = 3
    dv_54 = sh_n_54
    act_54 = False
    ag_54 = True
    ab_54 = False
    at_54 = True
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def g_t_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    _harv()
    plant(TREE)
    v_54 = sh_n_54
    og_54 = sh_g_54
    ob_54 = st_b_54
    ot_54 = noop_sh_54
    st_54 = 4
    dv_54 = sh_n_54
    act_54 = False
    ag_54 = True
    ab_54 = True
    at_54 = False
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def sg_n_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global st_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    _pc()
    v_54 = g_n_54
    og_54 = g_g_54
    ob_54 = g_b_54
    ot_54 = g_t_54
    st_54 = 1
    dv_54 = g_n_54
    act_54 = True
    ag_54 = True
    ab_54 = True
    at_54 = True

def noop_sg_54():
    global v_54
    global rg_54
    global rb_54
    global rt_54
    global w_54
    v_54 = sg_n_54
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def sg_b_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    plant(BUSH)
    v_54 = sh_n_54
    og_54 = sh_g_54
    ob_54 = noop_sh_54
    ot_54 = sb_t_54
    st_54 = 3
    dv_54 = sh_n_54
    act_54 = False
    ag_54 = True
    ab_54 = False
    at_54 = True
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def sg_t_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    plant(TREE)
    v_54 = sh_n_54
    og_54 = sh_g_54
    ob_54 = st_b_54
    ot_54 = noop_sh_54
    st_54 = 4
    dv_54 = sh_n_54
    act_54 = False
    ag_54 = True
    ab_54 = True
    at_54 = False
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def sh_n_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global st_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    harvest()
    _pc()
    v_54 = g_n_54
    og_54 = g_g_54
    ob_54 = g_b_54
    ot_54 = g_t_54
    st_54 = 1
    dv_54 = g_n_54
    act_54 = True
    ag_54 = True
    ab_54 = True
    at_54 = True

def sh_g_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    till()
    v_54 = gr_n_54
    og_54 = noop_gr_54
    ob_54 = gg_b_54
    ot_54 = gg_t_54
    st_54 = 0
    dv_54 = gr_n_54
    act_54 = False
    ag_54 = False
    ab_54 = True
    at_54 = True
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def noop_sh_54():
    global v_54
    global rg_54
    global rb_54
    global rt_54
    global w_54
    v_54 = sh_n_54
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def sb_t_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    harvest()
    plant(TREE)
    v_54 = sh_n_54
    og_54 = sh_g_54
    ob_54 = st_b_54
    ot_54 = noop_sh_54
    st_54 = 4
    dv_54 = sh_n_54
    act_54 = False
    ag_54 = True
    ab_54 = True
    at_54 = False
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def st_b_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    harvest()
    plant(BUSH)
    v_54 = sh_n_54
    og_54 = sh_g_54
    ob_54 = noop_sh_54
    ot_54 = sb_t_54
    st_54 = 3
    dv_54 = sh_n_54
    act_54 = False
    ag_54 = True
    ab_54 = False
    at_54 = True
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def gr_n_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global st_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    till()
    _pc()
    v_54 = g_n_54
    og_54 = g_g_54
    ob_54 = g_b_54
    ot_54 = g_t_54
    st_54 = 1
    dv_54 = g_n_54
    act_54 = True
    ag_54 = True
    ab_54 = True
    at_54 = True

def noop_gr_54():
    global v_54
    global rg_54
    global rb_54
    global rt_54
    global w_54
    v_54 = gr_n_54
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def gg_b_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    plant(BUSH)
    v_54 = gr_n_54
    og_54 = gh_g_54
    ob_54 = noop_gr_54
    ot_54 = gb_t_54
    st_54 = 5
    dv_54 = gr_n_54
    act_54 = False
    ag_54 = True
    ab_54 = False
    at_54 = True
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def gg_t_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    plant(TREE)
    v_54 = gr_n_54
    og_54 = gh_g_54
    ob_54 = gt_b_54
    ot_54 = noop_gr_54
    st_54 = 6
    dv_54 = gr_n_54
    act_54 = False
    ag_54 = True
    ab_54 = True
    at_54 = False
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def gh_g_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    harvest()
    v_54 = gr_n_54
    og_54 = noop_gr_54
    ob_54 = gg_b_54
    ot_54 = gg_t_54
    st_54 = 0
    dv_54 = gr_n_54
    act_54 = False
    ag_54 = False
    ab_54 = True
    at_54 = True
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def gb_t_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    harvest()
    plant(TREE)
    v_54 = gr_n_54
    og_54 = gh_g_54
    ob_54 = gt_b_54
    ot_54 = noop_gr_54
    st_54 = 6
    dv_54 = gr_n_54
    act_54 = False
    ag_54 = True
    ab_54 = True
    at_54 = False
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def gt_b_54():
    global v_54
    global og_54
    global ob_54
    global ot_54
    global rg_54
    global rb_54
    global rt_54
    global st_54
    global w_54
    global act_54
    global dv_54
    global ag_54
    global ab_54
    global at_54
    harvest()
    plant(BUSH)
    v_54 = gr_n_54
    og_54 = gh_g_54
    ob_54 = noop_gr_54
    ot_54 = gb_t_54
    st_54 = 5
    dv_54 = gr_n_54
    act_54 = False
    ag_54 = True
    ab_54 = False
    at_54 = True
    rg_54 = False
    rb_54 = False
    rt_54 = False
    w_54 = None

def vt_54():
    global st_54
    global w_54
    global rg_54
    global rb_54
    global rt_54
    global act_54
    global ag_54
    global ab_54
    global at_54
    c = w_54
    if c:
        w_54 = None
        rg_54 = False
        rb_54 = False
        rt_54 = False
    ns = _vt_body(st_54, c)
    if ns < 0:
        return True
    st_54 = ns
    if ns == 1:
        act_54 = True
        ag_54 = True
        ab_54 = True
        at_54 = True
    else:
        act_54 = False
        if ns == 0 or ns == 2:
            ag_54 = False
            ab_54 = True
            at_54 = True
        elif ns == 3 or ns == 5:
            ag_54 = True
            ab_54 = False
            at_54 = True
        elif ns == 4 or ns == 6:
            ag_54 = True
            ab_54 = True
            at_54 = False
        else:
            ag_54 = True
            ab_54 = True
            at_54 = True
    return False

def g_n_55():
    _harv()
    _pc()

def g_g_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    _harv()
    plant(GRASS)
    v_55 = sg_n_55
    og_55 = noop_sg_55
    ob_55 = sg_b_55
    ot_55 = sg_t_55
    st_55 = 2
    dv_55 = sg_n_55
    act_55 = False
    ag_55 = False
    ab_55 = True
    at_55 = True
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def g_b_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    _harv()
    plant(BUSH)
    v_55 = sh_n_55
    og_55 = sh_g_55
    ob_55 = noop_sh_55
    ot_55 = sb_t_55
    st_55 = 3
    dv_55 = sh_n_55
    act_55 = False
    ag_55 = True
    ab_55 = False
    at_55 = True
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def g_t_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    _harv()
    plant(TREE)
    v_55 = sh_n_55
    og_55 = sh_g_55
    ob_55 = st_b_55
    ot_55 = noop_sh_55
    st_55 = 4
    dv_55 = sh_n_55
    act_55 = False
    ag_55 = True
    ab_55 = True
    at_55 = False
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def sg_n_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global st_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    _pc()
    v_55 = g_n_55
    og_55 = g_g_55
    ob_55 = g_b_55
    ot_55 = g_t_55
    st_55 = 1
    dv_55 = g_n_55
    act_55 = True
    ag_55 = True
    ab_55 = True
    at_55 = True

def noop_sg_55():
    global v_55
    global rg_55
    global rb_55
    global rt_55
    global w_55
    v_55 = sg_n_55
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def sg_b_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    plant(BUSH)
    v_55 = sh_n_55
    og_55 = sh_g_55
    ob_55 = noop_sh_55
    ot_55 = sb_t_55
    st_55 = 3
    dv_55 = sh_n_55
    act_55 = False
    ag_55 = True
    ab_55 = False
    at_55 = True
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def sg_t_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    plant(TREE)
    v_55 = sh_n_55
    og_55 = sh_g_55
    ob_55 = st_b_55
    ot_55 = noop_sh_55
    st_55 = 4
    dv_55 = sh_n_55
    act_55 = False
    ag_55 = True
    ab_55 = True
    at_55 = False
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def sh_n_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global st_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    harvest()
    _pc()
    v_55 = g_n_55
    og_55 = g_g_55
    ob_55 = g_b_55
    ot_55 = g_t_55
    st_55 = 1
    dv_55 = g_n_55
    act_55 = True
    ag_55 = True
    ab_55 = True
    at_55 = True

def sh_g_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    till()
    v_55 = gr_n_55
    og_55 = noop_gr_55
    ob_55 = gg_b_55
    ot_55 = gg_t_55
    st_55 = 0
    dv_55 = gr_n_55
    act_55 = False
    ag_55 = False
    ab_55 = True
    at_55 = True
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def noop_sh_55():
    global v_55
    global rg_55
    global rb_55
    global rt_55
    global w_55
    v_55 = sh_n_55
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def sb_t_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    harvest()
    plant(TREE)
    v_55 = sh_n_55
    og_55 = sh_g_55
    ob_55 = st_b_55
    ot_55 = noop_sh_55
    st_55 = 4
    dv_55 = sh_n_55
    act_55 = False
    ag_55 = True
    ab_55 = True
    at_55 = False
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def st_b_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    harvest()
    plant(BUSH)
    v_55 = sh_n_55
    og_55 = sh_g_55
    ob_55 = noop_sh_55
    ot_55 = sb_t_55
    st_55 = 3
    dv_55 = sh_n_55
    act_55 = False
    ag_55 = True
    ab_55 = False
    at_55 = True
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def gr_n_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global st_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    till()
    _pc()
    v_55 = g_n_55
    og_55 = g_g_55
    ob_55 = g_b_55
    ot_55 = g_t_55
    st_55 = 1
    dv_55 = g_n_55
    act_55 = True
    ag_55 = True
    ab_55 = True
    at_55 = True

def noop_gr_55():
    global v_55
    global rg_55
    global rb_55
    global rt_55
    global w_55
    v_55 = gr_n_55
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def gg_b_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    plant(BUSH)
    v_55 = gr_n_55
    og_55 = gh_g_55
    ob_55 = noop_gr_55
    ot_55 = gb_t_55
    st_55 = 5
    dv_55 = gr_n_55
    act_55 = False
    ag_55 = True
    ab_55 = False
    at_55 = True
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def gg_t_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    plant(TREE)
    v_55 = gr_n_55
    og_55 = gh_g_55
    ob_55 = gt_b_55
    ot_55 = noop_gr_55
    st_55 = 6
    dv_55 = gr_n_55
    act_55 = False
    ag_55 = True
    ab_55 = True
    at_55 = False
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def gh_g_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    harvest()
    v_55 = gr_n_55
    og_55 = noop_gr_55
    ob_55 = gg_b_55
    ot_55 = gg_t_55
    st_55 = 0
    dv_55 = gr_n_55
    act_55 = False
    ag_55 = False
    ab_55 = True
    at_55 = True
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def gb_t_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    harvest()
    plant(TREE)
    v_55 = gr_n_55
    og_55 = gh_g_55
    ob_55 = gt_b_55
    ot_55 = noop_gr_55
    st_55 = 6
    dv_55 = gr_n_55
    act_55 = False
    ag_55 = True
    ab_55 = True
    at_55 = False
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def gt_b_55():
    global v_55
    global og_55
    global ob_55
    global ot_55
    global rg_55
    global rb_55
    global rt_55
    global st_55
    global w_55
    global act_55
    global dv_55
    global ag_55
    global ab_55
    global at_55
    harvest()
    plant(BUSH)
    v_55 = gr_n_55
    og_55 = gh_g_55
    ob_55 = noop_gr_55
    ot_55 = gb_t_55
    st_55 = 5
    dv_55 = gr_n_55
    act_55 = False
    ag_55 = True
    ab_55 = False
    at_55 = True
    rg_55 = False
    rb_55 = False
    rt_55 = False
    w_55 = None

def vt_55():
    global st_55
    global w_55
    global rg_55
    global rb_55
    global rt_55
    global act_55
    global ag_55
    global ab_55
    global at_55
    c = w_55
    if c:
        w_55 = None
        rg_55 = False
        rb_55 = False
        rt_55 = False
    ns = _vt_body(st_55, c)
    if ns < 0:
        return True
    st_55 = ns
    if ns == 1:
        act_55 = True
        ag_55 = True
        ab_55 = True
        at_55 = True
    else:
        act_55 = False
        if ns == 0 or ns == 2:
            ag_55 = False
            ab_55 = True
            at_55 = True
        elif ns == 3 or ns == 5:
            ag_55 = True
            ab_55 = False
            at_55 = True
        elif ns == 4 or ns == 6:
            ag_55 = True
            ab_55 = True
            at_55 = False
        else:
            ag_55 = True
            ab_55 = True
            at_55 = True
    return False

def g_n_56():
    _harv()
    _pc()

def g_g_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    _harv()
    plant(GRASS)
    v_56 = sg_n_56
    og_56 = noop_sg_56
    ob_56 = sg_b_56
    ot_56 = sg_t_56
    st_56 = 2
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def g_b_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    _harv()
    plant(BUSH)
    v_56 = sh_n_56
    og_56 = sh_g_56
    ob_56 = noop_sh_56
    ot_56 = sb_t_56
    st_56 = 3
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def g_t_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    _harv()
    plant(TREE)
    v_56 = sh_n_56
    og_56 = sh_g_56
    ob_56 = st_b_56
    ot_56 = noop_sh_56
    st_56 = 4
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def sg_n_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global st_56
    _pc()
    v_56 = g_n_56
    og_56 = g_g_56
    ob_56 = g_b_56
    ot_56 = g_t_56
    st_56 = 1

def noop_sg_56():
    global v_56
    global rg_56
    global rb_56
    global rt_56
    global w_56
    v_56 = sg_n_56
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def sg_b_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    plant(BUSH)
    v_56 = sh_n_56
    og_56 = sh_g_56
    ob_56 = noop_sh_56
    ot_56 = sb_t_56
    st_56 = 3
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def sg_t_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    plant(TREE)
    v_56 = sh_n_56
    og_56 = sh_g_56
    ob_56 = st_b_56
    ot_56 = noop_sh_56
    st_56 = 4
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def sh_n_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global st_56
    harvest()
    _pc()
    v_56 = g_n_56
    og_56 = g_g_56
    ob_56 = g_b_56
    ot_56 = g_t_56
    st_56 = 1

def sh_g_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    till()
    v_56 = gr_n_56
    og_56 = noop_gr_56
    ob_56 = gg_b_56
    ot_56 = gg_t_56
    st_56 = 0
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def noop_sh_56():
    global v_56
    global rg_56
    global rb_56
    global rt_56
    global w_56
    v_56 = sh_n_56
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def sb_t_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    harvest()
    plant(TREE)
    v_56 = sh_n_56
    og_56 = sh_g_56
    ob_56 = st_b_56
    ot_56 = noop_sh_56
    st_56 = 4
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def st_b_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    harvest()
    plant(BUSH)
    v_56 = sh_n_56
    og_56 = sh_g_56
    ob_56 = noop_sh_56
    ot_56 = sb_t_56
    st_56 = 3
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def gr_n_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global st_56
    till()
    _pc()
    v_56 = g_n_56
    og_56 = g_g_56
    ob_56 = g_b_56
    ot_56 = g_t_56
    st_56 = 1

def noop_gr_56():
    global v_56
    global rg_56
    global rb_56
    global rt_56
    global w_56
    v_56 = gr_n_56
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def gg_b_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    plant(BUSH)
    v_56 = gr_n_56
    og_56 = gh_g_56
    ob_56 = noop_gr_56
    ot_56 = gb_t_56
    st_56 = 5
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def gg_t_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    plant(TREE)
    v_56 = gr_n_56
    og_56 = gh_g_56
    ob_56 = gt_b_56
    ot_56 = noop_gr_56
    st_56 = 6
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def gh_g_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    harvest()
    v_56 = gr_n_56
    og_56 = noop_gr_56
    ob_56 = gg_b_56
    ot_56 = gg_t_56
    st_56 = 0
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def gb_t_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    harvest()
    plant(TREE)
    v_56 = gr_n_56
    og_56 = gh_g_56
    ob_56 = gt_b_56
    ot_56 = noop_gr_56
    st_56 = 6
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def gt_b_56():
    global v_56
    global og_56
    global ob_56
    global ot_56
    global rg_56
    global rb_56
    global rt_56
    global st_56
    global w_56
    harvest()
    plant(BUSH)
    v_56 = gr_n_56
    og_56 = gh_g_56
    ob_56 = noop_gr_56
    ot_56 = gb_t_56
    st_56 = 5
    rg_56 = False
    rb_56 = False
    rt_56 = False
    w_56 = None

def vt_56():
    global st_56
    global w_56
    global rg_56
    global rb_56
    global rt_56
    c = w_56
    if c:
        w_56 = None
        rg_56 = False
        rb_56 = False
        rt_56 = False
    ns = _vt_body(st_56, c)
    if ns < 0:
        return True
    st_56 = ns
    return False

def g_n_57():
    _harv()
    _pc()

def g_g_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    _harv()
    plant(GRASS)
    v_57 = sg_n_57
    og_57 = noop_sg_57
    ob_57 = sg_b_57
    ot_57 = sg_t_57
    st_57 = 2
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def g_b_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    _harv()
    plant(BUSH)
    v_57 = sh_n_57
    og_57 = sh_g_57
    ob_57 = noop_sh_57
    ot_57 = sb_t_57
    st_57 = 3
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def g_t_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    _harv()
    plant(TREE)
    v_57 = sh_n_57
    og_57 = sh_g_57
    ob_57 = st_b_57
    ot_57 = noop_sh_57
    st_57 = 4
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def sg_n_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global st_57
    _pc()
    v_57 = g_n_57
    og_57 = g_g_57
    ob_57 = g_b_57
    ot_57 = g_t_57
    st_57 = 1

def noop_sg_57():
    global v_57
    global rg_57
    global rb_57
    global rt_57
    global w_57
    v_57 = sg_n_57
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def sg_b_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    plant(BUSH)
    v_57 = sh_n_57
    og_57 = sh_g_57
    ob_57 = noop_sh_57
    ot_57 = sb_t_57
    st_57 = 3
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def sg_t_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    plant(TREE)
    v_57 = sh_n_57
    og_57 = sh_g_57
    ob_57 = st_b_57
    ot_57 = noop_sh_57
    st_57 = 4
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def sh_n_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global st_57
    harvest()
    _pc()
    v_57 = g_n_57
    og_57 = g_g_57
    ob_57 = g_b_57
    ot_57 = g_t_57
    st_57 = 1

def sh_g_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    till()
    v_57 = gr_n_57
    og_57 = noop_gr_57
    ob_57 = gg_b_57
    ot_57 = gg_t_57
    st_57 = 0
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def noop_sh_57():
    global v_57
    global rg_57
    global rb_57
    global rt_57
    global w_57
    v_57 = sh_n_57
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def sb_t_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    harvest()
    plant(TREE)
    v_57 = sh_n_57
    og_57 = sh_g_57
    ob_57 = st_b_57
    ot_57 = noop_sh_57
    st_57 = 4
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def st_b_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    harvest()
    plant(BUSH)
    v_57 = sh_n_57
    og_57 = sh_g_57
    ob_57 = noop_sh_57
    ot_57 = sb_t_57
    st_57 = 3
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def gr_n_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global st_57
    till()
    _pc()
    v_57 = g_n_57
    og_57 = g_g_57
    ob_57 = g_b_57
    ot_57 = g_t_57
    st_57 = 1

def noop_gr_57():
    global v_57
    global rg_57
    global rb_57
    global rt_57
    global w_57
    v_57 = gr_n_57
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def gg_b_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    plant(BUSH)
    v_57 = gr_n_57
    og_57 = gh_g_57
    ob_57 = noop_gr_57
    ot_57 = gb_t_57
    st_57 = 5
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def gg_t_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    plant(TREE)
    v_57 = gr_n_57
    og_57 = gh_g_57
    ob_57 = gt_b_57
    ot_57 = noop_gr_57
    st_57 = 6
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def gh_g_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    harvest()
    v_57 = gr_n_57
    og_57 = noop_gr_57
    ob_57 = gg_b_57
    ot_57 = gg_t_57
    st_57 = 0
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def gb_t_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    harvest()
    plant(TREE)
    v_57 = gr_n_57
    og_57 = gh_g_57
    ob_57 = gt_b_57
    ot_57 = noop_gr_57
    st_57 = 6
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def gt_b_57():
    global v_57
    global og_57
    global ob_57
    global ot_57
    global rg_57
    global rb_57
    global rt_57
    global st_57
    global w_57
    harvest()
    plant(BUSH)
    v_57 = gr_n_57
    og_57 = gh_g_57
    ob_57 = noop_gr_57
    ot_57 = gb_t_57
    st_57 = 5
    rg_57 = False
    rb_57 = False
    rt_57 = False
    w_57 = None

def vt_57():
    global st_57
    global w_57
    global rg_57
    global rb_57
    global rt_57
    c = w_57
    if c:
        w_57 = None
        rg_57 = False
        rb_57 = False
        rt_57 = False
    ns = _vt_body(st_57, c)
    if ns < 0:
        return True
    st_57 = ns
    return False

def g_n_58():
    _harv()
    _pc()

def g_g_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    _harv()
    plant(GRASS)
    v_58 = sg_n_58
    og_58 = noop_sg_58
    ob_58 = sg_b_58
    ot_58 = sg_t_58
    st_58 = 2
    dv_58 = sg_n_58
    act_58 = False
    ag_58 = False
    ab_58 = True
    at_58 = True
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def g_b_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    _harv()
    plant(BUSH)
    v_58 = sh_n_58
    og_58 = sh_g_58
    ob_58 = noop_sh_58
    ot_58 = sb_t_58
    st_58 = 3
    dv_58 = sh_n_58
    act_58 = False
    ag_58 = True
    ab_58 = False
    at_58 = True
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def g_t_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    _harv()
    plant(TREE)
    v_58 = sh_n_58
    og_58 = sh_g_58
    ob_58 = st_b_58
    ot_58 = noop_sh_58
    st_58 = 4
    dv_58 = sh_n_58
    act_58 = False
    ag_58 = True
    ab_58 = True
    at_58 = False
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def sg_n_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global st_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    _pc()
    v_58 = g_n_58
    og_58 = g_g_58
    ob_58 = g_b_58
    ot_58 = g_t_58
    st_58 = 1
    dv_58 = g_n_58
    act_58 = True
    ag_58 = True
    ab_58 = True
    at_58 = True

def noop_sg_58():
    global v_58
    global rg_58
    global rb_58
    global rt_58
    global w_58
    v_58 = sg_n_58
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def sg_b_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    plant(BUSH)
    v_58 = sh_n_58
    og_58 = sh_g_58
    ob_58 = noop_sh_58
    ot_58 = sb_t_58
    st_58 = 3
    dv_58 = sh_n_58
    act_58 = False
    ag_58 = True
    ab_58 = False
    at_58 = True
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def sg_t_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    plant(TREE)
    v_58 = sh_n_58
    og_58 = sh_g_58
    ob_58 = st_b_58
    ot_58 = noop_sh_58
    st_58 = 4
    dv_58 = sh_n_58
    act_58 = False
    ag_58 = True
    ab_58 = True
    at_58 = False
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def sh_n_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global st_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    harvest()
    _pc()
    v_58 = g_n_58
    og_58 = g_g_58
    ob_58 = g_b_58
    ot_58 = g_t_58
    st_58 = 1
    dv_58 = g_n_58
    act_58 = True
    ag_58 = True
    ab_58 = True
    at_58 = True

def sh_g_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    till()
    v_58 = gr_n_58
    og_58 = noop_gr_58
    ob_58 = gg_b_58
    ot_58 = gg_t_58
    st_58 = 0
    dv_58 = gr_n_58
    act_58 = False
    ag_58 = False
    ab_58 = True
    at_58 = True
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def noop_sh_58():
    global v_58
    global rg_58
    global rb_58
    global rt_58
    global w_58
    v_58 = sh_n_58
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def sb_t_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    harvest()
    plant(TREE)
    v_58 = sh_n_58
    og_58 = sh_g_58
    ob_58 = st_b_58
    ot_58 = noop_sh_58
    st_58 = 4
    dv_58 = sh_n_58
    act_58 = False
    ag_58 = True
    ab_58 = True
    at_58 = False
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def st_b_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    harvest()
    plant(BUSH)
    v_58 = sh_n_58
    og_58 = sh_g_58
    ob_58 = noop_sh_58
    ot_58 = sb_t_58
    st_58 = 3
    dv_58 = sh_n_58
    act_58 = False
    ag_58 = True
    ab_58 = False
    at_58 = True
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def gr_n_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global st_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    till()
    _pc()
    v_58 = g_n_58
    og_58 = g_g_58
    ob_58 = g_b_58
    ot_58 = g_t_58
    st_58 = 1
    dv_58 = g_n_58
    act_58 = True
    ag_58 = True
    ab_58 = True
    at_58 = True

def noop_gr_58():
    global v_58
    global rg_58
    global rb_58
    global rt_58
    global w_58
    v_58 = gr_n_58
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def gg_b_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    plant(BUSH)
    v_58 = gr_n_58
    og_58 = gh_g_58
    ob_58 = noop_gr_58
    ot_58 = gb_t_58
    st_58 = 5
    dv_58 = gr_n_58
    act_58 = False
    ag_58 = True
    ab_58 = False
    at_58 = True
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def gg_t_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    plant(TREE)
    v_58 = gr_n_58
    og_58 = gh_g_58
    ob_58 = gt_b_58
    ot_58 = noop_gr_58
    st_58 = 6
    dv_58 = gr_n_58
    act_58 = False
    ag_58 = True
    ab_58 = True
    at_58 = False
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def gh_g_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    harvest()
    v_58 = gr_n_58
    og_58 = noop_gr_58
    ob_58 = gg_b_58
    ot_58 = gg_t_58
    st_58 = 0
    dv_58 = gr_n_58
    act_58 = False
    ag_58 = False
    ab_58 = True
    at_58 = True
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def gb_t_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    harvest()
    plant(TREE)
    v_58 = gr_n_58
    og_58 = gh_g_58
    ob_58 = gt_b_58
    ot_58 = noop_gr_58
    st_58 = 6
    dv_58 = gr_n_58
    act_58 = False
    ag_58 = True
    ab_58 = True
    at_58 = False
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def gt_b_58():
    global v_58
    global og_58
    global ob_58
    global ot_58
    global rg_58
    global rb_58
    global rt_58
    global st_58
    global w_58
    global act_58
    global dv_58
    global ag_58
    global ab_58
    global at_58
    harvest()
    plant(BUSH)
    v_58 = gr_n_58
    og_58 = gh_g_58
    ob_58 = noop_gr_58
    ot_58 = gb_t_58
    st_58 = 5
    dv_58 = gr_n_58
    act_58 = False
    ag_58 = True
    ab_58 = False
    at_58 = True
    rg_58 = False
    rb_58 = False
    rt_58 = False
    w_58 = None

def vt_58():
    global st_58
    global w_58
    global rg_58
    global rb_58
    global rt_58
    global act_58
    global ag_58
    global ab_58
    global at_58
    c = w_58
    if c:
        w_58 = None
        rg_58 = False
        rb_58 = False
        rt_58 = False
    ns = _vt_body(st_58, c)
    if ns < 0:
        return True
    st_58 = ns
    if ns == 1:
        act_58 = True
        ag_58 = True
        ab_58 = True
        at_58 = True
    else:
        act_58 = False
        if ns == 0 or ns == 2:
            ag_58 = False
            ab_58 = True
            at_58 = True
        elif ns == 3 or ns == 5:
            ag_58 = True
            ab_58 = False
            at_58 = True
        elif ns == 4 or ns == 6:
            ag_58 = True
            ab_58 = True
            at_58 = False
        else:
            ag_58 = True
            ab_58 = True
            at_58 = True
    return False

def g_n_59():
    _harv()
    _pc()

def g_g_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    _harv()
    plant(GRASS)
    v_59 = sg_n_59
    og_59 = noop_sg_59
    ob_59 = sg_b_59
    ot_59 = sg_t_59
    st_59 = 2
    dv_59 = sg_n_59
    act_59 = False
    ag_59 = False
    ab_59 = True
    at_59 = True
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def g_b_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    _harv()
    plant(BUSH)
    v_59 = sh_n_59
    og_59 = sh_g_59
    ob_59 = noop_sh_59
    ot_59 = sb_t_59
    st_59 = 3
    dv_59 = sh_n_59
    act_59 = False
    ag_59 = True
    ab_59 = False
    at_59 = True
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def g_t_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    _harv()
    plant(TREE)
    v_59 = sh_n_59
    og_59 = sh_g_59
    ob_59 = st_b_59
    ot_59 = noop_sh_59
    st_59 = 4
    dv_59 = sh_n_59
    act_59 = False
    ag_59 = True
    ab_59 = True
    at_59 = False
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def sg_n_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global st_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    _pc()
    v_59 = g_n_59
    og_59 = g_g_59
    ob_59 = g_b_59
    ot_59 = g_t_59
    st_59 = 1
    dv_59 = g_n_59
    act_59 = True
    ag_59 = True
    ab_59 = True
    at_59 = True

def noop_sg_59():
    global v_59
    global rg_59
    global rb_59
    global rt_59
    global w_59
    v_59 = sg_n_59
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def sg_b_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    plant(BUSH)
    v_59 = sh_n_59
    og_59 = sh_g_59
    ob_59 = noop_sh_59
    ot_59 = sb_t_59
    st_59 = 3
    dv_59 = sh_n_59
    act_59 = False
    ag_59 = True
    ab_59 = False
    at_59 = True
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def sg_t_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    plant(TREE)
    v_59 = sh_n_59
    og_59 = sh_g_59
    ob_59 = st_b_59
    ot_59 = noop_sh_59
    st_59 = 4
    dv_59 = sh_n_59
    act_59 = False
    ag_59 = True
    ab_59 = True
    at_59 = False
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def sh_n_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global st_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    harvest()
    _pc()
    v_59 = g_n_59
    og_59 = g_g_59
    ob_59 = g_b_59
    ot_59 = g_t_59
    st_59 = 1
    dv_59 = g_n_59
    act_59 = True
    ag_59 = True
    ab_59 = True
    at_59 = True

def sh_g_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    till()
    v_59 = gr_n_59
    og_59 = noop_gr_59
    ob_59 = gg_b_59
    ot_59 = gg_t_59
    st_59 = 0
    dv_59 = gr_n_59
    act_59 = False
    ag_59 = False
    ab_59 = True
    at_59 = True
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def noop_sh_59():
    global v_59
    global rg_59
    global rb_59
    global rt_59
    global w_59
    v_59 = sh_n_59
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def sb_t_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    harvest()
    plant(TREE)
    v_59 = sh_n_59
    og_59 = sh_g_59
    ob_59 = st_b_59
    ot_59 = noop_sh_59
    st_59 = 4
    dv_59 = sh_n_59
    act_59 = False
    ag_59 = True
    ab_59 = True
    at_59 = False
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def st_b_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    harvest()
    plant(BUSH)
    v_59 = sh_n_59
    og_59 = sh_g_59
    ob_59 = noop_sh_59
    ot_59 = sb_t_59
    st_59 = 3
    dv_59 = sh_n_59
    act_59 = False
    ag_59 = True
    ab_59 = False
    at_59 = True
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def gr_n_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global st_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    till()
    _pc()
    v_59 = g_n_59
    og_59 = g_g_59
    ob_59 = g_b_59
    ot_59 = g_t_59
    st_59 = 1
    dv_59 = g_n_59
    act_59 = True
    ag_59 = True
    ab_59 = True
    at_59 = True

def noop_gr_59():
    global v_59
    global rg_59
    global rb_59
    global rt_59
    global w_59
    v_59 = gr_n_59
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def gg_b_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    plant(BUSH)
    v_59 = gr_n_59
    og_59 = gh_g_59
    ob_59 = noop_gr_59
    ot_59 = gb_t_59
    st_59 = 5
    dv_59 = gr_n_59
    act_59 = False
    ag_59 = True
    ab_59 = False
    at_59 = True
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def gg_t_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    plant(TREE)
    v_59 = gr_n_59
    og_59 = gh_g_59
    ob_59 = gt_b_59
    ot_59 = noop_gr_59
    st_59 = 6
    dv_59 = gr_n_59
    act_59 = False
    ag_59 = True
    ab_59 = True
    at_59 = False
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def gh_g_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    harvest()
    v_59 = gr_n_59
    og_59 = noop_gr_59
    ob_59 = gg_b_59
    ot_59 = gg_t_59
    st_59 = 0
    dv_59 = gr_n_59
    act_59 = False
    ag_59 = False
    ab_59 = True
    at_59 = True
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def gb_t_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    harvest()
    plant(TREE)
    v_59 = gr_n_59
    og_59 = gh_g_59
    ob_59 = gt_b_59
    ot_59 = noop_gr_59
    st_59 = 6
    dv_59 = gr_n_59
    act_59 = False
    ag_59 = True
    ab_59 = True
    at_59 = False
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def gt_b_59():
    global v_59
    global og_59
    global ob_59
    global ot_59
    global rg_59
    global rb_59
    global rt_59
    global st_59
    global w_59
    global act_59
    global dv_59
    global ag_59
    global ab_59
    global at_59
    harvest()
    plant(BUSH)
    v_59 = gr_n_59
    og_59 = gh_g_59
    ob_59 = noop_gr_59
    ot_59 = gb_t_59
    st_59 = 5
    dv_59 = gr_n_59
    act_59 = False
    ag_59 = True
    ab_59 = False
    at_59 = True
    rg_59 = False
    rb_59 = False
    rt_59 = False
    w_59 = None

def vt_59():
    global st_59
    global w_59
    global rg_59
    global rb_59
    global rt_59
    global act_59
    global ag_59
    global ab_59
    global at_59
    c = w_59
    if c:
        w_59 = None
        rg_59 = False
        rb_59 = False
        rt_59 = False
    ns = _vt_body(st_59, c)
    if ns < 0:
        return True
    st_59 = ns
    if ns == 1:
        act_59 = True
        ag_59 = True
        ab_59 = True
        at_59 = True
    else:
        act_59 = False
        if ns == 0 or ns == 2:
            ag_59 = False
            ab_59 = True
            at_59 = True
        elif ns == 3 or ns == 5:
            ag_59 = True
            ab_59 = False
            at_59 = True
        elif ns == 4 or ns == 6:
            ag_59 = True
            ab_59 = True
            at_59 = False
        else:
            ag_59 = True
            ab_59 = True
            at_59 = True
    return False

def g_n_60():
    _harv()
    _pc()

def g_g_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    _harv()
    plant(GRASS)
    v_60 = sg_n_60
    og_60 = noop_sg_60
    ob_60 = sg_b_60
    ot_60 = sg_t_60
    st_60 = 2
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def g_b_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    _harv()
    plant(BUSH)
    v_60 = sh_n_60
    og_60 = sh_g_60
    ob_60 = noop_sh_60
    ot_60 = sb_t_60
    st_60 = 3
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def g_t_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    _harv()
    plant(TREE)
    v_60 = sh_n_60
    og_60 = sh_g_60
    ob_60 = st_b_60
    ot_60 = noop_sh_60
    st_60 = 4
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def sg_n_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global st_60
    _pc()
    v_60 = g_n_60
    og_60 = g_g_60
    ob_60 = g_b_60
    ot_60 = g_t_60
    st_60 = 1

def noop_sg_60():
    global v_60
    global rg_60
    global rb_60
    global rt_60
    global w_60
    v_60 = sg_n_60
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def sg_b_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    plant(BUSH)
    v_60 = sh_n_60
    og_60 = sh_g_60
    ob_60 = noop_sh_60
    ot_60 = sb_t_60
    st_60 = 3
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def sg_t_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    plant(TREE)
    v_60 = sh_n_60
    og_60 = sh_g_60
    ob_60 = st_b_60
    ot_60 = noop_sh_60
    st_60 = 4
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def sh_n_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global st_60
    harvest()
    _pc()
    v_60 = g_n_60
    og_60 = g_g_60
    ob_60 = g_b_60
    ot_60 = g_t_60
    st_60 = 1

def sh_g_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    till()
    v_60 = gr_n_60
    og_60 = noop_gr_60
    ob_60 = gg_b_60
    ot_60 = gg_t_60
    st_60 = 0
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def noop_sh_60():
    global v_60
    global rg_60
    global rb_60
    global rt_60
    global w_60
    v_60 = sh_n_60
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def sb_t_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    harvest()
    plant(TREE)
    v_60 = sh_n_60
    og_60 = sh_g_60
    ob_60 = st_b_60
    ot_60 = noop_sh_60
    st_60 = 4
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def st_b_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    harvest()
    plant(BUSH)
    v_60 = sh_n_60
    og_60 = sh_g_60
    ob_60 = noop_sh_60
    ot_60 = sb_t_60
    st_60 = 3
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def gr_n_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global st_60
    till()
    _pc()
    v_60 = g_n_60
    og_60 = g_g_60
    ob_60 = g_b_60
    ot_60 = g_t_60
    st_60 = 1

def noop_gr_60():
    global v_60
    global rg_60
    global rb_60
    global rt_60
    global w_60
    v_60 = gr_n_60
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def gg_b_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    plant(BUSH)
    v_60 = gr_n_60
    og_60 = gh_g_60
    ob_60 = noop_gr_60
    ot_60 = gb_t_60
    st_60 = 5
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def gg_t_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    plant(TREE)
    v_60 = gr_n_60
    og_60 = gh_g_60
    ob_60 = gt_b_60
    ot_60 = noop_gr_60
    st_60 = 6
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def gh_g_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    harvest()
    v_60 = gr_n_60
    og_60 = noop_gr_60
    ob_60 = gg_b_60
    ot_60 = gg_t_60
    st_60 = 0
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def gb_t_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    harvest()
    plant(TREE)
    v_60 = gr_n_60
    og_60 = gh_g_60
    ob_60 = gt_b_60
    ot_60 = noop_gr_60
    st_60 = 6
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def gt_b_60():
    global v_60
    global og_60
    global ob_60
    global ot_60
    global rg_60
    global rb_60
    global rt_60
    global st_60
    global w_60
    harvest()
    plant(BUSH)
    v_60 = gr_n_60
    og_60 = gh_g_60
    ob_60 = noop_gr_60
    ot_60 = gb_t_60
    st_60 = 5
    rg_60 = False
    rb_60 = False
    rt_60 = False
    w_60 = None

def vt_60():
    global st_60
    global w_60
    global rg_60
    global rb_60
    global rt_60
    c = w_60
    if c:
        w_60 = None
        rg_60 = False
        rb_60 = False
        rt_60 = False
    ns = _vt_body(st_60, c)
    if ns < 0:
        return True
    st_60 = ns
    return False

def g_n_61():
    _harv()
    _pc()

def g_g_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    _harv()
    plant(GRASS)
    v_61 = sg_n_61
    og_61 = noop_sg_61
    ob_61 = sg_b_61
    ot_61 = sg_t_61
    st_61 = 2
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def g_b_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    _harv()
    plant(BUSH)
    v_61 = sh_n_61
    og_61 = sh_g_61
    ob_61 = noop_sh_61
    ot_61 = sb_t_61
    st_61 = 3
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def g_t_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    _harv()
    plant(TREE)
    v_61 = sh_n_61
    og_61 = sh_g_61
    ob_61 = st_b_61
    ot_61 = noop_sh_61
    st_61 = 4
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def sg_n_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global st_61
    _pc()
    v_61 = g_n_61
    og_61 = g_g_61
    ob_61 = g_b_61
    ot_61 = g_t_61
    st_61 = 1

def noop_sg_61():
    global v_61
    global rg_61
    global rb_61
    global rt_61
    global w_61
    v_61 = sg_n_61
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def sg_b_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    plant(BUSH)
    v_61 = sh_n_61
    og_61 = sh_g_61
    ob_61 = noop_sh_61
    ot_61 = sb_t_61
    st_61 = 3
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def sg_t_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    plant(TREE)
    v_61 = sh_n_61
    og_61 = sh_g_61
    ob_61 = st_b_61
    ot_61 = noop_sh_61
    st_61 = 4
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def sh_n_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global st_61
    harvest()
    _pc()
    v_61 = g_n_61
    og_61 = g_g_61
    ob_61 = g_b_61
    ot_61 = g_t_61
    st_61 = 1

def sh_g_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    till()
    v_61 = gr_n_61
    og_61 = noop_gr_61
    ob_61 = gg_b_61
    ot_61 = gg_t_61
    st_61 = 0
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def noop_sh_61():
    global v_61
    global rg_61
    global rb_61
    global rt_61
    global w_61
    v_61 = sh_n_61
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def sb_t_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    harvest()
    plant(TREE)
    v_61 = sh_n_61
    og_61 = sh_g_61
    ob_61 = st_b_61
    ot_61 = noop_sh_61
    st_61 = 4
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def st_b_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    harvest()
    plant(BUSH)
    v_61 = sh_n_61
    og_61 = sh_g_61
    ob_61 = noop_sh_61
    ot_61 = sb_t_61
    st_61 = 3
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def gr_n_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global st_61
    till()
    _pc()
    v_61 = g_n_61
    og_61 = g_g_61
    ob_61 = g_b_61
    ot_61 = g_t_61
    st_61 = 1

def noop_gr_61():
    global v_61
    global rg_61
    global rb_61
    global rt_61
    global w_61
    v_61 = gr_n_61
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def gg_b_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    plant(BUSH)
    v_61 = gr_n_61
    og_61 = gh_g_61
    ob_61 = noop_gr_61
    ot_61 = gb_t_61
    st_61 = 5
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def gg_t_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    plant(TREE)
    v_61 = gr_n_61
    og_61 = gh_g_61
    ob_61 = gt_b_61
    ot_61 = noop_gr_61
    st_61 = 6
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def gh_g_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    harvest()
    v_61 = gr_n_61
    og_61 = noop_gr_61
    ob_61 = gg_b_61
    ot_61 = gg_t_61
    st_61 = 0
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def gb_t_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    harvest()
    plant(TREE)
    v_61 = gr_n_61
    og_61 = gh_g_61
    ob_61 = gt_b_61
    ot_61 = noop_gr_61
    st_61 = 6
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def gt_b_61():
    global v_61
    global og_61
    global ob_61
    global ot_61
    global rg_61
    global rb_61
    global rt_61
    global st_61
    global w_61
    harvest()
    plant(BUSH)
    v_61 = gr_n_61
    og_61 = gh_g_61
    ob_61 = noop_gr_61
    ot_61 = gb_t_61
    st_61 = 5
    rg_61 = False
    rb_61 = False
    rt_61 = False
    w_61 = None

def vt_61():
    global st_61
    global w_61
    global rg_61
    global rb_61
    global rt_61
    c = w_61
    if c:
        w_61 = None
        rg_61 = False
        rb_61 = False
        rt_61 = False
    ns = _vt_body(st_61, c)
    if ns < 0:
        return True
    st_61 = ns
    return False

def g_n_62():
    _harv()
    _pc()

def g_g_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    _harv()
    plant(GRASS)
    v_62 = sg_n_62
    og_62 = noop_sg_62
    ob_62 = sg_b_62
    ot_62 = sg_t_62
    st_62 = 2
    dv_62 = sg_n_62
    act_62 = False
    ag_62 = False
    ab_62 = True
    at_62 = True
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def g_b_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    _harv()
    plant(BUSH)
    v_62 = sh_n_62
    og_62 = sh_g_62
    ob_62 = noop_sh_62
    ot_62 = sb_t_62
    st_62 = 3
    dv_62 = sh_n_62
    act_62 = False
    ag_62 = True
    ab_62 = False
    at_62 = True
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def g_t_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    _harv()
    plant(TREE)
    v_62 = sh_n_62
    og_62 = sh_g_62
    ob_62 = st_b_62
    ot_62 = noop_sh_62
    st_62 = 4
    dv_62 = sh_n_62
    act_62 = False
    ag_62 = True
    ab_62 = True
    at_62 = False
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def sg_n_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global st_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    _pc()
    v_62 = g_n_62
    og_62 = g_g_62
    ob_62 = g_b_62
    ot_62 = g_t_62
    st_62 = 1
    dv_62 = g_n_62
    act_62 = True
    ag_62 = True
    ab_62 = True
    at_62 = True

def noop_sg_62():
    global v_62
    global rg_62
    global rb_62
    global rt_62
    global w_62
    v_62 = sg_n_62
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def sg_b_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    plant(BUSH)
    v_62 = sh_n_62
    og_62 = sh_g_62
    ob_62 = noop_sh_62
    ot_62 = sb_t_62
    st_62 = 3
    dv_62 = sh_n_62
    act_62 = False
    ag_62 = True
    ab_62 = False
    at_62 = True
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def sg_t_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    plant(TREE)
    v_62 = sh_n_62
    og_62 = sh_g_62
    ob_62 = st_b_62
    ot_62 = noop_sh_62
    st_62 = 4
    dv_62 = sh_n_62
    act_62 = False
    ag_62 = True
    ab_62 = True
    at_62 = False
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def sh_n_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global st_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    harvest()
    _pc()
    v_62 = g_n_62
    og_62 = g_g_62
    ob_62 = g_b_62
    ot_62 = g_t_62
    st_62 = 1
    dv_62 = g_n_62
    act_62 = True
    ag_62 = True
    ab_62 = True
    at_62 = True

def sh_g_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    till()
    v_62 = gr_n_62
    og_62 = noop_gr_62
    ob_62 = gg_b_62
    ot_62 = gg_t_62
    st_62 = 0
    dv_62 = gr_n_62
    act_62 = False
    ag_62 = False
    ab_62 = True
    at_62 = True
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def noop_sh_62():
    global v_62
    global rg_62
    global rb_62
    global rt_62
    global w_62
    v_62 = sh_n_62
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def sb_t_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    harvest()
    plant(TREE)
    v_62 = sh_n_62
    og_62 = sh_g_62
    ob_62 = st_b_62
    ot_62 = noop_sh_62
    st_62 = 4
    dv_62 = sh_n_62
    act_62 = False
    ag_62 = True
    ab_62 = True
    at_62 = False
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def st_b_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    harvest()
    plant(BUSH)
    v_62 = sh_n_62
    og_62 = sh_g_62
    ob_62 = noop_sh_62
    ot_62 = sb_t_62
    st_62 = 3
    dv_62 = sh_n_62
    act_62 = False
    ag_62 = True
    ab_62 = False
    at_62 = True
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def gr_n_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global st_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    till()
    _pc()
    v_62 = g_n_62
    og_62 = g_g_62
    ob_62 = g_b_62
    ot_62 = g_t_62
    st_62 = 1
    dv_62 = g_n_62
    act_62 = True
    ag_62 = True
    ab_62 = True
    at_62 = True

def noop_gr_62():
    global v_62
    global rg_62
    global rb_62
    global rt_62
    global w_62
    v_62 = gr_n_62
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def gg_b_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    plant(BUSH)
    v_62 = gr_n_62
    og_62 = gh_g_62
    ob_62 = noop_gr_62
    ot_62 = gb_t_62
    st_62 = 5
    dv_62 = gr_n_62
    act_62 = False
    ag_62 = True
    ab_62 = False
    at_62 = True
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def gg_t_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    plant(TREE)
    v_62 = gr_n_62
    og_62 = gh_g_62
    ob_62 = gt_b_62
    ot_62 = noop_gr_62
    st_62 = 6
    dv_62 = gr_n_62
    act_62 = False
    ag_62 = True
    ab_62 = True
    at_62 = False
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def gh_g_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    harvest()
    v_62 = gr_n_62
    og_62 = noop_gr_62
    ob_62 = gg_b_62
    ot_62 = gg_t_62
    st_62 = 0
    dv_62 = gr_n_62
    act_62 = False
    ag_62 = False
    ab_62 = True
    at_62 = True
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def gb_t_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    harvest()
    plant(TREE)
    v_62 = gr_n_62
    og_62 = gh_g_62
    ob_62 = gt_b_62
    ot_62 = noop_gr_62
    st_62 = 6
    dv_62 = gr_n_62
    act_62 = False
    ag_62 = True
    ab_62 = True
    at_62 = False
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def gt_b_62():
    global v_62
    global og_62
    global ob_62
    global ot_62
    global rg_62
    global rb_62
    global rt_62
    global st_62
    global w_62
    global act_62
    global dv_62
    global ag_62
    global ab_62
    global at_62
    harvest()
    plant(BUSH)
    v_62 = gr_n_62
    og_62 = gh_g_62
    ob_62 = noop_gr_62
    ot_62 = gb_t_62
    st_62 = 5
    dv_62 = gr_n_62
    act_62 = False
    ag_62 = True
    ab_62 = False
    at_62 = True
    rg_62 = False
    rb_62 = False
    rt_62 = False
    w_62 = None

def vt_62():
    global st_62
    global w_62
    global rg_62
    global rb_62
    global rt_62
    global act_62
    global ag_62
    global ab_62
    global at_62
    c = w_62
    if c:
        w_62 = None
        rg_62 = False
        rb_62 = False
        rt_62 = False
    ns = _vt_body(st_62, c)
    if ns < 0:
        return True
    st_62 = ns
    if ns == 1:
        act_62 = True
        ag_62 = True
        ab_62 = True
        at_62 = True
    else:
        act_62 = False
        if ns == 0 or ns == 2:
            ag_62 = False
            ab_62 = True
            at_62 = True
        elif ns == 3 or ns == 5:
            ag_62 = True
            ab_62 = False
            at_62 = True
        elif ns == 4 or ns == 6:
            ag_62 = True
            ab_62 = True
            at_62 = False
        else:
            ag_62 = True
            ab_62 = True
            at_62 = True
    return False

def g_n_63():
    _harv()
    _pc()

def g_g_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    _harv()
    plant(GRASS)
    v_63 = sg_n_63
    og_63 = noop_sg_63
    ob_63 = sg_b_63
    ot_63 = sg_t_63
    st_63 = 2
    dv_63 = sg_n_63
    act_63 = False
    ag_63 = False
    ab_63 = True
    at_63 = True
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def g_b_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    _harv()
    plant(BUSH)
    v_63 = sh_n_63
    og_63 = sh_g_63
    ob_63 = noop_sh_63
    ot_63 = sb_t_63
    st_63 = 3
    dv_63 = sh_n_63
    act_63 = False
    ag_63 = True
    ab_63 = False
    at_63 = True
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def g_t_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    _harv()
    plant(TREE)
    v_63 = sh_n_63
    og_63 = sh_g_63
    ob_63 = st_b_63
    ot_63 = noop_sh_63
    st_63 = 4
    dv_63 = sh_n_63
    act_63 = False
    ag_63 = True
    ab_63 = True
    at_63 = False
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def sg_n_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global st_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    _pc()
    v_63 = g_n_63
    og_63 = g_g_63
    ob_63 = g_b_63
    ot_63 = g_t_63
    st_63 = 1
    dv_63 = g_n_63
    act_63 = True
    ag_63 = True
    ab_63 = True
    at_63 = True

def noop_sg_63():
    global v_63
    global rg_63
    global rb_63
    global rt_63
    global w_63
    v_63 = sg_n_63
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def sg_b_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    plant(BUSH)
    v_63 = sh_n_63
    og_63 = sh_g_63
    ob_63 = noop_sh_63
    ot_63 = sb_t_63
    st_63 = 3
    dv_63 = sh_n_63
    act_63 = False
    ag_63 = True
    ab_63 = False
    at_63 = True
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def sg_t_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    plant(TREE)
    v_63 = sh_n_63
    og_63 = sh_g_63
    ob_63 = st_b_63
    ot_63 = noop_sh_63
    st_63 = 4
    dv_63 = sh_n_63
    act_63 = False
    ag_63 = True
    ab_63 = True
    at_63 = False
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def sh_n_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global st_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    harvest()
    _pc()
    v_63 = g_n_63
    og_63 = g_g_63
    ob_63 = g_b_63
    ot_63 = g_t_63
    st_63 = 1
    dv_63 = g_n_63
    act_63 = True
    ag_63 = True
    ab_63 = True
    at_63 = True

def sh_g_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    till()
    v_63 = gr_n_63
    og_63 = noop_gr_63
    ob_63 = gg_b_63
    ot_63 = gg_t_63
    st_63 = 0
    dv_63 = gr_n_63
    act_63 = False
    ag_63 = False
    ab_63 = True
    at_63 = True
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def noop_sh_63():
    global v_63
    global rg_63
    global rb_63
    global rt_63
    global w_63
    v_63 = sh_n_63
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def sb_t_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    harvest()
    plant(TREE)
    v_63 = sh_n_63
    og_63 = sh_g_63
    ob_63 = st_b_63
    ot_63 = noop_sh_63
    st_63 = 4
    dv_63 = sh_n_63
    act_63 = False
    ag_63 = True
    ab_63 = True
    at_63 = False
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def st_b_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    harvest()
    plant(BUSH)
    v_63 = sh_n_63
    og_63 = sh_g_63
    ob_63 = noop_sh_63
    ot_63 = sb_t_63
    st_63 = 3
    dv_63 = sh_n_63
    act_63 = False
    ag_63 = True
    ab_63 = False
    at_63 = True
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def gr_n_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global st_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    till()
    _pc()
    v_63 = g_n_63
    og_63 = g_g_63
    ob_63 = g_b_63
    ot_63 = g_t_63
    st_63 = 1
    dv_63 = g_n_63
    act_63 = True
    ag_63 = True
    ab_63 = True
    at_63 = True

def noop_gr_63():
    global v_63
    global rg_63
    global rb_63
    global rt_63
    global w_63
    v_63 = gr_n_63
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def gg_b_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    plant(BUSH)
    v_63 = gr_n_63
    og_63 = gh_g_63
    ob_63 = noop_gr_63
    ot_63 = gb_t_63
    st_63 = 5
    dv_63 = gr_n_63
    act_63 = False
    ag_63 = True
    ab_63 = False
    at_63 = True
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def gg_t_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    plant(TREE)
    v_63 = gr_n_63
    og_63 = gh_g_63
    ob_63 = gt_b_63
    ot_63 = noop_gr_63
    st_63 = 6
    dv_63 = gr_n_63
    act_63 = False
    ag_63 = True
    ab_63 = True
    at_63 = False
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def gh_g_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    harvest()
    v_63 = gr_n_63
    og_63 = noop_gr_63
    ob_63 = gg_b_63
    ot_63 = gg_t_63
    st_63 = 0
    dv_63 = gr_n_63
    act_63 = False
    ag_63 = False
    ab_63 = True
    at_63 = True
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def gb_t_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    harvest()
    plant(TREE)
    v_63 = gr_n_63
    og_63 = gh_g_63
    ob_63 = gt_b_63
    ot_63 = noop_gr_63
    st_63 = 6
    dv_63 = gr_n_63
    act_63 = False
    ag_63 = True
    ab_63 = True
    at_63 = False
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def gt_b_63():
    global v_63
    global og_63
    global ob_63
    global ot_63
    global rg_63
    global rb_63
    global rt_63
    global st_63
    global w_63
    global act_63
    global dv_63
    global ag_63
    global ab_63
    global at_63
    harvest()
    plant(BUSH)
    v_63 = gr_n_63
    og_63 = gh_g_63
    ob_63 = noop_gr_63
    ot_63 = gb_t_63
    st_63 = 5
    dv_63 = gr_n_63
    act_63 = False
    ag_63 = True
    ab_63 = False
    at_63 = True
    rg_63 = False
    rb_63 = False
    rt_63 = False
    w_63 = None

def vt_63():
    global st_63
    global w_63
    global rg_63
    global rb_63
    global rt_63
    global act_63
    global ag_63
    global ab_63
    global at_63
    c = w_63
    if c:
        w_63 = None
        rg_63 = False
        rb_63 = False
        rt_63 = False
    ns = _vt_body(st_63, c)
    if ns < 0:
        return True
    st_63 = ns
    if ns == 1:
        act_63 = True
        ag_63 = True
        ab_63 = True
        at_63 = True
    else:
        act_63 = False
        if ns == 0 or ns == 2:
            ag_63 = False
            ab_63 = True
            at_63 = True
        elif ns == 3 or ns == 5:
            ag_63 = True
            ab_63 = False
            at_63 = True
        elif ns == 4 or ns == 6:
            ag_63 = True
            ab_63 = True
            at_63 = False
        else:
            ag_63 = True
            ab_63 = True
            at_63 = True
    return False

def cl_0_g():
    global v_0
    global rb_0
    global rt_0
    global w_0
    if rg_0:
        return True
    v_0 = og_0
    rb_0 = True
    rt_0 = True
    w_0 = GRASS
    return False

def cl_0_b():
    global v_0
    global rg_0
    global rt_0
    global w_0
    if rb_0:
        return True
    v_0 = ob_0
    rg_0 = True
    rt_0 = True
    w_0 = BUSH
    return False

def cl_0_t():
    global v_0
    global rg_0
    global rb_0
    global w_0
    if rt_0:
        return True
    v_0 = ot_0
    rg_0 = True
    rb_0 = True
    w_0 = TREE
    return False

def cl_1_g():
    global v_1
    global rb_1
    global rt_1
    global w_1
    if rg_1:
        return True
    v_1 = og_1
    rb_1 = True
    rt_1 = True
    w_1 = GRASS
    return False

def cl_1_b():
    global v_1
    global rg_1
    global rt_1
    global w_1
    if rb_1:
        return True
    v_1 = ob_1
    rg_1 = True
    rt_1 = True
    w_1 = BUSH
    return False

def cl_1_t():
    global v_1
    global rg_1
    global rb_1
    global w_1
    if rt_1:
        return True
    v_1 = ot_1
    rg_1 = True
    rb_1 = True
    w_1 = TREE
    return False

def cl_2_g():
    global v_2
    global rb_2
    global rt_2
    global w_2
    global act_2
    if rg_2:
        return True
    v_2 = og_2
    rb_2 = True
    rt_2 = True
    w_2 = GRASS
    act_2 = ag_2
    return False

def cl_2_b():
    global v_2
    global rg_2
    global rt_2
    global w_2
    global act_2
    if rb_2:
        return True
    v_2 = ob_2
    rg_2 = True
    rt_2 = True
    w_2 = BUSH
    act_2 = ab_2
    return False

def cl_2_t():
    global v_2
    global rg_2
    global rb_2
    global w_2
    global act_2
    if rt_2:
        return True
    v_2 = ot_2
    rg_2 = True
    rb_2 = True
    w_2 = TREE
    act_2 = at_2
    return False

def cl_3_g():
    global v_3
    global rb_3
    global rt_3
    global w_3
    global act_3
    if rg_3:
        return True
    v_3 = og_3
    rb_3 = True
    rt_3 = True
    w_3 = GRASS
    act_3 = ag_3
    return False

def cl_3_b():
    global v_3
    global rg_3
    global rt_3
    global w_3
    global act_3
    if rb_3:
        return True
    v_3 = ob_3
    rg_3 = True
    rt_3 = True
    w_3 = BUSH
    act_3 = ab_3
    return False

def cl_3_t():
    global v_3
    global rg_3
    global rb_3
    global w_3
    global act_3
    if rt_3:
        return True
    v_3 = ot_3
    rg_3 = True
    rb_3 = True
    w_3 = TREE
    act_3 = at_3
    return False

def cl_4_g():
    global v_4
    global rb_4
    global rt_4
    global w_4
    if rg_4:
        return True
    v_4 = og_4
    rb_4 = True
    rt_4 = True
    w_4 = GRASS
    return False

def cl_4_b():
    global v_4
    global rg_4
    global rt_4
    global w_4
    if rb_4:
        return True
    v_4 = ob_4
    rg_4 = True
    rt_4 = True
    w_4 = BUSH
    return False

def cl_4_t():
    global v_4
    global rg_4
    global rb_4
    global w_4
    if rt_4:
        return True
    v_4 = ot_4
    rg_4 = True
    rb_4 = True
    w_4 = TREE
    return False

def cl_5_g():
    global v_5
    global rb_5
    global rt_5
    global w_5
    if rg_5:
        return True
    v_5 = og_5
    rb_5 = True
    rt_5 = True
    w_5 = GRASS
    return False

def cl_5_b():
    global v_5
    global rg_5
    global rt_5
    global w_5
    if rb_5:
        return True
    v_5 = ob_5
    rg_5 = True
    rt_5 = True
    w_5 = BUSH
    return False

def cl_5_t():
    global v_5
    global rg_5
    global rb_5
    global w_5
    if rt_5:
        return True
    v_5 = ot_5
    rg_5 = True
    rb_5 = True
    w_5 = TREE
    return False

def cl_6_g():
    global v_6
    global rb_6
    global rt_6
    global w_6
    global act_6
    if rg_6:
        return True
    v_6 = og_6
    rb_6 = True
    rt_6 = True
    w_6 = GRASS
    act_6 = ag_6
    return False

def cl_6_b():
    global v_6
    global rg_6
    global rt_6
    global w_6
    global act_6
    if rb_6:
        return True
    v_6 = ob_6
    rg_6 = True
    rt_6 = True
    w_6 = BUSH
    act_6 = ab_6
    return False

def cl_6_t():
    global v_6
    global rg_6
    global rb_6
    global w_6
    global act_6
    if rt_6:
        return True
    v_6 = ot_6
    rg_6 = True
    rb_6 = True
    w_6 = TREE
    act_6 = at_6
    return False

def cl_7_g():
    global v_7
    global rb_7
    global rt_7
    global w_7
    global act_7
    if rg_7:
        return True
    v_7 = og_7
    rb_7 = True
    rt_7 = True
    w_7 = GRASS
    act_7 = ag_7
    return False

def cl_7_b():
    global v_7
    global rg_7
    global rt_7
    global w_7
    global act_7
    if rb_7:
        return True
    v_7 = ob_7
    rg_7 = True
    rt_7 = True
    w_7 = BUSH
    act_7 = ab_7
    return False

def cl_7_t():
    global v_7
    global rg_7
    global rb_7
    global w_7
    global act_7
    if rt_7:
        return True
    v_7 = ot_7
    rg_7 = True
    rb_7 = True
    w_7 = TREE
    act_7 = at_7
    return False

def cl_8_g():
    global v_8
    global rb_8
    global rt_8
    global w_8
    if rg_8:
        return True
    v_8 = og_8
    rb_8 = True
    rt_8 = True
    w_8 = GRASS
    return False

def cl_8_b():
    global v_8
    global rg_8
    global rt_8
    global w_8
    if rb_8:
        return True
    v_8 = ob_8
    rg_8 = True
    rt_8 = True
    w_8 = BUSH
    return False

def cl_8_t():
    global v_8
    global rg_8
    global rb_8
    global w_8
    if rt_8:
        return True
    v_8 = ot_8
    rg_8 = True
    rb_8 = True
    w_8 = TREE
    return False

def cl_9_g():
    global v_9
    global rb_9
    global rt_9
    global w_9
    if rg_9:
        return True
    v_9 = og_9
    rb_9 = True
    rt_9 = True
    w_9 = GRASS
    return False

def cl_9_b():
    global v_9
    global rg_9
    global rt_9
    global w_9
    if rb_9:
        return True
    v_9 = ob_9
    rg_9 = True
    rt_9 = True
    w_9 = BUSH
    return False

def cl_9_t():
    global v_9
    global rg_9
    global rb_9
    global w_9
    if rt_9:
        return True
    v_9 = ot_9
    rg_9 = True
    rb_9 = True
    w_9 = TREE
    return False

def cl_10_g():
    global v_10
    global rb_10
    global rt_10
    global w_10
    global act_10
    if rg_10:
        return True
    v_10 = og_10
    rb_10 = True
    rt_10 = True
    w_10 = GRASS
    act_10 = ag_10
    return False

def cl_10_b():
    global v_10
    global rg_10
    global rt_10
    global w_10
    global act_10
    if rb_10:
        return True
    v_10 = ob_10
    rg_10 = True
    rt_10 = True
    w_10 = BUSH
    act_10 = ab_10
    return False

def cl_10_t():
    global v_10
    global rg_10
    global rb_10
    global w_10
    global act_10
    if rt_10:
        return True
    v_10 = ot_10
    rg_10 = True
    rb_10 = True
    w_10 = TREE
    act_10 = at_10
    return False

def cl_11_g():
    global v_11
    global rb_11
    global rt_11
    global w_11
    global act_11
    if rg_11:
        return True
    v_11 = og_11
    rb_11 = True
    rt_11 = True
    w_11 = GRASS
    act_11 = ag_11
    return False

def cl_11_b():
    global v_11
    global rg_11
    global rt_11
    global w_11
    global act_11
    if rb_11:
        return True
    v_11 = ob_11
    rg_11 = True
    rt_11 = True
    w_11 = BUSH
    act_11 = ab_11
    return False

def cl_11_t():
    global v_11
    global rg_11
    global rb_11
    global w_11
    global act_11
    if rt_11:
        return True
    v_11 = ot_11
    rg_11 = True
    rb_11 = True
    w_11 = TREE
    act_11 = at_11
    return False

def cl_12_g():
    global v_12
    global rb_12
    global rt_12
    global w_12
    if rg_12:
        return True
    v_12 = og_12
    rb_12 = True
    rt_12 = True
    w_12 = GRASS
    return False

def cl_12_b():
    global v_12
    global rg_12
    global rt_12
    global w_12
    if rb_12:
        return True
    v_12 = ob_12
    rg_12 = True
    rt_12 = True
    w_12 = BUSH
    return False

def cl_12_t():
    global v_12
    global rg_12
    global rb_12
    global w_12
    if rt_12:
        return True
    v_12 = ot_12
    rg_12 = True
    rb_12 = True
    w_12 = TREE
    return False

def cl_13_g():
    global v_13
    global rb_13
    global rt_13
    global w_13
    if rg_13:
        return True
    v_13 = og_13
    rb_13 = True
    rt_13 = True
    w_13 = GRASS
    return False

def cl_13_b():
    global v_13
    global rg_13
    global rt_13
    global w_13
    if rb_13:
        return True
    v_13 = ob_13
    rg_13 = True
    rt_13 = True
    w_13 = BUSH
    return False

def cl_13_t():
    global v_13
    global rg_13
    global rb_13
    global w_13
    if rt_13:
        return True
    v_13 = ot_13
    rg_13 = True
    rb_13 = True
    w_13 = TREE
    return False

def cl_14_g():
    global v_14
    global rb_14
    global rt_14
    global w_14
    global act_14
    if rg_14:
        return True
    v_14 = og_14
    rb_14 = True
    rt_14 = True
    w_14 = GRASS
    act_14 = ag_14
    return False

def cl_14_b():
    global v_14
    global rg_14
    global rt_14
    global w_14
    global act_14
    if rb_14:
        return True
    v_14 = ob_14
    rg_14 = True
    rt_14 = True
    w_14 = BUSH
    act_14 = ab_14
    return False

def cl_14_t():
    global v_14
    global rg_14
    global rb_14
    global w_14
    global act_14
    if rt_14:
        return True
    v_14 = ot_14
    rg_14 = True
    rb_14 = True
    w_14 = TREE
    act_14 = at_14
    return False

def cl_15_g():
    global v_15
    global rb_15
    global rt_15
    global w_15
    global act_15
    if rg_15:
        return True
    v_15 = og_15
    rb_15 = True
    rt_15 = True
    w_15 = GRASS
    act_15 = ag_15
    return False

def cl_15_b():
    global v_15
    global rg_15
    global rt_15
    global w_15
    global act_15
    if rb_15:
        return True
    v_15 = ob_15
    rg_15 = True
    rt_15 = True
    w_15 = BUSH
    act_15 = ab_15
    return False

def cl_15_t():
    global v_15
    global rg_15
    global rb_15
    global w_15
    global act_15
    if rt_15:
        return True
    v_15 = ot_15
    rg_15 = True
    rb_15 = True
    w_15 = TREE
    act_15 = at_15
    return False

def cl_16_g():
    global v_16
    global rb_16
    global rt_16
    global w_16
    if rg_16:
        return True
    v_16 = og_16
    rb_16 = True
    rt_16 = True
    w_16 = GRASS
    return False

def cl_16_b():
    global v_16
    global rg_16
    global rt_16
    global w_16
    if rb_16:
        return True
    v_16 = ob_16
    rg_16 = True
    rt_16 = True
    w_16 = BUSH
    return False

def cl_16_t():
    global v_16
    global rg_16
    global rb_16
    global w_16
    if rt_16:
        return True
    v_16 = ot_16
    rg_16 = True
    rb_16 = True
    w_16 = TREE
    return False

def cl_17_g():
    global v_17
    global rb_17
    global rt_17
    global w_17
    if rg_17:
        return True
    v_17 = og_17
    rb_17 = True
    rt_17 = True
    w_17 = GRASS
    return False

def cl_17_b():
    global v_17
    global rg_17
    global rt_17
    global w_17
    if rb_17:
        return True
    v_17 = ob_17
    rg_17 = True
    rt_17 = True
    w_17 = BUSH
    return False

def cl_17_t():
    global v_17
    global rg_17
    global rb_17
    global w_17
    if rt_17:
        return True
    v_17 = ot_17
    rg_17 = True
    rb_17 = True
    w_17 = TREE
    return False

def cl_18_g():
    global v_18
    global rb_18
    global rt_18
    global w_18
    global act_18
    if rg_18:
        return True
    v_18 = og_18
    rb_18 = True
    rt_18 = True
    w_18 = GRASS
    act_18 = ag_18
    return False

def cl_18_b():
    global v_18
    global rg_18
    global rt_18
    global w_18
    global act_18
    if rb_18:
        return True
    v_18 = ob_18
    rg_18 = True
    rt_18 = True
    w_18 = BUSH
    act_18 = ab_18
    return False

def cl_18_t():
    global v_18
    global rg_18
    global rb_18
    global w_18
    global act_18
    if rt_18:
        return True
    v_18 = ot_18
    rg_18 = True
    rb_18 = True
    w_18 = TREE
    act_18 = at_18
    return False

def cl_19_g():
    global v_19
    global rb_19
    global rt_19
    global w_19
    global act_19
    if rg_19:
        return True
    v_19 = og_19
    rb_19 = True
    rt_19 = True
    w_19 = GRASS
    act_19 = ag_19
    return False

def cl_19_b():
    global v_19
    global rg_19
    global rt_19
    global w_19
    global act_19
    if rb_19:
        return True
    v_19 = ob_19
    rg_19 = True
    rt_19 = True
    w_19 = BUSH
    act_19 = ab_19
    return False

def cl_19_t():
    global v_19
    global rg_19
    global rb_19
    global w_19
    global act_19
    if rt_19:
        return True
    v_19 = ot_19
    rg_19 = True
    rb_19 = True
    w_19 = TREE
    act_19 = at_19
    return False

def cl_20_g():
    global v_20
    global rb_20
    global rt_20
    global w_20
    if rg_20:
        return True
    v_20 = og_20
    rb_20 = True
    rt_20 = True
    w_20 = GRASS
    return False

def cl_20_b():
    global v_20
    global rg_20
    global rt_20
    global w_20
    if rb_20:
        return True
    v_20 = ob_20
    rg_20 = True
    rt_20 = True
    w_20 = BUSH
    return False

def cl_20_t():
    global v_20
    global rg_20
    global rb_20
    global w_20
    if rt_20:
        return True
    v_20 = ot_20
    rg_20 = True
    rb_20 = True
    w_20 = TREE
    return False

def cl_21_g():
    global v_21
    global rb_21
    global rt_21
    global w_21
    if rg_21:
        return True
    v_21 = og_21
    rb_21 = True
    rt_21 = True
    w_21 = GRASS
    return False

def cl_21_b():
    global v_21
    global rg_21
    global rt_21
    global w_21
    if rb_21:
        return True
    v_21 = ob_21
    rg_21 = True
    rt_21 = True
    w_21 = BUSH
    return False

def cl_21_t():
    global v_21
    global rg_21
    global rb_21
    global w_21
    if rt_21:
        return True
    v_21 = ot_21
    rg_21 = True
    rb_21 = True
    w_21 = TREE
    return False

def cl_22_g():
    global v_22
    global rb_22
    global rt_22
    global w_22
    global act_22
    if rg_22:
        return True
    v_22 = og_22
    rb_22 = True
    rt_22 = True
    w_22 = GRASS
    act_22 = ag_22
    return False

def cl_22_b():
    global v_22
    global rg_22
    global rt_22
    global w_22
    global act_22
    if rb_22:
        return True
    v_22 = ob_22
    rg_22 = True
    rt_22 = True
    w_22 = BUSH
    act_22 = ab_22
    return False

def cl_22_t():
    global v_22
    global rg_22
    global rb_22
    global w_22
    global act_22
    if rt_22:
        return True
    v_22 = ot_22
    rg_22 = True
    rb_22 = True
    w_22 = TREE
    act_22 = at_22
    return False

def cl_23_g():
    global v_23
    global rb_23
    global rt_23
    global w_23
    global act_23
    if rg_23:
        return True
    v_23 = og_23
    rb_23 = True
    rt_23 = True
    w_23 = GRASS
    act_23 = ag_23
    return False

def cl_23_b():
    global v_23
    global rg_23
    global rt_23
    global w_23
    global act_23
    if rb_23:
        return True
    v_23 = ob_23
    rg_23 = True
    rt_23 = True
    w_23 = BUSH
    act_23 = ab_23
    return False

def cl_23_t():
    global v_23
    global rg_23
    global rb_23
    global w_23
    global act_23
    if rt_23:
        return True
    v_23 = ot_23
    rg_23 = True
    rb_23 = True
    w_23 = TREE
    act_23 = at_23
    return False

def cl_24_g():
    global v_24
    global rb_24
    global rt_24
    global w_24
    if rg_24:
        return True
    v_24 = og_24
    rb_24 = True
    rt_24 = True
    w_24 = GRASS
    return False

def cl_24_b():
    global v_24
    global rg_24
    global rt_24
    global w_24
    if rb_24:
        return True
    v_24 = ob_24
    rg_24 = True
    rt_24 = True
    w_24 = BUSH
    return False

def cl_24_t():
    global v_24
    global rg_24
    global rb_24
    global w_24
    if rt_24:
        return True
    v_24 = ot_24
    rg_24 = True
    rb_24 = True
    w_24 = TREE
    return False

def cl_25_g():
    global v_25
    global rb_25
    global rt_25
    global w_25
    if rg_25:
        return True
    v_25 = og_25
    rb_25 = True
    rt_25 = True
    w_25 = GRASS
    return False

def cl_25_b():
    global v_25
    global rg_25
    global rt_25
    global w_25
    if rb_25:
        return True
    v_25 = ob_25
    rg_25 = True
    rt_25 = True
    w_25 = BUSH
    return False

def cl_25_t():
    global v_25
    global rg_25
    global rb_25
    global w_25
    if rt_25:
        return True
    v_25 = ot_25
    rg_25 = True
    rb_25 = True
    w_25 = TREE
    return False

def cl_26_g():
    global v_26
    global rb_26
    global rt_26
    global w_26
    global act_26
    if rg_26:
        return True
    v_26 = og_26
    rb_26 = True
    rt_26 = True
    w_26 = GRASS
    act_26 = ag_26
    return False

def cl_26_b():
    global v_26
    global rg_26
    global rt_26
    global w_26
    global act_26
    if rb_26:
        return True
    v_26 = ob_26
    rg_26 = True
    rt_26 = True
    w_26 = BUSH
    act_26 = ab_26
    return False

def cl_26_t():
    global v_26
    global rg_26
    global rb_26
    global w_26
    global act_26
    if rt_26:
        return True
    v_26 = ot_26
    rg_26 = True
    rb_26 = True
    w_26 = TREE
    act_26 = at_26
    return False

def cl_27_g():
    global v_27
    global rb_27
    global rt_27
    global w_27
    global act_27
    if rg_27:
        return True
    v_27 = og_27
    rb_27 = True
    rt_27 = True
    w_27 = GRASS
    act_27 = ag_27
    return False

def cl_27_b():
    global v_27
    global rg_27
    global rt_27
    global w_27
    global act_27
    if rb_27:
        return True
    v_27 = ob_27
    rg_27 = True
    rt_27 = True
    w_27 = BUSH
    act_27 = ab_27
    return False

def cl_27_t():
    global v_27
    global rg_27
    global rb_27
    global w_27
    global act_27
    if rt_27:
        return True
    v_27 = ot_27
    rg_27 = True
    rb_27 = True
    w_27 = TREE
    act_27 = at_27
    return False

def cl_28_g():
    global v_28
    global rb_28
    global rt_28
    global w_28
    if rg_28:
        return True
    v_28 = og_28
    rb_28 = True
    rt_28 = True
    w_28 = GRASS
    return False

def cl_28_b():
    global v_28
    global rg_28
    global rt_28
    global w_28
    if rb_28:
        return True
    v_28 = ob_28
    rg_28 = True
    rt_28 = True
    w_28 = BUSH
    return False

def cl_28_t():
    global v_28
    global rg_28
    global rb_28
    global w_28
    if rt_28:
        return True
    v_28 = ot_28
    rg_28 = True
    rb_28 = True
    w_28 = TREE
    return False

def cl_29_g():
    global v_29
    global rb_29
    global rt_29
    global w_29
    if rg_29:
        return True
    v_29 = og_29
    rb_29 = True
    rt_29 = True
    w_29 = GRASS
    return False

def cl_29_b():
    global v_29
    global rg_29
    global rt_29
    global w_29
    if rb_29:
        return True
    v_29 = ob_29
    rg_29 = True
    rt_29 = True
    w_29 = BUSH
    return False

def cl_29_t():
    global v_29
    global rg_29
    global rb_29
    global w_29
    if rt_29:
        return True
    v_29 = ot_29
    rg_29 = True
    rb_29 = True
    w_29 = TREE
    return False

def cl_30_g():
    global v_30
    global rb_30
    global rt_30
    global w_30
    global act_30
    if rg_30:
        return True
    v_30 = og_30
    rb_30 = True
    rt_30 = True
    w_30 = GRASS
    act_30 = ag_30
    return False

def cl_30_b():
    global v_30
    global rg_30
    global rt_30
    global w_30
    global act_30
    if rb_30:
        return True
    v_30 = ob_30
    rg_30 = True
    rt_30 = True
    w_30 = BUSH
    act_30 = ab_30
    return False

def cl_30_t():
    global v_30
    global rg_30
    global rb_30
    global w_30
    global act_30
    if rt_30:
        return True
    v_30 = ot_30
    rg_30 = True
    rb_30 = True
    w_30 = TREE
    act_30 = at_30
    return False

def cl_31_g():
    global v_31
    global rb_31
    global rt_31
    global w_31
    global act_31
    if rg_31:
        return True
    v_31 = og_31
    rb_31 = True
    rt_31 = True
    w_31 = GRASS
    act_31 = ag_31
    return False

def cl_31_b():
    global v_31
    global rg_31
    global rt_31
    global w_31
    global act_31
    if rb_31:
        return True
    v_31 = ob_31
    rg_31 = True
    rt_31 = True
    w_31 = BUSH
    act_31 = ab_31
    return False

def cl_31_t():
    global v_31
    global rg_31
    global rb_31
    global w_31
    global act_31
    if rt_31:
        return True
    v_31 = ot_31
    rg_31 = True
    rb_31 = True
    w_31 = TREE
    act_31 = at_31
    return False

def cl_32_g():
    global v_32
    global rb_32
    global rt_32
    global w_32
    if rg_32:
        return True
    v_32 = og_32
    rb_32 = True
    rt_32 = True
    w_32 = GRASS
    return False

def cl_32_b():
    global v_32
    global rg_32
    global rt_32
    global w_32
    if rb_32:
        return True
    v_32 = ob_32
    rg_32 = True
    rt_32 = True
    w_32 = BUSH
    return False

def cl_32_t():
    global v_32
    global rg_32
    global rb_32
    global w_32
    if rt_32:
        return True
    v_32 = ot_32
    rg_32 = True
    rb_32 = True
    w_32 = TREE
    return False

def cl_33_g():
    global v_33
    global rb_33
    global rt_33
    global w_33
    if rg_33:
        return True
    v_33 = og_33
    rb_33 = True
    rt_33 = True
    w_33 = GRASS
    return False

def cl_33_b():
    global v_33
    global rg_33
    global rt_33
    global w_33
    if rb_33:
        return True
    v_33 = ob_33
    rg_33 = True
    rt_33 = True
    w_33 = BUSH
    return False

def cl_33_t():
    global v_33
    global rg_33
    global rb_33
    global w_33
    if rt_33:
        return True
    v_33 = ot_33
    rg_33 = True
    rb_33 = True
    w_33 = TREE
    return False

def cl_34_g():
    global v_34
    global rb_34
    global rt_34
    global w_34
    global act_34
    if rg_34:
        return True
    v_34 = og_34
    rb_34 = True
    rt_34 = True
    w_34 = GRASS
    act_34 = ag_34
    return False

def cl_34_b():
    global v_34
    global rg_34
    global rt_34
    global w_34
    global act_34
    if rb_34:
        return True
    v_34 = ob_34
    rg_34 = True
    rt_34 = True
    w_34 = BUSH
    act_34 = ab_34
    return False

def cl_34_t():
    global v_34
    global rg_34
    global rb_34
    global w_34
    global act_34
    if rt_34:
        return True
    v_34 = ot_34
    rg_34 = True
    rb_34 = True
    w_34 = TREE
    act_34 = at_34
    return False

def cl_35_g():
    global v_35
    global rb_35
    global rt_35
    global w_35
    global act_35
    if rg_35:
        return True
    v_35 = og_35
    rb_35 = True
    rt_35 = True
    w_35 = GRASS
    act_35 = ag_35
    return False

def cl_35_b():
    global v_35
    global rg_35
    global rt_35
    global w_35
    global act_35
    if rb_35:
        return True
    v_35 = ob_35
    rg_35 = True
    rt_35 = True
    w_35 = BUSH
    act_35 = ab_35
    return False

def cl_35_t():
    global v_35
    global rg_35
    global rb_35
    global w_35
    global act_35
    if rt_35:
        return True
    v_35 = ot_35
    rg_35 = True
    rb_35 = True
    w_35 = TREE
    act_35 = at_35
    return False

def cl_36_g():
    global v_36
    global rb_36
    global rt_36
    global w_36
    if rg_36:
        return True
    v_36 = og_36
    rb_36 = True
    rt_36 = True
    w_36 = GRASS
    return False

def cl_36_b():
    global v_36
    global rg_36
    global rt_36
    global w_36
    if rb_36:
        return True
    v_36 = ob_36
    rg_36 = True
    rt_36 = True
    w_36 = BUSH
    return False

def cl_36_t():
    global v_36
    global rg_36
    global rb_36
    global w_36
    if rt_36:
        return True
    v_36 = ot_36
    rg_36 = True
    rb_36 = True
    w_36 = TREE
    return False

def cl_37_g():
    global v_37
    global rb_37
    global rt_37
    global w_37
    if rg_37:
        return True
    v_37 = og_37
    rb_37 = True
    rt_37 = True
    w_37 = GRASS
    return False

def cl_37_b():
    global v_37
    global rg_37
    global rt_37
    global w_37
    if rb_37:
        return True
    v_37 = ob_37
    rg_37 = True
    rt_37 = True
    w_37 = BUSH
    return False

def cl_37_t():
    global v_37
    global rg_37
    global rb_37
    global w_37
    if rt_37:
        return True
    v_37 = ot_37
    rg_37 = True
    rb_37 = True
    w_37 = TREE
    return False

def cl_38_g():
    global v_38
    global rb_38
    global rt_38
    global w_38
    global act_38
    if rg_38:
        return True
    v_38 = og_38
    rb_38 = True
    rt_38 = True
    w_38 = GRASS
    act_38 = ag_38
    return False

def cl_38_b():
    global v_38
    global rg_38
    global rt_38
    global w_38
    global act_38
    if rb_38:
        return True
    v_38 = ob_38
    rg_38 = True
    rt_38 = True
    w_38 = BUSH
    act_38 = ab_38
    return False

def cl_38_t():
    global v_38
    global rg_38
    global rb_38
    global w_38
    global act_38
    if rt_38:
        return True
    v_38 = ot_38
    rg_38 = True
    rb_38 = True
    w_38 = TREE
    act_38 = at_38
    return False

def cl_39_g():
    global v_39
    global rb_39
    global rt_39
    global w_39
    global act_39
    if rg_39:
        return True
    v_39 = og_39
    rb_39 = True
    rt_39 = True
    w_39 = GRASS
    act_39 = ag_39
    return False

def cl_39_b():
    global v_39
    global rg_39
    global rt_39
    global w_39
    global act_39
    if rb_39:
        return True
    v_39 = ob_39
    rg_39 = True
    rt_39 = True
    w_39 = BUSH
    act_39 = ab_39
    return False

def cl_39_t():
    global v_39
    global rg_39
    global rb_39
    global w_39
    global act_39
    if rt_39:
        return True
    v_39 = ot_39
    rg_39 = True
    rb_39 = True
    w_39 = TREE
    act_39 = at_39
    return False

def cl_40_g():
    global v_40
    global rb_40
    global rt_40
    global w_40
    if rg_40:
        return True
    v_40 = og_40
    rb_40 = True
    rt_40 = True
    w_40 = GRASS
    return False

def cl_40_b():
    global v_40
    global rg_40
    global rt_40
    global w_40
    if rb_40:
        return True
    v_40 = ob_40
    rg_40 = True
    rt_40 = True
    w_40 = BUSH
    return False

def cl_40_t():
    global v_40
    global rg_40
    global rb_40
    global w_40
    if rt_40:
        return True
    v_40 = ot_40
    rg_40 = True
    rb_40 = True
    w_40 = TREE
    return False

def cl_41_g():
    global v_41
    global rb_41
    global rt_41
    global w_41
    if rg_41:
        return True
    v_41 = og_41
    rb_41 = True
    rt_41 = True
    w_41 = GRASS
    return False

def cl_41_b():
    global v_41
    global rg_41
    global rt_41
    global w_41
    if rb_41:
        return True
    v_41 = ob_41
    rg_41 = True
    rt_41 = True
    w_41 = BUSH
    return False

def cl_41_t():
    global v_41
    global rg_41
    global rb_41
    global w_41
    if rt_41:
        return True
    v_41 = ot_41
    rg_41 = True
    rb_41 = True
    w_41 = TREE
    return False

def cl_42_g():
    global v_42
    global rb_42
    global rt_42
    global w_42
    global act_42
    if rg_42:
        return True
    v_42 = og_42
    rb_42 = True
    rt_42 = True
    w_42 = GRASS
    act_42 = ag_42
    return False

def cl_42_b():
    global v_42
    global rg_42
    global rt_42
    global w_42
    global act_42
    if rb_42:
        return True
    v_42 = ob_42
    rg_42 = True
    rt_42 = True
    w_42 = BUSH
    act_42 = ab_42
    return False

def cl_42_t():
    global v_42
    global rg_42
    global rb_42
    global w_42
    global act_42
    if rt_42:
        return True
    v_42 = ot_42
    rg_42 = True
    rb_42 = True
    w_42 = TREE
    act_42 = at_42
    return False

def cl_43_g():
    global v_43
    global rb_43
    global rt_43
    global w_43
    global act_43
    if rg_43:
        return True
    v_43 = og_43
    rb_43 = True
    rt_43 = True
    w_43 = GRASS
    act_43 = ag_43
    return False

def cl_43_b():
    global v_43
    global rg_43
    global rt_43
    global w_43
    global act_43
    if rb_43:
        return True
    v_43 = ob_43
    rg_43 = True
    rt_43 = True
    w_43 = BUSH
    act_43 = ab_43
    return False

def cl_43_t():
    global v_43
    global rg_43
    global rb_43
    global w_43
    global act_43
    if rt_43:
        return True
    v_43 = ot_43
    rg_43 = True
    rb_43 = True
    w_43 = TREE
    act_43 = at_43
    return False

def cl_44_g():
    global v_44
    global rb_44
    global rt_44
    global w_44
    if rg_44:
        return True
    v_44 = og_44
    rb_44 = True
    rt_44 = True
    w_44 = GRASS
    return False

def cl_44_b():
    global v_44
    global rg_44
    global rt_44
    global w_44
    if rb_44:
        return True
    v_44 = ob_44
    rg_44 = True
    rt_44 = True
    w_44 = BUSH
    return False

def cl_44_t():
    global v_44
    global rg_44
    global rb_44
    global w_44
    if rt_44:
        return True
    v_44 = ot_44
    rg_44 = True
    rb_44 = True
    w_44 = TREE
    return False

def cl_45_g():
    global v_45
    global rb_45
    global rt_45
    global w_45
    if rg_45:
        return True
    v_45 = og_45
    rb_45 = True
    rt_45 = True
    w_45 = GRASS
    return False

def cl_45_b():
    global v_45
    global rg_45
    global rt_45
    global w_45
    if rb_45:
        return True
    v_45 = ob_45
    rg_45 = True
    rt_45 = True
    w_45 = BUSH
    return False

def cl_45_t():
    global v_45
    global rg_45
    global rb_45
    global w_45
    if rt_45:
        return True
    v_45 = ot_45
    rg_45 = True
    rb_45 = True
    w_45 = TREE
    return False

def cl_46_g():
    global v_46
    global rb_46
    global rt_46
    global w_46
    global act_46
    if rg_46:
        return True
    v_46 = og_46
    rb_46 = True
    rt_46 = True
    w_46 = GRASS
    act_46 = ag_46
    return False

def cl_46_b():
    global v_46
    global rg_46
    global rt_46
    global w_46
    global act_46
    if rb_46:
        return True
    v_46 = ob_46
    rg_46 = True
    rt_46 = True
    w_46 = BUSH
    act_46 = ab_46
    return False

def cl_46_t():
    global v_46
    global rg_46
    global rb_46
    global w_46
    global act_46
    if rt_46:
        return True
    v_46 = ot_46
    rg_46 = True
    rb_46 = True
    w_46 = TREE
    act_46 = at_46
    return False

def cl_47_g():
    global v_47
    global rb_47
    global rt_47
    global w_47
    global act_47
    if rg_47:
        return True
    v_47 = og_47
    rb_47 = True
    rt_47 = True
    w_47 = GRASS
    act_47 = ag_47
    return False

def cl_47_b():
    global v_47
    global rg_47
    global rt_47
    global w_47
    global act_47
    if rb_47:
        return True
    v_47 = ob_47
    rg_47 = True
    rt_47 = True
    w_47 = BUSH
    act_47 = ab_47
    return False

def cl_47_t():
    global v_47
    global rg_47
    global rb_47
    global w_47
    global act_47
    if rt_47:
        return True
    v_47 = ot_47
    rg_47 = True
    rb_47 = True
    w_47 = TREE
    act_47 = at_47
    return False

def cl_48_g():
    global v_48
    global rb_48
    global rt_48
    global w_48
    if rg_48:
        return True
    v_48 = og_48
    rb_48 = True
    rt_48 = True
    w_48 = GRASS
    return False

def cl_48_b():
    global v_48
    global rg_48
    global rt_48
    global w_48
    if rb_48:
        return True
    v_48 = ob_48
    rg_48 = True
    rt_48 = True
    w_48 = BUSH
    return False

def cl_48_t():
    global v_48
    global rg_48
    global rb_48
    global w_48
    if rt_48:
        return True
    v_48 = ot_48
    rg_48 = True
    rb_48 = True
    w_48 = TREE
    return False

def cl_49_g():
    global v_49
    global rb_49
    global rt_49
    global w_49
    if rg_49:
        return True
    v_49 = og_49
    rb_49 = True
    rt_49 = True
    w_49 = GRASS
    return False

def cl_49_b():
    global v_49
    global rg_49
    global rt_49
    global w_49
    if rb_49:
        return True
    v_49 = ob_49
    rg_49 = True
    rt_49 = True
    w_49 = BUSH
    return False

def cl_49_t():
    global v_49
    global rg_49
    global rb_49
    global w_49
    if rt_49:
        return True
    v_49 = ot_49
    rg_49 = True
    rb_49 = True
    w_49 = TREE
    return False

def cl_50_g():
    global v_50
    global rb_50
    global rt_50
    global w_50
    global act_50
    if rg_50:
        return True
    v_50 = og_50
    rb_50 = True
    rt_50 = True
    w_50 = GRASS
    act_50 = ag_50
    return False

def cl_50_b():
    global v_50
    global rg_50
    global rt_50
    global w_50
    global act_50
    if rb_50:
        return True
    v_50 = ob_50
    rg_50 = True
    rt_50 = True
    w_50 = BUSH
    act_50 = ab_50
    return False

def cl_50_t():
    global v_50
    global rg_50
    global rb_50
    global w_50
    global act_50
    if rt_50:
        return True
    v_50 = ot_50
    rg_50 = True
    rb_50 = True
    w_50 = TREE
    act_50 = at_50
    return False

def cl_51_g():
    global v_51
    global rb_51
    global rt_51
    global w_51
    global act_51
    if rg_51:
        return True
    v_51 = og_51
    rb_51 = True
    rt_51 = True
    w_51 = GRASS
    act_51 = ag_51
    return False

def cl_51_b():
    global v_51
    global rg_51
    global rt_51
    global w_51
    global act_51
    if rb_51:
        return True
    v_51 = ob_51
    rg_51 = True
    rt_51 = True
    w_51 = BUSH
    act_51 = ab_51
    return False

def cl_51_t():
    global v_51
    global rg_51
    global rb_51
    global w_51
    global act_51
    if rt_51:
        return True
    v_51 = ot_51
    rg_51 = True
    rb_51 = True
    w_51 = TREE
    act_51 = at_51
    return False

def cl_52_g():
    global v_52
    global rb_52
    global rt_52
    global w_52
    if rg_52:
        return True
    v_52 = og_52
    rb_52 = True
    rt_52 = True
    w_52 = GRASS
    return False

def cl_52_b():
    global v_52
    global rg_52
    global rt_52
    global w_52
    if rb_52:
        return True
    v_52 = ob_52
    rg_52 = True
    rt_52 = True
    w_52 = BUSH
    return False

def cl_52_t():
    global v_52
    global rg_52
    global rb_52
    global w_52
    if rt_52:
        return True
    v_52 = ot_52
    rg_52 = True
    rb_52 = True
    w_52 = TREE
    return False

def cl_53_g():
    global v_53
    global rb_53
    global rt_53
    global w_53
    if rg_53:
        return True
    v_53 = og_53
    rb_53 = True
    rt_53 = True
    w_53 = GRASS
    return False

def cl_53_b():
    global v_53
    global rg_53
    global rt_53
    global w_53
    if rb_53:
        return True
    v_53 = ob_53
    rg_53 = True
    rt_53 = True
    w_53 = BUSH
    return False

def cl_53_t():
    global v_53
    global rg_53
    global rb_53
    global w_53
    if rt_53:
        return True
    v_53 = ot_53
    rg_53 = True
    rb_53 = True
    w_53 = TREE
    return False

def cl_54_g():
    global v_54
    global rb_54
    global rt_54
    global w_54
    global act_54
    if rg_54:
        return True
    v_54 = og_54
    rb_54 = True
    rt_54 = True
    w_54 = GRASS
    act_54 = ag_54
    return False

def cl_54_b():
    global v_54
    global rg_54
    global rt_54
    global w_54
    global act_54
    if rb_54:
        return True
    v_54 = ob_54
    rg_54 = True
    rt_54 = True
    w_54 = BUSH
    act_54 = ab_54
    return False

def cl_54_t():
    global v_54
    global rg_54
    global rb_54
    global w_54
    global act_54
    if rt_54:
        return True
    v_54 = ot_54
    rg_54 = True
    rb_54 = True
    w_54 = TREE
    act_54 = at_54
    return False

def cl_55_g():
    global v_55
    global rb_55
    global rt_55
    global w_55
    global act_55
    if rg_55:
        return True
    v_55 = og_55
    rb_55 = True
    rt_55 = True
    w_55 = GRASS
    act_55 = ag_55
    return False

def cl_55_b():
    global v_55
    global rg_55
    global rt_55
    global w_55
    global act_55
    if rb_55:
        return True
    v_55 = ob_55
    rg_55 = True
    rt_55 = True
    w_55 = BUSH
    act_55 = ab_55
    return False

def cl_55_t():
    global v_55
    global rg_55
    global rb_55
    global w_55
    global act_55
    if rt_55:
        return True
    v_55 = ot_55
    rg_55 = True
    rb_55 = True
    w_55 = TREE
    act_55 = at_55
    return False

def cl_56_g():
    global v_56
    global rb_56
    global rt_56
    global w_56
    if rg_56:
        return True
    v_56 = og_56
    rb_56 = True
    rt_56 = True
    w_56 = GRASS
    return False

def cl_56_b():
    global v_56
    global rg_56
    global rt_56
    global w_56
    if rb_56:
        return True
    v_56 = ob_56
    rg_56 = True
    rt_56 = True
    w_56 = BUSH
    return False

def cl_56_t():
    global v_56
    global rg_56
    global rb_56
    global w_56
    if rt_56:
        return True
    v_56 = ot_56
    rg_56 = True
    rb_56 = True
    w_56 = TREE
    return False

def cl_57_g():
    global v_57
    global rb_57
    global rt_57
    global w_57
    if rg_57:
        return True
    v_57 = og_57
    rb_57 = True
    rt_57 = True
    w_57 = GRASS
    return False

def cl_57_b():
    global v_57
    global rg_57
    global rt_57
    global w_57
    if rb_57:
        return True
    v_57 = ob_57
    rg_57 = True
    rt_57 = True
    w_57 = BUSH
    return False

def cl_57_t():
    global v_57
    global rg_57
    global rb_57
    global w_57
    if rt_57:
        return True
    v_57 = ot_57
    rg_57 = True
    rb_57 = True
    w_57 = TREE
    return False

def cl_58_g():
    global v_58
    global rb_58
    global rt_58
    global w_58
    global act_58
    if rg_58:
        return True
    v_58 = og_58
    rb_58 = True
    rt_58 = True
    w_58 = GRASS
    act_58 = ag_58
    return False

def cl_58_b():
    global v_58
    global rg_58
    global rt_58
    global w_58
    global act_58
    if rb_58:
        return True
    v_58 = ob_58
    rg_58 = True
    rt_58 = True
    w_58 = BUSH
    act_58 = ab_58
    return False

def cl_58_t():
    global v_58
    global rg_58
    global rb_58
    global w_58
    global act_58
    if rt_58:
        return True
    v_58 = ot_58
    rg_58 = True
    rb_58 = True
    w_58 = TREE
    act_58 = at_58
    return False

def cl_59_g():
    global v_59
    global rb_59
    global rt_59
    global w_59
    global act_59
    if rg_59:
        return True
    v_59 = og_59
    rb_59 = True
    rt_59 = True
    w_59 = GRASS
    act_59 = ag_59
    return False

def cl_59_b():
    global v_59
    global rg_59
    global rt_59
    global w_59
    global act_59
    if rb_59:
        return True
    v_59 = ob_59
    rg_59 = True
    rt_59 = True
    w_59 = BUSH
    act_59 = ab_59
    return False

def cl_59_t():
    global v_59
    global rg_59
    global rb_59
    global w_59
    global act_59
    if rt_59:
        return True
    v_59 = ot_59
    rg_59 = True
    rb_59 = True
    w_59 = TREE
    act_59 = at_59
    return False

def cl_60_g():
    global v_60
    global rb_60
    global rt_60
    global w_60
    if rg_60:
        return True
    v_60 = og_60
    rb_60 = True
    rt_60 = True
    w_60 = GRASS
    return False

def cl_60_b():
    global v_60
    global rg_60
    global rt_60
    global w_60
    if rb_60:
        return True
    v_60 = ob_60
    rg_60 = True
    rt_60 = True
    w_60 = BUSH
    return False

def cl_60_t():
    global v_60
    global rg_60
    global rb_60
    global w_60
    if rt_60:
        return True
    v_60 = ot_60
    rg_60 = True
    rb_60 = True
    w_60 = TREE
    return False

def cl_61_g():
    global v_61
    global rb_61
    global rt_61
    global w_61
    if rg_61:
        return True
    v_61 = og_61
    rb_61 = True
    rt_61 = True
    w_61 = GRASS
    return False

def cl_61_b():
    global v_61
    global rg_61
    global rt_61
    global w_61
    if rb_61:
        return True
    v_61 = ob_61
    rg_61 = True
    rt_61 = True
    w_61 = BUSH
    return False

def cl_61_t():
    global v_61
    global rg_61
    global rb_61
    global w_61
    if rt_61:
        return True
    v_61 = ot_61
    rg_61 = True
    rb_61 = True
    w_61 = TREE
    return False

def cl_62_g():
    global v_62
    global rb_62
    global rt_62
    global w_62
    global act_62
    if rg_62:
        return True
    v_62 = og_62
    rb_62 = True
    rt_62 = True
    w_62 = GRASS
    act_62 = ag_62
    return False

def cl_62_b():
    global v_62
    global rg_62
    global rt_62
    global w_62
    global act_62
    if rb_62:
        return True
    v_62 = ob_62
    rg_62 = True
    rt_62 = True
    w_62 = BUSH
    act_62 = ab_62
    return False

def cl_62_t():
    global v_62
    global rg_62
    global rb_62
    global w_62
    global act_62
    if rt_62:
        return True
    v_62 = ot_62
    rg_62 = True
    rb_62 = True
    w_62 = TREE
    act_62 = at_62
    return False

def cl_63_g():
    global v_63
    global rb_63
    global rt_63
    global w_63
    global act_63
    if rg_63:
        return True
    v_63 = og_63
    rb_63 = True
    rt_63 = True
    w_63 = GRASS
    act_63 = ag_63
    return False

def cl_63_b():
    global v_63
    global rg_63
    global rt_63
    global w_63
    global act_63
    if rb_63:
        return True
    v_63 = ob_63
    rg_63 = True
    rt_63 = True
    w_63 = BUSH
    act_63 = ab_63
    return False

def cl_63_t():
    global v_63
    global rg_63
    global rb_63
    global w_63
    global act_63
    if rt_63:
        return True
    v_63 = ot_63
    rg_63 = True
    rb_63 = True
    w_63 = TREE
    act_63 = at_63
    return False

REJECT_WISH = {
    (GRASS, (0, 0)): cl_0_g,
    (BUSH, (0, 0)): cl_0_b,
    (TREE, (0, 0)): cl_0_t,
    (GRASS, (1, 0)): cl_1_g,
    (BUSH, (1, 0)): cl_1_b,
    (TREE, (1, 0)): cl_1_t,
    (GRASS, (2, 0)): cl_2_g,
    (BUSH, (2, 0)): cl_2_b,
    (TREE, (2, 0)): cl_2_t,
    (GRASS, (1, 1)): cl_3_g,
    (BUSH, (1, 1)): cl_3_b,
    (TREE, (1, 1)): cl_3_t,
    (GRASS, (2, 1)): cl_4_g,
    (BUSH, (2, 1)): cl_4_b,
    (TREE, (2, 1)): cl_4_t,
    (GRASS, (3, 1)): cl_5_g,
    (BUSH, (3, 1)): cl_5_b,
    (TREE, (3, 1)): cl_5_t,
    (GRASS, (4, 1)): cl_6_g,
    (BUSH, (4, 1)): cl_6_b,
    (TREE, (4, 1)): cl_6_t,
    (GRASS, (3, 2)): cl_7_g,
    (BUSH, (3, 2)): cl_7_b,
    (TREE, (3, 2)): cl_7_t,
    (GRASS, (4, 2)): cl_8_g,
    (BUSH, (4, 2)): cl_8_b,
    (TREE, (4, 2)): cl_8_t,
    (GRASS, (5, 2)): cl_9_g,
    (BUSH, (5, 2)): cl_9_b,
    (TREE, (5, 2)): cl_9_t,
    (GRASS, (6, 2)): cl_10_g,
    (BUSH, (6, 2)): cl_10_b,
    (TREE, (6, 2)): cl_10_t,
    (GRASS, (5, 3)): cl_11_g,
    (BUSH, (5, 3)): cl_11_b,
    (TREE, (5, 3)): cl_11_t,
    (GRASS, (6, 3)): cl_12_g,
    (BUSH, (6, 3)): cl_12_b,
    (TREE, (6, 3)): cl_12_t,
    (GRASS, (7, 3)): cl_13_g,
    (BUSH, (7, 3)): cl_13_b,
    (TREE, (7, 3)): cl_13_t,
    (GRASS, (0, 3)): cl_14_g,
    (BUSH, (0, 3)): cl_14_b,
    (TREE, (0, 3)): cl_14_t,
    (GRASS, (7, 2)): cl_15_g,
    (BUSH, (7, 2)): cl_15_b,
    (TREE, (7, 2)): cl_15_t,
    (GRASS, (0, 2)): cl_16_g,
    (BUSH, (0, 2)): cl_16_b,
    (TREE, (0, 2)): cl_16_t,
    (GRASS, (1, 2)): cl_17_g,
    (BUSH, (1, 2)): cl_17_b,
    (TREE, (1, 2)): cl_17_t,
    (GRASS, (2, 2)): cl_18_g,
    (BUSH, (2, 2)): cl_18_b,
    (TREE, (2, 2)): cl_18_t,
    (GRASS, (1, 3)): cl_19_g,
    (BUSH, (1, 3)): cl_19_b,
    (TREE, (1, 3)): cl_19_t,
    (GRASS, (2, 3)): cl_20_g,
    (BUSH, (2, 3)): cl_20_b,
    (TREE, (2, 3)): cl_20_t,
    (GRASS, (3, 3)): cl_21_g,
    (BUSH, (3, 3)): cl_21_b,
    (TREE, (3, 3)): cl_21_t,
    (GRASS, (4, 3)): cl_22_g,
    (BUSH, (4, 3)): cl_22_b,
    (TREE, (4, 3)): cl_22_t,
    (GRASS, (3, 4)): cl_23_g,
    (BUSH, (3, 4)): cl_23_b,
    (TREE, (3, 4)): cl_23_t,
    (GRASS, (4, 4)): cl_24_g,
    (BUSH, (4, 4)): cl_24_b,
    (TREE, (4, 4)): cl_24_t,
    (GRASS, (5, 4)): cl_25_g,
    (BUSH, (5, 4)): cl_25_b,
    (TREE, (5, 4)): cl_25_t,
    (GRASS, (6, 4)): cl_26_g,
    (BUSH, (6, 4)): cl_26_b,
    (TREE, (6, 4)): cl_26_t,
    (GRASS, (5, 5)): cl_27_g,
    (BUSH, (5, 5)): cl_27_b,
    (TREE, (5, 5)): cl_27_t,
    (GRASS, (6, 5)): cl_28_g,
    (BUSH, (6, 5)): cl_28_b,
    (TREE, (6, 5)): cl_28_t,
    (GRASS, (7, 5)): cl_29_g,
    (BUSH, (7, 5)): cl_29_b,
    (TREE, (7, 5)): cl_29_t,
    (GRASS, (0, 5)): cl_30_g,
    (BUSH, (0, 5)): cl_30_b,
    (TREE, (0, 5)): cl_30_t,
    (GRASS, (7, 4)): cl_31_g,
    (BUSH, (7, 4)): cl_31_b,
    (TREE, (7, 4)): cl_31_t,
    (GRASS, (0, 4)): cl_32_g,
    (BUSH, (0, 4)): cl_32_b,
    (TREE, (0, 4)): cl_32_t,
    (GRASS, (1, 4)): cl_33_g,
    (BUSH, (1, 4)): cl_33_b,
    (TREE, (1, 4)): cl_33_t,
    (GRASS, (2, 4)): cl_34_g,
    (BUSH, (2, 4)): cl_34_b,
    (TREE, (2, 4)): cl_34_t,
    (GRASS, (1, 5)): cl_35_g,
    (BUSH, (1, 5)): cl_35_b,
    (TREE, (1, 5)): cl_35_t,
    (GRASS, (2, 5)): cl_36_g,
    (BUSH, (2, 5)): cl_36_b,
    (TREE, (2, 5)): cl_36_t,
    (GRASS, (3, 5)): cl_37_g,
    (BUSH, (3, 5)): cl_37_b,
    (TREE, (3, 5)): cl_37_t,
    (GRASS, (4, 5)): cl_38_g,
    (BUSH, (4, 5)): cl_38_b,
    (TREE, (4, 5)): cl_38_t,
    (GRASS, (3, 6)): cl_39_g,
    (BUSH, (3, 6)): cl_39_b,
    (TREE, (3, 6)): cl_39_t,
    (GRASS, (4, 6)): cl_40_g,
    (BUSH, (4, 6)): cl_40_b,
    (TREE, (4, 6)): cl_40_t,
    (GRASS, (5, 6)): cl_41_g,
    (BUSH, (5, 6)): cl_41_b,
    (TREE, (5, 6)): cl_41_t,
    (GRASS, (6, 6)): cl_42_g,
    (BUSH, (6, 6)): cl_42_b,
    (TREE, (6, 6)): cl_42_t,
    (GRASS, (5, 7)): cl_43_g,
    (BUSH, (5, 7)): cl_43_b,
    (TREE, (5, 7)): cl_43_t,
    (GRASS, (6, 7)): cl_44_g,
    (BUSH, (6, 7)): cl_44_b,
    (TREE, (6, 7)): cl_44_t,
    (GRASS, (7, 7)): cl_45_g,
    (BUSH, (7, 7)): cl_45_b,
    (TREE, (7, 7)): cl_45_t,
    (GRASS, (0, 7)): cl_46_g,
    (BUSH, (0, 7)): cl_46_b,
    (TREE, (0, 7)): cl_46_t,
    (GRASS, (7, 6)): cl_47_g,
    (BUSH, (7, 6)): cl_47_b,
    (TREE, (7, 6)): cl_47_t,
    (GRASS, (0, 6)): cl_48_g,
    (BUSH, (0, 6)): cl_48_b,
    (TREE, (0, 6)): cl_48_t,
    (GRASS, (1, 6)): cl_49_g,
    (BUSH, (1, 6)): cl_49_b,
    (TREE, (1, 6)): cl_49_t,
    (GRASS, (2, 6)): cl_50_g,
    (BUSH, (2, 6)): cl_50_b,
    (TREE, (2, 6)): cl_50_t,
    (GRASS, (1, 7)): cl_51_g,
    (BUSH, (1, 7)): cl_51_b,
    (TREE, (1, 7)): cl_51_t,
    (GRASS, (2, 7)): cl_52_g,
    (BUSH, (2, 7)): cl_52_b,
    (TREE, (2, 7)): cl_52_t,
    (GRASS, (3, 7)): cl_53_g,
    (BUSH, (3, 7)): cl_53_b,
    (TREE, (3, 7)): cl_53_t,
    (GRASS, (4, 7)): cl_54_g,
    (BUSH, (4, 7)): cl_54_b,
    (TREE, (4, 7)): cl_54_t,
    (GRASS, (3, 0)): cl_55_g,
    (BUSH, (3, 0)): cl_55_b,
    (TREE, (3, 0)): cl_55_t,
    (GRASS, (4, 0)): cl_56_g,
    (BUSH, (4, 0)): cl_56_b,
    (TREE, (4, 0)): cl_56_t,
    (GRASS, (5, 0)): cl_57_g,
    (BUSH, (5, 0)): cl_57_b,
    (TREE, (5, 0)): cl_57_t,
    (GRASS, (6, 0)): cl_58_g,
    (BUSH, (6, 0)): cl_58_b,
    (TREE, (6, 0)): cl_58_t,
    (GRASS, (5, 1)): cl_59_g,
    (BUSH, (5, 1)): cl_59_b,
    (TREE, (5, 1)): cl_59_t,
    (GRASS, (6, 1)): cl_60_g,
    (BUSH, (6, 1)): cl_60_b,
    (TREE, (6, 1)): cl_60_t,
    (GRASS, (7, 1)): cl_61_g,
    (BUSH, (7, 1)): cl_61_b,
    (TREE, (7, 1)): cl_61_t,
    (GRASS, (0, 1)): cl_62_g,
    (BUSH, (0, 1)): cl_62_b,
    (TREE, (0, 1)): cl_62_t,
    (GRASS, (7, 0)): cl_63_g,
    (BUSH, (7, 0)): cl_63_b,
    (TREE, (7, 0)): cl_63_t,
}

remaining = 0
to_harvest = 0
v_0 = gr_n_0
og_0 = noop_gr_0
ob_0 = gg_b_0
ot_0 = gg_t_0
rg_0 = False
rb_0 = False
rt_0 = False
st_0 = 0
w_0 = None
wd_0 = False
v_1 = gr_n_1
og_1 = noop_gr_1
ob_1 = gg_b_1
ot_1 = gg_t_1
rg_1 = False
rb_1 = False
rt_1 = False
st_1 = 0
w_1 = None
wd_1 = False
v_2 = gr_n_2
og_2 = noop_gr_2
ob_2 = gg_b_2
ot_2 = gg_t_2
rg_2 = False
rb_2 = False
rt_2 = False
st_2 = 0
w_2 = None
wd_2 = False
dv_2 = gr_n_2
act_2 = False
ag_2 = False
ab_2 = True
at_2 = True
v_3 = gr_n_3
og_3 = noop_gr_3
ob_3 = gg_b_3
ot_3 = gg_t_3
rg_3 = False
rb_3 = False
rt_3 = False
st_3 = 0
w_3 = None
wd_3 = False
dv_3 = gr_n_3
act_3 = False
ag_3 = False
ab_3 = True
at_3 = True
v_4 = gr_n_4
og_4 = noop_gr_4
ob_4 = gg_b_4
ot_4 = gg_t_4
rg_4 = False
rb_4 = False
rt_4 = False
st_4 = 0
w_4 = None
wd_4 = False
v_5 = gr_n_5
og_5 = noop_gr_5
ob_5 = gg_b_5
ot_5 = gg_t_5
rg_5 = False
rb_5 = False
rt_5 = False
st_5 = 0
w_5 = None
wd_5 = False
v_6 = gr_n_6
og_6 = noop_gr_6
ob_6 = gg_b_6
ot_6 = gg_t_6
rg_6 = False
rb_6 = False
rt_6 = False
st_6 = 0
w_6 = None
wd_6 = False
dv_6 = gr_n_6
act_6 = False
ag_6 = False
ab_6 = True
at_6 = True
v_7 = gr_n_7
og_7 = noop_gr_7
ob_7 = gg_b_7
ot_7 = gg_t_7
rg_7 = False
rb_7 = False
rt_7 = False
st_7 = 0
w_7 = None
wd_7 = False
dv_7 = gr_n_7
act_7 = False
ag_7 = False
ab_7 = True
at_7 = True
v_8 = gr_n_8
og_8 = noop_gr_8
ob_8 = gg_b_8
ot_8 = gg_t_8
rg_8 = False
rb_8 = False
rt_8 = False
st_8 = 0
w_8 = None
wd_8 = False
v_9 = gr_n_9
og_9 = noop_gr_9
ob_9 = gg_b_9
ot_9 = gg_t_9
rg_9 = False
rb_9 = False
rt_9 = False
st_9 = 0
w_9 = None
wd_9 = False
v_10 = gr_n_10
og_10 = noop_gr_10
ob_10 = gg_b_10
ot_10 = gg_t_10
rg_10 = False
rb_10 = False
rt_10 = False
st_10 = 0
w_10 = None
wd_10 = False
dv_10 = gr_n_10
act_10 = False
ag_10 = False
ab_10 = True
at_10 = True
v_11 = gr_n_11
og_11 = noop_gr_11
ob_11 = gg_b_11
ot_11 = gg_t_11
rg_11 = False
rb_11 = False
rt_11 = False
st_11 = 0
w_11 = None
wd_11 = False
dv_11 = gr_n_11
act_11 = False
ag_11 = False
ab_11 = True
at_11 = True
v_12 = gr_n_12
og_12 = noop_gr_12
ob_12 = gg_b_12
ot_12 = gg_t_12
rg_12 = False
rb_12 = False
rt_12 = False
st_12 = 0
w_12 = None
wd_12 = False
v_13 = gr_n_13
og_13 = noop_gr_13
ob_13 = gg_b_13
ot_13 = gg_t_13
rg_13 = False
rb_13 = False
rt_13 = False
st_13 = 0
w_13 = None
wd_13 = False
v_14 = gr_n_14
og_14 = noop_gr_14
ob_14 = gg_b_14
ot_14 = gg_t_14
rg_14 = False
rb_14 = False
rt_14 = False
st_14 = 0
w_14 = None
wd_14 = False
dv_14 = gr_n_14
act_14 = False
ag_14 = False
ab_14 = True
at_14 = True
v_15 = gr_n_15
og_15 = noop_gr_15
ob_15 = gg_b_15
ot_15 = gg_t_15
rg_15 = False
rb_15 = False
rt_15 = False
st_15 = 0
w_15 = None
wd_15 = False
dv_15 = gr_n_15
act_15 = False
ag_15 = False
ab_15 = True
at_15 = True
v_16 = gr_n_16
og_16 = noop_gr_16
ob_16 = gg_b_16
ot_16 = gg_t_16
rg_16 = False
rb_16 = False
rt_16 = False
st_16 = 0
w_16 = None
wd_16 = False
v_17 = gr_n_17
og_17 = noop_gr_17
ob_17 = gg_b_17
ot_17 = gg_t_17
rg_17 = False
rb_17 = False
rt_17 = False
st_17 = 0
w_17 = None
wd_17 = False
v_18 = gr_n_18
og_18 = noop_gr_18
ob_18 = gg_b_18
ot_18 = gg_t_18
rg_18 = False
rb_18 = False
rt_18 = False
st_18 = 0
w_18 = None
wd_18 = False
dv_18 = gr_n_18
act_18 = False
ag_18 = False
ab_18 = True
at_18 = True
v_19 = gr_n_19
og_19 = noop_gr_19
ob_19 = gg_b_19
ot_19 = gg_t_19
rg_19 = False
rb_19 = False
rt_19 = False
st_19 = 0
w_19 = None
wd_19 = False
dv_19 = gr_n_19
act_19 = False
ag_19 = False
ab_19 = True
at_19 = True
v_20 = gr_n_20
og_20 = noop_gr_20
ob_20 = gg_b_20
ot_20 = gg_t_20
rg_20 = False
rb_20 = False
rt_20 = False
st_20 = 0
w_20 = None
wd_20 = False
v_21 = gr_n_21
og_21 = noop_gr_21
ob_21 = gg_b_21
ot_21 = gg_t_21
rg_21 = False
rb_21 = False
rt_21 = False
st_21 = 0
w_21 = None
wd_21 = False
v_22 = gr_n_22
og_22 = noop_gr_22
ob_22 = gg_b_22
ot_22 = gg_t_22
rg_22 = False
rb_22 = False
rt_22 = False
st_22 = 0
w_22 = None
wd_22 = False
dv_22 = gr_n_22
act_22 = False
ag_22 = False
ab_22 = True
at_22 = True
v_23 = gr_n_23
og_23 = noop_gr_23
ob_23 = gg_b_23
ot_23 = gg_t_23
rg_23 = False
rb_23 = False
rt_23 = False
st_23 = 0
w_23 = None
wd_23 = False
dv_23 = gr_n_23
act_23 = False
ag_23 = False
ab_23 = True
at_23 = True
v_24 = gr_n_24
og_24 = noop_gr_24
ob_24 = gg_b_24
ot_24 = gg_t_24
rg_24 = False
rb_24 = False
rt_24 = False
st_24 = 0
w_24 = None
wd_24 = False
v_25 = gr_n_25
og_25 = noop_gr_25
ob_25 = gg_b_25
ot_25 = gg_t_25
rg_25 = False
rb_25 = False
rt_25 = False
st_25 = 0
w_25 = None
wd_25 = False
v_26 = gr_n_26
og_26 = noop_gr_26
ob_26 = gg_b_26
ot_26 = gg_t_26
rg_26 = False
rb_26 = False
rt_26 = False
st_26 = 0
w_26 = None
wd_26 = False
dv_26 = gr_n_26
act_26 = False
ag_26 = False
ab_26 = True
at_26 = True
v_27 = gr_n_27
og_27 = noop_gr_27
ob_27 = gg_b_27
ot_27 = gg_t_27
rg_27 = False
rb_27 = False
rt_27 = False
st_27 = 0
w_27 = None
wd_27 = False
dv_27 = gr_n_27
act_27 = False
ag_27 = False
ab_27 = True
at_27 = True
v_28 = gr_n_28
og_28 = noop_gr_28
ob_28 = gg_b_28
ot_28 = gg_t_28
rg_28 = False
rb_28 = False
rt_28 = False
st_28 = 0
w_28 = None
wd_28 = False
v_29 = gr_n_29
og_29 = noop_gr_29
ob_29 = gg_b_29
ot_29 = gg_t_29
rg_29 = False
rb_29 = False
rt_29 = False
st_29 = 0
w_29 = None
wd_29 = False
v_30 = gr_n_30
og_30 = noop_gr_30
ob_30 = gg_b_30
ot_30 = gg_t_30
rg_30 = False
rb_30 = False
rt_30 = False
st_30 = 0
w_30 = None
wd_30 = False
dv_30 = gr_n_30
act_30 = False
ag_30 = False
ab_30 = True
at_30 = True
v_31 = gr_n_31
og_31 = noop_gr_31
ob_31 = gg_b_31
ot_31 = gg_t_31
rg_31 = False
rb_31 = False
rt_31 = False
st_31 = 0
w_31 = None
wd_31 = False
dv_31 = gr_n_31
act_31 = False
ag_31 = False
ab_31 = True
at_31 = True
v_32 = gr_n_32
og_32 = noop_gr_32
ob_32 = gg_b_32
ot_32 = gg_t_32
rg_32 = False
rb_32 = False
rt_32 = False
st_32 = 0
w_32 = None
wd_32 = False
v_33 = gr_n_33
og_33 = noop_gr_33
ob_33 = gg_b_33
ot_33 = gg_t_33
rg_33 = False
rb_33 = False
rt_33 = False
st_33 = 0
w_33 = None
wd_33 = False
v_34 = gr_n_34
og_34 = noop_gr_34
ob_34 = gg_b_34
ot_34 = gg_t_34
rg_34 = False
rb_34 = False
rt_34 = False
st_34 = 0
w_34 = None
wd_34 = False
dv_34 = gr_n_34
act_34 = False
ag_34 = False
ab_34 = True
at_34 = True
v_35 = gr_n_35
og_35 = noop_gr_35
ob_35 = gg_b_35
ot_35 = gg_t_35
rg_35 = False
rb_35 = False
rt_35 = False
st_35 = 0
w_35 = None
wd_35 = False
dv_35 = gr_n_35
act_35 = False
ag_35 = False
ab_35 = True
at_35 = True
v_36 = gr_n_36
og_36 = noop_gr_36
ob_36 = gg_b_36
ot_36 = gg_t_36
rg_36 = False
rb_36 = False
rt_36 = False
st_36 = 0
w_36 = None
wd_36 = False
v_37 = gr_n_37
og_37 = noop_gr_37
ob_37 = gg_b_37
ot_37 = gg_t_37
rg_37 = False
rb_37 = False
rt_37 = False
st_37 = 0
w_37 = None
wd_37 = False
v_38 = gr_n_38
og_38 = noop_gr_38
ob_38 = gg_b_38
ot_38 = gg_t_38
rg_38 = False
rb_38 = False
rt_38 = False
st_38 = 0
w_38 = None
wd_38 = False
dv_38 = gr_n_38
act_38 = False
ag_38 = False
ab_38 = True
at_38 = True
v_39 = gr_n_39
og_39 = noop_gr_39
ob_39 = gg_b_39
ot_39 = gg_t_39
rg_39 = False
rb_39 = False
rt_39 = False
st_39 = 0
w_39 = None
wd_39 = False
dv_39 = gr_n_39
act_39 = False
ag_39 = False
ab_39 = True
at_39 = True
v_40 = gr_n_40
og_40 = noop_gr_40
ob_40 = gg_b_40
ot_40 = gg_t_40
rg_40 = False
rb_40 = False
rt_40 = False
st_40 = 0
w_40 = None
wd_40 = False
v_41 = gr_n_41
og_41 = noop_gr_41
ob_41 = gg_b_41
ot_41 = gg_t_41
rg_41 = False
rb_41 = False
rt_41 = False
st_41 = 0
w_41 = None
wd_41 = False
v_42 = gr_n_42
og_42 = noop_gr_42
ob_42 = gg_b_42
ot_42 = gg_t_42
rg_42 = False
rb_42 = False
rt_42 = False
st_42 = 0
w_42 = None
wd_42 = False
dv_42 = gr_n_42
act_42 = False
ag_42 = False
ab_42 = True
at_42 = True
v_43 = gr_n_43
og_43 = noop_gr_43
ob_43 = gg_b_43
ot_43 = gg_t_43
rg_43 = False
rb_43 = False
rt_43 = False
st_43 = 0
w_43 = None
wd_43 = False
dv_43 = gr_n_43
act_43 = False
ag_43 = False
ab_43 = True
at_43 = True
v_44 = gr_n_44
og_44 = noop_gr_44
ob_44 = gg_b_44
ot_44 = gg_t_44
rg_44 = False
rb_44 = False
rt_44 = False
st_44 = 0
w_44 = None
wd_44 = False
v_45 = gr_n_45
og_45 = noop_gr_45
ob_45 = gg_b_45
ot_45 = gg_t_45
rg_45 = False
rb_45 = False
rt_45 = False
st_45 = 0
w_45 = None
wd_45 = False
v_46 = gr_n_46
og_46 = noop_gr_46
ob_46 = gg_b_46
ot_46 = gg_t_46
rg_46 = False
rb_46 = False
rt_46 = False
st_46 = 0
w_46 = None
wd_46 = False
dv_46 = gr_n_46
act_46 = False
ag_46 = False
ab_46 = True
at_46 = True
v_47 = gr_n_47
og_47 = noop_gr_47
ob_47 = gg_b_47
ot_47 = gg_t_47
rg_47 = False
rb_47 = False
rt_47 = False
st_47 = 0
w_47 = None
wd_47 = False
dv_47 = gr_n_47
act_47 = False
ag_47 = False
ab_47 = True
at_47 = True
v_48 = gr_n_48
og_48 = noop_gr_48
ob_48 = gg_b_48
ot_48 = gg_t_48
rg_48 = False
rb_48 = False
rt_48 = False
st_48 = 0
w_48 = None
wd_48 = False
v_49 = gr_n_49
og_49 = noop_gr_49
ob_49 = gg_b_49
ot_49 = gg_t_49
rg_49 = False
rb_49 = False
rt_49 = False
st_49 = 0
w_49 = None
wd_49 = False
v_50 = gr_n_50
og_50 = noop_gr_50
ob_50 = gg_b_50
ot_50 = gg_t_50
rg_50 = False
rb_50 = False
rt_50 = False
st_50 = 0
w_50 = None
wd_50 = False
dv_50 = gr_n_50
act_50 = False
ag_50 = False
ab_50 = True
at_50 = True
v_51 = gr_n_51
og_51 = noop_gr_51
ob_51 = gg_b_51
ot_51 = gg_t_51
rg_51 = False
rb_51 = False
rt_51 = False
st_51 = 0
w_51 = None
wd_51 = False
dv_51 = gr_n_51
act_51 = False
ag_51 = False
ab_51 = True
at_51 = True
v_52 = gr_n_52
og_52 = noop_gr_52
ob_52 = gg_b_52
ot_52 = gg_t_52
rg_52 = False
rb_52 = False
rt_52 = False
st_52 = 0
w_52 = None
wd_52 = False
v_53 = gr_n_53
og_53 = noop_gr_53
ob_53 = gg_b_53
ot_53 = gg_t_53
rg_53 = False
rb_53 = False
rt_53 = False
st_53 = 0
w_53 = None
wd_53 = False
v_54 = gr_n_54
og_54 = noop_gr_54
ob_54 = gg_b_54
ot_54 = gg_t_54
rg_54 = False
rb_54 = False
rt_54 = False
st_54 = 0
w_54 = None
wd_54 = False
dv_54 = gr_n_54
act_54 = False
ag_54 = False
ab_54 = True
at_54 = True
v_55 = gr_n_55
og_55 = noop_gr_55
ob_55 = gg_b_55
ot_55 = gg_t_55
rg_55 = False
rb_55 = False
rt_55 = False
st_55 = 0
w_55 = None
wd_55 = False
dv_55 = gr_n_55
act_55 = False
ag_55 = False
ab_55 = True
at_55 = True
v_56 = gr_n_56
og_56 = noop_gr_56
ob_56 = gg_b_56
ot_56 = gg_t_56
rg_56 = False
rb_56 = False
rt_56 = False
st_56 = 0
w_56 = None
wd_56 = False
v_57 = gr_n_57
og_57 = noop_gr_57
ob_57 = gg_b_57
ot_57 = gg_t_57
rg_57 = False
rb_57 = False
rt_57 = False
st_57 = 0
w_57 = None
wd_57 = False
v_58 = gr_n_58
og_58 = noop_gr_58
ob_58 = gg_b_58
ot_58 = gg_t_58
rg_58 = False
rb_58 = False
rt_58 = False
st_58 = 0
w_58 = None
wd_58 = False
dv_58 = gr_n_58
act_58 = False
ag_58 = False
ab_58 = True
at_58 = True
v_59 = gr_n_59
og_59 = noop_gr_59
ob_59 = gg_b_59
ot_59 = gg_t_59
rg_59 = False
rb_59 = False
rt_59 = False
st_59 = 0
w_59 = None
wd_59 = False
dv_59 = gr_n_59
act_59 = False
ag_59 = False
ab_59 = True
at_59 = True
v_60 = gr_n_60
og_60 = noop_gr_60
ob_60 = gg_b_60
ot_60 = gg_t_60
rg_60 = False
rb_60 = False
rt_60 = False
st_60 = 0
w_60 = None
wd_60 = False
v_61 = gr_n_61
og_61 = noop_gr_61
ob_61 = gg_b_61
ot_61 = gg_t_61
rg_61 = False
rb_61 = False
rt_61 = False
st_61 = 0
w_61 = None
wd_61 = False
v_62 = gr_n_62
og_62 = noop_gr_62
ob_62 = gg_b_62
ot_62 = gg_t_62
rg_62 = False
rb_62 = False
rt_62 = False
st_62 = 0
w_62 = None
wd_62 = False
dv_62 = gr_n_62
act_62 = False
ag_62 = False
ab_62 = True
at_62 = True
v_63 = gr_n_63
og_63 = noop_gr_63
ob_63 = gg_b_63
ot_63 = gg_t_63
rg_63 = False
rb_63 = False
rt_63 = False
st_63 = 0
w_63 = None
wd_63 = False
dv_63 = gr_n_63
act_63 = False
ag_63 = False
ab_63 = True
at_63 = True

def count_active():
    return (st_0 == 1) + (st_1 == 1) + (st_2 == 1) + (st_3 == 1) + (st_4 == 1) + (st_5 == 1) + (st_6 == 1) + (st_7 == 1) + (st_8 == 1) + (st_9 == 1) + (st_10 == 1) + (st_11 == 1) + (st_12 == 1) + (st_13 == 1) + (st_14 == 1) + (st_15 == 1) + (st_16 == 1) + (st_17 == 1) + (st_18 == 1) + (st_19 == 1) + (st_20 == 1) + (st_21 == 1) + (st_22 == 1) + (st_23 == 1) + (st_24 == 1) + (st_25 == 1) + (st_26 == 1) + (st_27 == 1) + (st_28 == 1) + (st_29 == 1) + (st_30 == 1) + (st_31 == 1) + (st_32 == 1) + (st_33 == 1) + (st_34 == 1) + (st_35 == 1) + (st_36 == 1) + (st_37 == 1) + (st_38 == 1) + (st_39 == 1) + (st_40 == 1) + (st_41 == 1) + (st_42 == 1) + (st_43 == 1) + (st_44 == 1) + (st_45 == 1) + (st_46 == 1) + (st_47 == 1) + (st_48 == 1) + (st_49 == 1) + (st_50 == 1) + (st_51 == 1) + (st_52 == 1) + (st_53 == 1) + (st_54 == 1) + (st_55 == 1) + (st_56 == 1) + (st_57 == 1) + (st_58 == 1) + (st_59 == 1) + (st_60 == 1) + (st_61 == 1) + (st_62 == 1) + (st_63 == 1)

if __name__ == "__main__":
    lb_carrots_single()
