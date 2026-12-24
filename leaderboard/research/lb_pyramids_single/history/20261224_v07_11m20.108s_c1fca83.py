from __builtins__ import *
# v1_all: Chained Rock Reroll + Corner-Cut Center Deduction + Free (1,2)/(3,2) Center Peek + Bitmask MDP Stage 2/3 + VM Micro-Trimming


def lb_pyramids_single():
    set_world_size(5)
    Dirt = Grounds.Dirt
    Rock = Grounds.Rock
    Sand = Grounds.Sand
    Limestone = Grounds.Limestone
    Sunflower = Entities.Sunflower
    Power = Items.Power
    E = East
    W = West
    N = North
    S = South

    BIT_VAL = (1, 2, 4, 8, 16, 32, 64, 128)
    PEEK_DIR = (None, N, None, W, None, S, None, E)
    RIGHT_ONLY = {0, 4, 8, 12, 16, 20, 24, 28}
    ADJ_MAT = (
        (0,1,0,0,0,0,0,1),
        (1,0,1,1,0,0,0,1),
        (0,1,0,1,0,0,0,0),
        (0,1,1,0,1,1,0,0),
        (0,0,0,1,0,1,0,0),
        (0,0,0,1,1,0,1,1),
        (0,0,0,0,0,1,0,1),
        (1,1,0,0,0,1,1,0),
    )
    DIST = (
        (0,1,2,3,4,3,2,1,2),
        (1,0,1,2,3,2,3,2,1),
        (2,1,0,1,2,3,4,3,2),
        (3,2,1,0,1,2,3,2,1),
        (4,3,2,1,0,1,2,3,2),
        (3,2,3,2,1,0,1,2,1),
        (2,3,4,3,2,1,0,1,2),
        (1,2,3,2,3,2,1,0,1),
        (2,1,2,1,2,1,2,1,0),
        (2,3,3,2,3,3,2,1,2),
        (1,2,2,3,4,4,3,2,3),
    )
    MOVES = (
        ((),(E,),(E,E),(E,E,N),(E,E,N,N),(E,N,N),(N,N),(N,),(E,N)),
        ((W,),(),(E,),(E,N),(E,N,N),(N,N),(W,N,N),(W,N),(N,)),
        ((W,W),(W,),(),(N,),(N,N),(W,N,N),(W,W,N,N),(W,W,N),(W,N)),
        ((W,W,S),(W,S),(S,),(),(N,),(W,N),(W,W,N),(W,W),(W,)),
        ((W,W,S,S),(W,S,S),(S,S),(S,),(),(W,),(W,W),(W,W,S),(W,S)),
        ((W,S,S),(S,S),(E,S,S),(E,S),(E,),(),(W,),(W,S),(S,)),
        ((S,S),(E,S,S),(E,E,S,S),(E,E,S),(E,E),(E,),(),(S,),(E,S)),
        ((S,),(E,S),(E,E,S),(E,E),(E,E,N),(E,N),(N,),(),(E,)),
        ((W,S),(S,),(E,S),(E,),(E,N),(N,),(W,N),(W,),()),
        ((E,S),(E,E,S),(W,W,S),(W,W),(W,W,N),(E,E,N),(E,N),(E,),(E,E)),
        ((E,),(E,E),(W,W),(W,W,N),(W,W,N,N),(E,E,N,N),(E,N,N),(E,N),(E,E,N)),
    )
    POP = (
        0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4,1,2,2,3,2,3,3,4,2,3,3,4,3,4,4,5,
        1,2,2,3,2,3,3,4,2,3,3,4,3,4,4,5,2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,
        1,2,2,3,2,3,3,4,2,3,3,4,3,4,4,5,2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,
        2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,3,4,4,5,4,5,5,6,4,5,5,6,5,6,6,7,
        1,2,2,3,2,3,3,4,2,3,3,4,3,4,4,5,2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,
        2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,3,4,4,5,4,5,5,6,4,5,5,6,5,6,6,7,
        2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,3,4,4,5,4,5,5,6,4,5,5,6,5,6,6,7,
        3,4,4,5,4,5,5,6,4,5,5,6,5,6,6,7,4,5,5,6,5,6,6,7,5,6,6,7,6,7,7,8,
    )
    FIRST = (
        0,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        6,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        7,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        6,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
    )
    BITS = (
        (),(0,),(1,),(0,1),(2,),(0,2),(1,2),(0,1,2),(3,),(0,3),(1,3),(0,1,3),(2,3),(0,2,3),(1,2,3),(0,1,2,3),
        (4,),(0,4),(1,4),(0,1,4),(2,4),(0,2,4),(1,2,4),(0,1,2,4),(3,4),(0,3,4),(1,3,4),(0,1,3,4),(2,3,4),(0,2,3,4),(1,2,3,4),(0,1,2,3,4),
        (5,),(0,5),(1,5),(0,1,5),(2,5),(0,2,5),(1,2,5),(0,1,2,5),(3,5),(0,3,5),(1,3,5),(0,1,3,5),(2,3,5),(0,2,3,5),(1,2,3,5),(0,1,2,3,5),
        (4,5),(0,4,5),(1,4,5),(0,1,4,5),(2,4,5),(0,2,4,5),(1,2,4,5),(0,1,2,4,5),(3,4,5),(0,3,4,5),(1,3,4,5),(0,1,3,4,5),(2,3,4,5),(0,2,3,4,5),(1,2,3,4,5),(0,1,2,3,4,5),
        (6,),(0,6),(1,6),(0,1,6),(2,6),(0,2,6),(1,2,6),(0,1,2,6),(3,6),(0,3,6),(1,3,6),(0,1,3,6),(2,3,6),(0,2,3,6),(1,2,3,6),(0,1,2,3,6),
        (4,6),(0,4,6),(1,4,6),(0,1,4,6),(2,4,6),(0,2,4,6),(1,2,4,6),(0,1,2,4,6),(3,4,6),(0,3,4,6),(1,3,4,6),(0,1,3,4,6),(2,3,4,6),(0,2,3,4,6),(1,2,3,4,6),(0,1,2,3,4,6),
        (5,6),(0,5,6),(1,5,6),(0,1,5,6),(2,5,6),(0,2,5,6),(1,2,5,6),(0,1,2,5,6),(3,5,6),(0,3,5,6),(1,3,5,6),(0,1,3,5,6),(2,3,5,6),(0,2,3,5,6),(1,2,3,5,6),(0,1,2,3,5,6),
        (4,5,6),(0,4,5,6),(1,4,5,6),(0,1,4,5,6),(2,4,5,6),(0,2,4,5,6),(1,2,4,5,6),(0,1,2,4,5,6),(3,4,5,6),(0,3,4,5,6),(1,3,4,5,6),(0,1,3,4,5,6),(2,3,4,5,6),(0,2,3,4,5,6),(1,2,3,4,5,6),(0,1,2,3,4,5,6),
        (7,),(0,7),(1,7),(0,1,7),(2,7),(0,2,7),(1,2,7),(0,1,2,7),(3,7),(0,3,7),(1,3,7),(0,1,3,7),(2,3,7),(0,2,3,7),(1,2,3,7),(0,1,2,3,7),
        (4,7),(0,4,7),(1,4,7),(0,1,4,7),(2,4,7),(0,2,4,7),(1,2,4,7),(0,1,2,4,7),(3,4,7),(0,3,4,7),(1,3,4,7),(0,1,3,4,7),(2,3,4,7),(0,2,3,4,7),(1,2,3,4,7),(0,1,2,3,4,7),
        (5,7),(0,5,7),(1,5,7),(0,1,5,7),(2,5,7),(0,2,5,7),(1,2,5,7),(0,1,2,5,7),(3,5,7),(0,3,5,7),(1,3,5,7),(0,1,3,5,7),(2,3,5,7),(0,2,3,5,7),(1,2,3,5,7),(0,1,2,3,5,7),
        (4,5,7),(0,4,5,7),(1,4,5,7),(0,1,4,5,7),(2,4,5,7),(0,2,4,5,7),(1,2,4,5,7),(0,1,2,4,5,7),(3,4,5,7),(0,3,4,5,7),(1,3,4,5,7),(0,1,3,4,5,7),(2,3,4,5,7),(0,2,3,4,5,7),(1,2,3,4,5,7),(0,1,2,3,4,5,7),
        (6,7),(0,6,7),(1,6,7),(0,1,6,7),(2,6,7),(0,2,6,7),(1,2,6,7),(0,1,2,6,7),(3,6,7),(0,3,6,7),(1,3,6,7),(0,1,3,6,7),(2,3,6,7),(0,2,3,6,7),(1,2,3,6,7),(0,1,2,3,6,7),
        (4,6,7),(0,4,6,7),(1,4,6,7),(0,1,4,6,7),(2,4,6,7),(0,2,4,6,7),(1,2,4,6,7),(0,1,2,4,6,7),(3,4,6,7),(0,3,4,6,7),(1,3,4,6,7),(0,1,3,4,6,7),(2,3,4,6,7),(0,2,3,4,6,7),(1,2,3,4,6,7),(0,1,2,3,4,6,7),
        (5,6,7),(0,5,6,7),(1,5,6,7),(0,1,5,6,7),(2,5,6,7),(0,2,5,6,7),(1,2,5,6,7),(0,1,2,5,6,7),(3,5,6,7),(0,3,5,6,7),(1,3,5,6,7),(0,1,3,5,6,7),(2,3,5,6,7),(0,2,3,5,6,7),(1,2,3,5,6,7),(0,1,2,3,5,6,7),
        (4,5,6,7),(0,4,5,6,7),(1,4,5,6,7),(0,1,4,5,6,7),(2,4,5,6,7),(0,2,4,5,6,7),(1,2,4,5,6,7),(0,1,2,4,5,6,7),(3,4,5,6,7),(0,3,4,5,6,7),(1,3,4,5,6,7),(0,1,3,4,5,6,7),(2,3,4,5,6,7),(0,2,3,4,5,6,7),(1,2,3,4,5,6,7),(0,1,2,3,4,5,6,7),
    )

    while num_items(Power) < 30000:
        # 5格零移动浅层重掷（链式比较省去 4 个 and 费用）
        clear()
        while get_ground_type() == get_ground_type(E) == get_ground_type(N) == get_ground_type(W) == get_ground_type(S) == Rock:
            clear()

        # (0,0) 挖至 -2；5格环面检测到 Dirt 已数学保证 floor == -3
        dig()
        dig()
        pe = False
        skip = False
        if get_ground_type() != Sand:
            dig()
            place(Sand)
            pe = True
            skip = True

        mid_m = 0
        n2_m = 0
        cen_state = 0
        done = False
        c1_fail = False
        c2_fail = False
        c3_fail = False

        # (1,0) 窥视 N=(1,1) [bit 0 = 1]
        move(E)
        if skip:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
            elif not get_pos_z(E):
                dig()
                place(Sand)
            else:
                skip = False
        else:
            dig()
            if get_ground_type() != Sand:
                dig()
                place(Sand)
                skip = True
        if get_ground_type(N) != Sand:
            mid_m += 1

        # (2,0) 窥视 N=(2,1) [bit 1 = 2]
        move(E)
        if skip:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
            elif not get_pos_z(E):
                dig()
                place(Sand)
            else:
                skip = False
        else:
            dig()
            if get_ground_type() != Sand:
                dig()
                place(Sand)
                skip = True
        if get_ground_type(N) != Sand:
            mid_m += 2

        # (3,0) 窥视 N=(3,1) [bit 2 = 4] -> 角点内联抄近路
        move(E)
        dug_m3 = False
        if not skip:
            dig()
        if get_ground_type() != Sand:
            dig()
            place(Sand)
            dug_m3 = True
        c1_mode = 0
        if get_ground_type(N) != Sand:
            if not dug_m3:
                dig()
                place(Sand)
                dug_m3 = True
            if get_ground_type(E) == Sand:
                move(N)
                dig()
                place(Sand)
                if get_ground_type(E) == Sand:
                    if get_ground_type(N) != Sand:
                        n2_m += 4
                        move(N)
                        dig()
                        place(Sand)
                        if get_ground_type(W) == Sand:
                            cen_state = 1
                            if get_ground_type(E) == Sand:
                                if get_ground_type(N) == Sand:
                                    place(Sand)
                                    if get_pos_z() != -1:
                                        n2_m += 8
                                else:
                                    n2_m += 8
                            else:
                                n2_m += 8
                        else:
                            cen_state = 2
                            n2_m += 8
                        skip = True
                        c1_mode = 2
                    else:
                        if get_ground_type(W) == Sand:
                            place(Sand)
                            if get_pos_z() == -1:
                                cen_state = 1
                            else:
                                n2_m += 4
                                c1_fail = True
                        else:
                            n2_m += 4
                        skip = True
                        c1_mode = 1
                else:
                    n2_m += 4
                    skip = True
                    c1_mode = 1
            else:
                mid_m += 4
                skip = True
        else:
            if dug_m3:
                skip = True
            elif skip:
                if not get_pos_z(E):
                    dig()
                    place(Sand)
                else:
                    skip = False

        # (4,0)
        if not c1_mode:
            move(E)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif not get_pos_z(N):
                    dig()
                    place(Sand)
                else:
                    skip = False
            else:
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                    skip = True

        # (4,1)
        if c1_mode != 2:
            if c1_mode:
                move(E)
            else:
                move(N)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif not get_pos_z(N):
                    dig()
                    place(Sand)
                else:
                    skip = False
            else:
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                    skip = True

        # (4,2) 窥视 W=(3,2) [bit 3 = 8] + c1_fail 反推中心状态
        if c1_mode == 2:
            move(E)
        else:
            move(N)
        if skip:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
            else:
                if c1_fail:
                    cen_state = 2
                if not get_pos_z(N):
                    dig()
                    place(Sand)
                else:
                    skip = False
        else:
            dig()
            if get_ground_type() != Sand:
                dig()
                place(Sand)
                skip = True
            elif c1_fail:
                cen_state = 2
        if c1_mode != 2:
            if get_ground_type(W) != Sand:
                mid_m += 8

        # (4,3) 窥视 W=(3,3) [bit 4 = 16] -> 角点内联抄近路
        move(N)
        dug_m3 = False
        if not skip:
            dig()
        if get_ground_type() != Sand:
            dig()
            place(Sand)
            dug_m3 = True
        c2_mode = 0
        if get_ground_type(W) != Sand:
            if not dug_m3:
                dig()
                place(Sand)
                dug_m3 = True
            if get_ground_type(N) == Sand:
                move(W)
                dig()
                place(Sand)
                if get_ground_type(N) == Sand:
                    if get_ground_type(W) != Sand:
                        n2_m += 16
                        move(W)
                        dig()
                        place(Sand)
                        if not cen_state:
                            if get_ground_type(S) == Sand:
                                cen_state = 1
                            else:
                                cen_state = 2
                        if cen_state == 1:
                            if get_ground_type(N) == Sand:
                                if get_ground_type(W) == Sand:
                                    place(Sand)
                                    if get_pos_z() != -1:
                                        n2_m += 32
                                else:
                                    n2_m += 32
                            else:
                                n2_m += 32
                        else:
                            n2_m += 32
                        skip = True
                        c2_mode = 2
                    else:
                        if cen_state != 2:
                            if get_ground_type(S) == Sand:
                                place(Sand)
                                if get_pos_z() == -1:
                                    cen_state = 1
                                else:
                                    n2_m += 16
                                    if not cen_state:
                                        c2_fail = True
                            else:
                                n2_m += 16
                        else:
                            n2_m += 16
                        skip = True
                        c2_mode = 1
                else:
                    n2_m += 16
                    skip = True
                    c2_mode = 1
            else:
                mid_m += 16
                skip = True
        else:
            if dug_m3:
                skip = True
            elif skip:
                if not get_pos_z(N):
                    dig()
                    place(Sand)
                else:
                    skip = False

        # (4,4)
        if not c2_mode:
            move(N)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif not get_pos_z(W):
                    dig()
                    place(Sand)
                else:
                    skip = False
            else:
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                    skip = True

        # (3,4)
        if c2_mode != 2:
            if c2_mode:
                move(N)
            else:
                move(W)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif not get_pos_z(W):
                    dig()
                    place(Sand)
                else:
                    skip = False
            else:
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                    skip = True

        # (2,4) 窥视 S=(2,3) [bit 5 = 32] + c2_fail 反推中心状态
        if c2_mode == 2:
            move(N)
        else:
            move(W)
        if skip:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
            else:
                if c2_fail:
                    cen_state = 2
                if not get_pos_z(W):
                    dig()
                    place(Sand)
                else:
                    skip = False
        else:
            dig()
            if get_ground_type() != Sand:
                dig()
                place(Sand)
                skip = True
            elif c2_fail:
                cen_state = 2
        if c2_mode != 2:
            if get_ground_type(S) != Sand:
                mid_m += 32

        # (1,4) 窥视 S=(1,3) [bit 6 = 64] -> 角点内联抄近路
        move(W)
        dug_m3 = False
        if not skip:
            dig()
        if get_ground_type() != Sand:
            dig()
            place(Sand)
            dug_m3 = True
        c3_mode = 0
        if get_ground_type(S) != Sand:
            if not dug_m3:
                dig()
                place(Sand)
                dug_m3 = True
            if get_ground_type(W) == Sand:
                move(S)
                dig()
                place(Sand)
                if get_ground_type(W) == Sand:
                    if get_ground_type(S) != Sand:
                        n2_m += 64
                        move(S)
                        dig()
                        place(Sand)
                        if not cen_state:
                            if get_ground_type(E) == Sand:
                                cen_state = 1
                            else:
                                cen_state = 2
                        if cen_state == 1:
                            if get_ground_type(W) == Sand:
                                if get_ground_type(S) == Sand:
                                    place(Sand)
                                    if get_pos_z() != -1:
                                        n2_m += 128
                                else:
                                    n2_m += 128
                            else:
                                n2_m += 128
                        else:
                            n2_m += 128
                        skip = True
                        c3_mode = 2
                    else:
                        if cen_state != 2:
                            if get_ground_type(E) == Sand:
                                place(Sand)
                                if get_pos_z() == -1:
                                    cen_state = 1
                                else:
                                    n2_m += 64
                                    if not cen_state:
                                        c3_fail = True
                            else:
                                n2_m += 64
                        else:
                            n2_m += 64
                        skip = True
                        c3_mode = 1
                else:
                    n2_m += 64
                    skip = True
                    c3_mode = 1
            else:
                mid_m += 64
                skip = True
        else:
            if dug_m3:
                skip = True
            elif skip:
                if not get_pos_z(W):
                    dig()
                    place(Sand)
                else:
                    skip = False

        # (0,4)
        if not c3_mode:
            move(W)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif not get_pos_z(S):
                    dig()
                    place(Sand)
                else:
                    skip = False
            else:
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                    skip = True

        # (0,3)
        if c3_mode != 2:
            if c3_mode:
                move(W)
            else:
                move(S)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif not get_pos_z(S):
                    dig()
                    place(Sand)
                else:
                    skip = False
            else:
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                    skip = True

        # (0,2) 终点收尾：窥视 E=(1,2) [bit 7 = 128] + c3_fail 反推中心 + 联合 (0,2)/(0,1) 决策
        if c3_mode == 2:
            move(W)
        else:
            move(S)
        if not skip:
            dig()
        if get_pos_z() == -3:
            move(E)
            move(E)
            harvest()
            continue
        p12_er = False
        if c3_mode != 2:
            if get_ground_type(E) != Sand:
                mid_m += 128
                p12_er = True

        pos = 9
        g02_sand = get_ground_type() == Sand
        if g02_sand:
            if c3_fail:
                cen_state = 2
        if pe:
            if not g02_sand:
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    harvest()
                    continue
            if get_ground_type(S) != Sand:
                move(S)
                pos = 10
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    continue
        elif not g02_sand:
            dig()
            place(Sand)
            if get_pos_z() == -3:
                move(E)
                move(E)
                harvest()
                continue
            if get_ground_type(S) != Sand:
                move(S)
                pos = 10
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    continue
        elif not mid_m and not n2_m:
            dig()
            place(Sand)
            if get_pos_z() == -3:
                move(E)
                move(E)
                harvest()
                continue
            if get_ground_type(S) != Sand:
                move(S)
                pos = 10
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    continue
        else:
            go_01 = False
            if not p12_er:
                if cen_state != 2:
                    if mid_m % 8:
                        go_01 = True
                    elif n2_m % 8:
                        go_01 = True
            if go_01:
                move(S)
                pos = 10
                dig()
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    continue
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                    if get_pos_z() == -3:
                        move(E)
                        move(E)
                        move(N)
                        harvest()
                        continue
            else:
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    harvest()
                    continue
                if get_ground_type(S) != Sand:
                    move(S)
                    pos = 10
                    dig()
                    place(Sand)
                    if get_pos_z() == -3:
                        move(E)
                        move(E)
                        move(N)
                        harvest()
                        continue

        # 无中环缺柱且无二层待补：直奔中心
        if not mid_m:
            if not n2_m:
                move(E)
                move(E)
                if pos == 10:
                    move(N)
                if get_entity_type() != Sunflower:
                    while get_pos_z() != -3:
                        dig()
                    place(Sand)
                    place(Sand)
                    place(Sand)
                harvest()
                continue

        # 阶段二前置：若中心已知缺沙，优先补中心底层解锁全部 ImmL2；
        # 若在 (0,2) 且中心未知，零额外步数经 (1,2) 或 (3,2) 顺路窥视 (2,2)！
        if cen_state == 2:
            for d in MOVES[pos][8]:
                move(d)
            pos = 8
            while get_pos_z() != -3:
                dig()
            place(Sand)
            cen_state = 1
        elif not cen_state:
            if pos == 9:
                right_only = False
                if mid_m in RIGHT_ONLY:
                    if n2_m in RIGHT_ONLY:
                        right_only = True
                if not right_only:
                    # 顺路经过 (1,2) [pos=7] 窥视 E=(2,2)
                    move(E)
                    pos = 7
                    if get_ground_type(E) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                    if mid_m >= 128:
                        mid_m -= 128
                        dig()
                        while get_pos_z() > -3:
                            dig()
                        place(Sand)
                        if get_pos_z() == -3:
                            move(E)
                            harvest()
                            continue
                        if cen_state == 1:
                            has_a = False
                            if mid_m:
                                for ak in BITS[mid_m]:
                                    if ADJ_MAT[7][ak]:
                                        has_a = True
                                        break
                            if not has_a:
                                place(Sand)
                                if get_pos_z() == -3:
                                    move(E)
                                    harvest()
                                    continue
                            else:
                                n2_m += 128
                        else:
                            n2_m += 128
                    if cen_state == 2:
                        move(E)
                        pos = 8
                        while get_pos_z() != -3:
                            dig()
                        place(Sand)
                        cen_state = 1
                else:
                    # 全在右侧 {(3,1),(3,2),(3,3)}：顺路经过 (3,2) [pos=3] 窥视 W=(2,2)
                    move(W)
                    move(W)
                    pos = 3
                    if get_ground_type(W) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                    if (mid_m // 8) % 2:
                        mid_m -= 8
                        dig()
                        while get_pos_z() > -3:
                            dig()
                        place(Sand)
                        if get_pos_z() == -3:
                            move(W)
                            harvest()
                            continue
                        if cen_state == 1:
                            has_a = False
                            if mid_m:
                                for ak in BITS[mid_m]:
                                    if ADJ_MAT[3][ak]:
                                        has_a = True
                                        break
                            if not has_a:
                                place(Sand)
                                if get_pos_z() == -3:
                                    move(W)
                                    harvest()
                                    continue
                            else:
                                n2_m += 8
                        else:
                            n2_m += 8
                    if cen_state == 2:
                        move(W)
                        pos = 8
                        while get_pos_z() != -3:
                            dig()
                        place(Sand)
                        cen_state = 1

        # 阶段二：中环缺柱底层修复（位掩码 + 精确联合 1/2/3 格最优序 + ImmL2）
        while mid_m:
            n_rem = POP[mid_m]
            if n_rem == 1:
                tgt = FIRST[mid_m]
            elif n_rem == 2:
                b0, b1 = BITS[mid_m]
                d0 = DIST[pos][b0]
                d1 = DIST[pos][b1]
                d01 = DIST[b0][b1]
                if ADJ_MAT[b0][b1]:
                    if not n2_m:
                        c0 = d0 + d01 + d01 + DIST[b0][8]
                        c1 = d1 + d01 + d01 + DIST[b1][8]
                    elif POP[n2_m] == 1:
                        q = FIRST[n2_m]
                        t0a = d01 + DIST[b0][q] + DIST[q][8]
                        t0b = DIST[b1][q] + DIST[q][b0] + DIST[b0][8]
                        if t0a <= t0b:
                            c0 = d0 + d01 + t0a
                        else:
                            c0 = d0 + d01 + t0b
                        t1a = d01 + DIST[b1][q] + DIST[q][8]
                        t1b = DIST[b0][q] + DIST[q][b1] + DIST[b1][8]
                        if t1a <= t1b:
                            c1 = d1 + d01 + t1a
                        else:
                            c1 = d1 + d01 + t1b
                    else:
                        c0 = d0 + d01 + d01 + DIST[b0][8]
                        c1 = d1 + d01 + d01 + DIST[b1][8]
                else:
                    if not n2_m:
                        c0 = d0 + d01 + DIST[b1][8]
                        c1 = d1 + d01 + DIST[b0][8]
                    elif POP[n2_m] == 1:
                        q = FIRST[n2_m]
                        c0 = d0 + d01 + DIST[b1][q]
                        c1 = d1 + d01 + DIST[b0][q]
                    else:
                        c0 = d0 + d01 + DIST[b1][8]
                        c1 = d1 + d01 + DIST[b0][8]
                if c0 <= c1:
                    tgt = b0
                else:
                    tgt = b1
            elif n_rem == 3:
                a, b, c = BITS[mid_m]
                best_c = 999
                tgt = a
                for x, y, z in ((a, b, c), (a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)):
                    cost = DIST[pos][x] + DIST[x][y] + DIST[y][z]
                    r_m = n2_m
                    if ADJ_MAT[x][y]:
                        r_m += BIT_VAL[x]
                    elif ADJ_MAT[x][z]:
                        r_m += BIT_VAL[x]
                    if ADJ_MAT[y][z]:
                        r_m += BIT_VAL[y]
                    rn = POP[r_m]
                    if not rn:
                        cost += DIST[z][8]
                    elif rn == 1:
                        q = FIRST[r_m]
                        cost += DIST[z][q] + DIST[q][8]
                    elif rn == 2:
                        r0, r1 = BITS[r_m]
                        ta = DIST[z][r0] + DIST[r0][r1] + DIST[r1][8]
                        tb = DIST[z][r1] + DIST[r1][r0] + DIST[r0][8]
                        if ta <= tb:
                            cost += ta
                        else:
                            cost += tb
                    else:
                        rbs = BITS[r_m]
                        md = 99
                        for rk in rbs:
                            dk = DIST[z][rk]
                            if dk < md:
                                md = dk
                        cost += md + rn
                    if cost < best_c:
                        best_c = cost
                        tgt = x
            else:
                bs = BITS[mid_m]
                tgt = bs[0]
                best_sc = 999
                for k in bs:
                    sc = DIST[pos][k] * 4
                    if not cen_state:
                        if k % 2:
                            sc -= 1
                    iso = True
                    for ak in bs:
                        if ADJ_MAT[k][ak]:
                            iso = False
                            break
                    if iso:
                        sc -= 1
                    if sc < best_sc:
                        best_sc = sc
                        tgt = k

            mid_m -= BIT_VAL[tgt]
            for d in MOVES[pos][tgt]:
                move(d)
            pos = tgt
            if get_pos_z() == -3:
                done = True
                break
            dig()
            while get_pos_z() > -3:
                dig()
            place(Sand)
            if get_pos_z() == -3:
                done = True
                break

            # 边中点零耗时窥视中心 (2,2)
            if not cen_state:
                pd = PEEK_DIR[tgt]
                if pd != None:
                    if get_ground_type(pd) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2

            # 当场二层补沙
            has_a = False
            if mid_m:
                if POP[mid_m] == 1:
                    if ADJ_MAT[tgt][FIRST[mid_m]]:
                        has_a = True
                else:
                    for ak in BITS[mid_m]:
                        if ADJ_MAT[tgt][ak]:
                            has_a = True
                            break
            if not has_a:
                if cen_state == 1:
                    place(Sand)
                    if get_pos_z() == -3:
                        done = True
                        break
                elif not cen_state:
                    place(Sand)
                    z = get_pos_z()
                    if z == -3:
                        done = True
                        break
                    if z == -1:
                        cen_state = 1
                    else:
                        cen_state = 2
                        n2_m += BIT_VAL[tgt]
                else:
                    n2_m += BIT_VAL[tgt]
            else:
                n2_m += BIT_VAL[tgt]

            # 若确诊中心缺沙且紧邻中心且尚有未修缺柱，先修中心解锁后续 ImmL2
            if cen_state == 2:
                if mid_m:
                    if tgt % 2:
                        for d in MOVES[pos][8]:
                            move(d)
                        pos = 8
                        while get_pos_z() != -3:
                            dig()
                        place(Sand)
                        cen_state = 1

        if done:
            for d in MOVES[pos][8]:
                move(d)
            harvest()
            continue

        # 阶段三：回填二层（n2_m）
        if n2_m:
            if not cen_state:
                if pos < 8:
                    if (n2_m // BIT_VAL[pos]) % 2:
                        place(Sand)
                        z = get_pos_z()
                        if z == -3:
                            done = True
                        elif z == -1:
                            n2_m -= BIT_VAL[pos]
                            cen_state = 1
                        else:
                            cen_state = 2
            if not done:
                if cen_state == 2:
                    for d in MOVES[pos][8]:
                        move(d)
                    pos = 8
                    while get_pos_z() != -3:
                        dig()
                    place(Sand)
                    cen_state = 1
                while n2_m:
                    n2 = POP[n2_m]
                    if n2 == 1:
                        tgt = FIRST[n2_m]
                    elif n2 == 2:
                        b0, b1 = BITS[n2_m]
                        if DIST[pos][b0] + DIST[b0][b1] + DIST[b1][8] <= DIST[pos][b1] + DIST[b1][b0] + DIST[b0][8]:
                            tgt = b0
                        else:
                            tgt = b1
                    else:
                        bs = BITS[n2_m]
                        tgt = bs[0]
                        best_d = 99
                        for k in bs:
                            dk = DIST[pos][k]
                            if dk < best_d:
                                best_d = dk
                                tgt = k
                    n2_m -= BIT_VAL[tgt]
                    for d in MOVES[pos][tgt]:
                        move(d)
                    pos = tgt
                    if get_pos_z() == -3:
                        done = True
                        break
                    place(Sand)
                    if cen_state == 1:
                        if get_pos_z() == -3:
                            done = True
                            break
                    else:
                        z = get_pos_z()
                        if z == -3:
                            done = True
                            break
                        if z == -1:
                            cen_state = 1
                        else:
                            for d in MOVES[pos][8]:
                                move(d)
                            pos = 8
                            while get_pos_z() != -3:
                                dig()
                            place(Sand)
                            cen_state = 1
                            n2_m += BIT_VAL[tgt]

        for d in MOVES[pos][8]:
            move(d)
        if not done:
            if get_entity_type() != Sunflower:
                g = get_ground_type()
                if g != Sand:
                    if g != Limestone:
                        while get_pos_z() != -3:
                            dig()
                for _ in range(3):
                    if get_entity_type() == Sunflower:
                        break
                    place(Sand)
        harvest()


if __name__ == "__main__":
    lb_pyramids_single()
