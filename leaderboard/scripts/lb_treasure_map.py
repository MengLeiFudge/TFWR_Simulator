from __builtins__ import *
# 完整轮时间：21.051 秒（Rust 随机 286 轮；C# 随机 289 轮 21.268 秒；2026-12-23 v9 64 格平面状态机 + 0t 标量移层 + 延续队列 BFS，已压进 +10% 线）。
# 生成自：leaderboard/research/lb_treasure_map/treasure_map_gen.py
# 生成配置：leaderboard/research/lb_treasure_map/lb_treasure_map.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def lb_treasure_map():
    global state
    global cur_s6
    global cur_s7
    BASALT = Grounds.Basalt
    TMAP = Grounds.Treasure_Map
    GOLD = Items.Gold
    move(East)
    move(North)
    move(East)
    move(North)
    move(East)
    move(North)
    is_fresh = True
    base_z = 0
    while True:
        if is_fresh:
            dig()
        while get_ground_type() != BASALT:
            dig()
        pos = measure()
        state, cur_s6, cur_s7, fwalk = fresh_info[pos]
        if is_fresh:
            fwalk()
        else:
            tx, ty = pos
            tunnel_reuse(tx, ty, base_z)
        dig()
        while get_ground_type() != TMAP:
            dig()
        path = measure()
        pl = len(path)
        rem16 = 114984 - num_items(GOLD)
        if pl * 16 < rem16:
            if rem16 > 22984:
                if pl < 530:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            elif rem16 > 18984:
                if pl < 500:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            elif rem16 > 12984:
                if pl < 380:
                    clear()
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    move(East)
                    move(North)
                    is_fresh = True
                    base_z = 0
                    continue
            else:
                clear()
                move(East)
                move(North)
                move(East)
                move(North)
                move(East)
                move(North)
                is_fresh = True
                base_z = 0
                continue
        for letter in path:
            state[letter]()
        dig()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s6()
        dig()
        shift_in()
        cur_s7()
        dig()
        shift_in()
        cur_s7()
        dig()
        harvest()
        if num_items(GOLD) >= 115000:
            return
        z_abs = -get_pos_z()
        z_rel = z_abs % 16
        if z_rel >= 14:
            cx = get_pos_x()
            cy = get_pos_y()
            if cx < 3:
                db = 3 - cx
            elif cx > 4:
                db = cx - 4
            else:
                db = 0
            if cy < 3:
                db += 3 - cy
            elif cy > 4:
                db += cy - 4
            if z_rel == 15:
                if db <= 2:
                    is_fresh = False
                    base_z = z_abs - 3
                    continue
            elif db <= 1:
                is_fresh = False
                base_z = z_abs - 3
                continue
        clear()
        move(East)
        move(North)
        move(East)
        move(North)
        move(East)
        move(North)
        is_fresh = True
        base_z = 0


def tunnel_reuse(tx, ty, base_z):
    x = get_pos_x()
    y = get_pos_y()
    dx = tx - x
    dy = ty - y
    if dx >= 0:
        adx = dx
        hx = East
    else:
        adx = -dx
        hx = West
    if dy >= 0:
        ady = dy
        hy = North
    else:
        ady = -dy
        hy = South
    nd = adx + ady
    if not nd:
        return
    if nd == 1:
        if adx:
            move(hx)
        else:
            move(hy)
        return
    dz = -get_pos_z() - base_z
    if adx > 4:
        tdx = 8 - adx
        thx = West
        if hx == West:
            thx = East
    else:
        tdx = adx
        thx = hx
    if ady > 4:
        tdy = 8 - ady
        thy = South
        if hy == South:
            thy = North
    else:
        tdy = ady
        thy = hy
    if nd * 675 < (tdx + tdy) * 200 + dz * 475:
        left = nd
        for _ in range(adx):
            move(hx)
            left -= 1
            if left:
                dig()
        for _ in range(ady):
            move(hy)
            left -= 1
            if left:
                dig()
    else:
        for _ in range(tdx):
            move(thx)
        for _ in range(tdy):
            move(thy)


state = None
cur_s6 = None
cur_s7 = None
head = None
tail_set = None
o_0 = False
o_1 = False
o_2 = False
o_3 = False
o_4 = False
o_5 = False
o_6 = False
o_7 = False
o_8 = False
o_9 = False
o_10 = False
o_11 = False
o_12 = False
o_13 = False
o_14 = False
o_15 = False
o_16 = False
o_17 = False
o_18 = False
o_19 = False
o_20 = False
o_21 = False
o_22 = False
o_23 = False
o_24 = False
o_25 = False
o_26 = False
o_27 = False
o_28 = False
o_29 = False
o_30 = False
o_31 = False
o_32 = False
o_33 = False
o_34 = False
o_35 = False
o_36 = False
o_37 = False
o_38 = False
o_39 = False
o_40 = False
o_41 = False
o_42 = False
o_43 = False
o_44 = False
o_45 = False
o_46 = False
o_47 = False
o_48 = False
o_49 = False
o_50 = False
o_51 = False
o_52 = False
o_53 = False
o_54 = False
o_55 = False
o_56 = False
o_57 = False
o_58 = False
o_59 = False
o_60 = False
o_61 = False
o_62 = False
o_63 = False
b_0 = False
b_1 = False
b_2 = False
b_3 = False
b_4 = False
b_5 = False
b_6 = False
b_7 = False
b_8 = False
b_9 = False
b_10 = False
b_11 = False
b_12 = False
b_13 = False
b_14 = False
b_15 = False
b_16 = False
b_17 = False
b_18 = False
b_19 = False
b_20 = False
b_21 = False
b_22 = False
b_23 = False
b_24 = False
b_25 = False
b_26 = False
b_27 = False
b_28 = False
b_29 = False
b_30 = False
b_31 = False
b_32 = False
b_33 = False
b_34 = False
b_35 = False
b_36 = False
b_37 = False
b_38 = False
b_39 = False
b_40 = False
b_41 = False
b_42 = False
b_43 = False
b_44 = False
b_45 = False
b_46 = False
b_47 = False
b_48 = False
b_49 = False
b_50 = False
b_51 = False
b_52 = False
b_53 = False
b_54 = False
b_55 = False
b_56 = False
b_57 = False
b_58 = False
b_59 = False
b_60 = False
b_61 = False
b_62 = False
b_63 = False
t_0 = False
t_1 = False
t_2 = False
t_3 = False
t_4 = False
t_5 = False
t_6 = False
t_7 = False
t_8 = False
t_9 = False
t_10 = False
t_11 = False
t_12 = False
t_13 = False
t_14 = False
t_15 = False
t_16 = False
t_17 = False
t_18 = False
t_19 = False
t_20 = False
t_21 = False
t_22 = False
t_23 = False
t_24 = False
t_25 = False
t_26 = False
t_27 = False
t_28 = False
t_29 = False
t_30 = False
t_31 = False
t_32 = False
t_33 = False
t_34 = False
t_35 = False
t_36 = False
t_37 = False
t_38 = False
t_39 = False
t_40 = False
t_41 = False
t_42 = False
t_43 = False
t_44 = False
t_45 = False
t_46 = False
t_47 = False
t_48 = False
t_49 = False
t_50 = False
t_51 = False
t_52 = False
t_53 = False
t_54 = False
t_55 = False
t_56 = False
t_57 = False
t_58 = False
t_59 = False
t_60 = False
t_61 = False
t_62 = False
t_63 = False
l4_0 = False
l4_1 = False
l4_2 = False
l4_3 = False
l4_4 = False
l4_5 = False
l4_6 = False
l4_7 = False
l4_8 = False
l4_9 = False
l4_10 = False
l4_11 = False
l4_12 = False
l4_13 = False
l4_14 = False
l4_15 = False
l4_16 = False
l4_17 = False
l4_18 = False
l4_19 = False
l4_20 = False
l4_21 = False
l4_22 = False
l4_23 = False
l4_24 = False
l4_25 = False
l4_26 = False
l4_27 = False
l4_28 = False
l4_29 = False
l4_30 = False
l4_31 = False
l4_32 = False
l4_33 = False
l4_34 = False
l4_35 = False
l4_36 = False
l4_37 = False
l4_38 = False
l4_39 = False
l4_40 = False
l4_41 = False
l4_42 = False
l4_43 = False
l4_44 = False
l4_45 = False
l4_46 = False
l4_47 = False
l4_48 = False
l4_49 = False
l4_50 = False
l4_51 = False
l4_52 = False
l4_53 = False
l4_54 = False
l4_55 = False
l4_56 = False
l4_57 = False
l4_58 = False
l4_59 = False
l4_60 = False
l4_61 = False
l4_62 = False
l4_63 = False
l5_0 = False
l5_1 = False
l5_2 = False
l5_3 = False
l5_4 = False
l5_5 = False
l5_6 = False
l5_7 = False
l5_8 = False
l5_9 = False
l5_10 = False
l5_11 = False
l5_12 = False
l5_13 = False
l5_14 = False
l5_15 = False
l5_16 = False
l5_17 = False
l5_18 = False
l5_19 = False
l5_20 = False
l5_21 = False
l5_22 = False
l5_23 = False
l5_24 = False
l5_25 = False
l5_26 = False
l5_27 = False
l5_28 = False
l5_29 = False
l5_30 = False
l5_31 = False
l5_32 = False
l5_33 = False
l5_34 = False
l5_35 = False
l5_36 = False
l5_37 = False
l5_38 = False
l5_39 = False
l5_40 = False
l5_41 = False
l5_42 = False
l5_43 = False
l5_44 = False
l5_45 = False
l5_46 = False
l5_47 = False
l5_48 = False
l5_49 = False
l5_50 = False
l5_51 = False
l5_52 = False
l5_53 = False
l5_54 = False
l5_55 = False
l5_56 = False
l5_57 = False
l5_58 = False
l5_59 = False
l5_60 = False
l5_61 = False
l5_62 = False
l5_63 = False
l6_0 = False
l6_1 = False
l6_2 = False
l6_3 = False
l6_4 = False
l6_5 = False
l6_6 = False
l6_7 = False
l6_8 = False
l6_9 = False
l6_10 = False
l6_11 = False
l6_12 = False
l6_13 = False
l6_14 = False
l6_15 = False
l6_16 = False
l6_17 = False
l6_18 = False
l6_19 = False
l6_20 = False
l6_21 = False
l6_22 = False
l6_23 = False
l6_24 = False
l6_25 = False
l6_26 = False
l6_27 = False
l6_28 = False
l6_29 = False
l6_30 = False
l6_31 = False
l6_32 = False
l6_33 = False
l6_34 = False
l6_35 = False
l6_36 = False
l6_37 = False
l6_38 = False
l6_39 = False
l6_40 = False
l6_41 = False
l6_42 = False
l6_43 = False
l6_44 = False
l6_45 = False
l6_46 = False
l6_47 = False
l6_48 = False
l6_49 = False
l6_50 = False
l6_51 = False
l6_52 = False
l6_53 = False
l6_54 = False
l6_55 = False
l6_56 = False
l6_57 = False
l6_58 = False
l6_59 = False
l6_60 = False
l6_61 = False
l6_62 = False
l6_63 = False
l7_0 = False
l7_1 = False
l7_2 = False
l7_3 = False
l7_4 = False
l7_5 = False
l7_6 = False
l7_7 = False
l7_8 = False
l7_9 = False
l7_10 = False
l7_11 = False
l7_12 = False
l7_13 = False
l7_14 = False
l7_15 = False
l7_16 = False
l7_17 = False
l7_18 = False
l7_19 = False
l7_20 = False
l7_21 = False
l7_22 = False
l7_23 = False
l7_24 = False
l7_25 = False
l7_26 = False
l7_27 = False
l7_28 = False
l7_29 = False
l7_30 = False
l7_31 = False
l7_32 = False
l7_33 = False
l7_34 = False
l7_35 = False
l7_36 = False
l7_37 = False
l7_38 = False
l7_39 = False
l7_40 = False
l7_41 = False
l7_42 = False
l7_43 = False
l7_44 = False
l7_45 = False
l7_46 = False
l7_47 = False
l7_48 = False
l7_49 = False
l7_50 = False
l7_51 = False
l7_52 = False
l7_53 = False
l7_54 = False
l7_55 = False
l7_56 = False
l7_57 = False
l7_58 = False
l7_59 = False
l7_60 = False
l7_61 = False
l7_62 = False
l7_63 = False
l8_0 = False
l8_1 = False
l8_2 = False
l8_3 = False
l8_4 = False
l8_5 = False
l8_6 = False
l8_7 = False
l8_8 = False
l8_9 = False
l8_10 = False
l8_11 = False
l8_12 = False
l8_13 = False
l8_14 = False
l8_15 = False
l8_16 = False
l8_17 = False
l8_18 = False
l8_19 = False
l8_20 = False
l8_21 = False
l8_22 = False
l8_23 = False
l8_24 = False
l8_25 = False
l8_26 = False
l8_27 = False
l8_28 = False
l8_29 = False
l8_30 = False
l8_31 = False
l8_32 = False
l8_33 = False
l8_34 = False
l8_35 = False
l8_36 = False
l8_37 = False
l8_38 = False
l8_39 = False
l8_40 = False
l8_41 = False
l8_42 = False
l8_43 = False
l8_44 = False
l8_45 = False
l8_46 = False
l8_47 = False
l8_48 = False
l8_49 = False
l8_50 = False
l8_51 = False
l8_52 = False
l8_53 = False
l8_54 = False
l8_55 = False
l8_56 = False
l8_57 = False
l8_58 = False
l8_59 = False
l8_60 = False
l8_61 = False
l8_62 = False
l8_63 = False
v_0 = False
v_1 = False
v_2 = False
v_3 = False
v_4 = False
v_5 = False
v_6 = False
v_7 = False
v_8 = False
v_9 = False
v_10 = False
v_11 = False
v_12 = False
v_13 = False
v_14 = False
v_15 = False
v_16 = False
v_17 = False
v_18 = False
v_19 = False
v_20 = False
v_21 = False
v_22 = False
v_23 = False
v_24 = False
v_25 = False
v_26 = False
v_27 = False
v_28 = False
v_29 = False
v_30 = False
v_31 = False
v_32 = False
v_33 = False
v_34 = False
v_35 = False
v_36 = False
v_37 = False
v_38 = False
v_39 = False
v_40 = False
v_41 = False
v_42 = False
v_43 = False
v_44 = False
v_45 = False
v_46 = False
v_47 = False
v_48 = False
v_49 = False
v_50 = False
v_51 = False
v_52 = False
v_53 = False
v_54 = False
v_55 = False
v_56 = False
v_57 = False
v_58 = False
v_59 = False
v_60 = False
v_61 = False
v_62 = False
v_63 = False
w_0 = None
w_1 = None
w_2 = None
w_3 = None
w_4 = None
w_5 = None
w_6 = None
w_7 = None
w_8 = None
w_9 = None
w_10 = None
w_11 = None
w_12 = None
w_13 = None
w_14 = None
w_15 = None
w_16 = None
w_17 = None
w_18 = None
w_19 = None
w_20 = None
w_21 = None
w_22 = None
w_23 = None
w_24 = None
w_25 = None
w_26 = None
w_27 = None
w_28 = None
w_29 = None
w_30 = None
w_31 = None
w_32 = None
w_33 = None
w_34 = None
w_35 = None
w_36 = None
w_37 = None
w_38 = None
w_39 = None
w_40 = None
w_41 = None
w_42 = None
w_43 = None
w_44 = None
w_45 = None
w_46 = None
w_47 = None
w_48 = None
w_49 = None
w_50 = None
w_51 = None
w_52 = None
w_53 = None
w_54 = None
w_55 = None
w_56 = None
w_57 = None
w_58 = None
w_59 = None
w_60 = None
w_61 = None
w_62 = None
w_63 = None
p_0 = None
p_1 = None
p_2 = None
p_3 = None
p_4 = None
p_5 = None
p_6 = None
p_7 = None
p_8 = None
p_9 = None
p_10 = None
p_11 = None
p_12 = None
p_13 = None
p_14 = None
p_15 = None
p_16 = None
p_17 = None
p_18 = None
p_19 = None
p_20 = None
p_21 = None
p_22 = None
p_23 = None
p_24 = None
p_25 = None
p_26 = None
p_27 = None
p_28 = None
p_29 = None
p_30 = None
p_31 = None
p_32 = None
p_33 = None
p_34 = None
p_35 = None
p_36 = None
p_37 = None
p_38 = None
p_39 = None
p_40 = None
p_41 = None
p_42 = None
p_43 = None
p_44 = None
p_45 = None
p_46 = None
p_47 = None
p_48 = None
p_49 = None
p_50 = None
p_51 = None
p_52 = None
p_53 = None
p_54 = None
p_55 = None
p_56 = None
p_57 = None
p_58 = None
p_59 = None
p_60 = None
p_61 = None
p_62 = None
p_63 = None
dr_0 = None
dr_1 = None
dr_2 = None
dr_3 = None
dr_4 = None
dr_5 = None
dr_6 = None
dr_7 = None
dr_8 = None
dr_9 = None
dr_10 = None
dr_11 = None
dr_12 = None
dr_13 = None
dr_14 = None
dr_15 = None
dr_16 = None
dr_17 = None
dr_18 = None
dr_19 = None
dr_20 = None
dr_21 = None
dr_22 = None
dr_23 = None
dr_24 = None
dr_25 = None
dr_26 = None
dr_27 = None
dr_28 = None
dr_29 = None
dr_30 = None
dr_31 = None
dr_32 = None
dr_33 = None
dr_34 = None
dr_35 = None
dr_36 = None
dr_37 = None
dr_38 = None
dr_39 = None
dr_40 = None
dr_41 = None
dr_42 = None
dr_43 = None
dr_44 = None
dr_45 = None
dr_46 = None
dr_47 = None
dr_48 = None
dr_49 = None
dr_50 = None
dr_51 = None
dr_52 = None
dr_53 = None
dr_54 = None
dr_55 = None
dr_56 = None
dr_57 = None
dr_58 = None
dr_59 = None
dr_60 = None
dr_61 = None
dr_62 = None
dr_63 = None
nxt_0 = None
nxt_1 = None
nxt_2 = None
nxt_3 = None
nxt_4 = None
nxt_5 = None
nxt_6 = None
nxt_7 = None
nxt_8 = None
nxt_9 = None
nxt_10 = None
nxt_11 = None
nxt_12 = None
nxt_13 = None
nxt_14 = None
nxt_15 = None
nxt_16 = None
nxt_17 = None
nxt_18 = None
nxt_19 = None
nxt_20 = None
nxt_21 = None
nxt_22 = None
nxt_23 = None
nxt_24 = None
nxt_25 = None
nxt_26 = None
nxt_27 = None
nxt_28 = None
nxt_29 = None
nxt_30 = None
nxt_31 = None
nxt_32 = None
nxt_33 = None
nxt_34 = None
nxt_35 = None
nxt_36 = None
nxt_37 = None
nxt_38 = None
nxt_39 = None
nxt_40 = None
nxt_41 = None
nxt_42 = None
nxt_43 = None
nxt_44 = None
nxt_45 = None
nxt_46 = None
nxt_47 = None
nxt_48 = None
nxt_49 = None
nxt_50 = None
nxt_51 = None
nxt_52 = None
nxt_53 = None
nxt_54 = None
nxt_55 = None
nxt_56 = None
nxt_57 = None
nxt_58 = None
nxt_59 = None
nxt_60 = None
nxt_61 = None
nxt_62 = None
nxt_63 = None

def shift_in():
    global o_0
    global o_1
    global o_2
    global o_3
    global o_4
    global o_5
    global o_6
    global o_7
    global o_8
    global o_9
    global o_10
    global o_11
    global o_12
    global o_13
    global o_14
    global o_15
    global o_16
    global o_17
    global o_18
    global o_19
    global o_20
    global o_21
    global o_22
    global o_23
    global o_24
    global o_25
    global o_26
    global o_27
    global o_28
    global o_29
    global o_30
    global o_31
    global o_32
    global o_33
    global o_34
    global o_35
    global o_36
    global o_37
    global o_38
    global o_39
    global o_40
    global o_41
    global o_42
    global o_43
    global o_44
    global o_45
    global o_46
    global o_47
    global o_48
    global o_49
    global o_50
    global o_51
    global o_52
    global o_53
    global o_54
    global o_55
    global o_56
    global o_57
    global o_58
    global o_59
    global o_60
    global o_61
    global o_62
    global o_63
    global b_0
    global b_1
    global b_2
    global b_3
    global b_4
    global b_5
    global b_6
    global b_7
    global b_8
    global b_9
    global b_10
    global b_11
    global b_12
    global b_13
    global b_14
    global b_15
    global b_16
    global b_17
    global b_18
    global b_19
    global b_20
    global b_21
    global b_22
    global b_23
    global b_24
    global b_25
    global b_26
    global b_27
    global b_28
    global b_29
    global b_30
    global b_31
    global b_32
    global b_33
    global b_34
    global b_35
    global b_36
    global b_37
    global b_38
    global b_39
    global b_40
    global b_41
    global b_42
    global b_43
    global b_44
    global b_45
    global b_46
    global b_47
    global b_48
    global b_49
    global b_50
    global b_51
    global b_52
    global b_53
    global b_54
    global b_55
    global b_56
    global b_57
    global b_58
    global b_59
    global b_60
    global b_61
    global b_62
    global b_63
    global t_0
    global t_1
    global t_2
    global t_3
    global t_4
    global t_5
    global t_6
    global t_7
    global t_8
    global t_9
    global t_10
    global t_11
    global t_12
    global t_13
    global t_14
    global t_15
    global t_16
    global t_17
    global t_18
    global t_19
    global t_20
    global t_21
    global t_22
    global t_23
    global t_24
    global t_25
    global t_26
    global t_27
    global t_28
    global t_29
    global t_30
    global t_31
    global t_32
    global t_33
    global t_34
    global t_35
    global t_36
    global t_37
    global t_38
    global t_39
    global t_40
    global t_41
    global t_42
    global t_43
    global t_44
    global t_45
    global t_46
    global t_47
    global t_48
    global t_49
    global t_50
    global t_51
    global t_52
    global t_53
    global t_54
    global t_55
    global t_56
    global t_57
    global t_58
    global t_59
    global t_60
    global t_61
    global t_62
    global t_63
    global l4_0
    global l4_1
    global l4_2
    global l4_3
    global l4_4
    global l4_5
    global l4_6
    global l4_7
    global l4_8
    global l4_9
    global l4_10
    global l4_11
    global l4_12
    global l4_13
    global l4_14
    global l4_15
    global l4_16
    global l4_17
    global l4_18
    global l4_19
    global l4_20
    global l4_21
    global l4_22
    global l4_23
    global l4_24
    global l4_25
    global l4_26
    global l4_27
    global l4_28
    global l4_29
    global l4_30
    global l4_31
    global l4_32
    global l4_33
    global l4_34
    global l4_35
    global l4_36
    global l4_37
    global l4_38
    global l4_39
    global l4_40
    global l4_41
    global l4_42
    global l4_43
    global l4_44
    global l4_45
    global l4_46
    global l4_47
    global l4_48
    global l4_49
    global l4_50
    global l4_51
    global l4_52
    global l4_53
    global l4_54
    global l4_55
    global l4_56
    global l4_57
    global l4_58
    global l4_59
    global l4_60
    global l4_61
    global l4_62
    global l4_63
    global l5_0
    global l5_1
    global l5_2
    global l5_3
    global l5_4
    global l5_5
    global l5_6
    global l5_7
    global l5_8
    global l5_9
    global l5_10
    global l5_11
    global l5_12
    global l5_13
    global l5_14
    global l5_15
    global l5_16
    global l5_17
    global l5_18
    global l5_19
    global l5_20
    global l5_21
    global l5_22
    global l5_23
    global l5_24
    global l5_25
    global l5_26
    global l5_27
    global l5_28
    global l5_29
    global l5_30
    global l5_31
    global l5_32
    global l5_33
    global l5_34
    global l5_35
    global l5_36
    global l5_37
    global l5_38
    global l5_39
    global l5_40
    global l5_41
    global l5_42
    global l5_43
    global l5_44
    global l5_45
    global l5_46
    global l5_47
    global l5_48
    global l5_49
    global l5_50
    global l5_51
    global l5_52
    global l5_53
    global l5_54
    global l5_55
    global l5_56
    global l5_57
    global l5_58
    global l5_59
    global l5_60
    global l5_61
    global l5_62
    global l5_63
    global l6_0
    global l6_1
    global l6_2
    global l6_3
    global l6_4
    global l6_5
    global l6_6
    global l6_7
    global l6_8
    global l6_9
    global l6_10
    global l6_11
    global l6_12
    global l6_13
    global l6_14
    global l6_15
    global l6_16
    global l6_17
    global l6_18
    global l6_19
    global l6_20
    global l6_21
    global l6_22
    global l6_23
    global l6_24
    global l6_25
    global l6_26
    global l6_27
    global l6_28
    global l6_29
    global l6_30
    global l6_31
    global l6_32
    global l6_33
    global l6_34
    global l6_35
    global l6_36
    global l6_37
    global l6_38
    global l6_39
    global l6_40
    global l6_41
    global l6_42
    global l6_43
    global l6_44
    global l6_45
    global l6_46
    global l6_47
    global l6_48
    global l6_49
    global l6_50
    global l6_51
    global l6_52
    global l6_53
    global l6_54
    global l6_55
    global l6_56
    global l6_57
    global l6_58
    global l6_59
    global l6_60
    global l6_61
    global l6_62
    global l6_63
    global l7_0
    global l7_1
    global l7_2
    global l7_3
    global l7_4
    global l7_5
    global l7_6
    global l7_7
    global l7_8
    global l7_9
    global l7_10
    global l7_11
    global l7_12
    global l7_13
    global l7_14
    global l7_15
    global l7_16
    global l7_17
    global l7_18
    global l7_19
    global l7_20
    global l7_21
    global l7_22
    global l7_23
    global l7_24
    global l7_25
    global l7_26
    global l7_27
    global l7_28
    global l7_29
    global l7_30
    global l7_31
    global l7_32
    global l7_33
    global l7_34
    global l7_35
    global l7_36
    global l7_37
    global l7_38
    global l7_39
    global l7_40
    global l7_41
    global l7_42
    global l7_43
    global l7_44
    global l7_45
    global l7_46
    global l7_47
    global l7_48
    global l7_49
    global l7_50
    global l7_51
    global l7_52
    global l7_53
    global l7_54
    global l7_55
    global l7_56
    global l7_57
    global l7_58
    global l7_59
    global l7_60
    global l7_61
    global l7_62
    global l7_63
    global l8_0
    global l8_1
    global l8_2
    global l8_3
    global l8_4
    global l8_5
    global l8_6
    global l8_7
    global l8_8
    global l8_9
    global l8_10
    global l8_11
    global l8_12
    global l8_13
    global l8_14
    global l8_15
    global l8_16
    global l8_17
    global l8_18
    global l8_19
    global l8_20
    global l8_21
    global l8_22
    global l8_23
    global l8_24
    global l8_25
    global l8_26
    global l8_27
    global l8_28
    global l8_29
    global l8_30
    global l8_31
    global l8_32
    global l8_33
    global l8_34
    global l8_35
    global l8_36
    global l8_37
    global l8_38
    global l8_39
    global l8_40
    global l8_41
    global l8_42
    global l8_43
    global l8_44
    global l8_45
    global l8_46
    global l8_47
    global l8_48
    global l8_49
    global l8_50
    global l8_51
    global l8_52
    global l8_53
    global l8_54
    global l8_55
    global l8_56
    global l8_57
    global l8_58
    global l8_59
    global l8_60
    global l8_61
    global l8_62
    global l8_63
    global v_0
    global v_1
    global v_2
    global v_3
    global v_4
    global v_5
    global v_6
    global v_7
    global v_8
    global v_9
    global v_10
    global v_11
    global v_12
    global v_13
    global v_14
    global v_15
    global v_16
    global v_17
    global v_18
    global v_19
    global v_20
    global v_21
    global v_22
    global v_23
    global v_24
    global v_25
    global v_26
    global v_27
    global v_28
    global v_29
    global v_30
    global v_31
    global v_32
    global v_33
    global v_34
    global v_35
    global v_36
    global v_37
    global v_38
    global v_39
    global v_40
    global v_41
    global v_42
    global v_43
    global v_44
    global v_45
    global v_46
    global v_47
    global v_48
    global v_49
    global v_50
    global v_51
    global v_52
    global v_53
    global v_54
    global v_55
    global v_56
    global v_57
    global v_58
    global v_59
    global v_60
    global v_61
    global v_62
    global v_63
    o_0 = b_0
    b_0 = t_0
    t_0 = l4_0
    l4_0 = l5_0
    l5_0 = l6_0
    l6_0 = l7_0
    l7_0 = l8_0
    l8_0 = v_0
    v_0 = False
    o_1 = b_1
    b_1 = t_1
    t_1 = l4_1
    l4_1 = l5_1
    l5_1 = l6_1
    l6_1 = l7_1
    l7_1 = l8_1
    l8_1 = v_1
    v_1 = False
    o_2 = b_2
    b_2 = t_2
    t_2 = l4_2
    l4_2 = l5_2
    l5_2 = l6_2
    l6_2 = l7_2
    l7_2 = l8_2
    l8_2 = v_2
    v_2 = False
    o_3 = b_3
    b_3 = t_3
    t_3 = l4_3
    l4_3 = l5_3
    l5_3 = l6_3
    l6_3 = l7_3
    l7_3 = l8_3
    l8_3 = v_3
    v_3 = False
    o_4 = b_4
    b_4 = t_4
    t_4 = l4_4
    l4_4 = l5_4
    l5_4 = l6_4
    l6_4 = l7_4
    l7_4 = l8_4
    l8_4 = v_4
    v_4 = False
    o_5 = b_5
    b_5 = t_5
    t_5 = l4_5
    l4_5 = l5_5
    l5_5 = l6_5
    l6_5 = l7_5
    l7_5 = l8_5
    l8_5 = v_5
    v_5 = False
    o_6 = b_6
    b_6 = t_6
    t_6 = l4_6
    l4_6 = l5_6
    l5_6 = l6_6
    l6_6 = l7_6
    l7_6 = l8_6
    l8_6 = v_6
    v_6 = False
    o_7 = b_7
    b_7 = t_7
    t_7 = l4_7
    l4_7 = l5_7
    l5_7 = l6_7
    l6_7 = l7_7
    l7_7 = l8_7
    l8_7 = v_7
    v_7 = False
    o_8 = b_8
    b_8 = t_8
    t_8 = l4_8
    l4_8 = l5_8
    l5_8 = l6_8
    l6_8 = l7_8
    l7_8 = l8_8
    l8_8 = v_8
    v_8 = False
    o_9 = b_9
    b_9 = t_9
    t_9 = l4_9
    l4_9 = l5_9
    l5_9 = l6_9
    l6_9 = l7_9
    l7_9 = l8_9
    l8_9 = v_9
    v_9 = False
    o_10 = b_10
    b_10 = t_10
    t_10 = l4_10
    l4_10 = l5_10
    l5_10 = l6_10
    l6_10 = l7_10
    l7_10 = l8_10
    l8_10 = v_10
    v_10 = False
    o_11 = b_11
    b_11 = t_11
    t_11 = l4_11
    l4_11 = l5_11
    l5_11 = l6_11
    l6_11 = l7_11
    l7_11 = l8_11
    l8_11 = v_11
    v_11 = False
    o_12 = b_12
    b_12 = t_12
    t_12 = l4_12
    l4_12 = l5_12
    l5_12 = l6_12
    l6_12 = l7_12
    l7_12 = l8_12
    l8_12 = v_12
    v_12 = False
    o_13 = b_13
    b_13 = t_13
    t_13 = l4_13
    l4_13 = l5_13
    l5_13 = l6_13
    l6_13 = l7_13
    l7_13 = l8_13
    l8_13 = v_13
    v_13 = False
    o_14 = b_14
    b_14 = t_14
    t_14 = l4_14
    l4_14 = l5_14
    l5_14 = l6_14
    l6_14 = l7_14
    l7_14 = l8_14
    l8_14 = v_14
    v_14 = False
    o_15 = b_15
    b_15 = t_15
    t_15 = l4_15
    l4_15 = l5_15
    l5_15 = l6_15
    l6_15 = l7_15
    l7_15 = l8_15
    l8_15 = v_15
    v_15 = False
    o_16 = b_16
    b_16 = t_16
    t_16 = l4_16
    l4_16 = l5_16
    l5_16 = l6_16
    l6_16 = l7_16
    l7_16 = l8_16
    l8_16 = v_16
    v_16 = False
    o_17 = b_17
    b_17 = t_17
    t_17 = l4_17
    l4_17 = l5_17
    l5_17 = l6_17
    l6_17 = l7_17
    l7_17 = l8_17
    l8_17 = v_17
    v_17 = False
    o_18 = b_18
    b_18 = t_18
    t_18 = l4_18
    l4_18 = l5_18
    l5_18 = l6_18
    l6_18 = l7_18
    l7_18 = l8_18
    l8_18 = v_18
    v_18 = False
    o_19 = b_19
    b_19 = t_19
    t_19 = l4_19
    l4_19 = l5_19
    l5_19 = l6_19
    l6_19 = l7_19
    l7_19 = l8_19
    l8_19 = v_19
    v_19 = False
    o_20 = b_20
    b_20 = t_20
    t_20 = l4_20
    l4_20 = l5_20
    l5_20 = l6_20
    l6_20 = l7_20
    l7_20 = l8_20
    l8_20 = v_20
    v_20 = False
    o_21 = b_21
    b_21 = t_21
    t_21 = l4_21
    l4_21 = l5_21
    l5_21 = l6_21
    l6_21 = l7_21
    l7_21 = l8_21
    l8_21 = v_21
    v_21 = False
    o_22 = b_22
    b_22 = t_22
    t_22 = l4_22
    l4_22 = l5_22
    l5_22 = l6_22
    l6_22 = l7_22
    l7_22 = l8_22
    l8_22 = v_22
    v_22 = False
    o_23 = b_23
    b_23 = t_23
    t_23 = l4_23
    l4_23 = l5_23
    l5_23 = l6_23
    l6_23 = l7_23
    l7_23 = l8_23
    l8_23 = v_23
    v_23 = False
    o_24 = b_24
    b_24 = t_24
    t_24 = l4_24
    l4_24 = l5_24
    l5_24 = l6_24
    l6_24 = l7_24
    l7_24 = l8_24
    l8_24 = v_24
    v_24 = False
    o_25 = b_25
    b_25 = t_25
    t_25 = l4_25
    l4_25 = l5_25
    l5_25 = l6_25
    l6_25 = l7_25
    l7_25 = l8_25
    l8_25 = v_25
    v_25 = False
    o_26 = b_26
    b_26 = t_26
    t_26 = l4_26
    l4_26 = l5_26
    l5_26 = l6_26
    l6_26 = l7_26
    l7_26 = l8_26
    l8_26 = v_26
    v_26 = False
    o_27 = b_27
    b_27 = t_27
    t_27 = l4_27
    l4_27 = l5_27
    l5_27 = l6_27
    l6_27 = l7_27
    l7_27 = l8_27
    l8_27 = v_27
    v_27 = False
    o_28 = b_28
    b_28 = t_28
    t_28 = l4_28
    l4_28 = l5_28
    l5_28 = l6_28
    l6_28 = l7_28
    l7_28 = l8_28
    l8_28 = v_28
    v_28 = False
    o_29 = b_29
    b_29 = t_29
    t_29 = l4_29
    l4_29 = l5_29
    l5_29 = l6_29
    l6_29 = l7_29
    l7_29 = l8_29
    l8_29 = v_29
    v_29 = False
    o_30 = b_30
    b_30 = t_30
    t_30 = l4_30
    l4_30 = l5_30
    l5_30 = l6_30
    l6_30 = l7_30
    l7_30 = l8_30
    l8_30 = v_30
    v_30 = False
    o_31 = b_31
    b_31 = t_31
    t_31 = l4_31
    l4_31 = l5_31
    l5_31 = l6_31
    l6_31 = l7_31
    l7_31 = l8_31
    l8_31 = v_31
    v_31 = False
    o_32 = b_32
    b_32 = t_32
    t_32 = l4_32
    l4_32 = l5_32
    l5_32 = l6_32
    l6_32 = l7_32
    l7_32 = l8_32
    l8_32 = v_32
    v_32 = False
    o_33 = b_33
    b_33 = t_33
    t_33 = l4_33
    l4_33 = l5_33
    l5_33 = l6_33
    l6_33 = l7_33
    l7_33 = l8_33
    l8_33 = v_33
    v_33 = False
    o_34 = b_34
    b_34 = t_34
    t_34 = l4_34
    l4_34 = l5_34
    l5_34 = l6_34
    l6_34 = l7_34
    l7_34 = l8_34
    l8_34 = v_34
    v_34 = False
    o_35 = b_35
    b_35 = t_35
    t_35 = l4_35
    l4_35 = l5_35
    l5_35 = l6_35
    l6_35 = l7_35
    l7_35 = l8_35
    l8_35 = v_35
    v_35 = False
    o_36 = b_36
    b_36 = t_36
    t_36 = l4_36
    l4_36 = l5_36
    l5_36 = l6_36
    l6_36 = l7_36
    l7_36 = l8_36
    l8_36 = v_36
    v_36 = False
    o_37 = b_37
    b_37 = t_37
    t_37 = l4_37
    l4_37 = l5_37
    l5_37 = l6_37
    l6_37 = l7_37
    l7_37 = l8_37
    l8_37 = v_37
    v_37 = False
    o_38 = b_38
    b_38 = t_38
    t_38 = l4_38
    l4_38 = l5_38
    l5_38 = l6_38
    l6_38 = l7_38
    l7_38 = l8_38
    l8_38 = v_38
    v_38 = False
    o_39 = b_39
    b_39 = t_39
    t_39 = l4_39
    l4_39 = l5_39
    l5_39 = l6_39
    l6_39 = l7_39
    l7_39 = l8_39
    l8_39 = v_39
    v_39 = False
    o_40 = b_40
    b_40 = t_40
    t_40 = l4_40
    l4_40 = l5_40
    l5_40 = l6_40
    l6_40 = l7_40
    l7_40 = l8_40
    l8_40 = v_40
    v_40 = False
    o_41 = b_41
    b_41 = t_41
    t_41 = l4_41
    l4_41 = l5_41
    l5_41 = l6_41
    l6_41 = l7_41
    l7_41 = l8_41
    l8_41 = v_41
    v_41 = False
    o_42 = b_42
    b_42 = t_42
    t_42 = l4_42
    l4_42 = l5_42
    l5_42 = l6_42
    l6_42 = l7_42
    l7_42 = l8_42
    l8_42 = v_42
    v_42 = False
    o_43 = b_43
    b_43 = t_43
    t_43 = l4_43
    l4_43 = l5_43
    l5_43 = l6_43
    l6_43 = l7_43
    l7_43 = l8_43
    l8_43 = v_43
    v_43 = False
    o_44 = b_44
    b_44 = t_44
    t_44 = l4_44
    l4_44 = l5_44
    l5_44 = l6_44
    l6_44 = l7_44
    l7_44 = l8_44
    l8_44 = v_44
    v_44 = False
    o_45 = b_45
    b_45 = t_45
    t_45 = l4_45
    l4_45 = l5_45
    l5_45 = l6_45
    l6_45 = l7_45
    l7_45 = l8_45
    l8_45 = v_45
    v_45 = False
    o_46 = b_46
    b_46 = t_46
    t_46 = l4_46
    l4_46 = l5_46
    l5_46 = l6_46
    l6_46 = l7_46
    l7_46 = l8_46
    l8_46 = v_46
    v_46 = False
    o_47 = b_47
    b_47 = t_47
    t_47 = l4_47
    l4_47 = l5_47
    l5_47 = l6_47
    l6_47 = l7_47
    l7_47 = l8_47
    l8_47 = v_47
    v_47 = False
    o_48 = b_48
    b_48 = t_48
    t_48 = l4_48
    l4_48 = l5_48
    l5_48 = l6_48
    l6_48 = l7_48
    l7_48 = l8_48
    l8_48 = v_48
    v_48 = False
    o_49 = b_49
    b_49 = t_49
    t_49 = l4_49
    l4_49 = l5_49
    l5_49 = l6_49
    l6_49 = l7_49
    l7_49 = l8_49
    l8_49 = v_49
    v_49 = False
    o_50 = b_50
    b_50 = t_50
    t_50 = l4_50
    l4_50 = l5_50
    l5_50 = l6_50
    l6_50 = l7_50
    l7_50 = l8_50
    l8_50 = v_50
    v_50 = False
    o_51 = b_51
    b_51 = t_51
    t_51 = l4_51
    l4_51 = l5_51
    l5_51 = l6_51
    l6_51 = l7_51
    l7_51 = l8_51
    l8_51 = v_51
    v_51 = False
    o_52 = b_52
    b_52 = t_52
    t_52 = l4_52
    l4_52 = l5_52
    l5_52 = l6_52
    l6_52 = l7_52
    l7_52 = l8_52
    l8_52 = v_52
    v_52 = False
    o_53 = b_53
    b_53 = t_53
    t_53 = l4_53
    l4_53 = l5_53
    l5_53 = l6_53
    l6_53 = l7_53
    l7_53 = l8_53
    l8_53 = v_53
    v_53 = False
    o_54 = b_54
    b_54 = t_54
    t_54 = l4_54
    l4_54 = l5_54
    l5_54 = l6_54
    l6_54 = l7_54
    l7_54 = l8_54
    l8_54 = v_54
    v_54 = False
    o_55 = b_55
    b_55 = t_55
    t_55 = l4_55
    l4_55 = l5_55
    l5_55 = l6_55
    l6_55 = l7_55
    l7_55 = l8_55
    l8_55 = v_55
    v_55 = False
    o_56 = b_56
    b_56 = t_56
    t_56 = l4_56
    l4_56 = l5_56
    l5_56 = l6_56
    l6_56 = l7_56
    l7_56 = l8_56
    l8_56 = v_56
    v_56 = False
    o_57 = b_57
    b_57 = t_57
    t_57 = l4_57
    l4_57 = l5_57
    l5_57 = l6_57
    l6_57 = l7_57
    l7_57 = l8_57
    l8_57 = v_57
    v_57 = False
    o_58 = b_58
    b_58 = t_58
    t_58 = l4_58
    l4_58 = l5_58
    l5_58 = l6_58
    l6_58 = l7_58
    l7_58 = l8_58
    l8_58 = v_58
    v_58 = False
    o_59 = b_59
    b_59 = t_59
    t_59 = l4_59
    l4_59 = l5_59
    l5_59 = l6_59
    l6_59 = l7_59
    l7_59 = l8_59
    l8_59 = v_59
    v_59 = False
    o_60 = b_60
    b_60 = t_60
    t_60 = l4_60
    l4_60 = l5_60
    l5_60 = l6_60
    l6_60 = l7_60
    l7_60 = l8_60
    l8_60 = v_60
    v_60 = False
    o_61 = b_61
    b_61 = t_61
    t_61 = l4_61
    l4_61 = l5_61
    l5_61 = l6_61
    l6_61 = l7_61
    l7_61 = l8_61
    l8_61 = v_61
    v_61 = False
    o_62 = b_62
    b_62 = t_62
    t_62 = l4_62
    l4_62 = l5_62
    l5_62 = l6_62
    l6_62 = l7_62
    l7_62 = l8_62
    l8_62 = v_62
    v_62 = False
    o_63 = b_63
    b_63 = t_63
    t_63 = l4_63
    l4_63 = l5_63
    l5_63 = l6_63
    l6_63 = l7_63
    l7_63 = l8_63
    l8_63 = v_63
    v_63 = False

def e_0():
    global state
    global v_0
    state = T_0
    v_0 = True

def e_1():
    global state
    global v_1
    state = T_1
    v_1 = True

def e_2():
    global state
    global v_2
    state = T_2
    v_2 = True

def e_3():
    global state
    global v_3
    state = T_3
    v_3 = True

def e_4():
    global state
    global v_4
    state = T_4
    v_4 = True

def e_5():
    global state
    global v_5
    state = T_5
    v_5 = True

def e_6():
    global state
    global v_6
    state = T_6
    v_6 = True

def e_7():
    global state
    global v_7
    state = T_7
    v_7 = True

def e_8():
    global state
    global v_8
    state = T_8
    v_8 = True

def e_9():
    global state
    global v_9
    state = T_9
    v_9 = True

def e_10():
    global state
    global v_10
    state = T_10
    v_10 = True

def e_11():
    global state
    global v_11
    state = T_11
    v_11 = True

def e_12():
    global state
    global v_12
    state = T_12
    v_12 = True

def e_13():
    global state
    global v_13
    state = T_13
    v_13 = True

def e_14():
    global state
    global v_14
    state = T_14
    v_14 = True

def e_15():
    global state
    global v_15
    state = T_15
    v_15 = True

def e_16():
    global state
    global v_16
    state = T_16
    v_16 = True

def e_17():
    global state
    global v_17
    state = T_17
    v_17 = True

def e_18():
    global state
    global v_18
    state = T_18
    v_18 = True

def e_19():
    global state
    global v_19
    state = T_19
    v_19 = True

def e_20():
    global state
    global v_20
    state = T_20
    v_20 = True

def e_21():
    global state
    global v_21
    state = T_21
    v_21 = True

def e_22():
    global state
    global v_22
    state = T_22
    v_22 = True

def e_23():
    global state
    global v_23
    state = T_23
    v_23 = True

def e_24():
    global state
    global v_24
    state = T_24
    v_24 = True

def e_25():
    global state
    global v_25
    state = T_25
    v_25 = True

def e_26():
    global state
    global v_26
    state = T_26
    v_26 = True

def e_27():
    global state
    global v_27
    state = T_27
    v_27 = True

def e_28():
    global state
    global v_28
    state = T_28
    v_28 = True

def e_29():
    global state
    global v_29
    state = T_29
    v_29 = True

def e_30():
    global state
    global v_30
    state = T_30
    v_30 = True

def e_31():
    global state
    global v_31
    state = T_31
    v_31 = True

def e_32():
    global state
    global v_32
    state = T_32
    v_32 = True

def e_33():
    global state
    global v_33
    state = T_33
    v_33 = True

def e_34():
    global state
    global v_34
    state = T_34
    v_34 = True

def e_35():
    global state
    global v_35
    state = T_35
    v_35 = True

def e_36():
    global state
    global v_36
    state = T_36
    v_36 = True

def e_37():
    global state
    global v_37
    state = T_37
    v_37 = True

def e_38():
    global state
    global v_38
    state = T_38
    v_38 = True

def e_39():
    global state
    global v_39
    state = T_39
    v_39 = True

def e_40():
    global state
    global v_40
    state = T_40
    v_40 = True

def e_41():
    global state
    global v_41
    state = T_41
    v_41 = True

def e_42():
    global state
    global v_42
    state = T_42
    v_42 = True

def e_43():
    global state
    global v_43
    state = T_43
    v_43 = True

def e_44():
    global state
    global v_44
    state = T_44
    v_44 = True

def e_45():
    global state
    global v_45
    state = T_45
    v_45 = True

def e_46():
    global state
    global v_46
    state = T_46
    v_46 = True

def e_47():
    global state
    global v_47
    state = T_47
    v_47 = True

def e_48():
    global state
    global v_48
    state = T_48
    v_48 = True

def e_49():
    global state
    global v_49
    state = T_49
    v_49 = True

def e_50():
    global state
    global v_50
    state = T_50
    v_50 = True

def e_51():
    global state
    global v_51
    state = T_51
    v_51 = True

def e_52():
    global state
    global v_52
    state = T_52
    v_52 = True

def e_53():
    global state
    global v_53
    state = T_53
    v_53 = True

def e_54():
    global state
    global v_54
    state = T_54
    v_54 = True

def e_55():
    global state
    global v_55
    state = T_55
    v_55 = True

def e_56():
    global state
    global v_56
    state = T_56
    v_56 = True

def e_57():
    global state
    global v_57
    state = T_57
    v_57 = True

def e_58():
    global state
    global v_58
    state = T_58
    v_58 = True

def e_59():
    global state
    global v_59
    state = T_59
    v_59 = True

def e_60():
    global state
    global v_60
    state = T_60
    v_60 = True

def e_61():
    global state
    global v_61
    state = T_61
    v_61 = True

def e_62():
    global state
    global v_62
    state = T_62
    v_62 = True

def e_63():
    global state
    global v_63
    state = T_63
    v_63 = True

def dp_0():
    shift_in()
    e_0()

def dp_1():
    shift_in()
    e_1()

def dp_2():
    shift_in()
    e_2()

def dp_3():
    shift_in()
    e_3()

def dp_4():
    shift_in()
    e_4()

def dp_5():
    shift_in()
    e_5()

def dp_6():
    shift_in()
    e_6()

def dp_7():
    shift_in()
    e_7()

def dp_8():
    shift_in()
    e_8()

def dp_9():
    shift_in()
    e_9()

def dp_10():
    shift_in()
    e_10()

def dp_11():
    shift_in()
    e_11()

def dp_12():
    shift_in()
    e_12()

def dp_13():
    shift_in()
    e_13()

def dp_14():
    shift_in()
    e_14()

def dp_15():
    shift_in()
    e_15()

def dp_16():
    shift_in()
    e_16()

def dp_17():
    shift_in()
    e_17()

def dp_18():
    shift_in()
    e_18()

def dp_19():
    shift_in()
    e_19()

def dp_20():
    shift_in()
    e_20()

def dp_21():
    shift_in()
    e_21()

def dp_22():
    shift_in()
    e_22()

def dp_23():
    shift_in()
    e_23()

def dp_24():
    shift_in()
    e_24()

def dp_25():
    shift_in()
    e_25()

def dp_26():
    shift_in()
    e_26()

def dp_27():
    shift_in()
    e_27()

def dp_28():
    shift_in()
    e_28()

def dp_29():
    shift_in()
    e_29()

def dp_30():
    shift_in()
    e_30()

def dp_31():
    shift_in()
    e_31()

def dp_32():
    shift_in()
    e_32()

def dp_33():
    shift_in()
    e_33()

def dp_34():
    shift_in()
    e_34()

def dp_35():
    shift_in()
    e_35()

def dp_36():
    shift_in()
    e_36()

def dp_37():
    shift_in()
    e_37()

def dp_38():
    shift_in()
    e_38()

def dp_39():
    shift_in()
    e_39()

def dp_40():
    shift_in()
    e_40()

def dp_41():
    shift_in()
    e_41()

def dp_42():
    shift_in()
    e_42()

def dp_43():
    shift_in()
    e_43()

def dp_44():
    shift_in()
    e_44()

def dp_45():
    shift_in()
    e_45()

def dp_46():
    shift_in()
    e_46()

def dp_47():
    shift_in()
    e_47()

def dp_48():
    shift_in()
    e_48()

def dp_49():
    shift_in()
    e_49()

def dp_50():
    shift_in()
    e_50()

def dp_51():
    shift_in()
    e_51()

def dp_52():
    shift_in()
    e_52()

def dp_53():
    shift_in()
    e_53()

def dp_54():
    shift_in()
    e_54()

def dp_55():
    shift_in()
    e_55()

def dp_56():
    shift_in()
    e_56()

def dp_57():
    shift_in()
    e_57()

def dp_58():
    shift_in()
    e_58()

def dp_59():
    shift_in()
    e_59()

def dp_60():
    shift_in()
    e_60()

def dp_61():
    shift_in()
    e_61()

def dp_62():
    shift_in()
    e_62()

def dp_63():
    shift_in()
    e_63()

T_0 = {"E": e_1, "W": e_7, "N": e_8, "S": e_56, "D": dp_0}
T_1 = {"E": e_2, "W": e_0, "N": e_9, "S": e_57, "D": dp_1}
T_2 = {"E": e_3, "W": e_1, "N": e_10, "S": e_58, "D": dp_2}
T_3 = {"E": e_4, "W": e_2, "N": e_11, "S": e_59, "D": dp_3}
T_4 = {"E": e_5, "W": e_3, "N": e_12, "S": e_60, "D": dp_4}
T_5 = {"E": e_6, "W": e_4, "N": e_13, "S": e_61, "D": dp_5}
T_6 = {"E": e_7, "W": e_5, "N": e_14, "S": e_62, "D": dp_6}
T_7 = {"E": e_0, "W": e_6, "N": e_15, "S": e_63, "D": dp_7}
T_8 = {"E": e_9, "W": e_15, "N": e_16, "S": e_0, "D": dp_8}
T_9 = {"E": e_10, "W": e_8, "N": e_17, "S": e_1, "D": dp_9}
T_10 = {"E": e_11, "W": e_9, "N": e_18, "S": e_2, "D": dp_10}
T_11 = {"E": e_12, "W": e_10, "N": e_19, "S": e_3, "D": dp_11}
T_12 = {"E": e_13, "W": e_11, "N": e_20, "S": e_4, "D": dp_12}
T_13 = {"E": e_14, "W": e_12, "N": e_21, "S": e_5, "D": dp_13}
T_14 = {"E": e_15, "W": e_13, "N": e_22, "S": e_6, "D": dp_14}
T_15 = {"E": e_8, "W": e_14, "N": e_23, "S": e_7, "D": dp_15}
T_16 = {"E": e_17, "W": e_23, "N": e_24, "S": e_8, "D": dp_16}
T_17 = {"E": e_18, "W": e_16, "N": e_25, "S": e_9, "D": dp_17}
T_18 = {"E": e_19, "W": e_17, "N": e_26, "S": e_10, "D": dp_18}
T_19 = {"E": e_20, "W": e_18, "N": e_27, "S": e_11, "D": dp_19}
T_20 = {"E": e_21, "W": e_19, "N": e_28, "S": e_12, "D": dp_20}
T_21 = {"E": e_22, "W": e_20, "N": e_29, "S": e_13, "D": dp_21}
T_22 = {"E": e_23, "W": e_21, "N": e_30, "S": e_14, "D": dp_22}
T_23 = {"E": e_16, "W": e_22, "N": e_31, "S": e_15, "D": dp_23}
T_24 = {"E": e_25, "W": e_31, "N": e_32, "S": e_16, "D": dp_24}
T_25 = {"E": e_26, "W": e_24, "N": e_33, "S": e_17, "D": dp_25}
T_26 = {"E": e_27, "W": e_25, "N": e_34, "S": e_18, "D": dp_26}
T_27 = {"E": e_28, "W": e_26, "N": e_35, "S": e_19, "D": dp_27}
T_28 = {"E": e_29, "W": e_27, "N": e_36, "S": e_20, "D": dp_28}
T_29 = {"E": e_30, "W": e_28, "N": e_37, "S": e_21, "D": dp_29}
T_30 = {"E": e_31, "W": e_29, "N": e_38, "S": e_22, "D": dp_30}
T_31 = {"E": e_24, "W": e_30, "N": e_39, "S": e_23, "D": dp_31}
T_32 = {"E": e_33, "W": e_39, "N": e_40, "S": e_24, "D": dp_32}
T_33 = {"E": e_34, "W": e_32, "N": e_41, "S": e_25, "D": dp_33}
T_34 = {"E": e_35, "W": e_33, "N": e_42, "S": e_26, "D": dp_34}
T_35 = {"E": e_36, "W": e_34, "N": e_43, "S": e_27, "D": dp_35}
T_36 = {"E": e_37, "W": e_35, "N": e_44, "S": e_28, "D": dp_36}
T_37 = {"E": e_38, "W": e_36, "N": e_45, "S": e_29, "D": dp_37}
T_38 = {"E": e_39, "W": e_37, "N": e_46, "S": e_30, "D": dp_38}
T_39 = {"E": e_32, "W": e_38, "N": e_47, "S": e_31, "D": dp_39}
T_40 = {"E": e_41, "W": e_47, "N": e_48, "S": e_32, "D": dp_40}
T_41 = {"E": e_42, "W": e_40, "N": e_49, "S": e_33, "D": dp_41}
T_42 = {"E": e_43, "W": e_41, "N": e_50, "S": e_34, "D": dp_42}
T_43 = {"E": e_44, "W": e_42, "N": e_51, "S": e_35, "D": dp_43}
T_44 = {"E": e_45, "W": e_43, "N": e_52, "S": e_36, "D": dp_44}
T_45 = {"E": e_46, "W": e_44, "N": e_53, "S": e_37, "D": dp_45}
T_46 = {"E": e_47, "W": e_45, "N": e_54, "S": e_38, "D": dp_46}
T_47 = {"E": e_40, "W": e_46, "N": e_55, "S": e_39, "D": dp_47}
T_48 = {"E": e_49, "W": e_55, "N": e_56, "S": e_40, "D": dp_48}
T_49 = {"E": e_50, "W": e_48, "N": e_57, "S": e_41, "D": dp_49}
T_50 = {"E": e_51, "W": e_49, "N": e_58, "S": e_42, "D": dp_50}
T_51 = {"E": e_52, "W": e_50, "N": e_59, "S": e_43, "D": dp_51}
T_52 = {"E": e_53, "W": e_51, "N": e_60, "S": e_44, "D": dp_52}
T_53 = {"E": e_54, "W": e_52, "N": e_61, "S": e_45, "D": dp_53}
T_54 = {"E": e_55, "W": e_53, "N": e_62, "S": e_46, "D": dp_54}
T_55 = {"E": e_48, "W": e_54, "N": e_63, "S": e_47, "D": dp_55}
T_56 = {"E": e_57, "W": e_63, "N": e_0, "S": e_48, "D": dp_56}
T_57 = {"E": e_58, "W": e_56, "N": e_1, "S": e_49, "D": dp_57}
T_58 = {"E": e_59, "W": e_57, "N": e_2, "S": e_50, "D": dp_58}
T_59 = {"E": e_60, "W": e_58, "N": e_3, "S": e_51, "D": dp_59}
T_60 = {"E": e_61, "W": e_59, "N": e_4, "S": e_52, "D": dp_60}
T_61 = {"E": e_62, "W": e_60, "N": e_5, "S": e_53, "D": dp_61}
T_62 = {"E": e_63, "W": e_61, "N": e_6, "S": e_54, "D": dp_62}
T_63 = {"E": e_56, "W": e_62, "N": e_7, "S": e_55, "D": dp_63}

def set_head(fn):
    global head
    head = fn

def set_0(fn):
    global nxt_0
    nxt_0 = fn

def set_1(fn):
    global nxt_1
    nxt_1 = fn

def set_2(fn):
    global nxt_2
    nxt_2 = fn

def set_3(fn):
    global nxt_3
    nxt_3 = fn

def set_4(fn):
    global nxt_4
    nxt_4 = fn

def set_5(fn):
    global nxt_5
    nxt_5 = fn

def set_6(fn):
    global nxt_6
    nxt_6 = fn

def set_7(fn):
    global nxt_7
    nxt_7 = fn

def set_8(fn):
    global nxt_8
    nxt_8 = fn

def set_9(fn):
    global nxt_9
    nxt_9 = fn

def set_10(fn):
    global nxt_10
    nxt_10 = fn

def set_11(fn):
    global nxt_11
    nxt_11 = fn

def set_12(fn):
    global nxt_12
    nxt_12 = fn

def set_13(fn):
    global nxt_13
    nxt_13 = fn

def set_14(fn):
    global nxt_14
    nxt_14 = fn

def set_15(fn):
    global nxt_15
    nxt_15 = fn

def set_16(fn):
    global nxt_16
    nxt_16 = fn

def set_17(fn):
    global nxt_17
    nxt_17 = fn

def set_18(fn):
    global nxt_18
    nxt_18 = fn

def set_19(fn):
    global nxt_19
    nxt_19 = fn

def set_20(fn):
    global nxt_20
    nxt_20 = fn

def set_21(fn):
    global nxt_21
    nxt_21 = fn

def set_22(fn):
    global nxt_22
    nxt_22 = fn

def set_23(fn):
    global nxt_23
    nxt_23 = fn

def set_24(fn):
    global nxt_24
    nxt_24 = fn

def set_25(fn):
    global nxt_25
    nxt_25 = fn

def set_26(fn):
    global nxt_26
    nxt_26 = fn

def set_27(fn):
    global nxt_27
    nxt_27 = fn

def set_28(fn):
    global nxt_28
    nxt_28 = fn

def set_29(fn):
    global nxt_29
    nxt_29 = fn

def set_30(fn):
    global nxt_30
    nxt_30 = fn

def set_31(fn):
    global nxt_31
    nxt_31 = fn

def set_32(fn):
    global nxt_32
    nxt_32 = fn

def set_33(fn):
    global nxt_33
    nxt_33 = fn

def set_34(fn):
    global nxt_34
    nxt_34 = fn

def set_35(fn):
    global nxt_35
    nxt_35 = fn

def set_36(fn):
    global nxt_36
    nxt_36 = fn

def set_37(fn):
    global nxt_37
    nxt_37 = fn

def set_38(fn):
    global nxt_38
    nxt_38 = fn

def set_39(fn):
    global nxt_39
    nxt_39 = fn

def set_40(fn):
    global nxt_40
    nxt_40 = fn

def set_41(fn):
    global nxt_41
    nxt_41 = fn

def set_42(fn):
    global nxt_42
    nxt_42 = fn

def set_43(fn):
    global nxt_43
    nxt_43 = fn

def set_44(fn):
    global nxt_44
    nxt_44 = fn

def set_45(fn):
    global nxt_45
    nxt_45 = fn

def set_46(fn):
    global nxt_46
    nxt_46 = fn

def set_47(fn):
    global nxt_47
    nxt_47 = fn

def set_48(fn):
    global nxt_48
    nxt_48 = fn

def set_49(fn):
    global nxt_49
    nxt_49 = fn

def set_50(fn):
    global nxt_50
    nxt_50 = fn

def set_51(fn):
    global nxt_51
    nxt_51 = fn

def set_52(fn):
    global nxt_52
    nxt_52 = fn

def set_53(fn):
    global nxt_53
    nxt_53 = fn

def set_54(fn):
    global nxt_54
    nxt_54 = fn

def set_55(fn):
    global nxt_55
    nxt_55 = fn

def set_56(fn):
    global nxt_56
    nxt_56 = fn

def set_57(fn):
    global nxt_57
    nxt_57 = fn

def set_58(fn):
    global nxt_58
    nxt_58 = fn

def set_59(fn):
    global nxt_59
    nxt_59 = fn

def set_60(fn):
    global nxt_60
    nxt_60 = fn

def set_61(fn):
    global nxt_61
    nxt_61 = fn

def set_62(fn):
    global nxt_62
    nxt_62 = fn

def set_63(fn):
    global nxt_63
    nxt_63 = fn

def mv_E():
    move(East)

def mv_W():
    move(West)

def mv_N():
    move(North)

def mv_S():
    move(South)

def via_0():
    p_0()
    move(dr_0)

def via_1():
    p_1()
    move(dr_1)

def via_2():
    p_2()
    move(dr_2)

def via_3():
    p_3()
    move(dr_3)

def via_4():
    p_4()
    move(dr_4)

def via_5():
    p_5()
    move(dr_5)

def via_6():
    p_6()
    move(dr_6)

def via_7():
    p_7()
    move(dr_7)

def via_8():
    p_8()
    move(dr_8)

def via_9():
    p_9()
    move(dr_9)

def via_10():
    p_10()
    move(dr_10)

def via_11():
    p_11()
    move(dr_11)

def via_12():
    p_12()
    move(dr_12)

def via_13():
    p_13()
    move(dr_13)

def via_14():
    p_14()
    move(dr_14)

def via_15():
    p_15()
    move(dr_15)

def via_16():
    p_16()
    move(dr_16)

def via_17():
    p_17()
    move(dr_17)

def via_18():
    p_18()
    move(dr_18)

def via_19():
    p_19()
    move(dr_19)

def via_20():
    p_20()
    move(dr_20)

def via_21():
    p_21()
    move(dr_21)

def via_22():
    p_22()
    move(dr_22)

def via_23():
    p_23()
    move(dr_23)

def via_24():
    p_24()
    move(dr_24)

def via_25():
    p_25()
    move(dr_25)

def via_26():
    p_26()
    move(dr_26)

def via_27():
    p_27()
    move(dr_27)

def via_28():
    p_28()
    move(dr_28)

def via_29():
    p_29()
    move(dr_29)

def via_30():
    p_30()
    move(dr_30)

def via_31():
    p_31()
    move(dr_31)

def via_32():
    p_32()
    move(dr_32)

def via_33():
    p_33()
    move(dr_33)

def via_34():
    p_34()
    move(dr_34)

def via_35():
    p_35()
    move(dr_35)

def via_36():
    p_36()
    move(dr_36)

def via_37():
    p_37()
    move(dr_37)

def via_38():
    p_38()
    move(dr_38)

def via_39():
    p_39()
    move(dr_39)

def via_40():
    p_40()
    move(dr_40)

def via_41():
    p_41()
    move(dr_41)

def via_42():
    p_42()
    move(dr_42)

def via_43():
    p_43()
    move(dr_43)

def via_44():
    p_44()
    move(dr_44)

def via_45():
    p_45()
    move(dr_45)

def via_46():
    p_46()
    move(dr_46)

def via_47():
    p_47()
    move(dr_47)

def via_48():
    p_48()
    move(dr_48)

def via_49():
    p_49()
    move(dr_49)

def via_50():
    p_50()
    move(dr_50)

def via_51():
    p_51()
    move(dr_51)

def via_52():
    p_52()
    move(dr_52)

def via_53():
    p_53()
    move(dr_53)

def via_54():
    p_54()
    move(dr_54)

def via_55():
    p_55()
    move(dr_55)

def via_56():
    p_56()
    move(dr_56)

def via_57():
    p_57()
    move(dr_57)

def via_58():
    p_58()
    move(dr_58)

def via_59():
    p_59()
    move(dr_59)

def via_60():
    p_60()
    move(dr_60)

def via_61():
    p_61()
    move(dr_61)

def via_62():
    p_62()
    move(dr_62)

def via_63():
    p_63()
    move(dr_63)

def ex_0():
    global cur_s6
    global cur_s7
    global tail_set
    global o_1
    global p_1
    global dr_1
    global w_1
    global o_7
    global p_7
    global dr_7
    global w_7
    global o_8
    global p_8
    global dr_8
    global w_8
    global o_56
    global p_56
    global dr_56
    global w_56
    if o_1:
        if b_1:
            w_0()
            move(East)
            cur_s6 = s6_1
            cur_s7 = s7_1
            return
        o_1 = False
        p_1 = w_0
        dr_1 = East
        w_1 = via_1
        tail_set(ex_1)
        tail_set = set_1
    if o_7:
        if b_7:
            w_0()
            move(West)
            cur_s6 = s6_7
            cur_s7 = s7_7
            return
        o_7 = False
        p_7 = w_0
        dr_7 = West
        w_7 = via_7
        tail_set(ex_7)
        tail_set = set_7
    if o_8:
        if b_8:
            w_0()
            move(North)
            cur_s6 = s6_8
            cur_s7 = s7_8
            return
        o_8 = False
        p_8 = w_0
        dr_8 = North
        w_8 = via_8
        tail_set(ex_8)
        tail_set = set_8
    if o_56:
        if b_56:
            w_0()
            move(South)
            cur_s6 = s6_56
            cur_s7 = s7_56
            return
        o_56 = False
        p_56 = w_0
        dr_56 = South
        w_56 = via_56
        tail_set(ex_56)
        tail_set = set_56
    nxt_0()

def ex_1():
    global cur_s6
    global cur_s7
    global tail_set
    global o_2
    global p_2
    global dr_2
    global w_2
    global o_0
    global p_0
    global dr_0
    global w_0
    global o_9
    global p_9
    global dr_9
    global w_9
    global o_57
    global p_57
    global dr_57
    global w_57
    if o_2:
        if b_2:
            w_1()
            move(East)
            cur_s6 = s6_2
            cur_s7 = s7_2
            return
        o_2 = False
        p_2 = w_1
        dr_2 = East
        w_2 = via_2
        tail_set(ex_2)
        tail_set = set_2
    if o_0:
        if b_0:
            w_1()
            move(West)
            cur_s6 = s6_0
            cur_s7 = s7_0
            return
        o_0 = False
        p_0 = w_1
        dr_0 = West
        w_0 = via_0
        tail_set(ex_0)
        tail_set = set_0
    if o_9:
        if b_9:
            w_1()
            move(North)
            cur_s6 = s6_9
            cur_s7 = s7_9
            return
        o_9 = False
        p_9 = w_1
        dr_9 = North
        w_9 = via_9
        tail_set(ex_9)
        tail_set = set_9
    if o_57:
        if b_57:
            w_1()
            move(South)
            cur_s6 = s6_57
            cur_s7 = s7_57
            return
        o_57 = False
        p_57 = w_1
        dr_57 = South
        w_57 = via_57
        tail_set(ex_57)
        tail_set = set_57
    nxt_1()

def ex_2():
    global cur_s6
    global cur_s7
    global tail_set
    global o_3
    global p_3
    global dr_3
    global w_3
    global o_1
    global p_1
    global dr_1
    global w_1
    global o_10
    global p_10
    global dr_10
    global w_10
    global o_58
    global p_58
    global dr_58
    global w_58
    if o_3:
        if b_3:
            w_2()
            move(East)
            cur_s6 = s6_3
            cur_s7 = s7_3
            return
        o_3 = False
        p_3 = w_2
        dr_3 = East
        w_3 = via_3
        tail_set(ex_3)
        tail_set = set_3
    if o_1:
        if b_1:
            w_2()
            move(West)
            cur_s6 = s6_1
            cur_s7 = s7_1
            return
        o_1 = False
        p_1 = w_2
        dr_1 = West
        w_1 = via_1
        tail_set(ex_1)
        tail_set = set_1
    if o_10:
        if b_10:
            w_2()
            move(North)
            cur_s6 = s6_10
            cur_s7 = s7_10
            return
        o_10 = False
        p_10 = w_2
        dr_10 = North
        w_10 = via_10
        tail_set(ex_10)
        tail_set = set_10
    if o_58:
        if b_58:
            w_2()
            move(South)
            cur_s6 = s6_58
            cur_s7 = s7_58
            return
        o_58 = False
        p_58 = w_2
        dr_58 = South
        w_58 = via_58
        tail_set(ex_58)
        tail_set = set_58
    nxt_2()

def ex_3():
    global cur_s6
    global cur_s7
    global tail_set
    global o_4
    global p_4
    global dr_4
    global w_4
    global o_2
    global p_2
    global dr_2
    global w_2
    global o_11
    global p_11
    global dr_11
    global w_11
    global o_59
    global p_59
    global dr_59
    global w_59
    if o_4:
        if b_4:
            w_3()
            move(East)
            cur_s6 = s6_4
            cur_s7 = s7_4
            return
        o_4 = False
        p_4 = w_3
        dr_4 = East
        w_4 = via_4
        tail_set(ex_4)
        tail_set = set_4
    if o_2:
        if b_2:
            w_3()
            move(West)
            cur_s6 = s6_2
            cur_s7 = s7_2
            return
        o_2 = False
        p_2 = w_3
        dr_2 = West
        w_2 = via_2
        tail_set(ex_2)
        tail_set = set_2
    if o_11:
        if b_11:
            w_3()
            move(North)
            cur_s6 = s6_11
            cur_s7 = s7_11
            return
        o_11 = False
        p_11 = w_3
        dr_11 = North
        w_11 = via_11
        tail_set(ex_11)
        tail_set = set_11
    if o_59:
        if b_59:
            w_3()
            move(South)
            cur_s6 = s6_59
            cur_s7 = s7_59
            return
        o_59 = False
        p_59 = w_3
        dr_59 = South
        w_59 = via_59
        tail_set(ex_59)
        tail_set = set_59
    nxt_3()

def ex_4():
    global cur_s6
    global cur_s7
    global tail_set
    global o_5
    global p_5
    global dr_5
    global w_5
    global o_3
    global p_3
    global dr_3
    global w_3
    global o_12
    global p_12
    global dr_12
    global w_12
    global o_60
    global p_60
    global dr_60
    global w_60
    if o_5:
        if b_5:
            w_4()
            move(East)
            cur_s6 = s6_5
            cur_s7 = s7_5
            return
        o_5 = False
        p_5 = w_4
        dr_5 = East
        w_5 = via_5
        tail_set(ex_5)
        tail_set = set_5
    if o_3:
        if b_3:
            w_4()
            move(West)
            cur_s6 = s6_3
            cur_s7 = s7_3
            return
        o_3 = False
        p_3 = w_4
        dr_3 = West
        w_3 = via_3
        tail_set(ex_3)
        tail_set = set_3
    if o_12:
        if b_12:
            w_4()
            move(North)
            cur_s6 = s6_12
            cur_s7 = s7_12
            return
        o_12 = False
        p_12 = w_4
        dr_12 = North
        w_12 = via_12
        tail_set(ex_12)
        tail_set = set_12
    if o_60:
        if b_60:
            w_4()
            move(South)
            cur_s6 = s6_60
            cur_s7 = s7_60
            return
        o_60 = False
        p_60 = w_4
        dr_60 = South
        w_60 = via_60
        tail_set(ex_60)
        tail_set = set_60
    nxt_4()

def ex_5():
    global cur_s6
    global cur_s7
    global tail_set
    global o_6
    global p_6
    global dr_6
    global w_6
    global o_4
    global p_4
    global dr_4
    global w_4
    global o_13
    global p_13
    global dr_13
    global w_13
    global o_61
    global p_61
    global dr_61
    global w_61
    if o_6:
        if b_6:
            w_5()
            move(East)
            cur_s6 = s6_6
            cur_s7 = s7_6
            return
        o_6 = False
        p_6 = w_5
        dr_6 = East
        w_6 = via_6
        tail_set(ex_6)
        tail_set = set_6
    if o_4:
        if b_4:
            w_5()
            move(West)
            cur_s6 = s6_4
            cur_s7 = s7_4
            return
        o_4 = False
        p_4 = w_5
        dr_4 = West
        w_4 = via_4
        tail_set(ex_4)
        tail_set = set_4
    if o_13:
        if b_13:
            w_5()
            move(North)
            cur_s6 = s6_13
            cur_s7 = s7_13
            return
        o_13 = False
        p_13 = w_5
        dr_13 = North
        w_13 = via_13
        tail_set(ex_13)
        tail_set = set_13
    if o_61:
        if b_61:
            w_5()
            move(South)
            cur_s6 = s6_61
            cur_s7 = s7_61
            return
        o_61 = False
        p_61 = w_5
        dr_61 = South
        w_61 = via_61
        tail_set(ex_61)
        tail_set = set_61
    nxt_5()

def ex_6():
    global cur_s6
    global cur_s7
    global tail_set
    global o_7
    global p_7
    global dr_7
    global w_7
    global o_5
    global p_5
    global dr_5
    global w_5
    global o_14
    global p_14
    global dr_14
    global w_14
    global o_62
    global p_62
    global dr_62
    global w_62
    if o_7:
        if b_7:
            w_6()
            move(East)
            cur_s6 = s6_7
            cur_s7 = s7_7
            return
        o_7 = False
        p_7 = w_6
        dr_7 = East
        w_7 = via_7
        tail_set(ex_7)
        tail_set = set_7
    if o_5:
        if b_5:
            w_6()
            move(West)
            cur_s6 = s6_5
            cur_s7 = s7_5
            return
        o_5 = False
        p_5 = w_6
        dr_5 = West
        w_5 = via_5
        tail_set(ex_5)
        tail_set = set_5
    if o_14:
        if b_14:
            w_6()
            move(North)
            cur_s6 = s6_14
            cur_s7 = s7_14
            return
        o_14 = False
        p_14 = w_6
        dr_14 = North
        w_14 = via_14
        tail_set(ex_14)
        tail_set = set_14
    if o_62:
        if b_62:
            w_6()
            move(South)
            cur_s6 = s6_62
            cur_s7 = s7_62
            return
        o_62 = False
        p_62 = w_6
        dr_62 = South
        w_62 = via_62
        tail_set(ex_62)
        tail_set = set_62
    nxt_6()

def ex_7():
    global cur_s6
    global cur_s7
    global tail_set
    global o_0
    global p_0
    global dr_0
    global w_0
    global o_6
    global p_6
    global dr_6
    global w_6
    global o_15
    global p_15
    global dr_15
    global w_15
    global o_63
    global p_63
    global dr_63
    global w_63
    if o_0:
        if b_0:
            w_7()
            move(East)
            cur_s6 = s6_0
            cur_s7 = s7_0
            return
        o_0 = False
        p_0 = w_7
        dr_0 = East
        w_0 = via_0
        tail_set(ex_0)
        tail_set = set_0
    if o_6:
        if b_6:
            w_7()
            move(West)
            cur_s6 = s6_6
            cur_s7 = s7_6
            return
        o_6 = False
        p_6 = w_7
        dr_6 = West
        w_6 = via_6
        tail_set(ex_6)
        tail_set = set_6
    if o_15:
        if b_15:
            w_7()
            move(North)
            cur_s6 = s6_15
            cur_s7 = s7_15
            return
        o_15 = False
        p_15 = w_7
        dr_15 = North
        w_15 = via_15
        tail_set(ex_15)
        tail_set = set_15
    if o_63:
        if b_63:
            w_7()
            move(South)
            cur_s6 = s6_63
            cur_s7 = s7_63
            return
        o_63 = False
        p_63 = w_7
        dr_63 = South
        w_63 = via_63
        tail_set(ex_63)
        tail_set = set_63
    nxt_7()

def ex_8():
    global cur_s6
    global cur_s7
    global tail_set
    global o_9
    global p_9
    global dr_9
    global w_9
    global o_15
    global p_15
    global dr_15
    global w_15
    global o_16
    global p_16
    global dr_16
    global w_16
    global o_0
    global p_0
    global dr_0
    global w_0
    if o_9:
        if b_9:
            w_8()
            move(East)
            cur_s6 = s6_9
            cur_s7 = s7_9
            return
        o_9 = False
        p_9 = w_8
        dr_9 = East
        w_9 = via_9
        tail_set(ex_9)
        tail_set = set_9
    if o_15:
        if b_15:
            w_8()
            move(West)
            cur_s6 = s6_15
            cur_s7 = s7_15
            return
        o_15 = False
        p_15 = w_8
        dr_15 = West
        w_15 = via_15
        tail_set(ex_15)
        tail_set = set_15
    if o_16:
        if b_16:
            w_8()
            move(North)
            cur_s6 = s6_16
            cur_s7 = s7_16
            return
        o_16 = False
        p_16 = w_8
        dr_16 = North
        w_16 = via_16
        tail_set(ex_16)
        tail_set = set_16
    if o_0:
        if b_0:
            w_8()
            move(South)
            cur_s6 = s6_0
            cur_s7 = s7_0
            return
        o_0 = False
        p_0 = w_8
        dr_0 = South
        w_0 = via_0
        tail_set(ex_0)
        tail_set = set_0
    nxt_8()

def ex_9():
    global cur_s6
    global cur_s7
    global tail_set
    global o_10
    global p_10
    global dr_10
    global w_10
    global o_8
    global p_8
    global dr_8
    global w_8
    global o_17
    global p_17
    global dr_17
    global w_17
    global o_1
    global p_1
    global dr_1
    global w_1
    if o_10:
        if b_10:
            w_9()
            move(East)
            cur_s6 = s6_10
            cur_s7 = s7_10
            return
        o_10 = False
        p_10 = w_9
        dr_10 = East
        w_10 = via_10
        tail_set(ex_10)
        tail_set = set_10
    if o_8:
        if b_8:
            w_9()
            move(West)
            cur_s6 = s6_8
            cur_s7 = s7_8
            return
        o_8 = False
        p_8 = w_9
        dr_8 = West
        w_8 = via_8
        tail_set(ex_8)
        tail_set = set_8
    if o_17:
        if b_17:
            w_9()
            move(North)
            cur_s6 = s6_17
            cur_s7 = s7_17
            return
        o_17 = False
        p_17 = w_9
        dr_17 = North
        w_17 = via_17
        tail_set(ex_17)
        tail_set = set_17
    if o_1:
        if b_1:
            w_9()
            move(South)
            cur_s6 = s6_1
            cur_s7 = s7_1
            return
        o_1 = False
        p_1 = w_9
        dr_1 = South
        w_1 = via_1
        tail_set(ex_1)
        tail_set = set_1
    nxt_9()

def ex_10():
    global cur_s6
    global cur_s7
    global tail_set
    global o_11
    global p_11
    global dr_11
    global w_11
    global o_9
    global p_9
    global dr_9
    global w_9
    global o_18
    global p_18
    global dr_18
    global w_18
    global o_2
    global p_2
    global dr_2
    global w_2
    if o_11:
        if b_11:
            w_10()
            move(East)
            cur_s6 = s6_11
            cur_s7 = s7_11
            return
        o_11 = False
        p_11 = w_10
        dr_11 = East
        w_11 = via_11
        tail_set(ex_11)
        tail_set = set_11
    if o_9:
        if b_9:
            w_10()
            move(West)
            cur_s6 = s6_9
            cur_s7 = s7_9
            return
        o_9 = False
        p_9 = w_10
        dr_9 = West
        w_9 = via_9
        tail_set(ex_9)
        tail_set = set_9
    if o_18:
        if b_18:
            w_10()
            move(North)
            cur_s6 = s6_18
            cur_s7 = s7_18
            return
        o_18 = False
        p_18 = w_10
        dr_18 = North
        w_18 = via_18
        tail_set(ex_18)
        tail_set = set_18
    if o_2:
        if b_2:
            w_10()
            move(South)
            cur_s6 = s6_2
            cur_s7 = s7_2
            return
        o_2 = False
        p_2 = w_10
        dr_2 = South
        w_2 = via_2
        tail_set(ex_2)
        tail_set = set_2
    nxt_10()

def ex_11():
    global cur_s6
    global cur_s7
    global tail_set
    global o_12
    global p_12
    global dr_12
    global w_12
    global o_10
    global p_10
    global dr_10
    global w_10
    global o_19
    global p_19
    global dr_19
    global w_19
    global o_3
    global p_3
    global dr_3
    global w_3
    if o_12:
        if b_12:
            w_11()
            move(East)
            cur_s6 = s6_12
            cur_s7 = s7_12
            return
        o_12 = False
        p_12 = w_11
        dr_12 = East
        w_12 = via_12
        tail_set(ex_12)
        tail_set = set_12
    if o_10:
        if b_10:
            w_11()
            move(West)
            cur_s6 = s6_10
            cur_s7 = s7_10
            return
        o_10 = False
        p_10 = w_11
        dr_10 = West
        w_10 = via_10
        tail_set(ex_10)
        tail_set = set_10
    if o_19:
        if b_19:
            w_11()
            move(North)
            cur_s6 = s6_19
            cur_s7 = s7_19
            return
        o_19 = False
        p_19 = w_11
        dr_19 = North
        w_19 = via_19
        tail_set(ex_19)
        tail_set = set_19
    if o_3:
        if b_3:
            w_11()
            move(South)
            cur_s6 = s6_3
            cur_s7 = s7_3
            return
        o_3 = False
        p_3 = w_11
        dr_3 = South
        w_3 = via_3
        tail_set(ex_3)
        tail_set = set_3
    nxt_11()

def ex_12():
    global cur_s6
    global cur_s7
    global tail_set
    global o_13
    global p_13
    global dr_13
    global w_13
    global o_11
    global p_11
    global dr_11
    global w_11
    global o_20
    global p_20
    global dr_20
    global w_20
    global o_4
    global p_4
    global dr_4
    global w_4
    if o_13:
        if b_13:
            w_12()
            move(East)
            cur_s6 = s6_13
            cur_s7 = s7_13
            return
        o_13 = False
        p_13 = w_12
        dr_13 = East
        w_13 = via_13
        tail_set(ex_13)
        tail_set = set_13
    if o_11:
        if b_11:
            w_12()
            move(West)
            cur_s6 = s6_11
            cur_s7 = s7_11
            return
        o_11 = False
        p_11 = w_12
        dr_11 = West
        w_11 = via_11
        tail_set(ex_11)
        tail_set = set_11
    if o_20:
        if b_20:
            w_12()
            move(North)
            cur_s6 = s6_20
            cur_s7 = s7_20
            return
        o_20 = False
        p_20 = w_12
        dr_20 = North
        w_20 = via_20
        tail_set(ex_20)
        tail_set = set_20
    if o_4:
        if b_4:
            w_12()
            move(South)
            cur_s6 = s6_4
            cur_s7 = s7_4
            return
        o_4 = False
        p_4 = w_12
        dr_4 = South
        w_4 = via_4
        tail_set(ex_4)
        tail_set = set_4
    nxt_12()

def ex_13():
    global cur_s6
    global cur_s7
    global tail_set
    global o_14
    global p_14
    global dr_14
    global w_14
    global o_12
    global p_12
    global dr_12
    global w_12
    global o_21
    global p_21
    global dr_21
    global w_21
    global o_5
    global p_5
    global dr_5
    global w_5
    if o_14:
        if b_14:
            w_13()
            move(East)
            cur_s6 = s6_14
            cur_s7 = s7_14
            return
        o_14 = False
        p_14 = w_13
        dr_14 = East
        w_14 = via_14
        tail_set(ex_14)
        tail_set = set_14
    if o_12:
        if b_12:
            w_13()
            move(West)
            cur_s6 = s6_12
            cur_s7 = s7_12
            return
        o_12 = False
        p_12 = w_13
        dr_12 = West
        w_12 = via_12
        tail_set(ex_12)
        tail_set = set_12
    if o_21:
        if b_21:
            w_13()
            move(North)
            cur_s6 = s6_21
            cur_s7 = s7_21
            return
        o_21 = False
        p_21 = w_13
        dr_21 = North
        w_21 = via_21
        tail_set(ex_21)
        tail_set = set_21
    if o_5:
        if b_5:
            w_13()
            move(South)
            cur_s6 = s6_5
            cur_s7 = s7_5
            return
        o_5 = False
        p_5 = w_13
        dr_5 = South
        w_5 = via_5
        tail_set(ex_5)
        tail_set = set_5
    nxt_13()

def ex_14():
    global cur_s6
    global cur_s7
    global tail_set
    global o_15
    global p_15
    global dr_15
    global w_15
    global o_13
    global p_13
    global dr_13
    global w_13
    global o_22
    global p_22
    global dr_22
    global w_22
    global o_6
    global p_6
    global dr_6
    global w_6
    if o_15:
        if b_15:
            w_14()
            move(East)
            cur_s6 = s6_15
            cur_s7 = s7_15
            return
        o_15 = False
        p_15 = w_14
        dr_15 = East
        w_15 = via_15
        tail_set(ex_15)
        tail_set = set_15
    if o_13:
        if b_13:
            w_14()
            move(West)
            cur_s6 = s6_13
            cur_s7 = s7_13
            return
        o_13 = False
        p_13 = w_14
        dr_13 = West
        w_13 = via_13
        tail_set(ex_13)
        tail_set = set_13
    if o_22:
        if b_22:
            w_14()
            move(North)
            cur_s6 = s6_22
            cur_s7 = s7_22
            return
        o_22 = False
        p_22 = w_14
        dr_22 = North
        w_22 = via_22
        tail_set(ex_22)
        tail_set = set_22
    if o_6:
        if b_6:
            w_14()
            move(South)
            cur_s6 = s6_6
            cur_s7 = s7_6
            return
        o_6 = False
        p_6 = w_14
        dr_6 = South
        w_6 = via_6
        tail_set(ex_6)
        tail_set = set_6
    nxt_14()

def ex_15():
    global cur_s6
    global cur_s7
    global tail_set
    global o_8
    global p_8
    global dr_8
    global w_8
    global o_14
    global p_14
    global dr_14
    global w_14
    global o_23
    global p_23
    global dr_23
    global w_23
    global o_7
    global p_7
    global dr_7
    global w_7
    if o_8:
        if b_8:
            w_15()
            move(East)
            cur_s6 = s6_8
            cur_s7 = s7_8
            return
        o_8 = False
        p_8 = w_15
        dr_8 = East
        w_8 = via_8
        tail_set(ex_8)
        tail_set = set_8
    if o_14:
        if b_14:
            w_15()
            move(West)
            cur_s6 = s6_14
            cur_s7 = s7_14
            return
        o_14 = False
        p_14 = w_15
        dr_14 = West
        w_14 = via_14
        tail_set(ex_14)
        tail_set = set_14
    if o_23:
        if b_23:
            w_15()
            move(North)
            cur_s6 = s6_23
            cur_s7 = s7_23
            return
        o_23 = False
        p_23 = w_15
        dr_23 = North
        w_23 = via_23
        tail_set(ex_23)
        tail_set = set_23
    if o_7:
        if b_7:
            w_15()
            move(South)
            cur_s6 = s6_7
            cur_s7 = s7_7
            return
        o_7 = False
        p_7 = w_15
        dr_7 = South
        w_7 = via_7
        tail_set(ex_7)
        tail_set = set_7
    nxt_15()

def ex_16():
    global cur_s6
    global cur_s7
    global tail_set
    global o_17
    global p_17
    global dr_17
    global w_17
    global o_23
    global p_23
    global dr_23
    global w_23
    global o_24
    global p_24
    global dr_24
    global w_24
    global o_8
    global p_8
    global dr_8
    global w_8
    if o_17:
        if b_17:
            w_16()
            move(East)
            cur_s6 = s6_17
            cur_s7 = s7_17
            return
        o_17 = False
        p_17 = w_16
        dr_17 = East
        w_17 = via_17
        tail_set(ex_17)
        tail_set = set_17
    if o_23:
        if b_23:
            w_16()
            move(West)
            cur_s6 = s6_23
            cur_s7 = s7_23
            return
        o_23 = False
        p_23 = w_16
        dr_23 = West
        w_23 = via_23
        tail_set(ex_23)
        tail_set = set_23
    if o_24:
        if b_24:
            w_16()
            move(North)
            cur_s6 = s6_24
            cur_s7 = s7_24
            return
        o_24 = False
        p_24 = w_16
        dr_24 = North
        w_24 = via_24
        tail_set(ex_24)
        tail_set = set_24
    if o_8:
        if b_8:
            w_16()
            move(South)
            cur_s6 = s6_8
            cur_s7 = s7_8
            return
        o_8 = False
        p_8 = w_16
        dr_8 = South
        w_8 = via_8
        tail_set(ex_8)
        tail_set = set_8
    nxt_16()

def ex_17():
    global cur_s6
    global cur_s7
    global tail_set
    global o_18
    global p_18
    global dr_18
    global w_18
    global o_16
    global p_16
    global dr_16
    global w_16
    global o_25
    global p_25
    global dr_25
    global w_25
    global o_9
    global p_9
    global dr_9
    global w_9
    if o_18:
        if b_18:
            w_17()
            move(East)
            cur_s6 = s6_18
            cur_s7 = s7_18
            return
        o_18 = False
        p_18 = w_17
        dr_18 = East
        w_18 = via_18
        tail_set(ex_18)
        tail_set = set_18
    if o_16:
        if b_16:
            w_17()
            move(West)
            cur_s6 = s6_16
            cur_s7 = s7_16
            return
        o_16 = False
        p_16 = w_17
        dr_16 = West
        w_16 = via_16
        tail_set(ex_16)
        tail_set = set_16
    if o_25:
        if b_25:
            w_17()
            move(North)
            cur_s6 = s6_25
            cur_s7 = s7_25
            return
        o_25 = False
        p_25 = w_17
        dr_25 = North
        w_25 = via_25
        tail_set(ex_25)
        tail_set = set_25
    if o_9:
        if b_9:
            w_17()
            move(South)
            cur_s6 = s6_9
            cur_s7 = s7_9
            return
        o_9 = False
        p_9 = w_17
        dr_9 = South
        w_9 = via_9
        tail_set(ex_9)
        tail_set = set_9
    nxt_17()

def ex_18():
    global cur_s6
    global cur_s7
    global tail_set
    global o_19
    global p_19
    global dr_19
    global w_19
    global o_17
    global p_17
    global dr_17
    global w_17
    global o_26
    global p_26
    global dr_26
    global w_26
    global o_10
    global p_10
    global dr_10
    global w_10
    if o_19:
        if b_19:
            w_18()
            move(East)
            cur_s6 = s6_19
            cur_s7 = s7_19
            return
        o_19 = False
        p_19 = w_18
        dr_19 = East
        w_19 = via_19
        tail_set(ex_19)
        tail_set = set_19
    if o_17:
        if b_17:
            w_18()
            move(West)
            cur_s6 = s6_17
            cur_s7 = s7_17
            return
        o_17 = False
        p_17 = w_18
        dr_17 = West
        w_17 = via_17
        tail_set(ex_17)
        tail_set = set_17
    if o_26:
        if b_26:
            w_18()
            move(North)
            cur_s6 = s6_26
            cur_s7 = s7_26
            return
        o_26 = False
        p_26 = w_18
        dr_26 = North
        w_26 = via_26
        tail_set(ex_26)
        tail_set = set_26
    if o_10:
        if b_10:
            w_18()
            move(South)
            cur_s6 = s6_10
            cur_s7 = s7_10
            return
        o_10 = False
        p_10 = w_18
        dr_10 = South
        w_10 = via_10
        tail_set(ex_10)
        tail_set = set_10
    nxt_18()

def ex_19():
    global cur_s6
    global cur_s7
    global tail_set
    global o_20
    global p_20
    global dr_20
    global w_20
    global o_18
    global p_18
    global dr_18
    global w_18
    global o_27
    global p_27
    global dr_27
    global w_27
    global o_11
    global p_11
    global dr_11
    global w_11
    if o_20:
        if b_20:
            w_19()
            move(East)
            cur_s6 = s6_20
            cur_s7 = s7_20
            return
        o_20 = False
        p_20 = w_19
        dr_20 = East
        w_20 = via_20
        tail_set(ex_20)
        tail_set = set_20
    if o_18:
        if b_18:
            w_19()
            move(West)
            cur_s6 = s6_18
            cur_s7 = s7_18
            return
        o_18 = False
        p_18 = w_19
        dr_18 = West
        w_18 = via_18
        tail_set(ex_18)
        tail_set = set_18
    if o_27:
        if b_27:
            w_19()
            move(North)
            cur_s6 = s6_27
            cur_s7 = s7_27
            return
        o_27 = False
        p_27 = w_19
        dr_27 = North
        w_27 = via_27
        tail_set(ex_27)
        tail_set = set_27
    if o_11:
        if b_11:
            w_19()
            move(South)
            cur_s6 = s6_11
            cur_s7 = s7_11
            return
        o_11 = False
        p_11 = w_19
        dr_11 = South
        w_11 = via_11
        tail_set(ex_11)
        tail_set = set_11
    nxt_19()

def ex_20():
    global cur_s6
    global cur_s7
    global tail_set
    global o_21
    global p_21
    global dr_21
    global w_21
    global o_19
    global p_19
    global dr_19
    global w_19
    global o_28
    global p_28
    global dr_28
    global w_28
    global o_12
    global p_12
    global dr_12
    global w_12
    if o_21:
        if b_21:
            w_20()
            move(East)
            cur_s6 = s6_21
            cur_s7 = s7_21
            return
        o_21 = False
        p_21 = w_20
        dr_21 = East
        w_21 = via_21
        tail_set(ex_21)
        tail_set = set_21
    if o_19:
        if b_19:
            w_20()
            move(West)
            cur_s6 = s6_19
            cur_s7 = s7_19
            return
        o_19 = False
        p_19 = w_20
        dr_19 = West
        w_19 = via_19
        tail_set(ex_19)
        tail_set = set_19
    if o_28:
        if b_28:
            w_20()
            move(North)
            cur_s6 = s6_28
            cur_s7 = s7_28
            return
        o_28 = False
        p_28 = w_20
        dr_28 = North
        w_28 = via_28
        tail_set(ex_28)
        tail_set = set_28
    if o_12:
        if b_12:
            w_20()
            move(South)
            cur_s6 = s6_12
            cur_s7 = s7_12
            return
        o_12 = False
        p_12 = w_20
        dr_12 = South
        w_12 = via_12
        tail_set(ex_12)
        tail_set = set_12
    nxt_20()

def ex_21():
    global cur_s6
    global cur_s7
    global tail_set
    global o_22
    global p_22
    global dr_22
    global w_22
    global o_20
    global p_20
    global dr_20
    global w_20
    global o_29
    global p_29
    global dr_29
    global w_29
    global o_13
    global p_13
    global dr_13
    global w_13
    if o_22:
        if b_22:
            w_21()
            move(East)
            cur_s6 = s6_22
            cur_s7 = s7_22
            return
        o_22 = False
        p_22 = w_21
        dr_22 = East
        w_22 = via_22
        tail_set(ex_22)
        tail_set = set_22
    if o_20:
        if b_20:
            w_21()
            move(West)
            cur_s6 = s6_20
            cur_s7 = s7_20
            return
        o_20 = False
        p_20 = w_21
        dr_20 = West
        w_20 = via_20
        tail_set(ex_20)
        tail_set = set_20
    if o_29:
        if b_29:
            w_21()
            move(North)
            cur_s6 = s6_29
            cur_s7 = s7_29
            return
        o_29 = False
        p_29 = w_21
        dr_29 = North
        w_29 = via_29
        tail_set(ex_29)
        tail_set = set_29
    if o_13:
        if b_13:
            w_21()
            move(South)
            cur_s6 = s6_13
            cur_s7 = s7_13
            return
        o_13 = False
        p_13 = w_21
        dr_13 = South
        w_13 = via_13
        tail_set(ex_13)
        tail_set = set_13
    nxt_21()

def ex_22():
    global cur_s6
    global cur_s7
    global tail_set
    global o_23
    global p_23
    global dr_23
    global w_23
    global o_21
    global p_21
    global dr_21
    global w_21
    global o_30
    global p_30
    global dr_30
    global w_30
    global o_14
    global p_14
    global dr_14
    global w_14
    if o_23:
        if b_23:
            w_22()
            move(East)
            cur_s6 = s6_23
            cur_s7 = s7_23
            return
        o_23 = False
        p_23 = w_22
        dr_23 = East
        w_23 = via_23
        tail_set(ex_23)
        tail_set = set_23
    if o_21:
        if b_21:
            w_22()
            move(West)
            cur_s6 = s6_21
            cur_s7 = s7_21
            return
        o_21 = False
        p_21 = w_22
        dr_21 = West
        w_21 = via_21
        tail_set(ex_21)
        tail_set = set_21
    if o_30:
        if b_30:
            w_22()
            move(North)
            cur_s6 = s6_30
            cur_s7 = s7_30
            return
        o_30 = False
        p_30 = w_22
        dr_30 = North
        w_30 = via_30
        tail_set(ex_30)
        tail_set = set_30
    if o_14:
        if b_14:
            w_22()
            move(South)
            cur_s6 = s6_14
            cur_s7 = s7_14
            return
        o_14 = False
        p_14 = w_22
        dr_14 = South
        w_14 = via_14
        tail_set(ex_14)
        tail_set = set_14
    nxt_22()

def ex_23():
    global cur_s6
    global cur_s7
    global tail_set
    global o_16
    global p_16
    global dr_16
    global w_16
    global o_22
    global p_22
    global dr_22
    global w_22
    global o_31
    global p_31
    global dr_31
    global w_31
    global o_15
    global p_15
    global dr_15
    global w_15
    if o_16:
        if b_16:
            w_23()
            move(East)
            cur_s6 = s6_16
            cur_s7 = s7_16
            return
        o_16 = False
        p_16 = w_23
        dr_16 = East
        w_16 = via_16
        tail_set(ex_16)
        tail_set = set_16
    if o_22:
        if b_22:
            w_23()
            move(West)
            cur_s6 = s6_22
            cur_s7 = s7_22
            return
        o_22 = False
        p_22 = w_23
        dr_22 = West
        w_22 = via_22
        tail_set(ex_22)
        tail_set = set_22
    if o_31:
        if b_31:
            w_23()
            move(North)
            cur_s6 = s6_31
            cur_s7 = s7_31
            return
        o_31 = False
        p_31 = w_23
        dr_31 = North
        w_31 = via_31
        tail_set(ex_31)
        tail_set = set_31
    if o_15:
        if b_15:
            w_23()
            move(South)
            cur_s6 = s6_15
            cur_s7 = s7_15
            return
        o_15 = False
        p_15 = w_23
        dr_15 = South
        w_15 = via_15
        tail_set(ex_15)
        tail_set = set_15
    nxt_23()

def ex_24():
    global cur_s6
    global cur_s7
    global tail_set
    global o_25
    global p_25
    global dr_25
    global w_25
    global o_31
    global p_31
    global dr_31
    global w_31
    global o_32
    global p_32
    global dr_32
    global w_32
    global o_16
    global p_16
    global dr_16
    global w_16
    if o_25:
        if b_25:
            w_24()
            move(East)
            cur_s6 = s6_25
            cur_s7 = s7_25
            return
        o_25 = False
        p_25 = w_24
        dr_25 = East
        w_25 = via_25
        tail_set(ex_25)
        tail_set = set_25
    if o_31:
        if b_31:
            w_24()
            move(West)
            cur_s6 = s6_31
            cur_s7 = s7_31
            return
        o_31 = False
        p_31 = w_24
        dr_31 = West
        w_31 = via_31
        tail_set(ex_31)
        tail_set = set_31
    if o_32:
        if b_32:
            w_24()
            move(North)
            cur_s6 = s6_32
            cur_s7 = s7_32
            return
        o_32 = False
        p_32 = w_24
        dr_32 = North
        w_32 = via_32
        tail_set(ex_32)
        tail_set = set_32
    if o_16:
        if b_16:
            w_24()
            move(South)
            cur_s6 = s6_16
            cur_s7 = s7_16
            return
        o_16 = False
        p_16 = w_24
        dr_16 = South
        w_16 = via_16
        tail_set(ex_16)
        tail_set = set_16
    nxt_24()

def ex_25():
    global cur_s6
    global cur_s7
    global tail_set
    global o_26
    global p_26
    global dr_26
    global w_26
    global o_24
    global p_24
    global dr_24
    global w_24
    global o_33
    global p_33
    global dr_33
    global w_33
    global o_17
    global p_17
    global dr_17
    global w_17
    if o_26:
        if b_26:
            w_25()
            move(East)
            cur_s6 = s6_26
            cur_s7 = s7_26
            return
        o_26 = False
        p_26 = w_25
        dr_26 = East
        w_26 = via_26
        tail_set(ex_26)
        tail_set = set_26
    if o_24:
        if b_24:
            w_25()
            move(West)
            cur_s6 = s6_24
            cur_s7 = s7_24
            return
        o_24 = False
        p_24 = w_25
        dr_24 = West
        w_24 = via_24
        tail_set(ex_24)
        tail_set = set_24
    if o_33:
        if b_33:
            w_25()
            move(North)
            cur_s6 = s6_33
            cur_s7 = s7_33
            return
        o_33 = False
        p_33 = w_25
        dr_33 = North
        w_33 = via_33
        tail_set(ex_33)
        tail_set = set_33
    if o_17:
        if b_17:
            w_25()
            move(South)
            cur_s6 = s6_17
            cur_s7 = s7_17
            return
        o_17 = False
        p_17 = w_25
        dr_17 = South
        w_17 = via_17
        tail_set(ex_17)
        tail_set = set_17
    nxt_25()

def ex_26():
    global cur_s6
    global cur_s7
    global tail_set
    global o_27
    global p_27
    global dr_27
    global w_27
    global o_25
    global p_25
    global dr_25
    global w_25
    global o_34
    global p_34
    global dr_34
    global w_34
    global o_18
    global p_18
    global dr_18
    global w_18
    if o_27:
        if b_27:
            w_26()
            move(East)
            cur_s6 = s6_27
            cur_s7 = s7_27
            return
        o_27 = False
        p_27 = w_26
        dr_27 = East
        w_27 = via_27
        tail_set(ex_27)
        tail_set = set_27
    if o_25:
        if b_25:
            w_26()
            move(West)
            cur_s6 = s6_25
            cur_s7 = s7_25
            return
        o_25 = False
        p_25 = w_26
        dr_25 = West
        w_25 = via_25
        tail_set(ex_25)
        tail_set = set_25
    if o_34:
        if b_34:
            w_26()
            move(North)
            cur_s6 = s6_34
            cur_s7 = s7_34
            return
        o_34 = False
        p_34 = w_26
        dr_34 = North
        w_34 = via_34
        tail_set(ex_34)
        tail_set = set_34
    if o_18:
        if b_18:
            w_26()
            move(South)
            cur_s6 = s6_18
            cur_s7 = s7_18
            return
        o_18 = False
        p_18 = w_26
        dr_18 = South
        w_18 = via_18
        tail_set(ex_18)
        tail_set = set_18
    nxt_26()

def ex_27():
    global cur_s6
    global cur_s7
    global tail_set
    global o_28
    global p_28
    global dr_28
    global w_28
    global o_26
    global p_26
    global dr_26
    global w_26
    global o_35
    global p_35
    global dr_35
    global w_35
    global o_19
    global p_19
    global dr_19
    global w_19
    if o_28:
        if b_28:
            w_27()
            move(East)
            cur_s6 = s6_28
            cur_s7 = s7_28
            return
        o_28 = False
        p_28 = w_27
        dr_28 = East
        w_28 = via_28
        tail_set(ex_28)
        tail_set = set_28
    if o_26:
        if b_26:
            w_27()
            move(West)
            cur_s6 = s6_26
            cur_s7 = s7_26
            return
        o_26 = False
        p_26 = w_27
        dr_26 = West
        w_26 = via_26
        tail_set(ex_26)
        tail_set = set_26
    if o_35:
        if b_35:
            w_27()
            move(North)
            cur_s6 = s6_35
            cur_s7 = s7_35
            return
        o_35 = False
        p_35 = w_27
        dr_35 = North
        w_35 = via_35
        tail_set(ex_35)
        tail_set = set_35
    if o_19:
        if b_19:
            w_27()
            move(South)
            cur_s6 = s6_19
            cur_s7 = s7_19
            return
        o_19 = False
        p_19 = w_27
        dr_19 = South
        w_19 = via_19
        tail_set(ex_19)
        tail_set = set_19
    nxt_27()

def ex_28():
    global cur_s6
    global cur_s7
    global tail_set
    global o_29
    global p_29
    global dr_29
    global w_29
    global o_27
    global p_27
    global dr_27
    global w_27
    global o_36
    global p_36
    global dr_36
    global w_36
    global o_20
    global p_20
    global dr_20
    global w_20
    if o_29:
        if b_29:
            w_28()
            move(East)
            cur_s6 = s6_29
            cur_s7 = s7_29
            return
        o_29 = False
        p_29 = w_28
        dr_29 = East
        w_29 = via_29
        tail_set(ex_29)
        tail_set = set_29
    if o_27:
        if b_27:
            w_28()
            move(West)
            cur_s6 = s6_27
            cur_s7 = s7_27
            return
        o_27 = False
        p_27 = w_28
        dr_27 = West
        w_27 = via_27
        tail_set(ex_27)
        tail_set = set_27
    if o_36:
        if b_36:
            w_28()
            move(North)
            cur_s6 = s6_36
            cur_s7 = s7_36
            return
        o_36 = False
        p_36 = w_28
        dr_36 = North
        w_36 = via_36
        tail_set(ex_36)
        tail_set = set_36
    if o_20:
        if b_20:
            w_28()
            move(South)
            cur_s6 = s6_20
            cur_s7 = s7_20
            return
        o_20 = False
        p_20 = w_28
        dr_20 = South
        w_20 = via_20
        tail_set(ex_20)
        tail_set = set_20
    nxt_28()

def ex_29():
    global cur_s6
    global cur_s7
    global tail_set
    global o_30
    global p_30
    global dr_30
    global w_30
    global o_28
    global p_28
    global dr_28
    global w_28
    global o_37
    global p_37
    global dr_37
    global w_37
    global o_21
    global p_21
    global dr_21
    global w_21
    if o_30:
        if b_30:
            w_29()
            move(East)
            cur_s6 = s6_30
            cur_s7 = s7_30
            return
        o_30 = False
        p_30 = w_29
        dr_30 = East
        w_30 = via_30
        tail_set(ex_30)
        tail_set = set_30
    if o_28:
        if b_28:
            w_29()
            move(West)
            cur_s6 = s6_28
            cur_s7 = s7_28
            return
        o_28 = False
        p_28 = w_29
        dr_28 = West
        w_28 = via_28
        tail_set(ex_28)
        tail_set = set_28
    if o_37:
        if b_37:
            w_29()
            move(North)
            cur_s6 = s6_37
            cur_s7 = s7_37
            return
        o_37 = False
        p_37 = w_29
        dr_37 = North
        w_37 = via_37
        tail_set(ex_37)
        tail_set = set_37
    if o_21:
        if b_21:
            w_29()
            move(South)
            cur_s6 = s6_21
            cur_s7 = s7_21
            return
        o_21 = False
        p_21 = w_29
        dr_21 = South
        w_21 = via_21
        tail_set(ex_21)
        tail_set = set_21
    nxt_29()

def ex_30():
    global cur_s6
    global cur_s7
    global tail_set
    global o_31
    global p_31
    global dr_31
    global w_31
    global o_29
    global p_29
    global dr_29
    global w_29
    global o_38
    global p_38
    global dr_38
    global w_38
    global o_22
    global p_22
    global dr_22
    global w_22
    if o_31:
        if b_31:
            w_30()
            move(East)
            cur_s6 = s6_31
            cur_s7 = s7_31
            return
        o_31 = False
        p_31 = w_30
        dr_31 = East
        w_31 = via_31
        tail_set(ex_31)
        tail_set = set_31
    if o_29:
        if b_29:
            w_30()
            move(West)
            cur_s6 = s6_29
            cur_s7 = s7_29
            return
        o_29 = False
        p_29 = w_30
        dr_29 = West
        w_29 = via_29
        tail_set(ex_29)
        tail_set = set_29
    if o_38:
        if b_38:
            w_30()
            move(North)
            cur_s6 = s6_38
            cur_s7 = s7_38
            return
        o_38 = False
        p_38 = w_30
        dr_38 = North
        w_38 = via_38
        tail_set(ex_38)
        tail_set = set_38
    if o_22:
        if b_22:
            w_30()
            move(South)
            cur_s6 = s6_22
            cur_s7 = s7_22
            return
        o_22 = False
        p_22 = w_30
        dr_22 = South
        w_22 = via_22
        tail_set(ex_22)
        tail_set = set_22
    nxt_30()

def ex_31():
    global cur_s6
    global cur_s7
    global tail_set
    global o_24
    global p_24
    global dr_24
    global w_24
    global o_30
    global p_30
    global dr_30
    global w_30
    global o_39
    global p_39
    global dr_39
    global w_39
    global o_23
    global p_23
    global dr_23
    global w_23
    if o_24:
        if b_24:
            w_31()
            move(East)
            cur_s6 = s6_24
            cur_s7 = s7_24
            return
        o_24 = False
        p_24 = w_31
        dr_24 = East
        w_24 = via_24
        tail_set(ex_24)
        tail_set = set_24
    if o_30:
        if b_30:
            w_31()
            move(West)
            cur_s6 = s6_30
            cur_s7 = s7_30
            return
        o_30 = False
        p_30 = w_31
        dr_30 = West
        w_30 = via_30
        tail_set(ex_30)
        tail_set = set_30
    if o_39:
        if b_39:
            w_31()
            move(North)
            cur_s6 = s6_39
            cur_s7 = s7_39
            return
        o_39 = False
        p_39 = w_31
        dr_39 = North
        w_39 = via_39
        tail_set(ex_39)
        tail_set = set_39
    if o_23:
        if b_23:
            w_31()
            move(South)
            cur_s6 = s6_23
            cur_s7 = s7_23
            return
        o_23 = False
        p_23 = w_31
        dr_23 = South
        w_23 = via_23
        tail_set(ex_23)
        tail_set = set_23
    nxt_31()

def ex_32():
    global cur_s6
    global cur_s7
    global tail_set
    global o_33
    global p_33
    global dr_33
    global w_33
    global o_39
    global p_39
    global dr_39
    global w_39
    global o_40
    global p_40
    global dr_40
    global w_40
    global o_24
    global p_24
    global dr_24
    global w_24
    if o_33:
        if b_33:
            w_32()
            move(East)
            cur_s6 = s6_33
            cur_s7 = s7_33
            return
        o_33 = False
        p_33 = w_32
        dr_33 = East
        w_33 = via_33
        tail_set(ex_33)
        tail_set = set_33
    if o_39:
        if b_39:
            w_32()
            move(West)
            cur_s6 = s6_39
            cur_s7 = s7_39
            return
        o_39 = False
        p_39 = w_32
        dr_39 = West
        w_39 = via_39
        tail_set(ex_39)
        tail_set = set_39
    if o_40:
        if b_40:
            w_32()
            move(North)
            cur_s6 = s6_40
            cur_s7 = s7_40
            return
        o_40 = False
        p_40 = w_32
        dr_40 = North
        w_40 = via_40
        tail_set(ex_40)
        tail_set = set_40
    if o_24:
        if b_24:
            w_32()
            move(South)
            cur_s6 = s6_24
            cur_s7 = s7_24
            return
        o_24 = False
        p_24 = w_32
        dr_24 = South
        w_24 = via_24
        tail_set(ex_24)
        tail_set = set_24
    nxt_32()

def ex_33():
    global cur_s6
    global cur_s7
    global tail_set
    global o_34
    global p_34
    global dr_34
    global w_34
    global o_32
    global p_32
    global dr_32
    global w_32
    global o_41
    global p_41
    global dr_41
    global w_41
    global o_25
    global p_25
    global dr_25
    global w_25
    if o_34:
        if b_34:
            w_33()
            move(East)
            cur_s6 = s6_34
            cur_s7 = s7_34
            return
        o_34 = False
        p_34 = w_33
        dr_34 = East
        w_34 = via_34
        tail_set(ex_34)
        tail_set = set_34
    if o_32:
        if b_32:
            w_33()
            move(West)
            cur_s6 = s6_32
            cur_s7 = s7_32
            return
        o_32 = False
        p_32 = w_33
        dr_32 = West
        w_32 = via_32
        tail_set(ex_32)
        tail_set = set_32
    if o_41:
        if b_41:
            w_33()
            move(North)
            cur_s6 = s6_41
            cur_s7 = s7_41
            return
        o_41 = False
        p_41 = w_33
        dr_41 = North
        w_41 = via_41
        tail_set(ex_41)
        tail_set = set_41
    if o_25:
        if b_25:
            w_33()
            move(South)
            cur_s6 = s6_25
            cur_s7 = s7_25
            return
        o_25 = False
        p_25 = w_33
        dr_25 = South
        w_25 = via_25
        tail_set(ex_25)
        tail_set = set_25
    nxt_33()

def ex_34():
    global cur_s6
    global cur_s7
    global tail_set
    global o_35
    global p_35
    global dr_35
    global w_35
    global o_33
    global p_33
    global dr_33
    global w_33
    global o_42
    global p_42
    global dr_42
    global w_42
    global o_26
    global p_26
    global dr_26
    global w_26
    if o_35:
        if b_35:
            w_34()
            move(East)
            cur_s6 = s6_35
            cur_s7 = s7_35
            return
        o_35 = False
        p_35 = w_34
        dr_35 = East
        w_35 = via_35
        tail_set(ex_35)
        tail_set = set_35
    if o_33:
        if b_33:
            w_34()
            move(West)
            cur_s6 = s6_33
            cur_s7 = s7_33
            return
        o_33 = False
        p_33 = w_34
        dr_33 = West
        w_33 = via_33
        tail_set(ex_33)
        tail_set = set_33
    if o_42:
        if b_42:
            w_34()
            move(North)
            cur_s6 = s6_42
            cur_s7 = s7_42
            return
        o_42 = False
        p_42 = w_34
        dr_42 = North
        w_42 = via_42
        tail_set(ex_42)
        tail_set = set_42
    if o_26:
        if b_26:
            w_34()
            move(South)
            cur_s6 = s6_26
            cur_s7 = s7_26
            return
        o_26 = False
        p_26 = w_34
        dr_26 = South
        w_26 = via_26
        tail_set(ex_26)
        tail_set = set_26
    nxt_34()

def ex_35():
    global cur_s6
    global cur_s7
    global tail_set
    global o_36
    global p_36
    global dr_36
    global w_36
    global o_34
    global p_34
    global dr_34
    global w_34
    global o_43
    global p_43
    global dr_43
    global w_43
    global o_27
    global p_27
    global dr_27
    global w_27
    if o_36:
        if b_36:
            w_35()
            move(East)
            cur_s6 = s6_36
            cur_s7 = s7_36
            return
        o_36 = False
        p_36 = w_35
        dr_36 = East
        w_36 = via_36
        tail_set(ex_36)
        tail_set = set_36
    if o_34:
        if b_34:
            w_35()
            move(West)
            cur_s6 = s6_34
            cur_s7 = s7_34
            return
        o_34 = False
        p_34 = w_35
        dr_34 = West
        w_34 = via_34
        tail_set(ex_34)
        tail_set = set_34
    if o_43:
        if b_43:
            w_35()
            move(North)
            cur_s6 = s6_43
            cur_s7 = s7_43
            return
        o_43 = False
        p_43 = w_35
        dr_43 = North
        w_43 = via_43
        tail_set(ex_43)
        tail_set = set_43
    if o_27:
        if b_27:
            w_35()
            move(South)
            cur_s6 = s6_27
            cur_s7 = s7_27
            return
        o_27 = False
        p_27 = w_35
        dr_27 = South
        w_27 = via_27
        tail_set(ex_27)
        tail_set = set_27
    nxt_35()

def ex_36():
    global cur_s6
    global cur_s7
    global tail_set
    global o_37
    global p_37
    global dr_37
    global w_37
    global o_35
    global p_35
    global dr_35
    global w_35
    global o_44
    global p_44
    global dr_44
    global w_44
    global o_28
    global p_28
    global dr_28
    global w_28
    if o_37:
        if b_37:
            w_36()
            move(East)
            cur_s6 = s6_37
            cur_s7 = s7_37
            return
        o_37 = False
        p_37 = w_36
        dr_37 = East
        w_37 = via_37
        tail_set(ex_37)
        tail_set = set_37
    if o_35:
        if b_35:
            w_36()
            move(West)
            cur_s6 = s6_35
            cur_s7 = s7_35
            return
        o_35 = False
        p_35 = w_36
        dr_35 = West
        w_35 = via_35
        tail_set(ex_35)
        tail_set = set_35
    if o_44:
        if b_44:
            w_36()
            move(North)
            cur_s6 = s6_44
            cur_s7 = s7_44
            return
        o_44 = False
        p_44 = w_36
        dr_44 = North
        w_44 = via_44
        tail_set(ex_44)
        tail_set = set_44
    if o_28:
        if b_28:
            w_36()
            move(South)
            cur_s6 = s6_28
            cur_s7 = s7_28
            return
        o_28 = False
        p_28 = w_36
        dr_28 = South
        w_28 = via_28
        tail_set(ex_28)
        tail_set = set_28
    nxt_36()

def ex_37():
    global cur_s6
    global cur_s7
    global tail_set
    global o_38
    global p_38
    global dr_38
    global w_38
    global o_36
    global p_36
    global dr_36
    global w_36
    global o_45
    global p_45
    global dr_45
    global w_45
    global o_29
    global p_29
    global dr_29
    global w_29
    if o_38:
        if b_38:
            w_37()
            move(East)
            cur_s6 = s6_38
            cur_s7 = s7_38
            return
        o_38 = False
        p_38 = w_37
        dr_38 = East
        w_38 = via_38
        tail_set(ex_38)
        tail_set = set_38
    if o_36:
        if b_36:
            w_37()
            move(West)
            cur_s6 = s6_36
            cur_s7 = s7_36
            return
        o_36 = False
        p_36 = w_37
        dr_36 = West
        w_36 = via_36
        tail_set(ex_36)
        tail_set = set_36
    if o_45:
        if b_45:
            w_37()
            move(North)
            cur_s6 = s6_45
            cur_s7 = s7_45
            return
        o_45 = False
        p_45 = w_37
        dr_45 = North
        w_45 = via_45
        tail_set(ex_45)
        tail_set = set_45
    if o_29:
        if b_29:
            w_37()
            move(South)
            cur_s6 = s6_29
            cur_s7 = s7_29
            return
        o_29 = False
        p_29 = w_37
        dr_29 = South
        w_29 = via_29
        tail_set(ex_29)
        tail_set = set_29
    nxt_37()

def ex_38():
    global cur_s6
    global cur_s7
    global tail_set
    global o_39
    global p_39
    global dr_39
    global w_39
    global o_37
    global p_37
    global dr_37
    global w_37
    global o_46
    global p_46
    global dr_46
    global w_46
    global o_30
    global p_30
    global dr_30
    global w_30
    if o_39:
        if b_39:
            w_38()
            move(East)
            cur_s6 = s6_39
            cur_s7 = s7_39
            return
        o_39 = False
        p_39 = w_38
        dr_39 = East
        w_39 = via_39
        tail_set(ex_39)
        tail_set = set_39
    if o_37:
        if b_37:
            w_38()
            move(West)
            cur_s6 = s6_37
            cur_s7 = s7_37
            return
        o_37 = False
        p_37 = w_38
        dr_37 = West
        w_37 = via_37
        tail_set(ex_37)
        tail_set = set_37
    if o_46:
        if b_46:
            w_38()
            move(North)
            cur_s6 = s6_46
            cur_s7 = s7_46
            return
        o_46 = False
        p_46 = w_38
        dr_46 = North
        w_46 = via_46
        tail_set(ex_46)
        tail_set = set_46
    if o_30:
        if b_30:
            w_38()
            move(South)
            cur_s6 = s6_30
            cur_s7 = s7_30
            return
        o_30 = False
        p_30 = w_38
        dr_30 = South
        w_30 = via_30
        tail_set(ex_30)
        tail_set = set_30
    nxt_38()

def ex_39():
    global cur_s6
    global cur_s7
    global tail_set
    global o_32
    global p_32
    global dr_32
    global w_32
    global o_38
    global p_38
    global dr_38
    global w_38
    global o_47
    global p_47
    global dr_47
    global w_47
    global o_31
    global p_31
    global dr_31
    global w_31
    if o_32:
        if b_32:
            w_39()
            move(East)
            cur_s6 = s6_32
            cur_s7 = s7_32
            return
        o_32 = False
        p_32 = w_39
        dr_32 = East
        w_32 = via_32
        tail_set(ex_32)
        tail_set = set_32
    if o_38:
        if b_38:
            w_39()
            move(West)
            cur_s6 = s6_38
            cur_s7 = s7_38
            return
        o_38 = False
        p_38 = w_39
        dr_38 = West
        w_38 = via_38
        tail_set(ex_38)
        tail_set = set_38
    if o_47:
        if b_47:
            w_39()
            move(North)
            cur_s6 = s6_47
            cur_s7 = s7_47
            return
        o_47 = False
        p_47 = w_39
        dr_47 = North
        w_47 = via_47
        tail_set(ex_47)
        tail_set = set_47
    if o_31:
        if b_31:
            w_39()
            move(South)
            cur_s6 = s6_31
            cur_s7 = s7_31
            return
        o_31 = False
        p_31 = w_39
        dr_31 = South
        w_31 = via_31
        tail_set(ex_31)
        tail_set = set_31
    nxt_39()

def ex_40():
    global cur_s6
    global cur_s7
    global tail_set
    global o_41
    global p_41
    global dr_41
    global w_41
    global o_47
    global p_47
    global dr_47
    global w_47
    global o_48
    global p_48
    global dr_48
    global w_48
    global o_32
    global p_32
    global dr_32
    global w_32
    if o_41:
        if b_41:
            w_40()
            move(East)
            cur_s6 = s6_41
            cur_s7 = s7_41
            return
        o_41 = False
        p_41 = w_40
        dr_41 = East
        w_41 = via_41
        tail_set(ex_41)
        tail_set = set_41
    if o_47:
        if b_47:
            w_40()
            move(West)
            cur_s6 = s6_47
            cur_s7 = s7_47
            return
        o_47 = False
        p_47 = w_40
        dr_47 = West
        w_47 = via_47
        tail_set(ex_47)
        tail_set = set_47
    if o_48:
        if b_48:
            w_40()
            move(North)
            cur_s6 = s6_48
            cur_s7 = s7_48
            return
        o_48 = False
        p_48 = w_40
        dr_48 = North
        w_48 = via_48
        tail_set(ex_48)
        tail_set = set_48
    if o_32:
        if b_32:
            w_40()
            move(South)
            cur_s6 = s6_32
            cur_s7 = s7_32
            return
        o_32 = False
        p_32 = w_40
        dr_32 = South
        w_32 = via_32
        tail_set(ex_32)
        tail_set = set_32
    nxt_40()

def ex_41():
    global cur_s6
    global cur_s7
    global tail_set
    global o_42
    global p_42
    global dr_42
    global w_42
    global o_40
    global p_40
    global dr_40
    global w_40
    global o_49
    global p_49
    global dr_49
    global w_49
    global o_33
    global p_33
    global dr_33
    global w_33
    if o_42:
        if b_42:
            w_41()
            move(East)
            cur_s6 = s6_42
            cur_s7 = s7_42
            return
        o_42 = False
        p_42 = w_41
        dr_42 = East
        w_42 = via_42
        tail_set(ex_42)
        tail_set = set_42
    if o_40:
        if b_40:
            w_41()
            move(West)
            cur_s6 = s6_40
            cur_s7 = s7_40
            return
        o_40 = False
        p_40 = w_41
        dr_40 = West
        w_40 = via_40
        tail_set(ex_40)
        tail_set = set_40
    if o_49:
        if b_49:
            w_41()
            move(North)
            cur_s6 = s6_49
            cur_s7 = s7_49
            return
        o_49 = False
        p_49 = w_41
        dr_49 = North
        w_49 = via_49
        tail_set(ex_49)
        tail_set = set_49
    if o_33:
        if b_33:
            w_41()
            move(South)
            cur_s6 = s6_33
            cur_s7 = s7_33
            return
        o_33 = False
        p_33 = w_41
        dr_33 = South
        w_33 = via_33
        tail_set(ex_33)
        tail_set = set_33
    nxt_41()

def ex_42():
    global cur_s6
    global cur_s7
    global tail_set
    global o_43
    global p_43
    global dr_43
    global w_43
    global o_41
    global p_41
    global dr_41
    global w_41
    global o_50
    global p_50
    global dr_50
    global w_50
    global o_34
    global p_34
    global dr_34
    global w_34
    if o_43:
        if b_43:
            w_42()
            move(East)
            cur_s6 = s6_43
            cur_s7 = s7_43
            return
        o_43 = False
        p_43 = w_42
        dr_43 = East
        w_43 = via_43
        tail_set(ex_43)
        tail_set = set_43
    if o_41:
        if b_41:
            w_42()
            move(West)
            cur_s6 = s6_41
            cur_s7 = s7_41
            return
        o_41 = False
        p_41 = w_42
        dr_41 = West
        w_41 = via_41
        tail_set(ex_41)
        tail_set = set_41
    if o_50:
        if b_50:
            w_42()
            move(North)
            cur_s6 = s6_50
            cur_s7 = s7_50
            return
        o_50 = False
        p_50 = w_42
        dr_50 = North
        w_50 = via_50
        tail_set(ex_50)
        tail_set = set_50
    if o_34:
        if b_34:
            w_42()
            move(South)
            cur_s6 = s6_34
            cur_s7 = s7_34
            return
        o_34 = False
        p_34 = w_42
        dr_34 = South
        w_34 = via_34
        tail_set(ex_34)
        tail_set = set_34
    nxt_42()

def ex_43():
    global cur_s6
    global cur_s7
    global tail_set
    global o_44
    global p_44
    global dr_44
    global w_44
    global o_42
    global p_42
    global dr_42
    global w_42
    global o_51
    global p_51
    global dr_51
    global w_51
    global o_35
    global p_35
    global dr_35
    global w_35
    if o_44:
        if b_44:
            w_43()
            move(East)
            cur_s6 = s6_44
            cur_s7 = s7_44
            return
        o_44 = False
        p_44 = w_43
        dr_44 = East
        w_44 = via_44
        tail_set(ex_44)
        tail_set = set_44
    if o_42:
        if b_42:
            w_43()
            move(West)
            cur_s6 = s6_42
            cur_s7 = s7_42
            return
        o_42 = False
        p_42 = w_43
        dr_42 = West
        w_42 = via_42
        tail_set(ex_42)
        tail_set = set_42
    if o_51:
        if b_51:
            w_43()
            move(North)
            cur_s6 = s6_51
            cur_s7 = s7_51
            return
        o_51 = False
        p_51 = w_43
        dr_51 = North
        w_51 = via_51
        tail_set(ex_51)
        tail_set = set_51
    if o_35:
        if b_35:
            w_43()
            move(South)
            cur_s6 = s6_35
            cur_s7 = s7_35
            return
        o_35 = False
        p_35 = w_43
        dr_35 = South
        w_35 = via_35
        tail_set(ex_35)
        tail_set = set_35
    nxt_43()

def ex_44():
    global cur_s6
    global cur_s7
    global tail_set
    global o_45
    global p_45
    global dr_45
    global w_45
    global o_43
    global p_43
    global dr_43
    global w_43
    global o_52
    global p_52
    global dr_52
    global w_52
    global o_36
    global p_36
    global dr_36
    global w_36
    if o_45:
        if b_45:
            w_44()
            move(East)
            cur_s6 = s6_45
            cur_s7 = s7_45
            return
        o_45 = False
        p_45 = w_44
        dr_45 = East
        w_45 = via_45
        tail_set(ex_45)
        tail_set = set_45
    if o_43:
        if b_43:
            w_44()
            move(West)
            cur_s6 = s6_43
            cur_s7 = s7_43
            return
        o_43 = False
        p_43 = w_44
        dr_43 = West
        w_43 = via_43
        tail_set(ex_43)
        tail_set = set_43
    if o_52:
        if b_52:
            w_44()
            move(North)
            cur_s6 = s6_52
            cur_s7 = s7_52
            return
        o_52 = False
        p_52 = w_44
        dr_52 = North
        w_52 = via_52
        tail_set(ex_52)
        tail_set = set_52
    if o_36:
        if b_36:
            w_44()
            move(South)
            cur_s6 = s6_36
            cur_s7 = s7_36
            return
        o_36 = False
        p_36 = w_44
        dr_36 = South
        w_36 = via_36
        tail_set(ex_36)
        tail_set = set_36
    nxt_44()

def ex_45():
    global cur_s6
    global cur_s7
    global tail_set
    global o_46
    global p_46
    global dr_46
    global w_46
    global o_44
    global p_44
    global dr_44
    global w_44
    global o_53
    global p_53
    global dr_53
    global w_53
    global o_37
    global p_37
    global dr_37
    global w_37
    if o_46:
        if b_46:
            w_45()
            move(East)
            cur_s6 = s6_46
            cur_s7 = s7_46
            return
        o_46 = False
        p_46 = w_45
        dr_46 = East
        w_46 = via_46
        tail_set(ex_46)
        tail_set = set_46
    if o_44:
        if b_44:
            w_45()
            move(West)
            cur_s6 = s6_44
            cur_s7 = s7_44
            return
        o_44 = False
        p_44 = w_45
        dr_44 = West
        w_44 = via_44
        tail_set(ex_44)
        tail_set = set_44
    if o_53:
        if b_53:
            w_45()
            move(North)
            cur_s6 = s6_53
            cur_s7 = s7_53
            return
        o_53 = False
        p_53 = w_45
        dr_53 = North
        w_53 = via_53
        tail_set(ex_53)
        tail_set = set_53
    if o_37:
        if b_37:
            w_45()
            move(South)
            cur_s6 = s6_37
            cur_s7 = s7_37
            return
        o_37 = False
        p_37 = w_45
        dr_37 = South
        w_37 = via_37
        tail_set(ex_37)
        tail_set = set_37
    nxt_45()

def ex_46():
    global cur_s6
    global cur_s7
    global tail_set
    global o_47
    global p_47
    global dr_47
    global w_47
    global o_45
    global p_45
    global dr_45
    global w_45
    global o_54
    global p_54
    global dr_54
    global w_54
    global o_38
    global p_38
    global dr_38
    global w_38
    if o_47:
        if b_47:
            w_46()
            move(East)
            cur_s6 = s6_47
            cur_s7 = s7_47
            return
        o_47 = False
        p_47 = w_46
        dr_47 = East
        w_47 = via_47
        tail_set(ex_47)
        tail_set = set_47
    if o_45:
        if b_45:
            w_46()
            move(West)
            cur_s6 = s6_45
            cur_s7 = s7_45
            return
        o_45 = False
        p_45 = w_46
        dr_45 = West
        w_45 = via_45
        tail_set(ex_45)
        tail_set = set_45
    if o_54:
        if b_54:
            w_46()
            move(North)
            cur_s6 = s6_54
            cur_s7 = s7_54
            return
        o_54 = False
        p_54 = w_46
        dr_54 = North
        w_54 = via_54
        tail_set(ex_54)
        tail_set = set_54
    if o_38:
        if b_38:
            w_46()
            move(South)
            cur_s6 = s6_38
            cur_s7 = s7_38
            return
        o_38 = False
        p_38 = w_46
        dr_38 = South
        w_38 = via_38
        tail_set(ex_38)
        tail_set = set_38
    nxt_46()

def ex_47():
    global cur_s6
    global cur_s7
    global tail_set
    global o_40
    global p_40
    global dr_40
    global w_40
    global o_46
    global p_46
    global dr_46
    global w_46
    global o_55
    global p_55
    global dr_55
    global w_55
    global o_39
    global p_39
    global dr_39
    global w_39
    if o_40:
        if b_40:
            w_47()
            move(East)
            cur_s6 = s6_40
            cur_s7 = s7_40
            return
        o_40 = False
        p_40 = w_47
        dr_40 = East
        w_40 = via_40
        tail_set(ex_40)
        tail_set = set_40
    if o_46:
        if b_46:
            w_47()
            move(West)
            cur_s6 = s6_46
            cur_s7 = s7_46
            return
        o_46 = False
        p_46 = w_47
        dr_46 = West
        w_46 = via_46
        tail_set(ex_46)
        tail_set = set_46
    if o_55:
        if b_55:
            w_47()
            move(North)
            cur_s6 = s6_55
            cur_s7 = s7_55
            return
        o_55 = False
        p_55 = w_47
        dr_55 = North
        w_55 = via_55
        tail_set(ex_55)
        tail_set = set_55
    if o_39:
        if b_39:
            w_47()
            move(South)
            cur_s6 = s6_39
            cur_s7 = s7_39
            return
        o_39 = False
        p_39 = w_47
        dr_39 = South
        w_39 = via_39
        tail_set(ex_39)
        tail_set = set_39
    nxt_47()

def ex_48():
    global cur_s6
    global cur_s7
    global tail_set
    global o_49
    global p_49
    global dr_49
    global w_49
    global o_55
    global p_55
    global dr_55
    global w_55
    global o_56
    global p_56
    global dr_56
    global w_56
    global o_40
    global p_40
    global dr_40
    global w_40
    if o_49:
        if b_49:
            w_48()
            move(East)
            cur_s6 = s6_49
            cur_s7 = s7_49
            return
        o_49 = False
        p_49 = w_48
        dr_49 = East
        w_49 = via_49
        tail_set(ex_49)
        tail_set = set_49
    if o_55:
        if b_55:
            w_48()
            move(West)
            cur_s6 = s6_55
            cur_s7 = s7_55
            return
        o_55 = False
        p_55 = w_48
        dr_55 = West
        w_55 = via_55
        tail_set(ex_55)
        tail_set = set_55
    if o_56:
        if b_56:
            w_48()
            move(North)
            cur_s6 = s6_56
            cur_s7 = s7_56
            return
        o_56 = False
        p_56 = w_48
        dr_56 = North
        w_56 = via_56
        tail_set(ex_56)
        tail_set = set_56
    if o_40:
        if b_40:
            w_48()
            move(South)
            cur_s6 = s6_40
            cur_s7 = s7_40
            return
        o_40 = False
        p_40 = w_48
        dr_40 = South
        w_40 = via_40
        tail_set(ex_40)
        tail_set = set_40
    nxt_48()

def ex_49():
    global cur_s6
    global cur_s7
    global tail_set
    global o_50
    global p_50
    global dr_50
    global w_50
    global o_48
    global p_48
    global dr_48
    global w_48
    global o_57
    global p_57
    global dr_57
    global w_57
    global o_41
    global p_41
    global dr_41
    global w_41
    if o_50:
        if b_50:
            w_49()
            move(East)
            cur_s6 = s6_50
            cur_s7 = s7_50
            return
        o_50 = False
        p_50 = w_49
        dr_50 = East
        w_50 = via_50
        tail_set(ex_50)
        tail_set = set_50
    if o_48:
        if b_48:
            w_49()
            move(West)
            cur_s6 = s6_48
            cur_s7 = s7_48
            return
        o_48 = False
        p_48 = w_49
        dr_48 = West
        w_48 = via_48
        tail_set(ex_48)
        tail_set = set_48
    if o_57:
        if b_57:
            w_49()
            move(North)
            cur_s6 = s6_57
            cur_s7 = s7_57
            return
        o_57 = False
        p_57 = w_49
        dr_57 = North
        w_57 = via_57
        tail_set(ex_57)
        tail_set = set_57
    if o_41:
        if b_41:
            w_49()
            move(South)
            cur_s6 = s6_41
            cur_s7 = s7_41
            return
        o_41 = False
        p_41 = w_49
        dr_41 = South
        w_41 = via_41
        tail_set(ex_41)
        tail_set = set_41
    nxt_49()

def ex_50():
    global cur_s6
    global cur_s7
    global tail_set
    global o_51
    global p_51
    global dr_51
    global w_51
    global o_49
    global p_49
    global dr_49
    global w_49
    global o_58
    global p_58
    global dr_58
    global w_58
    global o_42
    global p_42
    global dr_42
    global w_42
    if o_51:
        if b_51:
            w_50()
            move(East)
            cur_s6 = s6_51
            cur_s7 = s7_51
            return
        o_51 = False
        p_51 = w_50
        dr_51 = East
        w_51 = via_51
        tail_set(ex_51)
        tail_set = set_51
    if o_49:
        if b_49:
            w_50()
            move(West)
            cur_s6 = s6_49
            cur_s7 = s7_49
            return
        o_49 = False
        p_49 = w_50
        dr_49 = West
        w_49 = via_49
        tail_set(ex_49)
        tail_set = set_49
    if o_58:
        if b_58:
            w_50()
            move(North)
            cur_s6 = s6_58
            cur_s7 = s7_58
            return
        o_58 = False
        p_58 = w_50
        dr_58 = North
        w_58 = via_58
        tail_set(ex_58)
        tail_set = set_58
    if o_42:
        if b_42:
            w_50()
            move(South)
            cur_s6 = s6_42
            cur_s7 = s7_42
            return
        o_42 = False
        p_42 = w_50
        dr_42 = South
        w_42 = via_42
        tail_set(ex_42)
        tail_set = set_42
    nxt_50()

def ex_51():
    global cur_s6
    global cur_s7
    global tail_set
    global o_52
    global p_52
    global dr_52
    global w_52
    global o_50
    global p_50
    global dr_50
    global w_50
    global o_59
    global p_59
    global dr_59
    global w_59
    global o_43
    global p_43
    global dr_43
    global w_43
    if o_52:
        if b_52:
            w_51()
            move(East)
            cur_s6 = s6_52
            cur_s7 = s7_52
            return
        o_52 = False
        p_52 = w_51
        dr_52 = East
        w_52 = via_52
        tail_set(ex_52)
        tail_set = set_52
    if o_50:
        if b_50:
            w_51()
            move(West)
            cur_s6 = s6_50
            cur_s7 = s7_50
            return
        o_50 = False
        p_50 = w_51
        dr_50 = West
        w_50 = via_50
        tail_set(ex_50)
        tail_set = set_50
    if o_59:
        if b_59:
            w_51()
            move(North)
            cur_s6 = s6_59
            cur_s7 = s7_59
            return
        o_59 = False
        p_59 = w_51
        dr_59 = North
        w_59 = via_59
        tail_set(ex_59)
        tail_set = set_59
    if o_43:
        if b_43:
            w_51()
            move(South)
            cur_s6 = s6_43
            cur_s7 = s7_43
            return
        o_43 = False
        p_43 = w_51
        dr_43 = South
        w_43 = via_43
        tail_set(ex_43)
        tail_set = set_43
    nxt_51()

def ex_52():
    global cur_s6
    global cur_s7
    global tail_set
    global o_53
    global p_53
    global dr_53
    global w_53
    global o_51
    global p_51
    global dr_51
    global w_51
    global o_60
    global p_60
    global dr_60
    global w_60
    global o_44
    global p_44
    global dr_44
    global w_44
    if o_53:
        if b_53:
            w_52()
            move(East)
            cur_s6 = s6_53
            cur_s7 = s7_53
            return
        o_53 = False
        p_53 = w_52
        dr_53 = East
        w_53 = via_53
        tail_set(ex_53)
        tail_set = set_53
    if o_51:
        if b_51:
            w_52()
            move(West)
            cur_s6 = s6_51
            cur_s7 = s7_51
            return
        o_51 = False
        p_51 = w_52
        dr_51 = West
        w_51 = via_51
        tail_set(ex_51)
        tail_set = set_51
    if o_60:
        if b_60:
            w_52()
            move(North)
            cur_s6 = s6_60
            cur_s7 = s7_60
            return
        o_60 = False
        p_60 = w_52
        dr_60 = North
        w_60 = via_60
        tail_set(ex_60)
        tail_set = set_60
    if o_44:
        if b_44:
            w_52()
            move(South)
            cur_s6 = s6_44
            cur_s7 = s7_44
            return
        o_44 = False
        p_44 = w_52
        dr_44 = South
        w_44 = via_44
        tail_set(ex_44)
        tail_set = set_44
    nxt_52()

def ex_53():
    global cur_s6
    global cur_s7
    global tail_set
    global o_54
    global p_54
    global dr_54
    global w_54
    global o_52
    global p_52
    global dr_52
    global w_52
    global o_61
    global p_61
    global dr_61
    global w_61
    global o_45
    global p_45
    global dr_45
    global w_45
    if o_54:
        if b_54:
            w_53()
            move(East)
            cur_s6 = s6_54
            cur_s7 = s7_54
            return
        o_54 = False
        p_54 = w_53
        dr_54 = East
        w_54 = via_54
        tail_set(ex_54)
        tail_set = set_54
    if o_52:
        if b_52:
            w_53()
            move(West)
            cur_s6 = s6_52
            cur_s7 = s7_52
            return
        o_52 = False
        p_52 = w_53
        dr_52 = West
        w_52 = via_52
        tail_set(ex_52)
        tail_set = set_52
    if o_61:
        if b_61:
            w_53()
            move(North)
            cur_s6 = s6_61
            cur_s7 = s7_61
            return
        o_61 = False
        p_61 = w_53
        dr_61 = North
        w_61 = via_61
        tail_set(ex_61)
        tail_set = set_61
    if o_45:
        if b_45:
            w_53()
            move(South)
            cur_s6 = s6_45
            cur_s7 = s7_45
            return
        o_45 = False
        p_45 = w_53
        dr_45 = South
        w_45 = via_45
        tail_set(ex_45)
        tail_set = set_45
    nxt_53()

def ex_54():
    global cur_s6
    global cur_s7
    global tail_set
    global o_55
    global p_55
    global dr_55
    global w_55
    global o_53
    global p_53
    global dr_53
    global w_53
    global o_62
    global p_62
    global dr_62
    global w_62
    global o_46
    global p_46
    global dr_46
    global w_46
    if o_55:
        if b_55:
            w_54()
            move(East)
            cur_s6 = s6_55
            cur_s7 = s7_55
            return
        o_55 = False
        p_55 = w_54
        dr_55 = East
        w_55 = via_55
        tail_set(ex_55)
        tail_set = set_55
    if o_53:
        if b_53:
            w_54()
            move(West)
            cur_s6 = s6_53
            cur_s7 = s7_53
            return
        o_53 = False
        p_53 = w_54
        dr_53 = West
        w_53 = via_53
        tail_set(ex_53)
        tail_set = set_53
    if o_62:
        if b_62:
            w_54()
            move(North)
            cur_s6 = s6_62
            cur_s7 = s7_62
            return
        o_62 = False
        p_62 = w_54
        dr_62 = North
        w_62 = via_62
        tail_set(ex_62)
        tail_set = set_62
    if o_46:
        if b_46:
            w_54()
            move(South)
            cur_s6 = s6_46
            cur_s7 = s7_46
            return
        o_46 = False
        p_46 = w_54
        dr_46 = South
        w_46 = via_46
        tail_set(ex_46)
        tail_set = set_46
    nxt_54()

def ex_55():
    global cur_s6
    global cur_s7
    global tail_set
    global o_48
    global p_48
    global dr_48
    global w_48
    global o_54
    global p_54
    global dr_54
    global w_54
    global o_63
    global p_63
    global dr_63
    global w_63
    global o_47
    global p_47
    global dr_47
    global w_47
    if o_48:
        if b_48:
            w_55()
            move(East)
            cur_s6 = s6_48
            cur_s7 = s7_48
            return
        o_48 = False
        p_48 = w_55
        dr_48 = East
        w_48 = via_48
        tail_set(ex_48)
        tail_set = set_48
    if o_54:
        if b_54:
            w_55()
            move(West)
            cur_s6 = s6_54
            cur_s7 = s7_54
            return
        o_54 = False
        p_54 = w_55
        dr_54 = West
        w_54 = via_54
        tail_set(ex_54)
        tail_set = set_54
    if o_63:
        if b_63:
            w_55()
            move(North)
            cur_s6 = s6_63
            cur_s7 = s7_63
            return
        o_63 = False
        p_63 = w_55
        dr_63 = North
        w_63 = via_63
        tail_set(ex_63)
        tail_set = set_63
    if o_47:
        if b_47:
            w_55()
            move(South)
            cur_s6 = s6_47
            cur_s7 = s7_47
            return
        o_47 = False
        p_47 = w_55
        dr_47 = South
        w_47 = via_47
        tail_set(ex_47)
        tail_set = set_47
    nxt_55()

def ex_56():
    global cur_s6
    global cur_s7
    global tail_set
    global o_57
    global p_57
    global dr_57
    global w_57
    global o_63
    global p_63
    global dr_63
    global w_63
    global o_0
    global p_0
    global dr_0
    global w_0
    global o_48
    global p_48
    global dr_48
    global w_48
    if o_57:
        if b_57:
            w_56()
            move(East)
            cur_s6 = s6_57
            cur_s7 = s7_57
            return
        o_57 = False
        p_57 = w_56
        dr_57 = East
        w_57 = via_57
        tail_set(ex_57)
        tail_set = set_57
    if o_63:
        if b_63:
            w_56()
            move(West)
            cur_s6 = s6_63
            cur_s7 = s7_63
            return
        o_63 = False
        p_63 = w_56
        dr_63 = West
        w_63 = via_63
        tail_set(ex_63)
        tail_set = set_63
    if o_0:
        if b_0:
            w_56()
            move(North)
            cur_s6 = s6_0
            cur_s7 = s7_0
            return
        o_0 = False
        p_0 = w_56
        dr_0 = North
        w_0 = via_0
        tail_set(ex_0)
        tail_set = set_0
    if o_48:
        if b_48:
            w_56()
            move(South)
            cur_s6 = s6_48
            cur_s7 = s7_48
            return
        o_48 = False
        p_48 = w_56
        dr_48 = South
        w_48 = via_48
        tail_set(ex_48)
        tail_set = set_48
    nxt_56()

def ex_57():
    global cur_s6
    global cur_s7
    global tail_set
    global o_58
    global p_58
    global dr_58
    global w_58
    global o_56
    global p_56
    global dr_56
    global w_56
    global o_1
    global p_1
    global dr_1
    global w_1
    global o_49
    global p_49
    global dr_49
    global w_49
    if o_58:
        if b_58:
            w_57()
            move(East)
            cur_s6 = s6_58
            cur_s7 = s7_58
            return
        o_58 = False
        p_58 = w_57
        dr_58 = East
        w_58 = via_58
        tail_set(ex_58)
        tail_set = set_58
    if o_56:
        if b_56:
            w_57()
            move(West)
            cur_s6 = s6_56
            cur_s7 = s7_56
            return
        o_56 = False
        p_56 = w_57
        dr_56 = West
        w_56 = via_56
        tail_set(ex_56)
        tail_set = set_56
    if o_1:
        if b_1:
            w_57()
            move(North)
            cur_s6 = s6_1
            cur_s7 = s7_1
            return
        o_1 = False
        p_1 = w_57
        dr_1 = North
        w_1 = via_1
        tail_set(ex_1)
        tail_set = set_1
    if o_49:
        if b_49:
            w_57()
            move(South)
            cur_s6 = s6_49
            cur_s7 = s7_49
            return
        o_49 = False
        p_49 = w_57
        dr_49 = South
        w_49 = via_49
        tail_set(ex_49)
        tail_set = set_49
    nxt_57()

def ex_58():
    global cur_s6
    global cur_s7
    global tail_set
    global o_59
    global p_59
    global dr_59
    global w_59
    global o_57
    global p_57
    global dr_57
    global w_57
    global o_2
    global p_2
    global dr_2
    global w_2
    global o_50
    global p_50
    global dr_50
    global w_50
    if o_59:
        if b_59:
            w_58()
            move(East)
            cur_s6 = s6_59
            cur_s7 = s7_59
            return
        o_59 = False
        p_59 = w_58
        dr_59 = East
        w_59 = via_59
        tail_set(ex_59)
        tail_set = set_59
    if o_57:
        if b_57:
            w_58()
            move(West)
            cur_s6 = s6_57
            cur_s7 = s7_57
            return
        o_57 = False
        p_57 = w_58
        dr_57 = West
        w_57 = via_57
        tail_set(ex_57)
        tail_set = set_57
    if o_2:
        if b_2:
            w_58()
            move(North)
            cur_s6 = s6_2
            cur_s7 = s7_2
            return
        o_2 = False
        p_2 = w_58
        dr_2 = North
        w_2 = via_2
        tail_set(ex_2)
        tail_set = set_2
    if o_50:
        if b_50:
            w_58()
            move(South)
            cur_s6 = s6_50
            cur_s7 = s7_50
            return
        o_50 = False
        p_50 = w_58
        dr_50 = South
        w_50 = via_50
        tail_set(ex_50)
        tail_set = set_50
    nxt_58()

def ex_59():
    global cur_s6
    global cur_s7
    global tail_set
    global o_60
    global p_60
    global dr_60
    global w_60
    global o_58
    global p_58
    global dr_58
    global w_58
    global o_3
    global p_3
    global dr_3
    global w_3
    global o_51
    global p_51
    global dr_51
    global w_51
    if o_60:
        if b_60:
            w_59()
            move(East)
            cur_s6 = s6_60
            cur_s7 = s7_60
            return
        o_60 = False
        p_60 = w_59
        dr_60 = East
        w_60 = via_60
        tail_set(ex_60)
        tail_set = set_60
    if o_58:
        if b_58:
            w_59()
            move(West)
            cur_s6 = s6_58
            cur_s7 = s7_58
            return
        o_58 = False
        p_58 = w_59
        dr_58 = West
        w_58 = via_58
        tail_set(ex_58)
        tail_set = set_58
    if o_3:
        if b_3:
            w_59()
            move(North)
            cur_s6 = s6_3
            cur_s7 = s7_3
            return
        o_3 = False
        p_3 = w_59
        dr_3 = North
        w_3 = via_3
        tail_set(ex_3)
        tail_set = set_3
    if o_51:
        if b_51:
            w_59()
            move(South)
            cur_s6 = s6_51
            cur_s7 = s7_51
            return
        o_51 = False
        p_51 = w_59
        dr_51 = South
        w_51 = via_51
        tail_set(ex_51)
        tail_set = set_51
    nxt_59()

def ex_60():
    global cur_s6
    global cur_s7
    global tail_set
    global o_61
    global p_61
    global dr_61
    global w_61
    global o_59
    global p_59
    global dr_59
    global w_59
    global o_4
    global p_4
    global dr_4
    global w_4
    global o_52
    global p_52
    global dr_52
    global w_52
    if o_61:
        if b_61:
            w_60()
            move(East)
            cur_s6 = s6_61
            cur_s7 = s7_61
            return
        o_61 = False
        p_61 = w_60
        dr_61 = East
        w_61 = via_61
        tail_set(ex_61)
        tail_set = set_61
    if o_59:
        if b_59:
            w_60()
            move(West)
            cur_s6 = s6_59
            cur_s7 = s7_59
            return
        o_59 = False
        p_59 = w_60
        dr_59 = West
        w_59 = via_59
        tail_set(ex_59)
        tail_set = set_59
    if o_4:
        if b_4:
            w_60()
            move(North)
            cur_s6 = s6_4
            cur_s7 = s7_4
            return
        o_4 = False
        p_4 = w_60
        dr_4 = North
        w_4 = via_4
        tail_set(ex_4)
        tail_set = set_4
    if o_52:
        if b_52:
            w_60()
            move(South)
            cur_s6 = s6_52
            cur_s7 = s7_52
            return
        o_52 = False
        p_52 = w_60
        dr_52 = South
        w_52 = via_52
        tail_set(ex_52)
        tail_set = set_52
    nxt_60()

def ex_61():
    global cur_s6
    global cur_s7
    global tail_set
    global o_62
    global p_62
    global dr_62
    global w_62
    global o_60
    global p_60
    global dr_60
    global w_60
    global o_5
    global p_5
    global dr_5
    global w_5
    global o_53
    global p_53
    global dr_53
    global w_53
    if o_62:
        if b_62:
            w_61()
            move(East)
            cur_s6 = s6_62
            cur_s7 = s7_62
            return
        o_62 = False
        p_62 = w_61
        dr_62 = East
        w_62 = via_62
        tail_set(ex_62)
        tail_set = set_62
    if o_60:
        if b_60:
            w_61()
            move(West)
            cur_s6 = s6_60
            cur_s7 = s7_60
            return
        o_60 = False
        p_60 = w_61
        dr_60 = West
        w_60 = via_60
        tail_set(ex_60)
        tail_set = set_60
    if o_5:
        if b_5:
            w_61()
            move(North)
            cur_s6 = s6_5
            cur_s7 = s7_5
            return
        o_5 = False
        p_5 = w_61
        dr_5 = North
        w_5 = via_5
        tail_set(ex_5)
        tail_set = set_5
    if o_53:
        if b_53:
            w_61()
            move(South)
            cur_s6 = s6_53
            cur_s7 = s7_53
            return
        o_53 = False
        p_53 = w_61
        dr_53 = South
        w_53 = via_53
        tail_set(ex_53)
        tail_set = set_53
    nxt_61()

def ex_62():
    global cur_s6
    global cur_s7
    global tail_set
    global o_63
    global p_63
    global dr_63
    global w_63
    global o_61
    global p_61
    global dr_61
    global w_61
    global o_6
    global p_6
    global dr_6
    global w_6
    global o_54
    global p_54
    global dr_54
    global w_54
    if o_63:
        if b_63:
            w_62()
            move(East)
            cur_s6 = s6_63
            cur_s7 = s7_63
            return
        o_63 = False
        p_63 = w_62
        dr_63 = East
        w_63 = via_63
        tail_set(ex_63)
        tail_set = set_63
    if o_61:
        if b_61:
            w_62()
            move(West)
            cur_s6 = s6_61
            cur_s7 = s7_61
            return
        o_61 = False
        p_61 = w_62
        dr_61 = West
        w_61 = via_61
        tail_set(ex_61)
        tail_set = set_61
    if o_6:
        if b_6:
            w_62()
            move(North)
            cur_s6 = s6_6
            cur_s7 = s7_6
            return
        o_6 = False
        p_6 = w_62
        dr_6 = North
        w_6 = via_6
        tail_set(ex_6)
        tail_set = set_6
    if o_54:
        if b_54:
            w_62()
            move(South)
            cur_s6 = s6_54
            cur_s7 = s7_54
            return
        o_54 = False
        p_54 = w_62
        dr_54 = South
        w_54 = via_54
        tail_set(ex_54)
        tail_set = set_54
    nxt_62()

def ex_63():
    global cur_s6
    global cur_s7
    global tail_set
    global o_56
    global p_56
    global dr_56
    global w_56
    global o_62
    global p_62
    global dr_62
    global w_62
    global o_7
    global p_7
    global dr_7
    global w_7
    global o_55
    global p_55
    global dr_55
    global w_55
    if o_56:
        if b_56:
            w_63()
            move(East)
            cur_s6 = s6_56
            cur_s7 = s7_56
            return
        o_56 = False
        p_56 = w_63
        dr_56 = East
        w_56 = via_56
        tail_set(ex_56)
        tail_set = set_56
    if o_62:
        if b_62:
            w_63()
            move(West)
            cur_s6 = s6_62
            cur_s7 = s7_62
            return
        o_62 = False
        p_62 = w_63
        dr_62 = West
        w_62 = via_62
        tail_set(ex_62)
        tail_set = set_62
    if o_7:
        if b_7:
            w_63()
            move(North)
            cur_s6 = s6_7
            cur_s7 = s7_7
            return
        o_7 = False
        p_7 = w_63
        dr_7 = North
        w_7 = via_7
        tail_set(ex_7)
        tail_set = set_7
    if o_55:
        if b_55:
            w_63()
            move(South)
            cur_s6 = s6_55
            cur_s7 = s7_55
            return
        o_55 = False
        p_55 = w_63
        dr_55 = South
        w_55 = via_55
        tail_set(ex_55)
        tail_set = set_55
    nxt_63()

def s6_0():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_0
    global o_1
    global w_1
    global o_7
    global w_7
    global o_8
    global w_8
    global o_56
    global w_56
    if b_0:
        return
    o_0 = False
    hit_mv = None
    if o_1:
        if b_1:
            if t_1:
                move(East)
                cur_s6 = s6_1
                cur_s7 = s7_1
                return
            hit_mv = East
            hit_s6 = s6_1
            hit_s7 = s7_1
            tail_set = set_head
        else:
            o_1 = False
            w_1 = mv_E
            head = ex_1
            tail_set = set_1
    else:
        tail_set = set_head
    if o_7:
        if b_7:
            if t_7:
                move(West)
                cur_s6 = s6_7
                cur_s7 = s7_7
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_7
                hit_s7 = s7_7
        else:
            o_7 = False
            w_7 = mv_W
            tail_set(ex_7)
            tail_set = set_7
    if o_8:
        if b_8:
            if t_8:
                move(North)
                cur_s6 = s6_8
                cur_s7 = s7_8
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_8
                hit_s7 = s7_8
        else:
            o_8 = False
            w_8 = mv_N
            tail_set(ex_8)
            tail_set = set_8
    if o_56:
        if b_56:
            if t_56:
                move(South)
                cur_s6 = s6_56
                cur_s7 = s7_56
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_56
                hit_s7 = s7_56
        else:
            o_56 = False
            w_56 = mv_S
            tail_set(ex_56)
            tail_set = set_56
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_1():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_1
    global o_2
    global w_2
    global o_0
    global w_0
    global o_9
    global w_9
    global o_57
    global w_57
    if b_1:
        return
    o_1 = False
    hit_mv = None
    if o_2:
        if b_2:
            if t_2:
                move(East)
                cur_s6 = s6_2
                cur_s7 = s7_2
                return
            hit_mv = East
            hit_s6 = s6_2
            hit_s7 = s7_2
            tail_set = set_head
        else:
            o_2 = False
            w_2 = mv_E
            head = ex_2
            tail_set = set_2
    else:
        tail_set = set_head
    if o_0:
        if b_0:
            if t_0:
                move(West)
                cur_s6 = s6_0
                cur_s7 = s7_0
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_0
                hit_s7 = s7_0
        else:
            o_0 = False
            w_0 = mv_W
            tail_set(ex_0)
            tail_set = set_0
    if o_9:
        if b_9:
            if t_9:
                move(North)
                cur_s6 = s6_9
                cur_s7 = s7_9
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_9
                hit_s7 = s7_9
        else:
            o_9 = False
            w_9 = mv_N
            tail_set(ex_9)
            tail_set = set_9
    if o_57:
        if b_57:
            if t_57:
                move(South)
                cur_s6 = s6_57
                cur_s7 = s7_57
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_57
                hit_s7 = s7_57
        else:
            o_57 = False
            w_57 = mv_S
            tail_set(ex_57)
            tail_set = set_57
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_2():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_2
    global o_3
    global w_3
    global o_1
    global w_1
    global o_10
    global w_10
    global o_58
    global w_58
    if b_2:
        return
    o_2 = False
    hit_mv = None
    if o_3:
        if b_3:
            if t_3:
                move(East)
                cur_s6 = s6_3
                cur_s7 = s7_3
                return
            hit_mv = East
            hit_s6 = s6_3
            hit_s7 = s7_3
            tail_set = set_head
        else:
            o_3 = False
            w_3 = mv_E
            head = ex_3
            tail_set = set_3
    else:
        tail_set = set_head
    if o_1:
        if b_1:
            if t_1:
                move(West)
                cur_s6 = s6_1
                cur_s7 = s7_1
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_1
                hit_s7 = s7_1
        else:
            o_1 = False
            w_1 = mv_W
            tail_set(ex_1)
            tail_set = set_1
    if o_10:
        if b_10:
            if t_10:
                move(North)
                cur_s6 = s6_10
                cur_s7 = s7_10
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_10
                hit_s7 = s7_10
        else:
            o_10 = False
            w_10 = mv_N
            tail_set(ex_10)
            tail_set = set_10
    if o_58:
        if b_58:
            if t_58:
                move(South)
                cur_s6 = s6_58
                cur_s7 = s7_58
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_58
                hit_s7 = s7_58
        else:
            o_58 = False
            w_58 = mv_S
            tail_set(ex_58)
            tail_set = set_58
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_3():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_3
    global o_4
    global w_4
    global o_2
    global w_2
    global o_11
    global w_11
    global o_59
    global w_59
    if b_3:
        return
    o_3 = False
    hit_mv = None
    if o_4:
        if b_4:
            if t_4:
                move(East)
                cur_s6 = s6_4
                cur_s7 = s7_4
                return
            hit_mv = East
            hit_s6 = s6_4
            hit_s7 = s7_4
            tail_set = set_head
        else:
            o_4 = False
            w_4 = mv_E
            head = ex_4
            tail_set = set_4
    else:
        tail_set = set_head
    if o_2:
        if b_2:
            if t_2:
                move(West)
                cur_s6 = s6_2
                cur_s7 = s7_2
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_2
                hit_s7 = s7_2
        else:
            o_2 = False
            w_2 = mv_W
            tail_set(ex_2)
            tail_set = set_2
    if o_11:
        if b_11:
            if t_11:
                move(North)
                cur_s6 = s6_11
                cur_s7 = s7_11
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_11
                hit_s7 = s7_11
        else:
            o_11 = False
            w_11 = mv_N
            tail_set(ex_11)
            tail_set = set_11
    if o_59:
        if b_59:
            if t_59:
                move(South)
                cur_s6 = s6_59
                cur_s7 = s7_59
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_59
                hit_s7 = s7_59
        else:
            o_59 = False
            w_59 = mv_S
            tail_set(ex_59)
            tail_set = set_59
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_4():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_4
    global o_5
    global w_5
    global o_3
    global w_3
    global o_12
    global w_12
    global o_60
    global w_60
    if b_4:
        return
    o_4 = False
    hit_mv = None
    if o_5:
        if b_5:
            if t_5:
                move(East)
                cur_s6 = s6_5
                cur_s7 = s7_5
                return
            hit_mv = East
            hit_s6 = s6_5
            hit_s7 = s7_5
            tail_set = set_head
        else:
            o_5 = False
            w_5 = mv_E
            head = ex_5
            tail_set = set_5
    else:
        tail_set = set_head
    if o_3:
        if b_3:
            if t_3:
                move(West)
                cur_s6 = s6_3
                cur_s7 = s7_3
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_3
                hit_s7 = s7_3
        else:
            o_3 = False
            w_3 = mv_W
            tail_set(ex_3)
            tail_set = set_3
    if o_12:
        if b_12:
            if t_12:
                move(North)
                cur_s6 = s6_12
                cur_s7 = s7_12
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_12
                hit_s7 = s7_12
        else:
            o_12 = False
            w_12 = mv_N
            tail_set(ex_12)
            tail_set = set_12
    if o_60:
        if b_60:
            if t_60:
                move(South)
                cur_s6 = s6_60
                cur_s7 = s7_60
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_60
                hit_s7 = s7_60
        else:
            o_60 = False
            w_60 = mv_S
            tail_set(ex_60)
            tail_set = set_60
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_5():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_5
    global o_6
    global w_6
    global o_4
    global w_4
    global o_13
    global w_13
    global o_61
    global w_61
    if b_5:
        return
    o_5 = False
    hit_mv = None
    if o_6:
        if b_6:
            if t_6:
                move(East)
                cur_s6 = s6_6
                cur_s7 = s7_6
                return
            hit_mv = East
            hit_s6 = s6_6
            hit_s7 = s7_6
            tail_set = set_head
        else:
            o_6 = False
            w_6 = mv_E
            head = ex_6
            tail_set = set_6
    else:
        tail_set = set_head
    if o_4:
        if b_4:
            if t_4:
                move(West)
                cur_s6 = s6_4
                cur_s7 = s7_4
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_4
                hit_s7 = s7_4
        else:
            o_4 = False
            w_4 = mv_W
            tail_set(ex_4)
            tail_set = set_4
    if o_13:
        if b_13:
            if t_13:
                move(North)
                cur_s6 = s6_13
                cur_s7 = s7_13
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_13
                hit_s7 = s7_13
        else:
            o_13 = False
            w_13 = mv_N
            tail_set(ex_13)
            tail_set = set_13
    if o_61:
        if b_61:
            if t_61:
                move(South)
                cur_s6 = s6_61
                cur_s7 = s7_61
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_61
                hit_s7 = s7_61
        else:
            o_61 = False
            w_61 = mv_S
            tail_set(ex_61)
            tail_set = set_61
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_6():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_6
    global o_7
    global w_7
    global o_5
    global w_5
    global o_14
    global w_14
    global o_62
    global w_62
    if b_6:
        return
    o_6 = False
    hit_mv = None
    if o_7:
        if b_7:
            if t_7:
                move(East)
                cur_s6 = s6_7
                cur_s7 = s7_7
                return
            hit_mv = East
            hit_s6 = s6_7
            hit_s7 = s7_7
            tail_set = set_head
        else:
            o_7 = False
            w_7 = mv_E
            head = ex_7
            tail_set = set_7
    else:
        tail_set = set_head
    if o_5:
        if b_5:
            if t_5:
                move(West)
                cur_s6 = s6_5
                cur_s7 = s7_5
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_5
                hit_s7 = s7_5
        else:
            o_5 = False
            w_5 = mv_W
            tail_set(ex_5)
            tail_set = set_5
    if o_14:
        if b_14:
            if t_14:
                move(North)
                cur_s6 = s6_14
                cur_s7 = s7_14
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_14
                hit_s7 = s7_14
        else:
            o_14 = False
            w_14 = mv_N
            tail_set(ex_14)
            tail_set = set_14
    if o_62:
        if b_62:
            if t_62:
                move(South)
                cur_s6 = s6_62
                cur_s7 = s7_62
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_62
                hit_s7 = s7_62
        else:
            o_62 = False
            w_62 = mv_S
            tail_set(ex_62)
            tail_set = set_62
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_7():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_7
    global o_0
    global w_0
    global o_6
    global w_6
    global o_15
    global w_15
    global o_63
    global w_63
    if b_7:
        return
    o_7 = False
    hit_mv = None
    if o_0:
        if b_0:
            if t_0:
                move(East)
                cur_s6 = s6_0
                cur_s7 = s7_0
                return
            hit_mv = East
            hit_s6 = s6_0
            hit_s7 = s7_0
            tail_set = set_head
        else:
            o_0 = False
            w_0 = mv_E
            head = ex_0
            tail_set = set_0
    else:
        tail_set = set_head
    if o_6:
        if b_6:
            if t_6:
                move(West)
                cur_s6 = s6_6
                cur_s7 = s7_6
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_6
                hit_s7 = s7_6
        else:
            o_6 = False
            w_6 = mv_W
            tail_set(ex_6)
            tail_set = set_6
    if o_15:
        if b_15:
            if t_15:
                move(North)
                cur_s6 = s6_15
                cur_s7 = s7_15
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_15
                hit_s7 = s7_15
        else:
            o_15 = False
            w_15 = mv_N
            tail_set(ex_15)
            tail_set = set_15
    if o_63:
        if b_63:
            if t_63:
                move(South)
                cur_s6 = s6_63
                cur_s7 = s7_63
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_63
                hit_s7 = s7_63
        else:
            o_63 = False
            w_63 = mv_S
            tail_set(ex_63)
            tail_set = set_63
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_8():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_8
    global o_9
    global w_9
    global o_15
    global w_15
    global o_16
    global w_16
    global o_0
    global w_0
    if b_8:
        return
    o_8 = False
    hit_mv = None
    if o_9:
        if b_9:
            if t_9:
                move(East)
                cur_s6 = s6_9
                cur_s7 = s7_9
                return
            hit_mv = East
            hit_s6 = s6_9
            hit_s7 = s7_9
            tail_set = set_head
        else:
            o_9 = False
            w_9 = mv_E
            head = ex_9
            tail_set = set_9
    else:
        tail_set = set_head
    if o_15:
        if b_15:
            if t_15:
                move(West)
                cur_s6 = s6_15
                cur_s7 = s7_15
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_15
                hit_s7 = s7_15
        else:
            o_15 = False
            w_15 = mv_W
            tail_set(ex_15)
            tail_set = set_15
    if o_16:
        if b_16:
            if t_16:
                move(North)
                cur_s6 = s6_16
                cur_s7 = s7_16
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_16
                hit_s7 = s7_16
        else:
            o_16 = False
            w_16 = mv_N
            tail_set(ex_16)
            tail_set = set_16
    if o_0:
        if b_0:
            if t_0:
                move(South)
                cur_s6 = s6_0
                cur_s7 = s7_0
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_0
                hit_s7 = s7_0
        else:
            o_0 = False
            w_0 = mv_S
            tail_set(ex_0)
            tail_set = set_0
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_9():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_9
    global o_10
    global w_10
    global o_8
    global w_8
    global o_17
    global w_17
    global o_1
    global w_1
    if b_9:
        return
    o_9 = False
    hit_mv = None
    if o_10:
        if b_10:
            if t_10:
                move(East)
                cur_s6 = s6_10
                cur_s7 = s7_10
                return
            hit_mv = East
            hit_s6 = s6_10
            hit_s7 = s7_10
            tail_set = set_head
        else:
            o_10 = False
            w_10 = mv_E
            head = ex_10
            tail_set = set_10
    else:
        tail_set = set_head
    if o_8:
        if b_8:
            if t_8:
                move(West)
                cur_s6 = s6_8
                cur_s7 = s7_8
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_8
                hit_s7 = s7_8
        else:
            o_8 = False
            w_8 = mv_W
            tail_set(ex_8)
            tail_set = set_8
    if o_17:
        if b_17:
            if t_17:
                move(North)
                cur_s6 = s6_17
                cur_s7 = s7_17
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_17
                hit_s7 = s7_17
        else:
            o_17 = False
            w_17 = mv_N
            tail_set(ex_17)
            tail_set = set_17
    if o_1:
        if b_1:
            if t_1:
                move(South)
                cur_s6 = s6_1
                cur_s7 = s7_1
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_1
                hit_s7 = s7_1
        else:
            o_1 = False
            w_1 = mv_S
            tail_set(ex_1)
            tail_set = set_1
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_10():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_10
    global o_11
    global w_11
    global o_9
    global w_9
    global o_18
    global w_18
    global o_2
    global w_2
    if b_10:
        return
    o_10 = False
    hit_mv = None
    if o_11:
        if b_11:
            if t_11:
                move(East)
                cur_s6 = s6_11
                cur_s7 = s7_11
                return
            hit_mv = East
            hit_s6 = s6_11
            hit_s7 = s7_11
            tail_set = set_head
        else:
            o_11 = False
            w_11 = mv_E
            head = ex_11
            tail_set = set_11
    else:
        tail_set = set_head
    if o_9:
        if b_9:
            if t_9:
                move(West)
                cur_s6 = s6_9
                cur_s7 = s7_9
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_9
                hit_s7 = s7_9
        else:
            o_9 = False
            w_9 = mv_W
            tail_set(ex_9)
            tail_set = set_9
    if o_18:
        if b_18:
            if t_18:
                move(North)
                cur_s6 = s6_18
                cur_s7 = s7_18
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_18
                hit_s7 = s7_18
        else:
            o_18 = False
            w_18 = mv_N
            tail_set(ex_18)
            tail_set = set_18
    if o_2:
        if b_2:
            if t_2:
                move(South)
                cur_s6 = s6_2
                cur_s7 = s7_2
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_2
                hit_s7 = s7_2
        else:
            o_2 = False
            w_2 = mv_S
            tail_set(ex_2)
            tail_set = set_2
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_11():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_11
    global o_12
    global w_12
    global o_10
    global w_10
    global o_19
    global w_19
    global o_3
    global w_3
    if b_11:
        return
    o_11 = False
    hit_mv = None
    if o_12:
        if b_12:
            if t_12:
                move(East)
                cur_s6 = s6_12
                cur_s7 = s7_12
                return
            hit_mv = East
            hit_s6 = s6_12
            hit_s7 = s7_12
            tail_set = set_head
        else:
            o_12 = False
            w_12 = mv_E
            head = ex_12
            tail_set = set_12
    else:
        tail_set = set_head
    if o_10:
        if b_10:
            if t_10:
                move(West)
                cur_s6 = s6_10
                cur_s7 = s7_10
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_10
                hit_s7 = s7_10
        else:
            o_10 = False
            w_10 = mv_W
            tail_set(ex_10)
            tail_set = set_10
    if o_19:
        if b_19:
            if t_19:
                move(North)
                cur_s6 = s6_19
                cur_s7 = s7_19
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_19
                hit_s7 = s7_19
        else:
            o_19 = False
            w_19 = mv_N
            tail_set(ex_19)
            tail_set = set_19
    if o_3:
        if b_3:
            if t_3:
                move(South)
                cur_s6 = s6_3
                cur_s7 = s7_3
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_3
                hit_s7 = s7_3
        else:
            o_3 = False
            w_3 = mv_S
            tail_set(ex_3)
            tail_set = set_3
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_12():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_12
    global o_13
    global w_13
    global o_11
    global w_11
    global o_20
    global w_20
    global o_4
    global w_4
    if b_12:
        return
    o_12 = False
    hit_mv = None
    if o_13:
        if b_13:
            if t_13:
                move(East)
                cur_s6 = s6_13
                cur_s7 = s7_13
                return
            hit_mv = East
            hit_s6 = s6_13
            hit_s7 = s7_13
            tail_set = set_head
        else:
            o_13 = False
            w_13 = mv_E
            head = ex_13
            tail_set = set_13
    else:
        tail_set = set_head
    if o_11:
        if b_11:
            if t_11:
                move(West)
                cur_s6 = s6_11
                cur_s7 = s7_11
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_11
                hit_s7 = s7_11
        else:
            o_11 = False
            w_11 = mv_W
            tail_set(ex_11)
            tail_set = set_11
    if o_20:
        if b_20:
            if t_20:
                move(North)
                cur_s6 = s6_20
                cur_s7 = s7_20
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_20
                hit_s7 = s7_20
        else:
            o_20 = False
            w_20 = mv_N
            tail_set(ex_20)
            tail_set = set_20
    if o_4:
        if b_4:
            if t_4:
                move(South)
                cur_s6 = s6_4
                cur_s7 = s7_4
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_4
                hit_s7 = s7_4
        else:
            o_4 = False
            w_4 = mv_S
            tail_set(ex_4)
            tail_set = set_4
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_13():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_13
    global o_14
    global w_14
    global o_12
    global w_12
    global o_21
    global w_21
    global o_5
    global w_5
    if b_13:
        return
    o_13 = False
    hit_mv = None
    if o_14:
        if b_14:
            if t_14:
                move(East)
                cur_s6 = s6_14
                cur_s7 = s7_14
                return
            hit_mv = East
            hit_s6 = s6_14
            hit_s7 = s7_14
            tail_set = set_head
        else:
            o_14 = False
            w_14 = mv_E
            head = ex_14
            tail_set = set_14
    else:
        tail_set = set_head
    if o_12:
        if b_12:
            if t_12:
                move(West)
                cur_s6 = s6_12
                cur_s7 = s7_12
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_12
                hit_s7 = s7_12
        else:
            o_12 = False
            w_12 = mv_W
            tail_set(ex_12)
            tail_set = set_12
    if o_21:
        if b_21:
            if t_21:
                move(North)
                cur_s6 = s6_21
                cur_s7 = s7_21
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_21
                hit_s7 = s7_21
        else:
            o_21 = False
            w_21 = mv_N
            tail_set(ex_21)
            tail_set = set_21
    if o_5:
        if b_5:
            if t_5:
                move(South)
                cur_s6 = s6_5
                cur_s7 = s7_5
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_5
                hit_s7 = s7_5
        else:
            o_5 = False
            w_5 = mv_S
            tail_set(ex_5)
            tail_set = set_5
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_14():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_14
    global o_15
    global w_15
    global o_13
    global w_13
    global o_22
    global w_22
    global o_6
    global w_6
    if b_14:
        return
    o_14 = False
    hit_mv = None
    if o_15:
        if b_15:
            if t_15:
                move(East)
                cur_s6 = s6_15
                cur_s7 = s7_15
                return
            hit_mv = East
            hit_s6 = s6_15
            hit_s7 = s7_15
            tail_set = set_head
        else:
            o_15 = False
            w_15 = mv_E
            head = ex_15
            tail_set = set_15
    else:
        tail_set = set_head
    if o_13:
        if b_13:
            if t_13:
                move(West)
                cur_s6 = s6_13
                cur_s7 = s7_13
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_13
                hit_s7 = s7_13
        else:
            o_13 = False
            w_13 = mv_W
            tail_set(ex_13)
            tail_set = set_13
    if o_22:
        if b_22:
            if t_22:
                move(North)
                cur_s6 = s6_22
                cur_s7 = s7_22
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_22
                hit_s7 = s7_22
        else:
            o_22 = False
            w_22 = mv_N
            tail_set(ex_22)
            tail_set = set_22
    if o_6:
        if b_6:
            if t_6:
                move(South)
                cur_s6 = s6_6
                cur_s7 = s7_6
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_6
                hit_s7 = s7_6
        else:
            o_6 = False
            w_6 = mv_S
            tail_set(ex_6)
            tail_set = set_6
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_15():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_15
    global o_8
    global w_8
    global o_14
    global w_14
    global o_23
    global w_23
    global o_7
    global w_7
    if b_15:
        return
    o_15 = False
    hit_mv = None
    if o_8:
        if b_8:
            if t_8:
                move(East)
                cur_s6 = s6_8
                cur_s7 = s7_8
                return
            hit_mv = East
            hit_s6 = s6_8
            hit_s7 = s7_8
            tail_set = set_head
        else:
            o_8 = False
            w_8 = mv_E
            head = ex_8
            tail_set = set_8
    else:
        tail_set = set_head
    if o_14:
        if b_14:
            if t_14:
                move(West)
                cur_s6 = s6_14
                cur_s7 = s7_14
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_14
                hit_s7 = s7_14
        else:
            o_14 = False
            w_14 = mv_W
            tail_set(ex_14)
            tail_set = set_14
    if o_23:
        if b_23:
            if t_23:
                move(North)
                cur_s6 = s6_23
                cur_s7 = s7_23
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_23
                hit_s7 = s7_23
        else:
            o_23 = False
            w_23 = mv_N
            tail_set(ex_23)
            tail_set = set_23
    if o_7:
        if b_7:
            if t_7:
                move(South)
                cur_s6 = s6_7
                cur_s7 = s7_7
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_7
                hit_s7 = s7_7
        else:
            o_7 = False
            w_7 = mv_S
            tail_set(ex_7)
            tail_set = set_7
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_16():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_16
    global o_17
    global w_17
    global o_23
    global w_23
    global o_24
    global w_24
    global o_8
    global w_8
    if b_16:
        return
    o_16 = False
    hit_mv = None
    if o_17:
        if b_17:
            if t_17:
                move(East)
                cur_s6 = s6_17
                cur_s7 = s7_17
                return
            hit_mv = East
            hit_s6 = s6_17
            hit_s7 = s7_17
            tail_set = set_head
        else:
            o_17 = False
            w_17 = mv_E
            head = ex_17
            tail_set = set_17
    else:
        tail_set = set_head
    if o_23:
        if b_23:
            if t_23:
                move(West)
                cur_s6 = s6_23
                cur_s7 = s7_23
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_23
                hit_s7 = s7_23
        else:
            o_23 = False
            w_23 = mv_W
            tail_set(ex_23)
            tail_set = set_23
    if o_24:
        if b_24:
            if t_24:
                move(North)
                cur_s6 = s6_24
                cur_s7 = s7_24
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_24
                hit_s7 = s7_24
        else:
            o_24 = False
            w_24 = mv_N
            tail_set(ex_24)
            tail_set = set_24
    if o_8:
        if b_8:
            if t_8:
                move(South)
                cur_s6 = s6_8
                cur_s7 = s7_8
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_8
                hit_s7 = s7_8
        else:
            o_8 = False
            w_8 = mv_S
            tail_set(ex_8)
            tail_set = set_8
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_17():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_17
    global o_18
    global w_18
    global o_16
    global w_16
    global o_25
    global w_25
    global o_9
    global w_9
    if b_17:
        return
    o_17 = False
    hit_mv = None
    if o_18:
        if b_18:
            if t_18:
                move(East)
                cur_s6 = s6_18
                cur_s7 = s7_18
                return
            hit_mv = East
            hit_s6 = s6_18
            hit_s7 = s7_18
            tail_set = set_head
        else:
            o_18 = False
            w_18 = mv_E
            head = ex_18
            tail_set = set_18
    else:
        tail_set = set_head
    if o_16:
        if b_16:
            if t_16:
                move(West)
                cur_s6 = s6_16
                cur_s7 = s7_16
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_16
                hit_s7 = s7_16
        else:
            o_16 = False
            w_16 = mv_W
            tail_set(ex_16)
            tail_set = set_16
    if o_25:
        if b_25:
            if t_25:
                move(North)
                cur_s6 = s6_25
                cur_s7 = s7_25
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_25
                hit_s7 = s7_25
        else:
            o_25 = False
            w_25 = mv_N
            tail_set(ex_25)
            tail_set = set_25
    if o_9:
        if b_9:
            if t_9:
                move(South)
                cur_s6 = s6_9
                cur_s7 = s7_9
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_9
                hit_s7 = s7_9
        else:
            o_9 = False
            w_9 = mv_S
            tail_set(ex_9)
            tail_set = set_9
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_18():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_18
    global o_19
    global w_19
    global o_17
    global w_17
    global o_26
    global w_26
    global o_10
    global w_10
    if b_18:
        return
    o_18 = False
    hit_mv = None
    if o_19:
        if b_19:
            if t_19:
                move(East)
                cur_s6 = s6_19
                cur_s7 = s7_19
                return
            hit_mv = East
            hit_s6 = s6_19
            hit_s7 = s7_19
            tail_set = set_head
        else:
            o_19 = False
            w_19 = mv_E
            head = ex_19
            tail_set = set_19
    else:
        tail_set = set_head
    if o_17:
        if b_17:
            if t_17:
                move(West)
                cur_s6 = s6_17
                cur_s7 = s7_17
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_17
                hit_s7 = s7_17
        else:
            o_17 = False
            w_17 = mv_W
            tail_set(ex_17)
            tail_set = set_17
    if o_26:
        if b_26:
            if t_26:
                move(North)
                cur_s6 = s6_26
                cur_s7 = s7_26
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_26
                hit_s7 = s7_26
        else:
            o_26 = False
            w_26 = mv_N
            tail_set(ex_26)
            tail_set = set_26
    if o_10:
        if b_10:
            if t_10:
                move(South)
                cur_s6 = s6_10
                cur_s7 = s7_10
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_10
                hit_s7 = s7_10
        else:
            o_10 = False
            w_10 = mv_S
            tail_set(ex_10)
            tail_set = set_10
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_19():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_19
    global o_20
    global w_20
    global o_18
    global w_18
    global o_27
    global w_27
    global o_11
    global w_11
    if b_19:
        return
    o_19 = False
    hit_mv = None
    if o_20:
        if b_20:
            if t_20:
                move(East)
                cur_s6 = s6_20
                cur_s7 = s7_20
                return
            hit_mv = East
            hit_s6 = s6_20
            hit_s7 = s7_20
            tail_set = set_head
        else:
            o_20 = False
            w_20 = mv_E
            head = ex_20
            tail_set = set_20
    else:
        tail_set = set_head
    if o_18:
        if b_18:
            if t_18:
                move(West)
                cur_s6 = s6_18
                cur_s7 = s7_18
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_18
                hit_s7 = s7_18
        else:
            o_18 = False
            w_18 = mv_W
            tail_set(ex_18)
            tail_set = set_18
    if o_27:
        if b_27:
            if t_27:
                move(North)
                cur_s6 = s6_27
                cur_s7 = s7_27
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_27
                hit_s7 = s7_27
        else:
            o_27 = False
            w_27 = mv_N
            tail_set(ex_27)
            tail_set = set_27
    if o_11:
        if b_11:
            if t_11:
                move(South)
                cur_s6 = s6_11
                cur_s7 = s7_11
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_11
                hit_s7 = s7_11
        else:
            o_11 = False
            w_11 = mv_S
            tail_set(ex_11)
            tail_set = set_11
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_20():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_20
    global o_21
    global w_21
    global o_19
    global w_19
    global o_28
    global w_28
    global o_12
    global w_12
    if b_20:
        return
    o_20 = False
    hit_mv = None
    if o_21:
        if b_21:
            if t_21:
                move(East)
                cur_s6 = s6_21
                cur_s7 = s7_21
                return
            hit_mv = East
            hit_s6 = s6_21
            hit_s7 = s7_21
            tail_set = set_head
        else:
            o_21 = False
            w_21 = mv_E
            head = ex_21
            tail_set = set_21
    else:
        tail_set = set_head
    if o_19:
        if b_19:
            if t_19:
                move(West)
                cur_s6 = s6_19
                cur_s7 = s7_19
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_19
                hit_s7 = s7_19
        else:
            o_19 = False
            w_19 = mv_W
            tail_set(ex_19)
            tail_set = set_19
    if o_28:
        if b_28:
            if t_28:
                move(North)
                cur_s6 = s6_28
                cur_s7 = s7_28
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_28
                hit_s7 = s7_28
        else:
            o_28 = False
            w_28 = mv_N
            tail_set(ex_28)
            tail_set = set_28
    if o_12:
        if b_12:
            if t_12:
                move(South)
                cur_s6 = s6_12
                cur_s7 = s7_12
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_12
                hit_s7 = s7_12
        else:
            o_12 = False
            w_12 = mv_S
            tail_set(ex_12)
            tail_set = set_12
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_21():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_21
    global o_22
    global w_22
    global o_20
    global w_20
    global o_29
    global w_29
    global o_13
    global w_13
    if b_21:
        return
    o_21 = False
    hit_mv = None
    if o_22:
        if b_22:
            if t_22:
                move(East)
                cur_s6 = s6_22
                cur_s7 = s7_22
                return
            hit_mv = East
            hit_s6 = s6_22
            hit_s7 = s7_22
            tail_set = set_head
        else:
            o_22 = False
            w_22 = mv_E
            head = ex_22
            tail_set = set_22
    else:
        tail_set = set_head
    if o_20:
        if b_20:
            if t_20:
                move(West)
                cur_s6 = s6_20
                cur_s7 = s7_20
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_20
                hit_s7 = s7_20
        else:
            o_20 = False
            w_20 = mv_W
            tail_set(ex_20)
            tail_set = set_20
    if o_29:
        if b_29:
            if t_29:
                move(North)
                cur_s6 = s6_29
                cur_s7 = s7_29
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_29
                hit_s7 = s7_29
        else:
            o_29 = False
            w_29 = mv_N
            tail_set(ex_29)
            tail_set = set_29
    if o_13:
        if b_13:
            if t_13:
                move(South)
                cur_s6 = s6_13
                cur_s7 = s7_13
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_13
                hit_s7 = s7_13
        else:
            o_13 = False
            w_13 = mv_S
            tail_set(ex_13)
            tail_set = set_13
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_22():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_22
    global o_23
    global w_23
    global o_21
    global w_21
    global o_30
    global w_30
    global o_14
    global w_14
    if b_22:
        return
    o_22 = False
    hit_mv = None
    if o_23:
        if b_23:
            if t_23:
                move(East)
                cur_s6 = s6_23
                cur_s7 = s7_23
                return
            hit_mv = East
            hit_s6 = s6_23
            hit_s7 = s7_23
            tail_set = set_head
        else:
            o_23 = False
            w_23 = mv_E
            head = ex_23
            tail_set = set_23
    else:
        tail_set = set_head
    if o_21:
        if b_21:
            if t_21:
                move(West)
                cur_s6 = s6_21
                cur_s7 = s7_21
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_21
                hit_s7 = s7_21
        else:
            o_21 = False
            w_21 = mv_W
            tail_set(ex_21)
            tail_set = set_21
    if o_30:
        if b_30:
            if t_30:
                move(North)
                cur_s6 = s6_30
                cur_s7 = s7_30
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_30
                hit_s7 = s7_30
        else:
            o_30 = False
            w_30 = mv_N
            tail_set(ex_30)
            tail_set = set_30
    if o_14:
        if b_14:
            if t_14:
                move(South)
                cur_s6 = s6_14
                cur_s7 = s7_14
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_14
                hit_s7 = s7_14
        else:
            o_14 = False
            w_14 = mv_S
            tail_set(ex_14)
            tail_set = set_14
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_23():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_23
    global o_16
    global w_16
    global o_22
    global w_22
    global o_31
    global w_31
    global o_15
    global w_15
    if b_23:
        return
    o_23 = False
    hit_mv = None
    if o_16:
        if b_16:
            if t_16:
                move(East)
                cur_s6 = s6_16
                cur_s7 = s7_16
                return
            hit_mv = East
            hit_s6 = s6_16
            hit_s7 = s7_16
            tail_set = set_head
        else:
            o_16 = False
            w_16 = mv_E
            head = ex_16
            tail_set = set_16
    else:
        tail_set = set_head
    if o_22:
        if b_22:
            if t_22:
                move(West)
                cur_s6 = s6_22
                cur_s7 = s7_22
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_22
                hit_s7 = s7_22
        else:
            o_22 = False
            w_22 = mv_W
            tail_set(ex_22)
            tail_set = set_22
    if o_31:
        if b_31:
            if t_31:
                move(North)
                cur_s6 = s6_31
                cur_s7 = s7_31
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_31
                hit_s7 = s7_31
        else:
            o_31 = False
            w_31 = mv_N
            tail_set(ex_31)
            tail_set = set_31
    if o_15:
        if b_15:
            if t_15:
                move(South)
                cur_s6 = s6_15
                cur_s7 = s7_15
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_15
                hit_s7 = s7_15
        else:
            o_15 = False
            w_15 = mv_S
            tail_set(ex_15)
            tail_set = set_15
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_24():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_24
    global o_25
    global w_25
    global o_31
    global w_31
    global o_32
    global w_32
    global o_16
    global w_16
    if b_24:
        return
    o_24 = False
    hit_mv = None
    if o_25:
        if b_25:
            if t_25:
                move(East)
                cur_s6 = s6_25
                cur_s7 = s7_25
                return
            hit_mv = East
            hit_s6 = s6_25
            hit_s7 = s7_25
            tail_set = set_head
        else:
            o_25 = False
            w_25 = mv_E
            head = ex_25
            tail_set = set_25
    else:
        tail_set = set_head
    if o_31:
        if b_31:
            if t_31:
                move(West)
                cur_s6 = s6_31
                cur_s7 = s7_31
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_31
                hit_s7 = s7_31
        else:
            o_31 = False
            w_31 = mv_W
            tail_set(ex_31)
            tail_set = set_31
    if o_32:
        if b_32:
            if t_32:
                move(North)
                cur_s6 = s6_32
                cur_s7 = s7_32
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_32
                hit_s7 = s7_32
        else:
            o_32 = False
            w_32 = mv_N
            tail_set(ex_32)
            tail_set = set_32
    if o_16:
        if b_16:
            if t_16:
                move(South)
                cur_s6 = s6_16
                cur_s7 = s7_16
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_16
                hit_s7 = s7_16
        else:
            o_16 = False
            w_16 = mv_S
            tail_set(ex_16)
            tail_set = set_16
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_25():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_25
    global o_26
    global w_26
    global o_24
    global w_24
    global o_33
    global w_33
    global o_17
    global w_17
    if b_25:
        return
    o_25 = False
    hit_mv = None
    if o_26:
        if b_26:
            if t_26:
                move(East)
                cur_s6 = s6_26
                cur_s7 = s7_26
                return
            hit_mv = East
            hit_s6 = s6_26
            hit_s7 = s7_26
            tail_set = set_head
        else:
            o_26 = False
            w_26 = mv_E
            head = ex_26
            tail_set = set_26
    else:
        tail_set = set_head
    if o_24:
        if b_24:
            if t_24:
                move(West)
                cur_s6 = s6_24
                cur_s7 = s7_24
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_24
                hit_s7 = s7_24
        else:
            o_24 = False
            w_24 = mv_W
            tail_set(ex_24)
            tail_set = set_24
    if o_33:
        if b_33:
            if t_33:
                move(North)
                cur_s6 = s6_33
                cur_s7 = s7_33
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_33
                hit_s7 = s7_33
        else:
            o_33 = False
            w_33 = mv_N
            tail_set(ex_33)
            tail_set = set_33
    if o_17:
        if b_17:
            if t_17:
                move(South)
                cur_s6 = s6_17
                cur_s7 = s7_17
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_17
                hit_s7 = s7_17
        else:
            o_17 = False
            w_17 = mv_S
            tail_set(ex_17)
            tail_set = set_17
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_26():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_26
    global o_27
    global w_27
    global o_25
    global w_25
    global o_34
    global w_34
    global o_18
    global w_18
    if b_26:
        return
    o_26 = False
    hit_mv = None
    if o_27:
        if b_27:
            if t_27:
                move(East)
                cur_s6 = s6_27
                cur_s7 = s7_27
                return
            hit_mv = East
            hit_s6 = s6_27
            hit_s7 = s7_27
            tail_set = set_head
        else:
            o_27 = False
            w_27 = mv_E
            head = ex_27
            tail_set = set_27
    else:
        tail_set = set_head
    if o_25:
        if b_25:
            if t_25:
                move(West)
                cur_s6 = s6_25
                cur_s7 = s7_25
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_25
                hit_s7 = s7_25
        else:
            o_25 = False
            w_25 = mv_W
            tail_set(ex_25)
            tail_set = set_25
    if o_34:
        if b_34:
            if t_34:
                move(North)
                cur_s6 = s6_34
                cur_s7 = s7_34
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_34
                hit_s7 = s7_34
        else:
            o_34 = False
            w_34 = mv_N
            tail_set(ex_34)
            tail_set = set_34
    if o_18:
        if b_18:
            if t_18:
                move(South)
                cur_s6 = s6_18
                cur_s7 = s7_18
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_18
                hit_s7 = s7_18
        else:
            o_18 = False
            w_18 = mv_S
            tail_set(ex_18)
            tail_set = set_18
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_27():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_27
    global o_28
    global w_28
    global o_26
    global w_26
    global o_35
    global w_35
    global o_19
    global w_19
    if b_27:
        return
    o_27 = False
    hit_mv = None
    if o_28:
        if b_28:
            if t_28:
                move(East)
                cur_s6 = s6_28
                cur_s7 = s7_28
                return
            hit_mv = East
            hit_s6 = s6_28
            hit_s7 = s7_28
            tail_set = set_head
        else:
            o_28 = False
            w_28 = mv_E
            head = ex_28
            tail_set = set_28
    else:
        tail_set = set_head
    if o_26:
        if b_26:
            if t_26:
                move(West)
                cur_s6 = s6_26
                cur_s7 = s7_26
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_26
                hit_s7 = s7_26
        else:
            o_26 = False
            w_26 = mv_W
            tail_set(ex_26)
            tail_set = set_26
    if o_35:
        if b_35:
            if t_35:
                move(North)
                cur_s6 = s6_35
                cur_s7 = s7_35
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_35
                hit_s7 = s7_35
        else:
            o_35 = False
            w_35 = mv_N
            tail_set(ex_35)
            tail_set = set_35
    if o_19:
        if b_19:
            if t_19:
                move(South)
                cur_s6 = s6_19
                cur_s7 = s7_19
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_19
                hit_s7 = s7_19
        else:
            o_19 = False
            w_19 = mv_S
            tail_set(ex_19)
            tail_set = set_19
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_28():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_28
    global o_29
    global w_29
    global o_27
    global w_27
    global o_36
    global w_36
    global o_20
    global w_20
    if b_28:
        return
    o_28 = False
    hit_mv = None
    if o_29:
        if b_29:
            if t_29:
                move(East)
                cur_s6 = s6_29
                cur_s7 = s7_29
                return
            hit_mv = East
            hit_s6 = s6_29
            hit_s7 = s7_29
            tail_set = set_head
        else:
            o_29 = False
            w_29 = mv_E
            head = ex_29
            tail_set = set_29
    else:
        tail_set = set_head
    if o_27:
        if b_27:
            if t_27:
                move(West)
                cur_s6 = s6_27
                cur_s7 = s7_27
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_27
                hit_s7 = s7_27
        else:
            o_27 = False
            w_27 = mv_W
            tail_set(ex_27)
            tail_set = set_27
    if o_36:
        if b_36:
            if t_36:
                move(North)
                cur_s6 = s6_36
                cur_s7 = s7_36
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_36
                hit_s7 = s7_36
        else:
            o_36 = False
            w_36 = mv_N
            tail_set(ex_36)
            tail_set = set_36
    if o_20:
        if b_20:
            if t_20:
                move(South)
                cur_s6 = s6_20
                cur_s7 = s7_20
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_20
                hit_s7 = s7_20
        else:
            o_20 = False
            w_20 = mv_S
            tail_set(ex_20)
            tail_set = set_20
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_29():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_29
    global o_30
    global w_30
    global o_28
    global w_28
    global o_37
    global w_37
    global o_21
    global w_21
    if b_29:
        return
    o_29 = False
    hit_mv = None
    if o_30:
        if b_30:
            if t_30:
                move(East)
                cur_s6 = s6_30
                cur_s7 = s7_30
                return
            hit_mv = East
            hit_s6 = s6_30
            hit_s7 = s7_30
            tail_set = set_head
        else:
            o_30 = False
            w_30 = mv_E
            head = ex_30
            tail_set = set_30
    else:
        tail_set = set_head
    if o_28:
        if b_28:
            if t_28:
                move(West)
                cur_s6 = s6_28
                cur_s7 = s7_28
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_28
                hit_s7 = s7_28
        else:
            o_28 = False
            w_28 = mv_W
            tail_set(ex_28)
            tail_set = set_28
    if o_37:
        if b_37:
            if t_37:
                move(North)
                cur_s6 = s6_37
                cur_s7 = s7_37
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_37
                hit_s7 = s7_37
        else:
            o_37 = False
            w_37 = mv_N
            tail_set(ex_37)
            tail_set = set_37
    if o_21:
        if b_21:
            if t_21:
                move(South)
                cur_s6 = s6_21
                cur_s7 = s7_21
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_21
                hit_s7 = s7_21
        else:
            o_21 = False
            w_21 = mv_S
            tail_set(ex_21)
            tail_set = set_21
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_30():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_30
    global o_31
    global w_31
    global o_29
    global w_29
    global o_38
    global w_38
    global o_22
    global w_22
    if b_30:
        return
    o_30 = False
    hit_mv = None
    if o_31:
        if b_31:
            if t_31:
                move(East)
                cur_s6 = s6_31
                cur_s7 = s7_31
                return
            hit_mv = East
            hit_s6 = s6_31
            hit_s7 = s7_31
            tail_set = set_head
        else:
            o_31 = False
            w_31 = mv_E
            head = ex_31
            tail_set = set_31
    else:
        tail_set = set_head
    if o_29:
        if b_29:
            if t_29:
                move(West)
                cur_s6 = s6_29
                cur_s7 = s7_29
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_29
                hit_s7 = s7_29
        else:
            o_29 = False
            w_29 = mv_W
            tail_set(ex_29)
            tail_set = set_29
    if o_38:
        if b_38:
            if t_38:
                move(North)
                cur_s6 = s6_38
                cur_s7 = s7_38
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_38
                hit_s7 = s7_38
        else:
            o_38 = False
            w_38 = mv_N
            tail_set(ex_38)
            tail_set = set_38
    if o_22:
        if b_22:
            if t_22:
                move(South)
                cur_s6 = s6_22
                cur_s7 = s7_22
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_22
                hit_s7 = s7_22
        else:
            o_22 = False
            w_22 = mv_S
            tail_set(ex_22)
            tail_set = set_22
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_31():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_31
    global o_24
    global w_24
    global o_30
    global w_30
    global o_39
    global w_39
    global o_23
    global w_23
    if b_31:
        return
    o_31 = False
    hit_mv = None
    if o_24:
        if b_24:
            if t_24:
                move(East)
                cur_s6 = s6_24
                cur_s7 = s7_24
                return
            hit_mv = East
            hit_s6 = s6_24
            hit_s7 = s7_24
            tail_set = set_head
        else:
            o_24 = False
            w_24 = mv_E
            head = ex_24
            tail_set = set_24
    else:
        tail_set = set_head
    if o_30:
        if b_30:
            if t_30:
                move(West)
                cur_s6 = s6_30
                cur_s7 = s7_30
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_30
                hit_s7 = s7_30
        else:
            o_30 = False
            w_30 = mv_W
            tail_set(ex_30)
            tail_set = set_30
    if o_39:
        if b_39:
            if t_39:
                move(North)
                cur_s6 = s6_39
                cur_s7 = s7_39
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_39
                hit_s7 = s7_39
        else:
            o_39 = False
            w_39 = mv_N
            tail_set(ex_39)
            tail_set = set_39
    if o_23:
        if b_23:
            if t_23:
                move(South)
                cur_s6 = s6_23
                cur_s7 = s7_23
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_23
                hit_s7 = s7_23
        else:
            o_23 = False
            w_23 = mv_S
            tail_set(ex_23)
            tail_set = set_23
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_32():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_32
    global o_33
    global w_33
    global o_39
    global w_39
    global o_40
    global w_40
    global o_24
    global w_24
    if b_32:
        return
    o_32 = False
    hit_mv = None
    if o_33:
        if b_33:
            if t_33:
                move(East)
                cur_s6 = s6_33
                cur_s7 = s7_33
                return
            hit_mv = East
            hit_s6 = s6_33
            hit_s7 = s7_33
            tail_set = set_head
        else:
            o_33 = False
            w_33 = mv_E
            head = ex_33
            tail_set = set_33
    else:
        tail_set = set_head
    if o_39:
        if b_39:
            if t_39:
                move(West)
                cur_s6 = s6_39
                cur_s7 = s7_39
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_39
                hit_s7 = s7_39
        else:
            o_39 = False
            w_39 = mv_W
            tail_set(ex_39)
            tail_set = set_39
    if o_40:
        if b_40:
            if t_40:
                move(North)
                cur_s6 = s6_40
                cur_s7 = s7_40
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_40
                hit_s7 = s7_40
        else:
            o_40 = False
            w_40 = mv_N
            tail_set(ex_40)
            tail_set = set_40
    if o_24:
        if b_24:
            if t_24:
                move(South)
                cur_s6 = s6_24
                cur_s7 = s7_24
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_24
                hit_s7 = s7_24
        else:
            o_24 = False
            w_24 = mv_S
            tail_set(ex_24)
            tail_set = set_24
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_33():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_33
    global o_34
    global w_34
    global o_32
    global w_32
    global o_41
    global w_41
    global o_25
    global w_25
    if b_33:
        return
    o_33 = False
    hit_mv = None
    if o_34:
        if b_34:
            if t_34:
                move(East)
                cur_s6 = s6_34
                cur_s7 = s7_34
                return
            hit_mv = East
            hit_s6 = s6_34
            hit_s7 = s7_34
            tail_set = set_head
        else:
            o_34 = False
            w_34 = mv_E
            head = ex_34
            tail_set = set_34
    else:
        tail_set = set_head
    if o_32:
        if b_32:
            if t_32:
                move(West)
                cur_s6 = s6_32
                cur_s7 = s7_32
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_32
                hit_s7 = s7_32
        else:
            o_32 = False
            w_32 = mv_W
            tail_set(ex_32)
            tail_set = set_32
    if o_41:
        if b_41:
            if t_41:
                move(North)
                cur_s6 = s6_41
                cur_s7 = s7_41
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_41
                hit_s7 = s7_41
        else:
            o_41 = False
            w_41 = mv_N
            tail_set(ex_41)
            tail_set = set_41
    if o_25:
        if b_25:
            if t_25:
                move(South)
                cur_s6 = s6_25
                cur_s7 = s7_25
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_25
                hit_s7 = s7_25
        else:
            o_25 = False
            w_25 = mv_S
            tail_set(ex_25)
            tail_set = set_25
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_34():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_34
    global o_35
    global w_35
    global o_33
    global w_33
    global o_42
    global w_42
    global o_26
    global w_26
    if b_34:
        return
    o_34 = False
    hit_mv = None
    if o_35:
        if b_35:
            if t_35:
                move(East)
                cur_s6 = s6_35
                cur_s7 = s7_35
                return
            hit_mv = East
            hit_s6 = s6_35
            hit_s7 = s7_35
            tail_set = set_head
        else:
            o_35 = False
            w_35 = mv_E
            head = ex_35
            tail_set = set_35
    else:
        tail_set = set_head
    if o_33:
        if b_33:
            if t_33:
                move(West)
                cur_s6 = s6_33
                cur_s7 = s7_33
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_33
                hit_s7 = s7_33
        else:
            o_33 = False
            w_33 = mv_W
            tail_set(ex_33)
            tail_set = set_33
    if o_42:
        if b_42:
            if t_42:
                move(North)
                cur_s6 = s6_42
                cur_s7 = s7_42
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_42
                hit_s7 = s7_42
        else:
            o_42 = False
            w_42 = mv_N
            tail_set(ex_42)
            tail_set = set_42
    if o_26:
        if b_26:
            if t_26:
                move(South)
                cur_s6 = s6_26
                cur_s7 = s7_26
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_26
                hit_s7 = s7_26
        else:
            o_26 = False
            w_26 = mv_S
            tail_set(ex_26)
            tail_set = set_26
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_35():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_35
    global o_36
    global w_36
    global o_34
    global w_34
    global o_43
    global w_43
    global o_27
    global w_27
    if b_35:
        return
    o_35 = False
    hit_mv = None
    if o_36:
        if b_36:
            if t_36:
                move(East)
                cur_s6 = s6_36
                cur_s7 = s7_36
                return
            hit_mv = East
            hit_s6 = s6_36
            hit_s7 = s7_36
            tail_set = set_head
        else:
            o_36 = False
            w_36 = mv_E
            head = ex_36
            tail_set = set_36
    else:
        tail_set = set_head
    if o_34:
        if b_34:
            if t_34:
                move(West)
                cur_s6 = s6_34
                cur_s7 = s7_34
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_34
                hit_s7 = s7_34
        else:
            o_34 = False
            w_34 = mv_W
            tail_set(ex_34)
            tail_set = set_34
    if o_43:
        if b_43:
            if t_43:
                move(North)
                cur_s6 = s6_43
                cur_s7 = s7_43
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_43
                hit_s7 = s7_43
        else:
            o_43 = False
            w_43 = mv_N
            tail_set(ex_43)
            tail_set = set_43
    if o_27:
        if b_27:
            if t_27:
                move(South)
                cur_s6 = s6_27
                cur_s7 = s7_27
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_27
                hit_s7 = s7_27
        else:
            o_27 = False
            w_27 = mv_S
            tail_set(ex_27)
            tail_set = set_27
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_36():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_36
    global o_37
    global w_37
    global o_35
    global w_35
    global o_44
    global w_44
    global o_28
    global w_28
    if b_36:
        return
    o_36 = False
    hit_mv = None
    if o_37:
        if b_37:
            if t_37:
                move(East)
                cur_s6 = s6_37
                cur_s7 = s7_37
                return
            hit_mv = East
            hit_s6 = s6_37
            hit_s7 = s7_37
            tail_set = set_head
        else:
            o_37 = False
            w_37 = mv_E
            head = ex_37
            tail_set = set_37
    else:
        tail_set = set_head
    if o_35:
        if b_35:
            if t_35:
                move(West)
                cur_s6 = s6_35
                cur_s7 = s7_35
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_35
                hit_s7 = s7_35
        else:
            o_35 = False
            w_35 = mv_W
            tail_set(ex_35)
            tail_set = set_35
    if o_44:
        if b_44:
            if t_44:
                move(North)
                cur_s6 = s6_44
                cur_s7 = s7_44
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_44
                hit_s7 = s7_44
        else:
            o_44 = False
            w_44 = mv_N
            tail_set(ex_44)
            tail_set = set_44
    if o_28:
        if b_28:
            if t_28:
                move(South)
                cur_s6 = s6_28
                cur_s7 = s7_28
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_28
                hit_s7 = s7_28
        else:
            o_28 = False
            w_28 = mv_S
            tail_set(ex_28)
            tail_set = set_28
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_37():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_37
    global o_38
    global w_38
    global o_36
    global w_36
    global o_45
    global w_45
    global o_29
    global w_29
    if b_37:
        return
    o_37 = False
    hit_mv = None
    if o_38:
        if b_38:
            if t_38:
                move(East)
                cur_s6 = s6_38
                cur_s7 = s7_38
                return
            hit_mv = East
            hit_s6 = s6_38
            hit_s7 = s7_38
            tail_set = set_head
        else:
            o_38 = False
            w_38 = mv_E
            head = ex_38
            tail_set = set_38
    else:
        tail_set = set_head
    if o_36:
        if b_36:
            if t_36:
                move(West)
                cur_s6 = s6_36
                cur_s7 = s7_36
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_36
                hit_s7 = s7_36
        else:
            o_36 = False
            w_36 = mv_W
            tail_set(ex_36)
            tail_set = set_36
    if o_45:
        if b_45:
            if t_45:
                move(North)
                cur_s6 = s6_45
                cur_s7 = s7_45
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_45
                hit_s7 = s7_45
        else:
            o_45 = False
            w_45 = mv_N
            tail_set(ex_45)
            tail_set = set_45
    if o_29:
        if b_29:
            if t_29:
                move(South)
                cur_s6 = s6_29
                cur_s7 = s7_29
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_29
                hit_s7 = s7_29
        else:
            o_29 = False
            w_29 = mv_S
            tail_set(ex_29)
            tail_set = set_29
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_38():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_38
    global o_39
    global w_39
    global o_37
    global w_37
    global o_46
    global w_46
    global o_30
    global w_30
    if b_38:
        return
    o_38 = False
    hit_mv = None
    if o_39:
        if b_39:
            if t_39:
                move(East)
                cur_s6 = s6_39
                cur_s7 = s7_39
                return
            hit_mv = East
            hit_s6 = s6_39
            hit_s7 = s7_39
            tail_set = set_head
        else:
            o_39 = False
            w_39 = mv_E
            head = ex_39
            tail_set = set_39
    else:
        tail_set = set_head
    if o_37:
        if b_37:
            if t_37:
                move(West)
                cur_s6 = s6_37
                cur_s7 = s7_37
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_37
                hit_s7 = s7_37
        else:
            o_37 = False
            w_37 = mv_W
            tail_set(ex_37)
            tail_set = set_37
    if o_46:
        if b_46:
            if t_46:
                move(North)
                cur_s6 = s6_46
                cur_s7 = s7_46
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_46
                hit_s7 = s7_46
        else:
            o_46 = False
            w_46 = mv_N
            tail_set(ex_46)
            tail_set = set_46
    if o_30:
        if b_30:
            if t_30:
                move(South)
                cur_s6 = s6_30
                cur_s7 = s7_30
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_30
                hit_s7 = s7_30
        else:
            o_30 = False
            w_30 = mv_S
            tail_set(ex_30)
            tail_set = set_30
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_39():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_39
    global o_32
    global w_32
    global o_38
    global w_38
    global o_47
    global w_47
    global o_31
    global w_31
    if b_39:
        return
    o_39 = False
    hit_mv = None
    if o_32:
        if b_32:
            if t_32:
                move(East)
                cur_s6 = s6_32
                cur_s7 = s7_32
                return
            hit_mv = East
            hit_s6 = s6_32
            hit_s7 = s7_32
            tail_set = set_head
        else:
            o_32 = False
            w_32 = mv_E
            head = ex_32
            tail_set = set_32
    else:
        tail_set = set_head
    if o_38:
        if b_38:
            if t_38:
                move(West)
                cur_s6 = s6_38
                cur_s7 = s7_38
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_38
                hit_s7 = s7_38
        else:
            o_38 = False
            w_38 = mv_W
            tail_set(ex_38)
            tail_set = set_38
    if o_47:
        if b_47:
            if t_47:
                move(North)
                cur_s6 = s6_47
                cur_s7 = s7_47
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_47
                hit_s7 = s7_47
        else:
            o_47 = False
            w_47 = mv_N
            tail_set(ex_47)
            tail_set = set_47
    if o_31:
        if b_31:
            if t_31:
                move(South)
                cur_s6 = s6_31
                cur_s7 = s7_31
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_31
                hit_s7 = s7_31
        else:
            o_31 = False
            w_31 = mv_S
            tail_set(ex_31)
            tail_set = set_31
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_40():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_40
    global o_41
    global w_41
    global o_47
    global w_47
    global o_48
    global w_48
    global o_32
    global w_32
    if b_40:
        return
    o_40 = False
    hit_mv = None
    if o_41:
        if b_41:
            if t_41:
                move(East)
                cur_s6 = s6_41
                cur_s7 = s7_41
                return
            hit_mv = East
            hit_s6 = s6_41
            hit_s7 = s7_41
            tail_set = set_head
        else:
            o_41 = False
            w_41 = mv_E
            head = ex_41
            tail_set = set_41
    else:
        tail_set = set_head
    if o_47:
        if b_47:
            if t_47:
                move(West)
                cur_s6 = s6_47
                cur_s7 = s7_47
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_47
                hit_s7 = s7_47
        else:
            o_47 = False
            w_47 = mv_W
            tail_set(ex_47)
            tail_set = set_47
    if o_48:
        if b_48:
            if t_48:
                move(North)
                cur_s6 = s6_48
                cur_s7 = s7_48
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_48
                hit_s7 = s7_48
        else:
            o_48 = False
            w_48 = mv_N
            tail_set(ex_48)
            tail_set = set_48
    if o_32:
        if b_32:
            if t_32:
                move(South)
                cur_s6 = s6_32
                cur_s7 = s7_32
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_32
                hit_s7 = s7_32
        else:
            o_32 = False
            w_32 = mv_S
            tail_set(ex_32)
            tail_set = set_32
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_41():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_41
    global o_42
    global w_42
    global o_40
    global w_40
    global o_49
    global w_49
    global o_33
    global w_33
    if b_41:
        return
    o_41 = False
    hit_mv = None
    if o_42:
        if b_42:
            if t_42:
                move(East)
                cur_s6 = s6_42
                cur_s7 = s7_42
                return
            hit_mv = East
            hit_s6 = s6_42
            hit_s7 = s7_42
            tail_set = set_head
        else:
            o_42 = False
            w_42 = mv_E
            head = ex_42
            tail_set = set_42
    else:
        tail_set = set_head
    if o_40:
        if b_40:
            if t_40:
                move(West)
                cur_s6 = s6_40
                cur_s7 = s7_40
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_40
                hit_s7 = s7_40
        else:
            o_40 = False
            w_40 = mv_W
            tail_set(ex_40)
            tail_set = set_40
    if o_49:
        if b_49:
            if t_49:
                move(North)
                cur_s6 = s6_49
                cur_s7 = s7_49
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_49
                hit_s7 = s7_49
        else:
            o_49 = False
            w_49 = mv_N
            tail_set(ex_49)
            tail_set = set_49
    if o_33:
        if b_33:
            if t_33:
                move(South)
                cur_s6 = s6_33
                cur_s7 = s7_33
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_33
                hit_s7 = s7_33
        else:
            o_33 = False
            w_33 = mv_S
            tail_set(ex_33)
            tail_set = set_33
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_42():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_42
    global o_43
    global w_43
    global o_41
    global w_41
    global o_50
    global w_50
    global o_34
    global w_34
    if b_42:
        return
    o_42 = False
    hit_mv = None
    if o_43:
        if b_43:
            if t_43:
                move(East)
                cur_s6 = s6_43
                cur_s7 = s7_43
                return
            hit_mv = East
            hit_s6 = s6_43
            hit_s7 = s7_43
            tail_set = set_head
        else:
            o_43 = False
            w_43 = mv_E
            head = ex_43
            tail_set = set_43
    else:
        tail_set = set_head
    if o_41:
        if b_41:
            if t_41:
                move(West)
                cur_s6 = s6_41
                cur_s7 = s7_41
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_41
                hit_s7 = s7_41
        else:
            o_41 = False
            w_41 = mv_W
            tail_set(ex_41)
            tail_set = set_41
    if o_50:
        if b_50:
            if t_50:
                move(North)
                cur_s6 = s6_50
                cur_s7 = s7_50
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_50
                hit_s7 = s7_50
        else:
            o_50 = False
            w_50 = mv_N
            tail_set(ex_50)
            tail_set = set_50
    if o_34:
        if b_34:
            if t_34:
                move(South)
                cur_s6 = s6_34
                cur_s7 = s7_34
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_34
                hit_s7 = s7_34
        else:
            o_34 = False
            w_34 = mv_S
            tail_set(ex_34)
            tail_set = set_34
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_43():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_43
    global o_44
    global w_44
    global o_42
    global w_42
    global o_51
    global w_51
    global o_35
    global w_35
    if b_43:
        return
    o_43 = False
    hit_mv = None
    if o_44:
        if b_44:
            if t_44:
                move(East)
                cur_s6 = s6_44
                cur_s7 = s7_44
                return
            hit_mv = East
            hit_s6 = s6_44
            hit_s7 = s7_44
            tail_set = set_head
        else:
            o_44 = False
            w_44 = mv_E
            head = ex_44
            tail_set = set_44
    else:
        tail_set = set_head
    if o_42:
        if b_42:
            if t_42:
                move(West)
                cur_s6 = s6_42
                cur_s7 = s7_42
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_42
                hit_s7 = s7_42
        else:
            o_42 = False
            w_42 = mv_W
            tail_set(ex_42)
            tail_set = set_42
    if o_51:
        if b_51:
            if t_51:
                move(North)
                cur_s6 = s6_51
                cur_s7 = s7_51
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_51
                hit_s7 = s7_51
        else:
            o_51 = False
            w_51 = mv_N
            tail_set(ex_51)
            tail_set = set_51
    if o_35:
        if b_35:
            if t_35:
                move(South)
                cur_s6 = s6_35
                cur_s7 = s7_35
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_35
                hit_s7 = s7_35
        else:
            o_35 = False
            w_35 = mv_S
            tail_set(ex_35)
            tail_set = set_35
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_44():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_44
    global o_45
    global w_45
    global o_43
    global w_43
    global o_52
    global w_52
    global o_36
    global w_36
    if b_44:
        return
    o_44 = False
    hit_mv = None
    if o_45:
        if b_45:
            if t_45:
                move(East)
                cur_s6 = s6_45
                cur_s7 = s7_45
                return
            hit_mv = East
            hit_s6 = s6_45
            hit_s7 = s7_45
            tail_set = set_head
        else:
            o_45 = False
            w_45 = mv_E
            head = ex_45
            tail_set = set_45
    else:
        tail_set = set_head
    if o_43:
        if b_43:
            if t_43:
                move(West)
                cur_s6 = s6_43
                cur_s7 = s7_43
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_43
                hit_s7 = s7_43
        else:
            o_43 = False
            w_43 = mv_W
            tail_set(ex_43)
            tail_set = set_43
    if o_52:
        if b_52:
            if t_52:
                move(North)
                cur_s6 = s6_52
                cur_s7 = s7_52
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_52
                hit_s7 = s7_52
        else:
            o_52 = False
            w_52 = mv_N
            tail_set(ex_52)
            tail_set = set_52
    if o_36:
        if b_36:
            if t_36:
                move(South)
                cur_s6 = s6_36
                cur_s7 = s7_36
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_36
                hit_s7 = s7_36
        else:
            o_36 = False
            w_36 = mv_S
            tail_set(ex_36)
            tail_set = set_36
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_45():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_45
    global o_46
    global w_46
    global o_44
    global w_44
    global o_53
    global w_53
    global o_37
    global w_37
    if b_45:
        return
    o_45 = False
    hit_mv = None
    if o_46:
        if b_46:
            if t_46:
                move(East)
                cur_s6 = s6_46
                cur_s7 = s7_46
                return
            hit_mv = East
            hit_s6 = s6_46
            hit_s7 = s7_46
            tail_set = set_head
        else:
            o_46 = False
            w_46 = mv_E
            head = ex_46
            tail_set = set_46
    else:
        tail_set = set_head
    if o_44:
        if b_44:
            if t_44:
                move(West)
                cur_s6 = s6_44
                cur_s7 = s7_44
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_44
                hit_s7 = s7_44
        else:
            o_44 = False
            w_44 = mv_W
            tail_set(ex_44)
            tail_set = set_44
    if o_53:
        if b_53:
            if t_53:
                move(North)
                cur_s6 = s6_53
                cur_s7 = s7_53
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_53
                hit_s7 = s7_53
        else:
            o_53 = False
            w_53 = mv_N
            tail_set(ex_53)
            tail_set = set_53
    if o_37:
        if b_37:
            if t_37:
                move(South)
                cur_s6 = s6_37
                cur_s7 = s7_37
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_37
                hit_s7 = s7_37
        else:
            o_37 = False
            w_37 = mv_S
            tail_set(ex_37)
            tail_set = set_37
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_46():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_46
    global o_47
    global w_47
    global o_45
    global w_45
    global o_54
    global w_54
    global o_38
    global w_38
    if b_46:
        return
    o_46 = False
    hit_mv = None
    if o_47:
        if b_47:
            if t_47:
                move(East)
                cur_s6 = s6_47
                cur_s7 = s7_47
                return
            hit_mv = East
            hit_s6 = s6_47
            hit_s7 = s7_47
            tail_set = set_head
        else:
            o_47 = False
            w_47 = mv_E
            head = ex_47
            tail_set = set_47
    else:
        tail_set = set_head
    if o_45:
        if b_45:
            if t_45:
                move(West)
                cur_s6 = s6_45
                cur_s7 = s7_45
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_45
                hit_s7 = s7_45
        else:
            o_45 = False
            w_45 = mv_W
            tail_set(ex_45)
            tail_set = set_45
    if o_54:
        if b_54:
            if t_54:
                move(North)
                cur_s6 = s6_54
                cur_s7 = s7_54
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_54
                hit_s7 = s7_54
        else:
            o_54 = False
            w_54 = mv_N
            tail_set(ex_54)
            tail_set = set_54
    if o_38:
        if b_38:
            if t_38:
                move(South)
                cur_s6 = s6_38
                cur_s7 = s7_38
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_38
                hit_s7 = s7_38
        else:
            o_38 = False
            w_38 = mv_S
            tail_set(ex_38)
            tail_set = set_38
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_47():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_47
    global o_40
    global w_40
    global o_46
    global w_46
    global o_55
    global w_55
    global o_39
    global w_39
    if b_47:
        return
    o_47 = False
    hit_mv = None
    if o_40:
        if b_40:
            if t_40:
                move(East)
                cur_s6 = s6_40
                cur_s7 = s7_40
                return
            hit_mv = East
            hit_s6 = s6_40
            hit_s7 = s7_40
            tail_set = set_head
        else:
            o_40 = False
            w_40 = mv_E
            head = ex_40
            tail_set = set_40
    else:
        tail_set = set_head
    if o_46:
        if b_46:
            if t_46:
                move(West)
                cur_s6 = s6_46
                cur_s7 = s7_46
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_46
                hit_s7 = s7_46
        else:
            o_46 = False
            w_46 = mv_W
            tail_set(ex_46)
            tail_set = set_46
    if o_55:
        if b_55:
            if t_55:
                move(North)
                cur_s6 = s6_55
                cur_s7 = s7_55
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_55
                hit_s7 = s7_55
        else:
            o_55 = False
            w_55 = mv_N
            tail_set(ex_55)
            tail_set = set_55
    if o_39:
        if b_39:
            if t_39:
                move(South)
                cur_s6 = s6_39
                cur_s7 = s7_39
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_39
                hit_s7 = s7_39
        else:
            o_39 = False
            w_39 = mv_S
            tail_set(ex_39)
            tail_set = set_39
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_48():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_48
    global o_49
    global w_49
    global o_55
    global w_55
    global o_56
    global w_56
    global o_40
    global w_40
    if b_48:
        return
    o_48 = False
    hit_mv = None
    if o_49:
        if b_49:
            if t_49:
                move(East)
                cur_s6 = s6_49
                cur_s7 = s7_49
                return
            hit_mv = East
            hit_s6 = s6_49
            hit_s7 = s7_49
            tail_set = set_head
        else:
            o_49 = False
            w_49 = mv_E
            head = ex_49
            tail_set = set_49
    else:
        tail_set = set_head
    if o_55:
        if b_55:
            if t_55:
                move(West)
                cur_s6 = s6_55
                cur_s7 = s7_55
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_55
                hit_s7 = s7_55
        else:
            o_55 = False
            w_55 = mv_W
            tail_set(ex_55)
            tail_set = set_55
    if o_56:
        if b_56:
            if t_56:
                move(North)
                cur_s6 = s6_56
                cur_s7 = s7_56
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_56
                hit_s7 = s7_56
        else:
            o_56 = False
            w_56 = mv_N
            tail_set(ex_56)
            tail_set = set_56
    if o_40:
        if b_40:
            if t_40:
                move(South)
                cur_s6 = s6_40
                cur_s7 = s7_40
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_40
                hit_s7 = s7_40
        else:
            o_40 = False
            w_40 = mv_S
            tail_set(ex_40)
            tail_set = set_40
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_49():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_49
    global o_50
    global w_50
    global o_48
    global w_48
    global o_57
    global w_57
    global o_41
    global w_41
    if b_49:
        return
    o_49 = False
    hit_mv = None
    if o_50:
        if b_50:
            if t_50:
                move(East)
                cur_s6 = s6_50
                cur_s7 = s7_50
                return
            hit_mv = East
            hit_s6 = s6_50
            hit_s7 = s7_50
            tail_set = set_head
        else:
            o_50 = False
            w_50 = mv_E
            head = ex_50
            tail_set = set_50
    else:
        tail_set = set_head
    if o_48:
        if b_48:
            if t_48:
                move(West)
                cur_s6 = s6_48
                cur_s7 = s7_48
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_48
                hit_s7 = s7_48
        else:
            o_48 = False
            w_48 = mv_W
            tail_set(ex_48)
            tail_set = set_48
    if o_57:
        if b_57:
            if t_57:
                move(North)
                cur_s6 = s6_57
                cur_s7 = s7_57
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_57
                hit_s7 = s7_57
        else:
            o_57 = False
            w_57 = mv_N
            tail_set(ex_57)
            tail_set = set_57
    if o_41:
        if b_41:
            if t_41:
                move(South)
                cur_s6 = s6_41
                cur_s7 = s7_41
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_41
                hit_s7 = s7_41
        else:
            o_41 = False
            w_41 = mv_S
            tail_set(ex_41)
            tail_set = set_41
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_50():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_50
    global o_51
    global w_51
    global o_49
    global w_49
    global o_58
    global w_58
    global o_42
    global w_42
    if b_50:
        return
    o_50 = False
    hit_mv = None
    if o_51:
        if b_51:
            if t_51:
                move(East)
                cur_s6 = s6_51
                cur_s7 = s7_51
                return
            hit_mv = East
            hit_s6 = s6_51
            hit_s7 = s7_51
            tail_set = set_head
        else:
            o_51 = False
            w_51 = mv_E
            head = ex_51
            tail_set = set_51
    else:
        tail_set = set_head
    if o_49:
        if b_49:
            if t_49:
                move(West)
                cur_s6 = s6_49
                cur_s7 = s7_49
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_49
                hit_s7 = s7_49
        else:
            o_49 = False
            w_49 = mv_W
            tail_set(ex_49)
            tail_set = set_49
    if o_58:
        if b_58:
            if t_58:
                move(North)
                cur_s6 = s6_58
                cur_s7 = s7_58
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_58
                hit_s7 = s7_58
        else:
            o_58 = False
            w_58 = mv_N
            tail_set(ex_58)
            tail_set = set_58
    if o_42:
        if b_42:
            if t_42:
                move(South)
                cur_s6 = s6_42
                cur_s7 = s7_42
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_42
                hit_s7 = s7_42
        else:
            o_42 = False
            w_42 = mv_S
            tail_set(ex_42)
            tail_set = set_42
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_51():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_51
    global o_52
    global w_52
    global o_50
    global w_50
    global o_59
    global w_59
    global o_43
    global w_43
    if b_51:
        return
    o_51 = False
    hit_mv = None
    if o_52:
        if b_52:
            if t_52:
                move(East)
                cur_s6 = s6_52
                cur_s7 = s7_52
                return
            hit_mv = East
            hit_s6 = s6_52
            hit_s7 = s7_52
            tail_set = set_head
        else:
            o_52 = False
            w_52 = mv_E
            head = ex_52
            tail_set = set_52
    else:
        tail_set = set_head
    if o_50:
        if b_50:
            if t_50:
                move(West)
                cur_s6 = s6_50
                cur_s7 = s7_50
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_50
                hit_s7 = s7_50
        else:
            o_50 = False
            w_50 = mv_W
            tail_set(ex_50)
            tail_set = set_50
    if o_59:
        if b_59:
            if t_59:
                move(North)
                cur_s6 = s6_59
                cur_s7 = s7_59
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_59
                hit_s7 = s7_59
        else:
            o_59 = False
            w_59 = mv_N
            tail_set(ex_59)
            tail_set = set_59
    if o_43:
        if b_43:
            if t_43:
                move(South)
                cur_s6 = s6_43
                cur_s7 = s7_43
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_43
                hit_s7 = s7_43
        else:
            o_43 = False
            w_43 = mv_S
            tail_set(ex_43)
            tail_set = set_43
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_52():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_52
    global o_53
    global w_53
    global o_51
    global w_51
    global o_60
    global w_60
    global o_44
    global w_44
    if b_52:
        return
    o_52 = False
    hit_mv = None
    if o_53:
        if b_53:
            if t_53:
                move(East)
                cur_s6 = s6_53
                cur_s7 = s7_53
                return
            hit_mv = East
            hit_s6 = s6_53
            hit_s7 = s7_53
            tail_set = set_head
        else:
            o_53 = False
            w_53 = mv_E
            head = ex_53
            tail_set = set_53
    else:
        tail_set = set_head
    if o_51:
        if b_51:
            if t_51:
                move(West)
                cur_s6 = s6_51
                cur_s7 = s7_51
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_51
                hit_s7 = s7_51
        else:
            o_51 = False
            w_51 = mv_W
            tail_set(ex_51)
            tail_set = set_51
    if o_60:
        if b_60:
            if t_60:
                move(North)
                cur_s6 = s6_60
                cur_s7 = s7_60
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_60
                hit_s7 = s7_60
        else:
            o_60 = False
            w_60 = mv_N
            tail_set(ex_60)
            tail_set = set_60
    if o_44:
        if b_44:
            if t_44:
                move(South)
                cur_s6 = s6_44
                cur_s7 = s7_44
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_44
                hit_s7 = s7_44
        else:
            o_44 = False
            w_44 = mv_S
            tail_set(ex_44)
            tail_set = set_44
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_53():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_53
    global o_54
    global w_54
    global o_52
    global w_52
    global o_61
    global w_61
    global o_45
    global w_45
    if b_53:
        return
    o_53 = False
    hit_mv = None
    if o_54:
        if b_54:
            if t_54:
                move(East)
                cur_s6 = s6_54
                cur_s7 = s7_54
                return
            hit_mv = East
            hit_s6 = s6_54
            hit_s7 = s7_54
            tail_set = set_head
        else:
            o_54 = False
            w_54 = mv_E
            head = ex_54
            tail_set = set_54
    else:
        tail_set = set_head
    if o_52:
        if b_52:
            if t_52:
                move(West)
                cur_s6 = s6_52
                cur_s7 = s7_52
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_52
                hit_s7 = s7_52
        else:
            o_52 = False
            w_52 = mv_W
            tail_set(ex_52)
            tail_set = set_52
    if o_61:
        if b_61:
            if t_61:
                move(North)
                cur_s6 = s6_61
                cur_s7 = s7_61
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_61
                hit_s7 = s7_61
        else:
            o_61 = False
            w_61 = mv_N
            tail_set(ex_61)
            tail_set = set_61
    if o_45:
        if b_45:
            if t_45:
                move(South)
                cur_s6 = s6_45
                cur_s7 = s7_45
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_45
                hit_s7 = s7_45
        else:
            o_45 = False
            w_45 = mv_S
            tail_set(ex_45)
            tail_set = set_45
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_54():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_54
    global o_55
    global w_55
    global o_53
    global w_53
    global o_62
    global w_62
    global o_46
    global w_46
    if b_54:
        return
    o_54 = False
    hit_mv = None
    if o_55:
        if b_55:
            if t_55:
                move(East)
                cur_s6 = s6_55
                cur_s7 = s7_55
                return
            hit_mv = East
            hit_s6 = s6_55
            hit_s7 = s7_55
            tail_set = set_head
        else:
            o_55 = False
            w_55 = mv_E
            head = ex_55
            tail_set = set_55
    else:
        tail_set = set_head
    if o_53:
        if b_53:
            if t_53:
                move(West)
                cur_s6 = s6_53
                cur_s7 = s7_53
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_53
                hit_s7 = s7_53
        else:
            o_53 = False
            w_53 = mv_W
            tail_set(ex_53)
            tail_set = set_53
    if o_62:
        if b_62:
            if t_62:
                move(North)
                cur_s6 = s6_62
                cur_s7 = s7_62
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_62
                hit_s7 = s7_62
        else:
            o_62 = False
            w_62 = mv_N
            tail_set(ex_62)
            tail_set = set_62
    if o_46:
        if b_46:
            if t_46:
                move(South)
                cur_s6 = s6_46
                cur_s7 = s7_46
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_46
                hit_s7 = s7_46
        else:
            o_46 = False
            w_46 = mv_S
            tail_set(ex_46)
            tail_set = set_46
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_55():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_55
    global o_48
    global w_48
    global o_54
    global w_54
    global o_63
    global w_63
    global o_47
    global w_47
    if b_55:
        return
    o_55 = False
    hit_mv = None
    if o_48:
        if b_48:
            if t_48:
                move(East)
                cur_s6 = s6_48
                cur_s7 = s7_48
                return
            hit_mv = East
            hit_s6 = s6_48
            hit_s7 = s7_48
            tail_set = set_head
        else:
            o_48 = False
            w_48 = mv_E
            head = ex_48
            tail_set = set_48
    else:
        tail_set = set_head
    if o_54:
        if b_54:
            if t_54:
                move(West)
                cur_s6 = s6_54
                cur_s7 = s7_54
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_54
                hit_s7 = s7_54
        else:
            o_54 = False
            w_54 = mv_W
            tail_set(ex_54)
            tail_set = set_54
    if o_63:
        if b_63:
            if t_63:
                move(North)
                cur_s6 = s6_63
                cur_s7 = s7_63
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_63
                hit_s7 = s7_63
        else:
            o_63 = False
            w_63 = mv_N
            tail_set(ex_63)
            tail_set = set_63
    if o_47:
        if b_47:
            if t_47:
                move(South)
                cur_s6 = s6_47
                cur_s7 = s7_47
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_47
                hit_s7 = s7_47
        else:
            o_47 = False
            w_47 = mv_S
            tail_set(ex_47)
            tail_set = set_47
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_56():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_56
    global o_57
    global w_57
    global o_63
    global w_63
    global o_0
    global w_0
    global o_48
    global w_48
    if b_56:
        return
    o_56 = False
    hit_mv = None
    if o_57:
        if b_57:
            if t_57:
                move(East)
                cur_s6 = s6_57
                cur_s7 = s7_57
                return
            hit_mv = East
            hit_s6 = s6_57
            hit_s7 = s7_57
            tail_set = set_head
        else:
            o_57 = False
            w_57 = mv_E
            head = ex_57
            tail_set = set_57
    else:
        tail_set = set_head
    if o_63:
        if b_63:
            if t_63:
                move(West)
                cur_s6 = s6_63
                cur_s7 = s7_63
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_63
                hit_s7 = s7_63
        else:
            o_63 = False
            w_63 = mv_W
            tail_set(ex_63)
            tail_set = set_63
    if o_0:
        if b_0:
            if t_0:
                move(North)
                cur_s6 = s6_0
                cur_s7 = s7_0
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_0
                hit_s7 = s7_0
        else:
            o_0 = False
            w_0 = mv_N
            tail_set(ex_0)
            tail_set = set_0
    if o_48:
        if b_48:
            if t_48:
                move(South)
                cur_s6 = s6_48
                cur_s7 = s7_48
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_48
                hit_s7 = s7_48
        else:
            o_48 = False
            w_48 = mv_S
            tail_set(ex_48)
            tail_set = set_48
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_57():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_57
    global o_58
    global w_58
    global o_56
    global w_56
    global o_1
    global w_1
    global o_49
    global w_49
    if b_57:
        return
    o_57 = False
    hit_mv = None
    if o_58:
        if b_58:
            if t_58:
                move(East)
                cur_s6 = s6_58
                cur_s7 = s7_58
                return
            hit_mv = East
            hit_s6 = s6_58
            hit_s7 = s7_58
            tail_set = set_head
        else:
            o_58 = False
            w_58 = mv_E
            head = ex_58
            tail_set = set_58
    else:
        tail_set = set_head
    if o_56:
        if b_56:
            if t_56:
                move(West)
                cur_s6 = s6_56
                cur_s7 = s7_56
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_56
                hit_s7 = s7_56
        else:
            o_56 = False
            w_56 = mv_W
            tail_set(ex_56)
            tail_set = set_56
    if o_1:
        if b_1:
            if t_1:
                move(North)
                cur_s6 = s6_1
                cur_s7 = s7_1
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_1
                hit_s7 = s7_1
        else:
            o_1 = False
            w_1 = mv_N
            tail_set(ex_1)
            tail_set = set_1
    if o_49:
        if b_49:
            if t_49:
                move(South)
                cur_s6 = s6_49
                cur_s7 = s7_49
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_49
                hit_s7 = s7_49
        else:
            o_49 = False
            w_49 = mv_S
            tail_set(ex_49)
            tail_set = set_49
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_58():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_58
    global o_59
    global w_59
    global o_57
    global w_57
    global o_2
    global w_2
    global o_50
    global w_50
    if b_58:
        return
    o_58 = False
    hit_mv = None
    if o_59:
        if b_59:
            if t_59:
                move(East)
                cur_s6 = s6_59
                cur_s7 = s7_59
                return
            hit_mv = East
            hit_s6 = s6_59
            hit_s7 = s7_59
            tail_set = set_head
        else:
            o_59 = False
            w_59 = mv_E
            head = ex_59
            tail_set = set_59
    else:
        tail_set = set_head
    if o_57:
        if b_57:
            if t_57:
                move(West)
                cur_s6 = s6_57
                cur_s7 = s7_57
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_57
                hit_s7 = s7_57
        else:
            o_57 = False
            w_57 = mv_W
            tail_set(ex_57)
            tail_set = set_57
    if o_2:
        if b_2:
            if t_2:
                move(North)
                cur_s6 = s6_2
                cur_s7 = s7_2
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_2
                hit_s7 = s7_2
        else:
            o_2 = False
            w_2 = mv_N
            tail_set(ex_2)
            tail_set = set_2
    if o_50:
        if b_50:
            if t_50:
                move(South)
                cur_s6 = s6_50
                cur_s7 = s7_50
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_50
                hit_s7 = s7_50
        else:
            o_50 = False
            w_50 = mv_S
            tail_set(ex_50)
            tail_set = set_50
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_59():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_59
    global o_60
    global w_60
    global o_58
    global w_58
    global o_3
    global w_3
    global o_51
    global w_51
    if b_59:
        return
    o_59 = False
    hit_mv = None
    if o_60:
        if b_60:
            if t_60:
                move(East)
                cur_s6 = s6_60
                cur_s7 = s7_60
                return
            hit_mv = East
            hit_s6 = s6_60
            hit_s7 = s7_60
            tail_set = set_head
        else:
            o_60 = False
            w_60 = mv_E
            head = ex_60
            tail_set = set_60
    else:
        tail_set = set_head
    if o_58:
        if b_58:
            if t_58:
                move(West)
                cur_s6 = s6_58
                cur_s7 = s7_58
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_58
                hit_s7 = s7_58
        else:
            o_58 = False
            w_58 = mv_W
            tail_set(ex_58)
            tail_set = set_58
    if o_3:
        if b_3:
            if t_3:
                move(North)
                cur_s6 = s6_3
                cur_s7 = s7_3
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_3
                hit_s7 = s7_3
        else:
            o_3 = False
            w_3 = mv_N
            tail_set(ex_3)
            tail_set = set_3
    if o_51:
        if b_51:
            if t_51:
                move(South)
                cur_s6 = s6_51
                cur_s7 = s7_51
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_51
                hit_s7 = s7_51
        else:
            o_51 = False
            w_51 = mv_S
            tail_set(ex_51)
            tail_set = set_51
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_60():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_60
    global o_61
    global w_61
    global o_59
    global w_59
    global o_4
    global w_4
    global o_52
    global w_52
    if b_60:
        return
    o_60 = False
    hit_mv = None
    if o_61:
        if b_61:
            if t_61:
                move(East)
                cur_s6 = s6_61
                cur_s7 = s7_61
                return
            hit_mv = East
            hit_s6 = s6_61
            hit_s7 = s7_61
            tail_set = set_head
        else:
            o_61 = False
            w_61 = mv_E
            head = ex_61
            tail_set = set_61
    else:
        tail_set = set_head
    if o_59:
        if b_59:
            if t_59:
                move(West)
                cur_s6 = s6_59
                cur_s7 = s7_59
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_59
                hit_s7 = s7_59
        else:
            o_59 = False
            w_59 = mv_W
            tail_set(ex_59)
            tail_set = set_59
    if o_4:
        if b_4:
            if t_4:
                move(North)
                cur_s6 = s6_4
                cur_s7 = s7_4
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_4
                hit_s7 = s7_4
        else:
            o_4 = False
            w_4 = mv_N
            tail_set(ex_4)
            tail_set = set_4
    if o_52:
        if b_52:
            if t_52:
                move(South)
                cur_s6 = s6_52
                cur_s7 = s7_52
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_52
                hit_s7 = s7_52
        else:
            o_52 = False
            w_52 = mv_S
            tail_set(ex_52)
            tail_set = set_52
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_61():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_61
    global o_62
    global w_62
    global o_60
    global w_60
    global o_5
    global w_5
    global o_53
    global w_53
    if b_61:
        return
    o_61 = False
    hit_mv = None
    if o_62:
        if b_62:
            if t_62:
                move(East)
                cur_s6 = s6_62
                cur_s7 = s7_62
                return
            hit_mv = East
            hit_s6 = s6_62
            hit_s7 = s7_62
            tail_set = set_head
        else:
            o_62 = False
            w_62 = mv_E
            head = ex_62
            tail_set = set_62
    else:
        tail_set = set_head
    if o_60:
        if b_60:
            if t_60:
                move(West)
                cur_s6 = s6_60
                cur_s7 = s7_60
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_60
                hit_s7 = s7_60
        else:
            o_60 = False
            w_60 = mv_W
            tail_set(ex_60)
            tail_set = set_60
    if o_5:
        if b_5:
            if t_5:
                move(North)
                cur_s6 = s6_5
                cur_s7 = s7_5
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_5
                hit_s7 = s7_5
        else:
            o_5 = False
            w_5 = mv_N
            tail_set(ex_5)
            tail_set = set_5
    if o_53:
        if b_53:
            if t_53:
                move(South)
                cur_s6 = s6_53
                cur_s7 = s7_53
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_53
                hit_s7 = s7_53
        else:
            o_53 = False
            w_53 = mv_S
            tail_set(ex_53)
            tail_set = set_53
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_62():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_62
    global o_63
    global w_63
    global o_61
    global w_61
    global o_6
    global w_6
    global o_54
    global w_54
    if b_62:
        return
    o_62 = False
    hit_mv = None
    if o_63:
        if b_63:
            if t_63:
                move(East)
                cur_s6 = s6_63
                cur_s7 = s7_63
                return
            hit_mv = East
            hit_s6 = s6_63
            hit_s7 = s7_63
            tail_set = set_head
        else:
            o_63 = False
            w_63 = mv_E
            head = ex_63
            tail_set = set_63
    else:
        tail_set = set_head
    if o_61:
        if b_61:
            if t_61:
                move(West)
                cur_s6 = s6_61
                cur_s7 = s7_61
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_61
                hit_s7 = s7_61
        else:
            o_61 = False
            w_61 = mv_W
            tail_set(ex_61)
            tail_set = set_61
    if o_6:
        if b_6:
            if t_6:
                move(North)
                cur_s6 = s6_6
                cur_s7 = s7_6
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_6
                hit_s7 = s7_6
        else:
            o_6 = False
            w_6 = mv_N
            tail_set(ex_6)
            tail_set = set_6
    if o_54:
        if b_54:
            if t_54:
                move(South)
                cur_s6 = s6_54
                cur_s7 = s7_54
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_54
                hit_s7 = s7_54
        else:
            o_54 = False
            w_54 = mv_S
            tail_set(ex_54)
            tail_set = set_54
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s6_63():
    global cur_s6
    global cur_s7
    global head
    global tail_set
    global o_63
    global o_56
    global w_56
    global o_62
    global w_62
    global o_7
    global w_7
    global o_55
    global w_55
    if b_63:
        return
    o_63 = False
    hit_mv = None
    if o_56:
        if b_56:
            if t_56:
                move(East)
                cur_s6 = s6_56
                cur_s7 = s7_56
                return
            hit_mv = East
            hit_s6 = s6_56
            hit_s7 = s7_56
            tail_set = set_head
        else:
            o_56 = False
            w_56 = mv_E
            head = ex_56
            tail_set = set_56
    else:
        tail_set = set_head
    if o_62:
        if b_62:
            if t_62:
                move(West)
                cur_s6 = s6_62
                cur_s7 = s7_62
                return
            if not hit_mv:
                hit_mv = West
                hit_s6 = s6_62
                hit_s7 = s7_62
        else:
            o_62 = False
            w_62 = mv_W
            tail_set(ex_62)
            tail_set = set_62
    if o_7:
        if b_7:
            if t_7:
                move(North)
                cur_s6 = s6_7
                cur_s7 = s7_7
                return
            if not hit_mv:
                hit_mv = North
                hit_s6 = s6_7
                hit_s7 = s7_7
        else:
            o_7 = False
            w_7 = mv_N
            tail_set(ex_7)
            tail_set = set_7
    if o_55:
        if b_55:
            if t_55:
                move(South)
                cur_s6 = s6_55
                cur_s7 = s7_55
                return
            if not hit_mv:
                hit_mv = South
                hit_s6 = s6_55
                hit_s7 = s7_55
        else:
            o_55 = False
            w_55 = mv_S
            tail_set(ex_55)
            tail_set = set_55
    if hit_mv:
        move(hit_mv)
        cur_s6 = hit_s6
        cur_s7 = hit_s7
        return
    head()

def s7_0():
    global cur_s7
    global head
    global tail_set
    global o_0
    global o_1
    global w_1
    global o_7
    global w_7
    global o_8
    global w_8
    global o_56
    global w_56
    if b_0:
        return
    o_0 = False
    if o_1:
        if b_1:
            move(East)
            cur_s7 = s7_1
            return
        o_1 = False
        w_1 = mv_E
        head = ex_1
        tail_set = set_1
    else:
        tail_set = set_head
    if o_7:
        if b_7:
            move(West)
            cur_s7 = s7_7
            return
        o_7 = False
        w_7 = mv_W
        tail_set(ex_7)
        tail_set = set_7
    if o_8:
        if b_8:
            move(North)
            cur_s7 = s7_8
            return
        o_8 = False
        w_8 = mv_N
        tail_set(ex_8)
        tail_set = set_8
    if o_56:
        if b_56:
            move(South)
            cur_s7 = s7_56
            return
        o_56 = False
        w_56 = mv_S
        tail_set(ex_56)
        tail_set = set_56
    head()

def s7_1():
    global cur_s7
    global head
    global tail_set
    global o_1
    global o_2
    global w_2
    global o_0
    global w_0
    global o_9
    global w_9
    global o_57
    global w_57
    if b_1:
        return
    o_1 = False
    if o_2:
        if b_2:
            move(East)
            cur_s7 = s7_2
            return
        o_2 = False
        w_2 = mv_E
        head = ex_2
        tail_set = set_2
    else:
        tail_set = set_head
    if o_0:
        if b_0:
            move(West)
            cur_s7 = s7_0
            return
        o_0 = False
        w_0 = mv_W
        tail_set(ex_0)
        tail_set = set_0
    if o_9:
        if b_9:
            move(North)
            cur_s7 = s7_9
            return
        o_9 = False
        w_9 = mv_N
        tail_set(ex_9)
        tail_set = set_9
    if o_57:
        if b_57:
            move(South)
            cur_s7 = s7_57
            return
        o_57 = False
        w_57 = mv_S
        tail_set(ex_57)
        tail_set = set_57
    head()

def s7_2():
    global cur_s7
    global head
    global tail_set
    global o_2
    global o_3
    global w_3
    global o_1
    global w_1
    global o_10
    global w_10
    global o_58
    global w_58
    if b_2:
        return
    o_2 = False
    if o_3:
        if b_3:
            move(East)
            cur_s7 = s7_3
            return
        o_3 = False
        w_3 = mv_E
        head = ex_3
        tail_set = set_3
    else:
        tail_set = set_head
    if o_1:
        if b_1:
            move(West)
            cur_s7 = s7_1
            return
        o_1 = False
        w_1 = mv_W
        tail_set(ex_1)
        tail_set = set_1
    if o_10:
        if b_10:
            move(North)
            cur_s7 = s7_10
            return
        o_10 = False
        w_10 = mv_N
        tail_set(ex_10)
        tail_set = set_10
    if o_58:
        if b_58:
            move(South)
            cur_s7 = s7_58
            return
        o_58 = False
        w_58 = mv_S
        tail_set(ex_58)
        tail_set = set_58
    head()

def s7_3():
    global cur_s7
    global head
    global tail_set
    global o_3
    global o_4
    global w_4
    global o_2
    global w_2
    global o_11
    global w_11
    global o_59
    global w_59
    if b_3:
        return
    o_3 = False
    if o_4:
        if b_4:
            move(East)
            cur_s7 = s7_4
            return
        o_4 = False
        w_4 = mv_E
        head = ex_4
        tail_set = set_4
    else:
        tail_set = set_head
    if o_2:
        if b_2:
            move(West)
            cur_s7 = s7_2
            return
        o_2 = False
        w_2 = mv_W
        tail_set(ex_2)
        tail_set = set_2
    if o_11:
        if b_11:
            move(North)
            cur_s7 = s7_11
            return
        o_11 = False
        w_11 = mv_N
        tail_set(ex_11)
        tail_set = set_11
    if o_59:
        if b_59:
            move(South)
            cur_s7 = s7_59
            return
        o_59 = False
        w_59 = mv_S
        tail_set(ex_59)
        tail_set = set_59
    head()

def s7_4():
    global cur_s7
    global head
    global tail_set
    global o_4
    global o_5
    global w_5
    global o_3
    global w_3
    global o_12
    global w_12
    global o_60
    global w_60
    if b_4:
        return
    o_4 = False
    if o_5:
        if b_5:
            move(East)
            cur_s7 = s7_5
            return
        o_5 = False
        w_5 = mv_E
        head = ex_5
        tail_set = set_5
    else:
        tail_set = set_head
    if o_3:
        if b_3:
            move(West)
            cur_s7 = s7_3
            return
        o_3 = False
        w_3 = mv_W
        tail_set(ex_3)
        tail_set = set_3
    if o_12:
        if b_12:
            move(North)
            cur_s7 = s7_12
            return
        o_12 = False
        w_12 = mv_N
        tail_set(ex_12)
        tail_set = set_12
    if o_60:
        if b_60:
            move(South)
            cur_s7 = s7_60
            return
        o_60 = False
        w_60 = mv_S
        tail_set(ex_60)
        tail_set = set_60
    head()

def s7_5():
    global cur_s7
    global head
    global tail_set
    global o_5
    global o_6
    global w_6
    global o_4
    global w_4
    global o_13
    global w_13
    global o_61
    global w_61
    if b_5:
        return
    o_5 = False
    if o_6:
        if b_6:
            move(East)
            cur_s7 = s7_6
            return
        o_6 = False
        w_6 = mv_E
        head = ex_6
        tail_set = set_6
    else:
        tail_set = set_head
    if o_4:
        if b_4:
            move(West)
            cur_s7 = s7_4
            return
        o_4 = False
        w_4 = mv_W
        tail_set(ex_4)
        tail_set = set_4
    if o_13:
        if b_13:
            move(North)
            cur_s7 = s7_13
            return
        o_13 = False
        w_13 = mv_N
        tail_set(ex_13)
        tail_set = set_13
    if o_61:
        if b_61:
            move(South)
            cur_s7 = s7_61
            return
        o_61 = False
        w_61 = mv_S
        tail_set(ex_61)
        tail_set = set_61
    head()

def s7_6():
    global cur_s7
    global head
    global tail_set
    global o_6
    global o_7
    global w_7
    global o_5
    global w_5
    global o_14
    global w_14
    global o_62
    global w_62
    if b_6:
        return
    o_6 = False
    if o_7:
        if b_7:
            move(East)
            cur_s7 = s7_7
            return
        o_7 = False
        w_7 = mv_E
        head = ex_7
        tail_set = set_7
    else:
        tail_set = set_head
    if o_5:
        if b_5:
            move(West)
            cur_s7 = s7_5
            return
        o_5 = False
        w_5 = mv_W
        tail_set(ex_5)
        tail_set = set_5
    if o_14:
        if b_14:
            move(North)
            cur_s7 = s7_14
            return
        o_14 = False
        w_14 = mv_N
        tail_set(ex_14)
        tail_set = set_14
    if o_62:
        if b_62:
            move(South)
            cur_s7 = s7_62
            return
        o_62 = False
        w_62 = mv_S
        tail_set(ex_62)
        tail_set = set_62
    head()

def s7_7():
    global cur_s7
    global head
    global tail_set
    global o_7
    global o_0
    global w_0
    global o_6
    global w_6
    global o_15
    global w_15
    global o_63
    global w_63
    if b_7:
        return
    o_7 = False
    if o_0:
        if b_0:
            move(East)
            cur_s7 = s7_0
            return
        o_0 = False
        w_0 = mv_E
        head = ex_0
        tail_set = set_0
    else:
        tail_set = set_head
    if o_6:
        if b_6:
            move(West)
            cur_s7 = s7_6
            return
        o_6 = False
        w_6 = mv_W
        tail_set(ex_6)
        tail_set = set_6
    if o_15:
        if b_15:
            move(North)
            cur_s7 = s7_15
            return
        o_15 = False
        w_15 = mv_N
        tail_set(ex_15)
        tail_set = set_15
    if o_63:
        if b_63:
            move(South)
            cur_s7 = s7_63
            return
        o_63 = False
        w_63 = mv_S
        tail_set(ex_63)
        tail_set = set_63
    head()

def s7_8():
    global cur_s7
    global head
    global tail_set
    global o_8
    global o_9
    global w_9
    global o_15
    global w_15
    global o_16
    global w_16
    global o_0
    global w_0
    if b_8:
        return
    o_8 = False
    if o_9:
        if b_9:
            move(East)
            cur_s7 = s7_9
            return
        o_9 = False
        w_9 = mv_E
        head = ex_9
        tail_set = set_9
    else:
        tail_set = set_head
    if o_15:
        if b_15:
            move(West)
            cur_s7 = s7_15
            return
        o_15 = False
        w_15 = mv_W
        tail_set(ex_15)
        tail_set = set_15
    if o_16:
        if b_16:
            move(North)
            cur_s7 = s7_16
            return
        o_16 = False
        w_16 = mv_N
        tail_set(ex_16)
        tail_set = set_16
    if o_0:
        if b_0:
            move(South)
            cur_s7 = s7_0
            return
        o_0 = False
        w_0 = mv_S
        tail_set(ex_0)
        tail_set = set_0
    head()

def s7_9():
    global cur_s7
    global head
    global tail_set
    global o_9
    global o_10
    global w_10
    global o_8
    global w_8
    global o_17
    global w_17
    global o_1
    global w_1
    if b_9:
        return
    o_9 = False
    if o_10:
        if b_10:
            move(East)
            cur_s7 = s7_10
            return
        o_10 = False
        w_10 = mv_E
        head = ex_10
        tail_set = set_10
    else:
        tail_set = set_head
    if o_8:
        if b_8:
            move(West)
            cur_s7 = s7_8
            return
        o_8 = False
        w_8 = mv_W
        tail_set(ex_8)
        tail_set = set_8
    if o_17:
        if b_17:
            move(North)
            cur_s7 = s7_17
            return
        o_17 = False
        w_17 = mv_N
        tail_set(ex_17)
        tail_set = set_17
    if o_1:
        if b_1:
            move(South)
            cur_s7 = s7_1
            return
        o_1 = False
        w_1 = mv_S
        tail_set(ex_1)
        tail_set = set_1
    head()

def s7_10():
    global cur_s7
    global head
    global tail_set
    global o_10
    global o_11
    global w_11
    global o_9
    global w_9
    global o_18
    global w_18
    global o_2
    global w_2
    if b_10:
        return
    o_10 = False
    if o_11:
        if b_11:
            move(East)
            cur_s7 = s7_11
            return
        o_11 = False
        w_11 = mv_E
        head = ex_11
        tail_set = set_11
    else:
        tail_set = set_head
    if o_9:
        if b_9:
            move(West)
            cur_s7 = s7_9
            return
        o_9 = False
        w_9 = mv_W
        tail_set(ex_9)
        tail_set = set_9
    if o_18:
        if b_18:
            move(North)
            cur_s7 = s7_18
            return
        o_18 = False
        w_18 = mv_N
        tail_set(ex_18)
        tail_set = set_18
    if o_2:
        if b_2:
            move(South)
            cur_s7 = s7_2
            return
        o_2 = False
        w_2 = mv_S
        tail_set(ex_2)
        tail_set = set_2
    head()

def s7_11():
    global cur_s7
    global head
    global tail_set
    global o_11
    global o_12
    global w_12
    global o_10
    global w_10
    global o_19
    global w_19
    global o_3
    global w_3
    if b_11:
        return
    o_11 = False
    if o_12:
        if b_12:
            move(East)
            cur_s7 = s7_12
            return
        o_12 = False
        w_12 = mv_E
        head = ex_12
        tail_set = set_12
    else:
        tail_set = set_head
    if o_10:
        if b_10:
            move(West)
            cur_s7 = s7_10
            return
        o_10 = False
        w_10 = mv_W
        tail_set(ex_10)
        tail_set = set_10
    if o_19:
        if b_19:
            move(North)
            cur_s7 = s7_19
            return
        o_19 = False
        w_19 = mv_N
        tail_set(ex_19)
        tail_set = set_19
    if o_3:
        if b_3:
            move(South)
            cur_s7 = s7_3
            return
        o_3 = False
        w_3 = mv_S
        tail_set(ex_3)
        tail_set = set_3
    head()

def s7_12():
    global cur_s7
    global head
    global tail_set
    global o_12
    global o_13
    global w_13
    global o_11
    global w_11
    global o_20
    global w_20
    global o_4
    global w_4
    if b_12:
        return
    o_12 = False
    if o_13:
        if b_13:
            move(East)
            cur_s7 = s7_13
            return
        o_13 = False
        w_13 = mv_E
        head = ex_13
        tail_set = set_13
    else:
        tail_set = set_head
    if o_11:
        if b_11:
            move(West)
            cur_s7 = s7_11
            return
        o_11 = False
        w_11 = mv_W
        tail_set(ex_11)
        tail_set = set_11
    if o_20:
        if b_20:
            move(North)
            cur_s7 = s7_20
            return
        o_20 = False
        w_20 = mv_N
        tail_set(ex_20)
        tail_set = set_20
    if o_4:
        if b_4:
            move(South)
            cur_s7 = s7_4
            return
        o_4 = False
        w_4 = mv_S
        tail_set(ex_4)
        tail_set = set_4
    head()

def s7_13():
    global cur_s7
    global head
    global tail_set
    global o_13
    global o_14
    global w_14
    global o_12
    global w_12
    global o_21
    global w_21
    global o_5
    global w_5
    if b_13:
        return
    o_13 = False
    if o_14:
        if b_14:
            move(East)
            cur_s7 = s7_14
            return
        o_14 = False
        w_14 = mv_E
        head = ex_14
        tail_set = set_14
    else:
        tail_set = set_head
    if o_12:
        if b_12:
            move(West)
            cur_s7 = s7_12
            return
        o_12 = False
        w_12 = mv_W
        tail_set(ex_12)
        tail_set = set_12
    if o_21:
        if b_21:
            move(North)
            cur_s7 = s7_21
            return
        o_21 = False
        w_21 = mv_N
        tail_set(ex_21)
        tail_set = set_21
    if o_5:
        if b_5:
            move(South)
            cur_s7 = s7_5
            return
        o_5 = False
        w_5 = mv_S
        tail_set(ex_5)
        tail_set = set_5
    head()

def s7_14():
    global cur_s7
    global head
    global tail_set
    global o_14
    global o_15
    global w_15
    global o_13
    global w_13
    global o_22
    global w_22
    global o_6
    global w_6
    if b_14:
        return
    o_14 = False
    if o_15:
        if b_15:
            move(East)
            cur_s7 = s7_15
            return
        o_15 = False
        w_15 = mv_E
        head = ex_15
        tail_set = set_15
    else:
        tail_set = set_head
    if o_13:
        if b_13:
            move(West)
            cur_s7 = s7_13
            return
        o_13 = False
        w_13 = mv_W
        tail_set(ex_13)
        tail_set = set_13
    if o_22:
        if b_22:
            move(North)
            cur_s7 = s7_22
            return
        o_22 = False
        w_22 = mv_N
        tail_set(ex_22)
        tail_set = set_22
    if o_6:
        if b_6:
            move(South)
            cur_s7 = s7_6
            return
        o_6 = False
        w_6 = mv_S
        tail_set(ex_6)
        tail_set = set_6
    head()

def s7_15():
    global cur_s7
    global head
    global tail_set
    global o_15
    global o_8
    global w_8
    global o_14
    global w_14
    global o_23
    global w_23
    global o_7
    global w_7
    if b_15:
        return
    o_15 = False
    if o_8:
        if b_8:
            move(East)
            cur_s7 = s7_8
            return
        o_8 = False
        w_8 = mv_E
        head = ex_8
        tail_set = set_8
    else:
        tail_set = set_head
    if o_14:
        if b_14:
            move(West)
            cur_s7 = s7_14
            return
        o_14 = False
        w_14 = mv_W
        tail_set(ex_14)
        tail_set = set_14
    if o_23:
        if b_23:
            move(North)
            cur_s7 = s7_23
            return
        o_23 = False
        w_23 = mv_N
        tail_set(ex_23)
        tail_set = set_23
    if o_7:
        if b_7:
            move(South)
            cur_s7 = s7_7
            return
        o_7 = False
        w_7 = mv_S
        tail_set(ex_7)
        tail_set = set_7
    head()

def s7_16():
    global cur_s7
    global head
    global tail_set
    global o_16
    global o_17
    global w_17
    global o_23
    global w_23
    global o_24
    global w_24
    global o_8
    global w_8
    if b_16:
        return
    o_16 = False
    if o_17:
        if b_17:
            move(East)
            cur_s7 = s7_17
            return
        o_17 = False
        w_17 = mv_E
        head = ex_17
        tail_set = set_17
    else:
        tail_set = set_head
    if o_23:
        if b_23:
            move(West)
            cur_s7 = s7_23
            return
        o_23 = False
        w_23 = mv_W
        tail_set(ex_23)
        tail_set = set_23
    if o_24:
        if b_24:
            move(North)
            cur_s7 = s7_24
            return
        o_24 = False
        w_24 = mv_N
        tail_set(ex_24)
        tail_set = set_24
    if o_8:
        if b_8:
            move(South)
            cur_s7 = s7_8
            return
        o_8 = False
        w_8 = mv_S
        tail_set(ex_8)
        tail_set = set_8
    head()

def s7_17():
    global cur_s7
    global head
    global tail_set
    global o_17
    global o_18
    global w_18
    global o_16
    global w_16
    global o_25
    global w_25
    global o_9
    global w_9
    if b_17:
        return
    o_17 = False
    if o_18:
        if b_18:
            move(East)
            cur_s7 = s7_18
            return
        o_18 = False
        w_18 = mv_E
        head = ex_18
        tail_set = set_18
    else:
        tail_set = set_head
    if o_16:
        if b_16:
            move(West)
            cur_s7 = s7_16
            return
        o_16 = False
        w_16 = mv_W
        tail_set(ex_16)
        tail_set = set_16
    if o_25:
        if b_25:
            move(North)
            cur_s7 = s7_25
            return
        o_25 = False
        w_25 = mv_N
        tail_set(ex_25)
        tail_set = set_25
    if o_9:
        if b_9:
            move(South)
            cur_s7 = s7_9
            return
        o_9 = False
        w_9 = mv_S
        tail_set(ex_9)
        tail_set = set_9
    head()

def s7_18():
    global cur_s7
    global head
    global tail_set
    global o_18
    global o_19
    global w_19
    global o_17
    global w_17
    global o_26
    global w_26
    global o_10
    global w_10
    if b_18:
        return
    o_18 = False
    if o_19:
        if b_19:
            move(East)
            cur_s7 = s7_19
            return
        o_19 = False
        w_19 = mv_E
        head = ex_19
        tail_set = set_19
    else:
        tail_set = set_head
    if o_17:
        if b_17:
            move(West)
            cur_s7 = s7_17
            return
        o_17 = False
        w_17 = mv_W
        tail_set(ex_17)
        tail_set = set_17
    if o_26:
        if b_26:
            move(North)
            cur_s7 = s7_26
            return
        o_26 = False
        w_26 = mv_N
        tail_set(ex_26)
        tail_set = set_26
    if o_10:
        if b_10:
            move(South)
            cur_s7 = s7_10
            return
        o_10 = False
        w_10 = mv_S
        tail_set(ex_10)
        tail_set = set_10
    head()

def s7_19():
    global cur_s7
    global head
    global tail_set
    global o_19
    global o_20
    global w_20
    global o_18
    global w_18
    global o_27
    global w_27
    global o_11
    global w_11
    if b_19:
        return
    o_19 = False
    if o_20:
        if b_20:
            move(East)
            cur_s7 = s7_20
            return
        o_20 = False
        w_20 = mv_E
        head = ex_20
        tail_set = set_20
    else:
        tail_set = set_head
    if o_18:
        if b_18:
            move(West)
            cur_s7 = s7_18
            return
        o_18 = False
        w_18 = mv_W
        tail_set(ex_18)
        tail_set = set_18
    if o_27:
        if b_27:
            move(North)
            cur_s7 = s7_27
            return
        o_27 = False
        w_27 = mv_N
        tail_set(ex_27)
        tail_set = set_27
    if o_11:
        if b_11:
            move(South)
            cur_s7 = s7_11
            return
        o_11 = False
        w_11 = mv_S
        tail_set(ex_11)
        tail_set = set_11
    head()

def s7_20():
    global cur_s7
    global head
    global tail_set
    global o_20
    global o_21
    global w_21
    global o_19
    global w_19
    global o_28
    global w_28
    global o_12
    global w_12
    if b_20:
        return
    o_20 = False
    if o_21:
        if b_21:
            move(East)
            cur_s7 = s7_21
            return
        o_21 = False
        w_21 = mv_E
        head = ex_21
        tail_set = set_21
    else:
        tail_set = set_head
    if o_19:
        if b_19:
            move(West)
            cur_s7 = s7_19
            return
        o_19 = False
        w_19 = mv_W
        tail_set(ex_19)
        tail_set = set_19
    if o_28:
        if b_28:
            move(North)
            cur_s7 = s7_28
            return
        o_28 = False
        w_28 = mv_N
        tail_set(ex_28)
        tail_set = set_28
    if o_12:
        if b_12:
            move(South)
            cur_s7 = s7_12
            return
        o_12 = False
        w_12 = mv_S
        tail_set(ex_12)
        tail_set = set_12
    head()

def s7_21():
    global cur_s7
    global head
    global tail_set
    global o_21
    global o_22
    global w_22
    global o_20
    global w_20
    global o_29
    global w_29
    global o_13
    global w_13
    if b_21:
        return
    o_21 = False
    if o_22:
        if b_22:
            move(East)
            cur_s7 = s7_22
            return
        o_22 = False
        w_22 = mv_E
        head = ex_22
        tail_set = set_22
    else:
        tail_set = set_head
    if o_20:
        if b_20:
            move(West)
            cur_s7 = s7_20
            return
        o_20 = False
        w_20 = mv_W
        tail_set(ex_20)
        tail_set = set_20
    if o_29:
        if b_29:
            move(North)
            cur_s7 = s7_29
            return
        o_29 = False
        w_29 = mv_N
        tail_set(ex_29)
        tail_set = set_29
    if o_13:
        if b_13:
            move(South)
            cur_s7 = s7_13
            return
        o_13 = False
        w_13 = mv_S
        tail_set(ex_13)
        tail_set = set_13
    head()

def s7_22():
    global cur_s7
    global head
    global tail_set
    global o_22
    global o_23
    global w_23
    global o_21
    global w_21
    global o_30
    global w_30
    global o_14
    global w_14
    if b_22:
        return
    o_22 = False
    if o_23:
        if b_23:
            move(East)
            cur_s7 = s7_23
            return
        o_23 = False
        w_23 = mv_E
        head = ex_23
        tail_set = set_23
    else:
        tail_set = set_head
    if o_21:
        if b_21:
            move(West)
            cur_s7 = s7_21
            return
        o_21 = False
        w_21 = mv_W
        tail_set(ex_21)
        tail_set = set_21
    if o_30:
        if b_30:
            move(North)
            cur_s7 = s7_30
            return
        o_30 = False
        w_30 = mv_N
        tail_set(ex_30)
        tail_set = set_30
    if o_14:
        if b_14:
            move(South)
            cur_s7 = s7_14
            return
        o_14 = False
        w_14 = mv_S
        tail_set(ex_14)
        tail_set = set_14
    head()

def s7_23():
    global cur_s7
    global head
    global tail_set
    global o_23
    global o_16
    global w_16
    global o_22
    global w_22
    global o_31
    global w_31
    global o_15
    global w_15
    if b_23:
        return
    o_23 = False
    if o_16:
        if b_16:
            move(East)
            cur_s7 = s7_16
            return
        o_16 = False
        w_16 = mv_E
        head = ex_16
        tail_set = set_16
    else:
        tail_set = set_head
    if o_22:
        if b_22:
            move(West)
            cur_s7 = s7_22
            return
        o_22 = False
        w_22 = mv_W
        tail_set(ex_22)
        tail_set = set_22
    if o_31:
        if b_31:
            move(North)
            cur_s7 = s7_31
            return
        o_31 = False
        w_31 = mv_N
        tail_set(ex_31)
        tail_set = set_31
    if o_15:
        if b_15:
            move(South)
            cur_s7 = s7_15
            return
        o_15 = False
        w_15 = mv_S
        tail_set(ex_15)
        tail_set = set_15
    head()

def s7_24():
    global cur_s7
    global head
    global tail_set
    global o_24
    global o_25
    global w_25
    global o_31
    global w_31
    global o_32
    global w_32
    global o_16
    global w_16
    if b_24:
        return
    o_24 = False
    if o_25:
        if b_25:
            move(East)
            cur_s7 = s7_25
            return
        o_25 = False
        w_25 = mv_E
        head = ex_25
        tail_set = set_25
    else:
        tail_set = set_head
    if o_31:
        if b_31:
            move(West)
            cur_s7 = s7_31
            return
        o_31 = False
        w_31 = mv_W
        tail_set(ex_31)
        tail_set = set_31
    if o_32:
        if b_32:
            move(North)
            cur_s7 = s7_32
            return
        o_32 = False
        w_32 = mv_N
        tail_set(ex_32)
        tail_set = set_32
    if o_16:
        if b_16:
            move(South)
            cur_s7 = s7_16
            return
        o_16 = False
        w_16 = mv_S
        tail_set(ex_16)
        tail_set = set_16
    head()

def s7_25():
    global cur_s7
    global head
    global tail_set
    global o_25
    global o_26
    global w_26
    global o_24
    global w_24
    global o_33
    global w_33
    global o_17
    global w_17
    if b_25:
        return
    o_25 = False
    if o_26:
        if b_26:
            move(East)
            cur_s7 = s7_26
            return
        o_26 = False
        w_26 = mv_E
        head = ex_26
        tail_set = set_26
    else:
        tail_set = set_head
    if o_24:
        if b_24:
            move(West)
            cur_s7 = s7_24
            return
        o_24 = False
        w_24 = mv_W
        tail_set(ex_24)
        tail_set = set_24
    if o_33:
        if b_33:
            move(North)
            cur_s7 = s7_33
            return
        o_33 = False
        w_33 = mv_N
        tail_set(ex_33)
        tail_set = set_33
    if o_17:
        if b_17:
            move(South)
            cur_s7 = s7_17
            return
        o_17 = False
        w_17 = mv_S
        tail_set(ex_17)
        tail_set = set_17
    head()

def s7_26():
    global cur_s7
    global head
    global tail_set
    global o_26
    global o_27
    global w_27
    global o_25
    global w_25
    global o_34
    global w_34
    global o_18
    global w_18
    if b_26:
        return
    o_26 = False
    if o_27:
        if b_27:
            move(East)
            cur_s7 = s7_27
            return
        o_27 = False
        w_27 = mv_E
        head = ex_27
        tail_set = set_27
    else:
        tail_set = set_head
    if o_25:
        if b_25:
            move(West)
            cur_s7 = s7_25
            return
        o_25 = False
        w_25 = mv_W
        tail_set(ex_25)
        tail_set = set_25
    if o_34:
        if b_34:
            move(North)
            cur_s7 = s7_34
            return
        o_34 = False
        w_34 = mv_N
        tail_set(ex_34)
        tail_set = set_34
    if o_18:
        if b_18:
            move(South)
            cur_s7 = s7_18
            return
        o_18 = False
        w_18 = mv_S
        tail_set(ex_18)
        tail_set = set_18
    head()

def s7_27():
    global cur_s7
    global head
    global tail_set
    global o_27
    global o_28
    global w_28
    global o_26
    global w_26
    global o_35
    global w_35
    global o_19
    global w_19
    if b_27:
        return
    o_27 = False
    if o_28:
        if b_28:
            move(East)
            cur_s7 = s7_28
            return
        o_28 = False
        w_28 = mv_E
        head = ex_28
        tail_set = set_28
    else:
        tail_set = set_head
    if o_26:
        if b_26:
            move(West)
            cur_s7 = s7_26
            return
        o_26 = False
        w_26 = mv_W
        tail_set(ex_26)
        tail_set = set_26
    if o_35:
        if b_35:
            move(North)
            cur_s7 = s7_35
            return
        o_35 = False
        w_35 = mv_N
        tail_set(ex_35)
        tail_set = set_35
    if o_19:
        if b_19:
            move(South)
            cur_s7 = s7_19
            return
        o_19 = False
        w_19 = mv_S
        tail_set(ex_19)
        tail_set = set_19
    head()

def s7_28():
    global cur_s7
    global head
    global tail_set
    global o_28
    global o_29
    global w_29
    global o_27
    global w_27
    global o_36
    global w_36
    global o_20
    global w_20
    if b_28:
        return
    o_28 = False
    if o_29:
        if b_29:
            move(East)
            cur_s7 = s7_29
            return
        o_29 = False
        w_29 = mv_E
        head = ex_29
        tail_set = set_29
    else:
        tail_set = set_head
    if o_27:
        if b_27:
            move(West)
            cur_s7 = s7_27
            return
        o_27 = False
        w_27 = mv_W
        tail_set(ex_27)
        tail_set = set_27
    if o_36:
        if b_36:
            move(North)
            cur_s7 = s7_36
            return
        o_36 = False
        w_36 = mv_N
        tail_set(ex_36)
        tail_set = set_36
    if o_20:
        if b_20:
            move(South)
            cur_s7 = s7_20
            return
        o_20 = False
        w_20 = mv_S
        tail_set(ex_20)
        tail_set = set_20
    head()

def s7_29():
    global cur_s7
    global head
    global tail_set
    global o_29
    global o_30
    global w_30
    global o_28
    global w_28
    global o_37
    global w_37
    global o_21
    global w_21
    if b_29:
        return
    o_29 = False
    if o_30:
        if b_30:
            move(East)
            cur_s7 = s7_30
            return
        o_30 = False
        w_30 = mv_E
        head = ex_30
        tail_set = set_30
    else:
        tail_set = set_head
    if o_28:
        if b_28:
            move(West)
            cur_s7 = s7_28
            return
        o_28 = False
        w_28 = mv_W
        tail_set(ex_28)
        tail_set = set_28
    if o_37:
        if b_37:
            move(North)
            cur_s7 = s7_37
            return
        o_37 = False
        w_37 = mv_N
        tail_set(ex_37)
        tail_set = set_37
    if o_21:
        if b_21:
            move(South)
            cur_s7 = s7_21
            return
        o_21 = False
        w_21 = mv_S
        tail_set(ex_21)
        tail_set = set_21
    head()

def s7_30():
    global cur_s7
    global head
    global tail_set
    global o_30
    global o_31
    global w_31
    global o_29
    global w_29
    global o_38
    global w_38
    global o_22
    global w_22
    if b_30:
        return
    o_30 = False
    if o_31:
        if b_31:
            move(East)
            cur_s7 = s7_31
            return
        o_31 = False
        w_31 = mv_E
        head = ex_31
        tail_set = set_31
    else:
        tail_set = set_head
    if o_29:
        if b_29:
            move(West)
            cur_s7 = s7_29
            return
        o_29 = False
        w_29 = mv_W
        tail_set(ex_29)
        tail_set = set_29
    if o_38:
        if b_38:
            move(North)
            cur_s7 = s7_38
            return
        o_38 = False
        w_38 = mv_N
        tail_set(ex_38)
        tail_set = set_38
    if o_22:
        if b_22:
            move(South)
            cur_s7 = s7_22
            return
        o_22 = False
        w_22 = mv_S
        tail_set(ex_22)
        tail_set = set_22
    head()

def s7_31():
    global cur_s7
    global head
    global tail_set
    global o_31
    global o_24
    global w_24
    global o_30
    global w_30
    global o_39
    global w_39
    global o_23
    global w_23
    if b_31:
        return
    o_31 = False
    if o_24:
        if b_24:
            move(East)
            cur_s7 = s7_24
            return
        o_24 = False
        w_24 = mv_E
        head = ex_24
        tail_set = set_24
    else:
        tail_set = set_head
    if o_30:
        if b_30:
            move(West)
            cur_s7 = s7_30
            return
        o_30 = False
        w_30 = mv_W
        tail_set(ex_30)
        tail_set = set_30
    if o_39:
        if b_39:
            move(North)
            cur_s7 = s7_39
            return
        o_39 = False
        w_39 = mv_N
        tail_set(ex_39)
        tail_set = set_39
    if o_23:
        if b_23:
            move(South)
            cur_s7 = s7_23
            return
        o_23 = False
        w_23 = mv_S
        tail_set(ex_23)
        tail_set = set_23
    head()

def s7_32():
    global cur_s7
    global head
    global tail_set
    global o_32
    global o_33
    global w_33
    global o_39
    global w_39
    global o_40
    global w_40
    global o_24
    global w_24
    if b_32:
        return
    o_32 = False
    if o_33:
        if b_33:
            move(East)
            cur_s7 = s7_33
            return
        o_33 = False
        w_33 = mv_E
        head = ex_33
        tail_set = set_33
    else:
        tail_set = set_head
    if o_39:
        if b_39:
            move(West)
            cur_s7 = s7_39
            return
        o_39 = False
        w_39 = mv_W
        tail_set(ex_39)
        tail_set = set_39
    if o_40:
        if b_40:
            move(North)
            cur_s7 = s7_40
            return
        o_40 = False
        w_40 = mv_N
        tail_set(ex_40)
        tail_set = set_40
    if o_24:
        if b_24:
            move(South)
            cur_s7 = s7_24
            return
        o_24 = False
        w_24 = mv_S
        tail_set(ex_24)
        tail_set = set_24
    head()

def s7_33():
    global cur_s7
    global head
    global tail_set
    global o_33
    global o_34
    global w_34
    global o_32
    global w_32
    global o_41
    global w_41
    global o_25
    global w_25
    if b_33:
        return
    o_33 = False
    if o_34:
        if b_34:
            move(East)
            cur_s7 = s7_34
            return
        o_34 = False
        w_34 = mv_E
        head = ex_34
        tail_set = set_34
    else:
        tail_set = set_head
    if o_32:
        if b_32:
            move(West)
            cur_s7 = s7_32
            return
        o_32 = False
        w_32 = mv_W
        tail_set(ex_32)
        tail_set = set_32
    if o_41:
        if b_41:
            move(North)
            cur_s7 = s7_41
            return
        o_41 = False
        w_41 = mv_N
        tail_set(ex_41)
        tail_set = set_41
    if o_25:
        if b_25:
            move(South)
            cur_s7 = s7_25
            return
        o_25 = False
        w_25 = mv_S
        tail_set(ex_25)
        tail_set = set_25
    head()

def s7_34():
    global cur_s7
    global head
    global tail_set
    global o_34
    global o_35
    global w_35
    global o_33
    global w_33
    global o_42
    global w_42
    global o_26
    global w_26
    if b_34:
        return
    o_34 = False
    if o_35:
        if b_35:
            move(East)
            cur_s7 = s7_35
            return
        o_35 = False
        w_35 = mv_E
        head = ex_35
        tail_set = set_35
    else:
        tail_set = set_head
    if o_33:
        if b_33:
            move(West)
            cur_s7 = s7_33
            return
        o_33 = False
        w_33 = mv_W
        tail_set(ex_33)
        tail_set = set_33
    if o_42:
        if b_42:
            move(North)
            cur_s7 = s7_42
            return
        o_42 = False
        w_42 = mv_N
        tail_set(ex_42)
        tail_set = set_42
    if o_26:
        if b_26:
            move(South)
            cur_s7 = s7_26
            return
        o_26 = False
        w_26 = mv_S
        tail_set(ex_26)
        tail_set = set_26
    head()

def s7_35():
    global cur_s7
    global head
    global tail_set
    global o_35
    global o_36
    global w_36
    global o_34
    global w_34
    global o_43
    global w_43
    global o_27
    global w_27
    if b_35:
        return
    o_35 = False
    if o_36:
        if b_36:
            move(East)
            cur_s7 = s7_36
            return
        o_36 = False
        w_36 = mv_E
        head = ex_36
        tail_set = set_36
    else:
        tail_set = set_head
    if o_34:
        if b_34:
            move(West)
            cur_s7 = s7_34
            return
        o_34 = False
        w_34 = mv_W
        tail_set(ex_34)
        tail_set = set_34
    if o_43:
        if b_43:
            move(North)
            cur_s7 = s7_43
            return
        o_43 = False
        w_43 = mv_N
        tail_set(ex_43)
        tail_set = set_43
    if o_27:
        if b_27:
            move(South)
            cur_s7 = s7_27
            return
        o_27 = False
        w_27 = mv_S
        tail_set(ex_27)
        tail_set = set_27
    head()

def s7_36():
    global cur_s7
    global head
    global tail_set
    global o_36
    global o_37
    global w_37
    global o_35
    global w_35
    global o_44
    global w_44
    global o_28
    global w_28
    if b_36:
        return
    o_36 = False
    if o_37:
        if b_37:
            move(East)
            cur_s7 = s7_37
            return
        o_37 = False
        w_37 = mv_E
        head = ex_37
        tail_set = set_37
    else:
        tail_set = set_head
    if o_35:
        if b_35:
            move(West)
            cur_s7 = s7_35
            return
        o_35 = False
        w_35 = mv_W
        tail_set(ex_35)
        tail_set = set_35
    if o_44:
        if b_44:
            move(North)
            cur_s7 = s7_44
            return
        o_44 = False
        w_44 = mv_N
        tail_set(ex_44)
        tail_set = set_44
    if o_28:
        if b_28:
            move(South)
            cur_s7 = s7_28
            return
        o_28 = False
        w_28 = mv_S
        tail_set(ex_28)
        tail_set = set_28
    head()

def s7_37():
    global cur_s7
    global head
    global tail_set
    global o_37
    global o_38
    global w_38
    global o_36
    global w_36
    global o_45
    global w_45
    global o_29
    global w_29
    if b_37:
        return
    o_37 = False
    if o_38:
        if b_38:
            move(East)
            cur_s7 = s7_38
            return
        o_38 = False
        w_38 = mv_E
        head = ex_38
        tail_set = set_38
    else:
        tail_set = set_head
    if o_36:
        if b_36:
            move(West)
            cur_s7 = s7_36
            return
        o_36 = False
        w_36 = mv_W
        tail_set(ex_36)
        tail_set = set_36
    if o_45:
        if b_45:
            move(North)
            cur_s7 = s7_45
            return
        o_45 = False
        w_45 = mv_N
        tail_set(ex_45)
        tail_set = set_45
    if o_29:
        if b_29:
            move(South)
            cur_s7 = s7_29
            return
        o_29 = False
        w_29 = mv_S
        tail_set(ex_29)
        tail_set = set_29
    head()

def s7_38():
    global cur_s7
    global head
    global tail_set
    global o_38
    global o_39
    global w_39
    global o_37
    global w_37
    global o_46
    global w_46
    global o_30
    global w_30
    if b_38:
        return
    o_38 = False
    if o_39:
        if b_39:
            move(East)
            cur_s7 = s7_39
            return
        o_39 = False
        w_39 = mv_E
        head = ex_39
        tail_set = set_39
    else:
        tail_set = set_head
    if o_37:
        if b_37:
            move(West)
            cur_s7 = s7_37
            return
        o_37 = False
        w_37 = mv_W
        tail_set(ex_37)
        tail_set = set_37
    if o_46:
        if b_46:
            move(North)
            cur_s7 = s7_46
            return
        o_46 = False
        w_46 = mv_N
        tail_set(ex_46)
        tail_set = set_46
    if o_30:
        if b_30:
            move(South)
            cur_s7 = s7_30
            return
        o_30 = False
        w_30 = mv_S
        tail_set(ex_30)
        tail_set = set_30
    head()

def s7_39():
    global cur_s7
    global head
    global tail_set
    global o_39
    global o_32
    global w_32
    global o_38
    global w_38
    global o_47
    global w_47
    global o_31
    global w_31
    if b_39:
        return
    o_39 = False
    if o_32:
        if b_32:
            move(East)
            cur_s7 = s7_32
            return
        o_32 = False
        w_32 = mv_E
        head = ex_32
        tail_set = set_32
    else:
        tail_set = set_head
    if o_38:
        if b_38:
            move(West)
            cur_s7 = s7_38
            return
        o_38 = False
        w_38 = mv_W
        tail_set(ex_38)
        tail_set = set_38
    if o_47:
        if b_47:
            move(North)
            cur_s7 = s7_47
            return
        o_47 = False
        w_47 = mv_N
        tail_set(ex_47)
        tail_set = set_47
    if o_31:
        if b_31:
            move(South)
            cur_s7 = s7_31
            return
        o_31 = False
        w_31 = mv_S
        tail_set(ex_31)
        tail_set = set_31
    head()

def s7_40():
    global cur_s7
    global head
    global tail_set
    global o_40
    global o_41
    global w_41
    global o_47
    global w_47
    global o_48
    global w_48
    global o_32
    global w_32
    if b_40:
        return
    o_40 = False
    if o_41:
        if b_41:
            move(East)
            cur_s7 = s7_41
            return
        o_41 = False
        w_41 = mv_E
        head = ex_41
        tail_set = set_41
    else:
        tail_set = set_head
    if o_47:
        if b_47:
            move(West)
            cur_s7 = s7_47
            return
        o_47 = False
        w_47 = mv_W
        tail_set(ex_47)
        tail_set = set_47
    if o_48:
        if b_48:
            move(North)
            cur_s7 = s7_48
            return
        o_48 = False
        w_48 = mv_N
        tail_set(ex_48)
        tail_set = set_48
    if o_32:
        if b_32:
            move(South)
            cur_s7 = s7_32
            return
        o_32 = False
        w_32 = mv_S
        tail_set(ex_32)
        tail_set = set_32
    head()

def s7_41():
    global cur_s7
    global head
    global tail_set
    global o_41
    global o_42
    global w_42
    global o_40
    global w_40
    global o_49
    global w_49
    global o_33
    global w_33
    if b_41:
        return
    o_41 = False
    if o_42:
        if b_42:
            move(East)
            cur_s7 = s7_42
            return
        o_42 = False
        w_42 = mv_E
        head = ex_42
        tail_set = set_42
    else:
        tail_set = set_head
    if o_40:
        if b_40:
            move(West)
            cur_s7 = s7_40
            return
        o_40 = False
        w_40 = mv_W
        tail_set(ex_40)
        tail_set = set_40
    if o_49:
        if b_49:
            move(North)
            cur_s7 = s7_49
            return
        o_49 = False
        w_49 = mv_N
        tail_set(ex_49)
        tail_set = set_49
    if o_33:
        if b_33:
            move(South)
            cur_s7 = s7_33
            return
        o_33 = False
        w_33 = mv_S
        tail_set(ex_33)
        tail_set = set_33
    head()

def s7_42():
    global cur_s7
    global head
    global tail_set
    global o_42
    global o_43
    global w_43
    global o_41
    global w_41
    global o_50
    global w_50
    global o_34
    global w_34
    if b_42:
        return
    o_42 = False
    if o_43:
        if b_43:
            move(East)
            cur_s7 = s7_43
            return
        o_43 = False
        w_43 = mv_E
        head = ex_43
        tail_set = set_43
    else:
        tail_set = set_head
    if o_41:
        if b_41:
            move(West)
            cur_s7 = s7_41
            return
        o_41 = False
        w_41 = mv_W
        tail_set(ex_41)
        tail_set = set_41
    if o_50:
        if b_50:
            move(North)
            cur_s7 = s7_50
            return
        o_50 = False
        w_50 = mv_N
        tail_set(ex_50)
        tail_set = set_50
    if o_34:
        if b_34:
            move(South)
            cur_s7 = s7_34
            return
        o_34 = False
        w_34 = mv_S
        tail_set(ex_34)
        tail_set = set_34
    head()

def s7_43():
    global cur_s7
    global head
    global tail_set
    global o_43
    global o_44
    global w_44
    global o_42
    global w_42
    global o_51
    global w_51
    global o_35
    global w_35
    if b_43:
        return
    o_43 = False
    if o_44:
        if b_44:
            move(East)
            cur_s7 = s7_44
            return
        o_44 = False
        w_44 = mv_E
        head = ex_44
        tail_set = set_44
    else:
        tail_set = set_head
    if o_42:
        if b_42:
            move(West)
            cur_s7 = s7_42
            return
        o_42 = False
        w_42 = mv_W
        tail_set(ex_42)
        tail_set = set_42
    if o_51:
        if b_51:
            move(North)
            cur_s7 = s7_51
            return
        o_51 = False
        w_51 = mv_N
        tail_set(ex_51)
        tail_set = set_51
    if o_35:
        if b_35:
            move(South)
            cur_s7 = s7_35
            return
        o_35 = False
        w_35 = mv_S
        tail_set(ex_35)
        tail_set = set_35
    head()

def s7_44():
    global cur_s7
    global head
    global tail_set
    global o_44
    global o_45
    global w_45
    global o_43
    global w_43
    global o_52
    global w_52
    global o_36
    global w_36
    if b_44:
        return
    o_44 = False
    if o_45:
        if b_45:
            move(East)
            cur_s7 = s7_45
            return
        o_45 = False
        w_45 = mv_E
        head = ex_45
        tail_set = set_45
    else:
        tail_set = set_head
    if o_43:
        if b_43:
            move(West)
            cur_s7 = s7_43
            return
        o_43 = False
        w_43 = mv_W
        tail_set(ex_43)
        tail_set = set_43
    if o_52:
        if b_52:
            move(North)
            cur_s7 = s7_52
            return
        o_52 = False
        w_52 = mv_N
        tail_set(ex_52)
        tail_set = set_52
    if o_36:
        if b_36:
            move(South)
            cur_s7 = s7_36
            return
        o_36 = False
        w_36 = mv_S
        tail_set(ex_36)
        tail_set = set_36
    head()

def s7_45():
    global cur_s7
    global head
    global tail_set
    global o_45
    global o_46
    global w_46
    global o_44
    global w_44
    global o_53
    global w_53
    global o_37
    global w_37
    if b_45:
        return
    o_45 = False
    if o_46:
        if b_46:
            move(East)
            cur_s7 = s7_46
            return
        o_46 = False
        w_46 = mv_E
        head = ex_46
        tail_set = set_46
    else:
        tail_set = set_head
    if o_44:
        if b_44:
            move(West)
            cur_s7 = s7_44
            return
        o_44 = False
        w_44 = mv_W
        tail_set(ex_44)
        tail_set = set_44
    if o_53:
        if b_53:
            move(North)
            cur_s7 = s7_53
            return
        o_53 = False
        w_53 = mv_N
        tail_set(ex_53)
        tail_set = set_53
    if o_37:
        if b_37:
            move(South)
            cur_s7 = s7_37
            return
        o_37 = False
        w_37 = mv_S
        tail_set(ex_37)
        tail_set = set_37
    head()

def s7_46():
    global cur_s7
    global head
    global tail_set
    global o_46
    global o_47
    global w_47
    global o_45
    global w_45
    global o_54
    global w_54
    global o_38
    global w_38
    if b_46:
        return
    o_46 = False
    if o_47:
        if b_47:
            move(East)
            cur_s7 = s7_47
            return
        o_47 = False
        w_47 = mv_E
        head = ex_47
        tail_set = set_47
    else:
        tail_set = set_head
    if o_45:
        if b_45:
            move(West)
            cur_s7 = s7_45
            return
        o_45 = False
        w_45 = mv_W
        tail_set(ex_45)
        tail_set = set_45
    if o_54:
        if b_54:
            move(North)
            cur_s7 = s7_54
            return
        o_54 = False
        w_54 = mv_N
        tail_set(ex_54)
        tail_set = set_54
    if o_38:
        if b_38:
            move(South)
            cur_s7 = s7_38
            return
        o_38 = False
        w_38 = mv_S
        tail_set(ex_38)
        tail_set = set_38
    head()

def s7_47():
    global cur_s7
    global head
    global tail_set
    global o_47
    global o_40
    global w_40
    global o_46
    global w_46
    global o_55
    global w_55
    global o_39
    global w_39
    if b_47:
        return
    o_47 = False
    if o_40:
        if b_40:
            move(East)
            cur_s7 = s7_40
            return
        o_40 = False
        w_40 = mv_E
        head = ex_40
        tail_set = set_40
    else:
        tail_set = set_head
    if o_46:
        if b_46:
            move(West)
            cur_s7 = s7_46
            return
        o_46 = False
        w_46 = mv_W
        tail_set(ex_46)
        tail_set = set_46
    if o_55:
        if b_55:
            move(North)
            cur_s7 = s7_55
            return
        o_55 = False
        w_55 = mv_N
        tail_set(ex_55)
        tail_set = set_55
    if o_39:
        if b_39:
            move(South)
            cur_s7 = s7_39
            return
        o_39 = False
        w_39 = mv_S
        tail_set(ex_39)
        tail_set = set_39
    head()

def s7_48():
    global cur_s7
    global head
    global tail_set
    global o_48
    global o_49
    global w_49
    global o_55
    global w_55
    global o_56
    global w_56
    global o_40
    global w_40
    if b_48:
        return
    o_48 = False
    if o_49:
        if b_49:
            move(East)
            cur_s7 = s7_49
            return
        o_49 = False
        w_49 = mv_E
        head = ex_49
        tail_set = set_49
    else:
        tail_set = set_head
    if o_55:
        if b_55:
            move(West)
            cur_s7 = s7_55
            return
        o_55 = False
        w_55 = mv_W
        tail_set(ex_55)
        tail_set = set_55
    if o_56:
        if b_56:
            move(North)
            cur_s7 = s7_56
            return
        o_56 = False
        w_56 = mv_N
        tail_set(ex_56)
        tail_set = set_56
    if o_40:
        if b_40:
            move(South)
            cur_s7 = s7_40
            return
        o_40 = False
        w_40 = mv_S
        tail_set(ex_40)
        tail_set = set_40
    head()

def s7_49():
    global cur_s7
    global head
    global tail_set
    global o_49
    global o_50
    global w_50
    global o_48
    global w_48
    global o_57
    global w_57
    global o_41
    global w_41
    if b_49:
        return
    o_49 = False
    if o_50:
        if b_50:
            move(East)
            cur_s7 = s7_50
            return
        o_50 = False
        w_50 = mv_E
        head = ex_50
        tail_set = set_50
    else:
        tail_set = set_head
    if o_48:
        if b_48:
            move(West)
            cur_s7 = s7_48
            return
        o_48 = False
        w_48 = mv_W
        tail_set(ex_48)
        tail_set = set_48
    if o_57:
        if b_57:
            move(North)
            cur_s7 = s7_57
            return
        o_57 = False
        w_57 = mv_N
        tail_set(ex_57)
        tail_set = set_57
    if o_41:
        if b_41:
            move(South)
            cur_s7 = s7_41
            return
        o_41 = False
        w_41 = mv_S
        tail_set(ex_41)
        tail_set = set_41
    head()

def s7_50():
    global cur_s7
    global head
    global tail_set
    global o_50
    global o_51
    global w_51
    global o_49
    global w_49
    global o_58
    global w_58
    global o_42
    global w_42
    if b_50:
        return
    o_50 = False
    if o_51:
        if b_51:
            move(East)
            cur_s7 = s7_51
            return
        o_51 = False
        w_51 = mv_E
        head = ex_51
        tail_set = set_51
    else:
        tail_set = set_head
    if o_49:
        if b_49:
            move(West)
            cur_s7 = s7_49
            return
        o_49 = False
        w_49 = mv_W
        tail_set(ex_49)
        tail_set = set_49
    if o_58:
        if b_58:
            move(North)
            cur_s7 = s7_58
            return
        o_58 = False
        w_58 = mv_N
        tail_set(ex_58)
        tail_set = set_58
    if o_42:
        if b_42:
            move(South)
            cur_s7 = s7_42
            return
        o_42 = False
        w_42 = mv_S
        tail_set(ex_42)
        tail_set = set_42
    head()

def s7_51():
    global cur_s7
    global head
    global tail_set
    global o_51
    global o_52
    global w_52
    global o_50
    global w_50
    global o_59
    global w_59
    global o_43
    global w_43
    if b_51:
        return
    o_51 = False
    if o_52:
        if b_52:
            move(East)
            cur_s7 = s7_52
            return
        o_52 = False
        w_52 = mv_E
        head = ex_52
        tail_set = set_52
    else:
        tail_set = set_head
    if o_50:
        if b_50:
            move(West)
            cur_s7 = s7_50
            return
        o_50 = False
        w_50 = mv_W
        tail_set(ex_50)
        tail_set = set_50
    if o_59:
        if b_59:
            move(North)
            cur_s7 = s7_59
            return
        o_59 = False
        w_59 = mv_N
        tail_set(ex_59)
        tail_set = set_59
    if o_43:
        if b_43:
            move(South)
            cur_s7 = s7_43
            return
        o_43 = False
        w_43 = mv_S
        tail_set(ex_43)
        tail_set = set_43
    head()

def s7_52():
    global cur_s7
    global head
    global tail_set
    global o_52
    global o_53
    global w_53
    global o_51
    global w_51
    global o_60
    global w_60
    global o_44
    global w_44
    if b_52:
        return
    o_52 = False
    if o_53:
        if b_53:
            move(East)
            cur_s7 = s7_53
            return
        o_53 = False
        w_53 = mv_E
        head = ex_53
        tail_set = set_53
    else:
        tail_set = set_head
    if o_51:
        if b_51:
            move(West)
            cur_s7 = s7_51
            return
        o_51 = False
        w_51 = mv_W
        tail_set(ex_51)
        tail_set = set_51
    if o_60:
        if b_60:
            move(North)
            cur_s7 = s7_60
            return
        o_60 = False
        w_60 = mv_N
        tail_set(ex_60)
        tail_set = set_60
    if o_44:
        if b_44:
            move(South)
            cur_s7 = s7_44
            return
        o_44 = False
        w_44 = mv_S
        tail_set(ex_44)
        tail_set = set_44
    head()

def s7_53():
    global cur_s7
    global head
    global tail_set
    global o_53
    global o_54
    global w_54
    global o_52
    global w_52
    global o_61
    global w_61
    global o_45
    global w_45
    if b_53:
        return
    o_53 = False
    if o_54:
        if b_54:
            move(East)
            cur_s7 = s7_54
            return
        o_54 = False
        w_54 = mv_E
        head = ex_54
        tail_set = set_54
    else:
        tail_set = set_head
    if o_52:
        if b_52:
            move(West)
            cur_s7 = s7_52
            return
        o_52 = False
        w_52 = mv_W
        tail_set(ex_52)
        tail_set = set_52
    if o_61:
        if b_61:
            move(North)
            cur_s7 = s7_61
            return
        o_61 = False
        w_61 = mv_N
        tail_set(ex_61)
        tail_set = set_61
    if o_45:
        if b_45:
            move(South)
            cur_s7 = s7_45
            return
        o_45 = False
        w_45 = mv_S
        tail_set(ex_45)
        tail_set = set_45
    head()

def s7_54():
    global cur_s7
    global head
    global tail_set
    global o_54
    global o_55
    global w_55
    global o_53
    global w_53
    global o_62
    global w_62
    global o_46
    global w_46
    if b_54:
        return
    o_54 = False
    if o_55:
        if b_55:
            move(East)
            cur_s7 = s7_55
            return
        o_55 = False
        w_55 = mv_E
        head = ex_55
        tail_set = set_55
    else:
        tail_set = set_head
    if o_53:
        if b_53:
            move(West)
            cur_s7 = s7_53
            return
        o_53 = False
        w_53 = mv_W
        tail_set(ex_53)
        tail_set = set_53
    if o_62:
        if b_62:
            move(North)
            cur_s7 = s7_62
            return
        o_62 = False
        w_62 = mv_N
        tail_set(ex_62)
        tail_set = set_62
    if o_46:
        if b_46:
            move(South)
            cur_s7 = s7_46
            return
        o_46 = False
        w_46 = mv_S
        tail_set(ex_46)
        tail_set = set_46
    head()

def s7_55():
    global cur_s7
    global head
    global tail_set
    global o_55
    global o_48
    global w_48
    global o_54
    global w_54
    global o_63
    global w_63
    global o_47
    global w_47
    if b_55:
        return
    o_55 = False
    if o_48:
        if b_48:
            move(East)
            cur_s7 = s7_48
            return
        o_48 = False
        w_48 = mv_E
        head = ex_48
        tail_set = set_48
    else:
        tail_set = set_head
    if o_54:
        if b_54:
            move(West)
            cur_s7 = s7_54
            return
        o_54 = False
        w_54 = mv_W
        tail_set(ex_54)
        tail_set = set_54
    if o_63:
        if b_63:
            move(North)
            cur_s7 = s7_63
            return
        o_63 = False
        w_63 = mv_N
        tail_set(ex_63)
        tail_set = set_63
    if o_47:
        if b_47:
            move(South)
            cur_s7 = s7_47
            return
        o_47 = False
        w_47 = mv_S
        tail_set(ex_47)
        tail_set = set_47
    head()

def s7_56():
    global cur_s7
    global head
    global tail_set
    global o_56
    global o_57
    global w_57
    global o_63
    global w_63
    global o_0
    global w_0
    global o_48
    global w_48
    if b_56:
        return
    o_56 = False
    if o_57:
        if b_57:
            move(East)
            cur_s7 = s7_57
            return
        o_57 = False
        w_57 = mv_E
        head = ex_57
        tail_set = set_57
    else:
        tail_set = set_head
    if o_63:
        if b_63:
            move(West)
            cur_s7 = s7_63
            return
        o_63 = False
        w_63 = mv_W
        tail_set(ex_63)
        tail_set = set_63
    if o_0:
        if b_0:
            move(North)
            cur_s7 = s7_0
            return
        o_0 = False
        w_0 = mv_N
        tail_set(ex_0)
        tail_set = set_0
    if o_48:
        if b_48:
            move(South)
            cur_s7 = s7_48
            return
        o_48 = False
        w_48 = mv_S
        tail_set(ex_48)
        tail_set = set_48
    head()

def s7_57():
    global cur_s7
    global head
    global tail_set
    global o_57
    global o_58
    global w_58
    global o_56
    global w_56
    global o_1
    global w_1
    global o_49
    global w_49
    if b_57:
        return
    o_57 = False
    if o_58:
        if b_58:
            move(East)
            cur_s7 = s7_58
            return
        o_58 = False
        w_58 = mv_E
        head = ex_58
        tail_set = set_58
    else:
        tail_set = set_head
    if o_56:
        if b_56:
            move(West)
            cur_s7 = s7_56
            return
        o_56 = False
        w_56 = mv_W
        tail_set(ex_56)
        tail_set = set_56
    if o_1:
        if b_1:
            move(North)
            cur_s7 = s7_1
            return
        o_1 = False
        w_1 = mv_N
        tail_set(ex_1)
        tail_set = set_1
    if o_49:
        if b_49:
            move(South)
            cur_s7 = s7_49
            return
        o_49 = False
        w_49 = mv_S
        tail_set(ex_49)
        tail_set = set_49
    head()

def s7_58():
    global cur_s7
    global head
    global tail_set
    global o_58
    global o_59
    global w_59
    global o_57
    global w_57
    global o_2
    global w_2
    global o_50
    global w_50
    if b_58:
        return
    o_58 = False
    if o_59:
        if b_59:
            move(East)
            cur_s7 = s7_59
            return
        o_59 = False
        w_59 = mv_E
        head = ex_59
        tail_set = set_59
    else:
        tail_set = set_head
    if o_57:
        if b_57:
            move(West)
            cur_s7 = s7_57
            return
        o_57 = False
        w_57 = mv_W
        tail_set(ex_57)
        tail_set = set_57
    if o_2:
        if b_2:
            move(North)
            cur_s7 = s7_2
            return
        o_2 = False
        w_2 = mv_N
        tail_set(ex_2)
        tail_set = set_2
    if o_50:
        if b_50:
            move(South)
            cur_s7 = s7_50
            return
        o_50 = False
        w_50 = mv_S
        tail_set(ex_50)
        tail_set = set_50
    head()

def s7_59():
    global cur_s7
    global head
    global tail_set
    global o_59
    global o_60
    global w_60
    global o_58
    global w_58
    global o_3
    global w_3
    global o_51
    global w_51
    if b_59:
        return
    o_59 = False
    if o_60:
        if b_60:
            move(East)
            cur_s7 = s7_60
            return
        o_60 = False
        w_60 = mv_E
        head = ex_60
        tail_set = set_60
    else:
        tail_set = set_head
    if o_58:
        if b_58:
            move(West)
            cur_s7 = s7_58
            return
        o_58 = False
        w_58 = mv_W
        tail_set(ex_58)
        tail_set = set_58
    if o_3:
        if b_3:
            move(North)
            cur_s7 = s7_3
            return
        o_3 = False
        w_3 = mv_N
        tail_set(ex_3)
        tail_set = set_3
    if o_51:
        if b_51:
            move(South)
            cur_s7 = s7_51
            return
        o_51 = False
        w_51 = mv_S
        tail_set(ex_51)
        tail_set = set_51
    head()

def s7_60():
    global cur_s7
    global head
    global tail_set
    global o_60
    global o_61
    global w_61
    global o_59
    global w_59
    global o_4
    global w_4
    global o_52
    global w_52
    if b_60:
        return
    o_60 = False
    if o_61:
        if b_61:
            move(East)
            cur_s7 = s7_61
            return
        o_61 = False
        w_61 = mv_E
        head = ex_61
        tail_set = set_61
    else:
        tail_set = set_head
    if o_59:
        if b_59:
            move(West)
            cur_s7 = s7_59
            return
        o_59 = False
        w_59 = mv_W
        tail_set(ex_59)
        tail_set = set_59
    if o_4:
        if b_4:
            move(North)
            cur_s7 = s7_4
            return
        o_4 = False
        w_4 = mv_N
        tail_set(ex_4)
        tail_set = set_4
    if o_52:
        if b_52:
            move(South)
            cur_s7 = s7_52
            return
        o_52 = False
        w_52 = mv_S
        tail_set(ex_52)
        tail_set = set_52
    head()

def s7_61():
    global cur_s7
    global head
    global tail_set
    global o_61
    global o_62
    global w_62
    global o_60
    global w_60
    global o_5
    global w_5
    global o_53
    global w_53
    if b_61:
        return
    o_61 = False
    if o_62:
        if b_62:
            move(East)
            cur_s7 = s7_62
            return
        o_62 = False
        w_62 = mv_E
        head = ex_62
        tail_set = set_62
    else:
        tail_set = set_head
    if o_60:
        if b_60:
            move(West)
            cur_s7 = s7_60
            return
        o_60 = False
        w_60 = mv_W
        tail_set(ex_60)
        tail_set = set_60
    if o_5:
        if b_5:
            move(North)
            cur_s7 = s7_5
            return
        o_5 = False
        w_5 = mv_N
        tail_set(ex_5)
        tail_set = set_5
    if o_53:
        if b_53:
            move(South)
            cur_s7 = s7_53
            return
        o_53 = False
        w_53 = mv_S
        tail_set(ex_53)
        tail_set = set_53
    head()

def s7_62():
    global cur_s7
    global head
    global tail_set
    global o_62
    global o_63
    global w_63
    global o_61
    global w_61
    global o_6
    global w_6
    global o_54
    global w_54
    if b_62:
        return
    o_62 = False
    if o_63:
        if b_63:
            move(East)
            cur_s7 = s7_63
            return
        o_63 = False
        w_63 = mv_E
        head = ex_63
        tail_set = set_63
    else:
        tail_set = set_head
    if o_61:
        if b_61:
            move(West)
            cur_s7 = s7_61
            return
        o_61 = False
        w_61 = mv_W
        tail_set(ex_61)
        tail_set = set_61
    if o_6:
        if b_6:
            move(North)
            cur_s7 = s7_6
            return
        o_6 = False
        w_6 = mv_N
        tail_set(ex_6)
        tail_set = set_6
    if o_54:
        if b_54:
            move(South)
            cur_s7 = s7_54
            return
        o_54 = False
        w_54 = mv_S
        tail_set(ex_54)
        tail_set = set_54
    head()

def s7_63():
    global cur_s7
    global head
    global tail_set
    global o_63
    global o_56
    global w_56
    global o_62
    global w_62
    global o_7
    global w_7
    global o_55
    global w_55
    if b_63:
        return
    o_63 = False
    if o_56:
        if b_56:
            move(East)
            cur_s7 = s7_56
            return
        o_56 = False
        w_56 = mv_E
        head = ex_56
        tail_set = set_56
    else:
        tail_set = set_head
    if o_62:
        if b_62:
            move(West)
            cur_s7 = s7_62
            return
        o_62 = False
        w_62 = mv_W
        tail_set(ex_62)
        tail_set = set_62
    if o_7:
        if b_7:
            move(North)
            cur_s7 = s7_7
            return
        o_7 = False
        w_7 = mv_N
        tail_set(ex_7)
        tail_set = set_7
    if o_55:
        if b_55:
            move(South)
            cur_s7 = s7_55
            return
        o_55 = False
        w_55 = mv_S
        tail_set(ex_55)
        tail_set = set_55
    head()

def fw_2_2():
    if -get_pos_z() > 2:
        move(West)
        dig()
        move(South)
    else:
        move(West)
        move(South)

def fw_3_2():
    move(South)

def fw_4_2():
    if -get_pos_z() > 2:
        move(East)
        dig()
        move(South)
    else:
        move(East)
        move(South)

def fw_5_2():
    if -get_pos_z() > 3:
        move(East)
        dig()
        move(East)
        dig()
        move(South)
    else:
        move(East)
        move(East)
        move(South)

def fw_2_3():
    move(West)

def fw_3_3():
    return

def fw_4_3():
    move(East)

def fw_5_3():
    if -get_pos_z() > 2:
        move(East)
        dig()
        move(East)
    else:
        move(East)
        move(East)

def fw_2_4():
    if -get_pos_z() > 2:
        move(West)
        dig()
        move(North)
    else:
        move(West)
        move(North)

def fw_3_4():
    move(North)

def fw_4_4():
    if -get_pos_z() > 2:
        move(East)
        dig()
        move(North)
    else:
        move(East)
        move(North)

def fw_5_4():
    if -get_pos_z() > 3:
        move(East)
        dig()
        move(East)
        dig()
        move(North)
    else:
        move(East)
        move(East)
        move(North)

def fw_2_5():
    if -get_pos_z() > 3:
        move(West)
        dig()
        move(North)
        dig()
        move(North)
    else:
        move(West)
        move(North)
        move(North)

def fw_3_5():
    if -get_pos_z() > 2:
        move(North)
        dig()
        move(North)
    else:
        move(North)
        move(North)

def fw_4_5():
    if -get_pos_z() > 3:
        move(East)
        dig()
        move(North)
        dig()
        move(North)
    else:
        move(East)
        move(North)
        move(North)

def fw_5_5():
    if -get_pos_z() > 4:
        move(East)
        dig()
        move(East)
        dig()
        move(North)
        dig()
        move(North)
    else:
        move(East)
        move(East)
        move(North)
        move(North)

fresh_info = {
    (2, 2): (T_18, s6_18, s7_18, fw_2_2),
    (3, 2): (T_19, s6_19, s7_19, fw_3_2),
    (4, 2): (T_20, s6_20, s7_20, fw_4_2),
    (5, 2): (T_21, s6_21, s7_21, fw_5_2),
    (2, 3): (T_26, s6_26, s7_26, fw_2_3),
    (3, 3): (T_27, s6_27, s7_27, fw_3_3),
    (4, 3): (T_28, s6_28, s7_28, fw_4_3),
    (5, 3): (T_29, s6_29, s7_29, fw_5_3),
    (2, 4): (T_34, s6_34, s7_34, fw_2_4),
    (3, 4): (T_35, s6_35, s7_35, fw_3_4),
    (4, 4): (T_36, s6_36, s7_36, fw_4_4),
    (5, 4): (T_37, s6_37, s7_37, fw_5_4),
    (2, 5): (T_42, s6_42, s7_42, fw_2_5),
    (3, 5): (T_43, s6_43, s7_43, fw_3_5),
    (4, 5): (T_44, s6_44, s7_44, fw_4_5),
    (5, 5): (T_45, s6_45, s7_45, fw_5_5)
}


if __name__ == "__main__":
    lb_treasure_map()
